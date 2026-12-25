import { test } from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { evaluateMix } from '../src/mix.ts'
import { calculate } from '../src/engine.ts'
import { transferablePartialBudget, weights } from '../src/political.ts'

const read = path => JSON.parse(readFileSync(new URL('../' + path, import.meta.url), 'utf8'))
const { positions } = read('public/data/political.json')
const { programs, themes } = read('src/generated/catalog.json')
const relations = read('public/data/relations.json')
const evaluate = (mix, rules = relations) => evaluateMix(themes, mix, rules)

test('les scénarios conservent leurs fourchettes croisées, corrections, ventilations et alertes', () => {
  for (const p of programs) {
    const outcome = evaluate(p.selection)
    assert.deepEqual(outcome.result, calculate(themes, p.selection, relations))
    assert.equal(outcome.exclusions.size, 0)
    assert.equal(outcome.potential.conflit.size, 0)
    assert.equal(outcome.unavailable, false)
  }
})

test('les rattachements partiels ou indéterminés restent en mémoire avec budget indisponible (R1/R2)', () => {
  const { result, exclusions, potential } = evaluate(positions.dlf)
  assert.equal(result.count, themes.length)
  assert.equal(result.pricedCount, 0)
  assert.equal(exclusions.size, themes.length)
  assert.equal(result.alerts.conflit.size, 0)
  assert.equal(potential.conflit.size, 0)

  // Contrôles négatifs R1 : nouvelle-energie/02, lr/06, rn/06 n'ont aucun montant importé
  for (const [actor, tid] of [
    ['nouvelle-energie', '02-industrie-souverainete'],
    ['lr', '06-travail-retraites'],
    ['rn', '06-travail-retraites'],
  ]) {
    const pos = positions[actor][tid]
    assert.equal(transferablePartialBudget(pos), null)
    const solo = evaluate({ [tid]: pos })
    assert.equal(solo.result.pricedCount, 0)
    assert.equal(solo.selection[tid], undefined)
  }
})

test('un prérequis vers une position pondérée reste à vérifier et ne génère pas de conflit', () => {
  const edge = relations.required.find(e => weights(positions.dlf[e.left])[e.a] && Object.keys(weights(positions.dlf[e.right])).length)
  assert.ok(edge)
  const rules = { ...relations, required: [edge], edges: [] }
  for (const left of [edge.a, positions.dlf[edge.left]]) {
    const absent = evaluate({ [edge.left]: left }, rules)
    assert.equal(absent.result.alerts.conflit.size, typeof left === 'string' ? 1 : 0)
    assert.equal(absent.potential.conflit.size, typeof left === 'string' ? 0 : 1)
    const present = evaluate({ [edge.left]: left, [edge.right]: positions.dlf[edge.right] }, rules)
    assert.equal(present.result.alerts.conflit.size, 0)
    assert.equal(present.potential.conflit.size, 0)
  }
})

test('une arête explicite portée par une option minoritaire est potentielle, jamais certaine', () => {
  const pos = Object.values(positions.dlf).find(p => Object.keys(weights(p)).length > 1)
  const right = themes.find(t => t.id !== pos.theme_id)
  const a = Object.keys(weights(pos)).sort((x, y) => weights(pos)[x] - weights(pos)[y])[0]
  const b = right.options[0].id
  const edge = { kind: 'conflit', left: pos.theme_id, right: right.id, a, b }
  const rules = { ...relations, required: [], edges: [edge] }
  const mix = { [pos.theme_id]: pos, [right.id]: b }
  assert.equal(evaluate(mix, rules).potential.conflit.size, 1)
  assert.equal(evaluate(mix, rules).result.alerts.conflit.size, 0)
  assert.equal(evaluate({ ...mix, [right.id]: right.options[1].id }, rules).potential.conflit.size, 0)
})

test('seule une table externe réconciliée (partiel_identifie) contribue au solde et rend une correction partagée indéterminée (R1)', () => {
  const base = structuredClone(positions['nouvelle-energie']['02-industrie-souverainete'])
  base.statut_qualification = 'qualifiee_v3'
  const firstVar = Object.keys(weights(base))[0]
  const table = {
    reference: 'Table réconciliée synthétique R1',
    lignes: [{
      variante_id: firstVar,
      mecanisme: 'Suppression C3S',
      depenses: { min: 1, central: 2, max: 3 },
      recettes: { min: 0.5, central: 1, max: 1.5 },
      justification: 'Réconcilié mécanisme par mécanisme.',
    }],
    depenses: { min: 1, central: 2, max: 3 },
    recettes: { min: 0.5, central: 1, max: 1.5 },
    solde_net: { min: -2.5, central: -1, max: 0.5 },
  }
  base.rattachement_vision_france.transfert_budgetaire = {
    statut: 'partiel_identifie',
    mecanismes_couverts: ['Suppression C3S'],
    perimetre_identique: false,
    financements_documentes: true,
    calibrage_comparable: true,
    table_externe_reconciliee: table,
    justification: 'Test R1 table externe réconciliée.',
  }
  const other = themes.find(t => t.id !== base.theme_id)
  const option = other.options[0]
  const mix = { [base.theme_id]: base }
  const solo = evaluate(mix)
  assert.equal(solo.result.pricedCount, 1)
  assert.deepEqual(solo.result.raw.solde_net, table.solde_net)
  const correction = { id: 'test', variantes_requises: [option.id, firstVar] }
  const mixed = evaluate({ ...mix, [other.id]: option.id }, { ...relations, corrections: [correction] })
  assert.equal(mixed.unavailable, true)
  assert.deepEqual(mixed.uncertain, [correction])
  assert.equal(mixed.result.pricedCount, 2)
  assert.equal(mixed.result.corrections.length, 0)
})

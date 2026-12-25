import { test } from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import {
  comparable, describeUncoveredPosition, isFragilePairCount, isIntegralTransferable, isPolitical,
  overlap, pairScore, PROJECTION_TOLERANCE, projection, transferablePartialBudget, weights, wholeSelection,
} from '../src/political.ts'

const read = path => JSON.parse(readFileSync(new URL('../' + path, import.meta.url), 'utf8'))
const data = read('public/data/political.json')
const { programs, themes, poles } = read('src/generated/catalog.json')

function fixture(mode, parts, { hs = null, u = 0, t = 0, tbStatut = 'indetermine', table = null } = {}) {
  const total = Object.values(parts).reduce((a, b) => a + b, 0)
  const hsVal = mode === 'non_documente' ? null : (hs ?? (100 - total - u - t))
  const uVal = mode === 'non_documente' ? null : u
  const tVal = mode === 'non_documente' ? null : t
  const integral = tbStatut === 'integral_transferable'
  return {
    statut_qualification: 'qualifiee_v3',
    rattachement_vision_france: {
      mode,
      hors_spectre_pct: hsVal,
      hors_spectre_etabli_pct: hsVal,
      indetermine_pct: uVal,
      reoriente_inter_themes_pct: tVal,
      ponderation_variantes: Object.entries(parts).map(([variante_id, poids_pct]) => ({ variante_id, poids_pct })),
      transfert_budgetaire: {
        statut: tbStatut,
        mecanismes_couverts: (integral || tbStatut === 'partiel_identifie') ? ['M1'] : [],
        perimetre_identique: integral ? true : null,
        financements_documentes: integral ? true : null,
        calibrage_comparable: integral ? true : null,
        table_externe_reconciliee: table,
        justification: 'Fixture de test V3.',
      },
      chiffrage_interpole: null,
    },
  }
}

const outside = fixture('hors_spectre', {})
const absent = fixture('non_documente', {})
const partial = fixture('unique', { a: 17 })

test('édition V3 validée (R1/R2/R3), indexée indépendamment des vagues, jointe au catalogue', () => {
  assert.ok(isPolitical(data))
  assert.equal(isPolitical({ unavailable: true }), false)
  assert.deepEqual(data.actors.map(a => a.nom), data.actors.map(a => a.nom).sort((a, b) => a.localeCompare(b, 'fr')))
  for (const { id } of data.actors) {
    const original = read('../politique/alignements/' + id + '.json')
    assert.deepEqual(data.positions[id], Object.fromEntries(original.map(card => [card.theme_id, card])))
    for (const theme of themes) {
      const card = data.positions[id][theme.id]
      assert.equal(card.statut_qualification, 'indeterminee')
      assert.equal(card.rattachement_vision_france.chiffrage_interpole, null)
      assert.equal(card.rattachement_vision_france.transfert_budgetaire.statut, 'indetermine')
      const options = theme.options.map(option => option.id)
      assert.ok(Object.keys(weights(card)).every(vid => options.includes(vid)))
    }
  }
  const invalid = structuredClone(data)
  invalid.frames['']['2027'] = null
  assert.ok(isPolitical(invalid))
  assert.deepEqual(projection(invalid, '', true, {}), {})
  const cards = invalid.positions[invalid.actors[0].id]
  cards[themes[0].id].rattachement_vision_france.hors_spectre_etabli_pct = -1
  assert.equal(isPolitical(invalid), false)
  delete cards[themes[0].id]
  assert.equal(isPolitical(invalid), false)
})

test('Un repli 2022 exige sa mention et une pièce datée, une absence reste inconnue', () => {
  const edition = structuredClone(data)
  const pos = edition.positions.dlf['11-drogues-addictions']
  pos.millesime_source = '2022_fallback'
  assert.equal(isPolitical(edition), false)
  pos.mention_fallback = 'Source 2022 · non actualisé 2027'
  for (const m of pos.mesures_phares) m.date_source = '2022-01-01'
  assert.ok(isPolitical(edition))
  pos.mesures_phares[0].date_source = '2022-02-31'
  assert.equal(isPolitical(edition), false)
  delete pos.mention_fallback
  pos.millesime_source = null
  pos.mesures_phares = []
  pos.rattachement_vision_france = {
    ...absent.rattachement_vision_france,
    degre_proximite: 'non_documente',
    convergences: [],
    divergences_et_hors_spectre: [],
    angles_morts: ['Pièce absente'],
  }
  assert.ok(isPolitical(edition))
  pos.rattachement_vision_france.hors_spectre_etabli_pct = 0
  assert.equal(isPolitical(edition), false)
})

test('R1 : wholeSelection exige integral_transferable même à 100 %, vérifie les mécanismes du manifeste et rejette les autres statuts', () => {
  const mechsByTheme = { b_ok: { y: ['M1', 'M2'] }, b_incomplete: { y: ['M1', 'M2'] }, b_fictif: { y: ['M1', 'M2'] } }
  const fullOk = fixture('unique', { y: 100 }, { tbStatut: 'integral_transferable' })
  fullOk.rattachement_vision_france.transfert_budgetaire.mecanismes_couverts = ['M1', 'M2']
  const incomplete = fixture('unique', { y: 100 }, { tbStatut: 'integral_transferable' }) // M1 seul (manque M2)
  const fictif = fixture('unique', { y: 100 }, { tbStatut: 'integral_transferable' })
  fictif.rattachement_vision_france.transfert_budgetaire.mecanismes_couverts = ['M1', 'Fictif']
  const mix = {
    a: 'x',
    b_ok: fullOk,
    b_incomplete: incomplete,
    b_fictif: fictif,
    b_indet: fixture('unique', { y: 100 }, { tbStatut: 'indetermine' }),
    b_non: fixture('unique', { y: 100 }, { tbStatut: 'non_transferable' }),
    c: partial,
    d: outside,
    e: absent,
    f: fixture('hybride_pondere', { x: 99, y: 1 }),
  }
  assert.deepEqual(wholeSelection(mix, mechsByTheme), { a: 'x', b_ok: 'y' })
  // Fail-closed (Codex B1) : référentiel absent, thème absent ou variante absente -> refus strict !
  assert.equal(isIntegralTransferable(fullOk), false)
  assert.equal(isIntegralTransferable(fullOk, {}), false)
  assert.equal(isIntegralTransferable(fullOk, { autre: ['M1', 'M2'] }), false)
  assert.equal(isIntegralTransferable(fullOk, { y: [] }), false)
  assert.deepEqual(wholeSelection(mix), { a: 'x' })
  assert.deepEqual(wholeSelection(mix, {}), { a: 'x' })
  assert.deepEqual(wholeSelection(mix, { b_ok: {} }), { a: 'x' })
  assert.equal(isIntegralTransferable(fullOk, mechsByTheme.b_ok), true)
  assert.equal(isIntegralTransferable(incomplete, mechsByTheme.b_incomplete), false)
  assert.equal(isIntegralTransferable(fictif, mechsByTheme.b_fictif), false)
  assert.deepEqual(weights(mix.f), { x: 99, y: 1 })
  assert.deepEqual(weights(partial), { a: 17 })
  assert.deepEqual(weights(undefined), {})

  // Vérification autonome isPolitical sur une édition modifiée avec mécanisme fictif/incomplet (Codex B1)
  const ed = structuredClone(data)
  const tid = '02-industrie-souverainete'
  const vid = ed.variants[tid][0]
  const realMechs = ed.mechanisms[tid][vid]
  const card = ed.positions.rn[tid]
  card.statut_qualification = 'qualifiee_v3'
  card.rattachement_vision_france.mode = 'unique'
  card.rattachement_vision_france.degre_proximite = 'fort'
  card.rattachement_vision_france.ponderation_variantes = [{ variante_id: vid, poids_pct: 100 }]
  card.rattachement_vision_france.hors_spectre_pct = 0
  card.rattachement_vision_france.hors_spectre_etabli_pct = 0
  card.rattachement_vision_france.indetermine_pct = 0
  card.rattachement_vision_france.reoriente_inter_themes_pct = 0
  card.rattachement_vision_france.convergences = ['Alignement complet']
  card.rattachement_vision_france.transfert_budgetaire = {
    statut: 'integral_transferable',
    mecanismes_couverts: [realMechs[0]], // incomplet -> rejeté !
    perimetre_identique: true,
    financements_documentes: true,
    calibrage_comparable: true,
    table_externe_reconciliee: null,
    justification: 'Test exhaustivité',
  }
  assert.equal(isPolitical(ed), false)
  card.rattachement_vision_france.transfert_budgetaire.mecanismes_couverts = ['Mécanisme fictif']
  assert.equal(isPolitical(ed), false)
  card.rattachement_vision_france.transfert_budgetaire.mecanismes_couverts = [...realMechs]
  assert.equal(isPolitical(ed), true)
})

test('R1 : aucune interpolation linéaire par poids_pct, table externe réconciliée obligatoire pour partiel_identifie', () => {
  const table = {
    reference: 'Table test',
    lignes: [{
      variante_id: 'a', mecanisme: 'M1',
      depenses: { min: 1, central: 2, max: 3 },
      recettes: { min: 0, central: 1, max: 2 },
      justification: 'Exact',
    }],
    depenses: { min: 1, central: 2, max: 3 },
    recettes: { min: 0, central: 1, max: 2 },
    solde_net: { min: -3, central: -1, max: 1 },
  }
  assert.equal(transferablePartialBudget(fixture('hybride_pondere', { a: 60, b: 20 }, { tbStatut: 'indetermine' })), null)
  assert.equal(transferablePartialBudget(fixture('hybride_pondere', { a: 60, b: 20 }, { tbStatut: 'partiel_identifie', table: null })), null)
  assert.deepEqual(
    transferablePartialBudget(fixture('hybride_pondere', { a: 60, b: 20 }, { tbStatut: 'partiel_identifie', table }))?.solde_net,
    table.solde_net,
  )
  // Toutes les 180 fiches migrées en R2 ont budget transférable null
  for (const row of Object.values(data.positions)) {
    for (const pos of Object.values(row)) {
      assert.equal(transferablePartialBudget(pos), null)
    }
  }
})

test('boussole sans redistribution, 4 masses, frontières de fragilité R4 (5/6, 1/2, 9/10, 30/31 %) et motifs exacts', () => {
  const hybrid = fixture('hybride_pondere', { a: 10, b: 20, c: 5, d: 30 }, { hs: 20, u: 10, t: 5 })
  assert.equal(overlap(partial, partial), 17)
  assert.equal(overlap(hybrid, partial), 10)
  assert.equal(overlap(hybrid, 'b'), 20)
  assert.equal(overlap(hybrid, hybrid), 65)
  assert.equal(overlap('x', 'y'), 0)
  assert.equal(overlap(outside, outside), null)
  assert.equal(overlap(absent, 'b'), null)
  const selection = { t: partial, u: 'a', v: outside, w: absent }
  const other = { t: partial, u: 'a', v: 'a', w: 'a', z: 'a' }
  const res = comparable(selection, other, Object.keys(other))
  assert.equal(res.score, 58.5)
  assert.equal(res.count, 2)
  assert.equal(res.chosen, 3)
  assert.equal(res.missing, 1)
  assert.equal(res.undocumented, 1)
  assert.equal(res.outside, 1)
  assert.equal(res.fragile, true)
  assert.ok(res.fragileReasons.some(r => r.includes('2') && r.includes('6')))
  assert.equal(comparable(selection, other, ['v', 'w', 'z']).score, null)

  // Frontières 5/6 thèmes global et 1/2 thèmes pôle
  const ids6 = ['t1', 't2', 't3', 't4', 't5', 't6']
  const sel6 = Object.fromEntries(ids6.map(k => [k, 'a']))
  const ref6 = Object.fromEntries(ids6.map(k => [k, fixture('unique', { a: 70 }, { hs: 0, u: 30 })]))
  assert.equal(comparable(sel6, ref6, ids6.slice(0, 5), false).fragile, true)
  assert.equal(comparable(sel6, ref6, ids6, false).fragile, false) // 6 thèmes et U = 30 % (<= 30 %)
  assert.equal(comparable(sel6, ref6, ids6.slice(0, 1), true).fragile, true)
  assert.equal(comparable(sel6, ref6, ids6.slice(0, 2), true).fragile, false)

  // Frontière 30/31 % d'indétermination calculée symétriquement sur A et B (Codex B4)
  const ref31 = Object.fromEntries(ids6.map(k => [k, fixture('unique', { a: 69 }, { hs: 0, u: 31 })]))
  const c31 = comparable(sel6, ref31, ids6, false)
  const c31Swapped = comparable(ref31, sel6, ids6, false)
  assert.equal(c31.fragile, true)
  assert.equal(c31Swapped.fragile, true)
  assert.deepEqual(c31Swapped.fragileReasons, c31.fragileReasons)
  assert.ok(c31.fragileReasons.some(r => r.includes('31.0 %') && r.includes('30 %')))

  // Frontière exacte 9/10 paires Panorama + seuil d'indétermination > 30 % sur >= 10 paires (Codex B4/W4)
  assert.equal(isFragilePairCount(9), true)
  assert.equal(isFragilePairCount(10), false)
  const ps3 = pairScore([partial, hybrid, fixture('unique', { a: 100 }), absent, outside])
  assert.equal(ps3.score, 37 / 3)
  assert.equal(ps3.count, 3)
  assert.equal(ps3.fragile, true)
  assert.ok(ps3.fragileReason?.includes('3') && ps3.fragileReason?.includes('10'))
  // 5 positions comparables => C(5,2) = 10 paires -> non fragile si U <= 30 %, fragile si U > 30 % !
  assert.equal(pairScore([partial, partial, partial, partial]).fragile, true)
  assert.equal(pairScore([partial, partial, partial, partial, partial]).fragile, false)
  const u31Pos = fixture('unique', { a: 69 }, { hs: 0, u: 31 })
  const ps10HighU = pairScore([u31Pos, u31Pos, u31Pos, u31Pos, u31Pos])
  assert.equal(ps10HighU.count, 10)
  assert.equal(ps10HighU.fragile, true)
  assert.ok(ps10HighU.fragileReason?.includes('31.0 %'))
  assert.deepEqual(pairScore([partial, outside]), {
    score: null, count: 0, avgIndetermine: null, fragile: false, fragileReason: null,
  })
})

test('R3/B2 : validPosition rejette F1 non vide quand T=0 et distingue HS / F2 / F1 / 100% F3', () => {
  const edition = structuredClone(data)
  const pos = edition.positions.dlf['11-drogues-addictions']
  // T=0 mais reorientations_f1 non vide -> rejeté côté TS comme en Python !
  pos.rattachement_vision_france.reoriente_inter_themes_pct = 0
  pos.rattachement_vision_france.reorientations_f1 = [{
    mesure_index: 1,
    theme_cible: '01-energie-climat',
    proprietaire_comptable: '01-energie-climat',
    poids_pct: 25,
    motif: 'Incohérence T=0',
  }]
  assert.equal(isPolitical(edition), false)

  // Codex B2 : 1 seule mesure réorientée F1 à 75 % sur 2 mesures évaluables (> ceil(100/2) = 50 %) -> rejeté !
  const edOver = structuredClone(data)
  const posOver = edOver.positions.dlf['11-drogues-addictions']
  posOver.mesures_phares = posOver.mesures_phares.slice(0, 2)
  const v0 = edOver.variants['11-drogues-addictions'][0]
  posOver.rattachement_vision_france.mode = 'unique'
  posOver.rattachement_vision_france.degre_proximite = 'partiel'
  posOver.rattachement_vision_france.ponderation_variantes = [{ variante_id: v0, poids_pct: 25 }]
  posOver.rattachement_vision_france.hors_spectre_pct = 0
  posOver.rattachement_vision_france.hors_spectre_etabli_pct = 0
  posOver.rattachement_vision_france.indetermine_pct = 0
  posOver.rattachement_vision_france.reoriente_inter_themes_pct = 75
  posOver.rattachement_vision_france.reorientations_f1 = [{
    mesure_index: 2,
    theme_cible: '01-energie-climat',
    proprietaire_comptable: '01-energie-climat',
    poids_pct: 75,
    motif: 'Dépasse 100/2',
  }]
  assert.equal(isPolitical(edOver), false)
  // Avec 1 mesure exclue F3 -> N_evaluable = 1 -> 100 % F1 autorisé sur la mesure restante !
  posOver.rattachement_vision_france.mode = 'hors_spectre'
  posOver.rattachement_vision_france.degre_proximite = 'hors_spectre'
  posOver.rattachement_vision_france.ponderation_variantes = []
  posOver.rattachement_vision_france.reoriente_inter_themes_pct = 100
  posOver.rattachement_vision_france.convergences = []
  posOver.rattachement_vision_france.exclusions_f3 = [{
    mesure_index: 1, code: 'F3-P', identite_ou_contrainte: 'Contrainte', preuve: 'Source',
  }]
  posOver.rattachement_vision_france.reorientations_f1[0].poids_pct = 100
  assert.equal(isPolitical(edOver), true)

  // Distinction exacte des libellés sans couverture
  const onlyU = { ...fixture('hors_spectre', {}, { hs: 0, u: 100, t: 0 }), mesures_phares: [{}, {}] }
  const onlyT = { ...fixture('hors_spectre', {}, { hs: 0, u: 0, t: 100 }), mesures_phares: [{}, {}] }
  const onlyHs = { ...fixture('hors_spectre', {}, { hs: 100, u: 0, t: 0 }), mesures_phares: [{}, {}] }
  const allF3 = {
    ...fixture('hors_spectre', {}, { hs: 0, u: 0, t: 0 }),
    mesures_phares: [{}, {}],
    rattachement_vision_france: {
      ...fixture('hors_spectre', {}, { hs: 0, u: 0, t: 0 }).rattachement_vision_france,
      exclusions_f3: [
        { mesure_index: 1, code: 'F3-P', identite_ou_contrainte: 'A', preuve: 'P' },
        { mesure_index: 2, code: 'F3-L', identite_ou_contrainte: 'B', preuve: 'Q' },
      ],
    },
  }
  assert.match(describeUncoveredPosition(onlyU), /Indéterminé \(F2\)/)
  assert.match(describeUncoveredPosition(onlyT), /Réorienté inter-thèmes \(F1\)/)
  assert.match(describeUncoveredPosition(onlyHs), /Hors spectre établi/)
  assert.match(describeUncoveredPosition(allF3), /Exclu hors dénominateur \(F3\)/)
})

test('R7 : ACP personnelle et points Python identiques sous tolérance documentée (conjoint + acteurs seuls)', () => {
  const { atol, rtol } = PROJECTION_TOLERANCE
  assert.equal(atol, 1e-9)
  assert.equal(rtol, 1e-9)
  for (const actorsOnly of [false, true]) {
    const sourceFrames = actorsOnly ? data.framesActorsOnly : data.frames
    for (const pole of ['', ...poles]) {
      const scope = themes.filter(t => !pole || t.pole === pole)
      for (const only2027 of [false, true]) {
        const frame = sourceFrames[pole][only2027 ? '2027' : 'all']
        const points = projection(data, pole, only2027, {}, actorsOnly)
        if (!frame) {
          assert.deepEqual(points, {})
          continue
        }
        assert.ok(frame.diagnostics)
        assert.deepEqual(frame.diagnostics.tolerance_python_ts, PROJECTION_TOLERANCE)
        assert.ok(!points.me)
        const rows = programs.map((p, i) => ['P' + (i + 1), p.selection])
        for (const [actor, cards] of Object.entries(data.positions)) {
          rows.push([actor, Object.fromEntries(Object.entries(cards).filter(([, p]) =>
            !only2027 || p.millesime_source === '2027'))])
        }
        for (const [id, mix] of rows) {
          const count = scope.filter(t => Object.keys(weights(mix[t.id])).length).length
          const { me, ...fixed } = projection(data, pole, only2027, mix, actorsOnly)
          assert.deepEqual(fixed, points)
          if (!count) {
            assert.equal(me, undefined)
            assert.equal(points[id], undefined)
            continue
          }
          assert.equal(me.count, count)
          assert.equal(points[id].count, count)
          for (const axis of ['x', 'y']) {
            const diff = Math.abs(me[axis] - points[id][axis])
            const bound = atol + rtol * Math.abs(points[id][axis])
            assert.ok(diff <= bound, `Écart ${diff} > tolérance ${bound}`)
            assert.ok(me[axis] >= -atol && me[axis] <= 100 + atol)
          }
        }
        const filtered = { ...data, actors: data.actors.slice(0, 2) }
        assert.deepEqual(projection(filtered, pole, only2027, {}, actorsOnly), points)
        assert.deepEqual(projection(data, pole, only2027, { [scope[0].id]: outside }, actorsOnly), points)
      }
    }
  }
  assert.deepEqual(projection(data, 'inconnu', false, {}), {})
})

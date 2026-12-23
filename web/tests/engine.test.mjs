import { test } from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { calculate, kinds, budgetOf } from '../src/engine.ts'
import { documentHtml } from '../src/document.ts'

const read = path => JSON.parse(readFileSync(new URL('../' + path, import.meta.url), 'utf8'))
const { themes, programs, poles, ready } = read('src/generated/catalog.json')
const relations = read('public/data/relations.json')
const reference = read('public/data/comparison.json')

test('les séparateurs ne transforment pas les paragraphes des 18 dossiers en titres', () => {
  for (const theme of themes) {
    const { dossier } = read('public/data/' + theme.id + '.json')
    const html = documentHtml(dossier, true)
    const titles = dossier.match(/^#{2,3}[ \t]+/gm) ?? []
    assert.equal((html.match(/<h[23]>/g) ?? []).length, titles.length, theme.id)
  }
  const sample = '## Titre\n\n**Précision.** Paragraphe.\n---\n\n~~~\nTexte\n---\n~~~'
  assert.match(documentHtml(sample, true), /<p><strong>Précision\.<\/strong> Paragraphe\.<\/p>\s*<hr>/)
  assert.match(documentHtml(sample, true), /<code>Texte\n---\n<\/code>/)
  assert.match(documentHtml('Titre\n---', false), /<h2>Titre<\/h2>/)
})

test('mesures HTTP du catalogue et statuts par ressource conformes à l’audit', () => {
  const audit = read('../synthese/audit-qualite.json')
  const catalog = read('src/generated/catalog.json')
  assert.deepEqual(catalog.http, audit.http)
  assert.equal(catalog.draft, audit.synthese.provisoire)
  assert.equal(catalog.date, audit.date_utc)
  for (const t of themes) {
    const grade = audit.themes.find(r => r.theme_id === t.id)
    assert.deepEqual(t.audit.http, grade.http)
    assert.equal(t.audit.verdict, grade.verdict)
    assert.equal(t.audit.moyenne, grade.moyenne)
    const { sources } = read('public/data/' + t.id + '.json')
    assert.deepEqual(Object.keys(sources), grade.urls)
    for (const [url, status] of Object.entries(sources))
      assert.deepEqual(status, audit.liens[url.split('#')[0]])
  }
})

test('18 dossiers complets, 72 options, 4 pôles', () => {
  assert.equal(themes.length, 18)
  assert.equal(poles.length, 4)
  assert.equal(new Set(themes.flatMap(t => t.options.map(o => o.id))).size, 72)
  for (const t of themes) {
    assert(poles.includes(t.pole))
    const topic = read('public/data/' + t.id + '.json')
    assert(topic.dossier && topic.critique)
    assert.equal(Object.keys(topic.axes).length, 5)
    assert.deepEqual(t.options.map(v => v.id), topic.variants.map(v => v.id))
    for (const v of t.options) assert.equal(budgetOf(v.budget).solde_net.central, v.budget.solde_net_central)
  }
  assert.equal(programs.length, ready ? 4 : 0)
})

for (const program of programs) {
  test(program.name + ' · bornes, corrections et alertes', () => {
    const result = calculate(themes, program.selection, relations)
    const source = reference.programs.find(p => p.id === program.id)
    assert.equal(result.count, 18)
    assert.deepEqual(result.adjusted, source.budget)
    assert.deepEqual(result.corrections.map(c => c.id), source.corrections_appliquees)
    assert.equal(result.alerts.conflit.size, 0)
    for (const kind of kinds) assert.equal(result.alerts[kind].size, program.expectedAlerts[kind])
    assert(Math.abs(Object.values(result.spending).reduce((a,b) => a+b, 0) - result.raw.depenses.central) < 1e-8)
  })
}

test('sélection partielle, conflit dur, double compte et déduplication', () => {
  const [left, right] = themes.slice(0, 2)
  const a = left.options[0].id, b = right.options[0].id
  const hard = {left: left.id, right: right.id, a, b, kind: 'conflit'}
  const correction = { variantes_requises: [a, b], delta_recettes: {min: 0, central: 0, max: 0},
    delta_depenses: {min: -1, central: -1, max: -1} }
  const sample = {edges: [hard, hard], required: [hard], corrections: [correction]}
  const partial = calculate(themes, {[left.id]: a}, sample)
  assert.equal(partial.alerts.conflit.size, 1)
  assert.equal(partial.corrections.length, 0)
  const full = calculate(themes, {[left.id]: a, [right.id]: b}, sample)
  assert.equal(full.alerts.conflit.size, 1)
  assert.equal(full.corrections.length, 1)
  assert(Math.abs(full.adjusted.solde_net.central - full.raw.solde_net.central - 1) < 1e-8)
})

test('ventilation des montants bruts et ajustés sur les 72 variantes', () => {
  const sources = read('../synthese/ventilation-programmes.json')
  const sum = split => Object.values(split).reduce((a, b) => a + b, 0)
  const normalize = row => ({
    fonctionnement: row.fonctionnement,
    investissement_productif: row.investissement,
    transfert: row.transferts,
  })
  const { allocations } = relations
  assert.equal(Object.keys(allocations.variants).length, 72)
  for (const t of themes) {
    for (const v of t.options) {
      const expected = normalize(sources.ventilation[v.id])
      assert.deepEqual(allocations.variants[v.id], expected, v.id)
      const result = calculate(themes, { [t.id]: v.id }, relations)
      assert.deepEqual(result.spending, expected, v.id)
      assert(Math.abs(sum(result.adjustedSpending) - result.adjusted.depenses.central) < 1e-8, v.id)
    }
  }
  for (const correction of relations.corrections)
    assert.deepEqual(allocations.corrections[correction.id], normalize(sources.reclassements[correction.id]))
  for (const p of programs) {
    const result = calculate(themes, p.selection, relations)
    assert(Math.abs(sum(result.adjustedSpending) - p.budget.depenses.central) < 1e-8, p.id)
  }
})

import { test } from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { calculate, kinds, budgetOf } from '../src/engine.ts'
import { convert, formatAmount, labels, usable } from '../src/units.ts'
import { polarity } from '../src/polarity.ts'
import { documentHtml } from '../src/document.ts'
import { axisTicks, macroYear, resourceAmount, shocks, sourceFor, years } from '../src/macro.ts'

const read = path => JSON.parse(readFileSync(new URL('../' + path, import.meta.url), 'utf8'))
const { themes, programs, poles, ready, references } = read('src/generated/catalog.json')
const relations = read('public/data/relations.json')
const reference = read('public/data/comparison.json')

test('équivalents signés en euros constants, valeurs absentes et aller-retour sans cumul', () => {
  const expected = { native: '1,00', households: '31,97', budget: '0,22', gdp: '0,03' }
  const start = formatAmount(-1, 'native', references)
  for (const [unit, magnitude] of Object.entries(expected)) {
    assert(usable(unit, references))
    for (const sign of [-1, 1]) {
      assert.equal(formatAmount(sign, unit, references), (sign < 0 ? '−' : '+') + magnitude + ' ' + labels[unit])
    }
    assert.equal(formatAmount(0, unit, references), '0,00 ' + labels[unit])
    for (const missing of [null, undefined, NaN, Infinity]) {
      assert.equal(convert(missing, unit, references), undefined)
      assert.equal(formatAmount(missing, unit, references), 'Non chiffré')
    }
    assert.notEqual(formatAmount(-.0000001, unit, references), formatAmount(0, unit, references))
    for (const { budget } of programs) {
      const { min, central, max } = budget.solde_net
      const values = [min, central, max].map(value => convert(value, unit, references))
      assert(values[0] <= values[1] && values[1] <= values[2])
    }
  }
  assert.equal(formatAmount(-1, 'native', references), start)
  assert.equal(formatAmount(1.0000001, 'native'), '+1,0000001 Md€/an')
  assert.equal(convert(-1, 'households', references), -1e9 / 31274741)
  assert.equal(convert(-1, 'budget', references), -100 / 458.859)
  assert.equal(convert(-1, 'gdp', references), -100 / 3051)
})

test('une référence invalide désactive son seul équivalent avec retour au montant natif', () => {
  for (const key of Object.keys(references)) {
    for (const value of [null, undefined, 0, -1, Infinity, NaN, '3']) {
      const incomplete = { ...references, [key]: value == null ? value : { ...references[key], value } }
      assert(!usable(key, incomplete))
      assert.equal(formatAmount(-1, key, incomplete), '−1,00 Md€/an')
      for (const other of Object.keys(labels).filter(other => key !== other)) {
        assert(usable(other, incomplete))
        assert.equal(convert(1, other, incomplete), convert(1, other, references))
      }
    }
  }
})

test('une borne absente conserve le central et un choix sans chiffrage reste signalé', () => {
  const theme = themes[0], option = theme.options[0]
  const incomplete = { ...option.budget, depenses_max: null }
  const budget = budgetOf(incomplete)
  assert.equal(budget.solde_net.central, option.budget.solde_net_central)
  assert(Number.isNaN(budget.solde_net.min))
  assert(Number.isFinite(budget.solde_net.max))
  const result = calculate([{ ...theme, options: [{ ...option, budget: undefined }] }],
    { [theme.id]: option.id }, relations)
  assert.equal(result.count, 1)
  assert.equal(result.pricedCount, 0)
  assert(Number.isNaN(result.adjusted.solde_net.central))
})

test('le profil repose sur le sens documenté des effets et garde les cas indéterminés', () => {
  const options = themes.flatMap(t => t.options)
  const industry = options.find(o => o.id === 'souverainete-industrielle-numerique')
  assert.equal(polarity(industry, 'emissions_ges'), 'unfavorable')
  assert.equal(polarity(industry, 'inegalites'), 'favorable')
  assert.equal(polarity(options.find(o => o.id === 'comp-horizontale'), 'inegalites'), 'unfavorable')
  const school = options.find(o => o.id === 'continuite-educative-sortie')
  assert.equal(polarity(school, 'inegalites'), 'unknown')
  assert.equal(polarity(school, 'inflation'), 'mixed')
  assert.equal(polarity(industry, 'inflation'), 'mixed')
  assert.equal(polarity({ ...school, macroReasons: {} }, 'croissance_pib'), 'unknown')
})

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
  assert.deepEqual(catalog.httpGlobal ?? null, audit.http_global ?? null)
  assert.deepEqual(reference.httpGlobal ?? null, audit.http_global ?? null)
  assert.deepEqual(reference.httpSynthesis, audit.http_synthese)
  assert.deepEqual(reference.reviewVerdict ?? null, audit.revue_globale.verdict ?? null)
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

test('les trajectoires nationales et leurs ressources reproduisent la synthèse', () => {
  const scenarios = read('../synthese/scenarios-globaux.json').programmes
  const model = read('../synthese/modele-macro.json')
  if (!scenarios.some(p => p.simulation)) return
  assert.deepEqual(reference.sources, model.sources)
  assert.deepEqual(reference.schedules, model.simulation.baremes)
  assert.deepEqual(reference.bases, model.simulation.assiettes)
  const metrics = ['dette_pib_pct', 'deficit_pib_pct']
  for (const program of reference.programs) {
    const expected = scenarios.find(p => p.id === program.id)
    assert.deepEqual(program.simulation, expected.simulation)
    assert.deepEqual(program.conditions_suspensives, expected.conditions_suspensives)
    assert.equal(program.simulation.chemins.central.length, years.length)
    for (const { key } of shocks) {
      for (const year of years) {
        const point = macroYear(program, key, year)
        assert.deepEqual(point, expected.simulation.chemins[key].find(row => row.annee === year))
        assert.equal(Math.abs(point.deficit_pib_pct + point.solde_pib_pct) < 1e-8, true)
        for (const metric of metrics) {
          const ticks = axisTicks(reference.programs, metric)
          assert(ticks.length >= 2 && ticks[0] <= point[metric] && ticks.at(-1) >= point[metric])
        }
      }
    }
    assert.equal(macroYear(program, 'central', 2026), undefined)
    for (const line of program.simulation.ressources) {
      for (const values of [line.net, line.statique, line.min, line.max])
        assert.equal(values.length, years.length - 1)
      for (const id of line.sources) assert(sourceFor(reference.sources, id), id)
    }
    const critical = program.conditions_suspensives.filter(gate => gate.criticite === 'critique_an1')
    assert(critical.length >= 5 && critical.length <= 8)
    assert(critical.every(gate => gate.intitule && gate.motif_priorite && gate.si_echec))
  }
})

test('les montants sous le million et les zéros restent distincts des données absentes', () => {
  assert.equal(resourceAmount(undefined), 'Indisponible')
  assert.equal(resourceAmount(0), '0,00')
  assert.equal(resourceAmount(.0005), '+0,0005')
  assert.equal(resourceAmount(-.0005), '-0,0005')
})

test('18 dossiers complets, 72 options, 4 pôles', () => {
  const taxonomy = read('../themes/taxonomy.json').themes
  assert.deepEqual(themes.map(t => t.id), taxonomy.map(t => t.id))
  assert.equal(themes.length, 18)
  assert.equal(poles.length, 4)
  assert.equal(new Set(themes.flatMap(t => t.options.map(o => o.id))).size, 72)
  for (const t of themes) {
    assert.equal(t.options.length, 4)
    assert(poles.includes(t.pole))
    const topic = read('public/data/' + t.id + '.json')
    assert(topic.dossier && topic.critique)
    assert.equal(Object.keys(topic.axes).length, 5)
    assert.deepEqual(t.options.map(v => v.id), topic.variants.map(v => v.id))
    for (const v of t.options) {
      assert.equal(budgetOf(v.budget).solde_net.central, v.budget.solde_net_central)
      const source = topic.variants.find(item => item.id === v.id)
      assert.deepEqual(v.allocation, relations.allocations?.variants[v.id] ?? null)
      for (const [criterion, impact] of Object.entries(source.impacts_macro)) {
        assert.equal(v.macro[criterion], impact.tendance)
        assert.equal(v.macroReasons[criterion], impact.explication)
      }
    }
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

test('couverture de chaque année, assiettes sectorielles et cotation critique', () => {
  const conditions = new Set()
  for (const program of reference.programs) {
    const simulation = program.simulation
    for (const gate of program.conditions_suspensives) {
      assert(['critique_an1', 'structurelle_an2_3', 'accompagnement'].includes(gate.criticite))
      assert(!conditions.has(gate.id))
      conditions.add(gate.id)
    }
    const ids = simulation.ressources.map(row => row.cle + '/' + row.nom)
    assert.equal(new Set(ids).size, ids.length)
    for (const point of simulation.chemins.central.slice(1)) {
      assert(Math.abs(point.financement - point.besoin_sectoriel - point.marge_directe) < 1e-6)
      const i = point.annee - 2028
      const gains = simulation.ressources.slice(0, 3).reduce((sum, item) => sum + item.net[i], 0)
      assert(Math.abs(point.financement - gains) < 1e-6)
    }
    const bases = reference.bases.filter(line => line.cle.startsWith(simulation.code + '-'))
    assert.equal(bases.length, simulation.ressources.length - 3)
    for (const base of bases) {
      const row = simulation.ressources.find(line => line.cle === base.cle && line.nom === base.nom)
      assert(row && row.condition === base.condition && row.calcul === base.calcul)
      assert.equal(base.profil.length, years.length - 1)
      base.profil.forEach((value, i) => assert(Math.abs(base.manifeste * value - row.statique[i]) < 1e-6))
    }
  }
  const source = read('../synthese/scenarios-globaux.json').programmes
  assert.equal(conditions.size, source.flatMap(p => p.conditions_suspensives).length)
  assert(reference.hasRegister)
  assert.equal(read('public/data/register.json').markdown,
    readFileSync(new URL('../../synthese/registre-financement.md', import.meta.url), 'utf8').replaceAll('\r\n', '\n'))
})

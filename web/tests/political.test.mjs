import { test } from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import {
  comparable, interpolation, isPolitical, overlap, pairScore, projection, weights, wholeSelection,
} from '../src/political.ts'

const read = path => JSON.parse(readFileSync(new URL('../' + path, import.meta.url), 'utf8'))
const data = read('public/data/political.json')
const { programs, themes, poles } = read('src/generated/catalog.json')

function fixture(mode, parts, estimate = null) {
  const total = Object.values(parts).reduce((a, b) => a + b, 0)
  return {
    rattachement_vision_france: {
      mode, hors_spectre_pct: mode === 'non_documente' ? null : 100 - total,
      ponderation_variantes: Object.entries(parts).map(([variante_id, poids_pct]) => ({ variante_id, poids_pct })),
      chiffrage_interpole: estimate,
    },
  }
}

const outside = fixture('hors_spectre', {})
const absent = fixture('non_documente', {})
const partial = fixture('unique', { a: 17 })

test('édition validée, indexée indépendamment des vagues, jointe au catalogue', () => {
  assert.ok(isPolitical(data))
  assert.equal(isPolitical({ unavailable: true }), false)
  assert.deepEqual(data.actors.map(a => a.nom), data.actors.map(a => a.nom).sort((a, b) => a.localeCompare(b, 'fr')))
  for (const { id } of data.actors) {
    const original = read('../politique/alignements/' + id + '.json')
    assert.deepEqual(data.positions[id], Object.fromEntries(original.map(card => [card.theme_id, card])))
    for (const theme of themes) {
      const options = theme.options.map(option => option.id)
      assert.ok(Object.keys(weights(data.positions[id][theme.id])).every(id => options.includes(id)))
    }
  }
  const invalid = structuredClone(data)
  invalid.frames['']['2027'] = null
  assert.ok(isPolitical(invalid))
  assert.deepEqual(projection(invalid, '', true, {}), {})
  const cards = invalid.positions[invalid.actors[0].id]
  cards[themes[0].id].rattachement_vision_france.hors_spectre_pct = -1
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
  pos.rattachement_vision_france = { ...absent.rattachement_vision_france,
    degre_proximite: 'non_documente', convergences: [], divergences_et_hors_spectre: [], angles_morts: ['Pièce absente'] }
  assert.ok(isPolitical(edition))
  pos.rattachement_vision_france.hors_spectre_pct = 0
  assert.equal(isPolitical(edition), false)
})

test('seuls les choix analytiques entiers et les rattachements uniques à 100 % sont chargés', () => {
  const mix = {
    a: 'x', b: fixture('unique', { y: 100 }), c: partial, d: outside, e: absent,
    f: fixture('hybride_pondere', { x: 99, y: 1 }),
  }
  assert.deepEqual(wholeSelection(mix), { a: 'x', b: 'y' })
  assert.deepEqual(weights(mix.f), { x: 99, y: 1 })
  assert.deepEqual(weights(partial), { a: 17 })
  assert.deepEqual(weights(undefined), {})
})

test('estimation réservée aux hybrides publiés au-dessus de 50 %, bornes préservées', () => {
  const estimate = { solde_net: { min: -3, central: 1, max: 8 } }
  assert.equal(interpolation(fixture('hybride_pondere', { a: 30, b: 20 }, estimate)), null)
  assert.equal(interpolation(fixture('hybride_pondere', { a: 30, b: 21 }, estimate)), estimate)
  assert.equal(interpolation(fixture('hybride_pondere', { a: 30, b: 21 })), null)
  assert.equal(interpolation(fixture('unique', { a: 51 }, estimate)), null)
  for (const row of Object.values(data.positions)) {
    for (const pos of Object.values(row)) assert.equal(interpolation(pos), pos.rattachement_vision_france.chiffrage_interpole)
  }
})

test('boussole sans redistribution, moyenne par thème et exclusions distinctes', () => {
  const hybrid = fixture('hybride_pondere', { a: 10, b: 20, c: 5, d: 30 })
  assert.equal(overlap(partial, partial), 17)
  assert.equal(overlap(hybrid, partial), 10)
  assert.equal(overlap(hybrid, 'b'), 20)
  assert.equal(overlap(hybrid, hybrid), 65)
  assert.equal(overlap('x', 'y'), 0)
  assert.equal(overlap(outside, outside), null)
  assert.equal(overlap(absent, 'b'), null)
  const selection = { t: partial, u: 'a', v: outside, w: absent }
  const other = { t: partial, u: 'a', v: 'a', w: 'a', z: 'a' }
  assert.deepEqual(comparable(selection, other, Object.keys(other)), {
    score: 58.5, count: 2, chosen: 3, missing: 1, undocumented: 1, outside: 1,
  })
  assert.equal(comparable(selection, other, ['v', 'w', 'z']).score, null)
  assert.deepEqual(pairScore([partial, hybrid, fixture('unique', { a: 100 }), absent, outside]),
    { score: 37 / 3, count: 3 })
  assert.deepEqual(pairScore([partial, outside]), { score: null, count: 0 })
})

test('ACP personnelle et points Python identiques sur les dix périmètres, même avec des absences', () => {
  for (const pole of ['', ...poles]) {
    const scope = themes.filter(t => !pole || t.pole === pole)
    for (const only2027 of [false, true]) {
      const points = projection(data, pole, only2027, {})
      if (!data.frames[pole][only2027 ? '2027' : 'all']) {
        assert.deepEqual(points, {})
        assert.equal(programs.length, 0)
        continue
      }
      assert.ok(!points.me)
      const rows = programs.map((p, i) => ['P' + (i + 1), p.selection])
      for (const [actor, cards] of Object.entries(data.positions)) {
        rows.push([actor, Object.fromEntries(Object.entries(cards).filter(([, p]) =>
          !only2027 || p.millesime_source === '2027'))])
      }
      for (const [id, mix] of rows) {
        const count = scope.filter(t => Object.keys(weights(mix[t.id])).length).length
        const { me, ...fixed } = projection(data, pole, only2027, mix)
        assert.deepEqual(fixed, points)
        if (!count) {
          assert.equal(me, undefined)
          assert.equal(points[id], undefined)
          continue
        }
        assert.equal(me.count, count)
        assert.equal(points[id].count, count)
        for (const axis of ['x', 'y']) {
          assert.ok(Math.abs(me[axis] - points[id][axis]) < 1e-10)
          assert.ok(me[axis] >= -1e-10 && me[axis] <= 100 + 1e-10)
        }
      }
      const filtered = { ...data, actors: data.actors.slice(0, 2) }
      assert.deepEqual(projection(filtered, pole, only2027, {}), points)
      assert.deepEqual(projection(data, pole, only2027, { [scope[0].id]: outside }), points)
    }
  }
  assert.deepEqual(projection(data, 'inconnu', false, {}), {})
})

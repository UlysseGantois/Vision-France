import test from 'node:test'
import assert from 'node:assert/strict'
import { changeProgram, initialProgram, isShown, toggleVisible, undoProgram, visibility } from '../src/programState.ts'

test('Les révélations par option et par vue sont indépendantes et réversibles', () => {
  const programme = visibility()
  let themes = toggleVisible(visibility(), 'a')
  assert.equal(isShown(themes, 'a'), true)
  assert.equal(isShown(themes, 'b'), false)
  assert.equal(isShown(programme, 'a'), false)
  themes = toggleVisible(visibility(true), 'a')
  assert.equal(isShown(themes, 'a'), false)
  assert.equal(isShown(themes, 'b'), true)
  assert.equal(isShown(visibility(false), 'b'), false)
})

test('Un mix conserve la source, les minorités et la provenance après annulation', () => {
  const position = {
    acteur_id: 'exemple', millesime_source: 'votes_declaratif',
    rattachement_vision_france: { mode: 'hybride_pondere', hors_spectre_pct: 49,
      ponderation_variantes: [{ variante_id: 'a', poids_pct: 48 }, { variante_id: 'b', poids_pct: 3 }] },
  }
  const base = changeProgram(initialProgram, { one: 'a', two: 'c' }, 'scenario')
  const mixed = changeProgram(base, { ...base.mix, one: position })
  assert.deepEqual(mixed.origins, { two: 'scenario' })
  assert.equal(mixed.mix.two, 'c')
  const changed = changeProgram(mixed, { ...mixed.mix, one: 'b' })
  const restored = undoProgram(changed)
  assert.equal(restored.mix.one, position)
  assert.equal(restored.origins.two, 'scenario')
  assert.deepEqual(undoProgram(mixed).origins, base.origins)
  assert.deepEqual(undoProgram(changeProgram(mixed, {})).mix, mixed.mix)
  assert.equal(undoProgram(restored), restored)
})

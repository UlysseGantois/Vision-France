import assert from 'node:assert/strict'

const culture = 'Culture, tourisme et aménagement'
const votes = /vote ou une déclaration publique/i
const focused = locator => locator.evaluate(el => el === document.activeElement)
const mapEntry = (root, id) => root.locator('[data-id="' + id + '"]')

async function checkWeights(container, position) {
  const { hors_spectre_pct, ponderation_variantes } = position.rattachement_vision_france
  const text = (await container.innerText()).replace(/\s+/g, ' ')
  for (const part of ponderation_variantes) assert(text.includes(part.poids_pct + ' %'), text)
  if (hors_spectre_pct) assert(text.includes(hors_spectre_pct + ' %'), text)
}

async function zoom({ page, viewport, verify }, label) {
  await page.setViewportSize({ width: Math.floor(viewport.width / 2), height: Math.floor(viewport.height / 2) })
  await verify(label + ' · reflow 200 %')
  await page.setViewportSize(viewport)
}

async function checkReader({ active, view, navigate, edition, drugs }) {
  await view('theme/' + drugs.id, '.option-positions')
  const options = active.locator('.theme-options')
  const names = options.locator('.actor-name')
  assert.equal(await names.count(), 0)
  const tree = await options.ariaSnapshot()
  for (const actor of edition.actors) assert(!tree.includes(actor.nom), actor.nom)
  const local = options.getByRole('button', { name: 'Voir les partis proches' })
  await local.first().press('Enter')
  assert.equal(await options.locator('.option-positions > [aria-expanded=true]').count(), 1)
  await options.getByRole('button', { name: 'Tout afficher' }).press('Space')
  await names.first().waitFor()
  await navigate('programme')
  await active.locator('[data-change]').first().waitFor()
  assert.equal(await active.locator('.actor-name').count(), 0, 'Révélation indépendante par vue')
  await active.locator('a[href="#theme/' + drugs.id + '"]').first().click()
  await options.getByRole('button', { name: 'Tout masquer' }).click()
  assert.equal(await names.count(), 0)
}

async function checkMap(ctx) {
  const { page, active, mobile, snapshot, verify, edition, themes, programs, drugs } = ctx
  const map = active.locator('.pano-map')
  await active.getByRole('button', { name: /Carte de proximité/ }).press('Enter')
  const dots = map.locator('.pano-dot')
  await dots.first().waitFor()
  const list = map.locator('.pano-list button')
  assert.equal(await list.count(), edition.actors.length + programs.length + 1)
  assert(await mapEntry(map.locator('.pano-list'), 'me').isDisabled())
  const dot = mapEntry(map.locator('.pano-plot'), 'dlf')
  const ref = mapEntry(map.locator('.pano-list'), 'dlf')
  const dialog = page.locator('dialog[open]')
  const detail = dialog.locator('.pano-difference').filter({ hasText: drugs.title })
  await dot.press('Enter')
  await detail.waitFor()
  assert.equal(await dialog.locator('.pano-difference').count(), themes.length)
  await checkWeights(detail, edition.positions.dlf[drugs.id])
  const contents = await detail.innerText()
  await page.keyboard.press('Escape')
  await dialog.waitFor({ state: 'hidden' })
  assert(await focused(dot))
  await ref.press('Space')
  assert.equal(await detail.innerText(), contents)
  await page.keyboard.press('Escape')
  await dialog.waitFor({ state: 'hidden' })
  assert(await focused(ref))
  const parties = active.locator('.pano-parties')
  const coordinates = await dot.getAttribute('style')
  await parties.locator('summary').click()
  await parties.locator('input').last().uncheck()
  assert.equal(await list.count(), edition.actors.length + programs.length)
  assert.equal(await dot.getAttribute('style'), coordinates)
  await parties.locator('summary').click()
  await verify('Carte filtrée')
  if (mobile) {
    await page.locator('.mode').click()
    await map.locator('.pano-plot').scrollIntoViewIfNeeded()
    await snapshot('08-proximite-sombre')
    await page.locator('.mode').click()
  }
  await zoom(ctx, 'Carte')
  await active.getByRole('button', { name: 'Panorama', exact: true }).click()
  if (!mobile) assert.equal(await active.locator('.pano-grid th[scope=col]').count(), edition.actors.length)
  await active.getByRole('button', { name: 'Réinitialiser', exact: true }).click()
}

async function checkPanorama(ctx) {
  const { page, active, mobile, themes, edition, drugs, snapshot, verify, settle, viewport } = ctx
  const { actors, positions } = edition
  const pano = active.locator('.panorama')
  const grid = pano.locator('.pano-grid')
  const face = pano.locator('.pano-face')
  const selectors = face.locator('select')
  const topic = selectors.nth(2)
  const rows = grid.locator('th[scope=row]')
  const drug = positions.dlf[drugs.id]
  const cell = pano.locator('.pano-cell').filter({ hasText: actors.find(a => a.id === 'dlf').nom }).filter({ hasText: drugs.title })
  const drawer = page.locator('dialog.position-drawer[open]')
  const close = async trigger => {
    await page.keyboard.press('Escape')
    await drawer.waitFor({ state: 'hidden' })
    await settle()
    assert(await focused(trigger), 'Retour à la cellule ouverte')
  }
  if (mobile) {
    await face.waitFor()
    assert.equal(await selectors.count(), 3)
    assert.equal(await grid.count(), 0)
    assert.equal(await topic.locator('option').count(), themes.length)
    await topic.selectOption(themes[14].id)
    assert((await face.locator('h3').innerText()).includes(culture))
    await topic.selectOption(drugs.id)
    await selectors.nth(1).selectOption('lr')
    assert.equal(await selectors.first().locator('option[value=lr]').count(), 0)
    await face.scrollIntoViewIfNeeded()
    await snapshot('07-face-a-face')
  } else {
    await grid.waitFor()
    assert.equal(await rows.count(), themes.length)
    assert.equal(await grid.locator('th[scope=col]').count(), actors.length + 1)
    assert.equal(await grid.locator('.pano-cell').count(), themes.length * actors.length)
    assert.equal(await grid.locator('.pano-cell[tabindex="0"]').count(), 1)
    assert((await rows.allInnerTexts()).some(text => text.includes(culture)))
    await grid.evaluate(el => el.scrollIntoView({ block: 'start' }))
    await snapshot('07-panorama')
    const cells = grid.locator('.pano-cell')
    await cells.first().press('ArrowDown')
    assert(await focused(cells.nth(actors.length)))
    await page.keyboard.press('End')
    assert(await focused(cells.nth(2 * actors.length - 1)))
    await page.keyboard.press('Home')
    await page.keyboard.press('ArrowUp')
    await page.keyboard.press('ArrowRight')
    assert(await focused(cells.nth(1)))
    await page.keyboard.press('End')
    for (let i = 1; i < themes.length; i++) await page.keyboard.press('ArrowDown')
    const last = cells.last()
    assert(await focused(last), 'La dernière ligne et la dernière colonne sont accessibles au clavier')
    const region = pano.locator('.pano-scroll')
    const checkLast = async () => {
      await settle()
      assert(await region.evaluate(scroll => {
        const viewport = scroll.getBoundingClientRect()
        const target = document.activeElement.getBoundingClientRect()
        return scroll.scrollTop > 0 && scroll.scrollLeft > 0 &&
          target.right <= viewport.right + 1 && target.bottom <= viewport.bottom + 1 &&
          target.left >= viewport.left && target.top >= viewport.top
      }), 'Dernière position visible dans le défilement interne de la matrice')
    }
    await checkLast()
    await page.keyboard.press('Enter')
    await drawer.waitFor()
    await close(last)
    await checkLast()
    for (const order of ['low', 'high']) {
      await pano.locator('.pano-tools select').nth(1).selectOption(order)
      const groups = await grid.locator('tbody').evaluateAll(groups => groups.map(group =>
        [...group.querySelectorAll('th[scope=row] small')].map(el => parseFloat(el.innerText.replace(',', '.')))))
      for (const group of groups) {
        const scores = group.filter(Number.isFinite)
        assert.deepEqual(scores, scores.toSorted((a, b) => order === 'low' ? a - b : b - a))
      }
    }
    await pano.getByRole('button', { name: 'Réinitialiser' }).click()
  }
  await checkWeights(cell, drug)
  const outside = cell.locator('.outside')
  const proportion = await outside.evaluate(el => el.getBoundingClientRect().width / el.parentElement.getBoundingClientRect().width)
  assert(Math.abs(proportion - 0.83) < 0.025, 'La trame hors spectre doit occuper 83 %')
  if (!mobile) await page.locator('.mode').click()
  await cell.press('Enter')
  await drawer.waitFor()
  await checkWeights(drawer, drug)
  assert((await drawer.innerText()).includes(drugs.title))
  for (const measure of drug.mesures_phares) {
    assert(await drawer.locator('a[href="' + measure.url_primaire + '"]').count() > 0)
  }
  if (!mobile) await snapshot('08-dlf-drogues-sombre')
  await zoom(ctx, 'Fiche DLF')
  await close(cell)
  if (!mobile) await page.locator('.mode').click()
  const vote = pano.locator('.pano-cell').filter({ hasText: 'Les Républicains' }).filter({ hasText: drugs.title })
  await vote.press('Space')
  const help = drawer.locator('button.vintage-help')
  await page.keyboard.press('Tab')
  assert(await focused(help), 'Le millésime est le premier contrôle après Fermer')
  await drawer.getByText(votes).waitFor()
  await page.keyboard.press('Escape')
  assert(await focused(help))
  assert(await drawer.isVisible())
  if (mobile) await help.tap()
  else await help.hover()
  await drawer.getByText(votes).waitFor()
  await page.keyboard.press('Escape')
  await close(vote)
  await pano.locator('.pano-tools input[type=checkbox]').check()
  assert.match(await vote.innerText(), /Hors filtre/)
  assert.equal(await vote.getAttribute('aria-disabled'), 'true')
  await pano.getByRole('button', { name: 'Réinitialiser' }).click()
  await verify('Panorama · filtres effacés')
  await page.setViewportSize(mobile ? { width: 1440, height: 900 } : { width: 390, height: 844 })
  await (mobile ? grid : face).waitFor()
  await page.setViewportSize(viewport)
  await (mobile ? face : grid).waitFor()
  await zoom(ctx, 'Panorama')
  await checkMap(ctx)
}

async function checkMix(ctx) {
  const { active, page, edition, themes, programs, navigate, drugs, verify } = ctx
  await navigate('programme')
  const dialog = page.locator('dialog[open]')
  const rows = active.locator('.choice-row')
  const row = theme => active.locator('#choix-' + theme.id)
  const compass = active.locator('[data-compass]')
  const result = active.locator('[data-reference=dlf]')
  const names = active.locator('.actor-name')
  const undo = active.getByRole('button', { name: 'Annuler la modification' })
  const preview = active.locator('[data-base=dlf]')
  const summary = active.locator('.programme-strip')
  const choose = async (theme, actor) => {
    const line = row(theme)
    if (!await line.locator('[data-change][aria-expanded=true]').count()) await line.locator('[data-change]').click()
    await line.locator('[data-position="' + actor + '"]').press('Enter')
    await dialog.locator('button.primary').press('Enter')
    await dialog.waitFor({ state: 'hidden' })
    await line.locator('.choice-desc .distribution').waitFor()
    await checkWeights(line.locator('.choice-desc'), edition.positions[actor][theme.id])
  }
  await compass.waitFor()
  assert.equal(await names.count(), 0)
  assert.equal(await active.locator('.compass-result').count(), 0)
  await active.getByRole('button', { name: 'Tout afficher', exact: true }).click()
  assert.equal(await rows.locator('[data-change][aria-expanded=true]').count(), themes.length)
  await active.getByRole('button', { name: 'Tout masquer', exact: true }).click()
  assert.equal(await names.count(), 0)
  await compass.press('Enter')
  await result.waitFor()
  assert.equal(await active.locator('.compass-result').count(), edition.actors.length + programs.length)
  assert.match(await result.innerText(), /Aucun thème comparable/)
  await result.locator('summary').first().press('Escape')
  assert(await focused(compass))
  await choose(drugs, 'dlf')
  assert.equal(await rows.locator('.choice-desc').count(), 1)
  assert.equal(await active.locator('[data-balance]').count(), 0)
  assert.match(await summary.innerText(), /indisponible/i)
  await compass.click()
  assert.equal(await result.locator('[data-overlap]').getAttribute('data-overlap'), '17')
  assert.match(await result.innerText(), /1 comparable.*sur 1 choisi/)
  await result.locator('summary').press('Space')
  assert.match(await result.locator('.compass-theme').innerText(), /17\s*%/)
  const first = await result.innerText()
  await compass.click()
  await compass.click()
  await result.locator('summary').press('Enter')
  assert.equal(await result.innerText(), first)
  await compass.click()
  await verify('Recouvrement à 17 %')
  const cultureTheme = themes.find(t => t.title === culture)
  await choose(cultureTheme, 'renaissance')
  const calculation = row(cultureTheme).locator('.choice-desc details')
  await calculation.locator('summary').click()
  assert.match(await calculation.innerText(), /indisponible/i)
  assert.equal(await active.locator('[data-balance]').count(), 0, 'Seuil de 50 % exclu')
  await undo.click()
  assert.equal(await row(cultureTheme).locator('.choice-desc').count(), 0)
  const industry = themes.find(t => t.id.startsWith('02-'))
  await choose(industry, 'nouvelle-energie')
  const hybrid = row(industry).locator('.choice-desc')
  await hybrid.locator('summary').first().press('Space')
  await hybrid.locator('.model-budget').waitFor()
  // Contrat R1/R2 : nouvelle-energie/02 est un contrôle négatif (aucune interpolation linéaire)
  assert.match(await hybrid.locator('.model-budget').innerText(), /indisponible/i)
  assert.equal(await active.locator('[data-balance]').count(), 0)
  assert.match(await summary.innerText(), /indisponible/i)
  await zoom(ctx, 'Mixage')
  await active.locator('[data-actor-bases]').click()
  await preview.click()
  assert.equal(await dialog.locator('.programme-preview li').count(), themes.length)
  await dialog.getByRole('button', { name: 'Annuler' }).click()
  assert.equal(await rows.locator('.choice-desc').count(), 2)
  await preview.click()
  await dialog.locator('button.primary').click()
  await dialog.waitFor({ state: 'hidden' })
  assert.equal(await rows.locator('.choice-desc').count(), themes.length)
  await checkWeights(row(drugs).locator('.choice-desc'), edition.positions.dlf[drugs.id])
  await undo.click()
  assert.equal(await rows.locator('.choice-desc').count(), 2)
  await row(industry).locator('select').selectOption({ index: 0 })
  await compass.click()
  assert.equal(await result.locator('[data-overlap]').getAttribute('data-overlap'), '17')
  const pole = active.locator('#compass-pole')
  await pole.selectOption(themes.find(t => t.pole !== drugs.pole).pole)
  assert.match(await result.innerText(), /Aucun thème comparable/)
  await pole.selectOption('')
  await navigate('comparaison')
  await active.locator('a[href="#comparaison/partis"]').click()
  await active.getByRole('button', { name: /Carte de proximité/ }).click()
  const self = mapEntry(active.locator('.pano-list'), 'me')
  await self.press('Enter')
  await dialog.locator('select').selectOption('dlf')
  assert.match(await dialog.locator('[role=status]').innerText(), /17(?:,0)?\s*%/)
  await page.keyboard.press('Escape')
}

async function checkFailures({ page, active, view, setFault, drugs, mobile, edition }) {
  const path = '**/data/political.json'
  await view('accueil', '.cover')
  await page.reload()
  await active.locator('.cover').waitFor()
  setFault(true)
  await page.route(path, route => route.fulfill({ status: 503 }), { times: 1 })
  await view('comparaison/partis', '[role=alert]')
  const notice = active.getByRole('alert')
  assert.match(await notice.innerText(), /Données indisponibles/)
  await active.locator('a[href="#comparaison"]').click()
  await active.locator('.compare-load').first().waitFor()
  await active.locator('a[href="#comparaison/partis"]').click()
  setFault(false)
  await page.route(path, async route => {
    const response = await route.fetch()
    const incomplete = await response.json()
    delete incomplete.positions.dlf[drugs.id]
    await route.fulfill({ response, json: incomplete })
  }, { times: 1 })
  await notice.getByRole('button', { name: 'Réessayer' }).click()
  await notice.waitFor()
  assert.equal(await active.locator('.pano-cell').count(), 0)
  await notice.getByRole('button', { name: 'Réessayer' }).click()
  await active.locator('.pano-cell').first().waitFor()

  // Deux cas de présentation absents du corpus. L’interception ne modifie aucun fichier.
  const fallback = 'Source 2022 · non actualisé 2027'
  const fixture = structuredClone(edition)
  const old = fixture.positions.dlf[drugs.id]
  old.millesime_source = '2022_fallback'
  old.mention_fallback = fallback
  old.mesures_phares = [1, 2].map(n => ({
    intitule: 'Cas de test ' + n, source: 'Pièce fictive de recette', date_source: '2022-01-01',
    url_primaire: 'https://example.invalid/' + n, statut_chiffrage: 'non_chiffre',
  }))
  for (const empty of Object.values(fixture.positions.horizons)) {
    empty.millesime_source = null
    empty.mesures_phares = []
    empty.statut_qualification = 'indeterminee'
    empty.rattachement_vision_france = {
      mode: 'non_documente', degre_proximite: 'non_documente',
      hors_spectre_pct: null, hors_spectre_etabli_pct: null,
      indetermine_pct: null, reoriente_inter_themes_pct: null,
      transfert_budgetaire: {
        statut: 'indetermine', mecanismes_couverts: [],
        perimetre_identique: null, financements_documentes: null,
        calibrage_comparable: null, table_externe_reconciliee: null,
        justification: 'Pièce fictive non documentée.',
      },
      ponderation_variantes: [], chiffrage_interpole: null, convergences: [],
      divergences_et_hors_spectre: [], angles_morts: ['Pièce absente'],
    }
  }
  await page.route(path, route => route.fulfill({ json: fixture }), { times: 1 })
  await page.reload()
  const pano = active.locator('.panorama')
  await pano.waitFor()
  if (mobile) await pano.locator('.pano-face select').nth(2).selectOption(drugs.id)
  const cell = actor => pano.locator('.pano-cell[data-cell="' + actor + '/' + drugs.id + '"]')
  const drawer = page.locator('dialog.position-drawer[open]')
  await cell('dlf').getByText(fallback).waitFor()
  assert((await cell('dlf').ariaSnapshot()).includes(fallback))
  await cell('dlf').press('Enter')
  assert((await drawer.innerText()).includes(fallback))
  assert.equal(await drawer.locator('.position-measure').count(), old.mesures_phares.length)
  await page.keyboard.press('Escape')
  await cell('horizons').press('Enter')
  assert.match(await drawer.innerText(), /Non documenté · Part inconnue/)
  assert.equal(await drawer.locator('.position-measure,button.primary').count(), 0)
  await page.keyboard.press('Escape')
  await pano.locator('.pano-tools input[type=checkbox]').check()
  assert.match(await pano.locator('.pano-cell').filter({ hasText: 'Debout la France' })
    .filter({ hasText: drugs.title }).innerText(), /Hors filtre/)
  if (mobile) await pano.locator('.pano-face select').first().selectOption('rn')
  else {
    const parties = pano.locator('.pano-parties')
    await parties.locator('summary').click()
    const checks = parties.locator('input')
    for (const [i, actor] of edition.actors.entries()) {
      if (!['rn', 'horizons'].includes(actor.id)) await checks.nth(i).uncheck()
    }
    assert.equal(await parties.locator('input:disabled').count(), 2)
    await parties.locator('summary').click()
  }
  await pano.getByRole('button', { name: 'Effacer les filtres' }).click()
  assert(!await pano.locator('.pano-tools input[type=checkbox]').isChecked())
  await pano.getByRole('button', { name: 'Réinitialiser' }).click()
  await active.locator('a[href="#comparaison"]').click()
  await active.locator('.compare-load').first().waitFor()
}

export async function inspectPolitics(context) {
  const { active, themes, view } = context
  const drugs = themes.find(t => t.id.startsWith('11-'))
  const ctx = { ...context, drugs }
  await checkReader(ctx)
  await view('comparaison', '.comparison-tabs')
  await active.locator('.comparison-tabs a').first().press('ArrowLeft')
  const tab = active.locator('a[href="#comparaison/partis"]')
  assert(await focused(tab))
  await tab.press('Enter')
  await active.locator('.panorama').waitFor()
  await checkPanorama(ctx)
  await checkMix(ctx)
  await checkFailures(ctx)
}

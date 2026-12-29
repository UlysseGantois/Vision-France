import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFile, rename, writeFile } from 'node:fs/promises'
import { createRequire } from 'node:module'
import { tmpdir } from 'node:os'
import { join } from 'node:path'

const requireWeb = createRequire(new URL('../web/package.json', import.meta.url))
const { chromium } = requireWeb('playwright')
const pilote = new URL('../synthese/v3/pilote/europe31a/', import.meta.url)
const documentUrl = new URL('demonstrateur-cloture.html', pilote)
const empreinte = async () => createHash('sha256').update(await readFile(documentUrl)).digest('hex')

async function parcours(browser, width, height) {
  const page = await browser.newPage({
    viewport: { width, height }, hasTouch: width < 600, locale: 'fr-FR',
    offline: true, serviceWorkers: 'block', reducedMotion: 'reduce',
  })
  page.setDefaultTimeout(4000)
  const erreurs = []
  page.on('pageerror', error => erreurs.push(error.message))
  page.on('console', message => {
    if (message.type() === 'error') erreurs.push(message.text())
  })
  await page.route('**/*', route => {
    if (route.request().url() === documentUrl.href) return route.continue()
    erreurs.push(route.request().url())
    return route.abort()
  })
  const etats = []
  async function verifier(etat) {
    const largeur = await page.evaluate(() => document.documentElement.scrollWidth)
    assert.ok(largeur <= width, `${etat} occupe ${largeur} px sur ${width} px`)
    assert.deepEqual(erreurs, [], etat)
    etats.push(etat)
  }

  // Parcourir réellement l'ordre de tabulation, y compris au retour d'un dialogue.
  async function activer(cible, touche = 'Enter') {
    await cible.waitFor({ state: 'visible' })
    const limite = 350
    for (let i = 0; i < limite; i++) {
      if (await cible.evaluate(el => el === document.activeElement)) {
        await page.keyboard.press(touche)
        return
      }
      await page.keyboard.press('Tab')
    }
    assert.fail(`Commande inaccessible par tabulation à ${width} px : ${cible}`)
  }

  async function source(bouton, fermeture) {
    await activer(bouton)
    const dialogue = page.getByRole('dialog')
    await dialogue.waitFor({ state: 'visible' })
    assert.ok(await dialogue.locator('a[href^="https://"]:visible').count())
    await verifier('Sources de ' + await bouton.innerText())
    if (fermeture === 'Escape') await page.keyboard.press('Escape')
    else await activer(dialogue.getByRole('button', { name: 'Fermer' }))
    await dialogue.waitFor({ state: 'hidden' })
    assert.ok(await bouton.evaluate(el => el === document.activeElement), 'Retour au déclencheur')
  }

  await page.goto(documentUrl.href)
  const cases = page.locator('#cards input[type=checkbox]')
  await verifier('Ouverture')
  assert.equal(await cases.count(), 7)
  assert.equal(await page.locator('input:checked').count(), 0)
  assert.equal(await page.locator('#visions article').count(), 4)
  assert.equal(await page.locator('#paths article').count(), 3)
  assert.equal(await page.locator('#decisions article').count(), 5)
  const conduites = await page.locator('#paths h3').allInnerTexts()
  for (const i of [0, 1]) {
    await activer(page.locator(`[data-scene="${i}"]`))
    assert.deepEqual((await page.locator('#choices h3').allInnerTexts()).sort(), [...conduites].sort())
    await verifier('Trois conduites · ' + await page.locator('#story h2').innerText())
  }
  await activer(page.locator('[data-scene="0"]'))
  const objection = page.locator('#choices details summary').first()
  await activer(objection)
  assert.ok(await objection.evaluate(el => el.parentElement.open && el.parentElement.innerText.length > el.innerText.length))
  await verifier('Objection')
  await activer(objection)
  assert.ok(await objection.evaluate(el => !el.parentElement.open))
  await source(page.locator('#choices button.refs').first(), 'Escape')
  await source(page.locator('#law button.refs').first(), 'Fermer')
  await activer(page.locator('a[href="#inventaire"]').first())
  assert.equal(new URL(page.url()).hash, '#inventaire')
  assert.ok(await page.locator('#inventaire').evaluate(el => el.contains(document.activeElement)))
  assert.equal(await page.getByRole('checkbox', { name: /^Comparer / }).count(), 7)
  await verifier('Inventaire')
  const inconnues = page.locator('#unknown summary')
  await activer(inconnues)
  assert.ok(await inconnues.evaluate(el => el.parentElement.open))
  await verifier('Inconnues et situations non examinées')
  await activer(inconnues)

  const resultats = page.locator('#results article')
  const comparaisons = []
  for (const indices of [[0, 1], [2, 3, 4], [4, 5], [4, 5, 6], [0, 1, 2, 3, 4, 5, 6]]) {
    assert.equal(await page.locator('#cards input:checked').count(), 0)
    for (const indice of indices) await activer(cases.nth(indice), 'Space')
    assert.equal(await page.locator('#cards input:checked').count(), indices.length)
    await activer(page.locator('#compare'))
    assert.equal(new URL(page.url()).hash, '#comparaison')
    assert.ok(await page.locator('#comparaison').evaluate(el => el.contains(document.activeElement)))
    assert.equal(await resultats.count(), indices.length * (indices.length - 1) / 2)
    for (const paire of await resultats.all()) {
      assert.equal(await paire.locator('dt').count(), 4)
      const reponses = await paire.locator('dd:visible').allInnerTexts()
      assert.equal(reponses.length, 4)
      assert.ok(reponses.every(texte => texte.trim()))
    }
    const noms = await page.locator('#cards input:checked').evaluateAll(elements =>
      elements.map(el => el.labels[0].innerText.trim()))
    comparaisons.push({ options: noms, paires: await resultats.count() })
    await verifier('Comparaison de ' + indices.length + ' options')
    await activer(page.getByRole('link', { name: 'Modifier la sélection' }))
    assert.equal(await page.locator('#cards input:checked').count(), indices.length)
    await activer(page.locator('#clear'))
    assert.equal(await resultats.count(), 0)
  }

  await activer(page.getByRole('link', { name: 'Consulter les preuves' }))
  assert.equal(new URL(page.url()).hash, '#preuves')
  const piece = page.locator('#records details').first()
  await activer(piece.locator('summary'))
  assert.ok(await piece.locator('p:visible').count())
  await verifier('Preuves de la première option')
  await activer(piece.locator('summary'))

  const cas = page.locator('#law')
  const inversion = page.locator('#reverse')
  const autre = page.locator('#other')
  for (const indice of [1, 2, 0]) {
    const commande = page.locator(`[data-scene="${indice}"]`)
    const avant = await cas.innerText()
    await activer(commande)
    assert.notEqual(await cas.innerText(), avant)
    await verifier(await commande.innerText())
    assert.ok(await autre.isHidden())
    await activer(inversion)
    assert.equal(await inversion.getAttribute('aria-pressed'), 'true')
    assert.ok(await autre.isVisible() && (await autre.innerText()).trim())
    await verifier('Inversion de ' + await commande.innerText())
    await activer(inversion)
    assert.equal(await inversion.getAttribute('aria-pressed'), 'false')
    assert.ok(await autre.isHidden())
  }
  for (const [indice, lien] of (await page.locator('#shortcuts a').all()).entries()) {
    await activer(lien)
    assert.equal(new URL(page.url()).hash, '#vision-' + indice)
    assert.equal(await page.evaluate(() => document.activeElement.id), 'vision-' + indice)
    await verifier('Accès direct à ' + await lien.innerText())
  }
  for (const i of [0, 1, 2]) {
    const lien = page.locator(`[data-case="${i}"]`)
    if (width === 390) await lien.tap()
    else await activer(lien)
    assert.equal(await page.locator('[data-scene][aria-pressed=true]').getAttribute('data-scene'), String(i))
    await verifier('Accès au cas ' + await lien.innerText())
  }
  await page.reload()
  assert.equal(await page.locator('input:checked').count(), 0)
  await verifier('Rechargement')
  if (width !== 320) {
    const path = join(tmpdir(), `v31-cloture-europe-${width}.png`)
    await page.evaluate(() => window.scrollTo({top:0, behavior:'instant'}))
    assert.ok((await page.locator('header strong').boundingBox()).y >= 0)
    await page.screenshot({ path, animations: 'disabled' })
    console.log(path)
  }
  await page.close()
  return { width, height, etats, comparaisons, erreurs }
}

const sha256 = await empreinte()
const browser = await chromium.launch({ channel: process.env.PW_CHANNEL || (process.platform === 'win32' ? 'msedge' : undefined) })
try {
  const ecrans = []
  for (const [width, height] of [[320, 740], [390, 844], [1440, 900]]) {
    ecrans.push(await parcours(browser, width, height))
  }
  assert.equal(await empreinte(), sha256, 'Démonstrateur modifié pendant la recette')
  const rapport = {
    fichier: 'demonstrateur-cloture.html', sha256, navigateur: browser.version(),
    playwright: requireWeb('playwright/package.json').version,
    methode: 'Fichier local autonome, réseau coupé, Tabulation, Entrée, Espace et Échap. Largeur de page contrôlée à chaque état listé.',
    comprehension_humaine: 'Non évaluée', ecrans,
  }
  const temporaire = new URL(`recette-cloture.json.${process.pid}.tmp`, pilote)
  await writeFile(temporaire, JSON.stringify(rapport, null, 2) + '\n')
  assert.deepEqual(JSON.parse(await readFile(temporaire, 'utf8')), rapport)
  await rename(temporaire, new URL('recette-cloture.json', pilote))
} finally {
  await browser.close()
}

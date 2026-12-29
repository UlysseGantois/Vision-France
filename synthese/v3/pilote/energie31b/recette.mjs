import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFile, rename, writeFile } from 'node:fs/promises'
import { createRequire } from 'node:module'

const web = createRequire(new URL('../../../../web/package.json', import.meta.url))
const { chromium } = web('playwright')
const fichier = nom => new URL(nom, import.meta.url)
const html = fichier('demonstrateur.html')
const source = fichier('../../../../themes/01-energie-climat/manifest.json')
const empreinte = async url => createHash('sha256').update(await readFile(url)).digest('hex')
const variantes = JSON.parse(await readFile(source, 'utf8')).variantes

async function parcours(browser, width, height) {
  const mobile = width < 600
  const page = await browser.newPage({
    viewport: { width, height }, isMobile: mobile, hasTouch: mobile, locale: 'fr-FR',
    offline: true, serviceWorkers: 'block', reducedMotion: 'reduce',
  })
  page.setDefaultTimeout(4000)
  const erreurs = []
  const etats = []
  page.on('pageerror', e => erreurs.push(e.message))
  page.on('console', m => { if (m.type() === 'error') erreurs.push(m.text()) })
  await page.route('**/*', route => {
    if (route.request().url() === html.href) return route.continue()
    erreurs.push(route.request().url())
    return route.abort()
  })
  async function verifier(nom) {
    const largeur = await page.evaluate(() => document.documentElement.scrollWidth)
    assert.ok(largeur <= width, nom + ' déborde à ' + largeur)
    assert.deepEqual(erreurs, [], nom)
    etats.push(nom)
  }
  async function clavier(cible, touche = 'Enter') {
    for (let n = 0; n < 60; n++) {
      if (await cible.evaluate(el => el === document.activeElement)) {
        assert.ok(await cible.evaluate(el => getComputedStyle(el).outlineWidth !== '0px'))
        await page.keyboard.press(touche)
        return
      }
      await page.keyboard.press('Tab')
    }
    assert.fail('Cible inaccessible au clavier ' + cible)
  }
  async function ouvrir(cible) {
    await clavier(cible)
    assert.ok(await cible.evaluate(el => el.parentElement.open))
    await verifier(await cible.innerText())
    await clavier(cible, 'Space')
    assert.ok(await cible.evaluate(el => !el.parentElement.open))
  }
  await page.goto(html.href)
  await verifier('Ouverture')
  await clavier(page.locator('.skip'))
  assert.equal(await page.evaluate(() => document.activeElement.id), 'barrage')
  const cases = page.getByRole('checkbox')
  assert.equal(await cases.count(), 4)
  assert.equal(await page.locator(':checked').count(), 0)
  for (const commande of await page.locator('nav a, summary, label, button:visible, .link').all()) {
    const taille = await commande.boundingBox()
    assert.ok(taille.height >= 44 && taille.width >= 44, await commande.innerText())
  }
  for (const resume of await page.locator('#barrage summary').all()) await ouvrir(resume)
  await clavier(page.locator('#barrage a[href="#methode"]'))
  assert.equal(await page.evaluate(() => document.activeElement.id), 'methode')
  await verifier('Source des hypothèses')
  await clavier(page.locator('footer a'))
  await clavier(page.locator('#barrage a[href="#inventaire"]'))
  assert.equal(await page.evaluate(() => document.activeElement.id), 'inventaire')
  await verifier('Inventaire')
  const dialogue = page.getByRole('dialog')
  for (const [i, vision] of variantes.entries()) {
    const fiche = page.locator('#visions article').nth(i)
    assert.equal(await fiche.getAttribute('id'), vision.id)
    assert.equal(await fiche.locator('h3').innerText(), vision.nom)
    assert.match(await fiche.innerText(), /qui cède/)
    await ouvrir(fiche.locator('summary'))
    const bouton = fiche.getByRole('button')
    await clavier(bouton)
    await dialogue.waitFor()
    const contenu = await dialogue.innerText()
    for (const extrait of [vision.id, vision.vision_directrice, ...vision.mecanismes_concrets.flatMap(m => [m.nom, m.description]), ...vision.arbitrages_et_perdants]) {
      assert.ok(contenu.includes(extrait), extrait)
    }
    assert.ok(await dialogue.evaluate(el => el.scrollWidth <= el.clientWidth))
    await verifier(vision.nom)
    if (i % 2) await clavier(dialogue.getByRole('button'))
    else await page.keyboard.press('Escape')
    assert.ok(await bouton.evaluate(el => el === document.activeElement))
    await clavier(cases.nth(i), 'Space')
    assert.equal(await page.locator('#relations strong').count(), i * (i + 1) / 2)
    await verifier('Comparaison de ' + (i + 1) + ' visions')
  }
  assert.match(await page.locator('#relations').innerText(), /incompatibles/)
  assert.match(await page.locator('#compatibilite').innerText(), /ensembles complets réconciliés/)
  await clavier(page.locator('#compatibilite a'))
  for (const cible of await cases.all()) await clavier(cible, 'Space')
  assert.equal(await page.locator(':checked').count(), 0)
  await verifier('Retour sans sélection')
  for (const resume of await page.locator('#carburant summary').all()) await ouvrir(resume)
  assert.match(await page.locator('#carburant').innerText(), /Priorité indéterminée/)
  await clavier(page.locator('#carburant a'))
  if (mobile) {
    await page.locator('#visions button').first().tap()
    await dialogue.waitFor()
    await dialogue.getByRole('button').tap()
    await page.locator('#visions label').last().tap()
    assert.ok(await cases.last().isChecked())
    await page.locator('nav a[href="#carburant"]').tap()
    assert.equal(new URL(page.url()).hash, '#carburant')
    await page.locator('#carburant summary').last().tap()
    assert.match(await page.locator('#carburant').innerText(), /0 et 80 litres/)
    await verifier('Tactile · lecture, fermeture, sélection et changement de cas')
  }
  for (const vision of variantes) {
    await page.goto(html.href + '#' + vision.id)
    assert.ok(await page.locator('#' + vision.id).evaluate(el => el.getBoundingClientRect().top < innerHeight))
    await verifier('Accès direct · ' + vision.nom)
  }
  await page.reload()
  assert.equal(await page.locator(':checked').count(), 0)
  await verifier('Rechargement sans sélection')
  await page.close()
  return { width, height, mobile, etats, erreurs }
}

const fichiers = ['demonstrateur.html', 'recette.mjs', 'cas.txt', '../../../../themes/01-energie-climat/manifest.json']
const empreintes = async () => Object.fromEntries(await Promise.all(fichiers.map(async nom => [nom, await empreinte(fichier(nom))])))
const sha256 = await empreintes()
const browser = await chromium.launch({ channel: process.env.PW_CHANNEL || (process.platform === 'win32' ? 'msedge' : undefined) })
try {
  const ecrans = []
  for (const dimensions of [[320,740], [390,844], [1440,900]]) {
    ecrans.push(await parcours(browser, ...dimensions))
  }
  assert.deepEqual(await empreintes(), sha256)
  const preuve = {
    sha256, navigateur: browser.version(), playwright: web('playwright/package.json').version,
    methode: 'Hors ligne. Tabulation, Entrée, Espace, Échap et retour du focus. Toucher émulé aux deux largeurs mobiles. Contrôle du débordement horizontal et confrontation des quatre textes au manifeste.',
    comprehension_humaine: 'Non évaluée', ecrans,
  }
  const tmp = fichier('recette.json.' + process.pid + '.tmp')
  await writeFile(tmp, JSON.stringify(preuve, null, 2) + '\n')
  assert.deepEqual(JSON.parse(await readFile(tmp, 'utf8')), preuve)
  await rename(tmp, fichier('recette.json'))
  console.log(ecrans.map(e => [e.width, e.etats.length]))
} finally {
  await browser.close()
}

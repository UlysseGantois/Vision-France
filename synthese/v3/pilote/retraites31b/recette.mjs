import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFile, rename, writeFile } from 'node:fs/promises'
import { createRequire } from 'node:module'

const web = createRequire(new URL('../../../../web/package.json', import.meta.url))
const { chromium } = web('playwright')
const local = nom => new URL(nom, import.meta.url)
const documentUrl = local('demonstrateur.html')
const empreinte = async nom => createHash('sha256').update(await readFile(local(nom))).digest('hex')

async function parcours(browser, width, height) {
  const tactile = width === 390
  const page = await browser.newPage({
    viewport: { width, height }, hasTouch: tactile, isMobile: tactile,
    locale: 'fr-FR', offline: true, serviceWorkers: 'block', reducedMotion: 'reduce',
    colorScheme: width === 320 ? 'dark' : 'light',
  })
  page.setDefaultTimeout(20000)
  const erreurs = []
  const etats = []
  page.on('pageerror', err => erreurs.push(err.message))
  page.on('console', msg => {
    if (msg.type() === 'error') erreurs.push(msg.text())
  })
  await page.route('**/*', route => {
    if ([documentUrl.href, local('conception.md').href].includes(route.request().url().split('#')[0])) return route.continue()
    erreurs.push(route.request().url())
    return route.abort()
  })
  const focus = cible => cible.evaluate(el => document.activeElement === el)
  async function attendreDestination(cible) {
    const href = await cible.getAttribute('href')
    if (href?.startsWith('#')) {
      await page.waitForFunction(hash => location.hash === hash &&
        document.activeElement === document.getElementById(hash.slice(1)), href, {timeout: 3000})
        .catch(async err => {console.error(width,href,await page.evaluate(()=>[location.hash,document.activeElement.id,document.activeElement.tagName])); throw err})
    }
  }
  async function activer(cible, touche = 'Enter') {
    if (tactile) {
      await cible.tap()
      return attendreDestination(cible)
    }
    for (let i = 0; i < 80; i++) {
      if (await focus(cible)) {
        assert.ok(await cible.evaluate(el => parseFloat(getComputedStyle(el).outlineWidth) >= 2))
        await page.keyboard.press(touche)
        return attendreDestination(cible)
      }
      await page.keyboard.press('Tab')
    }
    assert.fail('Cible inaccessible par Tab ' + cible)
  }
  async function verifier(etat) {
    const largeur = await page.evaluate(() => document.documentElement.scrollWidth)
    assert.ok(largeur <= width, etat + ' déborde à ' + width)
    assert.deepEqual(erreurs, [], etat)
    etats.push(etat)
  }
  await page.goto(documentUrl.href)
  const cases = page.getByRole('checkbox')
  const selection = page.locator('input:checked')
  const scenes = page.locator('#situations button')
  const paires = page.locator('#paires article')
  assert.equal(await selection.count(), 0)
  assert.equal(await page.locator('[aria-pressed=true]').count(), 0)
  assert.equal(await page.getByRole('heading', { level: 1 }).count(), 1)
  assert.match(await page.locator('main > p').first().innerText(), /99 pour un seuil envisagé de 100/)
  assert.equal(await page.locator('a,button,label').evaluateAll(elements =>
    elements.filter(el => el.offsetHeight < 44 || el.offsetWidth < 44).length), 0)
  await verifier('Ouverture sans choix')
  if (!tactile) {
    await page.keyboard.press('Tab')
    assert.ok(await focus(page.locator('.saut')))
    await page.keyboard.press('Enter')
    assert.ok(await focus(page.locator('#cas')))
  }
  const preuves = [
    ['moyenne', 'ménage', '1, 0 et 0'],
    ['60 + 39', 'une seule fois', 'recours', 'trimestre manque', 'seconde fois'],
    ['62 ans', 'dérogation commune', 'laisse 99'],
    ['échec du reclassement', 'ce seul motif', 'refus contestable'],
    ['dernière place', 'deux places', 'attendant'],
    ['priorité durable', 'refusé', 'droits ouverts', 'réserve'],
  ]
  assert.equal(await scenes.count(), preuves.length)
  for (const [i, mots] of preuves.entries()) {
    await activer(scenes.nth(i), i % 2 ? 'Space' : 'Enter')
    assert.equal(await page.locator('[aria-pressed=true]').count(), 1)
    assert.equal(await scenes.nth(i).getAttribute('aria-pressed'), 'true')
    const texte = await page.locator('#lecture').innerText()
    for (const mot of mots) assert.ok(texte.includes(mot), mot)
    await verifier(await page.locator('#lecture h3').innerText())
  }
  await activer(page.locator('a[href="#inventaire"]').nth(1))
  assert.ok(await focus(page.locator('#inventaire')))
  assert.equal(await page.locator('#visions article').count(), 4)
  assert.equal(await page.locator('#entrees a').count(), 4)
  for (const lien of await page.locator('#entrees a').all()) {
    const ancre = await lien.getAttribute('href')
    const vision = page.locator(ancre)
    await activer(lien)
    assert.ok(await focus(vision))
    assert.equal(await vision.locator('h3').innerText(), await lien.innerText())
    assert.ok((await vision.locator('p strong').first().innerText()).length > 45)
    assert.match(await vision.innerText(), /Conditions/)
    await verifier(await lien.innerText())
    const source = vision.getByRole('link')
    assert.equal(new URL(await source.getAttribute('href'), documentUrl).pathname, local('conception.md').pathname)
    await Promise.all([Promise.race([
      page.waitForEvent('download').then(async fichier => {
        assert.equal(await empreinte('conception.md'), createHash('sha256').update(await readFile(await fichier.path())).digest('hex'))
      }),
      page.waitForURL(/conception\.md/).then(() => page.goBack()),
    ]), activer(source)])
    await activer(page.locator('#visions + a'))
    assert.ok(await focus(page.locator('#inventaire')))
  }
  assert.equal(await cases.count(), 4)
  await activer(page.locator('#comparer'))
  assert.ok(await focus(cases.first()))
  assert.equal(await paires.count(), 0)
  for (const indices of [[1, 2], [0, 1, 2, 3]]) {
    for (const i of indices) await activer(cases.nth(i), 'Space')
    await activer(page.locator('#comparer'))
    assert.ok(await focus(page.locator('#conditions')))
    assert.equal(await paires.count(), indices.length * (indices.length-1) / 2)
    assert.match(await page.locator('#paires').innerText(), /Conflit de calendrier/)
    for (const paire of await paires.all()) assert.ok((await paire.locator('p').innerText()).length > 90)
    await verifier('Comparaison de ' + indices.length + ' visions')
    await activer(page.locator('#effacer'))
    assert.equal(await selection.count(), 0)
    assert.equal(await paires.count(), 0)
  }
  await activer(page.locator('a[href="#methode"]').first())
  assert.ok(await focus(page.locator('#methode')))
  for (const lien of await page.locator('footer a:not([href^="#"])').all()) {
    await readFile(new URL(await lien.getAttribute('href'), documentUrl))
  }
  await verifier('Méthode et pièces locales')
  await page.close()
  return { width, height, interaction: tactile ? 'tactile' : 'clavier', etats, erreurs }
}

const fichiers = ['demonstrateur.html', 'recette.mjs']
const hashes = async () => Promise.all(fichiers.map(empreinte))
const avant = await hashes()
const browser = await chromium.launch({ channel: process.env.PW_CHANNEL || (process.platform === 'win32' ? 'msedge' : undefined) })
try {
  const ecrans = []
  for (const [width, height] of [[320, 740], [390, 844], [1440, 900]]) {
    ecrans.push(await parcours(browser, width, height))
  }
  assert.deepEqual(await hashes(), avant)
  const rapport = {
    sha256: Object.fromEntries(fichiers.map((nom, i) => [nom, avant[i]])),
    navigateur: browser.version(), playwright: web('playwright/package.json').version,
    methode: 'Fichier local hors ligne. Tabulation, Entrée et Espace à 320 et 1440 px, toucher émulé à 390 px. Focus, cibles, débordements, pièces, quatre entrées, six cas, comparaison et effacement.',
    comprehension_humaine: 'Non évaluée', ecrans,
  }
  const temporaire = local('recette.json.' + process.pid + '.tmp')
  await writeFile(temporaire, JSON.stringify(rapport, null, 2) + '\n')
  assert.deepEqual(JSON.parse(await readFile(temporaire, 'utf8')), rapport)
  await rename(temporaire, local('recette.json'))
} finally {
  await browser.close()
}

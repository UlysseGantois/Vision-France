import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { fileURLToPath } from 'node:url'
import { resolve } from 'node:path'
import assert from 'node:assert/strict'
import { inspectPolitics } from './qa-political.mjs'

const directory = fileURLToPath(new URL('../dist/qa/', import.meta.url))
const sizes = { desktop: { width: 1440, height: 900 }, mobile: { width: 390, height: 844 } }
const json = async path => JSON.parse(await readFile(new URL(path, import.meta.url), 'utf8'))
const percent = n => n.toLocaleString('fr-FR', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + ' %'
const normalize = text => text.replace(/\s+/g, ' ').replaceAll('−', '-').trim()

export async function inspect(browser, url, prepare = null) {
  await mkdir(directory, { recursive: true })
  const { programs, themes, references } = await json('../src/generated/catalog.json')
  const comparison = await json('../public/data/comparison.json')
  assert.equal(programs.length, 4)
  const results = { preview: prepare ? 'local hors Vite' : 'vite preview', consoleErrors: [], pageErrors: [], failedAssets: [], overflow: [], captures: [] }
  for (const [size, viewport] of Object.entries(sizes).toReversed()) {
    const mobile = size === 'mobile'
    const page = await browser.newPage({ viewport, locale: 'fr-FR', reducedMotion: 'reduce', hasTouch: mobile })
    page.setDefaultTimeout(10000)
    if (prepare) await prepare(page)
    let fault = false
    page.on('console', msg => {
      if (msg.type() === 'error' && !(fault && msg.text().includes('503'))) results.consoleErrors.push(msg.text())
    })
    page.on('pageerror', err => results.pageErrors.push(err.message))
    page.on('requestfailed', req => {
      if (req.failure()?.errorText !== 'net::ERR_ABORTED') results.failedAssets.push([req.url(), req.failure()?.errorText])
    })
    page.on('response', r => {
      if (r.status() >= 400 && !(fault && r.status() === 503 && /\/(relations|political)\.json$/.test(r.url())))
        results.failedAssets.push([r.url(), r.status()])
    })
    const active = page.locator('[data-active=true]:visible')
    const nav = page.locator('#navigation')
    const button = name => active.getByRole('button', { name }).first()
    const dialog = page.locator('dialog[open]')
    const settle = () => page.evaluate(async () => {
      await document.fonts.ready
      await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)))
    })
    const verify = async label => {
      await settle()
      const issues = await page.evaluate(() => {
        const bad = []
        if (document.documentElement.scrollWidth > innerWidth + 1) bad.push('page')
        for (const el of document.querySelectorAll('h1,h2,h3,button,.badge,.topic-row,.theme-facts strong')) {
          if (el.clientWidth && el.scrollWidth > el.clientWidth + 2 && !el.closest('.table-scroll,.sr-only'))
            bad.push(el.textContent.trim().slice(0, 70))
        }
        return bad
      })
      if (issues.length) results.overflow.push([size, label, issues])
      if (await dialog.count()) assert.equal(await active.locator('h1:visible').count(), 1, label)
      else assert.equal(await page.getByRole('heading', { level: 1 }).count(), 1, label)
    }
    const snapshot = async label => {
      await verify(label)
      const filename = size + '-' + label + '.png'
      await page.screenshot({ path: resolve(directory, filename), animations: 'disabled' })
      results.captures.push(filename)
    }
    const view = async (route, selector) => {
      await page.goto(url + '#' + route)
      await active.locator(selector).first().waitFor()
    }
    const navigate = async id => {
      if (mobile) await page.locator('.menu').click()
      await nav.locator('a[href="#' + id + '"]').click()
    }
    const confirmPreset = async preset => {
      await dialog.locator('button.primary').click()
      await dialog.waitFor({ state: 'hidden' })
      assert.equal(Number(await active.locator('[data-balance]').getAttribute('data-balance')), preset.budget.solde_net.central)
      for (const [kind, expected] of Object.entries(preset.expectedAlerts)) {
        const control = active.locator('[data-kind="' + kind + '"]')
        if (kind !== 'conflit') await control.click()
        assert.equal(await control.locator('b').textContent(), String(expected))
        if (kind !== 'conflit') await control.click()
      }
    }
    try {
      await page.goto(url)
      await active.locator('.cover').waitFor()
      assert.equal(new URL(page.url()).hash, '#accueil')
      if (!prepare) {
        const script = await page.locator('script[type="module"][src]').first().getAttribute('src')
        assert.match(script, /assets\/[^/]+\.js$/, 'Le script doit appartenir au bundle Vite')
        results.bundle = script
      }
      assert.equal(await nav.locator('a').count(), 5)
      assert.equal(await nav.locator('[aria-current=page]').getAttribute('href'), '#accueil')
      assert.equal(await active.locator('.doors strong').count(), 3)
      assert((await active.locator('.trust').innerText()).includes(themes.length + ' thèmes'))
      assert((await active.locator('.trust').innerText()).includes(themes.flatMap(t => t.options).length + ' options'))
      assert.equal(await active.locator('svg,canvas,table,.badge').count(), 0)
      for (const link of await active.locator('.doors strong').all()) {
        const box = await link.boundingBox()
        assert(box && box.y + box.height <= viewport.height, 'Portes visibles dès l’arrivée')
      }
      await snapshot('01-accueil')
      await page.locator('.mode').focus()
      await page.keyboard.press('Space')
      assert.equal(await page.locator('html').getAttribute('data-mode'), 'dark')
      await snapshot('01-sombre')
      await page.reload()
      await active.locator('.cover').waitFor()
      assert.equal(await page.locator('html').getAttribute('data-mode'), 'dark')
      await page.locator('.mode').click()
      if (mobile) {
        await page.locator('.menu').focus()
        await page.keyboard.press('Enter')
        await page.keyboard.press('Tab')
        assert(await nav.locator('a').first().evaluate(el => el === document.activeElement))
        await page.keyboard.press('Escape')
        assert(await page.locator('.menu').evaluate(el => el === document.activeElement))
        assert.equal(await page.locator('.menu').getAttribute('aria-expanded'), 'false')
      }
      const door = active.locator('.doors a[href="#themes"]')
      await door.focus()
      await page.keyboard.press('Enter')
      await active.locator('.theme-index').waitFor()
      await page.goBack()
      await door.waitFor()
      assert(await door.evaluate(el => el === document.activeElement), 'Retour à la porte utilisée')
      await page.goForward()
      const search = active.getByRole('searchbox')
      await search.waitFor()
      assert.equal(await active.locator('.theme-index a[href^="#theme/"]').count(), themes.length)
      await search.fill('xxyyzz')
      assert.equal(await active.locator('.theme-index a[href^="#theme/"]').count(), 0)
      await button(/Effacer les filtres/).click()
      await search.fill('Se loger')
      const housing = themes.find(t => t.id.startsWith('05-'))
      const row = active.locator('.theme-index a[href="#theme/' + housing.id + '"]')
      await row.click()
      await active.locator('.reader-option').first().waitFor()
      await snapshot('02-fiche')
      const options = active.locator('.reader-option')
      assert.equal(await options.count(), housing.options.length)
      assert.equal(await active.locator('.theme-facts > div:visible').count(), 3)
      const critique = active.locator('.document-actions button').first()
      await critique.focus()
      await page.keyboard.press('Enter')
      await active.locator(mobile ? 'dialog[open] .prose' : '.reader-critique .prose').first().waitFor()
      await page.keyboard.press('Escape')
      await active.locator('.reader-critique,dialog[open]').first().waitFor({ state: 'hidden' })
      await settle()
      assert(await critique.evaluate(el => el === document.activeElement))
      await active.locator('.document-actions button').nth(1).click()
      await active.locator('.full-dossier .prose').first().waitFor()
      await active.locator('.document-actions button').last().click()
      await active.locator('.theme-source').first().waitFor()
      const audit = active.locator('.reader-audit')
      await audit.click()
      await active.locator('.audit-links').waitFor()
      await page.locator('.return-path button').click()
      await audit.waitFor()
      assert(await audit.evaluate(el => el === document.activeElement))
      assert(await active.locator('.sources-toggle').evaluate(el => el.parentElement.open))
      assert(await active.locator('.full-dossier').evaluate(el => el.open))
      await page.goBack()
      await row.waitFor()
      assert.equal(await search.inputValue(), 'Se loger')
      assert(await row.evaluate(el => document.activeElement === el))
      await row.click()
      const choose = options.locator('.option-choice .primary')
      await choose.first().click()
      await choose.nth(1).click()
      await options.nth(1).getByRole('button', { name: /Annuler/ }).click()
      assert(await choose.first().isDisabled())
      await active.locator('.option-choice a').first().click()
      await active.locator('[data-view=program]').waitFor()
      const choice = id => active.locator('[id="select-' + id + '"]')
      assert.equal(await choice(housing.id).inputValue(), housing.options[0].id)
      assert.equal(await active.locator('.choice-row select').count(), themes.length)
      await navigate('comparaison')
      const compare = active.locator('[data-view=compare]')
      await compare.locator('.compare-load').first().waitFor()
      const views = compare.locator('.comparison-tabs a')
      await views.first().press('ArrowRight')
      assert(await views.nth(1).evaluate(el => el === document.activeElement))
      await page.keyboard.press('ArrowLeft')
      assert(await views.first().evaluate(el => el === document.activeElement))
      assert.equal(await compare.locator('.macro-chart:visible').count(), 0)
      assert.equal(await compare.locator('.compare-load').count(), programs.length)
      await compare.locator('.compare-filter summary').click()
      const checks = compare.locator('.compare-filter input')
      await checks.last().uncheck()
      assert.equal(await compare.locator('.compare-load').count(), programs.length - 1)
      await checks.last().check()
      await compare.locator('.compare-filter summary').click()
      await snapshot('03-comparaison')
      await compare.locator('.compare-choices').first().click()
      await dialog.locator('a[href^="#theme/"]').first().waitFor()
      assert.equal(await dialog.locator('a[href^="#theme/"]').count(), themes.length)
      await page.keyboard.press('Escape')
      await dialog.waitFor({ state: 'hidden' })
      await compare.locator('.compare-load').first().click()
      await dialog.waitFor()
      await dialog.getByRole('button', { name: 'Annuler' }).click()
      assert.equal(await choice(housing.id).inputValue(), housing.options[0].id)
      const presets = active.locator('[data-preset]')
      for (const preset of programs.toReversed()) {
        const card = presets.filter({ hasText: preset.name })
        await button(/Changer de scénario/).click()
        await card.click()
        await confirmPreset(preset)
      }
      await snapshot('04-programme')
      const balance = active.locator('[data-balance]')
      const base = programs[0].budget.solde_net.central
      const unit = active.locator('.annual-unit select').first()
      const initial = await balance.innerText()
      for (const [id, factor] of Object.entries({ households: 1e9, budget: 100, gdp: 100 })) {
        await unit.selectOption(id)
        const amount = base * factor / references[id].value
        const signed = amount.toLocaleString('fr-FR', { minimumFractionDigits: 2, maximumFractionDigits: 2, signDisplay: 'exceptZero' })
        assert(normalize(await balance.innerText()).includes(normalize(signed)), id)
        assert.equal(await balance.getAttribute('data-balance'), String(base))
        assert.equal(await choice(housing.id).inputValue(), programs[0].selection[housing.id])
      }
      await navigate('comparaison')
      assert.equal(await active.locator('.annual-unit select:visible').first().inputValue(), 'gdp')
      await navigate('programme')
      await unit.selectOption('native')
      assert.equal(await balance.innerText(), initial)
      await balance.click()
      await active.locator('.annual-range').waitFor()
      await active.locator('.more-budget').click()
      const panel = active.locator('.programme-panel')
      const allocations = panel.locator('.annual-split').first().locator('[data-allocation]')
      assert.equal(await allocations.count(), 3)
      const calculation = panel.locator('a[href="#methode/calcul"]')
      await calculation.click()
      await active.locator('.method-page').waitFor()
      await page.locator('.return-path button').click()
      await calculation.waitFor()
      assert(await calculation.evaluate(el => document.activeElement === el))
      await active.locator('.choice-row select').first().selectOption({ index: 0 })
      const blocking = active.locator('[data-kind=conflit]')
      assert(Number(await blocking.locator('b').textContent()) > 0)
      await blocking.click()
      await panel.locator('details[open]').first().waitFor()
      await panel.locator('h2').scrollIntoViewIfNeeded()
      await snapshot('04-conflits')
      const dossier = panel.locator('details[open] a[href^="#theme/"]').first()
      await dossier.click()
      await active.locator('[data-view=reader]').waitFor()
      await page.locator('.return-path button').click()
      await dossier.waitFor()
      assert(await dossier.evaluate(el => document.activeElement === el))
      await button(/Annuler la modification/).click()
      assert.equal(await balance.innerText(), initial)
      assert.equal(await blocking.locator('b').textContent(), '0')
      await button(/Tout effacer/).click()
      await dialog.locator('button.primary').click()
      assert.equal(await active.locator('[data-balance]').count(), 0)
      await button(/Commencer librement/).click()
      assert(await page.evaluate(() => document.activeElement?.matches('.choice-row select')))
      await button(/Partir d’un scénario/).click()
      await presets.first().click()
      await confirmPreset(programs[0])
      await page.reload()
      await active.locator('[data-view=program]').waitFor()
      assert.equal(await active.locator('[data-balance]').count(), 0)
      assert.equal(await unit.inputValue(), 'native')
      assert.equal(await page.evaluate(() => Object.keys(localStorage).length), 1)
      await view('comparaison/stress-test', '.macro-controls')
      await snapshot('05-stress-test')
      const controls = active.locator('.macro-controls select')
      assert.equal(await controls.count(), 4)
      const rows = active.locator('.macro-data tbody tr')
      for (const program of comparison.programs) {
        await controls.nth(0).selectOption(program.id)
        assert.equal(await active.locator('.macro-chart path[data-line]').getAttribute('data-line'), program.id)
        for (const metric of ['dette_pib_pct', 'deficit_pib_pct']) {
          await controls.nth(1).selectOption(metric)
          for (const [shock, years] of Object.entries(program.simulation.chemins)) {
            await controls.nth(2).selectOption(shock)
            assert.deepEqual((await rows.locator('td').allTextContents()).map(normalize),
              years.map(row => normalize(percent(row[metric]))), [program.id, metric, shock].join(' · '))
          }
        }
        await controls.nth(3).selectOption('2028')
        assert.equal(await rows.locator('[aria-pressed=true]').innerText(), '2028')
        await rows.last().locator('button').click()
        assert.equal(await controls.nth(3).inputValue(), '2032')
        assert.equal(await active.locator('.macro-resource').count(), program.simulation.ressources.length)
        assert.equal(await active.locator('.macro-gate').count(), program.conditions_suspensives.length)
      }
      const term = active.locator('.inline-glossary button:visible').first()
      await term.focus()
      await page.keyboard.press('Space')
      assert.equal(await term.getAttribute('aria-expanded'), 'true')
      await page.keyboard.press('Escape')
      assert.equal(await term.getAttribute('aria-expanded'), 'false')
      assert(await term.evaluate(el => el === document.activeElement))
      for (const action of await active.locator('.compare-actions button:visible,.compare-note-link:visible').all()) {
        await action.click()
        await dialog.locator('.prose').first().waitFor()
        await page.keyboard.press('Escape')
        await dialog.waitFor({ state: 'hidden' })
      }
      await view('cockpit', '[data-view=cockpit]')
      assert.equal(new URL(page.url()).hash, '#methode/audit')
      const topics = active.locator('.topic-row')
      assert.equal(await topics.count(), themes.length)
      for (const theme of themes) {
        const report = theme.audit.http
        const row = active.locator('.topic-row[href="#methode/audit/' + theme.id + '"]')
        assert((await row.innerText()).includes(report.accessibles + ' sur ' + report.total), theme.id)
      }
      const filter = active.locator('.check input')
      await filter.check()
      const incomplete = themes.filter(t => ['A_RENFORCER', 'A_REFAIRE'].includes(t.audit.verdict))
      assert.equal(await topics.count(), incomplete.length)
      if (!incomplete.length) await active.getByText('Aucun dossier à retravailler', { exact: false }).waitFor()
      await filter.uncheck()
      await view('carte', '[data-view=graph]')
      assert.equal(new URL(page.url()).hash, '#methode/interdependances')
      await snapshot('06-carte')
      const graph = active.locator('[data-view=graph]')
      await graph.locator('.graph-link-row').first().click()
      await dialog.waitFor()
      assert.equal(await dialog.locator('a[href^="#theme/"]').count(), 2)
      await page.keyboard.press('Escape')
      await graph.locator('select').first().selectOption({ index: 1 })
      await graph.locator('select').last().selectOption({ index: 1 })
      await graph.locator('.graph-reset').click()
      await graph.locator('.graph-link-row').first().waitFor()
      if (mobile) {
        await graph.locator('.graph-zoom').click()
        assert(await graph.locator('.graph-svg-scroll.zoomed').evaluate(el => el.scrollWidth > el.clientWidth))
        await graph.locator('.graph-zoom').click()
      }
      await view('theme', '[data-view=themes]')
      await view('theme/' + housing.id, '.reader-option')
      await view('theme/' + housing.id + '/' + housing.options[1].id, '.reader-option')
      await settle()
      assert.equal(await page.evaluate(() => document.activeElement?.getAttribute('data-option')), housing.options[1].id)
      await active.locator('.reader-audit').click()
      await active.locator('.audit-links').waitFor()
      await page.goBack()
      await active.locator('.reader-audit').waitFor()
      await settle()
      assert(await active.locator('.reader-audit').evaluate(el => el === document.activeElement))
      await view('theme', '[data-view=reader]')
      assert.equal(new URL(page.url()).hash, '#theme/' + housing.id)
      await view('theme/inconnu', '[data-view=missing]')
      assert.equal(await active.locator('a').count(), 2)
      await view('theme/' + housing.id + '/inconnue', '[data-view=missing]')
      await view('accueil', '.cover')
      await page.locator('.mode').click()
      for (const [path, selector] of [
        ['themes', '.theme-index'], ['theme/' + housing.id, '.reader-option'],
        ['programme', '.choice-row'], ['comparaison', '.compare-titles'],
        ['comparaison/stress-test', '.macro-chart'], ['methode/interdependances', '[data-view=graph]'],
        ['methode/audit', '.check input'], ['accueil', '.doors'],
      ]) {
        await view(path, selector)
        await verify(path + ' sombre')
        await page.setViewportSize({ width: Math.floor(viewport.width / 2), height: Math.floor(viewport.height / 2) })
        await verify(path + ' sombre · reflow 200 %')
        await page.setViewportSize(viewport)
      }
      await page.locator('.mode').click()
      await page.reload()
      await active.locator('.cover').waitFor()
      fault = true
      await page.route('**/data/relations.json', route => route.fulfill({ status: 503 }), { times: 1 })
      await navigate('programme')
      await active.getByRole('alert').waitFor()
      assert((await active.getByRole('alert').innerText()).includes('relations.json'))
      await button('Réessayer').click()
      await active.locator('[data-view=program]').waitFor()
      fault = false
      await view('theme', '[data-view=themes]')
      await inspectPolitics({
        page, active, mobile, viewport, themes, programs, view, navigate, verify, snapshot, settle,
        edition: await json('../public/data/political.json'),
        setFault: value => { fault = value },
      })
    } catch (error) {
      console.error(JSON.stringify({ ...results, route: page.url(), size }, null, 2))
      throw error
    } finally {
      await page.close()
    }
  }
  await writeFile(resolve(directory, 'resultats.json'), JSON.stringify(results, null, 2) + '\n')
  console.log(JSON.stringify(results, null, 2))
  for (const key of ['consoleErrors', 'pageErrors', 'failedAssets', 'overflow']) assert.deepEqual(results[key], [], key)
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const { chromium } = await import('playwright')
  const { preview } = await import('vite')
  const server = await preview({ configLoader: 'runner', preview: { host: '127.0.0.1', port: 4173, strictPort: true } })
  let browser
  try {
    browser = await chromium.launch({ channel: process.env.PW_CHANNEL || (process.platform === 'win32' ? 'msedge' : undefined) })
    await inspect(browser, 'http://127.0.0.1:4173/')
  } finally {
    await browser?.close()
    if (typeof server.close === 'function') await server.close()
    else await new Promise((resolve, reject) => server.httpServer.close(err => err ? reject(err) : resolve()))
  }
}

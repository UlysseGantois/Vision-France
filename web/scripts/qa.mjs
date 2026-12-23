import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { fileURLToPath } from 'node:url'
import { resolve } from 'node:path'
import assert from 'node:assert/strict'

const directory = fileURLToPath(new URL('../qa-screenshots/', import.meta.url))
const sizes = { desktop: { width: 1440, height: 900 }, mobile: { width: 390, height: 844 } }

export async function inspect(browser, url, prepare = null) {
  await mkdir(directory, { recursive: true })
  const { programs, http, themes } = JSON.parse(await readFile(new URL('../src/generated/catalog.json', import.meta.url), 'utf8'))
  const comparison = JSON.parse(await readFile(new URL('../public/data/comparison.json', import.meta.url), 'utf8'))
  const rate = value => value.taux == null ? 'Non mesuré' :
    (100 * value.taux).toLocaleString('fr-FR', { minimumFractionDigits: 1, maximumFractionDigits: 1 }) + ' %'
  assert.equal(programs.length, 4)
  const results = { preview: prepare ? 'local hors Vite' : 'vite preview', consoleErrors: [], pageErrors: [], failedAssets: [], overflow: [], captures: [] }
  for (const [size, viewport] of Object.entries(sizes)) {
    const page = await browser.newPage({ viewport, locale: 'fr-FR', reducedMotion: 'reduce' })
    page.setDefaultTimeout(10000)
    if (prepare) await prepare(page)
    page.on('console', msg => { if (msg.type() === 'error') results.consoleErrors.push(msg.text()) })
    page.on('pageerror', err => results.pageErrors.push(err.message))
    page.on('requestfailed', req => results.failedAssets.push([req.url(), req.failure()?.errorText]))
    page.on('response', r => { if (r.status() >= 400) results.failedAssets.push([r.url(), r.status()]) })
    const snapshot = async (label, top = true) => {
      if (top) await page.evaluate(() => window.scrollTo(0, 0))
      await page.evaluate(async () => { await document.fonts.ready; await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))) })
      const bad = await page.evaluate(() => {
        const issues = []
        if (document.documentElement.scrollWidth > innerWidth + 1) issues.push('page')
        for (const table of document.querySelectorAll('.budget-table, .compare-table, .table-scroll:has(.matrix)')) {
          if (table.clientWidth && table.scrollWidth > table.clientWidth + 1) issues.push(table.getAttribute('aria-label'))
        }
        for (const el of document.querySelectorAll('h1,h2,h3,button,.badge,.topic-row,.fact-grid strong')) {
          if (el.clientWidth && el.scrollWidth > el.clientWidth + 2 && !el.closest('.table-scroll')) issues.push(el.textContent.trim().slice(0, 70))
        }
        return issues
      })
      const filename = size + '-' + label + '.png'
      if (bad.length) results.overflow.push([filename, bad])
      await page.screenshot({ path: resolve(directory, filename), animations: 'disabled' })
      results.captures.push(filename)
    }
    const view = async (route, key) => {
      await page.goto(url + '#' + route)
      await page.locator('[data-view="' + key + '"]').waitFor()
    }
    const scrollPanel = async () => {
      const panel = page.locator('dialog[open], aside.critique').first()
      await panel.evaluate(el => { el.scrollTop = el.scrollHeight })
      assert(await panel.locator('.drawer-title button').evaluate(el => {
        const rect = el.getBoundingClientRect()
        return rect.top >= 0 && rect.bottom < innerHeight
      }), 'La commande de fermeture doit rester visible')
    }
    try {
      await view('cockpit', 'cockpit')
      assert.equal(await page.locator('.topic-row').count(), 18)
      assert.equal(await page.locator('.stats strong').nth(2).textContent(), rate(http))
      for (const theme of themes) {
        const row = page.locator('.topic-row[href="#theme/' + theme.id + '"]')
        assert((await row.locator('.meta').textContent()).endsWith(rate(theme.audit.http)), theme.id)
      }
      if (!prepare) {
        const script = await page.locator('script[type="module"][src]').first().getAttribute('src')
        assert.match(script, /assets\/[^/]+\.js$/, 'Le script doit appartenir au bundle Vite')
        results.bundle = script
      }
      await snapshot('01-cockpit')
      const filter = page.locator('.check input')
      await filter.check()
      assert.equal(await page.locator('.topic-row .SOLID').count(), 0)
      assert.equal(await page.locator('.topic-row').count(), themes.filter(t => t.audit.verdict !== 'SOLID').length)
      if (themes.every(t => t.audit.verdict === 'SOLID')) {
        await page.getByText('Aucun thème à retravailler.', { exact: false }).first().waitFor()
        await snapshot('01-filtre')
        await page.getByRole('button', { name: 'Voir tous les thèmes' }).click()
        await page.locator('.topic-row').first().waitFor()
        assert.equal(await filter.isChecked(), false)
        assert.equal(await page.locator('.topic-row').count(), themes.length)
      } else {
        await filter.uncheck()
      }
      await page.locator('.topic-row').first().click()
      await page.locator('[data-view="reader"]').waitFor()
      await snapshot('02-lecteur')
      const optionButtons = page.locator('.mobile-options button, .matrix button')
      assert.equal(await optionButtons.count(), 4)
      await optionButtons.nth(1).click()
      assert.equal(await page.locator('.option-view select').inputValue(), '1')
      await page.locator('.detail details summary').nth(1).click()
      await page.locator('.detail table').waitFor()
      await page.locator('.option-view .primary').click()
      assert(await page.locator('.option-view .primary').isDisabled())
      await page.locator('#tab1').click()
      await page.locator('.prose h2').first().waitFor()
      const headings = await page.locator('.toc option:not([disabled])').allTextContents()
      assert(headings.length > 0 && !headings.some(t => t.startsWith('Aides et concurrence.')))
      await page.evaluate(() => document.querySelector('.panel-tools').scrollIntoView())
      await snapshot('02-dossier', false)
      await page.locator('.panel-tools').scrollIntoViewIfNeeded()
      await page.locator('.panel-tools button').last().click()
      await page.locator('.critique h3,.critique-content h3').first().waitFor()
      await page.evaluate(() => document.querySelector('.panel-tools').scrollIntoView())
      await snapshot('02-audit', false)
      await scrollPanel()
      await page.keyboard.press('Escape')
      await page.locator('.panel-tools button').first().click()
      await page.locator('.critique .prose, .critique-content .prose').waitFor()
      await snapshot('02-critique', false)
      const critique = page.locator('dialog[open], aside.critique').first()
      const closeCritique = critique.getByRole('button', { name: /^Fermer/ }).first()
      assert(await closeCritique.isVisible())
      await scrollPanel()
      await closeCritique.click()
      await critique.waitFor({ state: 'hidden' })
      await page.locator('.panel-tools button').first().click()
      await critique.waitFor()
      await page.keyboard.press('Escape')
      await critique.waitFor({ state: 'hidden' })
      await page.locator('#tab2').click()
      await page.locator('.link-row').first().waitFor()
      const sourceFilter = page.locator('.detail label select')
      const allLinks = await page.locator('.link-row').count()
      assert(await page.locator('.link-row a').evaluateAll(anchors => anchors.every(a => {
        const [label, icon] = a.children
        return Math.abs(label.getBoundingClientRect().top - icon.getBoundingClientRect().top) < 1
      })), 'La flèche d’une source doit rester alignée avec sa première ligne')
      await page.locator('.detail h2').last().evaluate(el => el.scrollIntoView())
      await snapshot('02-sources', false)
      let filtered = 0
      for (const value of await sourceFilter.locator('option').evaluateAll(options => options.map(o => o.value).filter(Boolean))) {
        await sourceFilter.selectOption(value)
        const n = await page.locator('.link-row').count()
        assert(n > 0)
        filtered += n
      }
      assert.equal(filtered, allLinks)
      await view('programme', 'program')
      assert.equal(await page.locator('.choice-row select').count(), 18)
      const presets = page.locator('[data-preset]')
      assert.equal(await presets.count(), 4)
      for (let i = 3; i >= 0; i--) {
        await presets.nth(i).click()
        await page.locator('[data-preset="' + programs[i].id + '"][aria-pressed=true]').waitFor()
        assert.equal(Number(await page.locator('[data-balance]').getAttribute('data-balance')), programs[i].budget.solde_net.central)
        for (const [kind, expected] of Object.entries(programs[i].expectedAlerts))
          assert.equal(await page.locator('[data-kind="' + kind + '"] b').textContent(), String(expected))
        assert.equal(programs[i].expectedAlerts.conflit, 0)
      }
      await snapshot('03-programme')
      await page.locator('.more-budget').click()
      await page.locator('dialog[open]').waitFor()
      assert.equal(await page.locator('dialog table').count(), 2)
      const allocation = await page.locator('dialog [data-allocation]').evaluateAll(nodes =>
        nodes.map(n => Number(n.getAttribute('data-allocation'))))
      assert.equal(allocation.length, 3)
      assert(Math.abs(allocation.reduce((a, b) => a + b, 0) - programs[0].budget.depenses.central) < 1e-8)
      await snapshot('03-budget', false)
      await scrollPanel()
      await page.keyboard.press('Escape')
      await page.locator('[data-kind="tension"]').click()
      await page.locator('dialog[open]').waitFor()
      await page.keyboard.press('Escape')
      await page.locator('.choice-row select').first().selectOption({ index: 0 })
      assert.equal(await page.locator('[data-preset][aria-pressed=true]').count(), 0)
      assert(Number(await page.locator('[data-kind="conflit"] b').textContent()) > 0)
      await page.locator('[data-kind="conflit"]').click()
      await page.locator('dialog[open] details[open]').first().waitFor()
      await snapshot('03-conflits', false)
      await page.keyboard.press('Escape')
      await view('comparaison', 'compare')
      await snapshot('04-comparaison')
      if (comparison.httpGlobal) assert.equal(await page.locator('[data-http-global]').textContent(), rate(comparison.httpGlobal))
      if (comparison.programs.some(program => program.simulation)) {
        assert(comparison.programs.every(program => program.simulation))
        const chart = page.locator('.macro-chart')
        assert.equal(await chart.count(), 2)
        const legible = await chart.evaluateAll(charts => charts.every(svg => {
          const bounds = svg.getBoundingClientRect()
          const labels = Array.from(svg.querySelectorAll('text'))
          return labels.length >= 6 && labels.every((el, i) => {
            const r = el.getBoundingClientRect()
            const pixels = parseFloat(getComputedStyle(el).fontSize) * el.getScreenCTM().a
            return pixels >= 13 && r.left >= bounds.left - 1 && r.right <= bounds.right + 1 &&
              labels.slice(0, i).every(other => {
                const b = other.getBoundingClientRect()
                return b.right < r.left || b.left > r.right || b.bottom < r.top || b.top > r.bottom
              })
          })
        }))
        assert(legible, 'Les graduations doivent rester lisibles et séparées')
        const paths = page.locator('.macro-chart path[data-line]')
        assert.equal(await paths.count(), 8)
        const dates = page.getByLabel('Année de lecture')
        const assertPoints = async (shock, year) => {
          for (const program of comparison.programs) {
            const point = program.simulation.chemins[shock].find(row => row.annee === year)
            for (const metric of ['dette_pib_pct', 'deficit_pib_pct']) {
              const label = point[metric].toLocaleString('fr-FR', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + ' %'
              assert.equal(await page.locator('[data-metric="' + metric + '"] [data-point="' + program.id + '"]').textContent(), label)
            }
          }
        }
        await assertPoints('central', 2032)
        const emphasis = page.locator('.macro-legend button').nth(2)
        await emphasis.click()
        assert.equal(await emphasis.getAttribute('aria-pressed'), 'true')
        assert.equal(await page.locator('.macro-chart g[opacity="0.16"]').count(), 6)
        await emphasis.click()
        assert.equal(await page.locator('.macro-chart g[opacity="0.16"]').count(), 0)
        let previous = await paths.evaluateAll(nodes => nodes.map(node => node.getAttribute('d')))
        const radio = page.getByRole('radio', { name: 'Central', exact: true })
        await radio.focus()
        await page.keyboard.press('ArrowRight')
        assert(await page.getByRole('radio', { name: '+50 bps', exact: true }).isChecked())
        await assertPoints('plus50', 2032)
        let updated = await paths.evaluateAll(nodes => nodes.map(node => node.getAttribute('d')))
        assert.notDeepEqual(updated.slice(0, 4), previous.slice(0, 4))
        assert.notDeepEqual(updated.slice(4), previous.slice(4))
        previous = updated
        await page.getByRole('radio', { name: '+100 bps', exact: true }).check()
        await assertPoints('plus100', 2032)
        updated = await paths.evaluateAll(nodes => nodes.map(node => node.getAttribute('d')))
        assert.notDeepEqual(updated.slice(0, 4), previous.slice(0, 4))
        assert.notDeepEqual(updated.slice(4), previous.slice(4))
        await dates.selectOption('2028')
        await assertPoints('plus100', 2028)
        const hit = chart.first().locator('[data-hover-year="2030"]')
        if (size === 'mobile') await hit.click()
        else await hit.hover()
        assert.equal(await dates.inputValue(), '2030')
        await assertPoints('plus100', 2030)
        await page.locator('.macro-charts').evaluate(el => el.scrollIntoView({ block: 'start' }))
        await snapshot('04-courbes-choc', false)
        if (size === 'mobile') {
          await page.locator('.macro-figure').last().evaluate(el => el.scrollIntoView({ block: 'start' }))
          await snapshot('04-deficit-choc', false)
        }
        await page.locator('.macro-data summary').click()
        assert.equal(await page.locator('.macro-data tbody tr').count(), 12)
        await page.locator('.macro-data summary').click()
        await page.locator('.macro-shortcuts button').first().click()
        assert.equal(await page.evaluate(() => document.activeElement?.id), 'resources-heading')
        if (comparison.hasRegister) {
          await page.locator('.compare-register-link').click()
          await page.locator('dialog[open] .prose table').first().waitFor()
          assert((await page.locator('dialog[open] .prose').textContent()).includes('D066'))
          await page.keyboard.press('Escape')
        }
        const resourceControls = page.locator('.macro-resource-controls')
        const resources = page.locator('.macro-resource')
        const gates = page.locator('.macro-gate')
        for (const [index, program] of comparison.programs.entries()) {
          await resourceControls.getByLabel('Scénario').selectOption(String(index))
          assert.equal(await resources.count(), program.simulation.ressources.length)
          assert.deepEqual(await resources.locator('h3').allTextContents(), program.simulation.ressources.map(line => line.nom))
          const rates = comparison.schedules[program.id]
          for (const [k, field] of ['activite_points', 'tva_points', 'sous_indexation_points'].entries()) {
            const value = rates[field].at(-1).toLocaleString('fr-FR', { minimumFractionDigits: 2, maximumFractionDigits: 2 })
            assert((await page.locator('.macro-rates span').nth(k).textContent()).endsWith(value))
          }
          const final = program.simulation.chemins.central.at(-1)
          assert.equal(await page.locator('.macro-summary dd').first().textContent(),
            final.besoin_sectoriel.toLocaleString('fr-FR', { minimumFractionDigits: 2, maximumFractionDigits: 2 }))
          if (program.simulation.code === 'P2') {
            await page.locator('.macro-liquidation summary').click()
            assert((await page.locator('.macro-liquidation').textContent()).includes('D034'))
            await resourceControls.getByLabel('Année budgétaire').selectOption('2028')
            assert((await page.locator('.macro-liquidation').textContent()).includes('0,000 M€'))
            await page.locator('.macro-resources').evaluate(el => el.scrollIntoView({ block: 'start' }))
            await snapshot('04-financement-p2', false)
            await resourceControls.getByLabel('Année budgétaire').selectOption('2032')
            await page.locator('.macro-liquidation summary').click()
          }
          assert.equal(await gates.count(), program.conditions_suspensives.filter(gate => gate.criticite === 'critique_an1').length)
          assert((await gates.first().textContent()).includes(program.conditions_suspensives.find(gate => gate.criticite === 'critique_an1').si_echec))
        }
        await resourceControls.getByLabel('Scénario').selectOption('0')
        const selected = comparison.programs[0].simulation.ressources
        for (const nature of ['recette', 'perte', 'economie']) {
          await resourceControls.getByLabel('Nature du levier').selectOption(nature)
          assert.equal(await resources.count(), selected.filter(line => line.nature === nature).length)
          assert.deepEqual(await resources.locator('h3').allTextContents(),
            selected.filter(line => line.nature === nature).map(line => line.nom))
          assert.equal(await page.locator('.macro-resource[data-nature="' + nature + '"]').count(), await resources.count())
        }
        await resourceControls.getByLabel('Nature du levier').selectOption('')
        await resourceControls.getByLabel('Année budgétaire').selectOption('2028')
        const first = selected[0]
        const money = n => n.toLocaleString('fr-FR', { minimumFractionDigits: 2, maximumFractionDigits: Math.abs(n) < .01 ? 9 : 2, signDisplay: 'exceptZero' })
        assert.equal(await resources.first().locator('dd').nth(0).textContent(), money(first.statique[0]))
        assert.equal(await resources.first().locator('dd').nth(1).textContent(), money(first.net[0]))
        await resources.first().locator('summary').click()
        assert.equal(await resources.first().locator('a').count(), first.sources.length)
        await resources.first().evaluate(el => el.scrollIntoView({ block: 'start' }))
        await snapshot('04-assiettes', false)
        await gates.first().locator('summary').click()
        await page.locator('.macro-critical').evaluate(el => el.scrollIntoView({ block: 'start' }))
        await snapshot('04-verrous', false)
      }
      if (size === 'mobile') {
        await page.locator('.compare-mobile-nav button').last().click()
        assert.equal(await page.locator('#compare-mobile-program').inputValue(), '1')
      }
      await page.locator('.compare-note-link').first().click()
      await page.locator('dialog[open] .prose').waitFor()
      await page.keyboard.press('Escape')
      if (await page.locator('.compare-book-link').count()) {
        await page.locator('.compare-book-link').click()
        await page.locator('dialog[open] .prose table').first().waitFor()
        await scrollPanel()
        await page.keyboard.press('Escape')
      }
      await page.locator('.compare-load').first().click()
      await page.locator('[data-preset][aria-pressed=true]').waitFor()
      await view('carte', 'graph')
      await snapshot('05-carte')
      await page.locator('.graph-map').evaluate(el => el.scrollIntoView({ block: 'center' }))
      await snapshot('05-reseau', false)
      const covered = await page.locator('svg [data-edge]').evaluateAll(nodes => nodes.filter(node => {
        const { x, y, width, height } = node.getBoundingClientRect()
        return document.elementFromPoint(x + width / 2, y + height / 2) !== node
      }).map(node => node.getAttribute('aria-label')))
      assert.deepEqual(covered, [], 'Les boutons du réseau initial doivent être accessibles au pointeur')
      await page.locator('svg [data-edge]').first().click()
      await page.locator('dialog[open]').waitFor()
      await snapshot('05-detail', false)
      await page.keyboard.press('Escape')
      if (size === 'mobile') {
        await page.locator('.graph-zoom').click()
        assert(await page.locator('.graph-svg-scroll.zoomed').evaluate(el => el.scrollWidth > el.clientWidth))
        await page.locator('svg [data-edge]').first().click()
        await page.locator('dialog[open]').waitFor()
        await page.keyboard.press('Escape')
        await page.locator('.graph-zoom').click()
      }
      await page.locator('select[aria-label="Nature"]').selectOption('synergie')
      await page.locator('button[data-edge]').first().waitFor()
      await page.locator('select[aria-label="Pôle"]').selectOption({ index: 1 })
      await page.locator('select[aria-label="Thème"]').selectOption({ index: 1 })
      await page.locator('.graph-reset').click()
      await page.locator('.mode').click()
      if (comparison.programs.some(program => program.simulation)) {
        await view('comparaison', 'compare')
        await page.locator('.macro-charts').evaluate(el => el.scrollIntoView({ block: 'start' }))
        await snapshot('04-courbes-sombre', false)
      }
      await view('cockpit', 'cockpit')
      await snapshot('01-sombre')
    } catch (error) {
      console.error(JSON.stringify(results, null, 2))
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

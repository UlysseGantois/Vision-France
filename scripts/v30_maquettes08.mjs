// Contrôle hors site, sans serveur ni accès réseau.
import { createRequire } from 'node:module'
import assert from 'node:assert/strict'

const { chromium } = createRequire(new URL('../web/package.json', import.meta.url))('playwright')
const browser = await chromium.launch({ channel: process.platform === 'win32' ? 'msedge' : undefined })
try {
  for (const width of [320, 390, 1440]) {
    const page = await browser.newPage({ viewport: { width, height: 844 }, offline: true })
    await page.goto(new URL('../synthese/v3/pilote/diagnostic08/maquettes.html', import.meta.url).href)
    const details = page.locator('details')
    assert.equal(await details.count(), 6)
    for (let i=0; i<6; i++) {
      const row = details.nth(i)
      await row.locator('summary').focus()
      await page.keyboard.press('Enter')
      assert.equal(await row.locator('p').isVisible(), true)
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true)
      await page.keyboard.press('Space')
      assert.equal(await row.locator('p').isVisible(), false)
    }
    assert.equal(await page.evaluate(() => [...document.querySelectorAll('a[href^="#"]')].every(a => document.querySelector(a.hash))), true)
    await page.close()
    console.log(width, 'px · six détails, clavier, largeur et cibles OK')
  }
} finally {
  await browser.close()
}

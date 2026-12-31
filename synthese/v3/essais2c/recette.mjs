import {createRequire} from 'node:module'
import assert from 'node:assert/strict'
import {join} from 'node:path'
import {mkdir} from 'node:fs/promises'
const {chromium} = createRequire(new URL('../../../web/package.json', import.meta.url))('playwright')
const [url, captures] = process.argv.slice(2)
if (captures) await mkdir(captures,{recursive:true})
const browser = await chromium.launch({channel:process.env.VF_BROWSER || 'msedge'})
try {
  const erreurs = []
  for (const width of [1366,390,320]) {
    const page = await browser.newPage({viewport:{width,height:820},locale:'fr-FR'})
    page.setDefaultTimeout(4500)
    page.on('pageerror', e => erreurs.push(e.message))
    page.on('console', m => { if (m.type()==='error') erreurs.push(m.text()) })
    const photo = async nom => {
      if (captures && width !== 320) await page.screenshot({path:join(captures,nom+'-'+width+'.png')})
    }
    const verifier = async () => assert.equal(await page.evaluate(() => document.documentElement.scrollWidth),width)
    assert.equal((await page.goto(url+'/projet')).status(),200)
    const texte = (await page.locator('article').textContent()).replace(/\s+/g,' ')
    for(const valeur of ['1 200 € − 900 € = 300 €','75 % de 300 € = 225 €','1 125 €','1 160,90 €','525 €','Claude et Dominique','1 450 €','112 640 €','700 €','209 millions','1,5 %','51 à 773']) assert.ok(texte.includes(valeur),valeur)
    assert.ok(!/manquent encore|Autre couple|3 008 €|1 504 €|208 €/i.test(texte))
    assert.equal(await page.locator('.quarts i').count(),4)
    const ratio = await page.locator('.quarts').evaluate(el=>el.offsetWidth/el.parentElement.offsetWidth)
    assert.ok(Math.abs(ratio - .25)<.005)
    await verifier()
    const menu = page.locator('.guide button')
    for(const id of ['calcul','quotidien','couples','financement','priorite','preuves']) {
      if(width<960) await menu.click()
      await page.locator('#rubriques a[href="#'+id+'"]').click()
      await page.waitForSelector('#rubriques [aria-current][href="#'+id+'"]',{state:'attached'})
      assert.ok(await page.locator('#'+id).evaluate(el=>el.getBoundingClientRect().top >= (innerWidth < 960 ? 48 : 0)))
      await verifier()
      if (id==='calcul'||id==='couples') await photo(id)
      if (id==='couples') {
        assert.equal(await page.locator('#cout-national').getAttribute('open'),null)
        const seuils = page.locator('.duo tbody tr').first()
        assert.ok(await seuils.isVisible())
        const cellules = await seuils.locator('th,td').allInnerTexts()
        assert.deepEqual(cellules.map(t=>t.replace(/\s+/g,' ')),
          ['Seuil de calcul','1 200 € par personne','2 700 € par couple'])
        await page.locator('.duo table').evaluate(el=>el.scrollIntoView({block:'center'}))
        await photo('budget')
      }
    }
    for (const id of ['origine','seuil','minimum','logement','cout-national','aides','impot-commun','fourchette','gestion','alternatives']) {
      await page.locator('#'+id+' summary').click()
      await verifier()
      if (id==='logement'||id==='alternatives'||id==='fourchette') {
        const detail = page.locator('#'+id)
        const attendu = {logement:['1 720 €','1 960 €','2 260 €'],alternatives:['13,95','12,2','11,6'],fourchette:['5,8','13,8','30,7']}
        const contenu = (await detail.innerText()).replace(/\s+/g,' ')
        for(const v of attendu[id]) assert.ok(contenu.includes(v),v)
        await detail.evaluate(el=>el.scrollIntoView({block:'start'}))
        await photo(id)
      }
      if (id==='aides') {
        const aides = page.locator('#aides')
        const texteAides = (await aides.innerText()).replace(/\s+/g,' ')
        for(const v of ['117,31 €','260,90 € de moins','35,90 € de moins']) assert.ok(texteAides.includes(v),v)
        await page.locator('#vie-commune').evaluate(el=>el.scrollIntoView({block:'start'}))
        await photo('vie-commune')
      }
      if (id === 'cout-national') {
        const detail = page.locator('#cout-national')
        const cout = (await detail.innerText()).replace(/\s+/g,' ')
        for (const v of ['2 400 €','300 € au lieu de 525 €','2 700 €','reste à établir']) assert.ok(cout.includes(v),v)
        await detail.evaluate(el=>el.scrollIntoView({block:'start'}))
        await photo('cout')
        await detail.locator('a[href="#financement"]').click()
        await page.waitForURL('**/projet#financement')
      }
    }
    const preuve = page.getByText('Vérifier le coût et les recettes des deux hausses d’impôt',{exact:true})
    const repere=await preuve.getAttribute('id')
    await preuve.click()
    assert.ok(page.url().endsWith('#L55'))
    await page.locator('.back').click()
    await page.waitForURL('**/projet#'+repere)
    assert.ok(await page.locator(':target').evaluate(el=>el.getBoundingClientRect().top >= (innerWidth < 960 ? 48 : 0)))
    await verifier()
    await page.goto(url+'/projet')
    await page.locator('a[href="#autres-projets"]').click()
    await page.locator('#alternatives li').first().waitFor({state:'visible'})
    await page.goto(url+'/projet#vie-commune')
    await page.locator('#vie-commune').waitFor({state:'visible'})
    assert.ok(await page.locator('#aides').evaluate(el=>el.open))
    await page.close()
  }
  assert.deepEqual(erreurs,[])
  console.log('Navigation, calculs, largeur et retour au justificatif conformes à 1366, 390 et 320 px.')
} finally { await browser.close() }

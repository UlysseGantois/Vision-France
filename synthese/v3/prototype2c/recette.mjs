import {createRequire} from 'node:module'
import assert from 'node:assert/strict'
import {mkdir} from 'node:fs/promises'
import {join} from 'node:path'

const {chromium} = createRequire(new URL('../../../web/package.json', import.meta.url))('playwright')
const [libre, lecture, sortie] = process.argv.slice(2)
const browser = await chromium.launch(process.env.VF_BROWSER ? {channel:process.env.VF_BROWSER} :
  process.platform === 'win32' ? {channel:'msedge'} : {})
try {
  if (sortie) await mkdir(sortie,{recursive:true})
  const page = await browser.newPage({locale:'fr-FR'})
  const erreurs = []
  page.on('pageerror', e => erreurs.push(e.message))
  page.on('request', r => {if (![libre,lecture].includes(new URL(r.url()).origin)) erreurs.push(r.url())})
  page.setDefaultTimeout(7500)
  async function verifie() {
    assert.equal(await page.locator('h1').count(),1)
    const result = await page.evaluate(() => {
      const w = document.documentElement
      const lum = c => c.match(/\d+/g).slice(0,3).map(Number).map(x=>x/255)
        .map(x=>x<=0.04045 ? x/12.92 : ((x+.055)/1.055)**2.4)
        .reduce((a,v,i)=>a+v*[.2126,.7152,.0722][i],0)
      function fond(el) {
        const c = getComputedStyle(el).backgroundColor
        return c === 'rgba(0, 0, 0, 0)' && el.parentElement ? fond(el.parentElement) : c
      }
      const contraste = [...document.body.querySelectorAll('*')].filter(el=>el.getClientRects().length &&
        [...el.childNodes].some(n=>n.nodeType===3 && n.textContent.trim())).map(el=>{
          const x=lum(getComputedStyle(el).color), y=lum(fond(el))
          return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)
        })
      return [w.scrollWidth-w.clientWidth,Math.min(...contraste)]
    })
    assert.ok(result[0] <= 1 && result[1]>=4.5,[page.url(),result].join(' '))
  }
  async function voir(url,capture) {
    assert.equal((await page.goto(url)).status(),200,url)
    await verifie()
    if (capture && sortie) await page.screenshot({path:join(sortie,capture+'.png')})
  }
  async function suivre(url) {
    const a=page.locator('main a[href^="'+url+'?"]').first()
    await a.focus()
    await page.keyboard.press('Enter')
    await page.waitForURL(u=>decodeURI(u.pathname)===url)
    await verifie()
  }
  async function revenir(url) {
    await page.locator('.back').focus()
    await page.keyboard.press('Enter')
    await page.waitForURL(u=>u.pathname===url && u.hash.startsWith('#repere-'))
    assert.ok(await page.evaluate(()=>document.activeElement.id===location.hash.slice(1)))
  }
  for(const [width,height] of [[1440,900],[390,844],[320,760]]) {
    await page.setViewportSize({width,height})
    await voir(libre+'/',width===1440?'accueil':null)
    await page.keyboard.press('Tab')
    assert.ok(await page.evaluate(()=>document.activeElement.matches('.skip:focus-visible') &&
      parseFloat(getComputedStyle(document.activeElement).outlineWidth)>=2))
    await page.keyboard.press('Enter')
    assert.equal(await page.evaluate(()=>document.activeElement.id),'lecture')
    await page.keyboard.press('Tab')
    await page.keyboard.press('Shift+Tab')
    assert.ok(await page.evaluate(()=>document.activeElement.matches('nav a')))
    await voir(libre+'/cas/06-pension',width===390?'anna':null)
    await suivre('/question/06-pension-ressources')
    await suivre('/preuve/themes/06-travail-retraites/dossier.md')
    assert.ok(await page.evaluate(()=>document.querySelector(':target')?.matches('.line:focus,tr:focus')))
    await revenir('/question/06-pension-ressources')
    await revenir('/cas/06-pension')
    await page.goBack()
    await page.goForward()
    assert.equal(new URL(page.url()).pathname,'/cas/06-pension')
    await voir(libre+'/question/08-rappel-temps')
    await suivre('/principe/1')
    if (width===1440 && sortie) await page.screenshot({path:join(sortie,'secteurs.png')})
    await suivre('/question/09-audience-rang')
    await revenir('/principe/1')
    await revenir('/question/08-rappel-temps')
    await voir(libre+'/scenario/P1')
    await suivre('/vision/retraite-soixante-deux-ans')
    await suivre('/scenario/P1')
    assert.equal(new URL(page.url()).hash,'#choix-06')
    await revenir('/vision/retraite-soixante-deux-ans')
    await revenir('/scenario/P1')
    await suivre('/preuve/synthese/scenarios-globaux.md')
    await revenir('/scenario/P1')
    await voir(libre+'/projet',width===1440?'proposition':null)
    await page.locator('#minimum summary').click()
    await page.locator('.duo summary').click()
    await page.locator('#budget summary').click()
    await verifie()
    assert.equal(await page.locator('.duo tbody tr').count(),4)
    assert.equal(await page.locator('.duo svg').count(),2)
    const expected = [[900,225,75],[900,143.59,117.31,39.10],[1125,1883],[1504,1504]]
    const parts = await page.locator('.parts').evaluateAll(rows=>rows.map(row=>
      [...row.children].map(c=>c.getBoundingClientRect().width/row.getBoundingClientRect().width)))
    assert.equal(parts.length,expected.length)
    for (const [i,row] of expected.entries()) {
      assert.equal(parts[i].length,row.length)
      const total = row.reduce((a,b)=>a+b)
      row.forEach((value,j)=>assert.ok(Math.abs(parts[i][j]-value/total)<.001))
    }
    if (sortie && width!==320) {
      for (const [name,selector] of [['couples','.duo'],['minimum','#minimum figure'],['partage','.partage']])
        await page.locator(selector).screenshot({path:join(sortie,name+'-'+width+'.png')})
      await page.locator('.exemple').first().screenshot({path:join(sortie,'exemple-'+width+'.png')})
    }
    await page.locator('.partage .estimate a[href="#financement"]').click()
    assert.equal(await page.evaluate(()=>document.activeElement.id),'financement')
    const figure = page.locator('.echelle.financement')
    const proportions = await figure.locator('.rail').evaluateAll(nodes=>nodes.map(el=>
      el.firstElementChild.getBoundingClientRect().width / el.getBoundingClientRect().width))
    for (const [i,x] of [1,13.798487/90.748,10.118402/90.748,14.429/90.748].entries())
      assert.ok(Math.abs(proportions[i]-x)<.001)
    if (sortie && width!==320) await figure.screenshot({path:join(sortie,'repere-'+width+'.png')})
    const justificatif=page.getByRole('link',{name:'Vérifier le coût et les recettes des deux hausses d’impôt'})
    const depart=await justificatif.getAttribute('id')
    await justificatif.focus()
    await page.keyboard.press('Enter')
    await page.waitForURL(u=>u.pathname==='/preuve/synthese/v3/consolidation2b2/annexe.md' && u.hash==='#L55')
    await verifie()
    assert.ok(await page.locator('div[role="region"][tabindex="0"] table').count()>0)
    await revenir('/projet')
    assert.equal(await page.evaluate(()=>document.activeElement.id),depart)
    for (const url of ['/themes','/theme/06','/situations','/principes','/projet','/cas/18-caisse','/scenarios',
      '/scenario/P1','/vision/retraite-soixante-deux-ans','/question/06-nuit-rotation','/question/11-salome-achat'])
      await voir(libre+url)
    const position = () => page.locator('section,aside').evaluateAll(nodes=>nodes.map(el=>el.offsetTop))
    await voir(lecture+'/',width===390?'lecture':null)
    const y = await position()
    const aide = page.locator('summary').last()
    await aide.focus()
    await page.keyboard.press('Space')
    assert.equal(await page.locator('details[open]').count(),1)
    await page.keyboard.press('Space')
    await voir(lecture+'/suite')
    assert.deepEqual(await position(),y)
    console.log(width,'px · clavier, retours, contraste, largeur et positions conformes')
  }
  await page.setViewportSize({width:1280,height:900})
  for(const path of [libre+'/projet',libre+'/principe/1',libre+'/scenario/P1',lecture+'/',lecture+'/suite']){
    await voir(path)
    await page.evaluate(()=>document.documentElement.style.zoom='200%')
    await verifie()
  }
  assert.deepEqual(erreurs,[])
  console.log('Zoom CSS 200 % · aucune requête externe ni exception de page')
} finally { await browser.close() }

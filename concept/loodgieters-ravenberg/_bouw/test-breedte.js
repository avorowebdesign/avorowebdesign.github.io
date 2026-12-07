// Controleert via een lokale server of een pagina breder wordt dan het scherm (ook wat html/body normaal wegknippen).
// Gebruik: (in de hoofdmap van de repo) python3 -m http.server 8765 &   en dan: node test-breedte.js [alleen-dit-pad]
const puppeteer = require('/tmp/pt/node_modules/puppeteer-core');
const ROOT = '/concept/loodgieters-ravenberg/ontwerp-1/';
// STAP=6 node test-breedte.js  -> alle vaste pagina's en elke 6e plaats- of wijkpagina (snelle controle); zonder STAP alles
const stap = +process.env.STAP || 1; let teller = 0;
const paginas = require('./paginas.json').filter(p => !process.argv[2] || p === process.argv[2]).filter(p => !(p.startsWith('loodgieter/') && p.split('/').length >= 4) || (teller++ % stap === 0));
(async () => {
  const browser = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--disable-gpu'], headless: 'new' });
  let bad = 0, n = 0, mis = new Set();
  // BREEDTES=360,390 node test-breedte.js -> alleen die schermbreedtes (handig om een volledige ronde in delen te draaien)
  for (const w of (process.env.BREEDTES ? process.env.BREEDTES.split(',').map(Number) : [360, 390, 430, 768, 1280])) {
    const page = await browser.newPage();
    await page.setRequestInterception(true);
    // ZONDERFONT=1: lettertypen blokkeren, zo zie je of de pagina ook past zolang het eigen lettertype nog niet geladen is
    page.on('request', r => r.url().startsWith('http://localhost:8765/') && !(process.env.ZONDERFONT && r.url().endsWith('.woff2')) ? r.continue() : r.abort());
    page.on('response', r => { if (r.status() >= 400 && !process.env.ZONDERFONT) mis.add(r.status() + ' ' + r.url().replace('http://localhost:8765', '')); });
    await page.setViewport({ width: w, height: 800, isMobile: w < 800, hasTouch: w < 800 });
    for (const f of paginas) {
      await page.goto('http://localhost:8765' + ROOT + f, { waitUntil: 'load' });
      const r = await page.evaluate(() => {
        const s = document.createElement('style'); s.textContent = 'html,body{overflow-x:visible!important}*{content-visibility:visible!important}'; document.head.appendChild(s);
        const vw = document.documentElement.clientWidth;
        const sw = Math.max(document.documentElement.scrollWidth, document.body.scrollWidth);
        const off = [];
        if (sw > vw + 1) for (const e of document.querySelectorAll('body *')) { const b = e.getBoundingClientRect(); if (b.right > vw + 1 && b.width > 0) off.push(e.tagName + '.' + e.className + '@' + Math.round(b.right)); }
        const fixed = [...document.querySelectorAll('body *')].filter(e => { const c = getComputedStyle(e); return c.position === 'fixed' && c.display !== 'none'; }).filter(e => { const b = e.getBoundingClientRect(); return b.right > vw + 1 || b.left < -1; }).map(e => e.className);
        return { vw, sw, off: [...new Set(off)].slice(0, 4), fixed, font: document.fonts.check('700 20px "Barlow Semi Condensed"') };
      });
      n++;
      if (r.sw > r.vw + 1 || r.fixed.length) { bad++; if (bad <= 12) console.log('TE BREED', w, f, JSON.stringify(r)); }
    }
    await page.close();
  }
  console.log('getest', n, 'fout', bad, 'niet geladen', [...mis].slice(0, 8));
  await browser.close();
  process.exit(bad || mis.size ? 1 : 0);
})();

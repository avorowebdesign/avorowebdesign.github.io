// Controleert of een pagina breder wordt dan het scherm (ook wat html/body normaal wegknippen).
const puppeteer = require('puppeteer-core');
const fs = require('fs');
(async () => {
  const dir = process.argv[2];
  const only = process.argv[3];
  const pages = fs.readdirSync(dir).filter(f => f.endsWith('.html') && (!only || f === only));
  const browser = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--disable-gpu'], headless: 'new' });
  let bad = 0, n = 0;
  for (const w of [360, 390, 430, 768, 1280]) {
    const page = await browser.newPage();
    await page.setRequestInterception(true);
    page.on('request', r => r.url().startsWith('file:') ? r.continue() : r.abort());
    await page.setViewport({ width: w, height: 800, isMobile: w < 800, hasTouch: w < 800 });
    for (const f of pages) for (const mode of ['', 'zonder']) {
      await page.goto('file://' + dir + '/' + f, { waitUntil: 'load' });
      const r = await page.evaluate(mode => {
        if (mode) document.documentElement.classList.add('zonder');
        const s = document.createElement('style'); s.textContent = 'html,body{overflow-x:visible!important}*{content-visibility:visible!important}'; document.head.appendChild(s);
        const vw = document.documentElement.clientWidth;
        const sw = Math.max(document.documentElement.scrollWidth, document.body.scrollWidth);
        const off = [];
        if (sw > vw + 1) for (const e of document.querySelectorAll('body *')) { const b = e.getBoundingClientRect(); if (b.right > vw + 1 && b.width > 0 && getComputedStyle(e).position === 'absolute') off.push(e.tagName + '.' + e.className + '@' + Math.round(b.right)); }
        const fixed = [...document.querySelectorAll('body *')].filter(e => { const c = getComputedStyle(e); return c.position === 'fixed' && c.display !== 'none'; }).filter(e => { const b = e.getBoundingClientRect(); return b.right > vw + 1 || b.left < -1; }).map(e => e.className);
        return { vw, sw, off: [...new Set(off)].slice(0, 4), fixed };
      }, mode);
      n++;
      if (r.sw > r.vw + 1 || r.fixed.length) { bad++; if (bad <= 12) console.log('TE BREED', w, f, mode, JSON.stringify(r)); }
    }
    await page.close();
  }
  console.log('getest', n, 'fout', bad);
  await browser.close();
})();

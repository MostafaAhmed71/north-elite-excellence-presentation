const PW=require('./pwenv');
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch({ executablePath: PW.CHROME });
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()) });
  await p.goto(PW.deckURL(process.env.F||'index.html')+'?static=1#1'); await p.evaluate(() => document.fonts.ready);
  const n = await p.evaluate(() => document.querySelectorAll('.slide').length);
  const only = process.argv[2] ? process.argv[2].split(',').map(Number) : null;
  for (let i = 0; i < n; i++) {
    if (only && !only.includes(i + 1)) continue;
    await p.evaluate(i => window.__go(i), i); await p.waitForTimeout(450);
    await p.screenshot({ path: `${PW.SHOTS}/s${String(i + 1).padStart(2, '0')}.jpg`, type: 'jpeg', quality: 80 });
  }
  console.log('n', n, 'errs', errs.join(' | ')); await b.close();
})();

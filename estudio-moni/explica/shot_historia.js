// Miniaturas de la serie de historias: node shot_historia.js e07_7cosas  → out/thumbs/<slug>_A.jpg y _B.jpg
const {chromium} = require('playwright'); const path = require('path'); const fs = require('fs');
const slug = process.argv[2]; const T = require(path.join(__dirname, 'miniaturas', slug + '.json'));
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1280, height: 720}});
  for (const [k, m] of Object.entries(T)) {
    await p.goto('file://' + path.join(__dirname, 'miniaturas', 'historia.html') + '?m=' + encodeURIComponent(JSON.stringify(m)));
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    const f = path.join(__dirname, 'out', 'thumbs', `${slug}_${k}.jpg`); await p.screenshot({path: f, type: 'jpeg', quality: 92}); console.log('ok', f);
  }
  await b.close();
})();

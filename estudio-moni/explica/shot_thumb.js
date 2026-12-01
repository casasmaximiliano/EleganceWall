// Renderiza una miniatura HTML (1280x720) a JPG: node shot_thumb.js miniaturas/gta6.html out/thumbs/e01_gta6.jpg
const {chromium} = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1280, height: 720}});
  await p.goto('file://' + path.resolve(process.argv[2])); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({path: process.argv[3], type: 'jpeg', quality: 93}); await b.close(); console.log('ok', process.argv[3]) })();

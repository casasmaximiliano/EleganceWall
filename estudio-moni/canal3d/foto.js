// node foto.js "escena[&q=media]" salida_prefijo t1,t2,...
const {chromium} = require('playwright'); const path = require('path');
(async () => { const [esc, out, ts] = process.argv.slice(2);
  const b = await chromium.launch({args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files']});
  const p = await b.newPage({viewport: {width: 1920, height: 1080}}); p.on('pageerror', e => console.error('pageerror', e.message)); p.on('console', m => m.type() === 'error' && console.error(m.text()));
  await p.goto('file://' + path.resolve(__dirname, 'plano.html') + '?esc=' + esc); await p.waitForFunction(() => window.listo, null, {timeout: 180000});
  for (const t of ts.split(',')) { const t0 = Date.now(); await p.evaluate(t => window.renderAt(+t), t); await p.screenshot({path: `${out}_${t}.jpg`, type: 'jpeg', quality: 88}); console.log(t, Date.now() - t0, 'ms') }
  await b.close() })();

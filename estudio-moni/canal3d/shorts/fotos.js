// node shorts/fotos.js [ids]  → out/shorts/<id>/fotos/NN.jpg: un cuadro (mitad) por toma, para revisar encuadres
const {chromium} = require('playwright'), path = require('path'), fs = require('fs');
const FL = ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files'];
const ids = process.argv[2] ? process.argv[2].split(',') : fs.readdirSync('out/shorts').filter(d => fs.existsSync(`out/shorts/${d}/plan.json`)), solo = process.argv[3]?.split(',').map(Number);
(async () => { const b = await chromium.launch({args: FL}); const cola = [];
  for (const id of ids) { const P = JSON.parse(fs.readFileSync(`out/shorts/${id}/plan.json`)); fs.mkdirSync(`out/shorts/${id}/fotos`, {recursive: true}); P.tomas.forEach((t, j) => { if (!solo || solo.includes(j)) cola.push([id, P, t, j]) }) }
  await Promise.all([1, 2, 3, 4].map(async () => { for (let c; (c = cola.shift());) { const [id, P, t, j] = c;
    const p = await b.newPage({viewport: {width: 1080, height: 1920}}); p.on('pageerror', e => console.error(id, j, e.message));
    try { await p.goto('file://' + path.resolve('plano_v.html') + `?esc=${P.ep}&q=borrador&toma=${t.k}&dur=${t.dur.toFixed(3)}&p=${encodeURIComponent(JSON.stringify(t.p || {}))}&f=${t.aj.f}&px=${t.aj.px}&py=${t.aj.py}`);
      await p.waitForFunction(() => window.listo, null, {timeout: 120000}); await p.evaluate(x => window.renderAt(x), (t.l0 + t.n * .6) / P.fps);
      await p.screenshot({path: `out/shorts/${id}/fotos/${String(j).padStart(2, '0')}.jpg`, type: 'jpeg', quality: 85}) } catch (e) { console.log('FALLO', id, j, t.k, e.message.split('\n')[0]) }
    await p.close() } })); await b.close() })();

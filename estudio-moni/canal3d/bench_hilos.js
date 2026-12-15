// ¿Cuántos cuadros por segundo saca la máquina con N páginas en paralelo? (throughput real, render + captura)
// node bench_hilos.js "heladeria_calle&q=alta" N cuadros [flags extra separados por coma]
const {chromium} = require('playwright'); const path = require('path');
const [esc = 'heladeria_calle&q=alta', N = '1', K = '6', extra = '', modo = 'separados'] = process.argv.slice(2);
(async () => {
  const args = ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files', ...extra.split(',').filter(Boolean)];
  const bs = []; const pages = [];
  for (let i = 0; i < +N; i++) { const b = modo === 'mismo' && bs[0] ? bs[0] : await chromium.launch({args}); if (!bs.includes(b)) bs.push(b); const p = await b.newPage({viewport: {width: 1920, height: 1080}});
    await p.goto('file://' + path.resolve(__dirname, 'plano.html') + '?esc=' + esc); pages.push(p) }
  for (const p of pages) { await p.waitForFunction(() => window.listo, null, {timeout: 300000}); await p.evaluate(() => window.renderAt(0)); await p.screenshot({type: 'jpeg', quality: 92}) }
  const t0 = Date.now();
  await Promise.all(pages.map(async (p, w) => { for (let i = 0; i < +K; i++) { await p.evaluate(t => window.renderAt(t), (w * 100 + i) / 30); await p.screenshot({type: 'jpeg', quality: 92}) } }));
  const s = (Date.now() - t0) / 1000, fr = +N * +K;
  console.log(JSON.stringify({esc, N: +N, frames: fr, s, s_por_cuadro: +(s / fr).toFixed(3), extra, modo}));
  for (const b of bs) await b.close();
})();

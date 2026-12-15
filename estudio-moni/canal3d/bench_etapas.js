// Perfil por etapa del render de un cuadro (WebGL, GTAO, Bokeh, captura).
// node bench_etapas.js "hud_demo&q=alta" [t=9] [reps=3] [flags=angle|gl]
const {chromium} = require('playwright'); const path = require('path');
const [esc = 'hud_demo&q=alta', T = '9', REPS = '3', FL = 'angle'] = process.argv.slice(2);
const FLAGS = {
  angle: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files'],
  gl: ['--use-gl=angle', '--use-angle=swiftshader-webgl', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files'],
  novsync: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files', '--disable-gpu-vsync', '--disable-frame-rate-limit'],
}[FL];
(async () => {
  const b = await chromium.launch({args: FLAGS});
  const p = await b.newPage({viewport: {width: 1920, height: 1080}}); p.on('pageerror', e => console.error('pageerror', e.message));
  await p.goto('file://' + path.resolve(__dirname, 'plano.html') + '?esc=' + esc); await p.waitForFunction(() => window.listo, null, {timeout: 180000});
  console.log(await p.evaluate(() => { const g = window.M.R.getContext(); const d = g.getExtension('WEBGL_debug_renderer_info'); return d ? g.getParameter(d.UNMASKED_RENDERER_WEBGL) : '?' }));
  const t = +T;
  await p.evaluate(t => window.renderAt(t), t);
  const r = await p.evaluate(({t, reps}) => {
    const {M, ESC} = window; const {R, S, C, cam, ao, dof} = M; const g = R.getContext(); const px = new Uint8Array(4);
    const sync = () => g.readPixels(0, 0, 1, 1, g.RGBA, g.UNSIGNED_BYTE, px);
    const tm = f => { const a = []; for (let i = 0; i < reps; i++) { sync(); const t0 = performance.now(); f(); sync(); a.push(performance.now() - t0) } a.sort((x, y) => x - y); return Math.round(a[a.length >> 1]) };
    ESC.camara(t);
    const out = {};
    out.sombra_y_escena = tm(() => { R.shadowMap.needsUpdate = true; R.setRenderTarget(null); R.render(S, cam) });
    const au = R.shadowMap.autoUpdate; R.shadowMap.autoUpdate = false;
    out.escena_sin_sombra_update = tm(() => { R.setRenderTarget(null); R.render(S, cam) });
    R.shadowMap.autoUpdate = au;
    const passes = C.passes.slice();
    const set = on => passes.forEach(ps => ps.enabled = on.includes(ps.constructor.name));
    set(['RenderPass', 'OutputPass']); out.composer_base = tm(() => C.render());
    if (ao) { set(['RenderPass', 'GTAOPass', 'OutputPass']); out.composer_gtao = tm(() => C.render()) }
    if (dof) { set(['RenderPass', 'BokehPass', 'OutputPass']); out.composer_bokeh = tm(() => C.render()) }
    set(passes.map(p => p.constructor.name)); out.composer_todo = tm(() => C.render());
    out.renderAt = tm(() => window.renderAt(t));
    out.hud_update = tm(() => ESC.hud?.update(t));
    out.readPixels_full = tm(() => { const b = new Uint8Array(1920 * 1080 * 4); g.readPixels(0, 0, 1920, 1080, g.RGBA, g.UNSIGNED_BYTE, b) });
    out.passes = passes.map(p => p.constructor.name).join('+');
    return out;
  }, {t, reps: +REPS});
  const tm = async f => { const a = []; for (let i = 0; i < +REPS; i++) { const t0 = Date.now(); await f(); a.push(Date.now() - t0) } a.sort((x, y) => x - y); return a[a.length >> 1] };
  r.shot_jpeg92 = await tm(() => p.screenshot({type: 'jpeg', quality: 92}));
  r.shot_png = await tm(() => p.screenshot({type: 'png'}));
  r.toDataURL_jpeg = await tm(() => p.evaluate(() => window.M.R.domElement.toDataURL('image/jpeg', .92).length));
  r.render_mas_shot = await tm(async () => { await p.evaluate(t => window.renderAt(t), t); await p.screenshot({type: 'jpeg', quality: 92}) });
  console.log(JSON.stringify(r, null, 1));
  await b.close();
})();

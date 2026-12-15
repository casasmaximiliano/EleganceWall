// Render del piloto: tomas 3D (EDL) + capa HUD transparente + concatenado. El audio se mezcla aparte (piloto/mezcla.py).
// node render_piloto.js [calidad=alta] [workers=3] [lang=en] [soloHud]
const {chromium} = require('playwright'); const {spawn, execFileSync} = require('child_process'); const path = require('path'), fs = require('fs');
const [Q = 'alta', WK = '3', LANG = 'en', SOLO = ''] = process.argv.slice(2); const FPS = 30;
const OUT = path.resolve(__dirname, 'out/piloto'); const TOM = OUT + '/tomas', HUD = OUT + '/hud_' + LANG; fs.mkdirSync(TOM, {recursive: true}); fs.mkdirSync(HUD, {recursive: true});
const FLAGS = ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files'];
(async () => {
  // EDL se lee del módulo ES con un parse simple (el módulo importa cosas del navegador)
  const src = fs.readFileSync(path.join(__dirname, 'escenas/ep01_piloto_hud.js'), 'utf8');
  const edl = eval(src.match(/export const EDL = (\[[\s\S]*?\]\]);/)[1]); const dur = +src.match(/export const DUR = ([\d.]+)/)[1];
  const tomas = edl.map(([k, t0], i) => ({k, t0, d: (i + 1 < edl.length ? edl[i + 1][1] : dur) - t0}));
  // frames globales: el cuadro i pertenece a la toma cuyo [t0, t1) contiene i/FPS
  const N = Math.round(dur * FPS); for (const tm of tomas) { tm.a = Math.round(tm.t0 * FPS); }
  tomas.forEach((tm, i) => tm.n = (i + 1 < tomas.length ? tomas[i + 1].a : N) - tm.a);
  const b = await chromium.launch({args: FLAGS}); const t0 = Date.now();
  const SOLO_T = process.env.TOMAS ? process.env.TOMAS.split(',') : null;   // TOMAS=A,B re-renderiza solo esas
  if (!SOLO) { const cola = tomas.filter(tm => !SOLO_T || SOLO_T.includes(tm.k)).sort((x, y) => y.n - x.n);
    await Promise.all(Array.from({length: +WK}, async () => { for (let tm; (tm = cola.shift());) {
      const f = `${TOM}/${tm.k}.mp4`; const p = await b.newPage({viewport: {width: 1920, height: 1080}}); p.on('pageerror', e => console.error(tm.k, e.message));
      await p.goto('file://' + path.resolve(__dirname, 'plano.html') + `?esc=ep01_piloto&q=${Q}&toma=${tm.k}`); await p.waitForFunction(() => window.listo, null, {timeout: 180000});
      const ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', f]); const done = new Promise(r => ff.on('close', r));
      for (let i = 0; i < tm.n; i++) { await p.evaluate(t => window.renderAt(t), i / FPS); const buf = await p.screenshot({type: 'jpeg', quality: 94}); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)) }
      ff.stdin.end(); await done; await p.close(); console.log('toma', tm.k, tm.n, 'cuadros', Math.round((Date.now() - t0) / 1000) + 's') } })); }
  // capa HUD con alfa
  { const p = await b.newPage({viewport: {width: 1920, height: 1080}}); p.on('pageerror', e => console.error('hud', e.message));
    await p.goto('file://' + path.resolve(__dirname, 'hud.html') + `?hud=ep01_piloto_hud&lang=${LANG}`); await p.waitForFunction(() => window.listo, null, {timeout: 60000});
    for (let i = 0; i < N; i++) { await p.evaluate(t => window.renderAt(t), i / FPS); await p.screenshot({path: `${HUD}/${String(i).padStart(5, '0')}.png`, omitBackground: true}) }
    console.log('hud', N, 'cuadros', Math.round((Date.now() - t0) / 1000) + 's') }
  await b.close();
  fs.writeFileSync(OUT + '/tomas.txt', tomas.map(tm => `file '${TOM}/${tm.k}.mp4'`).join('\n'));
  execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', OUT + '/tomas.txt', '-framerate', String(FPS), '-i', `${HUD}/%05d.png`,
    '-filter_complex', '[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]', '-map', '[v]', '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', `${OUT}/piloto_video_${LANG}.mp4`]);
  console.log('listo', `${OUT}/piloto_video_${LANG}.mp4`, Math.round((Date.now() - t0) / 1000) + 's') })();

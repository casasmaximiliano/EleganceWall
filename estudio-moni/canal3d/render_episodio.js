// Render de un episodio a partir de out/<ep>/edl.json (episodio.py): tomas 3D en paralelo + capa HUD con alfa + video final.
// node render_episodio.js ep01 [calidad=alta] [workers=4] [lang=en]
//   TOMAS=3,7,12 re-renderiza solo esas (índices del EDL) · SOLOHUD=1 solo HUD + armado
// Se reanuda solo: una toma ya hecha con los mismos parámetros (marca .ok) no se repite.
const {chromium} = require('playwright'); const {spawn, execFileSync} = require('child_process'); const path = require('path'), fs = require('fs');
const [EP = 'ep01', Q = 'alta', WK = '4', LANG = 'en'] = process.argv.slice(2);
const OUT = path.resolve(__dirname, 'out', EP), TOM = OUT + '/tomas', HUD = OUT + '/hud_' + LANG;
const {dur: DUR, fps: FPS = 24, tomas} = JSON.parse(fs.readFileSync(OUT + '/edl.json', 'utf8'));
const W = 1920, H = 1080;
const FLAGS = ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files'];
fs.mkdirSync(TOM, {recursive: true}); fs.mkdirSync(HUD, {recursive: true});
const N = Math.round(DUR * FPS);
tomas.forEach((tm, i) => { tm.i = i; tm.a = Math.round(tm.t0 * FPS) });
tomas.forEach((tm, i) => { tm.n = (i + 1 < tomas.length ? tomas[i + 1].a : N) - tm.a; tm.f = `${TOM}/${String(i).padStart(3, '0')}_${tm.k}.mp4`;
  tm.marca = JSON.stringify([tm.k, tm.p, tm.n, Q, W]) });
const hecha = tm => fs.existsSync(tm.f) && fs.existsSync(tm.f + '.ok') && fs.readFileSync(tm.f + '.ok', 'utf8') === tm.marca;
(async () => {
  const b = await chromium.launch({args: FLAGS}); const t0 = Date.now(); const solo = process.env.TOMAS ? process.env.TOMAS.split(',').map(Number) : null;
  if (!process.env.SOLOHUD) {
    const cola = tomas.filter(tm => tm.n > 0 && (solo ? solo.includes(tm.i) : !hecha(tm))).sort((x, y) => y.n - x.n); let hechas = 0; const total = cola.length;
    await Promise.all(Array.from({length: +WK}, async () => { for (let tm; (tm = cola.shift());) {
      const p = await b.newPage({viewport: {width: W, height: H}}); p.on('pageerror', e => console.error(tm.i, tm.k, e.message)); try {
      const url = 'file://' + path.resolve(__dirname, 'plano.html') + `?esc=${EP}&q=${Q}&toma=${encodeURIComponent(tm.k)}&dur=${(tm.n / FPS).toFixed(3)}&p=${encodeURIComponent(JSON.stringify(tm.p || {}))}`;
      await p.goto(url); await p.waitForFunction(() => window.listo, null, {timeout: 240000});
      const ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-vf', `scale=1920:1080:flags=lanczos`, '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', tm.f]); const done = new Promise(r => ff.on('close', r));
      for (let i = 0; i < tm.n; i++) { await p.evaluate(t => window.renderAt(t), i / FPS); const buf = await p.screenshot({type: 'jpeg', quality: 94}); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)) }
      ff.stdin.end(); await done; await p.close(); fs.writeFileSync(tm.f + '.ok', tm.marca);
      console.log(`toma ${tm.i} ${tm.k} ${tm.n} cuadros · ${++hechas}/${total} · ${Math.round((Date.now() - t0) / 60000)} min`)
      } catch (e) { console.log(`FALLO toma ${tm.i} ${tm.k}: ${String(e.message).split('\n')[0]}`); await p.close().catch(() => {}); tm.intentos = (tm.intentos || 0) + 1; if (tm.intentos < 2) cola.push(tm) } } }));
    const faltan = tomas.filter(tm => tm.n > 0 && !hecha(tm)); if (faltan.length && !solo) { console.log('FALTAN', faltan.map(tm => tm.i + ' ' + tm.k).join(', ')); await b.close(); process.exit(2) } }
  if (!process.env.SINHUD) { for (const f of fs.readdirSync(HUD)) fs.unlinkSync(HUD + '/' + f);
    // el HUD es función pura de t: se reparte por bloques entre WK páginas
    const B = 240, bl = Array.from({length: Math.ceil(N / B)}, (_, i) => i * B);
    await Promise.all(Array.from({length: +WK}, async () => { const p = await b.newPage({viewport: {width: 1920, height: 1080}}); p.on('pageerror', e => console.error('hud', e.message));
      await p.goto('file://' + path.resolve(__dirname, 'hud.html') + `?hud=episodio_hud&ep=${EP}&lang=${LANG}`); await p.waitForFunction(() => window.listo, null, {timeout: 60000});
      for (let i0; (i0 = bl.shift()) !== undefined;) { for (let i = Math.max(0, i0 - 6); i < i0; i++) await p.evaluate(t => window.renderAt(t), i / FPS);   // precalienta: los callouts miden su ancho en el cuadro anterior
        for (let i = i0; i < Math.min(N, i0 + B); i++) { await p.evaluate(t => window.renderAt(t), i / FPS); await p.screenshot({path: `${HUD}/${String(i).padStart(6, '0')}.png`, omitBackground: true}) } }
      await p.close() }));
    console.log('hud', N, 'cuadros', Math.round((Date.now() - t0) / 60000), 'min') }
  await b.close();
  fs.writeFileSync(OUT + '/tomas.txt', tomas.filter(tm => tm.n > 0).map(tm => `file '${tm.f}'`).join('\n'));
  execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', OUT + '/tomas.txt', '-framerate', String(FPS), '-i', `${HUD}/%06d.png`,
    '-filter_complex', '[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]', '-map', '[v]', '-r', String(FPS), '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', `${OUT}/video_${LANG}.mp4`]);
  const wav = `${OUT}/mezcla_${LANG}.wav`;
  if (fs.existsSync(wav)) execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-i', `${OUT}/video_${LANG}.mp4`, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', `${OUT}/${EP}_${LANG}.mp4`]);
  console.log('listo', OUT, Math.round((Date.now() - t0) / 60000), 'min') })();

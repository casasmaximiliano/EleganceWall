// node shorts/render.js [workers=4] [ids]  → out/shorts/<id>/<id>.mp4 (1080x1920). Se reanuda: cada toma lista deja su .ok; el HUD y el armado se hacen al completar cada short.
// SOLOHUD=1: rehace solo subtítulos + armado.
const {chromium} = require('playwright'), {spawn, execFileSync} = require('child_process'), path = require('path'), fs = require('fs');
const WK = +(process.argv[2] || 4), ids = (process.argv[3] || 'ep01_s1,ep01_s5,ep02_s1,ep01_s4,ep02_s4,ep01_s3,ep02_s3,ep01_s2,ep02_s2').split(',');
const FL = ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files'], t0 = Date.now(), min = () => Math.round((Date.now() - t0) / 60000);
const D = {}; for (const id of ids) { const P = D[id] = JSON.parse(fs.readFileSync(`out/shorts/${id}/plan.json`)); fs.mkdirSync(`out/shorts/${id}/tomas`, {recursive: true});
  P.tomas.forEach((t, j) => { t.f = `out/shorts/${id}/tomas/${String(j).padStart(2, '0')}.mp4`; t.marca = JSON.stringify([t.k, t.p, t.l0, t.n, t.dur, t.aj]) }) }
const hecha = t => fs.existsSync(t.f + '.ok') && fs.readFileSync(t.f + '.ok', 'utf8') === t.marca;
const enc = (inp, sal) => { const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '24', '-c:v', inp, '-i', '-', ...sal]); ff.fin = new Promise((r, x) => ff.on('close', c => c ? x(new Error('ffmpeg ' + c)) : r())); return ff };
(async () => { const b = await chromium.launch({args: FL});
  async function armar(id) { const P = D[id], d = `out/shorts/${id}`; const p = await b.newPage({viewport: {width: 1080, height: 1920}}); p.on('pageerror', e => console.error('hud', e.message));
    await p.goto('file://' + path.resolve('hud_v.html') + '?id=' + id); await p.waitForFunction(() => window.listo, null, {timeout: 60000});
    fs.writeFileSync(d + '/lista.txt', P.tomas.map(t => `file '${path.resolve(t.f)}'`).join('\n'));
    const ff = enc('png', ['-f', 'concat', '-safe', '0', '-i', d + '/lista.txt', '-i', d + '/audio.wav', '-filter_complex', '[1:v][0:v]overlay=0:0:format=auto,format=yuv420p[v]', '-map', '[v]', '-map', '2:a', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-c:a', 'aac', '-b:a', '256k', '-frames:v', String(P.n), '-movflags', '+faststart', `${d}/${id}.mp4`]);
    for (let i = 0; i < P.n; i++) { await p.evaluate(t => window.renderAt(t), i / 24); const x = await p.screenshot({omitBackground: true}); if (!ff.stdin.write(x)) await new Promise(r => ff.stdin.once('drain', r)) }
    ff.stdin.end(); await ff.fin; await p.close(); console.log('LISTO', id, min(), 'min') }
  if (process.env.SOLOHUD) { await Promise.all(ids.map(armar)); await b.close(); return }
  const cola = ids.flatMap(id => D[id].tomas.filter(t => !hecha(t)).map(t => [id, t])), tot = cola.length; let h = 0; const armados = new Set();
  const cerrar = async id => { if (!armados.has(id) && D[id].tomas.every(hecha)) { armados.add(id); await armar(id) } };
  for (const id of ids) await cerrar(id);
  await Promise.all(Array.from({length: WK}, async () => { for (let c; (c = cola.shift());) { const [id, t] = c, P = D[id]; const p = await b.newPage({viewport: {width: 1080, height: 1920}}); p.on('pageerror', e => console.error(id, t.k, e.message));
    try { await p.goto('file://' + path.resolve('plano_v.html') + `?esc=${P.ep}&q=media&toma=${t.k}&dur=${t.dur.toFixed(3)}&p=${encodeURIComponent(JSON.stringify(t.p || {}))}&f=${t.aj.f}&px=${t.aj.px}&py=${t.aj.py}`);
      await p.waitForFunction(() => window.listo, null, {timeout: 240000}); const ff = enc('mjpeg', ['-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', t.f]);
      for (let i = 0; i < t.n; i++) { await p.evaluate(x => window.renderAt(x), (t.l0 + i) / 24); const x = await p.screenshot({type: 'jpeg', quality: 94}); if (!ff.stdin.write(x)) await new Promise(r => ff.stdin.once('drain', r)) }
      ff.stdin.end(); await ff.fin; fs.writeFileSync(t.f + '.ok', t.marca); console.log(id, t.k, t.n, `${++h}/${tot}`, min(), 'min'); await p.close(); await cerrar(id)
    } catch (e) { console.log('FALLO', id, t.k, e.message.split('\n')[0]); await p.close().catch(() => {}); if ((t.x = (t.x || 0) + 1) < 3) cola.push(c) } } }));
  await b.close(); const f = ids.filter(id => !armados.has(id)); console.log(f.length ? 'FALTAN ' + f : 'TODO LISTO', min(), 'min') })();

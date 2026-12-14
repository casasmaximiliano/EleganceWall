// Muestras del canal nuevo. node render.js CLAVE [--stills 1,5,9] [--workers 3]
const {chromium} = require('playwright'); const {spawn, execFileSync} = require('child_process');
const fs = require('fs'), path = require('path'); const HERE = __dirname, OUT = path.join(HERE, 'out'), FPS = 30;
const args = process.argv.slice(2), key = args[0], opt = n => { const i = args.indexOf(n); return i >= 0 ? args[i + 1] : null };
const T = JSON.parse(fs.readFileSync(path.join(OUT, key + '_tiempos.json'), 'utf8')); T.clave = key; const TOTAL = T.dur + 3;
(async () => {
  const b = await chromium.launch();
  const mk = async () => { const p = await b.newPage({viewport: {width: 1920, height: 1080}}); p.on('pageerror', e => console.error('pageerror', e.message)); p.on('console', m => m.type() === 'error' && console.error(m.text()));
    await p.goto('file://' + path.join(HERE, 'pov.html')); await p.evaluate(() => document.fonts.ready); await p.evaluate(d => window.setup(d), T); return p };
  if (opt('--stills')) { const p = await mk(); fs.mkdirSync(path.join(OUT, 'stills'), {recursive: true});
    for (const s of opt('--stills').split(',')) { await p.evaluate(t => window.frame(t), +s); await p.screenshot({path: path.join(OUT, 'stills', `${key}_${s}.jpg`), type: 'jpeg', quality: 80}) } await b.close(); return }
  const workers = +(opt('--workers') || 3), frames = Math.ceil(TOTAL * FPS), per = Math.ceil(frames / workers), parts = [], tmp = path.join(OUT, 'tmp_' + key); fs.mkdirSync(tmp, {recursive: true});
  await Promise.all(Array.from({length: workers}, async (_, w) => { const a = w * per, z = Math.min(frames, a + per); if (a >= z) return; const f = path.join(tmp, `p${w}.mp4`); parts[w] = f; const p = await mk();
    const ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', f]);
    const done = new Promise(r => ff.on('close', r));
    for (let i = a; i < z; i++) { await p.evaluate(t => window.frame(t), i / FPS); const buf = await p.screenshot({type: 'jpeg', quality: 92}); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)) }
    ff.stdin.end(); await done; await p.close() }));
  await b.close(); const list = path.join(tmp, 'l.txt'); fs.writeFileSync(list, parts.filter(Boolean).map(f => `file '${f}'`).join('\n'));
  const audio = fs.existsSync(path.join(OUT, key + '_mix.wav')) ? path.join(OUT, key + '_mix.wav') : path.join(OUT, key + '.wav');
  execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', list, '-i', audio, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', path.join(OUT, key + '.mp4')]);
  console.log('listo', key);
})();

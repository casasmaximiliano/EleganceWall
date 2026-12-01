// Renderiza los videos explicativos (sin personajes).
// node render_explica.js e01_gta6 [--workers 4] [--stills 5,60] [--short] [--thumb]
//   (normal) 1920x1080 a 30 fps · --short: los beats META.short en vertical 1080x1920 · --thumb: miniatura 1280x720
const {chromium} = require('playwright');
const {spawn, execFileSync} = require('child_process');
const fs = require('fs'), path = require('path');
const HERE = __dirname, OUT = path.join(HERE, 'out'), FPS = 30;
const args = process.argv.slice(2), slug = args[0];
const opt = k => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : null };
const workers = +(opt('--workers') || 4), SHORT = args.includes('--short');
const TL = JSON.parse(fs.readFileSync(path.join(OUT, 'timeline', `${slug}.json`), 'utf8'));
const W = SHORT ? 1080 : 1920, H = SHORT ? 1920 : 1080;

// Short: recorta la línea de tiempo a los beats elegidos y arma su audio
let t0 = 0, t1 = TL.total;
if (SHORT) {
  const beats = TL.scenes.filter(s => s.type === 'beat'), [a, b] = TL.meta.short;
  t0 = beats[a].start; t1 = beats[b].start + beats[b].audio + .6;
}
const browserArgs = [];
async function page(browser) {
  const p = await browser.newPage({viewport: {width: W, height: H}});
  p.on('pageerror', e => console.error('pageerror', e.message));
  await p.goto('file://' + path.join(HERE, 'explica.html'));
  await p.evaluate(({tl, o}) => window.setup(tl, o), {tl: TL, o: {w: W, h: H, cta: SHORT ? (TL.meta.cta || 'Video completo en el canal 👆') : null}});
  return p;
}
(async () => {
  const browser = await chromium.launch({args: browserArgs});
  if (args.includes('--thumb') && fs.existsSync(path.join(HERE, 'miniaturas', `${TL.meta.slug}.html`))) {  // miniatura ilustrada hecha a mano
    const p = await browser.newPage({viewport: {width: 1280, height: 720}}); await p.goto('file://' + path.join(HERE, 'miniaturas', `${TL.meta.slug}.html`)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    const f = path.join(OUT, 'thumbs', `${slug}.jpg`); await p.screenshot({path: f, type: 'jpeg', quality: 93}); console.log('ok', f); await browser.close(); return;
  }
  if (args.includes('--thumb')) {
    const p = await browser.newPage({viewport: {width: 1280, height: 720}}); await p.goto('file://' + path.join(HERE, 'explica.html'));
    await p.evaluate(m => m.v2 ? window.thumb2(m) : window.thumb(m), TL.meta.miniatura);
    const f = path.join(OUT, 'thumbs', `${slug}.jpg`); await p.screenshot({path: f, type: 'jpeg', quality: 92}); console.log('ok', f);
    await browser.close(); return;
  }
  const stills = opt('--stills');
  if (stills) {
    const p = await page(browser);
    for (const s of stills.split(',').map(Number)) { await p.evaluate(t => window.frame(t), t0 + s); await p.screenshot({path: path.join(OUT, 'stills', `${slug}${SHORT ? '_short' : ''}_${s}.jpg`), type: 'jpeg', quality: 85}) }
    await browser.close(); console.log('stills ok'); return;
  }
  const frames = Math.ceil((t1 - t0) * FPS), per = Math.ceil(frames / workers), parts = [];
  const tmp = path.join(OUT, 'tmp', slug + (SHORT ? '_short' : '')); fs.mkdirSync(tmp, {recursive: true});
  const st = Date.now();
  await Promise.all(Array.from({length: workers}, async (_, w) => {
    const a = w * per, b = Math.min(frames, a + per); if (a >= b) return;
    const file = path.join(tmp, `p${w}.mp4`); parts[w] = file;
    const p = await page(browser);
    const ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', String(FPS), file]);
    let err = ''; ff.stderr.on('data', d => err += d); const done = new Promise((res, rej) => ff.on('close', c => c === 0 ? res() : rej(new Error(err))));
    for (let f = a; f < b; f++) {
      await p.evaluate(t => window.frame(t), t0 + f / FPS);
      const buf = await p.screenshot({type: 'jpeg', quality: 92});
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if ((f - a) % (FPS * 30) === 0) console.log(`[w${w}] ${((f - a) / FPS).toFixed(0)}s de ${((b - a) / FPS).toFixed(0)}s · ${((Date.now() - st) / 60000).toFixed(1)} min`);
    }
    ff.stdin.end(); await done; await p.close();
  }));
  await browser.close();
  const list = path.join(tmp, 'list.txt'); fs.writeFileSync(list, parts.filter(Boolean).map(f => `file '${path.resolve(f)}'`).join('\n'));
  const out = path.join(OUT, 'mp4', `${slug}${SHORT ? '_short' : ''}.mp4`);
  const audio = path.join(OUT, 'audio', `${slug}.wav`);
  execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', list, '-ss', String(t0), '-t', String(t1 - t0), '-i', audio,
    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', `loudnorm=I=-14:TP=-1.5:LRA=11${SHORT ? `,afade=t=out:st=${(t1 - t0 - .6).toFixed(2)}:d=0.6` : ''}`, '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', out]);
  console.log('listo', out, ((Date.now() - st) / 60000).toFixed(1), 'min');
})();

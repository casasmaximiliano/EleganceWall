// node clip.js pagina.html salida.mp4 segundos [workers]
const {chromium} = require('playwright'); const {spawn, execFileSync} = require('child_process'); const path = require('path'), fs = require('fs');
const [page, out, dur, wk] = process.argv.slice(2); const FPS = 30, N = Math.round(+dur * FPS), W = +(wk || 3), per = Math.ceil(N / W);
(async () => { const b = await chromium.launch({args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files']});
  const parts = [];
  await Promise.all(Array.from({length: W}, async (_, w) => { const a = w * per, z = Math.min(N, a + per); if (a >= z) return; const f = `/tmp/clip_p${w}.mp4`; parts[w] = f;
    const p = await b.newPage({viewport: {width: 1920, height: 1080}}); await p.goto('file://' + path.resolve(__dirname, 'plano.html') + '?esc=' + page); await p.waitForFunction(() => window.listo, null, {timeout: 120000});
    const ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', f]); const done = new Promise(r => ff.on('close', r));
    for (let i = a; i < z; i++) { await p.evaluate(t => window.renderAt(t), i / FPS); const buf = await p.screenshot({type: 'jpeg', quality: 92}); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)) }
    ff.stdin.end(); await done }));
  await b.close(); fs.writeFileSync('/tmp/clip_l.txt', parts.filter(Boolean).map(f => `file '${f}'`).join('\n'));
  execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', '/tmp/clip_l.txt', '-c', 'copy', '-movflags', '+faststart', out]); console.log('listo', out) })();

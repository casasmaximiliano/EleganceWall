const {chromium} = require('playwright'); const path = require('path');
const OUT = process.argv[2];
(async () => {
  const b = await chromium.launch({args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']});
  for (const st of (process.argv[3] || 'v1,v2').split(',')) {
    const p = await b.newPage({viewport: {width: 1920, height: 1080}}); p.on('pageerror', e => console.error('pageerror', e.message));
    await p.goto('file://' + path.join(__dirname, 'page.html') + (st === 'v2' ? '?style=v2' : ''));
    const cast = JSON.parse(process.argv[4] || '{"moni":"flota","centavito":"frente","chip":"centro"}');
    const tl = {scenes: [{type: 'line', start: 0, dur: 9, audio: .01, kind: 'moni', text: '.', ex: {moni: 'happy'}}]};
    const shot = {start: 0, end: 9, loc: 'depto', cast, gesture: {moni: 'open', chip: 'wave', robot: 'wave'}, push: 0, cam: '_p'};
    await p.evaluate(({tl, shot}) => window.setup3d({tl, shots: [shot]}).then(() => { M3.lugar('depto').cams._p = {p: [-.2, 3.4, 11.5], look: [-2.8, 2.2, .6], fov: 38} }), {tl, shot});
    await p.addStyleTag({content: '#ov{display:none!important}'});
    const t0 = Date.now(); await p.evaluate(() => window.frame3d(1.6)); await p.evaluate(() => window.frame3d(1.65)); console.log(st, 'ms/frame', (Date.now() - t0) / 2);
    await p.screenshot({path: `${OUT}/${process.argv[5] || 'estilo'}_${st}.png`});
  }
  await b.close();
})();

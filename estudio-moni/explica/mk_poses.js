// Genera PNG transparentes de los personajes 2D (del renderizador de Shorts) para usarlos en los videos largos.
// Uso: node mk_poses.js   → explica/poses/<tipo>_<expresión>.png
const {chromium} = require('playwright'); const path = require('path');
const POSES = [['moni', 'happy'], ['moni', 'shock'], ['moni', 'think'], ['moni', 'wave'], ['moni', 'angry'], ['moni', 'worried'],
  ['cart', 'sly'], ['cart', 'worried'], ['bag', 'sly'], ['bag', 'worried'], ['phone', 'sly'], ['card', 'sly'], ['tag', 'sly'], ['tag', 'worried']];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 600, height: 700}});
  await p.goto('file://' + path.join(__dirname, '..', 'video', 'renderer.html'));
  for (const [k, ex] of POSES) {
    await p.evaluate(([k, ex]) => { document.documentElement.style.background = 'transparent'; document.body.style.background = 'transparent'; document.getElementById('stage').style.display = 'none';
      let d = document.getElementById('pose'); if (!d) { d = document.createElement('div'); d.id = 'pose'; document.body.appendChild(d) }
      d.className = 'actor ex-' + (ex === 'wave' ? 'happy ex-wave' : ex); d.style.cssText = 'position:absolute;left:40px;top:40px;width:500px';
      d.innerHTML = charSVG(k); const arm = d.querySelector('.arm-r'); if (arm && ex === 'wave') arm.style.transform = 'rotate(18deg)' }, [k, ex]);
    await p.locator('#pose').screenshot({path: path.join(__dirname, 'poses', `${k}_${ex}.png`), omitBackground: true});
  }
  await b.close(); console.log('ok', POSES.length);
})();

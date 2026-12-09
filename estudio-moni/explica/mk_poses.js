// Genera PNG transparentes de los personajes 2D (del renderizador de Shorts) para usarlos en los videos largos.
// Uso: node mk_poses.js   → explica/poses/<tipo>_<expresión>.png
const {chromium} = require('playwright'); const path = require('path');
const POSES = [['moni', 'happy'], ['moni', 'shock'], ['moni', 'think'], ['moni', 'wave'], ['moni', 'angry'], ['moni', 'worried'], ['moni', 'sly'], ['peso', 'happy'], ['peso', 'shock'], ['peso', 'think'], ['peso', 'wave'], ['peso', 'angry'], ['peso', 'worried'], ['peso', 'sly'], ['centavito', 'happy'], ['centavito', 'shock'], ['centavito', 'think'], ['centavito', 'wave'], ['centavito', 'angry'], ['centavito', 'worried'], ['centavito', 'sly'], ['tag', 'sly'], ['tag', 'worried'], ['tag', 'happy'], ['tag', 'shock'], ['card', 'sly'], ['card', 'worried'], ['card', 'happy'], ['card', 'shock'], ['cart', 'sly'], ['cart', 'worried'], ['cart', 'happy'], ['cart', 'shock'], ['bag', 'sly'], ['bag', 'worried'], ['bag', 'happy'], ['bag', 'shock'], ['phone', 'sly'], ['phone', 'worried'], ['phone', 'happy'], ['phone', 'shock'], ['cuotin', 'sly'], ['cuotin', 'worried'], ['cuotin', 'happy'], ['cuotin', 'shock'], ['fomito', 'sly'], ['fomito', 'worried'], ['fomito', 'happy'], ['fomito', 'shock'], ['car', 'sly'], ['car', 'worried'], ['car', 'happy'], ['car', 'shock'], ['cup', 'sly'], ['cup', 'worried'], ['cup', 'happy'], ['cup', 'shock'], ['bottle', 'sly'], ['bottle', 'worried'], ['bottle', 'happy'], ['bottle', 'shock']];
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

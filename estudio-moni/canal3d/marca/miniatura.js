// Renderer de marca y miniaturas de "You Open a Business" (Playwright + SwiftShader, igual que foto.js).
//
//   node marca/miniatura.js ep01            → marca/ep01_mini_A.png, ep01_mini_B.png (+ comparacion.jpg)
//   node marca/miniatura.js avatar          → marca/avatar.png (3D) + marca/avatar_flat.png
//   node marca/miniatura.js banner          → marca/banner.png
//   node marca/miniatura.js todo            → todo lo anterior
//   node marca/miniatura.js 3d <escena?params> <W> <H> <t> <salida.png> [q]   → solo el render 3D (para iterar)
//   Opción global: --q=media (borrador rápido; por defecto 'alta' = AO + tilt-shift)
//
// Uso como módulo (fórmula de cada episodio):
//   const {miniatura} = require('./marca/miniatura.js');
//   await miniatura({out: 'marca/ep02_mini_A.png', escena: 'mini_lavadero?toma=A', t: 1.2,
//                    numero: '$250,000', color: 'oro', palabras: 'WORTH IT?', lado: 'izq', flecha: {...}, sello: {...}});
const {chromium} = require('playwright'); const path = require('path'); const fs = require('fs');
const RAIZ = path.resolve(__dirname, '..'); const MARCA = __dirname; const RENDER = path.join(MARCA, 'render');
const ARG = process.argv.slice(2); const Qarg = (ARG.find(a => a.startsWith('--q=')) || '--q=alta').slice(4);
fs.mkdirSync(RENDER, {recursive: true});

let _b = null;
async function navegador() { return _b ??= await chromium.launch({args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files']}) }
async function cerrar() { if (_b) await _b.close(); _b = null }

// Render 3D de una escena (escenas/<nombre>.js) a W×H. escena puede traer parámetros: 'mini_heladeria?toma=A&emo=emote-yes'
async function render3d(escena, {W = 1920, H = 1080, t = 1, out, q = Qarg} = {}) {
  const [esc, qs = ''] = escena.split('?'); const b = await navegador();
  const p = await b.newPage({viewport: {width: W, height: H}});
  p.on('pageerror', e => console.error('pageerror', e.message)); p.on('console', m => m.type() === 'error' && console.error(m.text()));
  const url = 'file://' + path.join(RAIZ, 'plano.html') + `?esc=${esc}&q=${q}&W=${W}&H=${H}` + (qs ? '&' + qs : '');
  await p.goto(url); await p.waitForFunction(() => window.listo, null, {timeout: 300000});
  const t0 = Date.now(); await p.evaluate(t => window.renderAt(+t), t);
  await p.screenshot({path: out, type: 'png'}); await p.close(); console.log('3d', escena, `${W}x${H}`, 't=' + t, Date.now() - t0, 'ms →', path.relative(RAIZ, out)); return out }

// Composición HTML (miniatura.html / banner.html / avatar.html) con datos → PNG
async function componer(html, datos, {W, H, out}) {
  const b = await navegador(); const p = await b.newPage({viewport: {width: W, height: H}});
  p.on('pageerror', e => console.error('pageerror', e.message));
  await p.goto('file://' + path.join(MARCA, html)); await p.evaluate(d => window.armar(d), datos);
  await p.waitForFunction(() => window.listo === true, null, {timeout: 60000});
  await p.screenshot({path: out, type: out.endsWith('.jpg') ? 'jpeg' : 'png', ...(out.endsWith('.jpg') ? {quality: 92} : {})}); await p.close(); console.log('html', html, '→', path.relative(RAIZ, out)); return out }

// ======== FÓRMULA DE MINIATURA (una llamada por variante) ========
// escena: 'mini_<negocio>?toma=X' (3D con camaraMini) · t: cuadro de la animación
// numero: el número grande ('$60,000', '5 MONTHS', '−$3,200') · color: 'oro' | 'rojo' | 'verde' | 'blanco'
// sobre: palabra chica arriba del número ('ONLY') · palabras: línea de abajo ('WORTH IT?')  → en total ≤ 3 palabras
// lado: 'izq' | 'der' (dónde va el bloque de texto; el personaje va del otro lado)
// flecha: {x, y, rot, largo} en px de 1280×720 (apunta con la punta hacia rot) · sello: {texto, x, y, rot, color}
// render: true = volver a renderizar el 3D aunque exista marca/render/<nombre>.png
async function miniatura({out, escena, t = 1, render = true, ...datos}) {
  const base = path.join(RENDER, path.basename(out).replace(/\.png$/, '_3d.png'));
  if (render || !fs.existsSync(base)) await render3d(escena, {W: 1920, H: 1080, t, out: base});
  datos.fondo = 'render/' + path.basename(base);
  return componer('miniatura.html', datos, {W: 1280, H: 720, out}) }

// Hoja comparativa: nuestras miniaturas a 168×94 junto a la hoja de la competencia
async function comparacion(mias, {out = path.join(MARCA, 'comparacion.jpg'), refs = path.join(MARCA, 'ref', 'refs.jpg'), titulos = []} = {}) {
  return componer('comparacion.html', {mias: mias.map(m => path.basename(m) + '?v=' + Date.now()), titulos, refs: fs.existsSync(refs) ? 'ref/refs.jpg' : null}, {W: 1400, H: 900, out}) }

// ======== EPISODIOS ========
const EP = {
  ep01: {titulo: 'POV: You Open an Ice Cream Shop With $60,000', variantes: [
    {out: 'ep01_mini_A.png', escena: 'mini_heladeria?toma=A', t: .5, numero: '$60,000', color: 'oro', palabras: 'WORTH IT?', palabrasChip: true, lado: 'izq'},
    {out: 'ep01_mini_B.png', escena: 'mini_heladeria?toma=B', t: .2, sobre: 'ONLY', numero: '5 MONTHS', color: 'oro', lado: 'izq', titulo: 'POV: You Open an Ice Cream Shop That Only Earns 5 Months a Year'},
  ]},
  ep02: {titulo: 'POV: You Open a Food Truck With $75,000', variantes: [
    {out: 'ep02_mini_A.png', escena: 'mini_foodtruck?toma=A', t: .5, numero: '$75,000', color: 'oro', lado: 'izq'},
    {out: 'ep02_mini_B.png', escena: 'mini_foodtruck?toma=B', t: .5, numero: '$63,539', color: 'oro', palabras: 'THE CHEAP PART?', lado: 'izq', numMaxW: 620, titulo: 'Your Life as a Food Truck Owner (Every Real Dollar)'},
  ]},
  ep03: {titulo: 'POV: You Open a Laundromat With $60,000', variantes: [
    {out: 'ep03_mini_A.png', escena: 'mini_lavanderia?toma=A', t: .5, numero: '$60,000', color: 'oro', lado: 'izq', sello: {texto: '−$440,000', x: 60, y: 590, rot: -7}},
    {out: 'ep03_mini_B.png', escena: 'mini_lavanderia?toma=B', t: .2, numero: '$3.63/h', color: 'oro', palabras: 'PASSIVE?', lado: 'izq', numMaxW: 600, titulo: 'Your Life as a Laundromat Owner (Every Real Dollar)'},
    {out: 'ep03_mini_C.png', escena: 'mini_lavanderia?toma=C', t: .5, numero: '$440,000', color: 'oro', lado: 'izq', numMaxW: 600, vineta: .25,
      etiquetas: [{texto: 'YOU', x: 40, y: 215, rot: -6}, {texto: 'It runs itself!', x: 770, y: 70, rot: 3, tipo: 'globo'}],
      flecha: {x: 125, y: 335, rot: 38, largo: 85}, titulo: 'POV: You Buy a $440,000 Laundromat. “It Runs Itself,” He Said'},
  ]},
  ep04: {titulo: 'POV: You Open a Gym With $100,000. Pray Nobody Shows Up', variantes: [
    {out: 'ep04_mini_A.png', escena: 'mini_gimnasio?toma=A', t: .5, numero: '$94,800', color: 'oro', lado: 'izq', numMaxW: 600, vineta: .25,
      etiquetas: [{texto: 'YOU', x: 40, y: 215, rot: -6}, {texto: 'Don’t call them.', x: 690, y: 70, rot: 3, tipo: 'globo'}],
      flecha: {x: 125, y: 335, rot: 38, largo: 85}},
    {out: 'ep04_mini_B.png', escena: 'mini_gimnasio?toma=B', t: .5, numero: '$100,000', color: 'oro', palabras: 'ALL 247?!', palabrasChip: true, lado: 'izq', numMaxW: 640, vineta: .35},
  ]},
  ep05: {titulo: 'POV: Your Boss Gave Your Job to His Son. So You Opened a Coffee Shop Across the Street', variantes: [
    {out: 'ep05_mini_A.png', escena: 'mini_cafe?toma=B', t: .5, numero: '$80,000', color: 'oro', lado: 'izq', numMaxW: 640, vineta: .25,
      etiquetas: [{texto: 'YOU', x: 45, y: 225, rot: -6}, {texto: 'His son', x: 850, y: 70, rot: 4}]},
    {out: 'ep05_mini_B.png', escena: 'mini_cafe?toma=E', t: .5, numero: '$36,000', color: 'oro', lado: 'izq', numMaxW: 600, vineta: .25,
      etiquetas: [{texto: 'YOU', x: 45, y: 225, rot: -6}, {texto: 'Come back.', x: 790, y: 60, rot: 3, tipo: 'globo'}]},
  ]},
  ep06: {titulo: 'POV: Your Boss Laughed When You Quit. So You Started a Cleaning Business With $500', variantes: [
    {out: 'ep06_mini_A.png', escena: 'mini_limpieza?toma=D', t: .5, numero: '$500', color: 'oro', lado: 'izq', vineta: .3,
      etiquetas: [{texto: 'YOU', x: 40, y: 300, rot: -6}, {texto: 'With what?', x: 800, y: 65, rot: 4, tipo: 'globo'}]},
    {out: 'ep06_mini_B.png', escena: 'mini_limpieza?toma=B', t: .5, numero: '$500', color: 'oro', lado: 'izq', vineta: .3, titulo: 'Your Life as a House Cleaner (Your Old Boss Is Still Laughing)',
      etiquetas: [{texto: 'YOU', x: 40, y: 300, rot: -6}, {texto: 'She laughed', x: 690, y: 70, rot: 4}]},
  ]},
  ep07: {titulo: 'POV: Your Brother-in-Law Sold You His "Passive Income" Vending Machines for $8,000', variantes: [
    {out: 'ep07_mini_A.png', escena: 'mini_vending?toma=A', t: .5, numero: '$8,000', color: 'oro', palabras: 'PASSIVE INCOME?', palabrasChip: true, lado: 'izq', numMaxW: 560, vineta: .3,
      etiquetas: [{texto: 'YOU', x: 1030, y: 195, rot: 6}]},
    {out: 'ep07_mini_B.png', escena: 'mini_vending?toma=B', t: .5, numero: '$8,000', color: 'oro', lado: 'izq', numMaxW: 560, vineta: .3,
      etiquetas: [{texto: 'You’re broke.', x: 40, y: 300, rot: -4, tipo: 'globo'}, {texto: 'YOU', x: 1030, y: 160, rot: 6}]},
  ]},
};

async function episodio(id) { const ep = EP[id], outs = [];
  for (const {titulo, ...v} of ep.variantes) outs.push(await miniatura({...v, out: path.join(MARCA, v.out)}));
  await comparacion(outs, {titulos: ep.variantes.map(v => v.titulo || ep.titulo)}); return outs }

// ======== AVATAR Y BANNER ========
async function avatar() {
  const base = await render3d('marca_avatar', {W: 1600, H: 1600, t: .3, out: path.join(RENDER, 'avatar_3d.png')});
  await componer('avatar.html', {fondo: 'render/avatar_3d.png', modo: '3d'}, {W: 800, H: 800, out: path.join(MARCA, 'avatar.png')});
  await componer('avatar.html', {modo: 'plano'}, {W: 800, H: 800, out: path.join(MARCA, 'avatar_flat.png')});
  await componer('avatar.html', {modo: 'prueba', a: 'avatar.png', b: 'avatar_flat.png'}, {W: 900, H: 300, out: path.join(RENDER, 'avatar_prueba.png')}) }
async function banner() {
  await render3d('marca_banner', {W: 2560, H: 1440, t: 1, out: path.join(RENDER, 'banner_3d.png')});
  await componer('banner.html', {fondo: 'render/banner_3d.png'}, {W: 2560, H: 1440, out: path.join(MARCA, 'banner.png')});
  await componer('banner.html', {fondo: 'render/banner_3d.png', guias: true}, {W: 2560, H: 1440, out: path.join(RENDER, 'banner_guias.jpg')}) }

module.exports = {render3d, componer, miniatura, comparacion, episodio, avatar, banner, EP};

if (require.main === module) (async () => {
  const [cmd, ...r] = ARG.filter(a => !a.startsWith('--'));
  try {
    if (cmd === '3d') await render3d(r[0], {W: +r[1], H: +r[2], t: +r[3], out: path.resolve(r[4]), q: r[5] || Qarg});
    else if (cmd === 'avatar') await avatar();
    else if (cmd === 'banner') await banner();
    else if (cmd === 'todo') { await avatar(); await banner(); for (const id of Object.keys(EP)) await episodio(id) }
    else if (EP[cmd]) await episodio(cmd);
    else if (cmd === 'componer' && EP[r[0]]) { const ep = EP[r[0]]; const outs = []; for (const {titulo, ...v} of ep.variantes) outs.push(await miniatura({...v, render: false, out: path.join(MARCA, v.out)})); await comparacion(outs, {titulos: ep.variantes.map(v => v.titulo || ep.titulo)}) }
    else console.log('uso: node marca/miniatura.js ep01|ep02|ep03|ep04|ep05|ep06|ep07|avatar|banner|todo|3d ...');
  } finally { await cerrar() } })();

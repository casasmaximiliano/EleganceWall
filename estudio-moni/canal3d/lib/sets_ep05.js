// EP05 (coffee shop, Pittsburgh) · sets y piezas propias: tu local (teléfonos rotos, obra, café), la calle con los dos locales
// enfrentados, el café de Russ (setCafe + reloj y gancho de llaves) y la cocina de noche. La API está documentada en escenas/ep05_comun.js.
import {kit, P, rnd} from './kit.js';
import {T, SUP} from './iconos.js';
import {sala} from './sala.js';
import * as PR from './props.js';
import {calle} from './calle.js';
import {local, carteles} from './locales.js';
import {luz, contraluz} from './luces.js';
import {nieve, vapor} from './particulas.js';
import {setCafe, cafetera, molinillo, vitrinaPasteles, mostrador, croissant} from './sets_comida.js';
import {cargarFuentes, texCartel} from './sets_lavanderia.js';
import {ySentado} from './tu.js';

const PI = Math.PI;
export const CAFE = {turquesa: '#22a99b', turquesaOsc: '#16756c', crema: '#fff3dd', marron: '#6b4a3a', russ: '#8f3b32', russCrema: '#f3e3c8', oro: '#f5b83d'};
const clamp = v => Math.max(0, Math.min(1, v));
const G = (K, o) => K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, rx: o.rx, rz: o.rz, s: o.s, parent: o.parent});
// textura de canvas que se puede volver a dibujar durante la toma
function lienzoVivo(K, w, h, dibujar, inicial) { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const c = cv.getContext('2d'), tx = new K.THREE.CanvasTexture(cv); tx.colorSpace = K.THREE.SRGBColorSpace; tx.anisotropy = 8; let ult;
  const poner = (...a) => { const k = JSON.stringify(a); if (k === ult) return; ult = k; c.clearRect(0, 0, w, h); dibujar(c, w, h, ...a); tx.needsUpdate = true }; poner(...inicial); return {tx, poner} }
const escribir = (c, s, x, y, px, col, al = 'center', ancho = 1e9) => { c.fillStyle = col; c.textAlign = al; c.textBaseline = 'middle'; let f = px; c.font = `700 ${f}px Fredoka, Arial, sans-serif`; while (c.measureText(s).width > ancho && f > 10) c.font = `700 ${f -= 2}px Fredoka, Arial, sans-serif`; c.fillText(s, x, y) };
const rotulo = (K, lineas, w, h, o = {}) => { const g = G(K, o); K.rb(w, h, .04, o.fondo ?? '#fff8ec', 0, 0, 0, {parent: g, rad: .02}); K.panel(w * .94, h * .88, texCartel(K, [].concat(lineas).map(t => ({t, col: o.col ?? P.tinta})), {w: 1000, h: Math.round(1000 * h * .88 / (w * .94)), margen: .92}), 0, 0, .022, {parent: g, alpha: true, ei: o.ei ?? .35}); return g };

// ================================================================= PIEZAS
// TU llavero viejo (argolla, tres llaves y chapa turquesa). Origen = argolla; cuelga hacia -y. s=1 → ~.2 de alto
export function llavero(K, o = {}) { const g = G(K, o), p = {parent: g}; K.to(.045, .008, P.acero, 0, 0, 0, {...p, m: .8, r: .25});
  [[-.3, P.dorado], [0, P.acero], [.3, '#d9a441']].forEach(([a, c], i) => { const k = K.grupo(0, -.035, i * .008 - .008, {parent: g, rz: a}); K.to(.022, .008, c, 0, -.02, 0, {parent: k, m: .7, r: .3}); K.rb(.014, .1, .007, c, 0, -.09, 0, {parent: k, rad: .002, m: .7, r: .3}); K.rb(.02, .012, .007, c, .012, -.12, 0, {parent: k, rad: .002, m: .7}); K.rb(.016, .01, .007, c, .01, -.095, 0, {parent: k, rad: .002, m: .7}) });
  K.rb(.075, .095, .014, CAFE.turquesa, .055, -.085, .022, {...p, rz: .35, rad: .012, r: .4}); K.sp(.008, '#ffffff', .043, -.052, .03, p); return g }
// tablita con gancho en la pared (mira a +z). El llavero va en (0, -.02, .06)
export function ganchoPared(K, o = {}) { const g = G(K, o), p = {parent: g}; K.rb(.34, .12, .04, P.maderaOsc, 0, 0, .02, {...p, rad: .02}); for (const x of [-.09, .09]) K.cy(.012, .07, P.acero, x, -.01, .065, {...p, rx: PI / 2, m: .8, seg: 10}); return g }
// delantal marrón colgando de un gancho (origen = gancho; mide ~.85 hacia abajo)
export function delantalColgado(K, o = {}) { const g = G(K, o), p = {parent: g}, c = o.color ?? CAFE.marron; K.sp(.035, P.acero, 0, 0, .03, {...p, m: .8}); K.to(.09, .012, c, 0, -.09, .04, {...p, s: [.8, 1.1, 1]});
  K.rb(.24, .2, .035, c, 0, -.27, .045, {...p, rad: .015}); K.rb(.42, .48, .045, c, 0, -.6, .045, {...p, rad: .02}); K.rb(.24, .14, .012, new K.THREE.Color(c).offsetHSL(0, 0, -.06).getStyle(), 0, -.62, .075, {...p, rad: .008}); for (const s of [-1, 1]) K.rb(.03, .3, .015, c, s * .2, -.52, .07, {...p, rz: s * .18, rad: .006}); return g }
// delantal bien doblado, para apoyar sobre una barra (y = superficie)
export function delantalDoblado(K, o = {}) { const g = G(K, o), p = {parent: g}, c = o.color ?? CAFE.marron, osc = new K.THREE.Color(c).offsetHSL(0, 0, -.07).getStyle(); K.rb(.42, .045, .3, c, 0, .025, 0, {...p, rad: .018}); K.rb(.4, .035, .28, osc, 0, .066, -.005, {...p, rad: .015}); K.rb(.38, .028, .25, c, 0, .1, -.012, {...p, rad: .012}); K.rb(.14, .012, .09, osc, 0, .12, .02, {...p, rad: .004}); for (const s of [-1, 1]) K.rb(.03, .012, .3, osc, s * .09, .127, -.012, {...p, rad: .004}); return g }
// campanita de puerta. campana.sonar(t0) la hace bambolear (se llama una vez, al armar la toma)
export function campanita(K, o = {}) { const g = G(K, o), p = {parent: g}; K.rb(.03, .03, .14, P.tinta, 0, 0, .07, p); const c = K.grupo(0, -.01, .13, {parent: g}); K.cy(.09, .1, K.mat(CAFE.oro, {m: .7, r: .3}), 0, -.08, 0, {parent: c, r2: .045, seg: 20}); K.sp(.045, K.mat(CAFE.oro, {m: .7, r: .3}), 0, -.03, 0, {parent: c}); K.sp(.022, P.tinta, 0, -.14, 0, {parent: c});
  g.sonar = t0 => K.tick(t => { const d = t - t0; c.rotation.z = d > 0 ? Math.sin(d * 22) * .5 * Math.exp(-d * 2.4) : 0 }); return g }
// jarro colgado con nombre; feo: true = el de DOT (torcido, naranja con lunares violetas)
export function jarroNombre(K, o = {}) { const g = G(K, o), p = {parent: g}, c = o.color ?? (o.feo ? '#c9b02f' : CAFE.crema); K.cy(.085, .17, c, 0, 0, 0, {...p, r2: o.feo ? .11 : .09, seg: 18, r: .4}); K.to(.05, .014, c, o.feo ? .12 : .1, 0, 0, {...p});
  if (o.feo) for (const [x, y] of [[-.05, .03], [.04, -.035], [.02, .055], [-.03, -.05], [.065, .02]]) K.sp(.022, '#7a3fb0', x, y, .082, {...p, s: [1, 1, .5], seg: 10});
  if (o.nombre) K.panel(.14, .06, texCartel(K, [{t: o.nombre, col: P.tinta}], {w: 280, h: 120, fondo: '#ffffff', radio: 20}), 0, -.005, .114, {...p, alpha: true, ei: .3}); return g }
export const NOMBRES = ['MIA', 'SAM', 'LEE', 'ANA', 'JOE', 'KIM', 'RAJ', 'BEA', 'TOM', 'ZOE', 'MAX', 'IVY', 'GUS', 'NIA'];
// pared de jarros con nombre: n jarros en filas de 6; el de DOT (feo) va en el lugar 8. Devuelve grupo con .jarros
export function paredJarros(K, o = {}) { const g = G(K, o), n = o.n ?? 12, cols = o.cols ?? 6, col = [CAFE.crema, CAFE.turquesa, '#e8766a', '#f5b83d', '#7aa7e0', '#9bd6a8']; g.jarros = [];
  for (let f = 0; f * cols < n; f++) K.rb(cols * .3 + .1, .03, .12, P.maderaOsc, 0, .11 - f * .3, .03, {parent: g, rad: .008});
  for (let i = 0; i < n; i++) { const feo = i === 8 || (n <= 8 && i === n - 1), x = (i % cols - (cols - 1) / 2) * .3, y = -Math.floor(i / cols) * .3; g.jarros.push(jarroNombre(K, {parent: g, x, y, z: .12, feo, nombre: feo ? 'DOT' : NOMBRES[i % 14], color: feo ? undefined : col[i % 6]})) }
  return g }
// pizarra de tiza viva (mira a +z). pizarra.poner(lineas, {circulo: i, tachado: i, parcial: f 0..1}) ; lineas: ['63', 'ORDERS / DAY'] (la primera va grande si es corta)
export function pizarra(K, o = {}) { const g = G(K, o), w = o.w ?? 1.9, h = o.h ?? 1.25, W = 900, H = Math.round(900 * h / w);
  K.rb(w + .1, h + .1, .05, P.madera, 0, 0, 0, {parent: g, rad: .02});
  const L = lienzoVivo(K, W, H, (c, W, H, lineas, op) => { c.fillStyle = '#24332e'; c.fillRect(0, 0, W, H); const n = lineas.length || 1, paso = H / (n + .4), parcial = op.parcial ?? 1;
    lineas.forEach((s, i) => { const y = paso * (i + .7), grande = s.length <= 4, txt = i === n - 1 && parcial < 1 ? s.slice(0, Math.ceil(s.length * parcial)) : s; escribir(c, txt, W / 2, y, Math.min(grande ? paso * 1.25 : paso * .62, H * .5), '#f7f4e8', 'center', W - 70);
      const med = Math.min(c.measureText(s).width, W - 70);
      if (op.circulo === i) { c.strokeStyle = '#ffd66b'; c.lineWidth = 12; c.beginPath(); c.ellipse(W / 2, y, med / 2 + 38, paso * .6, -.04, 0, PI * 2 * (op.cu ?? 1)); c.stroke() }
      if (op.tachado === i) { c.strokeStyle = '#ff6b5e'; c.lineWidth = 16; c.beginPath(); c.moveTo(W / 2 - med / 2 - 25, y + 18); c.lineTo(W / 2 - med / 2 - 25 + (med + 50) * (op.cu ?? 1), y - 18); c.stroke() } }) }, [o.lineas ?? [], o.op ?? {}]);
  K.panel(w, h, L.tx, 0, 0, .028, {parent: g, ei: .3}); K.rb(w * .5, .03, .08, P.madera, 0, -h / 2 - .05, .05, {parent: g}); K.rb(.09, .02, .02, '#ffffff', -.15, -h / 2 - .025, .06, {parent: g}); K.rb(.07, .02, .02, '#ffd66b', .05, -h / 2 - .025, .06, {parent: g});
  g.poner = (lineas, op = {}) => L.poner(lineas, op); return g }
// servilleta apoyada en una mesa (y = superficie). s.renglones(n) muestra los primeros n renglones (n con decimales = el último a medio escribir)
export function servilleta(K, o = {}) { const g = G(K, o), w = o.w ?? .46, h = o.h ?? .52, filas = o.filas ?? [['DEPOSIT', '$4,000'], ['ESPRESSO', '$9,000'], ['GRINDERS', '$4,200'], ['FRIDGES', '$8,000'], ['COUNTER', '$8,800'], ['SIGN', '$1,600'], ['REGISTER', '$900'], ['STOCK', '$2,500'], ['PAPERWORK', '$1,000']];
  K.bx(w, .006, h, '#fffaf0', 0, .003, 0, {parent: g});
  const L = lienzoVivo(K, 700, Math.round(700 * h / w), (c, W, H, n) => { c.fillStyle = '#fffaf0'; c.fillRect(0, 0, W, H); c.strokeStyle = '#eadfc8'; c.lineWidth = 6; c.strokeRect(22, 22, W - 44, H - 44); const paso = (H - 90) / Math.max(6, filas.length);
    filas.forEach(([a, b], i) => { const u = clamp(n - i); if (!u) return; const y = 62 + paso * (i + .5); c.save(); c.beginPath(); c.rect(0, y - paso / 2, W * u, paso); c.clip(); escribir(c, a, 52, y, Math.min(46, paso * .72), '#2c3e73', 'left', W * .55); escribir(c, b ?? '', W - 52, y, Math.min(50, paso * .76), '#2c3e73', 'right', W * .34); c.restore() }) }, [o.n ?? filas.length]);
  K.panel(w - .008, h - .008, L.tx, 0, .0085, 0, {parent: g, rx: -PI / 2, ei: .25}); g.renglones = n => L.poner(Math.round(n * 20) / 20); return g }
// lata de galletas abierta con fajos adentro (la tapa apoyada al lado)
export function lataBilletes(K, o = {}) { const g = G(K, o), p = {parent: g}, c = o.color ?? '#3f6fb5'; K.cy(.19, .16, c, 0, .08, 0, {...p, open: true, side: 2, m: .4, r: .4, seg: 30}); K.cy(.188, .012, c, 0, .006, 0, {...p, m: .4}); K.to(.19, .009, P.acero, 0, .16, 0, {...p, rx: PI / 2, m: .8}); K.cy(.192, .05, CAFE.crema, 0, .08, 0, {...p, open: true, side: 2, seg: 30});
  for (let i = 0; i < 6; i++) { const a = i * 1.1; const f = K.grupo(Math.cos(a) * .07, .12 + (i % 3) * .025, Math.sin(a) * .07, {parent: g, ry: a, rz: (i % 2 ? .35 : -.3)}); K.rb(.2, .035, .09, P.billete, 0, 0, 0, {parent: f, rad: .008}); K.rb(.04, .038, .092, '#fff6e6', 0, 0, 0, {parent: f, rad: .004}) }
  if (o.tapa !== false) { K.cy(.2, .03, c, .34, .018, .08, {...p, m: .4, r: .4, seg: 30}); K.cy(.14, .008, CAFE.oro, .34, .037, .08, {...p, m: .5}) } return g }
// canilla con gota: canilla.gota(t0, piso) deja caer una gota cada 1.6 s desde t0; piso = y relativa donde salpica
export function canilla(K, o = {}) { const g = G(K, o), p = {parent: g}, cr = {...p, m: .85, r: .2}; K.cy(.03, .28, P.acero, 0, .14, 0, cr); K.to(.08, .025, P.acero, 0, .28, .08, {...cr, ry: -PI / 2, arc: PI}); K.cy(.026, .07, P.acero, 0, .245, .16, cr); K.rb(.11, .022, .03, P.acero, .05, .16, 0, cr);
  const gota = K.sp(.022, K.mat('#8fd4ff', {e: '#5ab8f0', ei: .5, r: .05}), 0, .2, .16, {...p, s: [1, 1.5, 1]}); gota.visible = false;
  g.gota = (t0 = 0, piso = 0) => K.tick(t => { const d = t - t0; gota.visible = d >= 0; if (d < 0) return; const u = d % 1.6, cae = Math.max(0, u - 1), y = .2 - cae * cae * 2.4; gota.scale.setScalar(u < 1 ? .3 + .7 * u : 1); gota.scale.y *= 1.5; gota.position.y = Math.max(piso, y); gota.visible = y > piso - .02 }); return g }
// sobre de papel apoyado (y = superficie). texto: 'TAXES'
export function sobre(K, o = {}) { const g = G(K, o), p = {parent: g}; K.rb(.44, .014, .28, '#d9b98a', 0, .008, 0, {...p, rad: .004}); K.panel(.4, .24, K.tex(440, 264, (c, W, H) => { c.fillStyle = '#d9b98a'; c.fillRect(0, 0, W, H); c.strokeStyle = '#a8865a'; c.lineWidth = 5; c.beginPath(); c.moveTo(0, 0); c.lineTo(W / 2, H * .42); c.lineTo(W, 0); c.stroke(); escribir(c, o.texto ?? 'TAXES', W / 2, H * .72, 72, '#c0392f', 'center', W - 40) }, 'sobre5' + (o.texto ?? '')), 0, .0165, 0, {...p, rx: -PI / 2, ei: .15}); return g }
export function carpeta(K, o = {}) { const g = G(K, o), p = {parent: g}; K.rb(.34, .035, .44, o.color ?? '#4f7fc0', 0, .02, 0, {...p, rad: .008}); K.rb(.31, .012, .42, '#fffdf6', .014, .045, 0, p); K.rb(.34, .012, .44, o.color ?? '#4f7fc0', -.004, .058, 0, {...p, rz: .02}); rotulo(K, 'BOOKS', .2, .07, {parent: g, y: .072, rx: -PI / 2}); return g }
// binoculares (mira a +z). En la mano: enMano(M, o, g => binoculares(kit(M), {parent: g, s: .45}))
export function binoculares(K, o = {}) { const g = G(K, o), p = {parent: g}; for (const s of [-1, 1]) { K.cy(.06, .2, P.tinta, s * .07, 0, 0, {...p, rx: PI / 2, r: .4}); K.cy(.072, .05, '#3a3f4b', s * .07, 0, .11, {...p, rx: PI / 2}); K.cy(.052, .008, K.mat('#9fe0ff', {e: '#5ab8f0', ei: .5, r: .1}), s * .07, 0, .139, {...p, rx: PI / 2}) } K.rb(.07, .035, .09, P.tinta, 0, .01, -.01, p); return g }
// linterna encendida o técnica: usar linterna() de sets_lavanderia. Vaso de café para llevar con nombre
export function vasoCafe(K, o = {}) { const g = G(K, o), p = {parent: g}; K.cy(.06, .18, o.color ?? '#ffffff', 0, .09, 0, {...p, r2: .078, seg: 20}); K.cy(.068, .07, o.faja ?? '#b9783f', 0, .09, 0, {...p, r2: .074, seg: 20}); K.cy(.085, .028, o.tapa ?? CAFE.marron, 0, .19, 0, {...p, seg: 20}); K.cy(.055, .015, o.tapa ?? CAFE.marron, 0, .21, 0, p);
  if (o.nombre) K.panel(.09, .05, texCartel(K, [{t: o.nombre, col: P.tinta}], {w: 200, h: 110, fondo: '#fff8ec', radio: 16}), 0, .09, .084, {...p, alpha: true}); return g }
// máquina chica de un grupo (la que Russ trae abrazada), con la etiqueta escrita por TÚ. Origen = base; mide .5 × .45
export function maquinaChica(K, o = {}) { const g = G(K, o), p = {parent: g}, cr = {...p, m: .8, r: .25};
  K.rb(.46, .34, .4, '#cfd6df', 0, .24, 0, {...p, rad: .05, m: .6, r: .3}); K.rb(.5, .06, .46, P.tinta, 0, .04, .02, {...p, rad: .02}); K.rb(.48, .04, .42, P.acero, 0, .43, 0, cr); K.cy(.065, .07, P.acero, 0, .17, .22, cr); K.rb(.035, .035, .2, P.tinta, 0, .11, .33, p); PR.taza(K, {parent: g, y: .072, z: .15, plato: false}); K.cy(.05, .03, '#ffffff', -.13, .32, .21, {...p, rx: PI / 2}); K.sp(.018, K.mat(P.rojo, {e: P.rojo, ei: .7}), .15, .33, .205, p);
  K.panel(.24, .11, K.tex(480, 220, (c, W, H) => { c.fillStyle = '#ffe98a'; c.fillRect(0, 0, W, H); c.fillStyle = '#23357a'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = 'italic 700 66px "Comic Sans MS", "Comic Neue", cursive'; c.save(); c.translate(W / 2, H / 2); c.rotate(-.04); c.fillText('for a dead', 0, -38); c.fillText('SATURDAY', 0, 44); c.restore() }, 'etiqueta5'), .08, .235, .203, {...p, ei: .3, rz: .04}); return g }
// bebé envuelto (s=1 → .42 de largo, cabeza hacia +y, cara a +z)
export function bebe(K, o = {}) { const g = G(K, o), p = {parent: g}, piel = o.piel ?? '#f3c6a2', c = o.color ?? '#aee0f0';
  K.sp(.11, c, 0, 0, 0, {...p, s: [1, 1.35, .85]}); K.sp(.1, piel, 0, .2, .015, p); K.sp(.104, c, 0, .215, -.02, {...p, s: [1.02, 1.02, .9]}); K.to(.09, .018, '#ffffff', 0, .2, .055, {...p});
  for (const s of [-1, 1]) { K.sp(.012, '#2a2230', s * .033, .21, .11, {...p, seg: 8}); K.sp(.016, '#ff9aa8', s * .06, .175, .09, {...p, s: [1, .7, .4], seg: 8}); K.sp(.028, piel, s * .075, .04, .085, p) } K.sp(.014, '#c0566a', 0, .165, .111, {...p, s: [1, .8, .5], seg: 8}); return g }
// cochecito con el bebé. Mira a +x (la manija está en -x). y = piso
export function cochecito(K, o = {}) { const g = G(K, o), p = {parent: g}, c = o.color ?? '#3d5a86', R = [];
  for (const x of [-.27, .27]) for (const z of [-.23, .23]) { const w = K.grupo(x, .11, z, {parent: g}); K.to(.09, .028, '#2b2f3d', 0, 0, 0, {parent: w}); for (const a of [0, PI / 2]) K.rb(.16, .018, .015, P.acero, 0, 0, 0, {parent: w, rz: a}); R.push(w) }
  for (const z of [-.19, .19]) { K.rb(.62, .025, .025, P.acero, 0, .26, z, {...p, rz: .42, m: .7}); K.rb(.62, .025, .025, P.acero, 0, .26, z, {...p, rz: -.42, m: .7}); K.cy(.015, .5, P.acero, -.45, .72, z, {...p, rz: .7, m: .7}) } K.cy(.025, .42, P.tinta, -.61, .91, 0, {...p, rx: PI / 2});
  K.rb(.68, .22, .42, c, 0, .5, 0, {...p, rad: .1}); K.rb(.58, .05, .36, '#fff6ef', .02, .61, 0, {...p, rad: .02}); K.cy(.23, .42, c, -.24, .66, 0, {...p, rx: PI / 2, seg: 20, s: [.7, 1, 1]}); K.rb(.05, .26, .44, c, -.33, .74, 0, {...p, rad: .02});
  const b = bebe(K, {parent: g, x: .02, y: .68, z: 0, ry: PI / 2, s: .95}); b.rotation.order = 'YXZ'; b.rotation.x = -.95; g.bebe = b; g.ruedas = f => R.forEach(w => { w.rotation.z = f }); return g }
// teléfono roto exhibido (parado, mira a +z)
export function celuRoto(K, o = {}) { const g = G(K, o), p = {parent: g}, i = o.i ?? 0; K.rb(.15, .29, .022, ['#22252f', '#dfe3ea', '#3f6fb5', '#c0566a'][i % 4], 0, .145, 0, {...p, rad: .022});
  K.panel(.132, .262, K.tex(200, 400, (c, W, H) => { const r = rnd(5 + i % 4); c.fillStyle = '#11151f'; c.fillRect(0, 0, W, H); c.strokeStyle = '#cfe6ff'; c.lineWidth = 4; const cx = 40 + r() * 120, cy = 80 + r() * 240; for (let k = 0; k < 11; k++) { const a = k / 11 * PI * 2 + r(); c.beginPath(); c.moveTo(cx, cy); let x = cx, y = cy; for (let j = 1; j < 4; j++) { x += Math.cos(a) * 60 + (r() - .5) * 30; y += Math.sin(a) * 60 + (r() - .5) * 30; c.lineTo(x, y) } c.stroke() } }, 'roto5' + i % 4), 0, .145, .0135, {...p, ei: .45}); return g }
// vitrina de local de celulares con teléfonos rotos (w de ancho, mesada a y=.9)
export function vitrinaCelus(K, o = {}) { const g = G(K, o), p = {parent: g}, w = o.w ?? 2; K.rb(w, .72, .55, '#9aa3b2', 0, .36, 0, p); K.rb(w + .06, .05, .6, '#7d8696', 0, .745, 0, p); for (let i = 0; i < Math.floor(w / .32); i++) celuRoto(K, {parent: g, x: -w / 2 + .22 + i * .32, y: .772, z: (i % 2) * .08 - .04, ry: (i % 3 - 1) * .2, i}); K.rb(w * .8, .1, .02, P.cielo, 0, .45, .29, {...p, e: P.cielo, ei: .3}); return g }
// pileta dibujada/fantasma en el piso de la obra: tipo 'mano' | 'triple' | 'trapeador' | 'grasa'
export function pileta(K, tipo, o = {}) { const g = G(K, o), p = {parent: g}, c = K.mat('#dff3ff', {e: '#7fd4ff', ei: .35, m: .5, r: .25}), agua = '#3f8fc8', nom = {mano: 'HAND SINK', triple: '3-COMPARTMENT', trapeador: 'MOP SINK', grasa: 'GREASE TRAP'}[tipo];
  const cuba = (x, w, y) => { K.rb(w, .2, .48, c, x, y, 0, {...p, rad: .05}); K.rb(w - .09, .012, .39, agua, x, y + .106, 0, p); K.cy(.018, .2, c, x, y + .2, -.2, p); K.rb(.035, .035, .14, c, x, y + .3, -.14, p) };
  let w = .7; if (tipo === 'mano') { cuba(0, .46, .62); K.cy(.05, .52, c, 0, .26, 0, p) }
  if (tipo === 'triple') { w = 1.35; for (let i = -1; i <= 1; i++) cuba(i * .44, .42, .62); for (const s of [-.62, .62]) for (const z of [-.18, .18]) K.cy(.022, .52, c, s, .26, z, p) }
  if (tipo === 'trapeador') { cuba(0, .55, .12); K.cy(.016, 1.1, P.madera, .36, .55, 0, {...p, rz: -.2}); K.rb(.2, .08, .14, '#e9e2d6', .26, .04, 0, p) }
  if (tipo === 'grasa') { K.rb(.62, .3, .42, K.mat('#8a93a3', {m: .6, r: .35}), 0, .15, 0, {...p, rad: .04}); K.rb(.66, .05, .46, '#59616f', 0, .325, 0, p); for (const s of [-1, 1]) K.cy(.055, .3, '#59616f', s * .4, .16, 0, {...p, rz: PI / 2}) }
  K.bx(w + .2, .008, .75, K.mat('#8fdcff', {op: .35, e: '#8fdcff', ei: .4}), 0, .008, 0, {...p, cast: false}); rotulo(K, nom, Math.max(.75, w * .8), .17, {parent: g, y: tipo === 'grasa' ? .55 : 1.2, z: .1, fondo: '#1f2a44', col: '#ffffff'}); g.nombre = nom; return g }

// máquina de espresso del local, con manómetro grande. averia(t0): escupe vapor y chispas, la aguja cae a cero y se apaga la luz.
export function maquinaTu(K, o = {}) { const g = G(K, o), p = {parent: g}; cafetera(K, {parent: g, color: o.color ?? CAFE.turquesa});
  const man = K.grupo(.0, .43, .31, {parent: g}); K.cy(.11, .035, P.acero, 0, 0, 0, {parent: man, rx: PI / 2, m: .8, r: .25, seg: 30});
  K.panel(.2, .2, K.tex(300, 300, (c) => { c.fillStyle = '#fffdf6'; c.beginPath(); c.arc(150, 150, 148, 0, 7); c.fill(); c.lineWidth = 26; for (const [a, b, col] of [[.75, 1.45, '#c9ced6'], [1.45, 1.85, '#3fb27f'], [1.85, 2.25, '#e8505f']]) { c.strokeStyle = col; c.beginPath(); c.arc(150, 150, 115, a * PI, b * PI); c.stroke() } c.fillStyle = '#2b2f3d'; for (let i = 0; i <= 8; i++) { const a = (.75 + i * .1875) * PI; c.beginPath(); c.arc(150 + Math.cos(a) * 82, 150 + Math.sin(a) * 82, 6, 0, 7); c.fill() } escribir(c, 'BAR', 150, 222, 40, '#2b2f3d') }, 'manom5'), 0, 0, .019, {parent: man, ei: .4, alpha: true});
  const ag = K.grupo(0, 0, .026, {parent: man}); K.rb(.012, .085, .006, P.rojo, 0, .032, 0, {parent: ag, rad: .002}); K.sp(.016, P.tinta, 0, 0, .004, {parent: man});
  const led = K.sp(.022, K.mat('#58f08a', {e: '#35d96c', ei: 1}), .38, .45, .265, p), ledOff = K.mat('#3a3f4b');
  const presion = f => { ag.rotation.z = (.75 - 1.5 * f) * PI * .9 + .0 }; presion(.62); g.presion = presion;
  g.averia = (t0 = 1) => { const vs = [[-.3, .45, .3], [.3, .45, .3], [0, .7, 0]].map(([x, y, z]) => vapor(K, {x, y, z, n: 9, alto: .9, tam: .065, parent: g})), r = rnd(31), ch = [];
    for (let i = 0; i < 26; i++) ch.push([K.sp(.014, K.mat('#ffe27a', {e: '#ffb21c', ei: 2}), 0, 0, 0, {parent: g, seg: 6, cast: false}), (r() - .5) * 1.8, .5 + r() * 1.6, r() * .8, r() * .3]);
    const on = led.material;
    K.tick(t => { const d = t - t0; presion(d < 0 ? .62 + Math.sin(t * 9) * .015 : d < .35 ? .62 + d : .97 * Math.max(0, 1 - (d - .35) * 2.6)); vs.forEach(v => { v.visible = d > 0 }); led.material = d > .5 ? ledOff : on;
      for (const [m, vx, vy, vz, dt] of ch) { const u = d - dt; m.visible = u > 0 && u < .7; m.position.set(.05 + vx * u, .4 + vy * u - 3 * u * u, .3 + vz * u) } g.rotation.z = d > 0 && d < .6 ? Math.sin(d * 60) * .02 : 0 }) };
  return g }

// ================================================================= TU LOCAL (interior)
// o.etapa: 'telefonos' (ex casa de celulares) | 'obra' (piso abierto) | 'cafe'
// o.hora: preset de luz; o.techo (def true; false para mirar desde arriba); o.jarros (cantidad, def 12); o.pizarra: líneas; o.op: opciones de pizarra; o.mesas (def true)
export async function setTuLocal(M, o = {}) {
  await cargarFuentes(); const K = kit(M), et = o.etapa ?? 'cafe';
  const piso = et === 'cafe' ? {piso: SUP.madera(K, null, {a: '#e2b98a', b: '#d5a873'}), pisoTile: 1.4} : {piso: SUP.hormigon(K), pisoTile: 2.5};
  const s = sala(K, {w: 10, d: 7, h: 3.6, ...piso, ...(et === 'cafe'
    ? {pared: CAFE.crema, zocaloTex: SUP.azulejos(K, null, {a: '#8fd6cc', junta: '#6cbfb4'}), zocaloTile: .6, zocaloH: 1.05, guarda: CAFE.turquesaOsc, molduraColor: CAFE.turquesaOsc}
    : {pared: et === 'obra' ? '#e4ddd0' : '#cfd2d9', zocalo: '#b9bcc4', zocaloH: .9, guarda: '#9aa0aa'}), techo: o.techo ?? true, techoColor: '#f6efe6',
    ventanas: [{lado: 'izq', x: .4, y: .95, w: 2.8, h: 2.1, marco: et === 'cafe' ? CAFE.turquesaOsc : P.grisOsc}], puertas: [{lado: 'der', x: 1.8, w: 1.1, h: 2.5, color: et === 'cafe' ? CAFE.turquesa : P.grisOsc}]});
  const {en} = s, pz = {};
  pz.campana = campanita(K, {x: 4.93, y: 2.85, z: 2.2, ry: -PI / 2});
  pz.reloj = PR.relojPared(K, {parent: en('fondo', -4.25, 2.9), r: .27, marco: et === 'cafe' ? CAFE.turquesaOsc : P.grisOsc, h: o.reloj?.[0] ?? 6, m: o.reloj?.[1] ?? 2});
  const marcas = {barista: {x: -1.2, y: .15, z: -2.45, ry: 0}, caja: {x: -.2, y: .15, z: -2.35, ry: 0}, cliente: {x: -.4, y: 0, z: -.2, ry: PI}, puerta: {x: 4.3, y: 0, z: 1.8, ry: -PI / 2}, centro: {x: 0, y: 0, z: .6, ry: 0}, mesa1: {x: 3.0, z: .9}, mesa2: {x: -3.6, z: 1.6}, sentarMesa1: {x: 2.35, y: ySentado(.48), z: .9, ry: PI / 2}};
  if (et === 'cafe') { marcas.barista.y = marcas.caja.y = .3 }
  if (et === 'telefonos') {
    pz.vitrinas = [vitrinaCelus(K, {x: -1.6, z: -1.3, w: 3}), vitrinaCelus(K, {x: 2.4, z: -2.8, w: 2}), vitrinaCelus(K, {x: -4.45, z: -1.6, w: 1.6, ry: PI / 2})];
    K.panel(.8, 1.05, T.poster(K, 'telefono', P.cielo), -2.3, 2.1, -3.38, {ei: .25}); K.panel(.6, .8, T.poster(K, 'wifi', P.lila), -1.25, 2.0, -3.38, {ei: .25});
    rotulo(K, 'SCREEN REPAIR', 2.2, .42, {x: .8, y: 2.85, z: -3.38, fondo: '#2b3f7a', col: '#ffffff'});
    PR.estante(K, {x: -3.7, z: -3.1, w: 1.1, h: 1.7, color: '#b6bcc6'}); for (let i = 0; i < 5; i++) celuRoto(K, {x: -4.1 + i * .22, y: .9, z: -3.05, i});
    PR.cajaCarton(K, {x: 4.2, z: -1.2, w: .6, h: .45}); PR.cajaCarton(K, {x: 4.35, y: .45, z: -1.2, w: .4, h: .3, ry: .3}); PR.cajaCarton(K, {x: -3.9, z: .6, w: .5, h: .35, ry: -.3});
    for (const [x, z, L] of [[-2.6, -.8, .8], [-.4, .6, 1.0], [1.8, -.5, .7]]) { K.cy(.008, L, P.tinta, x, 3.6 - L / 2, z, {cast: false}); K.sp(.07, K.mat('#fff7d6', {e: '#ffe9a8', ei: .9}), x, 3.6 - L - .05, z, {cast: false}) }
    marcas.ray = {x: .4, y: 0, z: .5, ry: 0};
  } else if (et === 'obra') {
    // zanja en el piso con caños y bordes rotos
    K.bx(5.6, .012, 1.35, '#4a3a30', -.3, .012, -.2, {cast: false}); K.bx(1.1, .012, 1.9, '#4a3a30', -1.8, .0125, -1.8, {cast: false});
    for (const [z, c] of [[-.42, '#c96f3f'], [.05, '#e9ecf1']]) { K.cy(.07, 5.3, c, -.3, .09, z, {rz: PI / 2, m: .4}); for (const x of [-2.2, .1, 1.9]) K.cy(.09, .12, c, x, .09, z, {rz: PI / 2, m: .4}) }
    K.cy(.07, 1.7, '#c96f3f', -1.8, .09, -1.75, {rx: PI / 2, m: .4});
    const r = rnd(17); for (let i = 0; i < 46; i++) { const lado = i % 2 ? 1 : -1; K.rb(.1 + r() * .22, .05 + r() * .09, .1 + r() * .18, i % 3 ? '#b9b3a8' : '#8f887d', -3.1 + r() * 5.6, .05, -.2 + lado * (.72 + r() * .18), {ry: r() * 3, rad: .015}) }
    for (let i = 0; i < 14; i++) K.sp(.08 + r() * .1, '#a89f91', 2.9 + r() * .7, .06, -.9 + r() * .7, {s: [1, .6, 1], seg: 7});
    // balde (asiento), caballete, escalera, planos
    pz.balde = K.grupo(1.6, 0, 1.25); K.cy(.2, .44, P.naranja, 0, .22, 0, {parent: pz.balde, r2: .24, seg: 24}); K.to(.24, .014, P.acero, 0, .44, 0, {parent: pz.balde, rx: PI / 2});
    marcas.balde = {x: 1.6, y: ySentado(.46), z: 1.25, ry: 0};
    for (const s2 of [-1, 1]) K.rb(.07, 2.3, .07, CAFE.oro, -4.3 + s2 * .3, 1.12, -2.7, {rz: s2 * .08}); for (let i = 0; i < 6; i++) K.rb(.62 - i * .02, .05, .09, CAFE.oro, -4.3, .3 + i * .36, -2.7);
    PR.mesa(K, {x: 3.4, z: -2.4, w: 1.5, d: .8, h: .8, color: P.maderaClara}); K.panel(1.05, .65, K.tex(840, 520, (c, W, H) => { c.fillStyle = '#2d5fa8'; c.fillRect(0, 0, W, H); c.strokeStyle = '#e8f2ff'; c.lineWidth = 6; c.strokeRect(40, 60, W - 80, H - 100); c.strokeRect(40, 60, 250, 150); c.strokeRect(520, 60, 140, 420); for (let i = 0; i < 3; i++) c.strokeRect(330 + i * 55, 360, 50, 80); escribir(c, 'FOOD SERVICE · PLAN REVIEW', W / 2, 30, 32, '#ffffff') }, 'planos5'), 3.4, .815, -2.4, {rx: -PI / 2, ei: .2});
    for (const [x, y, w, h2] of [[-2.6, 1.9, 1.3, 1.1], [1.9, 2.3, .9, .7]]) K.pl(w, h2, '#f3ede2', x, y, -3.37);
    PR.cajaCarton(K, {x: 4.3, z: -.6, w: .55, h: .4});
    pz.piletas = ['mano', 'triple', 'trapeador', 'grasa'].map((t, i) => pileta(K, t, {x: [-3.5, -1.55, .55, 2.55][i] + (i ? 0 : 0), z: 1.9, s: .9})); pz.piletas.forEach(q => { q.visible = false });
    marcas.ray = {x: -2.8, y: 0, z: .9, ry: .4};
  } else {
    K.rb(5.8, .3, 1.5, '#c99566', -.8, .15, -2.45, {rad: .02});
    const bt = K.grupo(-.8, .3, -3.1); K.rb(5.6, .9, .55, CAFE.turquesaOsc, 0, .45, 0, {parent: bt}); K.rb(5.7, .06, .62, '#f4ede2', 0, .93, 0, {parent: bt, r: .3});
    pz.maquina = maquinaTu(K, {parent: bt, x: -1.3, y: .96, z: -.02}); pz.molinillos = [molinillo(K, {parent: bt, x: -.55, y: .96}), molinillo(K, {parent: bt, x: -.25, y: .96})];
    for (let i = 0; i < 4; i++) PR.botella(K, {parent: bt, x: .4 + i * .14, y: .96, color: ['#6b3e26', P.manteca, P.rosa, P.blanco][i], tapa: P.tinta});
    for (let i = 0; i < 3; i++) for (let k = 0; k < 4; k++) PR.taza(K, {parent: bt, x: 1.6 + i * .13, y: .96 + k * .08, plato: false, color: [P.blanco, CAFE.turquesa, CAFE.crema][i]});
    mostrador(K, {x: -1, z: -1.4, w: 5, h: 1, color: CAFE.turquesa, liston: '#2fbcae', mesada: '#f4e4cc', zocalo: '#2a2f3b'});
    vitrinaPasteles(K, {x: -2.6, y: 1, z: -1.38, w: 1.5});
    pz.registradora = PR.registradora(K, {x: .2, y: 1, z: -1.45, ry: -.3, color: P.blanco, monto: '$7'}); PR.posnet(K, {x: .7, y: 1, z: -1.15, ry: -.4});
    pz.tarro = K.cy(.09, .2, K.vidrio(.3), .95, 1.1, -1.5, {cast: false}); PR.monedas(K, {x: .95, y: 1.01, z: -1.5, n: 4, r: .05});
    for (let i = 0; i < 3; i++) vasoCafe(K, {x: -1.75 + i * .2, y: 1, z: -1.1});
    pz.jarros = paredJarros(K, {x: -2.0, y: 2.6, z: -3.42, n: o.jarros ?? 12});
    pz.pizarra = pizarra(K, {x: 2.0, y: 2.35, z: -3.36, w: 1.9, h: 1.2, lineas: o.pizarra ?? ['COFFEE  $3', 'LATTE  $5.25', 'PASTRY  $3'], op: o.op});
    PR.letrero(K, {parent: en('fondo', .15, 3.0), icono: 'taza', tam: .7, fondo: CAFE.crema, marco: CAFE.turquesaOsc, brillo: 1});
    PR.repisa(K, {parent: en('fondo', 4.1, 2.2, .05), w: 1.3, seed: 5});
    for (const x of [-3.4, .9]) PR.lampColgante(K, {x, y: 3.6, z: -1.4, cable: .75, color: CAFE.turquesaOsc, luz: 3});
    if (o.mesas !== false) { for (const k of ['mesa1', 'mesa2']) { const {x, z} = marcas[k]; PR.mesaRedonda(K, {x, z, r: .42, color: '#f4e4cc', pata: '#2a2f3b'}); for (const q of [-1, 1]) PR.silla(K, {x: x + q * .65, z, ry: -q * PI / 2, color: '#2a2f3b', asiento: CAFE.turquesa}); PR.taza(K, {x: x + .1, y: .78, z}) } }
    PR.planta(K, {x: 4.5, z: -3, tipo: 'alta', h: 1.5, maceta: CAFE.turquesaOsc}); PR.planta(K, {x: -4.5, z: -.6, maceta: CAFE.turquesaOsc, h: 1.1});
  }
  luz(M, o.hora ?? (et === 'cafe' ? 'interior' : 'interiorFrio'), {radio: 8});
  return {etapa: et, s, marcas, piezas: pz} }

// ================================================================= CAFÉ DE RUSS (setCafe + reloj 6:02, gancho con TU llavero y perchero)
// o.reloj [h, m] (def [6, 2]), o.llavero (def true), o.delantal (colgado en la pared)
export async function setRuss(M, o = {}) {
  await cargarFuentes(); const K = kit(M), r = await setCafe(M), {en} = r.s;
  const reloj = PR.relojPared(K, {parent: en('fondo', -4.3, 2.9, .09), r: .34, marco: '#2a2f3b', h: o.reloj?.[0] ?? 6, m: o.reloj?.[1] ?? 2});
  const gancho = ganchoPared(K, {parent: en('fondo', -3.5, 1.95, .03), s: 1.2}); const llaves = llavero(K, {parent: gancho, y: -.03, z: .09, s: 1.3}); llaves.visible = o.llavero !== false;
  const delantal = o.delantal ? delantalColgado(K, {parent: en('fondo', -4.0, 1.75, .02)}) : null;
  const campana = campanita(K, {x: 5.43, y: 2.9, z: 2.2, ry: -PI / 2});
  luz(M, o.hora ?? 'interior', {radio: 8});
  const marcas = {...r.marcas, gancho: {x: -3.5, y: 1.95, z: -3.33}, junto_gancho: {x: -3.3, y: .15, z: -2.6, ry: -.2}, puerta: {x: 4.8, y: 0, z: 1.8, ry: -PI / 2}};
  return {s: r.s, marcas, piezas: {reloj, gancho, llaves, delantal, campana}} }

// ================================================================= LA CALLE · los dos locales enfrentados
// TU local: fachada en z=-.5 mirando a +z. RUSS: fachada en z=21 mirando a -z (20 pasos). Vereda tuya z -2..5, calzada 5.3..15.3, vereda de él 15.6..22.
const mundo = (z0, rot, x, y, z) => rot ? [-x, y, z0 - z] : [x, y, z0 + z];
function interiorCafe(acento) { return (M, {zf, vx, vw, o}) => { const K = kit(M), p = o; K.rb(vw - .7, .75, .4, acento, vx, 1.18, zf + .4, p); K.rb(vw - .6, .06, .46, '#f4ede2', vx, 1.59, zf + .4, p);
  cafetera(K, {parent: o.parent, x: vx - 1.2, y: 1.62, z: zf + .4, color: acento}); vitrinaPasteles(K, {parent: o.parent, x: vx + .5, y: 1.62, z: zf + .4, w: 1.4}); for (let i = 0; i < 12; i++) PR.taza(K, {parent: o.parent, x: vx - 1.9 + i * .34, y: 2.75, z: zf + .2, plato: false, color: [CAFE.crema, acento, P.manteca][i % 3]}); K.rb(vw - .5, .05, .25, P.maderaOsc, vx, 2.72, zf + .2, p) } }
function interiorCelus(M, {zf, vx, vw, o}) { const K = kit(M); vitrinaCelus(K, {parent: o.parent, x: vx, y: .8, z: zf + .42, w: vw - .7}); for (let i = 0; i < 9; i++) celuRoto(K, {parent: o.parent, x: vx - 2 + i * .5, y: 2.35 + (i % 2) * .12, z: zf + .12, i: i + 1}); K.rb(vw - .5, .04, .18, P.grisOsc, vx, 2.32, zf + .12, {parent: o.parent}) }
function cartelTaza(color) { return (M, g) => { const K = kit(M); K.cy(.82, .18, color, 0, 0, 0, {parent: g, rx: PI / 2, seg: 36}); K.panel(1.3, 1.3, T.icono(K, 'taza', {fondo: CAFE.crema}), 0, 0, .1, {parent: g, ei: .55, alpha: true}); K.cy(.06, .9, P.grisOsc, 0, -1.15, 0, {parent: g}) } }
function armarLocal(M, {z, rot, color, toldo, interior, cartel, nombre, acento}) { const K = kit(M);
  const L = local(M, {x: 0, z, color, toldo, interior, cartel}); const {G: g, zf, vx, vw, ancho} = L; if (rot) g.rotation.y = PI;
  // toldo agrupado: piezas.toldo(f) 0 = enrollado, 1 = bajado
  const piezasToldo = g.children.filter(m => m.isMesh && (Math.abs(m.position.y - 3.95) < .001 || Math.abs(m.position.y - 3.42) < .001)); const tg = K.grupo(0, 4.32, zf + .06, {parent: g});
  for (const m of piezasToldo) { m.position.y -= 4.32; m.position.z -= zf + .06; tg.add(m) }
  const toldoF = f => { tg.visible = f > .02; tg.scale.set(1, Math.max(.05, f), Math.max(.05, f)) };
  // persiana: f 0 = arriba (abierta), 1 = bajada
  const pg = K.grupo(vx, 3.55, zf + .99, {parent: g}); for (let i = 0; i < 18; i++) K.rb(vw + .06, .15, .05, i % 2 ? '#a9b0bd' : '#bcc3ce', 0, -.077 - i * .156, 0, {parent: pg, rad: .015, m: .4, r: .5}); K.rb(vw + .06, .09, .08, P.grisOsc, 0, -2.85, 0, {parent: pg});
  const tira = pg.children.slice(); const persiana = f => { pg.visible = f > .01; const h = 2.9 * clamp(f); tira.forEach((m, i) => { const y = -.077 - i * .156 + (2.9 - h); m.visible = i === 18 ? true : y < .05; if (i === 18) m.position.y = -h + .04; else m.position.y = y }) };
  if (nombre) rotulo(K, nombre, 4.6, .6, {parent: g, x: 0, y: 4.82, z: zf + .08, fondo: acento, col: CAFE.crema, ei: .45});
  persiana(0);
  return {G: g, ctx: L, persiana, toldo: toldoF, ventana: mundo(z, rot, vx, 2.0, zf + .9), puerta: mundo(z, rot, ancho * .32, 0, zf + .1)} }
// o.estacion: 'primavera' | 'verano' | 'otono' | 'invierno' · o.hora: preset (def según estación) · o.tuEtapa: 'alquiler' | 'cafe'
// o.persiana (0..1, la tuya) · o.toldo (0..1, el tuyo) · o.poster (cartel $2 en la vidriera de Russ) · o.mesas (mesas en tu vereda) · o.rotulos (def true)
export async function setDosLocales(M, o = {}) {
  await cargarFuentes(); const K = kit(M), est = o.estacion ?? 'primavera', alq = o.tuEtapa === 'alquiler', inv = est === 'invierno';
  await calle(M, {edificios: false, autos: false, arboles: false});
  K.bx(80, .25, 7, '#d9cdb8', 0, .02, 19, {cast: false}); K.bx(80, .3, .35, '#bdb3a3', 0, .05, 15.45, {cast: false}); for (let i = -40; i < 40; i += 2) K.bx(.05, .01, 7, '#bfae94', i, .15, 19, {cast: false});
  const tu = armarLocal(M, {z: -2.5, rot: false, color: alq ? '#d3d1cc' : '#a8ded5', toldo: alq ? ['#9aa3b3', '#e9ecf1'] : [CAFE.turquesa, CAFE.crema], interior: alq ? interiorCelus : interiorCafe(CAFE.turquesaOsc), cartel: alq ? null : cartelTaza(CAFE.turquesa), nombre: alq || o.rotulos === false ? null : 'YOUR COFFEE', acento: CAFE.turquesaOsc});
  const russ = armarLocal(M, {z: 23, rot: true, color: '#e8b99a', toldo: [CAFE.russ, CAFE.russCrema], interior: interiorCafe(CAFE.russ), cartel: cartelTaza(CAFE.russ), nombre: o.rotulos === false ? null : "RUSS'S COFFEE", acento: CAFE.russ});
  tu.persiana(o.persiana ?? 0); tu.toldo(o.toldo ?? 1);
  if (alq) { const g = K.grupo(tu.ctx.vx, 2.05, tu.ctx.zf + .94, {parent: tu.G}); rotulo(K, ['FOR RENT', '555-0142'], 1.9, 1.0, {parent: g, col: '#d8323f'}); tu.alquiler = g }
  // cartel dibujado a mano de Corey: ANY DRINK $2
  const poster = K.grupo(russ.ctx.vx, 2.05, russ.ctx.zf + 1.0, {parent: russ.G}); K.rb(2.6, 1.9, .03, '#fff6a8', 0, 0, 0, {parent: poster, rad: .02});
  K.panel(2.5, 1.8, K.tex(1000, 720, (c, W, H) => { c.fillStyle = '#fff6a8'; c.fillRect(0, 0, W, H); const t = (s, y, px, col, a) => { c.save(); c.translate(W / 2, y); c.rotate(a); c.font = `900 ${px}px "Comic Sans MS", "Comic Neue", Fredoka, cursive`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = col; c.fillText(s, 0, 0); c.restore() }; t('ANY DRINK', 165, 150, '#1f2433', -.045); t('$2', 480, 430, '#e0262f', .04) }, 'dos5'), 0, 0, .019, {parent: poster, ei: .35});
  for (const [x, y] of [[-1.2, .86], [1.2, .86], [-1.2, -.86], [1.2, -.86]]) K.rb(.3, .09, .01, '#9fd8d2', x, y, .03, {parent: poster, rz: x * y > 0 ? -.7 : .7});
  poster.visible = !!o.poster; russ.poster = poster;
  // edificios vecinos (a los lados de cada local) y fondo
  const put = M.put, P0 = [['building_b', -11, -4, 9, '#ffd8a8', 0], ['building_f', 11.5, -4, 11, '#b9dcf2', 0], ['building_e', 22, -5, 7, '#cdeccb', 0], ['building_d', -22, -5, 8, '#f6c9a0', 0], ['building_e', -11, 25, 8, '#f6c9a0', PI], ['building_d', 11.5, 25, 10, '#d8c6f0', PI], ['building_b', 22, 26, 9, '#ffd8a8', PI], ['building_f', -22, 26, 9, '#b9dcf2', PI], ['skyscraper_a', 4, -26, 26, null, 0], ['skyscraper_c', -16, -30, 30, null, 0], ['skyscraper_c', 12, 48, 28, null, PI], ['skyscraper_a', -9, 46, 24, null, PI]];
  await Promise.all(P0.map(([f, x, z, h, tint, ry]) => put(f, {x, z, h, tint, ry})));
  const arbol = est === 'otono' ? 'tree_autumn' : inv ? 'tree_pine' : 'tree_oak';
  await Promise.all([[-9.2, 4.3], [9.4, 4.3], [-17, 4.3], [-9.4, 16.4], [9.2, 16.4], [17, 16.4]].map(([x, z], i) => put(arbol, {x, y: .14, z, h: 3.9 + (i % 3) * .2, ry: i})));
  const hora = o.hora ?? {primavera: 'manana', verano: 'mediodia', otono: 'atardecer', invierno: 'invierno'}[est];
  luz(M, hora, {centro: [0, 0, 9], radio: 22}); contraluz(M, 8, 14, -22, {int: hora === 'noche' ? .15 : 1.0, color: '#ffe8cc'});
  if (inv) { nieve(K, {centro: [0, 0, 10], area: [36, 11, 28], n: 1100}); const r = rnd(23); for (let i = 0; i < 90; i++) { const lado = i % 2, x = -16 + r() * 32; K.sp(.25 + r() * .4, '#f8fbff', x, .12, lado ? 4.3 + r() * .5 : 15.9 + r() * .5, {s: [1.4, .25, .7], seg: 10}) } for (const L of [tu, russ]) { K.rb(9.4, .14, 4.4, '#f8fbff', 0, 5.6, 0, {parent: L.G, rad: .06}) } }
  if (est === 'otono') { const r = rnd(4), d = []; for (let i = 0; i < 70; i++) d.push([K.bx(.13, .008, .09, ['#e8a13a', '#c9622f', '#e6c15a'][i % 3], 0, 0, 0, {cast: false}), r(), r(), r(), r() * 6]); const suelo = r; for (let i = 0; i < 80; i++) K.bx(.13, .006, .09, ['#e8a13a', '#c9622f', '#e6c15a'][i % 3], -14 + suelo() * 28, .165, i % 2 ? 1 + suelo() * 3.8 : 15.9 + suelo() * 4, {ry: suelo() * 3, cast: false});
    K.tick(t => d.forEach(([m, a, b, c, f]) => { const u = (b + t * .1) % 1; m.position.set(-13 + ((a * 26 + t * (.7 + c)) % 26), 4.2 * (1 - u) + .2, 1 + c * 17); m.rotation.set(t * 3 + f, t * 2 + f, t * 2.5) })) }
  if (o.mesas) for (const x of [-4, -2.1]) { PR.mesaRedonda(K, {x, y: .15, z: 2.1, r: .4, color: '#f4e4cc', pata: '#2a2f3b'}); for (const q of [-1, 1]) PR.silla(K, {x: x + q * .6, y: .15, z: 2.1, ry: -q * PI / 2, color: '#2a2f3b', asiento: CAFE.turquesa}); vasoCafe(K, {x, y: .93, z: 2.1}) }
  const Y = .15, colaTu = n => Array.from({length: n}, (_, i) => i < 2 ? {x: tu.puerta[0], y: Y, z: .5 + i * .8, ry: PI} : {x: tu.puerta[0] - (i - 1) * .75, y: Y, z: 1.55, ry: PI / 2});
  const colaRuss = n => Array.from({length: n}, (_, i) => i < 2 ? {x: russ.puerta[0], y: Y, z: 20 - i * .8, ry: 0} : {x: russ.puerta[0] + (i - 1) * .75, y: Y, z: 19.0, ry: -PI / 2});
  return {tu, russ, marcas: {puertaTu: {x: tu.puerta[0], y: Y, z: .5, ry: 0}, veredaTu: {x: .6, y: Y, z: 2.8, ry: 0}, medio: {x: 0, y: .04, z: 10.3, ry: 0}, veredaRuss: {x: -.6, y: Y, z: 18.2, ry: PI}, puertaRuss: {x: russ.puerta[0], y: Y, z: 20.1, ry: PI}, ventanaTu: tu.ventana, ventanaRuss: russ.ventana}, colaTu, colaRuss} }

// ================================================================= COCINA DE NOCHE (la de TÚ, como en EP04 + canilla)
// Mesa en el origen (tapa a y=.75), TÚ sentada en la silla de atrás mirando a +z: marcas.tu. La mesada con la canilla queda atrás a la izquierda.
export async function setCocinaEP05(M, o = {}) {
  await cargarFuentes(); const K = kit(M);
  sala(K, {w: 7, d: 5, h: 3, paredTex: SUP.rayas(K, null, {a: '#fdf0e0', b: '#f7e2c9', ancho: 20}), piso: SUP.madera(K, null, {a: '#c99566', b: '#b98257'}), pisoTile: 1.4, zocaloTex: SUP.azulejos(K, null, {a: '#d6ecf8', junta: '#a9cfe6'}), zocaloH: .9, guarda: P.coral, ventanas: [{lado: 'fondo', x: 1.4, y: 1.05, w: 1.6, h: 1.3, cortina: P.coral}], techo: false});
  K.rb(2.6, .88, .6, P.blanco, -1.9, .44, -2.15); K.rb(2.7, .05, .66, '#e9e2d6', -1.9, .9, -2.12, {r: .3}); for (let i = 0; i < 4; i++) K.rb(.6, .7, .02, P.menta, -3.0 + i * .65, .45, -1.84, {rad: .02}); K.rb(2.4, .7, .36, P.menta, -1.9, 2.15, -2.3);
  K.rb(.55, .015, .4, K.mat(P.acero, {m: .7, r: .3}), -1.5, .932, -2.08); K.rb(.45, .006, .3, '#6d7684', -1.5, .942, -2.08);
  const cn = canilla(K, {x: -1.5, y: .93, z: -2.3, s: 1.15});
  PR.mesa(K, {x: 0, z: 0, w: 1.3, d: .85, h: .75, color: P.maderaClara}); PR.silla(K, {x: 0, z: -.72, ry: 0, color: P.coral});
  PR.lampColgante(K, {x: 0, y: 3, z: .1, cable: .75, luz: 3.4, alcance: 4});
  const sv = o.servilleta === false ? null : servilleta(K, {x: .05, y: .752, z: .1, ry: o.ryServilleta ?? 0, n: o.renglones});
  const lata = o.lata === false ? null : lataBilletes(K, {x: -.46, y: .752, z: .02, s: .85, tapa: false});
  PR.boligrafo(K, {x: .34, y: .757, z: .2}); PR.calculadora(K, {x: .43, y: .752, z: -.14, ry: -.3, cifra: o.cifra ?? '80,000'});
  luz(M, o.hora ?? 'interiorNoche', {radio: 6, brillo: .9});
  return {marcas: {tu: {x: 0, y: ySentado(.48), z: -.72, ry: 0}, canilla: {x: -1.5, y: 1.15, z: -2.12}}, piezas: {servilleta: sv, lata, canilla: cn}} }

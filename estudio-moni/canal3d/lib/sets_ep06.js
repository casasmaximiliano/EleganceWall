// EP06 (limpieza de casas, Louisville) · sets y piezas propias: agencia de Gail, cocina de Lois (isla de mármol), vereda de bungalows,
// sofá de Tasha, oficina de Priya, mapa de Louisville, los dos autos y las piezas que cuentan la historia. API: escenas/ep06_comun.js.
import {kit, P, rnd} from './kit.js';
import {sala} from './sala.js';
import * as PR from './props.js';
import {luz, contraluz} from './luces.js';
import {cargarFuentes, texCartel, trapeador, linterna} from './sets_lavanderia.js';
import {balde} from './sets_servicios.js';
import {ySentado} from './tu.js';

const PI = Math.PI;
export const LIMPIO = {turquesa: '#2fc0b0', oro: '#ffd23f', ciruela: '#7a3f6b', ladrillo: '#b4543f', marmol: '#f4f2ee', rojo: '#d8343f'};
const clamp = v => Math.max(0, Math.min(1, v));
const G = (K, o) => K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, rx: o.rx, rz: o.rz, s: o.s, parent: o.parent});
function lienzoVivo(K, w, h, dibujar, inicial) { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const c = cv.getContext('2d'), tx = new K.THREE.CanvasTexture(cv); tx.colorSpace = K.THREE.SRGBColorSpace; tx.anisotropy = 8; let ult;
  const poner = (...a) => { const k = JSON.stringify(a); if (k === ult) return; ult = k; c.clearRect(0, 0, w, h); dibujar(c, w, h, ...a); tx.needsUpdate = true }; poner(...inicial); return {tx, poner} }
const escribir = (c, s, x, y, px, col, al = 'center', ancho = 1e9) => { c.fillStyle = col; c.textAlign = al; c.textBaseline = 'middle'; let f = px; c.font = `700 ${f}px Fredoka, Arial, sans-serif`; while (c.measureText(s).width > ancho && f > 10) c.font = `700 ${f -= 2}px Fredoka, Arial, sans-serif`; c.fillText(s, x, y) };
// placa con texto (mira a +z, centro en x,y,z)
function placa(K, lineas, w, h, o = {}) { const g = G(K, o); K.rb(w, h, .03, o.fondo ?? '#fff8ec', 0, 0, 0, {parent: g, rad: .012}); K.panel(w * .94, h * .86, texCartel(K, [].concat(lineas).map(t => ({t, col: o.col ?? P.tinta})), {w: 800, h: Math.max(60, Math.round(800 * h * .86 / (w * .94))), margen: .92}), 0, 0, .0365, {parent: g, alpha: true, ei: o.ei ?? .35}); return g }
// relleno cálido o frío para que las caras no queden negras de noche
function relleno(M, x, y, z, int = 6, color = '#ffdcae', alcance = 8) { const l = new M.THREE.PointLight(color, int, alcance, 1.3); l.position.set(x, y, z); M.S.add(l); return l }

// ================================================================= PIEZAS DE LA HISTORIA
// rociador (origen = base; ~.3 de alto). etiqueta: null | 'VINEGAR' | 'NO STONE' (roja). g.roja(true) cambia a NO STONE
export function rociador(K, o = {}) { const g = G(K, o), p = {parent: g}, c = o.color ?? '#e4efb8';
  K.cy(.07, .17, K.mat(c, {r: .25, op: .92}), 0, .085, 0, {...p, seg: 20}); K.cy(.07, .03, c, 0, .185, 0, {...p, r2: .03}); K.cy(.028, .04, LIMPIO.turquesa, 0, .22, 0, p);
  K.rb(.09, .05, .05, LIMPIO.turquesa, .018, .262, 0, {...p, rad: .014}); K.rb(.035, .02, .026, P.blanco, .078, .27, 0, {...p, rad: .006}); K.rb(.014, .06, .02, LIMPIO.turquesa, .048, .22, 0, {...p, rz: .35, rad: .005});
  const et = (t, fondo, col) => { const m = K.grupo(0, .085, 0, {parent: g}); K.cy(.0725, .085, fondo, 0, 0, 0, {parent: m, open: true, seg: 20, cast: false}); K.panel(.115, .075, texCartel(K, t.split(' ').map(w => ({t: w, col})), {w: 400, h: 260, fondo, radio: 8, margen: .9}), 0, 0, .0745, {parent: m, ei: .4}); return m };
  const a = o.etiqueta === null ? null : et('VINEGAR', '#ffffff', '#4c6b2c'), b = et('NO STONE', LIMPIO.rojo, '#ffffff');
  g.roja = v => { b.visible = v; if (a) a.visible = !v }; g.roja(o.etiqueta === 'NO STONE'); return g }
// rocío: gotitas que salen de [x,y,z] hacia [x,y,z] en ráfagas. veces: momentos de cada pssht
export function rocio(K, {desde, hasta, veces = [0], n = 40, ancho = .14, parent} = {}) { const r = rnd(31), g = K.grupo(0, 0, 0, {parent}), m = K.mat('#e2f6ff', {e: '#bfe8ff', ei: .5, r: .1, op: .85});
  veces.forEach(t0 => { for (let i = 0; i < n; i++) { const d = r() * .16, dx = (r() - .5) * ancho * 2, dy = (r() - .5) * ancho, dz = (r() - .5) * ancho * 2, s = K.sp(.006 + r() * .008, m, 0, 0, 0, {parent: g, seg: 8, cast: false}); s.visible = false;
    K.tick(t => { const u = (t - t0 - d) / .35; if (u < 0 || u > 1.6) { if (t >= t0 + d || t < t0) s.visible = false; return } const v = Math.min(1, u); s.visible = true; s.position.set(desde[0] + (hasta[0] + dx - desde[0]) * v, desde[1] + (hasta[1] + dy * (1 - v) - desde[1]) * v + Math.sin(v * PI) * .05 + .004, desde[2] + (hasta[2] + dz - desde[2]) * v); s.scale.y = u > 1 ? .25 : 1 }) } }); return g }
// aspiradora vertical (origen = piso; ~1.05 de alto)
export function aspiradora(K, o = {}) { const g = G(K, o), p = {parent: g}, c = o.color ?? '#d8343f'; K.rb(.34, .1, .26, P.tinta, 0, .06, .04, {...p, rad: .035}); K.rb(.22, .42, .18, c, 0, .36, -.02, {...p, rad: .08, r: .35}); K.cy(.07, .2, K.mat('#cfeaff', {op: .55, r: .1}), 0, .36, .085, {...p, seg: 18}); K.cy(.022, .42, P.acero, 0, .76, -.05, {...p, m: .7}); K.to(.055, .018, P.tinta, 0, 1.01, -.05, p); return g }
// caddy con productos (origen = base)
export function caddy(K, o = {}) { const g = G(K, o), p = {parent: g}; K.rb(.44, .12, .28, LIMPIO.turquesa, 0, .06, 0, {...p, rad: .03}); K.to(.11, .012, LIMPIO.turquesa, 0, .12, 0, {...p, arc: PI, s: [1, 1.5, 1]});
  [[-.14, P.cielo], [.0, P.manteca], [.14, P.lila]].forEach(([x, c], i) => { K.cy(.05, .17, c, x, .17, (i % 2 ? -.06 : .06), {...p, r: .35}); K.cy(.02, .04, P.blanco, x, .275, (i % 2 ? -.06 : .06), p) }); return g }
// par de guantes de goma amarillos apoyados
export function guantes(K, o = {}) { const g = G(K, o), p = {parent: g}; for (const s of [-1, 1]) { const m = K.grupo(s * .08, .02, 0, {parent: g, ry: s * .25}); K.rb(.1, .035, .17, LIMPIO.oro, 0, 0, 0, {parent: m, rad: .016, r: .35}); for (let i = 0; i < 4; i++) K.rb(.02, .03, .07, LIMPIO.oro, -.036 + i * .024, 0, .1, {parent: m, rad: .009, r: .35}); K.rb(.11, .042, .03, '#e8b21e', 0, 0, -.095, {parent: m, rad: .012}) } return g }
// billete de cien (plano sobre la mesa; y = superficie)
export function billete100(K, o = {}) { const g = G(K, o); K.rb(.36, .008, .17, '#8ecfa2', 0, .005, 0, {parent: g, rad: .003}); K.panel(.34, .15, K.tex(680, 300, (c, W, H) => { c.fillStyle = '#9fdab0'; c.fillRect(0, 0, W, H); c.strokeStyle = '#2f7d4f'; c.lineWidth = 12; c.strokeRect(20, 20, W - 40, H - 40); c.beginPath(); c.arc(W / 2, H / 2, 92, 0, 7); c.stroke(); escribir(c, '$100', W / 2, H / 2 + 4, 108, '#1f5c3a', 'center', 170); escribir(c, '100', 92, 80, 64, '#1f5c3a'); escribir(c, '100', W - 92, H - 80, 64, '#1f5c3a') }, 'b100'), 0, .01, 0, {parent: g, rx: -PI / 2, ei: .2}); return g }
// volante / folleto apoyado (y = superficie). lineas: texto
export function volante(K, o = {}) { const g = G(K, o), w = o.w ?? .24, h = o.h ?? .32; K.bx(w, .004, h, '#ffffff', 0, .002, 0, {parent: g}); K.panel(w * .96, h * .96, texCartel(K, (o.lineas ?? ['SPOTLESS', 'HOMES', 'CALL ME']).map((t, i) => ({t, col: i === 0 ? '#ffffff' : P.tinta})), {w: 480, h: Math.round(480 * h / w), fondo: o.fondo ?? '#ffd66b', radio: 8, margen: .86}), 0, .0065, 0, {parent: g, rx: -PI / 2, ei: .2}); return g }
// credencial de la agencia (y = superficie)
export function credencial(K, o = {}) { const g = G(K, o), p = {parent: g}; K.rb(.2, .014, .27, '#ffffff', 0, .008, 0, {...p, rad: .005}); K.rb(.2, .016, .05, '#2d4f8a', 0, .009, -.11, {...p, rad: .004}); K.rb(.08, .006, .08, '#f2c7a0', -.04, .018, -.02, p); K.rb(.085, .007, .035, '#ff8a3d', -.04, .019, -.055, p); K.panel(.18, .06, texCartel(K, [{t: 'FRONT DESK', col: P.tinta}], {w: 540, h: 180}), 0, .019, .07, {...p, rx: -PI / 2, alpha: true, ei: .2}); K.to(.08, .006, '#d8343f', 0, .012, -.2, {...p, rx: PI / 2}); return g }
// frasco de almendras (origen = base). g.almendra → una suelta para llevar en la mano
export function frascoAlmendras(K, o = {}) { const g = G(K, o), p = {parent: g}, r = rnd(5); for (let i = 0; i < 26; i++) K.sp(.022, i % 2 ? '#b8763e' : '#a5662f', (r() - .5) * .13, .025 + r() * .1, (r() - .5) * .13, {...p, s: [1, .65, 1.45], seg: 8});
  K.cy(.1, .2, K.mat('#dff3ff', {op: .2, r: .1}), 0, .1, 0, {...p, seg: 24, cast: false}); K.cy(.105, .035, '#d98c4a', 0, .215, 0, {...p, seg: 24}); return g }
export function almendra(K, o = {}) { const g = G(K, o); K.sp(.03, '#b8763e', 0, 0, 0, {parent: g, s: [.8, 1.25, .6], seg: 10}); return g }
// imán de auto amarillo. 'gail' = balde + GAIL'S SHINE (viejo, gastado) · 'tu' = turquesa SPOTLESS. Mira a +z, centro
export function iman(K, o = {}) { const g = G(K, o), p = {parent: g}, tu = o.quien === 'tu', fondo = tu ? LIMPIO.turquesa : LIMPIO.oro, w = o.w ?? .62, h = w * .55;
  K.rb(w, h, .02, fondo, 0, 0, 0, {...p, rad: .009});
  K.panel(w * .96, h * .94, K.tex(600, 330, (c, W, H) => { c.fillStyle = fondo; c.fillRect(0, 0, W, H); c.strokeStyle = tu ? '#ffffff' : '#2b2f3d'; c.lineWidth = 10; c.strokeRect(12, 12, W - 24, H - 24);
    const col = tu ? '#ffffff' : '#2b2f3d'; c.fillStyle = col; c.beginPath(); c.moveTo(70, 135); c.lineTo(180, 135); c.lineTo(164, 255); c.lineTo(86, 255); c.closePath(); c.fill(); c.lineWidth = 12; c.beginPath(); c.arc(125, 138, 55, PI, 0); c.stroke(); for (const [x, y, r] of [[92, 122, 20], [122, 110, 24], [154, 122, 19]]) { c.beginPath(); c.arc(x, y, r, 0, 7); c.fill() }
    escribir(c, tu ? 'SPOTLESS' : "GAIL'S", 395, 120, 110, col, 'center', 350); escribir(c, tu ? 'HOMES' : 'SHINE', 395, 225, 110, col, 'center', 350);
    if (!tu) { c.strokeStyle = 'rgba(120,80,20,.35)'; c.lineWidth = 3; const r = rnd(77); for (let i = 0; i < 26; i++) { const x = r() * W, y = r() * H; c.beginPath(); c.moveTo(x, y); c.lineTo(x + (r() - .5) * 60, y + (r() - .5) * 20); c.stroke() } } }, 'iman6' + (tu ? 't' : 'g')), 0, 0, .0115, {...p, ei: .3});
  return g }
// cuaderno/libreta de Gail, abierto y apoyado (y = superficie). YEAR ONE $11,400 subrayado. cerrado: true
export function cuadernoGail(K, o = {}) { const g = G(K, o), p = {parent: g};
  if (o.cerrado) { K.rb(.3, .05, .4, '#7a4a2a', 0, .028, 0, {...p, rad: .012}); K.rb(.29, .03, .39, '#f1e6cc', .012, .028, 0, {...p, rad: .004}); K.rb(.3, .008, .4, '#7a4a2a', 0, .055, 0, {...p, rad: .003}); K.rb(.02, .062, .41, '#c9a24a', -.09, .03, 0, {...p, rad: .004}); return g }
  K.rb(.74, .03, .48, '#7a4a2a', 0, .016, 0, {...p, rad: .01});
  K.panel(.7, .45, K.tex(1120, 720, (c, W, H) => { c.fillStyle = '#f3e8c9'; c.fillRect(0, 0, W, H); c.strokeStyle = '#c9b98e'; c.lineWidth = 3; for (let y = 90; y < H - 30; y += 62) { c.beginPath(); c.moveTo(40, y); c.lineTo(W - 40, y); c.stroke() } c.lineWidth = 8; c.beginPath(); c.moveTo(W / 2, 0); c.lineTo(W / 2, H); c.stroke();
    const t = '#2c3e73'; escribir(c, "GAIL'S SHINE", 280, 130, 66, t, 'center', 470); ['Mrs. Ortiz  $40', 'The Bakers  $45', 'Mr. Dunn  $35', 'mirror  -$220', 'TAX BILL  !!'].forEach((s, i) => escribir(c, s, 70, 240 + i * 90, 46, i > 2 ? '#a02f2a' : t, 'left', 440));
    escribir(c, 'YEAR ONE', 840, 250, 100, t, 'center', 460); escribir(c, '$11,400', 840, 400, 160, t, 'center', 480); c.strokeStyle = '#d8343f'; c.lineWidth = 16; for (const d of [0, 34]) { c.beginPath(); c.moveTo(625, 500 + d); c.quadraticCurveTo(840, 486 + d, 1060, 496 + d); c.stroke() } }, 'libreta6'), 0, .033, 0, {...p, rx: -PI / 2, ei: .25}); return g }
// la hoja de ganancia del año (y = superficie)
export function hojaGanancia(K, o = {}) { const g = G(K, o), w = .44, h = .56; K.bx(w, .005, h, '#ffffff', 0, .003, 0, {parent: g}); K.panel(w - .01, h - .01, K.tex(660, 840, (c, W, H) => { c.fillStyle = '#fff'; c.fillRect(0, 0, W, H); escribir(c, 'YEAR ONE', W / 2, 110, 100, '#2b2f3d'); c.fillStyle = '#d5d9e2'; for (let i = 0; i < 6; i++) c.fillRect(70, 210 + i * 56, 520 - (i % 3) * 110, 20); escribir(c, 'PROFIT', W / 2, 610, 90, '#2b2f3d'); escribir(c, '$36,177', W / 2, 730, 150, '#1f7a44', 'center', W - 70) }, 'hoja6'), 0, .007, 0, {parent: g, rx: -PI / 2, ei: .25}); return g }
// bol de pretzels y pretzel suelto (acostados)
export function pretzel(K, o = {}) { const g = G(K, o), p = {parent: g}, c = '#a8672c', s = {...p, rx: PI / 2, r: .5}; for (const x of [-.022, .022]) K.to(.028, .009, c, x, 0, .006, s); K.to(.04, .009, c, 0, 0, -.01, {...s, arc: PI, rz: PI}); K.rb(.06, .014, .016, c, 0, 0, .026, {...p, rad: .006, ry: .5}); return g }
export function bolPretzels(K, o = {}) { const g = G(K, o), p = {parent: g}, r = rnd(12); K.cy(.11, .09, o.color ?? '#4f8fe0', 0, .045, 0, {...p, r2: .17, open: true, side: 2, seg: 28}); K.cy(.11, .012, o.color ?? '#4f8fe0', 0, .006, 0, p); for (let i = 0; i < 18; i++) pretzel(K, {parent: g, x: (r() - .5) * .2, y: .04 + r() * .065, z: (r() - .5) * .2, ry: r() * 6, rx: (r() - .5) * .7}); return g }
// caja de zapatos con recibos (y = superficie)
export function cajaZapatos(K, o = {}) { const g = G(K, o), p = {parent: g}, c = '#d6a463', r = rnd(8); K.rb(.46, .02, .3, c, 0, .01, 0, p); for (const s of [-1, 1]) { K.rb(.46, .15, .018, c, 0, .085, s * .15, {...p, rad: .005}); K.rb(.018, .15, .3, c, s * .23, .085, 0, {...p, rad: .005}) } for (let i = 0; i < 22; i++) K.bx(.1, .16, .003, i % 4 ? '#fbfaf2' : '#ffe9c2', (r() - .5) * .3, .1 + r() * .04, -.11 + i * .0105, {...p, rz: (r() - .5) * .7}); return g }
// caja registradora de juguete (y = base)
export function cajaJuguete(K, o = {}) { const g = G(K, o), p = {parent: g}; K.rb(.32, .11, .26, P.rojo, 0, .055, 0, {...p, rad: .03}); K.rb(.28, .12, .16, P.manteca, 0, .16, -.04, {...p, rad: .03}); for (let i = 0; i < 9; i++) K.cy(.018, .02, [P.cielo, P.menta, P.blanco][i % 3], -.07 + (i % 3) * .07, .118, .045 + ((i / 3) | 0) * .035, p); K.rb(.14, .07, .04, P.blanco, 0, .26, -.06, {...p, rad: .01}); K.cy(.012, .09, P.acero, .17, .14, 0, {...p, rz: -.6}); K.sp(.025, P.cielo, .2, .18, 0, p); return g }
// calendario de mesa con los 12 meses para Priya: el pretzel avanza. g.mes(m) 0..11 (con decimales); cruza la línea roja $12,000 en junio (m≈5). Mira hacia arriba (y = superficie)
export function calendarioPretzel(K, o = {}) { const g = G(K, o), M3 = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP'], W = 1.62, paso = W / 9;
  K.rb(W + .06, .012, .34, '#fffaf0', 0, .006, 0, {parent: g, rad: .004});
  M3.forEach((m, i) => { const x = -W / 2 + paso * (i + .5); K.panel(paso * .9, .09, texCartel(K, [{t: m, col: '#ffffff'}], {w: 200, h: 100, fondo: i >= 5 ? '#c4473f' : '#4f6d8f', radio: 10}), x, .0135, -.1, {parent: g, rx: -PI / 2, ei: .3}) });
  K.rb(.022, .016, .34, LIMPIO.rojo, -W / 2 + paso * 5.45, .016, 0, {parent: g, rad: .004}); placa(K, '$12,000', .34, .11, {parent: g, x: -W / 2 + paso * 5.45, y: .03, z: .19, rx: -PI / 2, fondo: LIMPIO.rojo, col: '#ffffff'});
  const pz = pretzel(K, {parent: g, y: .035, z: .06, s: 1.9}); g.mes = m => { const i = Math.max(0, Math.min(8, m)); pz.position.x = -W / 2 + paso * (i + .5); pz.position.y = .035 + Math.abs(Math.sin(i * PI)) * .06 }; g.mes(o.mes ?? 0); g.pretzel = pz; return g }
// celular gigante (mira a +z, centro; 1.5 de alto con s=1). g.chat({nombre, globos:[texto], borrador, borrar 0..1}) · g.llamada(nombre, estado: 'llamando'|'en llamada'|'terminada') · g.recibido(nombre, texto)
export function celular(K, o = {}) { const g = G(K, o), p = {parent: g}; K.rb(.86, 1.56, .07, '#22252f', 0, 0, 0, {...p, rad: .034});
  const L = lienzoVivo(K, 640, 1180, (c, W, H, e) => { c.fillStyle = e.tipo === 'llamada' ? '#2c3350' : '#f4f7fb'; c.fillRect(0, 0, W, H);
    const env = (s, ancho, px) => { c.font = `700 ${px}px Fredoka, Arial`; const out = ['']; for (const w of s.split(' ')) { const t = out[out.length - 1] ? out[out.length - 1] + ' ' + w : w; if (c.measureText(t).width > ancho && out[out.length - 1]) out.push(w); else out[out.length - 1] = t } return out };
    const globo = (txt, y, mio) => { const ls = env(txt, 440, 56), h = ls.length * 70 + 50; c.fillStyle = mio ? '#2fc0b0' : '#dde3ee'; c.beginPath(); c.roundRect(mio ? W - 530 : 30, y, 500, h, 40); c.fill(); ls.forEach((l, i) => escribir(c, l, mio ? W - 500 : 60, y + 60 + i * 70, 56, mio ? '#ffffff' : '#22252f', 'left')); return y + h + 30 };
    if (e.tipo === 'llamada') { c.fillStyle = '#ffd23f'; c.beginPath(); c.arc(W / 2, 330, 150, 0, 7); c.fill(); escribir(c, e.nombre[0], W / 2, 342, 170, '#2b2f3d'); escribir(c, e.nombre, W / 2, 580, 110, '#ffffff', 'center', W - 40); escribir(c, e.estado, W / 2, 690, 54, '#b9c2e0', 'center', W - 40);
      c.fillStyle = e.estado === 'call ended' ? '#666d85' : '#e8505f'; c.beginPath(); c.arc(W / 2, 960, 90, 0, 7); c.fill(); c.fillStyle = '#fff'; c.fillRect(W / 2 - 45, 946, 90, 28); return }
    c.fillStyle = '#2d4f8a'; c.fillRect(0, 0, W, 150); escribir(c, e.nombre, W / 2, 82, 70, '#fff'); let y = 200; for (const t of e.globos ?? []) y = globo(t, y, false);
    c.fillStyle = '#ffffff'; c.fillRect(0, H - 330, W, 330); c.strokeStyle = '#d3d9e4'; c.lineWidth = 6; c.strokeRect(24, H - 300, W - 48, 260);
    if (e.enviado) { globo(e.enviado, y, true) } else if (e.borrador) { const s = e.borrador.slice(0, Math.ceil(e.borrador.length * (1 - (e.borrar ?? 0)))); env(s, W - 110, 62).forEach((l, i) => escribir(c, l, 55, H - 240 + i * 76, 62, '#22252f', 'left')) } }, [{tipo: 'chat', nombre: 'GAIL'}]);
  K.panel(.79, 1.456, L.tx, 0, 0, .0365, {...p, ei: .55});
  g.chat = e => L.poner({tipo: 'chat', nombre: 'GAIL', ...e}); g.llamada = (nombre = 'GAIL', estado = 'incoming call') => L.poner({tipo: 'llamada', nombre, estado}); g.recibido = (nombre, texto) => L.poner({tipo: 'chat', nombre, globos: [texto]}); return g }
// libretita grasosa de millas (y = superficie). g.millas(n) escribe el total; 6,744 es el final
export function libretaMillas(K, o = {}) { const g = G(K, o), p = {parent: g}; K.rb(.42, .02, .54, '#3d5a73', 0, .01, 0, {...p, rad: .006});
  const L = lienzoVivo(K, 560, 720, (c, W, H, n) => { c.fillStyle = '#fbf6e4'; c.fillRect(0, 0, W, H); c.strokeStyle = '#cbd6e6'; c.lineWidth = 3; for (let y = 130; y < H; y += 60) { c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke() } c.fillStyle = 'rgba(150,110,40,.16)'; for (const [x, y, r] of [[80, 610, 60], [480, 190, 45], [430, 660, 80]]) { c.beginPath(); c.arc(x, y, r, 0, 7); c.fill() }
    escribir(c, 'MILES', W / 2, 75, 80, '#2c3e73'); ['Mon  18', 'Tue  22', 'Wed  15', 'Thu  24', 'Fri  19'].forEach((s, i) => escribir(c, s, 60, 160 + i * 60, 46, '#2c3e73', 'left')); escribir(c, 'TOTAL', W / 2, 500, 60, '#2c3e73'); escribir(c, n.toLocaleString('en-US'), W / 2, 610, 150, '#a02f2a', 'center', W - 40) }, [o.millas ?? 0]);
  K.panel(.39, .5, L.tx, 0, .0215, 0, {...p, rx: -PI / 2, ei: .25}); g.millas = n => L.poner(Math.round(n)); return g }
// factura de limpieza parada (mira a +z). g.impuesto(f) aparece el renglón nuevo SALES TAX $9
export function factura(K, o = {}) { const g = G(K, o), p = {parent: g}; K.rb(.8, 1.0, .02, '#ffffff', 0, 0, 0, {...p, rad: .008});
  const L = lienzoVivo(K, 640, 800, (c, W, H, f) => { c.fillStyle = '#fff'; c.fillRect(0, 0, W, H); escribir(c, 'INVOICE', W / 2, 90, 90, '#2d4f8a'); escribir(c, 'House cleaning', 50, 260, 54, '#2b2f3d', 'left', 360); escribir(c, '$150', W - 50, 260, 64, '#2b2f3d', 'right');
    c.save(); c.beginPath(); c.rect(0, 320, W * f, 120); c.clip(); escribir(c, 'Sales tax 6%', 50, 380, 54, '#c4473f', 'left', 360); escribir(c, '$9', W - 50, 380, 64, '#c4473f', 'right'); c.restore();
    c.fillStyle = '#2b2f3d'; c.fillRect(40, 480, W - 80, 8); escribir(c, 'TOTAL', 50, 590, 70, '#2b2f3d', 'left'); escribir(c, f >= 1 ? '$159' : '$150', W - 50, 590, 110, '#1f7a44', 'right') }, [o.f ?? 0]);
  K.panel(.77, .962, L.tx, 0, 0, .0115, {...p, ei: .3}); g.impuesto = f => L.poner(Math.round(clamp(f) * 40) / 40); return g }
// tablero del auto (mira a +z, centro). g.luces(true) enciende todos los testigos
export function tablero(K, o = {}) { const g = G(K, o), p = {parent: g}; K.rb(2.4, 1.0, .2, '#2f3342', 0, 0, -.12, {...p, rad: .09});
  const L = lienzoVivo(K, 1100, 420, (c, W, H, on, kmh) => { c.fillStyle = '#14161f'; c.fillRect(0, 0, W, H); for (const [cx, v] of [[250, kmh], [850, .35]]) { c.strokeStyle = '#8b93ab'; c.lineWidth = 12; c.beginPath(); c.arc(cx, 230, 150, PI * .75, PI * 2.25); c.stroke(); const a = PI * (.75 + 1.5 * v); c.strokeStyle = '#ff6b5e'; c.lineWidth = 14; c.beginPath(); c.moveTo(cx, 230); c.lineTo(cx + Math.cos(a) * 125, 230 + Math.sin(a) * 125); c.stroke() }
    [['CHECK', '#ffb02e'], ['BATT', '#ff5348'], ['OIL', '#ff5348'], ['ABS', '#ffb02e'], ['TEMP', '#ff5348'], ['BRAKE', '#ff5348']].forEach(([t, col], i) => { const x = 440 + (i % 2) * 130, y = 80 + ((i / 2) | 0) * 100; c.fillStyle = on ? col : '#262a38'; c.beginPath(); c.roundRect(x, y, 112, 72, 14); c.fill(); escribir(c, t, x + 56, y + 38, 34, on ? '#14161f' : '#4a5068', 'center', 100) }) }, [false, .4]);
  K.panel(2.1, .8, L.tx, 0, .02, .001, {...p, ei: .8}); g.luces = (on, v = on ? 0 : .4) => L.poner(on, Math.round(v * 40) / 40); return g }
// volante de auto (mira a +z, centro)
export function volanteAuto(K, o = {}) { const g = G(K, o), p = {parent: g}; K.to(.3, .045, '#2b2f3d', 0, 0, 0, {...p, r: .5}); for (const a of [0, 2.1, -2.1]) K.rb(.05, .28, .04, '#2b2f3d', -Math.sin(a) * .15, -Math.cos(a) * .15, 0, {...p, rz: -a, rad: .018}); K.cy(.09, .07, '#3d4254', 0, 0, 0, {...p, rx: PI / 2}); return g }
// alternador suelto (origen = centro, ~.3)
export function alternador(K, o = {}) { const g = G(K, o), p = {parent: g}; K.cy(.11, .15, '#2e3038', 0, 0, 0, {...p, rx: PI / 2, seg: 20, m: .5}); for (let i = 0; i < 8; i++) K.rb(.02, .03, .12, '#5b6070', Math.cos(i * PI / 4) * .11, Math.sin(i * PI / 4) * .11, 0, {...p, rad: .006, rz: i * PI / 4}); K.cy(.065, .04, P.acero, 0, 0, .1, {...p, rx: PI / 2, m: .8}); K.cy(.025, .06, P.acero, 0, 0, .12, {...p, rx: PI / 2, m: .8}); K.rb(.06, .06, .08, '#1c1e25', .07, .1, -.02, {...p, rad: .012}); return g }
// SENATOR, el gato de Lois: gordo, gris, con collar. Origen = base (sentado), ~.55 de alto. g.mirar(yaw, pitch) gira la cabeza; la cola se mueve sola
export function senator(K, o = {}) { const g = G(K, o), p = {parent: g}, c = o.color ?? '#7d8294', cl = '#e9e6e0';
  K.sp(.17, c, 0, .17, -.02, {...p, s: [1, 1.05, 1.05]}); K.sp(.11, cl, 0, .17, .09, {...p, s: [1, 1.2, .8]}); for (const s of [-1, 1]) { K.rb(.07, .14, .08, c, s * .065, .07, .13, {...p, rad: .03}); K.sp(.045, cl, s * .065, .03, .165, {...p, s: [1, .65, 1.1]}) }
  const h = K.grupo(0, .4, .04, {parent: g}), q = {parent: h}; K.sp(.14, c, 0, 0, 0, {...q, s: [1.12, .92, .95]}); for (const s of [-1, 1]) { K.co(.05, .1, c, s * .095, .13, 0, {...q, rz: -s * .3, seg: 8}); K.co(.026, .055, '#f4a7b9', s * .093, .125, .025, {...q, rz: -s * .3, seg: 8}); K.sp(.03, '#ffd23f', s * .06, .02, .12, {...q, s: [1, .8, .5], e: '#c99a10', ei: .35}); K.sp(.011, '#14161f', s * .06, .02, .137, {...q, s: [.6, 1.5, .5]}); K.sp(.045, cl, s * .032, -.048, .112, {...q, s: [1, .75, .7]}); K.rb(.008, .014, .13, P.tinta, s * .06, .038, .118, {...q, rz: s * 1.57, ry: 1.57, rad: .002}); for (const d of [-.012, .012]) K.bx(.1, .0035, .0035, '#ffffff', s * .12, -.045 + d, .115, {...q, rz: s * d * 8}) } K.sp(.016, '#f07a92', 0, -.028, .142, q);
  K.to(.11, .018, LIMPIO.rojo, 0, .31, .035, {...p, rx: PI / 2 - .15}); K.sp(.026, LIMPIO.oro, 0, .295, .16, {...p, m: .6, r: .3});
  const cola = K.grupo(.1, .06, -.14, {parent: g}); const seg = []; let padre = cola; for (let i = 0; i < 7; i++) { const s = K.grupo(i ? .07 : 0, 0, 0, {parent: padre}); K.sp(.048 - i * .002, i > 5 ? cl : c, .035, 0, 0, {parent: s, s: [1.3, 1, 1]}); seg.push(s); padre = s }
  K.tick(t => seg.forEach((s, i) => { s.rotation.y = .22 + Math.sin(t * 2 - i * .5) * .12; s.rotation.z = i > 2 ? Math.sin(t * 1.4 - i * .4) * .1 + .12 : 0 }));
  g.mirar = (yaw = 0, pitch = 0) => { h.rotation.y = yaw; h.rotation.x = pitch }; return g }

// ================================================================= AUTOS (miran a +x; el costado con puerta mira a +z)
function rueda(K, g, x, z, r = .27) { const w = K.grupo(x, r, z, {parent: g}); K.cy(r, .2, '#23252d', 0, 0, 0, {parent: w, rx: PI / 2, seg: 28}); K.cy(r * .52, .22, P.acero, 0, 0, 0, {parent: w, rx: PI / 2, seg: 20, m: .7, r: .3}); K.rb(r * .14, r * .85, .02, '#8a92a5', 0, 0, z > 0 ? .12 : -.12, {parent: w, rad: .005}); return w }
// TU auto: hatchback celeste viejo, ventanas abiertas (se ve adentro). 2.9 largo × 1.4 ancho × ~1.75 alto.
// o: {capo 0..1, iman: 'tu'|'gail'|null, carga: true (aspiradora y baldes atrás)}. g.capo(f), g.ruedas(ang), g.iman (grupo; puerta en z=.72, y=.66), g.motor (punto del alternador), g.asiento (marca para sentar al conductor)
export function tuAuto(K, o = {}) { const g = G(K, o), p = {parent: g}, c = o.color ?? '#7fb6d9', osc = '#5d94b8';
  K.rb(2.05, .55, 1.4, c, -.42, .55, 0, {...p, rad: .14, r: .35}); K.rb(.84, .26, 1.4, c, 1.02, .405, 0, {...p, rad: .08, r: .35}); K.rb(.14, .25, 1.36, c, 1.38, .62, 0, {...p, rad: .05});
  // motor bajo el capó
  K.bx(.66, .03, 1.1, '#23252d', .95, .545, 0, p); K.rb(.3, .13, .4, '#4a4f5e', .85, .62, -.22, {...p, rad: .03}); K.rb(.22, .14, .2, '#1d1f27', .82, .62, .32, {...p, rad: .02}); for (const s of [-.03, .09]) K.cy(.02, .03, P.rojo, .82 + s, .7, .32, p); const alt = alternador(K, {parent: g, x: 1.14, y: .63, z: .12, s: .8, ry: PI / 2});
  for (const s of [-1, 1]) K.rb(.8, .14, .1, c, .98, .6, s * .65, {...p, rad: .035, r: .35});
  const cp = K.grupo(.6, .72, 0, {parent: g}); K.rb(.8, .07, 1.38, c, .4, .0, 0, {parent: cp, rad: .03, r: .3}); K.bx(.6, .012, .03, osc, .42, .042, 0, {parent: cp});
  // cabina: parantes, techo y vidrios casi invisibles
  K.rb(1.78, .15, 1.36, c, -.43, 1.68, 0, {...p, rad: .07, r: .35});
  for (const s of [-1, 1]) { K.rb(.13, .98, .08, c, .43, 1.24, s * .64, {...p, rz: .42, rad: .03}); K.rb(.11, .86, .08, c, -.47, 1.23, s * .65, {...p, rad: .03}); K.rb(.34, .86, .08, c, -1.24, 1.23, s * .645, {...p, rad: .035}); K.rb(1.75, .1, .08, c, -.5, .83, s * .66, {...p, rad: .03}); K.bx(1.5, .76, .006, K.vidrio(.2, '#bfe3ff'), -.45, 1.25, s * .665, {...p, cast: false, recv: false});
    K.rb(.14, .04, .02, P.acero, -.22, .73, s * .71, {...p, rad: .008, m: .7 }); K.bx(.012, .46, .006, osc, -.45, .55, s * .703, p); K.bx(.012, .46, .006, osc, .42, .55, s * .703, p) }
  K.rb(.12, .75, 1.3, c, -1.38, 1.2, 0, {...p, rad: .04, r: .35}); K.rb(.03, .5, .5, '#3d4254', -.55, 1.05, -.05, {...p, rad: .014}); K.rb(.3, .24, 1.2, '#3d4254', .36, .9, 0, {...p, rad: .06}); volanteAuto(K, {parent: g, x: .14, y: 1.03, z: .24, s: .55, ry: -PI / 2 + .1});
  // luces y paragolpes
  for (const s of [-1, 1]) { K.rb(.04, .11, .24, '#fff6c9', 1.46, .66, s * .48, {...p, e: '#ffefb0', ei: o.faros ? 2 : .35, rad: .015}); K.rb(.04, .14, .18, P.rojo, -1.45, .66, s * .52, {...p, e: P.rojo, ei: .4, rad: .015}) }
  for (const x of [-1.46, 1.46]) K.rb(.1, .14, 1.42, P.grisOsc, x, .36, 0, {...p, rad: .045});
  for (const x of [.95, -1.0]) for (const s of [-1, 1]) K.to(.33, .055, osc, x, .29, s * .71, {...p, arc: PI});
  const R = [[.95, .66], [-1.0, .66], [.95, -.66], [-1.0, -.66]].map(([x, z]) => rueda(K, g, x, z, .29));
  if (o.carga) { aspiradora(K, {parent: g, x: -1.05, y: .8, z: -.2, s: .85}); balde(K, {parent: g, x: -.8, y: .82, z: .28, s: 1, color: LIMPIO.turquesa}); balde(K, {parent: g, x: -1.14, y: .82, z: .3, color: P.rojo}); caddy(K, {parent: g, x: -.72, y: .82, z: -.3, ry: 1.2}); trapeador(K, {parent: g, x: -.75, y: .8, z: 0, rz: 1.2, s: .8}) }
  const im = K.grupo(-.01, .57, .715, {parent: g}); if (o.iman) iman(K, {parent: im, quien: o.iman, w: .6});
  g.capo = f => { cp.rotation.z = clamp(f) * 1.0 }; g.capo(o.capo ?? 0); g.ruedas = a => R.forEach(w => { w.rotation.z = -a }); g.iman = im; g.alternador = alt; g.motor = [1.14, .63, .12]; g.asiento = {x: -.22, y: .5, z: .2, ry: PI / 2}; return g }
// el auto diminuto de TASHA: fucsia, del tamaño de una bañera, con techo corredizo. g.asiento para sentarla; g.aspiradora (asoma por el techo; .visible) ; g.ruedas(ang)
export function autito(K, o = {}) { const g = G(K, o), p = {parent: g}, c = o.color ?? '#ff6fa8';
  K.rb(2.0, .58, 1.3, c, 0, .56, 0, {...p, rad: .28, r: .3}); K.rb(1.34, .09, 1.18, c, -.12, 1.7, -0, {...p, rad: .045, r: .3}); K.bx(.62, .012, .72, '#22252f', -.22, 1.752, 0, p);
  for (const s of [-1, 1]) { K.rb(.08, .92, .07, c, .5, 1.28, s * .57, {...p, rz: .24, rad: .025}); K.rb(.1, .9, .07, c, -.72, 1.27, s * .58, {...p, rz: -.12, rad: .03}); K.bx(1.1, .8, .006, K.vidrio(.1), -.12, 1.26, s * .59, {...p, cast: false, recv: false});
    K.sp(.13, '#fff6c9', .96, .66, s * .4, {...p, e: '#ffefb0', ei: .4, s: [.45, 1, 1]}); K.to(.135, .02, P.acero, .99, .66, s * .4, {...p, ry: PI / 2, m: .8}) }
  K.sp(.012, P.tinta, .7, .9, .1, p); K.rb(.22, .2, .9, '#3d4254', .5, .88, 0, {...p, rad: .06}); volanteAuto(K, {parent: g, x: .34, y: 1.0, z: .18, s: .48, ry: -PI / 2});
  const R = [[.66, .6], [-.68, .6], [.66, -.6], [-.68, -.6]].map(([x, z]) => rueda(K, g, x, z, .25));
  const as = aspiradora(K, {parent: g, x: -.36, y: 1.12, z: -.05, s: 1.05, rz: .1}); as.visible = o.aspiradora ?? true;
  g.aspiradora = as; g.ruedas = a => R.forEach(w => { w.rotation.z = -a }); g.asiento = {x: 0, y: .42, z: .18, ry: PI / 2}; return g }

// ================================================================= SETS
// ---------- 1 · la agencia de Gail ----------
// o: {reloj: [h,m], hora, cajon 0..1, papeles (pila de carpetas, def 6)}
export async function setAgencia(M, o = {}) { const K = kit(M); await cargarFuentes();
  sala(K, {w: 10, d: 6.4, h: 3.5, pisoColor: '#b98a63', pared: '#cfe0d8', zocalo: '#f6efe2', zocaloH: .8, rodapie: '#5a4636', ventanas: [{lado: 'fondo', x: -2.0, y: 1.15, w: 1.5, h: 1.3, cortina: '#b0607f'}], puertas: [{lado: 'fondo', x: 3.3, w: 1.15, h: 2.3, color: '#8a5a44'}]});
  luz(M, o.hora ?? 'interior', {radio: 7, brillo: .92});
  // cartel y reloj
  placa(K, ["GAIL PRUITT", 'INSURANCE'], 1.7, .62, {x: .05, y: 2.52, z: -3.12, fondo: '#2d4f8a', col: '#fff6ef'});
  const reloj = PR.relojPared(K, {x: 1.65, y: 2.3, z: -3.12, r: .34, h: (o.reloj ?? [4, 55])[0], m: (o.reloj ?? [4, 55])[1]});
  PR.alfombra(K, {x: 0, z: .3, w: 3.4, d: 2.4, color: '#e8c9a0', borde: '#8f3b52'});
  // escritorio de Gail (tapa a .75), silla y frasco
  K.rb(2.0, .06, .85, '#8a5a3c', 0, .72, 0, {rad: .02}); K.rb(1.9, .56, .05, '#74482f', 0, .4, .36, {rad: .015}); for (const s of [-1, 1]) K.rb(.07, .69, .75, '#74482f', s * .93, .345, 0, {rad: .015});
  const nombre = placa(K, 'GAIL', .46, .14, {x: .42, y: .825, z: .36, fondo: '#d9b04a'});
  PR.silla(K, {x: 0, z: -.72, ry: 0, color: '#8f3b52'}); K.rb(.4, .13, .38, '#8f3b52', 0, .55, -.72, {rad: .05});
  const frasco = frascoAlmendras(K, {x: -.62, y: .75, z: .08});
  const cred = credencial(K, {x: -.2, y: .752, z: .2, ry: .15}); cred.visible = !!o.credencial;
  PR.monitor(K, {x: .72, y: .75, z: -.2, w: .42, h: .3, ry: PI - .5}); PR.boligrafo(K, {x: .2, y: .757, z: .1});
  // archivo lateral con EL cajón (abre hacia +z, adentro el imán amarillo y el cuaderno)
  const cx = 1.5, cz = -.55; K.rb(.72, .42, .5, '#9aa3b2', cx, .21, cz, {rad: .02}); for (const s of [-1, 1]) K.rb(.04, .34, .5, '#9aa3b2', cx + s * .34, .59, cz, {rad: .012}); K.rb(.72, .04, .52, '#7d8799', cx, .78, cz, {rad: .012}); K.rb(.66, .34, .03, '#5b6475', cx, .59, cz - .23, {rad: .008}); K.rb(.6, .3, .015, '#8c95a7', cx, .22, cz + .26, {rad: .006}); K.rb(.16, .03, .02, P.acero, cx, .3, cz + .275, {m: .7});
  const cj = K.grupo(cx, .5, cz); K.rb(.62, .025, .46, '#6d7684', 0, 0, 0, {parent: cj, rad: .008}); for (const s of [-1, 1]) K.rb(.022, .12, .46, '#8c95a7', s * .3, .07, 0, {parent: cj, rad: .006}); K.rb(.62, .12, .022, '#8c95a7', 0, .07, -.22, {parent: cj, rad: .006}); K.rb(.66, .24, .035, '#aab2c2', 0, .11, .25, {parent: cj, rad: .012}); K.rb(.18, .035, .03, P.acero, 0, .15, .285, {parent: cj, m: .7, r: .3});
  const im = iman(K, {parent: cj, x: -.06, y: .05, z: .04, rx: -PI / 2, rz: .12, w: .42}), cu = cuadernoGail(K, {parent: cj, x: .16, y: .02, z: -.06, s: .72, cerrado: true, ry: -.2}); im.position.y = .09;
  const cajon = {abrir: f => { cj.position.z = cz + .44 * clamp(f) }, grupo: cj, iman: im, cuaderno: cu, pos: [cx, .6, cz + .44]}; cajon.abrir(o.cajon ?? 0);
  // recepción de TÚ (a la izquierda): dos teléfonos, pila de carpetas que no baja, silla vencida hacia la izquierda
  PR.mesa(K, {x: -3.0, z: -.1, w: 1.7, d: .75, h: .75, color: '#c98d5a'}); K.rb(1.6, .45, .04, '#e2b98a', -3.0, .42, .26, {rad: .015});
  const silla = PR.silla(K, {x: -3.0, z: -.8, color: '#5b6475'}); silla.rotation.z = .09; K.rb(.4, .12, .38, '#5b6475', -3.04, .54, -.8, {rad: .05, rz: .09});
  const telefonos = [-3.62, -2.38].map((x, i) => { const t = K.grupo(x, .75, .02, {ry: i ? -.3 : .3}); K.rb(.26, .07, .2, i ? '#e8505f' : '#2b2f3d', 0, .035, 0, {parent: t, rad: .025}); const tubo = K.grupo(0, .1, -.02, {parent: t}); K.rb(.28, .05, .06, i ? '#e8505f' : '#2b2f3d', 0, 0, 0, {parent: tubo, rad: .022}); for (const s of [-1, 1]) K.rb(.08, .06, .08, i ? '#e8505f' : '#2b2f3d', s * .11, -.015, 0, {parent: tubo, rad: .025}); for (let k = 0; k < 6; k++) K.sp(.012, '#fff', -.05 + (k % 3) * .05, .072, .03 + ((k / 3) | 0) * .03, {parent: t, seg: 8}); return {g: t, tubo, sonar: (t0 = 0, t1 = 99) => K.tick(tm => { const on = tm >= t0 && tm < t1 && ((tm - t0) % 1) < .6; tubo.rotation.z = on ? Math.sin(tm * 40) * .14 : 0; tubo.position.y = .1 + (on ? Math.abs(Math.sin(tm * 30)) * .025 : 0) })} });
  const pila = []; const r = rnd(3), cols = ['#d6a463', '#e9d3a0', '#c96f5c', '#7aa7c9']; for (let i = 0; i < 14; i++) { const f = K.grupo(-2.45 + (r() - .5) * .04, .75 + i * .036, -.22, {ry: (r() - .5) * .35}); K.rb(.34, .032, .26, cols[i % 4], 0, .017, 0, {parent: f, rad: .006}); K.bx(.3, .008, .24, '#fbfaf2', .022, .019, .004, {parent: f}); pila.push(f) }
  const carpetas = n => pila.forEach((f, i) => { f.visible = i < n }); carpetas(o.papeles ?? 8);
  PR.planta(K, {x: 4.3, z: -2.2, tipo: 'alta', h: 1.3}); PR.estante(K, {x: -4.3, z: -2.85, w: 1.0, h: 1.6});
  return {marcas: {gail: {x: 0, y: ySentado(.62), z: -.72, ry: 0}, gailParada: {x: .7, y: 0, z: -1.0, ry: -.3}, tu: {x: -1.35, y: 0, z: .45, ry: 1.35}, tuFrente: {x: 0, y: 0, z: 1.15, ry: PI}, tuSilla: {x: -1.3, y: ySentado(.48), z: .2, ry: 1.9}, recepcion: {x: -3.04, y: ySentado(.6), z: -.78, ry: 0}, puerta: {x: 3.3, y: 0, z: -2.6, ry: 0}},
    piezas: {reloj, cajon, frasco, credencial: cred, nombre, telefonos, carpetas, silla}} }

// ---------- 2 · la cocina de Lois (isla de mármol) ----------
// o: {manchas 0..1, hora, silla: true (la silla de cocina desde donde Lois dirige), rociador}
export async function setLois(M, o = {}) { const K = kit(M); await cargarFuentes();
  sala(K, {w: 9, d: 6, h: 3.4, pisoColor: '#c9925f', pared: '#f6dfa8', zocalo: '#fff6e6', zocaloH: .5, rodapie: '#8a5a44', ventanas: [{lado: 'fondo', x: 0, y: 1.35, w: 1.7, h: 1.15, cortina: '#7fb77a'}]});
  luz(M, o.hora ?? 'interior', {radio: 6, brillo: .76});
  // muebles del fondo: bajo mesada menta, bacha y heladera retro
  for (const s of [-1, 1]) { K.rb(1.75, .78, .55, '#9fd1bd', s * 1.95, .39, -2.7); K.rb(1.82, .05, .6, '#c98d5a', s * 1.95, .805, -2.68, {rad: .02}); for (let i = 0; i < 3; i++) K.rb(.48, .55, .02, '#b6e0ce', s * 1.95 - .56 + i * .56, .4, -2.415, {rad: .008}); PR.repisa(K, {x: s * 2.05, y: 1.85, z: -2.88, w: 1.4, seed: s + 4}) }
  K.rb(2.1, .78, .55, '#9fd1bd', 0, .39, -2.7); K.rb(2.1, .05, .6, '#c98d5a', 0, .805, -2.68, {rad: .02}); K.rb(.7, .02, .36, '#8a93a5', 0, .835, -2.66, {m: .7, r: .3}); K.cy(.022, .28, P.acero, 0, .97, -2.9, {m: .85}); K.rb(.03, .03, .2, P.acero, 0, 1.1, -2.8, {m: .85});
  K.rb(.85, 1.9, .7, '#f28b7a', -3.75, .95, -2.5, {rad: .18, r: .35}); K.bx(.82, .02, .01, '#c96a5c', -3.75, 1.3, -2.14); K.rb(.04, .35, .05, P.acero, -3.42, 1.55, -2.12, {m: .8});
  // foto de Harold
  const foto = PR.cuadro(K, {x: 3.4, y: 1.75, z: -2.98, w: .5, h: .62, marco: '#8a5a34', tex: texCartel(K, [{t: 'HAROLD', col: '#5a4030'}], {w: 260, h: 320, fondo: '#e8d6b0'})});
  // isla: tapa a .76
  K.rb(2.2, .56, .95, '#3f6f86', 0, .28, 0, {rad: .04}); for (let i = 0; i < 3; i++) { K.rb(.62, .42, .02, '#4f8399', -.68 + i * .68, .28, .48, {rad: .008}); K.sp(.022, P.dorado, -.68 + i * .68, .42, .505, {m: .7}) }
  const mtex = K.tex(1024, 512, (c, W, H) => { c.fillStyle = '#f6f4f0'; c.fillRect(0, 0, W, H); const r = rnd(41); for (let i = 0; i < 16; i++) { c.strokeStyle = `rgba(120,126,140,${.14 + r() * .26})`; c.lineWidth = 1 + r() * 5; let x = r() * W, y = r() * H; c.beginPath(); c.moveTo(x, y); for (let k = 0; k < 6; k++) { x += 40 + r() * 80; y += (r() - .5) * 90; c.lineTo(x, y) } c.stroke() } }, 'marmol6');
  K.rb(2.5, .08, 1.15, '#f1efe9', 0, .60, 0, {rad: .025, r: .12}); K.pl(2.44, 1.09, K.mat('#ffffff', {map: mtex, r: .14}), 0, .6425, 0, {rx: -PI / 2});
  // marcas del ácido: constelación opaca, aparecen de a una
  const mm = K.mat('#a89c7c', {r: 1, op: .82}), r = rnd(19), man = []; for (let i = 0; i < 17; i++) { const g = K.grupo(-.55 + r() * 1.1, .646 + i * .0002, -.3 + r() * .62); const R = .025 + r() * .06; K.cy(R, .002, mm, 0, 0, 0, {parent: g, seg: 14, cast: false, s: [1, 1, .6 + r() * .5]}); K.to(R, .004, K.mat('#aaa084', {r: 1}), 0, .001, 0, {parent: g, rx: PI / 2, cast: false, s: [1, .8, .4]}); man.push(g) }
  const manchas = f => man.forEach((g, i) => { const u = clamp(f * man.length - i); g.visible = u > 0; g.scale.set(u || .01, 1, u || .01) }); manchas(o.manchas ?? 0);
  if (o.silla !== false) PR.silla(K, {x: 2.0, z: .5, ry: -.9, color: '#c98d5a'});
  PR.planta(K, {x: 3.8, z: -.6, tipo: 'maceta', h: 1.1});
  return {marcas: {tu: {x: -.15, y: 0, z: -.82, ry: 0}, lois: {x: 1.55, y: 0, z: -.15, ry: -.75}, loisSilla: {x: 2.0, y: ySentado(.48), z: .5, ry: -.9}, piedra: {x: -1.55, y: 0, z: .1, ry: .75}, senator: {x: -.9, y: .642, z: -.1, ry: .5}, isla: [0, .645, 0]}, piezas: {manchas, foto, tapa: .642}} }

// ---------- 3 · la vereda de los bungalows ----------
function arbusto(K, x, z, r = .3) { for (const [a, b, s] of [[0, 0, 1], [-.22, .03, .75], [.22, .02, .8]]) K.sp(r * s, '#4f9f5f', x + a, r * s * .8, z + b, {flat: true, seg: 10}) }
function bungalow(M, K, x, {pared = LIMPIO.ladrillo, techo = '#54606f', puerta = '#2f8f7a', num, luzes = false} = {}) { const g = K.grupo(x, 0, -2.2), p = {parent: g};
  const lt = K.tex(512, 320, (c, W, H) => { c.fillStyle = '#e9d8c6'; c.fillRect(0, 0, W, H); const r = rnd(7); for (let f = 0; f < 10; f++) for (let i = -1; i < 7; i++) { c.fillStyle = pared; c.globalAlpha = .82 + r() * .18; c.fillRect(i * 82 + (f % 2) * 41 + 2, f * 32 + 2, 78, 28) } c.globalAlpha = 1 }, 'ladr6' + pared);
  K.rb(3.8, 2.3, 1.6, K.mat(pared), 0, 1.15, -.1, {...p, rad: .02}); K.pl(3.78, 2.28, K.mat('#ffffff', {map: lt, r: .9}), 0, 1.15, .715, {...p});
  // techo a dos aguas con frontón
  const sh = new K.THREE.Shape(); sh.moveTo(-2.15, 0); sh.lineTo(2.15, 0); sh.lineTo(0, 1.15); sh.closePath(); const tg = new K.THREE.Mesh(new K.THREE.ExtrudeGeometry(sh, {depth: 1.9, bevelEnabled: false}), K.mat(techo)); tg.position.set(0, 2.3, -1.05); tg.castShadow = true; g.add(tg); K.sp(.17, '#dff3ff', 0, 2.72, .87, {...p, s: [1, 1, .2]}); K.to(.19, .035, P.blanco, 0, 2.72, .88, p); K.rb(4.35, .1, 1.95, P.blanco, 0, 2.3, -.1, {...p, rad: .02});
  // porche: piso, escalón, columnas y alero
  K.rb(3.8, .28, 1.25, '#cdb9a0', 0, .14, 1.33, {...p, rad: .02}); K.rb(1.3, .14, .35, '#bda88f', 0, .07, 2.13, {...p, rad: .02}); for (const s of [-1, 1]) { K.rb(.24, .55, .24, K.mat(pared), s * 1.76, .55, 1.82, {...p}); K.rb(.13, 1.55, .13, P.blanco, s * 1.76, 1.6, 1.82, {...p, rad: .02}) } K.rb(4.0, .16, 1.45, techo, 0, 2.45, 1.35, {...p, rad: .03});
  // puerta (con bisagra) y ventana
  K.rb(.98, 1.82, .05, P.blanco, .35, 1.19, .73, {...p, rad: .01}); K.bx(.86, 1.74, .02, '#3a2f33', .35, 1.17, .755, p); const pt = K.grupo(-.08, .28, .78, {parent: g}); K.rb(.86, 1.74, .05, puerta, .43, .87, 0, {parent: pt, rad: .012}); K.sp(.04, P.dorado, .74, .85, .045, {parent: pt, m: .8}); K.sp(.13, '#dff3ff', .43, 1.38, .02, {parent: pt, s: [1, 1, .18]}); K.rb(.34, .06, .02, P.dorado, .43, .72, .03, {parent: pt, rad: .008, m: .6});
  if (num) placa(K, num, .34, .17, {parent: g, x: 1.12, y: 1.75, z: .74, fondo: P.tinta, col: '#ffffff'});
  const mv = K.mat(luzes ? '#ffd98a' : '#bfe3f5', luzes ? {e: '#ffca6a', ei: .9} : {r: .2}); K.bx(1.05, .92, .03, mv, -1.05, 1.38, .73, p); for (const s of [-1, 0, 1]) K.rb(.06, 1.0, .07, P.blanco, -1.05 + s * .55, 1.38, .76, p); for (const s of [-1, 0, 1]) K.rb(1.16, .06, .07, P.blanco, -1.05, 1.38 + s * .48, .76, p); K.rb(1.3, .07, .24, P.blanco, -1.05, .84, .86, p);
  const abrir = f => { pt.rotation.y = -clamp(f) * 1.7 };
  return {G: g, abrir, puerta: [x + .35, .28, -1.2], ventana: [x - 1.05, .9, -1.34]} }
// o: {hora: 'manana'|'atardecer'|'noche'|'invierno'..., limonada: true, auto: 'tu'|'tasha'|null, autoX, iman, capo}
export async function setVereda(M, o = {}) { const K = kit(M); await cargarFuentes(); const noche = o.hora === 'noche';
  K.bx(60, .2, 40, '#8fbf6f', 0, -.15, -8, {cast: false}); K.bx(40, .06, 1.3, '#d9cdb8', 0, .0, .75, {cast: false}); for (let i = -18; i <= 18; i += 1.6) K.bx(.03, .065, 1.3, '#b5a892', i, .002, .75, {cast: false});
  K.bx(40, .12, .2, '#bdb3a3', 0, 0, 1.5, {cast: false}); K.bx(40, .06, 6, '#4b4f5c', 0, -.04, 4.6, {cast: false}); K.bx(1.0, .04, 1.3, '#c9bda8', .35, .032, -.02, {cast: false});
  luz(M, o.hora ?? 'manana', {radio: 10, brillo: noche ? 1.5 : .9});
  const casas = [bungalow(M, K, -5.0, {pared: '#d9a066', techo: '#6b4a5a', puerta: '#4f6db8', num: '1412', luzes: noche}), bungalow(M, K, 0, {num: '1414', luzes: noche}), bungalow(M, K, 5.0, {pared: '#8f9f8a', techo: '#4a4f63', puerta: '#b0443c', num: '1416', luzes: noche})];
  for (const x of [-7.6, -2.5, 2.5, 7.6]) arbusto(K, x, -.3, .32); for (const x of [-1.6, 1.75]) arbusto(K, x, -.02, .2);
  await Promise.all([M.put('tree_oak', {x: -7.9, z: -3.6, h: 4.2}), M.put('tree_fat', {x: 7.9, z: -3.8, h: 3.8}), M.put('tree_oak', {x: 2.6, z: -5.6, h: 4.6, ry: 1})]);
  let limonada = null; if (o.limonada) { const t = K.grupo(-.95, .28, -.55); PR.mesaRedonda(K, {parent: t, r: .28, h: .48}); K.cy(.07, .2, K.mat('#ffe66b', {op: .85, r: .1}), 0, .61, 0, {parent: t}); for (const s of [-1, 1]) K.cy(.04, .1, K.mat('#ffe66b', {op: .85}), s * .16, .56, .06, {parent: t}); limonada = t }
  let auto = null; if (o.auto) auto = o.auto === 'tasha' ? autito(K, {x: o.autoX ?? 2.9, y: -.01, z: 2.35}) : tuAuto(K, {x: o.autoX ?? 2.9, y: -.01, z: 2.35, iman: o.iman, capo: o.capo, carga: o.carga, faros: noche});
  if (noche) { relleno(M, 0, 2.1, -.45, 3.5); relleno(M, 1.5, 2.4, 3.6, 10, '#ffe2bd', 10); relleno(M, -4, 2.5, 2.5, 6, '#c9d4ff', 10); relleno(M, (o.autoX ?? 2.9) - .3, 1.6, 5.4, 6, '#ffe2bd', 7); contraluz(M, 8, 10, -6, {color: '#8fa6ff', int: .6}) }
  return {marcas: {puerta: {x: .35, y: .28, z: -1.05, ry: 0}, frentePuerta: {x: .35, y: .28, z: -.55, ry: PI}, lois: {x: .35, y: .28, z: -1.05, ry: 0}, porcheTu: {x: -.25, y: .28, z: -.5, ry: -.5}, porcheLois: {x: -1.55, y: .28, z: -.6, ry: .55}, vereda: {x: -.6, y: .03, z: .75, ry: 0}, junto_auto: {x: 1.0, y: .0, z: 2.8, ry: 1.0}, imanIzq: {x: (o.autoX ?? 2.9) - 1.35, y: 0, z: 3.4, ry: .95}, imanDer: {x: (o.autoX ?? 2.9) + 1.35, y: 0, z: 3.4, ry: -.95}, ventana: casas[1].ventana}, piezas: {casas, auto, limonada}} }

// ---------- 4 · el sofá de Tasha ----------
// o: {hora ('interior' | 'interiorNoche'), manta: true}
export async function setSofa(M, o = {}) { const K = kit(M); await cargarFuentes(); const noche = o.hora === 'interiorNoche';
  sala(K, {w: 8, d: 5.4, h: 3.3, pisoColor: '#a9775a', pared: '#c9b3e0', zocalo: '#f3eaf7', zocaloH: .6, rodapie: '#5a3f63', ventanas: [{lado: 'fondo', x: -2.2, y: 1.2, w: 1.2, h: 1.2, cortina: '#ff9fc0'}]});
  luz(M, o.hora ?? 'interior', {radio: 6, brillo: noche ? 1.25 : .9});
  // sofá corto (asiento a .46)
  const c = '#e8766a', z = -.9; K.rb(1.7, .34, .85, c, 0, .25, z, {rad: .1}); for (const s of [-1, 1]) { K.rb(.76, .12, .74, '#f08a7d', s * .39, .46, z + .04, {rad: .055}); K.rb(.24, .62, .9, c, s * .96, .39, z, {rad: .11}); K.cy(.035, .09, P.maderaOsc, s * .8, .045, z + .3) } K.rb(1.75, .68, .24, c, 0, .72, z - .36, {rad: .11});
  K.rb(.34, .34, .13, LIMPIO.oro, -.62, .66, z - .17, {rad: .06, rz: .18}); const almohadon = K.grupo(.55, .66, z - .17); K.rb(.36, .34, .13, LIMPIO.turquesa, 0, 0, 0, {parent: almohadon, rad: .06, rz: -.15});
  PR.alfombra(K, {x: 0, z: .1, w: 3.0, d: 1.8, color: '#ffd9a0', borde: '#8b6fd6'});
  PR.cuadro(K, {x: .2, y: 1.9, z: -2.68, w: .9, h: .6, tex: texCartel(K, [{t: 'NAILS', col: '#ffffff'}, {t: 'ARE ART', col: '#ffffff'}], {w: 600, h: 400, fondo: '#d94f8a'})});
  PR.planta(K, {x: 2.6, z: -1.8, tipo: 'alta', h: 1.3, maceta: '#c9744f'});
  const esm = K.grupo(1.65, 0, .1); PR.mesaRedonda(K, {parent: esm, r: .28, h: .46}); ['#d8343f', '#8b6fd6', '#2fc0b0', '#ff6fa8'].forEach((cc, i) => { K.cy(.03, .07, cc, -.1 + i * .065, .51, (i % 2) * .08 - .04, {parent: esm, r: .2}); K.cy(.014, .06, P.tinta, -.1 + i * .065, .575, (i % 2) * .08 - .04, {parent: esm}) });
  // manta que tapa a la que duerme: manta.tapar(f) la sube desde los pies
  const manta = K.grupo(1.0, .56, z + .14); K.rb(.42, .24, .7, '#7fc4e8', -.21, .08, 0, {parent: manta, rad: .095}); for (const x of [-.1, -.23, -.35]) K.rb(.07, .246, .706, '#ffffff', x, .08, 0, {parent: manta, rad: .02}); manta.tapar = f => { manta.scale.x = Math.max(.02, f); manta.visible = f > .02 }; manta.tapar(o.manta === false ? 0 : 1);
  if (noche) { relleno(M, .4, 2.0, 1.4, 5, '#ffdcae'); relleno(M, -2.6, 2.0, -.6, 3, '#9fb0ff') }
  return {marcas: {sentadaTu: {x: -.35, y: ySentado(.5), z: z + .08, ry: 0}, sentadaTasha: {x: .4, y: ySentado(.5), z: z + .08, ry: -.25}, dormida: {x: 1.26, y: .76, z: z + .08, rz: PI / 2}, tasha: {x: -1.55, y: 0, z: -.2, ry: .7}, parada: {x: 1.5, y: 0, z: -.3, ry: -.6}}, piezas: {manta, almohadon}} }

// ---------- 5 · la oficinita de Priya ----------
export async function setPriya(M, o = {}) { const K = kit(M); await cargarFuentes();
  sala(K, {w: 8, d: 5.4, h: 3.3, pisoColor: '#9a8b7a', pared: '#e6d9b8', zocalo: '#8fb3a8', zocaloH: .85, rodapie: '#4d6b62', ventanas: [{lado: 'fondo', x: -2.3, y: 1.2, w: 1.3, h: 1.15}]});
  luz(M, o.hora ?? 'interior', {radio: 6, brillo: .9});
  placa(K, ['PRIYA', 'TAX PREP'], 1.25, .55, {x: 0, y: 2.45, z: -2.62, fondo: '#2f6b62', col: '#ffffff'});
  placa(K, '← VAPE', .7, .24, {x: -2.3, y: 2.6, z: -2.6, fondo: '#5b3f8f', col: '#ffffff'}); placa(K, 'NAILS →', .7, .24, {x: 2.35, y: 2.6, z: -2.6, fondo: '#d94f8a', col: '#ffffff'});
  // escritorio ancho (tapa a .75)
  K.rb(2.3, .06, .95, '#c98d5a', 0, .72, 0, {rad: .02}); K.rb(2.2, .55, .05, '#a9744a', 0, .4, .4, {rad: .015}); for (const s of [-1, 1]) K.rb(.07, .69, .85, '#a9744a', s * 1.08, .345, 0, {rad: .015});
  PR.silla(K, {x: 0, z: -.75, color: '#2f6b62'}); K.rb(.4, .13, .38, '#2f6b62', 0, .55, -.75, {rad: .05});
  const bol = bolPretzels(K, {x: -.72, y: .75, z: .1}), caja = cajaZapatos(K, {x: .7, y: .75, z: .08, ry: -.3}); PR.lampEscritorio(K, {x: 1.0, y: .75, z: -.3, luz: .5}); PR.calculadora(K, {x: .25, y: .752, z: .25, ry: -.2, cifra: '12,000'});
  PR.repisa(K, {x: 2.3, y: 1.45, z: -2.55, w: 1.1, seed: 3}); K.rb(.8, .05, .3, P.madera, 1.9, 1.02, -2.5, {rad: .015}); const reg = cajaJuguete(K, {x: 1.9, y: 1.045, z: -2.48});
  for (let i = 0; i < 3; i++) K.rb(.55, .32, .45, '#d6a463', -2.9 + (i % 2) * .06, .17 + i * .33, -1.9, {rad: .02, ry: (i - 1) * .12});
  PR.planta(K, {x: 3.0, z: -1.2, tipo: 'maceta', h: 1});
  return {marcas: {priya: {x: 0, y: ySentado(.62), z: -.75, ry: 0}, tu: {x: -1.75, y: 0, z: .35, ry: 1.0}, tuSilla: {x: 1.45, y: ySentado(.48), z: .2, ry: -1.4}, registradora: [1.9, 1.15, -2.48]}, piezas: {bol, caja, registradora: reg, tapa: .75}} }

// ---------- 6 · el mapa de Louisville en miniatura (tablero sobre y=.1) ----------
// o: {pines: n visibles de entrada, hora}. piezas.pines[i] (orden: desde la casa de Lois hacia afuera), piezas.casas[i] (.apagar(true)), piezas.lois
export async function setMapa(M, o = {}) { const K = kit(M); await cargarFuentes(); luz(M, o.hora ?? 'mediodia', {radio: 8, brillo: .52});
  K.bx(40, .1, 30, '#8a6a52', 0, -.2, 0, {cast: false}); K.rb(9.4, .2, 6.4, '#cfe3b0', 0, 0, 0, {rad: .06});
  // río Ohio al norte
  for (let i = 0; i < 24; i++) { const x = -4.4 + i * .383; K.rb(.45, .03, .9, '#6fb8e8', x, .11 + (i % 2) * .002, -2.45 + Math.sin(i * .38) * .22, {rad: .012, cast: false}) }
  placa(K, 'OHIO RIVER', 1.5, .26, {x: -2.2, y: .3, z: -2.3, rx: -.6, fondo: '#2f6f9f', col: '#ffffff'}); placa(K, 'LOUISVILLE', 2.6, .5, {x: 1.9, y: .55, z: -2.85, fondo: '#2d4f8a', col: '#fff6ef'});
  for (const z of [-1.25, -.15, .95, 2.05]) K.bx(8.8, .012, .16, '#8b8f9c', 0, .108, z, {cast: false}); for (let x = -3.75; x <= 3.8; x += 1.5) K.bx(.16, .014, 4.4, '#8b8f9c', x, .109, .65, {cast: false});
  const r = rnd(23), casas = [], cols = ['#e8766a', '#f5b83d', '#7aa7e0', '#d9a066', '#c7a4e8', '#f4a7b9'];
  for (const z of [-.7, .4, 1.5, 2.55]) for (let x = -4.15; x <= 4.2; x += .5) { if (Math.abs(((x + 3.75) % 1.5 + 1.5) % 1.5) < .22 || Math.abs(((x + 3.75) % 1.5 + 1.5) % 1.5 - 1.5) < .22) continue; const h = .17 + r() * .12, c = cols[(r() * 6) | 0], g = K.grupo(x, .1, z); const cuerpo = K.rb(.26, h, .26, c, 0, h / 2, 0, {parent: g, rad: .02}), t = K.co(.22, .14, '#6b4a5a', 0, h + .07, 0, {parent: g, seg: 4, ry: PI / 4});
    const m0 = [cuerpo.material, t.material], gr = K.mat('#8d909a'); casas.push({g, x, z, apagar: v => { cuerpo.material = v ? gr : m0[0]; t.material = v ? gr : m0[1]; g.scale.y = v ? .7 : 1 }}) }
  const lx = -.75, lz = .4; for (const c of casas) if (Math.hypot(c.x - lx, c.z - lz) < .5) c.g.visible = false; const vivas = casas.filter(c => c.g.visible).sort((a, b) => Math.hypot(a.x - lx, a.z - lz) - Math.hypot(b.x - lx, b.z - lz));
  const lois = K.grupo(lx, .1, lz); K.rb(.5, .34, .42, LIMPIO.ladrillo, 0, .17, 0, {parent: lois, rad: .03}); K.co(.42, .24, '#54606f', 0, .46, 0, {parent: lois, seg: 4, ry: PI / 4}); placa(K, 'LOIS', .46, .18, {parent: lois, y: .8, fondo: '#ffffff'});
  const pines = vivas.slice(0, 40).map(c => { const g = K.grupo(c.x, .55, c.z); K.co(.075, .2, LIMPIO.turquesa, 0, 0, 0, {parent: g, rx: PI}); K.sp(.105, LIMPIO.turquesa, 0, .14, 0, {parent: g}); K.sp(.04, '#ffffff', 0, .15, .09, {parent: g}); g.visible = false; return g });
  pines.slice(0, o.pines ?? 0).forEach(q => { q.visible = true });
  return {marcas: {lois: [lx, .1, lz]}, piezas: {pines, casas: vivas, lois}} }

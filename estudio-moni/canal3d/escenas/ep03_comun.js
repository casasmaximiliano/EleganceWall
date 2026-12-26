// EP03 (laundromat) · lo que comparten ep03_n1, n2 y n3: elenco, caras y cámara. Lo mantiene la sesión principal.
import {kit, P, rnd} from '../lib/kit.js';
import {tu, extra as extraBase, vestir, ELENCO, ySentado} from '../lib/tu.js';
import {caraDibujada, enMano} from './mini_comun.js';
import {ease, lerp} from '../motor.js';
export {kit, P, rnd, tu, vestir, ELENCO, ySentado, caraDibujada, enMano, ease, lerp};
export const u01 = (t, a, b) => Math.min(1, Math.max(0, (t - a) / (b - a)));
export const D = p => Math.max(.5, p?.dur ?? 5);
// cámara de a → b mirando de ma → mb, con u de 0 a 1 (suavizado)
export const cam = (M, u, a, b, ma, mb = ma) => { const e = ease(u); M.cam.position.set(lerp(a[0], b[0], e), lerp(a[1], b[1], e), lerp(a[2], b[2], e)); M.cam.lookAt(lerp(ma[0], mb[0], e), lerp(ma[1], mb[1], e), lerp(ma[2], mb[2], e)) };

// ---------- elenco del EP03: siempre con estas funciones, para que cada personaje se vea igual en todo el video
const torso = o => o.getObjectByName('torso');
// CLIENTA (mini_female_f): en el EP03 lleva pelo castaño oscuro (no se confunde con TÚ) y siempre la cara dibujada (la del kit trae sombra de ojos violeta)
function clienta(M, o) { const m = o.getObjectByName('head-mesh'), img = m.material.map.image, cv = document.createElement('canvas'); cv.width = img.width; cv.height = img.height; const c = cv.getContext('2d'); c.drawImage(img, 0, 0);
  const u = cv.width / 16; for (const col of [11, 13]) { const d = c.getImageData(col * u, cv.height * .75, u, cv.height / 4), a = d.data; for (let i = 0; i < a.length; i += 4) { a[i] *= .42; a[i + 1] *= .42; a[i + 2] *= .5 } c.putImageData(d, col * u, cv.height * .75) }
  const t = m.material.map.clone(); t.image = cv; t.source = new M.THREE.Source(cv); t.needsUpdate = true; m.material = m.material.clone(); m.material.map = t; cara(M, o, 'feliz'); return o }
export const extra = async (M, modelo, o = {}) => { const p = await extraBase(M, modelo, o); return modelo === 'mini_female_f' ? clienta(M, p) : p };
// overol: pechera y tiradores sobre el torso
function overol(M, o, c) { const K = kit(M), t = {parent: torso(o)}; if (!t.parent) return o;
  K.rb(.17, .13, .014, c, 0, .055, .106, {...t, rad: .01}); for (const s of [-1, 1]) { K.bx(.026, .1, .012, c, s * .06, .15, .104, t); K.sp(.009, P.manteca, s * .06, .112, .116, t) } K.rb(.07, .045, .006, '#ffffff', 0, .06, .117, {...t, rad: .006}); return o }
function corbata(M, o, c) { const K = kit(M), t = {parent: torso(o)}; if (!t.parent) return o; K.rb(.09, .17, .008, '#ffffff', 0, .09, .108, {...t, rad: .004}); K.bx(.026, .13, .006, c, 0, .085, .115, t); return o }
// TÚ con la ropa del local
export const TU = (M, o = {}) => tu(M, {look: 'laundromat', ...o});
// FRANK: el dueño anterior, 60 y pico, overol azul y gorra gris
export const FRANK = async (M, o = {}) => overol(M, await extra(M, 'mini_male_e', {h: 1.55, look: {gorro: 'gorra', gorroColor: '#8a92a3'}, ...o}), '#3f5f8f');
// DENISE: la encargada, delantal azul del local, pelo negro recogido
export const DENISE = (M, o = {}) => extra(M, 'mini_female_e', {look: {delantal: '#2f6fd0'}, ...o});
// OFICIAL DEL BANCO: saco gris oscuro
export const OFICIAL = (M, o = {}) => extra(M, 'mini_female_d', {look: {saco: '#4a4f63'}, ...o});
// MARCUS: el hombre de la oferta, saco bordó y corbata dorada
export const MARCUS = async (M, o = {}) => corbata(M, await extra(M, 'mini_male_d', {h: 1.6, look: {saco: '#7a2f45'}, ...o}), P.dorado);
// TÉCNICO: overol rojo y gorra roja
export const TECNICO = async (M, o = {}) => overol(M, await extra(M, 'mini_male_a', {look: {gorro: 'gorra', gorroColor: '#c8402f'}, ...o}), '#c8402f');
// POLICÍA (la noche del robo): el modelo ya trae uniforme
export const POLICIA = (M, o = {}) => extra(M, 'mini_male_c', o);
export const CLIENTES = ['mini_female_c', 'mini_female_f', 'mini_male_b', 'mini_male_f'];

// caras dibujadas para primeros planos: las de mini_comun + 'preocupada', 'cansada' y 'dormida'
export function cara(M, o, expr) {
  if (!['preocupada', 'cansada', 'dormida'].includes(expr)) return caraDibujada(M, o, expr, {lagrimas3d: false});
  const r = caraDibujada(M, o, 'feliz'); if (!r) return; const cv = r.rasgos.material.map.image, c = cv.getContext('2d');
  const FX0 = -.15, FY1 = .215, PX = 2000, X = x => (x - FX0) * PX, Y = y => (FY1 - y) * PX, R = v => v * PX, TINTA = '#2a2230';
  c.clearRect(0, 0, cv.width, cv.height); c.lineCap = 'round'; c.lineJoin = 'round';
  const ceja = (x, y, ang, w = .055) => { c.save(); c.translate(X(x), Y(y)); c.rotate(-ang); c.fillStyle = '#7a3b22'; c.beginPath(); c.roundRect(R(-w / 2), R(-.007), R(w), R(.014), R(.007)); c.fill(); c.restore() };
  if (expr === 'preocupada') {
    for (const s of [-1, 1]) { c.fillStyle = TINTA; c.beginPath(); c.ellipse(X(s * .072), Y(.138), R(.027), R(.034), 0, 0, 7); c.fill();
      c.fillStyle = '#fff'; c.beginPath(); c.arc(X(s * .072 + .008), Y(.148), R(.01), 0, 7); c.fill(); ceja(s * .07, .19, s * -.38) }
    c.strokeStyle = TINTA; c.lineWidth = R(.01); c.beginPath(); c.moveTo(X(-.04), Y(.058)); c.quadraticCurveTo(X(-.02), Y(.072), X(0), Y(.058)); c.quadraticCurveTo(X(.02), Y(.044), X(.04), Y(.058)); c.stroke();
  } else if (expr === 'dormida') {
    for (const s of [-1, 1]) { c.strokeStyle = TINTA; c.lineWidth = R(.011); c.beginPath(); c.moveTo(X(s * .072 - .034), Y(.142)); c.quadraticCurveTo(X(s * .072), Y(.108), X(s * .072 + .034), Y(.142)); c.stroke(); ceja(s * .072, .188, s * -.12);
      c.fillStyle = 'rgba(255,110,130,.55)'; c.beginPath(); c.ellipse(X(s * .112), Y(.083), R(.026), R(.014), 0, 0, 7); c.fill() }
    c.fillStyle = '#7a1f2e'; c.beginPath(); c.ellipse(X(0), Y(.058), R(.014), R(.016), 0, 0, 7); c.fill();
  } else {
    for (const s of [-1, 1]) { c.fillStyle = TINTA; c.beginPath(); c.ellipse(X(s * .072), Y(.132), R(.03), R(.018), 0, 0, Math.PI); c.fill();
      c.strokeStyle = TINTA; c.lineWidth = R(.009); c.beginPath(); c.moveTo(X(s * .072 - .036), Y(.134)); c.lineTo(X(s * .072 + .036), Y(.134)); c.stroke();
      c.strokeStyle = 'rgba(120,90,140,.45)'; c.lineWidth = R(.007); c.beginPath(); c.arc(X(s * .072), Y(.128), R(.03), .3, Math.PI - .3); c.stroke(); ceja(s * .072, .18, s * -.08) }
    c.strokeStyle = TINTA; c.lineWidth = R(.01); c.beginPath(); c.moveTo(X(-.032), Y(.055)); c.lineTo(X(.032), Y(.058)); c.stroke();
  }
  r.rasgos.material.map.needsUpdate = true; return r }
// cartel con texto (precio, SOLD, OUT OF ORDER…)
export function cartelTexto(M, txt, {w = 1.6, h = .8, x = 0, y = 0, z = 0, ry = 0, col = '#e4513f', fondo = '#fff8ec', parent = M.S, brillo = .25} = {}) {
  const c = document.createElement('canvas'); c.width = 512; c.height = Math.round(512 * h / w); const g = c.getContext('2d');
  g.fillStyle = fondo; g.fillRect(0, 0, c.width, c.height); g.strokeStyle = col; g.lineWidth = 18; g.strokeRect(9, 9, c.width - 18, c.height - 18);
  g.fillStyle = col; let fs = 130; g.font = `900 ${fs}px Arial`; while (g.measureText(txt).width > c.width - 60) { fs -= 4; g.font = `900 ${fs}px Arial` }
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, c.width / 2, c.height / 2 + 4);
  const tx = new M.THREE.CanvasTexture(c); tx.colorSpace = M.THREE.SRGBColorSpace;
  const m = new M.THREE.Mesh(new M.THREE.PlaneGeometry(w, h), new M.THREE.MeshStandardMaterial({map: tx, emissive: '#ffffff', emissiveMap: tx, emissiveIntensity: brillo, side: M.THREE.DoubleSide}));
  m.position.set(x, y, z); m.rotation.y = ry; m.castShadow = true; parent.add(m); return m }

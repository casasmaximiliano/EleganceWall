// Miniaturas EP02 (food truck en Austin). Tomas por URL:
//   ?toma=A  "$75,000": el camión de EP02 (camionEP2) en 3/4 a mediodía sobre asfalto caliente, el aire del techo largando humo;
//            TÚ adelante con cara de shock y las manos en la cabeza (pose a mano sobre la animación). Cielo blanco-amarillo quemado.
//   ?toma=B  "THE CHEAP PART?": el camión chico a la izquierda sobre su etiqueta $45,000 y a la derecha una pila altísima de
//            facturas y fajos que lo empequeñece; TÚ arriba de la pila mirando para abajo.
// Ajustes finos por URL: x,z,ry (TÚ) · cx,cy,cz (cámara) · mx,my,mz (mira) · fov · ap (apertura) · emo · cara · manos=0 (sin pose)
import {camionEP2, TURQUESA} from './ep02_n1.js';
import {luz, contraluz} from '../lib/luces.js';
import {kit, P, rnd} from '../lib/kit.js';
import {tu} from '../lib/tu.js';
import * as PR from '../lib/props.js';
import {T} from '../lib/iconos.js';
import {Q, qn, camaraMini, caraDibujada} from './mini_comun.js';
export {opciones} from './mini_comun.js';

// humo que sube (bocanadas que crecen y se desvanecen), igual que el de ep02_n2 pero quieto en el cuadro elegido
function humo(K, {x = 0, y = 0, z = 0, n = 18, alto = 2.4, color = '#5b606c', tam = .16, ritmo = .55, deriva = [.3, 0, .2], op = .6} = {}) {
  const g = K.grupo(x, y, z), ps = [];
  for (let i = 0; i < n; i++) { const mt = new K.THREE.MeshStandardMaterial({color, transparent: true, opacity: 0, depthWrite: false, roughness: 1}); const b = new K.THREE.Mesh(new K.THREE.SphereGeometry(1, 14, 10), mt); b.castShadow = false; g.add(b); ps.push([b, i / n]) }
  K.tick(t => ps.forEach(([b, f], i) => { const age = t + 4 - f / ritmo; if (age < 0) { b.visible = false; return } b.visible = true; const u = (age * ritmo) % 1;
    b.position.set(Math.sin(i * 2.1 + u * 4) * .12 + deriva[0] * u, u * alto, Math.cos(i * 1.7 + u * 3) * .1 + deriva[2] * u); b.scale.setScalar(tam * (.6 + u * 3.2));
    b.material.opacity = op * Math.sin(Math.PI * Math.min(1, u * 1.15)) })); return g }
// aire que tiembla sobre el asfalto
function calima(K, {x = 0, z = 3, w = 26, n = 4, alto = 1.4, dz = 2.6, op = .12} = {}) {
  const base = K.tex(256, 256, (c, w, h) => { c.clearRect(0, 0, w, h); for (let i = 0; i < 9; i++) { const yy = (i + .5) * h / 9; c.strokeStyle = 'rgba(255,255,255,.6)'; c.lineWidth = 4; c.beginPath();
    for (let xx = 0; xx <= w; xx += 8) c.lineTo(xx, yy + Math.sin(xx / w * Math.PI * 4 + i * 1.7) * 7); c.stroke() } }, 'calimaMini');
  for (let i = 0; i < n; i++) { const tx = base.clone(); tx.needsUpdate = true; tx.wrapS = tx.wrapT = K.THREE.RepeatWrapping; tx.repeat.set(4, 1.2); tx.offset.y = i * .17;
    const m = new K.THREE.Mesh(new K.THREE.PlaneGeometry(w, alto), new K.THREE.MeshBasicMaterial({map: tx, transparent: true, opacity: op, depthWrite: false, color: '#fff4dc', fog: false}));
    m.position.set(x, alto / 2, z + i * dz); K.S.add(m) } }
// AC del techo de EP02 (mismo que aireTecho de ep02_n2)
function aireTecho(K, {parent, x = 1.05, z = -.25} = {}) { const g = K.grupo(x, 3.25, z, {parent}), p = {parent: g};
  K.rb(1.3, .5, 1.0, '#e4e8ee', 0, .25, 0, {...p, m: .3, r: .45}); K.rb(1.34, .06, 1.04, '#c3cad4', 0, .5, 0, {...p, m: .5, r: .4});
  for (let i = 0; i < 5; i++) K.bx(1.0, .025, .02, P.grisOsc, 0, .1 + i * .07, .505, p);
  const fan = K.grupo(0, .54, 0, {parent: g}); K.cy(.34, .03, P.grisOsc, 0, 0, 0, {parent: fan}); for (let i = 0; i < 3; i++) K.rb(.3, .02, .11, P.tinta, .14 * Math.cos(i * 2.094), .03, .14 * Math.sin(i * 2.094), {parent: fan, ry: -i * 2.094});
  return g }
// manos en la cabeza: pisa la rotación de los brazos después de la animación (upd corre después del mixer)
function manosCabeza(M, o, {z = 1.2, x = .4, y = 0} = {}) {
  const e = o.userData.ent, aL = o.getObjectByName('arm-left'), aR = o.getObjectByName('arm-right'); if (!e || !aL || !aR) return;
  const prev = e.upd; e.upd = (t, ob) => { prev?.(t, ob); aR.rotation.set(x, y, -z); aL.rotation.set(x, -y, z) } }

export default async function (M) {
  const K = kit(M); const B = (Q.get('toma') || 'A') === 'B';
  return B ? tomaB(M, K) : tomaA(M, K) }

// ======================================================= A · $75,000 al sol
async function tomaA(M, K) {
  luz(M, 'mediodia', {centro: [0, 0, 1], radio: 12});
  // mediodía de Austin: cielo blanco-amarillo quemado
  M.skyU.a.value.set(Q.get('cieloA') || '#ffb547'); M.skyU.b.value.set(Q.get('cieloB') || '#fff1b8'); M.S.fog.color.set('#ffe4a0'); M.S.fog.near = 30; M.S.fog.far = 120;
  M.R.toneMappingExposure = 1.05; M.sol.color.set('#fff2d0'); M.hemi.color.set('#fff0cc');
  // asfalto caliente, línea amarilla, cordón y vereda
  K.bx(120, .2, 80, '#2a2c33', 0, -.1, 0, {cast: false});
  for (let i = -30; i < 30; i += 3) K.bx(1.6, .012, .16, '#f2c94c', i, .006, 6.6, {cast: false});
  K.bx(120, .18, .3, '#d9d2c4', 0, .09, -3.2, {cast: false}); K.bx(120, .12, 8, '#e8dccb', 0, .06, -7.3, {cast: false});
  const r = rnd(5); for (let i = 0; i < 26; i++) K.bx(.6 + r() * 1.6, .008, .05 + r() * .06, '#2f3137', -12 + r() * 24, .004, -2 + r() * 10, {ry: r() * 3, cast: false});   // grietas
  // el camión
  const RY = qn('fry', -.9);
  const ft = camionEP2(K, {x: qn('fx', 1.8), z: qn('fz', -.6), ry: RY, abierta: true, vapor: false});
  ft.ac.visible = false; const ac = aireTecho(K, {parent: ft.g});
  const acW = new M.THREE.Vector3(); ac.updateWorldMatrix(true, false); ac.getWorldPosition(acW);
  humo(K, {x: acW.x, y: acW.y + .5, z: acW.z, n: 26, alto: 4.6, tam: .28, color: '#3e424c', deriva: [.9, 0, -.6], op: .72});
  humo(K, {x: acW.x + .2, y: acW.y + .45, z: acW.z + .2, n: 12, alto: 3.2, tam: .18, color: '#6b6f7a', deriva: [1.2, 0, -.4], op: .5, ritmo: .7});
  calima(K, {z: 1.2, op: .1});
  // fondo: edificios bajos de Austin y árboles (bandas de color, sin detalle)
  await Promise.all([M.put('tree_fat', {x: 9.5, z: -8, h: 4.0}), M.put('tree_oak', {x: 13, z: -10, h: 4.6})]);
  // TÚ
  const X = qn('x', -.9), Z = qn('z', 5.4);
  const yo = await tu(M, {x: X, y: 0, z: Z, h: 1.55, ry: qn('ry', .22), look: 'foodtruck', tramos: [[0, Q.get('emo') || 'idle']]});
  caraDibujada(M, yo, Q.get('cara') || 'shock', {lagrimas3d: false});
  if (Q.get('manos') !== '0') manosCabeza(M, yo, {z: qn('az', 1.2), x: qn('ax', .4), y: qn('ay', 0)});
  // gotas de sudor
  const head = yo.getObjectByName('head'); if (head) { const m = K.mat('#bfe6ff', {r: .1, e: '#9fd6ff', ei: .3});
    for (const [x, y] of [[-.17, .2], [.18, .16]]) K.sp(.024, m, x, y, .1, {parent: head, cast: false, s: [1, 1.5, 1]}) }
  contraluz(M, 6, 8, -10, {color: '#fff0c0', int: 2.4});
  const cam = camaraMini(M, {pos: [qn('cx', -.2), qn('cy', 1.5), qn('cz', 8.6)], mira: [qn('mx', 1.0), qn('my', 1.9), qn('mz', 0)], foco: [X, 1.2, Z], fov: qn('fov', 46), apertura: qn('ap', .0012), maxblur: .008});
  return {dur: 4, camara: cam} }

// ======================================================= B · la pila de facturas
async function tomaB(M, K) {
  luz(M, 'manana', {centro: [1, 3, 0], radio: 11});
  const FONDO = Q.get('fondo') || '#8fcdfb';
  M.skyU.a.value.set('#1f86e0'); M.skyU.b.value.set(FONDO); M.S.fog.color.set(FONDO); M.S.fog.near = 40; M.S.fog.far = 120; M.R.toneMappingExposure = qn('exp', .92);
  // pedestal de diorama sobre pasto
  M.box(200, .2, 200, '#6fbf5e', 0, -.1, 0, {cast: false});
  K.cy(5.6, .3, '#fff6ef', 1, .15, 0, {seg: 64}); K.cy(5.66, .06, P.dorado, 1, .3, 0, {seg: 64, m: .4, r: .3});
  const Y0 = .3;
  // el camión chico a la izquierda, con su etiqueta $45,000
  const CX = qn('fx', -1.1), CS = qn('fs', .55);
  const gc = K.grupo(CX, Y0, .8, {s: CS, ry: qn('fry', .45)}); const ft = camionEP2(K, {parent: gc, x: 0, vapor: false}); ft.ac.visible = false; aireTecho(K, {parent: ft.g});
  const et = K.grupo(CX + .2, Y0, 2.5, {ry: .15}); K.cy(.035, .9, P.acero, 0, .45, 0, {parent: et, m: .7}); K.rb(1.85, .66, .06, P.tinta, 0, 1.15, 0, {parent: et, rad: .05});
  K.panel(1.75, .58, T.precio(K, '$45,000', {fondo: '#2fae74', col: '#ffffff', w: 512, h: 168}), 0, 1.15, .035, {parent: et, ei: .55});
  // la pila: capas alternadas de facturas (resmas con faja de color) y fajos verdes, cada una un poco corrida (torre que se tambalea)
  const PX = qn('px', 4.3), PZ = qn('pz', 0), ALTO = qn('alto', 6.4); const r = rnd(11); let y = Y0, k = 0; const capas = [];
  const pap = K.mat('#fffaf0', {r: .85}), verde = K.mat('#4fb873', {r: .7}), verdeO = K.mat('#2f8f55', {r: .7}); const FAJAS = [P.rojo, '#f5b83d', P.azul, P.rosaFuerte];
  const montos = ['$1,000', '$700', '$1,500', '$400', '$300', '$1,000', '$200', '$600', '$2,000', '$900'];
  while (y < Y0 + ALTO) { const ox = Math.sin(k * .9) * .2 + (r() - .5) * .12, oz = (r() - .5) * .14, ry = (r() - .5) * .3; const g = K.grupo(PX + ox, y, PZ + oz, {ry});
    if (k % 2 === 1) { const h = .32; // fajos de billetes
      for (let i = 0; i < 4; i++) for (let j = 0; j < 2; j++) { const bx = -.99 + i * .66, bz = -.3 + j * .6; K.rb(.62, h - .02, .56, verde, bx, h / 2, bz, {parent: g, rad: .02}); K.bx(.14, h, .58, '#f4d58d', bx, h / 2, bz, {parent: g}); K.bx(.6, .01, .54, verdeO, bx, h * .5, bz, {parent: g}) }
      y += h }
    else { const h = .4 + r() * .2, w = 2.6 + r() * .3; // resma de facturas
      K.rb(w, h - .01, 1.25, pap, 0, h / 2, 0, {parent: g, rad: .03}); for (let i = 1; i < 4; i++) K.bx(w + .01, .01, 1.26, '#c3c9d4', 0, h * i / 4, 0, {parent: g});
      K.bx(.26, h + .01, 1.27, FAJAS[(k / 2) % 4], (r() - .5) * w * .4, h / 2, 0, {parent: g}); capas.push([g, h, w]); y += h }
    k++ }
  const tope = y;
  // facturas grandes pegadas al frente de la pila (las que se leen a 168 px) y algunas volando
  capas.forEach(([g, h, w], i) => { const f = K.grupo((i % 2 ? .55 : -.6) + (r() - .5) * .3, h * .5, .67, {parent: g}); K.panel(.66, .88, T.factura(K, montos[i % montos.length]), 0, 0, 0, {parent: f, ei: .35, rz: (r() - .5) * .6}) });
  for (let i = 0; i < 8; i++) { const a = -.4 + r() * 3.9; K.panel(.6, .8, T.factura(K, montos[i % montos.length]), PX + Math.cos(a) * (2.0 + r() * .8), Y0 + 1.8 + r() * (ALTO - 1.5), PZ + .6 + Math.sin(a) * .8, {rx: (r() - .5) * 1, ry: (r() - .5) * 1.2, rz: (r() - .5) * 1.5, ei: .35}) }
  for (let i = 0; i < 12; i++) PR.papel(K, {x: PX - 1.8 + r() * 3.6, y: Y0 + .005 + i * .001, z: 1.1 + r() * 1.8, w: .4, h: .54, ry: (r() - .5) * 2, tex: T.factura(K, montos[i % montos.length])});
  // TÚ arriba de la pila, mirando para abajo al camión
  const X = qn('x', PX - .3), Z = qn('z', PZ + .25);
  const yo = await tu(M, {x: X, y: tope, z: Z, h: qn('h', 2.4), ry: qn('ry', -.25), look: 'foodtruck', tramos: [[0, Q.get('emo') || 'idle']]});
  caraDibujada(M, yo, Q.get('cara') || 'shock', {lagrimas3d: false});
  const head = yo.getObjectByName('head'); if (head) { const e = yo.userData.ent, prev = e.upd, cab = qn('cab', .22); e.upd = (t, o) => { prev?.(t, o); head.rotation.x += cab } }   // mira para abajo
  if (Q.get('manos') !== '0') manosCabeza(M, yo);
  await Promise.all([M.put('tree_fat', {x: 13, z: -9, h: 4.6}), M.put('tree_oak', {x: -11, z: -12, h: 4})]);
  contraluz(M, 6, 8, -10, {color: '#fff0d0', int: 2.2});
  const cam = camaraMini(M, {pos: [qn('cx', 1.0), qn('cy', 2.6), qn('cz', 12.5)], mira: [qn('mx', .8), qn('my', 4.3), qn('mz', 0)], foco: [1, 3, 0], fov: qn('fov', 46), apertura: qn('ap', .0008), maxblur: .006});
  return {dur: 4, camara: cam} }

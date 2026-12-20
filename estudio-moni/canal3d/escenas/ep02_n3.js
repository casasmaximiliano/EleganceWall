// EP02 (food truck, Austin) · secciones 7–10: HIDDEN COST #3 THE CUT, LEVEL 7 THE DECISION, YEAR ONE P&L, CLOSE. Tomas e2c_*.
// Cada toma: async (M, p) => ({camara(t)}); p.dur = duración en el video; p trae los parámetros del plan (guiones/ep02_plan_n3.json).
// p.ev = segundos (desde el inicio de la toma) en que pasa el evento físico sincronizado con la voz (lo calcula guiones/gen/ep02_plan_n3.py).
// Deterministas (rnd con semilla, sin Date). Oscilaciones suaves (< 3 rad/s). Base: parqueEP2 / camionEP2 / galponEP2 de escenas/ep02_n1.js (el mismo camión con wrap del episodio).
import {calle} from '../lib/calle.js';
import {local} from '../lib/locales.js';
import {foodTruck} from '../lib/sets_comida.js';
import {camionEP2, parqueEP2, galponEP2} from './ep02_n1.js';
import {manguera} from '../lib/sets_servicios.js';
import {tu, extra, vestir, ELENCO, ySentado} from '../lib/tu.js';
import {luz, encenderNoche} from '../lib/luces.js';
import {lluvia} from '../lib/particulas.js';
import {kit, P, rnd} from '../lib/kit.js';
import * as PR from '../lib/props.js';
import {caraDibujada, enMano} from './mini_comun.js';
import {ease, lerp} from '../motor.js';

const u01 = (t, a, b) => Math.min(1, Math.max(0, (t - a) / (b - a)));
const D = p => Math.max(.5, p?.dur ?? 5);
const cam = (M, u, a, b, ma, mb) => { const e = ease(u); M.cam.position.set(lerp(a[0], b[0], e), lerp(a[1], b[1], e), lerp(a[2], b[2], e)); M.cam.lookAt(lerp(ma[0], mb[0], e), lerp(ma[1], mb[1], e), lerp(ma[2], mb[2], e)) };
const CAMION = '#8fdcc0';   // color del camión (el de set_foodtruck.js)

// ---------- GRANT: organizador de eventos. Siempre igual: gorra naranja de festival, camisa celeste, credencial colgada del cuello.
export const LOOK_GRANT = {modelo: ELENCO.banquero, gorro: 'gorra', gorroColor: '#ff7a1a', camisa: '#7fb2e8', credencial: '#ff7a1a'};
export function vestirGrant(M, o) { const K = kit(M), L = LOOK_GRANT; vestir(M, o, {gorro: L.gorro, gorroColor: L.gorroColor});
  const torso = o.getObjectByName('torso'); if (!torso) return o; const t = {parent: torso};
  K.rb(.2, .22, .012, L.camisa, 0, .07, .104, {...t, rad: .004});                                  // frente de camisa
  for (const s of [-1, 1]) K.rb(.06, .035, .01, '#ffffff', s * .035, .175, .112, {...t, rz: s * .5, rad: .004});   // cuello
  for (let i = 0; i < 3; i++) K.sp(.006, '#ffffff', 0, .14 - i * .05, .112, t);                    // botones
  for (const s of [-1, 1]) K.bx(.008, .13, .006, L.credencial, s * .04, .135, .116, {...t, rz: s * .3}); // cinta
  K.rb(.07, .09, .008, '#ffffff', 0, .045, .12, {...t, rad: .006}); K.bx(.07, .022, .004, L.credencial, 0, .078, .125, t); K.bx(.04, .03, .004, P.grisClaro, 0, .035, .125, t);
  return o }
export const GRANT = (M, o) => extra(M, LOOK_GRANT.modelo, {h: 1.6, ...o}).then(p => vestirGrant(M, p));

// ---------- ROSA: la cocinera. El look oficial lo exporta escenas/ep02_n1.js (LOOK_ROSA); si todavía no está, se usa este provisorio.
const LOOK_ROSA_PROV = {modelo: 'mini_female_c', delantal: P.rojo, panuelo: P.manteca};   // PROVISORIO: delantal rojo, pañuelo amarillo
async function lookRosa() { const m = await import('./ep02_n1.js').catch(() => ({})); const L = m.LOOK_ROSA || LOOK_ROSA_PROV;
  return {modelo: m.MODELO_ROSA || L.modelo || LOOK_ROSA_PROV.modelo, look: L} }
export async function ROSA(M, o) { const {modelo, look} = await lookRosa(); const {modelo: _, ...l} = look; return extra(M, modelo, {look: l, ...o}) }
const AYUDANTE = (M, o) => extra(M, o.modelo || ELENCO.empleado, {look: {delantal: P.azul, gorro: 'gorra', gorroColor: P.azul}, ...o});

// ---------- caras: las de mini_comun + 'preocupada' y 'cansada' (mismo dibujo que ep01_n3)
function cara(M, o, expr) {
  if (!['preocupada', 'cansada'].includes(expr)) return caraDibujada(M, o, expr, {lagrimas3d: false});
  const r = caraDibujada(M, o, 'feliz'); if (!r) return; const cv = r.rasgos.material.map.image, c = cv.getContext('2d');
  const FX0 = -.15, FY1 = .215, PX = 2000, X = x => (x - FX0) * PX, Y = y => (FY1 - y) * PX, R = v => v * PX, TINTA = '#2a2230';
  c.clearRect(0, 0, cv.width, cv.height); c.lineCap = 'round'; c.lineJoin = 'round';
  const ceja = (x, y, ang, w = .055) => { c.save(); c.translate(X(x), Y(y)); c.rotate(-ang); c.fillStyle = '#7a3b22'; c.beginPath(); c.roundRect(R(-w / 2), R(-.007), R(w), R(.014), R(.007)); c.fill(); c.restore() };
  if (expr === 'preocupada') {
    for (const s of [-1, 1]) { c.fillStyle = TINTA; c.beginPath(); c.ellipse(X(s * .072), Y(.138), R(.027), R(.034), 0, 0, 7); c.fill();
      c.fillStyle = '#fff'; c.beginPath(); c.arc(X(s * .072 + .008), Y(.148), R(.01), 0, 7); c.fill(); ceja(s * .07, .19, s * -.38) }
    c.strokeStyle = TINTA; c.lineWidth = R(.01); c.beginPath(); c.moveTo(X(-.04), Y(.058)); c.quadraticCurveTo(X(-.02), Y(.072), X(0), Y(.058)); c.quadraticCurveTo(X(.02), Y(.044), X(.04), Y(.058)); c.stroke();
  } else {
    for (const s of [-1, 1]) { c.fillStyle = TINTA; c.beginPath(); c.ellipse(X(s * .072), Y(.132), R(.03), R(.018), 0, 0, Math.PI); c.fill();
      c.strokeStyle = TINTA; c.lineWidth = R(.009); c.beginPath(); c.moveTo(X(s * .072 - .036), Y(.134)); c.lineTo(X(s * .072 + .036), Y(.134)); c.stroke();
      c.strokeStyle = 'rgba(120,90,140,.45)'; c.lineWidth = R(.007); c.beginPath(); c.arc(X(s * .072), Y(.128), R(.03), .3, Math.PI - .3); c.stroke(); ceja(s * .072, .18, s * -.08) }
    c.strokeStyle = TINTA; c.lineWidth = R(.01); c.beginPath(); c.moveTo(X(-.032), Y(.055)); c.lineTo(X(.032), Y(.058)); c.stroke();
  }
  r.rasgos.material.map.needsUpdate = true; return r }

// ---------- utilería propia
// cartel con texto (precio, SOLD, RESERVED, 20%)
function cartelTexto(M, txt, {w = 1.6, h = .8, x = 0, y = 0, z = 0, ry = 0, col = '#e4513f', fondo = '#fff8ec', parent = M.S, brillo = .25} = {}) {
  const c = document.createElement('canvas'); c.width = 512; c.height = Math.round(512 * h / w); const g = c.getContext('2d');
  g.fillStyle = fondo; g.fillRect(0, 0, c.width, c.height); g.strokeStyle = col; g.lineWidth = 18; g.strokeRect(9, 9, c.width - 18, c.height - 18);
  g.fillStyle = col; let fs = 130; g.font = `900 ${fs}px Arial`; while (g.measureText(txt).width > c.width - 60) { fs -= 4; g.font = `900 ${fs}px Arial` }
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, c.width / 2, c.height / 2 + 4);
  const tx = new M.THREE.CanvasTexture(c); tx.colorSpace = M.THREE.SRGBColorSpace;
  const m = new M.THREE.Mesh(new M.THREE.PlaneGeometry(w, h), new M.THREE.MeshStandardMaterial({map: tx, emissive: '#ffffff', emissiveMap: tx, emissiveIntensity: brillo, side: M.THREE.DoubleSide}));
  m.position.set(x, y, z); m.rotation.y = ry; m.castShadow = true; parent.add(m); return m }
// pulsera de festival: cinta de tela (toro achatado) con chapita
function pulsera(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent, s: o.s}), p = {parent: g}; const c = o.color ?? '#ff7a1a';
  K.to(.09, .012, c, 0, .02, 0, {...p, rx: Math.PI / 2, s: [1, 1, 1.9]}); K.rb(.06, .012, .04, P.manteca, .09, .02, 0, {...p, rad: .004}); K.rb(.02, .014, .045, P.tinta, .125, .02, 0, {...p, rad: .004}); return g }
// tortilla / taco simple
function tortilla(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent}); K.cy(.11, .01, '#f1d39a', 0, .005, 0, {parent: g, seg: 24}); for (let i = 0; i < 4; i++) K.sp(.012, '#c99a5a', Math.sin(i * 2.1) * .06, .011, Math.cos(i * 2.1) * .06, {parent: g, s: [1, .3, 1]}); return g }
// monedas de $1 (doradas) y una fracción de moneda
function moneda(K, o = {}) { return K.cy(.06, .018, o.color ?? P.dorado, o.x ?? 0, o.y ?? .009, o.z ?? 0, {parent: o.parent, m: .75, r: .3, seg: 28}) }
function monedaParcial(M, frac, o = {}) { const {THREE} = M; const g = new THREE.CylinderGeometry(.06, .06, .018, 28, 1, false, 0, Math.PI * 2 * frac);
  const m = new THREE.Mesh(g, kit(M).mat(o.color ?? P.dorado, {m: .75, r: .3})); m.position.set(o.x ?? 0, o.y ?? .009, o.z ?? 0); m.castShadow = true; (o.parent || M.S).add(m); return m }
// humo: bolitas grises que suben y se agrandan (determinista)
function humo(K, {x, y, z, n = 10, alto = 1.6, color = '#8d8f96', parent} = {}) { const ps = [], r = rnd(7);
  for (let i = 0; i < n; i++) ps.push({m: K.sp(.12, K.mat(color, {op: .55}), x, y, z, {parent, cast: false}), f: i / n, dx: (r() - .5) * .5, dz: (r() - .5) * .3});
  return t => { for (const q of ps) { const u = ((t * .35 + q.f) % 1); q.m.position.set(x + q.dx * u, y + u * alto, z + q.dz * u); q.m.scale.setScalar(.5 + u * 2.2); q.m.material.opacity = .55 * (1 - u) } } }

// ---------- la plaza del food truck (set_foodtruck) con estación, gente y luz
// est: 'sep' | 'oct' | 'nov' | 'dic' | 'ene' | 'feb' | 'mar' | 'abr' | 'noche' ; fila: cuántos clientes ; sinCamion: oculta el camión (lugar vacío)
const LUZ_EST = {sep: 'atardecer', oct: 'atardecer', nov: 'manana', dic: 'lluvia', ene: 'invierno', feb: 'invierno', mar: 'manana', abr: 'manana', noche: 'noche', mediodia: 'mediodia'};
const MODS = ['mini_female_c', 'mini_male_b', 'mini_female_f', 'mini_male_f', 'mini_male_a', 'mini_female_e', 'mini_male_e'];
const posFila = i => ({x: -1.3 - i * .78 - Math.max(0, i - 3) * .12, z: 2.4 + i * .62 + (i % 2) * .12, ry: Math.PI * (1 - Math.min(.3, i * .05))});
async function plaza(M, {est = 'sep', fila = 0, sinCamion = false, tuAdentro = true, tuExpr = null, tuAnim = 'interact-right', rosa = false, radio = 16} = {}) {
  const {K, ft} = await parqueEP2(M, {clima: null}); const m = {adentro: ft.adentro};
  luz(M, LUZ_EST[est] || 'atardecer', {radio});
  if (sinCamion) ft.g.visible = false;
  if (est === 'nov') await Promise.all([M.put('tree_autumn', {x: -12, z: -1, h: 4.6}), M.put('tree_autumn', {x: 10, z: -2, h: 4.2})]);
  if (est === 'mar' || est === 'abr') for (let i = 0; i < 9; i++) await M.put('flower_red', {x: -8 + i * 1.9, z: 5.6 + (i % 2) * .5, h: .45});
  if (est === 'dic') { lluvia(K, {centro: [0, 4, 4], area: [26, 9, 16], n: 1200, vel: 11}); for (let i = 0; i < 14; i++) K.sp(.075, [P.rojo, P.verde, P.manteca][i % 3], -8.5 + i * 1.25, 3.95 - Math.sin(i / 13 * Math.PI) * .58, 2.62, {e: [P.rojo, P.verde, P.manteca][i % 3], ei: 1.4, cast: false}) }
  if (est === 'ene') { const tx = K.tex(512, 256, (c, w, h) => { c.clearRect(0, 0, w, h); const r = rnd(9); c.strokeStyle = 'rgba(255,255,255,.95)'; c.lineCap = 'round';
      for (let i = 0; i < 70; i++) { const x = r() * w, y = r() < .6 ? h - r() * h * .55 : r() * h, L = 10 + r() * 40; c.lineWidth = 2 + r() * 4; for (let k = 0; k < 3; k++) { const a = k * Math.PI / 3 + r(); c.beginPath(); c.moveTo(x - Math.cos(a) * L, y - Math.sin(a) * L); c.lineTo(x + Math.cos(a) * L, y + Math.sin(a) * L); c.stroke() } }
      const g = c.createLinearGradient(0, h, 0, 0); g.addColorStop(0, 'rgba(255,255,255,.75)'); g.addColorStop(1, 'rgba(255,255,255,.15)'); c.fillStyle = g; c.fillRect(0, 0, w, h) }, 'e2c_escarcha');
    const mt = new M.THREE.MeshBasicMaterial({map: tx, transparent: true, depthWrite: false}); const pb = new M.THREE.Mesh(new M.THREE.PlaneGeometry(1.75, .66), mt); pb.position.set(-.5 + 2.6 + .75 + .5, .55 + 1.85, 0); pb.rotation.y = Math.PI / 2; M.S.add(pb) }
  if (est === 'noche') encenderNoche(M);
  const ps = [];
  if (!sinCamion && tuAdentro) ps.push(tu(M, {...m.adentro, ry: 0, look: 'foodtruck', tramos: [[0, tuAnim]]}).then(o => { if (tuExpr) cara(M, o, tuExpr); return o }));
  if (!sinCamion && rosa) ps.push(ROSA(M, {...m.adentro, x: m.adentro.x - 1.0, ry: .15, tramos: [[0, 'interact-left']]}));
  for (let i = 0; i < fila; i++) { const f = posFila(i); ps.push(extra(M, MODS[i % MODS.length], {...f, h: 1.45 + (i % 3) * .05, tramos: [[0, i % 4 === 0 ? 'interact-left' : 'idle']]})) }
  await Promise.all(ps);
  return {ft, m, K} }

// ---------- festival: la plaza + escenario, más camiones, carpa del organizador, banderines y multitud
async function festival(M, {noche = false, fila = 10, extras = 10, desarme = false, flash = false} = {}) {
  const {K, ft} = await parqueEP2(M, {clima: null, otros: false}); const m = {adentro: ft.adentro};
  luz(M, noche ? 'noche' : (flash ? 'mediodia' : 'atardecer'), {radio: 20, brillo: flash ? 1.15 : 1});
  // escenario al fondo a la izquierda
  const es = K.grupo(-2.5, 0, -11.5, {ry: .1});
  K.rb(8, .9, 4, P.tinta, 0, .45, 0, {parent: es}); K.rb(8.2, .08, 4.2, '#3a3f52', 0, .92, 0, {parent: es});
  for (const s of [-1, 1]) { K.rb(.25, 6, .25, P.grisOsc, s * 4, 3, -1.8, {parent: es}); K.rb(.25, 6, .25, P.grisOsc, s * 4, 3, 1.8, {parent: es}) }
  K.rb(8.4, .35, .35, P.grisOsc, 0, 6, 1.8, {parent: es}); K.rb(8.4, .35, .35, P.grisOsc, 0, 6, -1.8, {parent: es});
  const pantalla = K.tex(512, 256, (c, w, h) => { const gr = c.createLinearGradient(0, 0, w, h); gr.addColorStop(0, '#ff7a1a'); gr.addColorStop(.5, '#ef6f8e'); gr.addColorStop(1, '#8b6fd6'); c.fillStyle = gr; c.fillRect(0, 0, w, h);
    c.fillStyle = '#fff6ef'; c.beginPath(); for (let i = 0; i < 5; i++) { const a = -Math.PI / 2 + i * 4 * Math.PI / 5; c.lineTo(w / 2 + Math.cos(a) * 90, h / 2 + Math.sin(a) * 90) } c.fill() }, 'e2c_pantalla');
  K.panel(6.4, 3.2, pantalla, 0, 3.6, -1.75, {parent: es, ei: noche ? 1.1 : .6});
  for (const s of [-1, 1]) { K.rb(1, 1.6, .8, P.negro, s * 3.3, 1.7, 1.2, {parent: es}); K.cy(.28, .05, '#3a3f52', s * 3.3, 2.0, 1.62, {parent: es, rx: Math.PI / 2}) }
  const focos = []; for (let i = 0; i < 6; i++) { const c = [P.rosaFuerte, P.manteca, P.cielo, P.lila, P.menta, P.naranja][i];
    focos.push(K.sp(.16, K.mat(c, {e: c, ei: noche ? 2.2 : 1}), -3.4 + i * 1.36, 5.7, 1.9, {parent: es, cast: false})) }
  if (noche) for (let i = 0; i < 3; i++) { const l = new M.THREE.PointLight([P.rosaFuerte, P.cielo, P.manteca][i], 30, 18, 1.5); l.position.set(-3 + i * 3, 5, 3); es.add(l) }
  // más food trucks
  foodTruck(K, {x: -12, z: 1.8, ry: .5, color: P.rosa, toldo: P.manteca, icono: 'pizza', menu: [{ico: 'pizza', precio: '$6'}, {ico: 'jugo', precio: '$3'}]});
  foodTruck(K, {x: 9.8, z: 4.6, ry: -1.1, color: P.lila, toldo: P.cielo, icono: 'hamburguesa', menu: [{ico: 'hamburguesa', precio: '$9'}, {ico: 'papas', precio: '$4'}]});
  // banderines extra y arco de entrada
  PR.banderines(K, {desde: [-14, 5.2, -1], hasta: [-3, 5.2, -6], n: 22, caida: .7}); PR.banderines(K, {desde: [4, 5, -4], hasta: [12, 5, 2], n: 18, caida: .6});
  // carpa del organizador (derecha, al fondo)
  const cp = K.grupo(6.5, 0, -6.5, {ry: -.5}); for (const [x, z] of [[-1.5, -1.5], [1.5, -1.5], [-1.5, 1.5], [1.5, 1.5]]) K.cy(.05, 2.4, P.acero, x, 1.2, z, {parent: cp});
  K.co(2.4, 1.1, '#fff6ef', 0, 2.95, 0, {parent: cp, seg: 4, ry: Math.PI / 4}); for (let i = 0; i < 4; i++) K.rb(3.1, .3, .04, '#ff7a1a', 0, 2.3, 1.52, {parent: K.grupo(0, 0, 0, {parent: cp, ry: i * Math.PI / 2})});
  if (desarme) { for (let i = 0; i < 9; i++) PR.bolsa(K, {x: -6 + i * 1.6, z: 5 + (i % 3) * .9, color: P.negro, w: .35, h: .45}); const r = rnd(5); for (let i = 0; i < 26; i++) PR.vaso(K, {x: -8 + r() * 16, y: 0, z: 1 + r() * 8, faja: P.rosaFuerte, ry: r() * 6}) }
  const ps = [];
  // fila larga en tu camión
  for (let i = 0; i < fila; i++) { const f = posFila(i); ps.push(extra(M, MODS[i % MODS.length], {...f, h: 1.45 + (i % 3) * .05, tramos: [[0, i % 3 === 0 ? 'interact-left' : 'idle']]})) }
  // público suelto con pulseras (determinista)
  const r = rnd(21); for (let i = 0; i < extras; i++) { const x = -9 + r() * 6 + (i % 2) * 9, z = 3 + r() * 6, ry = r() * 6.28;
    ps.push(extra(M, MODS[(i + 3) % MODS.length], {x, z, ry, h: 1.4 + r() * .12, tramos: [[0, ['idle', 'emote-yes', 'idle', 'walk'][i % 4]]], upd: i % 4 === 3 ? ((t, o) => { o.position.x = x + Math.sin(ry) * .55 * t; o.position.z = z + Math.cos(ry) * .55 * t }) : undefined})) }
  // fila corta en los otros camiones
  for (let i = 0; i < 3; i++) ps.push(extra(M, MODS[(i + 1) % MODS.length], {x: -10.2 + i * .7, z: 4.2 + i * .65, ry: Math.PI * .85, tramos: [[0, 'idle']]}));
  await Promise.all(ps);
  const tick = t => { focos.forEach((f, i) => f.scale.setScalar(1 + .18 * Math.sin(t * 1.6 + i))) }; K.tick(tick);
  if (noche) encenderNoche(M);
  return {ft, m, K, es} }

// ---------- commissary nocturno: galpón con luces de sodio, piletas de acero, tanques, manguera
async function commissary(M, {conTu = true} = {}) {
  const {K} = await galponEP2(M);
  const ft = camionEP2(K, {x: 2.2, z: .6, vapor: false}); ft.persiana.abrir(0);
  PR.relojPared(K, {x: -1.2, y: 3.4, z: -4.35, r: .35, h: 11, m: 4});
  manguera(K, [[-1.5, 1.1, -4.0], [-1.2, .05, -2.8], [-.6, .04, -.4], [.3, .04, 2.2], [.55, .9, 2.45]], {color: P.manteca, r: .035});
  let o = null; if (conTu) { o = await tu(M, {x: .45, y: 0, z: 2.6, ry: -.5, look: 'foodtruck', tramos: [[0, 'holding-right']]}); cara(M, o, 'cansada') }
  return {K, ft, o} }

export const TOMAS = {
  // ===== 7 · HIDDEN COST #3: THE CUT =====
  // GRANT en la plaza. p.mes: 'sep' (trae la pulsera) | 'mar' (viene a comprar el camión)
  // p.vista: 'llega' (camina hasta la ventanilla) | 'habla' (POV desde la ventanilla: te habla a vos) | 'pulsera' (inserto de la pulsera en el mostrador)
  //          'camina' (marzo: rodea el camión) | 'golpe' (golpea el costado con los nudillos)
  async e2c_grant(M, p) { const d = D(p), v = p.vista || 'llega', mar = p.mes === 'mar';
    const {m, K} = await plaza(M, {est: mar ? 'mar' : 'sep', fila: v === 'llega' ? 2 : 0, tuAdentro: !['habla', 'pulsera'].includes(v), tuExpr: mar ? 'preocupada' : null, tuAnim: 'idle'});
    if (v === 'llega') { await GRANT(M, {x: 6, z: 3.6, ry: -Math.PI / 2, tramos: [[0, 'walk'], [d * .7, 'interact-left']], upd: (t, o) => { const u = ease(u01(t, 0, d * .7)); o.position.x = lerp(6, .5, u); o.position.z = lerp(3.6, 2.2, u); o.rotation.y = -Math.PI / 2 - (Math.PI / 2 - .3) * u01(t, d * .5, d * .75) }});
      M.foco.set(.5, 1.3, 2.2); return {camara(t) { cam(M, u01(t, 0, d), [6.5, 2.3, 11], [4.6, 2.0, 8.6], [1.6, 1.3, 1.6], [.4, 1.35, 1.6]) }} }
    if (v === 'habla') { const o = await GRANT(M, {x: -.95, z: 3.3, ry: Math.PI, tramos: [[0, mar ? 'emote-yes' : 'interact-right']]}); cara(M, o, 'canchera');
      if (mar) enMano(M, o, g => PR.pilaBilletes(K, {parent: g, x: 0, y: -.05, z: .06, w: .1, d: .2, alto: .07, s: 1}));
      else pulsera(K, {x: -.75, y: 1.09, z: 1.4, ry: .3});
      M.foco.set(-.95, .95, 3.3); return {camara(t) { cam(M, u01(t, 0, d), [-1.05, 1.42, .75], [-1.0, 1.4, .9], [-.95, .68, 3.3], [-.95, .7, 3.3]) }} }
    if (v === 'pulsera') { await GRANT(M, {x: -1.9, z: 2.6, ry: Math.PI * .8, tramos: [[0, 'interact-right']]});
      const pu = pulsera(K, {x: -.8, y: 1.09, z: 1.45, ry: .4, s: 1.1}); const ev = p.ev ?? d * .35;
      M.foco.set(-.8, 1.1, 1.4); return {camara(t) { pu.position.z = lerp(1.75, 1.42, ease(u01(t, 0, Math.min(d * .6, ev + .2)))); pu.rotation.y = .4 + .25 * ease(u01(t, 0, d));
        cam(M, u01(t, 0, d), [.05, 1.45, 1.95], [-.1, 1.4, 1.85], [-.85, 1.05, 1.4], [-.9, 1.06, 1.42]) }} }
    if (v === 'camina') { await GRANT(M, {x: 3.8, z: 2.0, ry: -Math.PI / 2, tramos: [[0, 'walk']], upd: (t, o) => { o.position.x = 3.8 - 4.2 * u01(t, 0, d) }});
      M.foco.set(1.5, 1.3, 2); return {camara(t) { const x = 3.8 - 4.2 * u01(t, 0, d); M.cam.position.set(x - 3.2, 1.7, 5.6); M.cam.lookAt(x - .2, 1.05, 1.8) }} }
    // golpe
    await GRANT(M, {x: 1.5, z: 1.6, ry: -Math.PI / 2, tramos: [[0, 'interact-right']]}).then(o => cara(M, o, 'canchera'));
    M.foco.set(1.5, 1.1, 1.6); return {camara(t) { cam(M, u01(t, 0, d), [-1.6, 1.7, 5.2], [-1.1, 1.65, 4.6], [1.6, .8, 1.5], [1.5, .82, 1.5]) }} },

  // festival de octubre. p.vista: 'aerea' | 'fila' | 'ventanilla' (TÚ y Rosa despachando) | 'plancha' (tortillas en la plancha) | 'equipo' (4 adentro)
  //                           'noche' | 'desarme' (el día después) | 'rosa' (Rosa se ríe en la ventanilla) ; p.flash: recuerdo (más luz)
  async e2c_festival(M, p) { const d = D(p), v = p.vista || 'aerea', fl = !!p.flash;
    const {m, K} = await festival(M, {noche: v === 'noche', fila: ['desarme', 'equipo', 'plancha', 'rosa'].includes(v) ? 0 : (v === 'aerea' || v === 'noche' || v === 'fila' ? 12 : 6), extras: v === 'desarme' ? 0 : (v === 'aerea' || v === 'noche' ? 14 : 6), desarme: v === 'desarme', flash: fl});
    const adentro = [];
    if (v !== 'desarme' && v !== 'plancha') { adentro.push(tu(M, {...m.adentro, x: -.45, ry: -.1, look: 'foodtruck', tramos: [[0, 'interact-right']]}).then(o => cara(M, o, v === 'rosa' ? 'feliz' : 'wow')));
      adentro.push(ROSA(M, {...m.adentro, x: -1.55, ry: .15, tramos: [[0, v === 'rosa' ? 'emote-yes' : 'interact-left']]}).then(o => { if (v === 'rosa' || v === 'ventanilla') cara(M, o, 'feliz'); return o })) }
    if (v === 'equipo') { adentro.push(AYUDANTE(M, {...m.adentro, x: -2.4, z: -.3, ry: .3, tramos: [[0, 'interact-right']]}), AYUDANTE(M, {...m.adentro, modelo: 'mini_male_f', x: .55, z: -.3, ry: -.3, tramos: [[0, 'interact-left']]})) }
    await Promise.all(adentro);
    if (['ventanilla', 'equipo', 'rosa', 'plancha'].includes(v)) await Promise.all([[-1.3, 1.3], [-.6, 1.4], [-1.9, 1.32]].map(([x, z], i) => M.put('taco', {x, y: 1.1, z, h: .14, ry: i})));
    if (v === 'aerea') { M.foco.set(-2, 1, 1); return {camara(t) { cam(M, u01(t, 0, d), [9, 15, 24], [5, 11, 18], [-3, 1, -1], [-2.5, 1, 0]) }} }
    if (v === 'noche') { M.foco.set(-2, 1.5, 1); return {camara(t) { cam(M, u01(t, 0, d), [9, 3.2, 15], [6.5, 2.8, 12], [-3, 2, -2], [-2.4, 1.8, -1]) }} }
    if (v === 'fila') { M.foco.set(-3, 1.3, 4); return {camara(t) { cam(M, u01(t, 0, d), [3.2, 1.35, 10.5], [2.4, 1.5, 8.6], [-3.5, 1.25, 4.6], [-2, 1.4, 2.6]) }} }
    if (v === 'ventanilla' || v === 'rosa') { const fx = v === 'rosa' ? -1.55 : -1.0; M.foco.set(fx, 1.9, 0);
      return {camara(t) { cam(M, u01(t, 0, d), [fx + .9, 1.95, 3.9], [fx + .55, 1.92, 3.3], [fx, 1.42, .2], [fx, 1.44, .2]) }} }
    if (v === 'equipo') { M.foco.set(-1, 1.9, 0); return {camara(t) { cam(M, u01(t, 0, d), [.4, 2.0, 5.6], [-.2, 1.95, 4.7], [-1, 1.6, 0], [-1, 1.6, 0]) }} }
    if (v === 'plancha') { const r = rnd(3); for (let i = 0; i < 6; i++) tortilla(K, {x: -1.92 + (i % 3) * .22, y: 1.69, z: -.86 + Math.floor(i / 3) * .2, ry: r() * 6 });
      M.foco.set(-1.7, 1.66, -.75); return {camara(t) { cam(M, u01(t, 0, d), [-1.1, 2.1, .95], [-1.25, 2.0, .75], [-1.7, 1.6, -.8], [-1.72, 1.6, -.78]) }} }
    // desarme
    M.foco.set(-4, 1, -3); return {camara(t) { cam(M, u01(t, 0, d), [7, 2.4, 14], [5, 2.8, 12.5], [-4, 1.6, -3], [-5, 1.8, -4]) }} },

  // la tajada: un fajo alto de billetes en la mesa de la carpa; el 20 % de arriba se levanta y vuela hacia GRANT (en p.ev s, con humo)
  async e2c_corte(M, p) { const d = D(p), K = kit(M), ev = p.ev ?? d * .6;
    luz(M, 'atardecer', {radio: 8}); K.bx(40, .2, 40, '#8ccf7e', 0, -.1, 0, {cast: false});
    PR.mesa(K, {x: 0, z: 0, w: 2, d: 1, color: P.blanco}); K.bx(2.04, .01, 1.04, '#ff7a1a', 0, .755, 0, {cast: false});
    const capas = []; for (let i = 0; i < 10; i++) capas.push(PR.pilaBilletes(K, {x: -.25, y: .76 + i * .07, z: .1, w: .36, d: .17, alto: .07, ry: (i % 3 - 1) * .04}));
    const arriba = K.grupo(-.25, .76 + 8 * .07, .1); for (const c of capas.slice(8)) { arriba.attach(c) }
    cartelTexto(M, '20%', {x: -.85, y: .95, z: -.2, w: .5, h: .32, col: '#ff7a1a', ry: .25});
    const h = humo(K, {x: -.25, y: 1.4, z: .1, n: 8, alto: .7, color: '#c9ccd4'});
    const o = await GRANT(M, {x: .75, z: -.75, ry: -.45, tramos: [[0, 'idle'], [Math.max(0, ev - .3), 'interact-left']]}); cara(M, o, 'canchera');
    // tela de la carpa detrás
    K.bx(8, 4, .05, '#fff6ef', 0, 2, -2.2); K.bx(8, .4, .06, '#ff7a1a', 0, 3.7, -2.15);
    M.foco.set(-.2, 1, .1);
    return {camara(t) { const u = u01(t, ev, ev + 1.1);
      arriba.position.set(lerp(-.25, .75, ease(u01(t, ev + .3, ev + 1.1))), .76 + 8 * .07 + .45 * Math.sin(Math.min(1, u) * Math.PI * .5) - .1 * u01(t, ev + .6, ev + 1.1), lerp(.1, -.5, ease(u01(t, ev + .3, ev + 1.1))));
      arriba.visible = t < ev + 1.05; h(t < ev ? 0 : (t - ev)); for (const m of [arriba]) m.rotation.y = .4 * ease(u);
      cam(M, u01(t, 0, d), [-1.5, 1.85, 2.4], [-1.2, 1.8, 2.0], [-.1, 1.15, 0], [0, 1.15, -.1]) }} },

  // el ticket de $13: bandeja con 2 tacos + bebida y 13 monedas; en p.ev, 2,6 monedas se deslizan hacia la pulsera de GRANT
  async e2c_ticket(M, p) { const d = D(p), K = kit(M), ev = p.ev ?? d * .45, v = p.vista || 'bandeja';
    luz(M, 'atardecer', {radio: 6}); K.bx(20, .2, 20, '#c98d5a', 0, -.1, 0, {cast: false});
    const tex = K.tex(256, 256, (c, w) => { for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) { c.fillStyle = (i + j) % 2 ? '#ffffff' : '#e8505f'; c.fillRect(i * 32, j * 32, 32, 32) } }, 'e2c_cuadros');
    K.rb(1.1, .04, .7, P.rojo, -.35, .02, -.1); K.panel(1, .6, tex, -.35, .045, -.1, {rx: -Math.PI / 2, ei: .1});
    await Promise.all([M.put('taco', {x: -.55, y: .05, z: -.15, h: .2, ry: .3}), M.put('taco', {x: -.2, y: .05, z: -.05, h: .2, ry: -.2})]);
    PR.vaso(K, {x: .05, y: .04, z: -.3, faja: P.manteca, sorbete: P.rojo});
    const mon = []; for (let i = 0; i < 13; i++) mon.push(moneda(K, {x: -.9 + i * .13, y: .009, z: .45}));
    const par = monedaParcial(M, .6, {x: .7, z: .45}); mon[12].visible = false; // la moneda 13 se reemplaza por 0,6 que se va + 0,4 que queda
    const resto = monedaParcial(M, .4, {x: .66, z: .45}); resto.rotation.y = Math.PI * 2 * .6;
    pulsera(K, {x: 1.15, y: 0, z: -.15, ry: -.4, s: 1.6});
    const van = [mon[10], mon[11], par];
    M.foco.set(0, .1, .2);
    return {camara(t) { const u = ease(u01(t, ev, ev + .9)); van.forEach((m, i) => { m.position.x = lerp(.4 + i * .13 + (i === 2 ? .17 : 0), 1.1 + i * .02, u); m.position.z = lerp(.45, -.12 + i * .04, u); m.position.y = .009 + i * .02 * u });
      if (v === 'monedas') cam(M, u01(t, 0, d), [.1, 1.25, 2.0], [.25, 1.1, 1.75], [.1, .05, .2], [.3, .05, .15]);
      else cam(M, u01(t, 0, d), [-1.2, 1.25, 1.6], [-.9, 1.05, 1.35], [-.3, .08, 0], [-.1, .08, .1]) }} },

  // lugar vacío en el parque: el camión está en el festival; dos habitués miran el hueco con conos
  async e2c_parque_vacio(M, p) { const d = D(p);
    const {K} = await plaza(M, {est: 'oct', sinCamion: true});
    for (const x of [-2.6, 1.6]) { K.co(.22, .55, P.naranja, x, .28, 1.5); K.cy(.25, .04, P.naranja, x, .02, 1.5); K.cy(.14, .06, '#ffffff', x, .32, 1.5, {r2: .1}) }
    for (let i = 0; i < 2; i++) K.bx(5, .015, .08, '#ffffff', -.5, .012, -1.4 + i * 2.8, {cast: false});
    cartelTexto(M, 'FESTIVAL', {x: -.5, y: 1.0, z: 1.2, w: .9, h: .4, col: '#ff7a1a'}); K.cy(.03, .9, P.grisOsc, -.5, .45, 1.18);
    await Promise.all([extra(M, 'mini_male_b', {x: 1.7, z: 3.9, ry: Math.PI * 1.2, tramos: [[0, 'emote-no']]}).then(o => cara(M, o, 'triste')),
      extra(M, 'mini_female_f', {x: 2.7, z: 3.4, ry: Math.PI * 1.3, tramos: [[0, 'idle']]})]);
    M.foco.set(-.5, 1, 2); return {camara(t) { cam(M, u01(t, 0, d), [5.5, 3.4, 10.5], [4.6, 3.0, 9.2], [-.6, .7, 1], [-.8, .7, 1.2]) }} },

  // TÚ en la ventanilla (primer plano, cara en el tercio superior). p.expr ; p.anim ; p.est (luz y estación de la plaza) ; p.caja: plata en el mostrador
  async e2c_tu_ventana(M, p) { const d = D(p), est = p.est || 'sep';
    const {m, K} = await plaza(M, {est, tuAdentro: false});
    const o = await tu(M, {...m.adentro, x: -1.0, z: .15, ry: 0, look: 'foodtruck', tramos: [[0, p.anim || 'idle']]}); if (p.expr && p.expr !== 'ninguna') cara(M, o, p.expr);
    if (p.caja) for (let i = 0; i < 5; i++) PR.pilaBilletes(K, {x: -1.5 + i * .22, y: 1.1, z: 1.32, w: .2, d: .1, alto: .05 + (i % 2) * .04, ry: i * .2});
    if (est === 'noche') { const l = new M.THREE.PointLight('#ffd7a0', 5, 4, 1.5); l.position.set(-.6, 2.2, 1.4); M.S.add(l) }
    M.foco.set(-1, 1.95, .15);
    return {camara(t) { cam(M, u01(t, 0, d), [-.35, 2.12, 3.3], [-.55, 2.08, 2.75], [-1.0, 1.3, .15], [-1.0, 1.31, .15]) }} },

  // TÚ cuenta la plata de octubre (noche, guirnalda prendida). p.vista: 'caja' | 'laptop' (cuentas del año, cansada)
  async e2c_cuenta(M, p) { const d = D(p), lap = p.vista === 'laptop';
    const {m, K} = await plaza(M, {est: 'noche', tuAdentro: false});
    const o = await tu(M, {...m.adentro, x: -1.0, z: .1, ry: 0, look: 'foodtruck', tramos: [[0, lap ? 'idle' : 'interact-right']]}); cara(M, o, lap ? 'cansada' : 'feliz');
    if (lap) { PR.laptop(K, {x: -1.0, y: 1.11, z: 1.3, ry: Math.PI}); PR.calculadora(K, {x: -.45, y: 1.11, z: 1.35, ry: 2.8}); PR.despertador(K, {x: -1.6, y: 1.11, z: 1.38, ry: 2.6, hora: '11:48'}) }
    else { K.rb(.5, .18, .3, '#3b6fb6', -1.0, 1.2, 1.32, {m: .5, r: .35}); for (let i = 0; i < 6; i++) PR.pilaBilletes(K, {x: -1.55 + (i % 3) * .2 + (i > 2 ? .9 : 0), y: 1.1, z: 1.3 + (i % 2) * .08, w: .18, d: .09, alto: .06 + (i % 3) * .03, ry: i * .3}) }
    const l = new M.THREE.PointLight('#ffd7a0', 6, 4, 1.5); l.position.set(-.6, 2.3, 1.6); M.S.add(l);
    M.foco.set(-1, 1.9, .1);
    return {camara(t) { cam(M, u01(t, 0, d), [.8, 2.3, 4.6], [.1, 2.15, 3.6], [-1.0, 1.4, .1], [-1.0, 1.42, .1]) }} },

  // carpa del organizador con aire acondicionado: GRANT cuenta billetes. p.vista: 'ancho' | 'cerca'
  async e2c_carpa(M, p) { const d = D(p), K = kit(M), v = p.vista || 'ancho';
    luz(M, 'atardecer', {radio: 10}); K.bx(40, .2, 40, '#8ccf7e', 0, -.1, 0, {cast: false});
    const cp = K.grupo(0, 0, 0); for (const [x, z] of [[-2, -1.6], [2, -1.6], [-2, 1.6], [2, 1.6]]) K.cy(.05, 2.6, P.acero, x, 1.3, z, {parent: cp});
    K.co(3, 1.2, '#fff6ef', 0, 3.2, 0, {parent: cp, seg: 4, ry: Math.PI / 4}); K.bx(4.1, 2.6, .04, '#fff6ef', 0, 1.3, -1.62, {parent: cp}); K.bx(.04, 2.6, 3.2, '#fff6ef', -2.02, 1.3, 0, {parent: cp});
    for (let i = 0; i < 2; i++) K.rb(4.2, .3, .04, '#ff7a1a', 0, 2.5, -1.6 + i * 3.22, {parent: cp});
    PR.mesa(K, {x: .2, z: -.4, w: 1.6, d: .8, color: P.blanco});
    // aire acondicionado portátil con cintitas que flamean suave
    const ac = K.grupo(-1.4, 0, -1.1); K.rb(.6, 1.1, .45, '#f4f6f9', 0, .55, 0, {parent: ac}); for (let i = 0; i < 6; i++) K.bx(.45, .02, .02, '#b8c0cc', 0, .7 + i * .05, .23, {parent: ac});
    const cintas = []; for (let i = 0; i < 4; i++) { const c = K.rb(.04, .25, .005, [P.cielo, P.manteca, P.rosaFuerte, P.menta][i], -.15 + i * .1, .85, .26, {parent: ac, rad: .002}); c.geometry.translate(0, -.12, 0); cintas.push(c) }
    K.cy(.04, 1.6, '#b8c0cc', -1.4, 1.5, -1.3, {r2: .06});
    for (let i = 0; i < 5; i++) PR.pilaBilletes(K, {x: -.35 + i * .2, y: .76, z: -.45 + (i % 2) * .15, w: .18, d: .09, alto: .05 + (i % 3) * .05, ry: i * .25});
    const maq = K.grupo(.75, .76, -.45); K.rb(.35, .2, .3, P.tinta, 0, .1, 0, {parent: maq}); const hojas = []; for (let i = 0; i < 4; i++) hojas.push(K.bx(.16, .005, .07, P.billete, 0, .21, 0, {parent: maq}));
    PR.silla(K, {x: .2, z: -1.15, ry: 0, color: P.grisOsc});
    const o = await GRANT(M, {x: .2, y: ySentado(.48), z: -1.05, ry: 0, tramos: [[0, 'sit']]}); cara(M, o, 'canchera');
    await Promise.all([M.put('tent', {x: 7, z: -6, h: 2.5}), M.put('tree_oak', {x: -6, z: -7, h: 5})]);
    K.tick(t => { cintas.forEach((c, i) => { c.rotation.x = -.9 - .25 * Math.sin(t * 2.4 + i) }); hojas.forEach((h, i) => { const u = (t * 1.2 + i / 4) % 1; h.position.set(0, .21 + u * .12, -.05 + u * .2); h.rotation.x = -u * 1.2 }) });
    M.foco.set(.2, 1.1, -.8);
    if (v === 'cerca') return {camara(t) { cam(M, u01(t, 0, d), [1.5, 1.45, 1.9], [1.25, 1.42, 1.6], [.3, .7, -.7], [.25, .72, -.75]) }};
    return {camara(t) { cam(M, u01(t, 0, d), [3.6, 2.1, 5.2], [2.8, 1.9, 4.2], [-.1, 1.0, -.6], [0, 1.0, -.7]) }} },

  // la plaza por estación. p.est: 'nov' | 'dic' | 'ene' | 'feb' | 'mar' | 'abr' | 'noche' ; p.vista: 'ancho' | 'parabrisas' (escarcha) | 'regulares' (habitués saludan) | 'solo' (camión solo bajo la farola)
  async e2c_parque(M, p) { const d = D(p), est = p.est || 'nov', v = p.vista || 'ancho';
    const nfila = {nov: 3, dic: 1, ene: 1, feb: 2, mar: 4, abr: 6, noche: 0}[est] ?? 2;
    const {K} = await plaza(M, {est, fila: v === 'regulares' || v === 'solo' ? 0 : nfila, tuExpr: est === 'ene' ? 'cansada' : (est === 'mar' || est === 'abr' ? 'feliz' : null), tuAnim: est === 'ene' ? 'idle' : 'interact-right', rosa: est === 'mar' || est === 'abr'});
    if (v === 'regulares') { await Promise.all([extra(M, 'mini_male_b', {x: -.8, z: 2.7, ry: Math.PI, tramos: [[0, 'emote-yes']]}).then(o => cara(M, o, 'feliz')),
        extra(M, 'mini_female_f', {x: -2.2, z: 3.0, ry: Math.PI * .85, tramos: [[0, 'interact-left']]}).then(o => cara(M, o, 'feliz')), extra(M, 'mini_male_f', {x: .4, z: 3.1, ry: Math.PI * 1.1, tramos: [[0, 'idle']]})]);
      M.foco.set(-.8, 1.4, 2.6); return {camara(t) { cam(M, u01(t, 0, d), [-.2, 2.7, 8.4], [-.5, 2.5, 7.4], [-.9, 1.2, 1.6], [-.9, 1.25, 1.5]) }} }
    if (v === 'parabrisas') { M.foco.set(3.3, 2.4, 0); return {camara(t) { cam(M, u01(t, 0, d), [6.6, 2.6, 3.0], [5.9, 2.55, 2.4], [3.3, 2.3, 0], [3.3, 2.32, -.2]) }} }
    if (v === 'solo') { M.foco.set(-.5, 1.5, 0); return {camara(t) { cam(M, u01(t, 0, d), [-6, 4.5, 15], [-4.6, 3.6, 12.5], [-.5, 1.4, 0], [-.5, 1.5, 0]) }} }
    if (est === 'ene') { const r = rnd(4), hojas = []; for (let i = 0; i < 12; i++) hojas.push({m: K.bx(.12, .01, .08, ['#b9855a', '#8a5a44', '#c9a26b'][i % 3], 0, 0, 0, {cast: false}), x0: -10 + r() * 6, z: 3 + r() * 5, f: r()});
      K.tick(t => { for (const h of hojas) { const u = (t * .12 + h.f) % 1; h.m.position.set(h.x0 + u * 16, .1 + .5 * Math.abs(Math.sin(u * 7)), h.z); h.m.rotation.set(u * 5, u * 3, 0) } }) }
    M.foco.set(-1, 1.4, 1.5);
    if (est === 'mar' || est === 'abr') return {camara(t) { cam(M, u01(t, 0, d), [4.5, 3.4, 12], [3.4, 2.8, 10.2], [-1.8, 1.2, 1.8], [-1.6, 1.3, 1.5]) }};
    if (est === 'ene') return {camara(t) { cam(M, u01(t, 0, d), [7.5, 3.2, 13], [6.2, 2.8, 11.2], [-.5, 1.3, 0], [-.9, 1.4, .3]) }};
    return {camara(t) { cam(M, u01(t, 0, d), [5.8, 2.4, 11], [4.4, 2.2, 9.4], [-1.2, 1.4, 1], [-1.5, 1.4, 1.3]) }} },

  // commissary a las 11 p.m. otra vez: la cámara deriva. p.vista: 'llega' (ancho) | 'manguera' (TÚ con la manguera, cansada) | 'ancho'
  async e2c_commissary(M, p) { const d = D(p), v = p.vista || 'llega';
    await commissary(M, {conTu: v !== 'llega'});
    if (v === 'manguera') { M.foco.set(.45, 1.1, 2.6); return {camara(t) { cam(M, u01(t, 0, d), [-1.4, 1.95, 6.4], [-1.0, 1.9, 5.9], [.6, .45, 2.4], [.6, .47, 2.4]) }} }
    M.foco.set(1.5, 1.5, 0); return {camara(t) { cam(M, u01(t, 0, d), [-4.5, 3.4, 11.5], [-3.2, 3.0, 10.2], [1.8, 1.4, 0], [2.2, 1.4, 0]) }} },

  // ===== 8 · THE DECISION =====
  // el camión en un podio giratorio con cartel de precio. p.vista: 'precio' (el cartel gira de $45,000 a $40,000 en p.ev) | 'gira' | 'pila' (el camión al lado de una torre de facturas)
  async e2c_camion_valor(M, p) { const d = D(p), K = kit(M), v = p.vista || 'precio', ev = p.ev ?? d * .5;
    luz(M, 'manana', {radio: 12}); M.skyU.a.value.set('#cfe4f5'); M.skyU.b.value.set('#fff3e3');
    K.bx(60, .2, 60, '#e9e2d6', 0, -.1, 0, {cast: false});
    const pod = K.grupo(0, 0, 0); K.cy(3.8, .3, '#f6d58e', 0, .15, 0, {parent: pod, seg: 48}); K.cy(3.85, .05, '#fbe9bd', 0, .32, 0, {parent: pod, seg: 48});
    const tr = K.grupo(0, .34, 0, {parent: pod}); const ft = camionEP2(K, {parent: tr, x: -.4});
    if (v === 'pila') { pod.position.x = -3; const torre = K.grupo(3.2, 0, -.6); let y = 0; const r = rnd(12);
      for (let i = 0; i < 24; i++) { const h = .22 + r() * .12, w = 1.6 + r() * .4; K.rb(w, h, 1.1 + r() * .3, i % 3 === 0 ? '#fffaf0' : (i % 3 === 1 ? '#f3ead8' : '#fff3e0'), (r() - .5) * .25, y + h / 2, (r() - .5) * .2, {parent: torre, ry: (r() - .5) * .3, rad: .02});
        if (i % 4 === 1) K.panel(.5, .16, K.tex(256, 80, c => { c.fillStyle = '#fff'; c.fillRect(0, 0, 256, 80); c.fillStyle = '#e4513f'; c.font = '900 46px Arial'; c.fillText(['−$12,000', '−$8,800', '−$5,957', '−$6,182', '−$4,300', '−$12,000'][(i / 4) | 0], 12, 58) }, 'e2c_fac' + i), 0, y + h / 2, .7, {parent: torre, ei: .3});
        y += h }
      M.foco.set(0, 2.5, 0); return {camara(t) { tr.rotation.y = .5; cam(M, u01(t, 0, d), [-1, 1.6, 12], [0, 4.5, 14], [0, 1.6, 0], [1.5, 4.2, 0]) }} }
    // cartel de precio sobre un atril
    const piv = K.grupo(3.4, 2.2, 3.2, {ry: -.35}); K.cy(.04, 2.2, P.tinta, 3.4, 1.1, 3.2);
    cartelTexto(M, '$45,000', {w: 1.6, h: .7, z: .015, col: P.verdeOsc, parent: piv, brillo: .35}); const b = cartelTexto(M, '$40,000', {w: 1.6, h: .7, z: -.015, col: '#e4513f', parent: piv, brillo: .35}); b.rotation.y = Math.PI;
    M.foco.set(1, 1.6, 1);
    if (v === 'gira') return {camara(t) { tr.rotation.y = .6 * Math.sin(t / d * Math.PI * .9) - .3; piv.rotation.y = Math.PI - .35; cam(M, u01(t, 0, d), [-4, 2.6, 10], [-1.5, 3.4, 11], [0, 1.5, 0], [.6, 1.6, .5]) }};
    return {camara(t) { tr.rotation.y = -.2 + .25 * u01(t, 0, d); piv.rotation.y = -.35 + Math.PI * ease(u01(t, ev, ev + .7));
      cam(M, u01(t, 0, d), [6.5, 2.4, 11.5], [5.2, 2.4, 10], [1.2, 1.7, 1], [1.8, 1.8, 1.6]) }} },

  // la decisión en pantalla partida. A (izq., fresco): vendés: TÚ con la plata, el camión con SOLD. B (der., primavera): seguís en la ventanilla con fila.
  // p.lado: 'ambos' | 'a' | 'b' | 'a2' (más cerca de A)
  async e2c_decision(M, p) { const d = D(p), K = kit(M); luz(M, 'manana', {radio: 12});
    M.skyU.a.value.set('#cfe4f5'); M.skyU.b.value.set('#fff3e3');
    K.cy(3.2, .5, '#c9d6e6', -3.6, -.25, 0, {seg: 48}); K.cy(3.25, .06, '#eef3f8', -3.6, .03, 0, {seg: 48});
    K.cy(3.2, .5, '#f6d58e', 3.6, -.25, 0, {seg: 48}); K.cy(3.25, .06, '#fbe9bd', 3.6, .03, 0, {seg: 48});
    K.rb(.08, 3.6, .08, P.tinta, 0, 1.3, 0, {rad: .03});
    K.bx(8, 8, .1, '#9cc6ec', -4, 2.5, -3.6, {cast: false}); K.bx(8, 8, .1, '#ffd27a', 4, 2.5, -3.6, {cast: false}); K.rb(.16, 8, .2, '#ffffff', 0, 2.5, -3.5, {cast: false});
    // A: camión vendido (escala chica) con cartel SOLD, fajos y TÚ con las llaves
    const fa = K.grupo(-4.2, .06, -1.1, {s: .55, ry: .25}); camionEP2(K, {parent: fa, x: 0, vapor: false});
    cartelTexto(M, 'SOLD', {x: -4.5, y: 1.0, z: -.35, w: 1.1, h: .5, ry: .25});
    for (let i = 0; i < 7; i++) PR.pilaBilletes(K, {x: -2.9 + (i % 3) * .36, y: .06 + Math.floor(i / 3) * .07, z: 1.0 + Math.floor(i / 3) * .08, w: .32, d: .15, alto: .07, ry: .2});
    // B: camión abierto en primavera con fila
    const fb = K.grupo(4.0, .06, -1.2, {s: .55, ry: -.2}); camionEP2(K, {parent: fb, x: 0, vapor: false});
    for (let i = 0; i < 6; i++) K.sp(.09, P.rojo, 1.6 + i * .5, .15, 2.0 + (i % 2) * .3);
    const llaves = g => { K.to(.04, .008, P.dorado, 0, -.06, .05, {parent: g, m: .8, r: .3}); K.rb(.02, .07, .01, P.acero, 0, -.12, .05, {parent: g, m: .8}) };
    await Promise.all([tu(M, {x: -2.4, y: .06, z: .6, h: 1.5, ry: .3, look: 'foodtruck', tramos: [[0, 'holding-right']]}).then(o => { enMano(M, o, llaves); cara(M, o, 'preocupada') }),
      extra(M, 'mini_male_b', {x: 5.3, y: .06, z: 1.1, h: 1.3, ry: -Math.PI * .7, tramos: [[0, 'idle']]}), extra(M, 'mini_female_f', {x: 5.9, y: .06, z: 1.8, h: 1.3, ry: -Math.PI * .7, tramos: [[0, 'emote-yes']]}),
      tu(M, {x: 3.65, y: .06 + .55 * .8, z: -1.2 + .2, h: .85, ry: -.2, look: 'foodtruck', tramos: [[0, 'interact-right']]}).then(o => cara(M, o, 'feliz'))]);
    const lado = p.lado || 'ambos', obj = {ambos: [[0, 3.0, 12.5], [0, 2.7, 11.3], [0, 1.2, -.3]], a: [[-2.2, 2.4, 8.6], [-2.8, 2.1, 6.8], [-3.0, 1.0, 0]], a2: [[-1.6, 1.9, 5.2], [-1.9, 1.8, 4.4], [-2.5, .75, .4]], b: [[2.2, 2.4, 8.6], [2.9, 2.1, 6.8], [3.4, 1.0, -.4]]}[lado];
    M.foco.set(...obj[2]);
    return {camara(t) { cam(M, u01(t, 0, d), obj[0], obj[1], obj[2], obj[2]) }} },

  // Rosa: 'rie' (festival, se ríe en la ventanilla) | 'guino' (abril: se ata el delantal y te guiña)
  async e2c_rosa(M, p) { const d = D(p), v = p.vista || 'guino';
    const {m} = v === 'rie' ? await festival(M, {fila: 4, extras: 4, flash: true}) : await plaza(M, {est: 'abr', tuAdentro: false});
    const o = await ROSA(M, {...m.adentro, x: -1.0, z: .15, ry: 0, tramos: v === 'rie' ? [[0, 'emote-yes']] : [[0, 'interact-left'], [d * .5, 'idle']]});
    cara(M, o, v === 'rie' ? 'feliz' : 'canchera');
    M.foco.set(-1, 1.95, .15);
    return {camara(t) { cam(M, u01(t, 0, d), [-.4, 2.12, 3.3], [-.6, 2.08, 2.75], [-1.0, 1.42, .15], [-1.0, 1.43, .15]) }} },

  // ===== 9 · YEAR ONE =====
  // órbita sobre la plaza. p.vista: 'orbita' | 'alta' (grúa)
  async e2c_pyl(M, p) { const d = D(p), v = p.vista || 'orbita';
    await plaza(M, {est: 'mediodia', fila: 6, rosa: true, radio: 20});
    M.foco.set(-1, 1.5, 1);
    if (v === 'alta') return {camara(t) { cam(M, u01(t, 0, d), [2, 5, 14], [-4, 18, 26], [-1, 1.5, 1], [-1, 0, -2]) }};
    return {camara(t) { const a = .35 - t / d * .6; M.cam.position.set(-1 + Math.sin(a) * 17, 8, 1 + Math.cos(a) * 17); M.cam.lookAt(-1, 1.2, 1) }} },

  // 100 monedas: 19 doradas (lo que te queda) y 81 plateadas que se van (en p.ev). p.vista: 'centavos' | 'industria' (solo 6–9 doradas)
  async e2c_dolar(M, p) { const d = D(p), K = kit(M), ind = p.vista === 'industria', ev = p.ev ?? d * .3;
    luz(M, 'interior', {radio: 6}); K.bx(20, .2, 20, '#c98d5a', 0, -.1, 0, {cast: false}); K.rb(2.6, .04, 2.6, '#2f7d5b', 0, .02, 0, {rad: .02});
    const oro = ind ? [0, 1, 2, 3, 4, 5, 6, 7, 8] : Array.from({length: 19}, (_, i) => i);
    const mon = []; for (let i = 0; i < 100; i++) { const x = -1.08 + (i % 10) * .24, z = -1.08 + Math.floor(i / 10) * .24, dorada = oro.includes(i);
      const c = K.cy(.1, .025, dorada ? (ind && i > 5 ? '#e9c46a' : P.dorado) : '#c3cad4', x, .053, z, {m: .8, r: .28, seg: 24}); mon.push({c, dorada, x, z, k: (i * 37) % 100}) }
    M.foco.set(0, .1, 0);
    return {camara(t) { for (const q of mon) { if (q.dorada) continue; const u = ease(u01(t, ev + q.k * .006, ev + .7 + q.k * .006)); q.c.position.x = q.x + u * 3.2; q.c.position.y = .053 - u * .0; q.c.visible = u < .98 }
      cam(M, u01(t, 0, d), [0, 3.6, 2.3], [0, 2.5, 1.0], [0, 0, -.2], [0, 0, -.75]) }} },

  // TÚ y Rosa en la ventanilla (para "$12.78/h vs $18/h"): TÚ a la izquierda de cuadro, Rosa a la derecha
  async e2c_tu_rosa(M, p) { const d = D(p);
    const {m} = await plaza(M, {est: 'mediodia', tuAdentro: false});
    await Promise.all([tu(M, {...m.adentro, x: -1.65, z: .15, ry: .1, look: 'foodtruck', tramos: [[0, 'idle']]}).then(o => cara(M, o, 'cansada')),
      ROSA(M, {...m.adentro, x: -.45, z: .15, ry: -.1, tramos: [[0, 'emote-yes']]}).then(o => cara(M, o, 'feliz'))]);
    M.foco.set(-1.05, 1.9, .15);
    return {camara(t) { cam(M, u01(t, 0, d), [-1.05, 2.05, 4.6], [-1.05, 2.02, 4.0], [-1.05, 1.42, .15], [-1.05, 1.43, .15]) }} },

  // aire acondicionado del techo, muerto y largando humo
  async e2c_aire(M, p) { const d = D(p);
    const {K} = await plaza(M, {est: 'mediodia', tuAdentro: false});
    const h = humo(K, {x: .7, y: 3.65, z: -.25, n: 12, alto: 2.2, color: '#6f727a'}); K.tick(h);
    M.foco.set(.6, 3.4, -.25); return {camara(t) { cam(M, u01(t, 0, d), [3.6, 2.4, -5.0], [3.0, 2.6, -4.4], [.6, 3.3, -.25], [.6, 3.5, -.25]) }} },

  // mapa: el camión va y viene entre dos pines (el parque y el commissary). p.vista: 'arriba' | 'bajo'
  async e2c_mapa(M, p) { const d = D(p), K = kit(M), v = p.vista || 'arriba';
    luz(M, 'mediodia', {radio: 10}); M.skyU.a.value.set('#cfe4f5'); M.skyU.b.value.set('#fff3e3');
    K.bx(40, .2, 40, '#e9e2d6', 0, -.1, 0, {cast: false}); K.rb(9, .1, 6, '#bfe3b0', 0, .05, 0, {rad: .04});
    K.rb(9, .02, .5, '#9fd3f5', 0, .11, 1.8, {rad: .01, cast: false});   // río
    for (const z of [-1.6, .2]) K.bx(9, .02, .22, '#f3efe6', 0, .11, z, {cast: false}); for (const x of [-2.6, 0, 2.6]) K.bx(.22, .02, 6, '#f3efe6', x, .111, 0, {cast: false});
    const r = rnd(8); for (let i = 0; i < 26; i++) { const x = -4 + r() * 8, z = -2.6 + r() * 5.2; if (Math.abs(z - 1.8) < .4 || Math.abs(z + 1.6) < .25 || Math.abs(z - .2) < .25) continue; K.rb(.3 + r() * .3, .2 + r() * .5, .3 + r() * .3, ['#ffd8a8', '#cdeccb', '#b9dcf2', '#f6c9a0'][i % 4], x, .2, z, {rad: .03}) }
    const pin = (x, z, c, ic) => { const g = K.grupo(x, .1, z); K.co(.18, .5, c, 0, .25, 0, {parent: g, rx: Math.PI}); K.sp(.3, c, 0, .75, 0, {parent: g}); K.cy(.18, .02, '#ffffff', 0, .75, .3, {parent: g, rx: Math.PI / 2});
      K.panel(.3, .3, K.tex(128, 128, cc => { cc.fillStyle = '#fff'; cc.beginPath(); cc.arc(64, 64, 62, 0, 7); cc.fill(); cc.fillStyle = c; cc.font = '900 80px Arial'; cc.textAlign = 'center'; cc.fillText(ic, 64, 92) }, 'e2c_pin' + ic), 0, .75, .32, {parent: g, ei: .4}); return g };
    pin(-3.3, -1.6, P.verde, 'P'); pin(3.3, .2, P.naranja, 'C');
    const ruta = [[-3.3, -1.6], [-2.6, -1.6], [-2.6, .2], [0, .2], [3.3, .2]], L = [0]; for (let i = 1; i < ruta.length; i++) L.push(L[i - 1] + Math.hypot(ruta[i][0] - ruta[i - 1][0], ruta[i][1] - ruta[i - 1][1]));
    for (let s = 0; s < L.at(-1); s += .25) { let i = 1; while (L[i] < s) i++; const f = (s - L[i - 1]) / (L[i] - L[i - 1]); K.sp(.035, P.tinta, lerp(ruta[i - 1][0], ruta[i][0], f), .14, lerp(ruta[i - 1][1], ruta[i][1], f), {cast: false}) }
    const mini = K.grupo(0, .12, 0, {s: .12}); camionEP2(K, {parent: mini, x: 0, vapor: false});
    const en = s => { let i = 1; while (i < L.length - 1 && L[i] < s) i++; const f = Math.min(1, (s - L[i - 1]) / (L[i] - L[i - 1])); return [lerp(ruta[i - 1][0], ruta[i][0], f), lerp(ruta[i - 1][1], ruta[i][1], f), Math.atan2(ruta[i][0] - ruta[i - 1][0], ruta[i][1] - ruta[i - 1][1])] };
    M.foco.set(0, .2, 0);
    return {camara(t) { const vueltas = 1.5, ph = t / d * vueltas, ida = (ph % 1) < .5, u = ease(((ph % 1) % .5) * 2), s = (ida ? u : 1 - u) * L.at(-1);
      const [x, z, a] = en(s); mini.position.set(x, .12, z); mini.rotation.y = a - Math.PI / 2 + (ida ? 0 : Math.PI);
      if (v === 'bajo') cam(M, u01(t, 0, d), [-4.5, 2.2, 5.5], [-3.5, 2.0, 4.6], [0, .3, -.3], [.4, .3, -.4]);
      else cam(M, u01(t, 0, d), [0, 9.5, 4.5], [0, 8.6, 3.6], [0, 0, -.2], [0, 0, -.3]) }} },

  // ===== 10 · CLOSE =====
  // abril otra vez. p.vista: 'ventana' (la persiana de la ventanilla sube y aparecés vos) | 'fila' (la fila vuelve) | 'alta' (grúa) | 'frente'
  async e2c_abril(M, p) { const d = D(p), v = p.vista || 'ventana';
    const {K, m, ft} = await plaza(M, {est: 'abr', fila: v === 'ventana' ? 0 : 7, tuExpr: 'feliz', tuAnim: v === 'ventana' ? 'emote-yes' : 'interact-right', rosa: v !== 'ventana'});
    const pers = ft.persiana;
    if (v === 'ventana') { M.foco.set(-1, 1.8, 1); return {camara(t) { pers.abrir(ease(u01(t, d * .12, d * .55)));
        cam(M, u01(t, 0, d), [.6, 1.9, 5.2], [.2, 1.9, 4.4], [-1, 1.3, .6], [-1, 1.33, .6]) }} }
    if (v === 'fila') { M.foco.set(-3, 1.3, 4); return {camara(t) { cam(M, u01(t, 0, d), [3.2, 1.35, 10.5], [2.4, 1.5, 8.6], [-3.5, 1.25, 4.6], [-2, 1.4, 2.6]) }} }
    if (v === 'alta') { M.foco.set(-1, 1.5, 1); return {camara(t) { cam(M, u01(t, 0, d), [-1, 3, 13], [-3, 10, 21], [-1, 2, 0], [-1, 2.4, 0]) }} }
    M.foco.set(-1, 1.6, 1); return {camara(t) { cam(M, u01(t, 0, d), [-4.2, 3.0, 9.8], [-3.2, 2.8, 8.4], [-1, 1.3, 1], [-.6, 1.3, 1]) }} },

  // avance EP03: el food truck estacionado en la calle; grúa hacia arriba y paneo a un lavadero (laundromat) cruzando la calle.
  // p.vista: 'grua' | 'vidriera' (lavarropas con tambores que giran lento)
  async e2c_teaser(M, p) { const d = D(p), K = kit(M), v = p.vista || 'grua';
    await calle(M, {autos: false}); luz(M, 'atardecer', {radio: 24});
    const tambores = [];
    local(M, {color: '#bfe3f5', toldo: [P.azul, '#fff8f0'], interior(M2, {zf, vx, vw, o}) {
      const g = K.grupo(vx, 0, zf + .55, {parent: o.parent}); for (let i = 0; i < 5; i++) { const x = -vw / 2 + .6 + i * (vw - 1.2) / 4;
        K.rb(.85, .95, .7, '#f4f6f9', x, 1.27, 0, {parent: g}); K.cy(.3, .04, P.grisOsc, x, 1.27, .36, {parent: g, rx: Math.PI / 2, seg: 28}); const tb = K.grupo(x, 1.27, .375, {parent: g});   /* .375: vidrio 5 mm delante del aro (antes coplanares en .38) */
        K.cy(.24, .02, '#9fd3f5', 0, 0, 0, {parent: tb, rx: Math.PI / 2, seg: 28}); for (let k = 0; k < 3; k++) K.rb(.16, .05, .01, [P.rosaFuerte, P.manteca, P.cielo][k], Math.sin(k * 2.1) * .1, Math.cos(k * 2.1) * .1, .015, {parent: tb, rz: k * 2.1, rad: .01}); tambores.push(tb) }
      }, cartel(M2, g) { K.cy(.9, .12, '#ffffff', 0, .3, 0, {parent: g, rx: Math.PI / 2, seg: 32}); K.to(.9, .07, P.azul, 0, .3, .07, {parent: g}); K.cy(.55, .05, '#9fd3f5', 0, .3, .08, {parent: g, rx: Math.PI / 2, seg: 32}); K.to(.55, .05, P.grisOsc, 0, .3, .1, {parent: g}) }});
    camionEP2(K, {x: -6, z: 8.2});
    K.tick(t => tambores.forEach((tb, i) => { tb.rotation.z = t * (1.6 + i * .2) }));
    M.foco.set(-1.4, 2.1, .4);
    if (v === 'vidriera') return {camara(t) { cam(M, u01(t, 0, d), [-1.0, 1.7, 5.6], [-1.6, 1.7, 4.7], [-1.4, 1.35, .3], [-1.6, 1.35, .3]) }};
    return {camara(t) { cam(M, u01(t, 0, d), [-9, 1.6, 15], [-3, 6.5, 17], [-6, 1.6, 8.2], [-1, 2.6, 0]) }} },
};

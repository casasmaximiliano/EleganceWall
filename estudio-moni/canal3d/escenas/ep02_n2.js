// EP02 (food truck, Austin) · secciones 4, 5 y 6 (HIDDEN COST #1 THE COMMISSARY · HIDDEN COST #2 THE HEAT · THE MATH). Tomas con prefijo e2b_.
// Contrato: EPISODIO.md. Cada toma: async (M, p) => ({dur, camara(t)}); la cámara recorre su movimiento en t / p.dur.
// Prueba: node foto.js "ep02&q=borrador&toma=e2b_commissary&dur=4&p={\"v\":\"luces\"}" out/prueba/e2b 0,2,3.9
// Reglas del QA de EP01: sin luces que oscilen rápido (todo < 3 rad/s), caídas ≥ .7 s y ≤ .8 de alto, caras en el tercio superior,
// determinismo total (rnd de lib/kit.js), nada de Math.random ni Date.
import {setFoodTruck, foodTruck, plancha, campana, freidora} from '../lib/sets_comida.js';
import {tu, extra} from '../lib/tu.js';
import {luz} from '../lib/luces.js';
import {lluvia, vapor, chorro, charco} from '../lib/particulas.js';
import {kit, P, rnd} from '../lib/kit.js';
import {T, SUP} from '../lib/iconos.js';
import * as PR from '../lib/props.js';
import {caraDibujada, enMano} from './mini_comun.js';
import {MODELO_ROSA, LOOK_ROSA, INSPECTORA_BOMBEROS, camionEP2, parqueEP2, cocinaCamionEP2, galponEP2} from './ep02_n1.js';
import {GRANT} from './ep02_n3.js';
import {ease, lerp} from '../motor.js';

const u01 = (t, a, b) => Math.min(1, Math.max(0, (t - a) / (b - a)));
const es = x => .45 * x + .55 * ease(x);          // suave pero nunca quieto
const L3 = (a, b, u) => a.map((v, i) => lerp(v, b[i], u));
const E2 = x => { const c1 = 1.70158, c3 = c1 + 1; return x <= 0 ? 0.001 : x >= 1 ? 1 : 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2) };
const D = p => Math.max(.6, p.dur || 5);
// cámara: de A a B (posición y mira) a lo largo de p.dur
function viaje(M, p, A, B, {mA, mB, curva = es, extra: f} = {}) {
  return {dur: D(p), camara(t) { const u = curva(u01(t, 0, D(p))); M.cam.position.set(...L3(A, B, u)); M.cam.lookAt(...L3(mA, mB ?? mA, u)); if (f) f(t, u) }} }
// caída corta (QA: ≥ .7 s, ≤ .8 de alto): devuelve el alto extra sobre el punto de apoyo
function cae(t, t0, {dur = .75, alto = .7} = {}) { const u = u01(t, t0, t0 + dur); if (u >= 1) return 0;
  return u < .78 ? alto * (1 - Math.pow(u / .78, 2)) : Math.sin((u - .78) / .22 * Math.PI) * .05 }

// ---------- elenco ----------
// Elenco y camión compartidos con los otros módulos del EP02 (continuidad): ROSA, LA INSPECTORA DE BOMBEROS, el camión con wrap y la plaza
// salen de escenas/ep02_n1.js; GRANT, de escenas/ep02_n3.js. Acá solo se suman accesorios de escena (lentes de sol de Grant, toalla de Rosa).
const TECNICO = ['mini_male_b', {delantal: P.grisOsc, gorro: 'gorra', gorroColor: P.naranja}];
const CLIENTES = ['mini_female_e', 'mini_male_b', 'mini_male_d', 'mini_female_f', 'mini_male_f', 'mini_male_a', 'mini_female_e', 'mini_male_c'];
const cliente = (i, excl = []) => { const l = CLIENTES.filter(c => !excl.includes(c)); return l[i % l.length] };
function gente(M, pts, {excl = [], h = 1.5, y = 0, anim = 'idle'} = {}) {
  return Promise.all(pts.map(([x, z, ry, a], i) => extra(M, cliente(i, excl), {x, y, z, h, ry, tramos: [[-i * .37, a || anim]]}))) }
const MENU = [{ico: 'sandwich', precio: '$13'}, {ico: 'hotdog', precio: '$11'}, {ico: 'jugo', precio: '$4'}];

function lentesSol(K, o) { const c = o.getObjectByName('head'); if (!c) return; const p = {parent: c};
  for (const s of [-1, 1]) K.rb(.1, .065, .02, '#1b1d24', s * .065, .15, .2, {...p, rad: .015, r: .2, m: .3}); K.bx(.05, .012, .012, '#1b1d24', 0, .165, .2, p) }
function casco(K, o) { const c = o.getObjectByName('head'), t = o.getObjectByName('torso'); if (!c) return; const p = {parent: c};
  K.sp(.21, P.rojo, 0, .3, -.01, {...p, s: [1.06, .62, 1.06], seg: 20, r: .35}); K.cy(.29, .02, P.rojo, 0, .26, -.03, {...p, s: [1, 1, 1.2], r: .35});
  K.rb(.11, .12, .02, P.manteca, 0, .36, .2, {...p, rx: -.3, rad: .01, e: '#a07a10', ei: .2});
  if (t) for (const y of [-.01, .09]) K.rb(.22, .022, .012, '#f2f24a', 0, y, .126, {parent: t, rad: .004, e: '#d8d840', ei: .35}) }
function toalla(K, o) { const t = o.getObjectByName('torso'), c = o.getObjectByName('head'); if (t) { K.to(.09, .032, '#ffffff', 0, .16, .01, {parent: t, rx: Math.PI / 2, r: .9, s: [1.15, 1, 1]}); K.rb(.06, .12, .025, '#ffffff', .07, .09, .1, {parent: t, rad: .01}) }
  if (!c) return; const gotas = []; for (const [x, f] of [[-.14, 0], [.145, .5], [-.12, .8]]) gotas.push([K.sp(.014, K.mat('#bfe6ff', {r: .1, e: '#9fd6ff', ei: .2}), x, .17, .12, {parent: c, cast: false}), f]);
  K.tick(t => gotas.forEach(([g, f]) => { const u = (t * .45 + f) % 1; g.position.y = .19 - u * .15; g.scale.setScalar(.6 + Math.sin(u * Math.PI) * .6) })) }
const grant = (M, o) => GRANT(M, o).then(g => { lentesSol(kit(M), g); enMano(M, g, gg => portapapeles(kit(M), gg), {lado: 'left'}); return g });
const bombera = (M, o) => extra(M, INSPECTORA_BOMBEROS[0], {look: INSPECTORA_BOMBEROS[1], h: 1.55, ...o});
const rosaP = (M, o) => extra(M, MODELO_ROSA, {look: LOOK_ROSA, h: 1.48, ...o});
function portapapeles(K, g) { K.rb(.2, .27, .015, P.maderaOsc, 0, .02, .07, {parent: g, rx: -.3, rad: .01}); K.rb(.17, .22, .006, '#fffdf6', 0, .015, .08, {parent: g, rx: -.3, rad: .003}); K.rb(.08, .03, .02, P.acero, 0, .14, .07, {parent: g, rx: -.3, m: .7}) }

// ---------- efectos (deterministas) ----------
// humo que sale de un punto desde t0 (bocanadas que suben, crecen y se desvanecen)
function humo(K, {x = 0, y = 0, z = 0, t0 = 0, n = 18, alto = 2.4, color = '#5b606c', tam = .16, ritmo = .55, deriva = [.3, 0, .2], op = .6, parent} = {}) {
  const g = K.grupo(x, y, z, {parent}), ps = [];
  for (let i = 0; i < n; i++) { const mt = new K.THREE.MeshStandardMaterial({color, transparent: true, opacity: 0, depthWrite: false, roughness: 1}); const b = new K.THREE.Mesh(new K.THREE.SphereGeometry(1, 14, 10), mt); b.castShadow = false; g.add(b); ps.push([b, i / n]) }
  K.tick(t => ps.forEach(([b, f], i) => { const age = t - t0 - f / ritmo; if (age < 0) { b.visible = false; return } b.visible = true; const u = (age * ritmo) % 1;
    b.position.set(Math.sin(i * 2.1 + u * 4) * .12 + deriva[0] * u, u * alto, Math.cos(i * 1.7 + u * 3) * .1 + deriva[2] * u); b.scale.setScalar(tam * (.6 + u * 3.2));
    b.material.opacity = op * Math.sin(Math.PI * Math.min(1, u * 1.15)) * Math.min(1, age * 3) })); return g }
function chispas(K, {x = 0, y = 0, z = 0, t0 = 0, n = 22, seed = 17} = {}) {
  const r = rnd(seed), ps = []; const mt = K.mat('#ffd36b', {e: '#ffb300', ei: 3});
  for (let i = 0; i < n; i++) { const b = K.sp(.018, mt, x, y, z, {cast: false, seg: 8}); const a = r() * 6.28, el = .3 + r() * 1.1, v = 1.2 + r() * 1.8; ps.push([b, Math.cos(a) * Math.cos(el) * v, Math.sin(el) * v, Math.sin(a) * Math.cos(el) * v * .6, r() * .25]) }
  K.tick(t => ps.forEach(([b, vx, vy, vz, d]) => { const a = t - t0 - d; b.visible = a > 0 && a < .8; if (!b.visible) return; b.position.set(x + vx * a, y + vy * a - 4.9 * a * a, z + vz * a); b.scale.setScalar(1 - a / .8) })) }
// aire que tiembla (calima): planos con líneas onduladas que suben despacio
function calima(K, {x = 0, z = 3, w = 26, n = 5, alto = 1.8, dz = 2.6, op = .13, y = 0} = {}) {
  const base = K.tex(256, 256, (c, w, h) => { c.clearRect(0, 0, w, h); for (let i = 0; i < 9; i++) { const yy = (i + .5) * h / 9; c.strokeStyle = 'rgba(255,255,255,.6)'; c.lineWidth = 4; c.beginPath();
    for (let xx = 0; xx <= w; xx += 8) c.lineTo(xx, yy + Math.sin(xx / w * Math.PI * 4 + i * 1.7) * 7); c.stroke() } }, 'calima');
  const ms = []; for (let i = 0; i < n; i++) { const tx = base.clone(); tx.needsUpdate = true; tx.wrapS = tx.wrapT = K.THREE.RepeatWrapping; tx.repeat.set(4, 1.2);
    const m = new K.THREE.Mesh(new K.THREE.PlaneGeometry(w, alto), new K.THREE.MeshBasicMaterial({map: tx, transparent: true, opacity: op, depthWrite: false, color: '#fff4dc', fog: false}));
    m.position.set(x, y + alto / 2, z + i * dz); K.S.add(m); ms.push([tx, i]) }
  K.tick(t => ms.forEach(([tx, i]) => { tx.offset.y = (t * .3 + i * .17) % 1; tx.offset.x = Math.sin(t * 1.2 + i) * .015 })) }
// monedas que salen de un punto en ts[] y se van en arco
function monedasVuelan(K, {desde, hacia, ts = [], vuelo = 1.2, alto = .8, r = .05} = {}) {
  const mt = K.mat(P.dorado, {m: .7, r: .3, e: '#a86b00', ei: .25});
  const cs = ts.map(() => K.cy(r, r * .28, mt, 0, 0, 0, {seg: 20}));
  K.tick(t => cs.forEach((c, i) => { const u = (t - ts[i]) / vuelo; c.visible = u > 0 && u < 1; if (!c.visible) return; const e = 1 - Math.pow(1 - u, 2);
    c.position.set(...L3(desde, hacia, e)); c.position.y += Math.sin(Math.PI * Math.min(1, u * 1.3)) * alto; c.rotation.set(t * 5 + i, t * 2, .9); c.scale.setScalar(1 + u * .4) })); return cs }
// relámpago: un solo destello suave (sube y baja en .45 s, sin parpadeo)
function relampago(M, K, t0, amp = 1.1) { const h0 = M.hemi.intensity, s0 = M.sol.intensity;
  K.tick(t => { const d = t - t0; const f = d > 0 && d < .45 ? Math.sin(Math.PI * Math.pow(d / .45, .6)) : 0; M.hemi.intensity = h0 * (1 + f * amp); M.sol.intensity = s0 * (1 + f * amp * .8) }) }
// texto en canvas
function cartelTex(K, w, h, f) { return K.tex(w, h, f, null) }
function texto(c, s, x, y, px, col, peso = 900, fam = 'Arial') { c.font = `${peso} ${px}px ${fam}`; c.fillStyle = col; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(s, x, y) }

// ---------- el camión de EP02 (menú de tacos + aire acondicionado en el techo) ----------
// AC en el techo, cerca de la cola: coordenadas locales del camión (x -1.6, techo y 3.25)
function aireTecho(K, {parent, x = -1.6, z = -.2} = {}) { const g = K.grupo(x, 3.25, z, {parent}), p = {parent: g};
  K.rb(1.3, .5, 1.0, '#e4e8ee', 0, .25, 0, {...p, m: .3, r: .45}); K.rb(1.34, .06, 1.04, '#c3cad4', 0, .5, 0, {...p, m: .5, r: .4});
  for (let i = 0; i < 5; i++) K.bx(1.0, .025, .02, P.grisOsc, 0, .1 + i * .07, .505, p);
  const fan = K.grupo(0, .54, 0, {parent: g}); K.cy(.34, .03, P.grisOsc, 0, 0, 0, {parent: fan}); for (let i = 0; i < 3; i++) K.rb(.3, .02, .11, P.tinta, .14 * Math.cos(i * 2.094), .03, .14 * Math.sin(i * 2.094), {parent: fan, ry: -i * 2.094});
  K.to(.36, .02, P.acero, 0, .56, 0, {...p, rx: Math.PI / 2}); return {g, fan} }
// el camión del EP02 (camionEP2) con un AC con ventilador que gira, en el mismo lugar que el de ep02_n1 (local x 1.05, z -.25)
function camionEP2c(K, o = {}) { const ft = camionEP2(K, o); if (ft.ac) ft.ac.visible = false; const ac = aireTecho(K, {parent: ft.g, x: 1.05, z: -.25}); return {...ft, acF: ac} }
// plaza del food truck park (parqueEP2) con el camión de EP02
async function plaza(M, {clima = 'mediodia', radio = 16, brillo = 1, centro = [0, 0, 0], camion: oc = {}} = {}) {
  const r = await parqueEP2(M, {clima: null, camion: oc}); const K = r.K; luz(M, clima, {radio, brillo, centro});
  if (r.ft.ac) r.ft.ac.visible = false; const ac = aireTecho(K, {parent: r.ft.g, x: 1.05, z: -.25});
  return {...r, K, ac, toldo: r.ft.toldo, persiana: r.ft.persiana, marcas: {adentro: r.ft.adentro}} }
// luz de mediodía de Austin en julio: blanca, quemada, niebla cálida
function calorAustin(M) { M.skyU.a.value.set('#bcd9ee'); M.skyU.b.value.set('#fff3d6'); M.S.fog.color.set('#f6ead2'); M.S.fog.near = 25; M.S.fog.far = 140; M.R.toneMappingExposure = 1.08; M.sol.color.set('#fffaf0') }

// ---------- COMMISSARY: el galpón de ep02_n1 (galponEP2: 14 × 9, frente abierto en z = +4.5, piletas al fondo, tanques a la derecha,
// camión lila a la izquierda) + nuestro camión estacionado a la derecha, reloj de pared y desagüe con manguera
async function commissary(M, {camion = true, luces = 1} = {}) {
  const {K} = await galponEP2(M); const {THREE} = M;
  // luces de sodio del galpón (las de adentro) y sus focos, para el evento #1 (se encienden de a una)
  const L = []; M.S.traverse(o => { if (o.isPointLight && o.color.getHexString() === 'ffad4a' && o.position.z < 4.5) L.push({l: o, i0: o.intensity}) });
  const focos = []; M.S.traverse(o => { if (o.isMesh && o.material?.emissive?.getHexString() === 'ff9a2a' && o.position.z < 4.5) { o.material = o.material.clone(); focos.push([o, o.material.emissiveIntensity]) } });
  const set = f => { L.forEach((o, i) => o.l.intensity = o.i0 * (typeof f === 'function' ? f(i) : f)); focos.forEach(([m, e], i) => m.material.emissiveIntensity = e * Math.max(.05, typeof f === 'function' ? f(Math.min(i, L.length - 1)) : f)) }; set(luces);
  const reloj = PR.relojPared(K, {x: 1.8, y: 3.3, z: -4.38, r: .45, marco: P.rojo, h: 11, m: 0});
  K.rb(.75, .02, .75, '#24262e', -1.2, .03, 2.6, {rad: .01}); for (let i = 0; i < 5; i++) K.bx(.6, .02, .05, '#5b6475', -1.2, .045, 2.35 + i * .12); K.to(.55, .035, P.manteca, -1.2, .04, 2.6, {rx: Math.PI / 2});
  K.cy(.25, .45, P.manteca, 5.6, .23, 3.4, {r2: .3}); K.cy(.015, 1.2, P.maderaClara, 5.65, .9, 3.4, {rz: .2});
  let ft = null; if (camion) ft = camionEP2c(K, {x: 2.6, z: 1.9, toldo: false, abierta: false});
  return {K, ft, L, set, reloj} }

// ---------- mesa de estudio para insertos ----------
function estudio(M, {fondo = '#f6d8de', mesa = P.maderaClara, preset = 'interior'} = {}) {
  const K = kit(M); K.rb(5, .1, 3, mesa, 0, .7, 0, {rad: .03}); K.bx(12, 6, .1, fondo, 0, 2.5, -1.6, {cast: false}); K.bx(12, .1, 8, fondo, 0, .1, 0, {cast: false});
  luz(M, preset, {radio: 4}); return K }
// diorama: pedestal redondo sobre fondo liso
function pedestal(M, {fondo = '#ffe3c2', r = 2.4, preset = 'manana'} = {}) { const K = kit(M); luz(M, preset, {radio: 7});
  M.box(200, .2, 200, fondo, 0, -.1, 0, {cast: false}); K.bx(60, 30, .2, fondo, 0, 10, -14, {cast: false}); K.cy(r, .3, '#fff6ef', 0, .15, 0, {seg: 56}); K.cy(r + .06, .06, P.dorado, 0, .3, 0, {seg: 56, m: .4, r: .3});
  M.skyU.a.value.set(fondo); M.skyU.b.value.set(fondo); M.S.fog.color.set(fondo); return K }
function camionMini(K, {x = 0, y = .3, z = 0, s = .3, ry = 0, color = P.menta} = {}) { const g = K.grupo(x, y, z, {s, ry}); camionEP2c(K, {parent: g, x: 0}); return g }
// muñequito-ficha (cliente) barato para contar gente
const COLS = [P.rosaFuerte, P.azul, P.manteca, P.verde, P.lila, P.naranja, P.cielo, P.coral];
function ficha(K, x, z, i, {parent, y = .3, s = 1} = {}) { const g = K.grupo(x, y, z, {parent, s}); K.cy(.07, .2, COLS[i % COLS.length], 0, .1, 0, {parent: g, r2: .045, seg: 14}); K.sp(.06, P.piel, 0, .26, 0, {parent: g, seg: 14}); return g }

// ================================================================================== TOMAS
export const TOMAS = {
  // ===================================================== 4 · HIDDEN COST #1: THE COMMISSARY
  // el galpón de noche. v: exterior (tarjeta) | entra (el camión entra por el portón) | luces (EVENTO #1: se prenden las luces de sodio)
  //   | manguera (TÚ vacía el tanque de aguas grises) | agua (carga agua potable) | piletas (TÚ fregando) | reloj (time-lapse 90 min) | duerme (el camión guardado)
  async e2b_commissary(M, p) { const v = p.v || 'exterior', d = D(p);
    const {K, ft, set, reloj} = await commissary(M, {camion: v !== 'entra', luces: v === 'luces' ? 0 : 1});
    if (v === 'exterior') { ft.g.position.set(4.5, 0, 9); M.foco.set(0, 2.5, 0); return viaje(M, p, [-9, 3.0, 15.5], [-6, 3.8, 17], {mA: [0, 2.4, 0], mB: [.5, 2.5, 0]}) }
    if (v === 'entra') { const c = camionEP2c(K, {x: 2.4, z: 14, ry: Math.PI / 2, toldo: false, abierta: false}); K.tick(t => { c.g.position.z = lerp(12, 1.6, es(u01(t, 0, d))) });
      M.foco.set(2.4, 2, 4); return viaje(M, p, [10, 2.4, 13.5], [8.6, 2.8, 11.8], {mA: [2.4, 1.8, 7], mB: [2.2, 2.0, 2]}) }
    if (v === 'luces') { const ev = d * (p.ev ?? .3);
      // las lámparas de sodio se encienden una tras otra (rampa de .3 s, sin parpadeo)
      K.tick(t => set(i => .04 + .96 * ease(u01(t, ev + i * .35, ev + i * .35 + .3))));
      M.foco.set(0, 2, -1); return viaje(M, p, [7.2, 2.0, 8.6], [6.2, 2.8, 7.8], {mA: [-.5, 2.0, -1], mB: [0, 2.2, -1]}) }
    if (v === 'manguera') { const yo = await tu(M, {x: -2.3, y: 0, z: 3.2, ry: -.6, look: 'foodtruck', tramos: [[0, 'holding-right']]}); caraDibujada(M, yo, 'triste', {lagrimas3d: false});
      const cur = new K.THREE.CatmullRomCurve3([[.3, .45, 1.4], [-.2, .2, 2.0], [-.8, .07, 2.4], [-1.1, .1, 2.55]].map(a => new K.THREE.Vector3(...a)));
      const tubo = new K.THREE.Mesh(new K.THREE.TubeGeometry(cur, 40, .06, 10), K.mat('#e2513f', {r: .5})); tubo.castShadow = true; K.S.add(tubo);
      K.cy(.18, .5, '#6b707c', .6, .45, 1.3, {rz: Math.PI / 2}); chorro(K, {desde: [-1.1, .12, 2.55], hacia: [-1.25, .02, 2.65], n: 30}); vapor(K, {x: -1.2, y: .05, z: 2.6, n: 5, alto: .5, tam: .1});
      M.foco.set(-1.2, .6, 2.6); return viaje(M, p, [-5.4, 1.9, 7.6], [-4.8, 1.7, 6.9], {mA: [-1.1, .75, 2.4], mB: [-1.0, .8, 2.4]}) }
    if (v === 'piletas') { const yo = await tu(M, {x: -2.9, y: 0, z: -3.3, ry: Math.PI - 1.0, look: 'foodtruck', tramos: [[0, 'interact-right']]}); caraDibujada(M, yo, 'triste', {lagrimas3d: false});
      for (let i = 0; i < 5; i++) K.rb(.5, .06, .32, P.acero, -1.4, .99 + i * .065, -4.0, {m: .7, r: .3});
      vapor(K, {x: -2.9, y: .95, z: -4.0, n: 7, alto: 1.1, tam: .13}); vapor(K, {x: -4.5, y: .95, z: -4.0, n: 5, alto: .9, tam: .11});
      const r = rnd(5); for (let i = 0; i < 18; i++) K.sp(.03 + r() * .03, K.mat('#ffffff', {r: .2, op: .85}), -2.9 + (r() - .5) * .6, .96 + r() * .04, -4.0 + (r() - .5) * .3, {cast: false});
      M.foco.set(-2.9, 1.2, -3.4); return viaje(M, p, [1.0, 1.9, -2.5], [.6, 1.8, -2.8], {mA: [-3.0, 1.0, -3.8], mB: [-3.0, 1.05, -3.8]}) }
    if (v === 'reloj') { K.tick(t => { const mins = 90 * u01(t, d * .05, d * .95); reloj.hora(11 + Math.floor(mins / 60), mins % 60) });
      M.foco.set(1.8, 3.3, -4.38); return viaje(M, p, [1.3, 2.9, -1.4], [1.5, 3.1, -2.2], {mA: [1.8, 3.25, -4.38], mB: [1.8, 3.3, -4.38]}) }
    // duerme: el camión guardado; las luces bajan de a una (rampas, sin parpadeo); grúa que sube
    K.tick(t => set(i => 1 - .55 * ease(u01(t, d * (.35 + i * .12), d * (.35 + i * .12) + .4))));
    M.foco.set(2.6, 1.6, 1.9); return viaje(M, p, [7.2, 1.5, 9.5], [6.2, 4.4, 10.8], {mA: [2.4, 1.6, 1.9], mB: [2.0, 1.3, 1.5]}) },

  // primer plano de TÚ. set: commissary | parque | rally | casa. expr: triste | shock | feliz | wow | canchera. prop: telefono
  async e2b_tu_cu(M, p) { const set = p.set || 'commissary', K = kit(M); let pos, mira, yo, foco;
    if (set === 'commissary') { await commissary(M); yo = await tu(M, {x: 5.0, y: 0, z: 3.7, ry: .35, look: 'foodtruck', tramos: [[0, p.anim || 'idle']]});
      pos = [[6.15, 1.2, 7.25], [6.0, 1.18, 6.9]]; mira = [5.0, .62, 3.7] }
    else if (set === 'rally') { await rallySet(M); yo = await tu(M, {x: -1.0, y: .8, z: .25, ry: 0, look: 'foodtruck', tramos: [[0, p.anim || 'idle']]}); pos = [[-.4, 1.88, 3.95], [-.5, 1.86, 3.65]]; mira = [-1.0, 1.62, .25] }
    else if (set === 'casa') { await cocinaNoche(M); yo = await tu(M, {x: -.82, y: .3, z: 0, ry: Math.PI / 2, look: 'casa', tramos: [[0, 'sit']]}); pos = [[1.55, 1.3, 1.15], [1.35, 1.27, .95]]; mira = [-.82, .95, 0] }
    else { const pl = await plaza(M, {clima: p.clima || 'atardecer'}); if (p.calor) calorAustin(M); yo = await tu(M, {x: -1.0, y: .8, z: .25, ry: 0, look: 'foodtruck', tramos: [[0, p.anim || 'idle']]});
      pos = [[-.35, 1.88, 3.95], [-.45, 1.86, 3.65]]; mira = [-1.0, 1.62, .25] }
    if (p.expr !== 'ninguna') caraDibujada(M, yo, p.expr || 'triste', {lagrimas3d: false});
    if (p.prop === 'telefono') enMano(M, yo, g => { K.rb(.09, .17, .015, P.tinta, 0, .03, .07, {parent: g, rx: -.6, rad: .012}); K.panel(.075, .14, texBanco(K, p.saldo || '$29,608', p.rojo), 0, .03, .079, {parent: g, rx: -.6, ei: .9}) });
    M.foco.set(...mira); return viaje(M, p, pos[0], pos[1], {mA: mira, mB: [mira[0], mira[1] + .02, mira[2]]}) },

  // "Your truck can't legally sleep in your driveway": la casa de noche, el camión en la entrada y un cartel de prohibido que salta
  async e2b_entrada_casa(M, p) { const K = kit(M), d = D(p); luz(M, 'noche', {radio: 14});
    K.bx(70, .2, 50, '#4f6b4c', 0, -.1, 0, {cast: false}); K.bx(70, .06, 6, '#34373f', 0, .03, 7.5, {cast: false}); K.bx(70, .08, 2, '#c9c2b4', 0, .04, 3.6, {cast: false});
    K.rb(7, 3.2, 5.5, '#f1d6ae', -3.6, 1.6, -4); const techo = K.cy(3.3, 7.4, '#b8574a', -3.6, 3.9, -4, {seg: 3, rz: Math.PI / 2, s: [1, 1, .9]}); techo.rotation.x = Math.PI / 2 * 0; techo.rotation.set(Math.PI / 6, 0, Math.PI / 2);
    for (const x of [-5.6, -1.6]) { K.rb(1.1, 1.0, .1, K.mat('#ffd98a', {e: '#ffb54a', ei: 1.2}), x, 1.8, -1.22); K.rb(1.2, .08, .14, P.blanco, x, 1.28, -1.2) }
    K.rb(1.0, 2.1, .1, P.maderaOsc, -3.6, 1.05, -1.22); K.rb(3.4, .06, 7, '#a8adb5', 2.6, .06, -1.5, {cast: false});
    camionEP2c(K, {x: 2.6, z: -2.4, ry: Math.PI / 2, toldo: false, abierta: false});
    for (const [x, z] of [[-9, -2], [8, -6], [-11, 4]]) await M.put('tree_oak', {x, z, h: 5});
    const l = new K.THREE.PointLight('#ffc070', 9, 10, 1.5); l.position.set(-3.6, 2.6, 0); K.S.add(l);
    // cartel de prohibido (círculo rojo con barra) que salta sobre el camión
    const no = K.grupo(2.6, 4.9, .2); K.panel(1.8, 1.8, cartelTex(K, 512, 512, (c, w) => { c.strokeStyle = '#e4513f'; c.lineWidth = 56; c.beginPath(); c.arc(w / 2, w / 2, w * .4, 0, 7); c.stroke(); c.beginPath(); c.moveTo(w * .22, w * .22); c.lineTo(w * .78, w * .78); c.stroke() }), 0, 0, 0, {parent: no, ei: 1.1, alpha: true});
    const tg = d * (p.ev ?? .3); K.tick(t => { const s = E2(u01(t, tg, tg + .45)); no.scale.setScalar(Math.max(.001, s)); no.visible = t > tg });
    M.foco.set(2.6, 2.4, -2); return viaje(M, p, [10.5, 3.0, 10.5], [8.8, 3.3, 9.0], {mA: [1.6, 2.6, -2], mB: [1.8, 2.9, -2]}) },

  // insertos de facturas. v: deposito ($2,000 up front, con tilde verde) | mensual (la factura del commissary −$1,000/mes cae sobre las demás)
  async e2b_factura(M, p) { const v = p.v || 'mensual', d = D(p); const K = estudio(M, {fondo: v === 'deposito' ? '#e4f2e8' : '#2b3150', mesa: P.madera, preset: v === 'deposito' ? 'interior' : 'interiorNoche'});
    if (v === 'deposito') { PR.papel(K, {x: 0, y: .75, z: 0, w: .42, h: .56, ry: .12, tex: T.factura(K, '$2,000')});
      const marca = K.panel(.24, .24, cartelTex(K, 256, 256, (c, w) => { c.strokeStyle = 'rgba(47,174,116,.95)'; c.lineWidth = 18; c.beginPath(); c.arc(w / 2, w / 2, w * .42, 0, 7); c.stroke(); c.lineWidth = 28; c.beginPath(); c.moveTo(70, 132); c.lineTo(112, 176); c.lineTo(190, 86); c.stroke() }), .1, .757, .12, {rx: -Math.PI / 2, ei: .4, alpha: true});
      const se = K.grupo(.1, 1.05, .12); K.cy(.08, .05, P.verde, 0, 0, 0, {parent: se}); K.cy(.03, .16, P.maderaOsc, 0, .1, 0, {parent: se}); K.sp(.05, P.maderaOsc, 0, .2, 0, {parent: se});
      const tg = d * .3; K.tick(t => { const x = t - tg; se.position.y = x < 0 ? 1.05 : x < .15 ? 1.05 - x / .15 * .27 : x < .45 ? .78 : .78 + (x - .45) * .5; marca.visible = x > .12 });
      PR.boligrafo(K, {x: -.3, y: .76, z: .2}); PR.calculadora(K, {x: .45, y: .75, z: -.25, ry: -.3, cifra: '2,000'});
      M.foco.set(0, .76, 0); return viaje(M, p, [.35, 1.9, 1.25], [.2, 1.7, .85], {mA: [0, .75, 0], mB: [.02, .75, .02]}) }
    const r = rnd(4), montos = ['$3,359', '$1,000', '$700', '$400', '$300', '$200'];
    montos.forEach((m, i) => PR.papel(K, {x: -.55 + (i % 3) * .42 + (r() - .5) * .05, y: .752 + i * .002, z: -.2 + Math.floor(i / 3) * .42, w: .3, h: .4, ry: (r() - .5) * .5, tex: T.factura(K, m)}));
    const nueva = K.grupo(.22, .77, .05, {ry: -.18}); K.panel(.42, .56, T.factura(K, '$1,000'), 0, 0, 0, {parent: nueva, rx: -Math.PI / 2, ei: .25}); K.bx(.46, .004, .6, P.rojo, 0, -.004, 0, {parent: nueva, e: P.rojo, ei: .5});
    const tg = d * (p.ev ?? .2); K.tick(t => { nueva.position.y = .77 + cae(t, tg, {alto: .55, dur: .8}); nueva.visible = t >= tg; nueva.rotation.z = (1 - u01(t, tg, tg + .8)) * .25 });
    const lp = new K.THREE.PointLight('#ffd9a0', 2.2, 3, 1.4); lp.position.set(0, 1.9, .3); K.S.add(lp);
    M.foco.set(0, .76, 0); return viaje(M, p, [-.4, 2.0, 1.4], [-.15, 1.75, 1.05], {mA: [0, .75, -.05], mB: [.1, .76, 0]}) },

  // dioramas sobre pedestal. modo: fijos (torre de gastos; cae el commissary) | clientes37 (37 fichas aparecen frente al camión)
  //   | cuarto ($12,000 llenan el 27% de un tubo de $45,000) | clientes56 (56 → 45: 11 fichas se van) | calor (un sol gigante derrite las pilas de billetes)
  async e2b_diorama(M, p) { const modo = p.modo || 'clientes37', d = D(p);
    if (modo === 'fijos') { const K = pedestal(M, {fondo: '#e7e1f5', preset: 'manana'});
      const items = [['persona', 3359, P.azul], ['ubicacion', 1000, P.verde], ['rayo', 700, P.naranja], ['check', 400, P.cielo], ['llave', 300, P.lila], ['telefono', 200, P.coral], ['gota', 1000, P.rojo]];
      let y = .3; const bloques = items.map(([ic, v, c], i) => { const h = v / 2000, g = K.grupo(.2, y, 0); K.rb(1.6, h - .02, 1.1, c, 0, h / 2, 0, {parent: g, rad: .04});
        const s = Math.min(h * .8, .5); K.panel(s, s, T.icono(K, ic, {fondo: '#fff6ef'}), -.45, h / 2, .56, {parent: g, ei: .4, alpha: true}); K.panel(Math.min(.85, s * 2.4), s * .55, T.numero(K, '$' + v.toLocaleString('en-US'), {col: '#ffffff', w: 384, h: 128}), .3, h / 2, .56, {parent: g, ei: .6, alpha: true});
        const r = [g, y]; y += h; return r });
      const tg = d * (p.ev ?? .25); const [gc, yc] = bloques[6]; K.tick(t => { gc.position.y = yc + cae(t, tg, {alto: .8, dur: .85}); gc.visible = t >= tg });
      camionMini(K, {x: -1.4, z: .5, s: .26, ry: .5});
      M.foco.set(0, 1.8, 0); return viaje(M, p, [4.8, 2.4, 10.2], [3.4, 2.9, 9.6], {mA: [0, 1.9, 0], mB: [0, 2.1, 0]}) }
    if (modo === 'cuarto') { const K = pedestal(M, {fondo: '#dff0e6', preset: 'manana'}); camionMini(K, {x: -1.1, z: .1, s: .36, ry: .45});
      const H = 2.4, tubo = K.grupo(1.1, .3, 0); K.cy(.48, H, K.vidrio(.18), 0, H / 2, 0, {parent: tubo, open: true, seg: 40}); K.cy(.52, .08, P.tinta, 0, 0, 0, {parent: tubo, seg: 40}); K.cy(.52, .06, P.tinta, 0, H, 0, {parent: tubo, seg: 40});
      K.panel(1.1, .36, T.numero(K, '$45,000', {col: P.tinta, fondo: '#fff6ef', w: 384, h: 128}), 0, H + .35, 0, {parent: tubo, ei: .5});
      const hm = H * .27 / 12, mt = K.mat(P.dorado, {m: .6, r: .3, e: '#a86b00', ei: .2}); const ds = [];
      for (let i = 0; i < 12; i++) { const c = K.cy(.44, hm * .92, mt, 0, hm * (i + .5), 0, {parent: tubo, seg: 36}); ds.push(c) }
      const mk = K.grupo(0, H * .27, 0, {parent: tubo}); K.to(.5, .02, P.rojo, 0, 0, 0, {parent: mk, rx: Math.PI / 2, e: P.rojo, ei: .4}); const pct = K.panel(.7, .3, T.numero(K, '27%', {col: '#ffffff', fondo: P.rojo, w: 256, h: 110}), .95, 0, .1, {parent: mk, ei: .6});
      K.tick(t => { ds.forEach((c, i) => { const t0 = d * (.08 + i * .045); c.visible = t >= t0; c.position.y = hm * (i + .5) + cae(t, t0, {alto: .35, dur: .7}) }); const tp = d * .66; pct.visible = t > tp; pct.scale.setScalar(Math.max(.001, E2(u01(t, tp, tp + .4)))) });
      M.foco.set(0, 1.3, 0); return viaje(M, p, [-.6, 2.2, 9.2], [.4, 2.4, 8.4], {mA: [.1, 1.6, 0], mB: [.4, 1.5, 0]}) }
    if (modo === 'calor') { const K = pedestal(M, {fondo: '#ffe0b8', preset: 'mediodia'}); const sol = K.grupo(0, 4.3, -1.2);
      K.sp(.8, K.mat('#ffd34a', {e: '#ffb300', ei: 1.4}), 0, 0, 0, {parent: sol, cast: false}); for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; K.co(.12, .45, K.mat('#ffd34a', {e: '#ffb300', ei: 1.2}), Math.cos(a) * 1.1, Math.sin(a) * 1.1, 0, {parent: sol, rz: a - Math.PI / 2, cast: false}) }
      const pilas = []; for (let i = 0; i < 6; i++) { const g = PR.pilaBilletes(K, {x: -1.3 + (i % 3) * 1.3, y: .3, z: -.5 + Math.floor(i / 3) * 1.0, alto: .7, w: .7, d: .34, ry: (i - 2.5) * .15}); pilas.push(g) }
      calima(K, {x: 0, z: -.8, w: 5, n: 3, alto: 1.6, dz: .9, op: .16, y: .3});
      K.tick(t => { sol.rotation.z = t * .25; pilas.forEach((g, i) => g.scale.y = Math.max(.08, 1 - .7 * es(u01(t, d * (.1 + i * .04), d * .9)))) });
      M.foco.set(0, .8, 0); return viaje(M, p, [0, 2.2, 10.5], [.6, 2.4, 9.6], {mA: [0, 2.1, -.4], mB: [0, 2.2, -.4]}) }
    if (modo === 'clientes56') { const K = pedestal(M, {fondo: '#ffe9c9', preset: 'manana'}); camionMini(K, {x: 0, z: -1.5, s: .28}); const fs = [];
      for (let i = 0; i < 56; i++) { const x = -1.6 + (i % 8) * .46, z = -.6 + Math.floor(i / 8) * .33; fs.push([ficha(K, x, z, i), x, z]) }
      const tg = d * (p.ev ?? .35); K.tick(t => fs.forEach(([g, x, z], i) => { if (i < 45) return; const u = es(u01(t, tg + (i - 45) * .06, tg + (i - 45) * .06 + 1.1)); g.position.x = x + u * 4.5; g.position.y = .3 - u * .25; g.visible = u < .98; g.rotation.z = -u * .4 }));
      M.foco.set(0, .5, 0); return viaje(M, p, [0, 3.0, 5.6], [.4, 2.6, 5.0], {mA: [0, .45, -.2], mB: [.2, .45, -.1]}) }
    // clientes37
    const K = pedestal(M, {fondo: '#ffe3c2', preset: 'manana'}); camionMini(K, {x: -.6, z: -1.1, s: .32, ry: .2}); const fs = [];
    for (let i = 0; i < 37; i++) { const row = i % 2, k = Math.floor(i / 2), a = -2.5 + k * .16; const rr = 1.35 + row * .45; const g = ficha(K, Math.cos(a) * rr * 1.05 + .6, Math.sin(a) * rr * -.75 + .7, i); fs.push(g) }
    const n37 = K.grupo(1.3, 1.7, -.6); K.panel(1.2, .6, T.numero(K, '37', {col: '#ffffff', fondo: P.verdeOsc, w: 256, h: 128}), 0, 0, 0, {parent: n37, ei: .6});
    K.tick(t => { fs.forEach((g, i) => { const t0 = d * (.05 + i * .018); g.visible = t >= t0; g.scale.setScalar(Math.max(.001, E2(u01(t, t0, t0 + .3)))) }); const tn = d * .78; n37.visible = t > tn; n37.scale.setScalar(Math.max(.001, E2(u01(t, tn, tn + .4)))) });
    M.foco.set(0, .6, 0); return viaje(M, p, [3.6, 3.0, 6.2], [2.6, 2.6, 5.6], {mA: [.3, .7, -.2], mB: [.2, .7, -.1]}) },

  // "driving": el camión de noche por la ruta hasta el commissary (la cámara acompaña)
  async e2b_ruta(M, p) { const K = kit(M), d = D(p); luz(M, 'noche', {radio: 30});
    K.bx(200, .2, 60, '#3d4a3c', 0, -.1, 0, {cast: false}); K.bx(200, .06, 7, '#2c2f36', 0, .03, 0, {cast: false}); for (let i = 0; i < 40; i++) K.bx(2, .02, .14, '#e8e2cc', -80 + i * 5, .065, 0, {cast: false});
    for (let i = 0; i < 12; i++) { const x = -30 + i * 9; K.cy(.07, 5, P.grisOsc, x, 2.5, -4.2); K.rb(.8, .1, .25, P.grisOsc, x, 5, -3.8); K.sp(.13, K.mat('#ffd9a0', {e: '#ffb050', ei: 2.5}), x, 4.9, -3.5, {cast: false}); if (i % 2 === 0) { const l = new K.THREE.PointLight('#ffc070', 12, 12, 1.5); l.position.set(x, 4.6, -3.3); K.S.add(l) } }
    const r = rnd(12); for (let i = 0; i < 26; i++) { const h = 6 + r() * 16, x = -60 + i * 5 + r() * 2; K.bx(4, h, 4, '#2a3048', x, h / 2, -28 - r() * 10); for (let k = 0; k < 4; k++) K.bx(.6, .4, .05, K.mat('#ffd98a', {e: '#ffb54a', ei: 1.5}), x - 1 + (k % 2) * 2, 2 + r() * (h - 3), -25.9 - r() * .1 * 0, {cast: false}) }
    const ft = camionEP2c(K, {x: -12, z: 1.2, toldo: false, abierta: false});
    const fx = t => -12 + 6.5 * t; K.tick(t => ft.g.position.x = fx(t));
    const hl = new K.THREE.SpotLight('#fff1c9', 30, 18, .5, .6, 1.2); K.S.add(hl); K.S.add(hl.target);
    K.tick(t => { hl.position.set(fx(t) + 4.1, 1.0, 1.2); hl.target.position.set(fx(t) + 12, 0, 1.2) });
    M.foco.set(0, 1.5, 1); return {dur: d, camara(t) { const x = fx(t), u = es(u01(t, 0, d)); M.cam.position.set(x + lerp(-6, 2, u), lerp(2.2, 2.8, u), 12.5); M.cam.lookAt(x + 1.2, 1.5, 1.2) }} },

  // ===================================================== la plaza (set_foodtruck) con variantes
  // v: mayo | grant_llega | grant_habla | sabado | junio | fila_calor | cierra (se baja el toldo sobre la ventanilla) | cerrado | rojo
  //    | septiembre | septiembre_fila | farola | farola_cerca
  async e2b_parque(M, p) { const v = p.v || 'mayo', d = D(p);
    const clima = {mayo: 'atardecer', grant_llega: 'manana', grant_habla: 'manana', sabado: 'manana', junio: 'atardecer', fila_calor: 'mediodia', cierra: 'mediodia', cerrado: 'mediodia', rojo: 'atardecer', septiembre: 'atardecer', septiembre_fila: 'atardecer', farola: 'noche', farola_cerca: 'noche'}[v] || 'manana';
    const pl = await plaza(M, {clima, radio: 16}); const {K, marcas: m, toldo, persiana} = pl;
    if (['fila_calor', 'cierra', 'cerrado'].includes(v)) { calorAustin(M); calima(K, {z: 3.5}) }
    if (v === 'rojo') { M.skyU.a.value.set('#5d4a8a'); M.skyU.b.value.set('#ff7a5a'); M.R.toneMappingExposure = .9 }
    const adentro = !['cerrado', 'farola', 'farola_cerca'].includes(v);
    const yo = adentro ? await tu(M, {...m.adentro, ry: 0, look: 'foodtruck', tramos: [[0, v === 'cierra' ? 'emote-no' : 'interact-right']]}) : null;
    if (yo) caraDibujada(M, yo, {mayo: 'feliz', sabado: 'feliz', septiembre_fila: 'feliz', junio: 'feliz', cierra: 'shock', rojo: 'triste', fila_calor: 'feliz'}[v] || 'feliz', {lagrimas3d: false});
    const excl = ['mini_male_e', 'mini_female_c'];
    const fila = (n, a) => gente(M, [[-1.3, 2.3, Math.PI], [-2.0, 3.1, Math.PI * .92], [-2.8, 3.9, Math.PI * .85], [-3.7, 4.6, Math.PI * .8], [-4.7, 5.2, Math.PI * .78], [-5.7, 5.8, Math.PI * .75], [-6.7, 6.3, Math.PI * .75], [-7.6, 6.8, Math.PI * .75]].slice(0, n).map(q => a ? [...q, a] : q), {excl});
    if (v === 'mayo') { await fila(6); M.foco.set(-1, 1.6, 1); return viaje(M, p, [7.0, 2.6, 12.5], [5.2, 3.0, 11.8], {mA: [-2, 1.6, 1.5], mB: [-1.6, 1.8, 1]}) }
    if (v === 'sabado') { await fila(5); M.foco.set(-1, 1.6, 1); return viaje(M, p, [-8.5, 2.2, 10.5], [-6.5, 2.6, 11.5], {mA: [-1.5, 1.6, 1.5], mB: [-1, 1.7, 1]}) }
    if (v === 'junio') { await fila(3); M.foco.set(-1, 1.6, 1); return viaje(M, p, [4, 1.6, 14], [2.5, 4.8, 16], {mA: [-1, 1.8, 0], mB: [-1, 2.2, 0]}) }
    if (v === 'grant_llega') { await fila(1); await grant(M, {x: 5.5, y: 0, z: 2.6, ry: -Math.PI / 2, tramos: [[0, 'walk'], [d * .72, 'idle']], upd: (t, o) => { const u = u01(t, 0, d * .72); o.position.x = lerp(5.5, .4, u); o.rotation.y = -Math.PI / 2 - 1.1 * u01(t, d * .55, d * .75) }});
      M.foco.set(.5, 1.5, 2); return viaje(M, p, [3.4, 1.9, 10.5], [2.2, 1.9, 9.6], {mA: [.8, 1.4, 1.8], mB: [-.2, 1.5, 1.6]}) }
    if (v === 'grant_habla') { await grant(M, {x: .3, y: 0, z: 2.3, ry: -.55 + Math.PI * 0 + .25, tramos: [[0, 'interact-left'], [d * .45, 'emote-yes'], [d * .8, 'idle']]});
      M.foco.set(.3, 1.3, 2.3); return viaje(M, p, [1.65, 1.3, 5.7], [1.5, 1.28, 5.4], {mA: [.25, .8, 2.3], mB: [.28, .82, 2.3]}) }
    // QA v2 (toma 115): la cámara miraba a lo largo de la fila y las cabezas se fundían; ahora la ve de costado (perpendicular a la fila)
    if (v === 'fila_calor') { await fila(8); M.foco.set(-3.4, 1.4, 4); return viaje(M, p, [.2, 1.4, 11.6], [1.0, 1.7, 11.0], {mA: [-3.8, 1.3, 4.2], mB: [-3.2, 1.45, 3.8]}) }
    if (v === 'cierra') { await fila(4, 'emote-no'); const tg = d * (p.ev ?? .3); K.tick(t => { const u = u01(t, tg, tg + 1.1); persiana.abrir(1 - ease(u)); toldo.abrir(1 - ease(u01(t, tg + .6, tg + 1.6))) });
      M.foco.set(-1, 1.7, 1); return viaje(M, p, [2.6, 2.0, 7.8], [2.1, 2.0, 7.0], {mA: [-1, 1.8, 1], mB: [-1, 1.75, 1]}) }
    if (v === 'cerrado') { persiana.abrir(0); toldo.abrir(0); K.rb(.9, .5, .04, P.rojo, -1.0, 1.25, 1.62, {rx: .05}); K.panel(.84, .44, cartelTex(K, 384, 200, (c, w, h) => { c.fillStyle = '#e4513f'; c.fillRect(0, 0, w, h); texto(c, 'CLOSED', w / 2, h / 2 + 4, 96, '#fff6ef') }), -1.0, 1.25, 1.645, {ei: .5});
      M.foco.set(-1, 1.4, 1.5); return viaje(M, p, [-4.5, 1.6, 7.2], [-3.4, 1.5, 6.4], {mA: [-.8, 1.5, 1.2], mB: [-1, 1.4, 1.3]}) }
    if (v === 'rojo') { M.foco.set(-1, 1.5, 0); return viaje(M, p, [-6, 3.2, 12], [-4.6, 2.4, 10.5], {mA: [-1, 1.8, 0], mB: [-1, 1.6, 0]}) }
    if (v === 'septiembre' || v === 'septiembre_fila') { const n = v === 'septiembre' ? 3 : 5; await fila(n);
      // septiembre: dos clientes más llegan caminando (la fila vuelve de a poco)
      if (v === 'septiembre') await Promise.all([0, 1].map(i => extra(M, cliente(i + 4, excl), {x: -9 - i * 1.4, y: 0, z: 6.5 + i * .4, ry: Math.PI / 2 - .3, tramos: [[0, 'walk']], upd: (t, o) => { const u = u01(t, 0, d); o.position.x = lerp(-9 - i * 1.4, -5.6 - i * 1.1, u); o.position.z = lerp(6.5 + i * .4, 5.6 + i * .5, u) }})));
      M.foco.set(-1.5, 1.5, 2); return v === 'septiembre' ? viaje(M, p, [-12, 2.8, 14], [-10, 2.4, 13], {mA: [-3, 1.5, 3], mB: [-2.4, 1.6, 2.4]}) : viaje(M, p, [2.6, 2.5, 7.6], [2.0, 2.5, 6.9], {mA: [-1.2, 1.6, 1.2], mB: [-1.1, 1.65, 1]}) }
    // farola: el camión solo de noche bajo una farola
    persiana.abrir(0); toldo.abrir(0); K.cy(.09, 5.6, P.grisOsc, 2.8, 2.8, 3.2); K.rb(1.1, .14, .3, P.grisOsc, 2.3, 5.55, 3.2); K.sp(.16, K.mat('#ffe2b0', {e: '#ffb050', ei: 3}), 1.85, 5.42, 3.2, {cast: false});
    const lf = new K.THREE.SpotLight('#ffcf8a', 60, 16, .75, .6, 1.3); lf.position.set(1.85, 5.3, 3.2); lf.target.position.set(.4, 0, 1.4); lf.castShadow = true; K.S.add(lf); K.S.add(lf.target);
    const cono = new K.THREE.Mesh(new K.THREE.ConeGeometry(1.9, 5, 28, 1, true), new K.THREE.MeshBasicMaterial({color: '#ffd38a', transparent: true, opacity: .06, depthWrite: false, side: K.THREE.DoubleSide})); cono.position.set(1.85, 2.8, 3.2); K.S.add(cono);
    if (v === 'farola_cerca') { M.foco.set(0, 2, 1); return viaje(M, p, [5.5, 1.5, 7.5], [4.8, 1.6, 6.8], {mA: [-.2, 1.9, .5], mB: [-.4, 1.9, .5]}) }
    M.foco.set(0, 2, 1); return viaje(M, p, [9, 2.0, 13], [7.5, 2.4, 11.5], {mA: [0, 2.2, 0], mB: [-.3, 2.2, 0]}) },

  // ===================================================== el rally bajo tormenta
  // v: ancho | toldo (agua que chorrea del toldo) | grant_carpa (Grant contando bajo su carpa) | tu (primer plano, mirando la lluvia)
  async e2b_rally(M, p) { const v = p.v || 'ancho', d = D(p); const {K} = await rallySet(M);
    const yo = await tu(M, {x: -1.0, y: .8, z: .1, ry: 0, look: 'foodtruck', tramos: [[0, v === 'tu' ? 'idle' : 'interact-right']]}); caraDibujada(M, yo, 'triste', {lagrimas3d: false});
    if (p.rayo !== undefined) relampago(M, K, d * p.rayo);
    if (v === 'ancho') { await gente(M, [[-1.3, 2.6, Math.PI], [3.5, 5.5, Math.PI * .8, 'walk']], {excl: ['mini_male_e', 'mini_female_c']}).then(gs => gs.forEach(g => paraguas(M, g)));
      M.foco.set(0, 1.8, 0); return viaje(M, p, [-6, 4.8, 15], [-3.5, 4.0, 13], {mA: [0, 1.8, 0], mB: [.5, 1.9, 0]}) }
    if (v === 'toldo') { const r = rnd(3), gs = []; for (let i = 0; i < 14; i++) gs.push([K.sp(.035, K.mat('#cfeaff', {e: '#9fd6ff', ei: .3, op: .8}), -2.1 + i * .17, 0, 2.05, {cast: false}), r()]);
      K.tick(t => gs.forEach(([g, f]) => { const u = (t * 1.6 + f) % 1; g.position.y = 2.25 - u * 2.2; g.scale.set(1, 1.6, 1) }));
      M.foco.set(-1, 1.9, 1.6); return viaje(M, p, [1.6, 2.2, 5.6], [1.2, 2.1, 5.1], {mA: [-1.0, 1.9, 1.2], mB: [-1.1, 1.85, 1.1]}) }
    if (v === 'grant_carpa') { const g = await grant(M, {x: 6.3, y: 0, z: 6.1, ry: -.9, tramos: [[0, 'interact-right']]});
      PR.pilaBilletes(K, {x: 5.95, y: .76, z: 5.5, alto: .08, ry: .3}); K.rb(.4, .2, .28, P.grisOsc, 6.4, .86, 5.4, {m: .5});
      M.foco.set(6.2, 1.3, 5.8); return viaje(M, p, [3.4, 1.7, 9.2], [3.8, 1.75, 8.6], {mA: [6.0, 1.15, 5.6], mB: [6.1, 1.15, 5.6]}) }
    M.foco.set(-1.0, 1.9, .2); return viaje(M, p, [-.45, 1.88, 3.95], [-.55, 1.86, 3.65], {mA: [-1.0, 1.6, .1], mB: [-1.0, 1.62, .1]}) },

  // ===================================================== el calor de Austin (julio, mediodía)
  // v: plaza | termometro (EVENTO #2: el termómetro sube a 104°F) | calendario (días ≥ 100°: 29 → 44) | asfalto | vacia | vacia_ventana | agosto
  async e2b_calor(M, p) { const v = p.v || 'plaza', d = D(p);
    if (v === 'calendario') { const K = estudio(M, {fondo: '#ffe0b0', mesa: P.madera, preset: 'mediodia'}); calorAustin(M);
      const tab = K.grupo(0, 1.95, -1.5); K.rb(3.4, 2.1, .06, '#c98d5a', 0, 0, 0, {parent: tab}); const r = rnd(9), soles = [];
      K.panel(3.2, 1.9, cartelTex(K, 1280, 760, (c, w, h) => { c.fillStyle = '#fffdf6'; c.fillRect(0, 0, w, h); const meses = 'JFMAMJJASOND';
        for (let m = 0; m < 12; m++) { const x0 = 30 + (m % 6) * 205, y0 = 30 + Math.floor(m / 6) * 360; c.fillStyle = m >= 5 && m <= 8 ? '#ffd9a0' : '#eef1f5'; c.fillRect(x0, y0, 190, 340); texto(c, meses[m], x0 + 95, y0 + 32, 40, '#2b2f3d');
          for (let k = 0; k < 30; k++) { c.fillStyle = '#c9ced6'; c.fillRect(x0 + 12 + (k % 6) * 29, y0 + 70 + Math.floor(k / 6) * 52, 22, 36) } } }), 0, 0, .04, {parent: tab, ei: .35});
      // los días de calor: junio a septiembre (columnas 5-8)
      for (let i = 0; i < 44; i++) { const m = [6, 7, 5, 8][i % 4], k = (i * 7 + Math.floor(i / 4) * 3) % 30; const x0 = 30 + (m % 6) * 205, y0 = 30 + Math.floor(m / 6) * 360;
        const px = x0 + 12 + (k % 6) * 29 + 11, py = y0 + 70 + Math.floor(k / 6) * 52 + 18; const s = K.sp(.045, K.mat(i < 29 ? '#ffb300' : '#e4513f', {e: i < 29 ? '#ff9a00' : '#c0392b', ei: .6}), px / 1280 * 3.2 - 1.6, .95 - py / 760 * 1.9, .09, {parent: tab, s: [1, 1, .35], cast: false}); soles.push(s) }
      const hasta = p.hasta ?? 44, desde = p.desde ?? 0; K.tick(t => soles.forEach((s, i) => { const t0 = d * .08 + (i - desde) * (d * .75 / Math.max(1, hasta - desde)); const on = i < desde || (i < hasta && t >= t0); s.visible = on; if (on) s.scale.set(...[1, 1, .35].map(z => z * (i < desde ? 1 : E2(u01(t, t0, t0 + .3))))) }));
      M.foco.set(0, 1.95, -1.5); return viaje(M, p, [-.6, 2.0, 3.4], [.5, 2.1, 3.0], {mA: [0, 1.95, -1.5], mB: [.2, 1.95, -1.5]}) }
    const pl = await plaza(M, {clima: v === 'agosto' ? 'atardecer' : 'mediodia', radio: 18, brillo: v === 'agosto' ? 1 : 1.12}); const {K, marcas: m} = pl;
    if (v !== 'agosto') calorAustin(M); calima(K, {z: 2.8, op: v === 'asfalto' ? .2 : .13});
    const yo = await tu(M, {...m.adentro, x: m.adentro.x + (v === 'vacia_ventana' ? .85 : 0), ry: v === 'vacia_ventana' ? -.3 : 0, look: 'foodtruck', tramos: [[0, v === 'vacia_ventana' ? 'idle' : 'interact-right']]}); caraDibujada(M, yo, 'triste', {lagrimas3d: false});
    // termómetro de calle (aparece en todas las variantes de mediodía)
    const tg = K.grupo(3.4, 0, 3.4, {ry: -.35}); K.cy(.07, 3.2, P.grisOsc, 0, 1.6, 0, {parent: tg}); K.rb(.62, 2.0, .12, '#fff6ef', 0, 2.6, .06, {parent: tg, rad: .06});
    K.cy(.06, 1.5, K.vidrio(.3), 0, 2.7, .15, {parent: tg, open: true}); K.sp(.13, K.mat(P.rojo, {e: P.rojo, ei: .4}), 0, 1.85, .15, {parent: tg});
    for (let i = 0; i < 9; i++) K.bx(.14, .015, .01, P.tinta, -.17, 2.0 + i * .16, .13, {parent: tg});
    const col = K.cy(.04, 1, K.mat(P.rojo, {e: P.rojo, ei: .5}), 0, 0, .15, {parent: tg}); col.geometry.translate(0, .5, 0); col.position.y = 1.9;
    const lect = K.grupo(0, 3.85, .1, {parent: tg}); K.panel(.95, .42, T.numero(K, '104°F', {col: '#ffffff', fondo: P.rojo, w: 320, h: 140}), 0, 0, 0, {parent: lect, ei: .7});
    const ev = v === 'termometro' ? d * (p.ev ?? .25) : -10; K.tick(t => { const u = ev < 0 ? 1 : ease(u01(t, ev, ev + 1.2)); col.scale.y = lerp(.55, 1.38, u); lect.visible = ev < 0 || t > ev + 1.0; lect.scale.setScalar(ev < 0 ? 1 : Math.max(.001, E2(u01(t, ev + 1.0, ev + 1.4)))) });
    if (v === 'termometro') { M.foco.set(3.4, 2.8, 3.4); return viaje(M, p, [5.6, 2.5, 8.8], [5.1, 2.9, 8.0], {mA: [3.3, 3.0, 3.4], mB: [3.3, 3.25, 3.4]}) }
    if (v === 'asfalto') { M.foco.set(-1, 1.5, 0); return viaje(M, p, [7, .45, 9.5], [5.5, .55, 9.0], {mA: [-1, 1.4, 0], mB: [-1.4, 1.5, 0]}) }
    if (v === 'vacia') { M.foco.set(-3, 1, 6); return viaje(M, p, [5, 2.6, 13], [1, 2.4, 13.5], {mA: [-4, .9, 6.5], mB: [-5.5, .9, 7]}) }
    if (v === 'vacia_ventana') { M.foco.set(-3, 1, 6); return viaje(M, p, [-1.35, 2.05, -.85], [-1.3, 2.03, -.65], {mA: [-2.4, 1.1, 8], mB: [-3.0, 1.1, 8]}) }
    if (v === 'agosto') { await gente(M, [[-1.3, 2.3, Math.PI], [-2.1, 3.1, Math.PI * .9]], {excl: ['mini_male_e', 'mini_female_c']}); M.foco.set(-1, 1.6, 1); return viaje(M, p, [7.5, 3.2, 12], [6, 2.6, 12.5], {mA: [-1, 1.6, 1], mB: [-1.4, 1.5, 1.2]}) }
    await gente(M, [[-1.3, 2.3, Math.PI]], {excl: ['mini_male_e', 'mini_female_c']}); M.foco.set(-1, 1.6, 1); return viaje(M, p, [-9, 3.2, 14], [-6.5, 2.6, 13], {mA: [0, 1.7, 1], mB: [-.5, 1.6, 1]}) },

  // ===================================================== adentro del camión (corte sin la pared de la ventanilla)
  // v: plancha | rosa_toalla | rosa_habla | rosa_habla2 | tu_shock (TÚ con las manos en la cabeza; Rosa apaga la plancha)
  async e2b_interior(M, p) { const v = p.v || 'plancha', d = D(p); const {K, humoP} = await cocinaCamion(M, {apaga: v === 'tu_shock' ? d * .4 : -1});
    const habla = v === 'rosa_habla' || v === 'rosa_habla2';
    const rosa = await rosaP(M, {x: habla ? -.75 : v === 'plancha' ? -1.95 : -.9, y: 0, z: habla ? -.05 : -.3, ry: habla ? (v === 'rosa_habla' ? .3 : -.25) : v === 'rosa_toalla' ? -2.2 : v === 'plancha' ? Math.PI * .75 : Math.PI, tramos: habla ? [[0, 'emote-no'], [d * .5, 'interact-left'], [d * .85, 'idle']] : v === 'tu_shock' ? [[0, 'interact-right']] : [[0, 'interact-right']]});
    toalla(K, rosa); caraDibujada(M, rosa, habla ? 'shock' : 'triste', {lagrimas3d: false});
    const yo = await tu(M, {x: habla ? 1.7 : .75, y: 0, z: .55, ry: v === 'tu_shock' ? -.2 : Math.PI * .92, look: 'foodtruck', tramos: [[0, v === 'tu_shock' ? 'emote-no' : 'interact-left']]}); caraDibujada(M, yo, v === 'tu_shock' ? 'shock' : 'triste', {lagrimas3d: false});
    if (v === 'tu_shock') { M.foco.set(.75, 1.3, .55); return viaje(M, p, [1.5, 1.75, 4.7], [1.35, 1.72, 4.4], {mA: [.4, 1.0, .3], mB: [.35, 1.02, .3]}) }
    if (v === 'rosa_habla') { M.foco.set(-.75, 1.3, -.05); return viaje(M, p, [.45, 1.6, 3.9], [.35, 1.58, 3.6], {mA: [-.75, .74, -.05], mB: [-.76, .75, -.05]}) }
    if (v === 'rosa_habla2') { M.foco.set(-.75, 1.3, -.05); return viaje(M, p, [-2.0, 1.62, 3.7], [-1.85, 1.6, 3.4], {mA: [-.72, .74, -.05], mB: [-.74, .75, -.05]}) }
    if (v === 'rosa_toalla') { M.foco.set(-.9, 1.3, -.3); return viaje(M, p, [-2.4, 1.75, 3.6], [-2.15, 1.72, 3.3], {mA: [-.9, 1.0, -.3], mB: [-.88, 1.02, -.3]}) }
    M.foco.set(-.9, .95, -.7); return viaje(M, p, [.1, 1.9, 2.0], [-.2, 1.7, 1.6], {mA: [-.9, .95, -.75], mB: [-.95, 1.0, -.75]}) },

  // ===================================================== el aire acondicionado del techo
  // v: muere (EVENTO: el ventilador se frena, humo y chispas, la luz baja una vez; la fila reacciona) | tecnico | generador (monedas que salen del escape)
  async e2b_ac(M, p) { const v = p.v || 'muere', d = D(p); const pl = await plaza(M, {clima: 'mediodia', radio: 16, brillo: 1.1}); const {K, marcas: m, ac} = pl; calorAustin(M);
    const yo = await tu(M, {...m.adentro, ry: 0, look: 'foodtruck', tramos: v === 'muere' ? [[0, 'interact-right'], [d * (p.ev ?? .3) + .3, 'emote-no']] : [[0, 'idle']]}); caraDibujada(M, yo, v === 'muere' ? 'shock' : 'triste', {lagrimas3d: false});
    const acW = new K.THREE.Vector3(); ac.g.getWorldPosition(acW);
    if (v === 'muere') { calima(K, {z: 3.5}); const ev = d * (p.ev ?? .3);
      await gente(M, [[-1.3, 2.3, Math.PI], [-2.0, 3.1, Math.PI * .92, 'emote-no'], [-2.8, 3.9, Math.PI * .85], [-3.7, 4.6, Math.PI * .8, 'emote-no'], [-4.7, 5.2, Math.PI * .78], [-5.7, 5.8, Math.PI * .75]], {excl: ['mini_male_e', 'mini_female_c']});
      const luces = []; M.S.traverse(o => { if (o.isPointLight) luces.push([o, o.intensity]) });
      K.tick(t => { const w = t < ev ? 9 : 9 * Math.max(0, 1 - (t - ev) / .9); ac.fan.rotation.y = t < ev ? t * 9 : ev * 9 + 9 * .45 * (1 - Math.pow(Math.max(0, 1 - (t - ev) / .9), 2)) * 1; void w;
        // una sola bajada de luz (≥ .55 del valor, .5 s) cuando muere
        const dd = t - ev, f = dd > 0 && dd < .5 ? 1 - .45 * Math.sin(Math.PI * dd / .5) : 1; for (const [l, i0] of luces) l.intensity = i0 * f });
      humo(K, {x: acW.x, y: acW.y + .55, z: acW.z, t0: ev, n: 20, alto: 3.2, tam: .2, color: '#4f545e', deriva: [.6, 0, -.3], op: .55}); chispas(K, {x: acW.x + .3, y: acW.y + .5, z: acW.z + .5, t0: ev});
      M.foco.set(-1.5, 2.6, 0); return viaje(M, p, [4.2, 1.4, 10.5], [3.4, 1.6, 9.6], {mA: [-1.6, 2.7, .5], mB: [-1.8, 2.9, .3]}) }
    humo(K, {x: acW.x, y: acW.y + .55, z: acW.z, t0: -4, n: 10, alto: 2.2, tam: .12, color: '#6b707c', deriva: [.4, 0, -.3], op: .3});
    if (v === 'tecnico') { const lad = K.grupo(-3.55, 0, .3, {rz: -.12}); for (const z of [-.25, .25]) K.rb(.06, 3.4, .06, P.acero, 0, 1.7, z, {parent: lad, m: .6}); for (let i = 0; i < 8; i++) K.rb(.05, .05, .5, P.acero, 0, .3 + i * .4, 0, {parent: lad, m: .6});
      await extra(M, TECNICO[0], {look: TECNICO[1], x: acW.x - .8, y: acW.y, z: acW.z + .15, ry: Math.PI / 2, tramos: [[0, 'interact-right']]});
      K.rb(.9, .04, .7, '#e4e8ee', acW.x + .2, 3.3, acW.z + .9, {rx: .3}); K.cy(.18, .35, '#6b707c', -4.4, .18, 1.6, {m: .5}); K.cy(.18, .05, '#3a3f4b', -4.4, .38, 1.6);
      const cj = K.grupo(-4.6, 0, 2.3, {ry: .4}); K.rb(.6, .3, .35, P.rojo, 0, .15, 0, {parent: cj, m: .3});
      M.foco.set(acW.x - .4, acW.y + .5, acW.z); return viaje(M, p, [acW.x - 3.6, acW.y + 1.6, acW.z + 7.4], [acW.x - 2.8, acW.y + 1.9, acW.z + 6.6], {mA: [acW.x - .5, acW.y + .45, acW.z], mB: [acW.x - .4, acW.y + .5, acW.z]}) }
    // generador: caja amarilla junto a la cola del camión; el escape larga humo fino y monedas
    const gg = K.grupo(-4.2, 0, 1.6, {ry: .3}); K.rb(1.0, .7, .65, P.manteca, 0, .4, 0, {parent: gg, m: .2}); K.rb(1.04, .05, .69, P.grisOsc, 0, .78, 0, {parent: gg}); for (const s of [-1, 1]) K.cy(.12, .08, P.tinta, s * .38, .12, .34, {parent: gg, rx: Math.PI / 2});
    for (let i = 0; i < 5; i++) K.bx(.6, .03, .01, P.grisOsc, 0, .3 + i * .08, .33, {parent: gg}); K.cy(.04, .35, P.acero, .35, .95, -.15, {parent: gg, m: .7});
    K.cy(.12, .35, P.rojo, -4.9, .18, 2.4, {m: .3}); const cur = new K.THREE.CatmullRomCurve3([[-4.6, .5, 1.5], [-3.6, .2, 1.3], [-3.15, .6, .9]].map(a => new K.THREE.Vector3(...a))); K.S.add(new K.THREE.Mesh(new K.THREE.TubeGeometry(cur, 20, .03, 8), K.mat(P.tinta)));
    const ex = new K.THREE.Vector3(.35, 1.15, -.15).applyMatrix4(gg.matrixWorld.compose(gg.position, gg.quaternion, gg.scale));
    humo(K, {x: ex.x, y: ex.y, z: ex.z, t0: -3, n: 12, alto: 1.6, tam: .08, color: '#8a8f99', deriva: [.3, 0, .1], op: .35});
    monedasVuelan(K, {desde: [ex.x, ex.y, ex.z], hacia: [ex.x + 1.6, ex.y + 1.2, ex.z + 1.2], ts: Array.from({length: Math.floor(d / .45)}, (_, i) => .2 + i * .45), vuelo: 1.3, alto: .6});
    M.foco.set(-4.2, .8, 1.6); return viaje(M, p, [-1.6, 1.5, 6.2], [-2.2, 1.6, 5.6], {mA: [-4.1, .8, 1.6], mB: [-4.0, .95, 1.6]}) },

  // ===================================================== 6 · THE MATH
  // la pila de costos alrededor del camión. Izquierda: el camión sobre su barra de $45,000; derecha: bloques que se apilan.
  // p.n0 = bloques ya apilados al empezar; p.caen = [[índice, fracción de la toma]]; p.cam = frente | lado | alto | grua | comparar; p.total, p.extra (llave +$18,539)
  async e2b_pila(M, p) { const d = D(p), K = pedestal(M, {fondo: '#e3ecf7', r: 4.2, preset: 'manana'});
    const ITEMS = [['ubicacion', 12000, P.verde], ['gota', 12000, P.rojo], ['rayo', 8800, P.naranja], ['check', 4800, P.azul], ['llave', 4300, P.lila], ['tarjeta', 6182, P.cielo], ['porcentaje', 5957, P.rosaFuerte], ['documento', 2000, P.verdeOsc], ['estrella', 7500, P.coral]];
    const S = 1 / 10000, x1 = 1.5, W = 2.2;
    // barra del camión
    K.rb(W, 45000 * S, 1.3, P.dorado, -1.6, .3 + 45000 * S / 2, 0, {rad: .05, m: .3, r: .4}); K.panel(1.8, .5, T.numero(K, '$45,000', {col: P.tinta, fondo: '#fff6ef', w: 384, h: 110}), -1.6, 1.0, .66, {ei: .5});
    camionMini(K, {x: -1.6, y: .3 + 4.5, z: 0, s: .3, ry: .35});
    for (let i = 0; i < 16; i++) K.rb(.16, .03, .03, P.tinta, -2.7 + i * .34, .3 + 4.5, .7, {e: P.tinta, ei: .1});
    const n0 = p.n0 ?? 0, caen = Object.fromEntries((p.caen || []).map(([i, f]) => [i, f])); let y = .3; const bs = [];
    ITEMS.forEach(([ic, v, c], i) => { const h = v * S, g = K.grupo(x1, y, 0); K.rb(W, h - .015, 1.3, c, 0, h / 2, 0, {parent: g, rad: Math.min(.05, h / 3)});
      const s = Math.min(h * .8, .55); K.panel(s, s, T.icono(K, ic, {fondo: '#fff6ef'}), -.7, h / 2, .66, {parent: g, ei: .4, alpha: true});
      K.panel(Math.min(1.3, s * 2.6), s * .5, T.numero(K, '$' + v.toLocaleString('en-US'), {col: '#ffffff', w: 384, h: 128}), .35, h / 2, .66, {parent: g, ei: .6, alpha: true}); bs.push([g, y, i]); y += h });
    const tope = y; const top = i => .3 + ITEMS.slice(0, i).reduce((a, it) => a + it[1] * S, 0);
    K.tick(t => bs.forEach(([g, y0, i]) => { if (i < n0) return; if (caen[i] === undefined) { g.visible = false; return } const t0 = d * caen[i]; g.visible = t >= t0; g.position.y = y0 + cae(t, t0, {alto: .8, dur: .8}) }));
    if (p.total) { const tt = d * (p.tTotal ?? .15), tot = K.grupo(x1, tope + .55, 0); K.panel(2.4, .62, T.numero(K, '$63,539', {col: '#ffffff', fondo: P.rojo, w: 448, h: 116}), 0, 0, .3, {parent: tot, ei: .7});
      K.tick(t => { tot.visible = t > tt; tot.scale.setScalar(Math.max(.001, E2(u01(t, tt, tt + .45)))) }) }
    if (p.extra) { const te = d * (p.tExtra ?? .5), br = K.grupo(x1 + 1.35, 0, .4); const h = tope - 4.8; const barra = K.rb(.12, h, .12, P.rojo, 0, 4.8 + h / 2, 0, {parent: br, e: P.rojo, ei: .4});
      for (const yy of [4.8, tope]) K.rb(.4, .1, .12, P.rojo, -.15, yy, 0, {parent: br, e: P.rojo, ei: .4}); const tx = K.panel(1.7, .48, T.numero(K, '+$18,539', {col: '#ffffff', fondo: P.rojo, w: 400, h: 112}), 1.05, 4.8 + h / 2, 0, {parent: br, ei: .7});
      K.tick(t => { br.visible = t > te; barra.scale.y = Math.max(.001, ease(u01(t, te, te + .6))); tx.scale.setScalar(Math.max(.001, E2(u01(t, te + .4, te + .8)))) }) }
    const cam = p.cam || 'frente', ultimo = Math.max(n0, ...Object.keys(caen).map(Number).map(i => i + 1)); const yTop = top(Math.min(ultimo, 9));
    if (cam === 'lado') { M.foco.set(.5, yTop - .5, 0); return viaje(M, p, [-7.5, yTop - .4, 9.5], [-6.4, yTop + .2, 9.0], {mA: [.6, yTop - 1, 0], mB: [.8, yTop - .8, 0]}) }
    if (cam === 'alto') { M.foco.set(x1, yTop - .3, 0); return viaje(M, p, [6.8, yTop + 1.3, 9.8], [6.0, yTop + 1.1, 9.0], {mA: [x1 - .2, yTop - .5, 0], mB: [x1 - .2, yTop - .4, 0]}) }
    // QA v2 (tomas 141–142): el cartel $63,539 (arriba de la pila, y ≈ 7.2) quedaba cortado arriba → encuadres un poco más altos y abiertos
    if (cam === 'grua') { M.foco.set(0, 3.8, 0); return viaje(M, p, [5.2, 3.4, 12], [3.6, 7.8, 16], {mA: [.6, 4.3, 0], mB: [0, 5.0, 0]}) }
    if (cam === 'comparar') { M.foco.set(0, 3.9, 0); return viaje(M, p, [0, 4.0, 15], [.4, 4.2, 17], {mA: [0, 3.95, 0], mB: [0, 4.05, 0]}) }
    M.foco.set(0, 3, 0); return viaje(M, p, [-1.2, 3.4, 15], [.6, 3.6, 14], {mA: [0, 3.3, 0], mB: [.2, 3.4, 0]}) },

  // el camión nuevo de concesionaria. v: concesionaria | etiqueta ($100,000) | facturas (las mismas facturas le caen igual)
  async e2b_nuevo(M, p) { const v = p.v || 'concesionaria', d = D(p), K = kit(M); luz(M, 'interior', {radio: 10}); M.skyU.a.value.set('#dfe7f3'); M.skyU.b.value.set('#dfe7f3'); M.S.fog.color.set('#dfe7f3');
    K.bx(60, .2, 40, K.mat('#eef2f7', {r: .15, m: .1}), 0, -.1, 0, {cast: false}); K.bx(40, 12, .3, '#dbe4f0', 0, 6, -8, {cast: false});
    for (let i = 0; i < 6; i++) K.bx(2.6, 9, .05, '#cfdcec', -10 + i * 4, 5, -7.8, {cast: false});
    const giro = K.grupo(0, 0, 0); K.cy(4.3, .16, P.tinta, 0, .08, 0, {parent: giro, seg: 64, m: .4, r: .3}); K.to(4.3, .04, P.dorado, 0, .16, 0, {parent: giro, rx: Math.PI / 2, m: .5});
    const ft = foodTruck(K, {parent: giro, x: -.4, color: '#ff8f6b', toldo: P.azul, icono: 'hotdog'}); ft.g.position.y = .16;
    ft.g.traverse(o => { if (o.isMesh && o.material && !o.material.map && o.material.isMeshStandardMaterial) { o.material = o.material.clone(); o.material.roughness = .22; o.material.metalness = .25 } });
    for (const [x, z] of [[-5, 3], [5, 3], [0, -4]]) { const s = new K.THREE.SpotLight('#ffffff', 80, 20, .5, .5, 1.2); s.position.set(x, 8, z); s.target.position.set(0, 1, 0); K.S.add(s); K.S.add(s.target) }
    const r = rnd(7), brillos = []; for (let i = 0; i < 14; i++) { const b = K.grupo((r() - .5) * 6, .8 + r() * 3, (r() - .5) * 3 + 1.4); K.co(.05, .3, K.mat('#ffffff', {e: '#fff3c0', ei: 2}), 0, 0, 0, {parent: b, cast: false}); K.co(.05, .3, K.mat('#ffffff', {e: '#fff3c0', ei: 2}), 0, 0, 0, {parent: b, rz: Math.PI / 2, cast: false}); brillos.push([b, r() * 6]) }
    K.tick(t => { giro.rotation.y = -.75 + t * .18; brillos.forEach(([b, f]) => b.scale.setScalar(.4 + .6 * Math.abs(Math.sin(t * 1.4 + f)))) });
    const et = K.grupo(4.2, 0, 2.6, {ry: -.5}); K.cy(.04, 1.5, P.acero, 0, .75, 0, {parent: et, m: .7}); K.cy(.3, .04, P.acero, 0, .02, 0, {parent: et}); K.panel(2.0, .72, T.precio(K, '$100,000', {w: 800, h: 288}), 0, 1.75, 0, {parent: et, ei: .5});   /* QA v2: con 512×256 el texto ($100,000) no entraba y se cortaba a la derecha */
    if (v === 'facturas') { const montos = ['$1,000', '$1,000', '$700', '$400', '$300', '$200', '$1,000', '$700'], ps = [];
      montos.forEach((mo, i) => { const g = K.grupo(-2.6 + (i % 4) * 1.6 + (r() - .5) * .3, 0, 2.3 + Math.floor(i / 4) * .9); K.panel(.5, .66, T.factura(K, mo), 0, 0, 0, {parent: g, rx: -Math.PI / 2 + .1, ei: .25}); ps.push([g, d * (.08 + i * .09), .2 + (i % 3) * .01]) });
      K.tick(t => ps.forEach(([g, t0, y0]) => { g.visible = t >= t0; g.position.y = y0 + cae(t, t0, {alto: .8, dur: .9}); g.rotation.y = (1 - u01(t, t0, t0 + .9)) * .6 }));
      M.foco.set(0, 1, 2); return viaje(M, p, [-3.5, 4.2, 9.5], [-2.4, 3.6, 8.8], {mA: [0, .8, 1.4], mB: [.2, .9, 1.4]}) }
    if (v === 'etiqueta') { M.foco.set(4.2, 1.75, 2.6); return viaje(M, p, [6.2, 1.9, 6.4], [5.6, 1.85, 5.6], {mA: [4.0, 1.7, 2.5], mB: [4.0, 1.72, 2.5]}) }
    M.foco.set(0, 1.5, 0); return viaje(M, p, [-7, 2.6, 10], [-4.2, 2.2, 10.8], {mA: [.4, 1.6, 0], mB: [.8, 1.5, 0]}) },

  // LA INSPECTORA DE BOMBEROS (casco rojo, chaqueta azul con franjas). v: extintor (revisa el sistema contra incendios con la linterna)
  //   | cu (primer plano, asiente con el portapapeles) | sello (inserto: el permiso con el sello verde)
  async e2b_inspectora(M, p) { const v = p.v || 'extintor', d = D(p);
    if (v === 'sello') { const K = estudio(M, {fondo: '#e4eef8', mesa: P.maderaClara}); const g = K.grupo(0, .755, 0, {ry: .15});
      K.panel(.42, .56, cartelTex(K, 420, 560, (c, w, h) => { c.fillStyle = '#fffdf6'; c.fillRect(0, 0, w, h); c.fillStyle = '#e4513f'; c.fillRect(0, 0, w, 70); texto(c, 'FIRE', w / 2, 38, 44, '#fff6ef'); c.fillStyle = '#c9ced6'; for (let i = 0; i < 8; i++) { c.fillRect(30, 110 + i * 34, 220, 10); c.fillRect(w - 110, 110 + i * 34, 80, 10) } }), 0, 0, 0, {parent: g, rx: -Math.PI / 2, ei: .2});
      const marca = K.panel(.22, .22, cartelTex(K, 256, 256, (c, w) => { c.strokeStyle = 'rgba(47,174,116,.95)'; c.lineWidth = 18; c.beginPath(); c.arc(w / 2, w / 2, w * .42, 0, 7); c.stroke(); c.lineWidth = 28; c.beginPath(); c.moveTo(70, 132); c.lineTo(112, 176); c.lineTo(190, 86); c.stroke() }), .06, .004, .12, {parent: g, rx: -Math.PI / 2, ei: .4, alpha: true});
      const se = K.grupo(.06, .3, .12, {parent: g}); K.cy(.08, .05, P.verde, 0, 0, 0, {parent: se}); K.cy(.03, .16, P.rojo, 0, .1, 0, {parent: se}); K.sp(.05, P.rojo, 0, .2, 0, {parent: se});
      const tg = d * .3; K.tick(t => { const x = t - tg; se.position.y = x < 0 ? .3 : x < .15 ? .3 - x / .15 * .27 : x < .45 ? .03 : .03 + (x - .45) * .6; marca.visible = x > .12 });
      K.cy(.09, .34, P.rojo, -.42, .92, -.15, {m: .3}); K.cy(.04, .06, P.tinta, -.42, 1.12, -.15);
      M.foco.set(0, .76, 0); return viaje(M, p, [.3, 1.85, 1.15], [.2, 1.65, .8], {mA: [0, .76, 0], mB: [.03, .76, .02]}) }
    const pl = await plaza(M, {clima: 'manana'}); const {K, marcas: m} = pl;
    const yo = await tu(M, {...m.adentro, ry: 0, look: 'foodtruck', tramos: [[0, 'idle']]}); caraDibujada(M, yo, v === 'cu' ? 'feliz' : 'wow', {lagrimas3d: false});
    const ins = await bombera(M, {x: -.2, y: 0, z: 2.15, ry: v === 'cu' ? .25 : Math.PI + .5, tramos: v === 'cu' ? [[0, 'emote-yes'], [d * .6, 'idle']] : [[0, 'interact-right']]});
    enMano(M, ins, g => portapapeles(K, g), {lado: 'left'});
    if (v !== 'cu') enMano(M, ins, g => { K.cy(.03, .16, P.tinta, 0, .04, .05, {parent: g, rx: Math.PI / 2 - .6}); K.cy(.035, .01, K.mat('#fff7d0', {e: '#fff1b0', ei: 3}), 0, .1, .11, {parent: g, rx: Math.PI / 2 - .6}) });
    // sistema contra incendios: boquillas bajo la campana y el tanque rojo
    K.cy(.12, .5, P.rojo, -2.4, 1.15, .3, {m: .3}); for (let i = 0; i < 3; i++) K.cy(.025, .12, P.acero, -1.6 + i * .3, 2.2, .3, {m: .7});
    if (v === 'cu') { M.foco.set(-.2, 1.3, 2.15); return viaje(M, p, [.85, 1.45, 4.9], [.75, 1.43, 4.6], {mA: [-.2, 1.07, 2.15], mB: [-.22, 1.08, 2.15]}) }
    M.foco.set(-.6, 1.6, 1.6); return viaje(M, p, [2.9, 1.8, 5.2], [2.4, 1.85, 4.7], {mA: [-.7, 1.6, 1.4], mB: [-.8, 1.65, 1.3]}) },

  // la libreta de noche: la lista de todo lo que rodea al camión se va escribiendo
  async e2b_libreta(M, p) { const d = D(p), K = estudio(M, {fondo: '#2b3150', mesa: P.madera, preset: 'interiorNoche'});
    const lp = new K.THREE.PointLight('#ffd9a0', 2.6, 3.2, 1.4); lp.position.set(.2, 1.9, .2); K.S.add(lp);
    const lista = [['Truck', '$45,000', true], ['Spot', '$12,000'], ['Commissary', '$12,000'], ['Fuel + gen.', '$8,800'], ['Insurance', '$4,800'], ['Repairs', '$4,300'], ['Card fees', '$6,182'], ['Event cuts', '$5,957']];
    const g = K.grupo(0, .757, 0, {ry: -.08}); K.rb(.62, .02, .84, '#3a4a7a', 0, -.008, 0, {parent: g, rad: .01});
    K.panel(.58, .8, cartelTex(K, 580, 800, (c, w, h) => { c.fillStyle = '#fffdf3'; c.fillRect(0, 0, w, h); c.strokeStyle = '#bcd3ee'; c.lineWidth = 2; for (let y = 90; y < h; y += 82) { c.beginPath(); c.moveTo(0, y + 30); c.lineTo(w, y + 30); c.stroke() }
      c.strokeStyle = '#f2a0a0'; c.beginPath(); c.moveTo(70, 0); c.lineTo(70, h); c.stroke();
      lista.forEach(([a, b, tach], i) => { const y = 100 + i * 82; c.font = 'italic 600 40px Georgia'; c.fillStyle = '#2b3150'; c.textAlign = 'left'; c.fillText(a, 86, y); c.textAlign = 'right'; c.fillText(b, w - 24, y);
        if (tach) { c.strokeStyle = '#e4513f'; c.lineWidth = 6; c.beginPath(); c.moveTo(80, y - 12); c.lineTo(w - 20, y - 14); c.stroke() } }) }), 0, .004, 0, {parent: g, rx: -Math.PI / 2, ei: .2});
    // tapa que se achica hacia abajo (lo escrito aparece renglón a renglón) y la birome que la sigue
    const tapa = K.grupo(0, .006, .4, {parent: g}); const tp = K.pl(.58, .8, '#fffdf3', 0, 0, 0, {parent: tapa, rx: -Math.PI / 2}); tp.geometry = tp.geometry.clone(); tp.geometry.translate(0, .4, 0);
    const pen = K.grupo(0, .02, 0, {parent: g}); K.cy(.01, .17, P.azul, 0, 0, 0, {parent: pen, rz: Math.PI / 2 - .5, ry: .5});
    K.tick(t => { const u = es(u01(t, d * .05, d * .92)); const vis = .11 + u * .66; tapa.scale.z = Math.max(.001, 1 - vis / .8); const yy = -.4 + vis; pen.position.set(-.1 + Math.sin(t * 2.4) * .12, .03, -yy + .02) });
    PR.calculadora(K, {x: .55, y: .75, z: -.2, ry: -.4, cifra: '63,539'}); PR.taza(K, {x: -.55, y: .75, z: -.3, color: P.manteca});
    M.foco.set(0, .76, 0); return viaje(M, p, [.25, 1.75, .95], [.1, 1.6, .7], {mA: [0, .76, -.02], mB: [0, .76, .02]}) },
};

// ---------- sets auxiliares ----------
// el rally bajo tormenta: estacionamiento mojado, tres camiones, banderines, carpa del organizador, lluvia
async function rallySet(M) { const K = kit(M); luz(M, 'lluvia', {radio: 18});
  M.skyU.a.value.set('#262b38'); M.skyU.b.value.set('#4a5162'); M.S.fog.color.set('#5a6272'); M.S.fog.near = 14; M.S.fog.far = 90; M.R.toneMappingExposure = .92; M.sol.intensity *= .7; M.hemi.intensity *= .85;
  K.bx(90, .2, 60, K.mat('#3a3e47', {r: .25, m: .1}), 0, -.1, 0, {cast: false}); for (let i = 0; i < 10; i++) K.bx(.12, .02, 4, '#d8d2bf', -18 + i * 4, .005, 6, {cast: false});
  const fts = [[-7.5, P.lila, P.naranja, 'pizza'], [7.2, P.naranja, P.azul, 'hamburguesa']].map(([x, c, tl, ic]) => foodTruck(K, {x, z: -.5, color: c, toldo: tl, icono: ic}));
  const ft = camionEP2c(K, {x: -.5, z: 0});
  PR.banderines(K, {desde: [-12, 4.4, 3], hasta: [12, 4.4, 3], n: 40, caida: .5}); for (const x of [-12, 12]) K.cy(.06, 4.6, P.grisOsc, x, 2.3, 3);
  // carpa del organizador
  const cp = K.grupo(6.2, 0, 5.6); for (const [x, z] of [[-1.2, -1], [1.2, -1], [-1.2, 1], [1.2, 1]]) K.cy(.04, 2.3, P.acero, x, 1.15, z, {parent: cp, m: .6});
  K.co(1.9, .7, '#fff6ef', 0, 2.65, 0, {parent: cp, seg: 4, ry: Math.PI / 4}); for (let i = 0; i < 4; i++) K.rb(2.5, .25, .03, i % 2 ? P.rojo : '#fff6ef', 0, 2.2, 0, {parent: K.grupo(0, 0, 0, {parent: cp, ry: i * Math.PI / 2}), rad: .01}).position.z = 1.25;
  PR.mesa(K, {parent: cp, x: -.2, z: -.3, w: 1.4, d: .7, color: '#e9e2d6'});
  lluvia(K, {centro: [0, 0, 4], area: [32, 12, 20], n: 1800});
  for (const [x, z, w] of [[-3, 4, 2.2], [2.5, 6.5, 1.6], [-6, 7.5, 2.8], [4.5, 3.4, 1.4]]) charco(K, {x, z, w, d: w * .55});
  return {K, ft} }
function paraguas(M, g) { const K = kit(M); enMano(M, g, gg => { K.cy(.012, .9, P.tinta, 0, .4, 0, {parent: gg}); K.co(.62, .25, P.azulOsc, 0, .9, 0, {parent: gg, seg: 10}) }, {lado: 'right'}) }
// cocina del camión, corte: plancha con humo, campana, freidora, heladera, termómetro de pared en 120°F. La ventanilla (pared +z) casi no está.
async function cocinaCamion(M, {apaga = -1} = {}) { const {K} = cocinaCamionEP2(M, {sistema: 'nuevo'}); calorAustin(M);
  // termómetro de pared (dial) en 120
  const tm = K.grupo(-2.2, 1.75, -1.08); K.cy(.2, .04, P.acero, 0, 0, 0, {parent: tm, rx: Math.PI / 2, m: .6}); K.panel(.34, .34, cartelTex(K, 256, 256, (cc, w) => { cc.fillStyle = '#fff'; cc.beginPath(); cc.arc(w / 2, w / 2, w * .48, 0, 7); cc.fill();
    cc.strokeStyle = '#e4513f'; cc.lineWidth = 22; cc.beginPath(); cc.arc(w / 2, w / 2, w * .38, Math.PI * .1, Math.PI * .75); cc.stroke(); texto(cc, '120°', w / 2, w * .68, 54, '#e4513f');
    cc.strokeStyle = '#2b2f3d'; cc.lineWidth = 8; cc.beginPath(); cc.moveTo(w / 2, w / 2); cc.lineTo(w / 2 + Math.cos(Math.PI * .7) * 100 * -1, w / 2 - 70); cc.stroke() }), 0, 0, .025, {parent: tm, ei: .4, alpha: true});
  // calor: luz naranja de la plancha, humo y aire que tiembla
  const lh = new K.THREE.PointLight('#ff8a3c', 3.2, 3.5, 1.4); lh.position.set(-.9, 1.3, -.5); K.S.add(lh);
  const op0 = .45; const humoP = humo(K, {x: -.9, y: .95, z: -.75, t0: -3, n: 14, alto: 1.1, tam: .1, color: '#d9dde4', deriva: [.2, 0, .1], op: op0});
  if (apaga >= 0) K.tick(t => { const k = 1 - .8 * ease(u01(t, apaga, apaga + 1.2)); lh.intensity = 3.2 * k; humoP.scale.setScalar(Math.max(.2, k)) });
  calima(K, {x: -.9, z: -.3, w: 1.6, n: 2, alto: 1.0, dz: .25, op: .14, y: .95});
  return {K, humoP} }
// cocina de casa de noche (para el primer plano de TÚ con la libreta)
async function cocinaNoche(M) { const K = estudio(M, {fondo: '#2b3150', mesa: P.madera, preset: 'interiorNoche'}); const lp = new K.THREE.PointLight('#ffd9a0', 2.6, 3.2, 1.4); lp.position.set(0, 1.9, 0); K.S.add(lp); return {K} }
// pantalla de la app del banco
function texBanco(K, saldo, rojo) { return K.tex(256, 480, (c, w, h) => { c.fillStyle = '#f4f7fb'; c.fillRect(0, 0, w, h); c.fillStyle = rojo ? '#e4513f' : '#2fae74'; c.fillRect(0, 0, w, 150); texto(c, saldo, w / 2, 80, 48, '#ffffff');
  c.fillStyle = '#c9ced6'; for (let i = 0; i < 6; i++) { c.fillRect(20, 190 + i * 46, 120, 14); c.fillRect(w - 80, 190 + i * 46, 60, 14) } }, null) }

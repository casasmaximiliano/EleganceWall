// EP01 · secciones 4, 5 y 6 (LEVEL 3 card reader · LEVEL 4 compressor · LEVEL 5 the math). Tomas con prefijo n2_.
// Contrato: EPISODIO.md. Cada toma: async (M, p) => ({dur, camara(t)}); la cámara recorre su movimiento en t / p.dur.
// Prueba: node foto.js "ep01&q=borrador&toma=n2_lector_tarjeta&dur=5&p={\"v\":\"macro\"}" out/prueba/n2 0,2.5,4.9
import {calle} from '../lib/calle.js';
import {local, carteles, interiores} from '../lib/locales.js';
import {setHeladeria} from '../lib/sets_comida.js';
import {tu, extra, ELENCO} from '../lib/tu.js';
import {luz, PRESETS, luzVidriera, contraluz} from '../lib/luces.js';
import {lluvia, salpicaduras, charco, confeti, nieve, vapor} from '../lib/particulas.js';
import {kit, P, rnd} from '../lib/kit.js';
import {T} from '../lib/iconos.js';
import * as PR from '../lib/props.js';
import {caraDibujada, enMano} from './mini_comun.js';
import {ease, lerp} from '../motor.js';

const u01 = (t, a, b) => Math.min(1, Math.max(0, (t - a) / (b - a)));
const es = x => .45 * x + .55 * ease(x);          // suave pero nunca quieto
const L3 = (a, b, u) => a.map((v, i) => lerp(v, b[i], u));
// cámara: de A a B (posición y mira) a lo largo de p.dur; foco opcional (DOF)
function viaje(M, p, A, B, {mA, mB, curva = es, extra: f} = {}) {
  return {dur: p.dur, camara(t) { const u = curva(u01(t, 0, p.dur)); M.cam.position.set(...L3(A, B, u)); M.cam.lookAt(...L3(mA, mB ?? mA, u)); if (f) f(t, u) }} }

// ---------- elenco ----------
const DANI = [ELENCO.empleada, {delantal: P.menta, gorro: 'papel', gorroColor: '#ffffff'}]; // igual que ep01_n3
const INSPECTORA = ['mini_female_f', {saco: '#3b4a6b', anteojos: true}];      // mini_female_a lleva arma: nunca
const WALT = ['mini_male_f', {delantal: P.azul, gorro: 'gorra', gorroColor: P.azul}];
const TECNICO = ['mini_male_b', {delantal: P.grisOsc, gorro: 'gorra', gorroColor: P.naranja}];
const AYUDANTE = [ELENCO.empleado, {delantal: P.menta, gorro: 'visera', gorroColor: P.menta}];
const CLIENTES = ['mini_female_c', 'mini_male_b', 'mini_male_d', 'mini_female_d', 'mini_male_e', 'mini_male_f', 'mini_female_f', 'mini_male_a'];
const yoMancha = {delantal: P.rosa, gorro: 'papel', gorroColor: '#ffffff'};
const cliente = (i, excl = []) => { const l = CLIENTES.filter(c => !excl.includes(c)); return l[i % l.length] };
// fila / grupo de gente quieta (idle desfasado para que no respiren todos juntos)
function gente(M, pts, {excl = [], h = 1.5, y = .15, anim = 'idle', parent} = {}) {
  return Promise.all(pts.map(([x, z, ry, a], i) => extra(M, cliente(i, excl), {x, y, z, h, ry, parent, tramos: [[-i * .37, a || anim]]}))) }
function peaton(M, modelo, {z, x0, vel, h = 1.5, y = .15, parent, mano} = {}) {
  return extra(M, modelo, {y, z, h, ry: vel > 0 ? Math.PI / 2 : -Math.PI / 2, parent, tramos: [[0, 'walk']], upd: (t, o) => o.position.x = x0 + vel * t}) }

// ---------- partículas y efectos propios (deterministas) ----------
function hojas(K, {centro = [0, 0, 0], area = [20, 8, 10], n = 140, vel = .8, parent} = {}) {
  const {THREE} = K, o = new THREE.Object3D(), r = rnd(55), d = [];
  const m = new THREE.InstancedMesh(new THREE.PlaneGeometry(.16, .1), new THREE.MeshStandardMaterial({side: THREE.DoubleSide, roughness: .8}), n); m.frustumCulled = false; (parent || K.S).add(m);
  const cols = ['#e8873a', '#d9532f', '#f2b33d', '#b8462e', '#e9a23b'];
  for (let i = 0; i < n; i++) { d.push([r() - .5, r(), r() - .5, r() * 6.28, .7 + r() * .6]); m.setColorAt(i, new THREE.Color(cols[i % cols.length])) }
  K.tick(t => { d.forEach(([x, y, z, f, s], i) => { const yy = ((y * area[1] - t * vel * s) % area[1] + area[1]) % area[1];
    o.position.set(centro[0] + x * area[0] + Math.sin(t * 1.1 + f) * .6, centro[1] + yy, centro[2] + z * area[2] + Math.cos(t * .7 + f) * .3);
    o.rotation.set(t * 2 * s + f, f, t * 1.3 + f); o.scale.setScalar(s); o.updateMatrix(); m.setMatrixAt(i, o.matrix) }); m.instanceMatrix.needsUpdate = true });
  return m }
// humo que sale de un punto desde t0 (bocanadas que suben, crecen y se desvanecen)
function humo(K, {x = 0, y = 0, z = 0, t0 = 0, n = 18, alto = 2.4, color = '#5b606c', tam = .16, ritmo = .55, deriva = [.3, 0, .2]} = {}) {
  const g = K.grupo(x, y, z), ps = [];
  for (let i = 0; i < n; i++) { const mt = new K.THREE.MeshStandardMaterial({color, transparent: true, opacity: 0, depthWrite: false, roughness: 1}); const b = new K.THREE.Mesh(new K.THREE.SphereGeometry(1, 14, 10), mt); b.castShadow = false; g.add(b); ps.push([b, i / n]) }
  K.tick(t => ps.forEach(([b, f], i) => { const age = t - t0 - f / ritmo; if (age < 0) { b.visible = false; return } b.visible = true; const u = (age * ritmo) % 1;
    b.position.set(Math.sin(i * 2.1 + u * 4) * .12 + deriva[0] * u, u * alto, Math.cos(i * 1.7 + u * 3) * .1 + deriva[2] * u); b.scale.setScalar(tam * (.6 + u * 3.2));
    b.material.opacity = .62 * Math.sin(Math.PI * Math.min(1, u * 1.15)) * Math.min(1, age * 3) })); return g }
// chispas: estallido en t0
function chispas(K, {x = 0, y = 0, z = 0, t0 = 0, n = 26} = {}) {
  const r = rnd(17), ps = []; const mt = K.mat('#ffd36b', {e: '#ffb300', ei: 3});
  for (let i = 0; i < n; i++) { const b = K.sp(.018, mt, x, y, z, {cast: false, seg: 8}); const a = r() * 6.28, el = .3 + r() * 1.1, v = 1.6 + r() * 2.2; ps.push([b, Math.cos(a) * Math.cos(el) * v, Math.sin(el) * v, Math.sin(a) * Math.cos(el) * v * .6, r() * .25]) }
  K.tick(t => ps.forEach(([b, vx, vy, vz, d]) => { const a = t - t0 - d; b.visible = a > 0 && a < .7; if (!b.visible) return; b.position.set(x + vx * a, y + vy * a - 4.9 * a * a, z + vz * a); b.scale.setScalar(1 - a / .7) })); }
// monedas que saltan de un punto en ts[] y se van volando en arco
function monedasVuelan(K, {desde, hacia, ts = [], vuelo = 1.2, alto = .8, r = .045, parent} = {}) {
  const mt = K.mat(P.dorado, {m: .7, r: .3, e: '#a86b00', ei: .25});
  const cs = ts.map(() => K.cy(r, r * .28, mt, 0, 0, 0, {parent, seg: 20}));
  K.tick(t => cs.forEach((c, i) => { const u = (t - ts[i]) / vuelo; c.visible = u > 0 && u < 1; if (!c.visible) return; const e = 1 - Math.pow(1 - u, 2);
    c.position.set(...L3(desde, hacia, e)); c.position.y += Math.sin(Math.PI * Math.min(1, u * 1.3)) * alto; c.rotation.set(t * 9 + i, t * 4, Math.PI / 2 * .6); c.scale.setScalar(1 + u * .4) })); return cs }
// chorro continuo de monedas de A a B
function chorroMonedas(K, {desde, hacia, n = 40, ritmo = .45, alto = 1.5, r = .07, t0 = 0} = {}) {
  const mt = K.mat(P.dorado, {m: .7, r: .3, e: '#a86b00', ei: .25}); const R = rnd(4);
  const cs = Array.from({length: n}, (_, i) => [K.cy(r, r * .28, mt, 0, 0, 0, {seg: 18}), i / n, (R() - .5) * .5, (R() - .5) * .5]);
  K.tick(t => cs.forEach(([c, f, dx, dz], i) => { const a = (t - t0) * ritmo + f; c.visible = t >= t0 + f / ritmo * 0; const u = ((a % 1) + 1) % 1; if (t < t0) { c.visible = false; return }
    c.position.set(...L3(desde, hacia, u)); c.position.x += dx * u * 2; c.position.z += dz * u * 2; c.position.y += Math.sin(Math.PI * u) * alto; c.rotation.set(t * 7 + i, t * 3 + i, .5) })); return cs }
// mezcla de dos presets de luz (time-lapse)
function mezclaLuz(M, A, B) { const a = PRESETS[A], b = PRESETS[B], {THREE} = M, c1 = new THREE.Color(), c2 = new THREE.Color(), v1 = new THREE.Vector3(), v2 = new THREE.Vector3();
  const C = (x, y, u) => c1.set(x).lerp(c2.set(y), u);
  return u => { M.sol.color.copy(C(a.sol[0], b.sol[0], u)); M.sol.intensity = lerp(a.sol[1], b.sol[1], u);
    v1.set(...a.sol[2]).normalize(); v2.set(...b.sol[2]).normalize(); v1.lerp(v2, u).normalize().multiplyScalar(40); M.sol.position.copy(M.sol.target.position).add(v1);
    M.hemi.color.copy(C(a.hemi[0], b.hemi[0], u)); M.hemi.groundColor.copy(C(a.hemi[1], b.hemi[1], u)); M.hemi.intensity = lerp(a.hemi[2], b.hemi[2], u);
    M.skyU.a.value.copy(C(a.cielo[0], b.cielo[0], u)); M.skyU.b.value.copy(C(a.cielo[1], b.cielo[1], u));
    M.S.fog.color.copy(C(a.niebla[0], b.niebla[0], u)); M.S.fog.near = lerp(a.niebla[1], b.niebla[1], u); M.S.fog.far = lerp(a.niebla[2], b.niebla[2], u);
    M.R.toneMappingExposure = lerp(a.exp, b.exp, u) } }
// relámpagos: picos de hemisférica en los tiempos dados
function relampagos(M, K, ts) { const h0 = M.hemi.intensity, s0 = M.sol.intensity;
  K.tick(t => { let f = 0; for (const tf of ts) { const d = t - tf; if (d > 0 && d < .45) f = Math.max(f, (d < .06 ? 1 : d < .12 ? .3 : d < .18 ? .8 : 0) * (1 - d / .45)) } M.hemi.intensity = h0 + f * 2.6; M.sol.intensity = s0 + f * 3 }) }

// ---------- props propios ----------
function textoCanvas(K, w, h, f) { return K.tex(w, h, f, null) }
// pantalla de app del banco (sin palabras: íconos y montos). filas: [[signo, monto]]
function texBanco(K, {saldo = '$28,961', filas = [], alto = 1024, verde = false} = {}) {
  return K.tex(512, alto, (c, w, h) => { c.fillStyle = '#f4f7fb'; c.fillRect(0, 0, w, h); c.fillStyle = verde ? '#2fae74' : '#2d4f8a'; c.fillRect(0, 0, w, 210);
    c.fillStyle = '#fff'; c.font = '900 84px Arial'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(saldo, w / 2, 120);
    c.beginPath(); c.arc(56, 50, 22, 0, 7); c.fillStyle = 'rgba(255,255,255,.35)'; c.fill();
    filas.forEach(([s, m], i) => { const y = 250 + i * 92; c.fillStyle = '#fff'; c.beginPath(); c.roundRect(18, y, w - 36, 78, 16); c.fill();
      c.fillStyle = s < 0 ? '#fde3df' : '#dff5ea'; c.beginPath(); c.arc(64, y + 39, 26, 0, 7); c.fill();
      c.fillStyle = s < 0 ? '#e4513f' : '#2fae74'; c.fillRect(48, y + 30, 32, 18); c.fillStyle = '#c9ced6'; c.fillRect(110, y + 26, 150, 12); c.fillRect(110, y + 46, 90, 10);
      c.font = '800 44px Arial'; c.textAlign = 'right'; c.fillStyle = s < 0 ? '#e4513f' : '#2fae74'; c.fillText(m, w - 40, y + 41) }) }, null) }
function telefono(K, tex, {x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0, s = 1, parent} = {}) {
  const g = K.grupo(x, y, z, {rx, ry, rz, s, parent}); K.rb(.2, .4, .02, P.negro, 0, 0, 0, {parent: g, rad: .02}); const pan = K.panel(.18, .37, tex, 0, 0, .011, {parent: g, ei: .95}); return {g, pan} }
// lavamanos de pared lleno de cajas de cucuruchos
function lavamanos(K, {x = 3, z = -3.3} = {}) { const g = K.grupo(x, 0, z);
  K.rb(.62, .22, .44, P.blanco, 0, .84, .22, {parent: g, r: .25}); K.cy(.2, .04, '#cfd6de', 0, .95, .24, {parent: g, r: .2});
  K.cy(.025, .3, P.acero, 0, 1.08, .04, {parent: g, m: .8, r: .25}); K.cy(.02, .16, P.acero, 0, 1.2, .12, {parent: g, m: .8, rx: Math.PI / 2}); K.cy(.03, .03, P.acero, 0, 1.17, .2, {parent: g, m: .8});
  K.cy(.04, .7, '#dfe3ea', 0, .37, .12, {parent: g}); K.rb(.14, .22, .1, P.menta, -.48, 1.25, .06, {parent: g}); K.rb(.34, .32, .12, '#ffffff', .52, 1.35, .07, {parent: g});
  K.panel(.2, .2, T.icono(K, 'gota', {fondo: '#d8f0ff'}), 0, 1.55, .02, {parent: g, ei: .4, alpha: true});
  PR.cajaCarton(K, {parent: g, x: -.04, y: .9, z: .2, w: .5, h: .3, d: .38, icono: 'cono', ry: .08}); PR.cajaCarton(K, {parent: g, x: .05, y: 1.2, z: .22, w: .44, h: .28, d: .34, icono: 'cono', ry: -.12});
  PR.cajaCarton(K, {parent: g, x: -.02, y: 1.48, z: .2, w: .4, h: .26, d: .32, icono: 'cono', ry: .2, color: '#c99a5b'});
  return g }
function tablaClip(K, g) { K.rb(.13, .17, .01, P.maderaOsc, 0, .02, .05, {parent: g, rad: .004, rx: -.3}); K.bx(.11, .14, .003, '#fffdf6', 0, .015, .057, {parent: g, rx: -.3}); K.rb(.05, .016, .014, P.acero, 0, .1, .06, {parent: g, rad: .004, rx: -.3}) }
function termometro(K, {x = 0, z = 0, ry = 0, grados = '98°'} = {}) { const g = K.grupo(x, .15, z, {ry});
  K.cy(.05, 1.1, P.grisOsc, 0, .55, -.05, {parent: g}); K.rb(.7, 1.9, .1, P.blanco, 0, 2.0, 0, {parent: g}); K.rb(.76, .12, .14, P.rojo, 0, 2.98, 0, {parent: g});
  K.cy(.07, 1.3, '#f3f3f3', 0, 1.9, .07, {parent: g}); const tubo = K.cy(.05, 1.2, P.rojo, 0, 1.85, .09, {parent: g, e: P.rojo, ei: .3}); K.sp(.13, P.rojo, 0, 1.18, .09, {parent: g, e: P.rojo, ei: .3});
  for (let i = 0; i < 8; i++) K.bx(.12, .02, .01, P.tinta, -.16, 1.4 + i * .14, .06, {parent: g});
  K.panel(.6, .3, T.numero(K, grados, {col: P.rojo, fondo: '#fff3e8', w: 256, h: 128}), 0, 2.72, .06, {parent: g, ei: .5}); return {g, tubo} }
function buzon(K, {x = 0, z = 0, ry = 0} = {}) { const g = K.grupo(x, .15, z, {ry});
  K.cy(.05, 1.1, P.maderaOsc, 0, .55, 0, {parent: g}); K.rb(.36, .34, .62, P.azul, 0, 1.25, 0, {parent: g, rad: .12}); K.bx(.3, .26, .02, '#1d2433', 0, 1.24, .31, {parent: g});
  const tapa = K.grupo(0, 1.1, .32, {parent: g}); K.rb(.34, .3, .03, P.azul, 0, .15, 0, {parent: tapa, rad: .02}); tapa.rotation.x = 1.25;
  const band = K.grupo(.2, 1.2, 0, {parent: g}); K.bx(.02, .3, .02, P.rojo, 0, .15, 0, {parent: band}); K.bx(.02, .1, .14, P.rojo, 0, .25, .07, {parent: band}); band.rotation.x = Math.PI / 2; return g }
// globos de inauguración
function globos(K, {x = 0, y = 0, z = 0, n = 5, parent, seed = 2} = {}) { const r = rnd(seed), cols = [P.rosaFuerte, P.manteca, P.menta, P.cielo, P.lila, P.coral]; const bs = [];
  for (let i = 0; i < n; i++) { const dx = (r() - .5) * .9, dz = (r() - .5) * .4, h = 1.3 + r() * .8; K.cy(.006, h, '#ffffff', x + dx * .5, y + h / 2, z + dz * .5, {parent, cast: false}); bs.push([K.sp(.22, K.mat(cols[i % cols.length], {r: .25}), x + dx, y + h + .2, z + dz, {parent, seg: 16}), r() * 6]) }
  for (const [b] of bs) b.scale.set(1, 1.18, 1); K.tick(t => bs.forEach(([b, f]) => { b.position.y += Math.sin(t * 1.6 + f) * .0015 })); return bs }
function cartelYogur(M, g) { const K = kit(M), p = {parent: g}; K.cy(.55, .8, P.blanco, 0, -.4, 0, {...p, r2: .7}); K.cy(.56, .2, P.lila, 0, -.3, 0, {...p, r2: .66});
  for (let i = 0; i < 4; i++) K.to(.5 - i * .1, .16, '#f8f0ff', 0, .1 + i * .22, 0, {...p, rx: Math.PI / 2}); K.co(.12, .3, '#f8f0ff', 0, .95, 0, p) }
function cartelDescuento(K, {x = 0, y = 0, z = 0, parent, txt = '−50%'} = {}) { const g = K.grupo(x, y, z, {parent, s: .7}); K.rb(2.6, .9, .06, P.rojo, 0, 0, 0, {parent: g, rad: .08});
  K.panel(2.4, .8, T.precio(K, txt, {fondo: P.rojo, col: '#ffffff', w: 512, h: 170}), 0, 0, .035, {parent: g, ei: .6}); return g }
// alero de lona con pila de cajas (proveedor)
function pilaProveedor(K, {x = 0, z = 0, ry = 0, parent, tags = true} = {}) { const g = K.grupo(x, 0, z, {ry, parent});
  K.rb(.7, .06, .6, P.grisOsc, 0, .05, 0, {parent: g}); K.rb(.06, 1.5, .06, P.grisOsc, 0, .78, -.3, {parent: g});
  PR.cajaCarton(K, {parent: g, y: .08, w: .6, h: .38, d: .5, icono: 'cono'}); PR.cajaCarton(K, {parent: g, y: .46, w: .56, h: .34, d: .46, icono: 'jugo', color: '#c99a5b'}); PR.cajaCarton(K, {parent: g, y: .8, w: .5, h: .3, d: .42, icono: 'gota', ry: .1});
  if (tags) [.27, .63, .95].forEach((y, i) => K.panel(.26, .13, T.precio(K, '+8%', {fondo: P.rojo, col: '#fff'}), .14 - i * .06, y, .27, {parent: g, ei: .45}));
  return g }

// ---------- calle con la heladería ----------
async function barrio(M, {clima = 'sol', peatones = 3, vacia = false, autos = true, arboles = true, sinArbol = false} = {}) {
  const K = kit(M); await calle(M, {autos, arboles: arboles && clima !== 'otono'});
  const L = local(M, {cartel: carteles.cucurucho, interior: interiores.heladeria});
  for (const x of [-4.6, 4.2]) { M.cyl(.32, .5, '#d98b62', x, .25, -.1, {r2: .25}); M.esf(.42, clima === 'otono' ? '#d9a04a' : '#5bbf8a', x, .85, -.1); M.esf(.28, clima === 'otono' ? '#e8873a' : '#6fd19b', x + .18, 1.1, .05) }
  const ps = [M.put('delivery_van', {x: 6.5, z: 8.4, h: 2.3, ry: Math.PI / 2})];
  if (clima === 'otono') ps.push(M.put('tree_autumn', {x: -6.5, z: 4.2, h: 4.2}), M.put('tree_autumn', {x: 7, z: 4.2, h: 4.5, ry: 1}), M.put('tree_autumn', {x: -18, z: 4.2, h: 4.4}), M.put('tree_autumn', {x: 17, z: 4.2, h: 4}));
  const mods = ['mini_female_d', 'mini_male_e', 'mini_male_b', 'mini_female_c'];
  for (let i = 0; i < peatones; i++) ps.push(peaton(M, mods[i % 4], {z: [3.2, 2.2, 1.6, 3.8][i % 4], x0: i % 2 ? 10 - i : -12 - i * 2, vel: i % 2 ? -.85 : .9}));
  await Promise.all(ps);
  const pre = {sol: 'mediodia', calor: 'mediodia', lluvia: 'lluvia', nubes: 'lluvia', otono: 'atardecer', tarde: 'atardecer'}[clima] || clima;
  luz(M, pre, {radio: 20, brillo: clima === 'calor' ? 1.12 : 1});
  if (clima === 'calor') { M.skyU.a.value.set('#3d9be6'); M.skyU.b.value.set('#ffe0b0'); M.R.toneMappingExposure = 1.02 }
  if (clima === 'lluvia') { lluvia(K, {centro: [0, 0, 4], area: [30, 11, 16], n: 2200}); salpicaduras(K, {centro: [0, .18, 2.6], area: [18, 4.5], n: 80});
    for (const [x, z, w] of [[-2, 2.6, 1.6], [3.4, 3.6, 1.2], [-7, 1.8, 2], [6.5, 2.2, 1.4], [0.5, 9.5, 3], [-5, 11, 2.4]]) charco(K, {x, z, y: z > 5 ? .04 : .18, w, d: w * .55});
    M.box(80, .02, 7, '#8e8a84', 0, .16, 1.5, {cast: false, x: {transparent: true, opacity: .35}}) }
  if (clima === 'otono') hojas(K, {centro: [0, 0, .5], area: [26, 7, 6], n: 140});
  if (sinArbol) M.S.traverse(o => { if (o.userData.ent && Math.abs(o.position.x - 7) < .1 && Math.abs(o.position.z - 4.2) < .1) o.visible = false });
  return {K, L} }
// fila que sale de la puerta, sigue la vereda y dobla la esquina del local
function puntosFila(n) { const pts = [];
  for (let i = 0; pts.length < n && i < 6; i++) pts.push([2.9 + i * .78, .65 + (i % 2) * .08, i === 0 ? Math.PI : -Math.PI / 2 - .25]);
  for (let i = 0; pts.length < n && i < 4; i++) pts.push([7.4 - i * .1, .1 - i * .8, -.2]);
  for (let i = 0; pts.length < n; i++) pts.push([6.9 - i * .7, -3.4 - (i % 2) * .1, Math.PI / 2 + .2]);
  return pts }

// ---------- dioramas flotantes (split screen) ----------
async function diorama(M, {x = 0, s = .42, clima = 'sol', fila = 0, color = '#f4b9c6', toldo, cartel = carteles.cucurucho, base = '#e9dccb', yogur = false, nieveOn = false, excl = []} = {}) {
  const K = kit(M), G = K.grupo(x, 0, 0, {s});
  K.rb(15, .8, 11, base, 0, -.4, 1.5, {parent: G, rad: .3}); K.rb(15.2, .2, 6, nieveOn ? '#f4f7fb' : clima === 'lluvia' ? '#8f9097' : '#d9cdb8', 0, .1, 2.4, {parent: G, rad: .08});
  const L = local(M, {x: 0, z: -2.5, cartel, interior: interiores.heladeria, color, toldo}); G.add(L.G); L.G.position.set(0, .2, -2.5);
  const ps = [];
  if (fila) { const pts = puntosFila(Math.min(fila, 6)).map(([px, pz, ry]) => [px - 2.4, pz + 1.2, ry]); ps.push(gente(M, pts, {parent: G, y: .2, excl})) }
  await Promise.all(ps);
  if (clima === 'lluvia') { lluvia(K, {parent: G, centro: [0, .2, 1.5], area: [14, 10, 10], n: 1400, vel: 12}); for (const [cx, cz] of [[-3, 3], [2, 4.2], [4.5, 2.6]]) charco(K, {parent: G, x: cx, z: cz, y: .22, w: 1.6, d: .8});
    for (const [cx, cy, cz, r] of [[-3, 9, 0, 3], [1, 9.5, .5, 3.4], [4.5, 9, -.5, 2.8], [-.5, 10, -2, 3]]) K.sp(r, '#6d7480', cx, cy, cz, {parent: G, s: [1.3, .45, 1], seg: 16, cast: true}) }
  if (nieveOn) { nieve(K, {parent: G, centro: [0, .2, 1.5], area: [14, 10, 10], n: 1200, tam: .09}); K.rb(9.6, .25, 2, '#ffffff', 0, 4.5, -.3, {parent: G, rad: .1});
    L.G.traverse(l => { if (l.isPointLight) l.intensity = 0 }) }
  if (yogur) { globos(K, {parent: G, x: -4.2, y: .2, z: .6, n: 6}); globos(K, {parent: G, x: 4.2, y: .2, z: .6, n: 6, seed: 5}); cartelDescuento(K, {parent: G, x: 0, y: 4.95, z: -.42}) }
  return {G, L} }

export const TOMAS = {
  // tarjeta de nivel: órbita lenta a la calle (clima: nubes | sol | otono)
  async n2_calle_nivel(M, p) { await barrio(M, {clima: p.clima || 'sol', peatones: 2}); M.foco.set(0, 2, 0);
    return {dur: p.dur, camara(t) { const a = .55 - t / p.dur * .5; M.cam.position.set(Math.sin(a) * 17, 6.5 - t / p.dur, 2 + Math.cos(a) * 17); M.cam.lookAt(0, 1.8, 0) }} },

  // "June. You open your bank statement": inserto del teléfono con la app del banco, filas de −$0.23 que pasan
  async n2_extracto_banco(M, p) { const K = kit(M); await setHeladeria(M, {estacion: 'verano'}); luz(M, 'interiorNoche', {radio: 10});
    const filas = []; for (let i = 0; i < 18; i++) filas.push(i % 3 === 1 ? [1, '+$5.00'] : [-1, '−$0.23']);
    const tx = texBanco(K, {saldo: '$28,961', filas, alto: 2048}); tx.repeat.set(1, .5); tx.offset.set(0, .5);
    const {g, pan} = telefono(K, tx, {x: 4.55, y: .8, z: -1.45, rx: -Math.PI / 2, rz: .5, s: 1.2}); pan.material.emissiveIntensity = .55;
    PR.monedas(K, {x: 4.2, y: .78, z: -1.55, n: 4, r: .045}); PR.calculadora(K, {x: 4.75, y: .78, z: -1.05, ry: -.4, cifra: '0.23'});
    const l = new M.THREE.PointLight('#bfe0ff', 2.2, 2.5); l.position.set(4.55, 1.3, -1.3); M.S.add(l); M.foco.set(4.55, .8, -1.45);
    K.tick(t => tx.offset.y = .5 - .45 * u01(t, .3, p.dur));
    return viaje(M, p, [4.25, 1.85, -.55], [4.4, 1.5, -.9], {mA: [4.55, .8, -1.45], mB: [4.57, .8, -1.47]}) },

  // "every tap costs you 2.6% + 10¢": el lector de tarjetas; cada pago hace saltar una moneda que se va volando
  // v: medio (clienta + lector + TÚ) | macro (el lector a pantalla completa)
  async n2_lector_tarjeta(M, p) { const K = kit(M), v = p.v || 'medio'; const {marcas: m} = await setHeladeria(M, {estacion: 'verano'}); luz(M, 'interior', {radio: 10});
    const [cl, yo] = await Promise.all([extra(M, 'mini_female_c', {x: 1.05, y: 0, z: -.32, ry: Math.PI + .25, h: 1.5, tramos: [[0, 'idle'], [.2, 'interact-right'], [p.dur * .55, 'idle'], [p.dur * .6, 'interact-right']]}),
      tu(M, {...m.caja, x: -.4, ry: .5, look: 'helado', tramos: [[0, 'idle']]}),
      gente(M, [[-.3, .25, Math.PI + .2], [-1.1, .55, Math.PI + .1]], {excl: ['mini_female_c']})]);
    enMano(M, cl, g => telefono(K, T.icono(K, 'tarjeta', {fondo: '#d9f0ff', forma: 'cuadrado'}), {parent: g, s: .45, rx: -.4}));
    caraDibujada(M, yo, 'feliz');
    const ts = v === 'macro' ? [.5, 1.5, 2.5, 3.5, 4.5].map(x => x * p.dur / 5) : [.25, .5, .75, .95].map(x => x * p.dur);
    monedasVuelan(K, {desde: [.85, 1.03, -1.15], hacia: v === 'macro' ? [1.6, 2.2, -.4] : [2.6, 2.7, .2], ts, vuelo: v === 'macro' ? 1.1 : 1.4, alto: .5, r: v === 'macro' ? .035 : .05});
    // pantalla del lector: destello verde en cada cobro
    const pant = K.bx(.1, .004, .07, K.mat('#7dffb0', {e: '#2fae74', ei: 2}), .85, 1.008, -1.21, {cast: false}); pant.rotation.y = -.4; K.tick(t => pant.visible = ts.some(x => t > x - .2 && t < x + .25));
    if (v === 'macro') { M.foco.set(.85, 1.0, -1.15); return viaje(M, p, [.3, 1.38, -.4], [.45, 1.27, -.58], {mA: [.85, 1.02, -1.15], mB: [.9, 1.08, -1.1]}) }
    M.cam.fov = 44; M.cam.updateProjectionMatrix(); M.foco.set(1.0, 1.2, -.5); return viaje(M, p, [1.75, 2.45, -3.15], [1.55, 2.3, -2.9], {mA: [.95, 1.15, -.5], mB: [.85, 1.1, -.6]}) },

  // "$4.10 is really $3.92": un cucurucho girando en primer plano; una moneda se le escapa
  async n2_cono_margen(M, p) { const K = kit(M); await setHeladeria(M, {estacion: 'verano'}); luz(M, 'interior', {radio: 10});
    const g = K.grupo(-.25, .95, -1.1); const c = PR.cucurucho(K, {parent: g, s: 1.45, gustos: [P.rosaFuerte, P.menta]}); K.cy(.16, .02, P.blanco, 0, .01, 0, {parent: g});
    K.panel(.3, .15, T.precio(K, '$5', {fondo: P.manteca}), .3, .12, .1, {parent: g, ei: .4, ry: -.3});
    monedasVuelan(K, {desde: [-.25, 1.62, -1.1], hacia: [.7, 2.4, -.3], ts: [p.dur * .35], vuelo: 1.3, alto: .3, r: .05});
    K.tick(t => g.rotation.y = t * .9); M.foco.set(-.25, 1.2, -1.1);
    return viaje(M, p, [.45, 1.5, .3], [.25, 1.45, .1], {mA: [-.25, 1.32, -1.1], mB: [-.25, 1.36, -1.1]}) },

  // "over the whole year... $7,428": corte sin techo; un chorro de monedas sale del lector y se va por el techo
  async n2_fuga_monedas(M, p) { const K = kit(M); const {marcas: m} = await setHeladeria(M, {estacion: 'verano', techo: false}); luz(M, 'interior', {radio: 11});
    await Promise.all([tu(M, {...m.caja, x: .5, look: 'helado', tramos: [[0, 'idle']]}), extra(M, DANI[0], {...m.detras, look: DANI[1], tramos: [[0, 'interact-right']]}),
      gente(M, [[1.0, -.35, Math.PI], [1.8, .3, Math.PI + .4], [2.6, .9, Math.PI + .6], [-1.2, -.3, Math.PI], [2.6, 1.2, -Math.PI / 2, 'walk']], {excl: [DANI[0]]})]);
    chorroMonedas(K, {desde: [.85, 1.05, -1.15], hacia: [-3.5, 7.5, -6], n: 60, ritmo: .5, alto: 1.2, r: .15}); M.foco.set(-.5, 1, -1);
    return viaje(M, p, [5.5, 9.5, 9.5], [7.5, 11.5, 8.5], {mA: [-1.6, 1.4, -1.6], mB: [-2.2, 2.6, -2.4]}) },

  // "Nobody sends you an invoice. It just never arrives": el buzón vacío frente al local, del día a la tarde
  async n2_buzon(M, p) { const K = kit(M); await barrio(M, {clima: 'manana', peatones: 0, sinArbol: true}); buzon(K, {x: 5.6, z: 1.3, ry: -.35});
    const mz = mezclaLuz(M, 'manana', 'atardecer'); K.tick(t => mz(u01(t, 0, p.dur))); M.foco.set(5.6, 1.3, 1.3);
    return viaje(M, p, [7.6, 1.6, 5.4], [7.0, 1.45, 3.9], {mA: [5.2, 1.4, 1.1], mB: [5.4, 1.35, 1.2]}) },

  // "the last weekend of June, it rains": la calle vacía bajo la lluvia (v: dolly | charco)
  async n2_lluvia_calle(M, p) { const K = kit(M), v = p.v || 'dolly'; await barrio(M, {clima: 'lluvia', peatones: 0, autos: v !== 'charco'});
    relampagos(M, K, v === 'dolly' ? [p.dur * .3, p.dur * .38] : [p.dur * .7]);
    if (v === 'charco') { M.foco.set(-1.5, 1.4, 0); return viaje(M, p, [4.6, 4.2, 16], [3.2, 3.6, 14], {mA: [-1, 1.6, 0], mB: [-1.2, 1.5, 0]}) }
    M.foco.set(-1, 2, 0); return viaje(M, p, [-6, 3.2, 17], [-3, 2.4, 11], {mA: [-.5, 2.4, 0], mB: [-.8, 2.0, 0]}) },

  // TÚ en la puerta mirando la lluvia (primer plano, cara arriba)
  async n2_tu_puerta_lluvia(M, p) { const K = kit(M); await barrio(M, {clima: 'lluvia', peatones: 0});
    const yo = await tu(M, {x: 2.85, y: .15, z: .05, ry: -.12, h: 1.55, look: 'helado', tramos: [[0, 'idle']]}); caraDibujada(M, yo, 'triste', {lagrimas3d: false});
    luzVidriera(M, 2.9, 2.0, 1.2, {int: 3, alcance: 4}); M.foco.set(2.85, 1.3, .05); relampagos(M, K, [p.dur * .6]);
    return viaje(M, p, [2.35, 1.2, 3.5], [2.55, 1.25, 2.7], {mA: [2.85, 1.35, .05], mB: [2.85, 1.3, .05]}) },

  // fin de junio: time-lapse de la lluvia al sol, la gente vuelve
  async n2_timelapse_sol(M, p) { const K = kit(M); await barrio(M, {clima: 'mediodia', peatones: 4}); const ll = lluvia(K, {centro: [0, 0, 4], area: [30, 11, 16], n: 1600});
    const mz = mezclaLuz(M, 'lluvia', 'mediodia'); K.tick(t => { const u = u01(t, 0, p.dur * .7); mz(u); ll.visible = u < .5 });
    await gente(M, puntosFila(5)); M.foco.set(1.5, 1.5, 0);
    return viaje(M, p, [-7, 4.5, 15], [-2.5, 3.2, 12], {mA: [1, 2.2, 0], mB: [1.5, 1.8, 0]}) },

  // split screen de dos dioramas: modo lluvia (sábado de sol vs sábado de lluvia) | yogur (su fila con globos vs tu local a medias)
  // | estaciones (verano vs invierno; viga: barra roja de costos fijos sobre pilas de billetes 30 vs 9)
  async n2_split(M, p) { const K = kit(M), modo = p.modo || 'lluvia'; luz(M, 'manana', {radio: 16});
    if (modo === 'lluvia') { await Promise.all([diorama(M, {x: -3.4, fila: 6}), diorama(M, {x: 3.4, clima: 'lluvia', color: '#c9a3ae', toldo: ['#8f7f8a', '#d9d4dc']})]) }
    if (modo === 'yogur') { await Promise.all([diorama(M, {x: -3.4, fila: 6, color: '#cdb6f0', toldo: ['#8b6fd6', '#fff8f0'], cartel: cartelYogur, yogur: true, base: '#e4dcf2'}), diorama(M, {x: 3.4, fila: 1})]);
      confeti(K, {centro: [-3.4, 2.2, .3], t0: .2, n: 220, radio: 2.2}) }
    if (modo === 'estaciones') { await Promise.all([diorama(M, {x: -3.4, fila: 5}), diorama(M, {x: 3.4, nieveOn: true, color: '#e2b4c2', toldo: ['#9aa7bb', '#e9eef5'], base: '#e4e9f0'})]);
      if (p.viga) { const pil = []; for (const [x, v] of [[-3.4, 30], [3.4, 9]]) { const g = PR.pilaBilletes(K, {x, y: 0, z: 2.3, alto: v * .045, w: .6, d: .3}); pil.push(g) }
        const viga = K.rb(13.6, .09, .14, K.mat(P.rojo, {e: P.rojo, ei: .35}), 0, 10 * .045, 2.3, {}); const ic = K.panel(.36, .36, T.icono(K, 'llave', {fondo: '#ffffff'}), 0, 10 * .045 + .26, 2.39, {ei: .5, alpha: true});
        K.tick(t => { pil.forEach((g, i) => g.scale.y = Math.max(.001, es(u01(t, .1 + i * .15, p.dur * .45)))); const u = u01(t, p.dur * .35, p.dur * .55); const y = 10 * .045 + (1 - ease(u)) * 2.5; viga.position.y = y; ic.position.y = y + .26; viga.visible = ic.visible = t > p.dur * .3 }) } }
    // divisor blanco entre los dos dioramas
    K.rb(.08, 6, .08, '#ffffff', 0, 2, 2.6, {e: '#ffffff', ei: .6, cast: false}); M.foco.set(0, 1, 0);
    return viaje(M, p, [-.6, 4.4, 13.6], [.6, 3.8, 12.6], {mA: [0, 1.15, 0], mB: [0, 1.1, 0]}) },

  // julio: la fila da la vuelta a la esquina (v: esquina = grúa alta | grua = sube al cielo de la tarde)
  async n2_julio_fila_esquina(M, p) { const v = p.v || 'esquina'; await barrio(M, {clima: v === 'grua' ? 'tarde' : 'calor', peatones: 2, sinArbol: true});
    M.box(2.6, .24, 5, '#d9cdb8', 6.4, .02, -3.2, {cast: false}); await gente(M, puntosFila(14), {});
    M.foco.set(4, 1, -.5);
    if (v === 'grua') return viaje(M, p, [12, 3, 10], [14, 12, 16], {mA: [3.5, 1.4, -1], mB: [2, 1, -2]});
    return viaje(M, p, [14, 6.5, 10], [12.5, 8.5, 12], {mA: [4.2, 1, -1.2], mB: [4.6, 1, -1.6]}) },

  // Dani en el mostrador sin parar (v: medio | cu = primer plano mientras habla)
  async n2_dani_agotada(M, p) { const K = kit(M), v = p.v || 'medio'; const {marcas: m} = await setHeladeria(M, {estacion: 'verano'}); luz(M, 'interior', {radio: 10});
    const da = v === 'cu' ? [[0, 'emote-no'], [p.dur * .45, 'interact-right'], [p.dur * .8, 'emote-no']] : [[0, 'interact-right']];
    const dx = v === 'cu' ? 1.35 : -2.2;
    const [d, yo] = await Promise.all([extra(M, DANI[0], {...m.detras, x: dx, ry: v === 'cu' ? .1 : 0, look: DANI[1], tramos: da}),
      tu(M, {...m.caja, x: v === 'cu' ? -1.2 : .1, look: 'helado', ry: -.3, tramos: [[0, 'interact-left']]}),
      gente(M, v === 'cu' ? [[2.2, 1.2, Math.PI + .6], [3.0, 1.8, Math.PI + .7]] : [[-3.6, -.2, Math.PI], [-.9, -.15, Math.PI + .2], [.2, .4, Math.PI + .3], [1.2, .8, Math.PI + .5], [2.2, 1.3, Math.PI + .6], [3.0, 1.9, Math.PI + .7]], {excl: [DANI[0]]})]);
    caraDibujada(M, d, 'shock');
    // gotitas de sudor
    const gs = [0, 1, 2].map(i => K.sp(.03, K.mat('#9fdcff', {e: '#7fc7ff', ei: .5}), 0, 0, 0, {cast: false})); K.tick(t => gs.forEach((g, i) => { const u = (t * .9 + i / 3) % 1; g.position.set(dx + (i - 1) * .22 + .06, 1.75 - u * .35, -2.05); g.scale.setScalar(1 - u * .5) }));
    if (v === 'cu') { M.foco.set(1.35, 1.35, -2.2); return viaje(M, p, [1.85, 1.62, 1.0], [1.75, 1.6, .6], {mA: [1.35, 1.08, -2.2], mB: [1.35, 1.1, -2.2]}) }
    M.foco.set(-2.2, 1.3, -2.2); return viaje(M, p, [1.0, 3.5, 4.6], [-.4, 3.2, 3.9], {mA: [-1.8, 1.1, -1.8], mB: [-2.1, 1.15, -1.9]}) },

  // "you hire a summer helper": el ayudante entra por la puerta; Dani respira
  async n2_ayudante(M, p) { const K = kit(M); const {marcas: m} = await setHeladeria(M, {estacion: 'verano'}); luz(M, 'interior', {radio: 10});
    const [ay, yo, d] = await Promise.all([extra(M, AYUDANTE[0], {x: 5.3, y: 0, z: -1.4, ry: -Math.PI / 2 - .3, look: AYUDANTE[1], tramos: [[0, 'walk'], [p.dur * .55, 'emote-yes']], upd: (t, o) => { const u = u01(t, 0, p.dur * .55); o.position.x = lerp(5.3, 3.2, u); o.position.z = lerp(-1.4, -.6, u) }}),
      tu(M, {x: 2.2, y: 0, z: -.2, ry: Math.PI / 2 - .2, look: 'helado', tramos: [[0, 'idle'], [p.dur * .5, 'interact-right']]}),
      extra(M, DANI[0], {...m.detras, look: DANI[1], tramos: [[0, 'interact-right'], [p.dur * .6, 'emote-yes']]}),
      gente(M, [[-2.3, -.3, Math.PI], [-1.3, -.2, Math.PI + .2], [-.3, .4, Math.PI + .3]], {excl: [DANI[0], AYUDANTE[0]]})]);
    caraDibujada(M, yo, 'feliz'); caraDibujada(M, d, 'feliz'); M.foco.set(2.8, 1.1, -.5);
    return viaje(M, p, [4.2, 2.3, 6.2], [3.2, 2.0, 5.2], {mA: [2.4, 1.1, -.9], mB: [2.6, 1.1, -.9]}) },

  // la inspectora (v: entra | heladera | lavamanos | habla | sello)
  async n2_inspectora(M, p) { const K = kit(M), v = p.v || 'entra'; const {marcas: m} = await setHeladeria(M, {estacion: 'verano'}); luz(M, 'interior', {radio: 10});
    PR.relojPared(K, {x: -4.4, y: 3.05, z: -3.37, r: .29, marco: P.menta, h: 11, m: 0}); lavamanos(K, {x: 3.0, z: -3.32});
    if (v === 'sello') { const g = K.grupo(.08, .955, -.92, {ry: .25}); K.rb(.34, .02, .46, P.maderaOsc, 0, .01, 0, {parent: g, rad: .01});
      K.panel(.3, .4, textoCanvas(K, 300, 400, (c, w, h) => { c.fillStyle = '#fffdf6'; c.fillRect(0, 0, w, h); c.fillStyle = '#2d4f8a'; c.fillRect(0, 0, w, 50); c.fillStyle = '#c9ced6'; for (let i = 0; i < 6; i++) { c.fillRect(24, 80 + i * 30, 150, 9); c.fillRect(w - 70, 80 + i * 30, 46, 9) }
        c.fillStyle = '#e4513f'; c.font = '900 64px Arial'; c.textAlign = 'center'; c.fillText('$150', w / 2, 340) }), 0, .022, 0, {parent: g, rx: -Math.PI / 2, ei: .2});
      const marca = K.panel(.2, .2, textoCanvas(K, 256, 256, (c, w) => { c.strokeStyle = 'rgba(228,81,63,.92)'; c.lineWidth = 18; c.beginPath(); c.arc(w / 2, w / 2, w * .42, 0, 7); c.stroke(); c.lineWidth = 26; c.beginPath(); c.moveTo(70, 70); c.lineTo(186, 186); c.moveTo(186, 70); c.lineTo(70, 186); c.stroke() }), .03, .024, -.06, {parent: g, rx: -Math.PI / 2, ei: .4, alpha: true});
      const se = K.grupo(.03, .3, -.06, {parent: g}); K.cy(.08, .05, P.rojo, 0, 0, 0, {parent: se}); K.cy(.03, .16, P.maderaOsc, 0, .1, 0, {parent: se}); K.sp(.05, P.maderaOsc, 0, .2, 0, {parent: se});
      const tg = p.dur * .3; K.tick(t => { const d = t - tg; se.position.y = d < 0 ? .3 + Math.max(0, -d) * .1 : d < .12 ? .3 - d / .12 * .27 : d < .4 ? .03 : .03 + (d - .4) * .8; marca.visible = d > .1 });
      M.foco.set(.08, .98, -.92); return viaje(M, p, [.25, 1.8, -.15], [.2, 1.6, -.4], {mA: [.08, .97, -.92], mB: [.09, .97, -.93]}) }
    const pos = {entra: null, heladera: [-4.45, -2.1, -.6, 'interact-right'], lavamanos: [4.15, -2.45, -1.2, 'interact-left'], habla: [3.8, -2.2, -.45, 'emote-no']}[v];
    const tram = v === 'habla' ? [[0, 'emote-no'], [p.dur * .35, 'interact-left'], [p.dur * .7, 'idle']] : [[0, pos ? pos[3] : 'walk'], ...(pos ? [] : [[p.dur * .7, 'idle']])];
    const [ins, yo] = await Promise.all([extra(M, INSPECTORA[0], {x: pos ? pos[0] : 5.4, y: v === 'heladera' ? .2 : 0, z: pos ? pos[1] : -2.1, ry: pos ? pos[2] : -Math.PI / 2 + .4, look: INSPECTORA[1], tramos: tram,
        upd: pos ? null : (t, o) => { const u = u01(t, 0, p.dur * .7); o.position.x = lerp(5.4, 3.3, u); o.position.z = lerp(-2.1, -2.05, u) }}),
      tu(M, {...m.caja, x: v === 'heladera' ? 1.2 : -.5, ry: v === 'entra' ? .5 : .9, look: yoMancha, tramos: [[0, 'idle']]})]);
    enMano(M, ins, g => tablaClip(K, g), {lado: 'left'}); if (v === 'heladera') enMano(M, ins, g => { K.cy(.008, .12, P.acero, 0, -.05, .02, {parent: g, m: .8}); K.rb(.04, .06, .02, P.blanco, 0, .03, .02, {parent: g}) });
    caraDibujada(M, yo, 'shock');
    // manchas en el delantal
    const torso = yo.getObjectByName('torso'); if (torso) for (const [x, y, c] of [[.05, .06, '#8a5a44'], [-.06, .12, P.rosaFuerte], [.02, .0, '#8a5a44']]) K.sp(.018, c, x, y, .125, {parent: torso, s: [1, .8, .3]});
    if (v === 'entra') { M.foco.set(3.6, 1, -2.0); return viaje(M, p, [.2, 2.1, 4.2], [.9, 2.0, 3.4], {mA: [2.2, 1.15, -1.8], mB: [2.6, 1.15, -1.9]}) }
    if (v === 'heladera') { M.foco.set(-4.6, 1.3, -2.3); return viaje(M, p, [-3.5, 1.8, .7], [-3.7, 1.75, .35], {mA: [-4.8, 1.2, -2.3], mB: [-4.9, 1.15, -2.4]}) }
    if (v === 'lavamanos') { M.foco.set(3.0, 1.2, -3.1); return viaje(M, p, [1.3, 1.8, -.45], [1.55, 1.7, -.8], {mA: [3.5, 1.15, -3.0], mB: [3.55, 1.12, -3.0]}) }
    M.foco.set(3.8, 1.3, -2.2); return viaje(M, p, [2.2, 1.7, .9], [2.4, 1.65, .5], {mA: [3.5, 1.1, -2.4], mB: [3.55, 1.12, -2.4]}) },

  // agosto, ola de calor (v: termometro | fila | atardecer)
  async n2_ola_calor(M, p) { const K = kit(M), v = p.v || 'termometro'; await barrio(M, {clima: v === 'atardecer' ? 'tarde' : 'calor', peatones: v === 'atardecer' ? 4 : 1, sinArbol: true});
    termometro(K, {x: -2.6, z: 2.5, ry: .25}); M.box(2.6, .24, 5, '#d9cdb8', 6.4, .02, -3.2, {cast: false});
    if (v !== 'atardecer') await gente(M, puntosFila(v === 'fila' ? 16 : 10)); else await gente(M, puntosFila(4));
    if (v === 'termometro') { M.foco.set(-2.6, 2.2, 2.5); return viaje(M, p, [-1.0, 1.4, 6.8], [-1.6, 2.1, 5.6], {mA: [-2.6, 2.2, 2.5], mB: [-2.6, 2.4, 2.5]}) }
    if (v === 'fila') { M.foco.set(4, 1, 0); return viaje(M, p, [-8, 3.2, 12], [-6, 4.5, 13.5], {mA: [3, 1.2, -.5], mB: [4, 1.0, -1]}) }
    M.foco.set(1, 1.5, 0); return viaje(M, p, [-3, 2.4, 12], [-1, 3.4, 14], {mA: [1, 2, 0], mB: [1.4, 2.4, 0]}) },

  // el compresor muere en el sábado más lleno. fase: muere (evento) | derrite (después). v: frente | tu | clientes | vitrina
  async n2_compresor_humo(M, p) { const K = kit(M), fase = p.fase || 'muere', v = p.v || (fase === 'muere' ? 'frente' : 'tu');
    const {marcas: m} = await setHeladeria(M, {estacion: 'verano'}); luz(M, 'interior', {radio: 10}); const cerca = v === 'tu' || v === 'vitrina';
    const [yo, d] = await Promise.all([tu(M, {...m.detras, x: -2.5, ry: v === 'tu' ? Math.PI / 2 - .35 : 0, look: 'helado', tramos: fase === 'muere' ? [[0, 'interact-right'], [p.dur * .45, 'emote-no']] : [[0, 'emote-no']]}),
      extra(M, DANI[0], {...m.detras, x: v === 'tu' ? .6 : -.8, look: DANI[1], tramos: [[0, 'interact-right'], [p.dur * .5, 'idle']]}),
      gente(M, [[-2.4, -.25, Math.PI], [-1.5, -.2, Math.PI + .15], [-.5, .2, Math.PI + .3, 'emote-no'], [.6, .5, Math.PI + .3], [1.6, 1.0, Math.PI + .5], [2.6, 1.5, Math.PI + .6, 'emote-no'],
        [3.6, 1.9, Math.PI + .7], [-3.2, .7, Math.PI - .3], [-1.9, 1.3, Math.PI], [-.6, 1.6, Math.PI + .2, 'emote-no'], [.8, 2.2, Math.PI + .3], [2.2, 2.6, Math.PI + .5]].filter(([x, z]) => !(cerca && z < 1.4 && x < -.8) && !(v === 'frente' && z > .6 && x < 1.2)), {excl: [DANI[0]]})]);
    caraDibujada(M, yo, fase === 'muere' ? 'wow' : 'shock'); caraDibujada(M, d, 'shock');
    const ev = fase === 'muere' ? p.dur * (p.ev ?? .22) : -1;
    // vitrina: bochas que se derriten, la tira de luz que se apaga, chorreaduras y charquitos
    const vit = M.S.children.find(o => o.isGroup && Math.abs(o.position.x + 2.2) < 1e-3 && Math.abs(o.position.y - .95) < 1e-3 && Math.abs(o.position.z + 1.3) < 1e-3);
    const bochas = [], led = []; vit?.children.forEach(c => { if (c.geometry?.type === 'SphereGeometry') bochas.push([c, c.position.y, c.scale.x]); if (c.material?.emissive && c.material.emissive.getHex() && Math.abs(c.position.z - .33) < .01) { c.material = c.material.clone(); led.push(c) } });
    const r = rnd(8), cols = [P.rosa, '#8a5a44', P.menta, P.manteca, P.lila, '#ff9a8a'], gotas = [];
    for (let i = 0; i < 9; i++) { const x = -3.6 + i * .35 + r() * .1, c = cols[i % cols.length]; const gt = K.cy(.025, 1, c, x, .95, -.9, {r: .3, cast: false}); const ch = K.cy(.12, .01, K.mat(c, {r: .2}), x, .012, -.75 + r() * .2, {cast: false}); ch.scale.set(1, 1, .6); gotas.push([gt, ch, .25 + r() * .45, r() * .4]) }
    const m0 = fase === 'muere' ? 0 : .45;
    const luces = []; M.S.traverse(o => { if (o.isPointLight) luces.push([o, o.intensity]) }); const h0 = M.hemi.intensity;
    K.tick(t => { const mt = Math.min(1, m0 + (ev >= 0 ? Math.max(0, t - ev - .4) * .2 : t * .12));
      for (const [b, y0, s0] of bochas) { b.scale.set(s0 * (1 + mt * .45), .55 * (1 - mt * .62), s0 * (1 + mt * .45)); b.position.y = y0 - mt * .03 }
      const off = ev < 0 || t > ev; for (const l of led) l.material.emissiveIntensity = off ? 0 : .3;
      gotas.forEach(([g, ch, L, d0]) => { const u = Math.max(0, mt - d0 * .5); g.scale.y = Math.max(.001, u * L); g.position.y = .95 - u * L / 2; g.visible = u > 0; ch.visible = u > .2; ch.scale.x = ch.scale.z = .3 + u * 1.6 });
      let f = 1; if (ev >= 0 && t > ev && t < ev + .9) { const k = Math.floor((t - ev) * 22); f = [0.15, 1, .1, .7, .05, 1, .3, 1, .6, 1][k % 10] }
      for (const [l, i0] of luces) l.intensity = i0 * f; M.hemi.intensity = h0 * (.55 + .45 * f) });
    humo(K, {x: -3.3, y: .95, z: -1.5, t0: ev >= 0 ? ev : -3, n: 20, alto: 2.6, tam: cerca ? .1 : .17, color: '#555a66', deriva: [-.2, 0, -.6]}); if (v !== 'tu') humo(K, {x: -1.3, y: .95, z: -1.5, t0: ev >= 0 ? ev + .3 : -2, n: 12, alto: 1.8, tam: cerca ? .07 : .12, color: '#6b707c', deriva: [.2, 0, -.6]});
    if (ev >= 0) chispas(K, {x: -2.2, y: .55, z: -.9, t0: ev}), chispas(K, {x: -1.4, y: .5, z: -.9, t0: ev + .25, n: 16});
    if (v === 'frente') { M.foco.set(-2.2, 1.2, -1.3); return viaje(M, p, [-1.0, 3.9, 4.6], [-1.8, 3.6, 3.2], {mA: [-2.0, 1.1, -1.4], mB: [-2.2, 1.15, -1.5]}) }
    if (v === 'tu') { M.foco.set(-2.5, 1.45, -2.2); return viaje(M, p, [-.15, 1.7, -1.35], [-.4, 1.66, -1.5], {mA: [-2.5, 1.18, -2.1], mB: [-2.5, 1.2, -2.1]}) }
    if (v === 'clientes') { M.foco.set(.5, 1.2, 1.0); return viaje(M, p, [5.2, 3.3, 3.2], [5.0, 3.4, 2.6], {mA: [-.8, 1.0, .3], mB: [-1.0, 1.1, .2]}) }
    M.foco.set(-2.2, 1.0, -1.3); return viaje(M, p, [-1.5, 1.42, -.15], [-2.0, 1.36, -.25], {mA: [-2.2, 1.0, -1.15], mB: [-2.4, 1.0, -1.15]}) },

  // el técnico de urgencia: panel abierto, compresor viejo en el piso, tacho con helado perdido
  async n2_tecnico(M, p) { const K = kit(M); await setHeladeria(M, {estacion: 'verano'}); luz(M, 'interior', {radio: 10});
    K.bx(1.3, .55, .04, '#1d2030', -2.2, .42, -.93, {cast: false}); K.rb(1.3, .55, .05, P.rosa, -3.25, .35, -.4, {ry: -.6, rad: .02});
    const cp = K.grupo(-1.5, 0, -.25); K.rb(.45, .38, .35, '#2b2f3d', 0, .19, 0, {parent: cp}); K.cy(.12, .3, '#3a3f4b', 0, .5, 0, {parent: cp}); K.to(.12, .02, '#c77b3a', .12, .45, .1, {parent: cp, arc: Math.PI}); vapor(K, {x: -1.5, y: .55, z: -.25, n: 6, alto: .8, tam: .08});
    const caja = K.grupo(-3.0, 0, .3, {ry: .4}); K.rb(.5, .22, .26, P.rojo, 0, .11, 0, {parent: caja}); K.rb(.3, .04, .04, P.tinta, 0, .26, 0, {parent: caja});
    PR.tacho(K, {x: -.4, z: -.3, color: P.grisOsc}); for (const [x, c] of [[-.45, P.rosa], [-.32, '#8a5a44'], [-.4, P.menta]]) K.sp(.09, c, x, .6, -.3 + (x + .4) * 1.5, {s: [1, .6, 1]});
    const [tc, yo] = await Promise.all([extra(M, TECNICO[0], {x: -2.2, y: 0, z: -.35, ry: Math.PI, look: TECNICO[1], tramos: [[0, 'crouch'], [p.dur * .5, 'interact-right']]}),
      tu(M, {x: -3.5, y: 0, z: .5, ry: .7, look: 'helado', tramos: [[0, 'idle']]})]);
    caraDibujada(M, yo, 'triste', {lagrimas3d: false}); M.foco.set(-2, .8, -.4);
    return {dur: p.dur, camara(t) { const a = 1.0 - es(u01(t, 0, p.dur)) * .5; M.cam.position.set(-1.9 + Math.sin(a) * 4.2, 1.9, -.6 + Math.cos(a) * 4.2); M.cam.lookAt(-1.8, .7, -.5) }} },

  // "It feels like you're winning": de noche, TÚ mira el saldo en el teléfono y festeja
  async n2_tu_celebra(M, p) { const K = kit(M); const {marcas: m} = await setHeladeria(M, {estacion: 'verano'}); luz(M, 'interiorNoche', {radio: 10});
    const yo = await tu(M, {...m.caja, x: 1.25, ry: -.1, look: 'helado', tramos: [[0, 'holding-right'], [p.dur * .5, 'emote-yes']]}); caraDibujada(M, yo, 'feliz');
    enMano(M, yo, g => telefono(K, texBanco(K, {saldo: '$48,437', verde: true, filas: [[1, '+$7,430'], [-1, '−$3,200'], [1, '+$12,046']]}), {parent: g, s: .45, rx: -.5, ry: Math.PI}));
    const l = new M.THREE.PointLight('#cfe8ff', 4, 3); l.position.set(1.25, 1.6, -1.2); M.S.add(l); M.foco.set(1.25, 1.45, -2.2);
    return viaje(M, p, [1.75, 1.65, 1.1], [1.55, 1.62, .2], {mA: [1.25, 1.2, -2.2], mB: [1.25, 1.25, -2.2]}) },

  // septiembre: chicos con mochila vuelven a la escuela, otoño en la calle
  async n2_septiembre_calle(M, p) { const K = kit(M); await barrio(M, {clima: 'otono', peatones: 0});
    const kids = await Promise.all([[-5, 2.6, .9], [-6.5, 3.3, .95], [4, 2.0, -.85], [-8, 1.9, .9]].map(([x0, z, vel], i) => peaton(M, ['mini_male_a', 'mini_female_c', 'mini_male_b', 'mini_female_f'][i], {x0, z, vel, h: 1.15})));
    kids.forEach((k, i) => { const torso = k.getObjectByName('torso'); if (torso) K.rb(.2, .22, .1, [P.rojo, P.azul, P.manteca, P.verde][i], 0, .1, -.13, {parent: torso, rad: .03}) });
    M.foco.set(0, 1.2, 2.5); return viaje(M, p, [-6, 2.2, 12.5], [-3.5, 2.4, 12], {mA: [-1.5, 1.4, 2], mB: [0, 1.6, 1.5]}) },

  // la playa vacía en un día de semana
  async n2_septiembre_playa_vacia(M, p) { const K = kit(M); luz(M, 'manana', {radio: 22});
    M.box(200, .2, 200, '#ead7ae', 0, -.1, 0, {cast: false}); const mar = K.bx(200, .05, 120, K.mat('#4fb3d9', {r: .15, m: .1, e: '#2a8fc0', ei: .15}), 0, .02, -72, {cast: false, recv: true});
    const olas = []; for (let i = 0; i < 6; i++) olas.push(K.rb(60, .04, .25, K.mat('#ffffff', {e: '#ffffff', ei: .3}), 0, .06, -12 - i * 3, {cast: false}));
    K.tick(t => olas.forEach((o, i) => { const u = ((t * .12 + i / 6) % 1); o.position.z = -30 + u * 18.5; o.scale.x = .5 + u * .5 }));
    const r = rnd(6); for (let i = 0; i < 6; i++) { const x = -12 + i * 4.6 + r() * 1.5, z = -4 + r() * 5; K.cy(.04, 2.2, P.blanco, x, 1.1, z); K.co(.2, 1.2, [P.rojo, P.manteca, P.azul, P.rosaFuerte][i % 4], x, 1.8, z, {rx: Math.PI}) }
    const tw = K.grupo(5, 0, -2); for (const [dx, dz] of [[-.6, -.6], [.6, -.6], [-.6, .6], [.6, .6]]) K.cy(.06, 2.4, P.blanco, dx, 1.2, dz, {parent: tw}); K.rb(1.6, .2, 1.6, P.blanco, 0, 2.5, 0, {parent: tw}); K.rb(1.6, 1.1, .1, P.rojo, 0, 3.1, -.75, {parent: tw}); K.co(1.3, .6, P.rojo, 0, 3.9, 0, {parent: tw, seg: 4});
    await Promise.all([M.put('tree_palm', {x: -16, z: 4, h: 6}), M.put('tree_palm', {x: 14, z: 5, h: 5.5, ry: 1}), M.put('tree_palm', {x: 18, z: 2, h: 6.5}), M.put('shiba', {x: -4, z: 1.5, h: .55, ry: Math.PI / 2, upd: (t, o) => o.position.x = -6 + .7 * t}),
      peaton(M, 'mini_male_e', {x0: -6.8, z: 1.2, vel: .7, h: 1.5, y: 0})]);
    M.foco.set(0, 1, 0); return viaje(M, p, [-9, 2.4, 13], [-4, 2.6, 13.5], {mA: [-2, 1.2, -4], mB: [2, 1.2, -4]}) },

  // Walt y su camión de reparto (v: llega | habla)
  async n2_proveedor_camion(M, p) { const K = kit(M), v = p.v || 'llega'; await barrio(M, {clima: 'otono', peatones: 0, autos: false});
    const van = await M.put('delivery_van', {x: 1.2, z: 7.4, h: 2.3, ry: Math.PI / 2}); if (v === 'llega') K.tick(t => van.position.x = 1.2 - 8 * Math.pow(1 - u01(t, 0, p.dur * .6), 2));
    pilaProveedor(K, {x: 3.8, z: 3.9, ry: -.4});
    const [w, yo] = await Promise.all([extra(M, WALT[0], {x: 2.4, y: .15, z: 3.5, ry: v === 'habla' ? -.55 : -.9, look: WALT[1], tramos: v === 'habla' ? [[0, 'emote-no'], [p.dur * .4, 'interact-right'], [p.dur * .75, 'emote-yes']] : [[0, 'idle'], [p.dur * .55, 'interact-right']]}),
      tu(M, {x: 1.2, y: .15, z: 2.6, ry: .9, look: 'helado', tramos: [[0, 'idle']]})]);
    enMano(M, w, g => { K.bx(.13, .17, .004, '#fffdf6', 0, .02, .05, {parent: g, rx: -.4}); K.bx(.11, .02, .005, P.rojo, 0, .08, .053, {parent: g, rx: -.4}) });
    caraDibujada(M, yo, v === 'habla' ? 'shock' : 'feliz');
    if (v === 'habla') { M.foco.set(2.4, 1.3, 3.5); return viaje(M, p, [.55, 1.55, 5.65], [.8, 1.5, 5.25], {mA: [2.1, 1.2, 3.3], mB: [2.15, 1.2, 3.3]}) }
    M.foco.set(2, 1.2, 4.5); return viaje(M, p, [-4.5, 2.8, 1.6], [-3.5, 2.6, 2.1], {mA: [1.6, 1.0, 5.2], mB: [1.8, 1.0, 5.0]}) },

  // la hoja de precios nueva: $0.90 tachado → $0.97
  async n2_hoja_precios(M, p) { const K = kit(M); await setHeladeria(M, {estacion: 'verano'}); luz(M, 'interior', {radio: 10});
    const hoja = (nuevo) => textoCanvas(K, 400, 520, (c, w, h) => { c.fillStyle = '#fffdf6'; c.fillRect(0, 0, w, h); c.fillStyle = P.azul; c.fillRect(0, 0, w, 60);
      const filas = [['$0.90', '$0.97'], ['$0.12', '$0.13'], ['$0.25', '$0.27']]; c.textBaseline = 'middle';
      filas.forEach(([a, b], i) => { const y = 130 + i * 120; c.fillStyle = ['#e3a65b', '#f4a7b9', '#9fd6c2'][i]; c.beginPath(); c.arc(60, y, 34, 0, 7); c.fill();
        c.font = '900 56px Arial'; c.textAlign = 'right'; c.fillStyle = nuevo ? '#9aa3b2' : '#2b2f3d'; c.fillText(a, 250, y);
        if (nuevo) { c.strokeStyle = '#e4513f'; c.lineWidth = 8; c.beginPath(); c.moveTo(130, y + 4); c.lineTo(256, y - 4); c.stroke(); c.fillStyle = '#e4513f'; c.font = '900 50px Arial'; c.fillText(b, 385, y + 2) } });
      c.fillStyle = '#e4513f'; c.font = '900 60px Arial'; c.textAlign = 'center'; c.fillText('+8%', w / 2, h - 60) });
    const g = K.grupo(.0, .955, -1.0, {ry: .15}); const a = K.panel(.4, .52, hoja(false), 0, .005, 0, {parent: g, rx: -Math.PI / 2, ei: .2}); const b = K.panel(.4, .52, hoja(true), 0, .006, 0, {parent: g, rx: -Math.PI / 2, ei: .2});
    PR.cucurucho(K, {x: .45, y: .95, z: -1.25, gustos: [P.manteca], s: 1.3}); const lapiz = K.grupo(0, .97, -1.0); K.cy(.012, .2, P.rojo, 0, .01, 0, {parent: lapiz, rz: Math.PI / 2, ry: .5});
    const tc = p.dur * .42; K.tick(t => { b.visible = t > tc; a.visible = t <= tc; const u = u01(t, tc - .5, tc + .1); lapiz.position.set(-.08 + u * .18, .975 + Math.sin(u * Math.PI) * .02, -1.12 + u * .02) });
    M.foco.set(0, .96, -1.0); return viaje(M, p, [.15, 2.0, -.3], [.1, 1.78, -.5], {mA: [0, .96, -1.0], mB: [-.02, .96, -1.02]}) },

  // "from September to April, those seven cents...": las cajas del proveedor con +8%, dolly
  async n2_cajas_proveedor(M, p) { const K = kit(M); await setHeladeria(M, {estacion: 'verano'}); luz(M, 'interior', {radio: 10});
    pilaProveedor(K, {x: 3.6, z: -.6, ry: -.5}); pilaProveedor(K, {x: 4.5, z: -1.1, ry: -.8}); PR.calendarioPared(K, {x: 1.2, y: 2.4, z: -3.38, tam: .6, tachados: 1, marcado: 1});
    M.foco.set(3.9, .8, -.8); return viaje(M, p, [1.5, 2.0, .6], [2.2, 1.7, .25], {mA: [3.8, .8, -.8], mB: [4.1, .7, -.9]}) },

  // la competencia: mapa del barrio a tres cuadras (v: mapa) | la fachada del yogur con globos y −50% (v: fachada)
  async n2_yogur_competidor(M, p) { const K = kit(M), v = p.v || 'mapa';
    if (v === 'fachada') { await calle(M, {autos: false}); const Ly = local(M, {cartel: cartelYogur, interior: interiores.heladeria, color: '#cdb6f0', toldo: ['#8b6fd6', '#fff8f0']});
      luz(M, 'atardecer', {radio: 20}); globos(K, {x: -4.6, y: .15, z: .3, n: 7}); globos(K, {x: 4.4, y: .15, z: .3, n: 7, seed: 9}); cartelDescuento(K, {x: 0, y: 4.75, z: -.42});
      confeti(K, {centro: [0, 3.6, 1.2], t0: .15, n: 300, radio: 4}); await gente(M, puntosFila(9)); M.foco.set(0, 2, 0);
      return viaje(M, p, [-4.5, 2.4, 13], [-2.5, 2.2, 10.5], {mA: [0, 2.6, -.5], mB: [.4, 2.3, -.5]}) }
    luz(M, 'atardecer', {radio: 40, centro: [12, 0, 0]}); M.box(200, .2, 200, '#5b5f6b', 0, -.1, 0, {cast: false});
    const r = rnd(31), pastel = ['#ffd8a8', '#b9dcf2', '#cdeccb', '#f6c9a0', '#e7d3f5', '#fbe3a0', '#f7c6cf'];
    for (let i = -2; i <= 5; i++) for (let j = -2; j <= 1; j++) { const cx = i * 8, cz = j * 8; K.rb(6.6, .25, 6.6, '#e3d8c6', cx, .12, cz, {rad: .1, cast: false});
      if ((i === 0 || i === 3) && j === 0) continue;
      for (const [dx, dz] of [[-1.6, -1.6], [1.6, -1.6], [-1.6, 1.6], [1.6, 1.6]]) { if (r() < .2) { K.sp(.9, '#5bbf8a', cx + dx, 1, cz + dz, {seg: 12}); continue } const hh = 1.2 + r() * 3.2; K.rb(2.6, hh, 2.6, pastel[Math.abs(i * 7 + j * 3 + (dx > 0 ? 1 : 0) + (dz > 0 ? 2 : 0)) % 7], cx + dx, .25 + hh / 2, cz + dz, {rad: .12}) } }
    // tu local (cucurucho) y el yogur con globos, a tres cuadras
    const yo = local(M, {x: 0, z: -1.2, ancho: 5, alto: 2.6, fondo: 3, cartel: null, interior: null}); const cc = K.grupo(0, 3.4, -1.4, {s: .55}); carteles.cucurucho(M, cc);
    const ot = local(M, {x: 24, z: -1.2, ancho: 5, alto: 2.6, fondo: 3, color: '#cdb6f0', toldo: ['#8b6fd6', '#fff8f0'], cartel: null, interior: null}); const cy = K.grupo(24, 3.4, -1.4, {s: .6}); cartelYogur(M, cy);
    globos(K, {x: 21.6, y: .25, z: 1.2, n: 6}); globos(K, {x: 26.4, y: .25, z: 1.2, n: 6, seed: 7}); confeti(K, {centro: [24, 4, 0], t0: p.dur * .3, n: 260, radio: 3.5});
    // pines
    const pin = (x, col, ico) => { const g = K.grupo(x, 7.5, -1.2, {s: 1.6}); K.co(.45, 1.1, col, 0, -.55, 0, {parent: g, rx: Math.PI}); K.sp(.75, col, 0, .3, 0, {parent: g}); K.panel(1.0, 1.0, T.icono(K, ico, {fondo: '#ffffff'}), 0, .3, .76, {parent: g, ei: .5, alpha: true}); return g };
    const p1 = pin(0, P.dorado, 'cono'), p2 = pin(24, P.rojo, 'ubicacion'); K.tick(t => { p1.position.y = 7.5 + Math.sin(t * 2) * .15; p2.position.y = 7.5 + Math.sin(t * 2 + 1) * .15; p2.scale.setScalar(1.6 * E2(u01(t, p.dur * .25, p.dur * .4))) });
    const ps = []; for (let i = 0; i < 7; i++) ps.push(extra(M, cliente(i), {x: 25.5 - i * .55, y: .25, z: 1.0 + (i % 2) * .3, h: 1.1, ry: Math.PI, tramos: [[-i * .4, 'idle']]})); await Promise.all(ps);
    M.foco.set(12, 0, 0);
    return {dur: p.dur, camara(t) { const u = ease(u01(t, 0, p.dur * .55)), w = u01(t, p.dur * .55, p.dur); M.cam.position.set(lerp(-1, 12 + w * 1.5, u), lerp(7, 32, u), lerp(15, 27 - w, u)); M.cam.lookAt(lerp(0, 12, u), lerp(2, 0, u), lerp(-1, -1, u)) }} },

  // gente que pasa de largo con vasos de yogur; TÚ en la puerta
  async n2_pasan_de_largo(M, p) { const K = kit(M); await barrio(M, {clima: 'otono', peatones: 0});
    const ps = [[-9, 2.6, .95, 'mini_female_c'], [-11, 3.4, .9, 'mini_male_b'], [-13.5, 2.2, 1.0, 'mini_female_d'], [10, 1.6, -.9, 'mini_male_e']].map(([x0, z, vel, mo]) => peaton(M, mo, {x0, z, vel}));
    const [yo, ...pp] = await Promise.all([tu(M, {x: 2.85, y: .15, z: .05, ry: -.5, h: 1.55, look: 'helado', tramos: [[0, 'idle']]}), ...ps]);
    caraDibujada(M, yo, 'triste', {lagrimas3d: false}); pp.forEach(o => enMano(M, o, g => PR.vaso(K, {parent: g, s: 1.6, color: '#e7d3f5', faja: P.violeta, tapa: '#ffffff', sorbete: P.lila}), {y: -.02}));
    M.foco.set(1.5, 1.3, 1.6); return viaje(M, p, [-2.4, 1.5, 8.6], [-1.2, 1.55, 7.6], {mA: [1.6, 1.3, .8], mB: [2.2, 1.35, .6]}) },

  // el pico de la caja: columnas de billetes mayo → septiembre, la última con estrella
  async n2_columnas_caja(M, p) { const K = kit(M); luz(M, 'atardecer', {radio: 8}); M.box(200, .2, 200, '#e9dccb', 0, -.6, 0, {cast: false});
    K.rb(8, .5, 3.2, P.maderaClara, 0, -.25, 0, {rad: .12}); const vals = [18598, 28961, 41007, 48437, 51898], cols = [];
    vals.forEach((v, i) => { const h = v / 51898 * 2.6; const g = PR.pilaBilletes(K, {x: -2.8 + i * 1.4, y: 0, z: 0, alto: h, w: .8, d: .4}); cols.push(g);
      K.panel(.9, .3, T.numero(K, '$' + v.toLocaleString('en-US'), {col: i === 4 ? P.verdeOsc : P.tinta, fondo: i === 4 ? P.manteca : '#fff6ef', w: 384, h: 128}), -2.8 + i * 1.4, .25, .45, {ei: .5}) });
    const est = K.grupo(2.8, 2.6 + .5, 0); K.panel(.6, .6, T.icono(K, 'estrella', {fondo: P.manteca}), 0, 0, 0, {parent: est, ei: .7, alpha: true});
    K.tick(t => { cols.forEach((g, i) => g.scale.y = Math.max(.001, es(u01(t, i * p.dur * .07, p.dur * (.2 + i * .07))))); est.visible = t > p.dur * .5; est.rotation.y = Math.sin(t * 2) * .4; est.scale.setScalar(E2(u01(t, p.dur * .5, p.dur * .58))) });
    M.foco.set(1.5, 1.4, 0); return viaje(M, p, [-5.5, 1.4, 6.5], [2.8, 2.8, 7.4], {mA: [-1, 1.0, 0], mB: [1.8, 1.7, 0]}) },

  // octubre (v: interior = local medio vacío, Dani con el teléfono | exterior = atardecer, se apagan las luces)
  async n2_octubre_roja(M, p) { const K = kit(M), v = p.v || 'interior';
    if (v === 'exterior') { const {L} = await barrio(M, {clima: 'otono', peatones: 0}); const ls = []; L.G.traverse(l => { if (l.isPointLight) ls.push([l, l.intensity]) });
      const t0 = p.dur * .55; K.tick(t => ls.forEach(([l, i]) => l.intensity = t > t0 ? i * .05 : i)); M.foco.set(0, 2, 0);
      return viaje(M, p, [2, 2.4, 9.5], [-1, 3.6, 15], {mA: [0, 2.2, -1], mB: [0, 2.4, -1]}) }
    const {marcas: m} = await setHeladeria(M, {estacion: 'verano'}); luz(M, 'interior', {radio: 10, sol: ['#ffb070', 2.0, [-20, 7, 10]]});
    const [d, yo] = await Promise.all([extra(M, DANI[0], {x: 3.35, y: .3, z: 1.2, ry: -Math.PI / 2, look: DANI[1], tramos: [[0, 'sit']]}),
      tu(M, {...m.caja, x: -1.2, look: 'helado', ry: .2, tramos: [[0, 'interact-left']]}), extra(M, 'mini_male_d', {x: 4.1, y: .3, z: -1.3, ry: -Math.PI / 2, tramos: [[0, 'sit']]})]);
    enMano(M, d, g => telefono(K, texBanco(K, {saldo: '83', filas: []}), {parent: g, s: .4, rx: -.9, ry: Math.PI}));
    caraDibujada(M, yo, 'triste', {lagrimas3d: false}); M.foco.set(1.5, 1.1, 0);
    return viaje(M, p, [-2.6, 2.1, 6.9], [-1.0, 1.9, 6.6], {mA: [1.2, 1.0, -.1], mB: [1.7, 1.0, .2]}) },
};
const E2 = x => { const c1 = 1.70158, c3 = c1 + 1; return x <= 0 ? 0.001 : 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2) };

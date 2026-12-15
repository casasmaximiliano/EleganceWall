// EP01 · secciones 1–3 (THE PREMISE, LEVEL 1 · THE SETUP, LEVEL 2 · OPENING MONTH). Tomas n1_*.
// Cada toma: async (M, p) => ({dur, camara(t)}); la cámara recorre su movimiento en función de t / p.dur.
// Parámetros del plan en p (p.dur siempre). Determinista: nada de Math.random ni Date.
import {calle} from '../lib/calle.js';
import {local, carteles, interiores} from '../lib/locales.js';
import {setHeladeria, vitrinaHelados, mostrador, pilaConos} from '../lib/sets_comida.js';
import {tu, extra, ELENCO, ySentado} from '../lib/tu.js';
import {luz, PRESETS, luzVidriera, contraluz} from '../lib/luces.js';
import {confeti} from '../lib/particulas.js';
import {kit, P, rnd} from '../lib/kit.js';
import {sala} from '../lib/sala.js';
import {T, SUP, icono} from '../lib/iconos.js';
import * as PR from '../lib/props.js';
import {ease, lerp} from '../motor.js';
import {caraDibujada, enMano} from './mini_comun.js';

// ---------------------------------------------------------------- utilidades
const cl = x => Math.min(1, Math.max(0, x));
const u01 = (t, a, b) => cl((t - a) / (b - a));
const suave = u => .45 * u + .55 * ease(u);          // arranca y termina con algo de velocidad (nunca quieto)
const rebote = x => { if (x >= 1) return 1; const n = 7.5625, d = 2.75; if (x < 1 / d) return n * x * x; if (x < 2 / d) return n * (x -= 1.5 / d) * x + .75; if (x < 2.5 / d) return n * (x -= 2.25 / d) * x + .9375; return n * (x -= 2.625 / d) * x + .984375 };
const L3 = (a, b, u) => [lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u)];
const D = p => Math.max(.6, p.dur || 5);

// cámara de A a B mirando de MA a MB, a lo largo de p.dur
function viaje(M, p, A, B, MA, MB = MA, {f = suave, fov = 30, foco = null} = {}) {
  M.cam.fov = fov; M.cam.updateProjectionMatrix(); if (foco) M.foco.set(...foco); else M.foco.set(...MB);
  return t => { const u = f(cl(t / D(p))); M.cam.position.set(...L3(A, B, u)); M.cam.lookAt(...L3(MA, MB, u)) } }
// órbita alrededor de c (radio r, alto y) de a0 a a1 (radianes)
function orbita(M, p, c, r, y, a0, a1, mira = c, {f = suave, fov = 30, r1 = r, y1 = y} = {}) {
  M.cam.fov = fov; M.cam.updateProjectionMatrix(); M.foco.set(...mira);
  return t => { const u = f(cl(t / D(p))), a = lerp(a0, a1, u), rr = lerp(r, r1, u); M.cam.position.set(c[0] + Math.sin(a) * rr, lerp(y, y1, u), c[2] + Math.cos(a) * rr); M.cam.lookAt(...mira) } }
// objetos que caen y rebotan en su lugar (escalonados entre t0 y t0+en)
function caida(objs, {t0 = 0, en = 1, alto = 2.5, dur = .45} = {}) {
  objs.forEach((o, i) => { o.userData.y0 ??= o.position.y; o.userData.tc = t0 + i * en / Math.max(1, objs.length) });
  return t => objs.forEach(o => { const u = cl((t - o.userData.tc) / dur); o.visible = u > 0; o.position.y = o.userData.y0 + alto * (1 - rebote(u)) }) }
// hijos directos de la escena cuyo origen está cerca de (x, z)
const cerca = (M, x, z, r = .12, y = null) => M.S.children.filter(o => Math.hypot(o.position.x - x, o.position.z - z) < r && (y == null || Math.abs(o.position.y - y) < .1));
// todos los objetos con un método (ej. el reloj de pared tiene .hora)
const conMetodo = (M, k) => { const r = []; M.S.traverse(o => { if (typeof o[k] === 'function' && o !== M.S) r.push(o) }); return r };

// three r160 ignora scene.environmentIntensity (llegó en r163): de noche bajamos el entorno material por material
function nocturno(M, k = .12) { M.S.traverse(o => { if (!o.material) return; for (const m of [].concat(o.material)) if ('envMapIntensity' in m) m.envMapIntensity = k }) }
// textura con canvas propio (no cacheada)
function lienzo(K, w, h, f) { return K.tex(w, h, f) }
function rrect(c, x, y, w, h, r, col) { c.beginPath(); c.roundRect(x, y, w, h, r); c.fillStyle = col; c.fill() }
function txt(c, s, x, y, px, col, {peso = 800, al = 'center', fuente = 'Arial'} = {}) { c.font = `${peso} ${px}px ${fuente}`; c.textAlign = al; c.textBaseline = 'middle'; c.fillStyle = col; c.fillText(s, x, y) }

// ---------------------------------------------------------------- piezas propias
// planilla en la laptop: solo íconos y números
function texPlanilla(K) { return lienzo(K, 640, 400, (c, w, h) => {
  c.fillStyle = '#f7fbff'; c.fillRect(0, 0, w, h); c.fillStyle = P.azul; c.fillRect(0, 0, w, 54); icono(c, 'cono', 34, 27, 40);
  for (let i = 0; i < 5; i++) { c.fillStyle = i % 2 ? '#e9f1fb' : '#ffffff'; c.fillRect(0, 54 + i * 69, w, 69) }
  c.strokeStyle = '#c9d6e6'; c.lineWidth = 2; for (const x of [90, 420]) { c.beginPath(); c.moveTo(x, 54); c.lineTo(x, h); c.stroke() }
  const filas = [['cono', '$5.00', P.verdeOsc], ['cono', '$0.90', P.rojo], ['dolar', '$60,000', P.tinta], ['casa', '$0', P.grisOsc], ['grafico', '+$', P.verdeOsc]];
  filas.forEach(([ic, v, col], i) => { const y = 54 + i * 69 + 34; icono(c, ic, 45, y, 48); txt(c, v, 600, y, 44, col, {al: 'right', peso: 900});
    c.fillStyle = '#c9d2de'; c.fillRect(110, y - 7, 160 + (i * 37) % 120, 14) });
  c.strokeStyle = P.verde; c.lineWidth = 5; c.strokeRect(92, 56, w - 94, 66) }) }
function llave(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent, s: o.s ?? 1}), p = {parent: g}; const m = {m: .65, r: .3};
  K.to(.05, .016, P.dorado, -.1, .02, 0, {...p, ...m, rx: Math.PI / 2}); K.rb(.2, .022, .03, P.dorado, .06, .02, 0, {...p, ...m, rad: .008});
  for (const x of [.1, .14]) K.rb(.018, .022, .05, P.dorado, x, .02, .03, {...p, ...m, rad: .005}); return g }
// precio de góndola; tachado = precio nuevo descartado
function texPrecio(K, s, {fondo = P.manteca, col = P.tinta, tachado = false} = {}) { return lienzo(K, 512, 220, (c, w, h) => {
  rrect(c, 6, 6, w - 12, h - 12, 34, fondo); rrect(c, 22, 22, w - 44, h - 44, 24, 'rgba(255,255,255,.18)'); txt(c, s, w / 2, h / 2 + 6, 120, col, {peso: 900});
  if (tachado) { c.strokeStyle = P.rojo; c.lineWidth = 18; c.lineCap = 'round'; c.beginPath(); c.moveTo(40, h * .72); c.lineTo(w - 40, h * .3); c.stroke() } }) }
function etiquetaPrecio(K, s, x, y, z, o = {}) { const g = K.grupo(x, y, z, {ry: o.ry, parent: o.parent}); const w = o.w ?? .6;
  K.cy(.012, y - (o.base ?? 0), P.grisOsc, 0, -(y - (o.base ?? 0)) / 2, -.01, {parent: g}); K.rb(w + .04, w * .43 + .04, .03, P.blanco, 0, 0, -.02, {parent: g, rad: .01});
  K.panel(w, w * .43, texPrecio(K, s, o), 0, 0, .0, {parent: g, ei: .35}); return g }
// factura mensual con ícono y monto
function texFactura(K, ic, monto, col) { return lienzo(K, 300, 400, (c, w, h) => {
  c.fillStyle = '#fffdf8'; c.fillRect(0, 0, w, h); c.fillStyle = col; c.fillRect(0, 0, w, 70); icono(c, ic, 44, 35, 52);
  c.fillStyle = '#d5d9e0'; for (let i = 0; i < 5; i++) c.fillRect(30, 110 + i * 34, 140 + (i * 41) % 90, 12);
  txt(c, monto, w / 2, 320, 64, P.rojo, {peso: 900}); c.strokeStyle = '#d5d9e0'; c.lineWidth = 3; c.beginPath(); c.moveTo(24, 278); c.lineTo(w - 24, 278); c.stroke() }) }
// cartel colgante CLOSED / OPEN
function texCartel(K, s, fondo) { return lienzo(K, 512, 256, (c, w, h) => { rrect(c, 8, 8, w - 16, h - 16, 40, fondo); c.strokeStyle = '#fff'; c.lineWidth = 12; c.beginPath(); c.roundRect(26, 26, w - 52, h - 52, 28); c.stroke(); txt(c, s, w / 2, h / 2 + 6, 112, '#fff', {peso: 900}) }) }
// hoja de calendario (sin letras): sol arriba y 31 días que se tachan
function calendarioMes(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {parent: o.parent}); const W = 1.1, H = 1.3;
  K.rb(W + .08, H + .08, .04, P.blanco, 0, 0, -.03, {parent: g, rad: .02});
  const base = lienzo(K, 440, 520, (c, w, h) => { c.fillStyle = '#fff'; c.fillRect(0, 0, w, h); c.fillStyle = P.coral; c.fillRect(0, 0, w, 96); icono(c, 'sol', 70, 48, 70); txt(c, '5', w - 70, 50, 64, '#fff', {peso: 900});
    for (let i = 0; i < 31; i++) { const cx = 40 + (i % 7) * 60, cy = 140 + Math.floor(i / 7) * 74; txt(c, String(i + 1), cx + 10, cy, 30, P.tinta, {peso: 700}) } });
  K.panel(W, H, base, 0, 0, 0, {parent: g, ei: .25});
  // cruces rojas (una por día) que aparecen con t
  const cruz = lienzo(K, 64, 64, (c, w) => { c.strokeStyle = P.rojo; c.lineWidth = 9; c.lineCap = 'round'; c.beginPath(); c.moveTo(10, 10); c.lineTo(w - 10, w - 10); c.moveTo(w - 10, 10); c.lineTo(10, w - 10); c.stroke() });
  const xs = []; for (let i = 0; i < 31; i++) { const px = 40 + (i % 7) * 60 + 10, py = 140 + Math.floor(i / 7) * 74; const m = K.panel(.13, .13, cruz, (px / 440 - .5) * W, (.5 - py / 520) * H, .005, {parent: g, ei: .3, alpha: true}); m.visible = false; xs.push(m) }
  g.tachar = u => xs.forEach((m, i) => m.visible = u * 31 > i); return g }
// plancha de barquillos y cucharas de helado
function planchaWaffle(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g};
  K.rb(.36, .08, .3, P.grisOsc, 0, .04, 0, {...p, rad: .02}); K.cy(.13, .04, P.tinta, 0, .1, 0, {...p, seg: 24}); K.cy(.13, .04, P.tinta, 0, .16, -.05, {...p, seg: 24, rx: -.5}); K.rb(.04, .03, .22, P.rojo, 0, .2, .16, {...p, rad: .01}); return g }
function cuchara(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g};
  K.sp(.035, P.acero, 0, .03, 0, {...p, m: .8, r: .25}); K.rb(.16, .02, .025, o.color ?? P.rosaFuerte, .1, .03, 0, {...p, rad: .008}); return g }

// ---------------------------------------------------------------- sets base
// calle con el local (vacío con FOR RENT, o heladería abierta)
async function calleBase(M, {gente = true, vacia = false, autos = true} = {}) {
  await calle(M, {autos});
  const L = local(M, {cartel: vacia ? null : carteles.cucurucho, interior: vacia ? null : interiores.heladeria, toldo: vacia ? ['#9aa3b3', '#e9ecf1'] : undefined, color: vacia ? '#d9d3cc' : undefined});
  const {put, persona} = M; const macetas = [];
  for (const x of [-4.6, 4.2]) macetas.push(M.cyl(.32, .5, '#d98b62', x, .25, -.1, {r2: .25}), M.esf(.42, '#5bbf8a', x, .85, -.1), M.esf(.28, '#6fd19b', x + .18, 1.1, .05));
  const ps = [put('delivery_van', {x: 6.5, z: 8.4, h: 2.3, ry: Math.PI / 2})];
  if (gente) ps.push(
    persona('mini_female_c', {y: .15, z: 3.4, h: 1.5, ry: Math.PI / 2, tramos: [[0, 'walk']], upd: (t, o) => o.position.x = -12 + .9 * t}),
    persona('mini_male_f', {y: .15, z: 2.4, h: 1.55, ry: -Math.PI / 2, tramos: [[0, 'walk']], upd: (t, o) => o.position.x = 12 - .85 * t}));
  await Promise.all(ps); return L }
function forRent(M) { const K = kit(M); const tx = lienzo(K, 512, 256, (g, w, h) => { g.fillStyle = '#fff8ec'; g.fillRect(0, 0, w, h); g.strokeStyle = '#e4513f'; g.lineWidth = 18; g.strokeRect(9, 9, w - 18, h - 18); txt(g, 'FOR RENT', w / 2, h / 2 + 6, 104, '#e4513f', {peso: 900}) });
  return K.panel(1.6, .8, tx, -1.6, 1.6, .2, {ei: .25}) }
// hojas que vuelan con el viento
function hojas(M, {n = 36, centro = [0, 1.2, 2], area = [16, 2.5, 5], seed = 4} = {}) { const K = kit(M), r = rnd(seed), d = [];
  for (let i = 0; i < n; i++) { const m = K.bx(.12, .01, .08, ['#d9a14a', '#c9733c', '#e6c15a', '#9bb35a'][i % 4], 0, 0, 0, {cast: false}); d.push([m, r(), r(), r(), r() * 6]) }
  K.tick(t => d.forEach(([m, a, b, c, f]) => { const x = ((a * area[0] + t * (2.2 + b)) % area[0]) - area[0] / 2; m.position.set(centro[0] + x, centro[1] + (b - .5) * area[1] + Math.sin(t * 3 + f) * .25, centro[2] + (c - .5) * area[2]); m.rotation.set(t * 4 + f, t * 2 + f, t * 3) })) }

// cocina de tu departamento, de noche: mesa, laptop, lámpara. TÚ sentada a la izquierda de la mesa mirando +x
async function cocina(M, {conTu = true, cara = null} = {}) {
  const K = kit(M);
  sala(K, {w: 7, d: 5, h: 3, paredTex: SUP.rayas(K, null, {a: '#fdf0e0', b: '#f7e2c9', ancho: 20}), piso: SUP.madera(K, null, {a: '#c99566', b: '#b98257'}), pisoTile: 1.4,
    zocaloTex: SUP.azulejos(K, null, {a: '#d6ecf8', junta: '#a9cfe6'}), zocaloH: .9, guarda: P.coral, ventanas: [{lado: 'fondo', x: 1.4, y: 1.05, w: 1.6, h: 1.3, cortina: P.coral}], techo: false});
  // mesada, alacenas, heladera
  K.rb(2.6, .88, .6, P.blanco, -1.9, .44, -2.15); K.rb(2.7, .05, .66, '#e9e2d6', -1.9, .9, -2.12, {r: .3});
  for (let i = 0; i < 4; i++) K.rb(.6, .7, .02, P.menta, -3.0 + i * .65, .45, -1.84, {rad: .02});
  K.rb(2.4, .7, .36, P.menta, -1.9, 2.15, -2.3); K.rb(.55, .02, .45, P.tinta, -1.2, .93, -2.12); for (const [x, z] of [[-1.33, -2.0], [-1.07, -2.0], [-1.33, -2.24], [-1.07, -2.24]]) K.cy(.07, .01, P.grisOsc, x, .945, z);
  K.rb(.8, 1.9, .7, '#eef2f6', 3.0, .95, -2.1); K.rb(.04, .5, .05, P.acero, 2.65, 1.3, -1.73, {m: .6}); PR.calendarioPared(K, {x: 2.95, y: 1.75, z: -1.74, tam: .3});
  PR.planta(K, {x: .9, y: 1.05, z: -2.35, tipo: 'suculenta', maceta: P.blanco}); PR.planta(K, {x: 2.4, z: .9, tipo: 'alta', h: 1.3, maceta: P.coral});
  PR.cuadro(K, {x: -2.5, y: 1.95, z: -1.98, icono: 'casa', fondo: P.cielo, w: .5, h: .6});
  // mesa
  PR.mesa(K, {x: 0, z: 0, w: 1.2, d: .8, h: .75, color: P.maderaClara}); PR.silla(K, {x: -.82, z: 0, ry: Math.PI / 2, color: P.coral}); PR.silla(K, {x: .82, z: 0, ry: -Math.PI / 2, color: P.coral});
  PR.laptop(K, {x: -.25, y: .75, z: 0, ry: -Math.PI / 2, tex: texPlanilla(K)});
  PR.taza(K, {x: -.3, y: .75, z: .3, color: P.manteca}); PR.calculadora(K, {x: .22, y: .75, z: -.22, ry: .3, cifra: '60,000'});
  PR.papel(K, {x: .25, y: .752, z: .18, ry: -.2}); PR.boligrafo(K, {x: .3, y: .76, z: .15});
  PR.lampColgante(K, {x: 0, y: 3, z: 0, cable: 1.05, luz: 3, alcance: 3.2});
  const glow = new M.THREE.PointLight('#a8d4ff', .9, 2.2, 1.5); glow.position.set(-.45, 1.0, 0); M.S.add(glow);
  luz(M, 'interiorNoche', {radio: 6, brillo: .8});
  let yo = null;
  if (conTu) { yo = await tu(M, {x: -.82, y: ySentado(.48), z: 0, ry: Math.PI / 2, look: 'casa', tramos: [[0, 'sit']]}); if (cara) caraDibujada(M, yo, cara) }
  nocturno(M); return {K, yo} }

// mesa de estudio para insertos: tablero de madera y fondo liso
function estudio(M, {fondo = '#f6d8de', mesa = P.maderaClara, preset = 'interior'} = {}) {
  const K = kit(M); K.rb(5, .1, 3, mesa, 0, .7, 0, {rad: .03}); K.bx(12, 6, .1, fondo, 0, 2.5, -1.6, {cast: false}); K.bx(12, .1, 8, fondo, 0, .1, 0, {cast: false});
  luz(M, preset, {radio: 4}); return K }

// local vacío (ex casa de celulares). pintado = ya con la obra hecha
function localVacio(M, {pintado = false, roto = true} = {}) {
  const K = kit(M);
  const s = sala(K, {w: 10, d: 6, h: 3.6, pared: pintado ? '#fff1f4' : '#d9d5cd', piso: pintado ? SUP.damero(K, null, {a: '#fbf3ea', b: '#f6c1cf'}) : SUP.hormigon(K), pisoTile: pintado ? 1.2 : 2.5,
    zocalo: pintado ? undefined : '#c9c4bb', zocaloTex: pintado ? SUP.azulejos(K, null, {a: '#bfeadb', junta: '#9fd6c2'}) : undefined, guarda: pintado ? P.rosaFuerte : '#b8b2a8', ventanas: [{lado: 'izq', x: 0, y: 1, w: 2.4, h: 1.8}], puertas: [{lado: 'der', x: -1, w: 1.2, h: 2.5, color: pintado ? P.menta : P.grisOsc}], techo: false});
  if (roto) {
    K.rb(2.4, 1, .6, '#9aa3b2', 2.2, .5, -2.5); K.rb(2.5, .05, .66, '#7d8696', 2.2, 1.02, -2.5);
    K.panel(.7, .95, T.poster(K, 'telefono', P.cielo), -1.2, 2.0, -2.88, {ei: .2}); K.panel(.5, .66, T.poster(K, 'wifi', P.lila), -.3, 1.9, -2.88, {ei: .2});
    PR.estante(K, {x: -3.8, z: -2.7, w: 1.2, h: 1.8, color: '#b6bcc6'}); PR.cajaCarton(K, {x: .6, z: -2.4, w: .5, h: .4}); PR.cajaCarton(K, {x: .9, z: -1.8, w: .4, h: .3, ry: .4}); PR.cajaCarton(K, {x: .7, y: .4, z: -2.4, w: .4, h: .3, ry: -.2});
    for (const [x, z, L] of [[-2.5, -1, .9], [-.8, .4, 1.2], [1.2, -.6, .7], [3, .8, 1.0]]) { K.cy(.008, L, P.tinta, x, 3.6 - L / 2, z, {cast: false}); K.sp(.05, '#fff7d6', x, 3.6 - L - .04, z, {e: '#fff1c9', ei: .8, cast: false}) }
    K.rb(.5, .02, .5, '#bdb7ad', -2.5, .01, -2, {rad: .005});      // marca donde iría la rejilla del desagüe (no hay)
  }
  return {K, s} }

// la heladería (verano) sin tocar
async function heladeria(M, o = {}) { const r = await setHeladeria(M, {estacion: 'verano', ...o}); return r.marcas }

// ================================================================================== TOMAS
export const TOMAS = {
  // ---------------------------------------------------------- 1 · THE PREMISE
  // martes de noche en marzo: cocina, laptop, lámpara. Dolly-in lento desde la puerta
  async n1_cocina_noche(M, p) { await cocina(M);
    return {dur: D(p), camara: viaje(M, p, [3.0, 1.75, 3.6], [1.75, 1.4, 2.2], [-.3, 1.0, -.2], [-.45, 1.05, 0], {foco: [-.6, 1.05, 0]})} },
  // inserto: la planilla en la laptop por encima del hombro
  async n1_laptop(M, p) { await cocina(M);
    return {dur: D(p), camara: viaje(M, p, [-.62, 1.32, 1.05], [-.46, 1.14, .66], [-.1, .93, -.04], [-.1, .93, -.02], {foco: [-.1, .93, 0]})} },
  // la alcancía y los ahorros sobre la mesa; TÚ desenfocada atrás
  async n1_alcancia(M, p) { const {K} = await cocina(M, {cara: 'feliz'});
    PR.alcancia(K, {x: .25, y: .75, z: .1, ry: -2.2}); PR.pilaBilletes(K, {x: .3, y: .75, z: -.25, alto: .1, ry: .2}); PR.pilaBilletes(K, {x: .05, y: .75, z: .32, alto: .06, ry: -.3}); PR.monedas(K, {x: -.05, y: .75, z: -.25, n: 7});
    return {dur: D(p), camara: viaje(M, p, [2.1, 1.3, 1.45], [1.55, 1.15, 1.0], [.5, .98, .05], [.55, .95, .07], {foco: [.25, .95, .1]})} },
  // primer plano: TÚ sonriendo, la cámara deriva
  async n1_tu_sonrie(M, p) { await cocina(M, {cara: 'feliz'});
    return {dur: D(p), camara: viaje(M, p, [.95, 1.42, 1.05], [.75, 1.36, .8], [-.82, .92, 0], [-.82, .94, 0], {foco: [-.8, 1.15, 0]})} },
  // cucurucho que gira sobre un pedestal, con precio de góndola
  async n1_cono_gira(M, p) { const K = estudio(M, {fondo: '#ffd9e2'});
    const g = K.grupo(0, .75, 0); K.cy(.28, .08, P.blanco, 0, .04, 0, {parent: g, seg: 32}); K.cy(.06, .12, P.menta, 0, .14, 0, {parent: g});
    const cono = K.grupo(0, .2, 0, {parent: g, s: 2.4}); PR.cucurucho(K, {parent: cono, gustos: [P.rosaFuerte, P.menta, '#8a5a44']});
    etiquetaPrecio(K, '$5.00', .42, .98, .18, {ry: -.3, w: .36, base: .75, fondo: P.manteca});
    K.tick(t => { cono.rotation.y = t * 1.6 });
    return {dur: D(p), camara: viaje(M, p, [.15, 1.25, 1.9], [.05, 1.18, 1.3], [.05, 1.15, 0], [.1, 1.12, 0], {foco: [0, 1.1, 0]})} },
  // mapa: el barrio en miniatura, la playa a dos cuadras y el pin en la esquina
  async n1_mapa_playa(M, p) { const K = kit(M); luz(M, 'mediodia', {radio: 9}); const r = rnd(21); const dur = D(p);
    K.rb(14, .5, 10, '#e9dccb', 0, -.25, 0, {rad: .08});                       // base flotante
    K.bx(14, .04, 3, '#f3dfa8', 0, .02, 2.6, {cast: false});                    // arena
    const mar = K.bx(14, .06, 2.4, K.mat('#5fb6e8', {r: .2}), 0, .0, 4.9, {cast: false});
    const olas = []; for (let i = 0; i < 5; i++) olas.push(K.bx(14, .03, .08, '#ffffff', 0, .05, 4.1 + i * .45, {cast: false}));
    K.tick(t => olas.forEach((o, i) => { o.position.z = 4.0 + ((i * .45 + t * .35) % 2.2); o.scale.x = .8 + .2 * Math.sin(t + i) }));
    for (const z of [-3.9, -1.3, 1.1]) K.bx(14, .03, .5, '#6d717c', 0, .015, z, {cast: false});
    for (const x of [-4.8, -1.6, 1.6, 4.8]) K.bx(.5, .03, 5.5, '#6d717c', x, .016, -1.4, {cast: false});
    for (const x of [-6.4, -3.2, 0, 3.2, 6.4]) for (const z of [-2.6, -.1]) { if (x === 0 && z === -.1) continue; const n = 2 + (r() * 2 | 0);
      for (let k = 0; k < n; k++) { const h = .3 + r() * .7; K.rb(.8, h, .8, ['#ffb38a', '#8cc8f0', '#9bdca0', '#f59e8a', '#c8a8f0'][(r() * 5) | 0], x - .6 + k * .95, h / 2, z + (r() - .5) * .3, {rad: .05}); K.rb(.84, .06, .84, '#f3ece4', x - .6 + k * .95, h + .03, z + (r() - .5) * .3, {rad: .02}) } }
    for (let i = 0; i < 14; i++) { const x = -6.6 + i; K.cy(.03, .4, P.maderaOsc, x, .2, 1.7); K.sp(.17, '#4fb37a', x, .48, 1.7) }
    // tu esquina: local rosa con cucurucho arriba
    const esq = K.grupo(0, 0, -.1); K.rb(1.6, .55, 1.2, '#ff8fb0', 0, .275, 0, {parent: esq, rad: .05}); K.rb(1.7, .08, 1.3, P.blanco, 0, .58, 0, {parent: esq, rad: .02});
    PR.cucurucho(K, {parent: K.grupo(0, .62, 0, {parent: esq, s: 2.6}), gustos: [P.rosa, '#fff1d6']});
    // pin que cae con rebote + sendero de puntos hasta la playa
    const pin = K.grupo(0, 0, -.1); K.co(.16, .5, P.rojo, 0, .25, 0, {parent: pin, rx: Math.PI}); K.sp(.24, P.rojo, 0, .62, 0, {parent: pin}); K.sp(.09, '#ffffff', 0, .62, .2, {parent: pin});
    const pts = []; for (let i = 0; i < 9; i++) pts.push(K.cy(.05, .02, P.blanco, .15, .05, .6 + i * .3, {cast: false}));
    K.tick(t => { const u = u01(t, dur * .2, dur * .2 + .7); pin.visible = u > 0; pin.position.y = 1.55 + 3 * (1 - rebote(u)); pin.rotation.y = t * 1.5;
      pts.forEach((m, i) => m.visible = t > dur * .45 + i * .12) });
    return {dur, camara: viaje(M, p, [0, 15, 8.5], [-3.2, 5.4, 11.2], [0, 0, .5], [.3, .3, 1.8], {foco: [0, .6, .5]})} },
  // órbita del local (vacío con FOR RENT o abierto). p.clima: atardecer|lluvia|manana ; p.vacia
  async n1_orbita(M, p) { const vacia = p.vacia ?? true; await calleBase(M, {vacia, gente: !vacia}); luz(M, p.clima || 'atardecer', {radio: 22}); if (vacia) forRent(M);
    if (!vacia) luzVidriera(M, -1.4, 2.2, 1.0, {int: 4});
    return {dur: D(p), camara: orbita(M, p, [0, 0, 0], 17, 6.5, .32, -.3, [0, 2.2, 0], {y1: 4.5, r1: 15})} },

  // ---------------------------------------------------------- 2 · LEVEL 1 · THE SETUP
  // abril, nublado y con viento: grúa que baja a la vereda; llegás caminando hasta la dueña
  async n1_abril_calle(M, p) { const dur = D(p); await calleBase(M, {vacia: true, gente: false}); luz(M, 'lluvia', {radio: 20}); forRent(M); hojas(M);
    const tl = dur * .62;
    await Promise.all([
      tu(M, {x: 5, y: .15, z: 1.75, h: 1.55, ry: -Math.PI / 2, look: 'casa', tramos: [[0, 'walk'], [tl, 'idle']],
        upd: (t, o) => { const u = u01(t, 0, tl); o.position.x = lerp(5.2, .9, u); o.rotation.y = lerp(-Math.PI / 2, -.9, u01(t, tl - .2, tl + .3)) }}),
      extra(M, ELENCO.franquicia, {x: -.5, y: .15, z: 1.7, h: 1.6, ry: .9, tramos: [[0, 'idle'], [tl + .2, 'emote-yes']]})]);
    return {dur, camara: viaje(M, p, [-5, 8.5, 19], [2.6, 1.8, 8.6], [0, 2.2, 0], [.6, 1.25, 1.6], {foco: [.3, 1.2, 1.7]})} },
  // RUTH habla: por encima del hombro de TÚ
  async n1_ruth_vereda(M, p) { const dur = D(p); await calleBase(M, {vacia: true, gente: false}); luz(M, 'lluvia', {radio: 20}); forRent(M); hojas(M, {n: 18, centro: [0, 1.9, .4], area: [16, 2, 1.6]});
    const g = dur / 4;
    const [, ruth] = await Promise.all([tu(M, {x: .9, y: .15, z: 1.6, h: 1.55, ry: -.9, look: 'casa', tramos: [[0, 'idle']]}),
      extra(M, ELENCO.franquicia, {x: -.5, y: .15, z: 1.7, h: 1.6, ry: .9, tramos: [[0, 'interact-right'], [g, 'idle'], [g * 1.6, 'interact-left'], [g * 2.6, 'emote-no'], [g * 3.4, 'emote-yes']]})]);
    caraDibujada(M, ruth, 'canchera');
    return {dur, camara: viaje(M, p, [2.1, 1.75, 4.1], [1.75, 1.68, 3.5], [-.4, 1.35, 1.7], [-.45, 1.38, 1.7], {foco: [-.5, 1.3, 1.7]})} },
  // primer plano de TÚ en shock: "si el local no paga, pagás vos"
  async n1_garantia(M, p) { await calleBase(M, {vacia: true, gente: false}); luz(M, 'lluvia', {radio: 20}); forRent(M); hojas(M, {n: 18, centro: [0, 1.9, .4], area: [16, 2, 1.6]});
    const [yo] = await Promise.all([tu(M, {x: .9, y: .15, z: 1.6, h: 1.55, ry: -.9, look: 'casa', tramos: [[0, 'idle'], [1.4, 'emote-no']]}),
      extra(M, ELENCO.franquicia, {x: -.5, y: .15, z: 1.7, h: 1.6, ry: .9, tramos: [[0, 'idle']]})]);
    caraDibujada(M, yo, 'shock');
    return {dur: D(p), camara: viaje(M, p, [-.85, 1.62, 2.98], [-.5, 1.57, 2.72], [.9, 1.22, 1.6], [.9, 1.25, 1.6], {foco: [.9, 1.4, 1.6]})} },
  // inserto: contrato y la llave que cae sobre la firma (depósito + primer mes)
  async n1_llave(M, p) { const dur = D(p); const K = estudio(M, {fondo: '#dbe7f3', mesa: P.madera});
    PR.contrato(K, {x: -.08, y: .75, z: 0, ry: .12, firmado: true}); PR.boligrafo(K, {x: .2, y: .76, z: .12});
    PR.pilaBilletes(K, {x: .35, y: .75, z: -.15, alto: .07, ry: -.4});
    const k = llave(K, {x: -.05, y: .79, z: .02, ry: .6, s: 1.1}); const cae = caida([k], {t0: dur * .45, alto: .6, dur: .45});
    const cam = viaje(M, p, [.32, 1.5, .9], [.16, 1.35, .62], [0, .75, 0], [-.02, .76, .02], {foco: [-.05, .77, 0]});
    return {dur, camara(t) { cae(t); cam(t) }} },
  // corte de techo: el ex local de celulares, vacío, cables colgando
  async n1_techo_vacio(M, p) { const dur = D(p); const {K} = localVacio(M); luz(M, 'interiorFrio', {radio: 8});
    const techo = K.rb(10.4, .25, 6.4, K.mat('#cfc8bd', {op: .999}), 0, 3.75, 0, {cast: false, rad: .03}); techo.material = techo.material.clone(); techo.material.transparent = true;
    K.tick(t => { const u = ease(u01(t, 0, dur * .45)); techo.position.y = 3.75 + u * 7; techo.material.opacity = 1 - u; techo.visible = u < .98 });
    return {dur, camara: viaje(M, p, [6.5, 12, 10], [5.2, 5.6, 8.4], [0, 0, -.5], [-.2, .9, -.8], {foco: [0, 1, -1]})} },
  // obra: caños y cables que caen en su lugar y después el piso nuevo los tapa
  async n1_obra(M, p) { const dur = D(p); const {K} = localVacio(M, {roto: false}); luz(M, 'interior', {radio: 8});
    const cob = '#d08a52', pvc = '#f2f2ee'; const piezas = [];
    const tramo = (x, z, L, rot, c, r = .06) => { const m = K.cy(r, L, c, x, .07, z, {rz: rot === 'x' ? Math.PI / 2 : 0, rx: rot === 'z' ? Math.PI / 2 : 0, m: c === cob ? .5 : 0, r: .4}); piezas.push(m) };
    tramo(-1.5, -2.3, 4.6, 'x', pvc, .09); tramo(-3.8, -1.0, 2.6, 'z', pvc, .09); tramo(1.2, -1.2, 2.2, 'z', cob); tramo(-.2, -.2, 2.8, 'x', cob); tramo(2.6, .4, 2.4, 'x', cob); tramo(-2.4, .6, 2.6, 'z', pvc, .07);
    const pileta = K.grupo(-2.5, 0, -2.55); K.rb(1.0, .85, .55, P.blanco, 0, .425, 0, {parent: pileta}); K.rb(.8, .12, .4, P.acero, 0, .86, .02, {parent: pileta, m: .6, r: .3}); K.cy(.02, .3, P.acero, 0, 1.05, -.18, {parent: pileta, m: .7}); piezas.push(pileta);
    const termo = K.cy(.28, 1.4, P.blanco, -4.4, .7, -2.4); piezas.push(termo);
    const tablero = K.grupo(3.6, 1.2, -2.88); K.rb(.5, .7, .1, P.grisOsc, 0, .35, 0, {parent: tablero}); K.rb(.05, 1.0, .05, P.grisClaro, -.12, -.45, .02, {parent: tablero}); piezas.push(tablero);
    for (const x of [-1.0, 1.4, 3.0]) { const e = K.grupo(x, .35, -2.88); K.rb(.12, .18, .04, P.blanco, 0, 0, 0, {parent: e, rad: .01}); K.rb(.02, .05, .02, P.tinta, 0, 0, .025, {parent: e}); piezas.push(e) }
    const caen = caida(piezas, {t0: dur * .05, en: dur * .4, alto: 2.2});
    // piso nuevo en baldosas que tapa todo (y lo que costó, no se ve)
    const tex = SUP.damero(K, [1, 1], {a: '#fbf3ea', b: '#f6c1cf'}); const losas = [];
    for (let i = 0; i < 10; i++) for (let j = 0; j < 6; j++) { if (i === 0 && j === 0) continue; const m = K.bx(.99, .18, .99, K.mat('#ffffff', {map: tex}), -4.5 + i, .09, -2.5 + j, {cast: false}); m.userData.y0 = .09; m.userData.tc = dur * .6 + (i + j) * dur * .02; losas.push(m) }
    K.tick(t => losas.forEach(m => { const u = cl((t - m.userData.tc) / .35); m.visible = u > 0; m.position.y = m.userData.y0 + 1.5 * (1 - rebote(u)) }));
    const plom = await extra(M, ELENCO.clientes[3], {x: .2, y: 0, z: .9, h: 1.5, ry: -2.6, look: {gorro: 'gorra', gorroColor: P.azul, delantal: P.azulOsc}, tramos: [[0, 'interact-right'], [dur * .55, 'emote-yes']],
      upd: (t, o) => { o.position.y = t > dur * .6 + (4.5 + 3.4) * dur * .02 ? .18 : 0 }});
    const orb = orbita(M, p, [-.5, 0, -.5], 11.5, 10, .6, .25, [-.5, .2, -.6]);
    return {dur, camara(t) { caen(t); orb(t) }} },
  // vitrina usada de 12 gustos: entra en un carrito, etiquetas $4,500 y $8,500 tachado
  async n1_vitrina(M, p) { const dur = D(p); const {K} = localVacio(M, {pintado: true, roto: false}); luz(M, 'interior', {radio: 8});
    const G = K.grupo(0, 0, -1.4); mostrador(K, {parent: G, w: 2.5, color: P.rosa, mesada: '#fffaf5'}); vitrinaHelados(K, {parent: G, y: .95, z: .05, w: 2.16});
    const carro = K.rb(2.7, .1, 1.0, P.grisOsc, 0, .05, 0, {parent: G}); G.children.forEach(c => { if (c !== carro) c.position.y += .1 });
    const t1 = etiquetaPrecio(K, '$4,500', .78, 1.75, -.62, {w: .55, base: 1.08, fondo: P.verde, col: '#ffffff'});
    const t2 = etiquetaPrecio(K, '$8,500', -.78, 1.75, -.62, {w: .55, base: 1.08, fondo: P.blanco, col: P.grisOsc, tachado: true});
    K.tick(t => { const u = ease(u01(t, 0, dur * .3)); G.position.x = lerp(-6, 0, u);
      for (const [g, a] of [[t1, .4], [t2, .62]]) { const s = E2(u01(t, dur * a, dur * a + .35)); g.scale.setScalar(Math.max(.001, s)); g.visible = s > 0 } });
    return {dur, camara: viaje(M, p, [-2.4, 1.45, 2.9], [.9, 1.6, 2.7], [-.1, 1.3, -1.2], [.55, 1.38, -1.3], {foco: [0, 1.2, -1.3]})} },
  // "te ahorrás $4,000": TÚ guiña al lado de la vitrina
  async n1_tu_guino(M, p) { const {K} = localVacio(M, {pintado: true, roto: false}); luz(M, 'interior', {radio: 8});
    const G = K.grupo(0, 0, -1.4); mostrador(K, {parent: G, w: 2.5, color: P.rosa, mesada: '#fffaf5'}); vitrinaHelados(K, {parent: G, y: .95, z: .05, w: 2.16});
    etiquetaPrecio(K, '$4,500', .78, 1.75, -.62, {w: .55, base: 1.08, fondo: P.verde, col: '#ffffff'});
    const yo = await tu(M, {x: 1.75, y: 0, z: -.3, h: 1.55, ry: -.35, look: 'casa', tramos: [[0, 'emote-yes']]}); caraDibujada(M, yo, 'canchera');
    return {dur: D(p), camara: viaje(M, p, [1.4, 1.6, 2.5], [1.15, 1.52, 2.05], [1.2, 1.12, -.5], [1.3, 1.15, -.45], {foco: [1.75, 1.35, -.3]})} },
  // inserto: permiso con sello que baja (APROBADO sin letras: tilde verde)
  async n1_permisos(M, p) { const dur = D(p); const K = estudio(M, {fondo: '#e4f2e8', mesa: P.maderaClara});
    const permiso = lienzo(K, 400, 520, (c, w, h) => { c.fillStyle = '#fffdf6'; c.fillRect(0, 0, w, h); c.strokeStyle = P.verdeOsc; c.lineWidth = 14; c.strokeRect(14, 14, w - 28, h - 28); icono(c, 'documento', w / 2, 120, 130);
      c.fillStyle = '#ccd3dc'; for (let i = 0; i < 5; i++) c.fillRect(60, 220 + i * 34, 280 - (i % 2) * 60, 12); txt(c, '$2,000', w / 2, 440, 54, P.tinta, {peso: 900}) });
    K.panel(.3, .39, permiso, -.05, .752, 0, {rx: -Math.PI / 2, ei: .15}); PR.papel(K, {x: .25, y: .751, z: -.05, ry: .3, tex: T.contrato(K, {firmado: false})});
    const marca = K.panel(.12, .12, T.icono(K, 'check', {fondo: null}), .0, .754, .07, {rx: -Math.PI / 2, ei: .3, alpha: true}); marca.visible = false;
    const sello = K.grupo(0, 1.2, .07); K.rb(.13, .05, .13, P.rojo, 0, 0, 0, {parent: sello, rad: .01}); K.cy(.03, .12, P.maderaOsc, 0, .08, 0, {parent: sello}); K.sp(.05, P.maderaOsc, 0, .17, 0, {parent: sello});
    const th = dur * .55;
    K.tick(t => { const d = u01(t, th - .35, th), up = u01(t, th + .15, th + .55); sello.position.y = .78 + (1 - d * d) * .45 + up * .4; marca.visible = t >= th; sello.position.x = lerp(.15, 0, u01(t, 0, th - .4)) });
    return {dur, camara: viaje(M, p, [.1, 1.5, .75], [.05, 1.28, .52], [0, .75, 0], [0, .76, .02], {foco: [0, .76, 0]})} },
  // la registradora y el posnet caen en el mostrador; órbita
  async n1_pos(M, p) { const dur = D(p); await heladeria(M); luz(M, 'interior', {radio: 10});
    const reg = cerca(M, .3, -1.45, .05, .95), pos = cerca(M, .85, -1.15, .05, .95);
    const cae = caida([...reg, ...pos], {t0: dur * .08, en: dur * .25, alto: 1.2});
    const orb = orbita(M, p, [.55, 1.1, -1.3], 1.7, 1.75, .55, -.25, [.55, 1.15, -1.3]);
    return {dur, camara(t) { cae(t); orb(t) }} },
  // utensilios: licuadoras, conos, plancha de barquillos y cucharas caen sobre la mesada de atrás
  async n1_utensilios(M, p) { const dur = D(p); const K = kit(M); await heladeria(M); luz(M, 'interior', {radio: 10});
    const [mt] = cerca(M, -1.4, -3.05, .05); const extra_ = [planchaWaffle(K, {x: -3.7, y: 1.16, z: -3.05}), cuchara(K, {x: -3.1, y: 1.16, z: -2.95, ry: .3}), cuchara(K, {x: -2.95, y: 1.16, z: -3.1, ry: -.2, color: P.menta}), cuchara(K, {x: -3.25, y: 1.16, z: -3.15, ry: .1, color: P.manteca})];
    const cosas = [...(mt ? mt.children.slice(8) : []), ...extra_].sort((a, b) => a.getWorldPosition(new M.THREE.Vector3()).x - b.getWorldPosition(new M.THREE.Vector3()).x);
    const cae = caida(cosas, {t0: dur * .05, en: dur * .6, alto: 1.4, dur: .4});
    const cam = viaje(M, p, [-3.9, 1.85, -.95], [-1.3, 1.85, -.95], [-3.7, 1.2, -3.0], [-1.1, 1.2, -3.0], {foco: [-2, 1.2, -3]});
    return {dur, camara(t) { cae(t); cam(t) }} },
  // primera carga de mercadería: cajas que caen en pila; TÚ carga una
  async n1_inventario(M, p) { const dur = D(p); const K = kit(M); await heladeria(M); luz(M, 'interior', {radio: 10});
    const cajas = []; const r = rnd(8); let k = 0;
    for (const [x, z] of [[2.3, -2.6], [2.85, -2.6], [3.4, -2.6], [2.55, -2.1], [3.15, -2.1]]) { let y = 0; for (let n = 0; n < 2 + (k++ % 2); n++) { const h = .32 + r() * .1; cajas.push(PR.cajaCarton(K, {x: x + (r() - .5) * .06, y, z, w: .5, h, d: .42, ry: (r() - .5) * .3, icono: ['cono', 'caja', 'vaso'][n % 2 === 0 ? 0 : 1]})); y += h + .005 } }
    cajas.sort((a, b) => a.position.y - b.position.y);
    const cae = caida(cajas, {t0: dur * .05, en: dur * .55, alto: 2.2, dur: .4});
    const yo = await tu(M, {x: .9, y: 0, z: -1.1, h: 1.5, ry: .7, look: 'helado', tramos: [[0, 'holding-both']]});
    enMano(M, yo, g => PR.cajaCarton(K, {parent: g, w: .3, h: .22, d: .22, x: .25, y: -.12, z: .12, icono: 'cono'}), {lado: 'right', x: .02, y: 0, z: .05});
    caraDibujada(M, yo, 'feliz');
    const cam = viaje(M, p, [4.8, 1.7, 3.6], [3.9, 1.6, 2.7], [2.0, .9, -1.6], [1.9, 1.0, -1.6], {foco: [2.2, .8, -2]});
    return {dur, camara(t) { cae(t); cam(t) }} },
  // exterior: mesas y sillas caen en la vereda y el cartel del cucurucho se enciende
  async n1_muebles_cartel(M, p) { const dur = D(p); const K = kit(M); const L = await calleBase(M, {gente: false}); luz(M, 'atardecer', {radio: 22}); luzVidriera(M, -1.4, 2.2, 1.0, {int: 3});
    const muebles = [];
    for (const x of [-3.4, -.6, 2.0]) { const g = K.grupo(x, 0, 2.4); K.cy(.55, .08, '#fff6ef', 0, 1.0, 0, {parent: g}); K.cy(.06, 1, '#5b6475', 0, .5, 0, {parent: g}); muebles.push(g);
      for (const dx of [-.9, .9]) { const s = K.grupo(x + dx, 0, 2.4); K.cy(.3, .06, '#ef6f7c', 0, .62, 0, {parent: s}); K.cy(.05, .6, '#5b6475', 0, .3, 0, {parent: s}); muebles.push(s) } }
    const cae = caida(muebles, {t0: dur * .03, en: dur * .4, alto: 2.5});
    const cartel = L.G.children[L.G.children.length - 1]; const mats = []; cartel.traverse(m => { if (m.isMesh) { m.material = m.material.clone(); m.material.emissive = new M.THREE.Color(m.material.color); m.material.emissiveIntensity = 0; mats.push(m.material) } });
    const foco = new M.THREE.PointLight('#ffd0e0', 0, 9, 1.4); foco.position.set(0, 6.6, 1.2); M.S.add(foco);
    const ton = dur * .58;
    const cam = viaje(M, p, [3.2, 1.3, 9.2], [-.4, 3.6, 13.5], [-.6, 1.4, 1.6], [0, 4.2, -.6], {foco: [0, 3, 0]});
    return {dur, camara(t) { cae(t); const e = u01(t, ton, ton + .25) * (1 - .25 * u01(t, ton + .25, ton + .6)) + .1 * Math.sin(t * 9) * u01(t, ton, ton + .1) * (1 - u01(t, ton + .2, ton + .3));
      mats.forEach(m => m.emissiveIntensity = .55 * e); foco.intensity = 22 * e; cam(t) }} },
  // total: la heladería terminada (sin clientes), TÚ en el medio; órbita lenta
  async n1_total(M, p) { await heladeria(M); luz(M, 'interior', {radio: 10});
    const yo = await tu(M, {x: .9, y: 0, z: .5, h: 1.55, ry: .35, look: 'helado', tramos: [[0, 'idle']]}); caraDibujada(M, yo, 'wow');
    return {dur: D(p), camara: orbita(M, p, [-.5, 0, -.5], 9.2, 2.6, -.45, .05, [-.2, 1.25, -.6], {r1: 8.2, y1: 2.3})} },
  // entrevista a DANI en una mesa del local
  async n1_dani_entrevista(M, p) { const K = kit(M); await heladeria(M); luz(M, 'interior', {radio: 10});
    const [, dani] = await Promise.all([tu(M, {x: 1.85, y: ySentado(.48), z: 1.2, ry: Math.PI / 2, look: 'casa', tramos: [[0, 'sit']]}),
      extra(M, ELENCO.empleada, {x: 3.35, y: ySentado(.48), z: 1.2, ry: -Math.PI / 2, tramos: [[0, 'sit']]})]);
    caraDibujada(M, dani, 'feliz'); PR.papel(K, {x: 2.4, y: .781, z: 1.35, ry: .4});
    return {dur: D(p), camara: viaje(M, p, [.9, 1.7, 3.7], [1.4, 1.6, 3.15], [3.0, 1.05, 1.2], [3.1, 1.08, 1.2], {foco: [3.35, 1.1, 1.2]})} },
  // DANI habla: detrás del mostrador, ya armando un cucurucho de barquillo
  async n1_dani_habla(M, p) { const dur = D(p); const K = kit(M); await heladeria(M); luz(M, 'interior', {radio: 10});
    planchaWaffle(K, {x: -3.35, y: .95, z: -1.55, ry: .3});
    const g = dur / 4;
    const dani = await extra(M, ELENCO.empleada, {x: -3.0, y: .2, z: -2.25, h: 1.5, ry: -1.15, look: {delantal: P.rosa}, tramos: [[0, 'interact-left'], [g, 'emote-yes'], [g * 2, 'interact-right'], [g * 3, 'holding-right']]});
    caraDibujada(M, dani, 'feliz'); enMano(M, dani, gg => PR.cucurucho(K, {parent: gg, s: 1.1, gustos: [P.manteca]}), {y: -.06});
    return {dur, camara: viaje(M, p, [-5.4, 1.95, -1.15], [-5.05, 1.88, -1.45], [-3.0, 1.28, -2.25], [-3.0, 1.3, -2.3], {foco: [-3.0, 1.4, -2.25]})} },
  // el equipo: DANI y el segundo empleado detrás del mostrador; dolly lateral
  async n1_staff(M, p) { await heladeria(M); luz(M, 'interior', {radio: 10});
    const [dani, emp] = await Promise.all([
      extra(M, ELENCO.empleada, {x: -3.2, y: .2, z: -2.2, h: 1.5, ry: .15, look: {delantal: P.rosa, gorro: 'papel', gorroColor: '#ffffff'}, tramos: [[0, 'idle'], [1.2, 'emote-yes']]}),
      extra(M, ELENCO.empleado, {x: -1.7, y: .2, z: -2.2, h: 1.55, ry: -.15, look: {delantal: P.rosa, gorro: 'papel', gorroColor: '#ffffff'}, tramos: [[0, 'interact-right'], [2.2, 'idle']]}),
      tu(M, {x: -.2, y: 0, z: .2, h: 1.55, ry: -2.5, look: 'casa', tramos: [[0, 'idle'], [1.8, 'emote-yes']]})]);
    caraDibujada(M, dani, 'feliz');
    return {dur: D(p), camara: viaje(M, p, [-4.4, 2.35, 2.2], [-1.1, 2.3, 2.5], [-2.7, 1.25, -1.9], [-2.2, 1.25, -1.9], {foco: [-2.4, 1.3, -2]})} },
  // 1 de mayo: das vuelta el cartel CLOSED → OPEN en la puerta
  async n1_cartel_open(M, p) { const dur = D(p); const K = kit(M); await calleBase(M, {gente: false, autos: false}); luz(M, 'manana', {radio: 18});
    const g = K.grupo(2.88, 1.95, -.24); K.cy(.006, .3, P.tinta, -.2, .2, 0, {parent: g, rz: -.6, cast: false}); K.cy(.006, .3, P.tinta, .2, .2, 0, {parent: g, rz: .6, cast: false});
    const hoja = K.grupo(0, 0, 0, {parent: g}); K.panel(.62, .31, texCartel(K, 'CLOSED', P.rojo), 0, 0, .006, {parent: hoja, ei: .3}); K.panel(.62, .31, texCartel(K, 'OPEN', P.verde), 0, 0, -.006, {parent: hoja, ry: Math.PI, ei: .3});
    const yo = await tu(M, {x: 2.05, y: .15, z: .45, h: 1.55, ry: .75, look: 'helado', tramos: [[0, 'idle'], [dur * .25, 'interact-right'], [dur * .7, 'emote-yes']]}); caraDibujada(M, yo, 'feliz');
    K.tick(t => { const u = ease(u01(t, dur * .3, dur * .62)); hoja.rotation.y = Math.PI * u; hoja.rotation.z = .08 * Math.sin(t * 7) * (1 - u01(t, dur * .62, dur)) });
    return {dur, camara: viaje(M, p, [4.1, 1.75, 3.3], [3.7, 1.82, 2.5], [2.45, 1.6, -.2], [2.6, 1.7, -.25], {foco: [2.6, 1.8, -.24]})} },

  // ---------------------------------------------------------- 3 · LEVEL 2 · OPENING MONTH
  // día de apertura: nublado, el local vacío; time-lapse con el reloj de pared
  async n1_dia_apertura(M, p) { const dur = D(p); await heladeria(M); luz(M, 'interiorFrio', {radio: 10});
    const relojes = conMetodo(M, 'hora');
    const [, dani, c1, c2] = await Promise.all([tu(M, {x: -2.6, y: .2, z: -2.2, h: 1.55, ry: .2, look: 'helado', tramos: [[0, 'idle']]}),
      extra(M, ELENCO.empleada, {x: -.8, y: .2, z: -2.2, h: 1.5, ry: 0, look: {delantal: P.rosa}, tramos: [[0, 'interact-left']]}),
      extra(M, ELENCO.clientes[2], {x: .4, y: 0, z: -.3, h: 1.5, ry: Math.PI * .95, tramos: [[0, 'idle']]}),
      extra(M, ELENCO.clientes[1], {x: 1.1, y: 0, z: -.2, h: 1.45, ry: Math.PI * 1.05, tramos: [[0, 'idle']]})]);
    const cam = viaje(M, p, [4.6, 2.5, 6.4], [3.3, 2.15, 4.8], [-1.6, 1.3, -1.8], [-1.9, 1.3, -1.9], {foco: [-1.8, 1.2, -2]});
    return {dur, camara(t) { const u = t / dur; relojes.forEach(r => r.hora(11 + 8 * u, (8 * u * 60) % 60)); c1.visible = (u * 3.2) % 1 < .35; c2.visible = ((u * 3.2) + .55) % 1 < .25; cam(t) }} },
  // primer plano: TÚ mirando el reloj, haciendo cuentas
  async n1_reloj_mira(M, p) { await heladeria(M); luz(M, 'interiorFrio', {radio: 10});
    const yo = await tu(M, {x: -2.2, y: .2, z: -2.2, h: 1.55, ry: 1.2, look: 'helado', tramos: [[0, 'idle']]}); caraDibujada(M, yo, 'shock');
    return {dur: D(p), camara: viaje(M, p, [-.3, 1.78, -1.72], [-.62, 1.74, -1.95], [-2.2, 1.3, -2.65], [-2.2, 1.32, -2.7], {foco: [-2.6, 1.5, -2.2]})} },
  // DANI limpia un mostrador que ya está limpio
  async n1_dani_limpia(M, p) { const dur = D(p); const K = kit(M); await heladeria(M); luz(M, 'interiorFrio', {radio: 10});
    const dani = await extra(M, ELENCO.empleada, {x: 1.45, y: .2, z: -2.0, h: 1.5, ry: 0, look: {delantal: P.rosa}, tramos: [[0, 'interact-left'], [dur * .5, 'interact-right']]});
    enMano(M, dani, g => K.rb(.14, .03, .1, P.cielo, 0, 0, 0, {parent: g, rad: .01}), {lado: 'left'});
    return {dur, camara: viaje(M, p, [2.1, 1.9, .65], [1.75, 1.85, .2], [1.95, 1.3, -2.0], [2.0, 1.32, -2.0], {foco: [1.45, 1.3, -2]})} },
  // time-lapse exterior: de nublado a sol (llega el fin de semana)
  async n1_timelapse_sol(M, p) { const dur = D(p); await calleBase(M, {gente: true}); luz(M, 'lluvia', {radio: 22}); luzVidriera(M, -1.4, 2.2, 1.0, {int: 3});
    const A = PRESETS.lluvia, B = PRESETS.mediodia, C = M.THREE.Color;
    const mix = (a, b, u) => new C(a).lerp(new C(b), u);
    const cam = orbita(M, p, [0, 0, 0], 16, 4.5, .45, -.1, [0, 2.4, 0]);
    const llegan = await Promise.all([extra(M, 'mini_female_f', {x: -2.2, y: .15, z: 2.6, h: 1.5, ry: .3, tramos: [[0, 'emote-yes']]}), extra(M, 'mini_male_b', {x: -1.4, y: .15, z: 3.0, h: 1.1, ry: -.2, tramos: [[0, 'idle']]}), extra(M, 'mini_male_a', {x: 1.8, y: .15, z: 2.4, h: 1.5, ry: -.5, tramos: [[0, 'emote-yes']]})]);
    return {dur, camara(t) { const u = ease(u01(t, dur * .1, dur * .8)); llegan.forEach((o, i) => o.visible = u > .45 + i * .15);
      M.sol.color.copy(mix(A.sol[0], B.sol[0], u)); M.sol.intensity = lerp(A.sol[1], B.sol[1], u); M.hemi.color.copy(mix(A.hemi[0], B.hemi[0], u)); M.hemi.groundColor.copy(mix(A.hemi[1], B.hemi[1], u)); M.hemi.intensity = lerp(A.hemi[2], B.hemi[2], u);
      M.skyU.a.value.copy(mix(A.cielo[0], B.cielo[0], u)); M.skyU.b.value.copy(mix(A.cielo[1], B.cielo[1], u)); M.S.fog.color.copy(mix(A.niebla[0], B.niebla[0], u)); M.S.fog.near = lerp(A.niebla[1], B.niebla[1], u); M.S.fog.far = lerp(A.niebla[2], B.niebla[2], u);
      M.R.toneMappingExposure = lerp(A.exp * .72, B.exp * 1.08, u); M.sol.intensity *= lerp(.5, 1.15, u); M.S.environmentIntensity = lerp(A.env, B.env, u); cam(t) }} },
  // la fila: chicos, perros, la fila llega a la vereda. p.cam = 'grua' (sube) | 'baja' (a la altura de la gente)
  async n1_fila(M, p) { const dur = D(p); const K = kit(M); await calleBase(M, {gente: false}); luz(M, 'mediodia', {radio: 22}); luzVidriera(M, -1.4, 2.2, 1.0, {int: 2});
    const pts = [[2.9, .55], [3.6, .85], [4.3, 1.15], [5.0, 1.5], [5.65, 1.9], [6.25, 2.4], [6.8, 3.0], [7.25, 3.6], [7.6, 4.3], [-.2, 1.8]];
    const mods = ['mini_female_c', 'mini_male_b', 'mini_female_f', 'mini_male_f', 'mini_male_a', 'mini_female_e', 'mini_male_d', 'mini_female_d', 'mini_male_b', 'mini_female_f'];
    const hs = [1.5, 1.1, 1.45, 1.55, 1.05, 1.5, 1.15, 1.5, 1.5, 1.45]; const anims = ['idle', 'emote-yes', 'idle', 'holding-right', 'emote-yes', 'idle', 'idle', 'holding-right', 'idle', 'holding-right'];
    const gente = await Promise.all(pts.map(([x, z], i) => { const prev = i === 0 ? [2.9, -.3] : i === 9 ? [-.2, 4] : pts[i - 1];
      return extra(M, mods[i], {x, y: .15, z, h: hs[i], ry: Math.atan2(prev[0] - x, prev[1] - z), tramos: [[0, anims[i]], [(i * .37) % 1.5 + 1, i % 3 ? 'idle' : 'emote-yes']]}) }));
    gente.forEach((o, i) => { if (anims[i] === 'holding-right') enMano(M, o, g => PR.cucurucho(K, {parent: g, s: 1.1, gustos: [[P.rosa, P.menta, P.manteca][i % 3]]}), {y: -.06}) });
    for (const o of M.S.children) { const q = o.position; if ((Math.abs(q.x - 7) < .5 && Math.abs(q.z - 4.2) < .5) || (q.x > 5.3 && q.x < 6.4 && Math.abs(q.z - 4.6) < .3)) o.visible = false }
    await Promise.all([M.put('shiba', {x: 4.0, y: .15, z: 1.55, h: .55, ry: -2.2}), M.put('pug', {x: 6.6, y: .15, z: 3.5, h: .45, ry: -2.6})]);
    const cam = p.cam === 'baja' ? viaje(M, p, [.5, 1.6, 3.7], [1.2, 1.7, 4.3], [5.5, 1.0, 2.2], [5.8, 1.0, 2.4], {foco: [4.5, 1, 1.6]})
      : viaje(M, p, [9.5, 1.4, 8.0], [3.0, 7.8, 14.5], [5.0, 1.1, 1.8], [3.3, 1.0, 1.0], {foco: [5, 1, 2]});
    return {dur, camara: cam} },
  // inserto: el cucurucho en el mostrador (cuánto vale y cuánto cuesta)
  async n1_cono_costo(M, p) { const K = kit(M); await heladeria(M); luz(M, 'interior', {radio: 10});
    K.rb(.2, .006, .2, '#ffffff', -.75, .953, -1.0, {rad: .002});
    return {dur: D(p), camara: orbita(M, p, [-.72, 1.1, -1.0], .9, 1.28, .5, -.1, [-.7, 1.12, -1.0], {r1: .75, y1: 1.22})} },
  // TÚ con un cucurucho en la mano, feliz
  async n1_cono_mano(M, p) { const K = kit(M); await heladeria(M); luz(M, 'interior', {radio: 10});
    const yo = await tu(M, {x: -2.2, y: .2, z: -2.2, h: 1.55, ry: 1.2, look: 'helado', tramos: [[0, 'holding-right']]}); caraDibujada(M, yo, 'feliz');
    enMano(M, yo, g => PR.cucurucho(K, {parent: g, s: 1.2, gustos: [P.rosaFuerte, P.menta]}), {y: -.06});
    return {dur: D(p), camara: viaje(M, p, [-.35, 1.75, -1.7], [-.65, 1.72, -1.92], [-2.2, 1.3, -2.15], [-2.2, 1.32, -2.2], {foco: [-2.2, 1.4, -2.2]})} },
  // de noche, el local cerrado: TÚ con la libreta en una mesa
  async n1_noche_libreta(M, p) { const K = kit(M); await heladeria(M); luz(M, 'interiorNoche', {radio: 10});
    const l = new M.THREE.PointLight('#ffd7a0', 7, 4, 1.5); l.position.set(2.6, 2.3, 1.2); M.S.add(l);
    PR.papel(K, {x: 2.35, y: .781, z: 1.25, ry: .3}); PR.boligrafo(K, {x: 2.4, y: .79, z: 1.1}); PR.calculadora(K, {x: 2.55, y: .78, z: 1.45, cifra: '10,000'});
    const yo = await tu(M, {x: 1.85, y: ySentado(.48), z: 1.2, ry: Math.PI / 2, look: 'helado', tramos: [[0, 'sit']]});
    nocturno(M); return {dur: D(p), camara: viaje(M, p, [5.0, 2.3, 4.6], [4.2, 1.95, 3.6], [2.3, 1.0, 1.1], [2.2, 1.0, 1.2], {foco: [2.1, 1.0, 1.2]})} },
  // inserto cenital: las facturas del mes caen sobre la mesa, una por monto
  async n1_facturas(M, p) { const dur = D(p); const K = estudio(M, {fondo: '#2b3150', mesa: P.madera, preset: 'interiorNoche'});
    const l = new M.THREE.PointLight('#ffd7a0', 6, 4, 1.4); l.position.set(-.1, 1.9, .2); M.S.add(l);
    const fs = [['llave', '$2,500', P.coral, -.32, -.1, -.25], ['persona', '$6,000', P.azul, -.05, .08, .18], ['rayo', '$900', P.manteca, -.4, .18, .35], ['casa', '$600', P.menta, .15, -.22, -.12]];
    const ts = [.06, .32, .55, .8];
    const hojas = fs.map(([ic, m, col, x, z, ry], i) => { const g = K.grupo(x, .752 + i * .002, z, {ry}); K.panel(.3, .4, texFactura(K, ic, m, col), 0, 0, 0, {parent: g, rx: -Math.PI / 2, ei: .25}); g.userData.tc = ts[i] * dur * .95; return g });
    K.tick(t => hojas.forEach(g => { const u = cl((t - g.userData.tc) / .45); g.visible = u > 0; g.position.y = .752 + .9 * (1 - ease(u)); g.rotation.z = (1 - u) * .8 }));
    PR.boligrafo(K, {x: .15, y: .76, z: .1}); PR.taza(K, {x: .2, y: .75, z: -.3, color: P.rosa});
    nocturno(M); return {dur, camara: orbita(M, p, [.1, 0, .05], .35, 2.3, .3, -.2, [.12, .75, 0], {y1: 2.05, r1: .25})} },
  // punto de equilibrio: un tubo que se llena de helado hasta la meta de 85 por día
  async n1_breakeven(M, p) { const dur = D(p); const K = kit(M); await heladeria(M); luz(M, 'interiorNoche', {radio: 10});
    const l = new M.THREE.PointLight('#ffe2b8', 6, 6, 1.4); l.position.set(.6, 2.8, 2.2); M.S.add(l);
    const x = .6, z = 1.0, H = 2.2, meta = 1.55;
    K.cy(.36, .12, P.tinta, x, .06, z, {seg: 32}); K.cy(.3, H, K.vidrio(.18), x, .12 + H / 2, z, {cast: false, seg: 32}); K.cy(.33, .06, P.tinta, x, .12 + H + .03, z, {seg: 32});
    const capas = []; const cols = [P.rosa, '#fff1d6', P.menta, P.manteca, '#8a5a44', P.lila]; for (let i = 0; i < 6; i++) { const m = K.cy(.27, 1, cols[i], x, 0, z, {seg: 28, r: .5}); capas.push(m) }
    K.to(.36, .03, P.dorado, x, .12 + meta, z, {rx: Math.PI / 2, m: .5, e: P.dorado, ei: .4}); const g85 = K.grupo(x + .55, .12 + meta, z); K.rb(.5, .3, .04, P.dorado, 0, 0, 0, {parent: g85, rad: .03}); K.panel(.42, .25, T.numero(K, '85', {col: P.tinta}), 0, 0, .025, {parent: g85, ei: .4, alpha: true});
    K.tick(t => { const nivel = meta * ease(u01(t, dur * .12, dur * .55)) + .04 * Math.sin(t * 5) * u01(t, dur * .55, dur * .6); const hc = Math.max(.001, nivel) / 6;
      capas.forEach((m, i) => { m.scale.y = hc; m.position.y = .12 + hc * (i + .5) }) });
    await tu(M, {x: -.7, y: 0, z: 1.5, h: 1.55, ry: 1.0, look: 'helado', tramos: [[0, 'idle']]});
    nocturno(M); return {dur, camara: viaje(M, p, [3.6, 2.0, 6.4], [2.1, 1.75, 4.3], [.4, 1.45, 1.0], [.5, 1.5, 1.0], {foco: [.6, 1.5, 1]})} },
  // mayo se termina: los días se tachan en el calendario
  async n1_mayo_cierra(M, p) { const dur = D(p); const K = estudio(M, {fondo: '#ffe9c9', mesa: P.maderaClara});
    const cal = calendarioMes(K, {x: 0, y: 1.6, z: -1.5}); PR.monedas(K, {x: .5, y: .75, z: -.6, n: 9}); PR.pilaBilletes(K, {x: -.55, y: .75, z: -.6, alto: .08, ry: .3}); PR.planta(K, {x: 1.1, y: .75, z: -1.2, tipo: 'suculenta'});
    const cam = viaje(M, p, [.3, 1.35, 2.2], [.05, 1.5, 1.6], [0, 1.4, -1.5], [0, 1.55, -1.5], {foco: [0, 1.6, -1.5]});
    return {dur, camara(t) { cal.tachar(u01(t, 0, dur * .6)); cam(t) }} },
  // TÚ y DANI chocan los cucuruchos como un brindis; confeti
  async n1_brindis(M, p) { const dur = D(p); const K = kit(M); await heladeria(M); luz(M, 'interior', {radio: 10});
    const [yo, dani] = await Promise.all([tu(M, {x: 1.5, y: 0, z: .5, h: 1.55, ry: .75, look: 'helado', tramos: [[0, 'holding-right'], [dur * .6, 'emote-yes']]}),
      extra(M, ELENCO.empleada, {x: 2.4, y: 0, z: .5, h: 1.5, ry: -.75, look: {delantal: P.rosa}, tramos: [[0, 'holding-right'], [dur * .65, 'emote-yes']]})]);
    for (const [o, c] of [[yo, P.rosaFuerte], [dani, P.menta]]) { caraDibujada(M, o, 'feliz'); enMano(M, o, g => PR.cucurucho(K, {parent: g, s: 1.2, gustos: [c]}), {y: -.06}) }
    confeti(K, {centro: [1.95, 2.3, .6], t0: dur * .3, n: 180, radio: 1.6});
    return {dur, camara: viaje(M, p, [1.85, 1.75, 3.6], [1.95, 1.65, 2.95], [1.95, 1.08, .5], [1.95, 1.1, .5], {foco: [1.95, 1.3, .5]})} },
};
const E2 = u => u <= 0 ? 0 : 1 + 2.7 * Math.pow(u - 1, 3) + 1.7 * Math.pow(u - 1, 2);

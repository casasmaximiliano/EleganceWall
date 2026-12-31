// EP06 (limpieza de casas, Louisville) · secciones 4, 5 y 6 (LEVEL 3 muy barata · COSTO OCULTO #2 el baúl · COSTO OCULTO #3 el seis por ciento). Tomas con prefijo e6b_.
// p.v elige la vista; p.ev = segundos (de la toma) en que pasa cada cosa, los calcula guiones/gen/ep06_plan_n2.py.
// Prueba: node foto.js "ep06&q=borrador&toma=e6b_porche&dur=4&p={\"v\":\"habla\"}" out/prueba/e6b 0,2,3.9
import * as C from './ep06_comun.js';
import {sala} from '../lib/sala.js';
import {lavarropasFrontal} from '../lib/sets_lavanderia.js';
const {kit, P, rnd, PR, luz, u01, D, ease, lerp, va, toma, pop, cae, suma, estudio, enMano, derecho, cara, caras, vapor, ySentado, texCartel, cargarFuentes, sobre, linterna, balde, trapeador,
  TU, GAIL, LOIS, TASHA, PRIYA, MECANICO, setAgencia, setLois, setVereda, setSofa, setPriya, setMapa, LIMPIO,
  alternador, aspiradora, caddy, billete100, celular, libretaMillas, factura, tablero, volanteAuto, calendarioPretzel, volante} = C;

const PI = Math.PI;
const ev = (p, i, def) => p.ev?.[i] ?? def;
const habla = (M, o, a = 'hablando', b = 'feliz', hasta = 99) => { const f = caras(M, o, [a, b]); kit(M).tick(t => f(t < hasta && (t * 2.7) % 1 < .55 ? a : b)) };
const cambia = (M, o, a, b, t0) => { const f = caras(M, o, [a, b]); kit(M).tick(t => f(t < t0 ? a : b)) };
const Y = .28; // piso del porche
// cartel plano con texto
function placa(K, L, {w = 1, h = .4, x = 0, y = 0, z = 0, ry = 0, rx = 0, rz = 0, parent, fondo = '#fff8ec', marco, ei = .3, px = 700} = {}) { const g = K.grupo(x, y, z, {ry, rx, rz, parent}); K.rb(w + .05, h + .05, .03, marco ?? fondo, 0, 0, 0, {parent: g, rad: .015});
  K.panel(w, h, texCartel(K, [].concat(L).map(l => typeof l === 'string' ? {t: l, col: P.tinta} : {col: P.tinta, ...l}), {w: px, h: Math.round(px * h / w), fondo, radio: 16}), 0, 0, .022, {parent: g, ei}); return g }
const enManoCel = (M, o) => derecho(M, o, enMano(M, o, g => PR.celular(kit(M), {parent: g, s: 1.1, y: -.02}), {lado: 'right', x: .27, y: .03, z: .05}));
const enManoLint = (M, o) => enMano(M, o, g => linterna(kit(M), {parent: g, s: .9, rx: PI / 2}), {lado: 'right', x: .27, y: 0, z: .05});
// sentar a alguien dentro de un auto (marca local del auto)
const subir = (auto, o, a = auto.asiento) => { auto.add(o); o.scale.multiplyScalar(.76); o.position.set(a.x, a.y, a.z); o.rotation.set(0, .7, 0) };
async function mesa(M, o) { await cargarFuentes(); return estudio(M, o) }
// colectivo de Louisville (mira a +x)
function colectivo(K, x, z) { const g = K.grupo(x, 0, z); K.rb(3.6, 1.6, 1.0, '#e8a13a', 0, 1.25, 0, {parent: g, rad: .2}); K.rb(3.62, .18, 1.02, '#2d4f8a', 0, .75, 0, {parent: g, rad: .03}); for (let i = 0; i < 6; i++) K.rb(.42, .55, .02, '#bfe3f5', -1.4 + i * .52, 1.55, .51, {parent: g, rad: .05}); placa(K, 'TARC 23', {parent: g, w: .9, h: .22, y: 1.0, z: .52, fondo: '#ffffff'});
  for (const wx of [-1.2, 1.2]) K.cy(.3, 1.04, '#23252d', wx, .3, 0, {parent: g, rx: PI / 2}); return g }
// grúa de auxilio (mira a +x): plataforma baja + cabina
function grua(K, x, z) { const g = K.grupo(x, 0, z); K.rb(3.4, .2, 1.5, '#5b6475', -.4, .5, 0, {parent: g, rad: .05}); K.rb(1.1, 1.25, 1.5, '#ffd23f', 1.95, 1.05, 0, {parent: g, rad: .18}); K.rb(.6, .45, 1.52, '#bfe3f5', 2.12, 1.35, 0, {parent: g, rad: .08}); K.rb(.4, .12, .5, '#ff8a3d', 1.85, 1.75, 0, {parent: g, rad: .04, e: '#ff8a3d', ei: .8}); placa(K, 'TOWING', {parent: g, w: 1.0, h: .28, x: -.4, y: .5, z: .78, fondo: '#ffd23f'});
  for (const wx of [-1.5, .1, 2.0]) K.cy(.3, 1.6, '#23252d', wx, .3, 0, {parent: g, rx: PI / 2}); return g }
// agenda de pared: n casilleros que se llenan de colores; p cruces = casas perdidas
function agenda(K, titulo, total, {x = 0, y = 1.95, z = -.6} = {}) { const g = K.grupo(x, y, z); K.rb(2.9, 1.9, .06, '#fffaf0', 0, 0, 0, {parent: g, rad: .04}); placa(K, [{t: titulo, col: '#ffffff'}], {parent: g, w: 2.7, h: .36, y: .7, z: .05, fondo: '#2d4f8a'});
  const cols = ['#2fc0b0', '#ffd23f', '#ff6fa8', '#8b6fd6', '#f5883d', '#5aa9e6'], celdas = [];
  for (let i = 0; i < total; i++) { const c = i % 8, f = i / 8 | 0, q = K.grupo(-1.19 + c * .34, .34 - f * .33, .06, {parent: g}); K.rb(.27, .26, .02, cols[(i * 5 + f) % 6], 0, 0, 0, {parent: q, rad: .04}); K.rb(.11, .08, .012, '#ffffff', 0, -.035, .016, {parent: q, rad: .008}); K.co(.09, .07, '#ffffff', 0, .045, .016, {parent: q, seg: 4, ry: PI / 4, s: [1, 1, .15]}); celdas.push(q) }
  return {g, celdas} }

// ----- la casa que se limpia: horno, ducha, cama y piso en fila
async function setCasa(M) { const K = kit(M); await cargarFuentes(); sala(K, {w: 13, d: 5.4, h: 3.3, pisoColor: '#c9925f', pared: '#cfe6ee', zocalo: '#f6efe2', zocaloH: .7, rodapie: '#5a4636'}); luz(M, 'manana', {radio: 8, brillo: .9});
  // horno
  K.rb(1.1, 1.0, .7, '#e9ecf1', -3.6, .5, -2.0, {rad: .06}); K.rb(.8, .5, .02, '#2b2f3d', -3.6, .48, -1.64, {rad: .03}); K.rb(.7, .05, .06, P.acero, -3.6, .82, -1.6, {m: .7}); for (let i = 0; i < 4; i++) K.cy(.04, .04, '#2b2f3d', -3.95 + i * .23, .94, -1.64, {rx: PI / 2});
  // ducha
  K.rb(1.3, .14, 1.0, '#f4f7fb', -1.2, .07, -2.1, {rad: .05}); K.bx(.05, 2.1, 1.0, '#9fd1d8', -1.86, 1.2, -2.1); K.bx(1.3, 2.1, .04, '#bfe6ee', -1.2, 1.2, -2.62); K.cy(.025, 1.0, P.acero, -1.2, 1.8, -2.55, {m: .8}); K.cy(.13, .05, P.acero, -1.2, 2.3, -2.4, {m: .8, rx: .3});
  // cama
  K.rb(1.6, .32, 1.6, '#a9744a', 1.2, .2, -1.8, {rad: .05}); const colcha = K.grupo(1.2, .46, -1.8); K.rb(1.55, .2, 1.55, '#8b6fd6', 0, 0, 0, {parent: colcha, rad: .1}); K.rb(.62, .14, .36, '#ffffff', 1.2, .63, -2.3, {rad: .07}); K.rb(1.7, .9, .1, '#8a5a3c', 1.2, .6, -2.65, {rad: .05});
  // piso: balde y trapeador, brillo
  balde(K, {x: 4.45, y: 0, z: -1.2, color: LIMPIO.turquesa}); const charcos = []; for (let i = 0; i < 5; i++) { const c = K.cy(.2 + (i % 2) * .09, .006, K.mat('#e8f8ff', {r: .05, op: .7}), 3.0 + i * .32, .012 + i * .001, -.7 + (i % 3) * .28, {seg: 20, s: [1.4, 1, .7]}); charcos.push(c) }
  return {charcos, colcha} }

export const TOMAS = {
  // ======================= SECCIÓN 4 · LEVEL 3 · muy barata =======================
  // abril en el porche de LOIS, con la limonada. p.v: 'tarjeta' | 'sienta' (TÚ se sienta) | 'lois' (LOIS habla) | 'senala' (apunta las casas con la linterna apagada) | 'quiebra' (cara de TÚ diciendo ciento cincuenta) | 'nadie' (las dos quietas, LOIS toma limonada)
  async e6b_porche(M, p) { const v = p.v ?? 'sienta', s = await setVereda(M, {limonada: true}), K = kit(M);
    if (v === 'tarjeta') return toma(M, p, 'vereda.general');
    PR.silla(K, {x: -.2, y: Y, z: -.65, ry: -.55, color: '#c98d5a'}); PR.silla(K, {x: -1.65, y: Y, z: -.65, ry: .6, color: '#8f3b52'});
    const sy = Y + ySentado(.48), de = v === 'sienta' ? ev(p, 0, .8) : 0;
    const t = await TU(M, {look: 'casa', x: -.2, y: v === 'sienta' ? Y : sy, z: -.65, ry: -.55, expr: v === 'quiebra' ? 'preocupada' : 'feliz', tramos: v === 'sienta' ? [[0, 'idle'], [de, 'sit']] : [[0, 'sit']]});
    if (v === 'sienta') suma(t, tt => { t.position.y = tt < de ? Y : sy });
    const l = await LOIS(M, {x: -1.65, y: sy, z: -.65, ry: .6, expr: 'neutra', tramos: [[0, 'sit'], [v === 'senala' ? .4 : 99, 'interact-right']]});
    if (v === 'lois' || v === 'senala') habla(M, l, 'hablando', 'neutra');
    if (v === 'senala') { derecho(M, l, enManoLint(M, l)); l.rotation.y = .2; return va(M, p, [.5, 1.9, 3.9], [-.4, 1.75, 3.2], [-1.2, 1.1, -.6], [-1.3, 1.1, -.6], {fov: 32}) }
    if (v === 'quiebra') { const f = caras(M, t, ['preocupada', 'shock', 'canchera']); K.tick(tt => f(tt < ev(p, 0, .8) ? 'preocupada' : tt < ev(p, 0, .8) + .7 ? 'shock' : 'canchera')); return va(M, p, [-.9, 1.6, 1.5], [-.75, 1.55, 1.15], [-.2, 1.28, -.65], [-.2, 1.3, -.65], {fov: 28}) }
    if (v === 'lois') return va(M, p, [-.5, 1.6, 1.8], [-.8, 1.55, 1.4], [-1.65, 1.18, -.65], [-1.65, 1.2, -.65], {fov: 29});
    if (v === 'nadie') cambia(M, t, 'preocupada', 'feliz', .5);
    return va(M, p, [.7, 1.9, 4.0], [.1, 1.8, 3.4], [-.9, 1.1, -.65], [-.9, 1.1, -.65], {fov: 31}) },
  // el precio en una tarjeta de porche: $120 tachado y $150 que salta en p.ev[0]
  async e6b_precio(M, p) { const K = await mesa(M, {fondo: '#9bd6c8'}), t0 = ev(p, 0, .8);
    const a = placa(K, [{t: 'PER HOUSE', col: '#2d4f8a', s: .5}, {t: '$120', col: '#8a8f9c'}], {w: 1.2, h: .95, x: -.8, y: 1.5, z: 0, ry: .12}); const raya = K.bx(1.0, .09, .02, LIMPIO.rojo, -.8, 1.34, .12, {rz: .35});
    const b = placa(K, [{t: 'PER HOUSE', col: '#ffffff', s: .5}, {t: '$150', col: '#ffffff'}], {w: 1.45, h: 1.15, x: .75, y: 1.6, z: .1, ry: -.1, fondo: '#16756c'});
    pop(K, raya, t0 - .35, .25); pop(K, b, t0); K.cy(.1, .25, K.mat('#ffe66b', {op: .85}), -1.55, .88, .5); K.cy(.085, .2, K.mat('#ffe66b', {op: .85}), 1.7, .86, .45);
    return va(M, p, [.3, 2.0, 5.0], [0, 1.9, 4.3], [0, 1.38, 0], [0, 1.38, 0], {fov: 30}) },
  // el mapa de Louisville: pines que brotan alrededor de LOIS. p.v: 'lois' (primeros cuatro) | 'calle' (brotan por la cuadra) | 'apagan' (julio: seis casas se apagan) | 'prenden' (agosto: vuelven)
  async e6b_pines(M, p) { const v = p.v ?? 'lois', s = await setMapa(M, {pines: v === 'apagan' || v === 'prenden' ? 32 : 0}), K = kit(M), {pines, casas} = s.piezas;
    if (v === 'lois') { for (let i = 0; i < 6; i++) pop(K, pines[i], ev(p, 0, .5) + i * .4); return toma(M, p, 'mapa.lois') }
    if (v === 'calle') { pines.forEach((q, i) => { if (i < 6) q.visible = true; else if (i < 30) pop(K, q, .1 + (i - 6) * .08) }); return va(M, p, [1.2, 5.0, 6.0], [.2, 6.0, 7.0], [-.4, 0, .2], [-.2, 0, -.1], {fov: 36}) }
    const seis = [2, 7, 11, 16, 21, 26];
    K.tick(t => seis.forEach((i, k) => { const t0 = ev(p, 0, .5) + k * .22, off = v === 'apagan' ? t >= t0 : t < t0; casas[i].apagar(off); pines[i].visible = !off }));
    return va(M, p, [.6, 6.4, 6.2], [0, 5.6, 5.4], [-.4, 0, .5], [-.4, 0, .5], {fov: 34}) },
  // una casa en cámara rápida. p.v: 'reloj' (3 h 30 giran) | 'horno' (del horno a la ducha) | 'cama' (tiende y pasa al piso)
  async e6b_casa(M, p) { const v = p.v ?? 'reloj', s = await setCasa(M), K = kit(M), d = D(p);
    if (v === 'reloj') { const r = PR.relojPared(K, {x: -1.2, y: 2.0, z: -1.2, r: .5, h: 9, m: 0}); K.tick(t => { const h = 9 + 3.5 * ease(u01(t, .1, d - .3)); r.hora?.(Math.floor(h), (h % 1) * 60) }); const ag = K.grupo(-1.2, 2.0, -1.12), mh = K.grupo(0, 0, .0, {parent: ag}), hh = K.grupo(0, 0, .012, {parent: ag}); K.bx(.035, .4, .015, '#d8343f', 0, .18, 0, {parent: mh}); K.bx(.05, .25, .015, '#d8343f', 0, .11, 0, {parent: hh});
      K.tick(t => { const u = ease(u01(t, .1, d - .3)) * 3.5; mh.rotation.z = -u * PI * 2; hh.rotation.z = -(9 + u) / 12 * PI * 2 }); const n = placa(K, [{t: '3½ HOURS', col: '#ffffff'}], {w: 1.2, h: .34, x: -1.2, y: 1.24, z: -1.1, fondo: '#2d4f8a'}); pop(K, n, ev(p, 0, .7));
      const y = await TU(M, {x: .1, y: 0, z: -.9, ry: -.25, expr: 'canchera', tramos: [[0, 'interact-right']]}); return va(M, p, [-.2, 1.8, 3.6], [-.5, 1.75, 2.9], [-.7, 1.5, -1.2], [-.8, 1.55, -1.2], {fov: 34}) }
    if (v === 'horno') { const a = await TU(M, {x: -2.85, y: 0, z: -1.15, ry: -.85, expr: 'canchera', tramos: [[0, 'interact-right']]}); const b = await TU(M, {x: -1.2, y: .14, z: -2.0, ry: .25, expr: 'feliz', tramos: [[0, 'interact-left']]}); vapor(K, {x: -1.2, y: 1.6, z: -2.2, n: 14, alto: .7, tam: .09});
      return va(M, p, [-3.4, 1.8, 2.0], [-1.2, 1.75, 2.0], [-3.3, 1.0, -2.0], [-1.3, 1.05, -2.0], {fov: 36}) }
    const a = await TU(M, {x: .15, y: 0, z: -1.0, ry: 1.2, expr: 'canchera', tramos: [[0, 'interact-right']]}); K.tick(t => { s.colcha.position.y = .46 + Math.abs(Math.sin(t * 9)) * .1 * (t < d * .5 ? 1 : 0) });
    const b = await TU(M, {x: 3.5, y: 0, z: -.95, ry: .35, expr: 'feliz', tramos: [[0, 'interact-left']]}); const tr = trapeador(K, {x: 3.85, y: 0, z: -.55, rz: .35}); K.tick(t => { tr.position.x = 3.85 + Math.sin(t * 7) * .22; s.charcos.forEach((c, i) => { c.visible = t > d * .45 + i * .15 }) });
    return va(M, p, [.4, 2.1, 2.6], [3.4, 2.1, 2.6], [1.0, .7, -1.4], [3.6, .7, -1.0], {fov: 36, fn: null}) },
  // carga y manejo. p.v: 'carga' (TÚ carga el auto) | 'maneja' (el auto anda por la cuadra al atardecer)
  async e6b_carga(M, p) { const v = p.v ?? 'carga', s = await setVereda(M, {hora: 'atardecer', auto: 'tu', autoX: v === 'maneja' ? -3 : .6, carga: v !== 'carga'}), K = kit(M), auto = s.piezas.auto, d = D(p);
    if (v === 'carga') { const t = await TU(M, {x: -1.45, y: 0, z: 2.9, ry: .9, expr: 'cansada', tramos: [[0, 'interact-right']]}); const asp = aspiradora(K, {x: -.85, y: .1, z: 3.0}); K.tick(tt => { const u = ease(u01(tt, .1, d * .8)); asp.position.set(lerp(-.95, -.3, u), lerp(.0, .85, u), lerp(3.1, 2.35, u)) }); balde(K, {x: -2.0, y: 0, z: 3.2, color: LIMPIO.turquesa}); caddy(K, {x: -.5, y: 0, z: 3.4});
      return va(M, p, [-.2, 2.0, 7.4], [-.5, 1.85, 6.6], [-.3, .85, 2.6], [-.3, .85, 2.6], {fov: 30}) }
    const t = await TU(M, {expr: 'cansada', tramos: [[0, 'sit']]}); subir(auto, t); K.tick(tt => { const x = lerp(-3, 3.2, tt / d); auto.position.x = x; auto.ruedas(x / .29) });
    return va(M, p, [-1.2, 1.9, 8.6], [2.0, 1.85, 8.0], [-2.2, 1.0, 2.3], [2.4, 1.0, 2.3], {fov: 32}) },
  // medianoche: TÚ lava una bolsa de trapos sucios
  async e6b_trapos(M, p) { const K = kit(M); await cargarFuentes(); sala(K, {w: 7, d: 4.6, h: 3.1, pisoColor: '#8f7a6a', pared: '#8d86b8', zocalo: '#e8e4f2', zocaloH: .6, rodapie: '#3f3a5a'}); luz(M, 'interiorNoche', {radio: 5, brillo: 1.3});
    const lv = lavarropasFrontal(K, {x: .45, z: -1.2, abierta: 1}); const r = PR.relojPared(K, {x: -.9, y: 2.15, z: -2.24, r: .3, h: 0, m: 0}); PR.bolsa(K, {x: -1.15, y: 0, z: -.3, color: '#5b6475'});
    const trapos = []; for (let i = 0; i < 5; i++) { const q = K.rb(.2, .07, .16, ['#c9b79a', '#9a8f7a', '#7fb6d9', '#c9b79a', '#b08a6a'][i], -1.1, .5, -.3, {rad: .03}); trapos.push(q) }
    const d = D(p); K.tick(t => trapos.forEach((q, i) => { const u = u01(t, i * d / 6, i * d / 6 + .7); q.visible = u > 0 && u < 1; q.position.set(lerp(-1.0, .45, u), lerp(.7, .75, u) + Math.sin(u * PI) * .5, lerp(-.3, -.75, u)) }));
    const tu = await TU(M, {look: 'casa', x: -.45, y: 0, z: -.6, ry: .9, expr: 'cansada', tramos: [[0, 'interact-right']]});
    return va(M, p, [.6, 1.9, 3.6], [0, 1.75, 2.9], [-.15, 1.0, -1.0], [-.15, 1.0, -1.0], {fov: 34}) },
  // LOIS entrena desde una silla de cocina con la linterna de batuta. p.v: 'silla' (plano de las dos) | 'arriba' (TÚ limpia arriba) | 'polvo' (TÚ con el trapeador) | 'bano' (LOIS sola, sentenciando)
  async e6b_entrena(M, p) { const v = p.v ?? 'silla', s = await setLois(M, {silla: true}), K = kit(M), d = D(p);
    const l = await LOIS(M, {...s.marcas.loisSilla, expr: 'neutra', tramos: [[0, 'sit'], [.3, 'interact-right']]}); derecho(M, l, enManoLint(M, l)); habla(M, l, 'hablando', 'neutra');
    const arriba = v === 'arriba', t = await TU(M, {look: {gorro: 'ninguno'}, x: v === 'polvo' ? .2 : -.6, y: 0, z: arriba ? -1.9 : -.95, ry: arriba ? PI - .5 : .3, expr: 'canchera', tramos: [[0, 'interact-right']]});
    if (v === 'silla') return toma(M, p, 'lois.silla', {dx: -.3, k: 1.05});
    if (arriba) { const pl = K.grupo(-.55, 1.5, -2.45); K.cy(.012, .8, '#8a5a3c', 0, -.2, 0, {parent: pl, rz: -.3}); K.sp(.09, LIMPIO.oro, .12, .2, 0, {parent: pl, s: [1.2, .9, .8]}); K.tick(tt => { pl.position.x = -.55 + Math.sin(tt * 6) * .18; pl.position.y = lerp(1.9, 1.45, tt / d) }); return va(M, p, [.7, 2.2, 1.9], [.3, 1.9, 1.4], [-.5, 1.45, -2.4], [-.5, 1.3, -2.4], {fov: 34}) }
    if (v === 'polvo') { const tr = trapeador(K, {x: .6, y: 0, z: -.7, rz: .3}); K.tick(tt => { tr.position.x = .65 + Math.sin(tt * 6) * .2 }); t.position.z = -.9; l.visible = false; return va(M, p, [1.9, 2.3, 2.6], [1.5, 2.1, 2.1], [.3, .85, -.8], [.3, .8, -.8], {fov: 34}) }
    return va(M, p, [.7, 1.6, 2.9], [1.0, 1.45, 2.3], [2.0, 1.0, .5], [2.0, 1.02, .5], {fov: 30}) },
  // el sofá: TASHA huele a TÚ y corre un almohadón. p.v: 'huele' | 'corre'
  async e6b_huele(M, p) { const v = p.v ?? 'huele', s = await setSofa(M, {manta: false}), K = kit(M), c = v === 'corre';
    const t = await TU(M, {look: 'casa', ...s.marcas.sentadaTu, expr: c ? 'triste' : 'cansada', tramos: [[0, 'sit']]});
    const ta = await TASHA(M, {...s.marcas.sentadaTasha, ry: c ? -.1 : -.6, expr: c ? 'canchera' : 'preocupada', tramos: [[0, 'sit'], [c ? .2 : 99, 'interact-left']]}); habla(M, ta, 'hablando', c ? 'canchera' : 'preocupada', c ? 0 : 99);
    if (!c) suma(ta, tt => { ta.rotation.z = Math.sin(u01(tt, .1, 1.0) * PI) * .09 });
    const a = s.piezas.almohadon; if (c) K.tick(tt => { const u = ease(u01(tt, .2, .8)); a.position.x = lerp(.55, .02, u); a.position.z = a.position.z; ta.position.x = lerp(s.marcas.sentadaTasha.x, .62, u) });
    if (c) return toma(M, p, 'sofa.dos', {k: .95});
    return va(M, p, [.3, 1.45, 2.0], [.15, 1.38, 1.6], [.05, 1.05, -.8], [.05, 1.07, -.8], {fov: 32}) },
  // la agenda que se llena de colores. p.mes, p.n: casas del mes; p.cruz: cuántas se tachan (julio 32 → 26)
  async e6b_agenda(M, p) { const n = p.n ?? 22, K = await mesa(M, {fondo: '#f5c99a'}), d = D(p), {celdas} = agenda(K, p.titulo ?? `${p.mes ?? 'APRIL'} · ${n} HOUSES`, n, {y: 1.85, z: -.5});
    if (p.cruz) { const x = []; for (let k = 0; k < p.cruz; k++) { const q = celdas[n - 1 - k], g = K.grupo(0, 0, .03, {parent: q}); for (const a of [-1, 1]) K.bx(.3, .055, .015, '#c0172a', 0, 0, 0, {parent: g, rz: a * .72}); pop(K, g, ev(p, 0, .5) + k * .2, .2) } }
    else celdas.forEach((q, i) => pop(K, q, .1 + i * Math.min(.05, d * .6 / n), .25));
    return va(M, p, [.25, 2.1, 4.8], [0, 2.0, 4.2], [0, 1.68, -.5], [0, 1.68, -.5], {fov: 32}) },
  // junio: la plata sobre la mesa. p.v: 'junio' (fajos y billetes que caen) | 'escritorio' (los fajos al lado de la hoja y media del calendario del viejo trabajo) | 'julio' (fajos de julio, menos altos)
  async e6b_plata(M, p) { const v = p.v ?? 'junio', K = await mesa(M, {fondo: v === 'julio' ? '#f5a596' : '#9bd6c8'}), r = rnd(4);
    const n = v === 'julio' ? 39 : 48; for (let i = 0; i < n; i++) { const col = i % 4, b = billete100(K, {x: -.75 + col * .5, y: .755 + (i / 4 | 0) * .03, z: .15 + (r() - .5) * .08, ry: (r() - .5) * .2, s: 1.25}); cae(K, b, .05 + i * .022, 1.3, .4) }
    if (v === 'escritorio') { const a = placa(K, [{t: 'THE DESK', col: '#7a3f6b', s: .4}, {t: '1 MONTH'}], {w: .9, h: .62, x: -.12, y: 1.6, z: -.6}); const b = placa(K, [{t: '+ ½', col: '#7a3f6b'}], {w: .48, h: .62, x: .68, y: 1.6, z: -.6}); pop(K, a, ev(p, 0, .2)); pop(K, b, ev(p, 1, 1.0)) }
    else { const c = placa(K, [{t: v === 'julio' ? 'JULY' : 'JUNE', col: '#16756c', s: .45}, {t: v === 'julio' ? '$3,900' : '$4,800'}], {w: 1.2, h: .7, x: 0, y: 1.68, z: -.55}); pop(K, c, ev(p, 0, .5)) }
    return va(M, p, [.4, 2.3, 3.5], [.1, 2.1, 2.9], [0, 1.25, -.1], [0, 1.25, -.1], {fov: 32}) },
  // noche: TÚ en el sofá con el teléfono. p.v: 'sofa' | 'atiende' (hablando) | 'mira' (llamada cortada, mira el teléfono)
  async e6b_noche(M, p) { const v = p.v ?? 'sofa', s = await setSofa(M, {hora: 'interiorNoche', manta: false}), K = kit(M);
    const t = await TU(M, {look: 'casa', ...s.marcas.sentadaTu, x: -.1, expr: v === 'mira' ? 'triste' : 'preocupada', tramos: [[0, 'sit']]}); enManoCel(M, t);
    if (v === 'atiende') habla(M, t, 'hablando', 'canchera');
    if (v === 'vibra') { cambia(M, t, 'neutra', 'wow', ev(p, 0, .7)); suma(t, tt => { t.position.y = s.marcas.sentadaTu.y + (tt > ev(p, 0, .7) && tt < ev(p, 0, .7) + .3 ? Math.sin((tt - ev(p, 0, .7)) / .3 * PI) * .08 : 0) }) }
    if (v === 'sofa') return va(M, p, [.7, 1.6, 2.9], [.35, 1.5, 2.4], [-.1, .95, -.8], [-.1, .95, -.8], {fov: 32});
    return va(M, p, [-.6, 1.5, 1.6], [-.35, 1.42, 1.25], [-.1, 1.06, -.8], [-.1, 1.08, -.8], {fov: 30}) },
  // el teléfono en primer plano. p.v: 'escribe' (GAIL: $4,800. NOT BACK.) | 'borra' | 'vibra' (llama GAIL) | 'fin' (llamada terminada) | 'principio' (mensaje IT'S THE PRINCIPLE)
  async e6b_cel(M, p) { const v = p.v ?? 'escribe', K = await mesa(M, {fondo: v === 'principio' ? '#f5a596' : '#3d3a63', preset: v === 'principio' ? 'interior' : 'interiorNoche', brillo: v === 'principio' ? 1 : 1.4}), d = D(p);
    const c = celular(K, {x: 0, y: 1.55, z: 0, s: .95}), txt = '$4,800. NOT BACK.';
    if (v === 'escribe') K.tick(t => c.chat({nombre: 'GAIL', borrador: txt, borrar: 1 - u01(t, .1, d * .75)}));
    else if (v === 'borra') K.tick(t => c.chat({nombre: 'GAIL', borrador: txt, borrar: u01(t, .25, d * .75)}));
    else if (v === 'vibra') { c.llamada('GAIL', 'incoming call'); K.tick(t => { c.rotation.z = (t % .9) < .55 ? Math.sin(t * 48) * .045 : 0 }) }
    else if (v === 'fin') { c.llamada('GAIL', 'call ended'); }
    else { c.recibido('CLIENT', "It's the principle."); K.tick(t => c.scale.setScalar(.95 * Math.min(1, .75 + u01(t, 0, .25) * .25))) }
    return va(M, p, [.45, 1.75, 3.6], [.15, 1.65, 3.15], [0, 1.52, 0], [0, 1.52, 0], {fov: 30}) },
  // GAIL en su agencia, al teléfono. p.v: 'habla' | 'cajon' (se inclina sobre EL cajón) | 'cara'
  async e6b_gail(M, p) { const v = p.v ?? 'habla', s = await setAgencia(M, {reloj: [2, 20], papeles: 14}), K = kit(M), cj = v === 'cajon';
    const g = await GAIL(M, cj ? {x: .95, y: 0, z: -.4, ry: .7, expr: 'neutra', tramos: [[0, 'interact-right']]} : {...s.marcas.gail, expr: v === 'cara' ? 'preocupada' : 'neutra', tramos: [[0, 'sit']]}); enManoCel(M, g); habla(M, g, 'hablando', v === 'cara' ? 'preocupada' : 'neutra');
    if (cj) { s.piezas.cajon.abrir(1); return va(M, p, [2.7, 1.9, 3.0], [2.4, 1.75, 2.5], [1.2, .9, -.3], [1.2, .9, -.3], {fov: 32}) }
    return toma(M, p, v === 'cara' ? 'agencia.cara' : 'agencia.gail') },
  // la cena: galletitas en la guantera abierta
  async e6b_guantera(M, p) { const K = await mesa(M, {fondo: '#8d86c0', mesa: '#4a5068', preset: 'interiorNoche', brillo: 2.6});
    K.rb(3.4, .9, .3, '#3d4254', 0, 1.35, -.45, {rad: .12}); K.rb(1.5, .55, .1, '#1c1e27', .1, 1.3, -.28, {rad: .06}); K.rb(1.5, .07, .55, '#4a5068', .1, 1.0, -.03, {rad: .03}); volanteAuto(K, {x: -1.55, y: 1.35, z: .05, s: 1.1});
    const r = rnd(6); for (let i = 0; i < 9; i++) { const g = K.grupo(-.4 + (i % 3) * .42 + (r() - .5) * .08, 1.06 + (i / 3 | 0) * .045, -.05 + (r() - .5) * .14, {ry: r()}); K.rb(.28, .045, .24, '#e8b56a', 0, 0, 0, {parent: g, rad: .02}); for (let k = 0; k < 4; k++) K.sp(.012, '#a5662f', -.06 + (k % 2) * .12, .026, -.05 + (k / 2 | 0) * .1, {parent: g, seg: 8}) }
    const caja = placa(K, [{t: 'CRACKERS', col: '#ffffff'}, {t: 'DINNER?', col: '#ffd23f'}], {w: .55, h: .38, x: .95, y: 1.22, z: .05, ry: -.3, fondo: '#b4543f'});
    return va(M, p, [.9, 2.3, 3.2], [.3, 1.95, 2.6], [0, 1.15, -.1], [0, 1.15, -.1], {fov: 32}) },

  // ======================= SECCIÓN 5 · COSTO OCULTO #2 · el baúl =======================
  // julio con calor. p.v: 'tarjeta' | 'lleno' (el auto lleno hasta el techo) | 'almuerzo' (TÚ come adentro) | 'iman' (el imán turquesa) | 'maneja' (martes 8:10)
  async e6b_julio(M, p) { const v = p.v ?? 'lleno', s = await setVereda(M, {hora: 'mediodia', auto: 'tu', autoX: .6, carga: true, iman: 'tu'}), K = kit(M), auto = s.piezas.auto, d = D(p);
    for (const [x, z] of [[-1.6, 3.4], [.2, 3.6], [2.0, 3.3], [3.0, 2.0], [-2.4, 1.8]]) vapor(K, {x, y: .25, z, n: 9, alto: .9, tam: .05});
    if (v === 'almuerzo' || v === 'maneja') { const t = await TU(M, {expr: v === 'maneja' ? 'feliz' : 'cansada', tramos: [[0, 'sit'], [v === 'almuerzo' ? .5 : 99, 'interact-right']]}); subir(auto, t);
      if (v === 'almuerzo') { const sw = derecho(M, t, enMano(M, t, g => { const q = kit(M); q.rb(.16, .07, .13, '#f3d39a', 0, 0, 0, {parent: g, rad: .02}); q.rb(.17, .02, .14, '#7cc35a', 0, 0, 0, {parent: g, rad: .006}) }, {lado: 'right', x: .27, y: .03, z: .05})) ; return va(M, p, [1.9, 1.75, 6.0], [1.4, 1.65, 5.4], [.45, 1.1, 2.35], [.45, 1.1, 2.35], {fov: 30}) }
      K.tick(t2 => { const x = lerp(-2.6, 1.8, t2 / d); auto.position.x = x; auto.ruedas(x / .29) }); return va(M, p, [-.4, 1.9, 8.8], [1.6, 1.85, 8.2], [-1.6, 1.0, 2.3], [1.2, 1.0, 2.3], {fov: 32}) }
    if (v === 'iman') return va(M, p, [1.3, 1.1, 5.3], [1.0, .98, 4.7], [.6, .65, 3.0], [.6, .65, 3.0], {fov: 26});
    const t = await TU(M, {x: -1.55, y: 0, z: 2.8, ry: .45, expr: 'cansada'});
    return va(M, p, [2.8, 2.3, 8.2], [1.0, 2.0, 7.0], [-.1, 1.0, 2.3], [0, 1.0, 2.3], {fov: 32}) },
  // el tablero: todas las luces juntas en p.ev[0] y la aguja cae
  async e6b_tablero(M, p) { const K = await mesa(M, {fondo: '#2f2c46', mesa: '#23252d', preset: 'interiorNoche', brillo: 1.5}), t0 = ev(p, 0, .8);
    const tb = tablero(K, {x: 0, y: 1.6, z: -.2}); K.tick(t => tb.luces(t >= t0, t >= t0 ? Math.max(0, .45 - (t - t0) * .5) : .45 + Math.sin(t * 9) * .02)); volanteAuto(K, {x: 0, y: .95, z: .45, s: 1.25, rx: -.25});
    const hora = placa(K, [{t: 'TUE 8:10', col: '#8ff0c0'}], {w: .62, h: .18, x: .9, y: 1.24, z: .6, fondo: '#14161f'});
    return va(M, p, [.3, 1.95, 4.0], [0, 1.8, 3.3], [0, 1.5, -.2], [0, 1.55, -.2], {fov: 32}) },
  // el motor muere: capó abierto y humo. p.v: 'muere' | 'mecanico' (saca la pieza) | 'pieza' (primer plano del alternador, CHARGES THE BATTERY) | 'cuenta' (mecánico y TÚ) | 'cara' (TÚ)
  async e6b_averia(M, p) { const v = p.v ?? 'muere', s = await setVereda(M, {auto: v === 'pieza' ? null : 'tu', autoX: 0, iman: 'tu', carga: true}), K = kit(M), auto = s.piezas.auto, d = D(p);
    if (v === 'pieza') { const g = alternador(K, {x: 0, y: 1.35, z: 2.6, s: 2.2}); K.tick(t => { g.rotation.y = -.5 + t * .35; g.position.y = 1.35 + Math.sin(t * 2) * .02 }); const a = placa(K, [{t: 'ALTERNATOR', col: '#ffffff'}], {w: .95, h: .22, x: 0, y: 1.78, z: 2.6, fondo: '#2d4f8a'}); const b = placa(K, 'CHARGES THE BATTERY', {w: 1.1, h: .18, x: 0, y: 1.06, z: 2.75}); pop(K, b, ev(p, 0, .8));
      return va(M, p, [.3, 1.45, 5.8], [.1, 1.4, 5.25], [0, 1.23, 2.6], [0, 1.23, 2.6], {fov: 28}) }
    if (v === 'muere') { const t0 = ev(p, 0, .5); K.tick(t => { auto.capo(ease(u01(t, t0, t0 + .4))); auto.position.x = -.9 * (1 - ease(u01(t, 0, t0))) ; auto.position.y = -.01 + (t > t0 - .5 && t < t0 ? Math.sin(t * 60) * .025 : 0) }); vapor(K, {x: 1.0, y: .8, z: 2.35, n: 22, alto: 1.2, tam: .16});
      const t = await TU(M, {expr: 'shock', tramos: [[0, 'sit']]}); subir(auto, t); return va(M, p, [3.4, 2.0, 7.6], [2.6, 1.8, 6.8], [.2, 1.0, 2.3], [.3, 1.0, 2.3], {fov: 32}) }
    auto.capo(1);
    const mec = await MECANICO(M, {x: 2.0, y: 0, z: 2.75, ry: -.15, expr: 'neutra', tramos: [[0, 'interact-right']]});
    const pieza = alternador(K, {x: 1.2, y: .7, z: 2.4, s: 1.2}); K.tick(t => { const u = ease(u01(t, .2, 1.2)); pieza.position.set(lerp(1.2, .95, u), lerp(.7, 1.6, u), lerp(2.4, 3.35, u)); pieza.rotation.y = -.4 + t * .3 });
    if (v === 'mecanico') return va(M, p, [3.8, 1.9, 6.4], [3.2, 1.7, 5.6], [1.5, .95, 2.5], [1.55, 1.0, 2.55], {fov: 30});
    const t = await TU(M, {x: -.2, y: 0, z: 3.45, ry: .65, expr: v === 'cara' ? 'shock' : 'preocupada', tramos: [[0, 'idle'], [v === 'cara' ? .4 : 99, 'emote-no']]});
    if (v === 'cara') return va(M, p, [.9, 1.55, 6.1], [.55, 1.45, 5.55], [-.2, .84, 3.45], [-.2, .86, 3.45], {fov: 29});
    return va(M, p, [2.0, 2.2, 9.0], [1.6, 2.05, 8.2], [.9, .9, 2.9], [.9, .9, 2.9], {fov: 32}) },
  // la grúa se lleva el auto
  async e6b_grua(M, p) { const s = await setVereda(M, {auto: 'tu', autoX: 0, iman: 'tu', carga: true}), K = kit(M), auto = s.piezas.auto, d = D(p); auto.capo(0); const g = grua(K, 0, 2.35), t = await TU(M, {x: -1.9, y: .03, z: 3.7, ry: .7, expr: 'triste'});
    K.tick(tt => { const x = lerp(-.3, 2.6, ease(u01(tt, d * .35, d))); g.position.x = x; auto.position.set(x - .7, .6, 2.35) });
    return va(M, p, [-.8, 2.6, 10.2], [.4, 2.4, 9.4], [-.2, 1.0, 2.4], [.6, 1.0, 2.4], {fov: 34}) },
  // flashback de febrero: un frasco con menos plata que la cuenta del alternador
  async e6b_febrero(M, p) { const K = await mesa(M, {fondo: '#a9c4e8', preset: 'invierno'}), r = rnd(9);
    K.cy(.36, .82, K.mat('#dff3ff', {op: .28, r: .1}), -.55, 1.17, 0, {seg: 32, cast: false}); K.cy(.38, .06, '#d98c4a', -.55, 1.6, 0); for (let i = 0; i < 9; i++) billete100(K, {x: -.55 + (r() - .5) * .2, y: .76 + i * .03, z: (r() - .5) * .2, ry: (r() - .5) * 1.4, s: .9});
    const a = placa(K, [{t: 'FEBRUARY', col: '#2d4f8a', s: .5}, {t: 'ALL YOU HAD'}], {w: 1.0, h: .55, x: -.72, y: 1.92, z: -.2}); const b = placa(K, [{t: 'THIS BILL', col: '#ffffff'}], {w: .9, h: .42, x: .42, y: 1.92, z: -.2, fondo: '#c0392f'}); pop(K, b, ev(p, 0, .5)); alternador(K, {x: .8, y: 1.15, z: .05, s: 2.0, ry: -.4});
    return va(M, p, [.4, 2.1, 4.4], [.1, 2.0, 3.8], [.05, 1.45, 0], [.05, 1.45, 0], {fov: 32}) },
  // TASHA llega en su auto diminuto. p.v: 'llega' (bocinazo) | 'habla' (desde la ventanilla) | 'techo' (la aspiradora sale por el techo corredizo) | 'palmas' (maneja con los dedos en alto) | 'bus' (la aspiradora saluda a un colectivo)
  async e6b_tasha(M, p) { const v = p.v ?? 'llega', s = await setVereda(M, {auto: 'tasha', autoX: v === 'llega' ? -5 : .4}), K = kit(M), auto = s.piezas.auto, d = D(p);
    const palmas = v === 'palmas' || v === 'bus', ta = await TASHA(M, {expr: v === 'habla' ? 'canchera' : 'feliz', tramos: [[0, 'sit'], [palmas ? .1 : v === 'habla' ? .8 : 99, palmas ? 'interact-right' : 'emote-no']]}); subir(auto, ta);
    if (v === 'habla') { habla(M, ta, 'hablando', 'canchera'); ta.rotation.y = .3; return va(M, p, [1.7, 1.5, 5.6], [1.3, 1.45, 4.9], [.4, 1.15, 2.35], [.4, 1.15, 2.35], {fov: 27}) }
    if (v === 'techo') { const as = auto.aspiradora; K.tick(t => { as.position.y = lerp(.6, 1.12, ease(u01(t, .1, .7))) }); return va(M, p, [2.4, 2.6, 7.2], [1.8, 2.5, 6.4], [.1, 1.55, 2.35], [.1, 1.6, 2.35], {fov: 30}) }
    if (v === 'llega') { const t0 = ev(p, 0, 1.2); K.tick(t => { const x = lerp(-5, .4, ease(u01(t, 0, t0))); auto.position.x = x; auto.ruedas(x / .25); auto.position.y = -.01 + (t > t0 ? Math.abs(Math.sin((t - t0) * 14)) * .06 * (1 - u01(t, t0, t0 + .6)) : 0) }); const hk = placa(K, [{t: 'HONK!', col: '#ffffff'}], {w: .7, h: .28, x: 1.3, y: 2.25, z: 2.6, rz: .14, fondo: '#d94f8a'}); pop(K, hk, t0, .2);
      const t = await TU(M, {x: 2.4, y: .03, z: 2.6, ry: -1.0, expr: 'wow'}); return va(M, p, [2.2, 2.2, 8.8], [1.2, 2.0, 7.8], [.2, 1.1, 2.4], [.5, 1.1, 2.4], {fov: 32}) }
    auto.position.z = 4.2; auto.aspiradora.visible = true;
    const mover = (t) => { const x = lerp(-1.2, 1.4, t / d); auto.position.x = x; auto.ruedas(x / .25); auto.position.y = -.01 + Math.abs(Math.sin(t * 7)) * .012 };
    if (v === 'palmas') { K.tick(mover); ta.rotation.y = .35; suma(ta, t => { for (const [n, z] of [['arm-left', 1], ['arm-right', -1]]) { const a = ta.getObjectByName(n); a.rotation.set(-1.9 + Math.sin(t * 6 + z) * .12, 0, z * .25) } }); return va(M, p, [1.4, 1.55, 7.4], [2.0, 1.5, 6.7], [-.6, 1.15, 4.2], [.8, 1.15, 4.2], {fov: 27}) }
    const bus = colectivo(K, 0, 1.9); K.tick(t => { mover(t); bus.position.x = lerp(3.2, -2.0, t / d); auto.aspiradora.rotation.z = .1 + Math.sin(t * 8) * .28 });
    return va(M, p, [-.4, 2.6, 11.0], [.6, 2.45, 10.2], [-.2, 1.5, 3.4], [.3, 1.5, 3.4], {fov: 34}) },
  // TÚ en la banquina llamando clientas. p.v: 'llama' | 'tacha' (la agenda de nombres, se tachan con marcador) | 'otra' (una puerta que se cierra: consiguió alguien con auto)
  async e6b_banquina(M, p) { const v = p.v ?? 'llama', d = D(p);
    if (v === 'tacha') { const K = await mesa(M, {fondo: '#f5c99a'}); K.rb(1.9, .03, 1.5, '#fffaf0', 0, .765, .1, {rad: .01}); const nom = ['Mrs. Ortiz  9:00', 'The Bakers  11:30', 'Dr. Patel  2:00', 'Mr. Dunn  WED', 'Mrs. Hall  THU', 'The Kims  FRI'];
      const marc = K.grupo(0, .86, 0); K.cy(.05, .5, '#c0172a', .12, .2, 0, {parent: marc, rz: -.55}); K.cy(.018, .09, '#23252d', -.02, -.02, 0, {parent: marc, rz: -.55});
      nom.forEach((n, i) => { const z = -.45 + i * .22; placa(K, n, {w: 1.5, h: .19, x: 0, y: .79 + i * .001, z, rx: -PI / 2, fondo: '#fffaf0'}); if (i < 4) { const raya = K.grupo(-.68, .82, z); K.bx(1.36, .006, .03, '#c0172a', .68, 0, 0, {parent: raya}); const t0 = .2 + i * (d - .5) / 4; K.tick(t => { const u = u01(t, t0, t0 + .35); raya.visible = u > 0; raya.scale.x = Math.max(.01, u); if (u > 0 && u < 1) marc.position.set(-.68 + 1.36 * u, .86, z) }) } });
      return va(M, p, [.3, 3.0, 2.1], [0, 2.7, 1.6], [0, .76, .05], [0, .76, .05], {fov: 36}) }
    if (v === 'otra') { const s = await setVereda(M, {}), K = kit(M), c = s.piezas.casas[2]; K.tick(t => c.abrir(1 - ease(u01(t, d * .35, d * .75))));
      const l = await C.SOCIO(M, 3, {x: 5.35, y: Y, z: -1.15, ry: 0, expr: 'neutra', tramos: [[0, 'emote-no']]}); K.tick(t => { l.visible = t < d * .68 }); const n = placa(K, [{t: 'NEW CLEANER', col: '#ffffff', s: .6}, {t: 'WITH A CAR', col: '#ffffff'}], {w: 1.1, h: .55, x: 4.1, y: 2.0, z: .0, fondo: '#5b6475'}); pop(K, n, ev(p, 0, 1.0));
      return va(M, p, [4.6, 1.95, 5.2], [4.7, 1.85, 4.5], [4.8, 1.3, -1.0], [4.85, 1.3, -1.0], {fov: 34}) }
    const s = await setVereda(M, {auto: 'tu', autoX: 1.8, iman: 'tu', capo: 1, carga: true}), K = kit(M);
    const t = await TU(M, {x: -.55, y: 0, z: 2.9, ry: .4, expr: 'preocupada', tramos: [[0, 'idle']]}); enManoCel(M, t); habla(M, t, 'hablando', 'preocupada');
    return va(M, p, [.6, 1.9, 7.6], [.1, 1.7, 6.6], [.3, 1.0, 2.7], [.2, 1.05, 2.7], {fov: 30}) },
  // la libretita grasosa de millas. p.v: 'escribe' (total chico, arranca) | 'auto' (TÚ anota en el auto) | 'calendario' (reconstruye las viejas desde el calendario) | 'total' (6,744)
  async e6b_millas(M, p) { const v = p.v ?? 'total', d = D(p);
    if (v === 'auto') { const s = await setVereda(M, {auto: 'tu', autoX: .4, iman: 'tu', carga: true}), K = kit(M), t = await TU(M, {expr: 'canchera', tramos: [[0, 'sit'], [.2, 'interact-right']]}); subir(s.piezas.auto, t);
      return va(M, p, [1.6, 1.75, 5.6], [1.1, 1.65, 4.9], [.3, 1.1, 2.35], [.3, 1.1, 2.35], {fov: 29}) }
    const K = await mesa(M, {fondo: v === 'total' ? '#ffd27a' : '#9bd6c8'}), lb = libretaMillas(K, {x: v === 'calendario' ? -.65 : 0, y: .75, z: .25, s: 2.0});
    const [a, b] = v === 'escribe' ? [18, 118] : v === 'calendario' ? [118, 3900] : [ev(p, 0, .3) < .3 ? 6744 : 3900, 6744]; K.tick(t => lb.millas(lerp(a, b, ease(u01(t, v === 'total' ? ev(p, 0, .3) - .6 : .2, v === 'total' ? ev(p, 0, .3) + .3 : d - .3)))));
    if (v === 'calendario') { for (let i = 0; i < 6; i++) { const g = placa(K, [{t: ['JUL', 'JUN', 'MAY', 'APR', 'MAR', 'FEB'][i], col: '#2d4f8a'}, {t: '✔', col: '#16756c'}], {w: .34, h: .42, x: .35 + (i % 3) * .42, y: .775, z: -.05 + (i / 3 | 0) * .5, rx: -PI / 2}); pop(K, g, .2 + i * (d - .6) / 6) } return va(M, p, [.3, 3.4, 2.7], [0, 3.1, 2.3], [0, .78, .2], [0, .78, .2], {fov: 34}) }
    PR.boligrafo(K, {x: .75, y: .757, z: .5, s: 2, ry: .6}); return va(M, p, [.35, 3.0, 2.3], [.05, 2.45, 1.7], [0, .76, .25], [0, .76, .28], {fov: 34}) },
  // la lista de precios: casa $150, millas sin precio
  async e6b_lista(M, p) { const K = await mesa(M, {fondo: '#c7b3e8'}); K.rb(1.9, 1.55, .05, '#ffffff', 0, 1.65, -.2, {rad: .03}); placa(K, [{t: 'PRICE LIST', col: '#ffffff'}], {w: 1.75, h: .3, y: 2.22, z: -.15, fondo: '#2d4f8a'});
    ['House cleaning ........ $150', 'Sunroof rides ............ no', 'Your time driving .... —', 'Your gas ................... —'].forEach((t, i) => { if (i === 1) return; const g = placa(K, t, {w: 1.7, h: .2, y: 1.85 - (i ? i - 1 : 0) * .28, z: -.15, fondo: i ? '#ffe3e0' : '#ffffff'}); pop(K, g, i ? ev(p, i - 2, .6 + i * .3) : .05) });
    balde(K, {x: -1.45, y: .75, z: .2, color: LIMPIO.turquesa}); caddy(K, {x: 1.5, y: .75, z: .25, ry: -.4});
    return va(M, p, [.35, 2.0, 4.6], [.05, 1.9, 3.9], [0, 1.6, -.2], [0, 1.6, -.2], {fov: 32}) },
  // agosto: el auto arreglado. p.v: 'beso' (TÚ besa el volante) | 'arranca' (el auto sale andando)
  async e6b_agosto(M, p) { const v = p.v ?? 'beso', s = await setVereda(M, {auto: 'tu', autoX: .4, iman: 'tu', carga: true}), K = kit(M), auto = s.piezas.auto, d = D(p);
    const t = await TU(M, {expr: v === 'beso' ? 'ojosCerrados' : 'feliz', tramos: [[0, 'sit']]}); subir(auto, t);
    if (v === 'beso') { suma(t, tt => { const u = ease(u01(tt, .2, .9)); t.rotation.x = 0; t.position.x = auto.asiento.x + u * .14; t.rotation.z = -u * .12 }); const c = K.grupo(.95, 1.45, 3.2); K.sp(.07, '#e8505f', -.045, .03, 0, {parent: c}); K.sp(.07, '#e8505f', .045, .03, 0, {parent: c}); K.co(.095, .13, '#e8505f', 0, -.05, 0, {parent: c, rx: PI}); pop(K, c, .9); K.tick(tt => { c.position.y = 1.45 + Math.max(0, tt - .9) * .12 });
      return va(M, p, [2.0, 1.75, 5.4], [1.5, 1.62, 4.7], [.45, 1.15, 2.35], [.5, 1.18, 2.35], {fov: 29}) }
    K.tick(tt => { const x = .4 + 3.4 * ease(u01(tt, .2, d)); auto.position.x = x; auto.ruedas(x / .29) }); return va(M, p, [-1.2, 2.2, 9.6], [.2, 2.0, 9.0], [.6, 1.0, 2.3], [2.4, 1.0, 2.3], {fov: 32}) },
  // el sobre CAR. p.v: 'guarda' (billetes que entran) | 'marca' (primer plano del rótulo)
  async e6b_sobre(M, p) { const v = p.v ?? 'guarda', K = await mesa(M, {fondo: '#9bd6c8'}), d = D(p);
    const sb = sobre(K, {x: 0, y: .755, z: .15, s: 2.4, texto: 'CAR'});
    if (v === 'guarda') { for (let i = 0; i < 4; i++) { const b = billete100(K, {x: 0, y: .9, z: .15, s: 1.3}); const t0 = .2 + i * (d - .7) / 4; K.tick(t => { const u = u01(t, t0, t0 + .45); b.visible = u > 0 && u < 1; b.position.set(lerp(-1.2, 0, ease(u)), .8 + Math.sin(u * PI) * .35 + .06 * (1 - u), .15) }) } return va(M, p, [.35, 2.5, 2.3], [.1, 2.2, 1.9], [0, .76, .1], [0, .76, .1], {fov: 34}) }
    K.cy(.045, .55, '#23252d', .8, .8, .35, {rz: PI / 2, ry: .5}); return va(M, p, [.1, 2.2, 1.5], [-.05, 1.9, 1.2], [0, .76, .15], [0, .76, .15], {fov: 32}) },

  // ======================= SECCIÓN 6 · COSTO OCULTO #3 · el seis por ciento =======================
  // la oficinita de PRIYA. p.v: 'tarjeta' | 'entra' (TÚ con la caja de zapatos) | 'caja' (los recibos) | 'pretzel' (come uno por recibo) | 'habla' | 'facturas' (primer plano: facturas sin impuesto) | 'tu' (On cleaning?) | 'cara' (PRIYA: On cleaning.) | 'buena' (buena y mala noticia) | 'registradora' (TÚ mira la caja de juguete sin moverse)
  async e6b_priya(M, p) { const v = p.v ?? 'habla', s = await setPriya(M), K = kit(M), d = D(p);
    if (v === 'tarjeta') return toma(M, p, 'priya.general');
    if (v === 'facturas') { const f = factura(K, {x: 0, y: 1.3, z: .5, s: .75, rx: -.15}); return va(M, p, [.3, 1.75, 2.9], [.1, 1.65, 2.5], [0, 1.28, .5], [0, 1.3, .5], {fov: 30}) }
    if (v === 'registradora') { const t = await TU(M, {look: 'casa', x: .9, y: 0, z: -1.3, ry: 1.95, expr: 'triste'}); return va(M, p, [3.7, 2.2, .9], [3.3, 2.05, .35], [1.3, .95, -1.75], [1.35, .95, -1.8], {fov: 32}) }
    const habl = ['habla', 'cara', 'buena'].includes(v), pr = await PRIYA(M, {...s.marcas.priya, expr: 'neutra', tramos: [[0, 'sit'], [v === 'pretzel' ? .1 : 99, 'interact-right']]});
    if (habl) habla(M, pr, 'hablando', v === 'buena' ? 'canchera' : 'neutra');
    const conTu = v === 'entra' || v === 'tu', t = await TU(M, {look: 'casa', ...(v === 'entra' ? s.marcas.tu : s.marcas.tuSilla), expr: v === 'tu' ? 'preocupada' : 'feliz', tramos: [[0, v === 'entra' ? 'idle' : 'sit']]}); if (v === 'tu') habla(M, t, 'hablando', 'preocupada');
    t.visible = conTu;
    if (v === 'pretzel') { const pz = C.pretzel(K, {x: -.6, y: .9, z: .1, s: 2.2}); K.tick(tt => { const u = (tt % .9) / .9; pz.visible = u < .8; pz.position.set(lerp(-.6, -.04, ease(u01(u, 0, .7))), lerp(.9, 1.15, ease(u01(u, 0, .7))), lerp(.1, -.45, ease(u01(u, 0, .7)))); pz.rotation.x = -u * 1.2 }) }
    if (v === 'entra') return va(M, p, [.6, 2.1, 4.9], [-.1, 1.95, 4.2], [-.4, 1.05, -.4], [-.4, 1.05, -.4], {fov: 34});
    if (v === 'caja') { pr.visible = true; return va(M, p, [1.8, 2.0, 2.4], [1.4, 1.75, 1.8], [.55, .95, 0], [.6, .92, .05], {fov: 32}) }
    if (v === 'tu') return va(M, p, [-.2, 1.55, 2.4], [.2, 1.48, 1.9], [1.45, 1.05, .2], [1.45, 1.08, .2], {fov: 30});
    if (v === 'cara') return va(M, p, [.15, 1.4, 1.5], [.05, 1.38, 1.15], [0, 1.2, -.75], [0, 1.2, -.75], {fov: 27});
    if (v === 'pretzel') return va(M, p, [-1.3, 1.75, 2.3], [-1.0, 1.65, 1.85], [-.3, 1.1, -.2], [-.3, 1.12, -.2], {fov: 32});
    return toma(M, p, 'priya.cara', {k: 1.15}) },
  // Kentucky: el sello del 6% sobre el servicio. p.v: 'sello' (cae en p.ev[0]) | 'casas' (también las casas)
  async e6b_ley(M, p) { const v = p.v ?? 'sello', K = await mesa(M, {fondo: '#8fb3a8'}), t0 = ev(p, 0, .9);
    K.rb(1.7, .03, 1.3, '#fffaf0', 0, .765, .1, {rad: .01}); placa(K, ['KENTUCKY', 'SALES TAX'], {w: 1.3, h: .42, x: 0, y: .79, z: -.28, rx: -PI / 2, fondo: '#2d4f8a', marco: '#2d4f8a'}); placa(K, v === 'casas' ? [{t: 'CLEANING'}, {t: 'includes homes', col: '#16756c'}] : [{t: 'CLEANING SERVICES'}], {w: 1.4, h: .45, x: 0, y: .792, z: .32, rx: -PI / 2, fondo: '#fffaf0'});
    const st = K.grupo(.45, .9, .25); st.position.z = .72; K.cy(.19, .08, '#c0172a', 0, 0, 0, {parent: st}); K.cy(.07, .34, '#8a5a3c', 0, .2, 0, {parent: st}); K.sp(.11, '#8a5a3c', 0, .4, 0, {parent: st}); K.tick(t => { const u = u01(t, t0 - .45, t0); st.position.y = t < t0 ? lerp(1.9, .84, u * u) : lerp(.84, 1.6, ease(u01(t, t0 + .25, t0 + .7))); st.position.x = lerp(.45, 1.1, ease(u01(t, t0 + .25, t0 + .7))) });
    const m = placa(K, [{t: '6%', col: '#c0172a'}], {w: .55, h: .3, x: .55, y: .81, z: .72, rx: -PI / 2, rz: .2, fondo: '#fffaf0', marco: '#c0172a'}); K.tick(t => { m.visible = t >= t0 });
    if (v === 'casas') for (let i = 0; i < 3; i++) { const g = K.grupo(-.95 + i * .95, .78, -.95); K.rb(.42, .3, .3, ['#e8766a', '#f5b83d', '#7aa7e0'][i], 0, .15, 0, {parent: g, rad: .03}); K.co(.36, .24, '#6b4a5a', 0, .42, 0, {parent: g, seg: 4, ry: PI / 4}); pop(K, g, .2 + i * .25) }
    return va(M, p, [.35, 2.9, 2.6], [.1, 2.55, 2.1], [0, .82, .0], [0, .82, .0], {fov: 34}) },
  // el pretzel avanza por el calendario hasta la línea de $12,000. p.de, p.a: meses (0 = enero) | p.campana: aparece la campana callada
  async e6b_calendario(M, p) { const K = await mesa(M, {fondo: p.a >= 5 && p.de >= 3 ? '#f5a596' : '#ffd27a'}), d = D(p), cal = calendarioPretzel(K, {x: 0, y: .765, z: .2, s: 1.55, mes: p.de ?? 0});
    K.tick(t => cal.mes(lerp(p.de ?? 0, p.a ?? 4, ease(u01(t, .25, ev(p, 0, d - .5))))));
    if (p.campana) { const g = K.grupo(.3, 1.3, -.35); K.co(.24, .34, P.dorado, 0, 0, 0, {parent: g, r2: .09, m: .6, r: .3}); K.to(.24, .025, P.dorado, 0, -.17, 0, {parent: g, rx: PI / 2}); K.sp(.06, P.dorado, 0, -.2, 0, {parent: g}); const x = placa(K, [{t: 'SILENT', col: '#ffffff'}], {w: .5, h: .17, x: .3, y: .96, z: -.3, fondo: '#5b6475'}); pop(K, g, ev(p, 1, 1.0)); pop(K, x, ev(p, 1, 1.0) + .2) }
    const cx = p.campana ? .3 : 0; return va(M, p, [cx + .2, 2.4, 2.9], [cx, 2.1, 2.35], [cx * .5, .9, 0], [cx * .5, .9, .05], {fov: 34}) },
  // fondo tranquilo para las barras: la caja de zapatos y las pilas de recibos a la izquierda, el resto libre
  async e6b_resumen(M, p) { const K = await mesa(M, {fondo: '#8fb3a8'}); C.cajaZapatos(K, {x: -1.15, y: .755, z: .2, s: 1.3, ry: .25}); C.bolPretzels(K, {x: -.35, y: .755, z: .55, s: 1.1}); PR.calculadora(K, {x: -1.8, y: .76, z: .7, s: 1.6, ry: .3, cifra: p.cifra ?? '29,940'});
    return va(M, p, [.3, 2.3, 4.4], [0, 2.15, 3.9], [0, 1.2, 0], [0, 1.2, 0], {fov: 32}) },
  // el impuesto es del vendedor. p.v: 'seis' (la factura sin impuesto y la pila que sale) | 'nunca' (TÚ) | 'vendedor' (cartel THE SELLER PAYS)
  async e6b_vendedor(M, p) { const v = p.v ?? 'seis', d = D(p);
    if (v === 'nunca') { const s = await setPriya(M), t = await TU(M, {look: 'casa', ...s.marcas.tuSilla, expr: 'shock', tramos: [[0, 'sit'], [.5, 'emote-no']]}); return va(M, p, [-.1, 1.55, 2.2], [.25, 1.48, 1.75], [1.45, 1.05, .2], [1.45, 1.1, .2], {fov: 30}) }
    const K = await mesa(M, {fondo: '#f5a596'}), r = rnd(3);
    if (v === 'vendedor') { const g = placa(K, [{t: 'TAX IS ON', col: '#2d4f8a'}, {t: 'THE SELLER', col: '#c0172a'}], {w: 1.7, h: .9, x: 0, y: 1.75, z: -.2}); pop(K, g, ev(p, 0, .1)); const t = placa(K, [{t: 'THAT IS YOU', col: '#ffffff'}], {w: .95, h: .26, x: 0, y: 1.02, z: .1, fondo: '#2d4f8a'}); pop(K, t, ev(p, 0, .1) + .6); C.cajaJuguete(K, {x: -1.35, y: .755, z: .3, s: 1.5, ry: .3}); return va(M, p, [.3, 2.0, 4.4], [0, 1.9, 3.7], [0, 1.45, 0], [0, 1.45, 0], {fov: 32}) }
    for (let i = 0; i < 17; i++) billete100(K, {x: -.8 + (r() - .5) * .05, y: .755 + i * .03, z: .2, ry: (r() - .5) * .25, s: 1.2}); const sep = K.grupo(-.8, 1.3, .2); billete100(K, {parent: sep, s: 1.2}); K.tick(t => { const u = ease(u01(t, .5, d - .4)); sep.position.set(lerp(-.8, .9, u), 1.28 + Math.sin(u * PI) * .35 - u * .52, .2) });
    const a = placa(K, [{t: 'NOT ON THE', col: '#5b6475', s: .5}, {t: 'INVOICE', col: '#c0172a'}], {w: .95, h: .55, x: .2, y: 1.68, z: -.2}); pop(K, a, ev(p, 0, .5));
    return va(M, p, [.35, 2.25, 3.4], [.1, 2.05, 2.9], [0, 1.2, 0], [0, 1.2, 0], {fov: 32}) },
  // la factura nueva: el renglón de impuesto se escribe en p.ev[0]
  async e6b_factura(M, p) { const K = await mesa(M, {fondo: '#9bd6c8'}), t0 = ev(p, 0, 1.0), f = factura(K, {x: -.05, y: 1.5, z: 0, s: 1.35, rx: -.1}); K.tick(t => f.impuesto(u01(t, t0 - .2, t0 + .5)));
    return va(M, p, [.45, 1.95, 4.2], [.15, 1.8, 3.6], [0, 1.45, 0], [0, 1.45, 0], {fov: 30}) },
  // dos puertas que no se abren. p.v: 'una' | 'otra'
  async e6b_puertas(M, p) { const v = p.v ?? 'una', s = await setVereda(M, {hora: 'atardecer'}), K = kit(M), x = v === 'una' ? -5 : 5;
    const t = await TU(M, {x: x + .35, y: Y, z: -.45, ry: PI, expr: 'triste', tramos: [[0, 'interact-right'], [1.0, 'idle']]});
    const n = placa(K, [{t: '$9?', col: '#ffffff'}], {w: .5, h: .3, x: x - .55, y: 1.95, z: -.9, fondo: '#c0172a'}); pop(K, n, ev(p, 0, .6));
    return v === 'una' ? va(M, p, [x + 1.6, 1.9, 4.2], [x + 1.1, 1.75, 3.4], [x, 1.2, -1.2], [x, 1.2, -1.2], {fov: 32}) : va(M, p, [x - 1.4, 1.9, 4.2], [x - .9, 1.75, 3.4], [x, 1.2, -1.2], [x, 1.2, -1.2], {fov: 32}) },
  // el año que viene: cada billete paga desde el primero. p.v: 'exento' (NEXT YEAR, se tacha FREE $12,000) | 'uno' (JAN 1, DOLLAR #1)
  async e6b_dolaruno(M, p) { const v = p.v ?? 'exento', K = await mesa(M, {fondo: '#c7b3e8'}), d = D(p);
    if (v === 'exento') { const g = placa(K, [{t: 'NEXT YEAR', col: '#2d4f8a', s: .5}, {t: 'FREE $12,000', col: '#8a8f9c'}], {w: 1.9, h: .9, x: 0, y: 1.7, z: -.2}); const x = K.bx(1.75, .1, .03, '#c0172a', 0, 1.6, -.14, {rz: .2}); pop(K, x, ev(p, 0, 1.0), .25); return va(M, p, [.35, 2.0, 4.4], [.05, 1.9, 3.8], [0, 1.55, -.2], [0, 1.55, -.2], {fov: 32}) }
    const t = placa(K, [{t: 'JAN 1', col: '#ffffff', s: .7}, {t: 'DOLLAR #1', col: '#ffd23f'}], {w: 1.2, h: .62, x: -.55, y: 1.62, z: -.3, fondo: '#2d4f8a'}); pop(K, t, .15);
    billete100(K, {x: -.55, y: .76, z: .35, s: 2.2}); const m = placa(K, [{t: '6%', col: '#ffffff'}], {w: .55, h: .36, x: .7, y: 1.3, z: .2, fondo: '#c0172a'}); pop(K, m, ev(p, 0, .8)); for (let i = 1; i < 6; i++) { const b = billete100(K, {x: -.55 + i * .34, y: .755 + i * .006, z: .7, ry: .15, s: .8}); cae(K, b, .3 + i * d / 9, 1.0, .4) }
    return va(M, p, [.35, 2.35, 3.3], [.1, 2.15, 2.85], [0, 1.2, .15], [0, 1.2, .15], {fov: 34}) },
};

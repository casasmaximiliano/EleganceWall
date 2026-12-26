// Sets de servicios: lavadero de autos, barbería y gimnasio chico.
// Uso: const s = await setLavadero(M); await tu(M, {...s.marcas.lavador, look: 'lavadero'})
import {kit, P, rnd} from './kit.js';
import {T, SUP} from './iconos.js';
import {sala} from './sala.js';
import * as PR from './props.js';
import {espuma, burbujas, chorro, charco} from './particulas.js';

// ---------- piezas de lavadero ----------
// cepillo giratorio vertical (rodillo con cerdas de colores); gira con t
export function cepillo(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {parent: o.parent}), p = {parent: g}; const h = o.h ?? 2.2, c = o.color ?? P.azul, c2 = o.color2 ?? P.cielo;
  K.cy(.05, h + .4, P.acero, 0, (h + .4) / 2, 0, {...p, m: .7}); const rot = K.grupo(0, .15, 0, {parent: g});
  for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; K.rb(.08, h, .32, i % 2 ? c : c2, Math.cos(a) * .2, h / 2, Math.sin(a) * .2, {parent: rot, ry: -a, rad: .03}) }
  K.cy(.12, .08, P.grisOsc, 0, h + .3, 0, p); K.tick(t => rot.rotation.y = t * (o.vel ?? 4)); return g }
// arco de lavado (pórtico con rodillo horizontal y luces)
export function portico(K, o = {}) { const g = K.grupo(o.x ?? 0, 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; const w = o.w ?? 3.6, h = o.h ?? 2.9, c = o.color ?? P.azul;
  for (const s of [-1, 1]) { K.rb(.3, h, .5, c, s * w / 2, h / 2, 0, p); for (let i = 0; i < 4; i++) K.sp(.05, [P.rojo, P.manteca, P.verde, P.cielo][i], s * (w / 2 + .16), .8 + i * .35, 0, {...p, e: [P.rojo, P.manteca, P.verde, P.cielo][i], ei: 1.2}) }
  K.rb(w + .3, .4, .55, c, 0, h, 0, p); K.rb(w + .3, .08, .57, P.manteca, 0, h - .16, 0, {...p, e: P.manteca, ei: .3});
  const rod = K.grupo(0, h - .55, 0, {parent: g}); for (let i = 0; i < 10; i++) { const a = i / 10 * 6.283; K.rb(w - .4, .07, .24, i % 2 ? P.rosaFuerte : P.manteca, 0, Math.sin(a) * .18, Math.cos(a) * .18, {parent: rod, rx: a, rad: .03}) }
  K.tick(t => rod.rotation.x = t * 3); return g }
// manguera: curva en el piso desde (x0,z0) hasta la pistola en la mano
export function manguera(K, pts, o = {}) { const {THREE} = K; const curva = new THREE.CatmullRomCurve3(pts.map(v => new THREE.Vector3(...v)));
  const m = new THREE.Mesh(new THREE.TubeGeometry(curva, 64, o.r ?? .03, 8), K.mat(o.color ?? P.manteca, {r: .5})); m.castShadow = true; (o.parent || K.S).add(m); return m }
export function balde(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {parent: o.parent}), p = {parent: g}; K.cy(.17, .32, o.color ?? P.rojo, 0, .16, 0, {...p, r2: .2}); K.to(.18, .01, P.grisOsc, 0, .34, 0, {...p, rx: Math.PI / 2 - .5, arc: Math.PI});
  if (o.espuma !== false) for (let i = 0; i < 6; i++) K.sp(.07, '#fff', Math.cos(i) * .09, .32, Math.sin(i) * .09, {...p, r: .4}); return g }
export function bidones(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; const cols = o.colores ?? [P.cielo, P.rosaFuerte, P.manteca, P.verde];
  cols.forEach((c, i) => { K.rb(.22, .34, .16, c, i * .26, .17, 0, {...p, rad: .03, r: .35}); K.cy(.035, .05, P.blanco, i * .26 + .05, .37, 0, p); K.panel(.12, .12, T.icono(K, ['gota', 'estrella', 'rayo', 'check'][i % 4], {fondo: '#ffffff'}), i * .26, .17, .082, {...p, alpha: true, ei: .2}) }); return g }

// ================= LAVADERO (box de lavado) =================
export async function setLavadero(M, o = {}) {
  const K = kit(M);
  const s = sala(K, {w: 12, d: 8, h: 4.4, piso: SUP.hormigon(K, null, {a: '#aeb4bc'}), pisoTile: 2, pisoR: .35, paredTex: SUP.azulejos(K, null, {a: '#eaf4fb', junta: '#c8d6e2'}), paredTile: 1,
    zocalo: P.azul, zocaloH: 1.2, guarda: P.manteca, rodapie: '#2d4f8a', molduraColor: P.azul, techo: true, techoColor: '#e9eef3',
    puertas: [{lado: 'fondo', x: 0, w: 4.4, h: 3.4, hoja: false}]});
  const {en} = s;
  // portón enrollable a medio subir y exterior luminoso
  const port = K.grupo(0, 3.4, -3.95); for (let i = 0; i < 6; i++) K.rb(4.4, .14, .08, P.acero, 0, -i * .14, 0, {parent: port, m: .5, r: .35}); K.rb(4.8, .35, .3, P.grisOsc, 0, .2, 0, {parent: port});
  K.bx(30, 12, .1, K.mat('#bfe6ff', {e: '#dff3ff', ei: .9}), 0, 2, -9, {cast: false}); K.bx(20, .1, 6, '#c9c2b6', 0, -.05, -6.5, {cast: false});
  await Promise.all([M.put('tree_oak', {x: -3.6, z: -7.5, h: 4}), M.put('sedan_sports', {x: 2.6, z: -6.6, h: 1.3, ry: .4, tint: '#ffd6e0'})]);
  // franja de piso: canaleta con rejilla y rampas de ruedas
  K.rb(.5, .02, 7.6, '#5b6475', 0, .01, 0, {cast: false}); for (let i = 0; i < 26; i++) K.bx(.46, .025, .04, P.grisOsc, 0, .02, -3.6 + i * .29, {m: .6});
  for (const x of [-1.05, 1.05]) { K.rb(.5, .08, 5.4, P.manteca, x, .04, -.3, {rad: .02}); for (let i = 0; i < 18; i++) K.bx(.5, .02, .06, '#e0b84d', x, .09, -2.9 + i * .3) }
  // auto con espuma
  const auto = await M.put(o.auto ?? 'sedan', {x: 0, y: .08, z: -.5, h: 1.55, ry: Math.PI / 2, tint: o.tint ?? '#ffffff'});
  espuma(K, {x: 0, y: 1.3, z: -.6, w: 1.6, d: 3, n: 55, alto: .35, seed: 2}); espuma(K, {x: 0, y: .75, z: 1.4, w: 1.6, d: .5, n: 18, alto: .3, seed: 7});
  espuma(K, {x: -.95, y: .55, z: -.4, w: .2, d: 3, n: 20, alto: .4, seed: 4});
  burbujas(K, {centro: [0, 1, -.5], area: [3, 2.8, 4], n: 60, vel: .45});
  // cepillos laterales y pórtico
  cepillo(K, {x: -2.3, z: -2.2, color: P.azul, color2: P.cielo}); cepillo(K, {x: 2.3, z: -2.2, color: P.rosaFuerte, color2: P.rosa, vel: -4});
  portico(K, {z: -2.9, w: 4.2, h: 3, color: P.azul});
  // charcos
  for (const [x, z, w, d] of [[-1.9, 1.8, 1.6, .9], [1.7, .8, 1.2, .7], [-.6, 2.8, 1, .6], [2.6, 2.6, .9, .5]]) charco(K, {x, z, w, d, ry: x});
  // pared izquierda: mangueras enrolladas, estante con productos, tablero de precios
  for (const [z, c] of [[-2.2, P.manteca], [-.6, P.rojo]]) { const g = s.en('izq', z, 2.1); K.cy(.12, .2, P.grisOsc, 0, 0, .1, {parent: g, rx: Math.PI / 2}); for (let i = 0; i < 4; i++) K.to(.3 + i * .015, .03, c, 0, -.05 - i * .02, .2 + i * .015, {parent: g}) }
  const est = PR.estante(K, {parent: s.en('izq', 1.6, 0, .2), w: 1.6, h: 1.6, d: .4, niveles: 3, color: P.acero});
  bidones(K, {parent: est, x: -.55, y: est.niveles[0]}); bidones(K, {parent: est, x: -.55, y: est.niveles[1], colores: [P.verde, P.cielo, P.lila, P.rosaFuerte]}); for (let i = 0; i < 4; i++) K.rb(.25, .12, .18, [P.manteca, P.cielo, P.rosa, P.menta][i], -.5 + i * .33, est.niveles[2] + .06, 0, {parent: est, rad: .04});
  const tab = s.en('fondo', 4.3, 2.6); K.rb(2.2, 1.4, .06, P.tinta, 0, 0, 0, {parent: tab}); K.panel(2.1, 1.3, T.menu(K, [{ico: 'gota', precio: '$10'}, {ico: 'estrella', precio: '$25'}, {ico: 'auto', precio: '$15'}, {ico: 'rayo', precio: '$40'}], {cols: 2, w: 800, h: 500, acento: P.azul}), 0, 0, .035, {parent: tab, ei: .45});
  PR.letrero(K, {parent: s.en('fondo', -4.2, 3.2), icono: 'auto', tam: 1, fondo: '#e9f6ff', marco: P.azul, brillo: 1});
  PR.relojPared(K, {parent: s.en('fondo', -4.2, 1.9), r: .25, marco: P.azul, h: 11, m: 0});
  // pared derecha: aspiradora, baldes, toallas
  const asp = K.grupo(5.2, 0, 1.5); K.cy(.3, .7, P.rojo, 0, .35, 0, {parent: asp}); K.cy(.32, .08, P.tinta, 0, .74, 0, {parent: asp}); manguera(K, [[5.2, .74, 1.5], [5.0, 1.2, 1.3], [4.8, .6, 1], [4.5, .05, .8]], {color: P.tinta, r: .035});
  balde(K, {x: 4.4, z: -1.6, color: P.rojo}); balde(K, {x: 4.9, z: -1.2, color: P.cielo}); balde(K, {x: -3.2, z: 2.6, color: P.manteca});
  for (let i = 0; i < 3; i++) K.rb(.5, .04, .3, [P.rosa, P.menta, P.manteca][i], 5.6, .9 + i * .05, -.4, {rad: .02});
  K.rb(.4, .9, .4, P.acero, 5.6, .45, -.4, {m: .6});
  for (const x of [-2.5, 2.5]) PR.tuboLuz(K, {x, y: 4.4, z: .5, w: 2, luz: 3});
  // manguera de la hidrolavadora: del equipo a la mano de quien lava
  const hl = K.grupo(-4.8, 0, .9); K.rb(.6, .8, .5, P.manteca, 0, .4, 0, {parent: hl, rad: .06}); for (const z of [-.2, .2]) K.cy(.12, .06, P.tinta, -.3, .12, z, {parent: hl, rz: Math.PI / 2});
  manguera(K, [[-4.5, .3, 1.0], [-3.8, .03, 1.6], [-3.0, .03, 2.3], [-2.4, .05, 2.1], [-2.15, .8, 1.75]], {color: P.manteca});
  chorro(K, {desde: [-1.95, 1.05, 1.55], hacia: [-.9, .8, .6], n: 50});
  return {s, auto, marcas: {lavador: {x: -2.3, y: 0, z: 1.9, ry: Math.PI * .75}, cliente: {x: 3.6, z: 2.2, ry: -Math.PI * .7}, empleado: {x: 1.9, z: 1.6, ry: -Math.PI * .8}}} }

// ---------- piezas de barbería ----------
export function sillaBarbero(K, o = {}) { const g = K.grupo(o.x ?? 0, 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; const c = o.color ?? P.rojo, cr = {...p, m: .8, r: .25};
  K.cy(.32, .05, P.acero, 0, .025, 0, cr); K.cy(.07, .35, P.acero, 0, .2, 0, cr); K.rb(.6, .14, .55, c, 0, .45, 0, {...p, rad: .05, r: .35}); K.rb(.6, .7, .12, c, 0, .85, -.24, {...p, rad: .05, r: .35}); K.rb(.36, .18, .1, c, 0, 1.3, -.26, {...p, rad: .05});
  for (const s of [-1, 1]) { K.rb(.1, .08, .5, P.acero, s * .33, .66, 0, cr); K.rb(.04, .18, .04, P.acero, s * .33, .58, .15, cr) } K.rb(.4, .04, .2, P.acero, 0, .18, .35, cr); return g }
export function espejo(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; const w = o.w ?? .9, h = o.h ?? 1.3;
  K.rb(w + .12, h + .12, .05, o.marco ?? P.dorado, 0, 0, 0, {...p, m: .5, r: .35});
  // o.claro: vidrio celeste con reflejos pintados (sin metal: el metálico sale negro donde el entorno es oscuro)
  if (o.claro) { K.bx(w, h, .02, '#cfe6f3', 0, 0, .03, {...p, cast: false}); K.panel(w - .02, h - .02, K.tex(1300, Math.round(1300 * h / w), (c, W, H) => { const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#a9d6ee'); g.addColorStop(1, '#6fb1d6'); c.fillStyle = g; c.fillRect(0, 0, W, H);
      c.fillStyle = 'rgba(255,255,255,.4)'; for (const [x, a] of [[.1, 60], [.17, 22], [.46, 80], [.55, 26], [.82, 54]]) { c.beginPath(); c.moveTo(x * W + H * .35, 0); c.lineTo(x * W + H * .35 + a, 0); c.lineTo(x * W + a, H); c.lineTo(x * W, H); c.fill() } }, 'espejo_claro_' + w + 'x' + h), 0, 0, .062, {parent: g, ei: .12}); return g }
  K.bx(w, h, .02, K.mat('#cfe3f0', {m: 1, r: .05}), 0, 0, .03, {...p, cast: false});
  K.bx(w * .25, h * .9, .005, K.mat('#ffffff', {op: .25}), -w * .2, 0, .045, {...p, rz: .25, cast: false}); return g }
// poste de barbero con espiral que gira (y = centro)
export function posteBarbero(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {parent: o.parent}), p = {parent: g};
  const t = K.tex(128, 256, (c, w, h) => { c.fillStyle = '#fff'; c.fillRect(0, 0, w, h); for (let i = -4; i < 12; i++) { c.save(); c.translate(0, i * 40); c.transform(1, -.6, 0, 1, 0, 0); c.fillStyle = i % 2 ? P.rojo : P.azul; c.fillRect(0, 0, w, 20); c.restore() } }, 'poste', [1, 1]);
  const cil = K.cy(.1, .7, K.mat('#ffffff', {map: t, e: '#ffffff', ei: .15, r: .3}), 0, 0, .15, p); K.cy(.12, .06, P.acero, 0, .38, .15, {...p, m: .8}); K.cy(.12, .06, P.acero, 0, -.38, .15, {...p, m: .8}); K.sp(.12, P.acero, 0, .44, .15, {...p, m: .8});
  K.rb(.06, .06, .15, P.acero, 0, 0, .05, {...p, m: .8}); K.tick(tt => { t.offset.y = -tt * .4 }); return g }
export function carrito(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g};
  for (let i = 0; i < 3; i++) K.rb(.5, .04, .4, P.negro, 0, .25 + i * .3, 0, p); for (const [x, z] of [[-.22, -.17], [.22, -.17], [-.22, .17], [.22, .17]]) { K.cy(.015, .85, P.acero, x, .45, z, {...p, m: .8}); K.sp(.03, P.negro, x, .03, z, p) }
  K.rb(.1, .25, .04, P.grisOsc, -.1, .41, 0, {...p, rz: .2}); for (let i = 0; i < 3; i++) PR.botella(K, {parent: g, x: .05 + i * .1, y: .87, color: [P.azul, P.verde, P.manteca][i], tapa: P.tinta}); K.rb(.18, .05, .08, P.acero, -.12, .9, 0, {...p, m: .7}); return g }

// ================= BARBERÍA =================
export async function setBarberia(M, o = {}) {
  const K = kit(M);
  const s = sala(K, {w: 11, d: 7, h: 3.8, piso: SUP.damero(K, null, {a: '#f2efe9', b: '#2b2f3d'}), pisoTile: .8, paredTex: SUP.rayas(K, null, {a: '#2f6b6b', b: '#2a6262', ancho: 20}), paredTile: 1.2,
    zocaloTex: SUP.madera(K, null, {a: '#8a5a44', b: '#7a4c38'}), zocaloTile: .8, zocaloH: 1.2, guarda: P.dorado, rodapie: '#2b2f3d', molduraColor: P.dorado, techo: true, techoColor: '#f3ede4',
    ventanas: [{lado: 'der', x: 0, y: 1.1, w: 2.4, h: 1.9, marco: P.dorado}], puertas: [{lado: 'izq', x: 1.6, w: 1.1, h: 2.5, color: '#2b2f3d'}]});
  const {en} = s;
  // estaciones: espejo + repisa + silla, x3
  for (const [i, x] of [-3, -.6, 1.8].entries()) {
    espejo(K, {parent: en('fondo', x, 2.05), w: 1, h: 1.4, marco: P.dorado});
    const rp = en('fondo', x, 1.2); K.rb(1.5, .05, .4, '#8a5a44', 0, 0, .2, {parent: rp}); for (let k = 0; k < 4; k++) PR.botella(K, {parent: rp, x: -.5 + k * .14, y: .03, z: .2, color: [P.azul, P.verde, P.manteca, P.rojo][(k + i) % 4], tapa: P.tinta});
    K.rb(.25, .04, .08, P.negro, .35, .05, .2, {parent: rp}); K.cy(.025, .18, P.grisOsc, .55, .12, .2, {parent: rp});
    PR.lampColgante(K, {x, y: 3.8, z: -2.3, cable: .5, color: P.dorado, luz: 1.5});
    sillaBarbero(K, {x, z: -2.2, color: i === 1 ? P.rojo : '#2b2f3d'}) }
  posteBarbero(K, {parent: en('fondo', -4.6, 2.4)}); posteBarbero(K, {parent: en('fondo', 4.1, 2.4)});
  PR.letrero(K, {parent: en('fondo', 4.1, 3.2), icono: 'tijeras', tam: .7, fondo: '#fff6ef', marco: P.dorado, brillo: .8});
  const lista = en('fondo', 4.1, 1.55); K.rb(1, 1, .04, '#2b2f3d', 0, 0, 0, {parent: lista}); K.panel(.95, .95, T.menu(K, [{ico: 'tijeras', precio: '$15'}, {ico: 'peine', precio: '$10'}, {ico: 'estrella', precio: '$25'}], {cols: 1, w: 500, h: 500, oscuro: true}), 0, 0, .025, {parent: lista, ei: .3});
  carrito(K, {x: -1.8, z: -2.5}); carrito(K, {x: .6, z: -2.5});
  // pelo cortado en el piso
  const r = rnd(4); for (let i = 0; i < 40; i++) K.bx(.05, .006, .015, ['#4a3426', '#2b2f3d', '#c97a3a'][i % 3], -.6 + (r() - .5) * 1.4, .005, -1.7 + (r() - .5) * 1, {ry: r() * 3, cast: false});
  // espera: banco, mesita con revistas, perchero, planta, cuadros
  PR.bancoEspera(K, {x: 3.4, z: 1.4, w: 2.2, color: '#8a5a44', ry: -Math.PI / 2 + .0}).position.x = 4.9;
  const mt = PR.mesa(K, {x: 4.0, z: 2.6, w: .6, d: .5, h: .45, color: '#2b2f3d'}); for (let i = 0; i < 3; i++) K.panel(.22, .3, T.poster(K, ['tijeras', 'estrella', 'peine'][i], [P.rosa, P.cielo, P.manteca][i]), 3.9 + i * .08, .455 + i * .004, 2.6, {rx: -Math.PI / 2, rz: i * .4, ei: .1});
  PR.perchero(K, {x: -5, z: -1, color: P.rojo}); PR.planta(K, {x: -5, z: 2.8, tipo: 'alta', h: 1.5, maceta: '#2b2f3d'}); PR.planta(K, {x: 5, z: -.4, maceta: P.dorado});
  PR.cuadro(K, {parent: en('izq', -1.6, 2.4), icono: 'tijeras', fondo: P.manteca, w: .6, h: .8}); PR.relojPared(K, {parent: en('izq', -.4, 2.7), r: .25, marco: P.dorado, h: 4, m: 20});
  PR.alfombra(K, {x: 3.8, z: 2, w: 2, d: 2.2, color: '#c9a36b', borde: '#8a5a44'});
  K.rb(1.1, .9, .5, '#8a5a44', -4.6, .45, 1.8); PR.registradora(K, {x: -4.6, y: .9, z: 1.8, ry: Math.PI / 2, color: P.blanco, monto: '$15'});
  return {s, marcas: {barbero: {x: -.6, y: 0, z: -1.25, ry: Math.PI * .95}, sillon: {x: -.6, y: .34, z: -2.1, ry: 0}, sillon2: {x: -3, y: .34, z: -2.1, ry: 0}, espera1: {x: 4.75, y: .3, z: .9, ry: -Math.PI / 2}, espera2: {x: 4.75, y: .3, z: 1.9, ry: -Math.PI / 2}}} }

// ---------- piezas de gimnasio ----------
export function mancuerna(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; const s = o.s ?? 1, c = o.color ?? P.tinta;
  K.cy(.018 * s, .22 * s, P.acero, 0, .06 * s, 0, {...p, rz: Math.PI / 2, m: .7}); for (const x of [-.1, .1]) K.cy(.06 * s, .06 * s, c, x * s, .06 * s, 0, {...p, rz: Math.PI / 2, seg: 8}); return g }
export function rackMancuernas(K, o = {}) { const g = K.grupo(o.x ?? 0, 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; const w = o.w ?? 2;
  for (const s of [-1, 1]) K.rb(.08, .9, .5, P.tinta, s * w / 2, .45, 0, p); for (const [y, z] of [[.4, .12], [.75, -.1]]) { K.rb(w, .04, .2, P.tinta, 0, y, z, {...p, rx: -.2}); for (let i = 0; i < 6; i++) mancuerna(K, {parent: g, x: -w / 2 + .2 + i * (w - .4) / 5, y: y + .02, z, ry: Math.PI / 2, s: .8 + i * .08, color: [P.rojo, P.naranja, P.manteca, P.verde, P.azul, P.lila][i]}) } return g }
export function cinta(K, o = {}) { const g = K.grupo(o.x ?? 0, 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; const c = o.color ?? P.tinta;
  K.rb(.75, .18, 1.7, c, 0, .09, 0, {...p, rad: .05}); const banda = K.bx(.6, .01, 1.5, K.mat('#ffffff', {map: SUP.goma(K, [1, 4], {a: '#2b2d33'})}), 0, .185, 0, p);
  for (const s of [-1, 1]) { K.rb(.06, 1.1, .08, c, s * .33, .7, -.7, {...p, rx: -.15}); K.rb(.06, .06, .5, P.grisOsc, s * .33, 1.05, -.5, p) }
  K.rb(.72, .35, .1, c, 0, 1.3, -.82, {...p, rx: -.5}); K.panel(.5, .26, T.grafico(K, {barras: [2, 3, 4, 4.5, 5], barra: P.rojo, w: 256, h: 140}), 0, 1.31, -.77, {...p, rx: -.5, ei: 1});
  if (banda.material.map) K.tick(t => banda.material.map.offset.y = -t * 1.2); return g }
export function bancoPesas(K, o = {}) { const g = K.grupo(o.x ?? 0, 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; const c = o.color ?? P.rojo;
  K.rb(.35, .1, 1.3, c, 0, .48, 0, {...p, rad: .04}); K.rb(.08, .45, .08, P.tinta, 0, .225, .45, p); K.rb(.08, .45, .08, P.tinta, 0, .225, -.45, p); K.rb(.5, .05, .1, P.tinta, 0, .02, .45, p); K.rb(.5, .05, .1, P.tinta, 0, .02, -.45, p);
  for (const s of [-1, 1]) K.rb(.06, 1.1, .06, P.tinta, s * .45, .55, -.55, p);
  K.cy(.02, 1.8, P.acero, 0, 1.05, -.55, {...p, rz: Math.PI / 2, m: .8}); for (const s of [-1, 1]) { K.cy(.22, .06, o.discos ?? P.azul, s * .72, 1.05, -.55, {...p, rz: Math.PI / 2}); K.cy(.17, .05, P.tinta, s * .79, 1.05, -.55, {...p, rz: Math.PI / 2}) } return g }
export function bolsaBoxeo(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {parent: o.parent}), p = {parent: g}; const h = o.h ?? 1.1;
  K.cy(.006, .6, P.grisOsc, 0, -.3, 0, p); K.cy(.22, h, o.color ?? P.rojo, 0, -.6 - h / 2, 0, {...p, r: .45}); K.cy(.225, .08, P.tinta, 0, -.65 - h * .15, 0, p); K.cy(.225, .08, P.tinta, 0, -.55 - h * .85, 0, p);
  K.tick(t => g.rotation.z = Math.sin(t * 2.2) * .05); return g }
export function colchonetas(K, o = {}) { const g = K.grupo(o.x ?? 0, 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; (o.colores ?? [P.lila, P.menta, P.rosa, P.cielo]).forEach((c, i) => K.cy(.09, .65, c, i * .2, .09, 0, {...p, rx: Math.PI / 2, r: .6})); return g }

// ================= GIMNASIO =================
export async function setGimnasio(M, o = {}) {
  const K = kit(M);
  // pared y piso con manchitas al azar: las de SUP.hormigon y SUP.goma caen en diagonal y se ven como rayitas punteadas
  const liso = (k, a, n, op, junta) => K.tex(512, 512, (c, w) => { c.fillStyle = a; c.fillRect(0, 0, w, w); const r = rnd(7); for (let i = 0; i < n; i++) { c.fillStyle = `rgba(${i % 2 ? '0,0,0' : '255,255,255'},${r() * op})`; const l = 3 + r() * 5; c.fillRect(r() * w, r() * w, l, l) } c.fillStyle = junta; c.fillRect(0, 0, w, 4); c.fillRect(0, 0, 4, w) }, k, [1, 1]);
  const s = sala(K, {w: 13, d: 8, h: 4.2, piso: liso('gim_piso', '#3a3e48', 260, .05, 'rgba(0,0,0,.25)'), pisoTile: 1, paredTex: liso('gim_pared', '#d9dde3', 500, .03, 'rgba(0,0,0,.1)'), paredTile: 2,
    zocalo: P.rojo, zocaloH: .9, guarda: P.manteca, rodapie: P.tinta, molduraColor: P.tinta, techo: true, techoColor: '#e7e9ee',
    ventanas: [{lado: 'izq', x: -.5, y: 1.4, w: 3.6, h: 1.8, marco: P.tinta}], puertas: [{lado: 'der', x: 2, w: 1.4, h: 2.6, color: P.tinta}]});
  const {en} = s;
  // pared de fondo: espejo largo, franja, letrero de pesa, pantalla, reloj
  espejo(K, {parent: en('fondo', 1.2, 1.75), w: 6.5, h: 1.6, marco: P.tinta, claro: true});
  K.rb(13, .35, .05, P.manteca, 0, 3.3, -3.97); PR.letrero(K, {parent: en('fondo', -4.6, 2.8), icono: 'pesa', tam: 1.1, fondo: '#fff3d6', marco: P.rojo, brillo: 1});
  PR.relojPared(K, {parent: en('fondo', 5.3, 3.05), r: .28, marco: P.rojo, h: 7, m: 15});
  PR.pantallaPared(K, {parent: en('der', -1.6, 2.7), w: 1.5, h: .85, tex: T.grafico(K, {barras: [12, 15, 14, 18, 22, 25], barra: P.rojo, cifra: '+40%'})});
  // máquinas
  rackMancuernas(K, {x: 1.2, z: -3.4, w: 3}); bancoPesas(K, {x: -1.8, z: -1.3, ry: .15, color: P.rojo, discos: P.azul});
  cinta(K, {x: -4.6, z: -1.6, ry: Math.PI * .5, color: P.tinta}); cinta(K, {x: -4.6, z: .5, ry: Math.PI * .5, color: P.tinta});
  bolsaBoxeo(K, {x: 4.6, y: 4.2, z: -1.8, color: P.rojo}); bolsaBoxeo(K, {x: 4.6, y: 4.2, z: .6, color: P.azul});
  colchonetas(K, {x: 5.2, z: -3.5, ry: 0}); for (let i = 0; i < 2; i++) K.rb(.7, .03, 1.8, [P.lila, P.menta][i], 2.6 + i * .9, .015, .9, {rad: .01, cast: false});
  for (let i = 0; i < 4; i++) { const kb = K.grupo(-3.6 + i * .4, 0, -3.4); K.sp(.13 + i * .015, [P.manteca, P.verde, P.azul, P.rojo][i], 0, .13 + i * .015, 0, {parent: kb, r: .4}); K.to(.07, .02, P.tinta, 0, .3 + i * .03, 0, {parent: kb, arc: Math.PI}) }
  for (let i = 0; i < 5; i++) K.cy(.25, .07, [P.rojo, P.azul, P.manteca, P.verde, P.tinta][i], -5.6, .035 + i * .075, -3.4);
  // dispensador de agua, toallas, banco, planta
  const ag = K.grupo(5.8, 0, 2.6); K.rb(.4, 1, .4, P.blanco, 0, .5, 0, {parent: ag}); K.cy(.16, .45, K.mat('#9fd3f5', {op: .7, r: .1}), 0, 1.23, 0, {parent: ag}); K.rb(.12, .06, .06, P.azul, 0, .8, .22, {parent: ag});
  PR.bancoEspera(K, {x: 3, z: 3.2, w: 1.8, color: P.tinta}); for (let i = 0; i < 2; i++) K.rb(.35, .06, .3, [P.manteca, P.cielo][i], 2.6 + i * .7, .51, 3.2, {rad: .03});
  PR.botella(K, {x: 3.3, y: .48, z: 3.2, color: P.azul, tapa: P.manteca}); PR.planta(K, {x: -5.8, z: 3, tipo: 'alta', h: 1.4, maceta: P.tinta});
  for (const x of [-3.5, 0, 3.5]) PR.tuboLuz(K, {x, y: 4.2, z: 0, w: 2, luz: 2.5});
  return {s, marcas: {banco: {x: -1.8, y: .5, z: -1.2, ry: .15}, cinta1: {x: -4.6, y: .19, z: -1.6, ry: Math.PI * .5}, cinta2: {x: -4.6, y: .19, z: .5, ry: Math.PI * .5}, bolsa: {x: 4.6, z: -.9, ry: 0}, coach: {x: -.9, z: -.3, ry: -Math.PI * .7}, espejo: {x: 1.4, z: -1.6, ry: Math.PI}}} }

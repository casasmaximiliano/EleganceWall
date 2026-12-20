// Sets de comida: heladería, café, dark kitchen de hamburguesas, food truck y kiosco escolar.
// Cada set arma el decorado y devuelve "marcas" (posiciones útiles para personajes y cámara).
// Uso: const s = await setHeladeria(M, {estacion: 'verano'}); await tu(M, {...s.marcas.detras, look: 'helado'})
import {kit, P, rnd} from './kit.js';
import {T, SUP} from './iconos.js';
import {sala} from './sala.js';
import * as PR from './props.js';
import {vapor} from './particulas.js';

// ---------- piezas propias de comida ----------
// vitrina de helados: base, cubetas con montañitas de colores bajo vidrio inclinado. y = alto de la mesada
export function vitrinaHelados(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g};
  const w = o.w ?? 3, n = Math.max(2, Math.round(w / .36)), gustos = o.gustos ?? [P.rosa, '#fff1d6', '#8a5a44', P.menta, P.manteca, P.lila, '#ff9a8a', '#c9e7a1', '#7fc7ff', '#f6c3d8'];
  K.rb(w, .1, .62, P.acero, 0, .05, 0, {...p, m: .6, r: .3});
  const r = rnd(o.seed ?? 4);
  for (let f = 0; f < 2; f++) for (let i = 0; i < n; i++) { const c = gustos[(i * 2 + f * 3) % gustos.length], x = -w / 2 + (i + .5) * w / n, z = -.14 + f * .26;
    K.rb(w / n - .03, .08, .24, P.acero, x, .12, z, {...p, m: .5, r: .35, rad: .01});
    for (let k = 0; k < 3; k++) K.sp(.075 + r() * .02, c, x + (k - 1) * .07, .16 + r() * .02, z + (r() - .5) * .08, {...p, s: [1, .55, 1], r: .5, seg: 12}) }
  // vidrio inclinado y tapa
  const vid = K.vidrio(.07); const v = K.bx(w, .02, .56, vid, 0, .34, .08, {...p, rx: .75, cast: false});
  K.rb(w, .025, .04, P.acero, 0, .5, -.12, {...p, m: .6, r: .3}); for (const s of [-1, 1]) K.rb(.04, .45, .62, P.acero, s * w / 2, .25, 0, {...p, m: .6, r: .3});
  K.rb(w, .03, .05, P.rosaFuerte, 0, .02, .33, {...p, e: P.rosaFuerte, ei: .3});
  return g }
// mostrador con frente de listones y mesada
export function mostrador(K, o = {}) { const g = K.grupo(o.x ?? 0, 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; const w = o.w ?? 4, h = o.h ?? .95, d = o.d ?? .8, c = o.color ?? P.rosa;
  K.rb(w, h - .05, d, c, 0, (h - .05) / 2, 0, p);
  const n = Math.round(w / .18); for (let i = 0; i < n; i++) K.rb(.12, h - .25, .04, o.liston ?? new K.THREE.Color(c).offsetHSL(0, 0, .05).getStyle(), -w / 2 + (i + .5) * w / n, h / 2, d / 2 + .02, {...p, rad: .02});
  K.rb(w, .1, d + .02, o.zocalo ?? P.blanco, 0, .05, .01, p);
  K.rb(w + .1, .06, d + .12, o.mesada ?? '#fbfaf7', 0, h - .02, .04, {...p, r: .25});
  return g }
// pila de cucuruchos (dispensador)
export function pilaConos(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {parent: o.parent}), p = {parent: g};
  K.cy(.08, .02, P.acero, 0, .01, 0, {...p, m: .6}); for (let i = 0; i < (o.n ?? 8); i++) K.co(.055, .16, '#e3a65b', 0, .1 + i * .035, 0, {...p, rx: Math.PI, seg: 12}); return g }
// licuadora / máquina de batidos
export function licuadora(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; const c = o.color ?? P.menta;
  K.rb(.22, .18, .22, c, 0, .09, 0, {...p, rad: .04}); K.cy(.08, .26, K.vidrio(.35), 0, .32, 0, {...p, r2: .1, cast: false}); K.cy(.075, .14, o.batido ?? P.rosa, 0, .26, 0, {...p, r2: .085});
  K.cy(.105, .04, P.tinta, 0, .47, 0, p); K.sp(.02, P.rojo, .06, .12, .11, {...p, e: P.rojo, ei: .5}); return g }
// heladera vertical con puertas de vidrio y productos (vitrina refrigerada)
export function heladeraVidrio(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; const w = o.w ?? 1.2, h = o.h ?? 2.1, c = o.color ?? P.blanco;
  K.rb(w, h, .7, c, 0, h / 2, 0, p); K.bx(w - .14, h - .45, .02, K.mat('#d8ecf6', {e: '#cfe9f7', ei: .35}), 0, h / 2 + .05, -.25, {...p, cast: false}); for (const sx of [-1, 1]) K.bx(.02, h - .45, .6, K.mat('#d8ecf6', {e: '#cfe9f7', ei: .2}), sx * (w / 2 - .08), h / 2 + .05, .04, {...p, cast: false});
  const r = rnd(o.seed ?? 12), cols = o.colores ?? [P.rojo, P.naranja, P.manteca, P.verde, P.cielo, P.lila, P.rosa];
  for (let f = 0; f < 4; f++) { const y = .45 + f * (h - .6) / 4; K.bx(w - .16, .02, .5, P.acero, 0, y - .02, .05, p);
    for (let x = -w / 2 + .14; x < w / 2 - .1; x += .12) { const cc = cols[Math.floor(r() * cols.length)]; if (r() < .5) K.cy(.045, .2, cc, x, y + .1, .15, {...p, r: .3}); else K.rb(.09, .16, .09, cc, x, y + .08, .15, {...p, rad: .02}) } }
  K.bx(w - .14, h - .45, .02, K.vidrio(.15), 0, h / 2 + .05, .36, {...p, cast: false});
  K.rb(w, .32, .04, o.franja ?? P.cielo, 0, h - .2, .35, {...p, e: o.franja ?? P.cielo, ei: .25});
  K.panel(.24, .24, T.icono(K, o.icono ?? 'copo', {fondo: '#ffffff'}), 0, h - .2, .375, {...p, ei: .5, alpha: true});
  K.rb(.04, .7, .05, P.acero, w / 2 - .1, h / 2 + .1, .38, {...p, m: .7}); const l = new K.THREE.PointLight('#dff2ff', 1.2, 1.6); l.position.set(0, h - .5, .3); g.add(l); return g }

// ================= HELADERÍA (interior) =================
// estacion: 'verano' | 'invierno' (invierno = vacía, gustos tapados, cartel de oferta, abrigo en perchero)
export async function setHeladeria(M, o = {}) {
  const K = kit(M), inv = o.estacion === 'invierno';
  const s = sala(K, {w: 12, d: 7, h: 4, piso: SUP.damero(K, null, {a: '#fbf3ea', b: '#f6c1cf'}), pisoTile: 1.2,
    paredTex: SUP.rayas(K, null, {a: '#fff3f5', b: '#ffe1e8', ancho: 16}), paredTile: 1.2, zocaloTex: SUP.azulejos(K, null, {a: '#bfeadb', junta: '#9fd6c2'}), zocaloTile: .6, zocaloH: 1.2, guarda: P.rosaFuerte,
    ventanas: [{lado: 'izq', x: 0, y: 1.1, w: 2.6, h: 2, cortina: P.rosaFuerte}], puertas: [{lado: 'der', x: -1.6, w: 1.2, h: 2.5, color: P.menta}], techo: o.techo ?? true});
  const {en} = s;
  // ---- fondo: menú, letrero de neón, repisas
  const menu = en('fondo', -1.2, 2.75); K.rb(3.1, 1.6, .06, P.maderaOsc, 0, 0, 0, {parent: menu});
  K.panel(3, 1.5, T.menu(K, [{ico: 'cono', precio: '$4'}, {ico: 'cupcake', precio: '$3'}, {ico: 'dona', precio: '$2'}, {ico: 'jugo', precio: '$5'}, {ico: 'taza', precio: '$3'}, {ico: 'estrella', precio: '$6', col: P.rosaFuerte}], {cols: 3, w: 1200, h: 600}), 0, 0, .035, {parent: menu, ei: .55});
  PR.letrero(K, {parent: en('fondo', 2.3, 2.85), icono: 'cono', tam: 1.1, fondo: '#ffe9f0', marco: P.rosaFuerte, brillo: .9});
  const rep = en('fondo', 4.3, 2.4); PR.repisa(K, {parent: rep, w: 1.8, seed: 3}); PR.repisa(K, {parent: en('fondo', 4.3, 1.75), w: 1.8, seed: 8});
  PR.relojPared(K, {parent: en('fondo', -4.4, 3.05), r: .26, marco: P.menta, h: inv ? 4 : 3, m: inv ? 50 : 15});
  PR.cuadro(K, {parent: en('fondo', -4.4, 2.05), icono: 'cono', fondo: P.manteca, w: .6, h: .8});
  // ---- detrás del mostrador: tarima (sube al que atiende para que se le vea la cara) y mesada trasera
  K.rb(6.6, .2, 1.9, '#f3e4d6', -1.4, .1, -2.55, {rad: .02});
  const mt = K.grupo(-1.4, .2, -3.05); K.rb(6.2, .9, .6, P.blanco, 0, .45, 0, {parent: mt}); K.rb(6.3, .06, .66, '#fbfaf7', 0, .93, 0, {parent: mt});
  for (let i = 0; i < 6; i++) K.rb(.9, .7, .02, P.menta, -2.6 + i * 1.03, .45, .31, {parent: mt, rad: .02});
  licuadora(K, {parent: mt, x: -2.4, y: .96, color: P.menta, batido: P.rosa}); licuadora(K, {parent: mt, x: -1.95, y: .96, color: P.rosaFuerte, batido: '#8a5a44'});
  for (let i = 0; i < 5; i++) PR.vaso(K, {parent: mt, x: -1.2 + i * .14, y: .96 + 0, color: P.blanco, faja: P.rosa, tapa: P.rosaFuerte});
  pilaConos(K, {parent: mt, x: .1, y: .96}); pilaConos(K, {parent: mt, x: .32, y: .96, n: 6});
  PR.cajaCarton(K, {parent: mt, x: 1.1, y: .96, w: .45, h: .3, d: .35, icono: 'cono'}); PR.botella(K, {parent: mt, x: 1.7, y: .96, color: '#8a5a44'}); PR.botella(K, {parent: mt, x: 1.85, y: .96, color: P.rosa, tapa: P.blanco});
  PR.lampColgante(K, {x: -3.9, y: 4, z: -1.3, cable: .9, forma: 'globo', luz: 2.5}); PR.lampColgante(K, {x: 1.2, y: 4, z: -1.3, cable: .9, forma: 'globo', luz: 2.5});
  // ---- mostrador con vitrina
  mostrador(K, {x: -1.5, z: -1.35, w: 5, color: P.rosa, mesada: '#fffaf5'});
  vitrinaHelados(K, {x: -2.2, y: .95, z: -1.3, w: 3.2, gustos: inv ? [P.grisClaro] : undefined});
  if (inv) { const tapa = K.bx(3.2, .03, .62, P.acero, -2.2, 1.12, -1.3, {m: .5}) }
  PR.registradora(K, {x: .3, y: .95, z: -1.45, ry: -.25, color: P.menta, monto: inv ? '$4' : '$12'});
  PR.posnet(K, {x: .85, y: .95, z: -1.15, ry: -.4});
  PR.servilletero(K, {x: -.45, y: .95, z: -1.05});
  K.cy(.09, .2, K.vidrio(.3), .95, 1.05, -1.55, {cast: false}); PR.monedas(K, {x: .95, y: .97, z: -1.55, n: inv ? 1 : 5, r: .05});
  for (const [x, g] of [[-.75, [P.rosa, P.menta]], [-.6, [P.manteca]]]) PR.cucurucho(K, {x, y: .95, z: -1.0, gustos: g, s: 1.1});
  // ---- salón: mesas, banqueta en pared derecha, plantas
  const mesas = [[2.6, 1.2], [4.4, -1.3], [-3.7, 2.1]];
  for (const [x, z] of mesas) { PR.mesaRedonda(K, {x, z, r: .5, color: P.blanco, pata: P.rosaFuerte});
    PR.silla(K, {x: x - .75, z, ry: Math.PI / 2, color: P.menta, asiento: P.menta, patas: P.blanco}); PR.silla(K, {x: x + .75, z, ry: -Math.PI / 2, color: P.manteca, patas: P.blanco}) }
  if (!inv) { PR.cucurucho(K, {x: 2.5, y: .78, z: 1.1, gustos: [P.lila, P.rosa]}); PR.vaso(K, {x: 2.75, y: .78, z: 1.3, faja: P.menta, sorbete: P.rosaFuerte}); PR.vaso(K, {x: 4.3, y: .78, z: -1.2, faja: P.rosa, sorbete: P.menta});
    PR.cucurucho(K, {x: -3.55, y: .78, z: 2.0, gustos: [P.menta, P.manteca, P.rosa]}); K.cy(.16, .02, P.blanco, -3.85, .79, 2.25); K.sp(.07, P.rosa, -3.85, .83, 2.25, {s: [1, .6, 1]}) }
  PR.planta(K, {x: 5.4, z: -3, tipo: 'alta', h: 1.6, maceta: P.blanco}); PR.planta(K, {x: -5.4, z: 2.6, maceta: P.rosaFuerte, h: 1.2});
  for (const z of [-.8, .8]) PR.planta(K, {x: -5.75, y: 1.1, z, tipo: 'suculenta', maceta: P.blanco});
  PR.banderines(K, {desde: [-5.9, 3.7, -2.5], hasta: [5.9, 3.7, -2.5], n: 26, caida: .4}); PR.banderines(K, {desde: [-5.9, 3.75, .8], hasta: [5.9, 3.75, .8], n: 26, caida: .35});
  PR.lampColgante(K, {x: 3.6, y: 4, z: 0, cable: 1.2, color: P.menta, luz: 2.5});
  // heladera de pintas junto a la ventana
  heladeraVidrio(K, {x: -5.4, z: -2.6, ry: Math.PI / 2, w: 1, h: 2, colores: [P.rosa, P.menta, P.manteca, P.lila, '#8a5a44'], franja: P.rosaFuerte, icono: 'cono'});
  PR.tacho(K, {x: 1.5, z: -2.3, color: P.rosaFuerte});
  // invierno: perchero con abrigo, cartel de oferta en la vidriera, cajas apiladas
  if (inv) { PR.perchero(K, {x: 5.5, z: 2.6, color: P.azulOsc}); K.panel(.8, .5, T.precio(K, '-50%', {fondo: P.rojo, col: '#fff'}), 0, -1.1, 0, {parent: en('fondo', 3.5, 2.95), ei: .5}); PR.pilaCajas(K, {x: 1.6, z: 2.4, n: 3, icono: 'cono'}) }
  return {s, marcas: {detras: {x: -2.6, y: .2, z: -2.2, ry: 0}, cliente: {x: -1.2, y: 0, z: -.3, ry: Math.PI * .95}, caja: {x: .3, y: .2, z: -2.2}, mesa1: {x: 2.6, z: 1.2}, mesa2: {x: 4.4, z: -1.3}, mesa3: {x: -3.7, z: 2.1}, puerta: {x: 5.5, z: -1.6}}} }

// ---------- piezas de café ----------
export function cafetera(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; const c = o.color ?? P.rojo, cr = {...p, m: .8, r: .25};
  K.rb(.9, .5, .5, c, 0, .3, 0, {...p, rad: .05}); K.rb(.94, .06, .54, P.acero, 0, .58, 0, cr); K.rb(.9, .08, .45, P.acero, 0, .04, .05, cr);
  for (const x of [-.22, .22]) { K.cy(.06, .08, P.acero, x, .3, .27, cr); K.cy(.05, .05, P.tinta, x, .23, .3, p); K.rb(.03, .03, .22, P.tinta, x, .23, .42, p); PR.taza(K, {parent: g, x, y: .085, z: .22, plato: false}) }
  K.cy(.07, .03, '#fff', 0, .45, .26, {...p, rx: Math.PI / 2}); K.panel(.12, .12, T.esfera(K), 0, .45, .276, {...p, ei: .3, alpha: true});
  K.cy(.012, .3, P.acero, .4, .32, .3, {...cr, rz: .3});
  for (let i = 0; i < 6; i++) PR.taza(K, {parent: g, x: -.33 + (i % 3) * .14, y: .61 + Math.floor(i / 3) * .085, z: -.08 + Math.floor(i / 3) * .1, plato: false, color: [P.blanco, P.menta, P.blanco][i % 3]});
  return g }
export function molinillo(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {parent: o.parent}), p = {parent: g};
  K.rb(.2, .35, .22, P.tinta, 0, .175, 0, {...p, rad: .03}); K.cy(.06, .22, K.vidrio(.35), 0, .46, 0, {...p, r2: .1}); K.cy(.05, .12, '#6b3e26', 0, .42, 0, {...p, r2: .08}); K.cy(.105, .03, P.tinta, 0, .58, 0, p); return g }
// vitrina de pastelería con 2 estantes de facturas
export function vitrinaPasteles(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; const w = o.w ?? 1.2;
  K.rb(w, .06, .55, P.maderaOsc, 0, .03, 0, p); K.bx(w - .04, .5, .52, K.vidrio(.1), 0, .31, 0, {...p, cast: false}); K.rb(w, .04, .55, P.maderaOsc, 0, .58, 0, p);
  for (const s of [-1, 1]) K.rb(.03, .55, .55, P.maderaOsc, s * w / 2, .3, 0, p); K.bx(w - .06, .015, .45, K.vidrio(.25), 0, .3, -.02, {...p, cast: false});
  const n = Math.floor((w - .1) / .2);
  for (let i = 0; i < n; i++) { const x = -w / 2 + .15 + i * .2;
    // estante bajo: medialunas y donas
    if (i % 2) { const d = K.to(.05, .028, '#e3a65b', x, .1, .05, {...p, rx: Math.PI / 2}); K.to(.05, .022, [P.rosa, '#8a5a44', '#fff1d6'][i % 3], x, .12, .05, {...p, rx: Math.PI / 2}) }
    else croissant(K, {parent: g, x, y: .07, z: .05, ry: .3});
    // estante alto: cupcakes y galletas
    if (i % 2) { K.cy(.045, .06, [P.cielo, P.lila, P.menta][i % 3], x, .34, .0, {...p, r2: .055}); K.sp(.055, [P.rosa, '#fff1d6', P.manteca][i % 3], x, .39, 0, {...p, s: [1, .8, 1]}); K.sp(.015, P.rojo, x, .44, 0, p) }
    else for (let k = 0; k < 3; k++) K.cy(.05, .015, '#c98d5a', x, .32 + k * .016, .02, p) }
  return g }
export function croissant(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; const s = o.s ?? 1;
  for (let i = -2; i <= 2; i++) K.sp((.05 - Math.abs(i) * .01) * s, i % 2 ? '#e3a65b' : '#d38f45', i * .035 * s, .025 * s, Math.abs(i) * .02 * s, {...p, s: [1, .8, 1]}); return g }

// ================= CAFÉ =================
export async function setCafe(M, o = {}) {
  const K = kit(M);
  const s = sala(K, {w: 11, d: 7, h: 3.8, piso: SUP.madera(K, null, {a: '#c98d5a', b: '#b97c4b'}), pisoTile: 1.4, paredTex: SUP.ladrillo(K, null, {a: '#d98a6b', b: '#c97a5c', junta: '#efe0cf'}), paredTile: 1.6,
    zocalo: '#2f6b57', zocaloH: 1.0, guarda: '#c9a36b', rodapie: '#2a2f3b', molduraColor: '#2f6b57', techo: true, techoColor: '#f6efe6',
    ventanas: [{lado: 'izq', x: .4, y: .95, w: 2.8, h: 2.1, marco: '#2f6b57'}], puertas: [{lado: 'der', x: 1.8, w: 1.1, h: 2.5, color: '#2f6b57'}]});
  const {en} = s;
  // fondo: pizarra con menú, repisas con frascos y tazas, letrero
  const pz = en('fondo', -1.6, 2.65); K.panel(3, 1.55, T.menu(K, [{ico: 'taza', precio: '$3'}, {ico: 'croissant', precio: '$2'}, {ico: 'sandwich', precio: '$6'}, {ico: 'cupcake', precio: '$4'}, {ico: 'jugo', precio: '$4'}, {ico: 'dona', precio: '$2'}], {oscuro: true, cols: 3, w: 1200, h: 620}), 0, 0, .02, {parent: pz, ei: .3});
  PR.letrero(K, {parent: en('fondo', 1.6, 2.95), icono: 'taza', tam: .9, fondo: '#fff3e0', marco: '#2f6b57', brillo: 1});
  PR.repisa(K, {parent: en('fondo', 1.6, 2.05, .05), w: 2, seed: 2, colores: ['#6b3e26', '#c98d5a', P.blanco, '#2f6b57', P.manteca]}); PR.repisa(K, {parent: en('fondo', 1.6, 1.55, .05), w: 2, seed: 12, colores: [P.blanco, P.menta, '#6b3e26', P.coral]});
  PR.repisa(K, {parent: en('fondo', 4.3, 2.3, .05), w: 1.6, seed: 5}); PR.planta(K, {parent: en('fondo', 4.3, 2.32, .05), tipo: 'colgante', maceta: P.blanco});
  PR.relojPared(K, {parent: en('fondo', -4.3, 2.9), r: .25, marco: '#2a2f3b', h: 8, m: 5}); PR.cuadro(K, {parent: en('fondo', -4.3, 1.95), icono: 'croissant', fondo: P.manteca, w: .55, h: .72});
  // barra trasera y mostrador
  const bt = K.grupo(-.8, .15, -3.1); K.rb(5.6, .9, .55, '#2f6b57', 0, .45, 0, {parent: bt}); K.rb(5.7, .06, .62, '#efe6da', 0, .93, 0, {parent: bt, r: .3});
  cafetera(K, {parent: bt, x: -1.2, y: .96, z: -.02, color: P.rojo}); molinillo(K, {parent: bt, x: -.45, y: .96});
  for (let i = 0; i < 4; i++) PR.botella(K, {parent: bt, x: .4 + i * .14, y: .96, color: ['#6b3e26', P.manteca, P.rosa, P.blanco][i], tapa: P.tinta});
  PR.cajaCarton(K, {parent: bt, x: 1.5, y: .96, w: .4, h: .3, d: .35, icono: 'taza'}); for (let i = 0; i < 3; i++) for (let k = 0; k < 4; k++) PR.taza(K, {parent: bt, x: 2.1 + i * .13, y: .96 + k * .08, plato: false, color: [P.blanco, '#f2d0b8', P.menta][i]});
  K.rb(5.8, .15, 1.5, '#a8744a', -.8, .075, -2.45, {rad: .02});
  mostrador(K, {x: -1, z: -1.4, w: 5, h: 1, color: '#c98d5a', liston: '#b97c4b', mesada: '#efe6da', zocalo: '#2a2f3b'});
  vitrinaPasteles(K, {x: -2.6, y: 1, z: -1.38, w: 1.5});
  PR.registradora(K, {x: .2, y: 1, z: -1.45, ry: -.3, color: P.blanco, monto: '$7'}); PR.posnet(K, {x: .7, y: 1, z: -1.15, ry: -.4});
  K.cy(.09, .2, K.vidrio(.3), .95, 1.1, -1.5, {cast: false}); PR.monedas(K, {x: .95, y: 1.01, z: -1.5, n: 4, r: .05});
  for (let i = 0; i < 3; i++) PR.vaso(K, {x: -1.75 + i * .14, y: 1, z: -1.1, color: P.blanco, faja: '#2f6b57', tapa: P.blanco});
  PR.planta(K, {x: 1.25, y: 1, z: -1.5, tipo: 'suculenta', maceta: '#2f6b57'});
  for (const x of [-3.6, .8]) PR.lampColgante(K, {x, y: 3.8, z: -1.4, cable: .9, color: '#2a2f3b', luz: 3});
  // salón: mesitas, sillón con lámpara, plantas
  for (const [x, z] of [[2.4, 1.6], [4.2, -.4]]) { PR.mesaRedonda(K, {x, z, r: .42, color: '#efe6da', pata: '#2a2f3b'}); PR.silla(K, {x: x - .65, z, ry: Math.PI / 2, color: '#2a2f3b', asiento: '#c98d5a'}); PR.silla(K, {x: x + .65, z, ry: -Math.PI / 2, color: '#2a2f3b', asiento: '#c98d5a'}); PR.taza(K, {x: x + .1, y: .78, z}) }
  PR.laptop(K, {x: 2.25, y: .78, z: 1.6, ry: Math.PI / 2 + .3, grafico: {barras: [2, 3, 2.5, 4, 5], cifra: '$'}}); PR.lampColgante(K, {x: 2.4, y: 3.8, z: 1.6, cable: 1.3, color: '#2f6b57', luz: 2.5});
  PR.sillon(K, {x: -4, z: 2.2, ry: Math.PI / 2, w: 1.5, color: '#e0a35a', cojin: P.crema}); PR.lampPie(K, {x: -4.9, z: 1, luz: 2}); PR.mesa(K, {x: -2.9, z: 2.2, w: .6, d: .6, h: .45, color: '#2a2f3b'}); PR.taza(K, {x: -2.85, y: .45, z: 2.15});
  PR.alfombra(K, {x: -3.5, z: 2.2, w: 2.2, d: 1.8, color: '#f3e3c8', borde: '#2f6b57'});
  PR.planta(K, {x: 5, z: -2.9, tipo: 'alta', h: 1.6, maceta: '#2a2f3b'}); PR.planta(K, {x: -5, z: -.9, maceta: '#2f6b57', h: 1.2});
  for (const z of [-.3, 1.1]) PR.planta(K, {x: -5.65, y: .95, z, tipo: 'suculenta', maceta: P.blanco});
  PR.tacho(K, {x: 1.3, z: -2.4, color: '#2a2f3b'});
  return {s, marcas: {barista: {x: -1.2, y: .15, z: -2.45, ry: 0}, caja: {x: -.6, y: .15, z: -2.3, ry: .15}, cliente: {x: -.4, z: -.2, ry: Math.PI}, mesa1: {x: 2.4, z: 1.6}, mesa2: {x: 4.2, z: -.4}, sillon: {x: -4, z: 2.2}}} }

// ---------- piezas de cocina ----------
export function plancha(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; const w = o.w ?? 1.2, cr = {...p, m: .75, r: .3};
  K.rb(w, .85, .7, P.acero, 0, .425, 0, cr); K.rb(w, .04, .62, '#2b2d33', 0, .87, 0, {...p, r: .4, m: .6}); K.rb(w, .14, .04, P.acero, 0, .94, -.31, cr);
  for (let i = 0; i < 4; i++) K.cy(.03, .03, P.tinta, -w / 2 + .2 + i * .25, .6, .36, {...p, rx: Math.PI / 2});
  const r = rnd(o.seed ?? 3); for (let i = 0; i < (o.carnes ?? 6); i++) { const x = -w / 2 + .18 + (i % 4) * (w - .3) / 3, z = -.15 + Math.floor(i / 4) * .26; K.cy(.085, .03, '#6b3a26', x, .905, z, {...p, r: .9}); if (i % 2) K.bx(.15, .01, .15, P.manteca, x, .925, z, {...p, ry: .4}) }
  return g }
export function freidora(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; const cr = {...p, m: .75, r: .3};
  K.rb(.6, .9, .65, P.acero, 0, .45, 0, cr); K.rb(.5, .04, .5, '#c98d2a', 0, .885, 0, {...p, r: .2, e: '#7a4a10', ei: .2});
  for (const x of [-.12, .12]) { K.rb(.2, .12, .3, P.grisOsc, x, .97, .05, {...p, m: .5}); K.rb(.03, .03, .25, P.tinta, x, 1.05, .3, p); for (let k = 0; k < 5; k++) K.rb(.02, .04, .2, P.manteca, x - .06 + k * .03, 1.04, .05, {...p, rz: k * .3}) } return g }
export function campana(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {parent: o.parent}), p = {parent: g}; const w = o.w ?? 2.4, cr = {...p, m: .75, r: .3};
  K.rb(w, .5, .9, P.acero, 0, 0, 0, cr); K.rb(w * .3, 1, .4, P.acero, 0, .7, -.2, cr); K.bx(w - .2, .02, .7, '#5b6475', 0, -.26, 0, {...p, m: .6}); return g }
// riel de comandas con tickets colgando
export function rielComandas(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; const w = o.w ?? 1.4;
  K.rb(w, .04, .05, P.acero, 0, 0, 0, {...p, m: .8, r: .3}); for (let i = 0; i < (o.n ?? 6); i++) K.panel(.11, .3, T.recibo(K, ['$12', '$8', '$21', '$15', '$9', '$30'][i % 6]), -w / 2 + .12 + i * (w - .2) / ((o.n ?? 6) - 1), -.16, .03, {...p, rz: (i % 3 - 1) * .06, ei: .3}); return g }
export function cubeteras(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; const cols = o.colores ?? ['#7cc35a', P.rojo, P.manteca, '#f3d39a', '#c8553d', '#fff1d6'];
  cols.forEach((c, i) => { const x = -(cols.length - 1) * .11 + i * .22; K.rb(.2, .1, .28, P.acero, x, .05, 0, {...p, m: .6, r: .35, rad: .01}); const r = rnd(i + 1); for (let k = 0; k < 6; k++) K.sp(.035, c, x + (r() - .5) * .12, .1, (r() - .5) * .18, {...p, s: [1, .6, 1], seg: 8}) }); return g }
export function panes(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {parent: o.parent}), p = {parent: g}; for (let i = 0; i < (o.n ?? 6); i++) { const x = (i % 3 - 1) * .17, z = Math.floor(i / 3) * .17 - .08; K.sp(.075, '#f0a34a', x, .03, z, {...p, s: [1, .55, 1], r: .5}); K.cy(.075, .02, '#f6d7a0', x, .012, z, p) } return g }

// ================= DARK KITCHEN DE HAMBURGUESAS =================
// Isla de cocción al centro (TÚ detrás, mirando a cámara), estantes y pantallas de pedidos al fondo,
// mesada de despacho a la derecha donde se apilan las bolsas (o.pedidos = cuántas).
export async function setDarkKitchen(M, o = {}) {
  const K = kit(M), lleno = o.pedidos ?? 7;
  const s = sala(K, {w: 11, d: 7, h: 3.6, piso: SUP.baldosa(K, null, {a: '#c9554a', junta: '#a8433a'}), pisoTile: .6, paredTex: SUP.azulejos(K, null, {a: '#ffffff', junta: '#d9dde4'}), paredTile: .8,
    zocalo: '#3a3f4b', zocaloH: .5, guarda: P.rojo, rodapie: '#2b2f3d', molduraColor: P.blanco, techo: true, techoColor: '#eef0f3',
    puertas: [{lado: 'der', x: 1.5, w: 1.6, h: 2.3, hoja: false}], ventanas: [{lado: 'fondo', x: 4, y: 1.9, w: 1.4, h: .9}]});
  const {en} = s;
  K.rb(11, .04, .1, P.rojo, 0, 1.55, -3.44, {e: P.rojo, ei: .2});
  // fondo: heladera doble, estante con insumos, pantallas de pedidos, riel de comandas, letrero
  heladeraVidrio(K, {x: -4.6, z: -3.05, w: 1.3, h: 2.2, colores: [P.rojo, P.manteca, '#7cc35a', P.naranja], franja: P.rojo, icono: 'hamburguesa'});
  const est = PR.estante(K, {x: -2.7, z: -3.2, w: 1.8, h: 2, d: .45, niveles: 4, color: P.acero});
  for (let i = 0; i < 4; i++) PR.cajaCarton(K, {parent: est, x: -.45 + (i % 2) * .85, y: est.niveles[i % 3], w: .5, h: .32, d: .35, icono: ['hamburguesa', 'papas', 'jugo', 'caja'][i]});
  for (let i = 0; i < 5; i++) PR.botella(K, {parent: est, x: -.2 + i * .13, y: est.niveles[3], color: [P.rojo, P.manteca, P.rojo, '#7cc35a', P.manteca][i], tapa: P.blanco});
  const mb = K.grupo(.4, 0, -3.1); K.rb(3, .9, .6, P.acero, 0, .45, 0, {parent: mb, m: .75, r: .3}); panes(K, {parent: mb, x: -.9, y: .9}); panes(K, {parent: mb, x: -.4, y: .9, n: 3});
  for (let i = 0; i < 6; i++) PR.cajaCarton(K, {parent: mb, x: .3 + (i % 3) * .38, y: .9 + Math.floor(i / 3) * .2, w: .32, h: .2, d: .3, color: '#ffffff'});
  K.rb(3, .04, .5, P.acero, 0, .25, .02, {parent: mb, m: .7}); for (let i = 0; i < 3; i++) PR.cajaCarton(K, {parent: mb, x: -.9 + i * .8, y: .27, w: .5, h: .3, d: .4, icono: i % 2 ? 'papas' : 'hamburguesa'});
  rielComandas(K, {parent: en('fondo', .4, 1.95), w: 2.6, n: 8});
  PR.pantallaPared(K, {parent: en('fondo', -.4, 2.65), w: 1.1, h: .8, tex: T.pedidos(K, [['hamburguesa', 2, 'ok'], ['papas', 3, 'esp'], ['hamburguesa', 1, 'tarde'], ['jugo', 4, 'esp']])});
  PR.pantallaPared(K, {parent: en('fondo', 1.0, 2.65), w: 1.1, h: .8, tex: T.pedidos(K, [['hamburguesa', 4, 'esp'], ['hotdog', 2, 'tarde'], ['papas', 2, 'ok'], ['hamburguesa', 3, 'esp']])});
  PR.relojPared(K, {parent: en('fondo', 2.5, 2.9), r: .25, marco: P.rojo, h: 9, m: 40});
  PR.letrero(K, {parent: en('fondo', -2.7, 2.95), icono: 'hamburguesa', tam: .8, fondo: '#ffe9de', marco: P.rojo, brillo: 1.2});
  // isla de cocción (frente a cámara): plancha + freidora + tabla de armado, campana arriba
  const isla = K.grupo(-1.6, 0, -1.2);
  plancha(K, {parent: isla, x: -.5, w: 1.6, ry: Math.PI, carnes: 7}); freidora(K, {parent: isla, x: .65, ry: Math.PI});
  const tabla = K.grupo(1.65, 0, 0, {parent: isla}); K.rb(1.3, .9, .7, P.acero, 0, .45, 0, {parent: tabla, m: .75, r: .3}); K.rb(1.2, .04, .5, '#e9d3b0', 0, .92, 0, {parent: tabla});
  cubeteras(K, {parent: tabla, y: .94, x: 0, colores: ['#7cc35a', P.rojo, P.manteca, '#fff1d6'], ry: Math.PI});
  campana(K, {x: -1.4, y: 2.85, z: -1.2, w: 3.2});
  vapor(K, {x: -2.6, y: .95, z: -.95, alto: .7, n: 5, tam: .09}); vapor(K, {x: -1.7, y: .95, z: -.9, alto: .6, n: 4, tam: .08});
  K.rb(3.6, .08, .02, P.rojo, -1.15, .72, -.84, {e: P.rojo, ei: .3}); for (let i = 0; i < 6; i++) { K.cy(.04, .04, P.tinta, -2.6 + i * .3, .55, -.83, {rx: Math.PI / 2}); K.rb(.5, .03, .03, P.grisOsc, -2.45 + (i % 3) * .6, .3, -.83, {m: .6}) }
  const ut = K.grupo(-1.4, 2.5, -.75); K.rb(2.6, .03, .03, P.acero, 0, 0, 0, {parent: ut, m: .8});
  for (let i = 0; i < 7; i++) { const x = -1.1 + i * .36; K.cy(.006, .35, P.grisOsc, x, -.2, 0, {parent: ut}); if (i % 2) K.rb(.12, .02, .1, P.grisOsc, x, -.38, 0, {parent: ut, m: .6}); else K.sp(.06, P.acero, x, -.4, 0, {parent: ut, m: .7, s: [1, .5, 1]}) }
  const pan = K.grupo(.35, .9, -1.15); for (let i = 0; i < 4; i++) { K.sp(.07, '#f0a34a', -.2 + (i % 2) * .16, .04, (Math.floor(i / 2) - .5) * .16, {parent: pan, s: [1, .55, 1]}); K.cy(.07, .02, '#f6d7a0', -.2 + (i % 2) * .16, .01, (Math.floor(i / 2) - .5) * .16, {parent: pan}) }
  const cono = K.grupo(1.2, 0, 1.6, {ry: .4}); K.co(.2, .7, P.manteca, 0, .35, 0, {parent: cono, seg: 4}); K.rb(.42, .04, .42, P.manteca, 0, .02, 0, {parent: cono}); K.panel(.18, .18, T.icono(K, 'gota', {fondo: null}), 0, .32, .12, {parent: cono, rx: -.25, alpha: true, ei: .2});
  for (let i = 0; i < 4; i++) PR.botella(K, {x: -.35 + i * .1, y: .9, z: -.95, color: [P.rojo, P.manteca][i % 2], tapa: P.blanco});
  // despacho: mesada con bolsas que se acumulan, tablet, bolsas térmicas
  const desp = K.grupo(3.4, 0, -1.0, {ry: -Math.PI / 2}); K.rb(3, .95, .8, P.acero, 0, .475, 0, {parent: desp, m: .75, r: .3}); K.rb(3.1, .05, .9, '#e8eaee', 0, .97, 0, {parent: desp, m: .3, r: .3});
  const r = rnd(5); for (let i = 0; i < lleno; i++) PR.bolsaPapel(K, {parent: desp, x: -1.2 + (i % 6) * .45 + (r() - .5) * .05, y: .99 + Math.floor(i / 6) * .27, z: (r() - .5) * .3, ry: (r() - .5) * .6, icono: i % 3 ? 'hamburguesa' : 'papas'});
  PR.tablet(K, {parent: desp, x: 1.2, y: .99, z: .2, tex: T.pedidos(K, [['hamburguesa', 2, 'esp'], ['papas', 1, 'esp'], ['jugo', 2, 'ok']])}).rotation.x = -1.1;
  for (let i = 0; i < Math.min(5, Math.ceil(lleno / 2)); i++) PR.bolsaDelivery(K, {x: 4.7 - (i % 2) * .5, y: Math.floor(i / 2) * .4, z: 1.6 - (i % 3) * .1, ry: (i - 2) * .3, color: [P.rojo, P.naranja, '#7cc35a'][i % 3], icono: 'hamburguesa'});
  // piso y rincones: tacho, cajones con verduras, bolsas de papas, alfombra de goma
  PR.tacho(K, {x: -5, z: -.8, color: P.grisOsc}); PR.cajon(K, {x: -4.7, z: 1.2, relleno: [P.rojo, '#7cc35a']}); PR.cajon(K, {x: -4.7, y: .32, z: 1.2, ry: .3, relleno: [P.manteca]}); PR.pilaCajas(K, {x: -4.8, z: 2.6, n: 3, icono: 'papas', seed: 4});
  K.rb(3.4, .03, .9, K.mat('#ffffff', {map: SUP.goma(K, null, {a: '#33363f'})}), -1.4, .015, -2.25, {cast: false, rad: .01});
  for (const x of [-2.6, 2.4]) PR.tuboLuz(K, {x, y: 3.6, z: .2, w: 1.8, luz: 2.5});
  return {s, marcas: {plancha: {x: -2.1, y: 0, z: -2.2, ry: 0}, freidora: {x: -.95, z: -2.2, ry: 0}, armado: {x: .05, z: -2.2, ry: 0}, despacho: {x: 2.6, z: -.4, ry: Math.PI / 2}, repartidor: {x: 4.2, z: .9, ry: -Math.PI * .6}}} }

// ================= FOOD TRUCK (exterior + ventanilla + interior) =================
// camión armado en código: carrocería, cabina, ventanilla con toldo, mostrador rebatible, cocina adentro
export function foodTruck(K, o = {}) {
  const g = K.grupo(o.x ?? 0, 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; const c = o.color ?? P.menta, c2 = o.color2 ?? P.blanco, L = 5.2, H = 2.6, D = 2.3, y0 = .55;
  // caja trasera (con hueco de ventanilla en el lado +z)
  const vw = 2.4, vh = 1.1, vy = y0 + 1.1, vx = -.5;
  K.rb(L, .25, D, c2, 0, y0 + .12, 0, p); K.rb(L, H, .12, c, 0, y0 + H / 2, -D / 2 + .06, p); K.rb(.12, H, D, c, -L / 2 + .06, y0 + H / 2, 0, p); K.rb(.12, H, D, c, L / 2 - .06, y0 + H / 2, 0, p);
  K.rb(L, .2, D, c2, 0, y0 + H, 0, p);
  // frente con ventanilla
  const zf = D / 2 - .06; K.rb(L, vy - y0 - vh / 2 + .02, .12, c, 0, (y0 + vy - vh / 2) / 2 + .01, zf, p); K.rb(L, y0 + H - (vy + vh / 2), .12, c, 0, (vy + vh / 2 + y0 + H) / 2, zf, p);
  K.rb((L / 2 + vx - vw / 2), vh, .12, c, (-L / 2 + vx - vw / 2) / 2, vy, zf, p); K.rb((L / 2 - vx - vw / 2), vh, .12, c, (L / 2 + vx + vw / 2) / 2, vy, zf, p);
  K.rb(L + .02, .3, .14, c2, 0, y0 + .55, zf + .01, p);            // franja
  for (let i = 0; i < 9; i++) K.rb(.3, .3, .02, i % 2 ? P.rosaFuerte : P.manteca, -L / 2 + .3 + i * .57, y0 + .55, zf + .09, {...p, rad: .02});
  // toldo y mostrador
  const t = K.grupo(vx, vy + vh / 2 + .05, zf + .05, {parent: g, rx: -1.15}); for (let i = 0; i < 8; i++) K.rb(vw / 8, .04, 1, i % 2 ? P.blanco : (o.toldo ?? P.rosaFuerte), -vw / 2 + (i + .5) * vw / 8, 0, .5, {parent: t, rad: .01});
  K.rb(vw + .1, .06, .45, c2, vx, vy - vh / 2 - .02, zf + .25, p); for (const s of [-1, 1]) K.rb(.03, .03, .45, P.grisOsc, vx + s * vw / 2.2, vy - vh / 2 - .2, zf + .2, {...p, rx: .7});
  // menú lateral y letrero sobre el techo
  K.rb(1.1, .8, .05, P.tinta, L / 2 - .9, vy + .05, zf + .07, p); K.panel(1, .7, T.menu(K, o.menu ?? [{ico: 'hotdog', precio: '$5'}, {ico: 'papas', precio: '$3'}, {ico: 'jugo', precio: '$2'}], {cols: 1, w: 400, h: 560, acento: o.toldo ?? P.rosaFuerte}), L / 2 - .9, vy + .05, zf + .1, {...p, ei: .4});
  PR.letrero(K, {parent: K.grupo(vx, y0 + H + .75, 0, {parent: g}), icono: o.icono ?? 'hotdog', tam: 1.1, fondo: '#fff6ef', marco: o.toldo ?? P.rosaFuerte, brillo: .8});
  K.rb(.1, .5, .1, P.grisOsc, vx, y0 + H + .2, 0, p);
  // cabina
  const cb = K.grupo(L / 2 + .75, 0, 0, {parent: g}); K.rb(1.5, 1.4, D - .1, c, 0, y0 + .75, 0, {parent: cb, rad: .15}); K.rb(1.2, 1, D - .2, c, -.15, y0 + 1.85, 0, {parent: cb, rad: .2});
  K.bx(.02, .7, D - .5, K.mat('#9fd3f5', {r: .1, m: .2, e: '#bfe6ff', ei: .2}), .46, y0 + 1.85, 0, {parent: cb}); K.bx(.8, .55, .02, K.mat('#9fd3f5', {r: .1, e: '#bfe6ff', ei: .2}), -.15, y0 + 1.9, D / 2 - .09, {parent: cb});
  K.rb(.2, .25, D - .2, P.acero, .77, y0 + .45, 0, {parent: cb, m: .6}); for (const z of [-.8, .8]) K.sp(.1, P.manteca, .76, y0 + .9, z, {parent: cb, e: '#fff1b0', ei: .6});
  // ruedas (z = ±1.03: la cara exterior queda en ±1.18 y no es coplanar con la carrocería, D/2 = 1.15 → sin z-fighting)
  for (const [x, z] of [[-1.6, 1.03], [-1.6, -1.03], [1.3, 1.03], [1.3, -1.03], [3.25, 1.03], [3.25, -1.03]]) { K.cy(.42, .3, P.tinta, x, .42, z, {...p, rx: Math.PI / 2, r: .9}); K.cy(.2, .32, P.acero, x, .42, z, {...p, rx: Math.PI / 2, m: .6}) }
  // interior: plancha, heladera, estantes con frascos y luz
  const inn = K.grupo(vx, y0 + .25, -.2, {parent: g}); K.rb(3, .85, .6, P.acero, 0, .425, -.5, {parent: inn, m: .7, r: .3}); K.rb(1, .03, .5, '#2b2d33', -.6, .86, -.5, {parent: inn});
  for (let i = 0; i < 4; i++) K.cy(.022, .26, '#c8553d', -.9 + i * .16, .89, -.5, {parent: inn, rz: Math.PI / 2});
  vapor(K, {parent: inn, x: -.6, y: .9, z: -.5, alto: .8, n: 5, tam: .08}); PR.repisa(K, {parent: K.grupo(.2, 1.6, -.95, {parent: inn}), w: 2.4, seed: 4});
  K.rb(4.8, .02, 2, '#fff6ef', 0, y0 + .25, 0, p);
  const l = new K.THREE.PointLight('#ffd7a0', 3, 4); l.position.set(vx, y0 + 2.2, 0); g.add(l); K.luces.push(l);
  return {g, ventana: {x: vx, y: vy, z: zf}, adentro: {x: vx, y: y0 + .25, z: .1}} }

export async function setFoodTruck(M, o = {}) {
  const K = kit(M);
  // plaza: pasto, vereda, árboles, guirnalda de luces, mesas de picnic
  K.bx(80, .2, 60, '#8ccf7e', 0, -.1, 0, {cast: false}); K.bx(80, .06, 6, '#e8dccb', 0, .03, 4, {cast: false});
  for (let i = -40; i < 40; i += 1.2) K.bx(.04, .07, 6, '#d6c8b4', i, .03, 4, {cast: false});
  const ft = foodTruck(K, {x: -.5, z: 0, color: o.color ?? P.menta, toldo: P.rosaFuerte, icono: o.icono ?? 'hotdog'});
  for (const [x, z] of [[-5.5, 7.5], [3.8, 7.8]]) { const g = K.grupo(x, 0, z, {ry: .1}); PR.mesa(K, {parent: g, w: 1.8, d: .8, color: P.madera}); for (const s of [-1, 1]) K.rb(1.8, .06, .3, P.madera, 0, .45, s * .65, {parent: g}); PR.vaso(K, {parent: g, x: .3, y: .75, faja: P.rosaFuerte, sorbete: P.manteca}) }
  PR.banderines(K, {desde: [-9, 4.2, 2.5], hasta: [8, 4.2, 2.5], n: 30, caida: .6});
  for (let i = 0; i < 14; i++) K.sp(.07, '#fff', -8.5 + i * 1.25, 4.05 - Math.sin(i / 13 * Math.PI) * .58, 2.6, {e: '#ffe3a0', ei: 1.5, cast: false});
  for (const x of [-9, 8]) K.cy(.06, 4.4, P.grisOsc, x, 2.2, 2.5);
  await Promise.all([M.put('tree_oak', {x: -9, z: -4, h: 5.5}), M.put('tree_fat', {x: 7, z: -5, h: 4.8}), M.put('tree_oak', {x: 12, z: 1, h: 5}), M.put('tree_oak', {x: -14, z: 3, h: 5.2}),
    M.put('bush', {x: -7, z: -2, h: 1}), M.put('bush_large', {x: 5.5, z: -2.5, h: 1.2}), M.put('building_b', {x: -6, z: -18, h: 10, tint: '#ffd8a8'}), M.put('building_e', {x: 6, z: -20, h: 9, tint: '#cdeccb'}), M.put('skyscraper_a', {x: 18, z: -30, h: 24})]);
  for (const x of [-7.5, -6.6]) PR.planta(K, {x, z: 4.5, tipo: 'alta', h: 1.2, maceta: P.coral});
  PR.tacho(K, {x: 2.8, z: 2.6, color: P.verde});
  return {ft, marcas: {adentro: ft.adentro, fila: [{x: -1.3, z: 2.3, ry: Math.PI}, {x: -2.9, z: 3.2, ry: Math.PI * .8}, {x: -4.2, z: 4.3, ry: Math.PI * .75}], mesa: {x: -5.5, z: 7.5}}} }

// ================= KIOSCO ESCOLAR =================
export function kiosco(K, o = {}) { const g = K.grupo(o.x ?? 0, 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g}; const w = o.w ?? 3.2, h = 2.8, d = 2, c = o.color ?? P.lila;
  K.rb(w, .9, .2, c, 0, .45, d / 2 - .1, p); K.rb(w + .1, .06, .45, P.blanco, 0, .93, d / 2, p);
  for (const s of [-1, 1]) K.rb(.2, h, d, c, s * (w / 2 - .1), h / 2, 0, p); K.rb(w, h, .2, c, 0, h / 2, -d / 2 + .1, p); K.rb(w + .3, .2, d + .3, P.blanco, 0, h + .1, 0, p);
  for (let i = 0; i < 9; i++) { const sw = (w + .3) / 9; const st = K.rb(sw, .05, .9, i % 2 ? P.blanco : (o.toldo ?? P.manteca), -(w + .3) / 2 + (i + .5) * sw, h - .15, d / 2 + .35, {...p, rx: .35, rad: .01}) }
  // estantes de golosinas al fondo
  const est = PR.estante(K, {parent: K.grupo(0, .9, -d / 2 + .35, {parent: g}), w: w - .5, h: 1.6, d: .35, niveles: 3, color: P.blanco});
  const r = rnd(7), cols = [P.rojo, P.manteca, P.cielo, P.verde, P.rosaFuerte, P.naranja, P.lila];
  est.niveles.slice(0, 3).forEach((y, f) => { for (let x = -w / 2 + .45; x < w / 2 - .4; x += .15) { const cc = cols[Math.floor(r() * cols.length)];
    if (f === 0) K.rb(.11, .18, .06, cc, x, y + .09, 0, {parent: est, rad: .02, rx: -.1}); else if (f === 1) PR.botella(K, {parent: est, x, y, color: cc, tapa: P.blanco}); else K.rb(.12, .1, .12, cc, x, y + .05, 0, {parent: est, rad: .03}) } });
  // mostrador: frascos de caramelos, frutas y jugos
  for (let i = 0; i < 3; i++) { const x = -w / 2 + .5 + i * .4; K.cy(.13, .3, K.vidrio(.3), x, 1.11, d / 2, {cast: false}); K.cy(.135, .04, cols[i], x, 1.28, d / 2, p);
    for (let k = 0; k < 8; k++) K.sp(.035, cols[(k + i) % 7], x + Math.cos(k * 2.4) * .07, 1.0 + (k % 4) * .05, d / 2 + Math.sin(k * 2.4) * .07, {...p, seg: 8}) }
  for (let i = 0; i < 4; i++) K.sp(.07, [P.rojo, '#7cc35a', P.manteca, P.naranja][i], .4 + i * .16, 1.03, d / 2 + .05, p);
  for (let i = 0; i < 3; i++) K.rb(.08, .14, .06, [P.naranja, P.rosaFuerte, P.verde][i], 1.1 + i * .1, 1.03, d / 2 - .02, {...p, rad: .01});
  K.panel(1, .55, T.menu(K, [{ico: 'sandwich', precio: '$2'}, {ico: 'jugo', precio: '$1'}, {ico: 'manzana', precio: '$1'}, {ico: 'cupcake', precio: '$2'}], {cols: 2, w: 640, h: 360, acento: c}), 0, h - .55, d / 2 + .01, {...p, ei: .4});
  const l = new K.THREE.PointLight('#fff0d0', 2.5, 3.5); l.position.set(0, 2.2, 0); g.add(l); return g }

export async function setKiosco(M, o = {}) {
  const K = kit(M);
  // patio de la escuela: piso de baldosas, pared de ladrillo con ventanas, árboles, banco, aro de básquet
  K.bx(60, .2, 40, '#e9dcc8', 0, -.1, 0, {cast: false}); K.bx(24, .02, 14, K.mat('#ffffff', {map: SUP.baldosa(K, [12, 7], {a: '#efe3d0', junta: '#d8c8b0'})}), 0, .01, 2, {cast: false});
  const pared = K.grupo(0, 0, -3.2); K.bx(30, 5.5, .4, K.mat('#ffffff', {map: SUP.ladrillo(K, [9, 2], {a: '#e0896a', b: '#d27a5d', junta: '#f1e2d2'})}), 0, 2.75, 0, {parent: pared});
  K.rb(30, .3, .5, P.blanco, 0, 5.5, 0, {parent: pared});
  for (const x of [-9, -5.5, 5.5, 9]) { const v = K.grupo(x, 3.4, .2, {parent: pared}); K.bx(1.8, 1.6, .05, K.mat('#7fb6dc', {e: '#9fd0f0', ei: .25, r: .2}), 0, 0, 0, {parent: v});
    for (const s of [-1, 1]) { K.rb(.12, 1.8, .14, P.blanco, s * .95, 0, .04, {parent: v}); K.rb(2, .12, .14, P.blanco, 0, s * .85, .04, {parent: v}) } K.rb(.07, 1.6, .08, P.blanco, 0, 0, .04, {parent: v}); K.rb(1.8, .07, .08, P.blanco, 0, .2, .04, {parent: v}); K.rb(2.2, .08, .3, P.blanco, 0, -.92, .1, {parent: v});
    for (let k = 0; k < 3; k++) K.rb(.3, .34, .02, [P.manteca, P.rosa, P.menta][k], -.55 + k * .5, -.45, .04, {parent: v}) }
  // cartelera de corcho con dibujos de chicos y póster
  const cor = K.grupo(-3.2, 2.2, .22, {parent: pared}); K.rb(2.2, 1.3, .06, '#c98d5a', 0, 0, 0, {parent: cor}); K.rb(2.05, 1.15, .02, '#e2b98a', 0, 0, .03, {parent: cor});
  ['estrella', 'sol', 'casa', 'corazon', 'manzana'].forEach((ic, i) => K.panel(.42, .42, T.icono(K, ic, {fondo: '#ffffff', forma: 'cuadrado'}), -.75 + i * .38, (i % 2) * .3 - .15, .05, {parent: cor, rz: (i % 3 - 1) * .08, ei: .2}));
  PR.cuadro(K, {parent: pared, x: 3.2, y: 2.4, z: .22, icono: 'manzana', fondo: P.menta, w: .7, h: .95});
  PR.cuadro(K, {parent: pared, x: 4.2, y: 2.2, z: .22, icono: 'jugo', fondo: P.manteca, w: .55, h: .75});
  // mochilas en el banco
  for (const [x, c] of [[-6.5, P.rojo], [-5.7, P.cielo]]) { K.rb(.35, .45, .22, c, x, .72, 1, {rad: .08}); K.rb(.25, .15, .06, new K.THREE.Color(c).offsetHSL(0, 0, -.1).getStyle(), x, .62, 1.12, {rad: .03}) }
  PR.relojPared(K, {parent: pared, x: 0, y: 4.6, z: .25, r: .45, marco: P.azul, h: 10, m: 30});
  PR.letrero(K, {parent: pared, x: -2.8, y: 4.4, z: .26, icono: 'escuela', tam: 1.1, fondo: '#fff6ef', marco: P.azul});
  kiosco(K, {x: 0, z: -1.9, color: P.lila, toldo: P.manteca});
  PR.bancoEspera(K, {x: -6, z: 1, w: 2.2, color: P.azul}); PR.bancoEspera(K, {x: 6.2, z: 1.2, w: 2.2, color: P.verde, ry: -.2});
  PR.tacho(K, {x: 2.6, z: -.6, color: P.verde}); PR.tacho(K, {x: 3.1, z: -.6, color: P.azul});
  const aro = K.grupo(9.5, 0, -1.5); K.cy(.08, 3.2, P.grisOsc, 0, 1.6, 0, {parent: aro}); K.rb(1.4, .9, .06, P.blanco, 0, 3.2, .3, {parent: aro}); K.to(.25, .025, P.naranja, 0, 2.9, .65, {parent: aro, rx: Math.PI / 2});
  K.sp(.14, P.naranja, 8.6, .14, 1.4);
  for (const [x, z, c] of [[-4, 3.5, P.rosaFuerte], [3.5, 4, P.cielo], [-1, 5, P.manteca]]) { K.cy(.7, .02, c, x, .02, z, {cast: false, seg: 32}) }   // rayuela/círculos pintados
  await Promise.all([M.put('tree_oak', {x: -10.5, z: 0, h: 5}), M.put('tree_fat', {x: 12, z: -1, h: 4.6}), M.put('bush', {x: -3.2, z: -2.6, h: .9}), M.put('bush', {x: 3, z: -2.7, h: .9}),
    M.put('building_a', {x: -8, z: -14, h: 12}), M.put('building_g', {x: 9, z: -16, h: 13})]);
  return {marcas: {atiende: {x: 0, y: 0, z: -1.9, ry: 0}, fila: [{x: .7, z: .05, ry: Math.PI}, {x: -.4, z: .7, ry: Math.PI * .8}, {x: -1.4, z: 1.4, ry: Math.PI * .75}, {x: -2.3, z: 2.2, ry: Math.PI * .7}]}} }

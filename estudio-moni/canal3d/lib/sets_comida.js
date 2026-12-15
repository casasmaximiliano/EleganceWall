// Sets de comida: heladería, café, dark kitchen de hamburguesas, food truck y kiosco escolar.
// Cada set arma el decorado y devuelve "marcas" (posiciones útiles para personajes y cámara).
// Uso: const s = await setHeladeria(M, {estacion: 'verano'}); await tu(M, {...s.marcas.detras, look: 'helado'})
import {kit, P, rnd} from './kit.js';
import {T, SUP} from './iconos.js';
import {sala} from './sala.js';
import * as PR from './props.js';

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
  K.rb(w, h, .7, c, 0, h / 2, 0, p); K.bx(w - .14, h - .45, .02, K.mat('#0f1d2a'), 0, h / 2 + .05, .34, {...p, cast: false});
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

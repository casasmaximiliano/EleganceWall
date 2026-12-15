// Banner del canal (2560×1440): una cuadra-diorama con 4 locales chiquitos (heladería, lavandería, café, lavadero de autos)
// y un food truck en la punta izquierda (solo se ve en TV/escritorio). El lado izquierdo de la zona segura queda libre para el texto.
// node marca/miniatura.js banner   (usa ?W=2560&H=1440)
import {calle} from '../lib/calle.js';
import {local, carteles, interiores} from '../lib/locales.js';
import {luz, contraluz} from '../lib/luces.js';
import {kit, P} from '../lib/kit.js';
import {T} from '../lib/iconos.js';
import {portico} from '../lib/sets_servicios.js';
import {foodTruck, vitrinaPasteles} from '../lib/sets_comida.js';
import {espuma, burbujas} from '../lib/particulas.js';
import {tu, extra} from '../lib/tu.js';
import * as PR from '../lib/props.js';
import {Q, qn, camaraMini, caraDibujada} from './mini_comun.js';
export {opciones} from './mini_comun.js';

// carteles-ícono de techo para cada rubro (relativos al grupo g, que queda arriba de la fachada)
export const cartelesMarca = {
  taza(M, g) { const K = kit(M), p = {parent: g};
    K.cy(.75, 1.2, '#fff6ef', 0, .2, 0, {...p, r2: .9, seg: 28}); K.cy(.78, .18, '#6b4a3a', 0, .75, 0, {...p, seg: 28}); K.to(.36, .11, '#fff6ef', .95, .25, 0, p);
    K.cy(1.1, .08, '#fff6ef', 0, -.42, 0, {...p, seg: 28}); for (const x of [-.3, .05, .35]) K.sp(.16, '#ffffff', x, 1.25 + Math.abs(x), 0, {...p, s: [1, 1.6, 1]}) },
  lavarropas(M, g) { const K = kit(M), p = {parent: g};
    K.rb(1.9, 2, 1, '#fbfaf7', 0, .5, 0, {...p, rad: .14}); K.cy(.62, .12, '#5b6475', 0, .38, .5, {...p, rx: Math.PI / 2, seg: 28}); K.cy(.48, .14, K.mat('#7cc4f0', {e: '#9fd8ff', ei: .5}), 0, .38, .52, {...p, rx: Math.PI / 2, seg: 28});
    K.rb(1.9, .36, 1.02, P.azul, 0, 1.33, 0, {...p, rad: .1}); for (const x of [-.5, -.2]) K.sp(.08, P.manteca, x, 1.33, .52, p); for (const [x, y, r] of [[.6, 1.9, .22], [.95, 2.25, .16], [.35, 2.35, .13]]) K.sp(r, K.mat('#dff3ff', {e: '#dff3ff', ei: .3, op: .85}), x, y, 0, p) },
  auto(M, g) { const K = kit(M), p = {parent: g};
    K.rb(2.4, .6, 1.1, P.rojo, 0, .2, 0, {...p, rad: .2}); K.rb(1.4, .55, 1, P.rojo, -.1, .7, 0, {...p, rad: .18}); K.rb(1.2, .4, 1.04, '#bfe6ff', -.1, .72, 0, {...p, rad: .12});
    for (const x of [-.75, .75]) K.cy(.28, .3, P.tinta, x, -.08, 0, {...p, rx: Math.PI / 2});
    for (const [x, y, r] of [[-1.2, 1.1, .3], [-.8, 1.45, .2], [1.1, 1, .26], [.6, 1.35, .18], [1.4, 1.4, .14]]) K.sp(r, K.mat('#dff3ff', {e: '#e6f6ff', ei: .35, op: .85}), x, y, 0, p) },
};
export const interioresMarca = {
  lavanderia(M, {zf, vx, vw, o}) { const K = kit(M);
    for (let i = 0; i < 4; i++) { const x = vx - vw / 2 + .7 + i * (vw - 1.2) / 3; K.rb(.95, 1.05, .7, '#fbfaf7', x, 1.3, zf + .3, {...o, rad: .06}); K.cy(.33, .06, P.grisOsc, x, 1.25, zf + .66, {...o, rx: Math.PI / 2}); K.cy(.25, .07, K.mat('#7cc4f0', {e: '#7cc4f0', ei: .3}), x, 1.25, zf + .67, {...o, rx: Math.PI / 2}) }
    for (let i = 0; i < 3; i++) K.rb(.95, .9, .7, '#fbfaf7', vx - vw / 2 + .9 + i * 1.3, 2.75, zf + .1, {...o, rad: .06}) },
  cafe(M, {zf, vx, vw, o}) { const K = kit(M);
    K.rb(vw - .6, .9, .45, '#8a5a44', vx, 1.2, zf + .45, {...o, rad: .04}); K.rb(vw - .5, .08, .55, '#fff6ef', vx, 1.68, zf + .45, o);
    K.rb(.6, .55, .45, P.rojo, vx - 1, 2, zf + .45, {...o, rad: .06}); for (let i = 0; i < 5; i++) PR.taza(K, {x: vx + .1 + i * .3, y: 1.72, z: zf + .5, color: i % 2 ? '#fff' : P.menta});
    vitrinaPasteles(K, {x: vx + 1.3, y: 1.72, z: zf + .45, w: 1});
    for (let i = 0; i < 2; i++) K.rb(vw - .4, .05, .3, '#c98d5a', vx, 2.5 + i * .5, zf + .15, o); for (let i = 0; i < 8; i++) K.cy(.1, .25, ['#6b4a3a', '#e3a65b', P.rojo, '#fff6ef'][i % 4], vx - 1.6 + i * .45, 2.66 + (i % 2) * .5, zf + .15, o) },
};

export default async function (M) {
  const K = kit(M);
  await calle(M, {largo: 140, autos: false, arboles: false, edificios: false});
  luz(M, 'manana', {centro: [4, 0, 0], radio: 30});
  M.skyU.a.value.set('#1f7fd6'); M.skyU.b.value.set('#a6dcff'); M.S.fog.color.set('#bfe8ff'); M.S.fog.near = 160; M.S.fog.far = 420;
  M.sol.shadow.mapSize.set(4096, 4096);
  // fondo: seto y lomas verdes para que no se vea el horizonte beige
  for (let i = -14; i <= 14; i++) { K.sp(2.2, i % 2 ? '#4fb866' : '#3fa45a', i * 3.6, .9, -9 - (i % 3), {s: [1.3, .9, .9], seg: 14}) }
  K.bx(300, .1, 120, '#6cc76a', 0, .02, -70, {cast: false});
  // vereda de enfrente con pasto y árboles (abajo: solo se ve en TV)
  K.bx(300, .2, 40, '#6cc76a', 0, -.02, 35, {cast: false}); K.bx(300, .26, 3, '#d9cdb8', 0, .02, 16.6, {cast: false});
  // fondo de barrio: edificios pastel detrás del seto y árboles en la vereda de enfrente (TV)
  const fondo = []; [['building_b', -40, '#ffd8a8', 12], ['building_f', -26, '#b9dcf2', 15], ['building_e', -12, '#cdeccb', 10], ['building_d', 2, '#f6c9a0', 13], ['building_b', 16, '#f4b9c6', 11], ['building_f', 30, '#d9c8f2', 14], ['building_e', 44, '#ffe7a0', 10], ['building_d', -54, '#cdeccb', 12]]
    .forEach(([m, x, tint, h], i) => fondo.push(M.put(m, {x: x * 1.5, z: -50 - (i % 2) * 8, h: h * .85, tint})));
  for (let x = -60; x <= 60; x += 7.5) fondo.push(M.put(x % 15 ? 'tree_fat' : 'tree_oak', {x: x + (x % 2), z: 19.5, h: 4.6}));
  for (let x = -66; x <= 66; x += 12) fondo.push(M.put('tree_oak', {x, z: 30, h: 5}));
  for (let x = -57; x <= 57; x += 7.5) K.sp(1, ['#ff8fb0', '#ffd66b', '#8fd0ff', '#c7a4e8'][Math.abs(x / 7.5 | 0) % 4], x, .5, 18, {s: [1.4, .6, 1], seg: 10});
  await Promise.all(fondo);
  // nubes lowpoly
  for (const [x, y, z, s] of [[-34, 17, -40, 1.4], [-8, 20, -48, 1], [20, 18, -44, 1.6], [42, 21, -50, 1.1], [-56, 19, -46, 1.2]]) { const g = K.grupo(x, y, z, {s});
    for (const [dx, dy, r] of [[0, 0, 3], [3, .6, 2.4], [-3, .3, 2.2], [1.4, 2, 2.2], [-1.4, 1.6, 2]]) K.sp(r, K.mat('#ffffff', {e: '#ffffff', ei: .25, r: 1, flat: true}), dx, dy, 0, {parent: g, seg: 8, cast: false}) }
  // cuadra: [lavandería · heladería]  ··· hueco central (va el cartel del canal) ···  [café · lavadero de autos]
  const tienda = (x, o) => local(M, {x, z: -2.5, ancho: 7.6, ...o});
  tienda(-15, {color: '#ff8fb0', toldo: ['#ff3d5e', '#fff8f0'], cartel: carteles.cucurucho, interior: interiores.heladeria});
  tienda(-23.8, {color: '#8fd0ff', toldo: [P.azul, '#ffffff'], marco: '#ffffff', cartel: cartelesMarca.lavarropas, interior: interioresMarca.lavanderia});
  tienda(15, {color: '#ffd66b', toldo: [P.verde, '#fff6ef'], cartel: cartelesMarca.taza, interior: interioresMarca.cafe});
  // lavadero de autos: playón con pórtico, auto con espuma y una casilla con cartel
  const lx = 24.6; K.rb(9, .12, 6, '#5b6475', lx, .08, -1.5, {rad: .04}); for (let i = 0; i < 5; i++) K.bx(.2, .02, 3.5, P.manteca, lx - 3.4 + i * 1.7, .16, -1.5);
  portico(K, {x: lx - 1.2, z: -1.6, w: 4.6, h: 3.6, color: P.azul});
  K.rb(3, 3.2, 3.4, '#e9f4ff', lx + 3, 1.6, -3, {rad: .08}); K.rb(3.4, .4, 3.8, P.rojo, lx + 3, 3.35, -3, {rad: .08});
  const g = K.grupo(lx + 3, 4.7, -3); cartelesMarca.auto(M, g);
  await M.put('sedan_sports', {x: lx - 1.2, y: .14, z: -1.5, h: 1.4, ry: Math.PI / 2, tint: '#ffd6e0'});
  espuma(K, {x: lx - 1.2, y: 1.2, z: -1.5, w: 2.6, d: 1.2, n: 40, alto: .3, seed: 3}); burbujas(K, {centro: [lx - 1.2, 1, -1.5], area: [4, 3, 2], n: 40});
  // plaza en el hueco central (queda detrás del cartel; en TV asoma)
  K.rb(18, .2, 5, '#bfe3a8', 0, .1, -2.5, {rad: .08}); PR.bancoEspera?.(K, {x: -3, z: -1.5});
  // food truck en las puntas (fuera de la zona segura: solo TV/escritorio)
  foodTruck(K, {x: -33.5, z: -1.4, color: P.menta});
  PR.banderines(K, {desde: [-28, 5.9, -.1], hasta: [-11, 5.9, -.1], n: 40, caida: .5}); PR.banderines(K, {desde: [11, 5.9, -.1], hasta: [19, 5.9, -.1], n: 20, caida: .5});
  // gente: TÚ saludando frente a la heladería, clientes en cada local
  const [yo] = await Promise.all([
    tu(M, {x: -12.2, y: .15, z: 1.4, h: 1.55, ry: .2, look: 'casa', tramos: [[0, 'emote-yes']]}),
    extra(M, 'mini_male_a', {x: -16.4, y: .15, z: .8, h: 1.5, ry: Math.PI * .95, tramos: [[0, 'idle']]}),
    extra(M, 'mini_female_c', {x: -17.2, y: .15, z: 1.7, h: 1.5, ry: Math.PI * .85, tramos: [[0, 'idle']]}),
    extra(M, 'mini_male_f', {x: -25.4, y: .15, z: 1.0, h: 1.5, ry: .6, tramos: [[0, 'walk']]}),
    extra(M, 'mini_female_e', {x: 13.6, y: .15, z: 1.2, h: 1.5, ry: Math.PI * .9, tramos: [[0, 'idle']]}),
    extra(M, 'mini_male_b', {x: 18.8, y: .15, z: 2.4, h: 1.5, ry: -Math.PI / 2, tramos: [[0, 'walk']]}),
    extra(M, 'mini_female_d', {x: -31.2, y: .15, z: 1.6, h: 1.5, ry: Math.PI, tramos: [[0, 'idle']]}),
    extra(M, 'mini_male_e', {x: 21.6, y: .15, z: 1.8, h: 1.5, ry: .4, tramos: [[0, 'idle']]}),
    M.put('tree_oak', {x: -6.4, z: -1.6, h: 4.2}), M.put('tree_fat', {x: 6.4, z: -1.6, h: 4}), M.put('tree_oak', {x: 31, z: 3.6, h: 4.4}), M.put('tree_oak', {x: -29, z: 3.6, h: 4.4}),
    M.put('taxi', {x: -8, z: 8.4, h: 1.5, ry: Math.PI / 2}), M.put('delivery_van', {x: 12, z: 12.2, h: 2.1, ry: -Math.PI / 2}),
  ]);
  caraDibujada(M, yo, 'feliz');
  contraluz(M, 10, 8, -12, {color: '#fff0d0', int: 1.6});
  const cam = camaraMini(M, {pos: [qn('cx', 0), qn('cy', 20), qn('cz', 80)], mira: [qn('mx', 0), qn('my', 4.2), 0], foco: [qn('fx', 0), 2, 0], fov: qn('fov', 26), apertura: qn('ap', .0006), maxblur: .008});
  return {dur: 2, camara: cam} }

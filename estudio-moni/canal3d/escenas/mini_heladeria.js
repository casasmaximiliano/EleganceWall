// Miniaturas EP01 (heladería). Tomas por URL:
//   ?toma=A  verano: la heladería entera al fondo (toldo, cartel-cucurucho, fila), TÚ en primer plano feliz con un cucurucho y billetes cayendo
//   ?toma=B  invierno: el mismo local vacío con nieve y luz fría, TÚ sentada en un cajón llorando
// Ajustes finos por URL (para encuadrar sin tocar el código): x,z,ry (TÚ) · cx,cy,cz (cámara) · mx,my (mira) · fov · ap (apertura) · emo · cara
// El local va más atrás que en heladeria_calle (z=-6) para que entre entero con el personaje grande adelante (relación de distancias ≈ 3).
import {calle} from '../lib/calle.js';
import {local, carteles, interiores} from '../lib/locales.js';
import {luz, contraluz, luzVidriera} from '../lib/luces.js';
import {kit, P} from '../lib/kit.js';
import {tu, extra, ySentado} from '../lib/tu.js';
import * as PR from '../lib/props.js';
import {nieve, lluviaBilletes} from '../lib/particulas.js';
import {Q, qn, camaraMini, caraDibujada, enMano} from './mini_comun.js';
export {opciones} from './mini_comun.js';

export default async function (M) {
  const K = kit(M); const inv = (Q.get('toma') || 'A') === 'B';
  await calle(M, {autos: false, arboles: !inv, edificios: false});
  await Promise.all([M.put('skyscraper_c', {x: -2, z: -34, h: 26})]);
  luz(M, inv ? 'invierno' : 'manana', {centro: [0, 0, -1], radio: 16});
  // cielo más saturado que el preset (la miniatura compite en el feed)
  if (inv) { M.skyU.a.value.set('#56739c'); M.skyU.b.value.set('#d4deea') } else { M.skyU.a.value.set('#2f97ea'); M.skyU.b.value.set('#bfe6ff') }
  const ZL = -6;
  const L = local(M, {z: ZL, cartel: carteles.cucurucho, interior: interiores.heladeria, color: inv ? '#dcc3cc' : '#ff8fb0', marco: '#fff6ef',
    toldo: inv ? ['#9aa7bb', '#e9eef5'] : ['#ff3d5e', '#fff8f0']});
  const zf = ZL + 2;   // frente de la fachada
  L.G.traverse(l => { if (l.isPointLight) l.intensity = inv ? 3 : 5 });
  for (const x of [-3.2, 3.6]) { K.cy(.5, .07, '#fff6ef', x, .95, zf + 2.6); K.cy(.05, .95, '#5b6475', x, .47, zf + 2.6);
    for (const dx of [-.8, .8]) { K.cy(.28, .06, inv ? '#b9c4d6' : '#2fc0b0', x + dx, .6, zf + 2.6); K.cy(.05, .58, '#5b6475', x + dx, .3, zf + 2.6) } }
  const X = qn('x', 1.75), Z = qn('z', 4.4);
  if (!inv) {
    lluviaBilletes(K, {centro: [X - .6, .4, Z - 1.2], area: [4.2, 3.2, 1.8], n: 22, vel: .7});
    luzVidriera(M, -1.4, 2.2, zf + 1.4, {int: 1.5});
    const emo = Q.get('emo') || 'holding-right';
    const [yo] = await Promise.all([
      tu(M, {x: X, y: .15, z: Z, h: 1.55, ry: qn('ry', -.28), look: 'helado', tramos: [[0, emo]]}),
      // fila frente a la ventanilla: el local funciona
      extra(M, 'mini_male_a', {x: -1.0, y: .15, z: zf + 1.6, h: 1.5, ry: Math.PI * .9, tramos: [[0, 'idle']]}),
      extra(M, 'mini_female_c', {x: -2.0, y: .15, z: zf + 2.3, h: 1.5, ry: Math.PI * .8, tramos: [[0, 'idle']]}),
      extra(M, 'mini_male_b', {x: -3.1, y: .15, z: zf + 2.9, h: 1.5, ry: Math.PI * .75, tramos: [[0, 'idle']]}),
      M.put('bush', {x: -4.6, y: .85, z: ZL + 1.9, h: .9}), M.put('bush', {x: 4.2, y: .85, z: ZL + 1.9, h: .9}),
    ]);
    caraDibujada(M, yo, Q.get('cara') || 'feliz');
    enMano(M, yo, g => PR.cucurucho(K, {parent: g, s: 1.1, gustos: [P.rosaFuerte, P.menta, '#8a5a44']}), {y: -.06});
    contraluz(M, 6, 7, -8, {color: '#fff0d0', int: 2.2});
    const cam = camaraMini(M, {pos: [qn('cx', .2), qn('cy', 1.35), qn('cz', 8.2)], mira: [qn('mx', -.4), qn('my', 3.0), ZL], foco: [X, 1.1, Z], fov: qn('fov', 38), apertura: qn('ap', .0022), maxblur: .01});
    return {dur: 4, camara: cam} }
  // ---------- invierno: vacío, nieve, TÚ sentada en un cajón ----------
  nieve(K, {centro: [0, 0, -2], area: [18, 9, 7], n: 900, tam: .05});
  K.rb(80, .08, 7, '#f6f9fc', 0, .17, 1.5, {cast: false, rad: .03});              // vereda nevada
  K.rb(9.6, .14, 1.4, '#ffffff', 0, 4.38, zf + 1.1, {rad: .06});                 // nieve sobre el toldo
  for (const x of [-3.2, 3.6]) K.cy(.52, .1, '#ffffff', x, 1.03, zf + 2.6);
  luzVidriera(M, -1.4, 2.2, zf + 1.4, {color: '#bcd6ff', int: 2});
  const emo = Q.get('emo') || 'sit';
  const [yo] = await Promise.all([
    tu(M, {x: X, y: emo === 'sit' ? ySentado(.55) + .17 : .2, z: Z, h: 1.55, ry: qn('ry', -.6), look: 'helado', tramos: [[0, emo]]}),
    M.put('bush', {x: -4.6, y: .85, z: ZL + 1.9, h: .9, tint: '#c9d6e6'}), M.put('bush', {x: 4.2, y: .85, z: ZL + 1.9, h: .9, tint: '#c9d6e6'}),
  ]);
  caraDibujada(M, yo, Q.get('cara') || 'triste');
  if (emo === 'sit') { PR.cajon(K, {x: X, y: .2, z: Z - .12, w: 1, h: .52, d: .6, color: '#c98d5a'}); K.rb(1.02, .06, .62, '#ffffff', X, .75, Z - .12, {rad: .03}) }
  // cartel de alquiler en la vidriera = el negocio no vende
  PR.cartelAlquiler?.(K, {x: -1.4, y: 2.1, z: zf + .9});
  enMano(M, yo, g => PR.cucurucho(K, {parent: g, s: 1.1, gustos: ['#d8e2f0']}), {y: -.06});
  contraluz(M, 6, 7, -8, {color: '#a9c8ff', int: 2.4});
  const cam = camaraMini(M, {pos: [qn('cx', .2), qn('cy', 1.35), qn('cz', 8.2)], mira: [qn('mx', -.4), qn('my', 3.0), ZL], foco: [X, .9, Z], fov: qn('fov', 38), apertura: qn('ap', .0022), maxblur: .01});
  return {dur: 4, camara: cam} }

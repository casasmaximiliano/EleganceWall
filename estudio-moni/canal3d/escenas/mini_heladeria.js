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
import {SUP} from '../lib/iconos.js';
import {nieve, lluviaBilletes} from '../lib/particulas.js';
import {Q, qn, camaraMini, caraDibujada, enMano} from './mini_comun.js';
export {opciones} from './mini_comun.js';

export default async function (M) {
  const K = kit(M); const inv = (Q.get('toma') || 'A') === 'B';
  await calle(M, {autos: false, arboles: !inv, edificios: false});
  luz(M, inv ? 'invierno' : 'manana', {centro: [0, 0, -1], radio: 16});
  // cielo más saturado que el preset (la miniatura compite en el feed)
  if (inv) { M.skyU.a.value.set('#1d2f55'); M.skyU.b.value.set('#7d93b5'); M.hemi.intensity = 1.0; M.sol.intensity = 1.1; M.R.toneMappingExposure = .9; M.S.fog.color.set('#8ea2c0') }
  else { M.skyU.a.value.set('#1f8de6'); M.skyU.b.value.set('#9fdcff') }
  const ZL = -6;
  const LX = qn('lx', 1.3);
  const L = local(M, {x: LX, z: ZL, cartel: carteles.cucurucho, interior: interiores.heladeria, color: inv ? '#e7a9bd' : '#ff8fb0', marco: '#fff6ef',
    toldo: inv ? ['#9aa7bb', '#e9eef5'] : ['#ff3d5e', '#fff8f0']});
  const zf = ZL + 2;   // frente de la fachada
  // vidriera: menos luz y fondo rosado (en blanco se quemaba y apagaba la miniatura)
  L.G.traverse(l => { if (l.isPointLight) l.intensity = inv ? 0 : 3;   // invierno: local apagado (cerrado, vacío)
    if (l.isMesh && l.material?.emissive && l.material.emissive.getHexString() === 'ffe2b8') { l.material = l.material.clone(); l.material.color.set(inv ? '#3a4766' : '#ffc4d6'); l.material.emissive.set(inv ? '#000000' : '#ff9fbf'); l.material.emissiveIntensity = inv ? 0 : .12 } });
  for (const x of [LX - 4.6, LX + 3.6]) { K.cy(.5, .07, '#fff6ef', x, .95, zf + 2.6); K.cy(.05, .95, '#5b6475', x, .47, zf + 2.6);
    for (const dx of [-.8, .8]) { K.cy(.28, .06, inv ? '#b9c4d6' : '#2fc0b0', x + dx, .6, zf + 2.6); K.cy(.05, .58, '#5b6475', x + dx, .3, zf + 2.6) } }
  // seto al fondo (banda de color detrás del local, sin horizonte beige)
  for (let i = -6; i <= 6; i++) { K.sp(1.3, inv ? '#dfe8f2' : '#4fb866', i * 2.4, .7, ZL - 3.2, {s: [1.2, .9, .8], seg: 14}); K.sp(1.1, inv ? '#c9d6e6' : '#3fa45a', i * 2.4 + 1.2, .9, ZL - 4.2, {s: [1.2, 1, .8], seg: 14}) }
  const X = qn('x', 1.25), Z = qn('z', 5.0);
  // patio de baldosas frente al local (en verano: color cálido en el tercio de abajo, que si no queda beige y plano)
  if (!inv) { const tx = SUP.damero(K, [14, 5], {a: '#fff1e6', b: '#ff9e8a'}); K.bx(18, .02, 6.4, K.mat('#ffffff', {map: tx}), 0, .16, zf + 3.4, {cast: false}) }
  if (!inv) {
    lluviaBilletes(K, {centro: [X - .6, .4, Z - 1.2], area: [4.2, 3.2, 1.8], n: 22, vel: .7});
    luzVidriera(M, LX - 1.4, 2.2, zf + 1.4, {int: 1.5});
    const emo = Q.get('emo') || 'holding-right';
    const [yo] = await Promise.all([
      tu(M, {x: X, y: .15, z: Z, h: 1.55, ry: qn('ry', -.28), look: 'helado', tramos: [[0, emo]]}),
      // fila frente a la ventanilla: el local funciona
      extra(M, 'mini_male_a', {x: LX - 1.6, y: .15, z: zf + 1.6, h: 1.5, ry: Math.PI * .9, tramos: [[0, 'idle']]}),
      extra(M, 'mini_female_c', {x: LX - 2.6, y: .15, z: zf + 2.3, h: 1.5, ry: Math.PI * .8, tramos: [[0, 'idle']]}),
      extra(M, 'mini_male_b', {x: LX - 3.7, y: .15, z: zf + 2.9, h: 1.5, ry: Math.PI * .75, tramos: [[0, 'idle']]}),
      M.put('bush', {x: LX - 4.6, y: .85, z: ZL + 1.9, h: .9}), M.put('bush', {x: LX + 4.2, y: .85, z: ZL + 1.9, h: .9}),
    ]);
    caraDibujada(M, yo, Q.get('cara') || 'feliz');
    enMano(M, yo, g => PR.cucurucho(K, {parent: g, s: 1.1, gustos: [P.rosaFuerte, P.menta, '#8a5a44']}), {y: -.06});
    contraluz(M, 6, 7, -8, {color: '#fff0d0', int: 2.2});
    const cam = camaraMini(M, {pos: [qn('cx', .2), qn('cy', 1.35), qn('cz', 8.2)], mira: [qn('mx', -.4), qn('my', 3.3), ZL], foco: [X, 1.1, Z], fov: qn('fov', 38), apertura: qn('ap', .0017), maxblur: .01});
    return {dur: 4, camara: cam} }
  // ---------- invierno: vacío, nieve, TÚ sentada en un cajón ----------
  nieve(K, {centro: [0, 0, -2], area: [18, 9, 7], n: 900, tam: .05});
  K.rb(80, .08, 7, '#f6f9fc', 0, .17, 1.5, {cast: false, rad: .03});              // vereda nevada
  K.rb(9.6, .14, 1.4, '#ffffff', LX, 4.38, zf + 1.1, {rad: .06});                 // nieve sobre el toldo
  K.rb(80, .1, 40, '#eef3f9', 0, .14, -16, {cast: false});                       // campo nevado hasta el horizonte
  for (const x of [LX - 4.6, LX + 3.6]) K.cy(.52, .1, '#ffffff', x, 1.03, zf + 2.6);
  
  const emo = Q.get('emo') || 'emote-no';
  const [yo] = await Promise.all([
    tu(M, {x: X, y: emo === 'sit' ? ySentado(.55) + .17 : .2, z: Z, h: 1.55, ry: qn('ry', -.35), look: 'helado', tramos: [[0, emo]]}),
    M.put('bush', {x: LX - 4.6, y: .85, z: ZL + 1.9, h: .9, tint: '#c9d6e6'}), M.put('bush', {x: LX + 4.2, y: .85, z: ZL + 1.9, h: .9, tint: '#c9d6e6'}),
  ]);
  caraDibujada(M, yo, Q.get('cara') || 'triste');
  if (emo === 'sit') { PR.cajon(K, {x: X, y: .2, z: Z - .12, w: 1, h: .52, d: .6, color: '#c98d5a'}); K.rb(1.02, .06, .62, '#ffffff', X, .75, Z - .12, {rad: .03}) }
  // cartel de alquiler en la vidriera = el negocio no vende
  PR.cartelAlquiler(K, {x: LX - 1.4, y: 2.1, z: zf + .9});
  enMano(M, yo, g => PR.cucurucho(K, {parent: g, s: 1.1, gustos: ['#d8e2f0']}), {y: -.06});
  contraluz(M, 6, 7, -8, {color: '#a9c8ff', int: 2.4});
  const cam = camaraMini(M, {pos: [qn('cx', .2), qn('cy', 1.35), qn('cz', 8.2)], mira: [qn('mx', -.4), qn('my', 3.3), ZL], foco: [X, .9, Z], fov: qn('fov', 38), apertura: qn('ap', .0017), maxblur: .01});
  return {dur: 4, camara: cam} }

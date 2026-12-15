// Avatar del canal (cuadrado, se recorta en círculo): TÚ feliz delante de un localcito-diorama sobre una base redonda,
// con fondo liso azul de marca (el dorado se comía la remera amarilla). node marca/miniatura.js avatar   (usa ?W=1600&H=1600)
import {local, carteles, interiores} from '../lib/locales.js';
import {luz, contraluz} from '../lib/luces.js';
import {kit, P} from '../lib/kit.js';
import {tu} from '../lib/tu.js';
import * as PR from '../lib/props.js';
import {Q, qn, camaraMini, caraDibujada, enMano} from './mini_comun.js';
export {opciones} from './mini_comun.js';

// cartel de techo genérico del canal: una moneda dorada con $ (sirve para cualquier rubro)
function moneda(M, g) { const K = kit(M), p = {parent: g};
  const canto = K.cy(1.05, .32, K.mat('#e09a1c', {m: .55, r: .35}), 0, .55, 0, {...p, rx: Math.PI / 2, seg: 48});
  K.cy(.92, .34, K.mat('#F5B83D', {m: .45, r: .3}), 0, .55, 0, {...p, rx: Math.PI / 2, seg: 48});
  const tx = K.tex(256, 256, (c, w) => { c.clearRect(0, 0, w, w); c.font = '900 200px Nunito, Arial Black, sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineWidth = 18; c.strokeStyle = '#b8720f'; c.strokeText('$', w / 2, w / 2 + 12); c.fillStyle = '#fff3c4'; c.fillText('$', w / 2, w / 2 + 12) }, 'moneda$');
  for (const s of [1, -1]) K.panel(1.5, 1.5, tx, 0, .55, s * .18, {...p, ry: s < 0 ? Math.PI : 0, alpha: true, ei: .25});
  K.cy(.1, .6, '#1F2433', 0, -.35, 0, p) }

export default async function (M) {
  const K = kit(M);
  luz(M, 'manana', {centro: [0, 0, 0], radio: 6});
  // fondo liso de marca (el "cielo" y la niebla del mismo color)
  const fondo = Q.get('fondo') || '#4A9FE3';
  M.skyU.a.value.set(fondo); M.skyU.b.value.set(fondo); M.S.fog.color.set(fondo); M.S.fog.near = 60; M.S.fog.far = 90;
  M.R.toneMappingExposure = 1.0;
  // base-diorama: disco crema con canto tinta
  K.cy(2.45, .5, '#1F2433', 0, -.25, 0, {seg: 64}); K.cy(2.38, .08, '#fff6ef', 0, .04, 0, {seg: 64});
  K.cy(2.3, .02, '#ffe3bd', 0, .09, 0, {seg: 64});
  // localcito: el generador de locales a escala 0,32 (ancho 9 → 2,9 m)
  const L = local(M, {x: qn('lx', .05), z: -1.0, cartel: Q.get('cartel') === 'cono' ? carteles.cucurucho : moneda, interior: interiores.heladeria, color: '#ff8fb0', toldo: ['#ff3d5e', '#fff8f0']});
  L.G.scale.setScalar(.34); L.G.position.y = .08;
  L.G.traverse(l => { if (l.isPointLight) { l.intensity = 1.2; l.distance = 3 } });
  PR.planta(K, {x: 1.75, y: .08, z: -.7, tipo: 'alta', h: 1.1, maceta: '#2fc0b0'});
  const yo = await tu(M, {x: qn('x', .05), y: .1, z: qn('z', 1.2), h: qn('h', 1.75), ry: qn('ry', -.12), look: 'casa', tramos: [[0, Q.get('emo') || 'emote-yes']]});
  caraDibujada(M, yo, Q.get('cara') || 'feliz');
  contraluz(M, 4, 6, -5, {color: '#fff3d6', int: 2.2});
  const cam = camaraMini(M, {pos: [qn('cx', .1), qn('cy', 1.9), qn('cz', 6.1)], mira: [qn('mx', .05), qn('my', 1.6), 0], foco: [.55, 1.1, .9], fov: qn('fov', 34), apertura: qn('ap', .0012), maxblur: .006});
  return {dur: 2, camara: cam} }

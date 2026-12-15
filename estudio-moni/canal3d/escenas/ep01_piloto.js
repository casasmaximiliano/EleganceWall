// EP01 piloto (primeros 56 s): una toma por "?toma=" (cada una arranca en t=0 local). La edición y el HUD van aparte
// (piloto/edl.json, escenas/ep01_piloto_hud.js, render_piloto.js). Sin HUD acá: el HUD se superpone después con alfa.
import {calle} from '../lib/calle.js';
import {local, carteles, interiores} from '../lib/locales.js';
import {setHeladeria} from '../lib/sets_comida.js';
import {tu, extra, ELENCO} from '../lib/tu.js';
import {luz} from '../lib/luces.js';
import {nieve} from '../lib/particulas.js';
import {kit} from '../lib/kit.js';
import {ease, lerp} from '../motor.js';

const TOMA = new URLSearchParams(location.search).get('toma') || 'A';
const u01 = (t, a, b) => Math.min(1, Math.max(0, (t - a) / (b - a)));
const eo = x => 1 - Math.pow(1 - x, 3);
const rebote = x => { if (x >= 1) return 1; const n = 7.5625, d = 2.75; if (x < 1 / d) return n * x * x; if (x < 2 / d) return n * (x -= 1.5 / d) * x + .75; if (x < 2.5 / d) return n * (x -= 2.25 / d) * x + .9375; return n * (x -= 2.625 / d) * x + .984375 };

// "piezas que caen en su lugar": todo lo agregado al escenario después de 'desde' (salvo piso/paredes grandes) cae con rebote escalonado
function armarCaida(M, desde, {hasta, t0 = 0, en = 1.5, alto = 3.2, dur = .55} = {}) {
  const b = new M.THREE.Box3(), v = new M.THREE.Vector3(), objs = [];
  const juntar = (o, prof) => { if (o.isLight) return; b.setFromObject(o, true); if (b.isEmpty()) return; b.getSize(v);
    if (Math.max(v.x, v.z) < 4.5 && v.y < 3.5) objs.push(o); else if (prof < 3) o.children.slice().forEach(c => juntar(c, prof + 1)) };
  M.S.children.slice(desde, hasta).forEach(o => juntar(o, 0));
  // de abajo hacia arriba y de atrás hacia adelante: primero los muebles grandes, después lo chico
  objs.forEach(o => { b.setFromObject(o, true); o.userData.yb = b.min.y; o.userData.zb = b.min.z });
  objs.sort((a, c) => (a.userData.yb - c.userData.yb) * 3 + (a.userData.zb - c.userData.zb) * .3);
  const paso = en / Math.max(1, objs.length); objs.forEach((o, i) => { o.userData.y0 = o.position.y; o.userData.tc = t0 + i * paso });
  return t => objs.forEach(o => { const u = u01(t, o.userData.tc, o.userData.tc + dur); o.visible = u > 0; o.position.y = o.userData.y0 + alto * (1 - rebote(u)) });
}

async function calleBase(M, {gente = true, vacia = false} = {}) {
  await calle(M);
  local(M, {cartel: vacia ? null : carteles.cucurucho, interior: vacia ? null : interiores.heladeria, toldo: vacia ? ['#9aa3b3', '#e9ecf1'] : undefined, color: vacia ? '#d9d3cc' : undefined});
  const {put, persona} = M;
  for (const x of [-4.6, 4.2]) { M.cyl(.32, .5, '#d98b62', x, .25, -.1, {r2: .25}); M.esf(.42, '#5bbf8a', x, .85, -.1); M.esf(.28, '#6fd19b', x + .18, 1.1, .05) }
  const ps = [put('delivery_van', {x: 6.5, z: 8.4, h: 2.3, ry: Math.PI / 2})];
  if (gente) ps.push(
    persona('mini_female_d', {y: .15, z: 3.2, h: 1.5, ry: Math.PI / 2, tramos: [[0, 'walk']], upd: (t, o) => o.position.x = -12 + .9 * t}),
    persona('mini_male_e', {y: .15, z: 2.2, h: 1.55, ry: -Math.PI / 2, tramos: [[0, 'walk']], upd: (t, o) => o.position.x = 10 - .85 * t}),
    persona('mini_male_b', {y: .15, z: 1.6, h: 1.5, ry: Math.PI / 2, tramos: [[0, 'walk']], upd: (t, o) => o.position.x = -15 + .8 * t}));
  await Promise.all(ps);
}
// cartel FOR RENT en la vidriera vacía
function forRent(M) { const K = kit(M); const c = document.createElement('canvas'); c.width = 512; c.height = 256; const g = c.getContext('2d');
  g.fillStyle = '#fff8ec'; g.fillRect(0, 0, 512, 256); g.strokeStyle = '#e4513f'; g.lineWidth = 18; g.strokeRect(9, 9, 494, 238);
  g.fillStyle = '#e4513f'; g.font = '900 104px Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('FOR RENT', 256, 132);
  const tx = new M.THREE.CanvasTexture(c); tx.colorSpace = M.THREE.SRGBColorSpace;
  const m = new M.THREE.Mesh(new M.THREE.PlaneGeometry(1.6, .8), new M.THREE.MeshStandardMaterial({map: tx, emissive: '#ffffff', emissiveMap: tx, emissiveIntensity: .25}));
  m.position.set(-1.6, 1.6, .2); M.S.add(m); return m }

export const TOMAS = {
  // 0:00 "You have sixty thousand dollars": de noche, la calle; TÚ sola en la vereda con la alcancía de ahorros; se encienden las luces
  async A(M) { await calleBase(M, {gente: false, vacia: true}); luz(M, 'atardecer', {radio: 20}); forRent(M);
    const yo = await tu(M, {x: 1.4, y: .15, z: 2.2, h: 1.55, ry: -.35, look: 'casa', tramos: [[0, 'idle']]});
    M.foco.set(1.4, 1, 2.2);
    return {dur: 5, camara(t) { const u = ease(u01(t, 0, 5)); M.cam.position.set(lerp(-3.5, -1.6, u), lerp(1.5, 1.9, u), lerp(9.5, 7.4, u)); M.cam.lookAt(lerp(-.4, -.2, u), lerp(2.1, 1.9, u), 1.2) }} },
  // "empty corner shop for rent": dolly-in al local vacío
  async B(M) { await calleBase(M, {vacia: true}); luz(M, 'manana', {radio: 20}); forRent(M); M.foco.set(-1.6, 1.6, .2);
    return {dur: 5, camara(t) { const u = ease(u01(t, 0, 5)); M.cam.position.set(lerp(-9, -2.2, u), lerp(5, 2.4, u), lerp(22, 9, u)); M.cam.lookAt(lerp(-.5, -1.5, u), lerp(2.6, 1.6, u), 0) }} },
  // "So you do it": el interior se arma pieza por pieza (vista sin techo, desde arriba en diagonal)
  async C(M) { const n0 = M.S.children.length; const {marcas: m} = await setHeladeria(M, {estacion: 'verano', techo: false}); luz(M, 'interior', {radio: 10});
    const n1 = M.S.children.length; await tu(M, {...m.detras, look: 'helado', tramos: [[0, 'emote-yes']]});
    const caer = armarCaida(M, n0, {hasta: n1, t0: 0, en: 1.4, dur: .4}); M.foco.set(-1, 1, -1);
    return {dur: 2.2, camara(t) { caer(t); const u = ease(u01(t, 0, 2.2)); M.cam.position.set(lerp(7, 5, u), lerp(10, 8.6, u), lerp(10, 9, u)); M.cam.lookAt(-.6, .6, -.8) }} },
  // "forty-five thousand five hundred dollars are gone": plano general del interior terminado, leve órbita
  async D(M) { const {marcas: m} = await setHeladeria(M, {estacion: 'verano'}); luz(M, 'interior', {radio: 10});
    await tu(M, {...m.detras, look: 'helado', tramos: [[0, 'idle']]}); M.foco.set(-2.4, 1.2, -2.2);
    return {dur: 4.2, camara(t) { const u = ease(u01(t, 0, 4.2)); const a = lerp(-.25, .1, u); M.cam.position.set(-1 + Math.sin(a) * 9.5, 2.4, -1 + Math.cos(a) * 9.5); M.cam.lookAt(-1.2, 1.25, -1.6) }} },
  // "And that's not the scary part": primer plano de TÚ (empuje lento)
  async E(M) { const {marcas: m} = await setHeladeria(M, {estacion: 'verano'}); luz(M, 'interior', {radio: 10});
    await tu(M, {x: 1.35, y: .2, z: -2.2, ry: -.15, look: 'helado', tramos: [[0, 'emote-no']]}); M.foco.set(1.35, 1.45, -2.2);
    return {dur: 2.2, camara(t) { const u = ease(u01(t, 0, 2.2)); M.cam.position.set(lerp(2.0, 1.8, u), 1.6, lerp(1.4, .8, u)); M.cam.lookAt(1.35, 1.35, -2.2) }} },
  // montaje de 3 insertos de 2 s: #1 lector de tarjetas, #2 vitrina, #3 vidriera con nieve (invierno)
  async F1(M) { const {marcas: m} = await setHeladeria(M, {estacion: 'verano'}); luz(M, 'interior', {radio: 10});
    await extra(M, 'mini_female_c', {...m.cliente, tramos: [[0, 'interact-right']]}); M.foco.set(.85, 1, -1.15);
    return {dur: 2.1, camara(t) { const u = ease(u01(t, 0, 2.1)); M.cam.position.set(lerp(1.9, 1.6, u), 1.55, lerp(.4, .1, u)); M.cam.lookAt(.8, 1.0, -1.15) }} },
  async F2(M) { await setHeladeria(M, {estacion: 'verano'}); luz(M, 'interior', {radio: 10}); M.foco.set(-2.2, 1.05, -1.3);
    return {dur: 2.1, camara(t) { const u = ease(u01(t, 0, 2.1)); M.cam.position.set(lerp(-3.4, -1.2, u), 1.75, .2); M.cam.lookAt(-2.2, 1.0, -1.3) }} },
  async F3(M) { await calleBase(M, {gente: false}); luz(M, 'lluvia', {radio: 20}); nieve(kit(M), {centro: [-1, 4, 5], area: [18, 9, 12], n: 3500, tam: .045, vel: .6}); M.box(30, .04, 5, '#f4f6f9', 0, .17, 3.2, {cast: false}); M.foco.set(-1.5, 1.5, .2);
    return {dur: 2.1, camara(t) { const u = ease(u01(t, 0, 2.1)); M.cam.position.set(lerp(-5, -3.6, u), 2.6, lerp(15, 13, u)); M.cam.lookAt(-1, 2.6, 0) }} },
  // "every real dollar of your first year": grúa que sube sobre el barrio
  async G(M) { await calleBase(M); luz(M, 'mediodia', {radio: 22}); await tu(M, {x: 1.2, y: .15, z: .9, h: 1.55, ry: .25, look: 'helado', tramos: [[0, 'emote-yes']]}); M.foco.set(.5, 1.5, 0);
    return {dur: 3.3, camara(t) { const u = ease(u01(t, 0, 3.3)); M.cam.position.set(lerp(1.5, -4, u), lerp(1.8, 16, u), lerp(8, 24, u)); M.cam.lookAt(lerp(1, 0, u), lerp(1.4, 0, u), lerp(.5, -2, u)) }} },
  // tarjeta de nivel: la calle nublada de abril, órbita lenta (el HUD tapa casi todo)
  async H(M) { await calleBase(M, {vacia: true}); luz(M, 'lluvia', {radio: 22}); forRent(M); M.foco.set(0, 2, 0);
    return {dur: 2.4, camara(t) { const a = .5 - t * .08; M.cam.position.set(Math.sin(a) * 18, 7, Math.cos(a) * 18); M.cam.lookAt(0, 1.5, 0) }} },
  // "It's April. You sign a lease": TÚ y la dueña frente al local vacío
  async I(M) { await calleBase(M, {vacia: true}); luz(M, 'lluvia', {radio: 20}); forRent(M);
    await Promise.all([tu(M, {x: .9, y: .15, z: 1.6, h: 1.55, ry: -.9, look: 'casa', tramos: [[0, 'idle'], [3.2, 'emote-yes']]}),
      extra(M, ELENCO.franquicia, {x: -.5, y: .15, z: 1.7, h: 1.6, ry: .9, tramos: [[0, 'interact-right'], [2.5, 'idle']]})]);
    M.foco.set(.2, 1.1, 1.6);
    return {dur: 6.4, camara(t) { const u = ease(u01(t, 0, 6.4)); M.cam.position.set(lerp(3.6, 2.6, u), 1.55, lerp(7.4, 5.6, u)); M.cam.lookAt(.2, 1.15, 1.4) }} },
  // depósito + primer mes: interior vacío, frío, paneo lateral
  async J(M) { const n0 = M.S.children.length; await setHeladeria(M, {estacion: 'invierno'}); luz(M, 'interiorFrio', {radio: 10}); M.foco.set(0, 1.2, -1.5);
    const vacio = armarCaida(M, n0, {t0: 1e6}); vacio(0);
    return {dur: 5.5, camara(t) { const u = ease(u01(t, 0, 5.5)); M.cam.position.set(lerp(4.5, -3.5, u), 2.1, 5.4); M.cam.lookAt(lerp(2.5, -2, u), 1.3, -1.5) }} },
  // build-out $18,000: corte sin techo, desde arriba, la obra cae en su lugar
  async K(M) { const n0 = M.S.children.length; const {marcas: m} = await setHeladeria(M, {estacion: 'verano', techo: false}); luz(M, 'interior', {radio: 10});
    await tu(M, {...m.puerta, x: m.puerta.x - .9, y: 0, look: 'casa', ry: -Math.PI / 2, tramos: [[0, 'idle']]});
    const caer = armarCaida(M, n0, {t0: 1.0, en: 6.5, dur: .5}); M.foco.set(-.5, .8, -1);
    return {dur: 8.9, camara(t) { caer(t); const a = .55 - t * .05; M.cam.position.set(-1 + Math.sin(a) * 12, 11, -1 + Math.cos(a) * 12); M.cam.lookAt(-1, .3, -1) }} },
  // vitrina usada de 12 gustos: inserto con dolly
  async L(M) { await setHeladeria(M, {estacion: 'verano'}); luz(M, 'interior', {radio: 10}); M.foco.set(-2.2, 1.05, -1.3);
    return {dur: 6.3, camara(t) { const u = ease(u01(t, 0, 6.3)); M.cam.position.set(lerp(-.4, -1.6, u), lerp(2.6, 2.0, u), lerp(2.6, 1.1, u)); M.cam.lookAt(-2.2, 1.0, -1.3) }} },
};

export default async function (M) { const f = TOMAS[TOMA]; if (!f) throw new Error('toma? ' + TOMA); return f(M) }

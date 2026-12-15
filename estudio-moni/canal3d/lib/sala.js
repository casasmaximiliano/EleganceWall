// Cascarón de interiores tipo "casa de muñecas": piso, pared de fondo y laterales (con ventanas y puertas),
// zócalo, guarda, moldura y techo opcional. El frente queda abierto para la cámara.
// Uso: const s = sala(K, {w: 12, d: 8, piso: SUP.damero(K), pared: P.rosa, ventanas: [{lado: 'izq', x: 0, y: 1.1, w: 2, h: 1.6}]})
//      s.en('fondo', x, y) → grupo pegado a esa pared mirando hacia adentro (para cuadros, repisas, menús).
import {P} from './kit.js';

// caja con UV en metros (la textura se repite cada `tile` m, sin estirarse)
export function boxUV(THREE, w, h, d, tile = 1) {
  const g = new THREE.BoxGeometry(w, h, d), p = g.attributes.position, n = g.attributes.normal, uv = g.attributes.uv;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), ax = Math.abs(n.getX(i)), ay = Math.abs(n.getY(i));
    if (ay > .5) uv.setXY(i, x / tile, z / tile); else if (ax > .5) uv.setXY(i, z / tile, y / tile); else uv.setXY(i, x / tile, y / tile) }
  return g }
function bloque(K, w, h, d, mat, x, y, z, parent, o = {}) { const m = new K.THREE.Mesh(boxUV(K.THREE, w, h, d, o.tile ?? 1), mat); m.position.set(x, y, z); m.castShadow = o.cast ?? true; m.receiveShadow = true; parent.add(m); return m }
// textura → material con UV en metros: el canvas representa `tile` metros
const matSup = (K, sup, color = '#ffffff', o = {}) => sup ? K.mat(color, {map: sup, r: o.r ?? .8}) : K.mat(color, {r: o.r ?? .85});

// pared con huecos (ventanas/puertas) en coordenadas locales: x a lo largo, y arriba. Devuelve el grupo
function paredHuecos(K, L, H, esp, huecos, mat, parent, tile, cast) {
  const xs = [-L / 2, L / 2]; huecos.forEach(h => xs.push(h.x - h.w / 2, h.x + h.w / 2)); xs.sort((a, b) => a - b);
  for (let i = 0; i < xs.length - 1; i++) { const a = xs[i], b = xs[i + 1]; if (b - a < 1e-3) continue; const mx = (a + b) / 2;
    const hu = huecos.find(h => mx > h.x - h.w / 2 && mx < h.x + h.w / 2);
    if (!hu) bloque(K, b - a, H, esp, mat, mx, H / 2, 0, parent, {tile, cast});
    else { if (hu.y > 0) bloque(K, b - a, hu.y, esp, mat, mx, hu.y / 2, 0, parent, {tile, cast}); const top = hu.y + hu.h; if (top < H) bloque(K, b - a, H - top, esp, mat, mx, (H + top) / 2, 0, parent, {tile, cast}) } } }

export function sala(K, o = {}) {
  const {THREE} = K; const w = o.w ?? 12, d = o.d ?? 8, h = o.h ?? 3.8, esp = .2;
  const G = K.grupo(o.x ?? 0, 0, o.z ?? 0, {ry: o.ry, parent: o.parent});
  const mPared = matSup(K, o.paredTex, o.paredTex ? '#ffffff' : (o.pared ?? P.crema), {r: .9});
  const mPiso = matSup(K, o.piso, o.piso ? '#ffffff' : (o.pisoColor ?? P.maderaClara), {r: o.pisoR ?? .6});
  // piso (con espesor, tipo maqueta)
  bloque(K, w + esp * 2, .3, d + esp, mPiso, 0, -.15, esp / 2 - esp / 2, G, {tile: o.pisoTile ?? 1, cast: false});
  if (o.base !== false) bloque(K, w + esp * 2 + .02, .22, d + esp + .02, K.mat(o.baseColor ?? '#e9dccb'), 0, -.42, 0, G, {cast: false});
  const vent = o.ventanas ?? [], puertas = o.puertas ?? [];
  // en las paredes laterales, x = coordenada z del mundo (positivo = hacia la cámara)
  const lx = (lado, x) => lado === 'izq' ? -x : x;
  const huecos = lado => [...vent.filter(v => v.lado === lado), ...puertas.filter(p => p.lado === lado).map(p => ({...p, y: 0}))].map(v => ({...v, x: lx(lado, v.x)}));
  // grupos por pared: origen en la cara interior, mirando hacia adentro (+z local)
  const P3 = {
    fondo: K.grupo(0, 0, -d / 2, {parent: G}),
    izq: K.grupo(-w / 2, 0, 0, {parent: G, ry: Math.PI / 2}),
    der: K.grupo(w / 2, 0, 0, {parent: G, ry: -Math.PI / 2}),
  };
  const largo = {fondo: w, izq: d, der: d};
  const lados = o.lados ?? ['fondo', 'izq', 'der'];
  for (const lado of lados) { const g = K.grupo(0, 0, -esp / 2, {parent: P3[lado]}); const L = largo[lado] + (lado === 'fondo' ? esp * 2 : 0);
    paredHuecos(K, L, h, esp, huecos(lado), mPared, g, o.paredTile ?? 1, o.sombras?.[lado] ?? true) }
  // zócalo (revestimiento bajo), guarda y moldura
  const zh = o.zocaloH ?? 1.1;
  for (const lado of lados) { const L = largo[lado], g = P3[lado], hs = huecos(lado).filter(v => v.y < zh);
    if (o.zocalo !== false) { const mZ = matSup(K, o.zocaloTex, o.zocaloTex ? '#ffffff' : (o.zocalo ?? P.blanco), {r: .5});
      paredHuecos(K, L, zh, .04, hs, mZ, K.grupo(0, 0, .02, {parent: g}), o.zocaloTile ?? .5, false);
      paredHuecos(K, L, .06, .07, hs.filter(v => v.y + v.h > zh).map(v => ({...v, y: 0})), K.mat(o.guarda ?? P.blanco, {r: .5}), K.grupo(0, zh, .035, {parent: g}), 1, false) }
    paredHuecos(K, L, .12, .05, hs.filter(v => v.y < .12).map(v => ({...v, y: 0})), K.mat(o.rodapie ?? P.maderaOsc), K.grupo(0, 0, .045, {parent: g}), 1, false);
    if (o.moldura !== false) K.rb(L, .12, .1, o.molduraColor ?? P.blanco, 0, h - .06, .05, {parent: g, cast: false}) }
  // ventanas y puertas (marco + vidrio luminoso + alféizar)
  const mVidrio = K.mats_ventana ??= K.mat('#e9f6ff', {e: '#e6f4ff', ei: .75, r: .15, op: .92});
  for (const v of vent) { const g = K.grupo(lx(v.lado, v.x), v.y, 0, {parent: P3[v.lado]}); const mc = v.marco ?? P.blanco;
    K.bx(v.w, v.h, .04, mVidrio, 0, v.h / 2, -esp / 2, {parent: g, cast: false});
    for (const s of [-1, 1]) { K.rb(.1, v.h + .1, .26, mc, s * v.w / 2, v.h / 2, -esp / 2, {parent: g}); K.rb(v.w + .1, .1, .26, mc, 0, v.h / 2 + s * v.h / 2, -esp / 2, {parent: g}) }
    if (v.cruz !== false) { K.rb(.06, v.h, .08, mc, 0, v.h / 2, -esp / 2, {parent: g}); K.rb(v.w, .06, .08, mc, 0, v.h / 2, -esp / 2, {parent: g}) }
    K.rb(v.w + .3, .06, .3, mc, 0, -.03, .05, {parent: g});
    if (v.cortina) for (const s of [-1, 1]) K.rb(.28, v.h + .2, .06, v.cortina, s * (v.w / 2 + .05), v.h / 2 + .05, .1, {parent: g, rad: .03}) }
  for (const p of puertas) { const g = K.grupo(lx(p.lado, p.x), 0, 0, {parent: P3[p.lado]}); const mc = p.marco ?? P.blanco;
    for (const s of [-1, 1]) K.rb(.12, p.h + .06, .28, mc, s * p.w / 2, p.h / 2, -esp / 2, {parent: g}); K.rb(p.w + .12, .12, .28, mc, 0, p.h, -esp / 2, {parent: g});
    if (p.hoja !== false) { K.rb(p.w - .06, p.h - .04, .06, p.color ?? P.madera, 0, p.h / 2, -esp / 2 - .04, {parent: g});
      if (p.vidrio !== false) K.bx(p.w * .55, p.h * .35, .07, mVidrio, 0, p.h * .68, -esp / 2 - .04, {parent: g, cast: false});
      K.sp(.05, P.dorado, p.w * .35, p.h * .47, -esp / 2 + .01, {parent: g, m: .7, r: .3}) } }
  // techo (no proyecta sombra: el sol "entra" como en una maqueta)
  if (o.techo) bloque(K, w + esp * 2, .2, d + esp, K.mat(o.techoColor ?? '#fbf7f2', {e: o.techoColor ?? '#fff3e6', ei: .45}), 0, h + .1, 0, G, {cast: false});
  // grupo pegado a una pared: x a lo largo, y altura; mira hacia adentro
  const en = (lado, x = 0, y = 0, sep = .0) => K.grupo(lx(lado, x), y, sep + .05, {parent: P3[lado]});
  return {G, w, d, h, en, paredes: P3, piso: 0} }

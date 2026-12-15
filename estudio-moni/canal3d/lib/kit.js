// Kit base de los sets: primitivas con geometría/material en caché (bordes redondeados = look de juguete),
// texturas de canvas, grupos y un "tick" por cuadro para partículas y animaciones de props.
// Uso: const K = kit(M); K.rb(1, .5, 1, '#f4b9c6', 0, .25, 0, {parent: g});
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';

// Paleta de sets: pastel pero saturada
export const P = {
  crema: '#fff6ef', blanco: '#fbfaf7', rosa: '#f4a7b9', rosaFuerte: '#ef6f8e', menta: '#8fdcc0', verde: '#3fb27f', verdeOsc: '#2f7d5b',
  manteca: '#ffd66b', dorado: '#f5b83d', naranja: '#ff9f5a', coral: '#ff7b6b', rojo: '#e8505f', cielo: '#7cc4f0', azul: '#4f8fe0',
  azulOsc: '#2d4f8a', lila: '#c7a4e8', violeta: '#8b6fd6', madera: '#c98d5a', maderaOsc: '#8a5a44', maderaClara: '#e2b98a',
  tinta: '#2b2f3d', gris: '#9aa3b2', grisOsc: '#5b6475', grisClaro: '#dfe3ea', acero: '#c3cad4', negro: '#24262e', carton: '#d6a463',
  piel: '#f2c7a0', billete: '#7fc79a', billeteOsc: '#3f8f62',
};

export function kit(M) {
  if (M._kit) return M._kit;
  const {THREE, S} = M;
  const G = {}, MT = {}, TX = {};
  const geo = (k, f) => G[k] ??= f();
  // material en caché por clave; o.e = emisivo, o.ei = intensidad, o.op = opacidad, o.map = textura
  function mat(c, o = {}) {
    if (c && c.isMaterial) return c;
    const k = [c, o.r, o.m, o.e, o.ei, o.op, o.map?.uuid, o.side, o.phys, o.flat].join('|');
    return MT[k] ??= (() => {
      const p = {color: c ?? '#ffffff', roughness: o.r ?? .75, metalness: o.m ?? 0};
      if (o.e) { p.emissive = new THREE.Color(o.e); p.emissiveIntensity = o.ei ?? 1 }
      if (o.map) { p.map = o.map; if (o.e === undefined && o.emap) { p.emissiveMap = o.map } }
      if (o.op !== undefined) { p.transparent = true; p.opacity = o.op; p.depthWrite = o.op > .6 }
      if (o.side) p.side = o.side;
      if (o.flat) p.flatShading = true;
      return o.phys ? new THREE.MeshPhysicalMaterial({...p, ...o.phys}) : new THREE.MeshStandardMaterial(p) })() }
  // material con textura de pantalla/cartel (se ve aunque haya poca luz)
  function matTex(tex, o = {}) { return MT['tex|' + tex.uuid + '|' + (o.ei ?? .35) + (o.r ?? .6)] ??= new THREE.MeshStandardMaterial({map: tex, emissive: '#ffffff', emissiveMap: tex, emissiveIntensity: o.ei ?? .35, roughness: o.r ?? .6, transparent: !!o.alpha, alphaTest: o.alpha ? .5 : 0}) }

  // vidrio legible: sin brillo especular (el reflejo HDR del sol lo volvía lechoso y tapaba lo de atrás)
  function vidrio(op = .14, color = '#e3f4ff') { return MT['vid' + op + color] ??= new THREE.MeshBasicMaterial({color, transparent: true, opacity: op, depthWrite: false}) }
  function place(m, x, y, z, o) {
    m.position.set(x, y, z);
    if (o.rx) m.rotation.x = o.rx; if (o.ry) m.rotation.y = o.ry; if (o.rz) m.rotation.z = o.rz;
    if (o.s) typeof o.s === 'number' ? m.scale.setScalar(o.s) : m.scale.set(...o.s);
    m.castShadow = o.cast ?? true; m.receiveShadow = o.recv ?? true;
    (o.parent || S).add(m); return m }
  const mk = (g, c, o) => new THREE.Mesh(g, Array.isArray(c) ? c.map(cc => mat(cc, o)) : mat(c, o));
  const r3 = v => Math.round(v * 1000) / 1000;
  // caja redondeada (centro en x,y,z). o.rad = radio del borde
  function rb(w, h, d, c, x = 0, y = 0, z = 0, o = {}) {
    const rad = Math.min(o.rad ?? .06, w / 2.05, h / 2.05, d / 2.05);
    return place(mk(geo(`rb${r3(w)},${r3(h)},${r3(d)},${r3(rad)}`, () => new RoundedBoxGeometry(w, h, d, 2, rad)), c, o), x, y, z, o) }
  function bx(w, h, d, c, x = 0, y = 0, z = 0, o = {}) { return place(mk(geo(`bx${r3(w)},${r3(h)},${r3(d)}`, () => new THREE.BoxGeometry(w, h, d)), c, o), x, y, z, o) }
  function cy(r, h, c, x = 0, y = 0, z = 0, o = {}) { const r2 = o.r2 ?? r, seg = o.seg ?? 20;
    return place(mk(geo(`cy${r3(r)},${r3(r2)},${r3(h)},${seg},${o.open}`, () => new THREE.CylinderGeometry(r2, r, h, seg, 1, !!o.open)), c, o), x, y, z, o) }
  function sp(r, c, x = 0, y = 0, z = 0, o = {}) { return place(mk(geo(`sp${r3(r)},${o.seg ?? 20}`, () => new THREE.SphereGeometry(r, o.seg ?? 20, Math.max(8, (o.seg ?? 20) * .6 | 0))), c, o), x, y, z, o) }
  function to(R, r, c, x = 0, y = 0, z = 0, o = {}) { return place(mk(geo(`to${r3(R)},${r3(r)},${o.arc ?? 6.2832}`, () => new THREE.TorusGeometry(R, r, 10, 28, o.arc ?? Math.PI * 2)), c, o), x, y, z, o) }
  function co(r, h, c, x = 0, y = 0, z = 0, o = {}) { return place(mk(geo(`co${r3(r)},${r3(h)},${o.seg ?? 16}`, () => new THREE.ConeGeometry(r, h, o.seg ?? 16)), c, o), x, y, z, o) }
  // plano (mira a +z); c puede ser color o material
  function pl(w, h, c, x = 0, y = 0, z = 0, o = {}) { return place(mk(geo(`pl${r3(w)},${r3(h)}`, () => new THREE.PlaneGeometry(w, h)), c, o), x, y, z, {cast: false, ...o}) }
  // cartel/pantalla con textura de canvas
  function panel(w, h, tex, x, y, z, o = {}) { const m = new THREE.Mesh(geo(`pl${r3(w)},${r3(h)}`, () => new THREE.PlaneGeometry(w, h)), matTex(tex, o)); return place(m, x, y, z, {cast: false, ...o}) }
  function grupo(x = 0, y = 0, z = 0, o = {}) { const g = new THREE.Group(); g.position.set(x, y, z); if (o.ry) g.rotation.y = o.ry; if (o.rx) g.rotation.x = o.rx; if (o.rz) g.rotation.z = o.rz; if (o.s) g.scale.setScalar(o.s); (o.parent || S).add(g); return g }

  // textura de canvas: dibujar(ctx, w, h). clave opcional para cachear
  function tex(w, h, dibujar, clave = null, rep = null) {
    const k = clave && clave + '|' + (rep || '');
    if (k && TX[k]) return TX[k];
    const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const ctx = cv.getContext('2d');
    dibujar(ctx, w, h);
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]) }
    if (k) TX[k] = t; return t }

  // tick por cuadro: envolvemos M.render una sola vez (no tocamos motor.js)
  const ticks = [];
  const render0 = M.render; M.render = t => { for (const f of ticks) f(t); render0(t) };
  const tick = f => { ticks.push(f); return f };
  // luces registradas para que los presets de noche las prendan
  const luces = [];

  return (M._kit = {THREE, M, S, P, mat, matTex, vidrio, rb, bx, cy, sp, to, co, pl, panel, grupo, tex, tick, luces}) }

// generador pseudoaleatorio determinista
export function rnd(seed = 1) { let s = seed >>> 0 || 1; return () => { s ^= s << 13; s ^= s >>> 17; s ^= s << 5; return ((s >>> 0) % 100000) / 100000 } }

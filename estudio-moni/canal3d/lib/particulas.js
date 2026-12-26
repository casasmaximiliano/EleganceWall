// Partículas deterministas en t (mismo t = mismo cuadro, sirve para render en paralelo):
// nieve, lluvia, confeti, lluvia de billetes, espuma, burbujas, vapor, chorro de agua.
// Uso: nieve(K, {centro: [0, 0, 4], area: [30, 10, 20], n: 900})  ·  confeti(K, {centro: [0, 3, 0], t0: 2})
import {P, rnd} from './kit.js';
import {T} from './iconos.js';

function inst(K, geo, mat, n, o = {}) { const m = new K.THREE.InstancedMesh(geo, mat, n); m.castShadow = o.cast ?? false; m.receiveShadow = false; m.frustumCulled = false; (o.parent || K.S).add(m); return m }

// nieve: copos que caen con vaivén
export function nieve(K, {centro = [0, 0, 0], area = [30, 12, 20], n = 900, vel = .9, tam = .045, zMax = Infinity, parent} = {}) {
  const {THREE} = K, o = new THREE.Object3D(), r = rnd(21), d = [];
  for (let i = 0; i < n; i++) d.push([r() - .5, r(), r() - .5, r() * 6.28, .7 + r() * .6]);
  const m = inst(K, new THREE.IcosahedronGeometry(tam, 0), K.mat('#ffffff', {e: '#ffffff', ei: .4, r: 1}), n, {parent});
  K.tick(t => { d.forEach(([x, y, z, f, s], i) => { const yy = ((y * area[1] - t * vel * s) % area[1] + area[1]) % area[1];
    o.position.set(centro[0] + x * area[0] + Math.sin(t * .8 + f) * .3, centro[1] + yy, centro[2] + z * area[2] + Math.cos(t * .6 + f) * .2); o.scale.setScalar(centro[2] + z * area[2] > zMax ? 0 : s); o.updateMatrix(); m.setMatrixAt(i, o.matrix) }); m.instanceMatrix.needsUpdate = true });
  return m }

// lluvia: gotas alargadas inclinadas
export function lluvia(K, {centro = [0, 0, 0], area = [30, 12, 20], n = 1400, vel = 14, viento = .12, parent} = {}) {
  const {THREE} = K, o = new THREE.Object3D(), r = rnd(33), d = [];
  for (let i = 0; i < n; i++) d.push([r() - .5, r(), r() - .5, .8 + r() * .4]);
  const m = inst(K, new THREE.BoxGeometry(.012, .38, .012), new THREE.MeshBasicMaterial({color: '#dbe8f7', transparent: true, opacity: .45, depthWrite: false}), n, {parent});
  o.rotation.z = viento;
  K.tick(t => { d.forEach(([x, y, z, s], i) => { const yy = ((y * area[1] - t * vel * s) % area[1] + area[1]) % area[1];
    o.position.set(centro[0] + x * area[0] - yy * viento, centro[1] + yy, centro[2] + z * area[2]); o.updateMatrix(); m.setMatrixAt(i, o.matrix) }); m.instanceMatrix.needsUpdate = true });
  return m }
// salpicaduras en el piso con lluvia (anillos que se expanden)
export function salpicaduras(K, {centro = [0, .02, 0], area = [10, 6], n = 60} = {}) {
  const {THREE} = K, o = new THREE.Object3D(), r = rnd(5), d = []; for (let i = 0; i < n; i++) d.push([r() - .5, r() - .5, r()]);
  const m = inst(K, new THREE.RingGeometry(.06, .09, 16).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({color: '#e6f0ff', transparent: true, opacity: .5, depthWrite: false}), n);
  K.tick(t => { d.forEach(([x, z, f], i) => { const u = (t * 1.6 + f) % 1; o.position.set(centro[0] + x * area[0], centro[1], centro[2] + z * area[1]); o.scale.setScalar(.3 + u * 2.2 * (1 - u * .4)); o.updateMatrix(); m.setMatrixAt(i, o.matrix) }); m.instanceMatrix.needsUpdate = true });
  return m }
// charco reflejante (estático)
export function charco(K, {x = 0, z = 0, y = .02, w = 1.4, d = .8, ry = 0, parent} = {}) {
  const m = K.cy(.5, .01, K.mat('#8fa3bd', {r: .05, m: .4, op: .75}), x, y, z, {parent, ry, cast: false, seg: 28}); m.scale.set(w, 1, d); return m }

// confeti: estalla en t0 desde centro y cae girando
export function confeti(K, {centro = [0, 3, 0], t0 = 0, n = 260, radio = 3, colores = [P.rosaFuerte, P.manteca, P.menta, P.cielo, P.lila, P.coral], parent} = {}) {
  const {THREE} = K, o = new THREE.Object3D(), r = rnd(77), d = [];
  const m = inst(K, new THREE.PlaneGeometry(.07, .11), new THREE.MeshStandardMaterial({side: THREE.DoubleSide, roughness: .6}), n, {parent});
  for (let i = 0; i < n; i++) { const a = r() * 6.28, sp = r(); d.push([Math.cos(a) * sp, 1 + r() * 1.5, Math.sin(a) * sp, r() * 6.28, r() * 6.28]); m.setColorAt(i, new THREE.Color(colores[i % colores.length])) }
  K.tick(t => { const u = Math.max(0, t - t0); d.forEach(([vx, vy, vz, a, b], i) => { const sube = Math.min(u, .35);
    o.position.set(centro[0] + vx * radio * (1 - Math.exp(-u * 2.5)), centro[1] + vy * sube * 4 - Math.max(0, u - .35) * .9, centro[2] + vz * radio * (1 - Math.exp(-u * 2.5)));
    o.rotation.set(a + u * 5, b + u * 3, a * .5); o.scale.setScalar(t < t0 ? 0 : 1); o.updateMatrix(); m.setMatrixAt(i, o.matrix) }); m.instanceMatrix.needsUpdate = true });
  return m }
// lluvia de billetes (cae en loop, con flameo)
export function lluviaBilletes(K, {centro = [0, 0, 0], area = [6, 5, 4], n = 60, vel = .8, t0 = 0, parent} = {}) {
  const {THREE} = K, o = new THREE.Object3D(), r = rnd(13), d = []; for (let i = 0; i < n; i++) d.push([r() - .5, r(), r() - .5, r() * 6.28]);
  const m = inst(K, new THREE.PlaneGeometry(.32, .14), new THREE.MeshStandardMaterial({map: T.billete(K), side: THREE.DoubleSide, roughness: .7}), n, {parent, cast: true});
  K.tick(t => { const u = t - t0; d.forEach(([x, y, z, f], i) => { const yy = u < 0 ? 99 : ((y * area[1] - u * vel) % area[1] + area[1]) % area[1];
    o.position.set(centro[0] + x * area[0] + Math.sin(u * 1.3 + f) * .25, centro[1] + yy, centro[2] + z * area[2]); o.rotation.set(-1.2 + Math.sin(u * 2 + f) * .5, f, Math.sin(u * 3 + f) * .4); o.updateMatrix(); m.setMatrixAt(i, o.matrix) }); m.instanceMatrix.needsUpdate = true });
  return m }

// espuma: racimo de esferas blancas que "respiran"
export function espuma(K, {x = 0, y = 0, z = 0, w = 1.2, d = .8, n = 40, alto = .25, parent, seed = 3} = {}) {
  const g = K.grupo(x, y, z, {parent}), r = rnd(seed), bs = [];
  for (let i = 0; i < n; i++) { const s = .08 + r() * .14; const b = K.sp(s, '#ffffff', (r() - .5) * w, r() * alto, (r() - .5) * d, {parent: g, r: .35, seg: 12}); b.material = K.mat('#ffffff', {r: .35, e: '#eef6ff', ei: .15}); bs.push([b, s, r() * 6.28]) }
  K.tick(t => bs.forEach(([b, s, f]) => b.scale.setScalar(1 + Math.sin(t * 2 + f) * .08))); return g }
// burbujas que suben (lavadero, bebidas)
export function burbujas(K, {centro = [0, 0, 0], area = [3, 3, 2], n = 50, vel = .5, parent} = {}) {
  const {THREE} = K, o = new THREE.Object3D(), r = rnd(91), d = []; for (let i = 0; i < n; i++) d.push([r() - .5, r(), r() - .5, .04 + r() * .08, r() * 6.28]);
  const m = inst(K, new THREE.SphereGeometry(1, 16, 10), new THREE.MeshPhysicalMaterial({color: '#e8f6ff', roughness: .05, transmission: 0, transparent: true, opacity: .45, iridescence: 1, iridescenceIOR: 1.3, depthWrite: false}), n, {parent});
  K.tick(t => { d.forEach(([x, y, z, s, f], i) => { const yy = (y * area[1] + t * vel) % area[1]; o.position.set(centro[0] + x * area[0] + Math.sin(t + f) * .15, centro[1] + yy, centro[2] + z * area[2]); o.scale.setScalar(s); o.updateMatrix(); m.setMatrixAt(i, o.matrix) }); m.instanceMatrix.needsUpdate = true });
  return m }
// vapor (café, plancha): bocanadas que suben y se desvanecen
export function vapor(K, {x = 0, y = 0, z = 0, n = 7, alto = .9, tam = .12, parent} = {}) {
  const g = K.grupo(x, y, z, {parent}), ps = [];
  for (let i = 0; i < n; i++) { const mt = new K.THREE.MeshStandardMaterial({color: '#ffffff', transparent: true, opacity: .3, depthWrite: false, roughness: 1}); const b = new K.THREE.Mesh(new K.THREE.SphereGeometry(tam, 12, 8), mt); g.add(b); ps.push([b, i / n]) }
  K.tick(t => ps.forEach(([b, f]) => { const u = (t * .45 + f) % 1; b.position.set(Math.sin(u * 7 + f * 9) * .08, u * alto, Math.cos(u * 5 + f * 7) * .05); b.scale.setScalar(.6 + u * 1.6); b.material.opacity = .32 * Math.sin(u * Math.PI) })); return g }
// chorro de agua (manguera/hidrolavadora): de a hacia b con gotas
export function chorro(K, {desde = [0, 1, 0], hacia = [1, 0, 0], n = 40, parent} = {}) {
  const {THREE} = K, a = new THREE.Vector3(...desde), b = new THREE.Vector3(...hacia), o = new THREE.Object3D(), r = rnd(8), d = []; for (let i = 0; i < n; i++) d.push([r(), (r() - .5) * .12, (r() - .5) * .12]);
  const m = inst(K, new THREE.SphereGeometry(.025, 8, 6), new THREE.MeshStandardMaterial({color: '#cfeaff', emissive: '#bfe6ff', emissiveIntensity: .4, transparent: true, opacity: .8}), n, {parent});
  K.tick(t => { d.forEach(([f, dy, dz], i) => { const u = (t * 2.2 + f) % 1; o.position.lerpVectors(a, b, u); o.position.y += Math.sin(u * Math.PI) * .25 + dy * u; o.position.z += dz * u; o.scale.setScalar(1 + u * 1.5); o.updateMatrix(); m.setMatrixAt(i, o.matrix) }); m.instanceMatrix.needsUpdate = true });
  return m }

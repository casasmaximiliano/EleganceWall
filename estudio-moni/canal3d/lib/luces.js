// Presets de luz: ajustan sol, hemisférica, cielo, niebla, exposición y entorno.
// Uso: luz(M, 'atardecer')  ·  luz(M, 'noche', {centro: [0, 0, 0], radio: 18})  ·  luz(M, 'interior')
// Exteriores: manana, mediodia, atardecer, noche, invierno, lluvia. Interiores: interior, interiorNoche, interiorFrio.
import {kit} from './kit.js';

export const PRESETS = {
  //            sol color, int, dirección (desde dónde viene), hemi cielo/suelo/int, cielo arriba/horizonte, niebla [color, cerca, lejos], exposición, entorno, radio sombra
  manana:     {sol: ['#ffdcb0', 3.4, [-18, 13, 15]], hemi: ['#cfe6ff', '#b39a80', 1.0], cielo: ['#86c9f2', '#ffe5c8'], niebla: ['#d9e8f2', 60, 200], exp: .95, env: .35},
  mediodia:   {sol: ['#fff3e0', 4.4, [-9, 26, 11]], hemi: ['#c4e2ff', '#a89276', 1.0], cielo: ['#5fb3ee', '#d8eeff'], niebla: ['#d2e6f5', 70, 220], exp: .95, env: .35},
  atardecer:  {sol: ['#ff9f5e', 3.6, [-24, 7, 9]], hemi: ['#ffc2a0', '#6a5068', .75], cielo: ['#7d7fd6', '#ffb27a'], niebla: ['#f0b996', 50, 190], exp: 1.0, env: .3},
  noche:      {sol: ['#8fa6ff', .55, [12, 22, 10]], hemi: ['#4f5f9e', '#241f2e', .45], cielo: ['#0f1533', '#3a3f72'], niebla: ['#252b4d', 40, 160], exp: 1.05, env: .12, nocturno: true},
  invierno:   {sol: ['#eef3fa', 1.5, [-6, 30, 9]], hemi: ['#e4ecf5', '#c9cdd6', 1.35], cielo: ['#aebdcf', '#e8edf2'], niebla: ['#dfe5ec', 25, 140], exp: 1.0, env: .45, radio: 7},
  lluvia:     {sol: ['#c9d3e2', .9, [-6, 28, 8]], hemi: ['#a3b0c4', '#454b5a', 1.05], cielo: ['#6f7a8c', '#aab3bf'], niebla: ['#8f99a8', 18, 110], exp: 1.0, env: .4, radio: 7},
  interior:   {sol: ['#ffe3bf', 2.6, [-12, 16, 13]], hemi: ['#fff4e6', '#b09a86', 1.15], cielo: ['#9fd3f5', '#fff0dc'], niebla: ['#f3e7da', 80, 260], exp: 1.0, env: .5},
  interiorNoche: {sol: ['#7f8fd0', .25, [10, 20, 12]], hemi: ['#6b6a95', '#2b2430', .5], cielo: ['#141a3a', '#2b2f5a'], niebla: ['#1d2140', 80, 260], exp: 1.1, env: .2, nocturno: true},
  interiorFrio: {sol: ['#dfe8f5', 1.4, [-8, 22, 12]], hemi: ['#e8eef6', '#9aa0aa', 1.25], cielo: ['#b6c3d3', '#e4e9ef'], niebla: ['#dfe5ec', 80, 260], exp: 1.0, env: .5, radio: 6},
};

// centro/radio: dónde apuntar el sol y el tamaño de la caja de sombras (más chico = sombras más nítidas)
export function luz(M, nombre = 'mediodia', {centro = [0, 0, 0], radio = 16, sol = null, brillo = 1} = {}) {
  const K = kit(M), {THREE} = M, c = PRESETS[nombre]; if (!c) throw new Error('preset? ' + nombre);
  const [col, int, dir] = sol ?? c.sol;
  M.sol.color.set(col); M.sol.intensity = int * brillo;
  const v = new THREE.Vector3(...dir).normalize().multiplyScalar(40);
  if (!M.sol.target.parent) M.S.add(M.sol.target);
  M.sol.target.position.set(...centro); M.sol.position.set(centro[0] + v.x, centro[1] + v.y, centro[2] + v.z);
  Object.assign(M.sol.shadow.camera, {left: -radio, right: radio, top: radio, bottom: -radio, near: 1, far: 90}); M.sol.shadow.camera.updateProjectionMatrix();
  M.sol.shadow.radius = c.radio ?? 4;
  M.hemi.color.set(c.hemi[0]); M.hemi.groundColor.set(c.hemi[1]); M.hemi.intensity = c.hemi[2] * brillo;
  M.skyU.a.value.set(c.cielo[0]); M.skyU.b.value.set(c.cielo[1]);
  M.S.fog.color.set(c.niebla[0]); M.S.fog.near = c.niebla[1]; M.S.fog.far = c.niebla[2];
  M.R.toneMappingExposure = c.exp; M.S.environmentIntensity = c.env;
  // ventanas interiores (sala.js): de día luminosas, de noche azul profundo
  if (K.mats_ventana) { K.mats_ventana.color.set(c.nocturno ? '#1c2550' : '#e9f6ff'); K.mats_ventana.emissive.set(c.nocturno ? '#26306a' : (nombre === 'atardecer' ? '#ffd2a8' : '#e6f4ff')); K.mats_ventana.emissiveIntensity = c.nocturno ? .5 : .75 }
  if (c.nocturno) encenderNoche(M);
  return c }

// De noche: vidrieras y faroles brillan más, y los faroles de calle.js suman una luz real
export function encenderNoche(M, {vidrieras = 3.5, faroles = 9} = {}) {
  const K = kit(M), {THREE} = M; if (K._noche) return; K._noche = true; const vistos = new Set(), nuevos = [];
  M.S.traverse(m => { if (!m.isMesh || !m.material || Array.isArray(m.material)) return; const mt = m.material;
    if (mt.emissive && mt.emissiveIntensity > 0 && mt.emissive.getHex() !== 0 && !mt.map) { if (!vistos.has(mt)) { vistos.add(mt); mt.emissiveIntensity *= vidrieras } }
    // farol de calle.js: esfera de radio .22 emisiva
    if (m.geometry?.parameters?.radius === .22 && mt.emissive?.getHex()) nuevos.push(m) });
  for (const m of nuevos) { const l = new THREE.PointLight('#ffc977', faroles, 12, 1.5); l.position.copy(m.getWorldPosition(new THREE.Vector3())).add(new THREE.Vector3(0, -.4, 0)); M.S.add(l);
    // cono de luz suave bajo el farol
    const cono = new THREE.Mesh(new THREE.ConeGeometry(1.6, 4.2, 24, 1, true), new THREE.MeshBasicMaterial({color: '#ffd38a', transparent: true, opacity: .07, depthWrite: false, side: THREE.DoubleSide})); cono.position.copy(l.position).add(new THREE.Vector3(0, -1.9, 0)); M.S.add(cono) }
  for (const l of K.luces) l.intensity *= 1.6 }

// ventana de local a la calle encendida (para exteriores de noche): luz cálida frente a una vidriera
export function luzVidriera(M, x, y, z, {color = '#ffcf8f', int = 10, alcance = 7} = {}) { const l = new M.THREE.PointLight(color, int, alcance, 1.4); l.position.set(x, y, z); M.S.add(l); kit(M).luces.push(l); return l }
// luz de relleno/contraluz para separar personajes del fondo
export function contraluz(M, x, y, z, {color = '#bfe0ff', int = 1.2} = {}) { const l = new M.THREE.DirectionalLight(color, int); l.position.set(x, y, z); M.S.add(l); return l }

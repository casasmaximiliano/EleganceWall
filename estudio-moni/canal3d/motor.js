// Motor 3D de "You Open a Business": renderer, cielo, luces, posproceso, carga de modelos CC0 y reloj determinista.
// Uso: const M = await crearMotor({calidad: 'alta'|'media'|'borrador'}); ... M.render(t)
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {MeshoptDecoder} from 'three/addons/libs/meshopt_decoder.module.js';
import * as SkeletonUtils from 'three/addons/utils/SkeletonUtils.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {BokehPass} from 'three/addons/postprocessing/BokehPass.js';
import {GTAOPass} from 'three/addons/postprocessing/GTAOPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
export {THREE};

export const PALETA = {crema: '#fff6ef', rosa: '#f4b9c6', rojo: '#e8505f', azul: '#5aa9e6', verde: '#2fae74', dorado: '#f5b83d', tinta: '#1f2433', gris: '#5b6475'};

export async function crearMotor({calidad = 'alta', W = 1920, H = 1080, cielo = ['#7cc4f0', '#fde3c2'], niebla = '#cfe3f2'} = {}) {
  const R = new THREE.WebGLRenderer({antialias: true, preserveDrawingBuffer: true});
  R.setSize(W, H); R.setPixelRatio(1); document.body.appendChild(R.domElement);
  R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
  R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = .95; R.outputColorSpace = THREE.SRGBColorSpace;
  const S = new THREE.Scene();
  const pm = new THREE.PMREMGenerator(R); S.environment = pm.fromScene(new RoomEnvironment(), .04).texture; S.environmentIntensity = .35;

  const skyU = {a: {value: new THREE.Color(cielo[0])}, b: {value: new THREE.Color(cielo[1])}};
  const sky = new THREE.Mesh(new THREE.SphereGeometry(400, 32, 16), new THREE.ShaderMaterial({side: THREE.BackSide, depthWrite: false, fog: false, uniforms: skyU,
    vertexShader: 'varying vec3 p; void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader: 'uniform vec3 a,b; varying vec3 p; void main(){gl_FragColor=vec4(mix(b,a,smoothstep(-.05,.45,p.y)),1.);}'}));
  S.add(sky); S.fog = new THREE.Fog(niebla, 70, 220);

  const sol = new THREE.DirectionalLight('#ffd9a8', 4.2); sol.position.set(-14, 22, 12); sol.castShadow = true;
  const sm = calidad === 'alta' ? 4096 : 2048; sol.shadow.mapSize.set(sm, sm);
  Object.assign(sol.shadow.camera, {left: -30, right: 30, top: 30, bottom: -30, near: 1, far: 80});
  sol.shadow.bias = -.0004; sol.shadow.normalBias = .03; sol.shadow.radius = 4; S.add(sol);
  const hemi = new THREE.HemisphereLight('#bfe0ff', '#9c8166', .9); S.add(hemi);

  const mat = (c, o = {}) => new THREE.MeshStandardMaterial({color: c, roughness: o.r ?? .8, metalness: o.m ?? 0, ...o.x});
  const add = (m, o) => { m.castShadow = o.cast ?? true; m.receiveShadow = true; (o.parent || S).add(m); return m };
  const box = (w, h, d, c, x, y, z, o = {}) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), typeof c === 'string' ? mat(c, o) : c); m.position.set(x, y, z); return add(m, o) };
  const cyl = (r, h, c, x, y, z, o = {}) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(o.r2 ?? r, r, h, o.seg || 24), typeof c === 'string' ? mat(c, o) : c); m.position.set(x, y, z); return add(m, o) };
  const esf = (r, c, x, y, z, o = {}) => { const m = new THREE.Mesh(new THREE.SphereGeometry(r, 32, 16), typeof c === 'string' ? mat(c, o) : c); m.position.set(x, y, z); return add(m, o) };

  const L = new GLTFLoader(); L.setMeshoptDecoder(MeshoptDecoder);
  const cache = {}; const load = f => cache[f] ??= L.loadAsync(new URL('./modelos/' + f + '.glb', import.meta.url).href);
  const anim = [];   // {mx, o, upd(t)}
  // put: coloca un modelo CC0 apoyado en y, escalado a altura h; anim = nombre del clip; upd(t,o) = movimiento extra
  async function put(f, {x = 0, y = 0, z = 0, ry = 0, h = null, s = null, anim: an = null, upd = null, tint = null, parent = S} = {}) {
    const g = await load(f); const o = SkeletonUtils.clone(g.scene);
    o.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; if (m.material) { m.material = m.material.clone(); if (tint) m.material.color.multiply(new THREE.Color(tint)); m.material.roughness = Math.max(.55, m.material.roughness ?? .8) } } });
    if (h || s) { const b = new THREE.Box3().setFromObject(o, true), sz = b.getSize(new THREE.Vector3()); o.scale.setScalar(s ?? h / sz.y) }
    o.position.set(x, y, z); o.rotation.y = ry; parent.add(o); o.updateMatrixWorld(true);
    { const b = new THREE.Box3().setFromObject(o, true); o.position.y += y - b.min.y }
    const ent = {o, g, mx: null, upd, accion: null};
    if (g.animations.length) { ent.mx = new THREE.AnimationMixer(o); if (an) ponerAnim(ent, an) }
    if (ent.mx || upd) anim.push(ent);
    o.userData.ent = ent; return o }
  function ponerAnim(ent, nombre) { const clip = ent.g.animations.find(a => a.name === nombre || a.name.endsWith('|' + nombre)); if (!clip) return; ent.mx.stopAllAction(); ent.accion = ent.mx.clipAction(clip); ent.accion.play() }
  // tramos con fundido determinista de .3 s entre animaciones (sin saltos de pose)
  function mezclarTramos(e, t) {
    e._acc ??= {}; const acc = n => { if (!(n in e._acc)) { const clip = e.g.animations.find(a => a.name === n || a.name.endsWith('|' + n)); e._acc[n] = clip ? e.mx.clipAction(clip) : null; if (e._acc[n]) e._acc[n].play() } return e._acc[n] };
    let i = 0; e.tramos.forEach((tr, k) => { if (t >= tr[0]) i = k }); const cur = e.tramos[i], prev = i > 0 ? e.tramos[i - 1] : null, u = prev ? Math.min(1, (t - cur[0]) / .3) : 1;
    for (const a of Object.values(e._acc)) if (a) a.setEffectiveWeight(0);
    const A = acc(cur[1]); if (A) { A.setEffectiveWeight(u); A.time = Math.max(0, t - cur[0]) }
    if (prev && u < 1) { const B = acc(prev[1]); if (B && B !== A) { B.setEffectiveWeight(1 - u); B.time = Math.max(0, t - prev[0]) } }
    e.mx.update(0) }
  // personaje con guion de animaciones: tramos [[t0,'idle'],[t3,'walk'],...]
  async function persona(f, {tramos = [[0, 'idle']], ...o} = {}) {
    const p = await put(f, o); const e = p.userData.ent; e.tramos = tramos; return p }

  const cam = new THREE.PerspectiveCamera(30, W / H, .1, 600);
  const C = new EffectComposer(R); C.addPass(new RenderPass(S, cam));
  let ao = null, dof = null;
  if (calidad !== 'borrador') { ao = new GTAOPass(S, cam, W, H); ao.updateGtaoMaterial({radius: .6, distanceFallOff: 1, thickness: 1}); ao.blendIntensity = .9; C.addPass(ao)
    // el AO era ~70% del costo del cuadro: en 'media' se calcula a media resolución (SSIM 0,992 contra completo, sin temblor extra; ~1,8x más rápido)
    if (calidad === 'media') { ao.setSize(W >> 1, H >> 1); ao.updatePdMaterial({samples: 8}) } }
  if (calidad === 'alta') { dof = new BokehPass(S, cam, {focus: 14, aperture: .0011, maxblur: .006}); C.addPass(dof) }
  C.addPass(new OutputPass());

  const foco = new THREE.Vector3();
  function render(t) {
    // three r160 no tiene scene.environmentIntensity: en presets nocturnos (env < .25) se aplica a los materiales que siguen en 1
    if (!S.userData._env && S.environmentIntensity !== undefined && S.environmentIntensity < .25) { S.userData._env = 1;
      S.traverse(o => { for (const m of [].concat(o.material || [])) if (m.envMapIntensity === 1) m.envMapIntensity = S.environmentIntensity }) }
    for (const e of anim) {
      if (e.mx) { if (e.tramos) { mezclarTramos(e, t) } else e.mx.setTime(t) }
      if (e.upd) e.upd(t, e.o) }
    if (dof) dof.uniforms.focus.value = cam.position.distanceTo(foco);
    C.render() }
  return {THREE, R, S, C, cam, sol, hemi, sky, skyU, mat, box, cyl, esf, put, persona, load, render, foco, ao, dof, W, H} }

export const ease = x => x < .5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2;
export const lerp = (a, b, u) => a + (b - a) * u;
export const k01 = (t, a, b) => Math.max(0, Math.min(1, (t - a) / (b - a)));

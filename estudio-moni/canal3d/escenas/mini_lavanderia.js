// Miniaturas EP03 (lavadero en Columbus). Tomas por URL:
//   ?toma=A  "$60,000": TÚ en primer plano con la llave inglesa y cara de shock; detrás la fila de lavarropas girando
//            y uno abierto, OUT OF ORDER, inundando el piso.
//   ?toma=B  "$3.63/h · PASSIVE?": medianoche, un solo tubo y un solo tambor; TÚ dormida sobre la mesa de doblar,
//            bolsas de wash-dry-fold apiladas y el reloj marcando 11:48. Paleta azul noche.
// Ajustes finos por URL: x,z,ry (TÚ) · cx,cy,cz (cámara) · mx,my,mz (mira) · fov · ap (apertura) · emo · cara
import {setLaundromat, mesaDoblar, bolsaWDF, canasto, llaveInglesa, LAV} from '../lib/sets_lavanderia.js';
import {kit, P} from '../lib/kit.js';
import {tu, ySentado} from '../lib/tu.js';
import {Q, qn, camaraMini, caraDibujada, enMano} from './mini_comun.js';
import {FRANK} from './ep03_comun.js';
export {opciones} from './mini_comun.js';

export default async function (M) {
  const K = kit(M), t = Q.get('toma') || 'A'; return t === 'B' ? tomaB(M, K) : t === 'C' ? tomaC(M, K) : tomaA(M, K) }

// apaga lo que el set deja adelante (mesas, sillas, carros, canastos, tacho) para despejar el encuadre
const despeja = h => h.root.children.forEach(o => { if (o.position.z > .9 && o.position.y < 1 && Math.abs(o.position.x) < 8.3) o.visible = false });
// pisa la pose después de la animación (upd corre después del mixer)
const pose = (o, f) => { const e = o.userData.ent, prev = e.upd; e.upd = (t, ob) => { prev?.(t, ob); f(n => o.getObjectByName(n)) } };

// cara dormida: ojos cerrados y boca entreabierta (se redibuja sobre el lienzo de caraDibujada)
function dormida(M, o) {
  const r = caraDibujada(M, o, 'feliz'); if (!r) return; const cv = r.rasgos.material.map.image, c = cv.getContext('2d');
  const X = x => (x + .15) * 2000, Y = y => (.215 - y) * 2000, R = v => v * 2000;
  c.clearRect(0, 0, cv.width, cv.height); c.lineCap = 'round';
  for (const s of [-1, 1]) { c.strokeStyle = '#2a2230'; c.lineWidth = R(.015); c.beginPath(); c.moveTo(X(s * .072 - .035), Y(.142)); c.quadraticCurveTo(X(s * .072), Y(.108), X(s * .072 + .035), Y(.142)); c.stroke();
    c.strokeStyle = '#7a3b22'; c.lineWidth = R(.012); c.beginPath(); c.moveTo(X(s * .072 - .025), Y(.182)); c.lineTo(X(s * .072 + .025), Y(.182)); c.stroke();
    c.fillStyle = 'rgba(255,110,130,.5)'; c.beginPath(); c.ellipse(X(s * .11), Y(.086), R(.025), R(.013), 0, 0, 7); c.fill() }
  c.fillStyle = '#7a1f2e'; c.beginPath(); c.ellipse(X(.012), Y(.058), R(.017), R(.021), 0, 0, 7); c.fill();
  c.fillStyle = '#8fd3f7'; c.beginPath(); c.ellipse(X(.045), Y(.036), R(.01), R(.018), -.5, 0, 7); c.fill();   // babita
  r.rasgos.material.map.needsUpdate = true }

// ======================================================= A · el lavarropas que inunda
async function tomaA(M, K) {
  const ROTA = 24;   // fila de adelante, x = -.72
  const h = await setLaundromat(M, {vacio: true, trastienda: false, girando: true, inunda: ROTA, app: false});
  despeja(h);
  // sin espuma ni burbujas (tapan la puerta a tamaño chico); charco más oscuro y un chorro que sale del tambor
  h.root.parent.traverse(o => { if (o.isMesh && o.geometry.type === 'SphereGeometry' && Math.abs(o.getWorldPosition(new M.THREE.Vector3()).x + .72) < 1.3 && o.getWorldPosition(new M.THREE.Vector3()).z > .3 && o.getWorldPosition(new M.THREE.Vector3()).z < 2) o.material = new M.THREE.MeshBasicMaterial({visible: false}) });
  const v = h.posLavarropas(ROTA);
  const agua = K.mat('#2f9be8', {r: .08, m: .2, e: '#1673c4', ei: .25});
  h.inundacion.charco.material = agua;
  const curva = new M.THREE.QuadraticBezierCurve3(new M.THREE.Vector3(v.x, .5, v.z - .03), new M.THREE.Vector3(v.x - .05, .5, v.z + .4), new M.THREE.Vector3(v.x - .15, .02, v.z + .6));
  M.S.add(new M.THREE.Mesh(new M.THREE.TubeGeometry(curva, 24, .09, 12), agua));
  for (const [dx, dz, rx] of [[-.1, .65, .75], [.35, .85, .6], [-.65, .8, .4]]) { const c = K.cy(rx, .012, agua, v.x + dx, .022, v.z + dz, {seg: 40, cast: false}); c.scale.z = .6 }
  const X = qn('x', v.x + 1.35), Z = qn('z', 2.05);
  const yo = await tu(M, {x: X, y: 0, z: Z, h: 1.55, ry: qn('ry', -.12), look: 'laundromat', tramos: [[0, Q.get('emo') || 'idle']]});
  caraDibujada(M, yo, Q.get('cara') || 'shock', {lagrimas3d: false});
  // la llave inglesa en alto en una mano y la otra en la cabeza
  enMano(M, yo, g => { const l = llaveInglesa(K, {parent: g, tam: qn('lt', 1.15)}); l.position.set(0, qn('ly', 0), qn('lz', .02)); l.rotation.set(qn('lrx', 0), qn('lrz', 0), qn('lrr', 1.35)) });
  pose(yo, n => { n('arm-right').rotation.set(qn('arx', -.25), 0, qn('arz', -.35)); n('arm-left').rotation.set(.35, 0, qn('alz', 1.25)) });
  const l = new M.THREE.PointLight('#fff1dc', qn('li', 1.5), 6, 1.3); l.position.set(X - .6, 1.9, Z + 1.8); M.S.add(l);
  const cam = camaraMini(M, {pos: [qn('cx', v.x + .5), qn('cy', 1.75), qn('cz', 5.3)], mira: [qn('mx', v.x + .35), qn('my', 1.08), qn('mz', 0)], foco: [X, 1.1, Z], fov: qn('fov', 37), apertura: qn('ap', .001), maxblur: .007});
  return {dur: 4, camara: cam} }

// ======================================================= B · dormida a medianoche
async function tomaB(M, K) {
  const h = await setLaundromat(M, {noche: true, luces: [8], vacio: true, trastienda: false, girando: [21], reloj: [23, 48], bolsas: 12, app: false});
  despeja(h);
  const TX = -5.2, TZ = 3.7, TH = .8;
  mesaDoblar(K, {x: TX, z: TZ, w: 3.0, d: 1.0, h: TH, ropa: false});
  // TÚ sentada detrás de la mesa, volcada sobre los brazos, la cara de costado hacia la cámara
  const X = qn('x', TX + .45), Z = qn('z', TZ - .62);
  const yo = await tu(M, {x: X, y: qn('y', ySentado(.7)), z: Z, h: 1.6, ry: qn('ry', 0), look: 'laundromat', tramos: [[0, 'sit']]});
  dormida(M, yo);
  pose(yo, n => { n('torso').rotation.x = qn('tx', .28); n('head').rotation.set(qn('hx', -.3), qn('hy', .1), qn('hz', .42));
    n('arm-right').rotation.set(qn('arx', -1.35), qn('ary', .75), qn('arz', 0)); n('arm-left').rotation.set(qn('arx', -1.35), -qn('ary', .75), -qn('arz', 0)) });
  // "Z z z"
  const z = (x, y, s) => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); g.font = '900 108px Fredoka, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.lineWidth = 16; g.lineJoin = 'round'; g.strokeStyle = '#1f2433'; g.strokeText('Z', 64, 68); g.fillStyle = '#cfe8ff'; g.fillText('Z', 64, 68);
    const tx = new M.THREE.CanvasTexture(c); tx.colorSpace = M.THREE.SRGBColorSpace;
    const m = new M.THREE.Mesh(new M.THREE.PlaneGeometry(s, s), new M.THREE.MeshBasicMaterial({map: tx, transparent: true, alphaTest: .5, toneMapped: false})); m.position.set(x, y, TZ); m.rotation.z = -.15; M.S.add(m) };
  z(X + .55, 1.55, .18); z(X + .74, 1.79, .25); z(X + .98, 2.08, .32);
  // bolsas de wash-dry-fold apiladas sobre la mesa y en el piso
  const C = [P.cielo, P.rosa, P.menta, P.manteca, P.lila, '#ffffff'];
  [[-1.2, 0, 0], [-.72, 0, -.1], [-.96, .42, -.05]].forEach(([dx, dy, dz], i) => bolsaWDF(K, {x: TX + dx, y: TH + dy, z: TZ + dz, color: C[i], tam: 1.05, nombre: ['MAYA', 'OMAR', 'TESS'][i]}));
  [[1.95, 0, .1], [2.45, 0, .2], [2.2, .46, .12], [2.0, 0, -.5]].forEach(([dx, dy, dz], i) => bolsaWDF(K, {x: TX + dx, y: dy, z: TZ + dz, color: C[i + 2], tam: 1.15, nombre: ['KIM', 'JOSH', 'ANA', 'LEE'][i]}));
  // reloj de pared, traído junto a TÚ
  const rj = h.reloj.g; M.S.add(rj); rj.position.set(qn('rx', X + 1.3), qn('ry2', 2.05), qn('rz', 1.0)); rj.rotation.set(0, 0, 0); rj.scale.setScalar(qn('rs', 1.25));
  // luz cálida solo sobre TÚ (lo demás queda azul noche)
  const l = new M.THREE.PointLight('#ffd9a0', qn('li', 3), 4, 1.3); l.position.set(X - .5, 1.9, TZ + 1.0); M.S.add(l);
  const f = new M.THREE.PointLight('#5f8cff', qn('lf', 5), 12, 1.2); f.position.set(X - 2.5, 2.8, 3.5); M.S.add(f);
  const cam = camaraMini(M, {pos: [qn('cx', X - .7), qn('cy', 1.85), qn('cz', 7.6)], mira: [qn('mx', X - .65), qn('my', 1.3), qn('mz', TZ - 1)], foco: [X, 1.1, TZ], fov: qn('fov', 28), apertura: qn('ap', .0012), maxblur: .007});
  return {dur: 4, camara: cam} }

// ======================================================= C · TÚ contra Frank, con el lavarropas inundando en el medio
async function tomaC(M, K) {
  const ROTA = 24, h = await setLaundromat(M, {vacio: true, trastienda: false, girando: true, inunda: ROTA, app: false});
  despeja(h);
  h.root.parent.traverse(o => { if (o.isMesh && o.geometry.type === 'SphereGeometry') { const w = o.getWorldPosition(new M.THREE.Vector3()); if (w.z > .3 && w.z < 2.5) o.visible = false } });
  const v = h.posLavarropas(ROTA), agua = K.mat('#2f9be8', {r: .08, m: .2, e: '#1673c4', ei: .25});
  h.inundacion.charco.material = agua;
  M.S.add(new M.THREE.Mesh(new M.THREE.TubeGeometry(new M.THREE.QuadraticBezierCurve3(new M.THREE.Vector3(v.x, .5, v.z - .03), new M.THREE.Vector3(v.x - .05, .5, v.z + .4), new M.THREE.Vector3(v.x - .1, .02, v.z + .6)), 24, .1, 12), agua));
  const X = v.x + qn('yx', -1.02), Z = qn('yz', 2.4);
  const yo = await tu(M, {x: X, y: 0, z: Z, h: 1.55, ry: qn('yry', .16), look: 'laundromat', tramos: [[0, 'idle']]});
  caraDibujada(M, yo, 'shock', {lagrimas3d: false});
  pose(yo, n => { n('arm-right').rotation.set(qn('a1', -1.1), 0, qn('a2', -.15)); n('arm-left').rotation.set(qn('a1', -1.1), 0, -qn('a2', -.15)) });
  // la factura en las manos
  const c = document.createElement('canvas'); c.width = 500; c.height = 620; const g = c.getContext('2d');
  g.fillStyle = '#fffdf6'; g.fillRect(0, 0, 500, 620); g.lineWidth = 22; g.strokeStyle = '#1f2433'; g.strokeRect(0, 0, 500, 620);
  g.textAlign = 'center'; g.fillStyle = '#1f2433'; g.font = '900 120px Fredoka, sans-serif'; g.fillText('LOAN', 250, 150);
  g.fillStyle = '#d8342a'; g.font = '900 150px Fredoka, sans-serif'; g.fillText('$5,531', 250, 340);
  g.fillStyle = '#1f2433'; g.font = '900 82px Fredoka, sans-serif'; g.fillText('EVERY', 250, 460); g.fillText('MONTH', 250, 550);
  const tx = new M.THREE.CanvasTexture(c); tx.colorSpace = M.THREE.SRGBColorSpace; tx.anisotropy = 8;
  const hoja = new M.THREE.Mesh(new M.THREE.PlaneGeometry(.5, .62), new M.THREE.MeshBasicMaterial({map: tx, toneMapped: false}));
  hoja.position.set(X + qn('px', .2), qn('py', .54), Z + qn('pz', .55)); hoja.rotation.set(-.05, qn('pry', -.05), qn('prz', .07)); M.S.add(hoja);
  const FX = v.x + qn('fx', 1.08), FZ = qn('fz', 2.15);
  const fr = await FRANK(M, {x: FX, y: 0, z: FZ, ry: qn('fry', -.3), tramos: [[0, 'idle']]});
  const cf = caraDibujada(M, fr, 'canchera'); if (cf) cf.rasgos.position.z = qn('gz', .215);
  pose(fr, n => { n('arm-right').rotation.set(0, 0, qn('fa', -1.25)) });
  for (const [x, z, col] of [[X, Z, '#fff1dc'], [FX, FZ, '#fff1dc']]) { const l = new M.THREE.PointLight(col, 1.3, 5, 1.3); l.position.set(x, 1.9, z + 1.6); M.S.add(l) }
  const cam = camaraMini(M, {pos: [qn('cx', v.x), qn('cy', 1.5), qn('cz', 6.4)], mira: [qn('mx', v.x), qn('my', 1.06), qn('mz', 0)], foco: [v.x, 1, 2.3], fov: qn('fov', 31), apertura: qn('ap', .001), maxblur: .007});
  return {dur: 4, camara: cam} }

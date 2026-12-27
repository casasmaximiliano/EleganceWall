// Miniaturas EP04 (gimnasio en Milwaukee). Tomas por URL:
//   ?toma=A  TÚ (cara de shock, con la lista de 139 dormidos) contra DIANE, que guiña y ofrece el cheque.
//   ?toma=B  Enero: los 247 aparecen juntos, TÚ aplastada en primer plano con el cartel "6 TREADMILLS".
import {setGym} from '../lib/sets_gimnasio.js';
import {cargarFuentes} from '../lib/sets_gimnasio.js';
import {kit} from '../lib/kit.js';
import {Q, qn, camaraMini} from './mini_comun.js';
import {TU, DIANE, cara, multitud, ubicar} from './ep04_comun.js';
export {opciones} from './mini_comun.js';

const pose = (o, f) => { const e = o.userData.ent, prev = e.upd; e.upd = (t, ob) => { prev?.(t, ob); f(n => o.getObjectByName(n)) } };
function hoja(M, renglones, {w = .5, h = .62} = {}) {
  const c = document.createElement('canvas'); c.width = 500; c.height = Math.round(500 * h / w); const g = c.getContext('2d');
  g.fillStyle = '#fffdf6'; g.fillRect(0, 0, c.width, c.height); g.lineWidth = 22; g.strokeStyle = '#1f2433'; g.strokeRect(0, 0, c.width, c.height); g.textAlign = 'center'; g.textBaseline = 'middle';
  for (const [t, y, px, col = '#1f2433'] of renglones) { g.fillStyle = col; g.font = `900 ${px}px Fredoka, sans-serif`; g.fillText(t, 250, y, 450) }
  const tx = new M.THREE.CanvasTexture(c); tx.colorSpace = M.THREE.SRGBColorSpace; tx.anisotropy = 8;
  const m = new M.THREE.Mesh(new M.THREE.PlaneGeometry(w, h), new M.THREE.MeshBasicMaterial({map: tx, toneMapped: false})); M.S.add(m); return m }
const foco = (M, x, z, i = 1.3) => { const l = new M.THREE.PointLight('#fff1dc', i, 5, 1.3); l.position.set(x, 1.9, z + 1.6); M.S.add(l) };

export default async function (M) { await cargarFuentes(); return Q.get('toma') === 'B' ? tomaB(M) : tomaA(M) }

async function tomaA(M) {
  await setGym(M, {hora: 'tarde', sin: ['mostrador', 'pesas', 'plantas', 'pizarra'], cintas: 'todas'});
  const Z = 2.4, X = qn('yx', -1.0), FX = qn('fx', 1.1);
  const yo = await TU(M, {x: X, y: 0, z: Z, h: 1.55, ry: qn('yry', .16), expr: 'shock', tramos: [[0, 'idle']]});
  pose(yo, n => { n('arm-right').rotation.set(-1.1, 0, -.15); n('arm-left').rotation.set(-1.1, 0, .15) });
  const l = hoja(M, [['139', 130, 190, '#d8342a'], ['NEVER', 320, 112], ['SHOW UP', 440, 100], ['(THEY PAY)', 550, 64, '#59627a']]); l.position.set(X + qn('px', .2), qn('py', .535), Z + qn('pz', .55)); l.rotation.set(-.05, -.05, .07);
  const d = await DIANE(M, {x: FX, y: 0, z: qn('fz', 2.15), ry: qn('fry', -.3), expr: 'canchera', tramos: [[0, 'idle']]});
  pose(d, n => { n('arm-right').rotation.set(-1.15, 0, -.2) });
  const c = hoja(M, [['OFFER', 90, 96], ['$94,800', 205, 130, '#1f8f55']], {w: .62, h: .36}); c.position.set(FX - qn('qx', .36), qn('qy', .7), qn('fz', 2.15) + .55); c.rotation.set(-.05, -.15, -.08);
  foco(M, X, Z); foco(M, FX, 2.15);
  return {dur: 4, camara: camaraMini(M, {pos: [0, qn('cy', 1.5), qn('cz', 6.4)], mira: [0, qn('my', .99), 0], foco: [0, 1, 2.3], fov: qn('fov', 31), apertura: .001, maxblur: .007})} }

async function tomaB(M) {
  const K = kit(M), h = await setGym(M, {hora: 'tarde', reloj: [5, 31], sin: ['mostrador', 'plantas']});
  const extra = Array.from({length: 40}, (_, i) => ({x: -4.6 + (i % 10) * 1.02, z: -.6 + (i / 10 | 0) * .55, ry: (i % 3 - 1) * .25, anim: i % 3 ? 'idle' : 'jump'}));
  const base = [...h.puestos44, ...extra].filter(m => !(Math.abs(m.x - .55) < 1.0 && m.z > .5));
  const g = await multitud(M, base.length, {semilla: 6, expr: ['wow', 'feliz', 'canchera', 'feliz']}); ubicar(g, base);
  const X = qn('x', .55), Z = qn('z', 2.6);
  const yo = await TU(M, {x: X, y: 0, z: Z, h: 1.55, ry: qn('ry', -.08), expr: 'shock', tramos: [[0, 'idle']]});
  pose(yo, n => { n('arm-right').rotation.set(-1.1, 0, -.15); n('arm-left').rotation.set(-1.1, 0, .15) });
  const l = hoja(M, [['ONLY 6', 105, 130, '#d8342a'], ['TREADMILLS', 230, 84]], {w: .74, h: .42}); l.position.set(X, qn('py', .55), Z + .55); l.rotation.set(-.05, 0, .05);
  foco(M, X, Z, 1.8);
  return {dur: 4, camara: camaraMini(M, {pos: [qn('cx', -.2), qn('cy', 2.15), qn('cz', 6.6)], mira: [qn('mx', -.2), qn('my', 1.05), 0], foco: [X, 1.1, Z], fov: qn('fov', 36), apertura: .0012, maxblur: .007})} }

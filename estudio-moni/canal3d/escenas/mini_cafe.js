// Miniaturas EP05 (cafetería en Pittsburgh). ?toma=A..F: seis bocetos de "una persona en contra de TÚ, con las llaves".
//   A Russ te muestra las llaves · B Corey se queda con las llaves · C Russ se las da a Corey y TÚ adelante
//   D nieve y cartel de $2 · E un año después Russ te trae las llaves a tu café · F Corey con las llaves, TÚ cara a cara
import {Q, camaraMini} from './mini_comun.js';
import {kit, PR, TU, RUSS, COREY, llavero, setDosLocales, setTuLocal, cargarFuentes, nieve} from './ep05_comun.js';
export {opciones} from './mini_comun.js';

const pose = (o, f) => { const e = o.userData.ent, prev = e.upd; e.upd = (t, ob) => { prev?.(t, ob); f(n => o.getObjectByName(n)) } };
const alza = lado => n => n('arm-' + lado).rotation.set(-1.25, 0, lado === 'right' ? -.25 : .25);
const abre = n => { n('arm-right').rotation.set(-.5, 0, -.5); n('arm-left').rotation.set(-.5, 0, .5) };

export default async function (M) {
  await cargarFuentes(); const t = Q.get('toma') || 'A', K = kit(M);
  const enLocal = t === 'E', deRuss = t === 'B' || t === 'F';
  if (enLocal) await setTuLocal(M, {etapa: 'cafe'});
  else await setDosLocales(M, {estacion: t === 'D' ? 'invierno' : 'verano', tuEtapa: 'cafe', rotulos: false});
  // d=+1 mira hacia tu local; d=-1 hacia el de Russ (todo el grupo se da vuelta)
  const d = deRuss || t === 'C' ? -1 : 1, z0 = enLocal ? 1.2 : deRuss || t === 'C' ? 15.2 : 3.4, y = enLocal ? 0 : .04;
  const P_ = (x, z) => [d * x, y, z0 + d * z], ry = a => (d > 0 ? 0 : Math.PI) + a;
  const quien = async (F, x, z, a, o = {}) => { const [px, py, pz] = P_(x, z); return F(M, {x: px, y: py, z: pz, ry: ry(a), tramos: [[0, 'idle']], ...o}) };
  const llaves = (x, alto, z, s = 3.6) => { const [px, , pz] = P_(x, z); const g = llavero(K, {x: px, y: y + alto, z: pz, s}); g.rotation.y = ry(0); return g };
  const luzF = (x, z, i = 1.2) => { const [px, , pz] = P_(x, z + 1.6); const l = new M.THREE.PointLight('#fff1dc', i, 5, 1.3); l.position.set(px, 1.9, pz); M.S.add(l) };

  if (t === 'A' || t === 'E') {
    const yo = await quien(TU, -1.05, 0, .2, {expr: t === 'A' ? 'shock' : 'wow', h: 1.55}); pose(yo, abre);
    const r = await quien(RUSS, 1.0, t === 'E' ? .1 : 0, -.3, {expr: t === 'A' ? 'neutra' : 'preocupada', h: 1.65, delantal: true}); pose(r, alza('right'));
    llaves(.3, 1.22, .75); luzF(-1, 0); luzF(1, 0) }
  if (t === 'B' || t === 'F') {
    const yo = await quien(TU, -1.05, t === 'F' ? .35 : 0, t === 'F' ? .5 : .2, {expr: t === 'F' ? 'preocupada' : 'shock', h: 1.55}); pose(yo, abre);
    const c = await quien(COREY, 1.0, 0, -.3, {expr: t === 'F' ? 'canchera' : 'feliz', h: 1.66}); pose(c, alza('right'));
    llaves(.3, 1.24, .75, 4); luzF(-1, 0); luzF(1, 0) }
  if (t === 'C') {
    const yo = await quien(TU, -1.05, 1.0, .15, {expr: 'shock', h: 1.55}); pose(yo, abre);
    const r = await quien(RUSS, .25, -.3, .7, {expr: 'neutra', h: 1.62}); pose(r, alza('left'));
    const c = await quien(COREY, 1.6, -.3, -.6, {expr: 'feliz', h: 1.66}); pose(c, alza('right'));
    llaves(.92, 1.2, .2, 3.4); luzF(-1, 1); luzF(1, 0) }
  if (t === 'D') {
    const yo = await quien(TU, -1.05, 0, .2, {expr: 'shock', h: 1.55}); pose(yo, abre);
    const c = await quien(COREY, 1.05, 0, -.3, {expr: 'canchera', h: 1.66}); pose(c, n => { alza('right')(n); alza('left')(n) });
    const cv = document.createElement('canvas'); cv.width = 500; cv.height = 360; const g = cv.getContext('2d');
    g.fillStyle = '#fff6a8'; g.fillRect(0, 0, 500, 360); g.lineWidth = 20; g.strokeStyle = '#1f2433'; g.strokeRect(0, 0, 500, 360); g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#e0262f'; g.font = '900 290px Fredoka'; g.fillText('$2', 250, 195);
    const tx = new M.THREE.CanvasTexture(cv); tx.colorSpace = M.THREE.SRGBColorSpace; const m = new M.THREE.Mesh(new M.THREE.PlaneGeometry(.95, .68), new M.THREE.MeshBasicMaterial({map: tx, toneMapped: false})); m.position.set(...P_(1.05, .6)); m.position.y = y + .72; M.S.add(m);
    nieve(K, {centro: [0, 0, z0], area: [12, 7, 7], n: 500}); luzF(-1, 0); luzF(1, 0) }
  const Zm = z0; return {dur: 4, camara: camaraMini(M, {pos: [0, y + 1.65, Zm + d * 4.1], mira: [0, y + 1.22, Zm], foco: [0, y + 1.1, Zm + d * .3], fov: 33, apertura: .001, maxblur: .007})} }

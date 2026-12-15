import {luz} from '../lib/luces.js';
import {tu} from '../lib/tu.js';
export {opciones} from './mini_comun.js';
export default async function (M) {
  const {THREE} = M; luz(M, 'mediodia');
  const p = await tu(M, {h: 1.55, look: 'casa', tramos: [[0, 'idle']]}); p.updateMatrixWorld(true);
  const arm = p.getObjectByName('arm-right'); const bm = p.getObjectByName('body-mesh'); const inv = new THREE.Matrix4().copy(arm.matrixWorld).invert();
  const g = bm.geometry, pos = g.attributes.position, si = g.attributes.skinIndex, sw = g.attributes.skinWeight, v = new THREE.Vector3(), b = new THREE.Box3();
  const bi = bm.skeleton.bones.indexOf(arm);
  for (let i = 0; i < pos.count; i++) { if (si.getX(i) !== bi || sw.getX(i) < .9) continue; bm.getVertexPosition(i, v); v.applyMatrix4(bm.matrixWorld).applyMatrix4(inv); b.expandByPoint(v) }
  console.error('ARM', bi, JSON.stringify(b.min), JSON.stringify(b.max), bm.skeleton.bones.map(x => x.name).join(','));
  return {dur: 1, camara() { M.cam.position.set(0, 1, 6); M.cam.lookAt(0, .8, 0) }} }

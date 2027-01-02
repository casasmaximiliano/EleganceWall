// Miniaturas EP07 (expendedoras, Tulsa). ?toma=A: Brock sonríe y TÚ seria con las llaves, máquina precintada. B: Brock señala sobre la torta y TÚ en shock.
import {Q, qn, camaraMini} from './mini_comun.js';
import {kit, TU, BROCK, setComedor, setLavanderia, expendedora, llaves5, enMano} from './ep07_comun.js';
export {opciones} from './mini_comun.js';

const pose = (o, f) => { const e = o.userData.ent, prev = e.upd; e.upd = (t, ob) => { prev?.(t, ob); f(n => o.getObjectByName(n)) } };
const luces = (M, ls) => { for (const [x, y, z, i] of ls) { const l = new M.THREE.PointLight('#fff1dc', i, 5, 1.3); l.position.set(x, y, z); M.S.add(l) } };

export default async function (M) {
  const K = kit(M), A = (Q.get('toma') || 'A') === 'A';
  if (A) {
    const s = await setLavanderia(M, {calco: 'vencida'}); s.piezas.maquina.visible = false;
    const m = expendedora(K, {x: .42, y: 0, z: .25, ry: -.1, calco: 'vencida', precinto: 1}); m.sellar?.(1);
    const b = await BROCK(M, {x: -.38, y: 0, z: 1.25, ry: .22, h: 1.62, expr: 'feliz', tramos: [[0, 'idle']]});
    pose(b, n => { n('head').rotation.set(-.08, 0, .14); n('arm-right').rotation.set(-.35, 0, -.5); n('arm-left').rotation.set(-.35, 0, .5) });
    const yo = await TU(M, {x: .92, y: 0, z: 1.55, ry: -.22, h: 1.55, expr: 'preocupada', tramos: [[0, 'idle']]});
    pose(yo, n => { n('arm-right').rotation.set(-1.35, 0, -.05) });
    llaves5(K, {x: .52, y: .93, z: 2.02, s: 1.7});
    luces(M, [[-.5, 1.85, 2.8, 1.1], [1.0, 1.85, 3.0, 1.1]]);
    return {dur: 4, camara: camaraMini(M, {pos: [qn('cx', -.25), 1.6, 5.1], mira: [qn('mx', -.18), 1.28, 1.3], foco: [.3, 1.15, 1.6], fov: qn('fov', 31), apertura: .001, maxblur: .007})};
  }
  const s = await setComedor(M, {hora: 'interiorNoche'});
  const b = await BROCK(M, {x: -.12, y: 0, z: .95, ry: .35, h: 1.68, expr: 'canchera', folleto: false, tramos: [[0, 'idle']]});
  pose(b, n => { n('head').rotation.set(-.06, 0, .1); n('arm-left').rotation.set(-1.5, .35, .15) });
  const yo = await TU(M, {x: .9, y: 0, z: 1.25, ry: -.35, h: 1.55, look: 'casa', expr: 'shock', tramos: [[0, 'idle']]});
  luces(M, [[-.3, 1.8, 2.6, 1.3], [1.0, 1.8, 2.7, 1.3]]);
  return {dur: 4, camara: camaraMini(M, {pos: [qn('cx', -.1), 1.75, 4.2], mira: [qn('mx', -.12), 1.22, .9], foco: [.35, 1.15, 1.1], fov: qn('fov', 31), apertura: .001, maxblur: .007})};
}

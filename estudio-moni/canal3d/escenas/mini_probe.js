// Prueba de poses para miniaturas: TÚ con varios clips/cuadros en fila (cada uno con su t fijo vía upd).
import {kit} from '../lib/kit.js';
import {luz} from '../lib/luces.js';
import {tu} from '../lib/tu.js';
import {Q, cara} from './mini_comun.js';
export {opciones} from './mini_comun.js';
export default async function (M) {
  const K = kit(M); luz(M, 'mediodia'); K.bx(40, .1, 40, '#e8e2d8', 0, -.05, 0);
  const clips = (Q.get('clips') || 'emote-yes:0,emote-yes:.15,emote-yes:.3,emote-yes:.45,emote-no:.1,emote-no:.3,holding-both:0,pick-up:.2').split(',');
  const ps = await Promise.all(clips.map((c, i) => tu(M, {x: (i - (clips.length - 1) / 2) * 1.3, z: 0, h: 1.55, look: 'helado', tramos: [[0, c.split(':')[0]]]})));
  ps.forEach((p, i) => { const e = p.userData.ent; const tt = +clips[i].split(':')[1]; e.tramos = null; e.mx.stopAllAction(); const cl = e.g.animations.find(a => a.name.endsWith(clips[i].split(':')[0])); e.mx.clipAction(cl).play(); e.upd = () => e.mx.setTime(tt); if (Q.get('cara')) cara(M, p, JSON.parse(Q.get('cara'))) });
  return {dur: 1, camara() { M.cam.position.set(0, 1.0, +(Q.get("d") || 7)); M.cam.lookAt(0, .75, 0) }} }

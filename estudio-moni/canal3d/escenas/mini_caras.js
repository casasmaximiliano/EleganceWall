// Hoja de caras dibujadas (caraDibujada): node marca/miniatura.js 3d mini_caras 1600 600 0 out/caras.png
import {kit} from '../lib/kit.js';
import {luz} from '../lib/luces.js';
import {tu} from '../lib/tu.js';
import {caraDibujada} from './mini_comun.js';
export {opciones} from './mini_comun.js';
export default async function (M) {
  const K = kit(M); luz(M, 'mediodia'); K.bx(40, .1, 40, '#e8e2d8', 0, -.05, 0);
  const ex = ['feliz', 'wow', 'triste', 'shock', 'canchera'];
  const ps = await Promise.all(ex.map((e, i) => tu(M, {x: (i - 2) * 1.05, z: 0, h: 1.55, look: 'helado', ry: (i - 2) * -.12, tramos: [[0, 'idle']]})));
  ps.forEach((p, i) => caraDibujada(M, p, ex[i]));
  return {dur: 1, camara() { M.cam.position.set(0, 1.3, 6.5); M.cam.lookAt(0, .95, 0) }} }

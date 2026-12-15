// Prueba: prop en la mano (enMano) con distintos clips, primer plano.
import {kit, P} from '../lib/kit.js';
import {luz} from '../lib/luces.js';
import {tu} from '../lib/tu.js';
import * as PR from '../lib/props.js';
import {Q, qn, enMano} from './mini_comun.js';
export {opciones} from './mini_comun.js';
export default async function (M) {
  const K = kit(M); luz(M, 'mediodia'); K.bx(40, .1, 40, '#e8e2d8', 0, -.05, 0);
  const cl = ['holding-right', 'emote-yes', 'interact-right', 'idle'];
  const ps = await Promise.all(cl.map((c, i) => tu(M, {x: (i - 1.5) * 1.2, h: 1.55, ry: -.3, look: 'helado', tramos: [[0, c]]})));
  ps.forEach(p => enMano(M, p, g => PR.cucurucho(K, {parent: g, s: qn('s', .5), gustos: [P.rosaFuerte, P.menta]}), {x: qn('px', .25), y: qn('py', .04), z: qn('pz', .03)}));
  return {dur: 1, camara() { M.cam.position.set(0, 1.1, 6); M.cam.lookAt(0, .8, 0) }} }

// Prueba: looks de TÚ y altura de 'sit' en silla
import {kit} from '../lib/kit.js';
import {luz} from '../lib/luces.js';
import {tu, LOOKS} from '../lib/tu.js';
import * as PR from '../lib/props.js';
export default async function (M) {
  const K = kit(M); const {cam, foco} = M;
  K.bx(30, .1, 30, '#f3ece4', 0, -.05, 0);
  luz(M, 'interior', {radio: 8});
  const L = Object.keys(LOOKS);
  await Promise.all(L.map((l, i) => tu(M, {x: -6.3 + i * 1.4, z: 0, look: l, tramos: [[0, 'idle']]})));
  for (const [i, y] of [[0, .1], [1, .2], [2, .3]]) { PR.silla(K, {x: -2 + i * 2, z: -2.5}); await tu(M, {x: -2 + i * 2, y, z: -2.4, tramos: [[0, 'sit']]}) }
  foco.set(0, 1, 0);
  return {dur: 2, camara(t) { if (t < .5) { cam.position.set(0, 1.6, 12); cam.lookAt(0, .9, 0) } else { cam.position.set(8, 1.2, -2.5); cam.lookAt(0, .6, -2.5) } }};
}

// Set: heladería por dentro (verano). TÚ atendés detrás del mostrador; clientes en la fila y en las mesas.
// t<4: plano general · t>=4: plano medio de TÚ tras la vitrina
import {kit} from '../lib/kit.js';
import {luz} from '../lib/luces.js';
import {setHeladeria} from '../lib/sets_comida.js';
import {tu, extra, ySentado} from '../lib/tu.js';
import * as PR from '../lib/props.js';
export default async function (M) {
  const K = kit(M); const {cam, foco} = M;
  const {marcas: m} = await setHeladeria(M, {estacion: 'verano'});
  luz(M, 'interior', {radio: 10});
  await Promise.all([
    tu(M, {...m.detras, look: 'helado', tramos: [[0, 'interact-right']]}),
    extra(M, 'mini_female_f', {...m.cliente, tramos: [[0, 'idle']]}),
    extra(M, 'mini_male_f', {x: .2, z: -.2, h: 1.2, ry: Math.PI * 1.1, tramos: [[0, 'emote-yes']]}),
    extra(M, 'mini_male_b', {x: 2.6 + .75, y: ySentado(.48), z: 1.2, ry: -Math.PI / 2, tramos: [[0, 'sit']]}),
    extra(M, 'mini_female_c', {x: 4.4 + .75, y: ySentado(.48), z: -1.3, ry: -Math.PI / 2, tramos: [[0, 'sit']]}),
  ]);
  foco.set(-2.4, 1.2, -2.2);
  return {dur: 6, camara(t) { if (t > 4) { cam.position.set(-2.6, 2.2, 3); cam.lookAt(-2.6, 1.2, -2.2); return } cam.position.set(1.6 - t * .1, 1.9, 8.8); cam.lookAt(-.6, 1.35, -1.8) }};
}

// Set: food truck en una plaza al atardecer. TÚ adentro atendiendo por la ventanilla; fila de clientes.
import {kit} from '../lib/kit.js';
import {luz} from '../lib/luces.js';
import {setFoodTruck} from '../lib/sets_comida.js';
import {tu, extra} from '../lib/tu.js';
export default async function (M) {
  const {cam, foco} = M; kit(M);
  const {marcas: m} = await setFoodTruck(M, {color: '#8fdcc0'});
  luz(M, 'atardecer', {radio: 14});
  const f = m.fila;
  await Promise.all([
    tu(M, {...m.adentro, ry: 0, look: 'foodtruck', tramos: [[0, 'interact-right']]}),
    extra(M, 'mini_female_f', {...f[0], tramos: [[0, 'idle']]}),
    extra(M, 'mini_male_b', {...f[1], tramos: [[0, 'idle']]}),
    extra(M, 'mini_female_e', {...f[2], tramos: [[0, 'emote-yes']]}),
    extra(M, 'mini_male_e', {x: -5.5, y: 0, z: 8.2, ry: Math.PI, tramos: [[0, 'idle']]}),
  ]);
  foco.set(-1, 1.6, 1);
  return {dur: 6, camara(t) { cam.position.set(6.5 - t * .15, 3.0, 13); cam.lookAt(-1.2, 1.7, 0) }};
}

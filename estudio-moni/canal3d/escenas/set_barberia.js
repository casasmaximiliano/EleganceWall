// Set: barbería. TÚ cortás el pelo a un cliente sentado; dos esperan en el banco.
import {kit} from '../lib/kit.js';
import {luz} from '../lib/luces.js';
import {setBarberia} from '../lib/sets_servicios.js';
import {tu, extra} from '../lib/tu.js';
export default async function (M) {
  const {cam, foco} = M; kit(M);
  const {marcas: m} = await setBarberia(M);
  luz(M, 'interior', {radio: 10});
  await Promise.all([
    tu(M, {...m.barbero, look: 'barberia', tramos: [[0, 'interact-right']]}),
    extra(M, 'mini_male_b', {...m.sillon, tramos: [[0, 'sit']]}),
    extra(M, 'mini_male_f', {...m.sillon2, tramos: [[0, 'sit']]}),
    extra(M, 'mini_male_e', {...m.espera1, tramos: [[0, 'sit']]}),
    extra(M, 'mini_female_e', {...m.espera2, tramos: [[0, 'sit']]}),
  ]);
  foco.set(-.6, 1.2, -1.6);
  return {dur: 6, camara(t) { cam.position.set(2.6 - t * .1, 2.2, 8.4); cam.lookAt(-.2, 1.4, -1.6) }};
}

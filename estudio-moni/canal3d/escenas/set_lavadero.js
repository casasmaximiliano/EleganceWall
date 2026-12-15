// Set: lavadero de autos. TÚ con la hidrolavadora; el auto con espuma, cepillos girando; el cliente mira.
import {kit} from '../lib/kit.js';
import {luz} from '../lib/luces.js';
import {setLavadero} from '../lib/sets_servicios.js';
import {tu, extra} from '../lib/tu.js';
export default async function (M) {
  const {cam, foco} = M; kit(M);
  const {marcas: m} = await setLavadero(M);
  luz(M, 'interior', {radio: 10});
  await Promise.all([
    tu(M, {...m.lavador, look: 'lavadero', tramos: [[0, 'holding-right']]}),
    extra(M, 'mini_male_d', {...m.cliente, tramos: [[0, 'idle']]}),
    extra(M, 'mini_male_a', {...m.empleado, look: {gorro: 'gorra', gorroColor: '#4f8fe0', delantal: '#4f8fe0'}, tramos: [[0, 'interact-left']]}),
  ]);
  foco.set(-1, 1, .5);
  return {dur: 6, camara(t) { cam.position.set(2.4 - t * .15, 2.6, 9.6); cam.lookAt(-.2, 1.1, -.8) }};
}

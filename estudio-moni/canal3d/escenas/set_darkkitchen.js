// Set: dark kitchen de hamburguesas. TÚ en la plancha, un ayudante en la freidora, el repartidor espera con bolsas apiladas.
import {kit} from '../lib/kit.js';
import {luz} from '../lib/luces.js';
import {setDarkKitchen} from '../lib/sets_comida.js';
import {tu, extra} from '../lib/tu.js';
export default async function (M) {
  const {cam, foco} = M; kit(M);
  const {marcas: m} = await setDarkKitchen(M, {pedidos: 9});
  luz(M, 'interiorFrio', {radio: 10});
  await Promise.all([
    tu(M, {...m.plancha, look: 'burger', tramos: [[0, 'interact-right']]}),
    extra(M, 'mini_male_a', {...m.armado, look: {delantal: '#ffffff', gorro: 'gorra', gorroColor: '#e8505f'}, tramos: [[0, 'interact-left']]}),
    extra(M, 'mini_male_f', {...m.repartidor, look: {gorro: 'gorra', gorroColor: '#ff9f5a'}, tramos: [[0, 'idle']]}),
  ]);
  foco.set(-1, 1.2, -2);
  return {dur: 6, camara(t) { cam.position.set(1.6 - t * .1, 2.5, 8.6); cam.lookAt(-.2, 1.3, -1.6) }};
}

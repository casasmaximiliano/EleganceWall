// Set: café chico. TÚ de barista en la máquina; una clienta pide, otro trabaja con la laptop, otro lee en el sillón.
import {kit} from '../lib/kit.js';
import {luz} from '../lib/luces.js';
import {setCafe} from '../lib/sets_comida.js';
import {tu, extra, ySentado} from '../lib/tu.js';
export default async function (M) {
  const {cam, foco} = M; kit(M);
  const {marcas: m} = await setCafe(M);
  luz(M, 'manana', {radio: 10});
  await Promise.all([
    tu(M, {...m.caja, look: 'cafe', tramos: [[0, 'idle']]}),
    extra(M, 'mini_female_c', {x: .5, z: -.35, ry: Math.PI * 1.12, tramos: [[0, 'idle']]}),
    extra(M, 'mini_male_e', {x: m.mesa1.x - .65, y: ySentado(.48), z: m.mesa1.z, ry: Math.PI / 2, tramos: [[0, 'sit']]}),
    extra(M, 'mini_female_e', {x: m.mesa2.x + .65, y: ySentado(.48), z: m.mesa2.z, ry: -Math.PI / 2, tramos: [[0, 'sit']]}),
  ]);
  foco.set(-1.2, 1.3, -2.4);
  return {dur: 6, camara(t) { cam.position.set(2.2 - t * .1, 2.0, 8.6); cam.lookAt(-.8, 1.35, -1.6) }};
}

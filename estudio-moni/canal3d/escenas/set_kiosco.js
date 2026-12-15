// Set: kiosco escolar en el recreo. TÚ atendés; chicos en fila (personajes más bajos).
import {kit} from '../lib/kit.js';
import {luz} from '../lib/luces.js';
import {setKiosco} from '../lib/sets_comida.js';
import {tu, extra} from '../lib/tu.js';
export default async function (M) {
  const {cam, foco} = M; kit(M);
  const {marcas: m} = await setKiosco(M);
  luz(M, 'mediodia', {radio: 14});
  const f = m.fila, chicos = ['mini_male_f', 'mini_female_c', 'mini_male_d', 'mini_female_e'];
  await Promise.all([
    tu(M, {...m.atiende, look: 'kiosco', tramos: [[0, 'interact-right']]}),
    ...f.map((p, i) => extra(M, chicos[i], {...p, h: 1.15, tramos: [[0, i === 2 ? 'emote-yes' : 'idle']]})),
  ]);
  foco.set(0, 1.2, -1);
  return {dur: 6, camara(t) { cam.position.set(3.2 - t * .1, 2.0, 8.2); cam.lookAt(-.3, 1.45, -1.4) }};
}

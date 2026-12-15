// Set: gimnasio chico. TÚ de entrenadora; uno en el banco de pesas, otra corre en la cinta, otro le pega a la bolsa.
import {kit} from '../lib/kit.js';
import {luz} from '../lib/luces.js';
import {setGimnasio} from '../lib/sets_servicios.js';
import {tu, extra} from '../lib/tu.js';
export default async function (M) {
  const {cam, foco} = M; kit(M);
  const {marcas: m} = await setGimnasio(M);
  luz(M, 'manana', {radio: 11});
  await Promise.all([
    tu(M, {...m.coach, look: 'gimnasio', tramos: [[0, 'emote-yes']]}),
    extra(M, 'mini_male_f', {...m.banco, tramos: [[0, 'sit']]}),
    extra(M, 'mini_female_c', {...m.cinta1, tramos: [[0, 'sprint']]}),
    extra(M, 'mini_male_e', {...m.cinta2, tramos: [[0, 'walk']]}),
    extra(M, 'mini_male_b', {...m.bolsa, tramos: [[0, 'attack-melee-right']]}),
  ]);
  foco.set(-1, 1, -1);
  return {dur: 6, camara(t) { cam.position.set(2.8 - t * .1, 2.6, 10); cam.lookAt(-.4, 1.3, -1.4) }};
}

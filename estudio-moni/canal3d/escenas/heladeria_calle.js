// Toma: llegás a tu heladería en la esquina (plano general que se acerca).
import {calle} from '../lib/calle.js';
import {local, carteles, interiores} from '../lib/locales.js';
import {ease, lerp} from '../motor.js';
export default async function (M) {
  const {box, cyl, put, persona, cam, foco} = M;
  await calle(M);
  local(M, {cartel: carteles.cucurucho, interior: interiores.heladeria});
  for (const x of [-3.4, -0.6]) { cyl(.55, .08, '#fff6ef', x, 1.0, 2.3); cyl(.06, 1, '#5b6475', x, .5, 2.3);
    for (const dx of [-.9, .9]) { cyl(.3, .06, '#ef6f7c', x + dx, .62, 2.3); cyl(.05, .6, '#5b6475', x + dx, .3, 2.3) } }
  for (const x of [-4.6, 4.2]) box(1.1, .7, .8, '#c96f4a', x, .5, -.1);
  await Promise.all([
    put('bush', {x: -4.6, y: .85, z: -.1, h: .9}), put('bush', {x: 4.2, y: .85, z: -.1, h: .9}),
    put('delivery_van', {x: 4.5, z: 8.4, h: 2.3, ry: Math.PI / 2}),
    persona('mini_female_b', {x: 1.2, y: .15, z: .9, h: 1.55, ry: .25, tramos: [[0, 'idle']]}),
    persona('mini_male_a', {x: -2.2, y: .15, z: 3.1, h: 1.5, ry: Math.PI * .85, tramos: [[0, 'idle']]}),
    persona('mini_female_d', {y: .15, z: 3.2, h: 1.5, ry: Math.PI / 2, tramos: [[0, 'walk']], upd: (t, o) => o.position.x = -12 + .9 * t}),
    persona('mini_male_e', {y: .15, z: 2.2, h: 1.55, ry: -Math.PI / 2, tramos: [[0, 'walk']], upd: (t, o) => o.position.x = 10 - .85 * t}),
    persona('mini_male_d', {y: .15, z: 1.6, h: 1.5, ry: Math.PI / 2, tramos: [[0, 'walk']], upd: (t, o) => o.position.x = -15 + .8 * t}),
  ]);
  foco.set(1.2, 1, .9);
  return {dur: 10, camara(t) { const u = ease(Math.min(1, t / 8));
    cam.position.set(lerp(-7, 1, u), lerp(4.2, 2.6, u), lerp(26, 12, u)); cam.lookAt(lerp(0, .4, u), lerp(3.4, 2.2, u), -1) }};
}

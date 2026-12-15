// Laboratorio del HUD: la misma línea de tiempo que hud_demo pero sobre un fondo 3D mínimo (rápido para iterar diseño).
// node foto.js "hud_lab&q=borrador" out/hud_lab 1.5,4,9
import {crearHud} from '../lib/hud.js';
import {armar} from './hud_demo.js';
export const opciones = {cielo: ['#8fcbef', '#fde3c2']};
export default async function (M) {
  const {box, cam} = M;
  box(200, .2, 200, '#d9cdb8', 0, -.1, 0, {cast: false});
  box(9, 5, 4, '#f4b9c6', 0, 2.5, -2.5); box(2, 1.6, .6, '#5aa9e6', -2, .8, 1); box(.6, 1.6, .6, '#2fae74', 1.2, .8, .9);
  cam.position.set(1, 2.6, 12); cam.lookAt(.4, 2.2, -1);
  const hud = await crearHud({fecha: '06/01'});
  armar(hud, {you: {x: 1060, y: 520}, vidriera: {x: 760, y: 600}, cartel: {x: 1260, y: 330}});
  return {dur: 31, hud, camara() {}};
}

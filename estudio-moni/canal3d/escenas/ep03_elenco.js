// Vista previa del elenco del EP03: node foto.js "ep03_elenco&q=media" out/prueba/elenco 1
import {TU, FRANK, DENISE, OFICIAL, MARCUS, TECNICO, POLICIA, cara} from './ep03_comun.js';
import {luz} from '../lib/luces.js';
export default async function (M) { M.box(20, .1, 12, '#ffe9cf', 0, -.05, 0); luz(M, 'mediodia', {radio: 8});
  const L = [TU, FRANK, DENISE, OFICIAL, MARCUS, TECNICO, POLICIA]; for (let i = 0; i < 7; i++) { const o = await L[i](M, {x: (i - 3) * 1.3, y: 0, z: 0, ry: 0, tramos: [[0, 'idle']]}); if (i % 2) cara(M, o, i === 1 ? 'feliz' : 'preocupada') }
  M.foco.set(0, 1, 0); return {dur: 4, camara() { M.cam.position.set(0, 1.5, 9.5); M.cam.lookAt(0, .8, 0) }} }

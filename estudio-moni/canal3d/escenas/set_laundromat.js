// Set: laundromat del EP03 (Columbus, OH). Vista previa de lib/sets_lavanderia.js.
// plano.html?esc=set_laundromat&q=media&v=VISTA   (foto: node foto.js "set_laundromat&q=media&v=noche" out/prefijo 0,1)
// VISTA: dia (def, general con clientes y tambores en ola) | noche (cerrado, un tubo, TÚ dormida en la mesa, un tambor gira)
//        pasillo | rotas (17 inunda + OUT OF ORDER, frente) | cambio (máquina forzada 3 a.m.) | mostrador (wash-dry-fold, app)
//        trastienda (calentador, técnico) | tu (primer plano del look 'laundromat') | cctv | alta
//        fachada | fachadaNoche (policía, vidrio roto) | fachadaInvierno (6 a.m., persiana a medio subir)
import {kit} from '../lib/kit.js';
import {setLaundromat, fachadaLaundromat, llaveroGigante, trapeador, LAV} from '../lib/sets_lavanderia.js';
import {tu, extra, ELENCO, ySentado} from '../lib/tu.js';
import * as PR from '../lib/props.js';
const q = new URLSearchParams(location.search), v = q.get('v') || 'dia', quieta = q.has('quieta');   // &quieta: cámara fija (para comparar cuadros)
const ease = u => u < 0 ? 0 : u > 1 ? 1 : u * u * (3 - 2 * u);
function mover(M, t, dur, c) { const u = quieta ? .5 : ease(t / dur), p = c.pos, p2 = c.pos2 ?? p, m = c.mira, m2 = c.mira2 ?? m;
  M.cam.position.set(p[0] + (p2[0] - p[0]) * u, p[1] + (p2[1] - p[1]) * u, p[2] + (p2[2] - p[2]) * u); M.cam.lookAt(m[0] + (m2[0] - m[0]) * u, m[1] + (m2[1] - m[1]) * u, m[2] + (m2[2] - m[2]) * u) }

export default async function (M) {
  const K = kit(M), dur = 6;
  if (v.startsWith('fachada')) {
    const noche = v === 'fachadaNoche', inv = v === 'fachadaInvierno';
    const f = await fachadaLaundromat(M, {hora: noche ? 'noche' : inv ? 'manana' : 'dia', invierno: inv, nevando: inv, policia: noche, vidrioRoto: noche, persiana: inv ? .55 : 0});
    if (inv) { await tu(M, {...f.marcas.persiana, look: 'laundromat', tramos: [[0, 'interact-right']]}); K.tick(t => f.persiana(.55 - Math.min(1, t / 5) * .5)) }
    if (!noche && !inv) await Promise.all([extra(M, ELENCO.clientes[0], {...f.marcas.vereda, tramos: [[0, 'walk']]}), extra(M, ELENCO.clientes[3], {x: 3.6, y: 0, z: 1.4, ry: -.5, tramos: [[0, 'idle']]})]);
    M.foco.set(0, 2, 0);
    const c = inv ? {pos: [-1.5, 1.7, 7.5], pos2: [-1.2, 1.9, 6.8], mira: [.2, 1.7, 0]} : noche ? {pos: [7, 2.2, 15], pos2: [5.5, 2.4, 14], mira: [.8, 1.6, 2]} : {pos: [-3, 2.6, 18], pos2: [1, 2.8, 17], mira: [0, 2.3, 0]};
    return {dur, camara(t) { mover(M, t, dur, c) }};
  }
  const op = {
    dia: {girando: true, ola: {t0: .2, dt: .08}, app: false},
    noche: {noche: true, vacio: true, girando: [24], reloj: [11, 48]},
    pasillo: {girando: true, ola: {t0: 0, dt: .12}, vacio: true},
    rotas: {inunda: 17, rotas: 4, girando: true, vacio: true},
    cambio: {noche: true, luces: [3, 7], vacio: true, cambio: 'forzada', reloj: [3, 12]},
    mostrador: {app: true, girando: true, bolsas: 14},
    trastienda: {vacio: true, rotas: 2},
    tu: {girando: true, vacio: true}, cctv: {noche: true, luces: [2, 3, 7], vacio: true, cambio: 'forzada', reloj: [3, 12]}, alta: {girando: true, app: true},
  }[v] ?? {girando: true};
  const h = await setLaundromat(M, op);
  const C = h.camaras;
  if (v === 'noche') { await tu(M, {...h.marcas.dormido, look: 'laundromat', tramos: [[0, 'sit']]});
    M.foco.set(-5.4, 1, 2.6); return {dur, camara(t) { mover(M, t, dur, {pos: [-3.2, 1.9, 9.6], pos2: [-3.9, 1.7, 8.4], mira: [-5.6, .9, 2.6]}) }} }
  if (v === 'pasillo') { M.foco.set(-3, 1, -2.4); return {dur, camara(t) { mover(M, t, dur, {pos: [-8.6, 1.5, -1.35], pos2: [-4.6, 1.5, -1.35], mira: [-3.5, .85, -2.4], mira2: [.5, .85, -2.4]}) }} }
  if (v === 'rotas') { await tu(M, {x: -7.9, y: 0, z: 1.7, ry: .6, look: 'laundromat', tramos: [[0, 'emote-no']]});
    M.foco.set(-6.9, .8, .8); return {dur, camara(t) { mover(M, t, dur, C.frente17) }} }
  if (v === 'cambio') { M.foco.set(6, 1, -5.3); return {dur, camara(t) { mover(M, t, dur, {...C.cambio, pos2: [4.8, 1.5, -2.4]}) }} }
  if (v === 'cctv') { M.foco.set(5, 1, -4); M.cam.fov = C.cctv.fov; M.cam.updateProjectionMatrix(); return {dur, camara(t) { mover(M, t, dur, C.cctv) }} }
  if (v === 'mostrador') { await tu(M, {...h.marcas.detrasMostrador, look: 'laundromat', tramos: [[0, 'interact-left']]});
    M.foco.set(7.4, 1.1, -.5); return {dur, camara(t) { mover(M, t, dur, {...C.mostrador, pos2: [4.0, 1.7, 1.2]}) }} }
  if (v === 'trastienda') { const m = h.marcas;
    await Promise.all([extra(M, ELENCO.inspector, {...m.tecnico, look: {gorro: 'gorra', gorroColor: '#e8505f'}, tramos: [[0, 'crouch']]}), tu(M, {...m.telefono, look: 'laundromat', tramos: [[0, 'idle']]})]);
    M.foco.set(...h.trastienda.centro); return {dur, camara(t) { mover(M, t, dur, h.trastienda.camara) }} }
  if (v === 'tu') { const yo = await tu(M, {x: 1.0, y: 0, z: 4.9, ry: .25, look: 'laundromat', tramos: [[0, 'idle']]});
    M.foco.set(1, 1, 4.9); return {dur, camara(t) { mover(M, t, dur, {pos: [1.9, 1.2, 8.6], pos2: [1.7, 1.15, 8.0], mira: [1.0, .85, 4.9]}) }} }
  if (v === 'alta') { M.foco.set(0, 1, 0); return {dur, camara(t) { mover(M, t, dur, C.alta) }} }
  await tu(M, {...h.frenteLavarropas(19, .8), look: 'laundromat', tramos: [[0, 'idle']]});
  M.foco.set(-1, 1.1, 0);
  return {dur, camara(t) { mover(M, t, dur, {...C.general, pos2: [1.4, 2.7, 12.2]}) }};
}

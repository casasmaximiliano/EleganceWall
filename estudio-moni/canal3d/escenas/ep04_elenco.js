// Hojas de muestra del EP04 (elenco y sets). node foto.js "ep04_elenco&q=borrador&hoja=elenco" out/prueba/ep04/elenco 1
// hoja: elenco | levantadores | caras | socios | multitud | espaldas | kyle   (los sets: ver más abajo)
import * as C from './ep04_comun.js';
const {TU, HAL, TESS, BRANDT, KYLE, DIANE, DUENO_VIEJO, MAMA, PACIENTE, LEVANTADORES, SOCIO, luz, kit, cam} = C;
const Q = new URLSearchParams(location.search);
export const HOJAS = {
    async elenco(M, giro = 0) { luz(M, 'interior', {radio: 9}); M.box(40, .1, 14, '#e6ded2', 0, -.05, 0);
    const L = [[TU, {}], [HAL, {}], [HAL, {baston: true, llavero: true, expr: 'triste'}], [TESS, {}], [BRANDT, {}], [BRANDT, {pesas: true, expr: 'feliz'}], [KYLE, {}], [DIANE, {}], [DUENO_VIEJO, {}], [MAMA, {}], [PACIENTE, {}]];
    for (let i = 0; i < L.length; i++) await L[i][0](M, {x: (i % 6 - 2.5) * 1.5 + (i > 5 ? .75 : 0), y: i > 5 ? 0 : 1.75, z: i > 5 ? 2.4 : 0, ry: giro, tramos: [[0, 'idle']], ...L[i][1]});
    return {dur: 4, camara() { M.cam.position.set(0, 1.9, 11); M.cam.lookAt(0, 1.6, 0) }} },
    espaldas: M => HOJAS.elenco(M, 2.6),
    async levantadores(M) { luz(M, 'interior', {radio: 9}); M.box(40, .1, 14, '#e6ded2', 0, -.05, 0); const m = [0, 1, 2, 3, 4, 5].map(i => ({x: (i - 2) * 1.7, z: 0})); await LEVANTADORES(M, m); await TU(M, {x: -5.1, z: .3, expr: 'wow'}); return {dur: 4, camara() { M.cam.position.set(0, 1.8, 13); M.cam.lookAt(0, 1, 0) }} },
    async caras(M) { luz(M, 'interior', {radio: 9}); M.box(40, .1, 14, '#e6ded2', 0, -.05, 0); const E = ['feliz', 'wow', 'triste', 'shock', 'canchera', 'preocupada', 'cansada', 'dormida', 'neutra', 'ojosCerrados', 'hablando'];
    for (let i = 0; i < 11; i++) await [TU, HAL, TESS, BRANDT, DIANE][i % 5](M, {x: (i % 6 - 2.5) * 1.1 + (i > 5 ? .5 : 0), y: i > 5 ? 0 : 1.5, z: i > 5 ? .2 : 0, expr: E[i]}); return {dur: 4, camara() { M.cam.position.set(0, 1.9, 7.2); M.cam.lookAt(0, 1.55, 0) }} },
    async socios(M) { luz(M, 'interior', {radio: 9}); M.box(40, .1, 14, '#e6ded2', 0, -.05, 0); for (let i = 0; i < 16; i++) await SOCIO(M, i, {x: (i % 8 - 3.5) * 1.4, z: i > 7 ? 2.2 : 0}); return {dur: 4, camara() { M.cam.position.set(0, 3.6, 13); M.cam.lookAt(0, .7, 1) }} },
    async multitud(M) { luz(M, 'interior', {radio: 12}); M.box(40, .1, 24, '#e6ded2', 0, -.05, 0); const g = await C.multitud(M, 44), A = ['idle', 'walk', 'sprint', 'sit', 'jump', 'emote-yes'];
    C.ubicar(g, g.lista.map((_, i) => ({x: (i % 11 - 5) * 1.15, z: -3 + (i / 11 | 0) * 1.7, ry: 0, anim: A[(i / 11 | 0) + (i % 3)]}))); return {dur: 4, camara() { M.cam.position.set(0, 5, 14); M.cam.lookAt(0, .4, 0) }} },
    async kyle(M) { luz(M, 'interior', {radio: 9}); M.box(40, .1, 14, '#e6ded2', 0, -.05, 0); await C.tabletKyle(M, {x: -.5, s: 3, z: 0, exprs: ['feliz', 'shock']}); await TU(M, {x: 1.7, z: 0}); return {dur: 4, camara() { M.cam.position.set(0, 1.3, 6); M.cam.lookAt(.3, .8, 0) }} },
};
export default async function (M) { const s = await import('./ep04_elenco_sets.js').catch(e => { if (!/Failed to fetch|not found|ERR_FILE/i.test(e.message)) throw e; return {HOJAS: {}} }); const H = {...HOJAS, ...s.HOJAS}, h = H[Q.get('hoja') || 'elenco']; if (!h) throw new Error('hoja? ' + Object.keys(H)); return h(M) }

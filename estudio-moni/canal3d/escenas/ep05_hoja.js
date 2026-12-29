// Muestras del EP05 (no son tomas): plano.html?esc=ep05_hoja&hoja=telefonos|obra|cafe|averia|russ|calle|alquiler|invierno|persiana|cam|cocina|elenco|piezas  (&cam=set.nombre &dur=4)
import * as C from './ep05_comun.js';
const Q = new URLSearchParams(location.search), p = {dur: +(Q.get('dur') || 4)}, cam = (M, d) => C.toma(M, p, Q.get('cam') || d);
const HOJAS = {
  async telefonos(M) { const s = await C.setTuLocal(M, {etapa: 'telefonos'}); await C.TU(M, {...s.marcas.centro, x: -2.2}); await C.RAY(M, s.marcas.ray); return cam(M, 'local.general') },
  async obra(M) { const s = await C.setTuLocal(M, {etapa: 'obra', techo: false}); s.piezas.piletas.forEach(q => { q.visible = true }); await C.TU(M, {...s.marcas.balde, tramos: [[0, 'sit']], expr: 'cansada'}); await C.RAY(M, s.marcas.ray); return cam(M, 'local.piso') },
  async cafe(M) { const s = await C.setTuLocal(M, {pizarra: ['63', 'ORDERS A DAY'], op: {circulo: 0}}); await C.TU(M, s.marcas.barista); await C.JUNE(M, {...s.marcas.caja, x: .1}); await C.DOT(M, s.marcas.cliente); return cam(M, 'local.general') },
  async averia(M) { const s = await C.setTuLocal(M); s.piezas.maquina.averia(.5); await C.TECNICO(M, {x: -.3, y: .3, z: -2.5, ry: -.6}); return cam(M, 'local.maquina') },
  async russ(M) { const s = await C.setRuss(M); await C.RUSS(M, {...s.marcas.junto_gancho, x: -2.6}); await C.COREY(M, {...s.marcas.caja, x: -.6}); await C.TU(M, {x: -1.8, z: -.3, ry: 0, expr: 'shock'}); return cam(M, 'russ.general') },
  async calle(M) { const s = await C.setDosLocales(M, {mesas: true}); await C.TU(M, s.marcas.veredaTu); await C.RUSS(M, s.marcas.veredaRuss); await C.DOT(M, s.marcas.medio); return cam(M, 'calle.tresCuartos') },
  async alquiler(M) { const s = await C.setDosLocales(M, {tuEtapa: 'alquiler'}); await C.TU(M, {...s.marcas.veredaTu, ry: Math.PI}); return cam(M, 'calle.tu') },
  async invierno(M) { await C.setDosLocales(M, {estacion: 'invierno', poster: true}); await C.COREY(M, {x: 3.2, y: .15, z: 19.4, ry: Math.PI}); return cam(M, 'calle.ventanaRuss') },
  async cocina(M) { const s = await C.setCocina(M); s.piezas.canilla.gota(.3); await C.TU(M, {...s.marcas.tu, tramos: [[0, 'sit']]}); return cam(M, 'cocina.general') },
  async cam(M) { const c = Q.get('cam'), [s] = c.split('.'); if (s === 'local') { const h = await C.setTuLocal(M, {techo: c !== 'local.piso' ? true : false}); await C.TU(M, h.marcas.barista) } else if (s === 'russ') { await C.setRuss(M) } else if (s === 'calle') { const h = await C.setDosLocales(M); await C.TU(M, h.marcas.puertaTu); await C.RUSS(M, h.marcas.puertaRuss); await C.DOT(M, h.marcas.medio) } else { const h = await C.setCocina(M); await C.TU(M, {...h.marcas.tu, tramos: [[0, 'sit']]}) } return cam(M, c) },
  async persiana(M) { await C.setDosLocales(M, {persiana: .5, toldo: .5}); return cam(M, 'calle.tu') },
  async elenco(M) { const K = C.estudio(M, {fondo: '#9bd6c8'}); C.luz(M, 'interior', {radio: 8}); K.bx(16, .05, 6, '#e6ded2', 0, .73, 0);
    const L = [[C.TU, {}], [C.RUSS, {}], [C.COREY, {bebe: true}], [C.DOT, {}], [C.RAY, {}], [C.JUNE, {}], [C.TECNICO, {}]]; let i = 0; for (const [f, o] of L) await f(M, {...o, x: (i++ - 3) * 1.05, y: .76, z: 0});
    C.cochecito(K, {x: 4.0, y: .76, z: .2, ry: -Math.PI / 2 - .6}); return C.va(M, p, [.3, 2.0, 9.6], [0, 1.9, 9.2], [.3, 1.45, 0], [.3, 1.45, 0], {fov: 30}) },
  async piezas(M) { const K = C.estudio(M, {fondo: '#f5a596'});
    C.llavero(K, {x: -1.5, y: 1.2, s: 1.8}); C.delantalDoblado(K, {x: -1.0, y: .75, z: .2}); C.servilleta(K, {x: -.4, y: .752, z: .25, ry: 0}); C.lataBilletes(K, {x: .2, y: .75, z: 0}); C.maquinaChica(K, {x: .95, y: .75, z: -.1}); C.jarroNombre(K, {x: 1.5, y: .85, feo: true, nombre: 'DOT'}); C.sobre(K, {x: -1.1, y: .75, z: .7}); C.carpeta(K, {x: 1.5, y: .75, z: .55}); C.binoculares(K, {x: -.4, y: .85, z: .8}); C.vasoCafe(K, {x: .4, y: .75, z: .65, nombre: 'RUSS'}); C.campanita(K, {x: -.5, y: 1.55, z: -.3}); C.delantalColgado(K, {x: 2.1, y: 1.8, z: -.5});
    return C.va(M, p, [0, 2.4, 3.6], [0, 2.3, 3.4], [0, .95, 0], [0, .95, 0], {fov: 36}) }};
export default async function (M) { const h = HOJAS[Q.get('hoja') || 'elenco']; if (!h) throw new Error('hoja? ' + Object.keys(HOJAS)); return h(M) }

// Muestras del EP07 (no son tomas): plano.html?esc=ep07_hoja&hoja=comedor|navidad|garaje|deposito|mapa|descanso|puertas|gomeria|lavanderia|motel|taller|danza|ruta|cocina|elenco|maquinas|piezas|insertos  (&cam=set.nombre &dur=4)
import * as C from './ep07_comun.js';
const Q = new URLSearchParams(location.search), p = {dur: +(Q.get('dur') || 4)}, cam = (M, d, o) => C.toma(M, p, Q.get('cam') || d, o);
const sit = [[0, 'sit']];
const HOJAS = {
  async comedor(M) { const s = await C.setComedor(M, {hora: 'interiorNoche'}); await C.TU(M, {...s.marcas.tu, tramos: sit, expr: 'shock'}); await C.BROCK(M, {...s.marcas.brock, tramos: sit}); await C.JEN(M, s.marcas.jen); C.llaves5(C.kit(M), {x: .12, y: 1.0, z: .1}); return cam(M, 'comedor.general') },
  async navidad(M) { const s = await C.setComedor(M, {navidad: true, maquina: true, torta: false, velas: false}); await C.TU(M, {...s.marcas.tuParada}); await C.BROCK(M, {...s.marcas.brockParado, salvavidas: true}); await C.JEN(M, {...s.marcas.jenSilla, tramos: sit}); C.cheque(C.kit(M), {x: .5, y: s.piezas.tapa, z: .2}); return cam(M, 'comedor.general') },
  async garaje(M) { const s = await C.setGaraje(M); await C.BROCK(M, {...s.marcas.brock, pantuflas: true, expr: 'feliz'}); await C.TU(M, {...s.marcas.tu}); C.llaves5(C.kit(M), {x: .2, y: 1.0, z: -.9, s: 1.4}); return cam(M, 'garaje.general') },
  async deposito(M) { const s = await C.setDeposito(M); await C.TU(M, {x: -.55, z: .15, ry: Math.PI / 2, expr: 'canchera'}); return cam(M, 'deposito.general') },
  async mapa(M) { const s = await C.setMapaTulsa(M, {pines: 5, nuevos: true, tachado: true}); s.piezas.camion.en(.55); return cam(M, 'mapa.general') },
  async descanso(M) { const s = await C.setDescanso(M, {calor: .9, lector: true}); s.piezas.aire.gotear(0); await C.TU(M, {...s.marcas.lado, expr: 'preocupada'}); await C.OFICINISTA(M, 0, s.marcas.cola[1]); C.notaPegada(C.kit(M), {x: -.75, y: 1.2, z: -1.96}); C.notaPegada(C.kit(M), {x: -.45, y: 1.0, z: -1.96, tipo: 'dibujo'}); return cam(M, 'descanso.general') },
  async puertas(M) { const s = await C.setDescanso(M, {apagada: true, puertas: true, candado: true}); await C.TU(M, {...s.marcas.vidrio, x: -1.3, expr: 'shock'}); return cam(M, 'descanso.puertas') },
  async gomeria(M) { const s = await C.setGomeria(M); await C.DALE(M, s.marcas.dale); await C.TU(M, s.marcas.tu); C.lugnut(C.kit(M), {...s.marcas.lugnut, orejas: 1}); return cam(M, 'gomeria.general') },
  async lavanderia(M) { const s = await C.setLavanderia(M, {precinto: 1}); await C.TU(M, {...s.marcas.tu, expr: 'preocupada'}); const pr = await C.PRUITT(M, s.marcas.pruitt); C.portapapeles(C.kit(M), {x: 1.55, y: .55, z: -.8, ry: -.9, s: .8}); return cam(M, 'lavanderia.general') },
  async motel(M) { const s = await C.setMotel(M); await C.TU(M, s.marcas.tu); return cam(M, 'motel.general') },
  async taller(M) { const s = await C.setTaller(M); await C.TU(M, s.marcas.tu); await C.TECNICO(M, s.marcas.duenio); return cam(M, 'taller.general') },
  async danza(M) { const s = await C.setDanza(M); await C.TU(M, s.marcas.tu); await C.OFICINISTA(M, 2, s.marcas.alumnas[1]); return cam(M, 'danza.general') },
  async ruta(M) { const s = await C.setRuta(M); const K = C.kit(M); const j = await C.JEN(M, {tramos: sit}); s.piezas.camioneta.add(j); j.position.set(.45, .72, -.3); j.rotation.y = Math.PI / 2; const t = await C.TU(M, {tramos: sit}); s.piezas.camioneta.add(t); t.position.set(.45, .72, .32); t.rotation.y = Math.PI / 2 - .5; if (Q.get('cam')) s.piezas.pines.forEach(q => { q.visible = true }); return cam(M, 'ruta.general') },
  async cocina(M) { const s = await C.setCocina(M); await C.TU(M, {...s.marcas.tu, tramos: sit, expr: 'cansada'}); C.lataMonedas(C.kit(M), {x: -.42, y: .752, z: .05}); C.libreta(C.kit(M), {x: .05, y: .752, z: .18, s: .8, pagina: 'dale'}); return C.va(M, p, [.9, 1.9, 2.6], [.6, 1.75, 2.2], [0, .95, -.2], [0, .95, -.2], {fov: 34}) },
  async elenco(M) { const K = C.estudio(M, {fondo: '#9bd6c8'}); C.luz(M, 'interior', {radio: 8}); K.bx(16, .05, 6, '#e6ded2', 0, .73, 0);
    const L = [o => C.TU(M, o), o => C.BROCK(M, o), o => C.JEN(M, o), o => C.PRUITT(M, o), o => C.DALE(M, o), o => C.TECNICO(M, o), o => C.GERENTE(M, o), o => C.MUDANCERO(M, 0, o), o => C.OFICINISTA(M, 0, o)];
    for (let i = 0; i < L.length; i++) await L[i]({x: (i - 4.3) * .92, y: .76, z: 0, ry: +(Q.get('ry') || 0)}); C.lugnut(K, {x: 4.4, y: .76, z: .2, ry: -.3, orejas: 1});
    return C.va(M, p, [0, 2.0, 11.0], [0, 1.95, 10.6], [0, 1.45, 0], [0, 1.45, 0], {fov: 30}) },
  async maquinas(M) { const K = C.estudio(M, {fondo: '#ffd9a0'}); K.bx(16, .05, 6, '#e6ded2', 0, .73, 0);
    C.expendedora(K, {x: -2.0, y: .76, calco: 'vencida', precinto: 1}); C.expendedora(K, {x: -.7, y: .76, tipo: 'snacks', lector: true, calco: 'nueva'}); const a = C.expendedora(K, {x: .9, y: .76, abierta: .8}); a.billete(1); const b = C.expendedora(K, {x: 2.3, y: .76, tipo: 'snacks', apagada: true}); b.billete(1);
    return C.va(M, p, [.6, 2.4, 7.0], [.4, 2.3, 6.6], [.1, 1.65, 0], [.1, 1.65, 0], {fov: 34}) },
  async piezas(M) { const K = C.estudio(M, {fondo: '#f5a596'});
    C.llaves5(K, {x: -1.7, y: 1.25, z: .4}); C.lata(K, {x: -1.4, y: .752, z: .4}); C.cajaLatas(K, {x: -1.0, y: .752, z: .2}); C.lataMonedas(K, {x: -.45, y: .752, z: .15}); C.compresor(K, {x: .0, y: .752, z: .3}); C.pelusa(K, {x: .5, y: .752, z: .25}); C.rolloPrecinto(K, {x: .95, y: .9, z: .4}); C.candado(K, {x: 1.25, y: .84, z: .4}); C.lectorRoto(K, {x: 1.65, y: .752, z: .35});
    C.calcomania(K, {x: -1.3, y: 1.75, z: -.5}); C.precinto(K, {x: -.35, y: 2.15, z: -.5}); C.notaPegada(K, {x: .35, y: 1.6, z: -.4}); C.notaPegada(K, {x: .7, y: 1.6, z: -.4, tipo: 'dibujo'}); C.folletoLancha(K, {x: 1.15, y: 1.6, z: -.3}); C.termometro(K, {x: 1.75, y: 1.5, z: -.6, temp: .8}); C.carretilla(K, {x: -2.3, y: .75, z: -.4}); C.portapapeles(K, {x: -.75, y: 1.5, z: -.3});
    return C.va(M, p, [0, 2.5, 4.2], [0, 2.4, 4.0], [0, 1.25, 0], [0, 1.25, 0], {fov: 36}) },
  async insertos(M) { const K = C.estudio(M, {fondo: '#bfd9f0'});
    C.libreta(K, {x: -.9, y: .752, z: .0, pagina: '2000'}); C.libreta(K, {x: .25, y: .752, z: .0, pagina: 'coils'}); C.listaCompras(K, {x: 1.0, y: .752, z: .1}); C.cheque(K, {x: -.8, y: .752, z: .75}); C.servilletaNota(K, {x: 0, y: .752, z: .75}); C.lapicera(K, {x: .7, y: .785, z: .75}); C.ponton(K, {x: -.6, y: 1.3, z: -1.0, s: .6}); C.camioneta(K, {x: 1.25, y: .75, z: -.9, s: .45, ry: -.4, carga: 'carretilla'});
    return C.va(M, p, [0, 3.2, 3.4], [0, 3.1, 3.2], [0, .95, 0], [0, .95, 0], {fov: 36}) }};
export default async function (M) { const h = HOJAS[Q.get('hoja') || 'elenco']; if (!h) throw new Error('hoja? ' + Object.keys(HOJAS)); return h(M) }

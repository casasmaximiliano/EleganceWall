// EP06 (limpieza de casas, Louisville) · lo que comparten ep06_n1, n2 y n3: sets, elenco, utilidades y cámaras. Lo mantiene la sesión principal.
// Tomas: e6a_* (n1, secciones 0–3), e6b_* (n2, 4–6), e6c_* (n3, 7–10). Muestras de cada set: escenas/ep06_hoja.js. Sets: lib/sets_ep06.js.
//
// ============================ API (importar TODO desde acá) ============================
// BASE: kit, P, rnd, T, ease, lerp, u01(t,a,b), D(p), luz(M,preset,{radio}), contraluz, ySentado(alto), enMano(M,o,g=>{},{lado}), derecho(M,o,g), cartelTexto, texCartel, cargarFuentes, PR (lib/props.js), vapor, nieve
// UTILIDADES (las de EP05): va(M,p,A,B,MA,MB,{fov,fn:(t,u)=>{},sacude}) · pop(K,o,t0) · cae(K,o,t0,alto) · suma(o,(t,o)=>{}) · lleva(M,o,'right',obj,[dx,dy,dz]) · pila(K,x,z,alto,parent,y) · estudio(M,{fondo,mesa}) (inserto, tapa a .75)
//   acostar(o, marca) → rota al personaje (marcas con rz, p. ej. sofa.marcas.dormida)
//
// SETS (await; el set ya pone su luz)
//   setAgencia(M,{reloj:[4,55], cajon:0..1, papeles:8, credencial, hora}) · marcas: gail (sentada), gailParada, tu (de pie a la izq. del escritorio), tuFrente (de espaldas), tuSilla, recepcion (TÚ sentada en su escritorio), puerta
//       piezas: reloj.hora(h,m) · cajon.abrir(f) / cajon.iman / cajon.cuaderno · frasco · credencial.visible · telefonos[2].sonar(t0,t1) · carpetas(n 0..14) · silla (vencida)
//   setLois(M,{manchas:0..1, silla, hora}) · marcas: tu (detrás de la isla), lois, loisSilla, piedra, senator (sobre la isla), isla · piezas: manchas(f), foto (HAROLD), tapa (.762)
//   setVereda(M,{hora:'manana'|'atardecer'|'noche'|'invierno', limonada, auto:'tu'|'tasha', autoX, iman:'tu'|'gail', capo, carga})
//       marcas: puerta/lois (en el umbral), frentePuerta (de espaldas), porcheTu, porcheLois, vereda, junto_auto, imanIzq/imanDer (a los lados del imán), ventana (para SENATOR detrás del vidrio)
//       piezas: casas[0..2].abrir(f) (la 1 es la de Lois) · auto · limonada
//   setSofa(M,{hora:'interior'|'interiorNoche', manta:false}) · marcas: sentadaTu, sentadaTasha, dormida (usar acostar), tasha, parada · piezas: manta.tapar(f), almohadon (se corre con .position.x)
//   setPriya(M) · marcas: priya (sentada), tu, tuSilla, registradora · piezas: bol, caja, registradora, tapa (.75)
//   setMapa(M,{pines}) · piezas: pines[0..39] (desde lo de Lois hacia afuera; usar pop), casas[i].apagar(bool), lois
//   setCocina(M,{cifra:'500', hora}) → la cocina de noche de EP05 sin lata ni servilleta (cuentas, billetes, la mesa de TASHA; cifra = calculadora). marcas: tu (sentada)
//
// ELENCO (await NOMBRE(M,{x,y,z,ry,tramos,expr}) → Object3D; marcas con ...marcas.xxx)
//   TU      look 'limpieza' (def: guantes amarillos + mochila de rociadores) · 'casa' (sin nada) · 'oficina' (saco) · munequera: true (dic./enero)
//   GAIL    58, rodete castaño con canas, saco ciruela, anteojos con cadenita: o.userData.anteojos.bajar(f 0..1)
//   LOIS    79, pelo blanco-lila, cárdigan verde, perlas, anteojitos
//   TASHA   pelo fucsia oscuro, buzo violeta, uñas larguísimas: cortas: true (final) o o.userData.unas.visible=false
//   PRIYA   pelo negro, suéter mostaza, anteojos
//   PIEDRA  el hombre de la piedra: delantal gris con polvo, visera (mudo)
//   MECANICO overol azul oscuro, gorra roja (mudo)
//   SENATOR el gato: senator(kit(M),{...marcas.senator, s}) → g.mirar(yaw,pitch)
//   Expresiones: feliz · wow · triste · shock · canchera · preocupada · cansada · dormida · neutra · ojosCerrados · hablando. cara(M,o,expr); const f = caras(M,o,[...]); f(expr)
//
// PIEZAS (todas (K, o) con o = {x,y,z,ry,rx,s,parent}): rociador{etiqueta:'NO STONE'|null} (g.roja(v)), rocio{desde,hasta,veces:[t]}, aspiradora, caddy, guantes, balde, trapeador, linterna{int,luz}, billete100, volante{lineas},
//   credencial, frascoAlmendras, almendra, iman{quien:'gail'|'tu',w}, cuadernoGail{cerrado}, hojaGanancia, bolPretzels, pretzel, cajaZapatos, cajaJuguete, calendarioPretzel (g.mes(m)), celular (g.chat/llamada/recibido),
//   libretaMillas (g.millas(n)), factura (g.impuesto(f)), tablero (g.luces(on)), volanteAuto, alternador, sobre{texto:'CAR'}, tuAuto{capo,iman,carga} (g.capo(f), g.ruedas(a), g.asiento), autito{aspiradora} (g.asiento, g.aspiradora)
//
// CÁMARAS  toma(M,p,'set.nombre',{fn, dx, dy, dz, k}) (dx/dy/dz corren cámara y mira; k<1 acerca) · CAMARAS: agencia.{general,gail,cara,cajon,reloj,escritorio,tu,recepcion,puerta}
//          lois.{general,isla,mancha,cenital,tu,lois,silla,senator} · vereda.{general,puerta,porche,ventana,calle,auto,iman} · sofa.{general,dos,dormida,tasha} · priya.{general,cara,escritorio,registradora,tu} · mapa.{general,lois,cenital}
// ENCUADRE: arriba a la izquierda va la caja y arriba a la derecha el recibo (HUD); y > 880 es del subtítulo. Caras y carteles, fuera de esas tres zonas.
import {kit, P, rnd} from '../lib/kit.js';
import {T} from '../lib/iconos.js';
import * as PR from '../lib/props.js';
import {luz, contraluz} from '../lib/luces.js';
import {vapor, nieve} from '../lib/particulas.js';
import {tu, ySentado, PANUELO, LOOKS} from '../lib/tu.js';
import {cargarFuentes, texCartel, trapeador, linterna} from '../lib/sets_lavanderia.js';
import {balde} from '../lib/sets_servicios.js';
import {setCocinaEP05, sobre} from '../lib/sets_ep05.js';
import {enMano} from './mini_comun.js';
import {cara, caras, persona04, derecho, SOCIO, multitud, ubicar, poner} from './ep04_comun.js';
import {cartelTexto, u01, D, ease, lerp} from './ep03_comun.js';
import {va, pop, cae, suma, lleva, pila, estudio} from './ep05_comun.js';
import {setAgencia, setLois, setVereda, setSofa, setPriya, setMapa} from '../lib/sets_ep06.js';
export * from '../lib/sets_ep06.js';
export {kit, P, rnd, T, PR, luz, contraluz, vapor, nieve, ySentado, sobre, balde, trapeador, linterna, cargarFuentes, texCartel, enMano, cara, caras, derecho, SOCIO, multitud, ubicar, poner, cartelTexto, u01, D, ease, lerp, va, pop, cae, suma, lleva, pila, estudio};

const PI = Math.PI;
// la cocina de noche de EP05 sin lata ni servilleta, y con la calculadora en 500 (en EP05 decía 80,000)
export const setCocina = (M, o = {}) => setCocinaEP05(M, {lata: false, servilleta: false, cifra: '500', ...o});
export const acostar = (o, m) => { o.position.set(m.x, m.y, m.z); o.rotation.set(0, m.ry ?? 0, m.rz ?? 0); return o };
// ================= elenco =================
const en = (o, n) => ({parent: o.getObjectByName(n)});
function anteojos(K, o, c = P.tinta, {cadena = false} = {}) { const g = K.grupo(0, 0, 0, en(o, 'head')); for (const s of [-1, 1]) { K.to(.046, .007, c, s * .072, .14, .195, {parent: g}); if (cadena) { K.cy(.004, .11, '#f2c23a', s * .19, .085, .13, {parent: g, rz: -s * .28, seg: 6}); K.cy(.004, .1, '#f2c23a', s * .155, .02, .14, {parent: g, rz: s * .75, seg: 6}); for (let i = 0; i < 3; i++) K.sp(.008, '#f2c23a', s * (.205 - i * .02), .045 - i * .018, .135 + i * .004, {parent: g, seg: 8}) } } K.bx(.052, .008, .008, c, 0, .148, .195, {parent: g});
  g.bajar = f => { g.position.y = -.055 * f; g.position.z = .012 * f }; o.userData.anteojos = g; return g }

export const TU = async (M, {expr = 'feliz', look = 'limpieza', munequera = false, ...o} = {}) => { const L = typeof look === 'string' ? LOOKS[look] : look;
  const p = await tu(M, {look: {...L, munequera}, ...o}); p.userData.estilo = {pestanas: true}; cara(M, p, expr); return p };
export async function GAIL(M, {expr = 'neutra', ...o} = {}) { const piel = '#e3a87e', pelo = '#8a6152', saco = '#7a3f6b';
  const p = await persona04(M, 'mini_female_d', {expr, estilo: {ceja: '#6b4a40', pestanas: true, arrugas: true}, h: 1.58, ...o,
    tinte: {c: {'11,3': pelo, '15,3': piel, '9,3': '#d9d4dc'}, b: {'3,3': saco, '9,3': '#f2c23a', '1,3': '#3a3040', '15,3': piel}}});
  const K = kit(M), t = en(p, 'torso'); K.rb(.062, .14, .012, '#f6f0e4', 0, .085, .113, {...t, rad: .004}); for (const s of [-1, 1]) K.rb(.034, .13, .012, '#5f2f55', s * .046, .095, .118, {...t, rad: .004, rz: s * .28}); anteojos(K, p, '#2b2f3d', {cadena: true}); return p }
export async function LOIS(M, {expr = 'neutra', ...o} = {}) { const piel = '#efbd9b', pelo = '#e6e0f2', vd = '#5f9a6a';
  const p = await persona04(M, 'mini_female_f', {expr, estilo: {ceja: '#cfc9da', pestanas: true, arrugas: true}, h: 1.38, ancho: 1.04, ...o,
    tinte: {c: {'13,3': pelo, '11,3': pelo, '15,3': piel, '15,2': piel}, b: {'15,3': piel, '14,3': piel, '1,3': vd, '5,2': vd, '7,3': vd, '11,2': '#8a6f9e', '15,2': '#f4efe6', '3,3': '#5a4a6a'}}});
  const K = kit(M), t = en(p, 'torso'); for (let i = 0; i < 11; i++) { const a = PI * (.08 + i * .084); K.sp(.013, '#fdfaf2', -Math.cos(a) * .09, .165 - Math.sin(a) * .055, .118, {...t, seg: 8}) } anteojos(K, p, '#c9a24a'); return p }
export async function TASHA(M, {expr = 'canchera', cortas = false, ...o} = {}) { const piel = '#a86f50', pelo = '#a8246a', bz = '#8b5fd0';
  const p = await persona04(M, 'mini_female_c', {expr, quitarB: ['9,3', .07], estilo: {ceja: '#4a1f35', pestanas: true}, h: 1.52, ...o,
    tinte: {c: {'3,3': pelo, '9,2': '#ffd23f', '11,3': piel}, b: {'11,2': bz, '9,2': '#ffd23f', '11,3': piel, '10,3': piel, '9,3': '#35304a', '3,3': '#35304a', '15,3': '#f4f2fa'}}});
  const K = kit(M), un = []; for (const s of [-1, 1]) { const a = p.getObjectByName(s < 0 ? 'arm-right' : 'arm-left'), g = K.grupo(s * .29, -.006, .016, {parent: a}); for (let i = 0; i < 4; i++) K.co(.011, .085, ['#2fc0b0', '#ffd23f', '#ff5f8f', '#2fc0b0'][i], s * .045, -.012, -.03 + i * .022, {parent: g, rz: -s * PI / 2, seg: 8}); un.push(g) }
  const unas = {set visible(v) { un.forEach(g => { g.visible = v }) }, get visible() { return un[0].visible }}; unas.visible = !cortas; p.userData.unas = unas; return p }
export async function PRIYA(M, {expr = 'neutra', ...o} = {}) { const piel = '#b97a52', pelo = '#221c26', mz = '#d9992b';
  const p = await persona04(M, 'mini_female_e', {expr, estilo: {ceja: pelo, pestanas: true}, h: 1.52, ...o, tinte: {c: {'1,3': pelo, '15,3': piel}, b: {'9,3': mz, '7,3': mz, '11,3': mz, '11,2': piel, '1,3': '#4a4f63', '15,3': piel}}});
  anteojos(kit(M), p, '#2b2f3d'); return p }
export async function PIEDRA(M, {expr = 'neutra', ...o} = {}) { const piel = '#d99a72', pelo = '#6d7078';
  const p = await persona04(M, 'mini_male_b', {expr, estilo: {ceja: pelo}, h: 1.66, ancho: 1.1, look: {delantal: '#8d929c', gorro: 'visera', gorroColor: '#5b6475'}, ...o, tinte: {c: {'11,3': pelo, '13,3': pelo, '15,3': piel}, b: {'14,3': piel, '15,3': piel, '9,2': '#c9b79a', '11,2': '#5f6f86', '11,3': '#4a3a30'}}});
  const K = kit(M), t = en(p, 'torso'); for (const [x, y] of [[-.05, .02], [.03, .06], [.06, -.01]]) K.sp(.014, '#e9e6de', x, y, .121, {...t, s: [1.4, .8, .3]}); return p }
export async function MECANICO(M, {expr = 'neutra', ...o} = {}) { const piel = '#a86f50', az = '#2f4a75';
  const p = await persona04(M, 'mini_male_e', {expr, quitar: ['7,3', '9,3'], estilo: {ceja: '#2a2226'}, h: 1.64, ancho: 1.1, look: {gorro: 'gorra', gorroColor: '#d8343f'}, ...o, tinte: {c: {'13,3': '#2a2226', '15,3': piel}, b: {'9,3': az, '5,2': az, '1,3': '#4a3a30', '3,3': '#3a2f28'}}});
  const K = kit(M), t = en(p, 'torso'); K.rb(.09, .04, .008, '#ffffff', -.05, .11, .117, {...t, rad: .004}); for (const s of [-1, 1]) K.sp(.022, '#2a2f38', s * .08, .01, .114, {...t, s: [1.3, .8, .4]}); return p }

// ================= cámaras =================
// [desde, hasta, mira desde, mira hasta, fov]
export const CAMARAS = {
  agencia: {
    general: [[.9, 2.2, 6.6], [.2, 2.05, 5.8], [-.3, 1.2, -.6], [-.2, 1.2, -.6], 36],
    gail: [[.9, 1.7, 3.2], [.45, 1.6, 2.7], [0, 1.12, -.5], [0, 1.12, -.5], 32],
    cara: [[.4, 1.4, 1.6], [.2, 1.38, 1.3], [0, 1.18, -.7], [0, 1.18, -.7], 30],
    cajon: [[2.9, 2.15, 1.5], [2.6, 2.0, 1.1], [1.55, .62, -.12], [1.55, .62, -.1], 28],
    reloj: [[1.3, 2.1, .4], [1.55, 2.2, -.4], [1.65, 2.3, -3.1], [1.65, 2.3, -3.1], 30],
    escritorio: [[.1, 2.5, 1.9], [0, 2.25, 1.55], [-.1, .75, .0], [-.1, .75, 0], 32],
    tu: [[.9, 1.6, 3.3], [.3, 1.5, 2.8], [-.9, 1.05, .1], [-.95, 1.05, .1], 32],
    recepcion: [[-2.2, 2.0, 3.4], [-2.8, 1.85, 2.8], [-3.0, 1.05, -.4], [-3.0, 1.05, -.4], 32],
    puerta: [[1.0, 1.8, 3.0], [1.4, 1.75, 2.4], [2.9, 1.1, -2.4], [3.1, 1.1, -2.4], 32]},
  lois: {
    general: [[1.4, 2.3, 5.8], [.5, 2.15, 5.1], [.1, 1.0, -.6], [.1, 1.0, -.6], 36],
    isla: [[.7, 2.1, 3.2], [.2, 1.95, 2.7], [0, .9, -.3], [0, .9, -.3], 34],
    mancha: [[.45, 1.65, 1.25], [.1, 1.5, 1.0], [0, .76, -.02], [0, .76, -.02], 32],
    cenital: [[.1, 3.3, 1.0], [-.1, 3.0, .8], [0, .76, -.02], [0, .76, -.02], 32],
    tu: [[.45, 1.5, 2.0], [0, 1.45, 1.7], [-.15, 1.05, -.8], [-.15, 1.05, -.8], 30],
    lois: [[.2, 1.5, 2.3], [.5, 1.42, 1.9], [1.5, .98, -.15], [1.5, .98, -.15], 30],
    silla: [[-.3, 1.8, 3.6], [.1, 1.7, 3.1], [1.4, .9, .1], [1.4, .9, .1], 34],
    senator: [[-.3, 1.35, 1.5], [-.55, 1.25, 1.15], [-.9, 1.0, -.1], [-.9, 1.0, -.1], 30]},
  vereda: {
    general: [[2.6, 2.5, 11.5], [.8, 2.3, 10.2], [0, 1.5, -1.2], [0, 1.5, -1.2], 36],
    puerta: [[1.6, 1.6, 3.3], [.9, 1.5, 2.6], [.3, 1.15, -1.2], [.3, 1.15, -1.2], 32],
    porche: [[.8, 2.0, 4.6], [-.2, 1.85, 3.9], [-.6, 1.05, -.8], [-.6, 1.05, -.8], 34],
    ventana: [[-.3, 1.55, 2.0], [-.7, 1.5, 1.4], [-1.05, 1.3, -1.45], [-1.05, 1.3, -1.45], 30],
    calle: [[-6.5, 2.4, 8.5], [-4.0, 2.2, 8.0], [-2.2, 1.2, -.8], [-.8, 1.2, -.8], 36],
    auto: [[4.4, 2.0, 7.6], [3.6, 1.85, 6.8], [2.8, 1.0, 2.3], [2.8, 1.0, 2.3], 34],
    iman: [[3.6, 1.7, 7.0], [3.2, 1.55, 6.4], [2.9, .75, 3.0], [2.9, .72, 3.0], 32]},
  sofa: {
    general: [[1.1, 2.1, 5.0], [.4, 1.9, 4.3], [0, 1.0, -.9], [0, 1.0, -.9], 36],
    dos: [[.6, 1.55, 3.0], [.2, 1.45, 2.5], [0, .98, -.85], [0, .98, -.85], 34],
    dormida: [[.7, 1.9, 2.5], [.2, 1.7, 2.1], [0, .7, -.8], [0, .7, -.8], 34],
    tasha: [[-.3, 1.55, 2.4], [-.7, 1.45, 2.0], [-1.5, 1.1, -.2], [-1.5, 1.1, -.2], 30]},
  priya: {
    general: [[1.1, 2.1, 5.2], [.3, 1.95, 4.5], [0, 1.2, -.8], [0, 1.2, -.8], 36],
    cara: [[.5, 1.45, 1.8], [.25, 1.4, 1.5], [0, 1.15, -.75], [0, 1.15, -.75], 30],
    escritorio: [[.15, 2.3, 2.1], [0, 2.1, 1.75], [0, .75, 0], [0, .75, 0], 34],
    registradora: [[1.2, 1.7, .9], [1.6, 1.55, .1], [1.9, 1.2, -2.48], [1.9, 1.2, -2.48], 30],
    tu: [[.6, 1.65, 2.9], [0, 1.55, 2.5], [-1.3, 1.05, .2], [-1.35, 1.05, .2], 32]},
  mapa: {
    general: [[1.6, 6.2, 7.4], [.6, 5.6, 6.4], [0, 0, -.2], [0, 0, -.2], 36],
    lois: [[.5, 2.6, 4.0], [-.2, 2.2, 3.2], [-.75, .3, .4], [-.75, .3, .4], 32],
    cenital: [[.1, 10.5, 2.4], [-.1, 9.6, 2.0], [0, 0, .1], [0, 0, .1], 36]}};
export function toma(M, p, nombre, {fn = null, sacude = null, dx = 0, dy = 0, dz = 0, k = 1} = {}) { const [s, n] = nombre.split('.'), c = CAMARAS[s]?.[n]; if (!c) throw new Error('camara? ' + nombre);
  const [A, B, MA, MB, fov] = c, d = [dx, dy, dz], mv = a => a.map((v, i) => v + d[i]), pos = (a, m) => mv(m.map((v, i) => v + (a[i] - v) * k));
  return va(M, p, pos(A, MA), pos(B, MB), mv(MA), mv(MB), {fov, fn, sacude}) }

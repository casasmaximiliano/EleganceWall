// EP07 (expendedoras, Tulsa) · lo que comparten ep07_n1, n2 y n3: sets, elenco, utilidades y cámaras. Lo mantiene la sesión principal.
// Tomas: e7a_* (n1, secciones 0–3), e7b_* (n2, 4–6), e7c_* (n3, 7–10). Muestras de cada set: escenas/ep07_hoja.js. Sets: lib/sets_ep07.js.
//
// ============================ API (importar TODO desde acá) ============================
// BASE: kit, P, rnd, T, PR (lib/props.js), ease, lerp, u01(t,a,b), D(p), luz(M,preset,{radio}), contraluz, ySentado(alto), enMano(M,o,g=>{},{lado}), derecho(M,o,g), cartelTexto, texCartel, cargarFuentes, vapor, nieve, VEND (colores)
// UTILIDADES: va(M,p,A,B,MA,MB,{fov,fn:(t,u)=>{},sacude}) · pop(K,o,t0) · cae(K,o,t0,alto) · suma(o,(t,o)=>{}) · lleva(M,o,'right',obj,[dx,dy,dz]) · pila(K,x,z,alto,parent,y) · estudio(M,{fondo,mesa}) (inserto, tapa a .75) · acostar(o, marca)
//
// SETS (await; el set ya pone su luz). Devuelven {marcas, piezas}
//   setComedor(M,{velas:true, torta:true, navidad, maquina, hora:'interiorNoche'}) · marcas tu (sentada), tuParada, brock, brockParado, jen (parada), jenSilla, sillon, maquina · piezas torta, velas, platos, maquina, tapa(.766)
//   setGaraje(M,{carga:'carretilla'|null, hora}) · marcas brock, reposera, tu, llaves[x,y,z] · piezas camioneta
//   setDeposito(M) · marcas tu (detrás del carro), frente · piezas carro (mover .position.x), torres
//   setMapaTulsa(M,{pines:0..5, nuevos, tachado, camion:false}) · piezas pines[0..4] (call A, call B, gomería, lavandería, motel; usar pop), nuevos.chapa/danza, lugares{call,gomeria,lavanderia,motel,chapa,danza}, camion.en(u), tachar(f)
//   setDescanso(M,{calor 0..1, puertas, candado, apagada, lector, calco}) (call center) · marcas frente, lado, tecnico (acostado: acostar), gerente, vidrio (TÚ pegada al vidrio), cola[3] · piezas bebidas, snacks, termometro.temp(f), aire.gotear(t0), puertas, cadena, candado
//   setGomeria(M,{calco,lector}) · marcas dale, tu, lugnut, maquinaF · piezas maquina
//   setLavanderia(M,{calco:'vencida', precinto 0..1, tipo}) · marcas tu, pruitt, maquinaF · piezas maquina, tambores
//   setMotel(M,{hora:'noche'|'atardecer'|'manana'}) · marcas tu, maquinaF · piezas maquina, cartel
//   setTaller(M) · marcas tu, duenio · piezas maquina        setDanza(M) · marcas tu, alumnas[2] · piezas maquina
//   setRuta(M,{vel}) (cierre: la camioneta con la máquina atada, el mundo pasa) · piezas camioneta, pines[5] (grandes, ocultos: pop al subir la cámara)
//   setCocina(M,{cifra, hora}) → la cocina de noche de EP05 sin servilleta y sin lata de billetes (usar lataMonedas). marcas tu (sentada); mesa .75
//   setVereda(M,{hora, auto:null, ...}) (EP06: para TÚ al teléfono en la vereda; pasar auto:null)
//
// ELENCO (await NOMBRE(M,{x,y,z,ry,tramos,expr}) → Object3D; marcas con ...marcas.xxx)
//   TU      look 'vending' (def: riñonera con monedas + llavero de cinco llaves) · 'casa'
//   BROCK   cuñado: chaleco de pesca (11 bolsillos), folleto de lancha asomando. chaleco/folleto: false · pantuflas · antifaz (o.userData.antifaz.visible) · salvavidas
//   JEN     hermana: pelo cobrizo, suéter verde, almohadilla térmica en la espalda (almohadilla: false en el flashback), lapicera violeta enganchada (lapicera: false)
//   PRUITT  inspector: bigote, anteojos, camisa celeste, corbata, credencial, rollo de precinto en la cadera (rollo: false)
//   DALE    gomería: grandote, gorra, overol, barba       TECNICO (overol gris, gorra) · GERENTE (saco) · MUDANCERO(M,i,o) · OFICINISTA(M,i,o) (con auriculares)
//   LUGNUT  el perro: lugnut(kit(M), {...marcas.lugnut, orejas 0..1}) → g.orejas(f), g.mirar(yaw,pitch), g.cabeza
//   Expresiones: feliz · wow · triste · shock · canchera · preocupada · cansada · dormida · neutra · ojosCerrados · hablando. cara(M,o,expr); const f = caras(M,o,[...]); f(expr)
//
// PIEZAS (todas (K, o) con o = {x,y,z,ry,rx,rz,s,parent})
//   expendedora{tipo:'bebidas'|'snacks', color, calco, lector, precinto, abierta, apagada} → g.abrir(f), .calco(e), .sellar(f), .lector(v,verde), .encendida(v), .billete(f), .caer(t0), .vaciar(n), .puntos, .puerta
//   calcomania{estado:'vencida'|'nueva', w} (g.despegar(f)) · precinto{w,h} (g.estirar(f)) · rolloPrecinto · portapapeles · lata{color} (g.abollar(f)) · cajaLatas{nx,nz,color} · llaves5 · moneda · lataMonedas (g.nivel(f))
//   libreta{pagina:'2000'|'dale'|'coils'|'notas'|'cuenta'|'blanco', izq, cerrada} (g.pagina(n,f), g.cerrar(f)) · listaCompras · lapicera (g.clic(t0)) · servilletaNota{texto} (g.escribir(f)) · servilleta (EP05, {filas}) · cheque{monto} · sobre{texto} (EP05)
//   folletoLancha · ponton · candado (g.cerrar(f)) · cadena{w} · carretilla · camioneta{carga, faros} (g.ruedas(a), g.hundir(f), g.caja, g.maquina) · termometro (g.temp(f)) · compresor · pelusa · notaPegada{tipo:'why'|'dibujo'} · neumaticos{n} · destornillador · lectorRoto · placa(K,lineas,w,h,o)
//   billete100, celular (g.chat/llamada/recibido) (de EP06) · PR.relojPared(K,{h,m}) · cepillo (lib/sets_servicios)
//
// CÁMARAS  toma(M,p,'set.nombre',{fn, dx, dy, dz, k}) (dx/dy/dz corren cámara y mira; k<1 acerca) · CAMARAS: comedor.{general,mesa,torta,brock,tu,jen,sillon,maquina} · garaje.{general,brock,reposera,camioneta}
//          deposito.{general,carro} · mapa.{general,cenital,ruta} · descanso.{general,maquinas,bebidas,termometro,puertas,candado,vidrio} · gomeria.{general,perro,maquina,dale}
//          lavanderia.{general,maquina,calco,pruitt} · motel.{general,maquina,cartel} · taller.general · danza.general · ruta.{general,alta}
// ENCUADRE: arriba a la izquierda va la caja y arriba a la derecha el recibo (HUD); y > 880 es del subtítulo. Caras y carteles, fuera de esas tres zonas.
import {kit, P, rnd} from '../lib/kit.js';
import {T} from '../lib/iconos.js';
import * as PR from '../lib/props.js';
import {luz, contraluz} from '../lib/luces.js';
import {vapor, nieve} from '../lib/particulas.js';
import {tu, ySentado, LOOKS} from '../lib/tu.js';
import {cargarFuentes, texCartel} from '../lib/sets_lavanderia.js';
import {cepillo} from '../lib/sets_servicios.js';
import {setCocinaEP05, sobre, servilleta} from '../lib/sets_ep05.js';
import {setVereda, billete100, celular} from '../lib/sets_ep06.js';
import {enMano} from './mini_comun.js';
import {cara, caras, persona04, derecho} from './ep04_comun.js';
import {cartelTexto, u01, D, ease, lerp} from './ep03_comun.js';
import {va, pop, cae, suma, lleva, pila, estudio} from './ep05_comun.js';
export * from '../lib/sets_ep07.js';
export {kit, P, rnd, T, PR, luz, contraluz, vapor, nieve, ySentado, sobre, servilleta, setVereda, billete100, celular, cepillo, cargarFuentes, texCartel, enMano, cara, caras, derecho, cartelTexto, u01, D, ease, lerp, va, pop, cae, suma, lleva, pila, estudio};

const PI = Math.PI;
export const setCocina = (M, o = {}) => setCocinaEP05(M, {lata: false, servilleta: false, cifra: '2,000', ...o});
export const acostar = (o, m) => { o.position.set(m.x, m.y, m.z); o.rotation.set(0, m.ry ?? 0, m.rz ?? 0); return o };

// ================= elenco =================
const en = (o, n) => ({parent: o.getObjectByName(n)});
const bigote = (K, o, c) => { for (const s of [-1, 1]) K.rb(.055, .024, .014, c, s * .028, .088, .172, {...en(o, 'head'), rad: .008, rz: -s * .22}) };
function anteojos(K, o, c = P.tinta) { const g = K.grupo(0, 0, 0, en(o, 'head')); for (const s of [-1, 1]) K.to(.045, .007, c, s * .072, .14, .193, {parent: g}); K.bx(.055, .008, .008, c, 0, .148, .193, {parent: g}); return g }
function overol(K, o, c) { const t = en(o, 'torso'); K.rb(.17, .13, .014, c, 0, .055, .114, {...t, rad: .01}); for (const s of [-1, 1]) { K.bx(.026, .1, .012, c, s * .06, .15, .112, t); K.sp(.009, P.manteca, s * .06, .112, .124, t) } }

export const TU = async (M, {expr = 'feliz', look = 'vending', ...o} = {}) => { const p = await tu(M, {look, ...o}); p.userData.estilo = {pestanas: true}; cara(M, p, expr); return p };
export async function BROCK(M, {expr = 'canchera', chaleco = true, folleto = true, pantuflas = false, antifaz = false, salvavidas = false, ...o} = {}) { const piel = '#e8ad88', pelo = '#c99a4e';
  const p = await persona04(M, 'mini_male_f', {expr, quitarB: ['3,3', .06], estilo: {ceja: '#9a7434'}, h: 1.68, ancho: 1.08, ...o, tinte: {c: {'1,3': pelo, '11,3': piel}, b: {'11,3': piel, '3,2': '#3f7fb5', '1,3': '#8a7a5c', '15,3': '#c9b184', '3,3': pantuflas ? '#a45bd6' : '#5a3f33'}}});
  const K = kit(M), t = en(p, 'torso'), ch = '#b8a46a', os = '#8f7c48';
  if (chaleco && !salvavidas) { for (const s of [-1, 1]) { K.rb(.09, .2, .024, ch, s * .082, .065, .113, {...t, rad: .008}); K.rb(.03, .2, .21, ch, s * .128, .065, .01, {...t, rad: .008}) } K.rb(.26, .2, .028, ch, 0, .065, -.1, {...t, rad: .01});
    for (const [x, y, w] of [[-.085, .125, .05], [.085, .125, .05], [-.104, .07, .036], [-.062, .07, .036], [.062, .07, .036], [.104, .07, .036], [-.09, .018, .064], [.09, .018, .064], [-.135, .05, .02], [.135, .05, .02], [.06, .165, .032]]) { K.rb(w, .036, .014, os, x, y, .127, {...t, rad: .005}); K.rb(w, .008, .006, ch, x, y + .016, .135, {...t, rad: .002}) } }
  if (folleto && !salvavidas) { const f = K.grupo(.096, .052, .14, {...t, rz: -.22}); K.rb(.062, .085, .006, '#ffffff', 0, .02, -.004, {parent: f, rad: .002}); K.panel(.056, .078, texCartel(K, [{t: 'BOAT', col: '#123a66'}, {t: '⛵', col: '#1f7fc0'}], {w: 220, h: 300, fondo: '#9fdcf5'}), 0, .02, .001, {parent: f, ei: .4}) }
  if (salvavidas) { const n = '#ff7a1a'; for (const s of [-1, 1]) { K.rb(.105, .21, .07, n, s * .068, .07, .125, {...t, rad: .032}); K.rb(.035, .2, .21, n, s * .135, .07, .01, {...t, rad: .015}) } K.rb(.27, .21, .06, n, 0, .07, -.1, {...t, rad: .025}); K.to(.075, .03, n, 0, .19, .0, {...t, rx: PI / 2}); for (const y of [.03, .11]) K.rb(.25, .022, .012, '#2b2f3d', 0, y, .162, {...t, rad: .004}) }
  const h = en(p, 'head'), a = K.grupo(0, 0, 0, h); K.rb(.25, .075, .03, '#3d4d86', 0, .142, .2, {parent: a, rad: .03}); K.bx(.4, .018, .01, '#2a3560', 0, .15, .185, {parent: a}); a.visible = antifaz; p.userData.antifaz = a; return p }
export async function JEN(M, {expr = 'neutra', almohadilla = true, lapicera: lap = true, ...o} = {}) { const piel = '#e8ad88', pelo = '#b4552f', vd = '#4f8f6a';
  const p = await persona04(M, 'mini_female_e', {expr, estilo: {ceja: '#8a3f24', pestanas: true, pecas: true}, h: 1.52, ...o, tinte: {c: {'1,3': pelo, '15,3': piel}, b: {'9,3': vd, '7,3': vd, '11,3': vd, '11,2': piel, '1,3': '#4a5a7a', '15,3': piel}}});
  const K = kit(M), t = en(p, 'torso');
  if (almohadilla) { const r = '#ff6f8f'; K.rb(.2, .14, .05, r, 0, .045, -.135, {...t, rad: .024}); for (let i = 0; i < 3; i++) K.rb(.17, .008, .006, '#ffd0da', 0, .01 + i * .035, -.163, {...t, rad: .002}); K.rb(.278, .034, .236, '#d9547a', 0, .018, .002, {...t, rad: .01}); K.to(.075, .007, '#eef2f7', .13, -.005, -.11, {...t, arc: PI, rz: -PI / 2, ry: .5}) }
  if (lap) { K.rb(.018, .075, .018, '#6b2fbf', -.05, .125, .124, {...t, rad: .008, rz: .12}); K.rb(.007, .045, .006, '#d7dbe3', -.047, .13, .135, {...t, rad: .002, rz: .12}) }
  return p }
export async function PRUITT(M, {expr = 'neutra', rollo = true, ...o} = {}) { const piel = '#c98a62', pelo = '#5b5560';
  const p = await persona04(M, 'mini_male_e', {expr, quitar: ['7,3', '9,3'], estilo: {ceja: '#4a4550', arrugas: true}, h: 1.64, ...o, tinte: {c: {'13,3': pelo, '15,3': piel}, b: {'9,3': '#cfe6ff', '5,2': '#cfe6ff', '1,3': '#4a4f63', '3,3': '#3a2f28'}}});
  const K = kit(M), t = en(p, 'torso'); K.rb(.13, .2, .016, '#cfe6ff', 0, .065, .112, {...t, rad: .007}); K.rb(.036, .13, .012, '#2f4a75', 0, .075, .123, {...t, rad: .004}); K.rb(.05, .056, .008, '#ffffff', .075, .095, .128, {...t, rad: .004}); K.rb(.036, .012, .004, '#2d4f8a', .075, .108, .134, t);
  bigote(K, p, pelo); anteojos(K, p); if (rollo) { K.to(.04, .022, '#d8343f', -.13, -.005, .09, {...t, ry: .7}) } return p }
export async function DALE(M, {expr = 'neutra', ...o} = {}) { const piel = '#d99a72', pelo = '#a8a29a';
  const p = await persona04(M, 'mini_male_b', {expr, estilo: {ceja: '#7a746c', arrugas: true}, h: 1.68, ancho: 1.22, look: {gorro: 'gorra', gorroColor: '#c8402f'}, ...o, tinte: {c: {'11,3': pelo, '13,3': pelo, '15,3': piel}, b: {'14,3': piel, '15,3': piel, '9,2': '#d7dbe3', '11,2': '#3f5f8f', '11,3': '#4a3a30'}}});
  const K = kit(M), h = en(p, 'head'); overol(K, p, '#3f5f8f'); K.rb(.16, .06, .04, pelo, 0, .035, .16, {...h, rad: .025}); bigote(K, p, pelo); return p }
export async function TECNICO(M, {expr = 'neutra', ...o} = {}) { const piel = '#a86f50', gr = '#6d7b8c';
  const p = await persona04(M, 'mini_male_e', {expr, quitar: ['7,3', '9,3'], estilo: {ceja: '#2a2226'}, h: 1.64, ancho: 1.08, look: {gorro: 'gorra', gorroColor: '#2f6b62'}, ...o, tinte: {c: {'13,3': '#2a2226', '15,3': piel}, b: {'9,3': gr, '5,2': gr, '1,3': '#4a3a30', '3,3': '#3a2f28'}}});
  overol(kit(M), p, gr); return p }
export async function GERENTE(M, {expr = 'neutra', ...o} = {}) { const p = await persona04(M, 'mini_male_a', {expr, quitar: ['7,3', '9,3'], estilo: {ceja: '#3a2a20'}, h: 1.66, look: {saco: '#5b4a7a'}, ...o}); return p }
const MUD = ['mini_male_e', 'mini_male_b'];
export async function MUDANCERO(M, i = 0, {expr = 'cansada', ...o} = {}) { return persona04(M, MUD[i % 2], {expr, quitar: i % 2 ? undefined : ['7,3', '9,3'], h: 1.72, ancho: 1.18, look: {gorro: 'vincha', gorroColor: i % 2 ? '#2f6fd0' : '#d8343f', delantal: '#5b6475'}, ...o}) }
const OFI = ['mini_female_c', 'mini_male_a', 'mini_female_f', 'mini_male_d', 'mini_female_d'];
export async function OFICINISTA(M, i = 0, {expr = 'neutra', ...o} = {}) { const p = await persona04(M, OFI[i % 5], {expr, h: 1.58, ...o}); const K = kit(M), h = en(p, 'head'); K.to(.215, .016, '#2b2f3d', 0, .17, 0, {...h, arc: PI}); for (const s of [-1, 1]) K.rb(.05, .1, .08, '#2b2f3d', s * .215, .15, 0, {...h, rad: .022}); K.to(.12, .007, '#2b2f3d', .12, .07, .1, {...h, arc: PI / 2, rx: PI / 2 }); K.sp(.018, '#2b2f3d', .07, .06, .2, h); return p }

// ================= cámaras =================
// [desde, hasta, mira desde, mira hasta, fov]
export const CAMARAS = {
  comedor: {
    general: [[1.0, 2.4, 7.0], [.3, 2.2, 6.2], [-.2, 1.0, -.6], [-.2, 1.0, -.6], 38],
    mesa: [[.7, 2.25, 4.3], [.2, 2.1, 3.8], [0, .95, -.1], [0, .95, -.1], 36],
    torta: [[.5, 1.5, 1.5], [.2, 1.38, 1.2], [0, .88, .05], [0, .88, .05], 30],
    brock: [[-.2, 1.55, 2.2], [.2, 1.45, 1.8], [1.55, 1.1, .05], [1.55, 1.1, .05], 32],
    tu: [[.3, 1.6, 2.3], [-.1, 1.5, 1.9], [-1.55, 1.08, .05], [-1.55, 1.08, .05], 32],
    jen: [[.6, 1.65, 2.3], [.45, 1.55, 1.9], [.3, 1.12, -.9], [.3, 1.12, -.9], 30],
    sillon: [[-3.9, 1.85, 1.7], [-3.6, 1.65, 1.2], [-3.1, .9, -1.5], [-3.1, .9, -1.5], 32],
    maquina: [[.2, 1.8, 2.4], [.7, 1.65, 1.8], [2.25, 1.05, -2.3], [2.25, 1.05, -2.3], 34]},
  garaje: {
    general: [[2.0, 2.6, 8.0], [1.0, 2.35, 7.0], [-.2, 1.1, -.9], [-.2, 1.1, -.9], 38],
    brock: [[1.2, 1.6, 2.4], [.9, 1.5, 1.9], [.35, 1.1, -1.4], [.35, 1.1, -1.4], 32],
    reposera: [[.6, 1.7, 2.1], [1.0, 1.55, 1.6], [1.75, .85, -.7], [1.75, .85, -.7], 34],
    camioneta: [[1.4, 2.2, 6.0], [.6, 2.0, 5.4], [-2.0, .9, 1.2], [-2.0, .9, 1.2], 36]},
  deposito: {
    general: [[1.6, 2.4, 6.4], [.4, 2.2, 5.6], [0, 1.2, -1.2], [0, 1.2, -1.2], 38],
    carro: [[2.6, 1.9, 3.6], [1.8, 1.75, 3.0], [.1, .95, 0], [.1, .95, 0], 34]},
  mapa: {
    general: [[1.6, 6.4, 7.4], [.6, 5.8, 6.4], [0, 0, -.2], [0, 0, -.2], 38],
    cenital: [[.1, 10.5, 2.4], [-.1, 9.6, 2.0], [0, 0, .1], [0, 0, .1], 38],
    ruta: [[-1.5, 4.2, 5.0], [1.5, 3.9, 4.6], [-.8, .1, -.3], [.8, .1, -.3], 36]},
  descanso: {
    general: [[1.3, 2.2, 4.9], [.5, 2.05, 4.2], [0, 1.15, -1.8], [0, 1.15, -1.8], 38],
    maquinas: [[.5, 1.6, 1.8], [.1, 1.5, 1.3], [0, 1.05, -2.3], [0, 1.05, -2.3], 36],
    bebidas: [[.45, 1.6, .1], [.1, 1.5, -.3], [-.65, 1.15, -2.2], [-.65, 1.15, -2.2], 32],
    termometro: [[1.0, 1.75, .3], [1.3, 1.7, -.2], [1.75, 1.6, -2.76], [1.75, 1.6, -2.76], 30],
    puertas: [[1.4, 1.9, 7.4], [.5, 1.75, 6.5], [0, 1.25, -.5], [0, 1.25, -.5], 36],
    candado: [[.5, 1.35, 3.0], [.15, 1.2, 2.5], [0, 1.08, .9], [0, 1.05, .9], 28],
    vidrio: [[1.5, 1.55, -1.4], [1.1, 1.5, -1.2], [-.35, 1.15, 1.35], [-.35, 1.15, 1.35], 34]},
  gomeria: {
    general: [[1.4, 2.2, 5.2], [.5, 2.0, 4.5], [-.1, 1.05, -1.4], [-.1, 1.05, -1.4], 38],
    perro: [[-.1, 1.1, 1.8], [-.35, 1.0, 1.4], [-.6, .5, -.4], [-.6, .5, -.4], 32],
    maquina: [[.4, 1.6, 1.4], [.7, 1.5, .9], [1.0, 1.05, -2.2], [1.0, 1.05, -2.2], 34],
    dale: [[-.7, 1.6, 1.9], [-1.0, 1.5, 1.5], [-1.6, 1.15, -.9], [-1.6, 1.15, -.9], 32]},
  lavanderia: {
    general: [[1.3, 2.1, 5.0], [.4, 1.95, 4.3], [0, 1.05, -1.4], [0, 1.05, -1.4], 38],
    maquina: [[.2, 1.65, 1.6], [.6, 1.55, 1.1], [1.0, 1.05, -2.0], [1.0, 1.05, -2.0], 34],
    calco: [[1.4, 1.65, -.4], [1.3, 1.62, -.8], [1.23, 1.52, -1.85], [1.23, 1.52, -1.85], 28],
    pruitt: [[.3, 1.6, 1.4], [.6, 1.5, 1.0], [1.9, 1.15, -1.25], [1.9, 1.15, -1.25], 32]},
  motel: {
    general: [[1.5, 2.2, 7.4], [.4, 2.1, 6.4], [-.7, 1.6, -1.6], [-.7, 1.6, -1.6], 38],
    maquina: [[1.5, 1.6, 2.2], [1.0, 1.5, 1.5], [.1, 1.05, -1.7], [.1, 1.05, -1.7], 34],
    cartel: [[-1.4, 1.6, 4.6], [-2.0, 2.0, 3.8], [-3.6, 2.8, -.4], [-3.6, 2.8, -.4], 34]},
  taller: {general: [[1.0, 2.0, 4.4], [.3, 1.85, 3.8], [-.1, 1.05, -1.6], [-.1, 1.05, -1.6], 38]},
  danza: {general: [[1.0, 2.0, 4.4], [.3, 1.85, 3.8], [.4, 1.05, -1.7], [.4, 1.05, -1.7], 38]},
  ruta: {
    general: [[3.4, 2.0, 6.6], [2.2, 2.1, 6.4], [-.2, 1.3, 0], [-.2, 1.3, 0], 38],
    alta: [[2.0, 2.2, 7.0], [1.0, 5.2, 10.5], [0, 1.3, 0], [.4, 2.2, -1.8], 40]}};
export function toma(M, p, nombre, {fn = null, sacude = null, dx = 0, dy = 0, dz = 0, k = 1} = {}) { const [s, n] = nombre.split('.'), c = CAMARAS[s]?.[n]; if (!c) throw new Error('camara? ' + nombre);
  const [A, B, MA, MB, fov] = c, d = [dx, dy, dz], mv = a => a.map((v, i) => v + d[i]), pos = (a, m) => mv(m.map((v, i) => v + (a[i] - v) * k));
  return va(M, p, pos(A, MA), pos(B, MB), mv(MA), mv(MB), {fov, fn, sacude}) }

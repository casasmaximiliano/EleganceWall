// EP05 (coffee shop, Pittsburgh) · lo que comparten ep05_n1, n2 y n3: sets, elenco, utilidades y cámaras. Lo mantiene la sesión principal.
// Tomas: e5a_* (n1, secciones 0–3), e5b_* (n2, 4–6), e5c_* (n3, 7–10). Muestras de cada set: escenas/ep05_hoja.js. Sets: lib/sets_ep05.js.
//
// ============================ API (importar TODO desde acá) ============================
// BASE: kit, P, rnd, T, ease, lerp, u01(t,a,b), D(p), luz(M,preset,{radio}), ySentado(alto), enMano(M,o,g=>{},{lado}), derecho(M,o,g), cartelTexto, texCartel, cargarFuentes, PR (lib/props.js), vapor, nieve
//
// SETS (await; el set ya pone su luz)
//   setTuLocal(M,{etapa:'telefonos'|'obra'|'cafe', hora, techo, reloj:[h,m], jarros, pizarra:[líneas], op, mesas}) → {marcas, piezas, s}
//     marcas: barista (y .3 en el café, detrás del mostrador) · caja · cliente · puerta · centro · mesa1 · mesa2 · sentarMesa1 · ray (teléfonos/obra) · balde (obra, para sentarse)
//     piezas: campana.sonar(t0), reloj.hora(h,m) · telefonos: vitrinas · obra: balde, piletas[4] (mano, triple, trapeador, grasa; visible=false)
//             cafe: maquina.presion(f) / maquina.averia(t0), pizarra.poner(lineas,{circulo:i,tachado:i,cu,parcial}), jarros.jarros[8] = el de DOT, registradora, molinillos, tarro
//   setRuss(M,{reloj, llavero, delantal, hora}) → setCafe + reloj 6:02 y gancho con TU llavero. marcas: barista, caja, cliente, mesa1, mesa2, sillon, gancho, junto_gancho, puerta · piezas: reloj, gancho, llaves, delantal, campana
//   setCafe(M) (lib/sets_comida.js, sin agregados)
//   setDosLocales(M,{estacion:'primavera'|'verano'|'otono'|'invierno', hora, tuEtapa:'alquiler'|'cafe', persiana 0..1, toldo 0..1, poster, mesas, rotulos}) → {tu, russ, marcas, colaTu(n), colaRuss(n)}
//     tu / russ: {persiana(f), toldo(f), ventana:[x,y,z], puerta:[x,y,z], G} · russ.poster.visible (ANY DRINK $2) · marcas: puertaTu, veredaTu, medio, veredaRuss, puertaRuss
//     TU fachada en z=-.5 mirando a +z; la de RUSS en z=21 mirando a -z. Vereda y = .15, calzada y ≈ .04
//   setCocina(M,{lata, servilleta, renglones, hora}) → {marcas: {tu (sentada, mira a +z), canilla}, piezas: {servilleta.renglones(n), lata, canilla.gota(t0, piso)}}
//
// ELENCO (await NOMBRE(M,{x,y,z,ry,tramos,expr}) → Object3D; marcas de los sets se pasan con ...marcas.xxx)
//   TU      look 'cafe' (def: delantal marrón y boina) · 'sinDelantal' · 'casa'
//   RUSS    61, canoso, bigote, anteojos (o.userData.anteojos.visible = false para sacárselos). flaco: true (final). delantal: false
//   COREY   29, buzo verde. bebe: true → lo lleva en canguro (el bebé a cuestas)
//   DOT     cartera jubilada: pelo blanco, chaleco azul correo, anteojos
//   RAY     plomero: overol azul, gorra naranja, bigote, cinturón de herramientas
//   JUNE    19, barista: delantal turquesa, vincha amarilla
//   TECNICO overol gris, gorra verde
//   CLIENTE(M, i 0..15, o) = gente común (SOCIO) · multitud(M,n,o), ubicar, poner, estampida: ver ep04_comun.js
//   MUDOS: bebe(kit(M),{x,y,z,s,ry}) · cochecito(kit(M),{x,y,z,ry}) (mira a +x; g.ruedas(angulo))
//   Expresiones: feliz · wow · triste · shock · canchera · preocupada · cansada · dormida · neutra · ojosCerrados · hablando. cara(M,o,expr); const f = caras(M,o,[...]); f(expr)
//
// PIEZAS (todas (K, o) con o = {x,y,z,ry,s,parent}): llavero, ganchoPared, delantalColgado, delantalDoblado, campanita, jarroNombre{nombre,feo}, paredJarros{n}, pizarra{w,h,lineas},
//   servilleta{filas,n}, lataBilletes, canilla, sobre{texto}, carpeta, binoculares, vasoCafe{nombre}, maquinaChica (la de Russ, con TU letra), maquinaTu, celuRoto, vitrinaCelus, pileta(K, tipo, o)
//   rotulo(K, texto|[líneas], {x,y,z,w,h,fondo,col}) · pop(K,o,t0) · cae(K,o,t0,alto) · suma(o,(t,o)=>{}) · lleva(M,o,'right',obj,[dx,dy,dz]) · pila(K,x,z,alto,parent,y) (fajos) · estudio(M,{fondo,mesa}) (mesa de inserto, tapa a .75)
//
// CÁMARAS
//   va(M,p,A,B,MA,MB,{fov,fn:(t,u)=>{},sacude:t=>s}) → toma entera (nunca queda quieta)
//   toma(M,p,'set.nombre',{fn, dx, dy, dz, k}) → usa CAMARAS (dx/dy/dz corren la cámara y la mira; k acerca (<1) o aleja (>1))
//   CAMARAS: local.{general,mostrador,barista,cara,puerta,pizarra,jarros,maquina,piso} · russ.{general,gancho,barista,puerta,mesa}
//            calle.{tu,russ,cenital,tresCuartos,desdeTu,desdeRuss,puertaTu,ventanaTu,ventanaRuss,medio,cruce} · cocina.{general,mesa,cara,servilleta,canilla,desdeArriba}
import {kit, P, rnd} from '../lib/kit.js';
import {T} from '../lib/iconos.js';
import * as PR from '../lib/props.js';
import {luz} from '../lib/luces.js';
import {vapor, nieve} from '../lib/particulas.js';
import {tu, ySentado} from '../lib/tu.js';
import {setCafe} from '../lib/sets_comida.js';
import {cargarFuentes, texCartel} from '../lib/sets_lavanderia.js';
import {enMano} from './mini_comun.js';
import {cara, caras, persona04, derecho, SOCIO, multitud, ubicar, poner, estampida} from './ep04_comun.js';
import {cartelTexto, u01, D, ease, lerp} from './ep03_comun.js';
import {setTuLocal, setRuss, setDosLocales, setCocinaEP05 as setCocina, bebe, CAFE} from '../lib/sets_ep05.js';
export * from '../lib/sets_ep05.js';
export {kit, P, rnd, T, PR, luz, vapor, nieve, ySentado, setCafe, setCocina, cargarFuentes, texCartel, enMano, cara, caras, derecho, multitud, ubicar, poner, estampida, cartelTexto, u01, D, ease, lerp};

const PI = Math.PI;
// ================= elenco =================
const en = (o, n) => ({parent: o.getObjectByName(n)});
const bigote = (K, o, c) => { for (const s of [-1, 1]) K.rb(.05, .022, .014, c, s * .026, .088, .171, {...en(o, 'head'), rad: .007, rz: -s * .22}) };
function anteojos(K, o, c = P.tinta) { const g = K.grupo(0, 0, 0, en(o, 'head')); for (const s of [-1, 1]) K.to(.045, .007, c, s * .072, .14, .19, {parent: g}); K.bx(.055, .008, .008, c, 0, .148, .19, {parent: g}); o.userData.anteojos = g; return g }
function overol(K, o, c) { const t = en(o, 'torso'); K.rb(.17, .13, .014, c, 0, .055, .114, {...t, rad: .01}); for (const s of [-1, 1]) { K.bx(.026, .1, .012, c, s * .06, .15, .112, t); K.sp(.009, P.manteca, s * .06, .112, .124, t) } K.rb(.07, .045, .006, '#ffffff', 0, .06, .125, {...t, rad: .006}) }

export const TU = async (M, {expr = 'feliz', look = 'cafe', ...o} = {}) => { const p = await tu(M, {look: look === 'sinDelantal' ? {gorro: 'boina', gorroColor: '#3a3f4b'} : look, ...o}); p.userData.estilo = {pestanas: true}; cara(M, p, expr); return p };
export async function RUSS(M, {expr = 'feliz', flaco = false, delantal = true, ...o} = {}) { const piel = '#e8ad88', gris = '#c9ccd4';
  const p = await persona04(M, 'mini_male_a', {expr, quitar: ['7,3', '9,3'], estilo: {ceja: '#d6d8de', arrugas: true}, h: 1.62, ancho: flaco ? .86 : 1.1, look: delantal ? {delantal: CAFE.russ} : null, ...o,
    tinte: {c: {'1,3': gris, '13,3': piel}, b: {'13,3': piel, '12,3': piel, '3,2': '#e9dcc0', '11,3': '#7a5a48', '11,2': '#4a4f63', '5,2': '#5a3f33'}}});
  const K = kit(M); bigote(K, p, gris); anteojos(K, p); return p }
export async function COREY(M, {expr = 'neutra', bebe: conBebe = false, ...o} = {}) { const piel = '#e8ad88', pelo = '#7a4528';
  const p = await persona04(M, 'mini_male_f', {expr, estilo: {ceja: pelo}, h: 1.66, ...o, tinte: {c: {'1,3': pelo, '11,3': piel}, b: {'11,3': piel, '3,2': '#6f9455', '1,3': '#4f6e3c', '15,3': '#3d4d86', '3,3': '#f3f4f8'}}});
  const K = kit(M), t = en(p, 'torso'); K.to(.075, .022, '#4f6e3c', 0, .175, -.03, {...t, rx: PI / 2 + .3, s: [1.2, 1, 1]});
  if (conBebe) { K.rb(.17, .14, .06, '#4a4f63', 0, .045, .14, {...t, rad: .03}); for (const s of [-1, 1]) K.bx(.025, .13, .012, '#4a4f63', s * .07, .15, .113, t); bebe(K, {...t, y: .09, z: .19, s: .52}); p.userData.conBebe = true }
  return p }
export async function DOT(M, {expr = 'feliz', ...o} = {}) { const piel = '#a86f50', pelo = '#eceef3', az = '#3f5c92';
  const p = await persona04(M, 'mini_female_f', {expr, estilo: {ceja: '#cfd2da', pestanas: true, arrugas: true}, h: 1.42, ancho: 1.08, ...o,
    tinte: {c: {'13,3': pelo, '11,3': pelo, '15,3': piel, '15,2': piel}, b: {'15,3': piel, '14,3': piel, '1,3': '#bcd7f2', '5,2': '#bcd7f2', '7,3': '#bcd7f2', '11,2': '#4a4f63', '15,2': '#ffffff', '3,3': '#4a4f63'}}});
  const K = kit(M), t = en(p, 'torso'); for (const s of [-1, 1]) { K.rb(.085, .19, .022, az, s * .08, .07, .112, {...t, rad: .007}); K.rb(.028, .19, .2, az, s * .124, .07, .014, {...t, rad: .008}) } K.rb(.25, .19, .025, az, 0, .07, -.1, {...t, rad: .01});
  K.rb(.055, .045, .008, '#ffffff', -.082, .105, .127, {...t, rad: .004}); K.rb(.05, .009, .004, P.rojo, -.082, .11, .133, t); K.rb(.05, .009, .004, az, -.082, .097, .133, t); K.sp(.012, P.dorado, .08, .105, .128, t); anteojos(K, p, '#b0443c'); return p }
export async function RAY(M, {expr = 'neutra', ...o} = {}) { const piel = '#e3a87e', pelo = '#4a3428', az = '#3a5f93';
  const p = await persona04(M, 'mini_male_e', {expr, quitar: ['7,3', '9,3'], estilo: {ceja: pelo}, h: 1.6, ancho: 1.14, look: {gorro: 'gorra', gorroColor: '#e8742f'}, ...o, tinte: {c: {'13,3': pelo, '15,3': piel}, b: {'9,3': '#d7dbe3', '5,2': az, '1,3': '#6b4a3a', '3,3': '#5a3f33'}}});
  const K = kit(M), t = en(p, 'torso'); bigote(K, p, pelo); overol(K, p, az); K.rb(.285, .05, .235, '#8a5a34', 0, .0, .004, {...t, rad: .012}); for (const [x, c] of [[-.09, P.acero], [-.055, P.rojo], [.085, P.manteca]]) K.rb(.022, .08, .016, c, x, -.01, .13, {...t, rad: .004}); K.rb(.06, .06, .03, '#6b4326', .04, -.012, .125, {...t, rad: .008}); return p }
export async function JUNE(M, {expr = 'canchera', ...o} = {}) { const piel = '#d99a72', pelo = '#33252f';
  const p = await persona04(M, 'mini_female_e', {expr, estilo: {ceja: pelo, pestanas: true}, h: 1.48, look: {delantal: CAFE.turquesa}, ...o, tinte: {c: {'1,3': pelo, '15,3': piel}, b: {'9,3': '#f7f3ea', '7,3': '#f7f3ea', '11,3': '#e9e4da', '11,2': piel, '1,3': '#3d4d86'}}});
  const K = kit(M); K.rb(.366, .05, .36, '#ffc93c', 0, .235, .006, {...en(p, 'head'), rad: .02}); return p }
export async function TECNICO(M, {expr = 'neutra', ...o} = {}) { const piel = '#c07f56', pelo = '#2f2a33', gr = '#6d7b8c';
  const p = await persona04(M, 'mini_male_b', {expr, estilo: {ceja: pelo}, h: 1.64, look: {gorro: 'gorra', gorroColor: '#2f8f5b'}, ...o, tinte: {c: {'11,3': pelo, '13,3': pelo, '15,3': piel}, b: {'14,3': piel, '15,3': piel, '9,2': '#dfe3ea', '11,2': gr, '11,3': '#4a3a30'}}});
  overol(kit(M), p, gr); return p }
export const CLIENTE = (M, i = 0, o = {}) => SOCIO(M, i, o);

// ================= utilidades =================
const L3 = (a, b, u) => a.map((v, i) => v + (b[i] - v) * u);
const E2 = u => u <= 0 ? 0 : 1 + 2.7 * Math.pow(u - 1, 3) + 1.7 * Math.pow(u - 1, 2);
const rebote = x => { if (x >= 1) return 1; const n = 7.5625, d = 2.75; if (x < 1 / d) return n * x * x; if (x < 2 / d) return n * (x -= 1.5 / d) * x + .75; if (x < 2.5 / d) return n * (x -= 2.25 / d) * x + .9375; return n * (x -= 2.625 / d) * x + .984375 };
export const pop = (K, o, t0, d = .4) => { const s0 = o.scale.x; K.tick(t => { const s = E2(u01(t, t0, t0 + d)); o.visible = s > .001; o.scale.setScalar(Math.max(.001, s) * s0) }); return o };
export const cae = (K, o, t0, alto = 2, d = .6) => { const y0 = o.position.y; K.tick(t => { const u = u01(t, t0, t0 + d); o.visible = u > 0; o.position.y = y0 + alto * (1 - rebote(u)) }); return o };
export const suma = (o, f) => { const e = o.userData.ent, g = e.upd; e.upd = (t, q) => { g?.(t, q); f(t, o) } };   // movimiento propio después de la animación
export const lleva = (M, o, lado, obj, off = [0, .1, .08]) => { const a = o.getObjectByName('arm-' + lado), v = new M.THREE.Vector3(); suma(o, () => { o.updateMatrixWorld(true); v.set(lado === 'right' ? -.25 : .25, 0, 0); a.localToWorld(v); obj.position.set(v.x + off[0], v.y + off[1], v.z + off[2]) }); return obj };
export function pila(K, x, z, alto, parent, y = .75) { const g = K.grupo(x, y, z, parent ? {parent} : {}), n = Math.max(1, Math.round(alto / .05)); for (let i = 0; i < n; i++) PR.pilaBilletes(K, {parent: g, y: i * alto / n, w: .34, d: .16, alto: alto / n - .003, ry: ((i * 7) % 5 - 2) * .025}); return g }
export function estudio(M, {fondo = '#ffd27a', mesa = P.madera, preset = 'interior', brillo = 1} = {}) { const K = kit(M); K.rb(8, .1, 3.6, mesa, 0, .7, 0, {rad: .03}); K.bx(24, 12, .1, fondo, 0, 3, -2.6, {cast: false}); K.bx(24, .1, 12, fondo, 0, .1, 0, {cast: false}); luz(M, preset, {radio: 4, brillo}); return K }

// ================= cámaras =================
const suave = u => .55 * u + .45 * ease(u);
export function va(M, p, A, B, MA, MB = MA, {fov = 30, fn = null, sacude = null} = {}) { M.cam.fov = fov; M.cam.updateProjectionMatrix(); M.foco.set(...MB); const dur = D(p);
  return {dur, camara(t) { const u = suave(u01(t, 0, dur)), c = L3(A, B, u); if (sacude) { const s = sacude(t); c[0] += Math.sin(t * 61) * s; c[1] += Math.sin(t * 47 + 1) * s } M.cam.position.set(...c); M.cam.lookAt(...L3(MA, MB, u)); fn?.(t, u) }} }
// [desde, hasta, mira desde, mira hasta, fov]
export const CAMARAS = {
  local: {
    general: [[1.2, 2.4, 7.6], [.3, 2.2, 6.8], [0, 1.3, -1], [0, 1.3, -1], 34],
    mostrador: [[1.6, 1.9, 3.4], [.6, 1.8, 2.9], [-.8, 1.25, -1.8], [-.9, 1.25, -1.8], 34],
    barista: [[.2, 1.75, .9], [-.5, 1.7, .5], [-1.2, 1.35, -2.4], [-1.2, 1.37, -2.4], 34],
    cara: [[-.7, 1.6, -.3], [-1.0, 1.57, -.65], [-1.2, 1.45, -2.45], [-1.2, 1.45, -2.45], 30],
    puerta: [[-.4, 1.7, 4.4], [.3, 1.65, 3.9], [3.9, 1.3, 1.6], [4.2, 1.3, 1.6], 34],
    pizarra: [[1.2, 2.2, 1.2], [1.8, 2.3, .2], [2.0, 2.3, -3.3], [2.0, 2.35, -3.3], 30],
    jarros: [[-1.0, 2.35, .4], [-2.3, 2.45, -.5], [-1.9, 2.4, -3.4], [-2.1, 2.45, -3.4], 30],
    maquina: [[-.9, 2.15, -.9], [-1.8, 2.0, -1.3], [-2.1, 1.65, -3.1], [-2.1, 1.67, -3.1], 34],
    piso: [[2.0, 4.4, 6.8], [.4, 4.0, 6.0], [0, .3, .4], [-.2, .3, .4], 34]},
  russ: {
    general: [[1.4, 2.4, 8.0], [.4, 2.2, 7.2], [-.4, 1.3, -1], [-.5, 1.3, -1], 34],
    gancho: [[-2.3, 2.0, .6], [-3.0, 1.95, -.4], [-3.6, 1.9, -3.4], [-3.65, 2.0, -3.4], 32],
    barista: [[.4, 1.7, 1.3], [-.4, 1.6, .8], [-1.2, 1.2, -2.4], [-1.2, 1.2, -2.4], 34],
    puerta: [[.2, 1.7, 4.6], [.9, 1.65, 4.1], [4.4, 1.3, 1.7], [4.6, 1.3, 1.7], 34],
    mesa: [[3.9, 1.6, 5.0], [3.1, 1.5, 4.4], [2.4, .95, 1.6], [2.4, .95, 1.6], 32]},
  calle: {
    tu: [[3.4, 2.8, 15.5], [1.2, 2.5, 13.2], [0, 3.1, -.5], [0, 3.0, -.5], 34],
    russ: [[-3.4, 2.8, 5.2], [-1.2, 2.5, 7.4], [0, 3.1, 21], [0, 3.0, 21], 34],
    cenital: [[12, 36, 10.3], [8, 31, 10.3], [0, 0, 10.3], [0, 0, 10.3], 32],
    tresCuartos: [[25, 9, 10], [21, 7.5, 11.5], [0, 2, 9.5], [0, 2, 9], 34],
    desdeTu: [[4.2, 2.6, 5.4], [3.0, 2.3, 6.6], [-1, 2.3, 21], [-.6, 2.2, 21], 34],
    desdeRuss: [[-6.4, 2.6, 18.4], [-4.8, 2.3, 16.8], [1, 2.3, -.5], [.6, 2.2, -.5], 34],
    puertaTu: [[5.4, 1.7, 6.6], [4.2, 1.6, 5.4], [2.1, 1.4, -.3], [2.3, 1.4, -.3], 34],
    ventanaTu: [[.4, 2.0, 8.0], [-1.0, 1.9, 6.6], [-1.4, 2.0, .3], [-1.4, 2.0, .3], 32],
    ventanaRuss: [[-.2, 2.0, 12.5], [1.2, 1.9, 14.0], [1.4, 2.0, 20.2], [1.4, 2.0, 20.2], 32],
    medio: [[6.5, 2.0, 12.5], [4.8, 1.8, 11.4], [0, 1.1, 10.3], [0, 1.1, 10.3], 34],
    cruce: [[14, 3.2, 13], [12, 2.8, 8.5], [0, 1.3, 10.3], [0, 1.3, 10.3], 34]},
  cocina: {
    general: [[1.7, 1.75, 3.5], [.8, 1.6, 2.8], [-.3, 1.05, -.6], [-.2, 1.05, -.5], 34],
    mesa: [[.7, 1.75, 2.0], [.2, 1.65, 1.7], [0, .95, -.2], [0, .95, -.2], 34],
    cara: [[.55, 1.35, .95], [.3, 1.3, .7], [0, 1.15, -.72], [0, 1.17, -.72], 30],
    servilleta: [[.1, 1.85, .95], [.05, 1.6, .75], [.05, .75, .12], [.05, .75, .1], 30],
    canilla: [[-.4, 1.55, -.3], [-.9, 1.4, -1.0], [-1.5, 1.12, -2.15], [-1.5, 1.12, -2.15], 30],
    desdeArriba: [[.1, 3.0, 1.0], [-.1, 2.7, .8], [0, .75, -.05], [0, .75, -.05], 34]}};
export function toma(M, p, nombre, {fn = null, sacude = null, dx = 0, dy = 0, dz = 0, k = 1} = {}) { const [s, n] = nombre.split('.'), c = CAMARAS[s]?.[n]; if (!c) throw new Error('camara? ' + nombre);
  const [A, B, MA, MB, fov] = c, d = [dx, dy, dz], mv = a => a.map((v, i) => v + d[i]), pos = (a, m) => mv(m.map((v, i) => v + (a[i] - v) * k));
  return va(M, p, pos(A, MA), pos(B, MB), mv(MA), mv(MB), {fov, fn, sacude}) }

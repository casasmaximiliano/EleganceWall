// EP03 (laundromat en Columbus, OH) · secciones 0–3 (COLD OPEN, THE PREMISE, LEVEL 1 · THE DEAL, LEVEL 2 · OPENING MONTH). Tomas e3a_*.
// Cada toma: async (M, p) => ({dur, camara(t)}); la cámara se mueve según t / p.dur. Determinista. Elenco y caras: ep03_comun.js.
// Piezas que sirven a otros módulos: maquetaLocal (el local en miniatura), hojaTexto (papel con renglones y montos), oficinaBanco (oficina de la OFICIAL).
import {setLaundromat, fachadaLaundromat, lavarropasFrontal, canasto, carroRopa, llaveroGigante, llaveInglesa, texCartel, cargarFuentes, LAV} from '../lib/sets_lavanderia.js';
import {TOMAS as TOMAS_EP01} from './ep01_n1.js';
import {luz} from '../lib/luces.js';
import {sala} from '../lib/sala.js';
import {SUP, icono} from '../lib/iconos.js';
import {charco, confeti, nieve} from '../lib/particulas.js';
import * as PR from '../lib/props.js';
import {kit, P, rnd, TU, FRANK, DENISE, OFICIAL, CLIENTES, cara, enMano, extra, ySentado, tu, D, u01, ease, lerp} from './ep03_comun.js';

// ---------------------------------------------------------------- utilidades
const PI = Math.PI, COCINA_EP01 = TOMAS_EP01.n1_cocina_noche;
const rebote = x => { if (x >= 1) return 1; const n = 7.5625, d = 2.75; if (x < 1 / d) return n * x * x; if (x < 2 / d) return n * (x -= 1.5 / d) * x + .75; if (x < 2.5 / d) return n * (x -= 2.25 / d) * x + .9375; return n * (x -= 2.625 / d) * x + .984375 };
const E2 = u => u <= 0 ? 0 : 1 + 2.7 * Math.pow(u - 1, 3) + 1.7 * Math.pow(u - 1, 2);
const suave = u => .5 * u + .5 * ease(u);
// arranca y frena suave pero nunca queda quieta
function va(M, p, A, B, MA, MB = MA, fov = 30) { M.cam.fov = fov; M.cam.updateProjectionMatrix(); M.foco.set(...MB); const dur = D(p);
  return {dur, camara(t) { const u = suave(u01(t, 0, dur)), L = (a, b) => a.map((v, i) => lerp(v, b[i], u)); M.cam.position.set(...L(A, B)); M.cam.lookAt(...L(MA, MB)) }} }
function gira(M, p, c, r0, r1, y0, y1, a0, a1, mira, fov = 30) { M.cam.fov = fov; M.cam.updateProjectionMatrix(); M.foco.set(...mira); const dur = D(p);
  return {dur, camara(t) { const u = suave(u01(t, 0, dur)), a = lerp(a0, a1, u), r = lerp(r0, r1, u); M.cam.position.set(c[0] + Math.sin(a) * r, lerp(y0, y1, u), c[2] + Math.cos(a) * r); M.cam.lookAt(...mira) }} }
// objetos que caen (≤ .8 m) o que aparecen con un pop
const cae = (K, objs, t0, paso, alto = .6, d = .7) => { const y0 = objs.map(o => o.position.y); K.tick(t => objs.forEach((o, i) => { const u = u01(t, t0 + i * paso, t0 + i * paso + d); o.visible = u > 0; o.position.y = y0[i] + alto * (1 - rebote(u)) })) };
const pop = (K, o, t0, d = .4) => { const s0 = o.scale.x; K.tick(t => { const s = E2(u01(t, t0, t0 + d)); o.visible = s > .001; o.scale.setScalar(Math.max(.001, s) * s0) }) };
const rr = (c, x, y, w, h, r, col) => { c.beginPath(); c.roundRect(x, y, w, h, r); c.fillStyle = col; c.fill() };
const tx = (c, s, x, y, px, col = P.tinta, al = 'center') => { c.font = `700 ${px}px Fredoka, Arial, sans-serif`; c.textAlign = al; c.textBaseline = 'middle'; c.fillStyle = col; c.fillText(s, x, y) };
// papel con título, renglones [texto, monto, color] y total. w × h en metros
export function hojaTexto(K, {titulo, filas = [], total = null, color = LAV.azul, w = .42, h = .56, sello = null} = {}) {
  return K.tex(Math.round(600 * w / .42), Math.round(800 * h / .56), (c, W, H) => { c.fillStyle = '#fffdf8'; c.fillRect(0, 0, W, H); c.fillStyle = color; c.fillRect(0, 0, W, 104); tx(c, titulo, W / 2, 56, 50, '#fff');
    const n = filas.length, y0 = 175, paso = Math.min(92, (H - 300) / Math.max(1, n));
    filas.forEach(([a, b, col], i) => { const y = y0 + i * paso; if (a === null) { c.fillStyle = '#d3d8e0'; c.fillRect(40, y - 5, (W - 80) * (i % 3 === 2 ? .6 : 1), 10); return }
      tx(c, a, 40, y, 38, '#4b5263', 'left'); if (b) tx(c, b, W - 40, y, 44, col ?? P.tinta, 'right'); c.fillStyle = '#e4e7ee'; c.fillRect(40, y + paso / 2 - 4, W - 80, 3) });
    if (total) { rr(c, 30, H - 130, W - 60, 96, 16, '#fff1c9'); tx(c, total[0], 54, H - 80, 40, P.tinta, 'left'); tx(c, total[1], W - 54, H - 80, 54, total[2] ?? P.tinta, 'right') }
    if (sello) { c.save(); c.translate(W * .62, H * .72); c.rotate(-.2); c.strokeStyle = P.rojo; c.lineWidth = 9; c.strokeRect(-150, -48, 300, 96); tx(c, sello, 0, 4, 58, P.rojo); c.restore() } }) }
// papel apoyado sobre la mesa (grosor real: no parpadea)
function hoja(K, tex, {x = 0, y = 0, z = 0, ry = 0, w = .42, h = .56, parent} = {}) { const g = K.grupo(x, y, z, {ry, ...(parent ? {parent} : {})}); K.bx(w, .008, h, '#f4f1ea', 0, .004, 0, {parent: g}); K.panel(w - .004, h - .004, tex, 0, .0105, 0, {parent: g, rx: -PI / 2, ei: .15}); return g }
function mesaEst(M, {fondo = '#ffd27a', mesa = P.madera, preset = 'interior'} = {}) { const K = kit(M); K.rb(6, .1, 3, mesa, 0, .7, 0, {rad: .03}); K.bx(14, 7, .1, fondo, 0, 2.5, -1.7, {cast: false}); K.bx(14, .1, 9, fondo, 0, .1, 0, {cast: false}); luz(M, preset, {radio: 4}); return K }
function etiqueta(K, s, {x, y, z, ry = 0, w = .5, h = .2, fondo = LAV.rojo, col = '#ffffff', pie = null, parent} = {}) { const g = K.grupo(x, y, z, {ry, ...(parent ? {parent} : {})}); if (pie) K.cy(.012, pie, P.grisOsc, 0, -pie / 2, -.03, {parent: g, seg: 8});
  K.rb(w, h, .03, fondo, 0, 0, 0, {parent: g, rad: .015}); K.panel(w * .92, h * .86, texCartel(K, [{t: s, col}], {w: Math.round(900 * w / h * .3), h: 270}), 0, 0, .02, {parent: g, alpha: true, ei: .4}); return g }
const fajo = (K, o) => PR.pilaBilletes(K, {w: .34, d: .16, ...o});
function pila(K, x, z, alto, parent) { const g = K.grupo(x, .75, z, parent ? {parent} : {}); const n = Math.max(1, Math.round(alto / .05)); for (let i = 0; i < n; i++) fajo(K, {parent: g, y: i * alto / n, alto: alto / n - .003, ry: ((i * 7) % 5 - 2) * .025}); return g }
// el local en miniatura (sirve para precio, compra y alquiler). s = escala
export function maquetaLocal(K, {x = 0, y = .75, z = 0, ry = 0, s = 1} = {}) { const g = K.grupo(x, y, z, {ry, s}), p = {parent: g};
  K.rb(1.3, .05, .95, '#5d6270', 0, .025, 0, {...p, rad: .02}); K.bx(1.2, .012, .5, '#fff4e4', 0, .056, -.15, p);
  K.bx(1.2, .5, .04, LAV.pared, 0, .31, -.38, p); for (const sx of [-1, 1]) K.bx(.04, .5, .5, '#d98a62', sx * .6, .31, -.15, p); K.bx(1.3, .05, .62, '#f4f1ea', 0, .585, -.14, p);
  for (let i = 0; i < 5; i++) { const L = lavarropasFrontal(K, {parent: g, x: -.44 + i * .22, y: .062, z: -.2, n: 16 + i}); L.scale.setScalar(.25); const tb = L.userData.tambor; K.tick(t => { tb.rotation.z = -t * 4 }) }
  for (let i = 0; i < 5; i++) { K.rb(.2, .18, .02, LAV.amarillo, -.44 + i * .22, .43, -.35, {...p, rad: .01}); K.cy(.065, .02, '#4d6390', -.44 + i * .22, .43, -.335, {...p, rx: PI / 2, seg: 20}) }
  K.rb(1.16, .17, .05, LAV.azul, 0, .7, .12, {...p, rad: .02}); K.panel(1.08, .14, texCartel(K, [{t: 'WASH & GO', col: '#fff'}], {w: 1200, h: 156}), 0, .7, .152, {...p, alpha: true, ei: .5});
  for (let i = 0; i < 4; i++) K.bx(.012, .004, .2, '#fff', -.45 + i * .3, .054, .34, p); return g }
const FONDOS = {crema: '#ffd27a', rosa: '#f5a596', menta: '#8fd9c2', cielo: '#94c8f2', lila: '#bba9ee'};

// ---------------------------------------------------------------- interior del local
const local = (M, o = {}) => setLaundromat(M, {trastienda: false, vacio: true, girando: true, ...o});
// saca muebles que taparían a los personajes: 'sillas' (las cuatro), 'carro' (con el tacho), 'canasto'
const despeja = (h, ...que) => { const L = {sillas: [[.8, 3.55], [1.45, 3.55], [2.1, 3.55], [2.75, 3.55]], carro: [[4.95, 1.3], [4.95, 2.4]], canasto: [[3.45, 2.25]]}; for (const q of que) for (const [x, z] of L[q]) h.root.children.forEach(o => { if (Math.abs(o.position.x - x) < .01 && Math.abs(o.position.z - z) < .01) o.visible = false }) };
// suma un movimiento propio al personaje, después de la animación del cuadro
const suma = (o, f) => { const e = o.userData.ent, g = e.upd; e.upd = (t, q) => { g?.(t, q); f(t, o) } };
// objeto que acompaña la mano (derecho, sin heredar la rotación del brazo)
const lleva = (M, o, lado, obj, off = [0, .1, .08]) => { const a = o.getObjectByName('arm-' + lado), v = new M.THREE.Vector3(); suma(o, () => { o.updateMatrixWorld(true); v.set(lado === 'right' ? -.25 : .25, 0, 0); a.localToWorld(v); obj.position.set(v.x + off[0], v.y + off[1], v.z + off[2]) }); return obj };
const vaso = K => { const g = K.grupo(0, 0, 0); K.cy(.075, .19, '#ffffff', 0, .02, 0, {parent: g, r2: .09, seg: 18}); K.cy(.086, .07, '#c98a55', 0, .02, 0, {parent: g, r2: .09, seg: 18}); K.cy(.097, .03, LAV.rojo, 0, .125, 0, {parent: g, seg: 18}); return g };
const tarima = (K, x, z) => K.rb(.9, .3, .6, LAV.azulOsc, x, .15, z, {rad: .03});

export const TOMAS = {
  // la cocina de noche del EP01 (misma toma y cámara) con la cara dibujada y menos luz de la laptop; solo cambia en el EP03
  async n1_cocina_noche(M, p) { const r = await COCINA_EP01(M, p); let yo; M.S.traverse(o => { if (o.isPointLight && o.color.getHexString() === 'a8d4ff') { o.intensity = .28; o.position.set(-.4, 1.05, .1) } if (o.name === 'head' && !yo) { for (yo = o; !yo.userData.ent;) yo = yo.parent } }); cara(M, yo, 'feliz'); return r },
  // ================================================================== 0 · COLD OPEN
  // negro → los tubos fluorescentes se encienden de a uno sobre treinta tambores quietos, órbita. p.v: 'ancho' | 'bajo' (al ras de los tambores)
  async e3a_tubos(M, p) { const h = await local(M, {noche: true, luces: [5, 6, 9, 10], girando: false}); const K = kit(M);
    const on = h.tubos[5].difusor.material, off = h.tubos[0].difusor.material, hemi = M.hemi.intensity, bajo = p.v === 'bajo', orden = [9, 5, 10, 6, 8, 11, 4, 7, 1, 2, 0, 3];
    h.tubos.forEach((T, i) => { T.t0 = bajo ? -1 : .06 + orden.indexOf(i) * .17; T.i0 = T.luz?.intensity });
    K.tick(t => { let n = 0; for (const T of h.tubos) { const d = t - T.t0, a = d > 0 && !(d > .05 && d < .1); if (a) n++; T.difusor.material = a ? on : off; if (T.luz) T.luz.intensity = a ? T.i0 * 1.5 : 0 } M.hemi.intensity = hemi * (1 + n * .9) });
    if (bajo) return va(M, p, [-7.6, .95, 2.4], [-5.2, .9, 2.0], [-5.0, .65, .2], [-2.4, .65, .2], 34);
    return gira(M, p, [-1, 0, -.5], 12.6, 10.6, 2.7, 2.2, .75, -.1, [-1, 1.35, -1]) },
  // recorridas del interior sin personajes. p.v: ola (los tambores arrancan en ola) | tambor (primer plano con ropa de colores) | precio (display $3.50) | secadoras | frente (paneo) | alta (los 30) | noche (cerrado, un tubo) | manana (6 a.m.) | cambio (la máquina de cambio)
  async e3a_local(M, p) { const v = p.v ?? 'ola';
    const O = {ola: {ola: {t0: .1, dt: .1}}, noche: {noche: true, luces: [8], girando: false}, manana: {hora: 'manana', girando: false}, cambio: {girando: 8}}[v] ?? {};
    await local(M, O);
    if (v === 'ola') return va(M, p, [-8.3, 1.3, 2.9], [-3.9, 1.25, 2.8], [-5.4, .75, 0], [-.4, .7, 0], 34);
    if (v === 'tambor') return va(M, p, [-.15, .78, 1.75], [-.62, .66, 1.2], [-.72, .62, .4], [-.72, .62, .4]);
    if (v === 'precio') return va(M, p, [-.45, 1.12, 1.95], [-.72, 1.02, 1.45], [-.72, .86, .4], [-.8, .9, .4]);
    if (v === 'secadoras') return va(M, p, [-7.6, 1.45, -3.55], [-5.4, 1.4, -3.6], [-5.2, 1.0, -5.2], [-2.6, 1.0, -5.2], 38);
    if (v === 'frente') return va(M, p, [3.4, 1.0, 2.6], [.4, 1.0, 2.5], [1.6, .75, 0], [-1.6, .75, 0], 34);
    if (v === 'alta') return va(M, p, [2.2, 3.3, 9.8], [-1.2, 3.2, 8.6], [-.6, .6, -1.4], [-1.0, .7, -1.4], 40);
    if (v === 'noche') return va(M, p, [2.6, 1.5, 7.2], [.2, 1.4, 6.0], [-3.6, 1.0, 0], [-4.2, 1.0, 0], 34);
    if (v === 'cambio') return va(M, p, [4.6, 1.5, -1.2], [5.2, 1.45, -1.9], [6.0, 1.15, -5.3], [6.0, 1.2, -5.3]);
    return va(M, p, [3.2, 1.8, 11.4], [-.2, 2.1, 9.8], [-.8, 1.4, -1], [-1.2, 1.3, -1]) },
  // exterior en el strip mall. p.v: llega | cartel | grua | orbita | noche | persiana (TÚ la sube a las 6 a.m.) | alquiler (el frente en diagonal)
  async e3a_fachada(M, p) { const v = p.v ?? 'llega', K = kit(M), dur = D(p);
    const inv = v !== 'persiana' && v !== 'noche';
    const f = await fachadaLaundromat(M, {hora: v === 'noche' ? 'noche' : v === 'persiana' ? 'manana' : 'dia', invierno: inv, autos: !['persiana', 'noche', 'cartel'].includes(v), persiana: v === 'persiana' ? .8 : v === 'noche' ? .92 : 0, girando: v !== 'noche'});
    if (v === 'llega') nieve(K, {centro: [0, 0, 1], area: [30, 10, 8], n: 420});
    if (v === 'persiana') { await TU(M, {...f.marcas.persiana, tramos: [[0, 'interact-right'], [dur * .5, 'interact-left']]}); K.tick(t => f.persiana(lerp(.8, .02, ease(u01(t, .15, dur * .75)))));
      return va(M, p, [-2.8, 1.35, 6.4], [-1.9, 1.5, 5.4], [.1, 1.45, 0], [.2, 1.5, 0], 34) }
    if (v === 'cartel') return va(M, p, [-3.2, 1.5, 8.6], [-1.6, 1.9, 7.4], [0, 3.1, 0], [0, 3.2, 0]);
    if (v === 'grua') return va(M, p, [1.5, 2.2, 12], [8, 10.5, 24], [0, 2.6, 0], [0, 1.6, 0]);
    if (v === 'orbita') return gira(M, p, [0, 0, 0], 19, 16, 5.2, 3.4, -.6, -.1, [0, 2.2, 0]);
    if (v === 'noche') return va(M, p, [4.5, 1.9, 13], [2.4, 2.0, 11], [0, 2.4, 0], [0, 2.5, 0]);
    if (v === 'alquiler') return va(M, p, [-9, 2.0, 11], [-6.2, 2.2, 10.4], [-.8, 2.2, 0], [0, 2.3, 0]);
    await TU(M, {x: 3.4, y: 0, z: 2.6, ry: -2.6, tramos: [[0, 'emote-yes']]});
    return va(M, p, [7.5, 2.9, 17], [5.0, 2.3, 12.5], [.4, 2.3, 0], [.9, 2.2, 0]) },
  // primer plano de TÚ en el local. p.expr (feliz|canchera|shock|preocupada|cansada|wow), p.v: 'llaves' (llavero gigante) | 'cafe' | 'papel', p.anim, p.lado (-1 | 1)
  async e3a_tu_cu(M, p) { const h = await local(M, {hora: p.hora ?? 'dia'}); const K = kit(M), s = p.lado ?? 1;
    const yo = await TU(M, {x: 1, y: 0, z: 4.9, ry: .2 * s, tramos: [[0, p.anim ?? (p.v ? 'holding-right' : 'idle')]]}); cara(M, yo, p.expr ?? 'feliz');
    if (p.v === 'llaves') { const l = lleva(M, yo, 'right', llaveroGigante(K, {tam: 2.3}), [-.04, .0, .16]); K.tick(t => { l.rotation.z = Math.sin(t * 6) * .22 }) }
    if (p.v === 'cafe') lleva(M, yo, 'right', vaso(K));
    if (p.v === 'papel') enMano(M, yo, g => { const o = K.grupo(0, .03, .09, {parent: g, rx: PI / 2 - .3}); K.rb(.14, .19, .006, '#fffdf8', 0, 0, 0, {parent: o, rad: .002}) });
    return va(M, p, [1 + 1.0 * s, 1.15, 8.1], [1 + .55 * s, 1.1, 7.45], [1, .72, 4.9], [1, .74, 4.9]) },
  // avance de los tres costos ocultos. p.v: llave (llave inglesa sobre un lavarropas roto) | forzada (la máquina de cambio arrancada) | reloj (las 11 de la noche)
  async e3a_teaser(M, p) { const K = kit(M);
    if (p.v === 'forzada') { await local(M, {noche: true, luces: [3, 7], girando: false, cambio: 'forzada', reloj: [3, 12]}); return va(M, p, [4.7, 1.3, -2.1], [5.3, 1.1, -2.9], [6.0, .85, -5.2], [6.0, .8, -5.2]) }
    if (p.v === 'reloj') { const h = await local(M, {noche: true, luces: [2], girando: false, reloj: [10, 58]}); K.tick(t => h.reloj.poner(10, 58 + Math.min(2, t * 2.2))); return va(M, p, [4.6, 2.2, -2.0], [5.3, 2.5, -3.1], [5.7, 2.95, -5.9], [5.95, 3.05, -5.9]) }
    await local(M, {girando: false, rotas: [24], abiertas: [24]});
    const l = llaveInglesa(K, {x: .2, y: 1.135, z: .1, tam: 1.7}); l.rotation.set(-PI / 2 + .05, 0, 1.0);
    return va(M, p, [.8, 1.75, 2.9], [.35, 1.6, 2.4], [-.5, 1.2, .3], [-.5, 1.22, .3]) },

  // ================================================================== 1 · THE PREMISE
  // cocina de tu departamento, domingo a la noche. p.v: laptop (el aviso, por encima del hombro) | semi (zoom a SEMI-ABSENTEE) | cara (TÚ iluminada por la pantalla, p.expr) | lee (lee tres veces: los ojos van y vuelven con la cámara)
  async e3a_cocina(M, p) { await cargarFuentes(); const K = kit(M), v = p.v ?? 'laptop', dur = D(p);
    sala(K, {w: 7, d: 5, h: 3, paredTex: SUP.rayas(K, null, {a: '#fdf0e0', b: '#f7e2c9', ancho: 20}), piso: SUP.madera(K, null, {a: '#c99566', b: '#b98257'}), pisoTile: 1.4,
      zocaloTex: SUP.azulejos(K, null, {a: '#d6ecf8', junta: '#a9cfe6'}), zocaloH: .9, guarda: P.coral, ventanas: [{lado: 'fondo', x: 1.4, y: 1.05, w: 1.6, h: 1.3, cortina: P.coral}], techo: false});
    K.rb(2.6, .88, .6, P.blanco, -1.9, .44, -2.15); K.rb(2.7, .05, .66, '#e9e2d6', -1.9, .9, -2.12, {r: .3}); for (let i = 0; i < 4; i++) K.rb(.6, .7, .02, P.menta, -3.0 + i * .65, .45, -1.84, {rad: .02}); K.rb(2.4, .7, .36, P.menta, -1.9, 2.15, -2.3);
    PR.mesa(K, {x: 0, z: 0, w: 1.2, d: .8, h: .75, color: P.maderaClara}); PR.silla(K, {x: -.82, z: 0, ry: PI / 2, color: P.coral}); PR.cuadro(K, {x: -2.5, y: 1.95, z: -1.98, icono: 'casa', fondo: P.cielo, w: .5, h: .6});
    const aviso = K.tex(1280, 820, (c, w, h) => { c.fillStyle = '#f7fbff'; c.fillRect(0, 0, w, h); c.fillStyle = '#dfe7f1'; c.fillRect(0, 0, w, 84); rr(c, 20, 14, 420, 80, 16, '#ffffff'); rr(c, 456, 14, 420, 66, 16, '#cfd9e6'); tx(c, 'BUSINESS FOR SALE', 230, 52, 34); tx(c, 'SAVINGS  $60,000', 666, 48, 34, P.verdeOsc);
      rr(c, 40, 120, 600, 400, 24, '#cfe6f7'); c.fillStyle = '#f2eadc'; c.fillRect(90, 250, 500, 230); rr(c, 90, 190, 500, 76, 12, LAV.azul); tx(c, 'WASH & GO', 340, 230, 54, '#fff'); for (let i = 0; i < 5; i++) { rr(c, 112 + i * 92, 330, 80, 130, 10, '#ffffff'); c.fillStyle = LAV.azul; c.fillRect(112 + i * 92, 334, 80, 22); c.beginPath(); c.arc(152 + i * 92, 408, 30, 0, 7); c.fillStyle = LAV.agua; c.fill(); c.lineWidth = 6; c.strokeStyle = '#9aa3b2'; c.stroke() }
      tx(c, 'LAUNDROMAT', 680, 160, 66, P.tinta, 'left'); tx(c, 'Columbus, Ohio', 680, 226, 44, '#6a7284', 'left'); tx(c, '30 washers', 680, 310, 50, P.tinta, 'left'); tx(c, '30 dryers', 680, 376, 50, P.tinta, 'left'); tx(c, '$440,000', 680, 466, 78, P.rojo, 'left');
      rr(c, 40, 570, 1200, 200, 30, '#fff1c9'); tx(c, '“Semi-absentee”', 640, 672, 118, P.tinta) });
    PR.laptop(K, {x: -.25, y: .75, z: 0, ry: -PI / 2, tex: aviso}); PR.taza(K, {x: -.3, y: .75, z: .32, color: P.manteca}); PR.calculadora(K, {x: .22, y: .75, z: -.22, ry: .3, cifra: '60,000'});
    PR.lampColgante(K, {x: 0, y: 3, z: 0, cable: 1.05, luz: 3, alcance: 3.2}); const glow = new M.THREE.PointLight('#a8d4ff', .28, 2.2, 1.2); glow.position.set(-.4, 1.05, .1); M.S.add(glow); luz(M, 'interiorNoche', {radio: 6, brillo: .8});
    // la pantalla mira a −x (hacia TÚ): plano por encima del hombro sin personaje en los insertos
    if (v === 'laptop') return va(M, p, [-1.05, 1.32, .5], [-.95, 1.2, .28], [-.13, .88, 0], [-.11, .87, 0]);
    if (v === 'semi') return va(M, p, [-.9, 1.14, .2], [-.68, 1.0, .08], [-.12, .9, 0], [-.13, .855, 0]);
    const yo = await tu(M, {x: -.82, y: ySentado(.48), z: 0, ry: PI / 2, look: 'casa', tramos: [[0, 'sit']]}); cara(M, yo, p.expr ?? 'canchera');
    if (v === 'lee') { const cab = yo.getObjectByName('head'), y0 = cab.rotation.y; yo.userData.ent.upd = t => { cab.rotation.y = y0 + Math.sin(u01(t, .2, dur) * PI * 6) * .16 }; return va(M, p, [.55, 1.5, 1.55], [.25, 1.42, 1.3], [-.8, .86, 0], [-.8, .9, 0]) }
    return va(M, p, [.75, 1.55, 1.9], [.5, 1.45, 1.6], [-.75, .84, .0], [-.75, .87, 0]) },
  // mesa de estudio con lo que NO tenés. p.v: comida (manzanas y torta con una cruz) | camisa (camisa limpia doblada, gira y brilla)
  async e3a_nada(M, p) { const v = p.v ?? 'comida', K = mesaEst(M, {fondo: v === 'camisa' ? FONDOS.cielo : FONDOS.rosa});
    if (v === 'comida') { await Promise.all([M.put('cake', {x: -.45, y: .75, z: 0, h: .4}), M.put('apple', {x: .1, y: .75, z: .1, h: .26}), M.put('burger', {x: .55, y: .75, z: 0, h: .28})]);
      const x = K.grupo(.48, 1.32, .1); K.panel(.4, .4, K.tex(256, 256, c => icono(c, 'cruz', 128, 128, 240)), 0, 0, 0, {parent: x, alpha: true, ei: .5}); pop(K, x, .35);
      return va(M, p, [.7, 1.45, 2.7], [.3, 1.35, 2.3], [.05, .96, 0]) }
    const g = K.grupo(0, .75, 0); K.cy(.42, .05, '#ffffff', 0, .025, 0, {parent: g, seg: 40}); for (let i = 0; i < 3; i++) K.rb(.5, .055, .4, [P.cielo, '#ffffff', LAV.amarillo][i], 0, .08 + i * .058, 0, {parent: g, rad: .025});
    for (const s of [-1, 1]) K.rb(.13, .025, .08, '#fff4c9', s * .075, .24, .12, {parent: g, ry: s * .5, rad: .01}); for (let i = 0; i < 3; i++) K.sp(.012, P.tinta, 0, .228, .05 - i * .08, {parent: g, s: [1, .4, 1]});
    for (let i = 0; i < 4; i++) { const b = K.grupo([-.55, .5, -.4, .6][i], [1.1, 1.25, 1.35, 1.0][i], [.1, 0, -.2, .2][i]); for (const r of [0, PI / 2]) K.rb(.014, .13, .014, '#ffffff', 0, 0, 0, {parent: b, rz: r, e: '#fff', ei: 1, rad: .006}); K.tick(t => { b.scale.setScalar(.5 + .5 * Math.sin(t * 4 + i * 1.7)); b.rotation.z = t }) }
    K.tick(t => { g.rotation.y = -.3 + t * .7 }); return va(M, p, [.3, 1.6, 2.1], [.1, 1.45, 1.75], [0, .92, 0]) },
  // el local en miniatura sobre la mesa. p.v: compra (cae la llave) | precio ($440,000) | veces (tres fajos y medio de ganancia al lado) | alquiler (cartel LEASE)
  async e3a_maqueta(M, p) { await cargarFuentes(); const v = p.v ?? 'compra', K = mesaEst(M, {fondo: {precio: FONDOS.rosa, veces: FONDOS.lila, alquiler: FONDOS.menta}[v] ?? FONDOS.crema}), dur = D(p);
    const m = maquetaLocal(K, {x: v === 'veces' ? -.5 : 0, ry: .15});
    if (v === 'compra') { const l = llaveroGigante(K, {x: .5, y: 1.0, z: .62, tam: 2.4}); cae(K, [l], .5, 0, .6); K.tick(t => { l.rotation.z = Math.sin(t * 5) * .15 * (1 - u01(t, 1.2, 3)) }) }
    if (v === 'precio') { const e = etiqueta(K, '$440,000', {x: .0, y: 1.72, z: .1, w: .86, h: .26}); pop(K, e, p.ev ?? .25); K.tick(t => { e.position.y = 1.72 + Math.sin(t * 2.2) * .015 }) }
    if (v === 'alquiler') { const e = etiqueta(K, 'LEASE · 10 YEARS', {x: 0, y: 1.72, z: .1, w: 1.1, h: .24, fondo: LAV.azulOsc}); pop(K, e, .25) }
    if (v === 'veces') { const F = []; for (let i = 0; i < 4; i++) { const g = K.grupo(.62 + (i % 2) * .03, .75 + i * .19, .05); const k = i === 3 ? .5 : 1; for (let j = 0; j < 3; j++) fajo(K, {parent: g, y: j * .05 * k, alto: .047 * k, w: .5, d: .24, ry: (j - 1) * .02, bandaColor: P.verde}); K.rb(.54, .018, .28, LAV.azulOsc, 0, .155 * k + .01, 0, {parent: g, rad: .005}); etiqueta(K, ['1', '2', '3', '½'][i], {x: .38, y: .075 * k, z: .05, w: .13, h: .1, fondo: P.verdeOsc, parent: g}); F.push(g) } cae(K, F, .3, Math.min(.55, dur * .14), .5, .6) }
    return v === 'veces' ? va(M, p, [.6, 1.75, 3.5], [.35, 1.6, 3.05], [.12, 1.05, 0]) : gira(M, p, [0, 0, 0], 3.3, 2.75, 1.85, 1.6, -.35, .25, [0, v === 'compra' ? 1.02 : 1.16, 0]) },
  // mapa de Columbus en miniatura: el río, el centro, el campus con su estadio en herradura y el pin del local
  async e3a_mapa(M, p) { await cargarFuentes(); const K = kit(M), r = rnd(23), dur = D(p); luz(M, 'mediodia', {radio: 10}); K.rb(15, .5, 11, '#e9dccb', 0, -.25, 0, {rad: .08}); K.bx(80, .1, 80, '#bfe0d2', 0, -.62, 0, {cast: false});
    for (let i = 0; i < 24; i++) K.bx(.8, .05, .62, K.mat('#5fb6e8', {r: .2}), -2.6 + Math.sin(i * .3) * .6, .01 + (i % 2) * .004, -5.3 + i * .46, {cast: false});
    for (const z of [-3.4, -.4, 2.6]) K.bx(15, .03, .28, '#6d717c', 0, .06, z, {cast: false}); for (const x of [-5.2, .2, 3.4]) K.bx(.28, .034, 11, '#6d717c', x, .062, 0, {cast: false});
    for (const x of [-6.4, -4.2, 1.8, 5.0, 6.4]) for (const z of [-4.4, -1.9, 1.1, 4.1]) { if (x === 1.8 && (z === -1.9 || z === 1.1)) continue; const n = 1 + (r() * 2 | 0); for (let k = 0; k < n; k++) { const alto = .3 + r() * .5 + (z > 3 && x > 0 ? 1.3 : 0); K.rb(.7, alto, .7, ['#ffb38a', '#8cc8f0', '#9bdca0', '#f59e8a', '#c8a8f0'][(r() * 5) | 0], x - .3 + k * .75, alto / 2, z + (r() - .5) * .3, {rad: .05}) } }
    for (let i = 0; i < 10; i++) { if (i > 1 && i < 5) continue; K.sp(.2, '#4fb37a', -1.5 + (i % 2) * .5, .2, -4.8 + i * 1.05) }
    const e = K.grupo(-.9, .05, -1.9); K.bx(.7, .03, 1.1, '#5fae6a', 0, .02, .1, {parent: e, cast: false}); for (let i = 0; i <= 14; i++) { const a = PI * i / 14; K.rb(.24, .42, .3, i % 2 ? '#d9d4cb' : '#c8402f', Math.cos(a) * .62, .21, -.3 - Math.sin(a) * .5, {parent: e, ry: -a, rad: .03}) } for (const s of [-1, 1]) for (let i = 0; i < 3; i++) K.rb(.28, .42, .34, i % 2 ? '#c8402f' : '#d9d4cb', s * .62, .21, -.1 + i * .34, {parent: e, rad: .03});
    const rot = (s, x, z, w, col) => K.panel(w, w * .2, texCartel(K, [{t: s, col: '#ffffff'}], {w: 1000, h: 200, fondo: col, radio: 60}), x, .1, z, {rx: -PI / 2, alpha: true, ei: .3}); rot('CAMPUS', -.9, -.75, 1.7, '#c8402f'); rot('COLUMBUS, OHIO', 1.8, 1.1, 2.9, LAV.azulOsc);
    const pin = K.grupo(1.7, .05, -1.9); K.co(.24, .8, LAV.azul, 0, .4, 0, {parent: pin, rx: PI}); K.sp(.42, LAV.azul, 0, 1.05, 0, {parent: pin}); K.panel(.52, .52, K.tex(256, 256, c => { c.beginPath(); c.arc(128, 128, 124, 0, 7); c.fillStyle = '#fff'; c.fill(); icono(c, 'gota', 128, 128, 180) }), 0, 1.1, .44, {parent: pin, alpha: true, ei: .4});
    cae(K, [pin], .45, 0, .8, .7); return va(M, p, [1.5, 11.5, 10.5], [1.6, 5.4, 7.6], [0, 0, .6], [.7, .5, -.5]) },
  // el celular gigante con videos de "passive income" que pasan en loop (autos caros, billetes, playa). p.v: 'cerca' (más cerca y más rápido)
  async e3a_celular(M, p) { await cargarFuentes(); const K = mesaEst(M, {fondo: FONDOS.lila}), dur = D(p), cerca = p.v === 'cerca';
    const T = ['PASSIVE INCOME', 'EASY MONEY', '$10K / MONTH', 'QUIT YOUR JOB', 'BUY A LAUNDROMAT', 'WHILE I SLEEP'], C = [['#ff8a5c', 'auto'], ['#5aa9e6', 'dolar'], ['#f5b83d', 'billete'], ['#8f7be0', 'auto'], ['#2fae74', 'llave'], ['#e4513f', 'sol']];
    const t1 = K.tex(512, 2160, (c, w) => { c.fillStyle = '#14161c'; c.fillRect(0, 0, w, 2160); T.forEach((s, i) => { const y = i * 360; rr(c, 16, y + 14, w - 32, 270, 22, C[i][0]); icono(c, C[i][1], w / 2, y + 118, 170); tx(c, s, w / 2, y + 240, s.length > 14 ? 46 : 54, '#fff'); c.beginPath(); c.arc(w - 70, y + 66, 30, 0, 7); c.fillStyle = 'rgba(0,0,0,.45)'; c.fill(); c.beginPath(); c.moveTo(w - 80, y + 50); c.lineTo(w - 54, y + 66); c.lineTo(w - 80, y + 82); c.fillStyle = '#fff'; c.fill(); rr(c, 24, y + 300, 340, 18, 9, '#5b6373'); rr(c, 24, y + 330, 200, 14, 7, '#3d4454') }) });
    t1.wrapT = M.THREE.RepeatWrapping; t1.repeat.set(1, .46); const g = K.grupo(0, .78, 0, {rx: -.12}); K.rb(.62, 1.18, .06, '#1c2230', 0, .6, 0, {parent: g, rad: .05}); K.panel(.56, 1.08, t1, 0, .6, .034, {parent: g, ei: .85}); K.rb(.16, .03, .01, '#1c2230', 0, 1.11, .042, {parent: g, rad: .005});
    K.tick(t => { const n = t * (cerca ? 1.6 : 1.1), e = Math.floor(n) + ease(Math.min(1, (n % 1) / .55)); t1.offset.y = .54 - e / 6; g.rotation.y = -.25 + Math.sin(t * .8) * .08 });
    PR.taza(K, {x: -.75, y: .75, z: .1, color: P.manteca}); fajo(K, {x: .75, y: .75, z: .1, alto: .12, ry: .3});
    return cerca ? va(M, p, [-.4, 1.5, 1.9], [-.15, 1.45, 1.6], [0, 1.36, 0]) : va(M, p, [.7, 1.6, 3.1], [.35, 1.5, 2.6], [0, 1.28, 0]) },
  // el sueño: TÚ en la playa con anteojos, mirando las cámaras del local en el teléfono. p.v: 'ancho' | 'cerca'
  async e3a_playa(M, p) { await cargarFuentes(); const K = kit(M); luz(M, 'manana', {radio: 12}); M.box(200, .2, 200, '#f0dcae', 0, -.1, 0, {cast: false}); K.bx(200, .05, 120, K.mat('#4fb3d9', {r: .15, m: .1}), 0, .02, -66, {cast: false});
    const olas = []; for (let i = 0; i < 4; i++) olas.push(K.rb(60, .05, .3, '#ffffff', 0, .07, -6.6 - i * 3, {cast: false})); K.tick(t => olas.forEach((o, i) => { o.position.z = -6.6 - i * 3 + Math.sin(t * .9 + i) * .5 }));
    await Promise.all([M.put('tree_palm', {x: -4.2, z: -3, h: 5}), M.put('tree_palm', {x: 5.2, z: -4.2, h: 6, ry: 1.2})]);
    K.cy(.04, 2.7, '#fff', 1.15, 1.35, -.5, {seg: 10}); for (let i = 0; i < 8; i++) { const m = new M.THREE.Mesh(new M.THREE.ConeGeometry(1.5, .55, 6, 1, true, i * PI / 4, PI / 4), K.mat(i % 2 ? '#ffffff' : LAV.rojo, {side: M.THREE.DoubleSide})); m.position.set(1.15, 2.72, -.5); m.castShadow = true; M.S.add(m) }
    const sillon = K.grupo(0, 0, 0); K.rb(.8, .1, .95, LAV.amarillo, 0, .42, -.12, {parent: sillon, rad: .04}); K.rb(.8, .95, .1, LAV.amarillo, 0, .85, -.5, {parent: sillon, rx: -.25, rad: .04}); for (const [x, z] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) K.cy(.03, .4, P.madera, x * .34, .2, -.12 + z * .4, {parent: sillon});
    const yo = await tu(M, {x: 0, y: ySentado(.48), z: -.12, look: 'casa', ry: 0, tramos: [[0, 'sit']]}); const cab = yo.getObjectByName('head'); cara(M, yo, 'feliz'); for (const s of [-1, 1]) K.rb(.11, .075, .02, P.negro, s * .07, .137, .178, {parent: cab, rad: .008}); K.rb(.06, .014, .012, P.negro, 0, .15, .182, {parent: cab, rad: .004});
    const cel = K.grupo(-.78, .92, .55, {ry: .35, rx: -.1}); K.rb(.62, .4, .03, P.negro, 0, 0, 0, {parent: cel, rad: .03}); K.panel(.57, .35, K.tex(570, 350, (c, w, h) => { c.fillStyle = '#20262f'; c.fillRect(0, 0, w, h); for (let i = 0; i < 4; i++) { const x = 8 + (i % 2) * 281, y = 8 + (i >> 1) * 171; rr(c, x, y, 273, 163, 8, '#cfd8df'); for (let k = 0; k < 4; k++) { rr(c, x + 16 + k * 62, y + 60, 54, 80, 6, '#fff'); c.beginPath(); c.arc(x + 43 + k * 62, y + 104, 19, 0, 7); c.fillStyle = '#7fa8c4'; c.fill() } tx(c, 'CAM ' + (i + 1), x + 50, y + 26, 26, '#c8402f') } }), 0, 0, .018, {parent: cel, ei: .8}); K.cy(.02, .72, P.madera, 0, -.55, -.05, {parent: cel});
    PR.vaso(K, {x: .72, y: .5, z: .35, color: P.coral, sorbete: P.manteca}); K.cy(.22, .5, P.madera, .72, .25, .35);
    return p.v === 'cerca' ? va(M, p, [-.9, 1.7, 3.6], [-.6, 1.6, 3.1], [-.25, .86, 0]) : va(M, p, [-2.4, 2.0, 7.4], [-1.2, 1.6, 5.4], [.2, 1.15, 0], [.0, 1.0, 0]) },
  // tres bultos tapados con sábanas en el local oscuro, uno por costo oculto; un reflector pasa de uno a otro
  async e3a_tapados(M, p) { await local(M, {noche: true, luces: [9], girando: false}); const K = kit(M), dur = D(p);
    const xs = [-1.45, 0, 1.45]; const col = ['#e9e4f2', '#dfeaf5', '#f3e7da'];
    xs.forEach((x, i) => { const g = K.grupo(x - .1, 0, 5.0); K.rb(.8, .3, .8, LAV.azulOsc, 0, .15, 0, {parent: g, rad: .04}); K.rb(.62, .8 + (i % 2) * .15, .62, col[i], 0, .65, 0, {parent: g, rad: .18}); for (let k = 0; k < 10; k++) { const a = k / 10 * 2 * PI; K.co(.13, .55, col[i], Math.sin(a) * .29, .54, Math.cos(a) * .29, {parent: g}) } K.tick(t => { g.rotation.z = Math.sin(t * 9 + i * 2) * .02 * Math.max(0, Math.sin(t * 2 - i * 1.4)) }) });
    const s = new M.THREE.SpotLight('#fff1cf', 60, 12, .3, .5, 1.4); s.position.set(0, 3.3, 7.4); s.castShadow = false; M.S.add(s, s.target); K.tick(t => { const u = u01(t, 0, dur) * 2; s.target.position.set(lerp(-1.5, 1.4, u / 2), .6, 5) });
    return va(M, p, [-.9, 1.7, 10.6], [.5, 1.5, 9.7], [-.1, 1.05, 5], [-.1, 1.05, 5]) },

  // ================================================================== 2 · LEVEL 1 · THE DEAL
  // FRANK en el local. p.v: cruzado (apoyado en un lavarropas, brazos cruzados) | habla (medio) | dos (le muestra el libro a TÚ) | hombros (se encoge de hombros)
  async e3a_frank(M, p) { const v = p.v ?? 'cruzado', dur = D(p), h = await local(M, {}); despeja(h, 'sillas', 'carro', 'canasto'); const K = kit(M);
    if (v === 'dos') { const [f, yo] = await Promise.all([FRANK(M, {x: 1.75, y: 0, z: 1.6, ry: .75, tramos: [[0, 'holding-right']]}), TU(M, {x: 3.15, y: 0, z: 1.6, ry: -.7, tramos: [[0, 'idle'], [dur * .5, 'emote-yes']]})]); cara(M, yo, 'preocupada'); cara(M, f, 'feliz');
      const o = K.grupo(0, 0, 0, {ry: .5, rx: .45}); K.rb(.44, .32, .03, P.verdeOsc, 0, 0, 0, {parent: o, rad: .01}); K.panel(.4, .28, hojaTexto(K, {titulo: 'BOOKS', color: P.verdeOsc, filas: [[null], [null]], w: .4, h: .28}), 0, 0, .02, {parent: o, ei: .2}); lleva(M, f, 'right', o, [.1, .1, .14]);
      return va(M, p, [3.2, 1.45, 6.8], [3.0, 1.35, 6.3], [2.75, .84, 1.6], [2.78, .86, 1.6]) }
    const f = await FRANK(M, {x: 2.4, y: 0, z: 1.05, ry: .1, tramos: v === 'habla' ? [[0, 'interact-right'], [dur * .35, 'emote-yes'], [dur * .65, 'interact-left']] : v === 'hombros' ? [[0, 'emote-no']] : [[0, 'idle']]});
    cara(M, f, 'feliz');
    if (v === 'cruzado') { suma(f, t => { f.getObjectByName('arm-left').rotation.set(0, -2.0, -.3); f.getObjectByName('arm-right').rotation.set(0, 2.0, .3); f.rotation.z = .05 }); return va(M, p, [4.1, 1.45, 6.0], [3.3, 1.3, 4.9], [2.4, .8, 1.0], [2.4, .76, 1.05]) }
    if (v === 'hombros') { suma(f, t => { const u = ease(u01(t, .1, .5)); f.getObjectByName('arm-left').rotation.set(0, -.6 * u, .5 * u - .6 * (1 - u)); f.getObjectByName('arm-right').rotation.set(0, .6 * u, -.5 * u + .6 * (1 - u)) }); return va(M, p, [1.6, 1.15, 4.6], [1.9, 1.1, 4.2], [2.4, .8, 1.05]) }
    return va(M, p, [3.2, 1.25, 4.9], [2.9, 1.2, 4.3], [2.4, .75, 1.05]) },
  // las monedas de 25 centavos de Frank caen en un balde frente a los lavarropas
  async e3a_cuartos(M, p) { const K = mesaEst(M, {fondo: LAV.pared, mesa: '#9fcdf0'}), dur = D(p), r = rnd(8); await cargarFuentes();
    for (let i = 0; i < 4; i++) { const L = lavarropasFrontal(K, {x: -1.32 + i * .88, y: .75, z: -.75, n: 20 + i}); const tb = L.userData.tambor; K.tick(t => { tb.rotation.z = -t * 4 }) }
    const b = K.grupo(0, .75, .35); K.cy(.2, .3, LAV.rojo, 0, .15, 0, {parent: b, r2: .26, seg: 28}); K.to(.26, .014, '#fff', 0, .3, 0, {parent: b, rx: PI / 2}); K.panel(.2, .14, texCartel(K, [{t: '25¢', col: '#fff'}], {w: 300, h: 210}), 0, .17, .245, {parent: b, rx: -.19, alpha: true, ei: .4});
    for (let i = 0; i < 26; i++) { const a = i * 2.4, q = Math.sqrt(i / 26) * .2; K.cy(.045, .012, P.dorado, Math.sin(a) * q, .3 + r() * .05, Math.cos(a) * q, {parent: b, m: .6, r: .3, rx: (r() - .5) * .7, rz: (r() - .5) * .7, seg: 16}) }
    for (let i = 0; i < 16; i++) { const m = K.cy(.045, .012, P.dorado, (r() - .5) * .25, 0, .35 + (r() - .5) * .22, {m: .6, r: .3, seg: 16}); const t0 = i * dur / 18; K.tick(t => { const u = (t - t0) / .5; m.visible = u > 0 && u < 1; m.position.y = 1.9 - .82 * u * u; m.rotation.set(t * 9 + i, i, t * 6) }) }
    return va(M, p, [.6, 1.6, 2.5], [.25, 1.45, 2.05], [0, 1.02, .3]) },
  // papeles sobre la mesa. p.v: libros (ventas $291,600 y la otra hoja con «?») | agua (las facturas del agua caen) | lavados (48,600 al año) | aumento (agua +18 %, cloaca +8 %) | proyecto ($465,000) | alquiler (contrato $4,545, +3 %) | firma (el contrato del préstamo, cae el sello) | garantia (PERSONAL GUARANTEE)
  async e3a_papel(M, p) { await cargarFuentes(); const v = p.v ?? 'libros', dur = D(p); const K = mesaEst(M, {mesa: v === 'aumento' ? '#e8eef6' : P.madera, fondo: FONDOS.crema});
    const cenit = (z = 1.05, x = 0, a = 2.25, b = 1.95) => va(M, p, [x + .22, a, z], [x, b, z - .15], [x, .76, .15]);
    if (v === 'libros') { K.rb(1.02, .05, .68, P.verdeOsc, 0, .775, 0, {rad: .015}); for (const [s, t2] of [[-1, hojaTexto(K, {titulo: 'SALES', color: P.verdeOsc, filas: [[null], [null], [null], [null], [null]], total: ['Year', '$291,600', P.verdeOsc]})], [1, hojaTexto(K, {titulo: 'CASH FLOW', color: P.verdeOsc, filas: [[null], [null], [null], [null], [null]], total: ['Left', '?', P.verdeOsc]})]]) hoja(K, t2, {x: s * .235, y: .81, w: .46, h: .6}); PR.monedas(K, {x: .72, y: .75, z: .1, n: 6}); PR.calculadora(K, {x: -.75, y: .75, z: .05, ry: .2, cifra: '291,600'}); return cenit(1.15, .0, 2.0, 1.72) }
    if (v === 'agua') { const F = []; for (let i = 0; i < 6; i++) F.push(hoja(K, hojaTexto(K, {titulo: 'WATER + SEWER', filas: [[['JAN', 'MAR', 'MAY', 'JUL', 'SEP', 'NOV'][i], 'last year'], [null], [null], [null]], sello: 'PAID'}), {x: -.62 + i * .25, y: .75 + i * .014, z: (i % 2) * .08 - .04, ry: (i - 2.5) * -.07})); cae(K, F, .05, dur * .1, .5, .6); PR.calculadora(K, {x: .95, y: .75, z: .25, ry: -.2, cifra: '48,600'}); return cenit(1.3, 0, 2.15, 1.95) }
    if (v === 'lavados') { hoja(K, hojaTexto(K, {titulo: 'WATER + SEWER', filas: [['Last year', '12 bills'], [null], [null], [null]], total: ['Washes', '48,600', LAV.azulOsc]}), {x: -.2, y: .75, ry: .05, w: .56, h: .72}); PR.calculadora(K, {x: .48, y: .75, z: .12, ry: -.15, cifra: '48,600'}).scale.setScalar(1.4); const c = K.panel(.34, .34, K.tex(256, 256, c => icono(c, 'check', 128, 128, 240)), .0, .79, -.1, {rx: -PI / 2, alpha: true, ei: .3}); if (p.ok) pop(K, c, .25); else c.visible = false; return cenit(1.15, .08, 1.95, 1.7) }
    if (v === 'aumento') { const B = [['WATER', 1.18, '+18%', 1], ['SEWER', 1.08, '+8%', 1]]; B.forEach(([n, k, s], i) => { const x = -.6 + i * 1.0, y = .75; K.cy(.24, .5, K.mat('#dff2ff', {r: .2, op: .45}), x, y + .3, -.2, {seg: 32, cast: false}); const a = K.cy(.215, .42, i ? '#7d9a7a' : '#4fa9e8', x, y + .26, -.2, {seg: 32}); K.cy(.25, .04, P.acero, x, y + .03, -.2, {seg: 32, m: .5}); K.tick(t => { const u = ease(u01(t, (p.ev ?? .3) * dur + i * .5, (p.ev ?? .3) * dur + i * .5 + .7)); a.scale.y = lerp(.55, .55 * (i ? 1.12 : 1.5), u); a.position.y = y + .05 + .21 * a.scale.y });
        etiqueta(K, n, {x, y: 1.43, z: -.2, w: .5, h: .15, fondo: i ? '#5b7a58' : LAV.azul}); const e = etiqueta(K, s, {x: x + .3, y: 1.12, z: .1, w: .4, h: .2}); pop(K, e, (p.ev ?? .3) * dur + i * .5 + .15) }); return va(M, p, [.4, 1.6, 3.0], [.2, 1.5, 2.65], [.05, 1.04, -.1]) }
    if (v === 'proyecto') { hoja(K, hojaTexto(K, {titulo: 'THE DEAL', color: LAV.azulOsc, filas: [['Price', '$440,000'], ['Cash for the till', '$15,000'], ['Closing costs', '$10,000']], total: ['TOTAL', '$465,000', P.rojo], w: .56, h: .56}), {x: -.1, y: .75, w: .7, h: .7, ry: .04}); PR.boligrafo(K, {x: .42, y: .752, z: .15}); PR.taza(K, {x: -.72, y: .75, z: -.2, color: LAV.azul}); return cenit(1.1, 0, 1.9, 1.6) }
    if (v === 'alquiler') { hoja(K, hojaTexto(K, {titulo: 'LEASE', color: '#7a4a8f', filas: [['Rent / month', '$4,545'], ['Every year', '+3%', P.rojo], ['Term', '10 years'], [null]], total: ['Total', '?', P.rojo]}), {x: -.08, y: .75, w: .56, h: .74, ry: -.05}); llaveroGigante(K, {x: .5, y: .775, z: .12, tam: 1.8}).rotation.x = -PI / 2; return cenit(1.1, 0, 1.95, 1.62) }
    if (v === 'torre') { const H = []; for (let i = 0; i < 10; i++) { const q = K.grupo(0, .75 + i * .06, 0, {ry: ((i * 3) % 5 - 2) * .05}); K.rb(.7, .055, .5, i % 2 ? '#fffdf6' : '#f1ece0', 0, .0275, 0, {parent: q, rad: .01}); K.panel(.3, .042, texCartel(K, [{t: 'YEAR ' + (i + 1), col: '#7a4a8f'}], {w: 700, h: 100}), 0, .028, .2515, {parent: q, alpha: true, ei: .2}); H.push(q) } cae(K, H, 0, dur * .085, .22, .25); return va(M, p, [.75, 1.35, 2.6], [.35, 1.55, 2.3], [0, .95, 0], [0, 1.08, 0]) }
    const gar = v === 'garantia', q = hoja(K, hojaTexto(K, gar ? {titulo: 'LEASE · PAGE 38', color: '#7a4a8f', filas: [[null], [null], ['PERSONAL', 'GUARANTEE', P.rojo], [null]]} : {titulo: 'SBA LOAN', color: LAV.azulOsc, filas: [['Amount', '$418,500'], ['Rate', '10%'], ['Term', '10 years'], [null]]}), {x: 0, y: .75, w: .6, h: .78}); q.rotation.y = .05;
    const f = K.tex(500, 160, c => { c.strokeStyle = P.azul; c.lineWidth = 9; c.lineCap = 'round'; c.beginPath(); c.moveTo(20, 100); c.bezierCurveTo(80, -20, 110, 180, 180, 70); c.bezierCurveTo(230, 10, 250, 170, 320, 80); c.bezierCurveTo(370, 30, 400, 120, 480, 60); c.stroke() }); const fi = K.grupo(-.02, .775, .27); K.bx(.42, .004, .008, P.tinta, 0, -.008, .055, {parent: fi, cast: false}); const fm = K.panel(.36, .11, f, 0, 0, 0, {parent: fi, rx: -PI / 2, alpha: true, ei: .1}); fi.visible = true;
    const boli = K.grupo(0, .79, .25, {rz: -.7}); K.cy(.014, .34, gar ? P.rojo : P.azul, 0, .18, 0, {parent: boli}); K.co(.014, .04, P.acero, 0, .0, 0, {parent: boli, rx: PI}); K.tick(t => { const u = ease(u01(t, dur * .15, dur * .6)); fm.scale.x = Math.max(.001, u); fm.position.x = -.18 * (1 - u); boli.position.x = -.2 + .36 * u; boli.position.z = .27 + Math.sin(u * 26) * .03 * (u < 1 ? 1 : 0) });
    return cenit(1.15, .05, 1.85, 1.55) },
  // el aumento del agua: calendario que arranca la hoja de diciembre y queda JAN 1
  async e3a_enero(M, p) { await cargarFuentes(); const K = mesaEst(M, {fondo: FONDOS.cielo}), dur = D(p); const hojaC = (a, b, col) => K.tex(500, 560, (c, w, h) => { c.fillStyle = '#fff'; c.fillRect(0, 0, w, h); c.fillStyle = col; c.fillRect(0, 0, w, 150); tx(c, a, w / 2, 80, 100, '#fff'); tx(c, b, w / 2, 365, 280, P.tinta) });
    K.rb(.86, .98, .08, LAV.azulOsc, 0, 1.24, -.06, {rad: .03}); K.panel(.78, .88, hojaC('JAN', '1', LAV.rojo), 0, 1.22, -.005, {ei: .25}); const h = K.grupo(0, 1.66, .02); K.bx(.78, .88, .006, '#fff', 0, -.44, 0, {parent: h}); K.panel(.78, .88, hojaC('DEC', '31', '#6a7284'), 0, -.44, .006, {parent: h, ei: .25});
    for (let i = 0; i < 4; i++) K.to(.03, .008, P.acero, -.27 + i * .18, 1.69, .0, {ry: PI / 2}); K.tick(t => { const u = u01(t, dur * .22, dur * .22 + .9); h.rotation.x = -ease(Math.min(1, u * 1.6)) * 1.2; h.rotation.z = u * .5; h.position.set(u * u * 1.8, 1.66 - u * u * .6, .02 + u * .7); h.visible = u < 1 });
    for (const [x, z] of [[-.8, .1], [.85, 0]]) K.sp(.1, LAV.agua, x, .84, z, {s: [1, 1.2, 1]}); return va(M, p, [-.7, 1.45, 3.1], [-.25, 1.35, 2.5], [0, 1.15, 0]) },
  // TÚ en la mesa de doblar con las facturas y la calculadora. p.expr, p.v: 'ancho' | 'cerca'
  async e3a_tu_facturas(M, p) { const h = await local(M, {}); const K = kit(M); tarima(K, -2.1, 2.75); const yo = await TU(M, {x: -2.1, y: .3, z: 2.8, ry: .0, tramos: [[0, 'interact-right']]}); cara(M, yo, p.expr ?? 'preocupada');
    for (let i = 0; i < 4; i++) hoja(K, hojaTexto(K, {titulo: 'WATER', filas: [[null], [null], [null]], sello: 'PAID'}), {x: -2.7 + i * .3, y: .93 + i * .012, z: 3.92, ry: (i - 1.5) * .15, w: .3, h: .4}); PR.calculadora(K, {x: -1.35, y: .93, z: 3.9, ry: .1, cifra: '48,600'});
    return p.v === 'cerca' ? va(M, p, [-1.6, 1.7, 6.8], [-1.85, 1.6, 6.2], [-2.1, 1.08, 2.9]) : va(M, p, [.2, 1.9, 8.4], [-.9, 1.7, 7.4], [-2.1, 1.02, 3.0]) },
  // la oficina del banco: LA OFICIAL con la carpeta SBA. p.v: dos (TÚ y ella) | habla (primer plano) | carpeta (TÚ mira, la carpeta cruza el escritorio)
  async e3a_banco(M, p) { const v = p.v ?? 'dos', dur = D(p), {K, f} = await oficinaBanco(M); const of = await OFICIAL(M, {x: 0, y: .28, z: -.95, ry: v === 'habla' ? .1 : 0, tramos: v === 'habla' ? [[0, 'interact-right'], [dur * .45, 'emote-yes'], [dur * .7, 'interact-left']] : [[0, 'emote-yes']]}); cara(M, of, 'feliz');
    if (v === 'habla') return va(M, p, [.9, 1.6, 2.7], [.6, 1.55, 2.2], [0, 1.05, -.95], [0, 1.08, -.95]);
    const yo = await TU(M, {x: .85, y: ySentado(.48), z: 1.25, ry: PI - .5, tramos: [[0, 'sit']]});
    if (v === 'carpeta') K.tick(t => { f.position.z = lerp(-.3, .12, ease(u01(t, .1, .9))) });
    return va(M, p, [-1.9, 1.75, 4.2], [-1.2, 1.65, 3.7], [.2, .95, -.2], [.2, .95, -.2], 34) },
  // la plata en pilas a escala. p.v: tuya ($46,500 sola) | banco (la pila de $418,500, nueve veces más alta, crece al lado) | queda (de $124,852 se va la parte del préstamo y quedan $58,480) | poco (los $13,500 que te quedan)
  async e3a_pilas(M, p) { await cargarFuentes(); const v = p.v ?? 'banco', dur = D(p), K = mesaEst(M, {fondo: {banco: FONDOS.cielo, queda: FONDOS.menta, poco: FONDOS.rosa}[v] ?? FONDOS.crema});
    if (v === 'poco') { PR.alcancia(K, {x: -.32, y: .75, z: -.05, ry: -.5}); pila(K, .3, .1, .045); PR.monedas(K, {x: .58, y: .75, z: .2, n: 3}); const e = etiqueta(K, '$13,500', {x: .32, y: 1.12, z: -.05, w: .5, h: .19, fondo: P.verdeOsc}); pop(K, e, .3 * dur); return va(M, p, [.35, 1.4, 2.4], [.15, 1.25, 1.95], [.02, .95, 0]) }
    if (v === 'queda') { const n = 10, F = []; for (let i = 0; i < n; i++) { const g = K.grupo(-.25, .75 + i * .075, 0); fajo(K, {parent: g, alto: .072, w: .52, d: .26, ry: ((i * 7) % 5 - 2) * .02, bandaColor: i >= 5 ? P.rojo : P.verde}); F.push(g) } const y0 = F.map(f => f.position.y);
      const t0 = dur * (p.ev ?? .25); K.tick(t => F.forEach((f, i) => { if (i < 5) return; const u = ease(u01(t, t0 + (9 - i) * .1, t0 + (9 - i) * .1 + .75)); f.position.x = -.25 + u * 1.15; f.position.y = lerp(y0[i], .75 + (9 - i) * .075, u) + Math.sin(u * PI) * .2 }));
      const a = etiqueta(K, 'LOAN', {x: .9, y: 1.32, z: .02, w: .42, h: .16}); pop(K, a, t0 + .9); const b = etiqueta(K, 'YOURS?', {x: -.25, y: 1.32, z: .02, w: .5, h: .16, fondo: P.verdeOsc}); pop(K, b, t0 + 1.1); return va(M, p, [.7, 1.6, 3.1], [.35, 1.45, 2.65], [.25, 1.06, 0]) }
    pila(K, -.42, .1, .07); etiqueta(K, 'YOU', {x: -.42, y: .98, z: .1, w: .3, h: .13, fondo: P.verdeOsc}); if (v === 'tuya') return va(M, p, [.2, 1.35, 2.2], [-.25, 1.15, 1.7], [-.42, .88, .1], [-.42, .9, .1]);
    const B = []; for (let i = 0; i < 9; i++) { const g = K.grupo(.4, .75 + i * .0705, 0); fajo(K, {parent: g, alto: .068, ry: ((i * 7) % 5 - 2) * .025, bandaColor: P.azul}); B.push(g) } cae(K, B, .1, Math.min(.16, dur * .05), .5, .5); const e = etiqueta(K, 'BANK', {x: .4, y: 1.53, z: 0, w: .36, h: .14, fondo: LAV.azulOsc}); pop(K, e, Math.min(1.9, dur * .55)); return va(M, p, [-.1, 1.3, 2.6], [.15, 1.5, 2.5], [-.05, .98, 0], [.0, 1.08, 0]) },
  // la cuota: todos los meses la misma boleta del préstamo cae sobre la mesa ($5,531)
  async e3a_cuota(M, p) { await cargarFuentes(); const K = mesaEst(M, {fondo: FONDOS.rosa}), dur = D(p), F = []; const t1 = hojaTexto(K, {titulo: 'LOAN PAYMENT', color: P.rojo, filas: [['This month', ''], [null]], total: ['Due', '$5,531', P.rojo], h: .42});
    for (let i = 0; i < 7; i++) F.push(hoja(K, t1, {x: (i % 3 - 1) * .045 + (i === 6 ? 0 : 0), y: .75 + i * .012, z: ((i * 2) % 3 - 1) * .03, ry: (i === 6 ? 0 : ((i * 5) % 7 - 3) * .06), w: .6, h: .6})); cae(K, F, 0, dur * .085, .4, .4); return va(M, p, [.25, 2.0, 1.15], [.05, 1.75, .95], [0, .78, .04]) },

  // ================================================================== 3 · LEVEL 2 · OPENING MONTH
  // DENISE. p.v: cafe (6 a.m., ya adentro con un café) | habla (primer plano) | dobla (en la mesa de doblar) | carro (empuja un carro por el pasillo) | punos (choca el puño con TÚ)
  async e3a_denise(M, p) { const v = p.v ?? 'cafe', dur = D(p), man = v === 'cafe' || v === 'habla'; const h = await local(M, {hora: man ? 'manana' : 'dia', girando: man ? 6 : true}); despeja(h, 'sillas', 'carro', 'canasto'); const K = kit(M);
    if (v === 'cafe') { const d = await DENISE(M, {x: 3.1, y: 0, z: 1.2, ry: .1, tramos: [[0, 'holding-right']]}); cara(M, d, 'feliz'); lleva(M, d, 'right', vaso(K)); return va(M, p, [5.0, 1.5, 6.2], [4.0, 1.35, 5.0], [3.0, .85, 1.1], [3.05, .8, 1.2]) }
    if (v === 'habla') { const d = await DENISE(M, {x: 3.1, y: 0, z: 1.2, ry: .05, tramos: [[0, 'interact-right'], [dur * .5, 'emote-yes']]}); cara(M, d, 'feliz'); return va(M, p, [2.4, 1.2, 4.5], [2.7, 1.15, 4.1], [3.1, .76, 1.2]) }
    if (v === 'dobla') { tarima(K, -2.1, 2.75); cara(M, await DENISE(M, {x: -2.1, y: .3, z: 2.8, ry: 0, tramos: [[0, 'interact-right'], [dur * .5, 'interact-left']]}), 'feliz'); return va(M, p, [-3.4, 1.8, 7.2], [-2.6, 1.65, 6.4], [-2.1, 1.06, 2.9]) }
    if (v === 'carro') { const g = carroRopa(K, {x: .5, z: 2.0, ry: PI / 2, seed: 3, perchas: false}); const d = await DENISE(M, {x: -.3, y: 0, z: 2.0, ry: PI / 2, tramos: [[0, 'walk']]}); cara(M, d, 'feliz'); K.tick(t => { const x = .2 + t * .95; d.position.x = x; g.position.x = x + .72 }); suma(d, () => { d.getObjectByName('arm-left').rotation.set(0, -1.45, 0); d.getObjectByName('arm-right').rotation.set(0, 1.45, 0) }); return va(M, p, [3.6, 1.6, 6.6], [3.9, 1.5, 6.2], [1.1, .85, 2.0], [2.2, .8, 2.0]) }
    const [yo, d] = await Promise.all([TU(M, {x: 2.6, y: 0, z: 2.9, ry: PI / 2 - .35, tramos: [[0, 'idle']]}), DENISE(M, {x: 4.1, y: 0, z: 2.9, ry: -PI / 2 + .35, tramos: [[0, 'idle']]})]); cara(M, yo, 'feliz'); cara(M, d, 'feliz');
    const mov = (o, lado, s, x0) => { suma(o, t => { const u = ease(u01(t, .1, .45)); o.getObjectByName('arm-' + lado).rotation.set(0, (lado === 'left' ? -1.25 : 1.25) * u, (lado === 'left' ? -.6 : .6) * (1 - u)); o.position.x = x0 + s * .16 * ease(u01(t, .3, .55)) }) }; mov(yo, 'left', 1, 2.6); mov(d, 'right', -1, 4.1);
    const e = K.grupo(3.35, .72, 3.3); for (let i = 0; i < 8; i++) K.rb(.02, .12, .02, LAV.amarillo, Math.cos(i * PI / 4) * .2, Math.sin(i * PI / 4) * .2, 0, {parent: e, rz: i * PI / 4 - PI / 2, e: LAV.amarillo, ei: .8, rad: .008}); K.tick(t => { const u = u01(t, .55, .95); e.visible = u > 0 && u < 1; e.scale.setScalar(.4 + u) });
    return va(M, p, [3.0, 1.35, 7.4], [3.2, 1.25, 6.7], [3.35, .78, 2.9]) },
  // las máquinas con maña. p.v: nueve (la #9 se traga una moneda y no arranca) | diecisiete (la #17 gotea y hace un charquito)
  async e3a_mania(M, p) { const dur = D(p), h = await local(M, {girando: 14}), K = kit(M);
    if (p.v === 'diecisiete') { const L = h.lavarropas[17], v = h.posLavarropas(17); L.gira = true; const ch = charco(K, {x: v.x + .05, z: v.z + .45, w: 1.1, d: .7, y: .02}); ch.material = K.mat('#5fb0ea', {r: .05, m: .3, op: .85}); K.tick(t => { const u = .35 + .65 * u01(t, 0, dur); ch.scale.set(1.1 * u, 1, .7 * u); L.g.rotation.z = Math.sin(t * 38) * .006 });
      for (let i = 0; i < 5; i++) { const g = K.sp(.022, '#4fa9e8', v.x - .08 + i * .04, 0, v.z + .1, {seg: 10}); K.tick(t => { const u = (t * 1.6 + i * .37) % 1; g.position.y = .36 - .34 * u * u }) } return va(M, p, [v.x - .9, 1.15, 3.2], [v.x - .5, 1.05, 2.8], [v.x, .55, .5], [v.x, .5, .6]) }
    const v = h.posLavarropas(9); h.lavarropas[9].gira = false; const m = K.cy(.05, .012, '#ffc93c', 0, 0, 0, {e: '#ffc93c', ei: .35, seg: 24}); m.rotation.z = PI / 2; const T0 = dur * .12; K.tick(t => { const c = Math.max(0, t - T0) % 1.1, u = ease(Math.min(1, c / .85)); m.position.set(v.x + .03, 1.01, lerp(v.z + .3, v.z - .02, u)); m.visible = c < .85 });
    return va(M, p, [v.x - .45, 1.4, -.8], [v.x - .25, 1.25, -.95], [v.x, .86, v.z]) },
  // el primer sábado en cámara rápida: el reloj corre de 6 a 22, clientes que entran y salen, canastos en fila. p.v: 'ancho' | 'fila'
  async e3a_sabado(M, p) { const dur = D(p), h = await local(M, {reloj: [6, 0]}), K = kit(M); despeja(h, 'sillas', 'canasto'); K.tick(t => { const m = 360 + 960 * u01(t, 0, dur); h.reloj.poner(Math.floor(m / 60), m % 60) });
    const pos = [[-5.1, 2.8, 0, 'interact-right'], [-3.3, 1.15, PI, 'interact-left'], [-1.6, 1.15, PI, 'interact-right'], [.3, 1.2, 2.6, 'idle'], [2.0, 1.15, PI, 'interact-right'], [3.8, 1.3, -2.4, 'emote-yes'], [-2.1, 2.8, 0, 'interact-left'], [4.0, 2.5, .4, 'walk']];
    const G = await Promise.all(pos.map(([x, z, ry, a], i) => extra(M, CLIENTES[[0, 2, 3][i % 3]], {x, y: 0, z, ry, tramos: [[0, a]]}))); G.forEach((o, i) => K.tick(t => { const c = Math.floor((Math.floor(t * 2.4 + 1e-4) + i) / 4); o.visible = (c * 7 + i * 3) % 5 !== 0 && !(p.v === 'fila' && i === 7); o.position.x = pos[i][0] + ((c * 13 + i) % 3 - 1) * .28 }));
    for (let i = 0; i < 6; i++) { const c = canasto(K, {x: -.3 + i * .72, z: 2.35, ry: (i % 3 - 1) * .12, color: [P.cielo, P.rosa, P.manteca, P.menta, P.lila, P.coral][i], seed: i + 2}); K.tick(t => { c.visible = t / dur > i * .12 - .05 }) }
    return p.v === 'fila' ? va(M, p, [5.6, 1.6, 5.2], [4.6, 1.5, 4.6], [.6, .6, 1.8], [.2, .6, 1.8], 34) : va(M, p, [3.4, 2.7, 11.0], [2.2, 2.5, 9.6], [.2, 1.25, -.5], [.4, 1.25, -.5], 34) },
  // los $6 de cada cliente en monedas de $1 sobre la tapa del lavarropas. p.v: entra (caen seis) | servicios (se van $1.29: agua, cloaca, gas y luz)
  async e3a_seis(M, p) { await cargarFuentes(); const K = mesaEst(M, {fondo: LAV.pared, mesa: '#f6f8fb'}), dur = D(p), serv = p.v === 'servicios';
    canasto(K, {x: -.9, y: .75, z: -.4, ry: .25, color: P.cielo}); const L = []; for (let i = 0; i < 6; i++) { const g = K.grupo(-.32 + i * .2, .75, .2); K.cy(.085, .03, P.dorado, 0, .1, 0, {parent: g, rx: PI / 2, m: .5, r: .35, seg: 28}); K.panel(.1, .1, texCartel(K, [{t: '$1', col: '#8a5a12'}], {w: 200, h: 200}), 0, .1, .017, {parent: g, alpha: true, ei: .3}); K.rb(.12, .02, .08, LAV.azulOsc, 0, .01, 0, {parent: g, rad: .006}); L.push(g) }
    if (!serv) { cae(K, L, .05, Math.min(.2, dur * .06), .5, .5); return va(M, p, [.5, 1.4, 2.2], [.25, 1.25, 1.85], [.08, .95, .1]) }
    const ic = [['gota', LAV.agua], ['fuego', '#ffd9a8'], ['rayo', '#ffe08a']]; ic.forEach(([n, c], i) => { const g = K.grupo(.5 + i * .27, 1.3, -.1); K.panel(.24, .24, K.tex(200, 200, q => { q.beginPath(); q.arc(100, 100, 98, 0, 7); q.fillStyle = '#ffffff'; q.fill(); if (n === 'fuego') { q.fillStyle = '#ff7a2f'; q.beginPath(); q.moveTo(100, 25); q.bezierCurveTo(165, 85, 155, 165, 100, 168); q.bezierCurveTo(45, 165, 35, 85, 100, 25); q.fill() } else icono(q, n, 100, 100, 140) }), 0, 0, 0, {parent: g, alpha: true, ei: .4}); pop(K, g, .15 + i * .2) });
    const t0 = dur * (p.ev ?? .3); L.slice(4).reverse().forEach((g, i) => { const x = g.position.x; K.tick(t => { const u = ease(u01(t, t0 + i * .25, t0 + i * .25 + .9)); g.position.set(x + u * .1, .75 + u * .42, lerp(.2, -.12, u)); if (i === 0) g.scale.setScalar(Math.max(.001, 1 - u)); else { g.scale.setScalar(1 - .29 * u); g.position.set(x, .75, .2) } }) }); return va(M, p, [.6, 1.45, 2.6], [.4, 1.35, 2.25], [.25, 1.04, .1]) },
  // TÚ sentada mirando girar los tambores con un café. p.v: 'espalda' (por detrás) | 'frente' (su cara, encantada)
  async e3a_mirar(M, p) { const h = await local(M, {}); despeja(h, 'sillas', 'carro', 'canasto'); const K = kit(M); const fr = p.v === 'frente', x = fr ? 4.2 : 3.6, z = fr ? 3.0 : 3.3, ry = fr ? -1.35 : PI + .25; PR.silla(K, {x, z, ry, color: LAV.amarillo}); const yo = await TU(M, {x: x + Math.sin(ry) * .05, y: ySentado(.48), z: z + Math.cos(ry) * .05, ry, tramos: [[0, 'sit']]}); cara(M, yo, 'feliz'); lleva(M, yo, 'right', vaso(K), [0, .1, 0]);
    const cab = yo.getObjectByName('head'), y0 = cab.rotation.y, z0 = cab.rotation.z; suma(yo, t => { cab.rotation.z = z0 + Math.sin(t * 3.2) * .07; cab.rotation.y = y0 + Math.sin(t * 1.6) * .08 });
    return fr ? va(M, p, [1.0, 1.25, 4.2], [1.4, 1.2, 4.0], [4.2, .85, 3.0]) : va(M, p, [5.0, 1.9, 7.2], [4.4, 1.7, 6.4], [2.6, .8, .8], [2.6, .8, .8], 34) },
  // una madre con tres chicos y cinco canastos ocupa seis lavarropas; DENISE le acerca un carro. p.v: 'ancho' | 'cerca' (la madre y los chicos) | 'seis' (paneo por las seis máquinas)
  async e3a_mama(M, p) { const dur = D(p), v = p.v ?? 'ancho', h = await local(M, {girando: v === 'seis' ? [25, 26, 27, 28, 29, 30] : [1, 4, 6, 10, 13, 25, 26, 27, 28, 29, 30]}), K = kit(M); if (v === 'seis') [25, 26, 27, 28, 29, 30].forEach((n, i) => { h.lavarropas[n].t0 = i * dur * .1 });
    const col = [P.cielo, P.rosa, P.manteca, P.menta, P.lila]; for (let i = 0; i < 5; i++) canasto(K, {x: 1.0 + i * .66, z: 2.55 - (i % 2) * .12, ry: (i % 3 - 1) * .2, color: col[i], seed: i + 3}); despeja(h, 'sillas', 'carro', 'canasto');
    if (v === 'seis') return va(M, p, [.6, 1.25, 3.0], [3.6, 1.2, 3.0], [.9, .7, .3], [3.9, .7, .3], 38);
    const fam = await Promise.all([extra(M, CLIENTES[0], {x: 2.3, y: 0, z: 1.55, ry: .35, tramos: [[0, 'emote-yes'], [dur * .55, 'interact-right']]}), ...[[3, 1.35, 1.65, .2, 'jump'], [3, 3.15, 1.6, -.3, 'emote-no', {gorro: 'gorra', gorroColor: P.verde}], [0, 3.75, 1.75, -.5, 'jump']].map(([i, x, z, ry, a, look]) => extra(M, CLIENTES[i], {x, y: 0, z, ry, h: .92, look, tramos: [[0, a], [dur * .5, 'emote-yes']]}))]); fam.forEach(o => cara(M, o, 'feliz'));
    if (v === 'ancho') { const g = carroRopa(K, {x: 6, z: 2.2, ry: PI / 2, lleno: false, perchas: false}), d = await DENISE(M, {x: 7, y: 0, z: 2.0, ry: -PI / 2, tramos: [[0, 'walk'], [dur * .62, 'emote-yes']]}); cara(M, d, 'feliz'); K.tick(t => { const x = lerp(6.6, 5.4, u01(t, 0, dur * .6)); d.position.x = x; g.position.x = x - .7 }); return va(M, p, [3.8, 2.0, 9.4], [3.5, 1.8, 8.4], [3.3, .85, 1.4], [3.3, .82, 1.4]) }
    return va(M, p, [3.0, 1.45, 6.0], [2.7, 1.35, 5.4], [2.5, .72, 1.5]) },
  // el cierre de marzo: TÚ sobre el mostrador con la bolsa de monedas, billetes y confeti
  async e3a_marzo(M, p) { await cargarFuentes(); const h = await local(M, {}), K = kit(M); tarima(K, -2.1, 2.75); const yo = await TU(M, {x: -2.1, y: .3, z: 2.8, ry: .05, tramos: [[0, 'emote-yes']]}); cara(M, yo, 'feliz'); const F = []; for (let i = 0; i < 4; i++) F.push(fajo(K, {x: -2.75 + i * .02, y: .93 + i * .06, z: 3.95, alto: .057, ry: (i % 3 - 1) * .1})); cae(K, F, .1, .25, .4, .5); for (let i = 0; i < 4; i++) PR.monedas(K, {x: -1.55 + i * .16, y: .93, z: 3.95 - (i % 2) * .1, n: 4 + i, r: .055});
    const c = K.grupo(-.7, 1.35, 3.4, {ry: -.35}); K.rb(.62, .7, .03, '#ffffff', 0, 0, 0, {parent: c, rad: .01}); K.panel(.58, .66, K.tex(400, 455, (q, w, H) => { q.fillStyle = '#fff'; q.fillRect(0, 0, w, H); q.fillStyle = P.verde; q.fillRect(0, 0, w, 110); tx(q, 'MARCH', w / 2, 60, 74, '#fff'); icono(q, 'check', w / 2, 280, 230) }), 0, 0, .02, {parent: c, ei: .25}); K.cy(.02, .55, P.acero, 0, -.45, -.03, {parent: c});
    confeti(K, {centro: [-2, 2.6, 3], t0: .3, n: 120, radio: 1.6}); return va(M, p, [-1.0, 1.8, 7.4], [-1.4, 1.7, 6.7], [-1.95, 1.12, 3.0]) },
};

// oficina del banco (para la OFICIAL). Devuelve {K, f: la carpeta SBA sobre el escritorio}
export async function oficinaBanco(M) { await cargarFuentes(); const K = kit(M);
  sala(K, {w: 7, d: 5.4, h: 3.2, pared: '#dfe7ef', piso: SUP.madera(K, null, {a: '#a8764e', b: '#99683f'}), pisoTile: 1.4, zocalo: '#8a5a3c', zocaloH: 1.0, guarda: P.dorado, rodapie: '#5a3a28', ventanas: [{lado: 'fondo', x: -2.1, y: 1.25, w: 1.4, h: 1.3, cortina: LAV.azulOsc}], techo: false});
  K.rb(2.3, .5, .06, LAV.azulOsc, .75, 2.45, -2.62, {rad: .03}); K.panel(2.1, .38, texCartel(K, [{t: 'BUSINESS LOANS', col: '#fff'}], {w: 1300, h: 240}), .75, 2.45, -2.58, {alpha: true, ei: .4});
  PR.escritorio(K, {x: 0, z: -.1, w: 2.0, d: .8, color: '#8a5a3c'}); K.rb(1.96, .74, .04, '#7a4d32', 0, .372, .285, {rad: .01}); K.rb(.9, .28, .6, '#5a3a28', 0, .14, -1.0, {rad: .02}); PR.monitor(K, {x: -.72, y: .77, z: -.2, ry: 2.5, w: .45, h: .3}); PR.planta(K, {x: 2.7, z: -2.0, tipo: 'alta', h: 1.6, maceta: P.dorado}); PR.silla(K, {x: .85, z: 1.25, ry: PI - .5, color: LAV.azulOsc}); PR.estante(K, {x: 2.2, z: -2.4, w: 1.0});
  const f = K.grupo(.15, .775, 0, {ry: .06}); K.rb(.46, .03, .34, '#e0b36a', 0, .015, 0, {parent: f, rad: .008}); K.panel(.34, .15, texCartel(K, [{t: 'SBA LOAN', col: LAV.azulOsc}], {w: 600, h: 260, fondo: '#fff', radio: 20}), 0, .036, 0, {parent: f, rx: -PI / 2, alpha: true, ei: .2});
  luz(M, 'interior', {radio: 6}); return {K, f} }

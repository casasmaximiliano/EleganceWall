// Set del EP03 "You open a laundromat": laundromat de strip mall en Columbus, OH (30 lavarropas + 30 secarropas).
// OJO: setLavadero (sets_servicios.js) es un lavadero de AUTOS; este es el de ropa.
//
// ============================ API (para quien escribe tomas) ============================
// const h = await setLaundromat(M, opts)        interior (+ cuarto de atrás). Llama a luz() solo, salvo opts.luz === false.
//   opts.hora     'dia' (def) | 'manana' (6 a.m., ventana azul) | 'tarde' (ventana naranja) | 'noche' (afuera oscuro)
//   opts.noche    true → hora 'noche' + solo prendidos los tubos de opts.luces (def [8], el de la mesa de doblar); el resto apagado
//   opts.luces    'todas' (def) | n (los primeros n tubos) | [índices 0..11]  (tubos: 3 filas × 4, índice = fila*4 + col)
//   opts.vacio    true → sin clientes. Si no, opts.extras = cantidad de clientes (def 5, máx 6)
//   opts.girando  true (todos los sanos) | n (n al azar, determinista) | [números 1..30] | false (def)
//   opts.ola      {t0: 0, dt: .1}: los tambores arrancan en ola (de izquierda a derecha, fila de adelante primero)
//   opts.secando  igual que girando pero para los 30 secarropas (def: true si girando === true)
//   opts.rotas    n (cuántas, la #17 y la #9 primero) | [números] → cartel OUT OF ORDER + display "Err", no giran
//   opts.inunda   true (= la 17) | número → puerta abierta, charco que crece (h.inundacion.expandir(f)), cartel de piso mojado
//   opts.abiertas [números] → puertas abiertas (Marcus abriendo puertas)
//   opts.app      true | n → lectores de pago por app (cajita con LED azul) en los 60 equipos (o los primeros n)
//   opts.cambio   'ok' (def) | 'forzada' (frente arrancado, monedas en el piso, vidrio de la puerta roto)
//   opts.bolsas   bolsas de wash-dry-fold en el estante (0..18, def 8); h.wdf.llenar(n) cambia cuántas se ven
//   opts.reloj    [h, m] del reloj de pared (def [10, 10]); h.reloj.poner(h, m)
//   opts.techo    false → sin cielorraso (para cenitales; con techo la cámara debe quedar debajo de y=3.5)
//   opts.trastienda false → no arma el cuarto de atrás.  opts.luz false → no toca las luces (las pone la toma)
//
// Devuelve h:
//   h.root            Group raíz (todo el interior)          h.s = sala() del salón (h.s.en(lado, x, y) para colgar cosas)
//   h.filas           {atras: {z, x0, x1, numeros: [1..15]}, adelante: {z, x0, x1, numeros: [16..30]}, secarropas: {z, x0, x1}}
//   h.posLavarropas(n)       → Vector3 mundo del centro de la puerta del lavarropas n (1..30)
//   h.frenteLavarropas(n, d=.75) → marca {x, y, z, ry} para pararse frente al lavarropas n mirándolo
//   h.lavarropas[n]   {g, puerta, tambor, gira, t0, vel, rota} (n = 1..30; índice 0 vacío). Cambiar gira/t0 en la toma anima.
//   h.secarropas[k]   {g, tambores: [abajo, arriba], gira, t0}  (k = 0..14, de izquierda a derecha)
//   h.cambio          {x, y, z, ry, g, puerta}  máquina de cambio (puerta = Group del frente, rotation.y la abre)
//   h.mostrador       {x, z, ry, g}  mostrador de wash-dry-fold (mira a −x);  h.wdf {bolsas: [...], llenar(n)}
//   h.puerta          {x, z, y: 0}  puerta a la calle (pared izquierda);  h.ventana {x, z}
//   h.trastienda      {centro: [x, y, z], calentador: [x, y, z], camara: {pos, mira}} | null
//   h.inundacion      {charco, expandir(f 0..1)} | null
//   h.marcas          puntos {x, y, z, ry} para personajes: detrasMostrador, clienteMostrador, cambio, mesa1, mesa2,
//                     silla1..silla4 (y ya calculada para 'sit'), entrada, pasillo, tecnico, telefono, calentador, dormido
//   h.camaras         sugerencias {pos: [x, y, z], mira: [x, y, z], fov?} (fov por defecto 30): general, pasillo, frente17, cambio, mostrador, trastienda,
//                     mesa, cctv (cámara de seguridad del techo, para el plano B/N de las 3:12 a.m.), alta
//   h.tubos           [{g, prendido, luz}] los 12 tubos fluorescentes; h.reloj {poner(h, m)}
//
// const f = await fachadaLaundromat(M, opts)    exterior: strip mall con cartel WASH & GO, estacionamiento, vecinos
//   opts.hora 'dia'|'manana'|'tarde'|'noche' · opts.luz (preset de luces.js o false) · opts.invierno (nieve en el piso y techo)
//   opts.nevando (copos; opts.nieveZ = z máximo, para que ninguno pase pegado a la cámara) · opts.persiana 0 (abierta) .. 1 (cerrada) · opts.girando (tambores en la vidriera, def true)
//   opts.policia (patrullero con balizas) · opts.vidrioRoto · opts.autos (def true) · opts.x, opts.z (frente de la fachada)
// Devuelve f: {root, frente: z de la fachada, puerta: {x, z}, persiana(f), cartel: Group, gym: {x, z}, pizza: {x, z},
//   estacionamiento: [{x, z, ry}], marcas: {persiana, vereda, puerta, estacionamiento}, camaras: {frente, vidriera, gym, alta, puerta}}
//
// Piezas sueltas (firma prop(K, {x, y, z, ry, parent, ...})): lavarropasFrontal, secarropasDoble, maquinaCambio, mesaDoblar,
// carroRopa, canasto, mostradorWDF, bolsaWDF, calentador, trapeador, baldeTrapeador, llaveInglesa, llaveroGigante, linterna,
// cartelPisoMojado, lectorApp. Texturas: texCartel(K, lineas, o). Antes de usar texto en piezas sueltas: await cargarFuentes().
// Escala: personajes h 1.5; lavarropas .92 de cuerpo sobre tarima de .2; tubos a 3.6 m. Todas las calcomanías van ≥ 5 mm
// adelante de su superficie (nada coplanar) y lo que se apoya, se apoya (sin huecos).
import {kit, P, rnd} from './kit.js';
import {T, SUP} from './iconos.js';
import {sala} from './sala.js';
import {luz as ponerLuz} from './luces.js';
import * as PR from './props.js';
import {charco, burbujas, espuma, nieve} from './particulas.js';
import {ELENCO, ySentado} from './tu.js';
import {extra} from '../escenas/ep03_comun.js';   // con la clienta mini_female_f corregida (pelo castaño y cara dibujada)

// ---------- colores del local (marca "WASH & GO": azul + amarillo) ----------
export const LAV = {azul: '#2f6fd0', azulOsc: '#244f9a', amarillo: '#ffc93c', blanco: '#f6f8fb', acero: '#e3e8ee', pared: '#ffd093', agua: '#8fd3f7', rojo: '#e8505f'};
const ROPA = [P.rosaFuerte, P.manteca, P.cielo, P.menta, P.coral, P.lila, P.naranja, P.verde];

// ---------- texto en canvas (Fredoka del canal; si no carga, Arial) ----------
let _fuentes = null;
export function cargarFuentes() {
  return _fuentes ??= (async () => { try { for (const w of [600, 700]) { const f = new FontFace('Fredoka', `url(${new URL(`./fonts/fredoka-latin-${w}-normal.woff2`, import.meta.url).href})`, {weight: String(w)}); await f.load(); document.fonts.add(f) } } catch (e) { console.warn('fredoka', e.message) } })() }
const FUENTE = (px, peso = 700) => `${peso} ${px}px Fredoka, "Arial Rounded MT Bold", Arial, sans-serif`;
// lineas: ['WASH & GO', {t: 'LAUNDROMAT', px: 60, col: '#fff'}]. o: {w, h, fondo, col, borde: [color, ancho], radio, espejo, sombra, rot}
export function texCartel(K, lineas, o = {}) {
  const w = o.w ?? 1024, h = o.h ?? 256, L = lineas.map(l => typeof l === 'string' ? {t: l} : l);
  return K.tex(w, h, c => {
    const r = o.radio ?? h * .12;
    if (o.fondo) { c.beginPath(); c.roundRect(0, 0, w, h, r); c.fillStyle = o.fondo; c.fill() }
    if (o.borde) { const b = o.borde[1]; c.beginPath(); c.roundRect(b / 2 + 4, b / 2 + 4, w - b - 8, h - b - 8, Math.max(2, r - b / 2)); c.strokeStyle = o.borde[0]; c.lineWidth = b; c.stroke() }
    if (o.espejo) { c.translate(w, 0); c.scale(-1, 1) }
    if (o.kern === false) c.fontKerning = 'none';   // opcional: con kerning, Fredoka funde la I con la V
    if (o.rot) { c.translate(w / 2, h / 2); c.rotate(o.rot); c.translate(-w / 2, -h / 2) }
    const px0 = L.map(l => l.px ?? h * .66 / L.length), alto = px0.reduce((a, p) => a + p * 1.08, 0); let y = h / 2 - alto / 2;
    L.forEach((l, i) => { let px = px0[i]; c.font = FUENTE(px, l.peso); const mw = c.measureText(l.t).width, max = w * (o.margen ?? .88); if (mw > max) { px *= max / mw; c.font = FUENTE(px, l.peso) }
      c.textAlign = 'center'; c.textBaseline = 'middle'; const yy = y + px0[i] * .54 + (o.dy ?? 0) * h;
      if (l.trazo) { c.lineJoin = 'round'; c.strokeStyle = l.trazo[0]; c.lineWidth = l.trazo[1]; c.strokeText(l.t, w / 2, yy) }
      if (o.sombra) { c.shadowColor = o.sombra; c.shadowBlur = h * .06 }
      c.fillStyle = l.col ?? o.col ?? P.tinta; c.fillText(l.t, w / 2, yy); c.shadowBlur = 0;
      if (l.subrayado) { c.fillRect(w / 2 - mw / 2 * px / px0[i], yy + px * .52, mw * px / px0[i], px * .08) }
      y += px0[i] * 1.08 }) }, 'lav|' + JSON.stringify([L, o])) }
// display de máquina (dígitos verdes, o rojos si hay error)
const texDisplay = (K, txt, col = '#7dffb0') => texCartel(K, [{t: txt, peso: 600}], {w: 256, h: 112, fondo: '#111a1f', radio: 10, col, sombra: col, margen: .8});
const texNumero = (K, n) => texCartel(K, [{t: String(n)}], {w: 128, h: 96, fondo: '#ffffff', col: LAV.azulOsc, radio: 18, borde: [LAV.azulOsc, 8]});
const texRota = K => texCartel(K, [{t: 'OUT OF', col: '#d8323f'}, {t: 'ORDER', col: '#d8323f', subrayado: true}], {w: 512, h: 340, fondo: '#fffdf2', radio: 6, rot: -.04});

// ---------- piezas ----------
const G = (K, o) => K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent, s: o.s});
// lector de pago por app (genérico, sin marca): cajita negra con LED azul y ícono de teléfono. Se apoya con la espalda en z=0
export function lectorApp(K, o = {}) { const g = G(K, o), p = {parent: g};
  K.rb(.075, .11, .035, '#1c2230', 0, 0, .0125, {...p, rad: .01, cast: false});
  K.sp(.009, '#3aa0ff', 0, .036, .031, {...p, e: '#3aa0ff', ei: 2.2, cast: false, seg: 10});
  K.panel(.05, .05, T.icono(K, 'telefono', {fondo: '#2b3448', forma: 'cuadrado', px: 128}), 0, -.012, .0355, {...p, ei: .5}); return g }

// lavarropas frontal comercial. Origen = piso bajo el cuerpo, puerta hacia +z. o: {n, rota, app, abierta (0..1), panel, cuerpo}
export function lavarropasFrontal(K, o = {}) {
  const g = G(K, o), p = {parent: g}, W = .84, H = .92, D = .74, zf = D / 2;
  K.rb(W, H, D, o.cuerpo ?? LAV.blanco, 0, H / 2, 0, {...p, rad: .05, r: .45});
  K.rb(.8, .2, .1, o.panel ?? LAV.azul, 0, H - .12, zf + .02, {...p, rad: .03});                 // panel: frente en zf+.07
  const zp = zf + .07;
  K.panel(.17, .075, o.rota ? texDisplay(K, 'Err', '#ff5a4e') : texDisplay(K, o.precio ?? '$3.50'), -.24, H - .12, zp + .005, {...p, ei: .9});
  K.rb(.055, .11, .03, P.acero, .03, H - .12, zp + .01, {...p, rad: .008, m: .6, r: .3, cast: false});   // monedero (frente zp+.025)
  K.bx(.012, .06, .006, P.negro, .03, H - .11, zp + .028, {...p, cast: false});                          // ranura (frente zp+.031)
  K.panel(.11, .082, texNumero(K, o.n ?? 1), .31, H - .12, zp + .005, {...p, ei: .25});
  if (o.app) lectorApp(K, {parent: g, x: .15, y: H - .12, z: zp - .005});
  // puerta con bisagra a la izquierda
  const pu = K.grupo(-.3, .4, zf, {parent: g});
  K.rb(.05, .16, .05, P.grisOsc, 0, 0, .02, {parent: pu, rad: .015});
  K.cy(.3, .05, P.acero, .3, 0, .03, {parent: pu, rx: Math.PI / 2, seg: 32, m: .55, r: .3});             // aro: .005 .. .055
  const tb = K.grupo(.3, 0, .066, {parent: pu});
  K.cy(.235, .012, o.rota ? '#3a4458' : LAV.agua, 0, 0, 0, {parent: tb, rx: Math.PI / 2, seg: 28, cast: false});   // .060 .. .072
  if (!o.rota) { for (let k = 0; k < 3; k++) { const a = k * 2.1 + (o.n ?? 0); K.rb(.15, .055, .012, ROPA[((o.n ?? 0) + k * 3) % ROPA.length], Math.sin(a) * .1, Math.cos(a) * .1, .016, {parent: tb, rz: a, rad: .01, cast: false}) }
    K.sp(.25, K.vidrio(.18, '#e6f6ff'), .3, 0, .068, {parent: pu, s: [1, 1, .26], cast: false, seg: 24});
    K.to(.17, .011, K.mat('#ffffff', {e: '#ffffff', ei: .6, op: .55}), .3, 0, .118, {parent: pu, rz: .5, arc: 1.1, cast: false}) }
  else { const c = K.panel(.4, .265, texRota(K), .3, -.01, .084, {parent: pu, rz: .07, ei: .35});
    for (const [x, y, r] of [[.13, .13, .5], [.47, .11, -.4]]) K.pl(.09, .03, K.mat('#f3efe0', {op: .8}), x, y, .089, {parent: pu, rz: r}) }
  K.rb(.04, .13, .04, P.grisOsc, .58, 0, .07, {parent: pu, rad: .015});
  pu.rotation.y = -(o.abierta ?? 0) * 1.85;
  if (o.rota && o.abierta) { const tx = texRota(K); for (const s of [-1, 1]) { const c = K.grupo(.05, H, s * .09, {parent: g, rx: s * .32}); K.rb(.42, .3, .008, '#fffdf2', 0, .15, 0, {parent: c, rad: .003}); K.panel(.4, .27, tx, 0, .15, s * .0085, {parent: c, ry: s < 0 ? Math.PI : 0, ei: .35}) } }   // cartelito de carpa arriba
  if (o.abierta) { K.cy(.24, .01, '#1d2333', -.0, .4, zf + .008, {...p, rx: Math.PI / 2, seg: 28, cast: false}); K.to(.24, .018, P.acero, 0, .4, zf + .012, {...p, m: .6, r: .3, cast: false}) }
  g.userData = {puerta: pu, tambor: tb, n: o.n}; return g }

// dos secarropas apilados (abajo/arriba) con panel al medio. Origen = piso. o: {app, cuerpo, panel}
export function secarropasDoble(K, o = {}) {
  const g = G(K, o), p = {parent: g}, W = .88, H = 1.84, D = .78, zf = D / 2;
  K.rb(W, H, D, o.cuerpo ?? LAV.acero, 0, H / 2, 0, {...p, rad: .05, m: .35, r: .4});
  K.rb(.84, .2, .06, o.panel ?? LAV.amarillo, 0, .92, zf + .01, {...p, rad: .025});                       // frente zf+.04
  for (const [i, y] of [[0, .88], [1, .96]]) K.panel(.15, .06, texDisplay(K, i ? '25¢' : '25¢'), -.25, y, zf + .045, {...p, ei: .9});
  for (const x of [.05, .17]) K.cy(.022, .02, P.tinta, x, .92, zf + .048, {...p, rx: Math.PI / 2, seg: 12, cast: false});
  if (o.app) { lectorApp(K, {parent: g, x: .31, y: .92, z: zf + .035}) }
  const tambores = [];
  for (const y of [.43, 1.41]) {
    K.cy(.31, .05, P.grisClaro, 0, y, zf + .03, {...p, rx: Math.PI / 2, seg: 32, m: .5, r: .3});            // zf+.005 .. zf+.055
    const tb = K.grupo(0, y, zf + .067, {parent: g});
    K.cy(.25, .012, '#4d6390', 0, 0, 0, {parent: tb, rx: Math.PI / 2, seg: 28, cast: false});
    for (let k = 0; k < 3; k++) { const a = k * 2.3 + y * 3; K.rb(.15, .08, .012, ROPA[(k * 3 + Math.round(y * 7)) % ROPA.length], Math.sin(a) * .1, Math.cos(a) * .1, .016, {parent: tb, rz: a, rad: .02, cast: false}) }
    K.sp(.26, K.vidrio(.16, '#fff4dc'), 0, y, zf + .07, {...p, s: [1, 1, .24], cast: false, seg: 24});
    K.rb(.04, .14, .04, P.grisOsc, .3, y, zf + .07, {...p, rad: .015}); tambores.push(tb) }
  g.userData = {tambores}; return g }

// máquina de cambio (billetes → monedas). o.forzada: frente arrancado, rayones, interior vacío
export function maquinaCambio(K, o = {}) {
  const g = G(K, o), p = {parent: g}, W = .72, H = 1.62, D = .55, zf = D / 2;
  if (!o.forzada) K.rb(W, H, D, '#aab4c1', 0, H / 2, 0, {...p, rad: .04, m: .55, r: .35});
  else { const c = {...p, rad: .015, m: .55, r: .35};                                          // gabinete hueco: se ve adentro
    for (const s of [-1, 1]) K.rb(.04, H, D, '#aab4c1', s * (W / 2 - .02), H / 2, 0, c);
    K.rb(W - .06, .04, D, '#aab4c1', 0, H - .02, 0, c); K.rb(W - .06, .1, D, '#aab4c1', 0, .05, 0, c); K.rb(W - .06, H, .04, '#20252f', 0, H / 2, -D / 2 + .02, c) }
  K.rb(W + .04, .3, D + .04, LAV.amarillo, 0, H + .15, 0, {...p, rad: .05, e: LAV.amarillo, ei: .15});     // cabezal
  K.panel(.66, .22, texCartel(K, [{t: 'CHANGE', col: LAV.azulOsc}], {w: 512, h: 170, fondo: '#fff3c4', radio: 20}), 0, H + .15, zf + .025, {...p, ei: .5});
  K.rb(W + .04, .06, D + .04, P.grisOsc, 0, .03, 0, {...p, rad: .02});
  // frente (puerta con bisagra a la izquierda)
  const pu = K.grupo(W / 2 - .03, 0, zf, {parent: g}), puI = K.grupo(-(W - .06), 0, 0, {parent: pu}); const q = {parent: puI};
  K.rb(W - .1, H - .2, .04, o.forzada ? '#97a1ae' : '#c2cad5', W / 2 - .03, H / 2 + .02, .015, {...q, rad: .02, m: .6, r: .3});   // frente en .035
  K.panel(.4, .16, texCartel(K, [{t: '$1 $5 $10 $20', col: '#fff'}], {w: 512, h: 200, fondo: LAV.azul, radio: 16}), W / 2 - .03, 1.3, .041, {...q, ei: .4});
  K.rb(.26, .1, .04, '#1c2230', W / 2 - .03, 1.07, .04, {...q, rad: .015});                                 // aceptador de billetes
  K.bx(.17, .012, .01, '#4a5568', W / 2 - .03, 1.07, .062, q); K.sp(.012, P.verde, W / 2 + .09, 1.1, .062, {...q, e: P.verde, ei: o.forzada ? 0 : 2});
  K.rb(.3, .16, .1, '#5b6475', W / 2 - .03, .42, .07, {...q, rad: .02}); K.rb(.24, .1, .02, '#1d2333', W / 2 - .03, .43, .121, {...q, rad: .01});   // bandeja
  for (let i = 0; i < (o.forzada ? 0 : 5); i++) K.cy(.025, .006, P.dorado, W / 2 - .1 + i * .035, .37 + .003 + (i % 2) * .005, .085, {...q, m: .6, r: .35, seg: 14, cast: false});
  K.rb(.05, .12, .03, P.grisOsc, .1, .8, .05, {...q, rad: .01});                                         // cerradura
  if (o.forzada) { pu.rotation.y = 1.25;
    for (let i = 0; i < 5; i++) K.bx(.18 + (i % 2) * .1, .008, .004, '#e9edf2', W / 2 - .03 + (i - 2) * .06, .75 + i * .09, .038, {...q, rz: .5 + i * .2, cast: false});    // rayones
    // interior: tolvas vacías
    for (const x of [-.15, .15]) { K.rb(.22, .5, .3, '#3b4252', x, 1.05, -.06, {...p, rad: .02}); K.cy(.08, .02, '#1d2333', x, 1.31, -.06, {...p, cast: false}) }   // tolvas vacías
    K.rb(W - .1, .03, D - .1, '#6b7280', 0, .7, 0, {...p, rad: .01}); K.rb(.3, .12, .3, '#1c2230', 0, .4, -.05, {...p, rad: .02});
    for (let i = 0; i < 6; i++) K.cy(.03, .006, P.dorado, -.2 + i * .08, .719, .1 - (i % 2) * .12, {...p, m: .6, r: .35, seg: 14, cast: false}) }
  g.userData = {puerta: pu}; return g }

// mesa de doblar (laminado) con estante abajo y ropa doblada. o: {w, d, h, ropa: true}
export function mesaDoblar(K, o = {}) { const g = G(K, o), p = {parent: g}, w = o.w ?? 2.4, d = o.d ?? .9, h = o.h ?? .9;
  K.rb(w, .06, d, o.color ?? '#fbf7ef', 0, h - .03, 0, {...p, rad: .02, r: .4});
  K.rb(w + .01, .035, d + .01, LAV.azul, 0, h - .045, 0, {...p, rad: .012});                                   // canto azul (asoma 5 mm)
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) K.cy(.03, h - .06, P.acero, sx * (w / 2 - .1), (h - .06) / 2, sz * (d / 2 - .1), {...p, m: .6, r: .35, seg: 10});
  K.rb(w - .12, .03, d - .12, P.acero, 0, .25, 0, {...p, rad: .01, m: .4});
  if (o.ropa !== false) { const r = rnd(o.seed ?? 3);
    for (const [x, z, n] of [[-w * .32, -.1, 4], [-w * .12, .12, 2], [w * .28, -.05, 3]]) for (let i = 0; i < n; i++) K.rb(.36, .05, .28, ROPA[(i * 3 + Math.round(x * 10)) & 7], x + (r() - .5) * .03, h + .025 + i * .05, z, {...p, rad: .02, ry: (r() - .5) * .12});
    for (let i = 0; i < 3; i++) K.rb(.3, .04, .22, ROPA[(i + 2) & 7], -.15 + i * .3, .2 + .055 + i * 0, 0, {...p, rad: .015}) }
  return g }
// canasto plástico con ropa. o: {color, lleno: true}
export function canasto(K, o = {}) { const g = G(K, o), p = {parent: g}, c = o.color ?? P.cielo, w = .56, d = .4, h = .32;
  K.rb(w - .04, .03, d - .04, c, 0, .015, 0, {...p, rad: .01});
  for (const s of [-1, 1]) { K.rb(w, h, .03, c, 0, h / 2, s * (d / 2 - .015), {...p, rad: .012}); K.rb(.03, h, d - .06, c, s * (w / 2 - .015), h / 2, 0, {...p, rad: .012}) }
  for (const s of [-1, 1]) K.bx(.14, .04, .036, '#ffffff', s * .0, h - .06, s * (d / 2 - .015), {...p, cast: false});                 // asas (huecos claros)
  if (o.lleno !== false) { const r = rnd(o.seed ?? 5); for (let i = 0; i < 7; i++) K.sp(.1 + r() * .03, ROPA[(i + (o.seed ?? 0)) & 7], (r() - .5) * (w - .2), h - .04 + r() * .03, (r() - .5) * (d - .16), {...p, s: [1.3, .55, 1], seg: 12, r: .9}) }
  return g }
// carro de lavandería con barra para perchas. o: {lleno: true, perchas: true}
export function carroRopa(K, o = {}) { const g = G(K, o), p = {parent: g}, c = o.color ?? LAV.azul, w = .75, d = .5;
  for (const [x, z] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { K.cy(.016, .82, P.acero, x * (w / 2 - .02), .47, z * (d / 2 - .02), {...p, m: .7, r: .3, seg: 8}); K.sp(.045, P.negro, x * (w / 2 - .02), .045, z * (d / 2 - .02), {...p, seg: 10}) }
  K.rb(w - .05, .025, d - .05, c, 0, .4, 0, {...p, rad: .01});
  for (const s of [-1, 1]) { K.rb(w, .38, .025, c, 0, .6, s * (d / 2 - .01), {...p, rad: .01, op: .95}); K.rb(.025, .38, d - .04, c, s * (w / 2 - .01), .6, 0, {...p, rad: .01}) }
  if (o.perchas !== false) { K.cy(.014, 1.0, P.acero, -w / 2 + .02, 1.36, 0, {...p, m: .7, seg: 8}); K.cy(.014, 1.0, P.acero, w / 2 - .02, 1.36, 0, {...p, m: .7, seg: 8}); K.cy(.014, w, P.acero, 0, 1.86, 0, {...p, rz: Math.PI / 2, m: .7, seg: 8}) }
  if (o.lleno !== false) { const r = rnd(o.seed ?? 9); for (let i = 0; i < 6; i++) K.sp(.11, ROPA[(i * 3 + (o.seed ?? 0)) & 7], (r() - .5) * (w - .25), .74 + r() * .04, (r() - .5) * (d - .2), {...p, s: [1.3, .6, 1], seg: 12, r: .9}) }
  return g }
// bolsa de wash-dry-fold (bolsa grande cerrada con etiqueta de nombre). y = base
export function bolsaWDF(K, o = {}) { const g = G(K, o), p = {parent: g}, c = o.color ?? P.cielo, s = o.tam ?? 1;
  const b = K.sp(.2 * s, c, 0, .19 * s, 0, {...p, s: [1.15, .95, .85], seg: 16, r: .85}); K.cy(.05 * s, .08 * s, c, 0, .37 * s, 0, {...p, r2: .08 * s, seg: 10});
  K.panel(.11 * s, .07 * s, texCartel(K, [{t: o.nombre ?? 'KIM', col: P.tinta}], {w: 192, h: 128, fondo: '#ffffff', radio: 12}), 0, .2 * s, .175 * s, {...p, ei: .2, rx: -.12});
  return g }
// mostrador de wash-dry-fold con balanza y tablet; frente hacia +z
export function mostradorWDF(K, o = {}) { const g = G(K, o), p = {parent: g}, L = o.w ?? 3.4, D = .66, H = .9;
  K.rb(L, H, D, LAV.azul, 0, H / 2, 0, {...p, rad: .04});
  K.rb(L - .2, .46, .03, LAV.amarillo, 0, .48, D / 2 + .01, {...p, rad: .015});                              // frente .345
  K.panel(L - .4, .36, texCartel(K, [{t: 'WASH · DRY · FOLD', col: LAV.azulOsc}], {w: 1536, h: 200, radio: 0}), 0, .48, D / 2 + .031, {...p, alpha: true, ei: .3});
  K.rb(L + .08, .05, D + .1, '#fbf7ef', 0, H + .025, .02, {...p, rad: .015, r: .35});
  const top = H + .05;
  // balanza
  K.rb(.36, .05, .34, P.acero, -L / 2 + .45, top + .025, -.02, {...p, rad: .02, m: .5}); K.rb(.32, .012, .3, '#e9edf2', -L / 2 + .45, top + .056, -.02, {...p, rad: .004, m: .6, r: .25});
  K.rb(.2, .1, .05, '#1c2230', -L / 2 + .45, top + .06, .19, {...p, rad: .01, rx: -.4}); K.panel(.16, .06, texDisplay(K, '14.2 lb'), -L / 2 + .45, top + .065, .218, {...p, rx: -.4, ei: .9});
  // tablet con soporte, papel de etiquetas
  K.rb(.06, .12, .06, P.grisOsc, .3, top + .06, -.1, p); K.rb(.3, .21, .02, P.negro, .3, top + .2, -.08, {...p, rx: -.35, rad: .012});
  K.panel(.27, .18, texCartel(K, [{t: '$2.00/lb', col: '#1f2433'}, {t: '14.2 lb → $28.40', col: LAV.azul, px: 50}], {w: 400, h: 270, fondo: '#f4f8ff', radio: 8}), .3, top + .2, -.0685, {...p, rx: -.35, ei: .9});
  K.cy(.05, .14, '#ffffff', L / 2 - .4, top + .05, -.05, {...p, rz: Math.PI / 2, seg: 14}); K.rb(.12, .03, .12, P.grisOsc, L / 2 - .4, top + .015, -.05, p);
  PR.posnet(K, {parent: g, x: L / 2 - .9, y: top, z: .05, ry: .2});
  return g }
// calentador de agua comercial (tanque alto con caño de humos y válvulas). Origen = piso
export function calentador(K, o = {}) { const g = G(K, o), p = {parent: g}, h = o.h ?? 1.9, r = .4, techo = o.techo ?? 3.6, c = o.color ?? '#e9e3d6';
  K.cy(r, h, c, 0, h / 2 + .06, 0, {...p, seg: 28, r: .5}); K.cy(r + .02, .06, P.grisOsc, 0, .03, 0, {...p, seg: 28});
  K.sp(r, c, 0, h + .06, 0, {...p, s: [1, .3, 1], seg: 24}); K.cy(.11, .3, P.acero, 0, h + .2, 0, {...p, m: .6, seg: 16});
  const y0 = h + .34; K.cy(.08, techo - y0, P.acero, 0, (y0 + techo) / 2, 0, {...p, m: .6, seg: 16});                       // caño de humos hasta el techo
  K.rb(.3, .18, .08, P.grisOsc, 0, .35, r - .005, {...p, rad: .02}); K.sp(.018, P.rojo, .08, .38, r + .036, {...p, e: P.rojo, ei: 1.2});
  K.panel(.14, .2, texCartel(K, [{t: 'HOT', col: '#fff'}, {t: '!', col: P.manteca}], {w: 140, h: 200, fondo: '#e8505f', radio: 12}), 0, 1.25, r + .006, {...p, ei: .2});
  for (const [x, cc] of [[-.2, P.rojo], [.2, P.azul]]) { const ya = h - .25; K.cy(.035, techo - ya, '#d98c4a', x, (ya + techo) / 2, -.31, {...p, m: .7, r: .3, seg: 10});
    K.cy(.035, .2, '#d98c4a', x, ya, -.22, {...p, rx: Math.PI / 2, m: .7, r: .3, seg: 10}); K.cy(.06, .04, cc, x, h + .45, -.31 + .05, {...p, rx: Math.PI / 2, seg: 12}) }
  K.cy(.03, .9, P.manteca, -.33, .45, -.15, {...p, seg: 8});                                                  // gas
  return g }
export function trapeador(K, o = {}) { const g = G(K, o), p = {parent: g}; K.cy(.018, 1.35, P.madera, 0, .72, 0, {...p, seg: 8}); K.rb(.08, .05, .06, P.azul, 0, .07, 0, {...p, rad: .015});
  for (let i = 0; i < 9; i++) { const a = i / 9 * 6.283; K.cy(.02, .16, '#f2ede2', Math.cos(a) * .05, .06, Math.sin(a) * .05, {...p, rz: Math.cos(a) * .35, rx: Math.sin(a) * .35, seg: 6}) } return g }
export function baldeTrapeador(K, o = {}) { const g = G(K, o), p = {parent: g}; K.rb(.46, .32, .34, P.manteca, 0, .2, 0, {...p, rad: .05}); K.rb(.38, .02, .26, '#9fd3f5', 0, .34, 0, {...p, rad: .01, cast: false});
  for (const [x, z] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) K.sp(.03, P.negro, x * .19, .03, z * .13, p); K.rb(.16, .2, .3, '#d9b04a', .16, .42, 0, {...p, rad: .02}); return g }
export function llaveInglesa(K, o = {}) { const g = G(K, o), p = {parent: g}; const s = o.tam ?? 1;
  K.rb(.04 * s, .3 * s, .018 * s, P.acero, 0, 0, 0, {...p, rad: .008 * s, m: .7, r: .3}); K.rb(.11 * s, .05 * s, .02 * s, P.acero, .02 * s, .17 * s, 0, {...p, rad: .01 * s, m: .7, r: .3});
  K.rb(.04 * s, .07 * s, .02 * s, P.acero, -.03 * s, .21 * s, 0, {...p, rad: .008 * s, m: .7, r: .3}); K.rb(.045 * s, .12 * s, .022 * s, P.rojo, 0, -.09 * s, 0, {...p, rad: .01 * s}); return g }
// llavero gigante (TÚ con las llaves del local): aro + 7 llaves de colores
export function llaveroGigante(K, o = {}) { const g = G(K, o), p = {parent: g}; const s = o.tam ?? 1;
  K.to(.08 * s, .008 * s, P.acero, 0, 0, 0, {...p, m: .8, r: .25});
  for (let i = 0; i < 7; i++) { const a = -.9 + i * .3, x = Math.sin(a) * .08 * s, y = -Math.cos(a) * .08 * s; const k = K.grupo(x, y, 0, {parent: g, rz: a});
    K.cy(.022 * s, .006 * s, [P.dorado, P.acero, P.rosaFuerte, P.cielo, P.manteca, P.menta, P.dorado][i], 0, -.02 * s, 0, {parent: k, rx: Math.PI / 2, seg: 12, m: .6, r: .3});
    K.rb(.012 * s, .07 * s, .004 * s, [P.dorado, P.acero][i % 2], 0, -.075 * s, 0, {parent: k, rad: .002 * s, m: .7, r: .3}) } return g }
export function linterna(K, o = {}) { const g = G(K, o), p = {parent: g}; K.cy(.025, .2, P.tinta, 0, 0, 0, {...p, rx: Math.PI / 2, seg: 12}); K.cy(.035, .05, P.manteca, 0, 0, .12, {...p, rx: Math.PI / 2, seg: 12});
  K.cy(.03, .006, '#fff6c9', 0, 0, .147, {...p, rx: Math.PI / 2, e: '#fff3b0', ei: 3, seg: 12});
  if (o.luz !== false) { const l = new K.THREE.SpotLight('#fff1c4', o.int ?? 8, 6, .5, .5, 1.5); l.position.set(0, 0, .15); const tg = new K.THREE.Object3D(); tg.position.set(0, 0, 2); g.add(l, tg); l.target = tg } return g }
// cartel amarillo de piso mojado (caballete)
export function cartelPisoMojado(K, o = {}) { const g = G(K, o), p = {parent: g}; const tx = texCartel(K, [{t: 'CAUTION'}, {t: 'WET FLOOR', px: 60}], {w: 320, h: 300, fondo: P.manteca, col: P.tinta, radio: 16, borde: [P.tinta, 8]});
  for (const s of [-1, 1]) { const c = K.grupo(0, 0, s * .1, {parent: g, rx: -s * .2}); K.rb(.34, .62, .02, P.manteca, 0, .31, 0, {parent: c, rad: .01}); K.panel(.3, .28, tx, 0, .4, s * .015, {parent: c, ry: s < 0 ? Math.PI : 0, ei: .2}) }
  return g }

// ---------- helpers ----------
function arranque(u, vel) { return u <= 0 ? 0 : vel * (u - (1 - Math.exp(-2.5 * u)) / 2.5) }   // ángulo con arranque suave
function elegir(spec, todos, seed, excluir = new Set()) { const ok = todos.filter(n => !excluir.has(n));
  if (spec === true) return new Set(ok); if (!spec) return new Set(); if (Array.isArray(spec)) return new Set(spec.filter(n => !excluir.has(n)));
  const r = rnd(seed), l = [...ok].sort((a, b) => ((a * 7919 + seed * 31) % 101) - ((b * 7919 + seed * 31) % 101)); r(); return new Set(l.slice(0, spec)) }

// ================= INTERIOR =================
export async function setLaundromat(M, o = {}) {
  const K = kit(M), {THREE} = K; await cargarFuentes();
  const noche = !!o.noche, hora = noche ? 'noche' : (o.hora ?? 'dia');
  const W = 18, D = 12, H = 3.6;
  const s = sala(K, {w: W, d: D, h: H, piso: SUP.damero(K, null, {a: '#fff4e4', b: '#6fbdf0'}), pisoTile: 1, pisoR: .45,
    paredTex: null, pared: LAV.pared, zocaloTex: SUP.azulejos(K, null, {a: '#5f9fe8', junta: '#3f78c8'}), zocaloTile: .6, zocaloH: 1.25, guarda: LAV.amarillo,
    rodapie: LAV.azulOsc, molduraColor: '#ffffff', techo: o.techo !== false, techoColor: '#f4f1ea',
    ventanas: [{lado: 'izq', x: -1.6, y: 1.35, w: 3.6, h: 1.65, marco: '#ffffff', cruz: false}],
    puertas: [{lado: 'izq', x: 3.9, w: 1.3, h: 2.45, color: LAV.azulOsc, marco: '#ffffff'}, {lado: 'der', x: -4.35, w: 1.1, h: 2.35, hoja: false, marco: '#ffffff'}]});
  const root = s.G, en = s.en, RP = {parent: root};
  // ventana: vinilo "WASH & GO" al revés (se lee desde la calle) y horario; marco de aluminio de la puerta
  { const v = K.grupo(1.6, 2.2, -.074, {parent: s.paredes.izq}); K.panel(2.6, .5, texCartel(K, [{t: 'WASH & GO', col: '#ffffff', trazo: [LAV.azulOsc, 14]}], {w: 1300, h: 250, espejo: true}), 0, 0, 0, {parent: v, alpha: true, ei: .4});
    K.panel(1.2, .24, texCartel(K, [{t: 'OPEN 6AM – 10PM', col: LAV.amarillo, trazo: [LAV.azulOsc, 10]}], {w: 1000, h: 200, espejo: true}), 0, -.45, 0, {parent: v, alpha: true, ei: .4}) }
  // ---- lavarropas: 2 filas de 15 mirando a +z (atrás 1..15, adelante 16..30) ----
  const n = 15, paso = .88, x0 = -7.76, filas = {atras: {z: -2.6, numeros: []}, adelante: {z: 0, numeros: []}};
  const rotas = new Set(Array.isArray(o.rotas) ? o.rotas : [17, 9, 4, 22, 11, 27, 13, 6].slice(0, o.rotas ?? 0));
  const inunda = o.inunda === true ? 17 : (o.inunda || 0); if (inunda) rotas.add(inunda);
  const abiertas = new Set([...(o.abiertas ?? []), ...(inunda ? [inunda] : [])]);
  const todosL = Array.from({length: 30}, (_, i) => i + 1);
  const giranL = elegir(o.girando, todosL, 7, rotas);
  const appN = o.app === true ? 60 : (o.app || 0);
  const lav = [null];
  for (const [clave, fz, base] of [['atras', -2.6, 1], ['adelante', 0, 16]]) {
    const F = filas[clave]; F.x0 = x0 - paso / 2; F.x1 = x0 + (n - .5) * paso;
    K.rb(n * paso + .1, .2, .86, LAV.azulOsc, x0 + (n - 1) * paso / 2, .1, fz - .02, {...RP, rad: .03});             // tarima
    K.rb(n * paso + .1, 1.25, .22, '#f2eadc', x0 + (n - 1) * paso / 2, .625, fz - .5, {...RP, rad: .03});              // muro de servicio
    K.rb(n * paso + .16, .05, .3, LAV.amarillo, x0 + (n - 1) * paso / 2, 1.275, fz - .5, {...RP, rad: .015});          // repisa
    const r = rnd(base);
    for (let i = 0; i < n; i += 2) { const bx = x0 + i * paso + (r() - .5) * .3; const c = [P.rosaFuerte, P.cielo, P.manteca, P.menta, P.lila][i % 5];
      K.rb(.14, .26, .1, c, bx, 1.3 + .13, fz - .5, {...RP, rad: .025}); K.cy(.025, .04, '#ffffff', bx, 1.3 + .28, fz - .5, {...RP, seg: 10}) }
    for (let i = 0; i < n; i++) { const num = base + i; F.numeros.push(num);
      const g = lavarropasFrontal(K, {parent: root, x: x0 + i * paso, y: .2, z: fz, n: num, rota: rotas.has(num), app: num <= appN, abierta: abiertas.has(num) ? 1 : 0});
      lav[num] = {g, puerta: g.userData.puerta, tambor: g.userData.tambor, gira: giranL.has(num), t0: 0, vel: 4.2 + ((num * 37) % 10) * .12, rota: rotas.has(num)} } }
  const ola = o.ola; if (ola) { const orden = [...filas.adelante.numeros, ...filas.atras.numeros]; orden.forEach((num, k) => { lav[num].t0 = (ola.t0 ?? 0) + (num <= 15 ? num - 1 + 2 : num - 16) * (ola.dt ?? .1) }) }
  K.tick(t => { for (let i = 1; i <= 30; i++) { const L = lav[i]; if (L.gira && !L.rota) L.tambor.rotation.z = -arranque(t - L.t0, L.vel) } });
  // ---- secarropas: 15 columnas dobles contra la pared del fondo ----
  const sx0 = -8.1, zs = -D / 2 + .06 + .39; const giranS = elegir(o.secando ?? (o.girando === true ? true : false), Array.from({length: 15}, (_, i) => i), 3);
  const sec = [];
  K.rb(15 * .9 + .1, .08, .84, LAV.azulOsc, sx0 + 7 * .9, .04, zs, {...RP, rad: .02});
  for (let k = 0; k < 15; k++) { const g = secarropasDoble(K, {parent: root, x: sx0 + k * .9, y: .08, z: zs, app: 30 + k * 2 < appN});
    sec.push({g, tambores: g.userData.tambores, gira: giranS.has(k), t0: 0, vel: 1.6 + (k % 4) * .15}) }
  K.tick(t => { for (const S of sec) if (S.gira) S.tambores.forEach((tb, j) => tb.rotation.z = arranque(t - S.t0, S.vel * (j ? 1.1 : 1))) });
  // ---- pared del fondo: cartel grande, precios, pizarra de avisos ----
  { const c = en('fondo', -1.85, 2.72, -.04); K.rb(3.6, .78, .08, LAV.azul, 0, 0, 0, {parent: c, rad: .05, e: LAV.azul, ei: .12});
    K.panel(3.4, .66, texCartel(K, [{t: 'WASH & GO', col: '#ffffff', trazo: [LAV.azulOsc, 16]}], {w: 1400, h: 270, sombra: '#ffe08a'}), 0, 0, .045, {parent: c, alpha: true, ei: .7});
    for (const x of [-1.95, 1.95]) { K.cy(.22, .08, LAV.amarillo, x, 0, 0, {parent: c, rx: Math.PI / 2, seg: 24}); K.panel(.3, .3, T.icono(K, 'gota', {fondo: '#ffffff'}), x, 0, .045, {parent: c, alpha: true, ei: .4}) } }
  { const c = en('fondo', -6.4, 2.66, -.04); K.rb(2.1, .9, .06, '#ffffff', 0, 0, 0, {parent: c, rad: .03});
    K.panel(2.0, .8, texCartel(K, [{t: 'WASH  $3.50', col: LAV.azulOsc}, {t: 'DRY  25¢', col: '#d8323f'}], {w: 1000, h: 400, fondo: '#fff8e6', radio: 12}), 0, 0, .035, {parent: c, ei: .3}) }
  { const c = en('fondo', 2.9, 2.66, -.04); K.rb(1.5, .95, .05, '#c9945f', 0, 0, 0, {parent: c, rad: .02}); const r = rnd(12);
    for (let i = 0; i < 7; i++) K.panel(.28, .34, T.poster(K, ['casa', 'carrito', 'telefono', 'estrella', 'bolsa', 'moto', 'corazon'][i], [P.rosa, P.menta, P.manteca, P.cielo, P.lila, '#ffffff', P.coral][i]), -.52 + (i % 4) * .34 + (r() - .5) * .04, (i < 4 ? .2 : -.2) + (r() - .5) * .04, .03 + i * .005, {parent: c, rz: (r() - .5) * .2, ei: .15}) }
  // reloj de pared (agujas animables)
  const reloj = (() => { const c = en('fondo', 6.0, 2.85, -.04); K.cy(.3, .06, LAV.rojo, 0, 0, 0, {parent: c, rx: Math.PI / 2, seg: 32});
    K.panel(.5, .5, T.esfera(K), 0, 0, .036, {parent: c, alpha: true, ei: .5}); const ah = K.grupo(0, 0, .044, {parent: c}), am = K.grupo(0, 0, .052, {parent: c});
    K.rb(.035, .17, .008, P.tinta, 0, .07, 0, {parent: ah, rad: .004, cast: false}); K.rb(.024, .23, .008, P.tinta, 0, .1, 0, {parent: am, rad: .004, cast: false}); K.sp(.022, LAV.rojo, 0, 0, .058, {parent: c, cast: false});
    const poner = (hh, mm) => { am.rotation.z = -mm / 60 * Math.PI * 2; ah.rotation.z = -((hh % 12) + mm / 60) / 12 * Math.PI * 2 }; poner(...(o.reloj ?? [10, 10])); return {poner, g: c} })();
  // ---- zona derecha: máquina de cambio, expendedora de jabón, mostrador WDF y estante de bolsas ----
  const cambioP = {x: 6.0, y: 0, z: -D / 2 + .06 + .3, ry: 0};
  const cambio = maquinaCambio(K, {parent: root, ...cambioP, forzada: o.cambio === 'forzada'});
  { const g = K.grupo(7.45, 0, -D / 2 + .06 + .32, {parent: root}); K.rb(.9, 1.78, .62, LAV.rojo, 0, .89, 0, {parent: g, rad: .05});
    const tx = K.tex(400, 520, c => { c.fillStyle = '#fff8ee'; c.fillRect(0, 0, 400, 520); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { c.fillStyle = ROPA[(i * 4 + j) % 8]; c.beginPath(); c.roundRect(24 + j * 92, 30 + i * 120, 74, 92, 10); c.fill(); c.fillStyle = '#ffffffcc'; c.fillRect(34 + j * 92, 60 + i * 120, 54, 18) } }, 'lavJabon');
    K.panel(.64, .84, tx, -.08, 1.15, .315, {parent: g, ei: .55}); K.panel(.58, .2, texCartel(K, [{t: 'SOAP', col: '#ffffff'}], {w: 400, h: 140}), -.08, 1.68 - .02, .315, {parent: g, alpha: true, ei: .4});
    K.rb(.14, .3, .04, '#1c2230', .33, 1.1, .32, {parent: g, rad: .015}); K.rb(.5, .14, .06, '#1c2230', -.05, .35, .32, {parent: g, rad: .02}) }
  const most = {x: 7.15, z: -.45, ry: -Math.PI / 2};
  const mostG = mostradorWDF(K, {parent: root, x: most.x, z: most.z, ry: most.ry, w: 3.6});
  // estante de bolsas detrás del mostrador (contra la pared derecha)
  const est = K.grupo(8.62, 0, -.45, {parent: root, ry: -Math.PI / 2}); const EW = 3.4, ED = .5, niveles = [.32, .98, 1.64];
  for (const sx of [-1, 1]) K.rb(.05, 2.1, ED, P.grisOsc, sx * EW / 2, 1.05, 0, {parent: est, rad: .01});
  for (const y of niveles) K.rb(EW, .04, ED, '#e9edf2', 0, y - .02, 0, {parent: est, rad: .01});
  const bolsasWDF = []; { const nombres = ['KIM', 'JOSH', 'ANA', 'LEE', 'MAYA', 'OMAR', 'TESS', 'RAJ', 'SAM', 'ZOE', 'LIAM', 'ELI', 'NOOR', 'BEN', 'IVY', 'MO', 'JADE', 'KAI'];
    for (let i = 0; i < 18; i++) { const nv = Math.floor(i / 6), k = i % 6; const b = bolsaWDF(K, {parent: est, x: -EW / 2 + .3 + k * .56, y: niveles[nv], z: .02, nombre: nombres[i], color: [P.cielo, P.rosa, P.menta, P.manteca, P.lila, '#ffffff'][(i * 5) % 6]}); bolsasWDF.push(b) } }
  const llenar = k => bolsasWDF.forEach((b, i) => b.visible = i < k); llenar(o.bolsas ?? 8);
  { const c = en('der', -.45, 2.78, -.04); K.rb(3.3, .62, .06, LAV.amarillo, 0, 0, 0, {parent: c, rad: .04});
    K.panel(3.1, .52, texCartel(K, [{t: 'WASH · DRY · FOLD  $2.00/lb', col: LAV.azulOsc}], {w: 1600, h: 270}), 0, 0, .035, {parent: c, alpha: true, ei: .4}) }
  { const c = en('der', -4.35, 2.62, -.04); K.panel(.8, .2, texCartel(K, [{t: 'STAFF ONLY', col: '#ffffff'}], {w: 600, h: 150, fondo: P.tinta, radio: 14}), 0, 0, .0, {parent: c, ei: .3}) }
  // cámara de seguridad (techo, esquina del fondo a la derecha)
  { const g = K.grupo(3.6, H - .02, -1.9, {parent: root}); K.cy(.09, .04, '#f4f4f4', 0, -.02, 0, {parent: g, seg: 16}); K.sp(.09, K.mat('#1c2230', {r: .2}), 0, -.04, 0, {parent: g, seg: 16, s: [1, .8, 1]}); K.sp(.012, LAV.rojo, .05, -.08, .05, {parent: g, e: LAV.rojo, ei: 2}) }
  // ---- adelante: mesas de doblar, sillas, carros, canastos, planta, tacho, cartel de pago por app ----
  mesaDoblar(K, {parent: root, x: -5.4, z: 3.7, w: 2.6}); mesaDoblar(K, {parent: root, x: -2.1, z: 3.7, w: 2.6, seed: 8});
  PR.silla(K, {parent: root, x: -5.9, z: 2.78, ry: 0, color: LAV.amarillo});                                            // silla de la mesa 1 (TÚ dormida)
  const sillasP = [[.8, 3.55], [1.45, 3.55], [2.1, 3.55], [2.75, 3.55]];
  sillasP.forEach(([x, z], i) => PR.silla(K, {parent: root, x, z, ry: 0, color: [LAV.amarillo, LAV.azul, P.coral, LAV.azul][i]}));
  carroRopa(K, {parent: root, x: -8.35, z: -1.2, ry: Math.PI / 2, seed: 2}); carroRopa(K, {parent: root, x: 4.95, z: 1.3, ry: -.3, seed: 5, lleno: false}); carroRopa(K, {parent: root, x: -.2, z: -1.35, ry: .1, perchas: false, seed: 7});
  canasto(K, {parent: root, x: -3.75, z: 3.65, ry: 1.4, color: P.rosa}); canasto(K, {parent: root, x: 3.45, z: 2.25, ry: -.3, color: P.menta, seed: 2});
  PR.planta(K, {parent: root, x: -8.45, z: 5.4, tipo: 'alta', h: 1.5, maceta: LAV.azul}); PR.tacho(K, {parent: root, x: 4.95, z: 2.4, color: LAV.azulOsc});
  { const c = en('izq', 2.0, 1.85, -.04); K.rb(.8, 1.0, .04, '#ffffff', 0, 0, 0, {parent: c, rad: .02});
    K.panel(.74, .94, texCartel(K, [{t: 'PAY', col: LAV.azulOsc}, {t: 'WITH', col: LAV.azulOsc}, {t: 'YOUR', col: LAV.azulOsc}, {t: 'PHONE', col: '#d8323f'}], {w: 400, h: 520, fondo: '#e9f3ff', radio: 10}), 0, 0, .025, {parent: c, ei: .3});
    c.visible = !!appN }
  { const c = en('izq', 3.9, 2.72, -.04); K.panel(.5, .18, texCartel(K, [{t: 'EXIT', col: '#ffffff'}], {w: 300, h: 110, fondo: '#d8323f', radio: 10}), 0, 0, .0, {parent: c, ei: .9}) }
  // ---- tubos fluorescentes: 3 filas × 4 ----
  const lucesOn = noche ? new Set(Array.isArray(o.luces) ? o.luces : [8].concat(typeof o.luces === 'number' ? Array.from({length: o.luces}, (_, i) => i) : [])) :
    (o.luces === undefined || o.luces === 'todas' ? null : new Set(Array.isArray(o.luces) ? o.luces : Array.from({length: o.luces}, (_, i) => i)));
  const mOn = K.mat('#ffffff', {e: '#f4fbff', ei: 1.6}), mOff = K.mat('#cfd5de', {r: .5});
  const tubos = []; let k = 0;
  for (const z of [-4.2, -1.3, 2.9]) for (const x of [-6.3, -2.2, 1.9, 6.0]) { const on = !lucesOn || lucesOn.has(k); const g = K.grupo(x, H, z, {parent: root});
    K.rb(1.7, .07, .34, '#ffffff', 0, -.035, 0, {parent: g, rad: .02, cast: false}); const d = K.rb(1.6, .03, .26, on ? mOn : mOff, 0, -.08, 0, {parent: g, rad: .01, cast: false});
    tubos.push({g, prendido: on, difusor: d, luz: null}); k++ }
  // luces reales: pocas (SwiftShader). De día 4 de relleno; con pocas prendidas, una por tubo prendido
  const conLuz = lucesOn ? tubos.filter(t => t.prendido) : [tubos[1], tubos[2], tubos[9], tubos[10]];
  for (const t of conLuz.slice(0, 4)) { const l = new THREE.PointLight('#f4f7ff', noche ? 7 : 5, noche ? 9 : 11, 1.3); l.position.set(0, -.5, 0); t.g.add(l); t.luz = l; K.luces.push(l) }
  // ---- clientes ----
  const marcas = {
    detrasMostrador: {x: 7.95, y: 0, z: -.45, ry: -Math.PI / 2}, clienteMostrador: {x: 6.15, y: 0, z: -.2, ry: Math.PI / 2},
    cambio: {x: 6.0, y: 0, z: -4.65, ry: Math.PI}, mesa1: {x: -5.0, y: 0, z: 2.85, ry: 0}, mesa2: {x: -2.1, y: 0, z: 2.85, ry: 0},
    entrada: {x: -8.1, y: 0, z: 3.9, ry: Math.PI / 2}, pasillo: {x: -3, y: 0, z: -1.45, ry: -Math.PI / 2},
    dormido: {x: -5.9, y: ySentado(.48), z: 2.83, ry: 0},
  };
  sillasP.forEach(([x, z], i) => marcas['silla' + (i + 1)] = {x, y: ySentado(.48), z: z + .05, ry: 0});
  const posLavarropas = num => { const L = lav[num]; L.g.updateWorldMatrix(true, false); return new THREE.Vector3(0, .4, .37 + .07).applyMatrix4(L.g.matrixWorld) };
  const frenteLavarropas = (num, d = .75) => { const v = posLavarropas(num); return {x: v.x, y: 0, z: v.z + d, ry: Math.PI} };
  const extrasP = [];
  if (!o.vacio) { const cl = ELENCO.clientes, nE = Math.min(6, o.extras ?? 5);
    const lista = [[cl[0], {...marcas.mesa1, x: -4.85}, 'interact-right'], [cl[1], marcas.silla2, 'sit'], [cl[2], frenteLavarropas(21, .62), 'interact-left'],
      [cl[3], {...marcas.cambio, x: 5.95}, 'interact-right'], [cl[4], {x: -4.6, y: 0, z: -3.9, ry: .3}, 'idle'], [cl[5], {...frenteLavarropas(27, .7), ry: Math.PI * .85}, 'emote-yes']];
    for (const [mod, m, a] of lista.slice(0, nE)) extrasP.push(extra(M, mod, {...m, tramos: [[0, a]]})) }
  // ---- inundación ----
  let inundacion = null;
  if (inunda) { const v = posLavarropas(inunda); const ch = charco(K, {x: v.x + .15, z: v.z + .95, w: 2.4, d: 1.5, y: .02});
    const ch2 = charco(K, {x: v.x - .5, z: v.z + .55, w: .9, d: .6, y: .026}); ch.material = K.mat('#5fb0ea', {r: .05, m: .3, op: .85}); ch2.material = ch.material;
    espuma(K, {x: v.x, y: .42, z: v.z + .12, w: .3, d: .12, n: 8, alto: .06, seed: 4});
    burbujas(K, {centro: [v.x, .5, v.z + .5], area: [1, 1.2, .8], n: 8, vel: .35});
    cartelPisoMojado(K, {x: v.x + 1.55, z: v.z + 1.35, ry: -.5});
    const expandir = f => { const e = .15 + .85 * Math.min(1, Math.max(0, f)); ch.scale.set(2.4 * e, 1, 1.5 * e); ch2.scale.set(.9 * Math.min(1, e * 1.6), 1, .6 * Math.min(1, e * 1.6)) };
    expandir(o.charco ?? 1); inundacion = {charco: ch, expandir} }
  // ---- máquina de cambio forzada: monedas en el piso y vidrio roto junto a la puerta ----
  if (o.cambio === 'forzada') { const r = rnd(31), pts = [];
    while (pts.length < 46) { const a = (r() - .5) * 2.4, d = .25 + r() * 1.1, x = cambioP.x + Math.sin(a) * d, z = cambioP.z + .3 + Math.cos(a) * d * .8; if (pts.every(([px, pz]) => (px - x) ** 2 + (pz - z) ** 2 > .07 ** 2)) pts.push([x, z]) }
    const im = new THREE.InstancedMesh(new THREE.CylinderGeometry(.03, .03, .006, 14), K.mat(P.dorado, {m: .6, r: .35}), pts.length), ob = new THREE.Object3D();
    pts.forEach(([x, z], i) => { ob.position.set(x, .004, z); ob.rotation.set(0, r() * 3, 0); ob.updateMatrix(); im.setMatrixAt(i, ob.matrix) }); im.receiveShadow = true; root.add(im);
    llaveInglesa(K, {parent: root, x: cambioP.x - .7, y: .011, z: cambioP.z + 1.0, ry: .6}).rotation.x = -Math.PI / 2;
    const sh = [], r2 = rnd(5); while (sh.length < 22) { const x = -8.2 + r2() * 1.4, z = 3.0 + r2() * 1.8; if (sh.every(([px, pz]) => (px - x) ** 2 + (pz - z) ** 2 > .17 ** 2)) sh.push([x, z]) }
    for (const [x, z] of sh) { const m = K.bx(.07 + r2() * .06, .006, .05 + r2() * .04, K.mat('#d9f1ff', {op: .7, r: .05, m: .2}), x, .004, z, {parent: root, ry: r2() * 3, cast: false}) }
    // grieta en la hoja de la puerta (lado interior)
    const gp = K.grupo(-3.9, 0, 0, {parent: s.paredes.izq}); K.panel(.66, .8, K.tex(256, 320, c => { c.strokeStyle = '#ffffff'; c.lineWidth = 4; for (let i = 0; i < 9; i++) { c.beginPath(); c.moveTo(128, 150); const a = i / 9 * 6.28; c.lineTo(128 + Math.cos(a) * 60, 150 + Math.sin(a) * 70); c.lineTo(128 + Math.cos(a + .2) * 140, 150 + Math.sin(a + .2) * 170); c.stroke() } }, 'grieta'), 0, 2.45 * .68, -.1 - .04 + .043, {parent: gp, alpha: true, ei: .3}) }
  // ---- cuarto de atrás ----
  let trastienda = null;
  if (o.trastienda !== false) {
    const tw = 5, td = 6, tx = W / 2 + .2 + tw / 2 + .2, tz = -D / 2 + td / 2;
    const t = sala(K, {x: tx, z: tz, w: tw, d: td, h: H, lados: ['fondo', 'der'], base: true, piso: SUP.hormigon(K, null, {a: '#b9bec6'}), pisoTile: 2, pared: '#dfe8ef',
      zocalo: '#9fb3c8', zocaloH: 1.0, guarda: LAV.amarillo, rodapie: '#5b6475', molduraColor: '#ffffff', techo: true, techoColor: '#e9ecef'});
    const TP = {parent: t.G};
    calentador(K, {parent: t.G, x: 1.4, z: -2.45, techo: H}); calentador(K, {parent: t.G, x: .35, z: -2.45, h: 1.6, techo: H, color: '#d9e4ee'});
    for (const [y, c] of [[2.9, '#d98c4a'], [3.05, P.azul], [3.2, P.rojo]]) K.cy(.035, tw - .3, c, 0, y, -td / 2 + .15, {...TP, rz: Math.PI / 2, m: .6, r: .35, seg: 10});
    // tablero eléctrico y estante de repuestos
    { const c = t.en('der', -1.6, 1.6, -.04); K.rb(.6, .8, .12, '#9aa3b2', 0, 0, 0, {parent: c, rad: .02, m: .4}); for (let i = 0; i < 8; i++) K.rb(.05, .12, .03, i === 3 ? LAV.rojo : P.tinta, -.18 + (i % 4) * .12, i < 4 ? .12 : -.12, .07, {parent: c, rad: .01}) }
    { const c = t.G; const ex = K.grupo(-1.3, 0, -2.7, {parent: c}); for (const sxx of [-1, 1]) K.rb(.05, 2.0, .45, P.grisOsc, sxx * .8, 1.0, 0, {parent: ex, rad: .01});
      for (const y of [.35, 1.0, 1.65]) K.rb(1.6, .04, .45, '#c9ced6', 0, y - .02, 0, {parent: ex, rad: .01});
      const r = rnd(4); for (const y of [.35, 1.0, 1.65]) for (let i = 0; i < 4; i++) { const w = .22 + r() * .12, h2 = .18 + r() * .14; K.rb(w, h2, .3, [P.carton, '#c08a4e', P.cielo, P.carton][i], -.55 + i * .36, y + h2 / 2, 0, {parent: ex, rad: .01}) }
    }
    // lavarropas desarmado sobre una zorra + caja de herramientas + llave
    const lr = lavarropasFrontal(K, {parent: t.G, x: .2, y: .14, z: .5, ry: -.35, n: 9, rota: true, abierta: .6});
    { const z = K.grupo(.2, 0, .5, {parent: t.G, ry: -.35}); K.rb(.95, .06, .85, P.rojo, 0, .11, 0, {parent: z, rad: .02}); for (const [ax, az] of [[-.35, -.3], [.35, -.3], [-.35, .3], [.35, .3]]) K.sp(.05, P.negro, ax, .05, az, {parent: z, seg: 10}) }
    { const tb = K.grupo(1.35, 0, 1.4, {parent: t.G, ry: .4}); K.rb(.55, .26, .28, P.rojo, 0, .13, 0, {parent: tb, rad: .03}); K.rb(.5, .05, .25, '#c2404d', 0, .285, 0, {parent: tb, rad: .015}); K.to(.1, .015, P.tinta, 0, .31, 0, {parent: tb, arc: Math.PI}) }
    llaveInglesa(K, {parent: t.G, x: .9, y: .011, z: 1.5, ry: .3}).rotation.x = -Math.PI / 2;
    // escritorio con teléfono y papeles (TÚ al teléfono)
    PR.escritorio(K, {parent: t.G, x: -1.55, z: .9, w: 1.3, ry: Math.PI / 2}); PR.sillaOficina(K, {parent: t.G, x: -.95, z: .9, ry: -Math.PI / 2});
    PR.papel(K, {parent: t.G, x: -1.55, y: .775, z: .7}); PR.celular(K, {parent: t.G, x: -1.5, y: .775, z: 1.2, acostado: true});
    trapeador(K, {parent: t.G, x: 2.1, z: .2}); baldeTrapeador(K, {parent: t.G, x: 1.9, z: .75});
    { const g = K.grupo(-.3, H, -.6, {parent: t.G}); K.rb(1.4, .07, .3, '#ffffff', 0, -.035, 0, {parent: g, rad: .02, cast: false}); K.rb(1.3, .03, .22, mOn, 0, -.08, 0, {parent: g, rad: .01, cast: false});
      const l = new THREE.PointLight('#fff4e0', noche ? 6 : 5, 8, 1.3); l.position.set(0, -.5, 0); g.add(l); K.luces.push(l) }
    const tc = [tx, 0, tz];
    trastienda = {centro: tc, calentador: [tx + 1.4, 0, tz - 2.35], lavarropas: lr, camara: {pos: [tx - .2, 1.9, tz + 7.2], mira: [tx - .1, 1.05, tz - .6]}};
    marcas.tecnico = {x: tx + .55, y: 0, z: tz + 1.35, ry: Math.PI + .9}; marcas.telefono = {x: tx - 1.0, y: 0, z: tz + 1.6, ry: Math.PI * .75}; marcas.calentador = {x: tx + .9, y: 0, z: tz - 1.1, ry: Math.PI * .85} }
  // ---- luz del momento del día ----
  if (o.luz !== false) { const pre = {dia: 'interior', manana: 'interiorFrio', tarde: 'interior', noche: 'interiorNoche'}[hora] ?? 'interior'; ponerLuz(M, typeof o.luz === 'string' ? o.luz : pre, {centro: [0, 0, 0], radio: 14}) }
  if (K.mats_ventana) { const mv = K.mats_ventana;
    if (hora === 'manana') { mv.color.set('#9fc0ee'); mv.emissive.set('#7aa6e6'); mv.emissiveIntensity = .7 }
    if (hora === 'tarde') { mv.color.set('#ffd2a8'); mv.emissive.set('#ffb070'); mv.emissiveIntensity = .8 } }
  if (hora === 'noche') { mOn.emissiveIntensity = 1.6;                                                  // encenderNoche ya multiplicó; que no queme
    const techoM = K.mat('#f4f1ea', {e: '#f4f1ea', ei: .45}); techoM.emissiveIntensity = noche ? .04 : .25;   // cielorraso sin brillo propio
    M.hemi.intensity *= noche ? .15 : .6; M.S.environmentIntensity *= noche ? .2 : .7; M.sol.intensity *= noche ? .3 : .8;
    if (K.mats_ventana) K.mats_ventana.emissiveIntensity = noche ? .22 : .35;
    if (noche) for (const t of tubos) if (t.luz) { t.luz.intensity = 9; t.luz.distance = 7.5 } }
  const extrasO = await Promise.all(extrasP);
  const camaras = {
    general: {pos: [2.6, 2.95, 13.2], mira: [-1.2, 1.05, -1.6]}, alta: {pos: [0, 3.35, 10.5], mira: [-.5, .4, -1.5]},
    pasillo: {pos: [-8.6, 1.55, -1.35], mira: [-2.5, .9, -2.0]}, frente17: {pos: [-4.3, 1.5, 3.05], mira: [-6.9, .6, .9]},
    cambio: {pos: [5.85, 1.5, -2.25], mira: [6.0, .8, -5.2]}, mostrador: {pos: [3.6, 1.75, 1.6], mira: [7.6, 1.15, -.6]},
    mesa: {pos: [-4.4, 1.5, 7.6], mira: [-5.2, .95, 3.2]}, cctv: {pos: [3.55, 3.42, -1.75], mira: [6.1, .8, -5.3], fov: 55},
    trastienda: trastienda?.camara ?? null,
  };
  return {root, s, filas, lavarropas: lav, secarropas: sec, posLavarropas, frenteLavarropas, cambio: {...cambioP, g: cambio, puerta: cambio.userData.puerta},
    mostrador: {...most, g: mostG}, wdf: {bolsas: bolsasWDF, llenar}, puerta: {x: -W / 2, y: 0, z: 3.9}, ventana: {x: -W / 2, z: -1.6},
    trastienda, inundacion, marcas, camaras, tubos, reloj, extras: extrasO, hora} }

// ================= FACHADA (strip mall) =================
export async function fachadaLaundromat(M, o = {}) {
  const K = kit(M), {THREE} = K; await cargarFuentes();
  const hora = o.hora ?? 'dia', noche = hora === 'noche', inv = !!o.invierno;
  const root = K.grupo(o.x ?? 0, 0, o.z ?? 0), RP = {parent: root};
  const ladrillo = K.mat('#ffffff', {map: SUP.ladrillo(K, [8, 1.5], {a: '#d98a62', b: '#c97a56', junta: '#f0dcc4'}), r: .85});
  // suelo: vereda y estacionamiento
  K.bx(90, .1, 80, inv ? '#5d6270' : '#4b4f5c', 0, -.2, 15, {...RP, cast: false});                                   // asfalto: tapa en -.15
  K.bx(33, .15, 10.4, '#cfc3ad', 0, -.085, -5.6, {...RP, cast: false});                                               // losa bajo el edificio: tapa en -.01
  K.bx(36, .15, 3.6, inv ? '#e4e8ee' : '#d9cdb8', 0, -.075, 1.4, {...RP, cast: false});                              // vereda: tapa en 0, z -.4..3.2
  K.bx(36.02, .17, .25, '#bdb3a3', 0, -.075, 3.32, {...RP, cast: false});                                                // cordón (asoma 1 cm)
  const lugares = [];
  for (let i = -6; i <= 6; i++) { K.bx(.12, .012, 4.6, '#f3efe6', i * 2.7, -.144, 6.0, {...RP, cast: false}); if (i < 6) lugares.push({x: i * 2.7 + 1.35, z: 6.0, ry: 0}) }
  for (let i = -6; i <= 6; i++) { K.bx(.12, .012, 4.6, '#f3efe6', i * 2.7, -.144, 13.4, {...RP, cast: false}); if (i < 6) lugares.push({x: i * 2.7 + 1.35, z: 13.4, ry: Math.PI}) }
  // edificio: bloque de atrás + locales vecinos macizos + local del laundromat hueco
  const HB = 4.7, F = 3.4;      // alto total, alto de la marquesina
  K.bx(32, HB, 3.6, ladrillo, 0, HB / 2, -8.2, RP);                                                                     // z -10 .. -6.4
  for (const [x0, x1] of [[-16, -4], [4, 16]]) K.bx(x1 - x0, HB, 6.0, ladrillo, (x0 + x1) / 2, HB / 2, -3.4, RP);       // z -6.4 .. -.4
  // pilastras y marquesina (frente en z=0)
  for (const x of [-15.75, -11.75, -4.0, 4.0, 11.75, 15.75]) K.bx(x === -4 || x === 4 ? .6 : .5, F, .4, '#efe3cf', x, F / 2, -.2, RP);
  K.bx(32, HB - F, .4, '#f6efe2', 0, F + (HB - F) / 2, -.2, RP); K.rb(32.3, .16, .6, LAV.azulOsc, 0, HB + .08, -.2, {...RP, rad: .03});      // remate
  K.rb(31.9, .1, .08, LAV.amarillo, 0, F + .08, .03, {...RP, rad: .02});                                                              // franja (asoma)
  // ---- vecinos: vidrieras luminosas ----
  const vecino = (x0, x1, sign, colTxt, fondo, vid, icono) => { const w = x1 - x0 - .5, cx = (x0 + x1) / 2;
    K.bx(w, .55, .3, '#cfc3ad', cx, .275, -.25, RP);
    K.bx(w, F - .55 - .3, .04, K.mat(vid, {e: vid, ei: noche ? .12 : .25, r: .15}), cx, .55 + (F - .85) / 2, -.37, {...RP, cast: false});
    K.bx(w, .3, .3, '#efe3cf', cx, F - .15, -.25, RP);
    for (let i = 1; i < 3; i++) K.rb(.06, F - .85, .08, '#5b6475', x0 + .25 + i * w / 3, .55 + (F - .85) / 2, -.33, {...RP, rad: .01});
    if (sign) { const c = K.grupo(cx, F + .62, .0, RP); K.rb(Math.min(5, w - .6), .8, .14, fondo, 0, 0, .065, {parent: c, rad: .05});
      K.panel(Math.min(5, w - .6) - .2, .66, texCartel(K, [{t: sign, col: colTxt}], {w: 1200, h: 200, margen: icono ? .62 : .88}), 0, 0, .141, {parent: c, alpha: true, ei: noche ? 1.2 : .45});
      if (icono) for (const s of [-1, 1]) K.panel(.5, .5, T.icono(K, icono, {fondo: '#ffffff'}), s * (Math.min(5, w - .6) / 2 - .4), 0, .146, {parent: c, alpha: true, ei: noche ? 1 : .4}) } };
  vecino(-15.75, -11.75, 'FOR LEASE', '#d8323f', '#ffffff', '#3a4152', null);
  vecino(-11.75, -4.0, 'PIZZA', '#ffffff', LAV.rojo, '#ffd9a0', 'pizza');
  vecino(4.0, 11.75, 'GYM 24/7', '#ffffff', P.tinta, '#bfe3ff', 'pesa');
  vecino(11.75, 15.75, 'DONUTS', '#ffffff', P.rosaFuerte, '#ffe0ec', 'dona');
  // cartel de alquiler en la vidriera vacía
  PR.cartelAlquiler(K, {parent: root, x: -13.75, y: 1.6, z: -.33});
  // ---- laundromat: interior visible por la vidriera ----
  const LW = 7.4;   // x -3.7 .. 3.7
  K.bx(LW, .1, 6.0, K.mat('#ffffff', {map: SUP.damero(K, [6, 5], {a: '#fbf3e6', b: '#8ccdf2'}), r: .5}), 0, -.05, -3.4, {...RP, cast: false});    // piso interior
  K.bx(LW + .6, .12, 6.0, '#f4f1ea', 0, F - .06 - .2 + .0, -3.4, {...RP, cast: false});                                 // cielorraso (bajo la marquesina)
  K.bx(.05, F - .32, 6.0, LAV.pared, -3.97, (F - .32) / 2, -3.4, RP); K.bx(.05, F - .32, 6.0, LAV.pared, 3.97, (F - .32) / 2, -3.4, RP);
  K.bx(LW + .6, F - .32, .05, LAV.pared, 0, (F - .32) / 2, -6.37, RP);
  K.rb(4.2, .6, .06, LAV.azul, -.4, 2.55, -6.32, {...RP, rad: .03}); K.panel(4.0, .5, texCartel(K, [{t: 'WASH & GO', col: '#ffffff'}], {w: 1400, h: 180}), -.4, 2.55, -6.284, {...RP, alpha: true, ei: .6});
  const tamb = [];
  for (let k = 0; k < 7; k++) { const g = secarropasDoble(K, {parent: root, x: -3.1 + k * .9, y: 0, z: -5.95}); tamb.push(...g.userData.tambores) }
  K.rb(6.3, .2, .86, LAV.azulOsc, -.45, .1, -2.6, {...RP, rad: .03});
  for (let k = 0; k < 7; k++) { const g = lavarropasFrontal(K, {parent: root, x: -3.1 + k * .88, y: .2, z: -2.6, n: 16 + k}); tamb.push(g.userData.tambor) }
  mesaDoblar(K, {parent: root, x: -1.5, z: -1.2, w: 2.2, d: .7});
  if (o.girando !== false) K.tick(t => tamb.forEach((tb, i) => tb.rotation.z = -t * (1.8 + (i % 5) * .25)));
  for (const x of [-2, 1.6]) { const g = K.grupo(x, F - .32, -3.2, RP); K.rb(1.6, .05, .3, '#ffffff', 0, -.025, 0, {parent: g, cast: false}); K.rb(1.5, .03, .22, K.mat('#ffffff', {e: '#f4fbff', ei: 1.8}), 0, -.06, 0, {parent: g, rad: .01, cast: false}) }
  const li = new THREE.PointLight('#fff6e8', noche ? 14 : 6, 10, 1.3); li.position.set(0, 2.4, -2.6); root.add(li); K.luces.push(li);
  // frente: zócalo, vidrios, parantes, puerta
  const xp = 2.4, pw = 1.1;   // puerta
  K.bx(xp - pw / 2 + 3.7, .5, .3, '#cfc3ad', (-3.7 + xp - pw / 2) / 2, .25, -.25, RP); K.bx(3.7 - xp - pw / 2, .5, .3, '#cfc3ad', (xp + pw / 2 + 3.7) / 2, .25, -.25, RP);
  const vid = K.vidrio(o.vidrioOp ?? .1, '#dff3ff');
  for (const [a, b] of [[-3.7, xp - pw / 2], [xp + pw / 2, 3.7]]) K.bx(b - a, F - .5 - .3, .02, vid, (a + b) / 2, .5 + (F - .8) / 2, -.33, {...RP, cast: false});
  K.bx(LW, .3, .3, '#efe3cf', 0, F - .15, -.25, RP);
  for (const x of [-3.7, -1.55, .6, xp - pw / 2 - .03, xp + pw / 2 + .03, 3.7]) K.rb(.07, F - .3, .1, '#c3cad4', x, (F - .3) / 2, -.31, {...RP, rad: .01, m: .5});
  K.bx(pw, 2.35, .02, vid, xp, 1.175, -.33, {...RP, cast: false}); K.bx(pw, .65, .02, vid, xp, 2.775, -.33, {...RP, cast: false}); K.rb(pw + .06, .1, .08, '#c3cad4', xp, 2.4, -.31, {...RP, rad: .01, m: .5}); K.rb(.05, .5, .05, '#c3cad4', xp - .38, 1.1, -.3, {...RP, rad: .015, m: .6});
  // vinilos en el vidrio (afuera, 6 mm delante)
  K.panel(1.95, .38, texCartel(K, [{t: 'OPEN 6AM – 10PM', col: '#ffffff', trazo: [LAV.azulOsc, 12]}], {w: 1300, h: 250}), -2.62, 2.0, -.314, {...RP, alpha: true, ei: .5});
  K.panel(1.8, .58, texCartel(K, [{t: 'WASH·DRY·FOLD', col: LAV.amarillo, trazo: [LAV.azulOsc, 12]}, {t: '$2.00/lb', col: '#ffffff', trazo: [LAV.azulOsc, 12]}], {w: 1000, h: 330}), -2.62, 1.35, -.314, {...RP, alpha: true, ei: .5});
  if (o.vidrioRoto) { K.panel(1.0, 1.4, K.tex(256, 360, c => { c.strokeStyle = '#ffffff'; c.lineWidth = 5; for (let i = 0; i < 11; i++) { c.beginPath(); c.moveTo(128, 170); const a = i / 11 * 6.28; c.lineTo(128 + Math.cos(a) * 70, 170 + Math.sin(a) * 80); c.lineTo(128 + Math.cos(a + .25) * 160, 170 + Math.sin(a + .25) * 220); c.stroke() } }, 'grietaF'), xp, 1.2, -.314, {...RP, alpha: true, ei: .4});
    const r = rnd(9); for (let i = 0; i < 26; i++) K.bx(.06 + r() * .06, .006, .05 + r() * .04, K.mat('#d9f1ff', {op: .7, r: .05}), xp + (r() - .5) * 1.8, .004, .2 + r() * 1.4, {...RP, ry: r() * 3, cast: false}) }
  // cartel principal WASH & GO
  const cartel = K.grupo(0, F + .64, 0, RP);
  K.rb(6.6, .95, .2, LAV.azul, 0, 0, .09, {parent: cartel, rad: .06, e: LAV.azul, ei: noche ? .35 : .08});
  K.panel(6.2, .8, texCartel(K, [{t: 'WASH & GO', col: '#ffffff', trazo: [LAV.azulOsc, 14]}], {w: 1600, h: 220, sombra: noche ? '#ffe08a' : null}), -.35, .07, .196, {parent: cartel, alpha: true, ei: noche ? 1.6 : .55});
  K.panel(3.0, .2, texCartel(K, [{t: 'COIN LAUNDRY · WASH-DRY-FOLD', col: LAV.amarillo}], {w: 1400, h: 100}), -.35, -.33, .196, {parent: cartel, alpha: true, ei: noche ? 1.4 : .45});
  K.cy(.32, .1, LAV.amarillo, 2.75, 0, .2, {parent: cartel, rx: Math.PI / 2, seg: 28}); K.panel(.48, .48, T.icono(K, 'gota', {fondo: '#ffffff'}), 2.75, 0, .256, {parent: cartel, alpha: true, ei: noche ? 1.2 : .4});
  // persiana enrollable (0 abierta .. 1 cerrada) + caja arriba
  K.rb(LW + .16, .28, .3, '#9aa3b2', 0, F - .3 - .14, -.02, {...RP, rad: .03, m: .4});                                  // caja (frente .1)
  const txP = K.tex(64, 64, c => { c.fillStyle = '#c3cad4'; c.fillRect(0, 0, 64, 64); c.fillStyle = '#9aa3b2'; c.fillRect(0, 54, 64, 10); c.fillStyle = '#e3e8ee'; c.fillRect(0, 2, 64, 6) }); txP.wrapS = txP.wrapT = THREE.RepeatWrapping;
  const persM = new THREE.MeshStandardMaterial({map: txP, metalness: .4, roughness: .45});
  const pers = new THREE.Mesh(new THREE.BoxGeometry(LW + .06, 1, .03), persM); pers.castShadow = pers.receiveShadow = true; root.add(pers);
  for (const sx of [-1, 1]) K.rb(.08, F - .6, .1, '#9aa3b2', sx * (LW / 2 + .01), (F - .6) / 2, -.06, {...RP, rad: .01});     // guías
  const altoP = F - .6, persiana = f => { f = Math.min(1, Math.max(0, f)); const hh = Math.max(.02, altoP * f); pers.scale.y = hh; pers.position.set(0, altoP - hh / 2, -.06); txP.repeat.set(1, hh / .14); pers.visible = f > .005 };
  persiana(o.persiana ?? 0);
  // remates del techo (equipos), faroles del estacionamiento, macetas
  for (const [x, z] of [[-9, -6], [6, -7.5], [12, -4]]) K.rb(1.6, .8, 1.2, '#c3cad4', x, HB + .4, z, {...RP, rad: .04});
  for (const x of [-9.5, 9.5]) { K.cy(.09, 6, '#3d4452', x, 3, 10, {...RP, seg: 10}); K.rb(1.1, .1, .3, '#3d4452', x + .5, 6, 10, RP);
    K.sp(.22, K.mat('#fff3c9', {e: '#ffd27a', ei: .6}), x + .95, 5.88, 10, RP) }
  // nieve (invierno): bancos sucios contra el cordón y en el techo
  if (inv) { K.rb(31.6, .14, 9.4, '#f4f6f9', 0, HB + .07, -5.2, {...RP, rad: .06});
    const r = rnd(17); for (let i = 0; i < 16; i++) { const x = -17 + i * 2.3 + r(); K.sp(.6 + r() * .4, K.mat(i % 3 ? '#eef1f5' : '#c9ced6', {r: .9}), x, -.25, 17.6 + r() * .6, {...RP, s: [1.8, .6, 1], seg: 14}) }
    for (let i = 0; i < 6; i++) K.sp(.4 + r() * .2, '#e9edf2', -16 + r() * 4 + (i > 2 ? 27 : 0), -.1, 3.6 + r() * .6, {...RP, s: [1.6, .55, 1], seg: 12}) }
  if (o.nevando) nieve(K, {centro: [0, 0, 6], area: [36, 10, 20], n: 1800, tam: .04, vel: .6, zMax: o.nieveZ});
  // autos y patrullero
  const P2 = [];
  if (o.autos !== false) { const autos = [['sedan', '#ffd6e0', 0], ['suv', '#d6f0ff', 3], ['hatchback_sports', '#fff1c4', 5], ['van', '#ffffff', 8], ['sedan', '#d8f5e0', 10], ['taxi', '#ffffff', 16]];
    for (const [m, tint, i] of autos) { const L = lugares[i]; P2.push(M.put(m, {x: L.x + (o.x ?? 0), z: L.z + (o.z ?? 0), h: 1.45, ry: L.ry + Math.PI / 2 * 0 + (L.ry ? 0 : Math.PI), tint})) } }
  let policia = null;
  if (o.policia) { policia = await M.put('police_car', {x: 1.2 + (o.x ?? 0), z: 6.5 + (o.z ?? 0), h: 1.5, ry: Math.PI / 2 + .25});
    const b = new THREE.Box3().setFromObject(policia), top = b.max.y; const ls = [];
    for (const [s, col] of [[-1, '#ff3040'], [1, '#3060ff']]) { const l = new THREE.PointLight(col, 0, 14, 1.4); l.position.set(1.2 + (o.x ?? 0) + s * .3, top + .3, 6.5 + (o.z ?? 0)); M.S.add(l); ls.push(l) }
    K.tick(t => { const f = Math.floor(t * 6) % 2; ls[0].intensity = f ? 0 : 22; ls[1].intensity = f ? 22 : 0 }) }
  await Promise.all(P2);
  if (o.luz !== false) { const pre = typeof o.luz === 'string' ? o.luz : (inv && hora === 'dia' ? 'invierno' : {dia: 'mediodia', manana: 'manana', tarde: 'atardecer', noche: 'noche'}[hora] ?? 'mediodia'); ponerLuz(M, pre, {centro: [o.x ?? 0, 0, (o.z ?? 0) + 3], radio: 20}) }
  const X = o.x ?? 0, Z = o.z ?? 0;
  return {root, frente: Z, puerta: {x: X + xp, z: Z}, persiana, cartel, gym: {x: X + 7.9, z: Z}, pizza: {x: X - 7.9, z: Z}, estacionamiento: lugares.map(l => ({...l, x: l.x + X, z: l.z + Z})), policia,
    marcas: {persiana: {x: X - .5, y: 0, z: Z + .55, ry: Math.PI}, puerta: {x: X + xp, y: 0, z: Z + .8, ry: Math.PI}, vereda: {x: X - 2, y: 0, z: Z + 1.8, ry: 0}, estacionamiento: {x: X + 1.35, y: -.15, z: Z + 8.6, ry: Math.PI}},
    camaras: {frente: {pos: [X, 2.4, Z + 17], mira: [X, 2.2, Z]}, vidriera: {pos: [X - 1.2, 1.7, Z + 4.6], mira: [X - 1.2, 1.25, Z - 2.6]}, gym: {pos: [X + 7.9, 2.6, Z + 12], mira: [X + 7.9, 2.4, Z]},
      alta: {pos: [X - 6, 9, Z + 22], mira: [X, 1.5, Z + 2]}, puerta: {pos: [X + 1.2, 1.5, Z + 4.4], mira: [X + 1.8, 1.4, Z]}}} }

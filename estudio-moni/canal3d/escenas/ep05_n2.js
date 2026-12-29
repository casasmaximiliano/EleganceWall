// EP05 (coffee shop, Pittsburgh) · secciones 4, 5 y 6 (LEVEL 3 el día de la apertura · COSTO OCULTO #2 la máquina · LEVEL 5 la guerra de los dos dólares). Tomas con prefijo e5b_.
// p.v elige la vista; p.ev = segundos (de la toma) en que pasa cada cosa, los calcula guiones/gen/ep05_plan_n2.py.
// Prueba: node foto.js "ep05&q=borrador&toma=e5b_ticket&dur=4&p={\"v\":\"queda\"}" out/prueba/e5b 0,2,3.9
import * as C from './ep05_comun.js';
const {kit, P, rnd, PR, luz, u01, D, ease, lerp, va, toma, pop, cae, suma, lleva, pila, estudio, enMano, derecho, cara, caras, multitud, poner, texCartel, cargarFuentes, ySentado,
  setTuLocal, setDosLocales, vapor, nieve, TU, RUSS, COREY, DOT, JUNE, TECNICO, CLIENTE, CAFE} = C;

const PI = Math.PI;
const ev = (p, i, def) => p.ev?.[i] ?? def;
// boca que habla
const habla = (M, o, a = 'hablando', b = 'feliz', hasta = 99) => { const f = caras(M, o, [a, b]); kit(M).tick(t => f(t < hasta && (t * 2.7) % 1 < .55 ? a : b)) };
// cambia de cara en t0
const cambia = (M, o, a, b, t0) => { const f = caras(M, o, [a, b]); kit(M).tick(t => f(t < t0 ? a : b)) };
// camina de a → b entre t0 y t1 (la persona se crea con tramos walk)
const camina = (o, t0, t1, a, b, y = a[1]) => suma(o, t => { const u = u01(t, t0, t1); o.position.set(lerp(a[0], b[0], u), y, lerp(a[2], b[2], u)); if (u < 1) o.rotation.y = Math.atan2(b[0] - a[0], b[2] - a[2]) });
const andar = (t1, fin = 'idle') => [[0, 'walk'], [t1, fin]];
// cartel plano sobre tablero
function placa(K, L, {w = 1, h = .4, x = 0, y = 0, z = 0, ry = 0, rx = 0, rz = 0, parent, fondo = '#fff8ec', marco, ei = .3, px = 700} = {}) { const g = K.grupo(x, y, z, {ry, rx, rz, parent}); K.rb(w + .06, h + .06, .04, marco ?? fondo, 0, 0, 0, {parent: g, rad: .02});
  K.panel(w, h, texCartel(K, L.map(l => typeof l === 'string' ? {t: l, col: P.tinta} : {col: P.tinta, ...l}), {w: px, h: Math.round(px * h / w), fondo, radio: 16}), 0, 0, .026, {parent: g, ei}); return g }
// número que cambia cuadro a cuadro
function marcador(K, {w = 1.2, h = .5, x = 0, y = 0, z = 0, ry = 0, rx = 0, parent, fondo = '#1c2230'} = {}) { const g = K.grupo(x, y, z, {ry, rx, parent}), W = 640, H = Math.round(640 * h / w), tx = K.tex(W, H, () => {}), c = tx.image.getContext('2d'); K.rb(w + .1, h + .1, .06, P.tinta, 0, 0, 0, {parent: g, rad: .03}); K.panel(w, h, tx, 0, 0, .04, {parent: g, ei: .9}); let ult = '';
  g.poner = (txt, col = '#ffd66b') => { if (txt + col === ult) return; ult = txt + col; c.fillStyle = fondo; c.fillRect(0, 0, W, H); c.fillStyle = col; c.textAlign = 'center'; c.textBaseline = 'middle'; let fs = H * .76; c.font = `700 ${fs}px Fredoka, Arial`; while (c.measureText(txt).width > W * .9) { fs -= 4; c.font = `700 ${fs}px Fredoka, Arial` } c.fillText(txt, W / 2, H / 2 + 4); tx.needsUpdate = true }; return g }
const cuenta = (t, t0, a, b, d = .9) => Math.round(lerp(a, b, ease(u01(t, t0, t0 + d))));
// vaso de café en la mano
const vasoEnMano = (M, o, lado = 'right', nombre) => derecho(M, o, enMano(M, o, g => C.vasoCafe(kit(M), {parent: g, s: .55, y: -.04, nombre}), {lado, x: .27, y: .02, z: .04}));
// fondo de estudio con fuentes cargadas
async function mesa(M, o) { await cargarFuentes(); return estudio(M, o) }

// ----- el local: marcas de la fila (de la caja a la puerta)
const FILA = [[-.4, -.4], [.2, .05], [.9, .2], [1.6, .35], [2.3, .55], [3.0, .8], [3.6, 1.2], [4.2, 1.7], [3.7, 2.4], [2.9, 2.7], [2.1, 2.8], [1.3, 2.9]];
async function fila(M, n = 12, {expr = ['feliz', 'canchera', 'wow'], semilla = 5} = {}) { const g = await multitud(M, n, {expr, semilla});
  g.lista.forEach((q, i) => { const [x, z] = FILA[i % FILA.length], a = i ? FILA[i - 1] : [-.4, -2]; poner(q, {x, y: 0, z, ry: Math.atan2(a[0] - x, a[1] - z), anim: 'idle'}) }); return g }
const cafeSin = (o = {}) => ({mesas: false, ...o});

// ----- la calle: las posiciones útiles
const Y = .15;
// alto de quien atiende detrás del mostrador: más alto que la marca del set para que se le vea la cara sobre la registradora
const YB = .55;

export const TOMAS = {
  // ======================= SECCIÓN 4 · LEVEL 3 · el día de la apertura =======================
  // 6:02 del 1 de mayo, la calle con los dos locales y DOT en el medio. p.v: 'tarjeta' (sube tu persiana) | 'llega' (DOT cruza y frena) | 'su' (mira la puerta de RUSS) | 'tuya' (mira la tuya) | 'cenital'
  async e5b_mayo(M, p) { const v = p.v ?? 'llega', s = await setDosLocales(M, {estacion: 'primavera', persiana: v === 'tarjeta' ? 1 : 0}), K = kit(M);
    if (v === 'tarjeta') { K.tick(t => s.tu.persiana(1 - ease(u01(t, .2, 1.8)))); const y = await TU(M, {...s.marcas.puertaTu, expr: 'canchera'}); return va(M, p, [4.6, 2.3, 10.5], [3.0, 2.1, 8.6], [.3, 2.4, -.5], [.4, 2.3, -.5], {fov: 34}) }
    const t1 = v === 'llega' ? ev(p, 0, 2) : 0, d = await DOT(M, {x: 0, y: .04, z: 10.3, ry: 0, expr: 'neutra', tramos: v === 'llega' ? andar(t1) : [[0, 'idle']]}); vasoEnMano(M, d, 'left');
    if (v === 'llega') { camina(d, 0, t1, [-4.2, .04, 10.3], [0, .04, 10.3]); suma(d, t => { if (t >= t1) d.rotation.y = lerp(PI / 2, 0, ease(u01(t, t1, t1 + .4))) }); return va(M, p, [7.5, 3.2, 17.5], [5.2, 2.5, 15.2], [-.5, 1.2, 8], [0, 1.1, 9], {fov: 34}) }
    if (v === 'su') { suma(d, t => { d.rotation.y = lerp(PI / 2, 0, ease(u01(t, .25, .9))) }); return va(M, p, [1.9, 2.3, 6.6], [1.4, 2.1, 7.2], [.2, 1.6, 15], [.3, 1.55, 16], {fov: 34}) }
    if (v === 'tuya') { suma(d, t => { d.rotation.y = lerp(0, PI, ease(u01(t, .2, 1))) }); return va(M, p, [-1.9, 2.3, 14.0], [-1.4, 2.1, 13.4], [-.1, 1.6, 6], [-.2, 1.55, 5], {fov: 34}) }
    suma(d, t => { d.rotation.y = PI / 2 + Math.sin(t * 2.1) * 1.4 }); return va(M, p, [9, 17, 10.4], [6, 14, 10.4], [0, 0, 10.3], [0, 0, 10.3], {fov: 34}) },
  // DOT habla. p.v: 'habla' (plano medio, RUSS atrás) | 'su' (señala el local de enfrente, seis años) | 'dos' (un vaso en cada mano) | 'cara' | 'nieve' (enero, frente a lo de RUSS) | 'gob'
  async e5b_dot(M, p) { const v = p.v ?? 'habla', inv = v === 'nieve' || v === 'gob', s = await setDosLocales(M, {estacion: inv ? 'invierno' : 'primavera', hora: inv ? 'invierno' : 'manana', poster: inv});
    const z = inv ? 16.4 : 10.3, y = inv ? Y : .04, d = await DOT(M, {x: 0, y, z, ry: inv ? PI : 0, tramos: [[0, 'idle'], [v === 'su' ? .5 : 99, 'interact-left']]}); habla(M, d);
    vasoEnMano(M, d, 'right'); if (v === 'dos') { const g = vasoEnMano(M, d, 'left'); const K = kit(M); K.tick(t => { g.visible = t > ev(p, 0, 1) }) }
    if (inv) { const k = v === 'gob' ? .72 : 1; return va(M, p, [.9 * k, 1.6, z - 3.9 * k], [.5 * k, 1.5, z - 3.4 * k], [0, .85, z], [0, .9, z], {fov: 30}) }
    if (v === 'su') { d.rotation.y = -.5; return va(M, p, [-1.7, 1.9, 14.2], [-1.2, 1.8, 13.7], [.4, .95, 9.4], [.4, .95, 9.4], {fov: 34}) }
    if (v === 'cara') return va(M, p, [.55, 1.35, 12.9], [.25, 1.3, 12.5], [0, .9, 10.3], [0, .92, 10.3], {fov: 30});
    if (v === 'dos') return va(M, p, [-.6, 1.5, 14.0], [-.2, 1.42, 13.5], [0, .7, 10.3], [0, .72, 10.3], {fov: 30});
    return va(M, p, [1.3, 1.7, 14.6], [.7, 1.6, 13.9], [0, .75, 10.3], [0, .78, 10.3], {fov: 30}) },
  // JUNE, la barista. p.v: 'calculadora' (detrás del mostrador) | 'equipo' (con el part-timer) | 'horas' (cartel $14/h · 60 h por semana: aparecen en p.ev) | 'cara'
  async e5b_june(M, p) { const v = p.v ?? 'calculadora', s = await setTuLocal(M, cafeSin()), K = kit(M), x = -1.2;
    const j = await JUNE(M, {x, y: YB, z: -2.35, ry: 0, tramos: [[0, 'idle'], [v === 'calculadora' ? .6 : 99, 'interact-right'], [2.2, 'idle']]});
    PR.calculadora(K, {x: -.75, y: 1.0, z: -1.2, s: 1.5, ry: .15, cifra: '14 x 60'});
    if (v === 'calculadora') return va(M, p, [.6, 2.25, 2.2], [-.1, 2.05, 1.2], [-1.0, 1.5, -2.2], [-1.05, 1.5, -2.2], {fov: 32});
    if (v === 'cara') return va(M, p, [-.5, 2.0, .3], [-.8, 1.92, -.1], [x, 1.55, -2.35], [x, 1.57, -2.35], {fov: 30});
    const c = await CLIENTE(M, 7, {x: -.3, y: YB, z: -2.4, ry: -.2, expr: 'feliz'});
    if (v === 'horas') { const a = placa(K, [{t: '$14 / HOUR', col: CAFE.turquesaOsc}], {w: 1.5, h: .42, x: -1.3, y: 2.32, z: -2.0}); pop(K, a, ev(p, 0, .3)); const b = placa(K, ['60 HOURS A WEEK'], {w: 1.7, h: .36, x: .6, y: 2.34, z: -2.0}); pop(K, b, ev(p, 1, 1.5)) }
    return va(M, p, [1.5, 2.3, 2.6], [.6, 2.15, 2.0], [0, 1.65, -2.3], [-.1, 1.65, -2.3], {fov: 34}) },
  // inserto del latte. p.v: 'precio' (etiqueta $5.25 en p.ev[0]) | 'costo' (café, leche y vaso caen en p.ev; total $1.05) | 'taza' (primer plano de la espuma)
  async e5b_latte(M, p) { const v = p.v ?? 'precio', K = await mesa(M, {fondo: '#9bd6c8'});
    const l = K.grupo(v === 'costo' ? -1.05 : 0, .75, 0); K.cy(.3, .5, CAFE.crema, 0, .26, 0, {parent: l, r2: .38, seg: 36}); K.to(.17, .045, CAFE.crema, .39, .28, 0, {parent: l}); K.cy(.355, .02, '#b9783f', 0, .515, 0, {parent: l, seg: 36}); for (const [x, z, r] of [[0, .05, .14], [-.08, -.06, .09], [.09, -.07, .08]]) K.sp(r, '#fdf3e2', x, .52, z, {parent: l, s: [1, .12, 1]}); K.cy(.55, .025, '#ffffff', 0, .015, 0, {parent: l, seg: 40});
    vapor(K, {x: l.position.x, y: 1.3, z: 0, n: 8, alto: .8, tam: .05});
    if (v === 'taza') return va(M, p, [.6, 2.4, 1.6], [.2, 2.1, 1.3], [0, 1.15, 0], [0, 1.15, 0], {fov: 32});
    if (v === 'precio') { const s = placa(K, [{t: '$5.25', col: '#16756c'}], {w: .85, h: .42, x: .95, y: 1.55, z: .1, ry: -.12}); pop(K, s, ev(p, 0, .5)); K.cy(.012, .65, P.acero, .95, 1.05, .06);
      return va(M, p, [.9, 1.9, 4.2], [.45, 1.8, 3.6], [.3, 1.25, 0], [.3, 1.25, 0], {fov: 30}) }
    const cafeG = K.grupo(-.05, .75, .1); K.rb(.36, .5, .24, '#8a5a34', 0, .25, 0, {parent: cafeG, rad: .06}); placa(K, ['COFFEE'], {parent: cafeG, w: .28, h: .12, y: .28, z: .145}); for (let i = 0; i < 9; i++) K.sp(.035, '#5a3422', .24 + (i % 3) * .07, .03, .12 + (i / 3 | 0) * .06, {parent: cafeG, s: [1.3, .8, 1]}); cae(K, cafeG, ev(p, 0, .3), 1.4, .5);
    const lecheG = K.grupo(.65, .75, 0); K.rb(.28, .48, .26, '#ffffff', 0, .24, 0, {parent: lecheG, rad: .03}); K.rb(.29, .14, .27, '#5aa9e6', 0, .2, 0, {parent: lecheG, rad: .02}); K.bx(.2, .1, .26, '#e9ecf1', 0, .53, 0, {parent: lecheG}); placa(K, ['MILK'], {parent: lecheG, w: .2, h: .09, y: .36, z: .155}); cae(K, lecheG, ev(p, 1, .9), 1.4, .5);
    const vasoG = C.vasoCafe(K, {x: 1.25, y: .75, z: .05, s: 2.1}); cae(K, vasoG, ev(p, 2, 1.5), 1.4, .5);
    const tot = placa(K, [{t: '$1.05', col: '#c0392f'}], {w: .9, h: .4, x: .55, y: 1.72, z: -.1}); pop(K, tot, ev(p, 3, 2.1));
    return va(M, p, [.5, 2.2, 4.8], [.15, 2.0, 4.2], [.05, 1.2, 0], [.05, 1.2, 0], {fov: 32}) },
  // el ticket gigante de $7.00 que se parte en tres. p.v: 'entero' | 'insumos' (−$2.10 se separa en p.ev[0]) | 'tarjeta' (−$0.33) | 'queda' ($4.62 salta) | 'efectivo' (billetes y monedas: no todos pagan con tarjeta)
  async e5b_ticket(M, p) { const v = p.v ?? 'entero', K = await mesa(M, {fondo: '#ffd27a'}), t0 = ev(p, 0, .7);
    const H = {entero: 0, insumos: 1, tarjeta: 2, queda: 3, efectivo: 3}[v];
    if (v === 'efectivo') { for (let i = 0; i < 5; i++) { const b = PR.pilaBilletes(K, {x: -1.15 + (i % 2) * .25, y: .76 + i * .055, z: .1 + (i % 3) * .08, w: .55, d: .28, alto: .05, ry: (i - 2) * .12}) } for (let i = 0; i < 6; i++) { const m = K.cy(.09, .03, P.dorado, -.5 + (i % 3) * .2, .77 + (i / 3 | 0) * .035, .6 - (i % 2) * .2, {m: .8, r: .3, seg: 24}); cae(K, m, .2 + i * .18, 1.1, .5) }
      PR.posnet(K, {x: .85, y: .75, z: .25, ry: -.45, s: 2.4}); const n = placa(K, [{t: '$4.62', col: '#16756c'}, {t: 'PER ORDER, ON AVERAGE', s: .42}], {w: 1.6, h: .72, x: 0, y: 1.9, z: -.4}); pop(K, n, ev(p, 1, 1.4));
      return va(M, p, [.6, 2.6, 4.2], [.2, 2.4, 3.7], [0, 1.2, 0], [0, 1.2, 0], {fov: 32}) }
    const trozo = (x, col, L, w = 1.0) => { const g = K.grupo(x, 1.5, 0); K.rb(w, 1.25, .08, col, 0, 0, 0, {parent: g, rad: .03}); placa(K, L, {parent: g, w: w - .12, h: .8, z: .06, fondo: '#fffdf6'}); for (let i = 0; i < Math.floor(w / .14); i++) K.cy(.065, .1, col, -w / 2 + .09 + i * .14, -.67, 0, {parent: g, rx: PI, seg: 4, r2: 0}); return g };
    if (H === 0) { const g = K.grupo(0, 1.55, 0); K.rb(2.4, 1.45, .08, '#fffdf6', 0, 0, 0, {parent: g, rad: .03}); placa(K, [{t: 'AVERAGE ORDER', s: .5}, {t: '$7.00', col: '#16756c'}], {parent: g, w: 2.2, h: 1.25, z: .06, fondo: '#fffdf6'}); for (let i = 0; i < 17; i++) K.cy(.065, .1, '#fffdf6', -1.14 + i * .142, -.77, 0, {parent: g, rx: PI, seg: 4, r2: 0});
      PR.taza(K, {x: -1.5, y: .76, z: .35, s: 2.4, color: CAFE.turquesa}); C.servilleta(K, {x: 1.45, y: .752, z: .35, filas: [['', '']], w: .5, h: .5}); K.sp(.2, '#d99a4e', 1.45, .87, .35, {s: [1.5, .55, .9]});
      K.tick(t => { g.scale.setScalar(t < ev(p, 0, .4) ? .001 : Math.min(1, (t - ev(p, 0, .4)) * 4)) }); return va(M, p, [.3, 2.0, 5.2], [.1, 1.85, 4.5], [0, 1.35, 0], [0, 1.35, 0], {fov: 32}) }
    const sep = t => ease(u01(t, t0, t0 + .5));
    const A = trozo(-.65, '#c99566', [{t: 'INGREDIENTS', s: .5}, {t: '−$2.10', col: '#c0392f'}]), B = trozo(.45, '#8a93a3', [{t: 'CARD', s: .5}, {t: H >= 2 ? '−$0.33' : '?', col: '#c0392f'}], .75), Cc = trozo(1.6, CAFE.turquesa, [{t: 'YOU KEEP', s: .45}, {t: H >= 3 ? '$4.62' : '?', col: '#16756c'}], 1.0);
    K.tick(t => { const u = sep(t);
      A.position.x = -.72 - (H === 1 ? u * .45 : .45); A.rotation.z = H === 1 ? u * .08 : .08; A.position.y = H === 1 ? 1.5 + u * .12 : 1.3;
      B.position.x = .2 - (H === 2 ? (1 - u) * .2 : H >= 2 ? 0 : .2); B.rotation.z = H === 2 ? -u * .06 : 0; B.position.y = H === 2 ? 1.5 + u * .14 : H > 2 ? 1.3 : 1.5; B.visible = H >= 1;
      Cc.position.x = 1.25 + (H >= 3 ? .2 : 0); Cc.position.y = H === 3 ? 1.5 + u * .2 : H === 2 ? 1.4 : 1.4; Cc.scale.setScalar(H === 3 ? 1 + u * .12 : 1) });
    if (H === 2) { PR.posnet(K, {x: .15, y: .75, z: .7, ry: -.2, s: 1.7}) }
    const cx = H === 1 ? -.45 : H === 2 ? .2 : H === 3 ? .5 : 0;
    return va(M, p, [cx + .5, 2.1, 5.6], [cx + .15, 1.95, 5.0], [cx * .6 + .1, 1.35, 0], [cx * .6 + .1, 1.35, 0], {fov: 32}) },
  // llega el mes: las cuentas caen sobre la mesa. p.v: 'caen' (un sobre por palabra, p.ev) | 'pila' (todas juntas y la calculadora con 8,706) | 'tu' (TÚ abrazada por los sobres)
  async e5b_mes(M, p) { const v = p.v ?? 'caen', K = await mesa(M, {fondo: '#f5a596'});
    const L = [['RENT', '#e8505f'], ['STAFF', '#3f6fb5'], ['LOAN', '#7a3fb0'], ['UTILITIES', '#e8a13a'], ['INSURANCE', '#22a99b'], ['SUPPLIES', '#6b4a3a']];
    const sobres = L.map(([n, c], i) => { const col = i % 3, fil = i / 3 | 0, g = K.grupo(-1.15 + col * 1.15, .76 + fil * .012, -.3 + fil * .75, {ry: [(.1), -.07, .06][col] * (fil ? -1 : 1)}); K.rb(.95, .03, .6, '#fffaf0', 0, .015, 0, {parent: g, rad: .01}); K.rb(.95, .012, .14, c, 0, .038, -.22, {parent: g, rad: .004}); placa(K, [{t: n, col: c}], {parent: g, w: .7, h: .22, y: .06, z: .06, rx: -PI / 2, fondo: '#fffaf0'}); if (v === 'caen') cae(K, g, ev(p, i, .2 + i * .5), 1.8, .45); return g });
    if (v === 'pila') { const calc = K.grupo(0, 1.25, .95, {rx: -.75}); K.rb(1.2, .5, .1, '#3a3f4b', 0, 0, 0, {parent: calc, rad: .04}); const mk = marcador(K, {parent: calc, w: 1.0, h: .34, z: .06}); K.tick(t => mk.poner('$' + cuenta(t, ev(p, 0, .5), 0, 8706).toLocaleString('en-US'), '#ff8a7e'));
      return va(M, p, [.7, 3.6, 4.2], [.4, 3.25, 3.7], [.4, .75, .35], [.4, .75, .35], {fov: 32}) }
    if (v === 'tu') { await TU(M, {x: 0, y: .75, z: -1.0, expr: 'preocupada', tramos: [[0, 'idle'], [.4, 'emote-no']]}); return va(M, p, [1.6, 2.6, 4.6], [1.1, 2.45, 4.0], [.7, 1.4, -.4], [.7, 1.4, -.5], {fov: 32}) }
    return va(M, p, [1.7, 3.4, 4.0], [1.1, 3.1, 3.5], [.7, .8, .05], [.7, .8, .05], {fov: 32}) },
  // JUNE y la pizarra: el 63. p.v: 'june' (JUNE al pie, escribe 63 en p.ev[0]) | 'rodea' (el círculo) | 'cerca' (la pizarra sola) | 'semana' (siete días iluminándose) | 'cero' ($0 al pie)
  async e5b_pizarra(M, p) { const v = p.v ?? 'june', s = await setTuLocal(M, cafeSin({pizarra: ['']})), K = kit(M), pz = s.piezas.pizarra, t0 = ev(p, 0, .8);
    const L = ['63', 'ORDERS A DAY'];
    if (v === 'june' || v === 'rodea') { const j = await JUNE(M, {x: .95, y: YB, z: -2.65, ry: .8, expr: 'canchera', tramos: [[0, 'idle'], [.3, 'interact-right'], [2.6, 'idle']]});
      K.tick(t => v === 'june' ? pz.poner(t < t0 ? [''] : L, {parcial: u01(t, t0, t0 + .6)}) : pz.poner(L, {circulo: 0, cu: Math.max(.01, u01(t, t0, t0 + .8))}));
      return va(M, p, [2.6, 2.45, 1.5], [2.45, 2.4, .6], [1.65, 1.95, -3.3], [1.7, 2.0, -3.3], {fov: 30}) }
    if (v === 'semana') { pz.poner(['']); for (let i = 0; i < 7; i++) { const d = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'][i], g = placa(K, [{t: d, col: CAFE.turquesaOsc}, {t: '63'}], {w: .46, h: .56, x: -2.0 + i * .57, y: 2.15, z: -1.4}); pop(K, g, ev(p, 0, .2) + i * .2) }
      return va(M, p, [.2, 2.4, 4.6], [-.1, 2.3, 3.9], [-.3, 2.15, -2], [-.3, 2.15, -2], {fov: 34}) }
    if (v === 'cero') { pz.poner(['63 A DAY', '= $0'], {circulo: 1, cu: .99}); K.tick(t => pz.poner(['63 A DAY', t < t0 ? '' : '= $0'], t < t0 + .2 ? {} : {circulo: 1, cu: Math.max(.01, u01(t, t0 + .2, t0 + .9))}));
      return va(M, p, [1.4, 2.4, .4], [1.85, 2.38, -.3], [2.0, 2.3, -3.3], [2.0, 2.3, -3.3], {fov: 30}) }
    pz.poner(L, {circulo: 0}); return va(M, p, [2.6, 2.3, -.1], [2.15, 2.33, -.6], [2.0, 2.35, -3.3], [2.0, 2.35, -3.3], {fov: 30}) },
  // un día en el mostrador con el marcador de pedidos. p.de, p.a: pedidos por día; p.n: personas en la fila; p.mes: rótulo; p.v: 'ancho' | 'fila' (desde la puerta) | 'mostrador' | 'larga'
  async e5b_dia(M, p) { const v = p.v ?? 'ancho', s = await setTuLocal(M, cafeSin()), K = kit(M), n = p.n ?? 4;
    await TU(M, {...s.marcas.barista, x: -1.5, y: YB, tramos: [[0, 'interact-right']]}); const j = await JUNE(M, {...s.marcas.caja, x: -.1, y: YB, expr: 'feliz'});
    const g = await fila(M, n, {expr: n < 5 ? ['neutra', 'feliz'] : ['feliz', 'canchera', 'wow']});
    const mk = marcador(K, {w: 1.5, h: .5, x: .6, y: 3.02, z: -1.2}); placa(K, [p.mes ?? 'MAY', {t: 'ORDERS A DAY', s: .6}], {w: .9, h: .42, x: -.8, y: 3.02, z: -1.2});
    K.tick(t => mk.poner(String(cuenta(t, 0, p.de ?? 0, p.a ?? 55, .3))));
    if (v === 'fila') return va(M, p, [4.6, 3.9, 5.8], [4.0, 3.7, 5.2], [.3, 1.4, -.8], [.0, 1.45, -1], {fov: 40});
    if (v === 'mostrador') return va(M, p, [2.6, 3.4, 3.0], [1.8, 3.2, 2.6], [-.3, 1.7, -1.8], [-.3, 1.7, -1.8], {fov: 40});
    if (v === 'larga') return va(M, p, [-3.6, 3.8, 5.0], [-2.6, 3.7, 5.4], [1.2, 1.4, 0], [1.0, 1.5, -.2], {fov: 42});
    return va(M, p, [1.4, 2.8, 7.2], [.5, 2.7, 6.4], [0, 1.7, -1], [0, 1.75, -1], {fov: 36}) },
  // el frasco de la plata del banco (p.de → p.a en p.ev[0]); rojo si baja. p.v: 'ancho' | 'cerca' (caen fajos o salen volando) | 'tu' (TÚ al lado)
  async e5b_frasco(M, p) { const v = p.v ?? 'ancho', K = await mesa(M, {fondo: p.frio ? '#a9c4e8' : '#ffd27a'}), de = p.de ?? 14100, a = p.a ?? 13016, t0 = ev(p, 0, .7), fijo = a === de, baja = a < de || fijo;
    const g = K.grupo(0, .76, 0), Hh = 1.35; K.cy(.5, Hh, K.mat('#dff3ff', {op: .14, r: .3}), 0, Hh / 2, 0, {parent: g, open: true, cast: false, seg: 36}); K.cy(.5, .04, '#cfe6f2', 0, .02, 0, {parent: g, seg: 36}); K.to(.5, .03, '#dff3ff', 0, Hh, 0, {parent: g, rx: PI / 2});
    const r = rnd(9), B = []; for (let i = 0; i < 36; i++) { const b = K.grupo((r() - .5) * .14, .05 + i * .035, (r() - .5) * .14, {parent: g, ry: r() * 3}); PR.pilaBilletes(K, {parent: b, alto: .032, w: .56, d: .26, banda: i % 3 === 0}); B.push(b) }
    const mk = marcador(K, {w: 1.25, h: .42, x: 0, y: 2.55, z: 0}); K.tick(t => { const val = cuenta(t, t0, de, a, 1), q = val / 1000; B.forEach((b, i) => { b.visible = i < q }); mk.poner('$' + val.toLocaleString('en-US'), fijo || baja && t > t0 ? '#ff8a7e' : !baja && t > t0 ? '#7fe0a0' : '#ffd66b') });
    for (let i = 0; i < 5; i++) { const b = K.grupo(0, 0, 0); PR.pilaBilletes(K, {parent: b, alto: .05, w: .45, d: .22}); K.tick(t => { const u = u01(t, t0 + i * .15, t0 + i * .15 + .9), k = baja ? u : 1 - u, lado = i % 2 ? 1 : -1; b.visible = !fijo && (baja ? u > 0 && u < 1 : u > 0 && u < .97); b.position.set(lado * k * (1.3 + i * .12), .76 + Hh + .05 + Math.sin(k * PI) * .2 - k * k * 1.1 * (baja ? 1 : 0), .15); b.rotation.set(k * 3, k * 2, lado * k * 2) }) }
    if (v === 'tu') { await TU(M, {x: -1.25, y: .75, z: -.5, ry: .45, expr: baja ? 'preocupada' : 'feliz'}); return va(M, p, [-.3, 2.4, 5.0], [-.15, 2.3, 4.4], [-.4, 1.6, 0], [-.35, 1.65, 0], {fov: 32}) }
    if (v === 'cerca') return va(M, p, [.8, 2.6, 3.7], [.3, 2.4, 3.4], [0, 1.8, 0], [0, 1.8, 0], {fov: 34});
    return va(M, p, [.5, 2.4, 5.4], [.15, 2.25, 4.7], [0, 1.65, 0], [0, 1.65, 0], {fov: 32}) },
  // JUNE espía la vereda de enfrente. p.v: 'june' (con los binoculares en tu vereda) | 'lente' (lo que ve: la cola de RUSS, contador en p.ev[0] hasta 110) | 'habla' (de cerca) | 'cara'
  async e5b_espia(M, p) { const v = p.v ?? 'june', s = await setDosLocales(M, {estacion: 'verano'}), K = kit(M);
    if (v === 'lente') { const g = await multitud(M, 9, {expr: ['feliz', 'canchera'], semilla: 12}); s.colaRuss(9).forEach((m, i) => poner(g.lista[i], {...m}));
      await RUSS(M, {x: s.russ.puerta[0] - 1.3, y: Y, z: 19.9, ry: PI, expr: 'feliz'}); const mk = marcador(K, {w: 1.2, h: .55, x: -.6, y: 3.0, z: 18.4, ry: PI}); K.tick(t => mk.poner(String(Math.round(lerp(0, 110, u01(t, .1, Math.max(.6, ev(p, 0, 1.8))))))));
      return va(M, p, [-1.6, 2.6, 9.8], [-1.0, 2.5, 11.2], [-.9, 1.8, 19], [-.9, 1.8, 19], {fov: 32}) }
    const j = await JUNE(M, {x: .6, y: Y, z: 3.6, ry: 0, expr: v === 'habla' ? 'neutra' : 'canchera', tramos: [[0, 'idle']]});
    if (v === 'june') { const b = C.binoculares(K, {x: .6, y: Y + 1.0, z: 4.04, s: 1.25}); K.tick(t => { b.position.y = Y + .99 + Math.sin(t * 2) * .012; const giro = Math.sin(t * 1.3) * .12; j.rotation.y = giro; b.rotation.y = giro; b.position.x = .6 + giro * .4 }); return va(M, p, [3.2, 1.9, 7.4], [2.3, 1.75, 6.5], [.5, 1.25, 3.6], [.5, 1.25, 3.6], {fov: 30}) }
    habla(M, j, 'hablando', 'neutra'); C.binoculares(K, {parent: enMano(M, j, g => g, {lado: 'right', x: .27, y: .0, z: .06}), s: .45});
    if (v === 'cara') return va(M, p, [.1, 1.5, 6.4], [.4, 1.45, 6.0], [.6, 1.05, 3.6], [.6, 1.07, 3.6], {fov: 30});
    return va(M, p, [-.8, 1.8, 8.2], [-.2, 1.7, 7.5], [.6, .9, 3.6], [.6, .92, 3.6], {fov: 30}) },

  // antes, adentro de lo de RUSS, cuando TÚ estaba en la caja: la fila y el contador de pedidos (p.ev[0] = llega a 190). p.v: 'adentro'
  async e5b_antes(M, p) { const s = await C.setRuss(M, {llavero: false}), K = kit(M); await TU(M, {x: -1.2, y: YB, z: -2.4, ry: .15, expr: 'canchera', tramos: [[0, 'interact-right']]});
    const g = await multitud(M, 9, {expr: ['feliz', 'canchera', 'wow'], semilla: 19}); g.lista.forEach((q, i) => { const [x, z] = FILA[i]; poner(q, {x, y: 0, z, ry: Math.atan2((i ? FILA[i - 1][0] : -1) - x, (i ? FILA[i - 1][1] : -2) - z), anim: 'idle'}) });
    const mk = marcador(K, {w: 1.5, h: .55, x: .5, y: 3.05, z: -1.2}); placa(K, ['BACK THEN', {t: 'YOU, IN THERE', s: .6}], {w: 1.0, h: .45, x: -.95, y: 3.05, z: -1.2}); K.tick(t => mk.poner(String(cuenta(t, 0, 0, 190, Math.max(.6, ev(p, 0, 1.4))))));
    return va(M, p, [2.2, 3.0, 6.6], [1.0, 2.85, 5.8], [-.1, 1.8, -1.2], [-.1, 1.85, -1.2], {fov: 36}) },

  // ======================= SECCIÓN 5 · COSTO OCULTO #2 · la máquina =======================
  // sábado de agosto, 8:40. p.v: 'reloj' (el reloj a las 8:40) | 'fila' (doce en fila hasta la puerta) | 'puerta' (desde la puerta) | 'palanca' (TÚ en la máquina)
  async e5b_sabado(M, p) { const v = p.v ?? 'fila', s = await setTuLocal(M, cafeSin({reloj: [8, 40], hora: 'mediodia'}));
    await TU(M, {x: -2.0, y: YB, z: -2.5, ry: v === 'palanca' ? -.25 : 0, expr: 'canchera', tramos: [[0, 'interact-right']]}); await JUNE(M, {...s.marcas.caja, x: -.1, y: YB, expr: 'feliz'}); await fila(M, 12);
    if (v === 'reloj') return va(M, p, [-4.7, 2.3, .4], [-4.6, 2.55, -.8], [-4.2, 2.85, -3.4], [-4.22, 2.9, -3.4], {fov: 30});
    if (v === 'puerta') return va(M, p, [4.6, 2.7, 5.4], [3.9, 2.55, 4.7], [.4, 1.2, -.4], [0, 1.3, -.8], {fov: 40});
    if (v === 'palanca') return va(M, p, [-.6, 2.15, -.5], [-1.0, 2.05, -.9], [-2.05, 1.45, -2.7], [-2.1, 1.45, -2.75], {fov: 34});
    return va(M, p, [1.8, 4.0, 7.6], [.7, 3.7, 6.8], [.7, .9, -.2], [.5, 1.0, -.4], {fov: 38}) },
  // la máquina muere (p.ev[0]). p.v: 'tarjeta' (quieta, luz roja que late) | 'tose' | 'manometro' (la aguja cae a cero) | 'caras' (TÚ y JUNE) | 'fila' (la fila se entera)
  async e5b_averia(M, p) { const v = p.v ?? 'tose', s = await setTuLocal(M, cafeSin({reloj: [8, 40], hora: 'mediodia'})), K = kit(M), mq = s.piezas.maquina, t0 = ev(p, 0, .5);
    if (v === 'tarjeta') { mq.presion(.62); K.tick(t => mq.presion(.62 + Math.sin(t * 11) * .05 + u01(t, 1.2, 2.3) * .2)); return va(M, p, [-1.2, 2.0, -.8], [-1.9, 1.85, -1.5], [-2.1, 1.65, -3.0], [-2.1, 1.68, -3.0], {fov: 32}) }
    if (v === 'manometro') { mq.averia(t0); return va(M, p, [-1.75, 1.85, -1.5], [-2.02, 1.75, -1.95], [-2.1, 1.69, -2.81], [-2.1, 1.69, -2.81], {fov: 30}) }
    mq.averia(t0); const y = await TU(M, {x: -.75, y: YB, z: -2.45, ry: -.4, expr: 'canchera'}), j = await JUNE(M, {x: -1.45, y: YB, z: -2.55, ry: -.45, expr: 'feliz'}); cambia(M, y, 'canchera', 'shock', t0 + .2); cambia(M, j, 'feliz', 'wow', t0 + .35);
    if (v === 'caras') return va(M, p, [.2, 2.3, .8], [-.2, 2.2, .3], [-1.1, 1.65, -2.5], [-1.1, 1.67, -2.5], {fov: 32});
    if (v === 'fila') { const g = await fila(M, 12, {expr: ['feliz', 'neutra', 'preocupada']}); K.tick(t => g.lista.forEach((q, i) => { q.expr = t > t0 + .3 + i * .07 ? 'preocupada' : 'feliz' })); return va(M, p, [-3.3, 2.6, 2.6], [-2.6, 2.5, 3.2], [1.0, 1.2, .3], [1.0, 1.2, .3], {fov: 38}) }
    await fila(M, 12); return va(M, p, [-.2, 2.3, .9], [-.9, 2.2, .1], [-1.8, 1.6, -2.9], [-1.85, 1.62, -2.9], {fov: 36}) },
  // el técnico acostado bajo la barra. p.v: 'piso' (piernas afuera y la linterna) | 'pieza' (saca la pieza blanca de sarro en p.ev[0]) | 'muestra' (inserto de la pieza)
  async e5b_tecnico(M, p) { const v = p.v ?? 'piso', t0 = ev(p, 0, .6);
    const sarro = (K, o) => { const g = K.grupo(o.x, o.y, o.z, {s: o.s, parent: o.parent, rz: o.rz}), r = rnd(12); K.cy(.07, .42, '#b87333', 0, 0, 0, {parent: g, rz: PI / 2, m: .8, r: .3}); for (const x of [-.22, .22]) K.cy(.1, .05, P.acero, x, 0, 0, {parent: g, rz: PI / 2, m: .8}); for (let i = 0; i < 70; i++) { const a = r() * 6.3, x = -.18 + r() * .36; K.sp(.02 + r() * .028, i % 4 ? '#f3f1e6' : '#ddd8c4', x, Math.cos(a) * .08, Math.sin(a) * .08, {parent: g, seg: 6, r: 1}) } return g };
    if (v === 'muestra') { const K = await mesa(M, {fondo: '#c9d6e8'}), g = sarro(K, {x: 0, y: 1.45, z: 0, s: 2.6}); K.tick(t => { g.rotation.x = t * .55; g.rotation.y = .3 + Math.sin(t * .8) * .25 }); for (let i = 0; i < 26; i++) { const r = rnd(40 + i), m = K.sp(.015 + r() * .02, '#f3f1e6', -.5 + r(), .78, -.1 + r() * .5, {seg: 6}); cae(K, m, .3 + i * .1, .6, .5) }
      placa(K, ['SCALE'], {w: .8, h: .3, x: 0, y: 2.3, z: -.3}); return va(M, p, [.6, 2.1, 4.4], [.1, 1.9, 3.7], [0, 1.45, 0], [0, 1.45, 0], {fov: 32}) }
    const s = await setTuLocal(M, cafeSin({reloj: [8, 55], hora: 'mediodia'})), K = kit(M);
    const tc = await TECNICO(M, {x: -1.0, y: .46, z: -2.42, expr: 'neutra', quitar: ['11,3'], tramos: [[0, 'idle']]}); // boca arriba a lo largo del pasillo: la cabeza hacia la máquina
    suma(tc, t => { tc.rotation.order = 'YXZ'; tc.rotation.set(-PI / 2, PI / 2, 0); tc.position.set(-.45, .5 + .008 * Math.sin(t * 3), -2.42) });
    K.rb(.6, .34, .04, '#1e2430', -2.15, .62, -2.79, {rad: .02}); PR.cajaCarton(K, {x: .7, y: .3, z: -2.4, w: .4, h: .24}); K.sp(.05, K.mat('#fff6c0', {e: '#ffe27a', ei: 2}), -1.75, .42, -2.15);
    const luzL = new M.THREE.PointLight('#ffe9a8', 2.2, 2.4); luzL.position.set(-1.8, .8, -2.2); M.S.add(luzL);
    if (v === 'pieza') { const g = sarro(K, {x: -2.0, y: .65, z: -2.45, s: .9}); K.tick(t => { const u = ease(u01(t, t0, t0 + .9)); g.position.set(lerp(-2.15, -.3, u), lerp(.6, 1.25, u), lerp(-2.7, -2.1, u)); g.rotation.y = .9 + t * .5 });
      return va(M, p, [.5, 2.8, -.7], [.2, 2.5, -1.0], [-1.3, .85, -2.4], [-1.35, .85, -2.4], {fov: 34}) }
    return va(M, p, [.6, 2.9, -.6], [.1, 2.6, -.9], [-1.3, .65, -2.45], [-1.4, .65, -2.45], {fov: 34}) },
  // corte de la caldera: el sarro va tapando el caño con cada mañana. p.v: 'agua' (entran las gotas) | 'anios' (contador de mañanas)
  async e5b_caldera(M, p) { const v = p.v ?? 'agua', K = await mesa(M, {fondo: '#9bd6c8'}), r = rnd(21);
    const g = K.grupo(0, 1.6, 0); K.to(.72, .12, '#b87333', 0, 0, 0, {parent: g, m: .7, r: .35}); K.cy(.72, .12, '#8fd4ff', 0, 0, -.14, {parent: g, rx: PI / 2, seg: 48}); K.cy(.82, .1, '#8a5626', 0, 0, -.28, {parent: g, rx: PI / 2, seg: 48});
    const piedras = []; for (let i = 0; i < 110; i++) { const a = r() * 6.3, d = .62 - (i / 110) * .36 * (.5 + r() * .5), m = K.sp(.045 + r() * .055, i % 4 ? '#f3f1e6' : '#ddd8c4', Math.cos(a) * d, Math.sin(a) * d, -.04 + r() * .05, {parent: g, seg: 7}); piedras.push(m) }
    K.tick(t => { const u = v === 'anios' ? u01(t, 0, D(p) * .85) : u01(t, .1, D(p)) * .5; piedras.forEach((m, i) => { m.visible = i < 25 + u * 85 }) });
    for (let i = 0; i < 14; i++) { const x = -.4 + r() * .8, f = r(), m = K.sp(.035, K.mat('#5ab8f0', {e: '#5ab8f0', ei: .5}), x, 0, .14, {s: [1, 1.5, 1]}); K.tick(t => { const u = (t * .7 + f) % 1; m.position.y = 2.75 - u * 1.55; m.visible = u < .93 }) }
    if (v === 'anios') { const mk = marcador(K, {w: 1.3, h: .45, x: 1.65, y: 1.75, z: 0}); K.tick(t => mk.poner(String(Math.round(lerp(1, 1460, u01(t, 0, D(p) * .85)))))); placa(K, ['MORNINGS'], {w: 1.0, h: .28, x: 1.65, y: 1.25, z: 0});
      return va(M, p, [.9, 2.1, 5.4], [.55, 1.9, 4.8], [.6, 1.6, 0], [.6, 1.6, 0], {fov: 32}) }
    return va(M, p, [-.7, 2.1, 4.6], [-.2, 1.85, 3.8], [0, 1.6, 0], [0, 1.6, 0], {fov: 32}) },
  // la cuenta del técnico. p.v: 'horas' (reloj que avanza 6 h, 6 × $135) | 'partes' (caja de repuestos $840) | 'total' (sello $1,650) | 'semana' (los repuestos llegan la semana que viene: calendario)
  async e5b_factura(M, p) { const v = p.v ?? 'horas', K = await mesa(M, {fondo: v === 'semana' ? '#c9d6e8' : '#f5a596'});
    if (v === 'horas') { const g = K.grupo(-.85, 1.6, 0); K.cy(.6, .08, '#fffdf6', 0, 0, 0, {parent: g, rx: PI / 2, seg: 40}); K.to(.6, .05, P.tinta, 0, 0, .03, {parent: g}); for (let i = 0; i < 12; i++) K.bx(.03, .09, .01, P.tinta, Math.sin(i * PI / 6) * .5, Math.cos(i * PI / 6) * .5, .055, {parent: g, rz: -i * PI / 6});
      const h = K.grupo(0, 0, .075, {parent: g}); K.rb(.06, .34, .02, P.tinta, 0, .15, 0, {parent: h, rad: .006}); const m = K.grupo(0, 0, .1, {parent: g}); K.rb(.035, .48, .02, P.rojo, 0, .22, 0, {parent: m, rad: .004}); K.tick(t => { const u = u01(t, .2, D(p) * .75) * 6; h.rotation.z = -(9 + u) * PI / 6; m.rotation.z = -u * PI * 2 });
      const a = placa(K, [{t: '6 HOURS', s: .7}, {t: '× $135', col: '#c0392f'}], {w: 1.1, h: .8, x: .65, y: 1.6, z: 0}); pop(K, a, ev(p, 0, .5)); return va(M, p, [.6, 2.0, 4.6], [.2, 1.85, 4.0], [-.05, 1.5, 0], [-.05, 1.5, 0], {fov: 32}) }
    if (v === 'partes') { PR.cajaCarton(K, {x: -.3, y: .75, z: 0, w: 1.1, h: .55}); for (let i = 0; i < 7; i++) { const g = K.grupo(-.65 + i * .12, 1.36, -.05 + (i % 2) * .1); if (i % 2) K.to(.09, .03, i % 3 ? P.acero : '#b87333', 0, 0, 0, {parent: g, m: .8}); else K.cy(.05, .22, i % 3 ? '#b87333' : P.acero, 0, .03, 0, {parent: g, m: .8, rz: .5}); cae(K, g, .25 + i * .15, 1.2, .5) }
      const a = placa(K, [{t: 'PARTS', s: .6}, {t: '$840', col: '#c0392f'}], {w: .95, h: .65, x: 1.05, y: 1.65, z: 0}); pop(K, a, ev(p, 0, .7)); return va(M, p, [.6, 2.3, 4.6], [.25, 2.1, 4.0], [.2, 1.35, 0], [.2, 1.35, 0], {fov: 32}) }
    if (v === 'total') { const h = K.grupo(0, 1.65, 0); K.rb(1.9, 1.6, .06, '#fffdf6', 0, 0, 0, {parent: h, rad: .02}); placa(K, [{t: 'ESPRESSO REPAIR', s: .5}, {t: '6 h × $135      $810', s: .42}, {t: 'parts                  $840', s: .42}, {t: 'TOTAL  $1,650', col: '#c0392f', s: .7}], {parent: h, w: 1.75, h: 1.45, z: .05, fondo: '#fffdf6'});
      const se = K.grupo(.92, 2.38, .18, {rz: .18}); K.to(.24, .03, '#d8323f', 0, 0, 0, {parent: se}); placa(K, [{t: 'DUE', col: '#d8323f'}], {parent: se, w: .3, h: .14, z: 0}); pop(K, se, ev(p, 0, 1));
      return va(M, p, [.5, 2.0, 4.4], [.1, 1.85, 3.8], [0, 1.55, 0], [0, 1.55, 0], {fov: 32}) }
    const g = K.grupo(0, 1.65, 0); K.rb(2.5, 1.5, .06, '#fffdf6', 0, 0, 0, {parent: g, rad: .03}); K.rb(2.5, .26, .07, '#e8505f', 0, .62, .01, {parent: g, rad: .02}); for (let i = 0; i < 14; i++) { const x = -1.05 + (i % 7) * .35, y = .18 - (i / 7 | 0) * .5; K.rb(.3, .4, .02, i === 7 ? '#ffe98a' : '#e9ecf1', x, y, .045, {parent: g, rad: .01}); if (i < 6) { const c = K.grupo(x, y, .075, {parent: g}); for (const s of [-1, 1]) K.bx(.28, .035, .006, '#d8323f', 0, 0, s * .004, {parent: c, rz: s * .75}); cae(K, c, .2 + i * .2, .01, .2) } }
    const n = placa(K, [{t: 'PARTS', s: .7}, 'NEXT WEEK'], {parent: g, w: .66, h: .34, x: -1.0, y: -.66, z: .12, fondo: '#ffd66b'}); pop(K, n, ev(p, 0, .9));
    return va(M, p, [-.4, 2.0, 4.6], [-.15, 1.8, 3.9], [0, 1.55, 0], [-.1, 1.5, 0], {fov: 32}) },
  // TÚ con las manos en la cara frente a la máquina muerta. p.v: 'ancho' | 'cara'
  async e5b_tu_cara(M, p) { const v = p.v ?? 'ancho', s = await setTuLocal(M, cafeSin({reloj: [9, 5], hora: 'atardecer'})), K = kit(M); s.piezas.maquina.averia(-9);
    const y = await TU(M, {x: -1.1, y: .3, z: -2.35, ry: 0, expr: 'triste', tramos: [[0, 'holding-both']]});
    const t0 = .2; for (const lado of [-1, 1]) K.sp(.11, '#f7c9a4', -1.1 + lado * .3, 1.2, -1.88, {s: [.75, 1.3, .6]});
    if (v === 'cara') return va(M, p, [-.6, 1.7, -.2], [-.85, 1.65, -.55], [-1.1, 1.52, -2.35], [-1.1, 1.52, -2.35], {fov: 30});
    s.piezas.campana.sonar(ev(p, 0, 9)); return va(M, p, [.9, 2.3, 2.4], [.1, 2.1, 1.6], [-1.2, 1.45, -2.4], [-1.2, 1.47, -2.4], {fov: 32}) },
  // RUSS entra abrazando una máquina de un grupo. p.v: 'campana' | 'entra' | 'jadea' (plano medio agitado) | 'habla' | 'habla2' | 'mira' (RUSS y TÚ, él la apoya en la barra)
  async e5b_russ(M, p) { const v = p.v ?? 'entra', s = await setTuLocal(M, cafeSin({reloj: [9, 10]})), K = kit(M); s.piezas.maquina.averia(-9); const t0 = ev(p, 0, .3);
    if (v === 'campana') { s.piezas.campana.sonar(t0); return va(M, p, [2.9, 2.75, 3.5], [3.5, 2.8, 2.9], [4.8, 2.72, 2.2], [4.85, 2.74, 2.2], {fov: 30}) }
    const carga = o => { const g = K.grupo(0, -.02, .2, {parent: o.getObjectByName('torso')}); C.maquinaChica(K, {parent: g, s: .46}); return g };
    if (v === 'mira') { const r = await RUSS(M, {x: .9, y: 0, z: -.4, ry: -.75, expr: 'preocupada'}); C.maquinaChica(K, {x: .15, y: 1.03, z: -1.2, s: .95, ry: -.25}); await TU(M, {x: -.55, y: YB, z: -2.3, ry: .45, expr: 'wow'});
      return va(M, p, [2.6, 2.3, 2.9], [1.8, 2.15, 2.3], [.1, 1.3, -1.1], [.1, 1.3, -1.1], {fov: 34}) }
    const x1 = 1.6, z1 = .5, t1 = v === 'entra' ? Math.max(1.4, D(p) * .9) : 0;
    const r = await RUSS(M, {x: x1, y: 0, z: z1, ry: v === 'entra' ? -PI / 2 : -.2, expr: 'preocupada', tramos: v === 'entra' ? andar(t1, 'holding-both') : [[0, 'holding-both']]}); carga(r);
    if (v === 'entra') { s.piezas.campana.sonar(0); camina(r, 0, t1, [4.4, 0, 1.8], [x1, 0, z1]); return va(M, p, [-.9, 1.9, 2.8], [-.2, 1.75, 2.3], [3.0, 1.0, 1.2], [2.2, 1.0, .8], {fov: 36}) }
    suma(r, t => { r.position.y = Math.abs(Math.sin(t * 5)) * .025; r.rotation.z = Math.sin(t * 5) * .02 });
    if (v === 'jadea') { const g = vapor(K, {x: 1.55, y: 1.5, z: .85, n: 6, alto: .35, tam: .035}); return va(M, p, [1.0, 1.75, 3.6], [1.2, 1.65, 3.0], [1.6, 1.1, .5], [1.6, 1.12, .5], {fov: 30}) }
    habla(M, r, 'hablando', 'preocupada');
    if (v === 'habla2') return va(M, p, [2.7, 1.65, 3.0], [2.4, 1.6, 2.7], [1.6, 1.08, .5], [1.6, 1.1, .5], {fov: 30});
    return va(M, p, [.4, 1.75, 3.4], [.7, 1.65, 3.0], [1.6, 1.15, .5], [1.6, 1.18, .5], {fov: 30}) },
  // la etiqueta con TU letra. p.v: 'etiqueta' (inserto de la máquina) | 'tu' (TÚ la mira, emocionada)
  async e5b_etiqueta(M, p) { const v = p.v ?? 'etiqueta';
    if (v === 'etiqueta') { const K = await mesa(M, {fondo: '#8a6a58', preset: 'atardecer'}); C.maquinaChica(K, {x: 0, y: .75, z: 0, s: 2.2, ry: -.08}); return va(M, p, [1.2, 2.1, 3.5], [.8, 1.75, 2.2], [.12, 1.3, .2], [.17, 1.24, .4], {fov: 30}) }
    const s = await setTuLocal(M, cafeSin({reloj: [9, 12], hora: 'atardecer'})), K = kit(M); s.piezas.maquina.averia(-9); C.maquinaChica(K, {x: .05, y: 1.03, z: -1.25, s: .9, ry: PI - .3});
    const y = await TU(M, {x: -.75, y: YB, z: -2.25, ry: .15, expr: 'preocupada'}); cambia(M, y, 'preocupada', 'feliz', ev(p, 0, .9));
    return va(M, p, [-.2, 2.0, .3], [-.5, 1.9, -.2], [-.72, 1.5, -2.2], [-.72, 1.5, -2.2], {fov: 32}) },
  // una sola boca de café: JUNE a toda velocidad y media fila que se va. p.v: 'june' | 'mitad' (la mitad de la fila se va en p.ev[0]) | 'agosto' (marcador 62)
  async e5b_chica(M, p) { const v = p.v ?? 'june', s = await setTuLocal(M, cafeSin({reloj: [9, 30], hora: 'mediodia'})), K = kit(M), t0 = ev(p, 0, .6); s.piezas.maquina.visible = false;
    C.maquinaChica(K, {x: -2.25, y: 1.26, z: -3.0, s: 1.15});
    const j = await JUNE(M, {x: -1.35, y: YB, z: -2.55, ry: -.55, expr: 'preocupada', tramos: [[0, 'interact-right']]}); suma(j, t => { j.position.x = -1.35 + Math.sin(t * 7) * .12 });
    await TU(M, {...s.marcas.caja, x: -.1, y: YB, expr: 'preocupada'});
    const g = await fila(M, 12, {expr: ['feliz', 'neutra', 'preocupada']});
    if (v === 'mitad' || v === 'agosto') { g.lista.forEach((q, i) => { if (i < 6) return; const [x, z] = FILA[i], td = t0 + (11 - i) * .12; K.tick(t => { const d = (t - td) * 2.2; if (v === 'agosto') { q.o.visible = false; return } if (d < 0) return; const bx = 4.6, bz = 1.8, L = Math.hypot(bx - x, bz - z), u = Math.min(1, d / L); poner(q, {x: lerp(x, bx, u), z: lerp(z, bz, u), ry: Math.atan2(bx - x, bz - z), anim: 'walk'}); if (d > L + .2) q.o.visible = false }) }) }
    if (v === 'agosto') { const mk = marcador(K, {w: 1.5, h: .5, x: .6, y: 3.02, z: -1.2}); placa(K, ['AUGUST', {t: 'ORDERS A DAY', s: .6}], {w: .9, h: .42, x: -.8, y: 3.02, z: -1.2}); K.tick(t => mk.poner(String(cuenta(t, 0, 74, 62, .3)), '#ff8a7e')); return va(M, p, [1.4, 2.8, 7.0], [.5, 2.7, 6.3], [0, 1.7, -1], [0, 1.75, -1], {fov: 36}) }
    if (v === 'mitad') return va(M, p, [-1.8, 3.6, 6.4], [-.9, 3.4, 5.8], [1.6, .8, .5], [1.6, .9, .4], {fov: 38});
    return va(M, p, [-.3, 2.3, .4], [-.7, 2.15, -.2], [-1.6, 1.55, -2.7], [-1.7, 1.55, -2.7], {fov: 36}) },
  // los meses en rojo en la pared: cada mes una hoja. p.v: 'dos' (MAY y AUGUST se tiñen de rojo en p.ev)
  async e5b_rojos(M, p) { const K = await mesa(M, {fondo: '#c9d6e8'}), L = [['MAY', 1], ['JUNE', 0], ['JULY', 0], ['AUG', 1]];
    L.forEach(([n, rojo], i) => { const x = -1.65 + i * 1.1, a = placa(K, [{t: n}], {w: .9, h: 1.0, x, y: 1.75, z: 0, fondo: rojo ? '#fff8ec' : '#e3f6e8'}); if (rojo) { const b = placa(K, [{t: n, col: '#ffffff'}, {t: 'RED', col: '#ffffff'}], {w: .9, h: 1.0, x, y: 1.75, z: .08, fondo: '#d8323f'}); pop(K, b, ev(p, i ? 1 : 0, i ? 1.1 : .4)) } K.sp(.05, P.acero, x, 2.33, .05) });
    await TU(M, {x: p.v === 'tu' ? -.55 : 2.6, y: .75, z: .55, ry: p.v === 'tu' ? .1 : -.5, expr: 'preocupada'});
    return va(M, p, [1.0, 2.3, 6.6], [.7, 2.1, 5.9], [.55, 1.55, 0], [.45, 1.6, 0], {fov: 32}) },

  // ======================= SECCIÓN 6 · LEVEL 5 · la guerra de los dos dólares =======================
  // otoño, la fila da la vuelta a la esquina. p.v: 'tarjeta' | 'calle' (llegan estudiantes) | 'esquina' (grúa) | 'buzos' (a la altura de la gente)
  async e5b_otono(M, p) { const v = p.v ?? 'calle', s = await setDosLocales(M, {estacion: 'otono', mesas: false}), K = kit(M);
    const g = await multitud(M, 16, {expr: ['feliz', 'canchera', 'wow'], semilla: 8}); const L = s.colaTu(16); L.forEach((m, i) => { const q = i < 10 ? m : {x: L[9].x, y: Y, z: 1.55 + (i - 9) * .62, ry: PI}; poner(g.lista[i], q) });
    if (v === 'calle') { g.lista.forEach((q, i) => { if (i < 6) return; const m = q.o.position.clone(), ry = q.o.rotation.y, td = (i - 6) * .22; K.tick(t => { const u = u01(t, td, td + 1.2); q.o.visible = t >= td; poner(q, {x: lerp(m.x - 2.6, m.x, u), z: lerp(m.z + 1.6, m.z, u), ry: u < 1 ? Math.atan2(2.6, -1.6) : ry, anim: u < 1 ? 'walk' : 'idle'}); q.o.visible = t >= td }) }) }
    if (v !== 'buzos') await TU(M, {...s.marcas.puertaTu, x: s.marcas.puertaTu.x + .9, expr: 'wow'});
    if (v === 'tarjeta') return va(M, p, [7.5, 3.0, 12.0], [5.5, 2.6, 9.8], [-.8, 1.8, 0], [-.8, 1.8, 0], {fov: 34});
    if (v === 'esquina') return va(M, p, [-9, 4.5, 9.0], [-12, 10, 14], [-1, 1.0, 2.0], [-1.5, .5, 3.0], {fov: 34});
    if (v === 'buzos') return va(M, p, [5.2, 2.7, 7.4], [2.2, 2.6, 7.2], [1.0, .9, 1.2], [-1.4, .9, 1.4], {fov: 34});
    return va(M, p, [-7.5, 3.4, 11.5], [-5.5, 3.0, 10.0], [-.5, 1.4, 1.0], [-.5, 1.4, 1.0], {fov: 36}) },
  // la pared de jarros con nombre. p.v: 'pared' (se van colgando) | 'feo' (el de DOT) | 'dot' (DOT lo mira) | 'nuevos' (se cuelgan nombres nuevos)
  async e5b_jarros(M, p) { const v = p.v ?? 'pared', s = await setTuLocal(M, cafeSin({hora: 'atardecer'})), K = kit(M), J = s.piezas.jarros.jarros;
    if (v === 'pared') { J.forEach((j, i) => i === 8 || pop(K, j, .1 + i * .13, .3)); return va(M, p, [-.6, 2.55, 1.0], [-1.6, 2.5, -.1], [-1.9, 2.45, -3.4], [-2.0, 2.45, -3.4], {fov: 32}) }
    if (v === 'feo') { const j = J[8]; K.tick(t => { j.rotation.z = Math.sin(t * 3) * .12 * Math.exp(-t * .5) - .05 }); return va(M, p, [-1.9, 2.4, -1.3], [-2.0, 2.33, -2.2], [-2.15, 2.3, -3.3], [-2.15, 2.3, -3.3], {fov: 30}) }
    if (v === 'nuevos') { await TU(M, {x: -.75, y: .8, z: -2.6, ry: -.55, expr: 'feliz', tramos: [[0, 'interact-right']]}); [6, 9, 10, 11].forEach((i, k) => pop(K, J[i], .4 + k * .45, .35)); return va(M, p, [-.1, 2.6, .7], [-.8, 2.45, -.1], [-1.5, 2.15, -3.1], [-1.6, 2.15, -3.1], {fov: 34}) }
    const d = await DOT(M, {x: -1.4, y: 0, z: -.3, ry: -2.8, expr: 'feliz'}); await JUNE(M, {x: -2.1, y: YB, z: -2.4, ry: .2, expr: 'canchera'});
    return va(M, p, [1.0, 2.5, 3.0], [.3, 2.4, 2.4], [-1.8, 1.9, -2.6], [-1.85, 1.95, -2.6], {fov: 34}) },
  // los meses buenos: pilas de billetes que crecen sobre la barra. p.v: 'oct' ($4,875) | 'dic' ($4,875 y $5,430, con nieve afuera)
  async e5b_ganancia(M, p) { const v = p.v ?? 'oct', K = await mesa(M, {fondo: v === 'oct' ? '#f0b46a' : '#a9c4e8'});
    const col = (x, n, val, t0) => { const alto = val / 5430 * 1.15, g = K.grupo(x, .75, 0); for (let i = 0; i < 16; i++) { const b = PR.pilaBilletes(K, {parent: g, y: i * alto / 16, w: .6, d: .3, alto: alto / 16 - .004, ry: ((i * 7) % 5 - 2) * .03}); } K.tick(t => { const u = u01(t, t0, t0 + .8); g.scale.y = Math.max(.001, u) ; g.visible = u > 0 });
      const c = placa(K, [n, {t: '+$' + val.toLocaleString('en-US'), col: '#1f7a46'}], {w: .9, h: .55, x, y: .75 + alto + .42, z: 0}); pop(K, c, t0 + .5) };
    if (v === 'oct') { col(-.35, 'OCTOBER', 4875, ev(p, 0, .4)); await TU(M, {x: .75, y: .75, z: -.35, ry: -.3, expr: 'wow'}); return va(M, p, [.6, 2.4, 5.2], [.2, 2.25, 4.5], [0, 1.6, 0], [0, 1.6, 0], {fov: 32}) }
    col(-.6, 'OCTOBER', 4875, -1); col(.6, 'DECEMBER', 5430, ev(p, 0, .4)); nieve(K, {centro: [0, 0, -1.5], area: [6, 4, 1.5], n: 160});
    return va(M, p, [-.7, 2.4, 5.4], [-.2, 2.25, 4.7], [0, 1.65, 0], [0, 1.65, 0], {fov: 32}) },
  // contador de pedidos gigante de otoño (84 → 98). p.v vacío: usa e5b_dia
  // enero en la calle: COREY pega el cartel de $2 enfrente. p.v: 'nieve' (la calle) | 'llaves' (un año de las llaves: el llavero y un calendario) | 'pega' (COREY y el cartel que aparece en p.ev[0]) | 'dos' (el cartel de cerca) | 'tu' (TÚ lo ve desde su vereda)
  async e5b_poster(M, p) { const v = p.v ?? 'pega', t0 = ev(p, 0, .8);
    if (v === 'llaves') { const K = await mesa(M, {fondo: '#a9c4e8', preset: 'invierno'}); const g = C.llavero(K, {x: -.75, y: 2.0, z: .2, s: 4.2}); K.tick(t => { g.rotation.z = Math.sin(t * 2.4) * .22 * Math.exp(-t * .35) }); K.cy(.03, .3, P.acero, -.75, 2.02, .05, {rx: PI / 2});
      placa(K, [{t: 'JANUARY', col: '#d8323f'}, {t: '1 YEAR SINCE', s: .55}, {t: 'THE KEYS', s: .55}], {w: 1.3, h: 1.2, x: .65, y: 1.6, z: 0}); nieve(K, {centro: [0, 0, -1.6], area: [6, 4, 1.6], n: 150}); return va(M, p, [.5, 2.0, 5.2], [.1, 1.8, 4.3], [0, 1.6, 0], [0, 1.6, 0], {fov: 32}) }
    const s = await setDosLocales(M, {estacion: 'invierno', poster: true}), K = kit(M), pt = s.russ.poster, px = s.marcas.ventanaRuss[0];
    if (v === 'nieve') { pt.visible = false; return va(M, p, [15, 6.5, 6.0], [11, 4.6, 7.5], [-.5, 2.0, 11], [-.5, 1.8, 13], {fov: 36}) }
    if (v === 'pega') { K.tick(t => { const u = u01(t, t0, t0 + .25); pt.visible = u > 0; pt.scale.setScalar(.7 + .3 * u) }); const c = await COREY(M, {x: px + 1.55, y: Y, z: 19.3, ry: -.4, expr: 'neutra', tramos: [[0, 'idle'], [.2, 'interact-right'], [t0 + .5, 'idle']]});
      return va(M, p, [px - 1.5, 2.2, 13.8], [px - .6, 2.05, 14.8], [px + .3, 1.6, 20], [px + .3, 1.6, 20], {fov: 34}) }
    if (v === 'dos') return va(M, p, [px - .8, 2.1, 15.6], [px - .1, 2.05, 17.0], [px, 2.05, 20.3], [px, 2.02, 20.3], {fov: 30});
    const y = await TU(M, {x: .4, y: Y, z: 3.6, ry: 0, expr: 'shock'});
    return va(M, p, [-1.6, 2.0, 7.4], [-.9, 1.85, 6.6], [.3, 1.25, 3.6], [.3, 1.3, 3.6], {fov: 32}) },
  // tu fila cruza la calle de a uno. p.v: 'salen' (desde tu vereda) | 'arriba' (cenital) | 'dot' (DOT cruza sin mirar) | 'sola' (TÚ sola en la puerta)
  async e5b_cruzan(M, p) { const v = p.v ?? 'salen', s = await setDosLocales(M, {estacion: 'invierno', poster: true}), K = kit(M), px = s.marcas.ventanaRuss[0];
    if (v === 'dot') { const d = await DOT(M, {x: 0, y: .04, z: 7.6, ry: 0, expr: 'ojosCerrados', tramos: [[0, 'walk']]}); vasoEnMano(M, d, 'left'); camina(d, 0, D(p) * 1.1, [0, .04, 7.4], [-.4, .04, 12.4]);
      await TU(M, {x: 1.2, y: Y, z: 3.8, ry: -.2, expr: 'triste'}); return va(M, p, [-3.6, 2.0, 12.8], [-3.0, 1.9, 13.4], [.3, 1.0, 8.2], [.0, 1.0, 9.4], {fov: 34}) }
    const g = await multitud(M, v === 'sola' ? 8 : 10, {expr: ['feliz', 'canchera'], semilla: 8});
    if (v === 'sola') { s.colaRuss(8).forEach((m, i) => poner(g.lista[i], m)); await TU(M, {...s.marcas.puertaTu, z: 1.0, expr: 'triste'}); return va(M, p, [4.6, 2.3, 7.6], [3.8, 2.1, 6.4], [2.0, 1.1, 2.2], [2.4, 1.1, 1.6], {fov: 36}) }
    const L = s.colaTu(10); g.lista.forEach((q, i) => { const m = L[i], td = .1 + i * .3, dest = [px + (i % 3 - 1) * .7, 18.6 - (i % 2) * .7]; K.tick(t => { const d = (t - td) * 4.2; if (d < 0) { poner(q, {...m, anim: 'idle'}); return } const Lg = Math.hypot(dest[0] - m.x, dest[1] - m.z), u = Math.min(1, d / Lg), z = lerp(m.z, dest[1], u); poner(q, {x: lerp(m.x, dest[0], u), y: z > 5.4 && z < 15.3 ? .04 : Y, z, ry: u < 1 ? Math.atan2(dest[0] - m.x, dest[1] - m.z) : 0, anim: u < 1 ? 'walk' : 'idle'}) }) });
    if (v === 'arriba') return va(M, p, [11, 20, 2], [8, 18, 5], [0, 0, 9], [0, 0, 10], {fov: 36});
    await TU(M, {...s.marcas.puertaTu, expr: 'preocupada'});
    return va(M, p, [-7.0, 3.6, -0.0 + 1.9], [-5.6, 3.2, 1.4], [.6, 1.0, 7], [.4, 1.0, 9], {fov: 40}) },
  // JUNE con el borrador en la mano: ¿lo igualamos? p.v: 'june'
  async e5b_match(M, p) { const s = await setTuLocal(M, cafeSin({hora: 'invierno', pizarra: ['LATTE  $5.25', 'PASTRY  $3']})), K = kit(M);
    const j = await JUNE(M, {x: .9, y: YB, z: -2.45, ry: .15, expr: 'preocupada'}); habla(M, j, 'hablando', 'preocupada');
    enMano(M, j, g => { K.rb(.1, .045, .05, '#8a5a34', 0, .0, .05, {parent: g, rad: .01}); K.rb(.1, .02, .05, '#3a3f4b', 0, -.032, .05, {parent: g, rad: .006}) }, {lado: 'right', x: .27, y: .02, z: .03});
    return va(M, p, [1.5, 2.2, 1.6], [1.25, 2.1, 1.0], [1.05, 1.65, -2.6], [1.05, 1.67, -2.6], {fov: 32}) },
  // la cuenta de los dos dólares en la pizarra. p.v: 'precio' (el latte a $2) | 'resta' (renglones en p.ev) | 'queda' ($0.78 rodeado) | 'tacha' (el 63 tachado)
  async e5b_cuenta(M, p) { const v = p.v ?? 'resta';
    if (v === 'precio') { const K = await mesa(M, {fondo: '#a9c4e8'}); C.vasoCafe(K, {x: -.4, y: .75, z: .1, s: 3.2}); vapor(K, {x: -.4, y: 1.5, z: .1, n: 8, alto: .6, tam: .05}); const a = placa(K, [{t: '$2.00', col: '#d8323f'}], {w: 1.0, h: .5, x: .75, y: 1.5, z: 0}); pop(K, a, ev(p, 0, .3)); K.cy(.012, .6, P.acero, .75, 1.0, -.04);
      return va(M, p, [.7, 2.0, 4.6], [.3, 1.85, 3.9], [.1, 1.25, 0], [.1, 1.25, 0], {fov: 30}) }
    const s = await setTuLocal(M, cafeSin({hora: 'invierno', pizarra: ['']})), K = kit(M), pz = s.piezas.pizarra;
    if (v === 'tacha') { K.tick(t => pz.poner(['63', 'ORDERS A DAY'], t < ev(p, 0, .4) ? {circulo: 0} : {tachado: 0, cu: u01(t, ev(p, 0, .4), ev(p, 0, .4) + .5)})); return va(M, p, [2.8, 2.35, .1], [2.2, 2.35, -.5], [2.0, 2.35, -3.3], [2.0, 2.35, -3.3], {fov: 30}) }
    const L = ['LATTE  $2.00', '− $1.05  COFFEE, MILK, CUP', '− $0.17  CARD', '= $0.78'];
    K.tick(t => { const n = v === 'queda' ? 4 : 1 + [0, 1, 2].filter(i => t >= ev(p, i, .6 + i * .9)).length; pz.poner(L.map((l, i) => i < n ? l : ''), v === 'queda' ? {circulo: 3, cu: Math.max(.01, u01(t, .2, 1))} : {}) });
    if (v === 'queda') return va(M, p, [1.2, 2.2, .2], [1.75, 2.15, -.7], [2.0, 2.2, -3.3], [2.0, 2.18, -3.3], {fov: 30});
    return va(M, p, [1.0, 2.3, .8], [1.6, 2.32, 0], [2.0, 2.33, -3.3], [2.0, 2.33, -3.3], {fov: 30}) },
  // harían falta 373 clientes por día. p.v: 'mar' (la calle se llena hasta 373) | 'russ' (lo de RUSS, adentro, nunca vio eso) | 'calle' (la calle vacía)
  async e5b_373(M, p) { const v = p.v ?? 'mar', s = await setDosLocales(M, {estacion: 'invierno', poster: v !== 'mar'}), K = kit(M), px = s.marcas.ventanaRuss[0];
    if (v === 'mar') { const g = await multitud(M, 120, {expr: ['feliz', 'canchera', 'wow'], semilla: 3, variantes: 8, sombra: false}), r = rnd(5); g.lista.forEach((q, i) => { const f = i / 12 | 0, m = {x: -6 + (i % 12) * 1.05 + (r() - .5) * .4, y: f < 8 ? .04 : .04, z: 4.4 + f * 1.05 + (r() - .5) * .4, ry: PI + (r() - .5) * .5}; poner(q, m); K.tick(t => { q.o.visible = t > .1 + (i / 120) * ev(p, 0, 1.8) }) });
      const mk = marcador(K, {w: 3.4, h: 1.3, x: 0, y: 4.6, z: 4.0}); K.tick(t => mk.poner(String(Math.round(lerp(0, 373, u01(t, .1, ev(p, 0, 1.8) + .1)))))); return va(M, p, [3.5, 9.5, 22], [1.5, 8.0, 19], [0, 2.0, 7], [0, 2.2, 6], {fov: 36}) }
    if (v === 'russ') { const g = await multitud(M, 6, {expr: ['feliz', 'neutra'], semilla: 14}); s.colaRuss(6).forEach((m, i) => poner(g.lista[i], m)); await RUSS(M, {x: s.russ.puerta[0] - 1.4, y: Y, z: 19.8, ry: PI + .2, expr: 'preocupada'}); const n = placa(K, ['BEST DAY EVER:', {t: 'NOT 373', col: '#d8323f'}], {w: 2.2, h: .9, x: -.3, y: 3.2, z: 18.6, ry: PI}); pop(K, n, ev(p, 0, .8));
      return va(M, p, [-2.4, 2.4, 11.8], [-1.4, 2.3, 13.2], [-.4, 1.9, 19], [-.4, 1.9, 19], {fov: 36}) }
    return va(M, p, [-13, 3.0, 10.3], [-9.5, 2.5, 10.3], [4, 1.4, 10.3], [4, 1.4, 10.3], {fov: 36}) },
  // no lo igualás. p.v: 'borra' (TÚ borra el $2 que había empezado) | 'precios' (la pizarra queda como estaba) | 'saluda' (TÚ saluda por el nombre)
  async e5b_borra(M, p) { const v = p.v ?? 'borra', s = await setTuLocal(M, cafeSin({hora: 'invierno', pizarra: ['']})), K = kit(M), pz = s.piezas.pizarra, t0 = ev(p, 0, .7);
    if (v === 'borra') { await TU(M, {x: .8, y: YB, z: -2.55, ry: .9, expr: 'preocupada', tramos: [[0, 'interact-right'], [t0 + .8, 'idle']]}); K.tick(t => pz.poner(t < t0 + .7 ? ['$2.'] : [''], {})); const b = K.grupo(1.6, 2.35, -3.28); K.rb(.22, .1, .06, '#8a5a34', 0, 0, .02, {parent: b, rad: .02}); K.tick(t => { const u = u01(t, t0 - .2, t0 + .8); b.position.set(1.55 + Math.sin(u * PI * 4) * .35 + u * .3, 2.35 + Math.sin(u * PI * 7) * .06, -3.26); b.visible = u > 0 && u < 1 });
      return va(M, p, [.4, 2.4, 1.8], [.9, 2.35, .9], [1.3, 1.85, -3.0], [1.4, 1.9, -3.0], {fov: 34}) }
    if (v === 'precios') { pz.poner(['COFFEE  $3', 'LATTE  $5.25', 'PASTRY  $3']); return va(M, p, [1.0, 2.25, .6], [1.7, 2.3, -.2], [2.0, 2.33, -3.3], [2.0, 2.33, -3.3], {fov: 30}) }
    pz.poner(['COFFEE  $3', 'LATTE  $5.25', 'PASTRY  $3']); const y = await TU(M, {x: -1.0, y: YB, z: -2.35, ry: .25, expr: 'feliz', tramos: [[0, 'emote-yes']]}); const c = await CLIENTE(M, 3, {x: .45, y: 0, z: -.2, ry: -2.8}); vasoEnMano(M, c, 'right');
    const n = placa(K, [{t: 'HI, SAM!', col: CAFE.turquesaOsc}], {w: .9, h: .32, x: -.35, y: 2.45, z: -2.0}); pop(K, n, .5);
    return va(M, p, [.9, 2.1, 2.2], [.3, 2.0, 1.6], [-.7, 1.5, -1.8], [-.75, 1.52, -1.8], {fov: 34}) },
  // nueve de la noche: COREY golpea tu vidrio. p.v: 'reloj' | 'toca' (desde adentro, a través del vidrio) | 'cara' (nieve en el pelo y la carpeta) | 'habla' | 'libros' (le muestra la carpeta) | 'espalda' (dos planos en tu puerta)
  async e5b_corey(M, p) { const v = p.v ?? 'toca';
    if (v === 'reloj') { const s = await setTuLocal(M, cafeSin({hora: 'interiorNoche', reloj: [9, 0]})); return va(M, p, [-4.7, 2.3, .4], [-4.6, 2.55, -.8], [-4.2, 2.85, -3.4], [-4.22, 2.9, -3.4], {fov: 30}) }
    const s = await setDosLocales(M, {estacion: 'invierno', hora: 'noche'}), K = kit(M);
    const L = new M.THREE.PointLight('#ffd9a0', 9, 6); L.position.set(2.4, 2.4, 2.4); M.S.add(L);
    const c = await COREY(M, {x: 2.6, y: Y, z: 4.4, ry: PI, expr: v === 'toca' ? 'preocupada' : 'triste', tramos: v === 'toca' ? [[0, 'idle'], [.2, 'interact-right']] : [[0, 'idle']]});
    const h = c.getObjectByName('head'); for (const [x, y, z, r] of [[-.1, .262, .05, .05], [.02, .275, .09, .062], [.12, .262, .02, .045], [-.03, .278, -.06, .055], [.08, .27, -.08, .04]]) K.sp(r, '#f8fbff', x, y, z, {parent: h, s: [1, .42, 1]});
    if (v !== 'toca') { const g = K.grupo(-.02, .03, .17, {parent: c.getObjectByName('torso'), rx: PI / 2}); C.carpeta(K, {parent: g, s: .42}); if (v === 'libros') K.tick(t => { const u = ease(u01(t, .2, 1)); g.position.z = .17 + u * .06; g.position.y = .03 + u * .03 }) }
    if (v === 'habla' || v === 'libros') habla(M, c, 'hablando', 'triste');
    // vidrio y marco de tu puerta, delante de la cámara (POV desde adentro)
    if (v === 'toca') { const g = K.grupo(2.6, 1.45, 3.15); for (const x of [-.55, .55]) K.bx(.09, 1.9, .06, CAFE.turquesaOsc, x, 0, 0, {parent: g}); for (const y of [-.62, .72]) K.bx(1.2, .09, .06, CAFE.turquesaOsc, 0, y, 0, {parent: g}); K.bx(1.0, 1.25, .01, K.mat('#cfeaff', {op: .1, r: .1}), 0, .05, -.02, {parent: g, cast: false});
      return va(M, p, [2.85, 1.6, .9], [2.7, 1.56, 1.3], [2.6, 1.15, 4.4], [2.6, 1.17, 4.4], {fov: 32}) }
    if (v === 'cara') return va(M, p, [3.1, 1.75, 2.0], [2.85, 1.68, 2.4], [2.6, 1.25, 4.4], [2.6, 1.26, 4.4], {fov: 30});
    if (v === 'libros') return va(M, p, [1.7, 1.7, 1.5], [2.05, 1.6, 2.0], [2.6, 1.0, 4.4], [2.6, 1.0, 4.4], {fov: 30});
    if (v === 'espalda') { await TU(M, {x: 3.5, y: Y, z: 2.9, ry: -.55, expr: 'neutra'}); c.rotation.y = 2.5; return va(M, p, [6.2, 2.0, 5.6], [5.5, 1.85, 5.1], [2.9, 1.0, 3.6], [2.9, 1.0, 3.6], {fov: 32}) }
    return va(M, p, [1.9, 1.65, 1.4], [2.2, 1.62, 1.9], [2.6, 1.1, 4.4], [2.6, 1.12, 4.4], {fov: 30}) },
  // TÚ decide. p.v: 'cerradura' (inserto de la llave y la mano) | 'meses' (tres hojas de calendario que se apagan) | 'duda' (TÚ del lado de adentro) | 'abre' (la puerta se abre)
  async e5b_puerta(M, p) { const v = p.v ?? 'cerradura';
    if (v === 'meses') { const K = await mesa(M, {fondo: '#5b6a94', preset: 'interiorNoche'}); ['FEB', 'MAR', 'APR'].forEach((n, i) => { const g = placa(K, [{t: n}, {t: 'COREY', s: .5}], {w: .85, h: .95, x: -1.05 + i * 1.05, y: 1.75, z: 0}); const t0 = .5 + i * .55; K.tick(t => { const u = ease(u01(t, t0, t0 + .7)); g.position.y = 1.75 - u * .55; g.rotation.z = u * (i - 1.2) * .5; g.rotation.x = -u * .9 }) }); return va(M, p, [.4, 2.1, 5.2], [.1, 1.9, 4.5], [0, 1.4, 0], [0, 1.35, 0], {fov: 32}) }
    if (v === 'duda') { const s = await setTuLocal(M, cafeSin({hora: 'interiorNoche', reloj: [9, 1]})); await TU(M, {x: 3.1, y: 0, z: 1.9, ry: 1.0, expr: 'preocupada'}); const calida = new M.THREE.PointLight('#ffd9b0', 7, 4.5, 1.4); calida.position.set(4.2, 1.9, 2.9); M.S.add(calida); return va(M, p, [4.55, 1.8, 3.75], [4.35, 1.72, 3.35], [3.1, .98, 1.9], [3.1, 1.0, 1.9], {fov: 32}) }
    const K = await mesa(M, {fondo: '#2c3a5c', preset: 'interiorNoche'}), abre = v === 'abre', t0 = ev(p, 0, .8);
    const L = new M.THREE.PointLight('#ffd9a0', 8, 5); L.position.set(-.6, 2.4, 1.4); M.S.add(L);
    const g = K.grupo(-.8, 1.6, 0); K.rb(1.6, 1.9, .1, CAFE.turquesa, .8, 0, 0, {parent: g, rad: .03}); K.rb(1.2, .9, .03, '#24344f', .8, .35, .05, {parent: g, rad: .02}); K.cy(.11, .05, P.acero, 1.35, -.35, .08, {parent: g, rx: PI / 2, m: .8, r: .25}); K.bx(.025, .08, .02, P.tinta, 1.35, -.36, .115, {parent: g});
    const perilla = K.grupo(1.35, -.6, .12, {parent: g}); K.sp(.09, K.mat(CAFE.oro, {m: .8, r: .25}), 0, 0, .03, {parent: perilla});
    const mano = K.grupo(0, 0, 0, {parent: g}); K.rb(.19, .18, .14, '#f7c9a4', 0, 0, 0, {parent: mano, rad: .06}); K.rb(.8, .2, .14, '#ffd66b', .47, -.05, .02, {parent: mano, rad: .06, rz: -.12});
    K.tick(t => { const u = ease(u01(t, .2, t0)), o = abre ? ease(u01(t, t0 + .2, t0 + 1.2)) : 0; mano.position.set(1.35 + (1 - u) * .2, -.6 - (1 - u) * .35 + Math.sin(t * 7) * .01 * (abre ? 0 : 1), .25 + (1 - u) * .4); perilla.rotation.z = -o; g.rotation.y = o * 1.05; mano.visible = o < .5 });
    if (abre) { await COREY(M, {x: -.1, y: .72, z: -.36, ry: 0, expr: 'triste'}); K.bx(1.45, 1.9, .02, K.mat('#8fb4e8', {e: '#3c5c9a', ei: .5}), 0, 1.6, -.5, {cast: false}); nieve(K, {centro: [0, .6, -.3], area: [1.3, 2.2, .3], n: 60}); return va(M, p, [.9, 2.1, 4.6], [.4, 1.95, 3.8], [0, 1.45, 0], [0, 1.45, 0], {fov: 32}) }
    return va(M, p, [1.0, 1.55, 3.4], [.8, 1.3, 2.5], [.55, 1.15, 0], [.62, 1.08, 0], {fov: 30}) },
  // la servilleta de los dos dólares en una mesa del café, de noche. p.v: 'mesa' (los dos con dos tazas) | 'dibuja' (se escribe la servilleta) | 'corey' (se agarra la cabeza) | 'gratis' (TÚ sonríe) | 'russ' (la oferta: $15 la hora) | 'arriba'
  async e5b_napkin(M, p) { const v = p.v ?? 'mesa';
    if (v === 'russ') { const s = await setTuLocal(M, cafeSin({hora: 'interiorNoche'})), K = kit(M); await TU(M, {x: -.3, y: 0, z: .6, ry: -.15, expr: 'canchera'}); const n = placa(K, [{t: "RUSS'S OFFER", s: .5}, {t: '$15 / HOUR', col: '#d8323f'}], {w: 1.3, h: .7, x: .75, y: 1.6, z: .7, ry: -.15, rz: -.05}); pop(K, n, ev(p, 0, .8)); return va(M, p, [1.0, 1.95, 4.4], [.6, 1.8, 3.8], [.2, 1.25, .6], [.2, 1.25, .6], {fov: 32}) }
    const s = await setTuLocal(M, cafeSin({hora: 'interiorNoche', reloj: [9, 20]})), K = kit(M), {x, z} = s.marcas.mesa1;
    PR.mesaRedonda(K, {x, z, r: .46, color: '#f4e4cc', pata: '#2a2f3b'}); for (const q of [-1, 1]) PR.silla(K, {x: x + q * .65, z, ry: -q * PI / 2, color: '#2a2f3b', asiento: CAFE.turquesa});
    const L = new M.THREE.PointLight('#ffd9a0', 6, 4.5); L.position.set(x, 2.3, z + .5); M.S.add(L);
    const y = await TU(M, {x: x - .65, y: ySentado(.48), z, ry: PI / 2 - (v === 'gratis' ? .9 : .6), expr: v === 'gratis' ? 'feliz' : 'neutra', tramos: [[0, 'sit']]});
    const c = await COREY(M, {x: x + .65, y: ySentado(.48), z, ry: -PI / 2 + (v === 'corey' ? .9 : .6), expr: v === 'corey' ? 'shock' : 'preocupada', tramos: [[0, 'sit']]});
    C.vasoCafe(K, {x: x - .26, y: .785, z: z - .25}); C.vasoCafe(K, {x: x + .28, y: .785, z: z - .22});
    const sv = C.servilleta(K, {x, y: .785, z: z + .1, w: .36, h: .36, filas: [['LATTE', '$2.00'], ['COFFEE+CUP', '−$1.05'], ['CARD', '−$0.17'], ['YOU KEEP', '$0.78']], n: v === 'dibuja' ? 0 : 4});
    if (v === 'dibuja') { K.tick(t => sv.renglones(Math.min(4, Math.max(0, (t - .2) / Math.max(.4, ev(p, 0, 3) / 4))))); return va(M, p, [x, 1.75, z + .65], [x, 1.5, z + .45], [x, .78, z + .1], [x, .78, z + .1], {fov: 30}) }
    if (v === 'corey') { for (const l of [-1, 1]) { const m = K.sp(.07, '#f7c9a4', x + .65 - .05, 1.42, z + l * .24, {s: [.8, 1.2, .6]}); K.tick(t => { m.position.z = z + l * (.24 + Math.sin(t * 8) * .008) }) } return va(M, p, [x - .4, 1.65, z + 2.3], [x - .05, 1.55, z + 1.9], [x + .62, 1.15, z], [x + .62, 1.18, z], {fov: 30}) }
    if (v === 'gratis') return va(M, p, [x + .3, 1.65, z + 2.3], [x, 1.55, z + 1.9], [x - .62, 1.15, z], [x - .62, 1.18, z], {fov: 30});
    if (v === 'arriba') return va(M, p, [x + .1, 3.3, z + 1.3], [x, 2.9, z + 1.0], [x, .8, z], [x, .8, z], {fov: 34});
    return va(M, p, [x - .15, 2.2, z + 3.8], [x + .1, 2.0, z + 3.2], [x, 1.05, z], [x, 1.05, z], {fov: 32}) },
  // a la mañana siguiente COREY arranca el cartel. p.v: 'arranca' (se despega en p.ev[0]) | 'vidriera' (el vidrio limpio)
  async e5b_arranca(M, p) { const s = await setDosLocales(M, {estacion: 'invierno', hora: 'manana', poster: true}), K = kit(M), pt = s.russ.poster, px = s.marcas.ventanaRuss[0], t0 = ev(p, 0, .35);
    const c = await COREY(M, {x: px + 1.45, y: Y, z: 19.3, ry: -.4, expr: 'feliz', tramos: [[0, 'idle'], [.05, 'interact-right'], [t0 + .5, 'idle']]});
    suma(c, t => { c.rotation.y = lerp(-.4, PI - .35, ease(u01(t, t0 + .6, t0 + 1.2))) });
    const y0 = pt.position.y; K.tick(t => { const u = ease(u01(t, t0, t0 + .45)); pt.position.y = y0 - u * 1.0; pt.rotation.z = u * .9; pt.scale.setScalar(1 - u * .75); pt.visible = u < .99 });
    return va(M, p, [px - 1.1, 2.1, 14.6], [px - .5, 2.0, 15.4], [px + .35, 1.65, 20], [px + .35, 1.65, 20], {fov: 34}) },
};

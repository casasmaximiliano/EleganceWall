// EP05 (coffee shop, Pittsburgh) · secciones 0–3 (COLD OPEN, THE PREMISE, LEVEL 1 · THE NAPKIN, LEVEL 2 · THE SINK). Tomas e5a_*.
// Cada toma: async (M, p) => ({dur, camara(t)}); la cámara se mueve según t / p.dur. Determinista. Elenco, sets y cámaras: ep05_comun.js.
import {kit, P, rnd, T, PR, luz, ySentado, setCafe, setCocina, setRuss, setTuLocal, setDosLocales, cargarFuentes, texCartel, cara, caras, u01, D, ease, lerp,
  TU, RUSS, COREY, DOT, RAY, CLIENTE, va, pop, cae, suma, lleva, pila, estudio, CAFE,
  llavero, delantalColgado, delantalDoblado, campanita, jarroNombre, pizarra, servilleta, lataBilletes, canilla, sobre, carpeta, vasoCafe, bebe, cochecito, maquinaTu, maquinaChica, pileta, celuRoto} from './ep05_comun.js';
import {cafetera, molinillo, mostrador, heladeraVidrio, vitrinaPasteles} from '../lib/sets_comida.js';

const PI = Math.PI;
// ---------------------------------------------------------------- utilidades
const mira = (a, b) => Math.atan2(b[0] - a[0], b[1] - a[1]);
// camina en línea recta de a=[x,z] a b=[x,z] entre t0 y t1 y queda mirando ry (usar tramos [[0,'walk'],[t1,'idle']])
function camina(o, a, b, t0, t1, ry) { const r = mira(a, b); suma(o, t => { const u = u01(t, t0, t1); o.position.x = lerp(a[0], b[0], u); o.position.z = lerp(a[1], b[1], u); o.rotation.y = u < 1 ? r : (ry ?? r) }) }
const andar = t1 => [[0, 'walk'], [t1, 'idle']];
// boca que habla
function habla(M, o, base = 'neutra', desde = 0, hasta = 99) { const f = caras(M, o, [base, 'hablando']); kit(M).tick(t => f(t > desde && t < hasta && Math.floor(t * 7.5) % 2 ? 'hablando' : base)) }
// cambia de expresión en t0
function cambia(M, o, a, b, t0) { const f = caras(M, o, [a, b]); kit(M).tick(t => f(t < t0 ? a : b)) }
// mano de inserto (manga + mano cúbica); apunta hacia -x local
function mano(K, {x = 0, y = 0, z = 0, ry = 0, rz = 0, s = 1, manga = CAFE.russ, piel = '#e8ad88', parent} = {}) { const g = K.grupo(x, y, z, {ry, rz, s, ...(parent ? {parent} : {})}), p = {parent: g};
  K.rb(.62, .17, .19, manga, .42, 0, 0, {...p, rad: .05}); K.rb(.05, .19, .21, '#ffffff', .12, 0, 0, {...p, rad: .012}); K.rb(.2, .12, .18, piel, 0, 0, 0, {...p, rad: .045}); K.rb(.09, .055, .15, piel, -.12, -.025, 0, {...p, rad: .022}); K.rb(.09, .05, .05, piel, -.06, .065, .07, {...p, rad: .02}); return g }
// tarjeta colgante con texto (precio, etiqueta)
const tarjeta = (K, s, o = {}) => rotulo(K, s, o.w ?? .6, o.h ?? .3, {fondo: '#ffffff', ...o});
// flota: sube y baja suave
const flota = (K, o, a = .03, f = 3, fase = 0) => { const y0 = o.position.y; K.tick(t => { o.position.y = y0 + Math.sin(t * f + fase) * a }); return o };
// cartel plano con texto (mira a +z)
function rotulo(K, lineas, w, h, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, rx: o.rx, parent: o.parent}); K.rb(w, h, .04, o.fondo ?? '#fff8ec', 0, 0, 0, {parent: g, rad: .02}); K.panel(w * .94, h * .88, texCartel(K, [].concat(lineas).map(t => ({t, col: o.col ?? P.tinta})), {w: 1000, h: Math.round(1000 * h * .88 / (w * .94)), margen: .92}), 0, 0, .022, {parent: g, alpha: true, ei: o.ei ?? .35}); return g }
// elenco del trío en el café de Russ, delante del mostrador
async function trio(M, {tu = 'shock', russ = 'neutra', corey = 'neutra', conBebe = false, z = .5} = {}) {
  const r = await RUSS(M, {x: -2.55, y: 0, z, ry: .35, expr: russ}), y = await TU(M, {x: -1.25, y: 0, z: z + .15, ry: 0, expr: tu}), c = await COREY(M, {x: .05, y: 0, z, ry: -.35, expr: corey, bebe: conBebe}); return {r, y, c} }
// servilleta en primer plano con un lápiz que escribe del renglón n0 al n1
function lapiz(K, sv, n0, n1, dur) { const g = K.grupo(0, .78, 0); K.cy(.012, .22, '#ffc93c', 0, .11, 0, {parent: g}); K.co(.013, .035, '#d9b98a', 0, -.015, 0, {parent: g, rx: PI}); K.cy(.013, .03, P.rosa, 0, .235, 0, {parent: g}); g.rotation.set(.5, 0, -.45);
  K.tick(t => { const u = u01(t, .1, dur * .8), n = lerp(n0, n1, u); sv.renglones(n); const i = Math.min(Math.floor(n), 8), f = n - Math.floor(n); g.position.set(.05 - .19 + (f || (u < 1 ? 0 : 1)) * .36, .778, .1 - .2 + i * .046) }) }
const coronas = (K, x, y, z, n, col = P.dorado) => { const r = rnd(n * 7); for (let i = 0; i < n; i++) K.cy(.035, .012, K.mat(col, {m: .5, r: .35}), x + (r() - .5) * .12, y + i * .012, z + (r() - .5) * .08, {seg: 18}) };

// ---------------------------------------------------------------- COLD OPEN
const T0 = {
  // reloj de pared del café de Russ a las 6:02, zoom rápido; p.v: 'zoom'
  async e5a_reloj(M, p) { await setRuss(M, {reloj: [6, 2], hora: 'manana'}); M.S.traverse(o => { if (Math.abs(o.position.x + 3.6) < .01 && Math.abs(o.position.y - 3.8) < .01) o.children.forEach(c => { if (c.isMesh) c.visible = false }) }); return va(M, p, [-2.6, 2.3, .6], [-4.1, 2.85, -1.7], [-4.0, 2.6, -3.4], [-4.3, 2.9, -3.4], {fov: 34, sacude: t => t < .25 ? .03 : .003}) },
  // las llaves. p.v: 'descuelga' (la mano de RUSS saca TU llavero del gancho) | 'entrega' (cae en la mano de COREY)
  async e5a_llaves(M, p) { const v = p.v ?? 'descuelga', K = kit(M), d = D(p);
    if (v === 'descuelga') { const h = await setRuss(M, {llavero: false}); const g = K.grupo(-3.5, 1.92, -3.17); llavero(K, {parent: g, s: 1.6}); const m = mano(K, {x: -2.6, y: 1.92, z: -3.12, s: .8});
      K.tick(t => { const u = ease(u01(t, 0, d * .42)), w = ease(u01(t, d * .5, d)); m.position.set(lerp(-2.7, -3.37, u) + w * .75, 1.93 + w * .06, -3.1 + w * .2); g.position.set(-3.5 + w * .75, 1.92 + w * .06 - Math.sin(t * 9) * .004, -3.17 + w * .2); g.rotation.z = Math.sin(t * 14) * .25 * w });
      return va(M, p, [-3.0, 2.0, -1.2], [-2.75, 1.95, -1.35], [-3.35, 1.83, -3.2], [-3.0, 1.83, -3.1], {fov: 34}) }
    estudio(M, {fondo: '#f2b98a', mesa: '#8a5a3a'}); const dada = mano(K, {x: .45, y: 1.02, z: 0, ry: PI, rz: .08, manga: '#6f9455', s: 1.25}); const da = mano(K, {x: -.35, y: 1.6, z: 0, s: 1.25});
    const g = K.grupo(-.45, 1.55, .05); llavero(K, {parent: g, s: 2}); const t1 = d * .45;
    K.tick(t => { const u = u01(t, .05, t1), c = ease(u01(t, t1, t1 + .3)); da.position.set(lerp(-.9, -.22, ease(u)), 1.55, 0); g.position.set(lerp(-1.02, .3, ease(u01(t, .05, t1 + .25))), lerp(1.5, 1.34, c), .05); g.rotation.z = Math.sin(t * 12) * .2 * (1 - c * .8); dada.position.y = 1.02 - Math.sin(u01(t, t1 + .2, t1 + .55) * PI) * .07 });
    return va(M, p, [.15, 1.55, 2.9], [.08, 1.4, 2.35], [0, 1.24, 0], [.05, 1.18, 0], {fov: 34}) },
  // el trío delante de la barra: RUSS, TÚ en el medio con el delantal, COREY. p.v: 'abre' (grúa rápida) | 'senala' (RUSS te señala) | 'tu' (tu cara)
  async e5a_trio(M, p) { const v = p.v ?? 'abre', K = kit(M); await setRuss(M, {llavero: false, hora: 'manana'}); const {r, y, c} = await trio(M, {tu: 'shock', russ: v === 'senala' ? 'feliz' : 'neutra', corey: 'feliz'});
    const g = llavero(K, {x: .3, y: 1.0, z: .9, s: 1.5}); lleva(M, c, 'left', g, [0, .02, .1]);
    if (v === 'senala') { const rr = await RUSS(M, {x: -2.3, y: 0, z: .9, ry: 1.0, expr: 'feliz', tramos: [[0, 'interact-right']]}); r.visible = false; habla(M, rr, 'feliz');
      return va(M, p, [0, 1.85, 5.6], [-.8, 1.7, 4.6], [-1.4, 1.05, .6], [-1.55, 1.1, .7], {fov: 32}) }
    if (v === 'tu') { cambia(M, y, 'neutra', 'shock', D(p) * .35); return va(M, p, [-1.0, 1.5, 3.0], [-1.2, 1.38, 2.2], [-1.25, 1.1, .65], [-1.25, 1.12, .65], {fov: 30}) }
    return va(M, p, [-3.8, 3.0, 5.6], [-.9, 1.8, 4.6], [-1.6, 1.4, -.2], [-1.25, 1.0, .4], {fov: 34}) },
  // COREY mira la máquina de espresso como si fuera una nave: luces que titilan y vapor
  async e5a_nave(M, p) { const K = kit(M); estudio(M, {fondo: '#2b2f55', preset: 'interiorNoche', brillo: 1.3}); maquinaTu(K, {x: .45, y: .75, z: -.2, s: 1.35, color: P.rojo});
    const c = await COREY(M, {x: -.7, y: .75, z: .1, ry: .75, h: 1.05, expr: 'wow'}); const calida = new M.THREE.PointLight('#ffd9b0', 3.4, 4, 1.4); calida.position.set(-.1, 1.7, 1.5); M.S.add(calida); const luces = []; for (let i = 0; i < 14; i++) luces.push(K.sp(.02, K.mat(['#58f08a', '#ffd66b', '#7fd4ff', '#ff6b5e'][i % 4], {e: ['#35d96c', '#ffb21c', '#3fb6ff', '#ff4b3e'][i % 4], ei: 2}), -.02 + i * .072, 1.63 + Math.sin(i) * .03, .26, {seg: 8, cast: false}));
    K.tick(t => luces.forEach((l, i) => { l.visible = (Math.floor(t * 8) + i * 3) % 4 > 0 }));
    return va(M, p, [1.3, 1.65, 3.4], [-.1, 1.6, 2.7], [0, 1.25, 0], [-.15, 1.3, 0], {fov: 34}) },
  // el sueldo en la cara: cartel por hora que cae. p.v: 'hoy' ($15, nuevo) | 'ayer' ($17 de ayer, se tacha)
  async e5a_sueldo(M, p) { const v = p.v ?? 'hoy', K = kit(M); estudio(M, {fondo: v === 'hoy' ? '#f5a596' : '#8fd9c2'}); const y = await TU(M, {x: -.5, y: .75, z: .1, ry: .2, h: 1.0, expr: v === 'hoy' ? 'shock' : 'feliz'});
    const g = tarjeta(K, v === 'hoy' ? '$15 / HOUR' : '$17 / HOUR', {x: .55, y: 1.42, z: .2, w: .95, h: .42, col: v === 'hoy' ? '#d8323f' : '#1f7a4c', ry: -.15}); for (const s of [-1, 1]) K.cy(.008, 1.2, P.tinta, s * .38, .8, -.03, {parent: g}); cae(K, g, .03, 1.0, .55);
    if (v === 'ayer') { const hoja = tarjeta(K, 'YESTERDAY', {x: .55, y: 1.02, z: .35, w: .55, h: .16, fondo: '#ffe98a', ry: -.15}); pop(K, hoja, .2); cambia(M, y, 'feliz', 'triste', D(p) * .65) }
    return va(M, p, [.35, 1.65, 3.5], [.1, 1.5, 2.85], [0, 1.2, 0], [0, 1.22, 0], {fov: 32}) },
  // TÚ cuelga el delantal en el gancho (se ve el delantal subir y quedar colgado)
  async e5a_cuelga(M, p) { const K = kit(M); await setRuss(M, {llavero: false, hora: 'manana'}); const y = await TU(M, {x: -2.65, y: .15, z: -2.75, ry: -1.9, look: 'sinDelantal', expr: 'triste', tramos: [[0, 'interact-left']]});
    const del = delantalColgado(K, {x: -3.5, y: 1.93, z: -3.25, s: .95}); K.tick(t => { const u = ease(u01(t, 0, D(p) * .6)); del.position.set(lerp(-3.0, -3.5, u), lerp(1.5, 1.93, u), lerp(-2.7, -3.25, u)); del.rotation.z = u >= 1 ? Math.sin((t - D(p) * .6) * 9) * .09 * Math.exp(-(t - D(p) * .6) * 3) : 0 });
    return va(M, p, [-3.5, 2.5, -.2], [-3.3, 2.2, -.9], [-3.2, 1.5, -3.1], [-3.25, 1.55, -3.1], {fov: 38}) },
  // la cámara cruza la calle detrás de TÚ hasta la vidriera de teléfonos rotos con el cartel de alquiler
  async e5a_cruza(M, p) { const d = D(p), h = await setDosLocales(M, {tuEtapa: 'alquiler'}); const y = await TU(M, {x: .9, y: .15, z: 8, look: 'sinDelantal', expr: 'neutra', tramos: andar(d * .85)}); camina(y, [1.8, 9.5], [-.6, 2.4], 0, d * .85, PI);
    return va(M, p, [3.0, 3.4, 17], [-.2, 2.1, 7.6], [0, 1.4, 4], [-1.1, 1.9, -.4], {fov: 34}) },
  // montaje de apertura. p.v: 'persiana' (sube) | 'toldo' (baja el turquesa) | 'frente' (los dos locales enfrentados) | 'pasos' (veinte pisadas de puerta a puerta)
  async e5a_montaje(M, p) { const v = p.v ?? 'persiana', d = D(p), K = kit(M);
    const h = await setDosLocales(M, {persiana: v === 'persiana' ? 1 : 0, toldo: v === 'toldo' ? 0 : 1, rotulos: true, hora: v === 'frente' ? 'manana' : undefined});
    if (v === 'persiana') { await TU(M, {...h.marcas.puertaTu, expr: 'canchera', tramos: [[0, 'emote-yes']]}); K.tick(t => h.tu.persiana(1 - ease(u01(t, .05, d * .8)))); return va(M, p, [1.4, 1.7, 8.6], [.6, 2.1, 7.0], [0, 1.9, -.4], [0, 2.3, -.4], {fov: 34}) }
    if (v === 'toldo') { K.tick(t => h.tu.toldo(E(u01(t, .05, d * .7)))); return va(M, p, [-2.6, 2.0, 7.4], [-1.4, 2.8, 6.4], [0, 3.4, -.3], [0, 3.5, -.3], {fov: 36}) }
    if (v === 'frente') { await TU(M, {...h.marcas.veredaTu, expr: 'canchera'}); await RUSS(M, {...h.marcas.veredaRuss, expr: 'preocupada'}); return va(M, p, [34, 12, 10], [23, 7.5, 10.5], [0, 2, 10], [0, 1.6, 10], {fov: 34}) }
    const n = 20; for (let i = 0; i < n; i++) { const z = lerp(1.6, 19, i / (n - 1)), g = K.grupo((i % 2 ? .35 : -.35) + .4, .19, z); K.rb(.42, .03, .7, K.mat('#ffd23c', {e: '#ffb21c', ei: .8}), 0, 0, 0, {parent: g, rad: .012}); pop(K, g, .05 + i * d * .7 / n, .2) }
    await TU(M, {x: .5, y: .15, z: 1.0, ry: 0, expr: 'canchera'}); await RUSS(M, {...h.marcas.veredaRuss, x: .4, z: 19.6, expr: 'neutra'});
    return va(M, p, [13, 17, -3], [9, 20, 4], [.4, 0, 8], [.4, 0, 11], {fov: 34}) },
  // destellos de los tres costos. p.v: 'pileta' | 'maquina' (echa humo) | 'impuestos' (cae el sobre) | 'sink' (la pileta grande, gotea)
  async e5a_destello(M, p) { const v = p.v ?? 'pileta', K = kit(M), d = D(p);
    estudio(M, {fondo: {pileta: '#3d6fa8', maquina: '#7a3f4f', impuestos: '#3f7a5c', sink: '#2b4f80'}[v]});
    if (v === 'pileta') { const g = pileta(K, 'triple', {x: 0, y: .75, z: 0, s: .85}); pop(K, g, 0, .25) }
    if (v === 'maquina') { const m = maquinaTu(K, {x: 0, y: .75, z: 0, s: 1.15}); m.averia(.12) }
    if (v === 'impuestos') { const g = sobre(K, {x: 0, y: .76, z: .25, texto: 'TAXES'}); g.scale.setScalar(2.2); g.rotation.y = -.15; cae(K, g, 0, 1.3, .45); for (let i = 0; i < 3; i++) { const q = sobre(K, {x: -.9 + i * .9, y: .76, z: -.5 - (i % 2) * .2, texto: ['IRS', 'PA', 'CITY'][i]}); q.scale.setScalar(1.3); cae(K, q, .12 + i * .1, 1.5, .5) } return va(M, p, [.2, 2.9, 2.4], [0, 2.45, 2.0], [0, .75, 0], [0, .76, .05], {fov: 36, sacude: t => t > .2 && t < .4 ? .02 : 0}) }
    if (v === 'sink') { const g = pileta(K, 'mano', {x: -.05, y: .75, z: 0, s: 1.15}); const c = canilla(K, {x: -.05, y: 1.55, z: -.1}); c.gota(.05, -.6); return va(M, p, [1.2, 2.2, 3.2], [.35, 1.9, 2.2], [0, 1.74, 0], [0, 1.8, 0], {fov: 34}) }
    const my = v === 'pileta' ? 1.38 : 1.2; return va(M, p, [-.8, 2.0, 3.4], [-.1, 1.85, 2.6], [0, my, 0], [0, my, 0], {fov: 34, sacude: t => v === 'maquina' && t > .15 && t < .6 ? .025 : 0}) },
  // un año en tres destellos. p.v: 'verano' | 'otono' | 'invierno' (tu local en la calle en cada estación)
  async e5a_anio(M, p) { const v = p.v ?? 'verano', h = await setDosLocales(M, {estacion: v, mesas: v !== 'invierno'});
    await TU(M, {...h.marcas.veredaTu, x: -.3, expr: {verano: 'canchera', otono: 'feliz', invierno: 'cansada'}[v], tramos: [[0, v === 'invierno' ? 'idle' : 'emote-yes']]});
    if (v === 'verano') for (let i = 0; i < 3; i++) await CLIENTE(M, i + 2, {...h.colaTu(3)[i]});
    const A = {verano: [[5, 2.6, 11], [2.4, 2.2, 9]], otono: [[-4.6, 2.3, 9.5], [-2, 2.2, 9]], invierno: [[1.2, 3.4, 12], [.6, 2.4, 9]]}[v];
    return va(M, p, A[0], A[1], [0, 2.3, -.3], [0, 2.1, -.3], {fov: 34}) },
  // un año después, 6:02: RUSS empuja tu puerta con el llavero viejo en la mano. p.v: 'entra' | 'llaves' (primer plano del llavero)
  async e5a_vuelve(M, p) { const v = p.v ?? 'entra', d = D(p), K = kit(M); const h = await setTuLocal(M, {reloj: [6, 2], hora: 'manana', mesas: false});
    const r = await RUSS(M, {x: 4.3, y: 0, z: 1.8, delantal: false, expr: 'neutra', tramos: v === 'entra' ? andar(d * .75) : [[0, 'idle']]});
    const g = llavero(K, {x: 4.3, y: 1, z: 1.8, s: 2}); lleva(M, r, 'left', g, [-.02, .02, .12]);
    if (v === 'llaves') { r.position.set(1.6, 0, 1.4); r.rotation.y = -.6; const q = llavero(K, {x: 1.55, y: 1.0, z: 2.15, s: 3}); g.parent.remove(g); K.tick(t => { q.rotation.z = Math.sin(t * 7) * .22 }); return va(M, p, [.1, 1.45, 4.6], [.7, 1.15, 3.7], [1.55, .95, 1.7], [1.55, .85, 1.9], {fov: 32}) }
    camina(r, [4.6, 1.8], [1.9, 1.5], 0, d * .75, -.9); h.piezas.campana.sonar(.15); await TU(M, {...h.marcas.barista, expr: 'shock'});
    return va(M, p, [-1.6, 2.0, 5.6], [-.6, 1.85, 4.8], [1.8, 1.2, .4], [1.3, 1.2, .2], {fov: 40}) },
};
const E = u => u <= 0 ? 0 : 1 + 2.7 * Math.pow(u - 1, 3) + 1.7 * Math.pow(u - 1, 2);

// ---------------------------------------------------------------- THE PREMISE
const T1 = {
  // flashback cálido en el café de Russ. p.v: 'tazas' (TÚ sirve tres tazas a la vez) | 'abre' (abrís la puerta) | 'granos' (pedís el café) | 'avena' (quién toma avena) | 'finge' (quién finge)
  async e5a_antes(M, p) { const v = p.v ?? 'tazas', K = kit(M), d = D(p);
    if (v === 'tazas') { await setCafe(M); const y = await TU(M, {x: -.9, y: .15, z: -2.2, expr: 'canchera', tramos: [[0, 'interact-right'], [.9, 'interact-left'], [1.8, 'interact-right']]});
      for (let i = 0; i < 3; i++) { const g = K.grupo(-1.55 + i * .65, 1.6, -1.35); vasoCafe(K, {parent: g, nombre: ['DOT', 'SAM', 'MIA'][i], s: 1.4}); flota(K, g, .09, 6, i * 2.1); pop(K, g, .15 + i * .2) }
      return va(M, p, [1.0, 2.2, 3.4], [-.2, 1.85, 2.0], [-.9, 1.4, -1.8], [-.9, 1.45, -1.8], {fov: 34}) }
    if (v === 'abre') { await setRuss(M, {reloj: [6, 0], hora: 'manana', llavero: false}); const y = await TU(M, {x: 4.6, y: 0, z: 1.8, ry: -1.0, expr: 'feliz', tramos: [[0, 'interact-left']]});
      const c = K.grupo(5.0, 1.55, 1.8, {ry: -PI / 2}); const f = tarjeta(K, 'CLOSED', {parent: c, w: .7, h: .3, col: '#d8323f'}), a = tarjeta(K, 'OPEN', {parent: c, w: .7, h: .3, col: '#1f7a4c'}); K.tick(t => { const u = u01(t, d * .3, d * .55); c.scale.x = Math.abs(Math.cos(u * PI)) || .01; f.visible = u < .5; a.visible = u >= .5 });
      const g = llavero(K, {x: 4, y: 1, z: 2, s: 1.8}); lleva(M, y, 'left', g, [0, .02, .08]);
      return va(M, p, [1.4, 1.9, 3.7], [2.3, 1.75, 3.1], [4.7, 1.2, 1.7], [4.75, 1.25, 1.7], {fov: 34}) }
    if (v === 'granos') { estudio(M, {fondo: '#d98a6b', mesa: '#8a5a3a'}); for (let i = 0; i < 3; i++) { const x = -.2 + i * .55, g = K.grupo(x, .75, -.15); K.rb(.44, .55, .3, ['#c9a36b', '#b98d55', '#c9a36b'][i], 0, .28, 0, {parent: g, rad: .12}); rotulo(K, ['COLOMBIA', 'ETHIOPIA', 'HOUSE'][i], .34, .13, {parent: g, y: .28, z: .17}); cae(K, g, .05 + i * .22, 1.4, .5) }
      for (let i = 0; i < 40; i++) { const r = rnd(i + 3); K.sp(.022, '#5a3420', -.2 + r() * 1.5, .765, .25 + r() * .35, {s: [1, .6, .7], seg: 7}) }
      await TU(M, {x: -.85, y: .75, z: .2, ry: .5, h: 1.0, expr: 'feliz', tramos: [[0, 'interact-right']]});
      return va(M, p, [-.6, 1.9, 3.5], [.2, 1.7, 2.9], [0, 1.15, 0], [.1, 1.1, 0], {fov: 34}) }
    if (v === 'avena') { estudio(M, {fondo: '#f0d9a8'}); const c = K.grupo(-.25, .75, 0); K.rb(.3, .55, .22, '#e9dcc0', 0, .28, 0, {parent: c, rad: .02}); K.rb(.3, .12, .22, '#e9dcc0', 0, .6, 0, {parent: c, rad: .05}); rotulo(K, 'OAT', .26, .18, {parent: c, y: .32, z: .125, fondo: '#2f6b57', col: '#ffffff'});
      const taza = vasoCafe(K, {x: .35, y: .75, z: .15, nombre: 'MIA', s: 1.6}); const j = K.grupo(-.25, 1.45, .05, {rz: 0}); K.cy(.025, .3, '#fff6e6', .28, -.1, .05, {parent: j}); K.tick(t => { const u = u01(t, .2, d * .6); c.rotation.z = -ease(u) * .75; c.position.x = -.38; j.visible = u > .8 });
      return va(M, p, [.9, 1.9, 2.5], [.25, 1.75, 2.0], [.05, 1.12, 0], [.1, 1.12, 0], {fov: 34}) }
    await setCafe(M); const c = await CLIENTE(M, 5, {x: .15, y: 0, z: -.1, ry: -.45, expr: 'preocupada'}); const y = await TU(M, {x: -1.55, y: .15, z: -2.2, expr: 'canchera'}); y.position.x = -1.35;
    const t = vasoCafe(K, {x: -.6, y: 1.0, z: -1.05, nombre: 'OAT?'}); t.scale.setScalar(1.8); pop(K, t, .1); cambia(M, c, 'preocupada', 'ojosCerrados', d * .55);
    return va(M, p, [1.2, 1.9, 3.2], [.6, 1.7, 2.6], [-.55, 1.1, -.7], [-.5, 1.1, -.6], {fov: 34}) },
  // fila hasta la puerta en el café de Russ (un día normal)
  async e5a_fila(M, p) { const d = D(p); await setRuss(M, {hora: 'manana'}); await TU(M, {x: -.6, y: .15, z: -2.3, expr: 'canchera', tramos: [[0, 'interact-right']]});
    const L = [[-.5, -.45], [-.45, .3], [.05, 1.0], [.75, 1.55], [1.55, 1.95], [2.35, 2.25], [3.2, 2.35], [4.05, 2.2], [4.8, 1.9]];
    for (let i = 0; i < L.length; i++) { const [x, z] = L[i], a = L[i - 1] ?? [-.6, -1.4]; await CLIENTE(M, i + 1, {x, y: 0, z, ry: mira([x, z], a), expr: ['feliz', 'neutra', 'dormida', 'feliz', 'canchera'][i % 5], tramos: [[0, i % 4 === 1 ? 'emote-yes' : 'idle']]}) }
    return va(M, p, [-3.8, 3.4, 5.6], [-.8, 3.0, 6.4], [.3, .9, .3], [1.6, .9, .6], {fov: 36}) },
  // DOT, cartera jubilada: deja monedas exactas sin mirar. p.v: 'cara' | 'monedas' | 'taza'
  async e5a_dot(M, p) { const v = p.v ?? 'cara', K = kit(M), d = D(p);
    if (v === 'monedas') { estudio(M, {fondo: '#d98a6b', mesa: '#e9ddc9'}); const m = mano(K, {x: .2, y: 1.05, z: .15, rz: -.25, manga: '#3f5c92', piel: '#a86f50', s: 1.1});
      const cs = [[-.25, .15, .06], [-.05, .2, .06], [.12, .1, .045], [-.14, .34, .045], [.04, .36, .035]].map(([x, z, r], i) => { const c = K.cy(r, .016, K.mat(i > 2 ? '#d9a06a' : P.dorado, {m: .6, r: .3}), x, .762, z, {seg: 24}); cae(K, c, .1 + i * d * .12, .35, .35); return c });
      K.tick(t => { const u = u01(t, 0, d * .65); m.position.set(lerp(-.05, .25, u), 1.02 + Math.abs(Math.sin(u * PI * 5)) * .06, .2) }); tarjeta(K, 'EXACT CHANGE', {x: -.55, y: .92, z: -.05, w: .42, h: .15, ry: .25});
      return va(M, p, [.2, 1.9, 1.8], [-.05, 1.6, 1.45], [0, .82, .15], [0, .8, .18], {fov: 32}) }
    await setCafe(M); const y = await TU(M, {x: -1.3, y: .15, z: -2.2, expr: 'feliz', tramos: v === 'taza' ? [[0, 'interact-right']] : [[0, 'idle']]});
    const dt = await DOT(M, {x: -.25, y: 0, z: v === 'cara' ? .1 : -.5, ry: v === 'cara' ? .35 : PI + .5, expr: v === 'cara' ? 'canchera' : 'feliz', tramos: [[0, v === 'cara' ? 'emote-yes' : 'idle']]});
    if (v === 'taza') { dt.position.set(1.25, 0, -.45); dt.rotation.y = -1.7; const c = vasoCafe(K, {x: -1.3, y: 1.02, z: -1.2, nombre: 'DOT'}); c.scale.setScalar(1.3); K.tick(t => { const u = ease(u01(t, .15, d * .65)); c.position.x = lerp(-1.4, -.35, u) }); tarjeta(K, '...already made', {x: -1.3, y: 2.25, z: -2.0, w: .9, h: .24}); return va(M, p, [1.8, 2.0, 1.8], [1.0, 1.85, 1.3], [-.7, 1.25, -1.4], [-.6, 1.2, -1.3], {fov: 34}) }
    return va(M, p, [1.0, 1.6, 3.0], [.4, 1.4, 2.3], [-.35, 1.0, -.1], [-.3, 1.05, 0], {fov: 30}) },
  // RUSS no es un villano. p.v: 'cara' | 'cardio' (el discurso del cardiólogo) | 'anteojos' (se los saca)
  async e5a_russ(M, p) { const v = p.v ?? 'cara', K = kit(M), d = D(p);
    if (v === 'cardio') { estudio(M, {fondo: '#cfe6f2', preset: 'interiorFrio'}); const r = await RUSS(M, {x: -.62, y: .75, z: .15, ry: .35, h: 1.05, delantal: false, expr: 'preocupada', tramos: [[0, 'idle']]});
      const g = K.grupo(.45, 1.35, -.1, {ry: -.2}); K.rb(1.05, .7, .08, '#20263a', 0, 0, 0, {parent: g, rad: .04}); const cv = document.createElement('canvas'); cv.width = 400; cv.height = 260; const c = cv.getContext('2d'), tx = new M.THREE.CanvasTexture(cv); tx.colorSpace = M.THREE.SRGBColorSpace; K.panel(.95, .62, tx, 0, 0, .045, {parent: g, ei: .9});
      K.tick(t => { c.fillStyle = '#0f1a24'; c.fillRect(0, 0, 400, 260); c.strokeStyle = '#4df08a'; c.lineWidth = 7; c.beginPath(); for (let x = 0; x <= 400; x += 4) { const f = ((x / 150 - t * 1.4) % 1 + 1) % 1, y = f < .06 ? -80 : f < .12 ? 50 : f < .16 ? -20 : 0; x ? c.lineTo(x, 130 + y) : c.moveTo(x, 130 + y) } c.stroke(); tx.needsUpdate = true });
      K.cy(.09, .22, '#e8a13a', .2, .86, .35); K.cy(.095, .06, '#ffffff', .2, 1.0, .35); tarjeta(K, 'SLOW DOWN.', {x: .72, y: .88, z: .3, w: .55, h: .2, col: '#d8323f', ry: -.2});
      return va(M, p, [.6, 1.8, 3.2], [.15, 1.6, 2.7], [0, 1.18, 0], [.05, 1.18, 0], {fov: 32}) }
    await setRuss(M); const r = await RUSS(M, {x: -1.2, y: 0, z: .4, ry: .15, expr: v === 'anteojos' ? 'cansada' : 'feliz', tramos: v === 'anteojos' ? [[0, 'idle'], [d * .2, 'interact-right']] : [[0, 'idle']]});
    if (v === 'anteojos') { const an = K.grupo(0, 0, 0); for (const s of [-1, 1]) K.to(.05, .008, P.tinta, s * .075, 0, 0, {parent: an}); K.bx(.06, .009, .009, P.tinta, 0, .01, 0, {parent: an}); lleva(M, r, 'right', an, [0, 0, .12]); an.visible = false; const cf = d * .4; K.tick(t => { r.userData.anteojos.visible = t < cf; an.visible = t >= cf });
      return va(M, p, [-.4, 1.55, 3.2], [-.95, 1.4, 2.4], [-1.2, 1.12, .4], [-1.2, 1.15, .4], {fov: 30}) }
    return va(M, p, [-2.4, 1.7, 3.3], [-1.6, 1.55, 2.7], [-1.2, 1.1, .4], [-1.2, 1.15, .4], {fov: 30}) },
  // COREY y el bebé. p.v: 'entra' (entra con el cochecito) | 'bebe' (primer plano del bebé) | 'sinTrabajo' (COREY con los bolsillos vacíos) | 'seis' (6 semanas)
  async e5a_corey(M, p) { const v = p.v ?? 'entra', K = kit(M), d = D(p); await setRuss(M, {hora: 'manana'});
    if (v === 'sinTrabajo') { const c = await COREY(M, {x: -1.1, y: 0, z: .5, ry: .2, expr: 'triste', tramos: [[0, 'emote-no']]}); const cur = carpeta(K, {x: 0, y: .9, z: 1, color: '#c9a36b'}); cur.scale.setScalar(.8); lleva(M, c, 'left', cur, [0, -.08, .1]); tarjeta(K, ['RÉSUMÉ', 'SENT: 41'], {x: -.2, y: 1.75, z: .4, w: .75, h: .42}); return va(M, p, [.6, 1.7, 3.8], [0, 1.6, 3.2], [-.75, 1.2, .5], [-.75, 1.25, .5], {fov: 32}) }
    if (v === 'seis') { const c = await COREY(M, {x: -1.1, y: 0, z: .5, ry: .25, bebe: true, expr: 'feliz'}); const t = tarjeta(K, '6 WEEKS OLD', {x: -.2, y: 1.35, z: .75, w: .7, h: .26, col: '#2b6fb0'}); pop(K, t, .2); return va(M, p, [.3, 1.35, 3.0], [-.3, 1.2, 2.4], [-.75, .98, .55], [-.75, .95, .55], {fov: 30}) }
    const co = cochecito(K, {x: 4.2, y: 0, z: 1.6, ry: PI}); const c = await COREY(M, {x: 4.9, y: 0, z: 1.6, ry: -PI / 2, expr: 'neutra', tramos: v === 'entra' ? andar(d * .8) : [[0, 'idle']]});
    if (v === 'bebe') { co.position.set(.2, 0, 1.3); co.rotation.y = -1.9; c.position.set(.85, 0, .8); c.rotation.y = -.5; return va(M, p, [-.9, 1.9, 2.9], [-.4, 1.45, 2.3], [.15, .75, 1.3], [.18, .72, 1.3], {fov: 30}) }
    const u0 = d * .8; camina(c, [5.0, 1.7], [1.4, 1.5], 0, u0, -PI / 2); K.tick(t => { const u = u01(t, 0, u0); co.position.set(lerp(4.3, .7, u), 0, lerp(1.7, 1.5, u)); co.ruedas(u * 14) });
    await RUSS(M, {x: -1.2, y: 0, z: .2, ry: 1.2, expr: 'feliz'});
    return va(M, p, [-1.6, 1.9, 5.4], [-.6, 1.6, 4.4], [1.4, .9, 1.3], [.7, .9, 1.2], {fov: 36}) },
  // habla RUSS. p.v: 'russ' | 'bebe' (señala al bebé) | 'seguro' (sin seguro médico) | 'dos' (no alcanza para dos sueldos) | 'vos' (te pregunta, por encima de tu hombro)
  async e5a_habla(M, p) { const v = p.v ?? 'russ', K = kit(M), d = D(p);
    if (v === 'seguro') { estudio(M, {fondo: '#b9c4d6', preset: 'interiorFrio'}); const g = K.grupo(0, 1.25, 0, {ry: -.1}); K.rb(1.2, .72, .04, '#eaf4ff', 0, 0, 0, {parent: g, rad: .08}); rotulo(K, 'HEALTH INSURANCE', 1.05, .16, {parent: g, y: .22, z: .03, fondo: '#2b6fb0', col: '#ffffff'}); rotulo(K, 'MEMBER: ______', 1.0, .14, {parent: g, y: -.05, z: .03});
      const s = tarjeta(K, 'NONE', {parent: g, x: .1, y: -.18, z: .1, w: .65, h: .26, col: '#d8323f'}); s.rotation.z = .15; pop(K, s, d * .35); bebe(K, {x: -.85, y: .98, z: .2, s: 1.2}); return va(M, p, [.7, 1.7, 3.0], [.15, 1.5, 2.4], [-.1, 1.18, 0], [-.05, 1.2, 0], {fov: 34}) }
    if (v === 'dos') { estudio(M, {fondo: '#f5a596'}); const a = tarjeta(K, 'MANAGER #1', {x: -.55, y: 1.3, z: 0, w: .8, h: .34}), b = tarjeta(K, 'MANAGER #2', {x: .55, y: 1.3, z: 0, w: .8, h: .34}); pila(K, -.55, .25, .14); pila(K, -.55, -.05, .1);
      const x = K.grupo(.55, 1.3, .08); for (const s of [-1, 1]) K.rb(.75, .07, .03, P.rojo, 0, 0, 0, {parent: x, rz: s * .42}); pop(K, x, d * .5); K.tick(t => { b.rotation.z = t > d * .5 ? -.1 : Math.sin(t * 5) * .04; a.rotation.z = -Math.sin(t * 5) * .04 }); return va(M, p, [.3, 1.7, 3.1], [0, 1.55, 2.6], [0, 1.1, 0], [0, 1.12, 0], {fov: 36}) }
    await setRuss(M, {llavero: false});
    if (v === 'vos') { const r = await RUSS(M, {x: -1.55, y: 0, z: -.2, ry: .5, expr: 'preocupada'}); habla(M, r, 'preocupada'); await TU(M, {x: .25, y: 0, z: 1.3, ry: PI + .7, expr: 'neutra'}); return va(M, p, [.6, 1.75, 4.0], [.15, 1.55, 3.1], [-1.2, 1.1, .2], [-1.35, 1.15, 0], {fov: 30}) }
    const r = await RUSS(M, {x: -1.4, y: 0, z: .3, ry: v === 'bebe' ? .9 : .1, expr: 'preocupada', tramos: v === 'bebe' ? [[0, 'interact-right']] : [[0, 'idle']]}); habla(M, r, 'preocupada');
    if (v === 'bebe') { await COREY(M, {x: -.1, y: 0, z: .5, ry: -.7, bebe: true, expr: 'triste'}); return va(M, p, [.3, 1.65, 3.8], [-.3, 1.5, 3.1], [-.75, 1.05, .4], [-.7, 1.05, .45], {fov: 32}) }
    return va(M, p, [-.9, 1.55, 3.2], [-1.3, 1.42, 2.4], [-1.4, 1.1, .3], [-1.4, 1.15, .3], {fov: 30}) },
  // TÚ abre la boca, la cierra, mira al bebé. p.v: 'boca' | 'bebe' (desde tu hombro, el bebé)
  async e5a_dudas(M, p) { const v = p.v ?? 'boca', d = D(p), K = kit(M); await setRuss(M, {llavero: false});
    if (v === 'bebe') { await TU(M, {x: -2.05, y: 0, z: .7, ry: 1.7, expr: 'preocupada'}); await COREY(M, {x: -.5, y: 0, z: .4, ry: -.55, bebe: true, expr: 'neutra'}); return va(M, p, [-2.6, 1.8, 4.0], [-1.9, 1.55, 3.2], [-1.0, 1.0, .5], [-.85, .98, .5], {fov: 28}) }
    const y = await TU(M, {x: -1.25, y: 0, z: .65, ry: .1, expr: 'neutra'}); const f = caras(M, y, ['neutra', 'hablando', 'preocupada']); K.tick(t => f(t < d * .25 ? 'neutra' : t < d * .6 ? 'hablando' : 'preocupada'));
    return va(M, p, [-.9, 1.4, 2.8], [-1.15, 1.3, 2.15], [-1.25, 1.12, .65], [-1.25, 1.14, .65], {fov: 30}) },
  // el trato. p.v: 'manager' (tu placa y el recibo de sueldo) | 'menos' (el valor por hora se achica) | 'ensena' (le enseñás a COREY) | 'corey' (COREY no entiende nada)
  async e5a_trato(M, p) { const v = p.v ?? 'manager', d = D(p), K = kit(M);
    if (v === 'manager') { estudio(M, {fondo: '#8fd9c2'}); const y = await TU(M, {x: -.6, y: .75, z: .1, ry: .25, h: 1.0, expr: 'canchera'}); tarjeta(K, 'MANAGER', {x: -.55, y: 1.78, z: .2, w: .55, h: .18, fondo: '#2f6b57', col: '#ffffff'});
      for (let i = 0; i < 12; i++) { const s = K.grupo(.15 + (i % 4) * .28, .76 + Math.floor(i / 4) * .001, -.3 + Math.floor(i / 4) * .3); PR.pilaBilletes(K, {parent: s, w: .22, d: .14, alto: .09 + (i % 4) * .03}); cae(K, s, .05 + i * d * .045, .6, .4) }
      return va(M, p, [.5, 2.0, 3.2], [0, 1.75, 2.7], [0, 1.1, 0], [0, 1.1, 0], {fov: 34}) }
    if (v === 'menos') { estudio(M, {fondo: '#f5a596'}); const y = await TU(M, {x: -.65, y: .75, z: .15, ry: .3, h: 1.0, expr: 'triste'}); const g = K.grupo(.35, .75, 0); const bar = K.rb(.45, 1.0, .25, P.verde ?? '#3fb27f', 0, .5, 0, {parent: g, rad: .03}); const corte = K.rb(.46, .14, .26, P.rojo, 0, .935, 0, {parent: g, rad: .02});
      const t = tarjeta(K, '−$2 / HOUR', {x: 1.0, y: 1.7, z: .2, w: .65, h: .26, col: '#d8323f', ry: -.2}); pop(K, t, d * .3); const t0 = d * .45; K.tick(x => { const u = ease(u01(x, t0, t0 + .7)); corte.position.set(u * .6, .935 - u * .85, u * .25); corte.rotation.z = -u * 1.4; bar.scale.y = x < t0 ? 1 : .86; bar.position.y = .5 * bar.scale.y });
      return va(M, p, [-.3, 1.9, 3.5], [.1, 1.7, 2.9], [0, 1.25, 0], [.1, 1.25, 0], {fov: 34}) }
    const h = await setRuss(M, {llavero: false}); const y = await TU(M, {x: -1.95, y: .45, z: -2.3, ry: v === 'ensena' ? .7 : .1, expr: v === 'ensena' ? 'cansada' : 'cansada', tramos: [[0, v === 'ensena' ? 'interact-left' : 'idle']]});
    const c = await COREY(M, {x: -.65, y: .4, z: -2.3, ry: v === 'ensena' ? -.7 : 0, expr: v === 'ensena' ? 'feliz' : 'shock', tramos: [[0, v === 'ensena' ? 'interact-right' : 'emote-no']]});
    if (v === 'ensena') { habla(M, y, 'cansada'); return va(M, p, [-.35, 3.15, 1.4], [-.85, 2.9, .7], [-1.25, 1.35, -2.4], [-1.2, 1.35, -2.4], {fov: 34}) }
    for (let i = 0; i < 7; i++) { const g = K.grupo(-.75 + (i - 3) * .28, 2.4 + (3 - Math.abs(i - 3)) * .09, -2.2); K.panel(.2, .2, texCartel(K, [{t: '?', col: '#ffffff', trazo: ['#d8323f', 16]}], {w: 128, h: 128, margen: .95}), 0, 0, 0, {parent: g, alpha: true, ei: .7}); pop(K, g, .05 + i * .12); flota(K, g, .04, 5, i) }
    return va(M, p, [-.4, 2.95, .9], [-.8, 2.75, .2], [-1.0, 1.55, -2.4], [-.95, 1.55, -2.4], {fov: 34}) },
  // el delantal doblado. p.v: 'dobla' (TÚ lo dobla) | 'barra' (queda bien doblado sobre la barra) | 'sale' (la puerta y la campanita)
  async e5a_delantal(M, p) { const v = p.v ?? 'dobla', d = D(p), K = kit(M), h = await setRuss(M, {llavero: false});
    if (v === 'sale') { const y = await TU(M, {x: 3.4, y: 0, z: 1.8, look: 'sinDelantal', expr: 'canchera', tramos: andar(d * .9)}); camina(y, [3.0, 1.9], [5.2, 1.8], 0, d * .9); h.piezas.campana.sonar(d * .3); return va(M, p, [1.3, 2.1, 4.0], [2.1, 2.0, 3.6], [4.6, 1.55, 1.8], [4.9, 1.6, 1.8], {fov: 40}) }
    const g = delantalDoblado(K, {x: -.45, y: 1.0, z: -1.2, s: 1.35});
    if (v === 'barra') { const t = tarjeta(K, 'thank you :)', {x: -.05, y: 1.1, z: -1.0, w: .34, h: .14, ry: -.2}); pop(K, t, d * .3); return va(M, p, [.3, 2.1, .9], [-.3, 1.7, .25], [-.4, 1.07, -1.2], [-.42, 1.05, -1.2], {fov: 28}) }
    const y = await TU(M, {x: -.5, y: .15, z: -2.15, look: 'sinDelantal', expr: 'feliz', tramos: [[0, 'interact-right'], [d * .5, 'interact-left']]});
    K.tick(t => { const u = ease(u01(t, 0, d * .7)); g.scale.set(1.35 * (1 + (1 - u) * .7), 1.35, 1.35 * (1 + (1 - u) * .45)); g.rotation.y = (1 - u) * .5 });
    return va(M, p, [.9, 2.1, 1.3], [.2, 1.85, .7], [-.5, 1.25, -1.6], [-.5, 1.25, -1.6], {fov: 32}) },
  // furia en la vereda (en silencio)
  async e5a_vereda(M, p) { const d = D(p), K = kit(M), h = await setDosLocales(M, {tuEtapa: 'alquiler', hora: 'atardecer'}); const y = await TU(M, {x: -.6, y: .15, z: 18.2, ry: PI, look: 'sinDelantal', expr: 'neutra', tramos: [[0, 'idle'], [d * .35, 'emote-no'], [d * .65, 'jump'], [d * .85, 'emote-no']]});
    y.position.set(2.5, .15, 16.8); y.rotation.y = .25; cambia(M, y, 'neutra', 'shock', d * .35); const vs = []; for (let i = 0; i < 3; i++) { const g = K.grupo(2.5 + (i - 1) * .4, 2.0 + (i === 1 ? .2 : 0), 17); K.panel(.34, .34, texCartel(K, [{t: '!', col: '#ff4b3e', trazo: ['#ffffff', 18]}], {w: 128, h: 128, margen: .95}), 0, 0, 0, {parent: g, alpha: true, ei: .8}); pop(K, g, d * .35 + i * .18); flota(K, g, .06, 12, i) }
    return va(M, p, [3.4, 1.8, 19.7], [2.9, 1.55, 18.9], [2.5, 1.15, 16.8], [2.5, 1.2, 16.8], {fov: 34, sacude: t => t > d * .65 ? .01 : 0}) },
  // Pittsburgh. p.v: 'calle' (cenital: dos puertas enfrentadas) | 'mapa' (los tres ríos) | 'tazas' (tazas por toda la ciudad) | 'puesto' (el ranking: nº 1) | 'uno' (cae una taza más: la tuya)
  async e5a_mapa(M, p) { const v = p.v ?? 'mapa', d = D(p), K = kit(M);
    if (v === 'calle') { const h = await setDosLocales(M); await TU(M, {...h.marcas.puertaTu, expr: 'neutra'}); await RUSS(M, {...h.marcas.puertaRuss}); for (let i = 0; i < 20; i++) { const g = K.grupo(1.6 + (i % 2 ? .3 : -.3), .19, lerp(1.4, 19, i / 19)); K.rb(.4, .03, .65, K.mat('#ffd23c', {e: '#ffb21c', ei: .8}), 0, 0, 0, {parent: g, rad: .012}); pop(K, g, i * d * .035, .2) }
      return va(M, p, [.1, 52, 9.5], [.1, 42, 10], [0, 0, 10], [0, 0, 10.2], {fov: 32}) }
    K.bx(40, .2, 30, '#d9cdb0', 0, -.1, 0, {cast: false});
    // los tres ríos: Allegheny (arriba derecha) + Monongahela (abajo derecha) → Ohio (izquierda), y las lomas
    const rio = (x, z, w, ry) => K.bx(w, .05, .85, '#5aa9e6', x, .02, z, {ry, cast: false}); rio(2.0, -1.35, 5.0, -.42); rio(2.0, 1.35, 5.0, .42); rio(-2.6, 0, 5.2, 0); K.cy(.55, .06, '#5aa9e6', -.15, .02, 0, {seg: 24});
    const r = rnd(41), pos = []; for (let i = 0; i < 900 && pos.length < 150; i++) { const x = -5 + r() * 10, z = -3.6 + r() * 7.2, dz = x > 0 ? Math.min(Math.abs(z + .42 * x), Math.abs(z - .42 * x)) : Math.abs(z); if (dz < .72) continue; if (pos.some(([a, b]) => Math.hypot(a - x, b - z) < .42)) continue; pos.push([x, z]) }
    const col = ['#f6c9a0', '#b9dcf2', '#cdeccb', '#e98a7a', '#d8c6f0', '#ffd27a']; pos.forEach(([x, z], i) => { if (i % 3 === 0) return; const h = (x > 0 && Math.abs(z) < 1.4 ? .55 : .2) + r() * .3; K.rb(.26, h, .26, col[i % 6], x, h / 2, z, {rad: .03}) });
    for (const [x, z] of [[-3.6, 2.8], [3.9, -3.2], [-4.4, -2.5], [1.0, 3.4]]) K.sp(.9, '#8fbf7a', x, -.35, z, {s: [1.5, .7, 1]});
    const cup = (x, z, s = 1, c = CAFE.crema) => { const g = K.grupo(x, .28, z, {s}); K.cy(.11, .22, c, 0, .11, 0, {parent: g, r2: .13, seg: 16}); K.to(.065, .022, c, .14, .12, 0, {parent: g}); K.cy(.105, .02, '#6b4a3a', 0, .225, 0, {parent: g, seg: 16}); return g };
    const libres = pos.filter((_, i) => i % 3 === 0);
    libres.forEach(([x, z], i) => { const g = cup(x, z, 1.35, [CAFE.crema, CAFE.turquesa, '#e8766a', '#f5b83d'][i % 4]); if (v === 'tazas') pop(K, g, .05 + (i / libres.length) * d * .7, .3); else if (v === 'mapa') pop(K, g, d * .4 + i * .02, .3) });
    const banner = tarjeta(K, v === 'puesto' ? '#1 OF 100 CITIES' : 'PITTSBURGH, PA', {x: -1.0, y: 1.5, z: -1.0, w: 2.6, h: .6, fondo: '#2a2f3b', col: '#ffc93c'}); banner.rotation.x = -.55; if (v === 'puesto') { pop(K, banner, .15); tarjeta(K, ['COFFEE SHOPS PER PERSON', 'RANKING 2026'], {x: -1.0, y: .9, z: -.35, w: 2.3, h: .55, rx: -.6}) }
    if (v === 'uno') { banner.visible = false; const g = cup(-1.2, 1.0, 3.4, CAFE.turquesa); g.position.y = .1; cae(K, g, .05, 3.2, .55); return va(M, p, [-.4, 4.0, 5.4], [-1.0, 2.9, 4.0], [-1.0, .3, .5], [-1.2, .55, 1.0], {fov: 34, sacude: t => t > .3 && t < .55 ? .05 : 0}) }
    if (v === 'puesto') return va(M, p, [1.4, 4.6, 6.6], [-.6, 3.7, 5.0], [-.6, .6, -.4], [-.9, 1.0, -.7], {fov: 34});
    if (v === 'tazas') return va(M, p, [-3.5, 5.2, 5.6], [1.6, 4.6, 5.2], [0, 0, 0], [.5, 0, 0], {fov: 38});
    return va(M, p, [.6, 9.5, 8.0], [-.2, 7.2, 6.4], [0, 0, 0], [-.2, .2, -.2], {fov: 36}) },
  // los costos ocultos tapados. p.v: 'cajas' (tres cajas cubiertas #1 #2 #3) | 'golpe' (la primera tiembla) | 'fuentes' (papeles con fuentes y lupa) | 'historia' (la etiqueta IN THIS STORY)
  async e5a_tapados(M, p) { const v = p.v ?? 'cajas', d = D(p), K = kit(M);
    if (v === 'cajas' || v === 'golpe') { estudio(M, {fondo: '#3b3560', preset: 'interior'}); const gs = [0, 1, 2].map(i => { const g = K.grupo((i - 1) * .85, .75, 0); K.rb(.6, .6, .5, '#7a5ab0', 0, .3, 0, {parent: g, rad: .1}); K.rb(.68, .1, .58, '#9a78d0', 0, .62, 0, {parent: g, rad: .04}); tarjeta(K, '#' + (i + 1), {parent: g, y: .32, z: .265, w: .34, h: .26, col: '#3b3560'}); cae(K, g, v === 'cajas' ? .1 + i * .35 : -1, 1.8, .55); return g });
      if (v === 'golpe') K.tick(t => { gs[0].rotation.z = Math.sin(t * 26) * .09 * (t < d * .7 ? 1 : .3); gs[0].position.y = .75 + Math.abs(Math.sin(t * 13)) * .07 });
      return va(M, p, v === 'golpe' ? [-1.5, 1.8, 2.8] : [.9, 2.0, 3.8], v === 'golpe' ? [-1.0, 1.6, 2.2] : [0, 1.75, 3.2], v === 'golpe' ? [-.7, 1.1, 0] : [0, 1.1, 0], v === 'golpe' ? [-.75, 1.12, 0] : [0, 1.12, 0], {fov: 34}) }
    estudio(M, {fondo: '#94c8f2'});
    if (v === 'historia') { const y = await TU(M, {x: -.55, y: .75, z: 0, ry: .25, h: 1.0, expr: 'canchera', tramos: [[0, 'emote-yes']]}); const t = tarjeta(K, 'IN THIS STORY', {x: .55, y: 1.35, z: .15, w: .95, h: .32, fondo: '#ffe98a'}); pop(K, t, .15); const c = tarjeta(K, 'REAL DATA ✓', {x: .55, y: .98, z: .2, w: .75, h: .24, col: '#1f7a4c'}); pop(K, c, d * .45); return va(M, p, [-.4, 1.7, 3.3], [.1, 1.55, 2.8], [0, 1.18, 0], [.05, 1.18, 0], {fov: 34}) }
    const papeles = ['U.S. CENSUS', 'SBA.GOV', 'COUNTY HEALTH', 'BLS.GOV', 'IRS.GOV']; papeles.forEach((s, i) => { const g = K.grupo(-.85 + i * .42, .76 + i * .006, (i % 2) * .28 - .2, {ry: (i - 2) * .12}); K.rb(.42, .006, .56, '#fffdf6', 0, 0, 0, {parent: g}); rotulo(K, s, .36, .09, {parent: g, y: .012, z: -.17, rx: -PI / 2}); for (let k = 0; k < 5; k++) K.bx(.3, .002, .015, '#c3c9d6', 0, .005, -.05 + k * .06, {parent: g}); cae(K, g, .05 + i * .14, 1.0, .45) });
    const lupa = K.grupo(0, 1.0, .25, {rx: -1.0}); K.to(.17, .025, P.tinta, 0, 0, 0, {parent: lupa}); K.cy(.165, .008, K.vidrio(.25), 0, 0, 0, {parent: lupa, rx: PI / 2, cast: false}); K.rb(.05, .3, .04, '#8a5a34', .17, -.22, 0, {parent: lupa, rz: .65});
    K.tick(t => { lupa.position.x = lerp(-.8, .7, ease(u01(t, .4, d))); lupa.position.z = .25 + Math.sin(t * 3) * .1 });
    return va(M, p, [.5, 2.5, 2.3], [-.1, 2.15, 1.9], [0, .76, 0], [0, .76, 0], {fov: 38}) },
};

// ---------------------------------------------------------------- LEVEL 1 · THE NAPKIN
async function cocina(M, o = {}, tuO = {}) { const h = await setCocina(M, o); let y = null; if (tuO !== false) y = await TU(M, {...h.marcas.tu, look: 'casa', tramos: [[0, 'sit']], ...tuO}); return {...h, y} }
const T2 = {
  // la plata: la lata de galletas y los fajos. p.v: 'abre' | 'queda' (media pila sigue ahí)
  async e5a_lata(M, p) { const v = p.v ?? 'abre', d = D(p), K = kit(M); const h = await cocina(M, {servilleta: v !== 'abre', renglones: 9}, {expr: v === 'abre' ? 'canchera' : 'wow'});
    for (let i = 0; i < (v === 'abre' ? 5 : 8); i++) { const g = K.grupo(-.46 + (i % 3 - 1) * (v === 'abre' ? .02 : .19), .9 + i * (v === 'abre' ? .05 : 0), .02 + (v === 'abre' ? 0 : .22 - Math.floor(i / 3) * .1)); if (v !== 'abre') g.position.set(.28 + (i % 4) * .13 - .2, .76 + Math.floor(i / 4) * .06, .28); PR.pilaBilletes(K, {parent: g, w: .2, d: .11, alto: .05}); cae(K, g, .1 + i * d * .07, .6, .4) }
    if (v === 'abre') return va(M, p, [-1.0, 1.8, 1.7], [-.6, 1.55, 1.15], [-.42, .95, 0], [-.45, 1.0, 0], {fov: 32});
    return va(M, p, [.8, 1.9, 1.9], [.35, 1.65, 1.55], [0, .95, -.1], [0, .98, -.1], {fov: 34}) },
  // la mesa de la cocina de noche. p.v: 'propinas' (frasco de propinas, seis años) | 'roomie' (el compañero de cuarto que nunca se va) | 'prestamo' (microcrédito: cae la plata) | 'tope' (el máximo que presta) | 'rie' (te reís solo) | 'recuesta'
  async e5a_noche(M, p) { const v = p.v ?? 'propinas', d = D(p), K = kit(M);
    if (v === 'propinas') { await cocina(M, {servilleta: false, lata: false}, {expr: 'feliz', tramos: [[0, 'sit']]}); K.cy(.14, .34, K.vidrio(.28), 0, .93, .1, {cast: false}); K.to(.14, .012, P.acero, 0, 1.1, .1, {rx: PI / 2}); tarjeta(K, 'TIPS · 6 YEARS', {x: 0, y: .9, z: .26, w: .3, h: .1, fondo: '#ffe98a'});
      for (let i = 0; i < 26; i++) { const c = K.cy(.032, .012, K.mat(P.dorado, {m: .6, r: .3}), (i % 5 - 2) * .036, .77 + i * .011, .1 + ((i * 3) % 5 - 2) * .025, {seg: 14}); cae(K, c, .05 + i * d * .028, .8, .35) }
      return va(M, p, [.8, 1.55, 1.5], [.35, 1.35, 1.05], [0, 1.0, .05], [0, 1.0, .05], {fov: 32}) }
    if (v === 'roomie') { await cocina(M, {}, {expr: 'cansada'}); const q = await CLIENTE(M, 3, {x: 1.35, y: 0, z: -.9, ry: -.45, expr: 'dormida', tramos: [[0, 'idle']]}); const bol = K.grupo(1.2, .8, -.55); K.cy(.11, .09, P.cielo, 0, 0, 0, {parent: bol, r2: .15}); K.cy(.13, .02, '#f5d27a', 0, .05, 0, {parent: bol}); lleva(M, q, 'left', bol, [0, .02, .12]);
      const z = []; for (let i = 0; i < 3; i++) z.push(K.panel(.2, .2, texCartel(K, [{t: 'Z', col: '#ffffff', trazo: ['#3d5fb8', 16]}], {w: 128, h: 128, margen: .95}), 1.5, 1.7, -.8, {alpha: true, ei: .7})); K.tick(t => z.forEach((m, i) => { const u = (t * .6 + i / 3) % 1; m.position.set(1.5 + u * .3, 1.55 + u * .55, -.8); m.scale.setScalar(.4 + u) }));
      return va(M, p, [-.1, 1.8, 3.2], [.6, 1.65, 2.7], [.55, 1.05, -.75], [.75, 1.05, -.8], {fov: 36}) }
    if (v === 'prestamo') { await cocina(M, {servilleta: false, lata: false}, {expr: 'wow'}); const doc = K.grupo(0, .76, .1); K.rb(.5, .008, .62, '#fffdf6', 0, 0, 0, {parent: doc}); rotulo(K, 'MICROLOAN', .42, .1, {parent: doc, y: .012, z: -.22, rx: -PI / 2, fondo: '#2b3f7a', col: '#ffffff'}); rotulo(K, 'SBA-BACKED', .36, .08, {parent: doc, y: .012, z: -.1, rx: -PI / 2}); for (let k = 0; k < 4; k++) K.bx(.38, .002, .014, '#c3c9d6', 0, .008, .03 + k * .055, {parent: doc});
      const s = K.grupo(.1, .77, .25); K.cy(.07, .012, P.rojo, 0, 0, 0, {parent: s}); pop(K, s, d * .2); for (let i = 0; i < 10; i++) { const g = K.grupo(i < 5 ? -.45 : .46, .76 + (i % 5) * .062, .05); PR.pilaBilletes(K, {parent: g, w: .28, d: .14, alto: .055}); cae(K, g, d * .25 + i * d * .055, 1.3, .4) }
      return va(M, p, [.3, 2.2, 1.8], [-.1, 1.85, 1.45], [0, .9, .05], [0, .9, .05], {fov: 36}) }
    if (v === 'tope') { await cocina(M, {servilleta: false, lata: false}, {expr: 'neutra'}); const torre = K.grupo(0, .76, .15); const bs = []; for (let i = 0; i < 9; i++) { const g = K.grupo(0, i * .062, 0, {parent: torre}); PR.pilaBilletes(K, {parent: g, w: .34, d: .17, alto: .058}); cae(K, g, i * d * .05, .8, .3) }
      const techo = tarjeta(K, 'PROGRAM MAX', {x: 0, y: 1.42, z: .18, w: .62, h: .15, fondo: '#d8323f', col: '#ffffff'}); pop(K, techo, d * .5, .3); K.tick(t => { techo.position.y = 1.42 + (t > d * .5 ? Math.sin((t - d * .5) * 18) * .02 * Math.exp(-(t - d * .5) * 4) : 0) });
      return va(M, p, [.95, 1.6, 1.8], [.45, 1.5, 1.45], [0, 1.05, .1], [0, 1.1, .1], {fov: 34}) }
    const h = await cocina(M, {renglones: 9}, {expr: 'feliz'}); const y = h.y;
    if (v === 'recuesta') { y.position.z = -.82; suma(y, t => { y.rotation.x = -ease(u01(t, .1, d * .5)) * .2 }); cambia(M, y, 'neutra', 'ojosCerrados', d * .4); return va(M, p, [-1.1, 1.6, 1.7], [-.65, 1.45, 1.3], [0, 1.1, -.6], [0, 1.12, -.65], {fov: 32}) }
    const f = caras(M, y, ['feliz', 'ojosCerrados', 'hablando']); K.tick(t => f(Math.floor(t * 6) % 2 ? 'hablando' : 'ojosCerrados')); suma(y, t => { y.position.y += Math.abs(Math.sin(t * 13)) * .035 });
    for (let i = 0; i < 4; i++) { const g = K.grupo((i % 2 ? .5 : -.5) + (i > 1 ? .08 : 0), 1.45 + (i > 1 ? .28 : 0), -.55); K.panel(.32, .2, texCartel(K, [{t: 'HA!', col: '#ffffff', trazo: ['#d8323f', 14]}], {w: 160, h: 100, margen: .95}), 0, 0, 0, {parent: g, alpha: true, ei: .7}); pop(K, g, .1 + i * d * .15) }
    return va(M, p, [.55, 1.45, 1.55], [.2, 1.35, 1.1], [0, 1.18, -.7], [0, 1.2, -.72], {fov: 34}) },
  // la cuota del préstamo. p.v: 'interes' (11 % y 6 años: hojas de calendario) | 'sobre' (cada mes llega el sobre) | 'vacio' (vendas café o no: local vacío)
  async e5a_cuota(M, p) { const v = p.v ?? 'interes', d = D(p), K = kit(M);
    if (v === 'vacio') { await setTuLocal(M, {pizarra: ['0', 'CUPS SOLD'], hora: 'interiorNoche'}); await TU(M, {x: -.3, y: .3, z: -2.35, ry: .2, expr: 'preocupada'}); const s = sobre(K, {x: -1.2, y: 1.02, z: -1.15, texto: 'LOAN DUE'}); s.scale.setScalar(1.5); cae(K, s, .25, 1.0, .5);
      return va(M, p, [1.8, 2.5, 4.4], [.5, 2.1, 3.0], [-.3, 1.3, -2.0], [-.4, 1.35, -2.2], {fov: 36}) }
    estudio(M, {fondo: v === 'sobre' ? '#bba9ee' : '#ffd27a'});
    if (v === 'sobre') { for (let i = 0; i < 9; i++) { const s = sobre(K, {x: (i % 3 - 1) * .5, y: .76 + Math.floor(i / 3) * .016, z: -.35 + Math.floor(i / 3) * .2, texto: ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP'][i]}); s.rotation.y = (i % 3 - 1) * .15; s.scale.setScalar(1.3); cae(K, s, .03 + i * d * .075, 1.3, .35) }
      return va(M, p, [.5, 2.5, 1.6], [0, 2.05, 1.25], [0, .76, -.15], [0, .76, -.1], {fov: 36}) }
    tarjeta(K, '11% · 6 YEARS', {x: 0, y: 1.72, z: -.1, w: 1.1, h: .32, fondo: '#2b3f7a', col: '#ffffff'}); for (let i = 0; i < 6; i++) { const g = K.grupo(-.95 + i * .38, 1.15, 0); K.rb(.32, .36, .03, '#fffdf6', 0, 0, 0, {parent: g, rad: .02}); K.rb(.32, .09, .04, P.rojo, 0, .15, 0, {parent: g, rad: .01}); rotulo(K, 'YR ' + (i + 1), .26, .14, {parent: g, y: -.04, z: .025}); cae(K, g, .1 + i * d * .09, 1.2, .4) }
    pila(K, 0, .25, .12);
    return va(M, p, [-.6, 1.8, 3.4], [.1, 1.65, 2.9], [0, 1.15, 0], [0, 1.18, 0], {fov: 34}) },
  // la servilleta en primer plano, TÚ anota. p.v: 'anota' (p.n0 → p.n1) | 'total' (la suma final) | 'falta' (falta un renglón: el agua)
  async e5a_serv(M, p) { const v = p.v ?? 'anota', d = D(p), K = kit(M); const h = await cocina(M, {renglones: p.n1 ?? 9, lata: true}, false);
    if (v === 'anota') { lapiz(K, h.piezas.servilleta, p.n0 ?? 0, p.n1 ?? 2, d); const r = (p.n0 ?? 0) % 3; return va(M, p, [[.25, 1.6, .85], [-.3, 1.55, .8], [.05, 1.75, .75]][r], [[.12, 1.42, .66], [-.15, 1.4, .62], [.02, 1.5, .55]][r], [.05, .75, .1], [.05, .75, .12], {fov: 30}) }
    if (v === 'total') { const t = tarjeta(K, 'TOTAL $40,000', {x: .05, y: .86, z: .36, w: .34, h: .09, fondo: '#d8323f', col: '#ffffff', rx: -.7}); pop(K, t, .12); return va(M, p, [-.35, 1.75, 1.05], [-.05, 1.55, .85], [.05, .76, .16], [.05, .78, .18], {fov: 30}) }
    const q = tarjeta(K, 'WATER: ???', {x: .05, y: .8, z: .42, w: .3, h: .08, fondo: '#2b6fb0', col: '#ffffff', rx: -.8}); pop(K, q, d * .55);
    const lupa = K.grupo(0, .83, .35, {rx: -PI / 2}); K.to(.07, .011, P.tinta, 0, 0, 0, {parent: lupa}); K.rb(.025, .13, .02, '#8a5a34', .075, -.1, 0, {parent: lupa, rz: .65}); K.tick(t => { const u = ease(u01(t, 0, d * .6)); lupa.position.set(lerp(-.15, .05, u), .84, lerp(-.1, .37, u)) });
    return va(M, p, [.2, 1.85, .9], [.08, 1.45, .8], [.05, .75, .1], [.05, .75, .25], {fov: 30}) },
  // la gota que cae de la canilla (lo que nadie anotó). p.v: 'gota'
  async e5a_gota(M, p) { const h = await cocina(M, {}, {expr: 'feliz'}); h.piezas.canilla.gota(.1, -.02);
    return va(M, p, [-.7, 1.5, -.7], [-1.15, 1.32, -1.35], [-1.5, 1.08, -2.15], [-1.5, 1.06, -2.15], {fov: 30}) },
  // cada compra, en primer plano. p.v: 'local' (900 pies²) | 'deposito' (primer mes y depósito) | 'usada' | 'nueva' | 'molinillos' | 'frio' | 'mostrador' (lo pintás vos) | 'cartel' | 'caja' | 'stock' | 'papeles'
  async e5a_compra(M, p) { const v = p.v ?? 'usada', d = D(p), K = kit(M);
    if (v === 'local') { const h = await setTuLocal(M, {etapa: 'telefonos', techo: false}); const am = K.mat('#ffd23c', {e: '#ffb21c', ei: .7}); const l = [[0, 3.1, 9.4, .1], [0, -2.3, 9.4, .1], [-4.7, .4, .1, 5.4], [4.7, .4, .1, 5.4]]; l.forEach(([x, z, w, dd], i) => { const b = K.bx(w, .04, dd, am, x, .03, z, {cast: false}); pop(K, b, .1 + i * .18) }); const t = tarjeta(K, '900 SQ FT', {x: 0, y: 1.3, z: 2.0, w: 1.8, h: .5, rx: -.5}); pop(K, t, d * .3); await TU(M, {x: -2.2, y: 0, z: 2.2, ry: .4, look: 'sinDelantal', expr: 'canchera'});
      return va(M, p, [4.5, 7.5, 8.5], [1.0, 8.0, 7.8], [0, 0, .5], [0, 0, .4], {fov: 36}) }
    if (v === 'deposito') { const h = await setDosLocales(M, {tuEtapa: 'alquiler'}); const y = await TU(M, {...h.marcas.veredaTu, x: .8, look: 'sinDelantal', expr: 'feliz', tramos: [[0, 'interact-right']]}); const g = llavero(K, {s: 2.2}); lleva(M, y, 'right', g, [0, .05, .1]); const s = tarjeta(K, 'LEASE SIGNED', {x: -.9, y: 1.7, z: 2.6, w: 1.2, h: .4, fondo: '#1f7a4c', col: '#ffffff'}); s.rotation.z = .1; pop(K, s, d * .4); K.tick(t => { if (t > d * .4) h.tu.alquiler.visible = false });
      return va(M, p, [1.8, 1.9, 8.6], [.6, 1.7, 7.0], [0, 1.5, .8], [0, 1.5, .8], {fov: 34}) }
    const F = {usada: '#d98a6b', nueva: '#2b4f80', molinillos: '#8fd9c2', frio: '#94c8f2', mostrador: '#ffd27a', cartel: '#bba9ee', caja: '#f5a596', stock: '#d9b98a', papeles: '#b9c4d6'};
    estudio(M, {fondo: F[v] ?? '#ffd27a'});
    if (v === 'usada') { const m = maquinaTu(K, {x: .1, y: .75, z: -.1, s: 1.1, color: '#9aa3b2'}); for (const [x, y] of [[-.28, 1.2], [.45, 1.02]]) K.rb(.16, .045, .02, '#e9dcc0', x, y, .26, {rz: .6, rad: .005}); const t = tarjeta(K, 'USED · 2 GROUP', {x: -.85, y: 1.0, z: .25, w: .55, h: .18, fondo: '#ffe98a', ry: .3}); pop(K, t, .15); await TU(M, {x: 1.05, y: .75, z: .1, ry: -.55, h: 1.0, expr: 'canchera', tramos: [[0, 'interact-left']]}); return va(M, p, [-.6, 1.75, 3.1], [-.1, 1.6, 2.5], [.15, 1.15, 0], [.2, 1.15, 0], {fov: 34}) }
    if (v === 'nueva') { maquinaTu(K, {x: 0, y: .75, z: -.1, s: 1.15}); const est = []; for (let i = 0; i < 6; i++) { const s = K.sp(.035, K.mat('#fff6c0', {e: '#ffe27a', ei: 2}), [-.7, .75, -.55, .6, -.2, .3][i], [1.5, 1.45, 1.0, .95, 1.7, 1.65][i], .25, {seg: 8, cast: false}); est.push(s) } K.tick(t => est.forEach((s, i) => s.scale.setScalar(.3 + Math.abs(Math.sin(t * 6 + i))))); tarjeta(K, 'BRAND NEW', {x: .85, y: .92, z: .25, w: .45, h: .16, ry: -.3}); return va(M, p, [.9, 1.75, 2.7], [.2, 1.55, 2.1], [0, 1.12, 0], [0, 1.14, 0], {fov: 34}) }
    if (v === 'molinillos') { for (const [i, x] of [-.4, .4].entries()) { const g = K.grupo(x, .75, 0, {s: 1.6}); molinillo(K, {parent: g}); cae(K, g, .05 + i * .3, 1.5, .45) } for (let i = 0; i < 24; i++) { const r = rnd(i + 9); const c = K.sp(.018, '#5a3420', -.6 + r() * 1.2, .765, .25 + r() * .3, {seg: 6}); cae(K, c, .5 + i * .03, .8, .3) } return va(M, p, [-.8, 1.8, 2.8], [-.1, 1.65, 2.3], [0, 1.12, 0], [0, 1.12, 0], {fov: 34}) }
    if (v === 'frio') { const a = heladeraVidrio(K, {x: -.65, y: .75, z: -.4, w: .75, h: 1.25}); const g = K.grupo(.2, .75, 0); K.rb(.55, .65, .45, P.acero, 0, .33, 0, {parent: g, rad: .04, m: .6}); K.rb(.57, .12, .47, '#59616f', 0, .7, 0, {parent: g, rad: .03}); tarjeta(K, 'ICE', {parent: g, y: .4, z: .24, w: .28, h: .15}); const b = K.grupo(.8, .75, .1); K.rb(.3, .48, .3, P.tinta, 0, .24, 0, {parent: b, rad: .04}); K.cy(.11, .2, K.vidrio(.4), 0, .12, .17, {parent: b, cast: false}); cae(K, a, .05, 1.6, .45); cae(K, g, .4, 1.6, .45); cae(K, b, .75, 1.6, .45); return va(M, p, [.9, 2.0, 3.4], [.15, 1.8, 2.9], [0, 1.25, 0], [0, 1.25, 0], {fov: 36}) }
    if (v === 'mostrador') { const g = K.grupo(.3, .75, -.1, {s: .58}); mostrador(K, {parent: g, x: 0, z: 0, w: 2.6, h: 1, color: '#c99566', liston: '#b98257', mesada: '#f4e4cc'}); const pint = []; for (let i = 0; i < 8; i++) pint.push(K.rb(.15, .42, .02, CAFE.turquesa, -.3 + i * .158, .96, .14, {rad: .006})); pint.forEach((q, i) => pop(K, q, .1 + i * d * .085, .25));
      const y = await TU(M, {x: -.7, y: .75, z: .25, ry: .8, h: 1.0, expr: 'canchera', tramos: [[0, 'interact-right'], [d * .33, 'interact-left'], [d * .66, 'interact-right']]}); const br = K.grupo(0, 0, 0); K.rb(.03, .2, .03, '#8a5a34', 0, 0, 0, {parent: br}); K.rb(.12, .09, .05, CAFE.turquesa, 0, .13, 0, {parent: br}); lleva(M, y, 'left', br, [0, .08, .08]);
      K.cy(.11, .18, CAFE.turquesaOsc, -.35, .84, .4); return va(M, p, [-.6, 1.9, 3.2], [.1, 1.65, 2.6], [-.1, 1.08, 0], [0, 1.08, 0], {fov: 34}) }
    if (v === 'cartel') { const g = K.grupo(0, 1.35, 0); K.cy(.48, .12, CAFE.turquesa, 0, 0, 0, {parent: g, rx: PI / 2, seg: 36}); K.panel(.76, .76, T.icono(K, 'taza', {fondo: CAFE.crema}), 0, 0, .07, {parent: g, ei: .55, alpha: true}); tarjeta(K, 'YOUR COFFEE', {x: 0, y: .88, z: .2, w: .9, h: .22, fondo: CAFE.turquesaOsc, col: '#ffffff'}); K.tick(t => { g.rotation.y = (1 - ease(u01(t, 0, d * .7))) * PI * 2 }); cae(K, g, 0, 1.0, .5); return va(M, p, [-.8, 1.6, 3.2], [-.1, 1.45, 2.6], [0, 1.18, 0], [0, 1.2, 0], {fov: 34}) }
    if (v === 'caja') { const g = K.grupo(-.1, .75, 0, {s: 1.6}); PR.registradora(K, {parent: g, color: CAFE.turquesa, monto: 'HI'}); const pos = K.grupo(.65, .75, .15, {s: 1.8, ry: -.4}); PR.posnet(K, {parent: pos}); cae(K, g, .05, 1.4, .45); cae(K, pos, .45, 1.4, .45); coronas(K, -.75, .76, .25, 8); return va(M, p, [.9, 1.85, 2.7], [.2, 1.65, 2.2], [0, 1.08, 0], [0, 1.08, 0], {fov: 34}) }
    if (v === 'stock') { const lista = [[-.75, P.blanco, 'MILK'], [-.2, '#c9a36b', 'BEANS'], [.45, '#d9a66b', 'CUPS']]; lista.forEach(([x, c, n], i) => { const g = K.grupo(x, .75, 0); K.rb(.45, .42, .35, c, 0, .21, 0, {parent: g, rad: .05}); tarjeta(K, n, {parent: g, y: .22, z: .185, w: .34, h: .13}); if (i === 2) for (let k = 0; k < 5; k++) K.cy(.06, .1, '#ffffff', -.14 + k * .07, .47 + (k % 2) * .06, 0, {parent: g, r2: .075}); cae(K, g, .05 + i * .25, 1.4, .45) }); K.cy(.14, .3, '#e8766a', .95, .9, .15); return va(M, p, [-.9, 1.9, 2.9], [-.1, 1.7, 2.4], [0, 1.0, 0], [.05, 1.0, 0], {fov: 36}) }
    const docs = [['LLC', -.6], ['LICENSE', 0], ['INSURANCE', .6]]; docs.forEach(([n, x], i) => { const g = K.grupo(x, .76 + i * .004, 0, {ry: (i - 1) * .1}); K.rb(.5, .008, .66, '#fffdf6', 0, 0, 0, {parent: g}); rotulo(K, n, .42, .11, {parent: g, y: .014, z: -.2, rx: -PI / 2}); for (let k = 0; k < 4; k++) K.bx(.36, .002, .014, '#c3c9d6', 0, .007, -.06 + k * .07, {parent: g}); const se = K.grupo(.1, .016, .2, {parent: g}); K.cy(.07, .008, '#d8323f', 0, 0, 0, {parent: se}); pop(K, se, .4 + i * .35, .2); cae(K, g, .05 + i * .2, 1.0, .4) });
    const sello = K.grupo(0, 1.2, .2); K.cy(.08, .09, '#8a5a34', 0, 0, 0, {parent: sello}); K.sp(.06, '#a9774f', 0, .12, 0, {parent: sello}); K.tick(t => { const i = Math.min(2, Math.max(0, Math.floor((t - .25) / .35))), u = ((t - .25) / .35) % 1; sello.position.set(-.5 + i * .6, .84 + (t > 1.3 ? (t - 1.3) * .8 : Math.abs(Math.cos(u * PI)) * .35), .2) });
    return va(M, p, [.3, 2.5, 2.1], [-.05, 2.2, 1.75], [0, .8, .02], [0, .8, .05], {fov: 36}) },
};

// ---------------------------------------------------------------- LEVEL 2 · HIDDEN COST #1: THE SINK
const obra = async (M, o = {}) => setTuLocal(M, {etapa: 'obra', techo: false, hora: 'interiorFrio', ...o});
const linterna = (M, o) => { const K = kit(M), g = K.grupo(0, 0, 0); K.cy(.04, .2, '#2b2f3d', 0, 0, 0, {parent: g, rx: PI / 2}); K.cy(.055, .05, '#ffc93c', 0, 0, .12, {parent: g, rx: PI / 2}); K.co(.22, .7, K.mat('#fff2a8', {op: .28, e: '#ffe96a', ei: .9}), 0, 0, .5, {parent: g, rx: -PI / 2, cast: false}); lleva(M, o, 'right', g, [0, .02, .1]); return g };
const apunta = (g, o) => suma(o, () => { g.rotation.y = o.rotation.y });
const T3 = {
  // febrero: nieva y Ray entra a tu local de teléfonos
  async e5a_febrero(M, p) { const d = D(p), h = await setDosLocales(M, {estacion: 'invierno', tuEtapa: 'alquiler'}); h.tu.alquiler.visible = false; const r = await RAY(M, {x: 4, y: .15, z: 2.6, tramos: andar(d * .9)}); camina(r, [4.6, 4.2], [h.tu.puerta[0], .7], 0, d * .9); await TU(M, {x: .8, y: .15, z: 1.2, ry: .9, expr: 'feliz', tramos: [[0, 'emote-yes']]});
    return va(M, p, [-1.4, 3.2, 12], [1.0, 2.1, 8.2], [1.2, 1.8, -.2], [1.6, 1.5, 0], {fov: 34}) },
  // Ray busca una canilla con la linterna. p.v: 'entra' | 'mostrador' (detrás de la vitrina) | 'atras' (al fondo, entre cajas) | 'habla' | 'telefonos' (los teléfonos rotos)
  async e5a_ray(M, p) { const v = p.v ?? 'entra', d = D(p), K = kit(M), h = await setTuLocal(M, {etapa: 'telefonos', hora: 'interiorFrio'});
    if (v === 'entra') { const r = await RAY(M, {x: 4.2, y: 0, z: 1.6, tramos: andar(d * .7)}); camina(r, [4.4, 1.8], [1.0, .7], 0, d * .7, -.3); apunta(linterna(M, r), r); h.piezas.campana.sonar(.1); await TU(M, {x: -1.2, y: 0, z: .6, ry: 1.0, look: 'sinDelantal', expr: 'feliz'}); return va(M, p, [-.6, 2.2, 6.4], [.3, 1.9, 5.0], [1.2, 1.0, .6], [.6, 1.0, .5], {fov: 36}) }
    if (v === 'mostrador') { const r = await RAY(M, {x: -1.4, y: 0, z: -2.0, ry: .2, expr: 'preocupada'}); apunta(linterna(M, r), r); suma(r, t => { const u = Math.sin(t * 2.6); r.position.y = -.25 - u * .25; r.position.x = -1.4 + Math.sin(t * 1.4) * .5 }); return va(M, p, [.6, 2.3, 1.8], [-.6, 2.0, 1.1], [-1.4, 1.0, -1.7], [-1.4, 1.0, -1.7], {fov: 34}) }
    if (v === 'atras') { const r = await RAY(M, {x: 3.6, y: 0, z: -1.3, ry: 2.6, expr: 'preocupada', tramos: [[0, 'interact-left']]}); apunta(linterna(M, r), r); suma(r, t => { r.rotation.y = 2.4 + Math.sin(t * 3) * .7 }); return va(M, p, [1.0, 2.3, 2.2], [1.9, 2.0, 1.4], [3.6, .9, -1.6], [3.8, .9, -1.7], {fov: 36}) }
    if (v === 'telefonos') { const r = await RAY(M, {x: -.9, y: 0, z: -.3, ry: .35, expr: 'neutra', tramos: [[0, 'interact-right']]}); habla(M, r, 'neutra'); const c = celuRoto(K, {i: 1}); c.scale.setScalar(1.3); lleva(M, r, 'right', c, [0, .0, .14]); return va(M, p, [-.1, 1.7, 2.8], [-.6, 1.5, 2.0], [-.95, .95, -.3], [-1.0, 1.0, -.3], {fov: 32}) }
    const r = await RAY(M, {x: .2, y: 0, z: .6, ry: .15, expr: 'neutra', tramos: [[0, 'emote-no']]}); habla(M, r, 'neutra'); return va(M, p, [.9, 1.55, 3.6], [.45, 1.4, 2.8], [.2, 1.1, .6], [.2, 1.15, .6], {fov: 30}) },
  // cambio de uso. p.v: 'cartel' (PHONE REPAIR se da vuelta a FOOD BUSINESS) | 'planos' (tus planos en la mesa) | 'sello' (el condado todavía no sella) | 'freno' (nadie construye: valla)
  async e5a_uso(M, p) { const v = p.v ?? 'cartel', d = D(p), K = kit(M);
    if (v === 'cartel') { estudio(M, {fondo: '#cfd2d9', preset: 'interiorFrio'}); const g = K.grupo(0, 1.3, 0); const a = tarjeta(K, 'PHONE REPAIR', {parent: g, w: 1.7, h: .55, fondo: '#2b3f7a', col: '#ffffff'}), b = tarjeta(K, 'FOOD BUSINESS', {parent: g, w: 1.7, h: .55, fondo: CAFE.turquesaOsc, col: '#ffffff'}); K.tick(t => { const u = u01(t, d * .35, d * .6); g.rotation.x = u * PI * 2; a.visible = u < .5; b.visible = u >= .5 }); for (const s of [-1, 1]) K.cy(.015, 1.0, P.acero, s * .7, 1.95, -.05);
      const c = celuRoto(K, {x: -.55, y: .75, z: .15, i: 2}); c.scale.setScalar(1.3); const t = vasoCafe(K, {x: .55, y: .75, z: .15}); t.scale.setScalar(1.6); pop(K, t, d * .55); return va(M, p, [-.7, 1.7, 3.6], [0, 1.55, 3.0], [0, 1.18, 0], [0, 1.2, 0], {fov: 34}) }
    if (v === 'freno') { await obra(M); const r = await RAY(M, {x: -.4, y: 0, z: 1.4, ry: .2, expr: 'neutra', tramos: [[0, 'emote-no']]}); const g = K.grupo(0, 0, 2.2); for (const s of [-1.1, 1.1]) K.cy(.05, .8, P.tinta, s, .4, 0, {parent: g}); tarjeta(K, 'NO WORK UNTIL APPROVED', {parent: g, y: .68, w: 2.4, h: .26, fondo: '#ffc93c'}); cae(K, g, .15, 1.6, .5); return va(M, p, [1.8, 2.2, 6.0], [.5, 1.9, 5.0], [-.2, .9, 1.6], [-.3, .9, 1.6], {fov: 34}) }
    estudio(M, {fondo: v === 'sello' ? '#e4ddd0' : '#94c8f2', preset: 'interiorFrio'});
    const pl = K.grupo(0, .76, 0); K.rb(1.3, .008, .85, '#2d5fa8', 0, 0, 0, {parent: pl}); const bl = '#e8f2ff'; for (const [x, z, w, dd] of [[0, -.33, 1.15, .012], [0, .33, 1.15, .012], [-.57, 0, .012, .66], [.57, 0, .012, .66], [-.2, -.1, .012, .45], [.18, .1, .5, .012]]) K.bx(w, .002, dd, bl, x, .008, z, {parent: pl}); for (let i = 0; i < 3; i++) K.to(.04, .006, bl, -.4 + i * .14, .008, .2, {parent: pl, rx: PI / 2}); rotulo(K, 'PLAN REVIEW', .55, .1, {parent: pl, y: .012, z: -.25, x: .2, rx: -PI / 2, fondo: '#2d5fa8', col: '#ffffff'});
    if (v === 'planos') { const m = mano(K, {x: .6, y: .92, z: .1, rz: -.3, manga: '#f5b83d', piel: '#e8ad88'}); K.tick(t => { m.position.x = lerp(.55, -.1, ease(u01(t, 0, d))); m.position.z = .1 + Math.sin(t * 6) * .08 }); return va(M, p, [.6, 2.3, 1.9], [-.2, 1.95, 1.5], [0, .76, 0], [-.05, .76, 0], {fov: 34}) }
    const s = K.grupo(.15, 1.5, .05); K.cy(.17, .06, '#8f3b32', 0, 0, 0, {parent: s}); K.cy(.06, .2, '#8a5a34', 0, .12, 0, {parent: s}); K.sp(.1, '#a9774f', 0, .27, 0, {parent: s}); K.tick(t => { s.position.y = 1.3 + Math.sin(t * 3) * .08; s.position.x = .15 + Math.sin(t * 1.6) * .25 }); const c = tarjeta(K, 'COUNTY HEALTH DEPT.', {x: -.35, y: 1.62, z: -.2, w: 1.15, h: .22, fondo: '#2b3f7a', col: '#ffffff'}); const q = tarjeta(K, 'PENDING', {x: .1, y: .88, z: .5, w: .45, h: .16, col: '#d8323f', rx: -.5}); pop(K, q, d * .5);
    return va(M, p, [-.6, 2.2, 2.9], [.05, 1.95, 2.45], [0, 1.1, 0], [0, 1.1, 0], {fov: 36}) },
  // el almanaque: las hojas se vuelan (6 a 8 semanas)
  async e5a_almanaque(M, p) { const d = D(p), K = kit(M); await setTuLocal(M, {etapa: 'telefonos', hora: 'interiorFrio'}); const g = K.grupo(-.1, 2.15, -.4); K.rb(1.3, 1.45, .05, '#fffdf6', 0, 0, 0, {parent: g, rad: .03}); K.rb(1.3, .3, .07, P.rojo, 0, .66, 0, {parent: g, rad: .02}); const nums = [];
    for (let i = 1; i <= 8; i++) nums.push(tarjeta(K, ['WEEK', String(i)], {parent: g, y: -.1, z: .05, w: 1.1, h: .95, fondo: '#fffdf6'}));
    const hojas = []; for (let i = 0; i < 8; i++) hojas.push(K.rb(.55, .7, .008, '#fff8ec', 0, 0, 0, {rad: .004}));
    K.tick(t => { const u = u01(t, .05, d * .9) * 7; nums.forEach((n, i) => { n.visible = i === Math.floor(u) }); hojas.forEach((h, i) => { const k = u - i - .6; h.visible = k > 0 && k < 2.5; h.position.set(-.1 + k * (.9 + (i % 3) * .3) * (i % 2 ? 1 : -1), 2.05 + k * .35 - k * k * .25, -.35 - k * .15); h.rotation.set(k * 3, k * 2 + i, k * 2.5) }) });
    return va(M, p, [.9, 2.1, 3.4], [.1, 2.1, 2.6], [-.1, 2.1, -.4], [-.1, 2.1, -.4], {fov: 34}) },
  // RAY cuenta con los dedos y cada pileta aparece en el piso. p.v: 'mano' | 'triple' | 'trapeador' | 'grasa' | 'todas'
  async e5a_piletas(M, p) { const v = p.v ?? 'mano', d = D(p), K = kit(M), h = await obra(M); const ord = ['mano', 'triple', 'trapeador', 'grasa'], n = ord.indexOf(v), X = [-3.5, -1.55, .55, 2.55];
    h.piezas.piletas.forEach((q, i) => { q.visible = v === 'todas' || i <= n; q.position.z = 1.9; if (i === n) pop(K, q, .05, .35) });
    if (v === 'todas') { h.piezas.piletas.forEach((q, i) => { K.tick(t => { q.position.y = Math.abs(Math.sin(t * 7 - i * .8)) * .12 }) }); const r = await RAY(M, {x: -.6, y: 0, z: .8, ry: .1, expr: 'neutra'}); await TU(M, {x: 1.5, y: 0, z: .8, ry: -.1, look: 'sinDelantal', expr: 'shock'}); return va(M, p, [2.6, 4.8, 8.4], [.2, 3.6, 6.8], [-.3, .4, 1.8], [-.4, .5, 1.6], {fov: 36}) }
    const r = await RAY(M, {x: X[n] + (n < 3 ? .85 : -.9), y: 0, z: 1.5, ry: n < 3 ? -.35 : .35, expr: 'neutra', tramos: [[0, n % 2 ? 'interact-left' : 'interact-right']]});
    const num = tarjeta(K, String(n + 1), {x: r.position.x, y: 1.95, z: 1.5, w: .36, h: .36, fondo: '#ffc93c'}); pop(K, num, .2);
    const cx = (X[n] + r.position.x) / 2;
    return va(M, p, [cx + (n % 2 ? -1.2 : 1.2), 2.6, 5.9], [cx + (n % 2 ? -.3 : .3), 2.1, 5.0], [cx, .9, 1.7], [cx, .9, 1.7], {fov: 32}) },
  // las cañerías y la electricidad. p.v: 'canos' | 'cable' (línea eléctrica más grande) | 'trampa' (la trampa de grasa)
  async e5a_cano(M, p) { const v = p.v ?? 'canos', d = D(p), K = kit(M), h = await obra(M);
    if (v === 'canos') { await RAY(M, {x: 1.25, y: 0, z: .75, ry: -2.0, expr: 'neutra', tramos: [[0, 'interact-right'], [d * .5, 'interact-left']]}); const nu = K.cy(.1, 2.2, K.mat('#3fa9f5', {m: .4, r: .3}), 0, .2, -.2, {rz: PI / 2}); cae(K, nu, d * .2, 1.6, .6); for (const x of [-1.1, 1.1]) { const u = K.cy(.13, .16, P.acero, x, .2, -.2, {rz: PI / 2}); pop(K, u, d * .55) } return va(M, p, [2.6, 3.0, 3.8], [.8, 2.4, 3.0], [0, .15, 0], [-.3, .15, -.1], {fov: 34}) }
    if (v === 'cable') { const g = K.grupo(2.6, 1.6, -3.25); K.rb(.8, 1.1, .2, '#8a93a3', 0, 0, 0, {parent: g, m: .6, rad: .03}); for (let i = 0; i < 8; i++) K.rb(.22, .09, .05, P.tinta, i % 2 ? .18 : -.18, .35 - Math.floor(i / 2) * .22, .12, {parent: g, rad: .01}); tarjeta(K, '200 A', {parent: g, y: -.72, z: .12, w: .4, h: .18, fondo: '#ffc93c'}); const cab = K.mat('#2b2f3d'); for (let i = 0; i < 12; i++) { const s = K.cy(.06, .42, cab, 2.6 - i * .4, .09 + (i === 0 ? .5 : 0), -3.0 + i * .24, {rz: PI / 2, ry: .5}); pop(K, s, .05 + i * d * .05, .2) }
      const ch = []; for (let i = 0; i < 8; i++) ch.push(K.sp(.035, K.mat('#ffe27a', {e: '#ffb21c', ei: 2}), 2.6, 2.2, -3.0, {seg: 6, cast: false})); K.tick(t => ch.forEach((s, i) => { const u = (t * 2.2 + i / 8) % 1, a = i * 2.3; s.position.set(2.6 + Math.cos(a) * u * .7, 2.15 + Math.sin(a) * u * .5, -3.05) })); await RAY(M, {x: .9, y: 0, z: -2.5, ry: .7, expr: 'preocupada'}); return va(M, p, [-.2, 2.6, 1.8], [1.0, 2.0, .4], [2.3, 1.2, -3.0], [2.4, 1.35, -3.1], {fov: 36}) }
    const g = pileta(K, 'grasa', {x: -.5, y: 0, z: .9, s: 1.5}); cae(K, g, .05, 2.2, .6); await TU(M, {x: .9, y: 0, z: .8, ry: -.7, look: 'sinDelantal', expr: 'shock'}); return va(M, p, [-1.6, 2.4, 4.8], [-.6, 1.9, 3.9], [0, .55, .9], [0, .6, .9], {fov: 34, sacude: t => t > .35 && t < .65 ? .03 : 0}) },
  // dibujos y permisos. p.v: 'planos' (rollos y regla) | 'permisos' (una pila de formularios sellados)
  async e5a_papeles(M, p) { const v = p.v ?? 'planos', d = D(p), K = kit(M); estudio(M, {fondo: v === 'planos' ? '#94c8f2' : '#f5a596', preset: 'interiorFrio'});
    if (v === 'planos') { for (let i = 0; i < 4; i++) { const g = K.grupo(-.55 + i * .34, .82, -.2 + (i % 2) * .2, {ry: .5}); K.cy(.065, .8, '#2d5fa8', 0, 0, 0, {parent: g, rz: PI / 2}); K.cy(.07, .06, '#ffffff', 0, 0, 0, {parent: g, rz: PI / 2}); cae(K, g, .05 + i * .18, 1.2, .4) } const reg = K.rb(1.1, .012, .1, '#ffc93c', 0, .77, .45, {ry: -.15}); K.tick(t => { reg.position.x = Math.sin(t * 2.5) * .2 }); tarjeta(K, 'ARCHITECT DRAWINGS', {x: 0, y: 1.35, z: -.4, w: 1.1, h: .2}); return va(M, p, [-.8, 1.9, 2.8], [0, 1.7, 2.3], [0, .98, 0], [0, .98, 0], {fov: 34}) }
    for (let i = 0; i < 14; i++) { const g = K.grupo(-.2 + (i % 3 - 1) * .015, .76 + i * .028, 0, {ry: ((i * 7) % 5 - 2) * .05}); K.rb(.6, .02, .78, i % 4 === 3 ? '#ffe98a' : '#fffdf6', 0, 0, 0, {parent: g, rad: .004}); cae(K, g, i * d * .04, .8, .3) }
    const s = tarjeta(K, 'PERMIT · FEE DUE', {x: -.2, y: 1.52, z: .1, w: .8, h: .24, col: '#d8323f', ry: -.15}); pop(K, s, d * .5); coronas(K, .55, .76, .3, 10);
    return va(M, p, [.9, 2.0, 2.6], [.2, 1.75, 2.1], [0, 1.02, 0], [.05, 1.04, 0], {fov: 34}) },
  // TÚ esperando sentada en un balde, el local abierto al medio. p.v: 'abierto' (plano alto) | 'cero' (ni un vaso vendido) | 'renta' (dos meses más de alquiler)
  async e5a_balde(M, p) { const v = p.v ?? 'abierto', d = D(p), K = kit(M), h = await obra(M); const y = await TU(M, {...h.marcas.balde, look: 'sinDelantal', expr: v === 'renta' ? 'preocupada' : 'cansada', tramos: [[0, 'sit']]});
    if (v === 'abierto') return va(M, p, [-2.6, 5.4, 7.2], [1.4, 3.6, 6.0], [-.2, .2, -.2], [.8, .5, .6], {fov: 36});
    if (v === 'cero') { const vaso = vasoCafe(K, {x: 2.15, y: 0, z: 1.5}); vaso.scale.setScalar(1.4); const t = tarjeta(K, 'CUPS SOLD: 0', {x: 1.6, y: 1.75, z: 1.25, w: .9, h: .28}); pop(K, t, .2); return va(M, p, [2.6, 1.7, 4.5], [1.9, 1.45, 3.7], [1.65, 1.0, 1.3], [1.65, 1.0, 1.3], {fov: 32}) }
    const r = ['MARCH RENT', 'APRIL RENT']; r.forEach((n, i) => { const s = sobre(K, {x: .7 + i * 1.6, y: 1.45 + i * .45, z: 1.7, texto: n}); s.rotation.x = PI / 2 - .2; s.scale.setScalar(1.6); cae(K, s, .15 + i * d * .3, 2.0, .5) });
    return va(M, p, [.3, 1.9, 5.6], [1.2, 1.7, 4.7], [1.6, 1.0, 1.6], [1.6, 1.05, 1.6], {fov: 34}) },
  // el total del costo oculto. p.v: 'pila' (fajos que se apilan) | 'maquinas' (casi tres máquinas de espresso) | 'tapado' (todo queda bajo el piso, donde nadie mira) | 'colchon' (el colchón se achica)
  async e5a_total(M, p) { const v = p.v ?? 'pila', d = D(p), K = kit(M);
    if (v === 'maquinas') { estudio(M, {fondo: '#7a3f4f'}); [-.95, 0, .95].forEach((x, i) => { const g = K.grupo(x, .75, 0, {s: .85}); if (i < 2) maquinaTu(K, {parent: g}); else { maquinaTu(K, {parent: g, color: '#9aa3b2'}) } cae(K, g, .1 + i * d * .2, 1.8, .5) }); tarjeta(K, '≈ 3 MACHINES', {x: 0, y: 1.82, z: -.2, w: 1.1, h: .26}); return va(M, p, [-.9, 1.8, 3.8], [.1, 1.65, 3.2], [0, 1.2, 0], [.05, 1.2, 0], {fov: 34}) }
    if (v === 'tapado') { await obra(M); const t = K.grupo(0, .25, -.2); const piso = K.rb(5.7, .2, 1.45, '#c9c6bd', -.3, 0, 0, {parent: t, rad: .01}); K.tick(x => { const u = ease(u01(x, .2, d * .75)); t.position.z = lerp(2.4, -.2, u); t.position.y = lerp(1.4, .1, u) }); return va(M, p, [3.0, 3.6, 4.6], [1.2, 2.9, 4.0], [0, .2, -.1], [-.2, .2, -.1], {fov: 36}) }
    if (v === 'colchon') { estudio(M, {fondo: '#f5a596'}); const y = await TU(M, {x: -.65, y: .75, z: .1, ry: .3, h: 1.0, look: 'sinDelantal', expr: 'preocupada'}); const bs = []; for (let c = 0; c < 4; c++) for (let i = 0; i < 8; i++) { const g = K.grupo(.0 + c * .3, .76 + i * .062, 0); PR.pilaBilletes(K, {parent: g, w: .26, d: .2, alto: .058}); bs.push([g, c * 8 + i, c]) } const t0 = d * .3; K.tick(t => { const u = u01(t, t0, d * .85); bs.forEach(([g, n, c]) => { const k = u01(u, (31 - n) / 32 * .9, (31 - n) / 32 * .9 + .1), fuera = n > 10; const i = n % 8; g.position.set(c * .3 + (fuera ? k * 2.2 : 0), .76 + i * .062 + (fuera ? Math.sin(k * PI) * .6 : 0), 0); g.visible = !fuera || k < 1 }) }); return va(M, p, [.6, 1.9, 3.4], [0, 1.7, 2.8], [0, 1.08, 0], [0, 1.05, 0], {fov: 34}) }
    estudio(M, {fondo: '#3b3560'}); for (let c = 0; c < 5; c++) for (let i = 0; i < 2 + c * 2; i++) { const g = K.grupo((c - 2) * .42, .76 + i * .065, 0); PR.pilaBilletes(K, {parent: g, w: .34, d: .2, alto: .06}); cae(K, g, .02 * i + c * d * .12, .9, .3) }
    return va(M, p, [1.3, 1.8, 3.2], [.2, 1.6, 2.7], [0, 1.05, 0], [.1, 1.1, 0], {fov: 34, sacude: t => t > d * .65 && t < d * .65 + .3 ? .025 : 0}) },
  // una tarde fría: RUSS cruza la calle con un café. p.v: 'cruza' | 'da' (te lo ofrece) | 'habla' | 'agujero' (mira el piso roto) | 'toma' (tomás el café) | 'blend' (lo saboreás: es tu mezcla)
  async e5a_russ_cafe(M, p) { const v = p.v ?? 'cruza', d = D(p), K = kit(M);
    if (v === 'cruza') { const h = await setDosLocales(M, {estacion: 'invierno', hora: 'atardecer', tuEtapa: 'alquiler'}); h.tu.alquiler.visible = false; const r = await RUSS(M, {x: -.6, y: .1, z: 14, delantal: false, tramos: andar(d)}); camina(r, [.6, 13.5], [.9, 6.2], 0, d); const c = vasoCafe(K, {s: 2.4}); lleva(M, r, 'left', c, [0, -.08, .1]); return va(M, p, [3.8, 2.2, 3.0], [2.4, 1.9, 1.8], [.6, 1.2, 12], [.8, 1.2, 7], {fov: 32}) }
    await obra(M); const frio = v === 'habla' || v === 'da';
    const y = await TU(M, {x: .8, y: 0, z: 1.55, ry: -1.05, look: 'sinDelantal', expr: v === 'blend' ? 'ojosCerrados' : 'cansada', tramos: [[0, v === 'toma' ? 'interact-left' : 'idle']]});
    if (v === 'blend') { const c = vasoCafe(K, {s: 1.6}); lleva(M, y, 'left', c, [0, -.02, .12]); const vp = []; for (let i = 0; i < 7; i++) vp.push(K.sp(.05, K.mat('#ffffff', {op: .5, e: '#ffffff', ei: .3}), 0, 0, 0, {seg: 8, cast: false})); K.tick(t => vp.forEach((s, i) => { const u = (t * .6 + i / 7) % 1; s.position.set(c.position.x + Math.sin(u * 6 + i) * .08, c.position.y + .4 + u * .7, c.position.z); s.scale.setScalar(.3 + u) })); cambia(M, y, 'ojosCerrados', 'feliz', d * .5);
      const cz = tarjeta(K, 'YOUR BLEND ♥', {x: .1, y: 1.75, z: 1.5, w: .65, h: .2, ry: -.5}); pop(K, cz, d * .4); return va(M, p, [-1.4, 1.6, 3.7], [-.8, 1.45, 3.1], [.7, 1.05, 1.55], [.7, 1.08, 1.55], {fov: 30}) }
    const r = await RUSS(M, {x: -.8, y: 0, z: 1.55, ry: v === 'agujero' ? 2.6 : 1.05, delantal: false, expr: v === 'agujero' ? 'preocupada' : 'feliz', tramos: [[0, v === 'da' ? 'interact-left' : 'idle']]}); const c = vasoCafe(K, {s: 1.5}); lleva(M, v === 'toma' ? y : r, 'left', c, [0, -.04, .1]);
    if (v === 'habla') { habla(M, r, 'feliz'); return va(M, p, [1.3, 1.6, 3.9], [.5, 1.45, 3.3], [-.55, 1.05, 1.55], [-.65, 1.1, 1.55], {fov: 28}) }
    if (v === 'agujero') { suma(r, t => { r.rotation.y = lerp(1.2, 2.7, ease(u01(t, 0, d * .6))) }); return va(M, p, [1.4, 2.8, 5.0], [.4, 2.4, 4.3], [-.4, .7, .8], [-.6, .55, .4], {fov: 34}) }
    if (v === 'da') return va(M, p, [.6, 2.0, 5.8], [.1, 1.75, 4.9], [-.05, 1.0, 1.55], [-.05, 1.0, 1.55], {fov: 30});
    cambia(M, y, 'neutra', 'wow', d * .5); return va(M, p, [-.2, 1.7, 4.9], [.2, 1.55, 4.1], [.2, 1.05, 1.55], [.3, 1.08, 1.55], {fov: 30}) },
};

export const TOMAS = {...T0, ...T1, ...T2, ...T3};

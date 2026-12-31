// EP06 (cleaning business, Louisville) · secciones 0–3 (COLD OPEN, THE PREMISE, LEVEL 1 · THE FIVE HUNDRED, LEVEL 2 · THE SPRAY BOTTLE). Tomas e6a_*.
// Cada toma: async (M, p) => ({dur, camara(t)}); la cámara se mueve según t / p.dur. Determinista. Elenco, sets y cámaras: ep06_comun.js.
import {kit, P, rnd, PR, luz, ySentado, cargarFuentes, texCartel, cara, caras, u01, D, ease, lerp, va, pop, cae, suma, lleva, estudio, acostar,
  setAgencia, setLois, setVereda, setSofa, setMapa, setCocina, toma, LIMPIO,
  TU, GAIL, LOIS, TASHA, PIEDRA, rociador, rocio, aspiradora, caddy, guantes, balde, trapeador, linterna, billete100, volante, credencial, frascoAlmendras, iman, senator, celular, cajaZapatos, sobre} from './ep06_comun.js';

const PI = Math.PI;
// ---------------------------------------------------------------- utilidades
function habla(M, o, base = 'neutra', desde = 0, hasta = 99) { const f = caras(M, o, [base, 'hablando']); kit(M).tick(t => f(t > desde && t < hasta && Math.floor(t * 7.5) % 2 ? 'hablando' : base)) }
function cambia(M, o, a, b, t0) { const f = caras(M, o, [a, b]); kit(M).tick(t => f(t < t0 ? a : b)) }
// cartel plano con texto (mira a +z)
function rot(K, lineas, w, h, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, rx: o.rx, rz: o.rz, parent: o.parent}); K.rb(w, h, .04, o.fondo ?? '#fff8ec', 0, 0, 0, {parent: g, rad: .02}); K.panel(w * .94, h * .88, texCartel(K, [].concat(lineas).map(t => ({t, col: o.col ?? P.tinta})), {w: 1000, h: Math.round(1000 * h * .88 / (w * .94)), margen: .92}), 0, 0, .022, {parent: g, alpha: true, ei: o.ei ?? .35}); return g }
// mano de inserto (manga + mano); apunta hacia -x local
function mano(K, {x = 0, y = 0, z = 0, ry = 0, rz = 0, s = 1, manga = '#ffd23f', piel = '#d99a72', parent} = {}) { const g = K.grupo(x, y, z, {ry, rz, s, ...(parent ? {parent} : {})}), p = {parent: g};
  K.rb(.62, .17, .19, manga, .42, 0, 0, {...p, rad: .05}); K.rb(.05, .19, .21, '#2fc0b0', .12, 0, 0, {...p, rad: .012}); K.rb(.2, .12, .18, piel, 0, 0, 0, {...p, rad: .045}); K.rb(.09, .055, .15, piel, -.12, -.025, 0, {...p, rad: .022}); K.rb(.09, .05, .05, piel, -.06, .065, .07, {...p, rad: .02}); return g }
// billete chico con el monto escrito (acostado)
function bill(K, txt, {x = 0, y = 0, z = 0, ry = 0, s = 1} = {}) { const g = K.grupo(x, y, z, {ry, s}); K.rb(.36, .008, .17, '#8ecfa2', 0, .005, 0, {parent: g, rad: .003}); K.panel(.34, .15, texCartel(K, [{t: txt, col: '#1f5c3a'}], {w: 680, h: 300, fondo: '#a9e0ba', borde: ['#2f7d4f', 14]}), 0, .0105, 0, {parent: g, rx: -PI / 2, ei: .25}); return g }
// bidón de nafta chico
function bidon(K, {x = 0, y = 0, z = 0, s = 1, ry = 0, parent} = {}) { const g = K.grupo(x, y, z, {s, ry, ...(parent ? {parent} : {})}); K.rb(.3, .34, .16, P.rojo, 0, .17, 0, {parent: g, rad: .05}); K.to(.06, .016, P.rojo, -.05, .36, 0, {parent: g}); K.cy(.022, .1, P.tinta, .11, .39, 0, {parent: g, rz: -.5}); rot(K, 'GAS', .2, .11, {parent: g, y: .17, z: .095, fondo: '#ffd23f'}); return g }
// folleto de seguro (tríptico parado)
function folleto(K, {x = 0, y = 0, z = 0, ry = 0, s = 1} = {}) { const g = K.grupo(x, y, z, {ry, s}); rot(K, ['LIABILITY', 'INSURANCE', '$51 / MO'], .48, .62, {parent: g, y: .31, fondo: '#dbe9ff', col: '#2d4f8a', rx: -.12}); return g }
function llave(K, {x = 0, y = 0, z = 0, ry = 0, s = 1, parent} = {}) { const g = K.grupo(x, y, z, {ry, s, ...(parent ? {parent} : {})}); K.to(.055, .018, '#c9ccd4', -.09, 0, 0, {parent: g, rx: PI / 2, m: .8}); K.rb(.17, .018, .028, '#c9ccd4', .03, 0, 0, {parent: g, rad: .006, m: .8}); for (const d of [.06, .1]) K.bx(.02, .018, .035, '#c9ccd4', d, 0, .025, {parent: g, m: .8}); K.rb(.07, .022, .08, '#2fc0b0', -.2, 0, 0, {parent: g, rad: .01}); return g }
// perro de cajas (mira a +x); g.cola se mueve sola
function perro(K, {x = 0, y = 0, z = 0, ry = 0, s = 1} = {}) { const g = K.grupo(x, y, z, {ry, s}), p = {parent: g}, c = '#c9834a', o = '#8a5432';
  K.rb(.55, .28, .28, c, 0, .36, 0, {...p, rad: .11}); for (const a of [-.2, .18]) for (const b of [-.09, .09]) K.rb(.08, .25, .08, c, a, .13, b, {...p, rad: .03});
  K.rb(.27, .26, .26, c, .31, .57, 0, {...p, rad: .09}); K.rb(.16, .11, .15, '#e8c9a0', .47, .52, 0, {...p, rad: .04}); K.sp(.03, P.tinta, .555, .55, 0, p); for (const s2 of [-1, 1]) { K.rb(.07, .18, .05, o, .28, .57, s2 * .155, {...p, rad: .025, rx: -s2 * .25}); K.sp(.022, P.tinta, .435, .62, s2 * .07, p) }
  const cola = K.grupo(-.27, .45, 0, {parent: g}); K.rb(.06, .22, .06, o, -.05, .09, 0, {parent: cola, rad: .025, rz: .6}); K.tick(t => { cola.rotation.x = Math.sin(t * 14) * .5 }); g.boca = [.56, .47, 0]; return g }
// puerta de inserto con número (seis casas de enero)
function puerta(K, x, y, z, n, col) { const g = K.grupo(x, y, z); K.rb(.5, .86, .06, '#fdfaf2', 0, .43, -.02, {parent: g, rad: .012}); K.rb(.4, .76, .05, col, 0, .39, .02, {parent: g, rad: .012}); K.sp(.028, P.dorado, .13, .36, .06, {parent: g, m: .8}); rot(K, String(n), .17, .17, {parent: g, y: .6, z: .06}); return g }
// sentado en la mesa de la cocina de noche (la de Tasha)
async function cocina(M, o = {}, tuO = {}) { const h = await setCocina(M, o); let y = null; if (tuO !== false) y = await TU(M, {...h.marcas.tu, look: 'casa', tramos: [[0, 'sit']], ...tuO}); return {...h, y} }
// la cocina de Lois con TÚ detrás de la isla
async function isla(M, o = {}, tuO = {}) { const h = await setLois(M, o); let y = null; if (tuO !== false) y = await TU(M, {...h.marcas.tu, ...tuO}); return {...h, y} }

// ---------------------------------------------------------------- COLD OPEN
const T0 = {
  // reloj de la agencia: la aguja salta de 4:54 a 4:55 con sacudón
  async e6a_reloj(M, p) { const h = await setAgencia(M, {reloj: [4, 54]}); kit(M).tick(t => h.piezas.reloj.hora(4, t < .4 ? 54 : 55)); return va(M, p, [1.35, 2.15, .3], [1.6, 2.28, -1.2], [1.65, 2.3, -3.1], [1.65, 2.3, -3.1], {fov: 30, sacude: t => t > .4 && t < .65 ? .02 : 0}) },
  // la mano de TÚ deja la credencial de FRONT DESK sobre el escritorio
  async e6a_credencial(M, p) { const h = await setAgencia(M, {}), K = kit(M), d = D(p); const g = K.grupo(-.2, .76, .2); credencial(K, {parent: g, s: 1.15, ry: .15}); const m = mano(K, {x: -.1, y: .8, z: .42, ry: -1.35, s: .9});
    K.tick(t => { const u = ease(u01(t, .05, d * .45)), w = ease(u01(t, d * .6, d)); g.position.set(-.2, lerp(1.15, .762, u), lerp(.6, .2, u)); m.position.set(-.16 + w * .05, lerp(1.19, .8, u) + w * .2, lerp(.82, .42, u) + w * .5) });
    return va(M, p, [-.7, 1.85, 1.6], [-.4, 1.6, 1.25], [-.2, .8, .15], [-.2, .76, .2], {fov: 34, sacude: t => Math.abs(t - d * .45) < .12 ? .012 : 0}) },
  // GAIL en su escritorio. v: 'anteojos' (los baja) | 'rie' | 'almendra' (se ríe con la almendra a medio camino) | 'burla' (pregunta con qué) | 'seria' (deja de reírse)
  async e6a_gail(M, p) { const v = p.v ?? 'anteojos', K = kit(M), d = D(p), h = await setAgencia(M, {credencial: true});
    const g = await GAIL(M, {...h.marcas.gail, expr: v === 'seria' ? 'feliz' : v === 'anteojos' ? 'neutra' : 'feliz', tramos: [[0, 'sit']]});
    if (v === 'anteojos') { K.tick(t => g.userData.anteojos.bajar(.55 * ease(u01(t, .1, d * .5)))); return toma(M, p, 'agencia.cara', {k: 1.05, dy: .04}) }
    if (v === 'seria') { g.userData.anteojos.bajar(.3); cambia(M, g, 'feliz', 'shock', d * .3); return va(M, p, [-.4, 1.45, 2.0], [-.18, 1.4, 1.55], [0, 1.16, -.7], [0, 1.17, -.7], {fov: 30}) }
    g.userData.anteojos.bajar(.3); const a = K.grupo(-.27, .98, -.35); K.sp(.042, '#b8763e', 0, 0, 0, {parent: a, s: [.8, 1.25, .6]}); K.rb(.07, .07, .06, '#e3a87e', -.01, -.06, -.01, {parent: a, rad: .025}); K.rb(.08, .2, .07, '#7a3f6b', -.05, -.17, -.05, {parent: a, rad: .03, rz: .35});
    K.tick(t => { const u = ease(u01(t, 0, d * .7)); a.position.set(lerp(-.34, -.17, u), lerp(.9, 1.0, u), -.4) });
    if (v === 'burla') { habla(M, g, 'feliz'); await TU(M, {x: -1.05, y: 0, z: .75, ry: 2.2, look: 'oficina', expr: 'neutra'}); return va(M, p, [.9, 1.75, 2.8], [.6, 1.65, 2.3], [-.25, 1.15, -.4], [-.2, 1.18, -.5], {fov: 32}) }
    habla(M, g, 'feliz'); suma(g, t => { g.position.y = h.marcas.gail.y + Math.abs(Math.sin(t * 11)) * .035; g.rotation.z = Math.sin(t * 5.5) * .04 });
    if (v === 'almendra') return va(M, p, [-.6, 1.45, 1.9], [-.35, 1.4, 1.5], [0, 1.13, -.7], [0, 1.14, -.7], {fov: 30});
    return va(M, p, [.7, 1.6, 2.3], [.45, 1.5, 1.75], [0, 1.15, -.65], [0, 1.18, -.7], {fov: 30, sacude: () => .004}) },
  // TÚ muestra los cinco billetes de cien en abanico
  async e6a_billetes(M, p) { const h = await setAgencia(M, {}), K = kit(M); await TU(M, {x: -1.2, y: 0, z: .75, ry: .45, look: 'oficina', expr: 'canchera', tramos: [[0, 'interact-right']]});
    const g = K.grupo(-.55, .72, 1.45, {ry: .25, s: .8}); for (let i = 0; i < 5; i++) { const b = K.grupo(0, 0, i * .012, {parent: g, rz: (i - 2) * -.24}); billete100(K, {parent: b, rx: PI / 2, y: .1, ry: PI / 2, s: .85}); pop(K, b, .03 + i * .07, .2) }
    return va(M, p, [-.25, 1.6, 4.0], [-.45, 1.45, 3.4], [-.9, 1.05, 1.0], [-.9, 1.07, 1.0], {fov: 30}) },
  // el cajón de Gail. v: 'cierra' (se ve algo amarillo y la mano lo cierra de golpe) | 'cerrado' (empuje hasta el cajón, asoma una punta amarilla)
  async e6a_cajon(M, p) { const v = p.v ?? 'cierra', h = await setAgencia(M, {cajon: v === 'cierra' ? 1 : 0, credencial: true}), K = kit(M), d = D(p);
    if (v === 'cierra') { const m = mano(K, {x: 1.5, y: .63, z: .35, ry: -PI / 2, manga: '#7a3f6b', piel: '#e3a87e'}); const t1 = d * .5;
      K.tick(t => { const u = u01(t, t1, t1 + .22); h.piezas.cajon.abrir(1 - u * u); m.position.set(1.58, .62, lerp(.45, .06, u * u)) });
      return va(M, p, [2.7, 2.1, 1.4], [2.45, 1.9, 1.05], [1.55, .55, -.1], [1.55, .57, -.12], {fov: 30, sacude: t => t > t1 + .2 && t < t1 + .42 ? .025 : 0}) }
    K.rb(.17, .05, .02, LIMPIO.oro, 1.66, .655, -.268, {rad: .006, rz: -.2, e: LIMPIO.oro, ei: .25});
    return va(M, p, [2.3, 1.25, 1.5], [1.95, .9, .65], [1.55, .62, -.25], [1.62, .63, -.27], {fov: 30}) },
  // destellos de los tres costos. v: 'spray' (el rociador sube y rocía) | 'capo' (capó levantado, humo) | 'calendario' (un día rodeado) | 'rociador' (rociador solo girando)
  async e6a_destello(M, p) { const v = p.v ?? 'rociador', d = D(p);
    const K = estudio(M, {fondo: {rociador: '#3d6fa8', capo: '#7a3f4f', calendario: '#3f7a5c', spray: '#5b3f8f'}[v]});
    if (v === 'rociador' || v === 'spray') { const g = rociador(K, {x: 0, y: .75, z: 0, s: v === 'spray' ? 2.2 : 1.9});
      if (v === 'rociador') { pop(K, g, 0, .2); K.tick(t => { g.rotation.y = -.7 + t * .9 }); return va(M, p, [.15, 1.45, 1.65], [0, 1.35, 1.3], [0, 1.04, 0], [0, 1.06, 0], {fov: 34}) }
      g.rotation.y = .2; cae(K, g, 0, .9, .45); rocio(K, {desde: [.22, 1.35, .02], hasta: [.85, 1.18, .2], veces: [.55, 1.1, 1.65], n: 50, ancho: .3});
      return va(M, p, [-.2, 1.5, 2.2], [.2, 1.45, 1.75], [.15, 1.08, 0], [.22, 1.12, 0], {fov: 34, sacude: t => t > .42 && t < .55 ? .015 : 0}) }
    if (v === 'capo') { K.rb(1.9, .45, 1.0, '#7fb6d9', 0, .98, -.1, {rad: .14}); K.bx(1.2, .04, .7, '#23252d', 0, 1.2, -.1); K.rb(.3, .14, .3, '#4a4f5e', -.3, 1.26, -.1, {rad: .03}); K.rb(.22, .14, .2, '#1d1f27', .25, 1.26, .05, {rad: .02});
      const c = K.grupo(0, 1.21, -.6); K.rb(1.5, .07, .8, '#7fb6d9', 0, 0, .4, {parent: c, rad: .03}); K.tick(t => { c.rotation.x = -ease(u01(t, 0, .4)) * 1.05 });
      const r = rnd(9); for (let i = 0; i < 14; i++) { const s = K.sp(.06 + r() * .05, K.mat('#e9e6f0', {op: .55, r: 1}), 0, 0, 0, {cast: false}); const x = (r() - .5) * .7, f = r(); K.tick(t => { const u = (t * .8 + f) % 1; s.position.set(x + Math.sin(t * 3 + i) * .05, 1.3 + u * .9, .05); s.scale.setScalar(.5 + u) }) }
      return va(M, p, [.9, 2.3, 3.6], [.3, 2.15, 3.0], [0, 1.35, 0], [0, 1.4, 0], {fov: 34}) }
    const c = K.grupo(0, 1.22, .1); K.rb(1.15, .95, .05, '#fffdf6', 0, 0, 0, {parent: c, rad: .03}); K.rb(1.15, .2, .06, P.rojo, 0, .4, .005, {parent: c, rad: .02}); rot(K, 'THIS YEAR', .7, .15, {parent: c, y: .4, z: .045, fondo: P.rojo, col: '#ffffff'});
    for (let f = 0; f < 4; f++) for (let i = 0; i < 6; i++) K.rb(.13, .11, .012, '#d8dce6', -.425 + i * .17, .17 - f * .16, .032, {parent: c, rad: .008});
    const aro = K.to(.11, .018, P.rojo, .085, -.15, .06, {parent: c, e: P.rojo, ei: .4}); pop(K, aro, d * .35, .3);
    return va(M, p, [-.5, 1.75, 3.2], [.1, 1.6, 2.5], [0, 1.45, 0], [.05, 1.42, 0], {fov: 34}) },
  // TÚ sale a la vereda con un balde; cartel del título
  async e6a_sale(M, p) { const h = await setVereda(M, {}), K = kit(M), d = D(p); h.piezas.casas[1].abrir(.85);
    const y = await TU(M, {x: .35, y: .28, z: -.9, ry: 0, expr: 'canchera', tramos: [[0, 'walk'], [d * .55, 'idle']]}); suma(y, t => { const u = u01(t, 0, d * .55); y.position.set(.35, lerp(.28, .03, u01(t, d * .3, d * .5)), lerp(-.9, .85, u)) });
    const b = K.grupo(0, 0, 0); balde(K, {parent: b, color: LIMPIO.turquesa, s: .9}); lleva(M, y, 'left', b, [0, -.3, .05]);
    const c = rot(K, ['$500 AND A', 'SPRAY BOTTLE'], 2.0, .72, {x: .35, y: 2.55, z: .2, fondo: '#ffd23f'}); pop(K, c, d * .5, .4);
    return va(M, p, [1.8, 1.9, 6.4], [.5, 1.75, 5.4], [.35, 1.45, -.2], [.35, 1.55, 0], {fov: 34}) },
};

// ---------------------------------------------------------------- THE PREMISE
const T1 = {
  // flashback: TÚ en la recepción. v: 'general' (dos teléfonos sonando y la pila que no baja) | 'dos' (dos tubos a la vez) | 'pila' (la pila crece otra vez) | 'cartel' (cartel GAIL PRUITT INSURANCE)
  async e6a_recepcion(M, p) { const v = p.v ?? 'general', K = kit(M), d = D(p), h = await setAgencia(M, {papeles: 10});
    if (v === 'cartel') { return va(M, p, [.6, 2.0, 2.8], [.2, 2.2, 1.7], [0, 2.1, -3.0], [.05, 2.35, -3.1], {fov: 34}) }
    const y = await TU(M, {...h.marcas.recepcion, look: 'oficina', expr: v === 'pila' ? 'cansada' : 'preocupada', tramos: [[0, 'sit']]});
    h.piezas.telefonos[0].sonar(0); h.piezas.telefonos[1].sonar(.4);
    if (v === 'dos') { for (const [i, s] of [[0, 'left'], [1, 'right']]) { const t = K.grupo(0, 0, 0); K.rb(.06, .24, .07, i ? '#e8505f' : '#2b2f3d', 0, 0, 0, {parent: t, rad: .022}); for (const q of [-1, 1]) K.rb(.08, .08, .08, i ? '#e8505f' : '#2b2f3d', 0, q * .11, .015, {parent: t, rad: .025}); lleva(M, y, s, t, [0, .16, .05]) } habla(M, y, 'preocupada'); return va(M, p, [-2.4, 1.65, 2.0], [-2.85, 1.55, 1.45], [-3.0, 1.1, -.6], [-3.02, 1.12, -.6], {fov: 32}) }
    if (v === 'pila') { K.tick(t => h.piezas.carpetas(Math.floor(lerp(4, 14.9, u01(t, .1, d * .8))))); return va(M, p, [-1.4, 1.9, 1.9], [-1.8, 1.65, 1.4], [-2.65, 1.1, -.35], [-2.6, 1.15, -.35], {fov: 34}) }
    return toma(M, p, 'agencia.recepcion') },
  // TÚ y su viejo sueldo. v: 'hora' (tarjeta $16) | 'anio' (calendario de 12 meses) | 'salud' (carnet de obra social) | 'silla' (la silla se vence a la izquierda) | 'muerde' (suena el teléfono mientras mastica)
  async e6a_sueldo(M, p) { const v = p.v ?? 'hora', K = kit(M), d = D(p), h = await setAgencia(M, {papeles: 11});
    const y = await TU(M, {...h.marcas.recepcion, look: 'oficina', expr: v === 'hora' ? 'neutra' : v === 'silla' ? 'preocupada' : 'feliz', tramos: [[0, 'sit']]});
    if (v === 'hora') { const c = rot(K, ['$16', 'AN HOUR'], .62, .5, {x: -3.0, y: 1.98, z: -.5, fondo: '#ffd23f'}); pop(K, c, .1); return va(M, p, [-2.2, 1.9, 3.0], [-2.7, 1.75, 2.4], [-3.0, 1.35, -.5], [-3.0, 1.4, -.5], {fov: 32}) }
    if (v === 'anio') { const M3 = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC']; M3.forEach((m, i) => { const c = rot(K, m, .24, .18, {x: -3.0 + (i % 4 - 1.5) * .29, y: 2.25 - Math.floor(i / 4) * .22, z: -.6, fondo: '#ffffff', col: '#2d4f8a'}); pop(K, c, .05 + i * d * .045, .2) }); return va(M, p, [-3.6, 1.9, 3.0], [-3.2, 1.8, 2.5], [-3.0, 1.55, -.6], [-3.0, 1.58, -.6], {fov: 32}) }
    if (v === 'salud') { const g = K.grupo(-2.3, 1.08, .15, {ry: -.2}); rot(K, ['HEALTH PLAN', '+ MEMBER'], .5, .3, {parent: g, fondo: '#2fc0b0', col: '#ffffff'}); pop(K, g, .1); K.tick(t => { g.position.y = 1.1 + Math.sin(t * 3) * .02 }); return va(M, p, [-1.7, 1.75, 2.7], [-2.2, 1.65, 2.2], [-2.7, 1.14, -.3], [-2.68, 1.14, -.3], {fov: 32}) }
    if (v === 'silla') { suma(y, t => { const u = ease(u01(t, .1, d * .7)); y.rotation.z = u * .3; y.position.x = h.marcas.recepcion.x - u * .18; h.piezas.silla.rotation.z = .09 + u * .2 }); return va(M, p, [-3.0, 1.45, 2.9], [-3.1, 1.3, 2.3], [-3.1, .85, -.7], [-3.15, .85, -.7], {fov: 34}) }
    h.piezas.telefonos[1].sonar(.2); const s = K.grupo(0, 0, 0); K.rb(.16, .05, .12, '#e9c27a', 0, 0, 0, {parent: s, rad: .02}); K.bx(.17, .016, .13, '#6fbf5a', 0, .032, 0, {parent: s}); K.rb(.16, .045, .12, '#e9c27a', 0, .064, 0, {parent: s, rad: .02});
    lleva(M, y, 'right', s, [.04, .12, .1]); habla(M, y, 'neutra'); return va(M, p, [-2.5, 1.6, 2.2], [-2.75, 1.5, 1.75], [-2.85, 1.12, -.55], [-2.85, 1.12, -.55], {fov: 32}) },
  // el baño de una amiga. v: 'sucio' (mugre y TÚ con guantes) | 'billete' (la amiga te paga en mano) | 'brilla' (un barrido lo deja brillante) | 'sonrie' (TÚ sonríe)
  async e6a_bano(M, p) { const v = p.v ?? 'sucio', d = D(p); const K = estudio(M, {fondo: '#cdeaf0', mesa: '#dfe6ec'});
    for (let i = -6; i <= 6; i++) K.bx(.012, 2.6, .012, '#a8c6d0', i * .42, 1.9, -1.02, {cast: false}); for (let j = 0; j < 7; j++) K.bx(5.2, .012, .012, '#a8c6d0', 0, .9 + j * .36, -1.02, {cast: false}); K.bx(5.2, 2.7, .05, '#e8f6f8', 0, 1.95, -1.07, {cast: false});
    // bacha, espejo y canilla
    K.rb(1.15, .24, .6, P.blanco, .25, .9, -.55, {rad: .1, r: .15}); K.rb(.8, .02, .38, '#bcd5df', .25, 1.025, -.52, {rad: .008}); K.cy(.03, .2, P.acero, .25, 1.12, -.8, {m: .85}); K.rb(.05, .05, .2, P.acero, .25, 1.22, -.72, {m: .85});
    K.rb(.9, .9, .05, '#c98d5a', .25, 1.85, -1.0, {rad: .06}); K.rb(.78, .78, .02, K.mat('#dff3ff', {r: .08, m: .4}), .25, 1.85, -.965, {rad: .04});
    const r = rnd(17), mugre = []; for (let i = 0; i < 22; i++) { const enBacha = i < 8, s = K.sp(.035 + r() * .05, K.mat('#8a7a3f', {r: 1, op: .85}), enBacha ? .25 + (r() - .5) * .8 : -.1 + r() * .75, enBacha ? 1.04 : 1.55 + r() * .6, enBacha ? -.52 + (r() - .5) * .3 : -.945, {s: enBacha ? [1.3, .15, 1] : [1.2, .9, .12], cast: false}); s.userData.x0 = s.position.x; mugre.push(s) }
    const chispas = []; for (let i = 0; i < 7; i++) { const g = K.grupo(-.3 + r() * 1.15, 1.15 + r() * 1.0, -.4); for (const a of [0, PI / 2]) K.co(.018, .1, '#fff3b0', 0, 0, 0, {parent: g, rz: a, e: '#ffe27a', ei: 2}); for (const a of [0, PI / 2]) K.co(.018, .1, '#fff3b0', 0, 0, 0, {parent: g, rz: a + PI, e: '#ffe27a', ei: 2}); g.visible = false; chispas.push(g) }
    const y = await TU(M, {x: -.9, y: .75, z: -.1, ry: .55, h: 1.05, expr: v === 'sucio' ? 'preocupada' : v === 'billete' ? 'wow' : 'feliz', tramos: [[0, v === 'sucio' || v === 'brilla' ? 'interact-right' : 'idle']]});
    if (v === 'sucio') return va(M, p, [1.2, 2.0, 3.4], [.4, 1.85, 2.8], [-.1, 1.35, -.4], [-.1, 1.38, -.4], {fov: 34});
    const limpia = (t0, t1) => K.tick(t => { const x = lerp(-.6, 1.2, u01(t, t0, t1)); mugre.forEach(s => { s.visible = s.userData.x0 > x }); chispas.forEach((c, i) => { c.visible = c.position.x < x && Math.sin(t * 7 + i * 2) > -.4; c.rotation.z = t * 2 }) });
    if (v === 'billete') { limpia(-2, -1); y.position.x = -.65; const m = mano(K, {x: .7, y: 1.3, z: .45, manga: '#8b5fd0', piel: '#a86f50', s: .8}), g = K.grupo(0, 0, 0); billete100(K, {parent: g, s: 1.2, rx: PI / 2}); K.tick(t => { const u = ease(u01(t, .1, d * .55)); m.position.set(lerp(1.5, .15, u), 1.3, .45); g.position.set(lerp(1.3, -.05, u), 1.32, .45) });
      return va(M, p, [.5, 1.75, 3.1], [0, 1.6, 2.6], [-.25, 1.3, .1], [-.2, 1.3, .1], {fov: 34}) }
    if (v === 'brilla') { const pano = K.rb(.18, .24, .07, '#2fc0b0', 0, 1.6, -.6, {rad: .03}); limpia(.15, d * .7); K.tick(t => { const u = u01(t, .15, d * .7); pano.position.set(lerp(-.55, 1.1, u), 1.55 + Math.sin(t * 14) * .25 * (u < 1 ? 1 : 0), -.6) });
      return va(M, p, [-.2, 1.85, 3.2], [.4, 1.75, 2.6], [0, 1.45, -.5], [.15, 1.45, -.5], {fov: 34}) }
    limpia(-2, -1); y.userData.ent && cambia(M, y, 'feliz', 'canchera', d * .5); return va(M, p, [-.2, 1.75, 2.5], [-.55, 1.65, 1.9], [-.8, 1.45, -.1], [-.82, 1.47, -.1], {fov: 32}) },
  // GAIL, que no es cruel. v: 'oficina' (almendra, firma y teléfono a la vez) | 'ensena' (te enseña la oficina) | 'sopa' (te trae sopa con gripe) | 'frasco' (el frasco de almendras) | 'cajon' (todo lo demás en un cajón)
  async e6a_gailp(M, p) { const v = p.v ?? 'oficina', K = kit(M), d = D(p), h = await setAgencia(M, {papeles: 8, cajon: 0});
    if (v === 'frasco') { const g = await GAIL(M, {...h.marcas.gail, expr: 'feliz', tramos: [[0, 'sit']]}); const a = K.grupo(0, 0, 0); K.sp(.032, '#b8763e', 0, 0, 0, {parent: a, s: [.8, 1.25, .6]}); K.tick(t => { const u = ease(u01(t, .2, d * .8)); a.position.set(lerp(-.62, -.1, u), lerp(.9, 1.3, u) + Math.sin(u * PI) * .12, lerp(.08, -.4, u)) });
      return va(M, p, [-1.2, 1.7, 1.7], [-.95, 1.55, 1.3], [-.35, 1.12, -.3], [-.4, 1.08, -.25], {fov: 34}) }
    if (v === 'cajon') { const g = await GAIL(M, {...h.marcas.gailParada, x: .75, z: -.55, ry: .85, expr: 'canchera', tramos: [[0, 'interact-right']]}); const r = rnd(6), cj = h.piezas.cajon.grupo; h.piezas.cajon.iman.visible = false; for (let i = 0; i < 16; i++) K.rb(.04 + r() * .12, .03 + r() * .08, .03 + r() * .1, ['#e8505f', '#4f8fe0', '#8b6fd6', '#fbfaf2', '#6fbf5a'][i % 5], (r() - .5) * .48, .06 + r() * .06, (r() - .5) * .34, {parent: cj, rad: .012, rz: r() - .5});
      K.tick(t => h.piezas.cajon.abrir(ease(u01(t, .1, d * .45)))); return va(M, p, [3.0, 2.3, 2.6], [2.6, 2.05, 2.0], [1.15, 1.0, -.3], [1.2, .96, -.25], {fov: 34}) }
    if (v === 'ensena') { const g = await GAIL(M, {x: -3.95, y: 0, z: -.45, ry: .65, expr: 'feliz', tramos: [[0, 'interact-right']]}); await TU(M, {...h.marcas.recepcion, look: 'oficina', expr: 'feliz', tramos: [[0, 'sit']]}); habla(M, g, 'feliz');
      return va(M, p, [-2.6, 1.95, 3.4], [-3.0, 1.8, 2.8], [-3.45, 1.12, -.55], [-3.45, 1.15, -.55], {fov: 32}) }
    if (v === 'sopa') { const y = await TU(M, {...h.marcas.recepcion, look: 'oficina', expr: 'cansada', tramos: [[0, 'sit']]}); K.rb(.5, .25, .34, '#7fc4e8', -3.04, .98, -.64, {rad: .1}); const g = await GAIL(M, {x: -4.0, y: 0, z: .1, ry: .8, expr: 'preocupada', tramos: [[0, 'walk'], [d * .5, 'interact-left']]}); suma(g, t => { const u = ease(u01(t, 0, d * .55)); g.position.set(lerp(-4.7, -3.9, u), 0, lerp(.9, .15, u)) });
      const s = K.grupo(0, 0, 0); K.cy(.11, .09, '#4f8fe0', 0, 0, 0, {parent: s, r2: .15}); K.cy(.135, .012, '#f2a93c', 0, .04, 0, {parent: s}); for (let i = 0; i < 3; i++) { const v2 = K.sp(.025, K.mat('#ffffff', {op: .5}), 0, 0, 0, {parent: s, cast: false}); K.tick(t => { const u = (t * .7 + i / 3) % 1; v2.position.set(Math.sin(t * 3 + i * 2) * .03, .08 + u * .25, 0); v2.scale.setScalar(.5 + u) }) }
      lleva(M, g, 'left', s, [.06, .06, .14]); return va(M, p, [-2.4, 1.95, 3.8], [-2.9, 1.8, 3.1], [-3.45, 1.05, -.3], [-3.45, 1.08, -.35], {fov: 34}) }
    const g = await GAIL(M, {...h.marcas.gail, expr: 'neutra', tramos: [[0, 'sit']]}); const a = K.grupo(0, 0, 0); K.sp(.032, '#b8763e', 0, 0, 0, {parent: a, s: [.8, 1.25, .6]}); lleva(M, g, 'right', a, [.02, .02, .07]);
    const b = K.grupo(0, 0, 0); K.cy(.012, .2, '#2b2f3d', 0, 0, 0, {parent: b, rz: .5}); lleva(M, g, 'left', b, [0, -.02, .08]); const hoja = K.rb(.3, .006, .38, '#ffffff', .25, .757, -.02, {rad: .002}); habla(M, g, 'neutra'); h.piezas.telefonos[1].sonar(0); suma(g, t => { g.rotation.y = Math.sin(t * 4) * .18 });
    return va(M, p, [-.9, 1.75, 2.5], [-.4, 1.6, 2.0], [0, 1.1, -.5], [0, 1.12, -.55], {fov: 32}) },
  // GAIL abre la boca, mira el cajón. v: 'habla' | 'cajon' (mira el cajón y la cierra)
  async e6a_duda(M, p) { const v = p.v ?? 'habla', d = D(p), h = await setAgencia(M, {credencial: true}); const g = await GAIL(M, {...h.marcas.gail, expr: 'preocupada', tramos: [[0, 'sit']]});
    if (v === 'habla') { habla(M, g, 'preocupada', .1, d * .85); return va(M, p, [-.35, 1.45, 1.6], [-.15, 1.4, 1.2], [0, 1.17, -.7], [0, 1.18, -.7], {fov: 30}) }
    cambia(M, g, 'preocupada', 'ojosCerrados', d * .7); suma(g, t => { g.rotation.y = ease(u01(t, 0, d * .4)) * .75 - ease(u01(t, d * .65, d)) * .3 }); return va(M, p, [-.9, 1.75, 2.9], [-.5, 1.65, 2.3], [.6, 1.0, -.5], [.55, 1.0, -.5], {fov: 34}) },
  // TÚ, con la mochila puesta, camina a la puerta sin frenar. v: 'sale' | 'frente' (habla por encima del hombro)
  async e6a_puerta(M, p) { const v = p.v ?? 'sale', d = D(p), h = await setAgencia(M, {credencial: true}); await GAIL(M, {...h.marcas.gail, expr: 'preocupada', tramos: [[0, 'sit']]});
    const y = await TU(M, {x: 1.9, y: 0, z: -.4, expr: 'canchera', tramos: [[0, 'walk']]});
    if (v === 'frente') { suma(y, t => { const u = u01(t, 0, d); y.position.set(lerp(1.7, 2.3, u), 0, lerp(.2, -.6, u)); y.rotation.y = .1 }); habla(M, y, 'canchera'); return va(M, p, [2.2, 1.7, 2.7], [2.5, 1.55, 1.9], [2.05, 1.2, -.3], [2.15, 1.22, -.5], {fov: 32}) }
    suma(y, t => { const u = u01(t, 0, d); y.position.set(lerp(1.5, 3.1, u), 0, lerp(.2, -2.0, u)); y.rotation.y = 2.5 }); return va(M, p, [-.4, 2.2, 3.8], [.5, 2.0, 3.0], [1.8, 1.1, -.9], [2.3, 1.1, -1.3], {fov: 36}) },
  // GAIL queda sola. v: 'credencial' (acomoda la credencial devuelta) | 'cara' | 'habla' (te avisa que guardes los recibos)
  async e6a_sola(M, p) { const v = p.v ?? 'credencial', K = kit(M), d = D(p), h = await setAgencia(M, {credencial: true, reloj: [4, 57]});
    const g = await GAIL(M, {...h.marcas.gail, expr: v === 'habla' ? 'neutra' : 'preocupada', tramos: [[0, v === 'credencial' ? 'interact-left' : 'sit']]});
    if (v === 'credencial') { g.position.set(0, ySentado(.62), -.72); const m = mano(K, {x: -.1, y: .8, z: -.25, ry: PI / 2 + .3, manga: '#7a3f6b', piel: '#e3a87e', s: .8}), c = h.piezas.credencial; K.tick(t => { const u = ease(u01(t, .2, d * .75)); c.rotation.y = lerp(.55, 0, u); c.position.x = lerp(-.28, -.2, u); m.position.set(c.position.x + .03, .8, -.02) });
      return va(M, p, [-.7, 2.05, 2.3], [-.45, 1.85, 1.9], [-.1, 1.0, -.35], [-.1, 1.02, -.4], {fov: 34}) }
    if (v === 'habla') { habla(M, g, 'neutra'); g.userData.anteojos.bajar(.3); return va(M, p, [.6, 1.45, 1.7], [.3, 1.4, 1.25], [0, 1.17, -.7], [0, 1.18, -.7], {fov: 30}) }
    return va(M, p, [.3, 2.0, 4.2], [.2, 1.8, 3.4], [.1, 1.1, -.6], [0, 1.12, -.65], {fov: 32}) },
  // la caja de zapatos de los recibos. v: 'caen' | 'llena' (se llena) | 'tres' (TÚ con la caja en la mesa)
  async e6a_zapatos(M, p) { const v = p.v ?? 'caen', d = D(p);
    if (v === 'tres') { const h = await cocina(M, {}, {expr: 'canchera'}), K = kit(M); const c = cajaZapatos(K, {x: 0, y: .75, z: .12, s: 1.15, ry: -.2}); pop(K, c, .05); return va(M, p, [.7, 1.85, 2.6], [.2, 1.7, 2.1], [0, 1.05, -.2], [0, 1.08, -.2], {fov: 34}) }
    const K = estudio(M, {fondo: '#8fd9c2'}); cajaZapatos(K, {x: 0, y: .75, z: 0, s: 2}); const r = rnd(4), n = v === 'caen' ? 7 : 24;
    for (let i = 0; i < n; i++) { const g = K.grupo((r() - .5) * .7, 1.1 + (v === 'llena' ? i * .006 : 0), (r() - .5) * .36, {ry: (r() - .5) * 2}); K.rb(.17, .006, .36, '#fffdf6', 0, 0, 0, {parent: g, rad: .002}); for (let k = 0; k < 4; k++) K.bx(.11, .002, .02, '#9aa0b0', 0, .005, -.11 + k * .07, {parent: g}); g.rotation.x = (r() - .5) * .6; cae(K, g, .03 + i * d * .7 / n, 1.3, .45) }
    return v === 'llena' ? va(M, p, [.9, 2.3, 1.7], [.2, 2.1, 1.3], [0, 1.0, 0], [0, 1.0, 0], {fov: 34}) : va(M, p, [-.6, 2.0, 2.6], [-.1, 1.85, 2.1], [0, 1.2, 0], [0, 1.12, 0], {fov: 34}) },
  // el mapa de Louisville con la casa marcada de la agencia. v: 'ciudad' (solo la ciudad, sin la agencia)
  async e6a_mapa(M, p) { const h = await setMapa(M, {}), K = kit(M); h.piezas.lois.visible = false; if (p.v === 'ciudad') return toma(M, p, 'mapa.general', {k: .85}); const g = K.grupo(-.75, .1, .4); K.rb(.55, .4, .45, '#2d4f8a', 0, .2, 0, {parent: g, rad: .03}); rot(K, 'GAIL INSURANCE', 1.2, .26, {parent: g, y: .75, fondo: '#ffd23f'}); cae(K, g, .1, 1.4, .5); return toma(M, p, 'mapa.general') },
};

// ---------------------------------------------------------------- LEVEL 1 · THE FIVE HUNDRED
const T2 = {
  // la mesa de TASHA de noche. v: 'fila' (cinco billetes de cien caen en fila) | 'cara' (TÚ los mira)
  async e6a_mesa(M, p) { const v = p.v ?? 'fila', d = D(p), h = await cocina(M, {cifra: '500'}, {expr: v === 'fila' ? 'canchera' : 'preocupada'}), K = kit(M);
    for (let i = 0; i < 5; i++) { const b = billete100(K, {x: -.42 + i * .2, y: .755 + i * .001, z: .14, ry: PI / 2, s: .95}); if (v === 'fila') cae(K, b, .1 + i * .28, .7, .35) }
    if (v === 'cara') return va(M, p, [.5, 1.6, 2.3], [.15, 1.45, 1.8], [0, 1.02, -.3], [0, 1.05, -.35], {fov: 32});
    return va(M, p, [-.4, 2.3, 2.15], [0, 2.05, 1.8], [0, .93, -.1], [0, .95, -.1], {fov: 34}) },
  // inserto de compra del kit. v: 'papeles' | 'aspiradora' | 'balde' | 'panos' | 'limpiadores' | 'guantes' | 'caddy' | 'volantes'
  async e6a_compra(M, p) { const v = p.v ?? 'papeles', d = D(p); const fondo = {papeles: '#8fb7f0', aspiradora: '#ffd27a', balde: '#f5a596', panos: '#8fd9c2', limpiadores: '#bba9ee', guantes: '#8fb7f0', caddy: '#f5a596', volantes: '#8fd9c2'}[v];
    const K = estudio(M, {fondo}); const x = -.12; let h = .42, look = 1.02, ob;
    if (v === 'papeles') { ob = K.grupo(x, .75, 0); K.rb(.62, .012, .8, '#fffdf6', 0, .01, 0, {parent: ob, rad: .003}); K.panel(.58, .76, texCartel(K, [{t: 'KENTUCKY', col: '#2d4f8a', px: 80}, {t: 'ARTICLES OF', col: P.tinta, px: 62}, {t: 'ORGANIZATION', col: P.tinta, px: 62}, {t: 'LLC', col: '#2d4f8a', px: 150}], {w: 600, h: 780}), 0, .018, 0, {parent: ob, rx: -PI / 2, alpha: true, ei: .15});
      const s = K.cy(.09, .035, P.rojo, x + .16, .8, .22); cae(K, s, d * .45, .8, .25); return va(M, p, [-.5, 2.3, 1.7], [-.15, 2.05, 1.35], [x, .76, 0], [x, .76, .03], {fov: 34, sacude: t => Math.abs(t - d * .45 - .12) < .1 ? .012 : 0}) }
    if (v === 'aspiradora') { ob = aspiradora(K, {x, y: .75, z: 0, s: 1.1}); look = 1.18; h = 1 }
    if (v === 'balde') { ob = K.grupo(x, .75, 0); balde(K, {parent: ob, s: 2, color: LIMPIO.turquesa}); trapeador(K, {parent: ob, x: .25, y: 0, rz: -.28, s: .85}); look = 1.08; h = .5 }
    if (v === 'panos') { ob = K.grupo(x, .75, 0); ['#2fc0b0', '#ffd23f', '#ff6fa8', '#4f8fe0'].forEach((c, i) => { const g = K.grupo(0, .03 + i * .065, 0, {parent: ob, ry: (i - 1.5) * .09}); K.rb(.55, .06, .42, c, 0, 0, 0, {parent: g, rad: .028, r: 1}); cae(K, g, .05 + i * .12, .9, .35) }); look = .92 }
    if (v === 'limpiadores') { ob = K.grupo(x, .75, 0); ['#4f8fe0', '#ff8a3d', '#8b6fd6'].forEach((c, i) => { const g = rociador(K, {parent: ob, x: -.36 + i * .27, s: 1.5, color: c, etiqueta: null}); cae(K, g, .05 + i * .15, 1, .35) }); const g = rociador(K, {parent: ob, x: .45, s: 1.5}); cae(K, g, .5, 1, .35); look = 1.05 }
    if (v === 'guantes') { ob = K.grupo(x, .75, .05); guantes(K, {parent: ob, x: -.2, y: .02, s: 2}); K.rb(.34, .1, .15, '#c98d5a', .4, .1, 0, {parent: ob, rad: .04}); for (let i = 0; i < 12; i++) K.bx(.02, .07, .12, '#fbfaf2', .27 + i * .024, .045, 0, {parent: ob}); look = .85 }
    if (v === 'caddy') { ob = caddy(K, {x, y: .75, z: 0, s: 1.6}); look = .98 }
    if (v === 'volantes') { ob = K.grupo(x, .75, 0); for (let i = 0; i < 9; i++) volante(K, {parent: ob, x: -.22 + i * .004, y: i * .007, z: .2, ry: -.15 + i * .012, s: 1.8}); const m = iman(K, {parent: ob, x: .1, y: .32, z: -.05, quien: 'tu', w: .66, rx: -.2}); cae(K, m, d * .3, 1, .4); look = .95 }
    if (v !== 'panos' && v !== 'limpiadores') cae(K, ob, .02, .9, .4);
    return va(M, p, [-.5 - .1 * h, look + .62, 1.75 + h * .7], [-.15, look + .45, 1.4 + h * .6], [x, look - .03, 0], [x, look, 0], {fov: 34}) },
  // el rociador de vinagre en primer plano. recuerdalo
  async e6a_vinagre(M, p) { const K = estudio(M, {fondo: '#5b3f8f'}); const g = rociador(K, {x: -.08, y: .75, z: .1, s: 2.2}); g.rotation.y = .1; const c = rot(K, 'VINEGAR', .55, .17, {x: .5, y: 1.0, z: .35, ry: -.2, fondo: '#e4efb8'}); pop(K, c, .2);
    return va(M, p, [.7, 1.75, 2.9], [.15, 1.4, 1.8], [0, 1.22, 0], [0, 1.18, 0], {fov: 34}) },
  // quedan $78 y el seguro. v: 'montones' (TÚ los separa en dos) | 'seguro' (folleto y $51) | 'nafta' ($27 al lado del bidón) | 'llave' (la mano duda y agarra la llave)
  async e6a_montones(M, p) { const v = p.v ?? 'montones', d = D(p), h = await cocina(M, {cifra: '78'}, {expr: v === 'llave' ? 'preocupada' : 'neutra'}), K = kit(M);
    if (v === 'montones') { const a = bill(K, '$51', {x: 0, y: .756, z: .2, s: 1.15}), b = bill(K, '$27', {x: 0, y: .766, z: .2, s: 1.15}); K.tick(t => { const u = ease(u01(t, d * .5, d * .8)); a.position.x = -.3 * u; b.position.x = .3 * u; b.position.y = lerp(.766, .756, u) }); const m = mano(K, {x: .5, y: .85, z: .3, s: .5}); K.tick(t => { m.position.x = .12 + .3 * ease(u01(t, d * .5, d * .8)) });
      return va(M, p, [-.3, 2.1, 2.0], [0, 1.85, 1.65], [0, .82, 0], [0, .85, 0], {fov: 34}) }
    if (v === 'seguro') { const f = folleto(K, {x: -.46, y: .752, z: .2, ry: .3, s: .72}); pop(K, f, .05); bill(K, '$51', {x: .3, y: .756, z: .3, s: 1.1}); return va(M, p, [-.5, 1.9, 2.1], [-.25, 1.65, 1.7], [-.08, .92, .05], [-.1, .92, .08], {fov: 34}) }
    if (v === 'nafta') { bill(K, '$27', {x: -.15, y: .756, z: .3, s: 1.25}); const b = bidon(K, {x: .46, y: .752, z: .15, s: .8, ry: -.2}); pop(K, b, .05); return va(M, p, [.7, 1.85, 2.0], [.3, 1.6, 1.65], [.08, .92, .1], [.08, .92, .12], {fov: 34}) }
    folleto(K, {x: -.5, y: .752, z: .2, ry: .35, s: .65}); const ll = llave(K, {x: .3, y: .765, z: .25, s: 1.5}); const m = mano(K, {x: .2, y: .92, z: .3, rz: -.2, s: .65});
    K.tick(t => { const u = u01(t, 0, d * .55), g = ease(u01(t, d * .55, d * .75)), x = u < 1 ? Math.sin(u * PI * 2) * -.28 : .28 * ease(u01(t, d * .55, d * .65)); const subir = ease(u01(t, d * .75, d)); m.position.set(x + .06, lerp(.93, .82, g) + subir * .25, .28); ll.position.set(.3 - subir * .04, .765 + subir * .25, .25) });
    return va(M, p, [.3, 1.95, 1.9], [.1, 1.65, 1.5], [0, .86, .1], [.08, .88, .18], {fov: 34}) },
  // repartiendo volantes. v: 'puerta' (TÚ desliza uno bajo la puerta) | 'perro' (un perro te lo saca de la mano) | 'llama' (suena el celular: LOIS)
  async e6a_volantes(M, p) { const v = p.v ?? 'puerta', d = D(p);
    if (v === 'llama') { const K = estudio(M, {fondo: '#f5a596'}); const c = celular(K, {x: 0, y: 1.5, z: 0, s: .95}); c.llamada('LOIS'); K.tick(t => { c.rotation.z = Math.sin(t * 40) * .045 * (t % 1 < .6 ? 1 : 0) }); pop(K, c, 0, .25); return va(M, p, [.5, 1.75, 3.4], [.1, 1.6, 2.8], [0, 1.45, 0], [0, 1.48, 0], {fov: 34}) }
    const h = await setVereda(M, {hora: 'manana'}), K = kit(M);
    if (v === 'puerta') { await TU(M, {x: -.2, y: .28, z: -.65, ry: PI * .7, expr: 'feliz', tramos: [[0, 'interact-right']]}); const f = volante(K, {x: .5, y: .31, z: -.85, s: 1.5}); K.tick(t => { f.position.z = lerp(-.75, -1.45, ease(u01(t, .2, d * .7))) }); return va(M, p, [2.4, 2.1, 1.4], [1.9, 1.8, .7], [.15, .95, -.95], [.25, .85, -1.05], {fov: 36}) }
    const y = await TU(M, {x: -.55, y: .03, z: .85, ry: PI / 2 - .25, expr: 'feliz'}); cambia(M, y, 'feliz', 'shock', d * .42); const dog = perro(K, {x: 1.2, y: .03, z: .85, ry: PI, s: 1.15}); const f = volante(K, {x: 0, y: .75, z: .95, s: 1.1, rx: PI / 2 - .3});
    K.tick(t => { const u = ease(u01(t, .1, d * .42)), w = ease(u01(t, d * .46, d)); dog.position.x = lerp(1.9, .55, u) + w * 1.4; dog.position.y = .03 + Math.abs(Math.sin(t * 12)) * .05; dog.rotation.y = w > .05 ? 0 : PI; const a = t < d * .42; f.position.set(a ? -.12 : dog.position.x + (w > .05 ? .64 : -.64), a ? .75 : dog.position.y + .55, a ? .95 : .87) });
    return va(M, p, [.5, 1.5, 4.9], [.7, 1.3, 4.1], [.15, .7, .8], [.45, .7, .8], {fov: 34}) },
  // LOIS en la puerta. v: 'linterna' (te enfoca) | 'cheque' (paga con cheque) | 'habla' | 'gato' (SENATOR en la ventana)
  async e6a_lois(M, p) { const v = p.v ?? 'linterna', d = D(p), h = await setVereda(M, {}), K = kit(M); h.piezas.casas[1].abrir(.9);
    const sen = senator(K, {x: h.marcas.ventana[0], y: h.marcas.ventana[1], z: -1.36, s: .95});
    if (v === 'gato') { K.tick(t => sen.mirar(Math.sin(t * 1.6) * .35, .05)); await LOIS(M, {...h.marcas.lois, expr: 'canchera'}); return toma(M, p, 'vereda.ventana', {k: .95}) }
    const l = await LOIS(M, {...h.marcas.lois, ry: v === 'habla' ? .1 : -.1, expr: 'neutra', tramos: [[0, v === 'linterna' ? 'interact-right' : 'idle']]});
    const y = await TU(M, {x: .9, y: .03, z: .5, ry: PI + .5, expr: 'preocupada'});
    if (v === 'linterna') { const lt = linterna(K, {int: 10}); lleva(M, l, 'right', lt, [0, .05, .14]); K.tick(t => { lt.rotation.set(.12 + Math.sin(t * 3) * .1, .55 + Math.sin(t * 2) * .2, 0) }); y.position.set(1.4, .03, .1); y.rotation.y = -1.0; return va(M, p, [-.5, 1.9, 3.9], [.1, 1.7, 3.0], [.7, 1.05, -.45], [.65, 1.1, -.55], {fov: 34}) }
    if (v === 'cheque') { y.visible = false; const c = rot(K, ['PAY: YOU', 'CHECK  $120'], .42, .2, {x: .95, y: .85, z: -.55, fondo: '#dff3e4', col: '#1f5c3a'}); pop(K, c, .25); K.tick(t => { c.position.y = .85 + Math.sin(t * 4) * .015 }); return va(M, p, [1.0, 1.55, 2.3], [.7, 1.4, 1.7], [.4, 1.1, -.9], [.4, 1.1, -.9], {fov: 32}) }
    y.visible = false; habla(M, l, 'neutra'); return va(M, p, [-.1, 1.5, 2.0], [.15, 1.45, 1.45], [.35, 1.28, -1.05], [.35, 1.3, -1.05], {fov: 30}) },
  // la inspección. v: 'zocalo' (linterna a ras del zócalo) | 'asiente' (LOIS mira el dedo y asiente) | 'feliz' (TÚ, feliz por una semana)
  async e6a_zocalo(M, p) { const v = p.v ?? 'zocalo', d = D(p);
    if (v === 'zocalo') { const K = estudio(M, {fondo: '#f6dfa8', mesa: '#c9925f', brillo: .6}); K.rb(5, .28, .08, '#fdf8ee', 0, .9, -.4, {rad: .02}); K.rb(5, .04, .11, '#e6ded0', 0, 1.05, -.39, {rad: .012});
      const g = K.grupo(-.8, .9, .15); const lt = linterna(K, {parent: g, int: 3.5, s: 1.4}); lt.rotation.set(0, PI - .7, 0); const m = mano(K, {x: -.55, y: .82, z: .35, ry: -1.1, manga: '#5f9a6a', piel: '#efbd9b', s: .9});
      K.tick(t => { const u = u01(t, 0, d); g.position.x = lerp(-.9, .7, u); m.position.x = lerp(-.8, .8, u) });
      return va(M, p, [-.7, 1.6, 2.2], [.3, 1.45, 1.8], [-.4, .9, -.3], [.3, .9, -.3], {fov: 34}) }
    const h = await setLois(M, {silla: false}), K = kit(M); const l = await LOIS(M, {x: .75, y: 0, z: .75, ry: v === 'asiente' ? -.15 : -1.2, expr: 'neutra', tramos: [[0, v === 'asiente' ? 'emote-yes' : 'idle']]});
    const y = await TU(M, {x: -.6, y: 0, z: .8, ry: v === 'feliz' ? .2 : 1.1, expr: v === 'feliz' ? 'wow' : 'preocupada'});
    if (v === 'feliz') { cambia(M, y, 'wow', 'feliz', d * .4); for (let i = 0; i < 7; i++) { const c = rot(K, ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'][i], .19, .15, {x: -1.08 + i * .21, y: 1.86, z: .65, fondo: '#2fc0b0', col: '#ffffff'}); pop(K, c, .3 + i * d * .08, .2) } return va(M, p, [-.4, 1.6, 4.3], [-.5, 1.5, 3.7], [-.6, 1.25, .7], [-.6, 1.28, .7], {fov: 30}) }
    return va(M, p, [.3, 1.6, 4.8], [.2, 1.5, 4.0], [.1, 1.05, .75], [.15, 1.08, .75], {fov: 30}) },
  // el precio. v: 'ciento' (TÚ muestra la tarjeta $120) | 'sitio' (el celular con el promedio publicado $168) | 'miedo' (TÚ no se anima a cobrarlo)
  async e6a_precio(M, p) { const v = p.v ?? 'ciento', d = D(p), K = estudio(M, {fondo: v === 'sitio' ? '#8fb7f0' : '#ffd27a'});
    if (v === 'sitio') { const g = K.grupo(0, 1.45, .1, {ry: -.12}); K.rb(.92, 1.3, .06, '#22252f', 0, 0, 0, {parent: g, rad: .05}); rot(K, ['CLEANING COSTS', 'LOUISVILLE'], .82, .28, {parent: g, y: .45, z: .035, fondo: '#2d4f8a', col: '#ffffff'}); rot(K, ['AVERAGE ONE-TIME', '$168'], .82, .55, {parent: g, y: -.02, z: .035, fondo: '#ffffff'}); for (let i = 0; i < 3; i++) K.rb(.7 - i * .12, .045, .012, '#c6cbd8', -.04, -.4 - i * .09, .035, {parent: g, rad: .008}); pop(K, g, 0, .25);
      return va(M, p, [.35, 1.55, 2.6], [.05, 1.48, 2.15], [0, 1.45, 0], [0, 1.45, 0], {fov: 34}) }
    const y = await TU(M, {x: -.35, y: .75, z: .1, ry: .25, h: 1.05, expr: v === 'miedo' ? 'shock' : 'canchera'});
    const c = rot(K, v === 'miedo' ? ['$168?'] : ['$120', 'A HOUSE'], .62, v === 'miedo' ? .3 : .46, {x: .45, y: v === 'miedo' ? 1.55 : 1.35, z: .25, ry: -.15, fondo: v === 'miedo' ? '#ffffff' : '#ffd23f'}); pop(K, c, .05);
    if (v === 'miedo') { K.tick(t => { c.position.x = .45 + ease(u01(t, d * .5, d)) * .12; c.rotation.z = -ease(u01(t, d * .5, d)) * .25 }); suma(y, t => { y.position.x = -.35 + Math.sin(t * 34) * .006 }); return va(M, p, [.15, 1.65, 2.5], [-.1, 1.6, 2.0], [.08, 1.38, 0], [0, 1.42, 0], {fov: 32}) }
    return va(M, p, [.45, 1.7, 2.6], [.12, 1.55, 2.15], [.05, 1.3, 0], [.05, 1.3, 0], {fov: 32}) },
  // enero. v: 'seis' (seis puertas, una por una) | 'sobre' (el sobre con lo cobrado) | 'gastos' (insumos, nafta y celular se llevan su parte) | 'neto' (lo que queda)
  async e6a_puertas(M, p) { const v = p.v ?? 'seis', d = D(p), K = estudio(M, {fondo: {seis: '#8fb7f0', sobre: '#8fd9c2', gastos: '#f5a596', neto: '#ffd27a'}[v]});
    if (v === 'seis') { const cols = ['#b4543f', '#4f6db8', '#2f8f7a', '#b0443c', '#8b5fd0', '#d9a066']; cols.forEach((c, i) => { const g = puerta(K, -1.4 + i * .56, .75, 0, i + 1, c); cae(K, g, .1 + i * d * .12, .9, .3) }); const j = rot(K, 'JANUARY', 1.2, .28, {x: 0, y: 1.92, z: 0, fondo: '#ffffff'}); pop(K, j, 0);
      return va(M, p, [-.5, 1.75, 4.6], [.2, 1.65, 4.1], [-.15, 1.3, 0], [0, 1.3, 0], {fov: 34}) }
    if (v === 'gastos') { const L = [['SUPPLIES', g => caddy(K, {parent: g, s: 1.1})], ['GAS', g => bidon(K, {parent: g, s: 1.2})], ['PHONE', g => { const c = celular(K, {parent: g, y: .28, s: .34}); c.llamada('LOIS') }], ['THE REST', g => { for (let i = 0; i < 5; i++) K.rb(.24, .02, .18, '#fffdf6', 0, .02 + i * .025, 0, {parent: g, rad: .004, ry: i * .3}) }]];
      L.forEach(([n, f], i) => { const g = K.grupo(-.9 + i * .6, .75, 0); f(g); rot(K, n, .46, .14, {parent: g, y: .72, z: 0, fondo: '#ffffff'}); cae(K, g, .05 + i * d * .18, 1, .35) }); return va(M, p, [.4, 1.75, 3.0], [0, 1.65, 2.7], [0, 1.12, 0], [0, 1.12, 0], {fov: 34}) }
    const g = sobre(K, {x: 0, y: .76, z: .2, texto: v === 'sobre' ? 'JANUARY' : 'YOURS'}); g.scale.setScalar(2.1); g.rotation.y = -.12; const n = v === 'sobre' ? 7 : 5;
    for (let i = 0; i < n; i++) { const b = billete100(K, {x: -.55 + (i % 2) * .08, y: .76 + i * .012, z: -.1, ry: -.2 + i * .07}); cae(K, b, .05 + i * d * .08, .9, .3) }
    return v === 'sobre' ? va(M, p, [-.4, 1.85, 1.6], [-.2, 1.65, 1.3], [-.18, .8, .05], [-.18, .8, .08], {fov: 34}) : va(M, p, [.25, 1.7, 1.65], [.05, 1.5, 1.35], [-.18, .83, .05], [-.16, .83, .08], {fov: 34}) },
  // TÚ duerme en el sofá corto de TASHA. v: 'dormida' (TASHA la tapa) | 'pies' (los pies afuera) | 'tasha' (TASHA habla) | 'ducha' (la cara de TÚ)
  async e6a_sofa(M, p) { const v = p.v ?? 'dormida', d = D(p), h = await setSofa(M, {hora: v === 'tasha' || v === 'ducha' ? 'interior' : 'interiorNoche', manta: v !== 'tasha' && v !== 'ducha'}), K = kit(M);
    if (v === 'ducha') { const y = await TU(M, {...h.marcas.sentadaTu, look: 'casa', expr: 'cansada', tramos: [[0, 'sit']]}); cambia(M, y, 'cansada', 'shock', d * .35); return va(M, p, [.1, 1.45, 1.9], [-.15, 1.35, 1.35], [-.35, 1.05, -.8], [-.35, 1.07, -.8], {fov: 30}) }
    if (v === 'tasha') { const t = await TASHA(M, {...h.marcas.tasha, ry: .35, expr: 'canchera', tramos: [[0, 'interact-right']]}); habla(M, t, 'canchera'); await TU(M, {...h.marcas.sentadaTu, look: 'casa', expr: 'cansada', tramos: [[0, 'sit']]}); return toma(M, p, 'sofa.tasha', {k: .95}) }
    // dormida sentada contra el respaldo, con la cabeza caída y una manta sobre las piernas
    const yo = await TU(M, {...h.marcas.sentadaTu, look: 'casa', expr: 'dormida', tramos: [[0, 'sit']]});
    const cab = yo.getObjectByName('head'), ent = yo.userData.ent, upd = ent.upd; ent.upd = (t, q) => { upd?.(t, q); cab.rotation.set(.2, 0, .2 + .025 * Math.sin(t * 2)) };
    h.piezas.manta.tapar(0); const m = K.grupo(-.35, 0, -.62), tela = '#7fc4e8';
    K.rb(.74, .13, .5, tela, 0, .53, .02, {parent: m, rad: .06}); K.rb(.72, .26, .09, tela, 0, .38, .29, {parent: m, rad: .04}); for (const x of [-.22, 0, .22]) { K.rb(.08, .136, .506, '#ffffff', x, .53, .02, {parent: m, rad: .02}); K.rb(.08, .266, .096, '#ffffff', x, .38, .29, {parent: m, rad: .02}) }
    if (v === 'pies') return va(M, p, [1.7, 1.75, 2.6], [1.35, 1.6, 2.15], [-.3, .85, -.6], [-.33, .87, -.65], {fov: 32});
    await TASHA(M, {...h.marcas.tasha, x: -1.45, z: -.05, ry: 1.15, expr: 'feliz', tramos: [[0, 'interact-left']]}); K.tick(t => { const u = ease(u01(t, .1, d * .7)); m.position.z = lerp(-.25, -.62, u); m.position.y = lerp(-.3, 0, u) }); return va(M, p, [.7, 2.0, 3.6], [.3, 1.85, 3.1], [-.6, .92, -.6], [-.55, .92, -.65], {fov: 34}) },
};

// ---------------------------------------------------------------- LEVEL 2 · THE SPRAY BOTTLE
const T3 = {
  // febrero en la cocina de LOIS. v: 'amplia' (la isla enorme) | 'brillo' (el mármol brilla) | 'harold' (la foto de Harold) | 'amigos' (LOIS cuenta)
  async e6a_isla(M, p) { const v = p.v ?? 'amplia', d = D(p), h = await isla(M, {silla: false}, {expr: 'feliz', tramos: [[0, 'idle']]}), K = kit(M);
    if (v === 'amplia') { await LOIS(M, {...h.marcas.lois, expr: 'canchera'}); rociador(K, {x: .5, y: h.piezas.tapa, z: .15}); const c = rot(K, 'FEBRUARY', .9, .24, {x: -1.55, y: 1.75, z: -.6, fondo: '#ffffff'}); pop(K, c, .2); return toma(M, p, 'lois.general') }
    if (v === 'harold') return va(M, p, [2.2, 1.8, .2], [2.8, 1.8, -.8], [3.4, 1.75, -2.98], [3.4, 1.75, -2.98], {fov: 32});
    if (v === 'amigos') { const l = await LOIS(M, {...h.marcas.lois, ry: -.35, expr: 'feliz', tramos: [[0, 'interact-right']]}); habla(M, l, 'feliz'); return toma(M, p, 'lois.lois') }
    h.y.visible = false; const r = rnd(5); for (let i = 0; i < 9; i++) { const g = K.grupo(-.9 + r() * 1.8, .67, -.3 + r() * .65); for (const a of [0, PI / 2, PI, -PI / 2]) K.co(.012, .07, '#fff6c9', Math.sin(a) * -.035, 0, Math.cos(a) * .035, {parent: g, rz: a === PI / 2 || a === -PI / 2 ? 0 : a, rx: a === PI / 2 ? PI / 2 : a === -PI / 2 ? -PI / 2 : 0, e: '#ffe9a0', ei: 2, cast: false}); K.tick(t => { const s = Math.max(.01, Math.sin(t * 4 + i * 1.7)); g.scale.setScalar(s) }) }
    return va(M, p, [-1.2, 1.5, 1.8], [-.3, 1.3, 1.4], [-.2, .66, 0], [0, .66, 0], {fov: 34}) },
  // el rociado. v: 'rocia' (primer plano, pssht x3) | 'canta' (TÚ canturrea) | 'pileta' (TÚ se va a la pileta y el charco queda)
  async e6a_spray(M, p) { const v = p.v ?? 'rocia', d = D(p), h = await isla(M, {silla: false}, {expr: v === 'rocia' ? 'feliz' : 'canchera', tramos: [[0, v === 'pileta' ? 'interact-right' : 'idle']]}), K = kit(M);
    const charco = (t0) => { const r = rnd(8); for (let i = 0; i < 14; i++) { const g = K.sp(.03 + r() * .045, K.mat('#cfefff', {op: .65, r: .05}), -.05 + (r() - .5) * .55, .648, .1 + (r() - .5) * .35, {s: [1, .12, .8], cast: false}); pop(K, g, t0 + i * .05, .2) } };
    if (v === 'rocia') { const g = rociador(K, {x: -.55, y: .88, z: .15, s: 1.2}); g.rotation.z = -.35; mano(K, {x: -.72, y: .98, z: .16, ry: PI, s: .6}); rocio(K, {desde: [-.3, 1.18, .15], hasta: [.15, .66, .1], veces: [.15, .7, 1.25], n: 50, ancho: .22}); charco(.35); return va(M, p, [.6, 1.6, 2.1], [.2, 1.4, 1.65], [-.2, .9, .05], [-.1, .82, .08], {fov: 34, sacude: t => [.15, .7, 1.25].some(a => t > a && t < a + .08) ? .006 : 0}) }
    charco(-1);
    if (v === 'canta') { const s = rociador(K, {s: .9}); lleva(M, h.y, 'right', s, [0, -.08, .12]); habla(M, h.y, 'canchera'); for (let i = 0; i < 4; i++) { const n = K.grupo(); K.sp(.035, '#8b5fd0', 0, 0, 0, {parent: n, s: [1.2, .85, .6]}); K.bx(.012, .14, .012, '#8b5fd0', .037, .07, 0, {parent: n}); K.bx(.06, .03, .012, '#8b5fd0', .06, .13, 0, {parent: n}); K.tick(t => { const u = (t * .55 + i / 4) % 1; n.position.set((i % 2 ? .55 : -.6) + Math.sin(u * 7) * .08, 1.15 + u * .65, -.6); n.scale.setScalar(.6 + u * .6) }) } return toma(M, p, 'lois.tu', {k: 1.05}) }
    rociador(K, {x: .45, y: h.piezas.tapa, z: .2}); h.y.position.set(-.3, 0, -2.2); h.y.rotation.y = PI; return va(M, p, [1.6, 2.0, 2.7], [1.0, 1.8, 2.2], [-.1, .95, -.9], [-.15, .9, -1.0], {fov: 36}) },
  // las manchas. v: 'limpia' (TÚ pasa el trapo y aparecen) | 'cara' (TÚ en shock)
  async e6a_manchas(M, p) { const v = p.v ?? 'limpia', d = D(p), h = await isla(M, {silla: false}, {expr: v === 'cara' ? 'shock' : 'feliz', tramos: [[0, v === 'cara' ? 'idle' : 'interact-right']]}), K = kit(M);
    if (v === 'cara') { h.piezas.manchas(1); cambia(M, h.y, 'neutra', 'shock', .25); return va(M, p, [.3, 1.55, 2.2], [-.05, 1.4, 1.5], [-.15, 1.05, -.6], [-.15, 1.1, -.8], {fov: 32}) }
    const t = K.rb(.28, .05, .22, '#2fc0b0', 0, .67, 0, {rad: .022}); const m = mano(K, {x: .2, y: .73, z: .05, s: .6}); K.tick(tm => { const u = u01(tm, .15, d * .85), x = lerp(-.55, .65, u) + Math.sin(tm * 9) * .06; t.position.set(x, .67, .02 + Math.cos(tm * 9) * .1); m.position.set(x + .04, .74, t.position.z); h.piezas.manchas(u) });
    return va(M, p, [.45, 2.1, 1.9], [.1, 1.75, 1.45], [0, .66, -.02], [.05, .66, -.02], {fov: 34}) },
  // la química. v: 'acido' (vinagre = ácido) | 'burbujas' (el mármol reacciona) | 'cenital' (la constelación: ETCHING) | 'trapo' (frotar no devuelve el brillo) | 'pulidora' (hace falta una pulidora)
  async e6a_quimica(M, p) { const v = p.v ?? 'acido', d = D(p);
    if (v === 'acido') { const K = estudio(M, {fondo: '#5b3f8f'}); const g = rociador(K, {x: -.3, y: .75, z: 0, s: 1.8}); const c = rot(K, ['VINEGAR', '= ACID'], .72, .48, {x: .45, y: 1.32, z: .1, ry: -.15, fondo: '#e4efb8'}); pop(K, c, .25); return va(M, p, [.4, 1.6, 2.3], [.08, 1.45, 1.9], [.05, 1.15, 0], [.05, 1.15, 0], {fov: 34}) }
    const h = await isla(M, {silla: false}, {expr: 'preocupada', tramos: [[0, v === 'trapo' ? 'interact-right' : 'idle']]}), K = kit(M); h.piezas.manchas(1);
    if (v === 'burbujas') { const r = rnd(14); for (let i = 0; i < 30; i++) { const b = K.sp(.012 + r() * .016, K.mat('#eafaff', {op: .75, r: .05}), 0, 0, 0, {cast: false}); const x = -.4 + r() * .8, z = -.2 + r() * .45, f = r(); K.tick(t => { const u = (t * 1.1 + f) % 1; b.position.set(x, .65 + u * .12, z); b.scale.setScalar(u < .85 ? .4 + u : .01) }) } return toma(M, p, 'lois.mancha') }
    if (v === 'cenital') { const c = rot(K, 'ETCHING', .75, .2, {x: .35, y: .7, z: -.38, rx: -PI / 2 + .5, fondo: '#2b2f3d', col: '#ffffff'}); pop(K, c, d * .15); h.y.visible = false; K.tick(t => h.piezas.manchas(u01(t, -.3, d * .5))); return toma(M, p, 'lois.cenital', {k: .82, dz: .08}) }
    if (v === 'trapo') { const t = K.rb(.28, .05, .22, '#2fc0b0', 0, .67, 0, {rad: .022}); const m = mano(K, {x: .2, y: .73, z: .05, s: .6}); K.tick(tm => { const x = Math.sin(tm * 8) * .28; t.position.set(x, .67, .05); m.position.set(x + .04, .74, .05) }); const c = rot(K, 'NO SHINE', .6, .17, {x: .38, y: .9, z: -.05, ry: -.2, fondo: '#d8343f', col: '#ffffff'}); pop(K, c, d * .5); return toma(M, p, 'lois.mancha', {k: 1.25}) }
    h.y.visible = false; const g = K.grupo(0, .66, .02); K.cy(.17, .04, '#c9ccd4', 0, .02, 0, {parent: g, m: .7}); K.cy(.15, .02, '#fdfaf2', 0, 0, 0, {parent: g}); K.cy(.085, .16, '#d8343f', 0, .13, 0, {parent: g}); K.rb(.34, .06, .07, '#2b2f3d', .14, .23, 0, {parent: g, rad: .025}); const c = rot(K, 'POLISHING TOOLS', .9, .18, {x: 0, y: 1.2, z: -.3, fondo: '#ffd23f'}); pop(K, c, .2);
    K.tick(t => { const x = lerp(-.5, .5, u01(t, 0, d)); g.position.x = x + Math.sin(t * 7) * .05; g.position.z = .02 + Math.cos(t * 7) * .08; h.piezas.manchas(1 - u01(t, d * .15, d * .95)) }); return toma(M, p, 'lois.isla') },
  // frotás cada vez más rápido. v: 'rapido' | 'senator' (el gato se sube a la isla y mira)
  async e6a_frota(M, p) { const v = p.v ?? 'rapido', d = D(p), h = await isla(M, {silla: false, manchas: 1}, {expr: 'shock', tramos: [[0, 'interact-right']]}), K = kit(M);
    const t = K.rb(.28, .05, .22, '#2fc0b0', 0, .67, 0, {rad: .022}); const m = mano(K, {x: .2, y: .73, z: .05, s: .6}); K.tick(tm => { const x = Math.sin(tm * (7 + tm * 5)) * .26; t.position.set(x, .67, .08); m.position.set(x + .04, .74, .08) });
    suma(h.y, tm => { h.y.position.x = h.marcas.tu.x + Math.sin(tm * (7 + tm * 5)) * .04 });
    const s = senator(K, {...h.marcas.senator, s: 1.1});
    if (v === 'senator') { K.tick(tm => { const u = ease(u01(tm, 0, d * .35)); s.position.y = lerp(.2, h.marcas.senator.y, u) + Math.sin(u * PI) * .4; s.position.x = lerp(-1.5, -.8, u); s.mirar(.35, .2 + Math.sin(tm * 2) * .08) }); return toma(M, p, 'lois.senator', {k: 1.5}) }
    return va(M, p, [.9, 1.75, 2.5], [.35, 1.55, 1.9], [-.15, .9, -.3], [-.1, .9, -.3], {fov: 34, sacude: tm => .003 * tm}) },
  // LOIS pasa la linterna a ras de la piedra y habla. v: 'linterna' | 'habla' | 'cerca' ("I can")
  async e6a_harold(M, p) { const v = p.v ?? 'linterna', d = D(p), h = await setLois(M, {silla: false, manchas: 1}), K = kit(M);
    const l = await LOIS(M, {...h.marcas.lois, x: 1.35, expr: 'neutra', tramos: [[0, v === 'linterna' ? 'interact-left' : 'idle']]});
    if (v === 'linterna') { const lt = linterna(K, {int: 14, s: 1.3}); K.tick(t => { lt.position.set(lerp(1.05, .75, u01(t, 0, d)), .74, lerp(.4, -.1, u01(t, 0, d))); lt.rotation.set(.08, -PI / 2 + Math.sin(t * 2) * .2, 0) }); const m = mano(K, {x: 1.15, y: .8, z: .3, ry: -.3, manga: '#5f9a6a', piel: '#efbd9b', s: .7}); K.tick(t => { m.position.set(lerp(1.2, .9, u01(t, 0, d)), .77, lerp(.4, -.1, u01(t, 0, d))) }); await TU(M, {...h.marcas.tu, expr: 'preocupada'}); return toma(M, p, 'lois.isla', {dx: .25}) }
    habla(M, l, 'neutra');
    if (v === 'cerca') { l.position.set(.9, 0, .1); l.rotation.y = -.25; return va(M, p, [.5, 1.35, 2.8], [.65, 1.3, 2.35], [.9, 1.05, .1], [.9, 1.08, .1], {fov: 28}) }
    return toma(M, p, 'lois.lois', {dx: -.15}) },
  // el hombre de la piedra. v: 'llega' (pasa la mano y chifla) | 'anota' (escribe el número) | 'papel' (el papel: $650) | 'compara' (TÚ mira los dos montones: la piedra y enero)
  async e6a_piedra(M, p) { const v = p.v ?? 'llega', d = D(p);
    if (v === 'papel') { const K = estudio(M, {fondo: '#c6cbd8', mesa: '#f1efe9'}); const g = K.grupo(-.1, .76, .05, {ry: -.12}); K.rb(.62, .012, .8, '#fffdf6', 0, .006, 0, {parent: g, rad: .003}); K.panel(.58, .76, texCartel(K, [{t: 'ESTIMATE', col: P.tinta, px: 80}, {t: 'HONE + POLISH', col: '#5b6475', px: 56}, {t: '$650', col: '#d8343f', px: 200}], {w: 600, h: 780}), 0, .016, 0, {parent: g, rx: -PI / 2, alpha: true, ei: .15}); cae(K, g, 0, .8, .3); return va(M, p, [-.4, 2.3, 1.7], [-.1, 1.95, 1.25], [-.1, .77, .02], [-.1, .77, .1], {fov: 34}) }
    if (v === 'compara') { estudio(M, {fondo: '#f5a596'}); const y = await TU(M, {x: -.75, y: .75, z: .1, ry: .45, h: 1.05, expr: 'preocupada'}); cambia(M, y, 'preocupada', 'shock', d * .4); return va(M, p, [-.2, 1.75, 3.8], [-.1, 1.65, 3.2], [.15, 1.32, 0], [.15, 1.34, 0], {fov: 32}) }
    const h = await setLois(M, {silla: false, manchas: 1}), K = kit(M); await LOIS(M, {...h.marcas.lois, expr: 'neutra'});
    const s = await PIEDRA(M, {...h.marcas.piedra, expr: v === 'anota' ? 'canchera' : 'wow', tramos: [[0, 'interact-right']]});
    await TU(M, {...h.marcas.tu, expr: 'preocupada'});
    if (v === 'llega') { const m = mano(K, {x: -.5, y: .7, z: .1, ry: PI, manga: '#8d929c', piel: '#d99a72', s: .7}); K.tick(t => { m.position.set(lerp(-.7, -.1, u01(t, 0, d)), .7, .1 + Math.sin(t * 3) * .1) }); return toma(M, p, 'lois.isla', {dx: -.45, k: 1.08}) }
    const hoja = K.grupo(); K.rb(.2, .26, .012, '#fffdf6', 0, 0, 0, {parent: hoja, rad: .004}); for (let i = 0; i < 4; i++) K.bx(.13, .014, .002, '#8a90a0', 0, .07 - i * .045, .008, {parent: hoja}); lleva(M, s, 'left', hoja, [.1, .08, .14]); return va(M, p, [-.2, 1.75, 3.0], [-.6, 1.6, 2.4], [-1.35, 1.1, .1], [-1.4, 1.12, .1], {fov: 32}) },
  // TÚ firma el cheque con la lengua afuera. v: 'cheque' | 'nadie' (llamás a nadie: celular sin contacto)
  async e6a_cheque(M, p) { const v = p.v ?? 'cheque', d = D(p);
    if (v === 'nadie') { const K = estudio(M, {fondo: '#4a4f6a', preset: 'interiorNoche', brillo: 1.9}); const c = celular(K, {x: -.1, y: 1.5, s: .95}); c.chat({nombre: 'INSURANCE', globos: ['No policy found.']}); pop(K, c, 0, .2); const q = rot(K, 'YOU CHOSE GAS', .8, .2, {x: .7, y: .95, z: .2, ry: -.2, fondo: '#ffd23f'}); pop(K, q, d * .5); bidon(K, {x: .7, y: .1, z: .2}); return va(M, p, [.5, 1.7, 3.6], [.15, 1.55, 3.0], [.15, 1.4, 0], [.15, 1.4, 0], {fov: 34}) }
    const h = await cocina(M, {cifra: '650'}, {expr: 'preocupada'}), K = kit(M); const c = rot(K, ['STONE CO.', '$650.00'], .5, .26, {x: 0, y: .767, z: .2, rx: -PI / 2, fondo: '#dff3e4', col: '#1f5c3a'}); const b = K.grupo(); K.cy(.012, .2, '#2d4f8a', 0, .1, 0, {parent: b}); b.rotation.set(.5, 0, -.5); K.tick(t => { b.position.set(-.15 + u01(t, 0, d) * .3 + Math.sin(t * 16) * .015, .78, .24) });
    const lengua = K.sp(.022, '#ff6f8a', 0, 0, 0, {parent: h.y.getObjectByName('head'), s: [1.1, .7, .8], cast: false}); lengua.position.set(.035, .045, .185);
    return va(M, p, [.75, 1.75, 2.2], [.3, 1.55, 1.75], [0, .98, -.2], [0, 1.0, -.25], {fov: 34}) },
  // marzo: el seguro. v: 'auto' (TÚ estacionada comprándolo) | 'celu' (la compra en pantalla) | 'mancha' (la isla: NOT COVERED) | 'poliza' (la letra chica con lupa)
  async e6a_seguro(M, p) { const v = p.v ?? 'auto', d = D(p);
    if (v === 'celu') { const K = estudio(M, {fondo: '#8fd9c2'}); const g = K.grupo(0, 1.45, .1, {ry: -.1}); K.rb(.92, 1.3, .06, '#22252f', 0, 0, 0, {parent: g, rad: .05}); rot(K, ['LIABILITY', 'INSURANCE'], .82, .34, {parent: g, y: .4, z: .035, fondo: '#2d4f8a', col: '#ffffff'}); rot(K, '$51 / MONTH', .82, .24, {parent: g, y: .06, z: .035, fondo: '#ffffff'}); const b = rot(K, 'BUY', .6, .2, {parent: g, y: -.32, z: .04, fondo: '#2fc0b0', col: '#ffffff'}); K.tick(t => { b.scale.setScalar(t > d * .5 && t < d * .5 + .18 ? .85 : 1) }); const m = mano(K, {x: .9, y: 1.05, z: .35, rz: .25, s: .8}); K.tick(t => { const u = ease(u01(t, d * .15, d * .5)); m.position.set(lerp(1.3, .3, u), lerp(.7, 1.12, u), .3) });
      return va(M, p, [.5, 1.6, 3.2], [.05, 1.5, 2.6], [0, 1.4, 0], [0, 1.4, 0], {fov: 34}) }
    if (v === 'poliza') { const K = estudio(M, {fondo: '#bba9ee'}); K.rb(1.0, .012, 1.0, '#fffdf6', -.1, .757, 0, {rad: .003}); rot(K, 'YOUR POLICY', .8, .16, {x: -.1, y: .77, z: -.36, rx: -PI / 2}); for (let i = 0; i < 14; i++) K.bx(.82 - (i % 3) * .1, .004, .016, '#8a90a0', -.1 - (i % 3) * .05, .766, -.2 + i * .045); const ex = rot(K, 'EXCLUSIONS', .46, .1, {x: -.2, y: .775, z: .14, rx: -PI / 2, fondo: '#ffd23f'}); ex.visible = true; const g = K.grupo(0, .92, .1); K.to(.17, .022, '#2b2f3d', 0, 0, 0, {parent: g, rx: PI / 2}); K.cy(.16, .006, K.vidrio(.18, '#cfefff'), 0, 0, 0, {parent: g}); K.rb(.28, .04, .05, '#2b2f3d', .24, 0, .18, {parent: g, rad: .018, ry: -.65}); K.tick(t => { const u = ease(u01(t, 0, d * .7)); g.position.set(lerp(.4, -.15, u), .92, lerp(-.3, .14, u)) });
      return va(M, p, [-.4, 2.4, 1.7], [-.15, 2.0, 1.25], [-.1, .77, 0], [-.15, .77, .08], {fov: 34}) }
    if (v === 'mancha') { const h = await setLois(M, {silla: false, manchas: 1}), K = kit(M); const s = rot(K, 'NOT COVERED', .9, .24, {x: 0, y: 1.0, z: .05, rz: .08, fondo: '#d8343f', col: '#ffffff'}); cae(K, s, .25, .9, .3); return toma(M, p, 'lois.mancha', {k: 1.3, dy: .08}) }
    const h = await setVereda(M, {hora: 'manana', auto: 'tu', autoX: 1.6, carga: true}), K = kit(M); const a = h.piezas.auto, as = a.asiento;
    const y = await TU(M, {look: 'casa', expr: 'neutra', tramos: [[0, 'sit']]}); a.add(y); y.position.set(as.x, as.y - .12, as.z); y.rotation.y = .35;
    const cel = K.rb(.09, .17, .02, '#22252f', 0, 0, 0, {rad: .012}); cel.visible = false; return va(M, p, [3.8, 1.9, 8.0], [2.6, 1.65, 6.0], [1.5, 1.05, 2.4], [1.45, 1.15, 2.5], {fov: 30}) },
  // LOIS te entrega un trapo doblado. v: 'entrega' | 'habla' (agua y un paño suave) | 'medalla' (el trapo en tus manos, como una medalla)
  async e6a_trapo(M, p) { const v = p.v ?? 'entrega', d = D(p), h = await setLois(M, {silla: false, manchas: 0}), K = kit(M);
    const l = await LOIS(M, {x: .65, y: 0, z: .8, ry: -.75, expr: v === 'habla' ? 'neutra' : 'canchera', tramos: [[0, v === 'habla' ? 'idle' : 'interact-right']]});
    const y = await TU(M, {x: -.55, y: 0, z: .8, ry: .75, expr: 'preocupada', tramos: [[0, v === 'medalla' ? 'emote-yes' : 'idle']]});
    const t = K.grupo(.05, .6, 1.0); K.rb(.3, .09, .24, '#2fc0b0', 0, 0, 0, {parent: t, rad: .04, r: 1}); K.bx(.31, .012, .06, '#ffffff', 0, .048, 0, {parent: t});
    if (v === 'habla') { habla(M, l, 'neutra'); t.position.set(.45, .55, 1.05); y.visible = false; return va(M, p, [-.2, 1.45, 3.6], [.1, 1.38, 3.0], [.6, .92, .8], [.62, .94, .8], {fov: 28}) }
    if (v === 'medalla') { cambia(M, y, 'wow', 'feliz', d * .5); t.position.set(-.35, .7, 1.15); t.rotation.x = .3; K.tick(tm => { t.position.y = lerp(.5, .68, ease(u01(tm, 0, d * .6))) }); return va(M, p, [.5, 1.55, 4.2], [.05, 1.42, 3.4], [-.35, .9, .85], [-.37, .93, .85], {fov: 30}) }
    K.tick(tm => { const u = ease(u01(tm, .1, d * .8)); t.position.set(lerp(.4, -.25, u), .62 + Math.sin(u * PI) * .1, 1.05) }); return va(M, p, [.1, 1.6, 4.0], [0, 1.45, 3.3], [0, .98, .85], [0, 1.0, .85], {fov: 30}) },
  // la etiqueta roja en el rociador de vinagre. v: 'pega' (la mano la pega) | 'queda' (NO STONE, el rociador sigue ahí)
  async e6a_etiqueta(M, p) { const v = p.v ?? 'pega', d = D(p);
    if (v === 'pega') { const K = estudio(M, {fondo: '#f5a596'}); const a = rociador(K, {x: 0, y: .75, z: 0, s: 2.2}); const g = K.grupo(.0, 1.2, .5); rot(K, 'NO STONE', .34, .17, {parent: g, fondo: '#d8343f', col: '#ffffff'}); const m = mano(K, {x: .25, y: 1.2, z: .52, s: .7});
      K.tick(t => { const u = ease(u01(t, .1, d * .55)), w = ease(u01(t, d * .65, d)); g.position.set(0, lerp(1.45, 1.1, u), lerp(.9, .25, u)); m.position.set(lerp(.5, .2, u) + w * .5, g.position.y, g.position.z + .03 + w * .2) });
      return va(M, p, [.6, 1.6, 2.6], [.1, 1.4, 1.9], [0, 1.12, 0], [0, 1.12, 0], {fov: 34, sacude: t => Math.abs(t - d * .55) < .1 ? .012 : 0}) }
    const h = await setLois(M, {silla: false}), K = kit(M); rociador(K, {x: 0, y: h.piezas.tapa, z: .15, s: 1.2, etiqueta: 'NO STONE'}); senator(K, {...h.marcas.senator, s: 1}).mirar(.6, .1); return va(M, p, [-.3, 1.4, 1.9], [0, 1.18, 1.25], [-.12, .88, .1], [-.04, .85, .12], {fov: 34}) },
};

export const TOMAS = {...T0, ...T1, ...T2, ...T3};

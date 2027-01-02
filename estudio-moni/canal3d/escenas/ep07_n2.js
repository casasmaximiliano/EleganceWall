// EP07 (expendedoras, Tulsa) · secciones 4, 5 y 6 (LEVEL 3 no es pasivo · COSTO OCULTO #2 el termómetro · COSTO OCULTO #3 el candado). Tomas con prefijo e7b_.
// p.v elige la vista; p.ev = segundos (de la toma) en que pasa cada cosa, los calcula guiones/gen/ep07_plan_n2.py.
// Prueba: node foto.js "ep07&q=borrador&toma=e7b_dale&dur=4&p={\"v\":\"habla\"}" out/prueba/e7b 0,2,3.9
import * as C from './ep07_comun.js';
const {kit, P, luz, u01, D, ease, lerp, va, toma, pop, cae, estudio, suma, enMano, derecho, cara, caras, vapor, ySentado, placa, cargarFuentes,
  TU, BROCK, DALE, TECNICO, GERENTE, MUDANCERO, OFICINISTA, lugnut, expendedora, calcomania, libreta, lata, cajaLatas, moneda, lataMonedas, celular,
  notaPegada, pelusa, compresor, destornillador, lectorRoto, carretilla, camioneta, candado, VEND,
  setGomeria, setDescanso, setMotel, setCocina, setMapaTulsa, setTaller, setDanza, setGaraje} = C;

const PI = Math.PI;
const ev = (p, i, def) => p.ev?.[i] ?? def;
const habla = (M, o, a = 'hablando', b = 'feliz') => { const f = caras(M, o, [a, b]); kit(M).tick(t => f((t * 2.7) % 1 < .55 ? a : b)) };
const cambia = (M, o, a, b, t0) => { const f = caras(M, o, [a, b]); kit(M).tick(t => f(t < t0 ? a : b)) };
const mira = (M, p, A, B, MA, MB = MA, fov = 32) => va(M, p, A, B, MA, MB, {fov});
const sit = [[0, 'sit']];
const GORRA = i => ({gorro: 'gorra', gorroColor: i ? '#2f6fd0' : '#d8343f', delantal: '#5b6475'});
const cartel = (K, txt, w, h, x, y, z, o = {}) => placa(K, txt, w, h, {x, y, z, fondo: '#fff8ec', col: P.tinta, ...o});
// mueve un personaje o una pieza de a a b entre t0 y t1
const andar = (M, o, a, b, t0, t1) => kit(M).tick(t => { const u = ease(u01(t, t0, t1)); o.position.x = lerp(a[0], b[0], u); o.position.z = lerp(a[1], b[1], u) });
const hueso = (o, n) => o.getObjectByName(n);
const brazo = (o, lado, rx, rz = 0) => suma(o, () => { const a = hueso(o, 'arm-' + lado); if (a) { a.rotation.x = rx; if (rz) a.rotation.z = rz } });
// inserto sobre una mesa (tapa en y = .752)
async function mesa(M, {fondo = '#ffd9a0', mesaC = P.madera, preset = 'interior', brillo = 1} = {}) { await cargarFuentes(); return estudio(M, {fondo, mesa: mesaC, preset, brillo}) }

export const TOMAS = {
  // ======================= SECCIÓN 4 · LEVEL 3 · no es pasivo =======================
  // gomería de Dale. p.v: 'tarjeta' | 'general' (Dale saluda) | 'cero' (cartel COMMISSION 0%) | 'galleta' (Lugnut mira la galletita) | 'recibo' (Lugnut se come el recibo, TÚ confundida)
  async e7b_dale(M, p) { const v = p.v ?? 'general', s = await setGomeria(M), K = kit(M), d = D(p);
    const dale = await DALE(M, {...s.marcas.dale, expr: v === 'galleta' ? 'preocupada' : 'feliz', tramos: [[0, v === 'general' ? 'emote-yes' : 'idle']]});
    const t = await TU(M, {...s.marcas.tu, expr: v === 'recibo' ? 'shock' : 'feliz'});
    const perro = lugnut(K, {...s.marcas.lugnut, orejas: .35});
    if (v === 'recibo') { const r = K.grupo(0, -.1, .28, {parent: perro.cabeza}); K.rb(.11, .2, .006, '#fffef6', 0, -.05, 0, {parent: r, rad: .002}); for (let i = 0; i < 4; i++) K.bx(.08, .008, .003, '#8b93ab', 0, -i * .035, .005, {parent: r});
      K.tick(t2 => { r.rotation.z = Math.sin(t2 * 9) * .18; r.position.y = -.1 + Math.abs(Math.sin(t2 * 7)) * .025; perro.mirar(Math.sin(t2 * 5) * .12, .05) });
      return mira(M, p, [.25, 1.35, 2.35], [.05, 1.25, 1.95], [-.25, .72, -.7], [-.3, .72, -.7]) }
    if (v === 'galleta') { const g = K.grupo(-1.1, .95, -.35); K.rb(.13, .03, .13, '#e8b56a', 0, 0, 0, {parent: g, rad: .012}); K.tick(t2 => { g.position.y = .95 + Math.sin(t2 * 3) * .02; perro.orejas(ease(u01(t2, .2, .6))); perro.mirar(-.5, -.25) });
      return mira(M, p, [.2, 1.45, 2.5], [-.15, 1.3, 2.05], [-1.0, .85, -.6], [-.95, .85, -.6]) }
    if (v === 'cero') { const c = cartel(K, ['COMMISSION', '0%'], 1.05, .62, -.45, 2.0, -1.2, {fondo: '#23252d', col: '#ffd23f'}); pop(K, c, ev(p, 0, .3)); habla(M, dale, 'feliz', 'canchera'); return toma(M, p, 'gomeria.dale', {dx: .35, dy: .2, k: 1.35}) }
    return toma(M, p, 'gomeria.general') },
  // Lugnut levanta las orejas: las monedas suenan detrás de la pared. p.ev[0] = cuando tintinea
  async e7b_lugnut(M, p) { const s = await setGomeria(M), K = kit(M), t0 = ev(p, 0, .6), perro = lugnut(K, {...s.marcas.lugnut});
    const ms = [0, 1, 2, 3, 4].map(i => moneda(K, {x: .1 + i * .06, y: 1.5, z: -.3, s: 1.4, rx: PI / 2}));
    K.tick(t => { perro.orejas(ease(u01(t, t0, t0 + .25))); perro.mirar(.55 * ease(u01(t, t0, t0 + .35)), -.12); ms.forEach((m, i) => { const u = u01(t, t0 - .5 + i * .09, t0 + .35 + i * .09); m.visible = u > 0 && u < 1; m.position.y = 1.35 - u * u * .95; m.rotation.z = u * 9 + i }) });
    const c = cartel(K, 'HEARS QUARTERS', .85, .17, -.52, 1.06, -.35); pop(K, c, t0 + .2);
    return mira(M, p, [.05, 1.15, 1.9], [-.35, 1.02, 1.45], [-.5, .68, -.4], [-.55, .68, -.4]) },
  // Dale habla. p.v: 'habla' (primer plano) | 'naranja' (señala la máquina sin naranja)
  async e7b_dale_habla(M, p) { const v = p.v ?? 'habla', s = await setGomeria(M), K = kit(M);
    if (v === 'naranja') { s.piezas.maquina.visible = false; expendedora(K, {x: 1.0, z: -2.35, calco: 'nueva', naranja: false}); const c = cartel(K, 'OUT OF ORANGE', .85, .19, .85, 2.02, -1.9, {fondo: VEND.naranja, col: '#23252d'}); pop(K, c, ev(p, 0, .35));
      const dale = await DALE(M, {x: -.15, y: 0, z: -1.35, ry: .35, expr: 'preocupada', tramos: [[0, 'interact-left']]}); habla(M, dale, 'hablando', 'preocupada');
      return mira(M, p, [1.0, 1.55, 2.5], [.8, 1.5, 2.0], [.4, 1.0, -1.7], [.45, 1.0, -1.7]) }
    const dale = await DALE(M, {...s.marcas.dale, expr: 'canchera', tramos: [[0, 'emote-no'], [1.6, 'idle']]}); habla(M, dale, 'hablando', 'canchera'); lugnut(K, {...s.marcas.lugnut, orejas: .6});
    return toma(M, p, 'gomeria.dale', {dy: -.08, k: 1.35}) },
  // la libreta violeta de noche. p.v: 'dale' (DALE = ORANGE, se subraya) | 'notas' (Motel wants water) | 'patada' (acercamiento a la nota del dólar)
  async e7b_notas(M, p) { const v = p.v ?? 'dale', K = await mesa(M, {fondo: '#3d3a63', preset: 'interiorNoche', brillo: 1.7}), d = D(p);
    const l = libreta(K, {x: 0, y: .752, z: 0, pagina: v === 'dale' ? 'dale' : 'notas', izq: v === 'dale' ? 'notas' : 'cuenta', f: 0});
    if (v === 'dale') K.tick(t => l.pagina('dale', u01(t, ev(p, 0, .8), ev(p, 0, .8) + .8)));
    lata(K, {x: .62, y: .752, z: -.25}); for (let i = 0; i < 5; i++) moneda(K, {x: -.62 + (i % 2) * .07, y: .752 + i * .008, z: -.15 + i * .02});
    if (v === 'notas') return mira(M, p, [.35, 2.15, 1.0], [.22, 1.95, .85], [.08, .75, .08], [.14, .75, .06]);
    if (v === 'patada') return mira(M, p, [.3, 1.75, .6], [.24, 1.6, .5], [.2, .75, .02], [.2, .75, .02]);
    return mira(M, p, [-.2, 2.25, 1.15], [.1, 1.95, .9], [0, .75, .08], [.15, .75, .06]) },
  // TÚ lee la libreta de noche en la cocina y sonríe: Brock pensó en todo
  async e7b_lee(M, p) { const s = await setCocina(M, {hora: 'interiorNoche'}), K = kit(M), t = await TU(M, {...s.marcas.tu, tramos: sit, expr: 'neutra', look: 'casa'});
    libreta(K, {x: -.05, y: .752, z: .16, s: .75, pagina: 'notas', izq: 'dale'}); lata(K, {x: .55, y: .752, z: .1}); cambia(M, t, 'neutra', 'feliz', ev(p, 0, 1.2));
    return mira(M, p, [.75, 1.85, 2.5], [.35, 1.65, 2.05], [-.1, 1.02, -.2], [-.15, 1.02, -.2]) },
  // patada abajo a la izquierda y la máquina escupe el billete. p.ev[0] = el golpe
  async e7b_patada(M, p) { const s = await setGomeria(M), K = kit(M), t0 = ev(p, 0, .35), q = s.piezas.maquina;
    const t = await TU(M, {x: .22, y: 0, z: -1.72, ry: 1.15, expr: 'canchera'}); cambia(M, t, 'canchera', 'wow', t0 + .35);
    suma(t, tt => { const l = hueso(t, 'leg-right'), u = u01(tt, t0 - .22, t0) * (1 - u01(tt, t0 + .1, t0 + .35)); if (l) l.rotation.x = -1.25 * u });
    K.tick(tt => { q.billete(ease(u01(tt, t0 + .18, t0 + .5))); q.rotation.z = tt > t0 && tt < t0 + .3 ? Math.sin((tt - t0) * 60) * .018 : 0 });
    const c = cartel(K, 'KICK!', .42, .18, .5, .62, -1.5, {fondo: '#ffd23f'}); K.tick(tt => { c.visible = tt >= t0 && tt < t0 + .6; c.scale.setScalar(.7 + .3 * u01(tt, t0, t0 + .15)) });
    return mira(M, p, [1.1, 1.5, 1.7], [.9, 1.35, 1.15], [.65, .85, -1.9], [.68, .87, -1.9]) },
  // call center: la gente se toca los bolsillos y se va. p.v: 'general' | 'bolsillos' (primer plano, cartel NO COINS)
  async e7b_bolsillos(M, p) { const v = p.v ?? 'general', s = await setDescanso(M, {}), K = kit(M), d = D(p);
    if (v === 'bolsillos') { const o = await OFICINISTA(M, 1, {x: -.15, y: 0, z: -.9, ry: .25, expr: 'triste', tramos: [[0, 'idle']]});
      suma(o, t => { for (const [n, sg] of [['arm-left', 1], ['arm-right', -1]]) { const a = hueso(o, n); if (a) { a.rotation.x = -.35 + Math.sin(t * 11 + sg) * .22; a.rotation.z = sg * .12 } } });
      const c = cartel(K, 'NO COINS', .62, .2, .68, 1.62, -.8, {fondo: VEND.rojo, col: '#ffffff'}); pop(K, c, ev(p, 0, .4));
      return mira(M, p, [.6, 1.6, 2.7], [.4, 1.5, 2.25], [.15, 1.1, -.9], [.15, 1.1, -.9]) }
    const a = await OFICINISTA(M, 0, {...s.marcas.cola[0], expr: 'neutra', tramos: [[0, 'idle'], [d * .45, 'walk']]}), b = await OFICINISTA(M, 2, {...s.marcas.cola[1], expr: 'triste', tramos: [[0, 'idle'], [d * .65, 'walk']]});
    for (const [o, t0, x1] of [[a, d * .45, -3.6], [b, d * .65, 3.4]]) { suma(o, t => { if (t < t0) { const q = hueso(o, 'arm-right'); if (q) q.rotation.x = -.35 + Math.sin(t * 11) * .25 } }); const x0 = o.position.x, ry0 = o.rotation.y; K.tick(t => { const u = u01(t, t0, t0 + d * .6); o.position.x = lerp(x0, x1, u); o.rotation.y = t < t0 ? ry0 : (x1 > x0 ? PI / 2 : -PI / 2) }) }
    return toma(M, p, 'descanso.general', {k: .92}) },
  // TÚ instala el lector de tarjetas: destornillador, y el lector aparece en la máquina. p.ev[0] = aparece
  async e7b_instala(M, p) { const s = await setDescanso(M, {}), K = kit(M), t0 = ev(p, 0, 1.0), q = s.piezas.bebidas;
    const t = await TU(M, {x: .12, y: 0, z: -1.55, ry: -2.35, expr: 'canchera', tramos: [[0, 'interact-right']]});
    derecho(M, t, enMano(M, t, g => destornillador(K, {parent: g, ry: PI / 2, s: .9}), {x: .26, y: .02, z: .08}));
    K.tick(tt => q.lector(tt >= t0, tt >= t0 + .5));
    const c = cartel(K, 'CARD READER', .6, .14, -.85, 1.42, -1.8, {fondo: '#2d4f8a', col: '#ffffff'}); pop(K, c, t0);
    return mira(M, p, [-2.3, 1.5, .15], [-1.9, 1.38, -.25], [-.15, .9, -1.75], [-.18, .9, -1.75], 36) },
  // tres máquinas y a cada una le brota su lector; cartel 3 × $329 (el recibo va a la derecha). p.ev[0] = primero
  async e7b_lectores(M, p) { const K = await mesa(M, {fondo: '#9bd6c8', mesaC: '#e6ded2'}), t0 = ev(p, 0, .4);
    const ms = [['bebidas', -1.75], ['snacks', -.5], ['bebidas', .75]].map(([tipo, x], i) => expendedora(K, {x, y: .752, z: -.5, s: .82, tipo, calco: 'nueva', color: i === 2 ? '#2f8f8a' : undefined}));
    K.tick(t => ms.forEach((m, i) => m.lector(t >= t0 + i * .35, t >= t0 + i * .35 + .45)));
    const c = cartel(K, '3 × $329', 1.25, .34, -.5, 2.62, -.35, {fondo: '#23252d', col: '#ffd23f'}); pop(K, c, t0 + .8);
    return mira(M, p, [.6, 2.0, 5.5], [.35, 1.95, 5.0], [.35, 1.62, -.4], [.3, 1.62, -.4]) },
  // el lector en primer plano. p.v: 'mes' ($9.95 A MONTH) | 'pct' (de cada $1 con tarjeta, casi 6¢ se van)
  async e7b_cargo(M, p) { const v = p.v ?? 'mes', K = await mesa(M, {fondo: v === 'mes' ? '#f5a596' : '#bfd9f0'}), t0 = ev(p, 0, .35);
    const lec = K.grupo(.6, 1.35, 0, {s: 4.2}); K.rb(.15, .2, .045, '#22252f', 0, 0, 0, {parent: lec, rad: .018}); K.rb(.11, .075, .006, K.mat('#44e07a', {e: '#44e07a', ei: .9}), 0, .035, .03, {parent: lec, rad: .004}); cartel(K, 'TAP', .11, .045, 0, -.045, .045, {parent: lec, fondo: '#22252f', col: '#ffffff'});
    if (v === 'mes') { const a = cartel(K, ['$9.95', 'A MONTH'], .9, .68, -.42, 1.55, 0); pop(K, a, t0); const b = cartel(K, 'EACH READER', .7, .16, -.42, 1.02, .05, {fondo: '#2d4f8a', col: '#ffffff'}); pop(K, b, t0 + .5) }
    else { const a = cartel(K, ['~6¢', 'OF EVERY $1'], .95, .68, -.45, 1.6, 0); pop(K, a, t0); const ms = [0, 1, 2, 3, 4, 5].map(i => moneda(K, {x: -.75 + i * .15, y: 1.07, z: .15, s: 1.6, rx: PI / 2, color: '#e9b44c'}));
      K.tick(t => ms.forEach((m, i) => { const u = ease(u01(t, t0 + .3 + i * .1, t0 + .9 + i * .1)); m.position.x = lerp(-.75 + i * .15, .55, u); m.position.y = 1.07 + Math.sin(u * PI) * .35; m.visible = u < .98 })) }
    return mira(M, p, [.25, 1.65, 3.6], [.1, 1.55, 3.15], [0, 1.36, 0], [0, 1.36, 0], 30) },
  // beep: el teléfono toca el lector y se pone verde. p.ev[0] = beep
  async e7b_beep(M, p) { const s = await setDescanso(M, {lector: true}), K = kit(M), t0 = ev(p, 0, .35), q = s.piezas.bebidas;
    const tel = K.grupo(0, 0, 0, {ry: -.25}); K.rb(.1, .19, .016, '#22252f', 0, 0, 0, {parent: tel, rad: .012}); K.rb(.085, .165, .004, K.mat('#6fa8ff', {e: '#6fa8ff', ei: .6}), 0, 0, .0105, {parent: tel, rad: .004});
    K.sp(.05, '#d99a72', .045, -.1, .02, {parent: tel, s: [1, 1.3, .8]}); K.cy(.035, .25, '#f5c542', .1, -.22, .06, {parent: tel, rz: .7, rx: -.4});
    K.tick(t => { const u = ease(u01(t, 0, t0)), b = ease(u01(t, t0 + .35, t0 + .9)); tel.position.set(lerp(.1, -.3, u) + b * .35, lerp(.55, .74, u) - b * .1, lerp(-1.45, -1.87, u) + b * .3); q.lector(true, t >= t0) });
    const c = cartel(K, 'BEEP', .24, .1, -.08, .93, -1.86, {fondo: '#44e07a'}); pop(K, c, t0);
    return mira(M, p, [.35, 1.05, -.6], [.2, .98, -.8], [-.3, .74, -1.95], [-.32, .74, -1.95], 36) },
  // clunk: la lata cae a la bandeja
  async e7b_clunk(M, p) { const s = await setDescanso(M, {lector: true}), K = kit(M), t0 = ev(p, 0, .15), q = s.piezas.bebidas; q.lector(true, true); q.caer(t0);
    const c = cartel(K, 'CLUNK', .34, .13, -.38, .52, -1.86, {fondo: '#ffd23f'}); pop(K, c, t0 + .4);
    return mira(M, p, [.0, .85, -.3], [-.2, .75, -.6], [-.72, .45, -1.95], [-.75, .4, -1.95], 40) },
  // ventas que suben: tres pilas de latas con su mes y su monto, cada una en su palabra. p.ev = [marzo, abril, junio]
  async e7b_ventas(M, p) { const K = await mesa(M, {fondo: '#ffd27a', mesaC: '#8a5a3c'}), d = D(p);
    [['MAR', '$1,350', 3, VEND.rojo, -1.15], ['APR', '$1,700', 5, VEND.naranja, 0], ['JUN', '$1,970', 7, VEND.turquesa, 1.15]].forEach(([mes, monto, n, col, x], i) => { const t0 = ev(p, i, .3 + i * 1.2), g = K.grupo(x, .752, 0);
      for (let k = 0; k < n; k++) cae(K, cajaLatas(K, {parent: g, y: k * .15, nx: 5, nz: 2, color: col, ry: ((k * 7) % 5 - 2) * .04}), i ? t0 + k * .05 - .1 : k * .05 - .3, .6, .35);   // la primera pila ya cae en t=0
      const c = cartel(K, [mes, monto], .82, .46, x, .752 + n * .17 + .38, .05); pop(K, c, t0) });
    return mira(M, p, [.5, 2.25, 5.4], [-.15, 2.2, 4.9], [0, 1.62, 0], [.05, 1.65, 0]) },
  // junio de cerca: la pila más alta, $1,970
  async e7b_junio(M, p) { const K = await mesa(M, {fondo: '#ffd27a', mesaC: '#8a5a3c'}); for (let k = 0; k < 7; k++) cajaLatas(K, {x: 0, y: .752 + k * .15, z: 0, nx: 5, nz: 2, color: VEND.turquesa, ry: ((k * 7) % 5 - 2) * .04});
    const c = cartel(K, ['JUNE', '$1,970'], .82, .46, 0, 2.18, .05); pop(K, c, ev(p, 0, .1)); const t = await TU(M, {x: .95, y: .752, z: .2, ry: -.4, expr: 'wow'}); t.scale.multiplyScalar(.72);
    return mira(M, p, [.9, 2.3, 4.4], [.4, 2.15, 3.8], [.2, 1.65, 0], [.15, 1.68, 0]) },
  // casi el número de Brock: TÚ mira la libreta que decía $2,000 en un círculo
  async e7b_casi(M, p) { const K = await mesa(M, {fondo: '#c7a4e8'}), t0 = ev(p, 0, .3);
    const l = libreta(K, {x: -.15, y: .752, z: .0, pagina: '2000', izq: 'notas', f: 0}); K.tick(t => l.pagina('2000', u01(t, t0, t0 + .8)));
    const c = cartel(K, ['JUNE: $1,970'], .66, .17, .55, .94, -.25, {fondo: '#23252d', col: '#ffd23f', rx: -.45}); pop(K, c, t0);
    return mira(M, p, [.5, 2.3, 1.3], [.25, 2.05, 1.05], [.15, .75, .03], [.18, .75, .03]) },
  // motel, mayo: la máquina se traga un billete de cinco. p.v: 'traga' | 'pieza' (TÚ saca el lector roto) | 'roto' (primer plano) | 'nunca' (TÚ mira la ranura vacía)
  async e7b_motel(M, p) { const v = p.v ?? 'traga';
    if (v === 'roto') { const K = await mesa(M, {fondo: '#f5a596'}); const l = lectorRoto(K, {x: .5, y: 1.05, z: 0, s: 3.2}); K.tick(t => { l.rotation.y = -.5 + t * .3 }); destornillador(K, {x: -.25, y: .79, z: .45, s: 2, ry: -.5});
      const c = cartel(K, ['USED BILL READER', '$149'], 1.0, .42, -.5, 1.42, -.2); pop(K, c, ev(p, 0, .4)); return mira(M, p, [.3, 1.9, 3.5], [.15, 1.8, 3.1], [.1, 1.18, 0], [.1, 1.18, 0], 30) }
    const s = await setMotel(M, {hora: v === 'traga' ? 'atardecer' : 'manana'}), K = kit(M), q = s.piezas.maquina, d = D(p);
    if (v === 'traga') { const t0 = ev(p, 0, 1.4); K.tick(t => { q.billete(t < t0 ? 1 - .25 * u01(t, t0 * .4, t0) + Math.sin(t * 30) * .08 * u01(t, .3, .6) : .75 * (1 - ease(u01(t, t0, t0 + .35)))) });
      const a = cartel(K, '$5', .24, .14, .78, 1.17, -1.12, {fondo: '#a9dcb8', col: '#1f5c3a'}); K.tick(t => { a.visible = t < t0 + .35 });
      const t = await TU(M, {...s.marcas.tu, expr: 'feliz'}); cambia(M, t, 'feliz', 'shock', t0 + .2);
      return mira(M, p, [1.3, 1.6, 2.1], [1.0, 1.5, 1.4], [-.05, 1.1, -1.5], [.0, 1.1, -1.5], 34) }
    if (v === 'pieza') { const t = await TU(M, {x: -.75, y: .05, z: -.98, ry: .7, expr: 'preocupada', tramos: [[0, 'interact-left'], [d * .55, 'idle']]});
      q.abrir(.8); const l = lectorRoto(K, {s: 1.4}); C.lleva(M, t, 'left', l, [0, -.02, .12]);
      return mira(M, p, [1.7, 1.6, .9], [1.35, 1.5, .5], [-.45, .95, -1.1], [-.45, .95, -1.1], 36) }
    const t = await TU(M, {x: -.62, y: .05, z: -.9, ry: .35, expr: 'triste'}); q.billete(0); brazo(t, 'right', -.2);
    const c = cartel(K, 'THE $5: GONE', .7, .17, .25, 2.12, -1.0, {fondo: VEND.rojo, col: '#ffffff'}); pop(K, c, ev(p, 0, .3));
    return mira(M, p, [.25, 1.6, 2.4], [.1, 1.55, 1.9], [-.15, 1.4, -1.2], [-.15, 1.4, -1.2], 34) },
  // el reparto. p.v: 'gerente' (TÚ le entrega el sobre al gerente del call center) | 'monedas' (de cada dólar: 15¢ call center, 10¢ motel y lavandería)
  async e7b_comision(M, p) { const v = p.v ?? 'gerente';
    if (v === 'gerente') { const s = await setDescanso(M, {lector: true}), K = kit(M), t0 = ev(p, 0, .5);
      const g = await GERENTE(M, {x: .75, y: 0, z: -.9, ry: -.75, expr: 'feliz', tramos: [[0, 'idle'], [t0, 'interact-right']]}); const t = await TU(M, {x: -.75, y: 0, z: -.9, ry: .75, expr: 'neutra', tramos: [[0, 'interact-right'], [t0, 'idle']]});
      const so = K.grupo(-.25, .82, -.75, {ry: .1}); K.rb(.3, .19, .016, '#f3e0b0', 0, 0, 0, {parent: so, rad: .006}); cartel(K, '15%', .16, .09, 0, 0, .04, {parent: so}); andar(M, so, [-.22, -.72], [.2, -.72], t0 * .4, t0 + .5);
      const c = cartel(K, 'CALL CENTER: 15%', 1.0, .2, -.05, 1.9, -.9, {fondo: '#2d4f8a', col: '#ffffff'}); pop(K, c, t0);
      return mira(M, p, [.4, 1.6, 3.2], [.1, 1.5, 2.7], [0, 1.1, -.9], [0, 1.1, -.9], 34) }
    const K = await mesa(M, {fondo: '#a8d8c8'}), t0 = ev(p, 0, .2), t1 = ev(p, 1, 1.1);
    const pilas = (x, n, t) => { for (let i = 0; i < n; i++) cae(K, moneda(K, {x: x + (i % 3 - 1) * .11, y: .752 + ((i / 3) | 0) * .018, z: .05 + ((i % 3) === 1 ? .1 : 0), s: 1.5, color: '#e9b44c'}), t + i * .03, .5, .3) };
    pilas(-.75, 15, t0); pilas(.75, 10, t1);
    const a = cartel(K, ['CALL CENTER', '15¢ / $1'], .95, .46, -.75, 1.33, -.15); pop(K, a, t0); const b = cartel(K, ['MOTEL + LAUNDRY', '10¢ / $1'], .95, .46, .75, 1.33, -.15); pop(K, b, t1);
    return mira(M, p, [.3, 2.15, 3.5], [.1, 2.05, 3.1], [0, 1.08, 0], [0, 1.08, 0], 32) },
  // mensaje de BROCK en el teléfono. p.v: 'pasivo' | 'heard'
  async e7b_msj(M, p) { const v = p.v ?? 'pasivo', K = await mesa(M, {fondo: v === 'pasivo' ? '#9bd6c8' : '#3d3a63', preset: v === 'pasivo' ? 'interior' : 'interiorNoche', brillo: v === 'pasivo' ? 1 : 1.5});
    const c = celular(K, {x: 0, y: 1.55, z: 0, s: .95}); c.recibido('BROCK', v === 'pasivo' ? "How's my passive income? ⛵" : 'OH YEAH. HEARD THEY MIGHT DO THAT.');
    K.tick(t => { c.scale.setScalar(.95 * (.8 + .2 * ease(u01(t, 0, .25)))); c.rotation.z = t > .05 && t < .6 ? Math.sin(t * 48) * .035 : 0 });
    return mira(M, p, [.45, 1.75, 3.6], [.15, 1.65, 3.1], [0, 1.52, 0], [0, 1.52, 0], 30) },
  // BROCK habla desde la reposera del garaje. p.v: 'pasivo' | 'heard' (más cerca, encoge los hombros)
  async e7b_brock(M, p) { const v = p.v ?? 'pasivo', s = await setGaraje(M, {hora: v === 'heard' ? 'atardecer' : 'manana'}), K = kit(M);
    const b = await BROCK(M, {...s.marcas.brock, pantuflas: true, expr: v === 'heard' ? 'preocupada' : 'canchera', tramos: [[0, v === 'heard' ? 'emote-no' : 'emote-yes'], [1.8, 'idle']]});
    habla(M, b, 'hablando', v === 'heard' ? 'preocupada' : 'canchera'); C.folletoLancha(K, {x: 1.75, y: 1.0, z: -.75, ry: -.25});
    return toma(M, p, 'garaje.brock', v === 'heard' ? {k: .9} : {dx: .15}) },
  // once de la noche: TÚ escribe "It's fine" en la cocina. p.v: 'escribe' | 'moneda' (la moneda pegada al codo) | 'horas' (DRIVING · SHOPPING · COUNTING = 8 H)
  async e7b_once(M, p) { const v = p.v ?? 'escribe';
    if (v === 'moneda') { const K = await mesa(M, {fondo: '#3d3a63', preset: 'interiorNoche', brillo: 1.3});
      K.cy(.22, .5, '#f5c542', -1.15, .98, 0, {rz: PI / 2 - .05}); K.cy(.15, .75, '#e8ad88', -.55, .94, 0, {rz: PI / 2}); K.sp(.19, '#e8ad88', -.18, .93, 0); K.cy(.125, .75, '#e8ad88', .17, 1.14, 0, {rz: -.85}); K.rb(.26, .3, .14, '#e8ad88', .5, 1.47, 0, {rad: .07, rz: -.85});
      const m = moneda(K, {x: -.22, y: 1.1, z: .2, s: 2.8, rx: PI / 2 - .7, color: '#e9b44c'}); K.tick(t => { m.scale.setScalar(2.8 * (1 + .14 * Math.max(0, Math.sin(t * 5)))) });
      const c = cartel(K, '25¢', .36, .18, -.65, 1.45, 0, {fondo: '#ffd23f'}); pop(K, c, .3); for (let i = 0; i < 7; i++) moneda(K, {x: -.8 + i * .27, y: .752, z: .38 + (i % 2) * .1, s: 1.3});
      return mira(M, p, [.1, 1.85, 2.7], [-.1, 1.7, 2.35], [-.15, 1.12, 0], [-.18, 1.12, 0]) }
    if (v === 'horas') { const K = await mesa(M, {fondo: '#8d86c0', preset: 'interiorNoche', brillo: 2.0});
      [['DRIVING', -.9], ['SHOPPING', 0], ['COUNTING', .9]].forEach(([s, x], i) => { const c = cartel(K, s, .78, .26, x, 1.65, 0); pop(K, c, ev(p, i, .2 + i * .45)) });
      camioneta(K, {x: -.9, y: .752, z: 0, s: .2, carga: 'latas'}); cajaLatas(K, {x: 0, y: .752, z: .1, nx: 4, nz: 3}); cajaLatas(K, {x: 0, y: .87, z: .1, nx: 4, nz: 3, color: VEND.naranja}); lataMonedas(K, {x: .9, y: .752, z: 0, nivel: .8});
      const t = cartel(K, '8 HOURS A WEEK', 1.5, .34, 0, 2.18, 0, {fondo: '#23252d', col: '#ffd23f'}); pop(K, t, ev(p, 3, 1.6));
      return mira(M, p, [.25, 2.1, 4.3], [.1, 2.0, 3.9], [0, 1.45, 0], [0, 1.45, 0], 32) }
    const s = await setCocina(M, {hora: 'interiorNoche'}), K = kit(M), t = await TU(M, {...s.marcas.tu, tramos: sit, expr: 'cansada', look: 'casa'});
    derecho(M, t, enMano(M, t, g => C.PR.celular(kit(M), {parent: g, s: 1.1, y: -.02}), {x: .27, y: .03, z: .05})); lataMonedas(K, {x: -.6, y: .752, z: .05}); for (let i = 0; i < 9; i++) moneda(K, {x: .15 + (i % 3) * .13, y: .752 + ((i / 3) | 0) * .009, z: .15 + (i % 2) * .08});
    const r = cartel(K, '11 PM', .42, .17, .75, 1.75, -.6, {fondo: '#14161f', col: '#8ff0c0'}); pop(K, r, .2);
    return mira(M, p, [.75, 1.85, 2.7], [.4, 1.7, 2.25], [0, 1.15, -.3], [-.05, 1.15, -.3]) },

  // ======================= SECCIÓN 5 · COSTO OCULTO #2 · el termómetro =======================
  // julio en el call center. p.v: 'tarjeta' | 'general' (el aire gotea) | 'sube' (el termómetro sube a 94°F) | 'muere' (la máquina de bebidas zumba y se apaga)
  async e7b_julio(M, p) { const v = p.v ?? 'general', s = await setDescanso(M, {calor: .35, lector: true}), K = kit(M), q = s.piezas.bebidas, d = D(p);
    s.piezas.aire.gotear(0);
    const sube = (a, b) => K.tick(t => s.piezas.termometro.temp(lerp(a, b, ease(u01(t, 0, d * .8)))));
    if (v === 'sube') { sube(.3, .95); const c = cartel(K, ['NORMAL HIGH', '94°F'], .52, .34, 2.3, 1.72, -2.6, {fondo: '#fff8ec'}); pop(K, c, ev(p, 0, 1.0)); return toma(M, p, 'descanso.termometro', {dx: .22, k: 1.15}) }
    if (v === 'muere') { const t0 = ev(p, 0, 1.4); s.piezas.termometro.temp(.95); K.tick(t => { q.position.x = -.65 + (t < t0 ? Math.sin(t * 55) * .01 * u01(t, .2, t0) : 0); q.encendida(t < t0 && !(t > t0 * .6 && (t * 11) % 1 < .35)); q.lector(t < t0) });
      vapor(K, {x: -.65, y: 1.95, z: -2.4, n: 10, alto: .7, tam: .07});
      const t = await TU(M, {...s.marcas.lado, expr: 'neutra'}); cambia(M, t, 'neutra', 'shock', t0); return toma(M, p, 'descanso.maquinas', {dx: -.45, k: 1.35}) }
    sube(.4, .8); await OFICINISTA(M, 4, {...s.marcas.cola[1], expr: 'cansada'}); await TU(M, {...s.marcas.lado, expr: 'cansada'});
    const j = cartel(K, 'JULY · TULSA', .9, .22, 0, 2.15, -2.65, {fondo: '#ff8a2a', col: '#23252d'}); pop(K, j, .15); return toma(M, p, 'descanso.general') },
  // TÚ abre la puerta: las latas queman; agarra una y la suelta. p.ev[0] = la suelta
  async e7b_caliente(M, p) { const s = await setDescanso(M, {calor: .95}), K = kit(M), q = s.piezas.bebidas, t0 = ev(p, 0, 1.4); q.encendida(false);
    K.tick(t => q.abrir(ease(u01(t, .05, .6))));
    const t = await TU(M, {x: .05, y: 0, z: -1.35, ry: -.25, expr: 'neutra', tramos: [[0, 'interact-right']]}); cambia(M, t, 'neutra', 'shock', t0);
    const la = lata(K, {s: 1.25}); const a = hueso(t, 'arm-right'), v = new M.THREE.Vector3();
    suma(t, tt => { t.updateMatrixWorld(true); v.set(-.28, 0, 0); a.localToWorld(v); const u = u01(tt, t0, t0 + .55); la.position.set(v.x - u * .15, v.y - u * u * .9, v.z + u * .1); la.rotation.z = u * 4; la.visible = u < 1 });
    for (const dx of [-.22, 0, .18]) vapor(K, {x: -.75 + dx, y: 1.35, z: -2.1, n: 12, alto: .65, tam: .055});
    const c = cartel(K, 'HOT!', .34, .17, .25, 1.85, -1.5, {fondo: VEND.rojo, col: '#ffffff'}); pop(K, c, t0);
    return mira(M, p, [.8, 1.65, 1.6], [.45, 1.55, 1.1], [-.3, 1.1, -1.9], [-.32, 1.1, -1.9], 38) },
  // el técnico tirado en el piso con la linterna. p.v: 'piso' | 'saca' (levanta el cilindro negro) | 'dias' (12 días de espera)
  async e7b_tecnico(M, p) { const v = p.v ?? 'piso';
    if (v === 'dias') { const K = await mesa(M, {fondo: '#f5a596'}), t0 = ev(p, 0, .2), d = D(p); cartel(K, 'NEXT OPENING', 1.25, .22, 0, 2.38, 0, {fondo: '#2d4f8a', col: '#ffffff'});
      for (let i = 0; i < 12; i++) { const x = -.75 + (i % 4) * .5, y = 1.98 - ((i / 4) | 0) * .4; const c = cartel(K, String(i + 1), .4, .32, x, y, 0); pop(K, c, .05 + i * .015); const m = cartel(K, i === 11 ? '✓' : '✕', .2, .18, x, y, .08, {fondo: i === 11 ? '#44e07a' : VEND.rojo, col: '#ffffff'}); pop(K, m, t0 + i * .13) }
      return mira(M, p, [.2, 1.9, 4.0], [.08, 1.8, 3.6], [0, 1.65, 0], [0, 1.65, 0], 32) }
    const s = await setDescanso(M, {calor: .95, apagada: false}), K = kit(M), q = s.piezas.bebidas; q.encendida(false);
    const tec = await TECNICO(M, {expr: 'neutra', tramos: [[0, 'idle']]}); C.acostar(tec, {x: .35, y: .33, z: -1.35, rz: PI / 2, ry: .15});
    const lin = K.grupo(-1.25, .1, -1.2); K.cy(.05, .24, '#ffd23f', 0, 0, 0, {parent: lin, rz: PI / 2}); K.sp(.055, K.mat('#fff6c9', {e: '#fff1a8', ei: 2.2}), -.13, 0, 0, {parent: lin});
    const t = await TU(M, {x: 1.15, y: 0, z: -1.45, ry: -.6, expr: 'preocupada'});
    if (v === 'saca') { const g = K.grupo(.5, 0, -.5); compresor(K, {parent: g, s: 1.5}); K.tick(tt => { g.position.y = .015 * Math.abs(Math.sin(tt * 9)) * (1 - u01(tt, .3, .8)); g.rotation.y = .5 * ease(u01(tt, .1, .9)) });   // apoyado al lado, sin atravesar al técnico
      const c = cartel(K, 'COMPRESSOR', .68, .16, .5, .72, -.45, {fondo: '#23252d', col: '#ffd23f'}); pop(K, c, ev(p, 0, .6));
      return mira(M, p, [.55, 1.65, 2.5], [.35, 1.45, 2.05], [.35, .62, -1.1], [.3, .64, -1.1], 36) }
    return mira(M, p, [1.0, 2.0, 3.0], [.6, 1.8, 2.5], [-.1, .45, -1.5], [-.15, .45, -1.5], 36) },
  // el compresor en primer plano: la parte que hace el frío
  async e7b_compresor(M, p) { const K = await mesa(M, {fondo: '#bfd9f0'}); const c = compresor(K, {x: -.3, y: .752, z: 0, s: 2.6}); K.tick(t => { c.rotation.y = -.4 + t * .4 });
    const a = cartel(K, ['IT MAKES', 'THE COLD'], .75, .45, .68, 1.45, 0, {fondo: '#2f6fd0', col: '#ffffff'}); pop(K, a, ev(p, 0, .5));
    return mira(M, p, [.35, 1.9, 3.4], [.12, 1.75, 3.0], [.12, 1.22, 0], [.12, 1.22, 0], 30) },
  // julio: la calcomanía vence otra vez. p.v: 'vence' (se despega la vieja) | 'temprano' (TÚ pega la nueva, contenta)
  async e7b_julio_calco(M, p) { const v = p.v ?? 'vence';
    if (v === 'vence') { const K = await mesa(M, {fondo: '#ffd27a'}), t0 = ev(p, 0, .8); const c = calcomania(K, {x: -.35, y: 1.5, z: 0, w: 1.15, estado: 'vencida'}); K.tick(t => c.despegar(.55 * ease(u01(t, t0, t0 + .5))));
      const h = cartel(K, ['JULY', '1'], .55, .62, .68, 1.5, 0); pop(K, h, .15); return mira(M, p, [.3, 1.75, 3.4], [.12, 1.65, 3.0], [.05, 1.42, 0], [.05, 1.42, 0], 30) }
    if (v === 'cinco') { const K = await mesa(M, {fondo: '#a8d8c8'}), t0 = ev(p, 0, .1); for (let i = 0; i < 5; i++) { const c = calcomania(K, {x: -.9 + i * .45, y: 1.3, z: 0, w: .4, estado: 'nueva'}); pop(K, c, t0 + i * .18) }
      const h = cartel(K, '5 × $75 = $375', 1.4, .34, 0, 1.92, 0, {fondo: '#23252d', col: '#ffd23f'}); pop(K, h, t0 + .6); return mira(M, p, [.25, 1.85, 4.0], [.1, 1.75, 3.6], [0, 1.5, 0], [0, 1.5, 0], 30) }
    const s = await setDescanso(M, {calor: .9, calco: 'vencida'}), K = kit(M), q = s.piezas.bebidas, t0 = ev(p, 0, .8);
    const t = await TU(M, {x: .45, y: 0, z: -1.55, ry: -.45, expr: 'canchera', tramos: [[0, 'interact-left']]});
    K.tick(tt => q.calco(tt < t0 ? 'vencida' : 'nueva'));
    const c = cartel(K, 'EARLY THIS TIME ✓', .9, .18, .2, 1.98, -1.7, {fondo: '#44e07a'}); pop(K, c, t0 + .1);
    return mira(M, p, [.7, 1.75, 1.5], [.4, 1.65, 1.0], [-.05, 1.32, -1.95], [-.08, 1.32, -1.95], 36) },
  // junio contra julio en la misma máquina. p.v: 'junio' ($580) | 'julio' ($380) | 'asco' (un oficinista prueba la gaseosa tibia)
  async e7b_caida(M, p) { const v = p.v ?? 'junio';
    if (v === 'asco') { const s = await setDescanso(M, {calor: 1}), K = kit(M), q = s.piezas.bebidas, t0 = ev(p, 0, .9); q.encendida(false);
      const o = await OFICINISTA(M, 0, {x: -.1, y: 0, z: -1.0, ry: .3, expr: 'neutra', tramos: [[0, 'interact-right'], [t0, 'emote-no']]}); cambia(M, o, 'neutra', 'shock', t0);
      derecho(M, o, enMano(M, o, g => lata(K, {parent: g, y: -.08}), {x: .27, y: .03, z: .05}));
      const c = cartel(K, 'WARM.', .45, .18, .65, 1.65, -.9, {fondo: '#ff8a2a'}); pop(K, c, t0);
      return mira(M, p, [.6, 1.55, 1.6], [.4, 1.45, 1.2], [.15, 1.15, -1.0], [.15, 1.15, -1.0], 34) }
    const K = await mesa(M, {fondo: v === 'junio' ? '#a8d8c8' : '#f5a596', mesaC: '#e6ded2'}), t0 = ev(p, 0, .6);
    const m = expendedora(K, {x: -.7, y: .752, z: -.3, calco: 'nueva', lector: true}); if (v === 'julio') { m.encendida(false); m.lector(false); vapor(K, {x: -.7, y: 2.5, z: -.3, n: 12, alto: .6, tam: .08}) }
    cartel(K, v === 'junio' ? 'JUNE' : 'JULY', .8, .28, .75, 2.2, 0, {fondo: '#23252d', col: '#ffffff'}); const c = cartel(K, v === 'junio' ? '$580' : '$380', 1.15, .52, .75, 1.72, 0, {col: v === 'junio' ? '#1f6b4a' : '#c4332f'}); pop(K, c, t0);
    const n = v === 'junio' ? 6 : 4; for (let i = 0; i < n; i++) cae(K, cajaLatas(K, {x: .75, y: .752 + i * .13, z: 0, nx: 5, nz: 2, color: v === 'junio' ? VEND.turquesa : VEND.rojo}), t0 - .3 + i * .05, .5, .3);
    return mira(M, p, [.45, 2.2, 5.2], [.2, 2.1, 4.7], [.05, 1.68, -.1], [.05, 1.68, -.1]) },
  // las notas en la máquina. p.v: 'una' (pegan WHY) | 'cuatro' | 'dibujo' (primer plano del dibujo de TÚ)
  async e7b_why(M, p) { const v = p.v ?? 'una';
    if (v === 'dibujo') { const K = await mesa(M, {fondo: '#d8343f'}); const n = notaPegada(K, {x: -.1, y: 1.45, z: 0, w: .68, tipo: 'dibujo'}); n.rotation.z = -.05; const w = notaPegada(K, {x: -.85, y: 1.6, z: -.3, w: .42}); w.rotation.z = .16; const w2 = notaPegada(K, {x: .7, y: 1.3, z: -.3, w: .42}); w2.rotation.z = -.2;
      const c = cartel(K, "IT'S YOU", .55, .17, .68, 1.85, 0, {fondo: '#ffd23f'}); pop(K, c, ev(p, 0, .5)); return mira(M, p, [.2, 1.7, 3.3], [.05, 1.6, 2.8], [-.02, 1.42, 0], [-.05, 1.43, 0], 30) }
    const s = await setDescanso(M, {calor: 1}), K = kit(M), q = s.piezas.bebidas, t0 = ev(p, 0, .7); q.encendida(false);
    const W = (x, y, tipo, rz) => { const n = notaPegada(K, {x, y, z: -1.93, tipo, w: .25}); n.rotation.z = rz; return n };
    if (v === 'una') { const o = await OFICINISTA(M, 2, {x: -1.4, y: 0, z: -1.6, ry: 1.75, expr: 'triste', tramos: [[0, 'interact-right']]}); pop(K, W(-.78, 1.22, 'why', .06), t0); return mira(M, p, [.15, 1.55, .35], [-.1, 1.48, -.05], [-.9, 1.12, -1.9], [-.88, 1.14, -1.9], 36) }
    [[-.9, 1.34, 'why', .08], [-.5, 1.22, 'why', -.12], [-.86, .92, 'why', -.06], [-.5, .84, 'dibujo', .1]].forEach(([x, y, tipo, rz], i) => { const n = W(x, y, tipo, rz); if (i) pop(K, n, t0 + (i - 1) * .35) });
    const c = cartel(K, 'FRIDAY', .5, .16, -.65, 2.13, -1.85, {fondo: '#2d4f8a', col: '#ffffff'}); pop(K, c, .15);
    return mira(M, p, [.1, 1.55, .6], [-.2, 1.48, .1], [-.65, 1.2, -1.95], [-.67, 1.2, -1.95], 36) },
  // los serpentines. p.v: 'pregunta' (el técnico y TÚ) | 'limpia' (TÚ cepilla la rejilla de atrás y sale la pelusa) | 'bola' (primer plano: pelusa tamaño gato)
  async e7b_rejilla(M, p) { const v = p.v ?? 'pregunta';
    if (v === 'bola') { const K = await mesa(M, {fondo: '#ffd9a0'}); const g = K.grupo(-.15, .752, 0); pelusa(K, {parent: g, s: 2.6}); for (const s of [-1, 1]) { K.sp(.06, '#ffffff', s * .13, .42, .4, {parent: g}); K.sp(.028, '#1d1a20', s * .13, .42, .455, {parent: g}); K.co(.09, .17, '#9a9aa3', s * .2, .68, 0, {parent: g, rz: -s * .25}) } K.tick(t => { g.rotation.y = Math.sin(t * 2) * .18; g.scale.setScalar(.75 + .25 * ease(u01(t, 0, .4))) });
      const c = cartel(K, ['CAT-SIZED'], .7, .2, .85, 1.55, 0); pop(K, c, ev(p, 0, .4)); return mira(M, p, [.3, 1.85, 3.3], [.1, 1.7, 2.85], [.1, 1.17, 0], [.08, 1.17, 0], 30) }
    if (v === 'limpia') { const K = await mesa(M, {fondo: '#8d86c0', mesaC: '#a8b0bd'}); K.rb(1.5, 1.85, .5, '#a11f2a', -.35, 1.68, -.35, {rad: .04}); K.rb(1.25, .85, .04, '#23252d', -.35, 1.25, -.08, {rad: .02}); for (let i = 0; i < 15; i++) K.bx(.022, .75, .02, '#8a93a5', -.9 + i * .078, 1.25, -.04);
      const t = await TU(M, {x: .72, y: .752, z: .32, ry: -2.05, expr: 'preocupada', tramos: [[0, 'interact-right']]}); t.rotation.y = -1.6; t.scale.multiplyScalar(.82);
      const br = K.grupo(.12, 1.25, .1); K.rb(.34, .08, .07, '#c9834a', 0, 0, .04, {parent: br, rad: .02}); for (let i = 0; i < 8; i++) K.bx(.028, .07, .07, '#fff1c4', -.14 + i * .04, 0, -.03, {parent: br}); K.rb(.22, .045, .04, '#c9834a', .26, -.02, .05, {parent: br, rad: .015}); K.tick(tt => { br.position.x = .12 + Math.sin(tt * 9) * .14; br.position.y = 1.25 + Math.sin(tt * 4) * .08 });
      const g = K.grupo(-.55, .752, .35); pelusa(K, {parent: g, s: 1.6}); const t0 = ev(p, 0, .8); K.tick(tt => { const u = ease(u01(tt, t0, t0 + .7)); g.visible = u > .02; g.scale.setScalar(Math.max(.05, u)); g.position.z = .05 + u * .45 });
      return mira(M, p, [.4, 2.0, 4.1], [.15, 1.85, 3.6], [-.1, 1.4, 0], [-.1, 1.4, 0], 32) }
    const s = await setDescanso(M, {calor: .95}), K = kit(M); s.piezas.bebidas.encendida(false);
    const tec = await TECNICO(M, {x: -.55, y: 0, z: -1.05, ry: .9, expr: 'neutra', tramos: [[0, 'interact-left'], [1.2, 'idle']]}), t = await TU(M, {x: .65, y: 0, z: -1.05, ry: -.9, expr: 'neutra'});
    const f = caras(M, tec, ['hablando', 'neutra']), g = caras(M, t, ['neutra', 'hablando', 'wow']), t0 = ev(p, 0, 2.0);
    K.tick(tt => { f(tt < t0 && (tt * 2.7) % 1 < .55 ? 'hablando' : 'neutra'); g(tt < t0 ? 'neutra' : (tt * 2.7) % 1 < .55 ? 'hablando' : 'wow') });
    const c = cartel(K, 'WHAT COILS?', .66, .18, .65, 1.9, -1.0, {fondo: '#fff8ec'}); pop(K, c, t0);
    return mira(M, p, [.35, 1.6, 2.5], [.15, 1.52, 2.05], [.05, 1.22, -1.05], [.05, 1.22, -1.05], 34) },
  // la libreta, página 9, en violeta: CLEAN THE COILS, EVERY MAY. p.v: 'pagina' | 'salteada' (queda la lata al lado y un sello YOU SKIPPED IT)
  async e7b_coils(M, p) { const v = p.v ?? 'pagina', K = await mesa(M, {fondo: '#3d3a63', preset: 'interiorNoche', brillo: 1.7}), t0 = ev(p, 0, .4);
    const l = libreta(K, {x: 0, y: .752, z: 0, pagina: 'coils', izq: 'notas', f: v === 'pagina' ? 0 : 1}); if (v === 'pagina') K.tick(t => l.pagina('coils', u01(t, t0, t0 + .9)));
    lata(K, {x: .62, y: .752, z: -.25});
    if (v === 'salteada') { const c = cartel(K, 'SKIPPED.', .36, .11, .26, .84, .33, {fondo: VEND.rojo, col: '#ffffff', rx: -PI / 2 + .35, rz: .15}); pop(K, c, t0); return mira(M, p, [.35, 1.95, .95], [.25, 1.75, .8], [.14, .75, .05], [.18, .75, .05]) }
    return mira(M, p, [-.1, 2.2, 1.1], [.12, 1.95, .9], [.05, .75, .06], [.15, .75, .05]) },

  // ======================= SECCIÓN 6 · COSTO OCULTO #3 · el candado =======================
  // septiembre: las puertas de vidrio con cadena. p.v: 'tarjeta' | 'llega' (TÚ llega con 40 latas) | 'candado' (primer plano, p.ev[0] = clanc)
  async e7b_puertas(M, p) { const v = p.v ?? 'llega', s = await setDescanso(M, {apagada: true, puertas: true, candado: true}), K = kit(M), d = D(p);
    for (const q of [s.piezas.bebidas, s.piezas.snacks]) q.encendida(true);
    if (v === 'llega') { const t = await TU(M, {x: -2.6, y: 0, z: 2.0, ry: PI / 2 + .45, expr: 'feliz', tramos: [[0, 'walk'], [d * .65, 'idle']]});
      const g = K.grupo(0, 0, 0); cajaLatas(K, {parent: g, nx: 5, nz: 4}); cajaLatas(K, {parent: g, y: .16, nx: 5, nz: 4, color: VEND.naranja}); suma(t, tt => { const u = ease(u01(tt, 0, d * .65)); t.position.x = lerp(-2.6, -1.15, u); t.position.z = lerp(2.1, 1.75, u); t.rotation.y = lerp(PI / 2 + .3, 2.2, u); g.position.set(t.position.x + Math.sin(t.rotation.y) * .32, .68, t.position.z + Math.cos(t.rotation.y) * .32); g.rotation.y = t.rotation.y; for (const n of ['arm-left', 'arm-right']) { const a = hueso(t, n); if (a) a.rotation.x = -1.2 } });
      cambia(M, t, 'feliz', 'shock', d * .65); const c = cartel(K, 'SEPTEMBER', .8, .2, -1.6, 2.05, 1.15, {fondo: '#ff8a2a'}); pop(K, c, .15);
      return mira(M, p, [1.0, 2.0, 7.2], [.4, 1.8, 6.2], [-.45, 1.75, .9], [-.3, 1.75, .9], 38) }
    const t0 = ev(p, 0, .35); if (v === 'candado') { s.piezas.candado.cerrar(0); K.tick(tt => { s.piezas.candado.cerrar(ease(u01(tt, t0 - .12, t0))); s.piezas.candado.rotation.z = tt > t0 ? Math.sin((tt - t0) * 14) * .16 * Math.max(0, 1 - (tt - t0)) : 0 });
      const c = cartel(K, 'CLANK', .3, .11, .42, 1.22, 1.2, {fondo: '#ffd23f'}); pop(K, c, t0); return toma(M, p, 'descanso.candado') }
    return toma(M, p, 'descanso.puertas') },
  // TÚ contra el vidrio, las manos como binoculares; y las dos máquinas brillando solas. p.v: 'vidrio' | 'adentro' | 'nadie'
  async e7b_vidrio(M, p) { const v = p.v ?? 'vidrio', s = await setDescanso(M, {apagada: true, puertas: v === 'vidrio', candado: v === 'vidrio'}), K = kit(M), d = D(p);
    for (const q of [s.piezas.bebidas, s.piezas.snacks]) q.encendida(true);
    if (v === 'vidrio') { const t = await TU(M, {...s.marcas.vidrio, x: -.9, z: 1.4, expr: 'preocupada'});
      suma(t, () => { for (const [n, sg] of [['arm-left', 1], ['arm-right', -1]]) { const a = hueso(t, n); if (a) { a.rotation.z = sg * .65; a.rotation.y = -sg * 1.75 } } });
      const cab = hueso(t, 'head'); for (const sg of [-1, 1]) { K.rb(.04, .12, .1, '#e8ad88', sg * .17, .12, .2, {parent: cab, rad: .026}) }
      andar(M, t, [-.9, 1.55], [-.9, 1.2], 0, .7); const lz = new M.THREE.PointLight('#ffe2c0', 2.5, 3, 1.4); lz.position.set(-.5, 1.6, .5); M.S.add(lz);
      return mira(M, p, [.6, 1.45, -1.2], [.15, 1.4, -.9], [-.85, 1.15, 1.35], [-.88, 1.15, 1.35], 34) }
    if (v === 'nadie') { const c = cartel(K, 'SENT HOME', .8, .2, 0, 2.12, -2.6, {fondo: '#fff8ec'}); pop(K, c, ev(p, 0, .4)); return toma(M, p, 'descanso.general', {k: .95}) }
    return mira(M, p, [.2, 1.5, 1.2], [-.1, 1.4, .4], [0, 1.1, -2.3], [0, 1.1, -2.3], 36) },
  // TÚ mira el teléfono sin pestañear y la lata se abolla. p.v: 'lata' (p.ev[0] = crac) | 'enero' (DECEMBER → JANUARY)
  async e7b_diciembre(M, p) { const v = p.v ?? 'lata';
    if (v === 'enero') { const K = await mesa(M, {fondo: '#d8343f'}), t0 = ev(p, 0, .9);
      const a = cartel(K, ['HE HEARD:', 'DECEMBER'], .95, .7, -.65, 1.55, 0); pop(K, a, .1); const b = cartel(K, ['HE SOLD:', 'JANUARY'], .95, .7, .65, 1.55, 0, {fondo: '#ffd23f'}); pop(K, b, t0);
      return mira(M, p, [.2, 1.95, 3.9], [.08, 1.85, 3.4], [0, 1.35, 0], [0, 1.35, 0], 32) }
    const s = await setVeredaSimple(M), K = kit(M), t0 = ev(p, 0, 1.6);
    const t = await TU(M, {x: 0, y: 0, z: 0, ry: .25, expr: 'shock'});
    const h = derecho(M, t, enMano(M, t, g => C.PR.celular(kit(M), {parent: g, s: 1.15, y: -.02}), {lado: 'left', x: .27, y: .03, z: .05}));
    const la = lata(K, {s: 1.5}); const a = hueso(t, 'arm-right'), q = new M.THREE.Vector3();
    suma(t, tt => { a.rotation.x = -1.15; const l = hueso(t, 'arm-left'); l.rotation.x = -1.2; t.updateMatrixWorld(true); q.set(-.27, 0, 0); a.localToWorld(q); la.position.set(q.x, q.y - .1, q.z); la.abollar(ease(u01(tt, t0, t0 + .2))) });
    const c = cartel(K, 'CRACK', .3, .12, -.52, 1.1, .35, {fondo: '#ffd23f'}); pop(K, c, t0 + .05);
    return mira(M, p, [.8, 1.45, 3.7], [.5, 1.35, 3.1], [-.05, .82, 0], [-.05, .82, 0], 32) },
  // dos mudanceros inclinan la máquina. p.v: 'peso' (500+ LB) | 'nada' (la máquina no ayuda nunca) | 'camioneta' (la camioneta se hunde, p.ev[0])
  async e7b_mudanza(M, p) { const v = p.v ?? 'peso';
    if (v === 'camioneta') { const s = await setGaraje(M, {carga: null, hora: 'atardecer'}), K = kit(M), cam = s.piezas.camioneta, t0 = ev(p, 0, .8);
      const m = expendedora(K, {parent: cam.caja, x: -1.0, y: .8, z: 0, s: .82, ry: -.15, calco: 'nueva'}); cae(K, m, t0 - .5, 1.0, .5); K.tick(t => cam.hundir(ease(u01(t, t0, t0 + .25))));
      await MUDANCERO(M, 0, {x: -3.9, y: 0, z: 1.2, ry: .9, expr: 'cansada', look: GORRA(0)});
      return mira(M, p, [1.0, 2.3, 7.2], [.2, 2.1, 6.4], [-2.1, 1.45, 1.2], [-2.1, 1.45, 1.2], 36) }
    const s = await setDescanso(M, {calor: .5}), K = kit(M), d = D(p); s.piezas.bebidas.visible = false;
    const g = K.grupo(-.1, 0, -1.4); const m = expendedora(K, {parent: g, x: 0, calco: 'nueva', lector: true}); m.encendida(false); carretilla(K, {parent: g, x: -.65, y: 0, z: 0, ry: PI / 2, rz: .1});
    const a = await MUDANCERO(M, 0, {x: -1.15, y: 0, z: -1.25, ry: 1.6, expr: 'cansada', look: GORRA(0), tramos: [[0, 'interact-right']]}), b = await MUDANCERO(M, 1, {x: .95, y: 0, z: -1.2, ry: -1.6, expr: 'shock', look: GORRA(1), tramos: [[0, 'interact-left']]});
    if (v === 'nada') { K.tick(t => { g.rotation.z = Math.sin(t * 2.2) * .03 }); const t = await TU(M, {x: 1.5, y: 0, z: -.7, ry: -.75, expr: 'preocupada'}); const c = cartel(K, 'NEVER HELPED', .8, .18, -1.05, 1.95, -1.1, {fondo: '#23252d', col: '#ffffff'}); pop(K, c, ev(p, 0, .4)); return mira(M, p, [1.1, 1.8, 3.0], [.7, 1.7, 2.5], [.2, 1.2, -1.4], [.15, 1.2, -1.4], 36) }
    K.tick(t => { g.rotation.z = .16 * ease(u01(t, .2, 1.4)) + Math.sin(t * 7) * .012 });
    const c = cartel(K, '500+ LB', .7, .24, .85, 2.16, -1.0, {fondo: VEND.rojo, col: '#ffffff'}); pop(K, c, ev(p, 0, .6));
    return mira(M, p, [.6, 1.75, 3.3], [.25, 1.65, 2.8], [-.1, 1.3, -1.4], [-.1, 1.3, -1.4], 38) },
  // las dos máquinas en un guardamuebles: MOVERS 2 × $300 y STORAGE $90. p.v: 'movers' | 'deposito' | 'total' (TOTAL $690, dos cajas que ya no pagan)
  async e7b_guarda(M, p) { const v = p.v ?? 'movers', K = await mesa(M, {fondo: '#c9a47a', mesaC: '#8a92a5', preset: 'interiorFrio', brillo: 1});
    for (let i = 0; i < 16; i++) K.bx(.05, 2.6, .03, '#b0443c', -2.4 + i * .32, 2.0, -1.4);
    const ms = [['bebidas', -1.0], ['snacks', .2]].map(([tipo, x]) => { const m = expendedora(K, {x, y: .752, z: -.6, s: .85, tipo, calco: 'nueva'}); m.encendida(false); return m });
    const t0 = ev(p, 0, .35); const [txt, col] = v === 'movers' ? [['MOVERS', '2 × $300'], '#fff8ec'] : v === 'deposito' ? [['STORAGE', '$90'], '#ffd23f'] : [['TO MOVE 2 BOXES', '$690'], '#fff8ec'];
    const c = cartel(K, txt, v === 'total' ? 1.15 : .95, .62, 1.38, 1.85, -.4, {fondo: col}); pop(K, c, t0);
    if (v === 'movers') ms.forEach((m, i) => cae(K, m, .02 + i * .25, .6, .45));
    if (v === 'total') { const t = await TU(M, {x: -1.65, y: .752, z: .15, ry: .45, expr: 'triste'}); t.scale.multiplyScalar(.75) }
    return mira(M, p, [.8, 2.15, 5.2], [.55, 2.05, 4.7], [.55, 1.6, -.4], [.55, 1.6, -.4]) },
  // TÚ golpea puertas con latas bajo el brazo y se cierran. p.v: 'puertas' (3 portazos, p.ev) | 'diez' (ofrece 10 %) | 'muestras' (regala latas) | 'trafico' (FOOT TRAFFIC)
  async e7b_golpea(M, p) { const v = p.v ?? 'puertas', s = await setVeredaSimple(M), K = kit(M), d = D(p);
    K.rb(7, 3.0, .3, '#e9b9a0', 0, 1.5, -1.2, {rad: .03});
    const puertas = [['#2f8f8a', -1.6], ['#b0443c', 0], ['#2d4f8a', 1.6]].map(([c, x]) => { K.rb(1.1, 2.2, .04, '#3a2f33', x, 1.1, -1.03, {rad: .01}); const h = K.grupo(x - .5, 0, -.96), g = K.grupo(.5, 0, 0, {parent: h}); K.rb(1.0, 2.1, .07, c, 0, 1.07, 0, {parent: g, rad: .02}); K.sp(.05, P.dorado, .36, 1.05, .07, {parent: g, m: .8}); return h });
    if (v === 'puertas') { const ts = [ev(p, 0, .15), ev(p, 1, .5), ev(p, 2, .85)]; K.tick(t => puertas.forEach((h, i) => { h.rotation.y = -1.5 * (1 - ease(u01(t, ts[i] - .18, ts[i]))) }));
      puertas.forEach((h, i) => { const c = cartel(K, 'NO', .5, .3, -1.6 + i * 1.6, 1.6, -.82, {fondo: VEND.rojo, col: '#ffffff'}); pop(K, c, ts[i]) });
      const t = await TU(M, {x: -.8, y: 0, z: .35, ry: 2.6, expr: 'preocupada'}); cajaEnBrazo(M, t); andar(M, t, [-1.45, .35], [1.35, .35], 0, d);
      return mira(M, p, [.4, 2.0, 6.2], [.0, 1.85, 5.6], [0, 1.25, -.8], [0, 1.25, -.8], 36) }
    const t = await TU(M, {x: -.45, y: 0, z: .1, ry: .6, expr: 'canchera', tramos: [[0, v === 'diez' ? 'emote-yes' : 'interact-right']]}); habla(M, t, 'hablando', 'canchera');
    const o = await GERENTE(M, {x: .65, y: 0, z: -.1, ry: -.7, expr: 'neutra', tramos: [[0, v === 'trafico' ? 'emote-no' : 'idle']]});
    if (v === 'muestras') { const la = lata(K, {s: 1.5}); K.tick(tt => { const u = ease(u01(tt, .2, 1.0)); la.position.set(lerp(-.2, .38, u), 1.0 + Math.sin(u * PI) * .2, lerp(.3, .2, u)) }); cajaEnBrazo(M, t) }
    else cajaEnBrazo(M, t);
    const txt = v === 'diez' ? 'WE PAY 10%' : v === 'muestras' ? 'FREE SAMPLES' : '“FOOT TRAFFIC!”';
    const c = cartel(K, txt, 1.05, .28, .05, 2.05, -.2, {fondo: '#ffd23f'}); pop(K, c, ev(p, 0, .3));
    return mira(M, p, v === 'trafico' ? [-.5, 1.6, 3.4] : [.6, 1.65, 3.5], v === 'trafico' ? [-.25, 1.55, 2.9] : [.3, 1.55, 3.0], [.05, 1.28, 0], [.05, 1.28, 0], 34) },
  // uno dice que sí. p.v: 'chapa' (el taller) | 'danza' (tutús alrededor de la máquina) | 'tutus' (NO ORANGE)
  async e7b_si(M, p) { const v = p.v ?? 'chapa';
    if (v === 'chapa') { const s = await setTaller(M), K = kit(M); const d = await TECNICO(M, {...s.marcas.duenio, expr: 'feliz', tramos: [[0, 'emote-yes']]}); await TU(M, {...s.marcas.tu, expr: 'wow'});
      const c = cartel(K, 'YES!', .5, .24, 1.9, 2.0, -1.0, {fondo: '#44e07a'}); pop(K, c, ev(p, 0, .5)); const o = cartel(K, 'OCTOBER', .8, .2, -1.4, 2.05, -2.3, {fondo: '#ff8a2a'}); pop(K, o, .15); return toma(M, p, 'taller.general', {dy: .22}) }
    const s = await setDanza(M), K = kit(M);
    const a = await OFICINISTA(M, 2, {...s.marcas.alumnas[1], expr: 'feliz', tramos: [[0, 'emote-yes']]}), b = await OFICINISTA(M, 0, {...s.marcas.alumnas[0], expr: 'feliz'});
    for (const o of [a, b]) { const t = K.grupo(0, .55, 0); for (let i = 0; i < 3; i++) K.co(.34 - i * .04, .11, K.mat('#f79ac0', {op: .85}), 0, -i * .03, 0, {parent: t, seg: 18, flat: true}); suma(o, () => { t.position.set(o.position.x, .55, o.position.z) }) }
    if (v === 'tutus') { const c = cartel(K, 'NO ORANGE', .75, .2, .7, 2.15, -1.6, {fondo: VEND.naranja}); pop(K, c, ev(p, 0, .4)); const x = cartel(K, '✕', .22, .22, 1.22, 2.15, -1.55, {fondo: VEND.rojo, col: '#ffffff'}); pop(K, x, ev(p, 0, .4) + .25); return mira(M, p, [.3, 1.85, 3.5], [.7, 1.75, 3.0], [1.5, 1.2, -1.7], [1.55, 1.2, -1.7], 36) }
    await TU(M, {...s.marcas.tu, expr: 'feliz'}); return toma(M, p, 'danza.general', {dy: .35}) },
  // el mapa con la ruta nueva. p.v: 'tacha' (TÚ tacha el call center) | 'nuevos' (dos pines nuevos) | 'cruza' (la camioneta cruza la ciudad) | 'cinco' (5 MACHINES · 5 ADDRESSES)
  async e7b_ruta(M, p) { const v = p.v ?? 'tacha', s = await setMapaTulsa(M, {pines: 5, nuevos: v !== 'tacha', tachado: v !== 'tacha', camion: v === 'cruza'}), K = kit(M), d = D(p), P_ = s.piezas;
    if (v === 'tacha') { const t0 = ev(p, 0, .7); K.tick(t => { P_.tachar(ease(u01(t, t0, t0 + .35))); P_.pines[0].visible = P_.pines[1].visible = t < t0 + .35 });
      const l = C.lapicera(K, {x: -1.9, y: 1.4, z: -1.2, s: 3, rz: .9}); K.tick(t => { const u = u01(t, t0 - .35, t0 + .35); l.position.set(-2.4 + u * 1.0, 1.25 + Math.sin(u * PI * 2) * .25, -1.25) });
      return mira(M, p, [-1.0, 3.6, 2.6], [-1.5, 3.1, 1.9], [-1.9, .4, -1.5], [-1.9, .4, -1.55], 34) }
    P_.pines[0].visible = P_.pines[1].visible = false; P_.lugares.call.visible = true;
    if (v === 'nuevos') { const ts = [ev(p, 0, .3), ev(p, 1, 1.0)]; [P_.nuevos.chapa, P_.nuevos.danza].forEach((o, i) => pop(K, o, ts[i])); return toma(M, p, 'mapa.general', {dx: .5}) }
    if (v === 'cruza') { K.tick(t => P_.camion.en(u01(t, 0, d))); P_.camion.scale.setScalar(.34); return toma(M, p, 'mapa.ruta', {dz: -.7}) }
    const c = cartel(K, '5 MACHINES · 5 ADDRESSES', 3.6, .46, 0, 1.75, -1.3, {fondo: '#23252d', col: '#ffd23f', rx: -.5}); pop(K, c, ev(p, 0, .4));
    return toma(M, p, 'mapa.general') },
  // el video con el abanico de billetes: nadie menciona el viaje
  async e7b_video(M, p) { const K = await mesa(M, {fondo: '#3d3a63', preset: 'interiorNoche', brillo: 1.6});
    const tel = K.grupo(-.15, 1.55, 0); K.rb(.9, 1.5, .07, '#22252f', 0, 0, 0, {parent: tel, rad: .04}); K.rb(.8, 1.38, .01, '#2f6fd0', 0, 0, .042, {parent: tel, rad: .02});
    cartel(K, 'PASSIVE INCOME!!', .74, .17, 0, .52, .075, {parent: tel, fondo: '#ffd23f'});
    K.sp(.15, '#e8ad88', 0, .13, .09, {parent: tel}); K.sp(.16, '#4a3428', 0, .2, .06, {parent: tel, s: [1, .7, .9]}); for (const x of [-.05, .05]) K.sp(.018, '#1d1a20', x, .14, .235, {parent: tel}); K.rb(.3, .24, .06, '#a45bd6', 0, -.13, .08, {parent: tel, rad: .06});
    const fan = K.grupo(0, -.47, .17, {parent: tel}); for (let i = 0; i < 7; i++) { const g = K.grupo(0, 0, i * .007, {parent: fan, rz: (i - 3) * -.27}); K.rb(.12, .3, .004, '#8ecfa2', 0, .17, 0, {parent: g, rad: .002}); K.rb(.07, .18, .003, '#a9dcb8', 0, .17, .004, {parent: g, rad: .002}) }
    K.tick(t => { fan.rotation.z = Math.sin(t * 5) * .13; tel.rotation.y = Math.sin(t * 1.4) * .08 });
    const c = cartel(K, 'DRIVING TIME: ???', .8, .18, .95, 1.4, 0, {rz: -.08}); pop(K, c, ev(p, 0, .8));
    return mira(M, p, [.6, 1.75, 3.8], [.35, 1.65, 3.3], [.2, 1.5, 0], [.2, 1.5, 0], 30) },
  // el motel de noche, cartel de la Ruta 66. p.v: 'cartel' | 'una' (a la 1 a. m. alguien compra agua)
  async e7b_noche_motel(M, p) { const v = p.v ?? 'cartel', s = await setMotel(M, {hora: 'noche'}), K = kit(M), q = s.piezas.maquina;
    if (v === 'una') { const t0 = ev(p, 0, 1.0); const o = await OFICINISTA(M, 3, {x: -.72, y: .05, z: -.95, ry: 1.05, expr: 'cansada', tramos: [[0, 'interact-right'], [t0, 'idle']]}); cambia(M, o, 'cansada', 'feliz', t0 + .3); q.caer(t0);
      const c = cartel(K, '1:00 AM', .55, .18, .15, 1.84, -1.25, {fondo: '#14161f', col: '#8ff0c0'}); pop(K, c, .2);
      return mira(M, p, [1.4, 1.55, 2.3], [1.0, 1.42, 1.7], [-.2, 1.05, -1.4], [-.2, 1.05, -1.4], 34) }
    return mira(M, p, [1.1, 2.1, 7.0], [-.2, 2.05, 5.8], [-1.6, 1.85, -1.1], [-1.9, 1.9, -1.0], 38) }};

// vereda de EP06 sin auto (para TÚ al teléfono y las puertas)
async function setVeredaSimple(M) { const s = await C.setVereda(M, {hora: 'atardecer', auto: null}); await cargarFuentes(); return s }
// TÚ con un pack de latas bajo el brazo
function cajaEnBrazo(M, t) { const K = kit(M), g = K.grupo(0, 0, 0); cajaLatas(K, {parent: g, nx: 4, nz: 3, color: VEND.rojo}); suma(t, () => { g.position.set(t.position.x + Math.cos(t.rotation.y) * -.34, .52, t.position.z - Math.sin(t.rotation.y) * -.34); g.rotation.y = t.rotation.y; const a = hueso(t, 'arm-right'); if (a) a.rotation.x = -.5 }) }

// EP06 (cleaning business, Louisville) · secciones 7–9: LEVEL 6 (el cajón), YEAR ONE (el P&L) y LEVEL 7 con el final. Tomas e6c_*.
// p.v = vista · p.ev / p.ev2 = segundos (desde el inicio de la toma) de los eventos sincronizados con la voz. Plan: guiones/gen/ep06_plan_n3.py
// Encuadre: arriba izq. caja, arriba der. recibo (sujetos a la izquierda cuando hay recibo), abajo subtítulos.
import {kit, P, rnd, PR, ease, lerp, u01, D, luz, cara, caras, enMano, derecho, ySentado, cargarFuentes, texCartel, va, toma, pila, estudio, sobre, balde, trapeador,
  setAgencia, setLois, setVereda, setSofa, setMapa, TU, GAIL, LOIS, TASHA,
  aspiradora, caddy, guantes, billete100, volante, iman, cuadernoGail, hojaGanancia, frascoAlmendras, alternador, factura, senator, rocio, tuAuto} from './ep06_comun.js';
import {persona04} from './ep04_comun.js';

const PI = Math.PI;
const rebote = u => u <= 0 ? 0 : u >= 1 ? 1 : 1 + 2.7 * (u - 1) ** 3 + 1.7 * (u - 1) ** 2;
const VERDE = '#1f8a55', ROJO = '#c8313c', AZUL = '#2b4a8f', TINTA = '#2b2f3d';
// brazo / cabeza a mano después de la animación. Derecho: ry > 0 adelante, rz < 0 arriba. Izquierdo: al revés
function hueso(o, nombre, f) { const b = o.getObjectByName(nombre), e = o.userData.ent, u = e.upd; e.upd = (t, q) => { u?.(t, q); const r = typeof f === 'function' ? f(t) : f; if (r) b.rotation.set(...r) }; return o }
const brazo = (o, lado, f) => hueso(o, 'arm-' + lado, f);
const cartel = (K, txt, {w = 1.2, h = .45, x = 0, y = 0, z = 0, col = TINTA, fondo = '#fffdf4', parent, ry, rx, rz, ei = .32} = {}) => K.panel(w, h, texCartel(K, [].concat(txt).map(t => typeof t === 'string' ? {t, col} : {col, ...t}), {w: Math.round(w * 420), h: Math.round(h * 420), fondo, borde: [col, 14], radio: 30}), x, y, z, {parent, ry, rx, rz, alpha: true, ei});
const aparece = (K, m, t0 = 0) => { K.tick(t => { const s = rebote(u01(t, t0, t0 + .35)); m.visible = s > .01; m.scale.setScalar(Math.max(.01, s)) }); return m };
const relleno = (M, x, y, z, int = 4, alcance = 6, color = '#ffe9cf') => { const l = new M.THREE.PointLight(color, int, alcance, 1.3); l.position.set(x, y, z); M.S.add(l); return l };
const mesaCam = (M, p, {a = [.5, 2.2, 3.9], b = [-.2, 2.05, 3.5], m = [0, 1.15, 0], fov = 32, fn} = {}) => va(M, p, a, b, m, m, {fov, fn});
const cae_ = (o, y, t, t0, alto = 1.2) => { const u = u01(t, t0, t0 + .35); o.visible = t >= t0; o.position.y = y + (1 - u * u) * alto };
// la chica nueva de la recepción
const NUEVA = (M, o) => persona04(M, 'mini_female_e', {expr: 'feliz', estilo: {ceja: '#5a2a18', pestanas: true}, h: 1.5, ...o, tinte: {c: {'1,3': '#b8452a', '15,3': '#f0c3a0'}, b: {'9,3': '#3f78c9', '7,3': '#3f78c9', '11,3': '#3f78c9', '1,3': '#2f3550', '15,3': '#f0c3a0'}}});
function carpetaGorda(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {parent: o.parent, ry: o.ry, s: o.s}); K.rb(.5, .34, .14, '#d6a463', 0, 0, 0, {parent: g, rad: .02}); K.rb(.46, .3, .15, '#fbfaf2', .012, .025, -.004, {parent: g, rad: .006}); K.rb(.5, .32, .02, '#c9944f', 0, -.012, .078, {parent: g, rad: .008}); K.panel(.42, .11, texCartel(K, [{t: 'HENDERSON', col: TINTA, px: 66}], {w: 420, h: 110, fondo: '#fffdf4', borde: [TINTA, 5], radio: 20, margen: .84}), 0, 0, .092, {parent: g, alpha: true, ei: .32}); return g }
// guirnaldas de luces frente a un porche (vereda: casa en x, frente en z=-.38)
function guirnaldas(K, t0 = 0) { const col = ['#ff5f5f', '#ffd23f', '#5fd07a', '#5fb4ff'], L = [];
  for (const x0 of [-5, 0, 5]) for (let i = 0; i < 19; i++) { const u = i / 18, x = x0 - 2 + u * 4; L.push([K.sp(.06, K.mat(col[i % 4], {e: col[i % 4], ei: 1.1}), x, 2.36 - Math.sin(u * PI * 3) ** 2 * .16, -.3, {cast: false, seg: 10}), i]) }
  K.tick(t => L.forEach(([m, i]) => { const u = rebote(u01(t, t0 + i * .03, t0 + i * .03 + .25)); m.visible = u > .01; m.scale.setScalar(Math.max(.01, u * (1 + .18 * Math.sin(t * 6 + i * 2)))) })) }
// la libreta de turnos del mes: n casas marcadas
function agendaMes(K, mes, n, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 1.35, o.z ?? 0, {ry: o.ry, rx: o.rx}); K.rb(1.5, 1.16, .05, '#7a3f6b', 0, 0, -.03, {parent: g, rad: .02});
  const cv = document.createElement('canvas'); cv.width = 900; cv.height = 690; const c = cv.getContext('2d'), tx = new K.THREE.CanvasTexture(cv); tx.colorSpace = K.THREE.SRGBColorSpace; let ult = -1;
  const pintar = k => { if (k === ult) return; ult = k; c.fillStyle = '#fffdf4'; c.fillRect(0, 0, 900, 690); c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = TINTA; c.font = '700 74px Fredoka, Arial'; c.fillText(mes, 450, 62);
    for (let i = 0; i < 36; i++) { const x = 20 + (i % 9) * 96, y = 130 + ((i / 9) | 0) * 104; c.fillStyle = '#e8e4da'; c.fillRect(x, y, 86, 92); if (i < k) { c.fillStyle = '#2fc0b0'; c.fillRect(x, y, 86, 92); c.strokeStyle = '#fff'; c.lineWidth = 11; c.beginPath(); c.moveTo(x + 20, y + 48); c.lineTo(x + 38, y + 68); c.lineTo(x + 68, y + 28); c.stroke() } }
    c.fillStyle = '#c8313c'; c.font = '700 96px Fredoka, Arial'; c.fillText(k + ' HOUSES', 450, 620); tx.needsUpdate = true };
  pintar(n); K.panel(1.42, 1.09, tx, 0, 0, .012, {parent: g, ei: .3}); g.pintar = pintar; return g }

// ---------------- la agencia de Gail ----------------
async function agencia(M, p) { const v = p.v, ev = p.ev ?? .5;
  const carta = v === 'carta', conCajon = v === 'cajon';
  const s = await setAgencia(M, {cajon: 0, reloj: [4, 55], papeles: 7}), K = kit(M), cj = s.piezas.cajon;
  const G = async (o = {}) => { const g = await GAIL(M, {...s.marcas.gail, tramos: [[0, 'sit']], ...o}); return g };
  const Y = (o = {}) => TU(M, {...s.marcas.tu, look: 'casa', munequera: true, ...o});
  const habla = (g, base = 'neutra') => { const c = caras(M, g, ['hablando', base]); K.tick(t => c(Math.floor(t * 7) % 3 ? 'hablando' : base)) };
  const enMesa = (o = {}) => hojaGanancia(K, {x: -.05, y: .752, z: .12, ry: .1, ...o});
  const libreta = () => cuadernoGail(K, {x: .05, y: .752, z: .1, s: .8, ry: -.05});

  if (v === 'puerta') { const yo = await TU(M, {x: 3.3, z: -2.4, ry: -.4, look: 'casa', expr: 'canchera', munequera: true, tramos: [[0, 'walk']]}); await G({expr: 'neutra'}); K.tick(t => { const u = u01(t, 0, D(p)); yo.position.set(lerp(3.3, 2.0, u), 0, lerp(-2.4, -.4, u)); yo.rotation.y = -.55 }); return toma(M, p, 'agencia.puerta', {k: 1.12}) }
  if (v === 'reloj') { await G(); s.piezas.reloj.hora(4, 55); const c = cartel(K, ['FRIDAY', {t: '4:55 PM', col: ROJO}], {w: .72, h: .44, x: 1.65, y: 1.6, z: -3.08}); aparece(K, c, ev); return toma(M, p, 'agencia.reloj', {dy: -.3, k: 1.15}) }
  if (v === 'camina') { await G(); const yo = await TU(M, {x: 2.6, z: .9, ry: -1.5, look: 'casa', expr: 'canchera', munequera: true, tramos: [[0, 'walk']]}); const h = hojaGanancia(K, {s: .7}); enMano(M, yo, g => {}, {}); K.tick(t => { const u = u01(t, 0, D(p)); yo.position.x = lerp(2.6, .2, u); yo.rotation.y = -PI / 2 - .2; h.position.set(yo.position.x - .3, .95, 1.05); h.rotation.set(PI / 2 - .25, 0, .1) }); return toma(M, p, 'agencia.general', {k: .82, dy: -.1}) }
  if (v === 'golpe') { const g = await G({expr: 'wow'}); const yo = await Y({x: -1.0, z: .3, expr: 'canchera'}); const h = enMesa(); K.tick(t => { const u = u01(t, ev - .25, ev); h.position.set(lerp(-.55, -.02, u), lerp(1.45, .755, u * u), lerp(.4, .12, u)); h.rotation.z = (1 - u) * .5 });
    brazo(yo, 'left', t => [0, -(.4 + .9 * u01(t, ev - .25, ev)), lerp(.9, .1, u01(t, ev - .25, ev))]); return va(M, p, [.3, 2.35, 2.7], [.15, 2.15, 2.3], [-.25, .95, 0], [-.2, .95, 0], {fov: 34, sacude: t => t > ev && t < ev + .25 ? .02 : 0}) }
  if (v === 'hoja') { await G(); enMesa({ry: 0}); return va(M, p, [-.05, 1.85, .72], [-.05, 1.65, .55], [-.05, .755, .1], [-.05, .755, .1], {fov: 34}) }
  if (v === 'orgullo') { await G(); await Y({expr: 'canchera', tramos: [[0, 'emote-yes']]}); enMesa(); return toma(M, p, 'agencia.tu', {dx: .05, k: 1.02}) }
  if (v === 'lee' || v === 'dosveces') { const g = await G({expr: v === 'lee' ? 'neutra' : 'ojosCerrados'}); g.userData.anteojos.bajar(1); const h = hojaGanancia(K, {s: .72}); h.position.set(.02, .82, -.18); h.rotation.set(1.05, 0, 0);
    brazo(g, 'right', [0, 1.15, -.25]); brazo(g, 'left', [0, -1.15, .25]); if (v === 'dosveces') { const c = caras(M, g, ['neutra', 'ojosCerrados']); K.tick(t => c(t > .5 && t < .75 ? 'ojosCerrados' : 'neutra')) } hueso(g, 'head', t => [.16, v === 'dosveces' ? 0 : Math.sin(t * 3) * .1, 0]);
    return va(M, p, v === 'lee' ? [.7, 1.75, 2.6] : [-.5, 1.6, 2.1], v === 'lee' ? [.35, 1.65, 2.2] : [-.3, 1.55, 1.8], [0, 1.12, -.5], [0, 1.12, -.5], {fov: 32}) }
  if (v === 'seria') { const g = await G({expr: 'neutra'}); g.userData.anteojos.bajar(1); return toma(M, p, 'agencia.cara') }
  if (conCajon) { await G({expr: 'neutra'}); K.tick(t => cj.abrir(ease(u01(t, ev, ev + .8)))); return toma(M, p, 'agencia.cajon') }
  if (v === 'saca') { const g = await G({expr: 'neutra'}); const li = libreta(), im = iman(K, {x: .62, y: .765, z: .12, rx: -PI / 2, rz: -.15, w: .42}); li.position.x = -.12; li.scale.setScalar(.66); K.tick(t => { cae_(li, .752, t, .15, .5); cae_(im, .765, t, ev, .5) }); return va(M, p, [.25, 2.3, 2.2], [.2, 2.1, 1.85], [.1, .85, 0], [.15, .85, 0], {fov: 34}) }
  if (v === 'imancu') { await G(); const im = iman(K, {x: .1, y: 1.12, z: .3, quien: 'gail', w: .6}); K.tick(t => { im.rotation.z = Math.sin(t * 1.6) * .04; im.position.y = 1.12 + .02 * Math.sin(t * 2) }); return va(M, p, [.3, 1.35, 1.75], [.1, 1.25, 1.4], [.1, 1.12, .3], [.1, 1.12, .3], {fov: 30}) }
  if (v === 'habla') { const g = await G(); habla(g); libreta().position.set(.55, .752, .1); return toma(M, p, 'agencia.gail') }
  if (v === 'libreta') { const g = await G({expr: 'preocupada'}); libreta(); return va(M, p, [.1, 2.15, 1.35], [.1, 1.85, 1.05], [.08, .76, .08], [.1, .76, .08], {fov: 34}) }
  if (v === 'hombro') { const g = await GAIL(M, {...s.marcas.gailParada, x: -.45, z: -.9, expr: 'preocupada'}); brazo(g, 'right', t => { const u = Math.sin(PI * u01(t, .2, D(p) * .9)); return [0, .3 * u, .9 - 1.25 * u - (u > .8 ? .06 * Math.sin(t * 22) : 0)] });
    const c = caras(M, g, ['preocupada', 'ojosCerrados']); K.tick(t => c(t > D(p) * .45 ? 'ojosCerrados' : 'preocupada')); return va(M, p, [.1, 1.7, 2.4], [-.2, 1.6, 2.0], [-.5, 1.05, -.9], [-.45, 1.05, -.9], {fov: 32}) }
  if (v === 'invierno') { const g = await G({expr: 'cansada'}); const c = agendaNada(K); aparece(K, c, ev); return va(M, p, [-.2, 2.0, 3.9], [.1, 1.85, 3.3], [.35, 1.25, -.6], [.35, 1.25, -.6], {fov: 32}) }
  if (v === 'igual') { const g = await G(); habla(g); await Y({x: -1.25, z: .3, ry: 1.7, expr: 'neutra'}); return va(M, p, [.9, 2.0, 3.6], [.5, 1.85, 3.0], [-.55, 1.05, -.2], [-.55, 1.05, -.2], {fov: 32}) }
  if (v === 'rio') { const g = await G({expr: 'feliz'}); await Y({x: -1.3, z: .35, ry: 1.6, expr: 'shock'}); hueso(g, 'head', t => [-.18 - .06 * Math.sin(t * 14), 0, 0]); const c = cartel(K, 'HA HA HA', {w: .7, h: .24, x: .55, y: 1.85, z: -.6, col: AZUL}); aparece(K, c, .2); return va(M, p, [.6, 1.75, 3.0], [.4, 1.68, 2.6], [-.15, 1.2, -.4], [-.15, 1.2, -.4], {fov: 34}) }
  if (v === 'llorar') { const g = await G({expr: 'triste'}); g.userData.anteojos.bajar(1); K.sp(.016, K.mat('#8fd4ff', {op: .9, r: .1}), 0, 0, 0, {cast: false}); return toma(M, p, 'agencia.cara', {dx: -.1, k: 1.15}) }
  if (v === 'sienta') { await G(); const yo = await Y({...s.marcas.tuSilla, expr: 'neutra', tramos: [[0, 'sit']]}); PR.silla(K, {x: -1.3, z: .2, ry: 1.9, color: '#8f3b52'}); K.tick(t => { yo.position.y = s.marcas.tuSilla.y + .35 * (1 - ease(u01(t, 0, .6))) }); return va(M, p, [.6, 2.0, 3.6], [.35, 1.85, 3.0], [-.6, .95, 0], [-.65, .95, 0], {fov: 32}) }
  if (v === 'frasco') { const g = await G({expr: 'neutra'}); await Y({...s.marcas.tuSilla, expr: 'neutra', tramos: [[0, 'sit']]}); PR.silla(K, {x: -1.3, z: .2, ry: 1.9, color: '#8f3b52'}); K.tick(t => { const u = ease(u01(t, .25, D(p) * .9)); s.piezas.frasco.position.set(lerp(-.1, -.78, u), .75, lerp(.02, .24, u)) }); brazo(g, 'right', t => [0, .9, lerp(.1, .35, ease(u01(t, .25, D(p))))]); return va(M, p, [-.2, 1.95, 2.5], [-.45, 1.75, 2.05], [-.5, .9, 0], [-.6, .9, .05], {fov: 34}) }
  if (v === 'mostly' || v === 'pregunta' || v === 'si') { await G(); const yo = await Y({...s.marcas.tuSilla, ry: 1.2, expr: v === 'mostly' ? 'preocupada' : 'wow', tramos: [[0, 'sit']]}); PR.silla(K, {x: -1.3, z: .2, ry: 1.2, color: '#8f3b52'});
    if (v === 'mostly') { const c = caras(M, yo, ['neutra', 'preocupada']); K.tick(t => c(t > ev ? 'preocupada' : 'neutra')) } else habla(yo, 'wow'); if (v === 'si') hueso(yo, 'head', t => [0, 0, .14 * ease(u01(t, 0, .4))]);
    return va(M, p, v === 'si' ? [1.0, 1.35, 1.55] : [.55, 1.55, 2.1], v === 'si' ? [.7, 1.3, 1.35] : [.3, 1.45, 1.75], [-1.28, 1.05, .2], [-1.28, 1.05, .2], {fov: 30}) }
  if (carta) { await G(); const g = K.grupo(.05, 1.22, .35, {rx: -.08}); K.rb(.72, .86, .015, '#fffdf6', 0, 0, 0, {parent: g, rad: .004}); cartel(K, ['OFFER LETTER', {t: 'OFFICE MANAGER', col: AZUL}], {w: .66, h: .38, y: .2, z: .012, parent: g}); const sue = cartel(K, {t: '$19 / HOUR', col: VERDE}, {w: .62, h: .24, y: -.16, z: .013, parent: g}); aparece(K, sue, ev); K.tick(t => { g.position.y = 1.22 - .4 * (1 - ease(u01(t, 0, .45))) }); return va(M, p, [.25, 1.55, 2.0], [.1, 1.45, 1.7], [.05, 1.2, .3], [.05, 1.2, .3], {fov: 32}) }
  if (v === 'nueva' || v === 'henderson') { await G(); const n = await NUEVA(M, {...s.marcas.recepcion, tramos: [[0, v === 'nueva' ? 'sit' : 'holding-both']], ...(v === 'henderson' ? {x: -2.5, y: 0, z: .55, ry: .25} : {})});
    if (v === 'nueva') { brazo(n, 'right', t => [0, .7 + .3 * Math.sin(t * 8), -.3]); return toma(M, p, 'agencia.recepcion') }
    const c = carpetaGorda(K, {x: -2.5, y: .74, z: 1.12, s: .95, ry: .1}); K.tick(t => { c.position.y = .74 + (1 - ease(u01(t, 0, .5))) * -.3 + .015 * Math.sin(t * 4) }); return va(M, p, [-1.8, 1.6, 3.6], [-2.15, 1.45, 3.0], [-2.5, .9, .5], [-2.5, .9, .5], {fov: 32}) }
  throw new Error('vista? ' + v) }
// el almanaque de Gail: "ONE WINTER" que se vuelve veinte
function agendaNada(K) { const g = K.grupo(1.15, 1.75, -.55, {ry: -.12}); const L = []; for (let i = 0; i < 20; i++) { const c = cartel(K, [i ? 'WINTER ' + (i + 1) : 'JUST ONE', {t: i ? '...' : 'WINTER', col: ROJO}], {w: .8, h: .56, z: i * .004, parent: g}); L.push(c) } K.tick(t => L.forEach((c, i) => { c.visible = i === 0 || t > .9 + i * .11 })); return g }

export const TOMAS = {
  // noviembre y diciembre: vereda en invierno, guirnaldas, agenda llena y la muñequera. p.v: 'nov' | 'dic' | 'agenda' | 'muneca'
  async e6c_diciembre(M, p) { const v = p.v || 'nov', ev = p.ev ?? .4; await cargarFuentes();
    if (v === 'agenda') { const K = estudio(M, {fondo: '#2f4a5f', mesa: '#8a5a3c'}); const a = agendaMes(K, 'DECEMBER', 20, {y: 1.5}); K.tick(t => a.pintar(Math.round(lerp(28, 36, u01(t, 0, .32))))); caddy(K, {x: -1.25, y: .75, z: .3}); guantes(K, {x: 1.2, y: .75, z: .4}); return mesaCam(M, p, {a: [.5, 1.9, 4.0], b: [-.2, 1.75, 3.6], m: [0, 1.32, 0]}) }
    if (v === 'muneca') { const s = await setSofa(M, {hora: 'interiorNoche', manta: false}), K = kit(M); const yo = await TU(M, {x: 0, y: 0, z: .5, ry: .25, look: 'casa', munequera: true, expr: 'cansada'}); brazo(yo, 'right', t => [0, .6 + .12 * Math.sin(t * 3), -.35]); brazo(yo, 'left', [0, -1.2, .1]);
      { const a = yo.getObjectByName('arm-right'); K.rb(.11, .135, .14, '#2f6fe0', -.213, .004, .012, {parent: a, rad: .02}); for (const dx of [-.028, .028]) K.rb(.018, .142, .147, '#ffffff', -.213 + dx, .004, .012, {parent: a, rad: .004}) } relleno(M, .3, 1.6, 2.0, 4);
      const c = K.panel(.66, .18, texCartel(K, [{t: 'WRIST BRACE', col: ROJO, px: 56}], {w: 440, h: 120, fondo: '#fffdf4', borde: [ROJO, 10], radio: 40, margen: .74}), -.92, 1.3, .6, {alpha: true, ei: .32}); aparece(K, c, ev); return va(M, p, [-.6, 1.6, 3.6], [-.55, 1.45, 3.0], [-.2, 1.1, .5], [-.25, 1.08, .5], {fov: 32}) }
    const s = await setVereda(M, {hora: 'invierno', auto: 'tu', iman: 'tu', autoX: 3.4, carga: true}), K = kit(M);
    if (v === 'dic') guirnaldas(K, .1);
    const yo = await TU(M, {x: -1.6, y: .03, z: .9, ry: 1.55, munequera: v === 'dic', expr: v === 'dic' ? 'cansada' : 'canchera', tramos: [[0, 'walk']]}); const cd = caddy(K, {s: .85});
    K.tick(t => { yo.position.x = -1.7 + t * .45; cd.position.set(yo.position.x + .34, .5, .98) });
    const c = cartel(K, [v === 'dic' ? 'DECEMBER' : 'NOVEMBER', {t: (v === 'dic' ? 36 : 34) + ' HOUSES', col: ROJO}], {w: 1.45, h: .78, x: .55, y: 2.0, z: .4}); aparece(K, c, ev);
    return v === 'dic' ? va(M, p, [-.2, 2.0, 7.0], [.4, 1.85, 6.0], [-.1, 1.4, -.2], [0, 1.4, -.2], {fov: 34}) : va(M, p, [1.1, 2.1, 7.2], [.3, 1.95, 6.2], [-.2, 1.35, -.2], [-.2, 1.35, -.2], {fov: 34}) },

  // la agencia de Gail, viernes 4:55. p.v: puerta|reloj|camina|golpe|hoja|orgullo|lee|dosveces|seria|cajon|saca|imancu|habla|libreta|hombro|invierno|igual|rio|llorar|sienta|frasco|mostly|pregunta|carta|nueva|si|henderson
  async e6c_agencia(M, p) { return agencia(M, p) },

  // ensayando en la ducha. p.v: 'propia' (TÚ con el cepillo de micrófono) | 'ajena' (la ducha de otra persona: SENATOR mirando)
  async e6c_ducha(M, p) { const v = p.v || 'propia', otra = v === 'ajena', K = estudio(M, {fondo: otra ? '#f4b6c8' : '#9fd6e8', mesa: otra ? '#d9a0b4' : '#8fc0d4'});
    for (let i = -7; i <= 7; i++) K.bx(.012, 4, .012, '#ffffff', i * .42, 2.4, -2.52, {cast: false}); for (let j = 0; j < 9; j++) K.bx(7, .012, .012, '#ffffff', 0, .85 + j * .42, -2.52, {cast: false});
    K.rb(2.1, .34, 1.1, '#ffffff', 0, .9, -.1, {rad: .14, r: .2}); K.cy(.025, 1.0, P.acero, -.9, 2.2, -.55, {m: .8}); K.cy(.022, .5, P.acero, -.68, 2.68, -.55, {rz: PI / 2, m: .8}); K.cy(.14, .06, P.acero, -.42, 2.63, -.55, {m: .8});
    const yo = await TU(M, {x: 0, y: .92, z: -.15, ry: otra ? -.2 : .2, look: 'casa', expr: 'canchera'}); const c = caras(M, yo, ['canchera', 'hablando', 'shock']);
    brazo(yo, 'right', [0, 1.25, -.35]); brazo(yo, 'left', t => [0, -.5, -.3 - .5 * Math.abs(Math.sin(t * 3))]);
    const cep = K.grupo(-.26, 1.72, .26); K.cy(.022, .22, '#a9774f', 0, -.1, 0, {parent: cep}); K.sp(.06, '#2fc0b0', 0, .03, 0, {parent: cep, s: [1, 1.2, 1]});
    for (let i = 0; i < 6; i++) K.sp(.09 + (i % 3) * .02, '#ffffff', -.75 + i * .3, 1.08 + (i % 2) * .05, .38, {s: [1, .8, .8]});
    rocio(K, {desde: [-.42, 2.58, -.55], hasta: [-.25, 1.6, -.4], veces: [0, .35, .7, 1.05, 1.4, 1.75, 2.1, 2.45, 2.8, 3.15, 3.5], n: 16, ancho: .2});
    if (otra) { senator(K, {x: .85, y: 1.05, z: .15, ry: -.7, s: 1.05}).mirar(-.6, 0); K.tick(t => c(t > .5 ? 'shock' : 'hablando')) } else K.tick(t => c(Math.floor(t * 6) % 3 ? 'hablando' : 'canchera'));
    return va(M, p, otra ? [-.5, 2.0, 4.0] : [.7, 2.1, 4.3], otra ? [.2, 1.9, 3.6] : [.2, 1.95, 3.7], [.05, 1.6, -.1], [.05, 1.6, -.1], {fov: 30}) },

  // los recuerdos de Gail. p.v: 'dolares' ($400 en la mesa) | 'espejo' (el espejo roto) | 'impuesto' (el sobre que no sabía)
  async e6c_recuerdo(M, p) { const v = p.v || 'dolares', ev = p.ev ?? .4, K = estudio(M, {fondo: '#d9c49a', mesa: '#8a6a4a'}); await cargarFuentes();
    if (v === 'dolares') { const L = [0, 1, 2, 3].map(i => billete100(K, {x: -.62 + i * .42, y: .755 + i * .006, z: .3 - i * .08, ry: (i - 1.5) * .2, s: 1.7})); K.tick(t => L.forEach((b, i) => cae_(b, .755 + i * .006, t, .1 + i * .18, 1))); aparece(K, cartel(K, ['20 YEARS AGO', {t: '$400', col: VERDE}], {w: 1.0, h: .58, x: 0, y: 1.5, z: -.3}), ev); return mesaCam(M, p, {a: [.3, 2.3, 2.7], b: [-.1, 2.1, 2.4], m: [0, 1.1, 0]}) }
    if (v === 'espejo') { K.rb(.9, 1.2, .08, '#c9a24a', 0, 1.42, -.2, {rad: .04}); K.bx(.76, 1.06, .02, K.mat('#cfe8f4', {r: .08, m: .3}), 0, 1.42, -.15); const r = rnd(4), g = K.grupo(.05, 1.52, -.12); for (let i = 0; i < 9; i++) { const a = i * .7 + r() * .3, l = .25 + r() * .25; K.bx(l, .012, .006, '#3d4254', Math.cos(a) * l / 2, Math.sin(a) * l / 2, (i % 3) * .001, {parent: g, rz: a, cast: false}) }
      K.tick(t => { const u = u01(t, ev - .15, ev); g.visible = t > ev - .15; g.scale.setScalar(Math.max(.01, u)) }); aparece(K, cartel(K, 'NO INSURANCE', {w: .8, h: .22, x: .72, y: 1.45, z: .1, col: ROJO}), ev + .45); return va(M, p, [.6, 1.75, 3.3], [.15, 1.65, 2.8], [0, 1.35, -.2], [0, 1.35, -.2], {fov: 27, sacude: t => t > ev && t < ev + .25 ? .025 : 0}) }
    const so = sobre(K, {x: 0, y: .76, z: .15, s: 3.2, ry: -.08}); K.tick(t => cae_(so, .76, t, Math.max(0, ev - .35), 1.4)); aparece(K, cartel(K, ['TAX BILL', {t: '??', col: ROJO}], {w: .9, h: .55, x: .05, y: 1.55, z: -.3}), ev + .15); return mesaCam(M, p, {a: [-.3, 2.3, 2.7], b: [.1, 2.1, 2.4], m: [0, 1.1, 0]}) },

  // el P&L del año (sujeto a la izquierda: el recibo va arriba a la derecha). p.v: mapa|ventas|insumos|tarjeta|auto|kit|seguro|kentucky|marmol|alternador|seis|impuestos|calcu|ky|lou|mira
  async e6c_pyl(M, p) { const v = p.v, ev = p.ev ?? .5, ev2 = p.ev2 ?? ev + .8, ev3 = p.ev3 ?? ev2 + .8; await cargarFuentes();
    if (v === 'mapa') { const s = await setMapa(M, {pines: 0}), K = kit(M); K.tick(t => s.piezas.pines.forEach((q, i) => { const u = rebote(u01(t, .05 + i * .03, .3 + i * .03)); q.visible = u > .01; q.scale.setScalar(Math.max(.01, u)) })); aparece(K, cartel(K, ['YEAR ONE', {t: '308 HOUSES', col: ROJO}], {w: 2.4, h: 1.15, x: -1.1, y: 1.5, z: .8, rx: -.55}), ev); return va(M, p, [2.0, 6.0, 7.2], [1.3, 5.4, 6.3], [1.0, .2, -.1], [.9, .2, -.1], {fov: 36}) }
    if (v === 'seis' ) { const K = estudio(M, {fondo: '#bfd9f0'}); const f = factura(K, {x: -.1, y: 1.4, z: .1, s: .9}); K.tick(t => f.impuesto(u01(t, ev - .5, ev))); aparece(K, cartel(K, {t: '6% SALES TAX', col: ROJO}, {w: .82, h: .24, x: -.6, y: 1.0, z: .6}), ev); return mesaCam(M, p, {a: [.7, 1.9, 4.0], b: [.3, 1.82, 3.7], m: [.05, 1.28, 0]}) }
    if (v === 'marmol') { const s = await setLois(M, {manchas: 1}), K = kit(M); await LOIS(M, {...s.marcas.loisSilla, x: 1.15, z: .2, ry: -.55, y: 0, expr: 'shock'}); aparece(K, cartel(K, 'THE MARBLE', {w: .9, h: .26, x: .15, y: 1.32, z: .3, col: ROJO}), .1); return va(M, p, [1.3, 2.3, 3.4], [.95, 2.1, 2.9], [.8, .9, -.1], [.8, .9, -.1], {fov: 34}) }
    const K = estudio(M, {fondo: v === 'mira' ? '#3d4a6b' : '#f7d79a', mesa: P.madera});
    const cam = o => mesaCam(M, p, {a: [.7, 2.2, 4.1], b: [.3, 2.1, 3.8], m: [.1, 1.15, 0], ...o});
    const cae = (o, y, t0, alto = 1.1) => K.tick(t => cae_(o, y, t, t0, alto));
    const rot = (txt, x, y, z, t0, o = {}) => aparece(K, cartel(K, txt, {w: .6, h: .2, x, y, z, ...o}), t0);
    if (v === 'ventas') { const g = [pila(K, -1.3, .0, .28), pila(K, -.85, -.1, .55), pila(K, -.4, .05, .82), pila(K, .05, -.05, 1.05)]; g.forEach((q, i) => cae(q, .75, .05 + i * .2, .6)); rot(['SALES', {t: '$45,240', col: VERDE}], .72, 1.45, .2, ev, {w: 1.0, h: .58}); return cam() }
    if (v === 'insumos') { const c = caddy(K, {x: -.85, y: .75, z: .25, s: 1.35}); const n = K.grupo(.05, .75, .15); K.rb(.34, .46, .2, ROJO, 0, .23, 0, {parent: n, rad: .05}); K.cy(.03, .12, TINTA, .1, .51, 0, {parent: n, rz: -.4}); K.to(.08, .022, ROJO, -.05, .47, 0, {parent: n, arc: PI}); cartel(K, 'GAS', {w: .24, h: .12, y: .24, z: .11, parent: n}); cae(c, .75, ev - .3); cae(n, .75, ev2 - .3); rot('SUPPLIES', -.85, 1.45, .25, ev); rot('GAS', .05, 1.45, .15, ev2); return cam() }
    if (v === 'tarjeta') { const t1 = K.grupo(-.95, .76, .25, {rx: 0}); K.rb(.5, .03, .32, AZUL, 0, .02, 0, {parent: t1, rad: .012}); K.rb(.09, .006, .07, P.dorado, -.14, .037, -.02, {parent: t1}); K.rb(.5, .008, .06, TINTA, 0, .037, -.11, {parent: t1});
      const f = PR.celular(K, {x: -.15, y: .76, z: .15, rx: -.2, s: 2.1}); const v1 = volante(K, {x: .55, y: .755, z: .25, ry: -.2, w: .42, h: .55}); cae(t1, .76, ev - .3); cae(f, .76, ev2 - .3); cae(v1, .755, ev3 - .3); rot('CARD FEES', -.95, 1.2, .25, ev); rot('PHONE', -.2, 1.55, .15, ev2, {w: .45}); rot('ADS', .55, 1.25, .25, ev3, {w: .34}); return cam({m: [.1, 1.05, 0]}) }
    if (v === 'auto') { const g = K.grupo(-.25, .75, .1, {s: .45, ry: -.25}); const a = tuAuto(K, {parent: g, iman: 'tu', carga: true}); rot(['CAR', {t: 'UPKEEP', col: AZUL}], -.25, 1.85, .2, ev, {w: .7, h: .45}); K.tick(t => { g.position.x = -.25 - 1.4 * (1 - ease(u01(t, 0, .7))); a.ruedas(-g.position.x * 8) }); return cam() }
    if (v === 'kit') { const a = aspiradora(K, {x: -.95, y: .75, z: .0}); const b = balde(K, {x: -.35, y: .77, z: .2, s: 1.6, color: '#2fc0b0'}); const tr = trapeador(K, {x: .05, y: .78, z: .0, rz: .25, s: .8}); const gu = guantes(K, {x: .45, y: .75, z: .35}); [[a, .75], [b, .77], [gu, .75]].forEach(([o, y], i) => cae(o, y, .05 + i * .22)); rot('STARTUP KIT', .15, 1.75, .2, ev, {w: .8}); return cam() }
    if (v === 'seguro') { const g = K.grupo(-.35, 1.45, .1, {rx: -.1}); K.rb(.9, 1.05, .02, '#fffdf6', 0, 0, 0, {parent: g, rad: .006}); cartel(K, ['LIABILITY', {t: 'INSURANCE', col: AZUL}], {w: .8, h: .46, y: .2, z: .014, parent: g}); const se = cartel(K, {t: 'PAID', col: VERDE}, {w: .42, h: .18, y: -.24, z: .016, rz: .18, parent: g}); aparece(K, se, ev + .35); K.tick(t => { g.position.y = 1.45 - .7 * (1 - ease(u01(t, 0, .4))) }); return cam() }
    if (v === 'kentucky') { const so = sobre(K, {x: -.4, y: .76, z: .2, s: 1.9, ry: .12}); cae(so, .76, .05); rot(['KENTUCKY', 'MINIMUM TAX', {t: '$175', col: ROJO}], -.3, 1.42, -.15, ev, {w: 1.1, h: .82}); return cam() }
    if (v === 'alternador') { const al = alternador(K, {x: -.4, y: 1.2, z: .2, s: 2.4}); K.tick(t => { al.rotation.y = .5 + t * .8 }); rot(['ALTERNATOR', {t: '+ TOW', col: ROJO}], -.1, 1.7, -.1, .15, {w: .95, h: .52}); return cam() }
    if (v === 'impuestos') { const L = [0, 1, 2].map(i => sobre(K, {x: -1.0 + i * .65, y: .76 + i * .01, z: .2 - i * .1, s: 1.25, ry: (i - 1) * .2})); L.forEach((s, i) => cae(s, .76 + i * .01, .1 + i * .28)); rot(['YOUR OWN', {t: 'TAXES', col: ROJO}], 0, 1.55, -.2, ev, {w: 1.0, h: .62}); return cam() }
    if (v === 'calcu' || v === 'mira') { const yo = await TU(M, {x: -.45, y: .76, z: -.25, ry: .2, look: 'casa', munequera: true, expr: v === 'mira' ? 'triste' : 'preocupada'}); if (v === 'calcu') { PR.calculadora(K, {x: .25, y: .755, z: .05, s: 1.8, cifra: '4,725', ry: -.15}); rot(['SELF-EMPLOYMENT', {t: 'TAX', col: ROJO}], .55, 1.75, -.2, .15, {w: .85, h: .48}); brazo(yo, 'right', t => [0, 1.0 + .15 * Math.sin(t * 10), .2]) } else hueso(yo, 'head', t => [.3 * ease(u01(t, 0, .6)), 0, 0]);
      return mesaCam(M, p, {a: [.4, 2.3, 3.6], b: [.0, 2.15, 3.1], m: [.05, 1.4, -.2]}) }
    // ky / lou: el cartel de ruta
    const esky = v === 'ky'; K.cy(.04, 1.0, P.acero, -.3, 1.25, -.1, {m: .7}); const g = K.grupo(-.3, 1.55, -.02); K.rb(1.5, .8, .06, esky ? '#1f7a44' : '#2b4a8f', 0, 0, 0, {parent: g, rad: .05}); cartel(K, esky ? ['KENTUCKY', 'STATE TAX'] : ['LOUISVILLE', 'METRO TAX'], {w: 1.38, h: .68, z: .042, parent: g, col: '#ffffff', fondo: esky ? '#1f7a44' : '#2b4a8f'}); aparece(K, g, .05);
    const c = [0, 1, 2, 3, 4, 5].map(i => K.cy(.09, .03, P.dorado, -.55 + (i % 3) * .24, .77 + ((i / 3) | 0) * .035, .5, {m: .7, r: .3})); K.tick(t => c.forEach((m, i) => cae_(m, .77 + ((i / 3) | 0) * .035, t, ev - .3 + i * .08, .7))); return cam({a: esky ? [.75, 2.1, 3.3] : [-.3, 2.1, 3.3], m: [.1, 1.2, 0]}) },

  // tu año contra el escritorio. p.v: 'pilas' (dos pilas y sus cifras) | 'diferencia' (+$709) | 'salud' | 'vacaciones'
  async e6c_contra(M, p) { const v = p.v || 'pilas', ev = p.ev ?? .5, ev2 = p.ev2 ?? ev + 2, K = estudio(M, {fondo: '#bcd8cf'}); await cargarFuentes();
    if (v === 'pilas' || v === 'diferencia') { const torre = (x, alto) => { const g = K.grupo(x, .75, 0), n = Math.round(alto / .09); for (let i = 0; i < n; i++) { K.rb(.62, .08, .3, i % 2 ? '#4fae72' : '#63c186', (i % 3 - 1) * .012, i * .09 + .042, 0, {parent: g, rad: .012}); K.bx(.13, .082, .306, '#f4ecd2', (i % 3 - 1) * .012, i * .09 + .042, 0, {parent: g, cast: false}) } return g }; const a = torre(-.75, .82), b = torre(.75, .73); cartel(K, 'YOU', {w: .6, h: .2, x: -.75, y: .87, z: .2}); cartel(K, 'THE DESK', {w: .6, h: .2, x: .75, y: .87, z: .2});
      const A = cartel(K, {t: '$29,546', col: VERDE}, {w: .85, h: .32, x: -.75, y: 1.82, z: .1}), B = cartel(K, {t: '$28,837', col: AZUL}, {w: .85, h: .32, x: .75, y: 1.73, z: .1});
      if (v === 'pilas') { aparece(K, A, ev); aparece(K, B, ev2); K.tick(t => { a.visible = t > ev - .4; b.visible = t > ev2 - .4; cae_(a, .75, t, Math.max(0, ev - .4), .8); cae_(b, .75, t, ev2 - .4, .8) }); return mesaCam(M, p, {a: [.4, 2.1, 4.0], b: [-.2, 2.0, 3.65], m: [0, 1.32, 0]}) }
      K.bx(1.9, .014, .014, ROJO, 0, 1.56, .2, {cast: false}); K.bx(1.9, .014, .014, ROJO, 0, 1.47, .2, {cast: false}); aparece(K, cartel(K, {t: '+$709', col: VERDE}, {w: .8, h: .36, x: 0, y: 2.0, z: .2}), ev); return mesaCam(M, p, {a: [-.35, 2.2, 3.8], b: [.1, 2.0, 3.45], m: [0, 1.45, 0]}) }
    if (v === 'salud') { const g = K.grupo(0, 1.45, .1, {rx: -.08}); K.rb(1.3, .82, .03, '#ffffff', 0, 0, 0, {parent: g, rad: .03}); K.rb(.09, .3, .012, ROJO, -.4, .02, .022, {parent: g}); K.rb(.3, .09, .012, ROJO, -.4, .02, .026, {parent: g}); cartel(K, ['HEALTH', {t: 'PLAN', col: AZUL}], {w: .7, h: .55, x: .22, z: .022, parent: g}); aparece(K, cartel(K, 'NONE', {w: .62, h: .26, x: -.05, y: -.43, z: .06, rz: .14, col: ROJO, parent: g}), ev); K.tick(t => { g.rotation.y = .5 * (1 - ease(u01(t, 0, .5))) }); return mesaCam(M, p, {a: [.5, 2.0, 3.6], b: [.1, 1.9, 3.2], m: [0, 1.4, 0]}) }
    const silla = K.grupo(-.25, .75, 0, {ry: .35}); for (let i = 0; i < 6; i++) K.rb(.58, .03, .13, i % 2 ? '#ffffff' : '#ff8a5c', 0, .28 - i * .012, .35 - i * .14, {parent: silla, rad: .01}); for (let i = 0; i < 6; i++) K.rb(.58, .13, .03, i % 2 ? '#ffffff' : '#ff8a5c', 0, .32 + i * .12, -.42 - i * .06, {parent: silla, rad: .01, rx: -.42}); for (const s of [-1, 1]) { K.cy(.02, .3, P.madera, s * .3, .13, .35, {parent: silla}); K.cy(.02, .5, P.madera, s * .3, .24, -.4, {parent: silla}) }
    K.sp(.14, P.dorado, -1.05, 2.0, -.4, {e: '#ffc940', ei: .6}); aparece(K, cartel(K, ['PAID WEEK', 'OFF'], {w: .85, h: .55, x: .7, y: 1.7, z: 0}), .1); aparece(K, cartel(K, 'NONE', {w: .62, h: .26, x: .72, y: 1.27, z: .06, rz: .14, col: ROJO}), ev); return mesaCam(M, p, {a: [-.3, 2.0, 4.0], b: [.3, 1.9, 3.6], m: [.1, 1.35, 0]}) },

  // las horas. p.v: 'reloj' (~1,800 h contra una pila de trapos) | 'completo' (2,080 tachado) | 'tuya' ($20.08/h) | 'suya' ($16/h) | 'puertas' (tocar timbres) | 'volantes'
  async e6c_horas(M, p) { const v = p.v || 'reloj', ev = p.ev ?? .5; await cargarFuentes();
    if (v === 'puertas') { const s = await setVereda(M, {hora: 'atardecer'}), K = kit(M); const yo = await TU(M, {...s.marcas.frentePuerta, expr: 'feliz', munequera: true}); brazo(yo, 'right', t => [0, 1.2, .1 + .25 * Math.max(0, Math.sin(t * 9))]); K.tick(t => s.piezas.casas[1].abrir(ease(u01(t, D(p) * .55, D(p))))); volante(K, {x: -.05, y: .33, z: -.35}); aparece(K, cartel(K, 'KNOCK KNOCK', {w: .8, h: .24, x: 1.3, y: 1.9, z: -1.0, col: AZUL}), ev); return va(M, p, [1.9, 1.95, 3.4], [1.3, 1.8, 2.8], [.45, 1.15, -1.0], [.45, 1.15, -1.0], {fov: 34}) }
    if (v === 'suya') { const s = await setAgencia(M, {reloj: [5, 0], papeles: 14}), K = kit(M); await NUEVA(M, {...s.marcas.recepcion, expr: 'cansada', tramos: [[0, 'sit']]}); aparece(K, cartel(K, ['THE DESK', {t: '$16/h', col: AZUL}], {w: .9, h: .55, x: -3.0, y: 1.85, z: -.6}), ev); return toma(M, p, 'agencia.recepcion', {dy: .18, k: 1.15}) }
    const K = estudio(M, {fondo: v === 'tuya' ? '#f7d79a' : '#4f6d8f', mesa: P.madera});
    if (v === 'tuya') { await TU(M, {x: -.65, y: .76, z: -.2, ry: .25, expr: 'canchera', munequera: true, tramos: [[0, 'emote-yes']]}); aparece(K, cartel(K, ['YOUR HOUR', {t: '$20.08', col: VERDE}], {w: 1.15, h: .7, x: .5, y: 1.85, z: 0}), ev); return mesaCam(M, p, {a: [.4, 2.3, 4.0], b: [-.1, 2.15, 3.6], m: [0, 1.55, -.1]}) }
    if (v === 'volantes') { const L = Array.from({length: 9}, (_, i) => volante(K, {x: -.9 + (i % 5) * .45, y: .755 + i * .006, z: -.15 + ((i / 5) | 0) * .5, ry: ((i * 7) % 5 - 2) * .14})); K.tick(t => L.forEach((q, i) => cae_(q, .755 + i * .006, t, i * .13, .3))); aparece(K, cartel(K, ['EVERY HOUSE:', {t: 'YOU FIND IT', col: ROJO}], {w: 1.3, h: .6, x: 0, y: 1.6, z: -.4}), ev); return mesaCam(M, p, {a: [.3, 2.6, 3.2], b: [-.3, 2.4, 2.9], m: [0, 1.15, 0]}) }
    const reloj = PR.relojPared(K, {x: -.85, y: 1.65, z: -.3, r: .48, h: 12, m: 0}); K.tick(t => reloj.hora(t * 5 % 12, t * 300 % 60));
    const col = ['#2fc0b0', '#f5a596', '#ffd23f', '#9bd6a8', '#c7a4e8'], r = rnd(6), trapos = Array.from({length: 26}, (_, i) => K.rb(.34, .055, .3, col[i % 5], .75 + (r() - .5) * .25, .78 + i * .044, (r() - .5) * .2, {rad: .025, ry: r() * 3})); K.tick(t => trapos.forEach((m, i) => { m.visible = t > i * .06 }));
    if (v === 'reloj') { aparece(K, cartel(K, {t: '~1,800 HOURS', col: ROJO}, {w: 1.0, h: .3, x: -.05, y: 2.3, z: .2}), ev) } else { aparece(K, cartel(K, [{t: 'NOT 2,080', col: AZUL}], {w: 1.0, h: .3, x: -.05, y: 2.3, z: .2}), ev) }
    return mesaCam(M, p, {a: v === 'reloj' ? [.6, 2.1, 4.6] : [-.6, 2.1, 4.4], b: v === 'reloj' ? [.1, 2.0, 4.1] : [-.1, 2.0, 3.9], m: [0, 1.55, -.1]}) },

  // LEVEL 7: el sofá de Tasha. p.v: 'entra' (trapeador de micrófono) | 'unas' | 'habla' | 'horas' | 'ruego' | 'ley' | 'casco' | 'cuenta' (los dos) | 'piensa' (TÚ) | 'renta'
  async e6c_tasha(M, p) { const v = p.v || 'entra', ev = p.ev ?? .5, s = await setSofa(M, {hora: 'interiorNoche', manta: false}), K = kit(M); relleno(M, -.3, 1.9, 1.8, 4);
    const sent = v === 'cuenta' || v === 'piensa' || v === 'renta';
    const ta = await TASHA(M, {...(sent ? {...s.marcas.sentadaTasha, tramos: [[0, 'sit']]} : {x: -.35, y: 0, z: .25, ry: .15}), cortas: true, expr: v === 'ruego' || v === 'renta' ? 'preocupada' : 'canchera'});
    const yo = sent ? await TU(M, {...s.marcas.sentadaTu, x: -.45, look: 'casa', munequera: true, expr: v === 'piensa' ? 'preocupada' : 'neutra', tramos: [[0, 'sit']]}) : null;
    if (!sent && v !== 'unas') { const tr = trapeador(K, {x: -.62, y: .1, z: .62, s: .95}); tr.rotation.set(PI, 0, -.12); tr.position.set(-.62, 1.2, .55); brazo(ta, 'right', [0, 1.3, -.15]) }
    const habla = () => { const c = caras(M, ta, ['hablando', v === 'ruego' ? 'preocupada' : 'canchera']); K.tick(t => c(Math.floor(t * 7) % 3 ? 'hablando' : v === 'ruego' ? 'preocupada' : 'canchera')) };
    if (v === 'entra') { brazo(ta, 'left', t => [0, -.4, -.5 - .3 * Math.sin(t * 3)]); return va(M, p, [.6, 1.75, 3.6], [.1, 1.6, 3.0], [-.35, 1.0, .25], [-.35, 1.0, .25], {fov: 32}) }
    if (v === 'unas') { brazo(ta, 'right', [0, 1.3, .35]); brazo(ta, 'left', [0, -1.3, -.35]); aparece(K, cartel(K, ['NAILS:', {t: 'CUT', col: ROJO}], {w: .5, h: .32, x: .4, y: 1.25, z: .55}), ev); return va(M, p, [-.2, 1.55, 3.0], [-.3, 1.45, 2.55], [-.1, 1.05, .3], [-.12, 1.03, .3], {fov: 30}) }
    if (v === 'habla') { habla(); brazo(ta, 'left', t => [0, -.9, -.2 - .3 * Math.sin(t * 5)]); aparece(K, cartel(K, {t: 'HIRE ME', col: '#8b5fd0'}, {w: .8, h: .28, x: .6, y: 1.33, z: .15}), .1); return va(M, p, [-.4, 1.55, 2.9], [-.15, 1.5, 2.5], [-.1, .93, .25], [-.15, .93, .25], {fov: 32}) }
    if (v === 'horas') { habla(); aparece(K, cartel(K, {t: '30 H A WEEK', col: AZUL}, {w: 1.0, h: .34, x: .65, y: 1.55, z: .25}), ev); aparece(K, cartel(K, {t: '$15 AN HOUR', col: VERDE}, {w: 1.0, h: .34, x: .65, y: 1.14, z: .25}), p.ev2 ?? ev + 1); return va(M, p, [.6, 1.65, 3.4], [.3, 1.55, 3.0], [.15, .98, .25], [.15, .98, .25], {fov: 32}) }
    if (v === 'ruego') { habla(); brazo(ta, 'left', [0, -1.25, .2]); return va(M, p, [.2, 1.55, 2.8], [-.15, 1.5, 2.45], [-.35, .95, .25], [-.35, .95, .25], {fov: 30}) }
    if (v === 'ley') { const g = K.grupo(.95, 1.55, -.25, {ry: -.25}); K.rb(1.2, .86, .04, '#fffdf6', 0, 0, 0, {parent: g, rad: .02}); cartel(K, ['KENTUCKY:', '1 EMPLOYEE =', {t: "WORKERS' COMP", col: ROJO}], {w: 1.12, h: .78, z: .025, parent: g}); aparece(K, g, ev); return va(M, p, [.55, 1.9, 4.0], [.85, 1.75, 3.4], [.7, 1.15, -.4], [.8, 1.15, -.4], {fov: 34}) }
    if (v === 'casco') { const h = K.grupo(0, .24, 0, {parent: ta.getObjectByName('head')}); K.sp(.2, '#ffd23f', 0, .1, 0, {parent: h, s: [1.15, .75, 1.15]}); K.cy(.25, .025, '#ffd23f', 0, .08, .02, {parent: h}); K.tick(t => { h.position.y = .24 + .5 * (1 - rebote(u01(t, .1, .5))) }); brazo(ta, 'left', [0, -.3, -1.2]); return va(M, p, [-.7, 1.7, 2.9], [-.4, 1.65, 2.5], [-.35, 1.02, .25], [-.35, 1.02, .25], {fov: 32}) }
    if (v === 'renta') { const so = K.grupo(.55, 1.55, .05); K.rb(.62, .4, .02, '#fffdf6', 0, 0, 0, {parent: so, rad: .01}); cartel(K, ['HER', {t: 'RENT', col: ROJO}], {w: .56, h: .34, z: .013, parent: so}); aparece(K, so, ev); const c = caras(M, ta, ['canchera', 'preocupada']); K.tick(t => c(t > ev ? 'preocupada' : 'canchera')); return va(M, p, [1.0, 1.7, 2.8], [.7, 1.6, 2.4], [.25, 1.1, -.8], [.25, 1.1, -.8], {fov: 32}) }
    if (v === 'piensa') { hueso(yo, 'head', t => [.12, .25 * Math.sin(t * 1.4), 0]); return va(M, p, [-.6, 1.55, 1.9], [-.45, 1.45, 1.55], [-.35, 1.05, -.8], [-.35, 1.05, -.8], {fov: 32}) }
    return va(M, p, [.9, 1.85, 3.6], [.4, 1.7, 3.0], [.25, .95, -.8], [.3, .95, -.8], {fov: 34}) },

  // las 18 casas extra en el mapa (p.v: 'pines') y las dos barras de Tasha: +$9,410 con 24 casas, −$8,849 con 12 (p.v: 'barras')
  async e6c_cuentas(M, p) { const v = p.v || 'pines', ev = p.ev ?? .5, ev2 = p.ev2 ?? ev + 3; await cargarFuentes();
    if (v === 'pines') { const s = await setMapa(M, {pines: 0}), K = kit(M); K.tick(t => s.piezas.pines.forEach((q, i) => { const u = i < 18 ? rebote(u01(t, .15 + i * .09, .4 + i * .09)) : 0; q.visible = u > .01; q.scale.setScalar(Math.max(.01, u * 1.25)) })); aparece(K, cartel(K, ['+18 HOUSES', {t: 'EVERY MONTH', col: ROJO}], {w: 2.2, h: 1.0, x: 1.3, y: 1.3, z: 1.2, rx: -.55}), ev); return va(M, p, [.9, 5.0, 6.2], [.2, 4.3, 5.2], [0, .2, .3], [-.1, .2, .3], {fov: 36}) }
    const K = estudio(M, {fondo: '#e6dcf4', mesa: '#8a6a8f'});
    const barra = (x, alto, col, t0, txt, rot) => { const b = K.rb(.6, 1, .4, col, x, .75, 0, {rad: .02}); K.tick(t => { const u = ease(u01(t, t0 - .5, t0 + .1)); b.visible = u > 0; b.scale.y = Math.max(.01, alto * u); b.position.y = .75 + alto * u / 2 }); aparece(K, cartel(K, {t: txt, col}, {w: .85, h: .32, x, y: .75 + alto + .24, z: .25}), t0); cartel(K, rot, {w: .7, h: .2, x, y: .86, z: .23}) };
    barra(-.65, .98, VERDE, ev, '+$9,410', '24 HOUSES'); barra(.65, .92, ROJO, ev2, '−$8,849', '12 HOUSES'); return mesaCam(M, p, {a: [.6, 2.2, 4.5], b: [-.2, 2.05, 4.0], m: [0, 1.4, 0]}) },

  // solo en diciembre: los brazos no dan más. p.v: 'carga' (baldes encima) | 'semana' (45 h)
  async e6c_solo(M, p) { const v = p.v || 'carga', ev = p.ev ?? .5, s = await setVereda(M, {hora: 'invierno', auto: 'tu', iman: 'tu', autoX: 2.9, carga: true}), K = kit(M); await cargarFuentes(); guirnaldas(K, 0);
    const yo = await TU(M, {x: .2, y: .03, z: 1.0, ry: .15, munequera: true, expr: 'cansada'}); brazo(yo, 'right', t => [0, 1.1, .1 + .06 * Math.sin(t * 11)]); brazo(yo, 'left', t => [0, -1.1, -.1 - .06 * Math.sin(t * 11)]);
    const g = K.grupo(.2, .3, 1.55); balde(K, {parent: g, x: -.24, y: 0, z: 0, s: 1.1, color: '#2fc0b0'}); balde(K, {parent: g, x: .24, y: 0, z: 0, s: 1.1, color: P.rojo}); caddy(K, {parent: g, x: 0, y: .34, z: 0, s: .9});
    K.tick(t => { g.position.y = .34 - .08 * ease(u01(t, .2, D(p))) + .008 * Math.sin(t * 23) });
    const c = v === 'semana' ? cartel(K, ['ABOUT', {t: '45 H A WEEK', col: ROJO}], {w: 1.0, h: .6, x: 1.25, y: 1.7, z: .9}) : cartel(K, ['DECEMBER', {t: '36 HOUSES', col: ROJO}], {w: 1.1, h: .62, x: .85, y: 1.75, z: .9}); aparece(K, c, ev);
    return v === 'semana' ? va(M, p, [-.4, 1.8, 5.0], [.0, 1.65, 4.3], [.45, 1.15, 1.0], [.45, 1.15, 1.0], {fov: 32}) : va(M, p, [.9, 1.85, 5.0], [.3, 1.7, 4.4], [-.2, 1.15, 1.0], [-.2, 1.15, 1.0], {fov: 32}) },

  // la elección: TÚ entre el imán de Gail (1) y el trapeador de Tasha (2). p.v: 'ancho' | 'uno' | 'dos' | 'numero'
  async e6c_eleccion(M, p) { const v = p.v || 'ancho', K = estudio(M, {fondo: '#f5a596', mesa: '#8a5a3c'}); await cargarFuentes();
    const yo = await TU(M, {x: 0, y: .76, z: -.2, ry: v === 'uno' ? -.5 : v === 'dos' ? .5 : 0, expr: 'preocupada', munequera: true}); K.tick(t => { if (v === 'ancho' || v === 'numero') yo.rotation.y = .4 * Math.sin(t * 2.2) });
    const im = iman(K, {x: -1.25, y: 1.45, z: .1, quien: 'gail', w: .8, ry: .2}); const tr = trapeador(K, {x: 1.25, y: .8, z: .0, rz: -.08, s: 1.05});
    K.tick(t => { im.position.y = 1.45 + .04 * Math.sin(t * 2.4) });
    cartel(K, '1 · SOLO', {w: .75, h: .24, x: -1.25, y: 1.95, z: .2}); cartel(K, '2 · HIRE TASHA', {w: .85, h: .24, x: 1.25, y: 1.95, z: .35});
    if (v === 'uno') return mesaCam(M, p, {a: [-.2, 2.0, 3.3], b: [-.8, 1.9, 2.9], m: [-.8, 1.55, 0]});
    if (v === 'dos') return mesaCam(M, p, {a: [.2, 2.0, 3.3], b: [.8, 1.9, 2.9], m: [.8, 1.55, 0]});
    return mesaCam(M, p, {a: [.4, 2.3, 5.0], b: [-.2, 2.15, v === 'numero' ? 4.6 : 4.3], m: [0, 1.4, 0]}) },

  // el final, de noche junto al auto. p.v: 'sale' | 'pega' | 'familia' | 'iman' | 'resbala' (cae el imán) | 'miran'
  async e6c_final(M, p) { const v = p.v || 'sale', s = await setVereda(M, {hora: 'noche', auto: 'tu', iman: null, autoX: 2.9}), K = kit(M); await cargarFuentes(); const ev = p.ev ?? .5;
    const camina = v === 'sale', abajo = v === 'miran';
    const g = await GAIL(M, {...s.marcas.imanIzq, x: 1.85, z: 3.45, expr: v === 'familia' ? 'feliz' : abajo ? 'neutra' : 'canchera', tramos: [[0, camina ? 'walk' : 'idle']]});
    const yo = await TU(M, {...s.marcas.imanDer, x: 3.95, z: 3.45, look: 'casa', munequera: true, expr: v === 'resbala' || abajo ? 'wow' : 'feliz', tramos: [[0, camina ? 'walk' : 'idle']]});
    const im = iman(K, {x: 2.89, y: .66, z: 3.11, quien: 'gail', w: .62});
    if (camina) K.tick(t => { const u = u01(t, 0, D(p)); g.position.set(lerp(.9, 1.7, u), 0, lerp(2.2, 3.35, u)); g.rotation.y = .7; yo.position.set(lerp(1.5, 3.4, u), 0, lerp(3.7, 3.55, u)); yo.rotation.y = 1.25; im.position.set(g.position.x + .12, .55, g.position.z + .42); im.scale.setScalar(.7) });
    if (v === 'pega') { brazo(g, 'right', [0, 1.1, -.1]); brazo(g, 'left', [0, -1.1, .1]); K.tick(t => { const u = u01(t, ev - .35, ev); im.position.set(lerp(2.45, 2.89, u), lerp(.9, .66, u), lerp(3.55, 3.11, u)); im.scale.setScalar(t > ev && t < ev + .2 ? 1.08 : 1) }) }
    if (v === 'familia') { const c = caras(M, g, ['hablando', 'feliz']); K.tick(t => c(Math.floor(t * 7) % 3 ? 'hablando' : 'feliz')); brazo(g, 'left', t => [0, -.8, -.25]) }
    if (v === 'iman') im.position.y = .66;
    // el imán resbala despacio, se despega y cae plano al piso
    if (v === 'resbala') { K.tick(t => { const u = u01(t, .15, ev), w = u01(t, ev, ev + .35); im.position.set(2.89, lerp(lerp(.66, .36, ease(u)), .045, w * w), lerp(3.11, 3.36, w)); im.rotation.set(-PI / 2 * w * w, 0, -.14 * u) }) }
    if (abajo || (v === 'resbala' && false)) { im.position.set(2.89, .045, 3.36); im.rotation.set(-PI / 2, 0, -.14) }
    if (v === 'resbala' || abajo) for (const q of [g, yo]) hueso(q, 'head', t => [.34 * (abajo ? 1 : ease(u01(t, .3, 1))), 0, 0]);
    if (abajo) { const c = caras(M, g, ['hablando', 'neutra']); K.tick(t => c(t < 1.45 && Math.floor(t * 7) % 3 ? 'hablando' : 'neutra')) }
    if (v === 'sale') return va(M, p, [3.4, 2.1, 8.6], [3.2, 1.9, 7.8], [2.4, .85, 3.0], [2.6, .85, 3.0], {fov: 34});
    if (v === 'pega') return va(M, p, [3.3, 1.65, 6.4], [3.1, 1.45, 5.6], [2.75, .78, 3.1], [2.8, .75, 3.1], {fov: 32});
    if (v === 'familia') return va(M, p, [3.9, 1.8, 7.2], [3.3, 1.7, 6.6], [2.85, .85, 3.2], [2.85, .85, 3.2], {fov: 30});
    if (v === 'iman') return va(M, p, [3.15, 1.1, 5.2], [2.95, 1.0, 4.7], [2.89, .64, 3.1], [2.89, .64, 3.1], {fov: 30});
    if (v === 'resbala') return va(M, p, [3.3, 1.6, 6.8], [3.1, 1.5, 6.3], [2.9, .66, 3.2], [2.9, .6, 3.2], {fov: 32});
    return va(M, p, [3.2, 1.75, 7.4], [3.0, 1.6, 6.8], [2.9, .7, 3.2], [2.9, .68, 3.2], {fov: 32}) },
};

// EP01 · secciones 7–10 (LEVEL 6 invierno, LEVEL 7 la oferta, YEAR ONE P&L, CLOSE). Tomas n3_*.
// Cada toma: async (M, p) => ({camara(t)}); p.dur = duración en el video; p trae los parámetros del plan (guiones/ep01_plan_n3.json).
// Deterministas (rnd con semilla, sin Date). Sets compactos: setHeladeria (interior) y una calle propia (calleN3).
import {calle} from '../lib/calle.js';
import {local, carteles, interiores} from '../lib/locales.js';
import {setHeladeria, foodTruck, vitrinaHelados, mostrador} from '../lib/sets_comida.js';
import {tu, extra, vestir, ELENCO, LOOKS, ySentado} from '../lib/tu.js';
import {luz, luzVidriera} from '../lib/luces.js';
import {nieve} from '../lib/particulas.js';
import {kit, P, rnd} from '../lib/kit.js';
import * as PR from '../lib/props.js';
import {caraDibujada, enMano} from './mini_comun.js';
import {ease, lerp} from '../motor.js';

const u01 = (t, a, b) => Math.min(1, Math.max(0, (t - a) / (b - a)));
const D = p => Math.max(.5, p?.dur ?? 5);
const rebote = x => { if (x >= 1) return 1; const n = 7.5625, d = 2.75; if (x < 1 / d) return n * x * x; if (x < 2 / d) return n * (x -= 1.5 / d) * x + .75; if (x < 2.5 / d) return n * (x -= 2.25 / d) * x + .9375; return n * (x -= 2.625 / d) * x + .984375 };
// cámara: interpola posición y mira entre dos puntos con ease, según la fracción u
const cam = (M, u, a, b, ma, mb) => { const e = ease(u); M.cam.position.set(lerp(a[0], b[0], e), lerp(a[1], b[1], e), lerp(a[2], b[2], e)); M.cam.lookAt(lerp(ma[0], mb[0], e), lerp(ma[1], mb[1], e), lerp(ma[2], mb[2], e)) };
const DANI = (M, o) => extra(M, ELENCO.empleada, {look: {delantal: P.menta, gorro: 'papel', gorroColor: '#ffffff'}, ...o});
const RUTH = (M, o) => extra(M, ELENCO.franquicia, {look: {panuelo: P.rojo}, ...o});
const HOMBRE = (M, o) => extra(M, ELENCO.banquero, {look: {...LOOKS.oficina, saco: '#2b2f3d', anteojos: true}, ...o});
const PISTACHO = '#a9cf7c';

// ---------- caras propias (sobre la base de caraDibujada: mismo parche de piel, rasgos redibujados)
// 'preocupada' (cejas en V invertida, boca ondulada) · 'cansada' (párpados a media asta, ojeras, boca recta) · las de mini_comun ('feliz','wow','triste','shock','canchera')
function cara(M, o, expr) {
  if (!['preocupada', 'cansada'].includes(expr)) return caraDibujada(M, o, expr, {lagrimas3d: false});
  const r = caraDibujada(M, o, 'feliz'); if (!r) return; const cv = r.rasgos.material.map.image, c = cv.getContext('2d');
  const FX0 = -.15, FY1 = .215, PX = 2000, X = x => (x - FX0) * PX, Y = y => (FY1 - y) * PX, R = v => v * PX, TINTA = '#2a2230';
  c.clearRect(0, 0, cv.width, cv.height); c.lineCap = 'round'; c.lineJoin = 'round';
  const ceja = (x, y, ang, w = .055) => { c.save(); c.translate(X(x), Y(y)); c.rotate(-ang); c.fillStyle = '#7a3b22'; c.beginPath(); c.roundRect(R(-w / 2), R(-.007), R(w), R(.014), R(.007)); c.fill(); c.restore() };
  if (expr === 'preocupada') {
    for (const s of [-1, 1]) { c.fillStyle = TINTA; c.beginPath(); c.ellipse(X(s * .072), Y(.138), R(.027), R(.034), 0, 0, 7); c.fill();
      c.fillStyle = '#fff'; c.beginPath(); c.arc(X(s * .072 + .008), Y(.148), R(.01), 0, 7); c.fill(); ceja(s * .07, .19, s * -.38) }
    c.strokeStyle = TINTA; c.lineWidth = R(.01); c.beginPath(); c.moveTo(X(-.04), Y(.058)); c.quadraticCurveTo(X(-.02), Y(.072), X(0), Y(.058)); c.quadraticCurveTo(X(.02), Y(.044), X(.04), Y(.058)); c.stroke();
  } else {
    for (const s of [-1, 1]) { c.fillStyle = TINTA; c.beginPath(); c.ellipse(X(s * .072), Y(.132), R(.03), R(.018), 0, 0, Math.PI); c.fill();
      c.strokeStyle = TINTA; c.lineWidth = R(.009); c.beginPath(); c.moveTo(X(s * .072 - .036), Y(.134)); c.lineTo(X(s * .072 + .036), Y(.134)); c.stroke();
      c.strokeStyle = 'rgba(120,90,140,.45)'; c.lineWidth = R(.007); c.beginPath(); c.arc(X(s * .072), Y(.128), R(.03), .3, Math.PI - .3); c.stroke(); ceja(s * .072, .18, s * -.08) }
    c.strokeStyle = TINTA; c.lineWidth = R(.01); c.beginPath(); c.moveTo(X(-.032), Y(.055)); c.lineTo(X(.032), Y(.058)); c.stroke();
  }
  r.rasgos.material.map.needsUpdate = true; return r }

// ---------- utilería propia
// torta helada: base de galleta, 2 capas, glaseado, chorreado y frutillas
function tortaHelada(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent, s: o.s}), p = {parent: g};
  K.cy(.26, .02, '#ffffff', 0, .01, 0, {...p, seg: 32}); K.cy(.2, .05, '#8a5a44', 0, .045, 0, {...p, seg: 32});
  K.cy(.19, .09, P.rosa, 0, .115, 0, {...p, seg: 32}); K.cy(.19, .08, '#fff1d6', 0, .2, 0, {...p, seg: 32}); K.cy(.195, .03, '#fff8f2', 0, .255, 0, {...p, seg: 32, r: .3});
  for (let i = 0; i < 10; i++) { const a = i / 10 * 6.283; K.rb(.035, .05 + (i % 3) * .02, .02, P.rosaFuerte, Math.sin(a) * .19, .23 - (i % 3) * .01, Math.cos(a) * .19, {...p, ry: a, rad: .01}) }
  for (let i = 0; i < 6; i++) { const a = i / 6 * 6.283 + .3; K.sp(.03, P.rojo, Math.sin(a) * .12, .29, Math.cos(a) * .12, {...p, s: [1, 1.2, 1]}); K.sp(.03, '#fff', Math.sin(a + .5) * .15, .285, Math.cos(a + .5) * .15, {...p, s: [1, .6, 1]}) }
  return g }
// caja de torta con cinta y moño (y = base)
function cajaTorta(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent, s: o.s}), p = {parent: g}; const w = o.w ?? .42, h = o.h ?? .26, c = o.cinta ?? P.rojo;
  K.rb(w, h, w, o.color ?? '#fffaf2', 0, h / 2, 0, {...p, rad: .015}); K.bx(.05, h + .006, w + .006, c, 0, h / 2, 0, p); K.bx(w + .006, h + .006, .05, c, 0, h / 2, 0, p);
  for (const s of [-1, 1]) K.to(.045, .016, c, s * .04, h + .03, 0, {...p, ry: s * .5}); K.sp(.022, c, 0, h + .02, 0, p); return g }
// valija con fajos (abierta = tapa levantada)
function valija(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent, s: o.s}), p = {parent: g}; const c = o.color ?? '#5a3a2a';
  K.rb(.62, .1, .42, c, 0, .05, 0, {...p, rad: .02});
  if (o.abierta) { const tapa = K.grupo(0, .1, -.21, {parent: g, rx: -1.85}); K.rb(.62, .08, .42, c, 0, .04, .21, {parent: tapa, rad: .02}); K.rb(.56, .02, .36, '#7a2733', 0, -.005, .21, {parent: tapa});
    for (let i = 0; i < 4; i++) for (let j = 0; j < 2; j++) PR.pilaBilletes(K, {parent: g, x: -.21 + i * .14, y: .07, z: -.09 + j * .18, w: .13, d: .16, alto: .05, ry: Math.PI / 2}) }
  else { K.rb(.62, .08, .42, c, 0, .14, 0, {...p, rad: .02}); K.to(.06, .012, P.tinta, 0, .2, .0, {...p, arc: Math.PI}); for (const s of [-1, 1]) K.rb(.05, .03, .02, P.dorado, s * .18, .1, .215, {...p, m: .7, r: .3}) }
  return g }
// cartel de vidriera con texto (FOR LEASE / OPEN / CLOSED)
function cartelTexto(M, txt, {w = 1.6, h = .8, x = 0, y = 0, z = 0, ry = 0, col = '#e4513f', fondo = '#fff8ec', parent = M.S, brillo = .25} = {}) {
  const c = document.createElement('canvas'); c.width = 512; c.height = Math.round(512 * h / w); const g = c.getContext('2d');
  g.fillStyle = fondo; g.fillRect(0, 0, c.width, c.height); g.strokeStyle = col; g.lineWidth = 18; g.strokeRect(9, 9, c.width - 18, c.height - 18);
  g.fillStyle = col; let fs = 110; g.font = `900 ${fs}px Arial`; while (g.measureText(txt).width > c.width - 60) { fs -= 4; g.font = `900 ${fs}px Arial` }
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, c.width / 2, c.height / 2 + 4);
  const tx = new M.THREE.CanvasTexture(c); tx.colorSpace = M.THREE.SRGBColorSpace;
  const m = new M.THREE.Mesh(new M.THREE.PlaneGeometry(w, h), new M.THREE.MeshStandardMaterial({map: tx, emissive: '#ffffff', emissiveMap: tx, emissiveIntensity: brillo, side: M.THREE.DoubleSide}));
  m.position.set(x, y, z); m.rotation.y = ry; parent.add(m); return m }
// medidor de luz con disco que gira y contador; devuelve f(t) que lo anima
function medidor(M, {x, y, z, ry = 0, vel = 9}) { const K = kit(M); const g = K.grupo(x, y, z, {ry});
  K.rb(.56, .86, .14, '#e9ecf1', 0, 0, .07, {parent: g, rad: .04}); K.rb(.5, .8, .02, '#d4d9e1', 0, 0, .145, {parent: g, rad: .01});
  K.cy(.2, .02, '#fffdf6', 0, .14, .16, {parent: g, rx: Math.PI / 2, seg: 32}); K.to(.2, .015, P.grisOsc, 0, .14, .165, {parent: g});
  const disco = K.grupo(0, .14, .175, {parent: g}); K.cy(.16, .01, P.acero, 0, 0, 0, {parent: disco, rx: Math.PI / 2, m: .8, r: .25, seg: 32});
  K.rb(.035, .15, .014, P.rojo, 0, .075, .008, {parent: disco, rad: .005}); for (let i = 0; i < 12; i++) K.bx(.008, .03, .004, P.tinta, Math.sin(i / 12 * 6.283) * .13, Math.cos(i / 12 * 6.283) * .13, .008, {parent: disco, rz: -i / 12 * 6.283});
  const cv = document.createElement('canvas'); cv.width = 256; cv.height = 72; const cx = cv.getContext('2d'); const tx = new M.THREE.CanvasTexture(cv); tx.colorSpace = M.THREE.SRGBColorSpace;
  K.panel(.34, .095, tx, 0, -.17, .16, {parent: g, ei: .9});
  const ic = document.createElement('canvas'); ic.width = ic.height = 128; const q = ic.getContext('2d'); q.fillStyle = P.dorado; q.beginPath(); q.moveTo(74, 6); q.lineTo(26, 74); q.lineTo(60, 74); q.lineTo(48, 122); q.lineTo(102, 48); q.lineTo(66, 48); q.closePath(); q.fill();
  const it = new M.THREE.CanvasTexture(ic); it.colorSpace = M.THREE.SRGBColorSpace; K.panel(.12, .12, it, 0, -.31, .16, {parent: g, ei: .8, alpha: true});
  let ult = -1;
  return t => { disco.rotation.z = -t * vel; const kwh = 48210 + Math.floor(t * 9); if (kwh !== ult) { ult = kwh; cx.fillStyle = '#16302a'; cx.fillRect(0, 0, 256, 72); cx.fillStyle = '#7dffb0'; cx.font = '700 54px monospace'; cx.textAlign = 'center'; cx.fillText(String(kwh).padStart(6, '0'), 128, 56); tx.needsUpdate = true } } }

// ---------- calle de la heladería (como calleBase del piloto) con estaciones
async function calleN3(M, {gente = false, vacia = false, clima = 'nieve', yogur = false} = {}) {
  await calle(M, {autos: clima !== 'noche'});
  const ctx = local(M, {cartel: vacia ? null : carteles.cucurucho, interior: vacia ? null : interiores.heladeria, toldo: vacia ? ['#9aa3b3', '#e9ecf1'] : undefined, color: vacia ? '#d9d3cc' : undefined});
  const {persona} = M;
  for (const x of [-4.6, 4.2]) { M.cyl(.32, .5, '#d98b62', x, .25, -.1, {r2: .25}); M.esf(.42, clima === 'nieve' || clima === 'noche' ? '#e8eef3' : '#5bbf8a', x, .85, -.1); M.esf(.28, clima === 'nieve' || clima === 'noche' ? '#f4f7fa' : '#6fd19b', x + .18, 1.1, .05) }
  if (clima === 'nieve' || clima === 'noche') { M.box(80, .04, 6.6, '#f4f6f9', 0, .17, 1.6, {cast: false}); M.box(80, .03, 1.2, '#eef1f5', 0, .03, 5.9, {cast: false}) }
  if (gente) await Promise.all([
    persona('mini_female_c', {y: .15, z: 3.4, h: 1.5, ry: Math.PI / 2, tramos: [[0, 'walk']], upd: (t, o) => o.position.x = -11 + .9 * t}),
    persona('mini_male_f', {y: .15, z: 2.3, h: 1.55, ry: -Math.PI / 2, tramos: [[0, 'walk']], upd: (t, o) => o.position.x = 9 - .85 * t})]);
  return ctx }
// interior de noche de verdad: baja la luz ambiente y las lámparas (encenderNoche las sube)
// (las paredes y pisos texturizados son emisivos: también se bajan). OJO: three r160 ignora scene.environmentIntensity → se baja envMapIntensity por material
function oscuro(M, f = .3, {lamparas = true, emis = f, env = .12} = {}) { const K = kit(M); M.hemi.intensity *= f; M.sol.intensity *= f; M.S.environmentIntensity *= f;
  if (lamparas) { for (const l of K.luces) l.intensity *= f; M.S.traverse(o => { if (o.isPointLight && !K.luces.includes(o)) o.intensity *= f }) }
  const vistos = new Set(); M.S.traverse(o => { if (!o.isMesh) return; for (const m of [].concat(o.material)) { if (!m || vistos.has(m) || !m.emissive || m.userData.n3brilla) continue; vistos.add(m); m.emissiveIntensity *= emis; if ('envMapIntensity' in m) m.envMapIntensity = env } }) }
const LUZ_CALLE = {nieve: 'lluvia', noche: 'noche', marzo: 'manana', abril: 'manana', mayo: 'atardecer', verano: 'mediodia'};

export const TOMAS = {
  // ===== LEVEL 6 · WINTER =====
  // "November. Sixty-seven cones a day.": interior de invierno, vitrina tapada, 1 cliente; TÚ detrás del mostrador. p.mes: 'nov' | 'ene' (sin clientes, picada alta)
  async n3_noviembre_vacio(M, p) { const d = D(p), ene = p.mes === 'ene';
    const {marcas: m} = await setHeladeria(M, {estacion: 'invierno', techo: !ene}); luz(M, 'interiorFrio', {radio: 10});
    const K = kit(M); PR.calendarioPared(K, {x: 5.95, y: 2.2, z: .4, ry: -Math.PI / 2, tam: .55, tachados: ene ? 2 : 22});
    const ps = [tu(M, {...m.detras, x: ene ? -1.2 : -.2, look: 'helado', tramos: [[0, 'idle']]}).then(o => cara(M, o, ene ? 'cansada' : 'preocupada'))];
    if (!ene) ps.push(extra(M, 'mini_male_b', {...m.cliente, x: .9, ry: Math.PI * .8, look: {panuelo: P.azulOsc}, tramos: [[0, 'interact-right'], [d * .6, 'idle']]}));
    await Promise.all(ps); M.foco.set(-1.1, 1.2, -1.4);
    if (ene) return {camara(t) { const a = lerp(-.55, -.3, ease(u01(t, 0, d))); M.cam.position.set(-1 + Math.sin(a) * 9, 7.5, -1 + Math.cos(a) * 9); M.cam.lookAt(-1, .6, -1) }};
    return {camara(t) { cam(M, u01(t, 0, d), [-3.0, 2.2, 5.0], [-1.7, 1.9, 2.9], [-.1, 1.3, -1.6], [.1, 1.35, -1.9]) }} },

  // "Dani asks you the question": TÚ y Dani en una mesa vacía, afuera oscurece. p.vista: 'ancho' | 'tu' (empuje hacia TÚ)
  async n3_mesa_dani(M, p) { const d = D(p);
    await setHeladeria(M, {estacion: 'invierno'}); luz(M, 'interiorFrio', {radio: 10}); const K = kit(M);
    if (K.mats_ventana) { K.mats_ventana.color.set('#31407a'); K.mats_ventana.emissive.set('#3b4c8c'); K.mats_ventana.emissiveIntensity = .7 }
    PR.taza(K, {x: 2.4, y: .78, z: 1.1}); PR.taza(K, {x: 2.8, y: .78, z: 1.3, color: P.menta});
    await Promise.all([tu(M, {x: 1.85, y: ySentado(.48), z: 1.2, ry: Math.PI / 2 - .55, look: 'helado', tramos: [[0, 'sit']]}).then(o => cara(M, o, 'cansada')),
      DANI(M, {x: 3.35, y: ySentado(.48), z: 1.2, ry: -Math.PI / 2 + .55, tramos: [[0, 'sit']]}).then(o => cara(M, o, 'preocupada'))]);
    M.foco.set(2.6, 1, 1.2);
    if (p.vista === 'tu') return {camara(t) { cam(M, u01(t, 0, d), [3.6, 1.35, 3.0], [3.15, 1.3, 2.35], [1.9, 1.05, 1.2], [1.85, 1.08, 1.2]) }};
    return {camara(t) { cam(M, u01(t, 0, d), [2.9, 2.0, 5.8], [2.8, 1.7, 4.6], [2.6, .95, 1.2], [2.6, 1.0, 1.2]) }} },

  // primer plano de Dani. p.modo: 'invierno' (sentada, preocupada: "Are you letting us go?") | 'verano' (detrás del mostrador, se ata el delantal y guiña)
  async n3_dani_pregunta(M, p) { const d = D(p), ver = p.modo === 'verano';
    if (ver) { const {marcas: m} = await setHeladeria(M, {estacion: 'verano'}); luz(M, 'interior', {radio: 10});
      const o = await DANI(M, {x: 2.0, y: 0, z: -.2, ry: .1, tramos: [[0, 'interact-left'], [d * .45, 'emote-yes']]}); cara(M, o, 'canchera'); M.foco.set(2.0, 1.2, -.2);
      return {camara(t) { cam(M, u01(t, 0, d), [2.35, 1.35, 3.3], [2.25, 1.3, 2.4], [2.0, 1.02, -.2], [2.0, 1.05, -.2]) }} }
    await setHeladeria(M, {estacion: 'invierno'}); luz(M, 'interiorFrio', {radio: 10}); const K = kit(M);
    if (K.mats_ventana) { K.mats_ventana.color.set('#31407a'); K.mats_ventana.emissive.set('#3b4c8c'); K.mats_ventana.emissiveIntensity = .7 }
    PR.taza(K, {x: 2.8, y: .78, z: 1.3, color: P.menta});
    await Promise.all([DANI(M, {x: 3.35, y: ySentado(.48), z: 1.2, ry: -Math.PI / 2 + .35, tramos: [[0, 'sit']]}).then(o => cara(M, o, 'preocupada')),
      tu(M, {x: 1.85, y: ySentado(.48), z: 1.2, ry: Math.PI / 2, look: 'helado', tramos: [[0, 'sit']]})]);
    M.foco.set(3.35, 1.15, 1.2);
    return {camara(t) { cam(M, u01(t, 0, d), [1.45, 1.3, 3.1], [1.8, 1.28, 2.75], [3.3, .98, 1.2], [3.3, 1.0, 1.2]) }} },

  // primer plano de TÚ. p.expr: cara ('cansada','preocupada','shock','canchera','feliz', 'ninguna'); p.anim; p.set: 'invierno' | 'verano' | 'marzo'
  async n3_tu_primer_plano(M, p) { const d = D(p), est = p.set === 'verano' ? 'verano' : 'invierno';
    await setHeladeria(M, {estacion: est}); luz(M, est === 'verano' ? 'interior' : (p.set === 'marzo' ? 'interior' : 'interiorFrio'), {radio: 10});
    const o = await tu(M, {x: 1.35, y: .2, z: -2.2, ry: -.15, look: 'helado', tramos: [[0, p.anim || 'idle']]}); if (p.expr && p.expr !== 'ninguna') cara(M, o, p.expr);
    M.foco.set(1.35, 1.45, -2.2);
    return {camara(t) { cam(M, u01(t, 0, d), [2.2, 1.62, 1.6], [1.9, 1.6, 1.0], [1.35, 1.2, -2.2], [1.35, 1.22, -2.2]) }} },

  // tortas heladas. p.fase: 'molde' (inserto de la torta con cinta) | 'cajas' (cajas que caen y se apilan en el mostrador) | 'salida' (afuera, nieve: clientes salen con cajas)
  async n3_tortas(M, p) { const d = D(p), K = kit(M);
    if (p.fase === 'salida') { await calleN3(M, {clima: 'nieve'}); luz(M, 'lluvia', {radio: 20}); nieve(K, {centro: [1, 4, 4], area: [20, 9, 12], n: 2500, tam: .04, vel: .55});
      const ps = [['mini_female_c', 2.5, .75], ['mini_male_f', 3.3, .6], ['mini_female_f', 2.1, .7]].map(([mo, x0, v], i) =>
        extra(M, mo, {x: x0, y: .19, z: .4, h: 1.5, ry: (i - 1) * .25, tramos: [[0, 'walk']], upd: (t, o) => { o.position.z = .2 + v * Math.max(0, t + 1.6 - i * 1.1); o.visible = t + 1.6 - i * 1.1 > 0 }}).then(o => enMano(M, o, g => cajaTorta(K, {parent: g, x: 0, y: -.02, z: .1, s: .55, cinta: [P.rojo, P.verde, P.rosaFuerte][i]}))));
      ps.push(DANI(M, {x: 3.75, y: .19, z: .3, ry: -.5, tramos: [[0, 'emote-yes']]})); await Promise.all(ps); M.foco.set(2.8, 1.2, 2.5);
      return {camara(t) { cam(M, u01(t, 0, d), [.2, 1.5, 10], [1.4, 1.7, 9], [2.8, 1.3, 1.6], [2.9, 1.3, 2.2]) }} }
    const {marcas: m} = await setHeladeria(M, {estacion: 'invierno'}); luz(M, 'interior', {radio: 10});
    if (p.fase !== 'cajas') { tortaHelada(K, {x: -.55, y: .97, z: -1.15, s: 1.1}); cajaTorta(K, {x: .05, y: .97, z: -1.05, ry: .4}); PR.lampColgante(K, {x: -.4, y: 4, z: -1.1, cable: 1.6, forma: 'globo', luz: 3});
      for (let i = 0; i < 3; i++) K.rb(.12, .006, .5, [P.rojo, P.verde, P.manteca][i], .45 + i * .05, .975, -1.0, {ry: .4 + i * .3, rad: .003});
      M.foco.set(-.55, 1.2, -1.15);
      return {camara(t) { const a = lerp(.5, -.2, ease(u01(t, 0, d))); M.cam.position.set(-.55 + Math.sin(a) * 1.9, 1.55, -1.15 + Math.cos(a) * 1.9); M.cam.lookAt(-.5, 1.12, -1.15) }} }
    // cajas que caen en pila sobre mostrador y mesas (70 vendidas)
    const r = rnd(7), cajas = [];
    const lugares = [[-3.0, 0, .2, 3, 3], [1.3, 0, .3, 3, 3], [2.6, .8, 1.2, 2, 2], [4.4, .8, -1.3, 2, 2], [-3.7, .8, 2.1, 2, 2]];
    for (const [x0, y0, z0, nx, nz] of lugares) for (let k = 0; k < 3; k++) { const a = Math.max(1, nx - k), b = Math.max(1, nz - k);
      for (let i = 0; i < a; i++) for (let j = 0; j < b; j++) cajas.push(cajaTorta(K, {x: x0 + (i - (a - 1) / 2) * .44, y: y0 + k * .27, z: z0 + (j - (b - 1) / 2) * .44, ry: (r() - .5) * .3, cinta: [P.rojo, P.verde, P.rosaFuerte][Math.floor(r() * 3)]})) }
    cajas.sort((a, b) => (a.position.y - b.position.y) * 10 + (a.position.z - b.position.z) * .1); const paso = d * .75 / cajas.length;
    cajas.forEach((g, i) => { g.userData.y0 = g.position.y; g.userData.tc = .1 + i * paso });
    await Promise.all([tu(M, {...m.detras, x: -1.6, look: 'helado', tramos: [[0, 'emote-yes']]}), DANI(M, {...m.detras, x: .4, tramos: [[0, 'interact-right']]})]);
    M.foco.set(.2, 1, -.6);
    return {camara(t) { for (const g of cajas) { const u = u01(t, g.userData.tc, g.userData.tc + .45); g.visible = u > 0; g.position.y = g.userData.y0 + 2.6 * (1 - rebote(u)) }
      const a = .45 - t / d * .35; M.cam.position.set(-.2 + Math.sin(a) * 8.2, lerp(4.6, 3.6, ease(u01(t, 0, d))), -.4 + Math.cos(a) * 8.2); M.cam.lookAt(-.2, .7, -.4) }} },

  // exterior de la heladería con estación: p.clima 'nieve' | 'noche' | 'marzo' ; p.vista 'grua' (sube) | 'alta' (órbita alta) | 'frente' (dolly lateral)
  async n3_calle_invierno(M, p) { const d = D(p), K = kit(M), cl = p.clima || 'nieve';
    const ctxL = await calleN3(M, {clima: cl, gente: cl === 'marzo'}); luz(M, LUZ_CALLE[cl], {radio: 22});
    if (cl !== 'marzo') nieve(K, {centro: [0, 5, 4], area: [30, 11, 16], n: 3500, tam: .045, vel: .6});
    if (cl === 'noche') { ctxL.G.traverse(o => { if (o.isPointLight) o.intensity = 2.5 }); oscuro(M, .55, {lamparas: false, emis: .12}) }
    else if (cl === 'marzo') { for (const [x, z, w] of [[-3, 1.2, 1.6], [3.5, 2.8, 1.1], [7, 1, 1.3]]) M.box(w, .03, w * .6, '#f4f6f9', x, .16, z, {cast: false}) }
    M.foco.set(0, 2, 0);
    if (p.vista === 'alta') return {camara(t) { const a = .35 - t / d * .25; M.cam.position.set(Math.sin(a) * 20, 12, Math.cos(a) * 20); M.cam.lookAt(0, 1.5, 0) }};
    if (p.vista === 'frente') return {camara(t) { cam(M, u01(t, 0, d), [-7, 2.2, 15], [4, 2.6, 15.5], [-1.5, 2.4, 0], [.5, 2.4, 0]) }};
    return {camara(t) { cam(M, u01(t, 0, d), [-4.5, 1.6, 15], [-7.5, 8, 24], [-.5, 2.4, 0], [0, 2.6, 0]) }} },

  // freezers de noche en el local vacío. p.vista: 'sala' (dolly hacia la vitrina que brilla) | 'medidor' (el medidor de luz gira)
  async n3_freezers_noche(M, p) { const d = D(p), K = kit(M);
    await setHeladeria(M, {estacion: 'invierno'}); luz(M, 'interiorNoche', {radio: 10}); oscuro(M, .3, {emis: .12});
    if (K.mats_ventana) { K.mats_ventana.color.set('#1c2550'); K.mats_ventana.emissive.set('#26306a') }
    const zum = [new M.THREE.PointLight('#8fd8ff', 6, 4, 1.4), new M.THREE.PointLight('#8fd8ff', 4, 3.5, 1.4)]; zum[0].position.set(-2.2, 1.35, -.7); zum[1].position.set(-4.8, 1.4, -2.6); zum.forEach(l => M.S.add(l));
    const brillo = new M.THREE.Mesh(new M.THREE.BoxGeometry(3.1, .02, .5), new M.THREE.MeshBasicMaterial({color: '#bfeaff'})); brillo.position.set(-2.2, 1.0, -1.3); M.S.add(brillo);
    const med = medidor(M, {x: 5.88, y: 1.9, z: 1.0, ry: -Math.PI / 2, vel: p.vista === 'medidor' ? 7 : 4});
    const lunaN = nieve(K, {centro: [-8, 2, 0], area: [2, 4, 8], n: 300, tam: .03, vel: .5});
    const hum = t => { const f = .85 + .15 * Math.sin(t * 37) * Math.sin(t * 5.3); zum[0].intensity = 6 * f; zum[1].intensity = 4 * f; med(t) };
    if (p.vista === 'medidor') { M.foco.set(5.88, 1.9, 1.0); return {camara(t) { hum(t); cam(M, u01(t, 0, d), [4.0, 1.95, 1.7], [4.45, 1.92, 1.3], [5.88, 1.85, 1.0], [5.88, 1.85, 1.0]) }} }
    M.foco.set(-2.2, 1.1, -1.3);
    return {camara(t) { hum(t); cam(M, u01(t, 0, d), [3.2, 2.6, 6.6], [-.4, 1.8, 2.4], [-1.6, 1.1, -1.3], [-2.2, 1.05, -1.3]) }} },

  // RUTH (la dueña del local) en la puerta, con nieve. p.vista: 'llega' (camina hacia la puerta) | 'habla' (dos planos) | 'sale' (se va, grúa)
  async n3_ruth_nieve(M, p) { const d = D(p), K = kit(M), v = p.vista || 'llega';
    await calleN3(M, {clima: 'nieve'}); luz(M, 'lluvia', {radio: 20}); nieve(K, {centro: [2, 4, 3], area: [18, 9, 12], n: 2800, tam: .045, vel: .6});
    const sobre = g => { K.rb(.2, .13, .012, '#fff8ec', 0, -.02, .12, {parent: g, rad: .004}); K.bx(.2, .004, .02, P.rojo, 0, .03, .127, {parent: g}) };
    const ruth = v === 'llega' ? {x: -1.5, y: .19, z: 1.6, ry: Math.PI / 2, tramos: [[0, 'walk'], [d * .7, 'idle']], upd: (t, o) => { o.position.x = -1.5 + 3.3 * ease(u01(t, 0, d * .75)) }}
      : v === 'sale' ? {x: 1.9, y: .19, z: 1.2, ry: -Math.PI / 2 - .2, tramos: [[0, 'walk']], upd: (t, o) => { o.position.x = 1.9 - .8 * t; o.position.z = 1.2 + .25 * t }}
      : {x: 2.0, y: .19, z: 1.15, ry: .55, tramos: [[0, 'interact-right'], [d * .55, 'idle']]};
    await Promise.all([RUTH(M, {h: 1.6, ...ruth}).then(o => { if (v !== 'sale') enMano(M, o, sobre) }),
      tu(M, {x: v === 'habla' ? 3.3 : 2.95, y: .19, z: .35, ry: v === 'habla' ? -.9 : -.6, h: 1.55, look: 'helado', tramos: [[0, 'idle']]}).then(o => { if (v !== 'llega') cara(M, o, 'preocupada'); if (v === 'sale') enMano(M, o, sobre) })]);
    if (v === 'habla') { M.foco.set(2.0, 1.4, 1.15); return {camara(t) { cam(M, u01(t, 0, d), [1.9, 1.5, 5.8], [2.1, 1.45, 5.0], [2.65, 1.15, .75], [2.65, 1.15, .75]) }} }
    if (v === 'sale') { M.foco.set(2.5, 1.3, .6); return {camara(t) { cam(M, u01(t, 0, d), [3.8, 1.6, 4.4], [5.5, 4.2, 8.5], [2.6, 1.3, .5], [1.6, 1.4, .5]) }} }
    M.foco.set(1.2, 1.3, 1.2); return {camara(t) { cam(M, u01(t, 0, d), [-1.8, 1.8, 7.8], [.2, 1.6, 6.4], [.2, 1.4, .8], [1.8, 1.4, .7]) }} },

  // la heladería de frozen yogurt, apagada, con cartel FOR LEASE. p.vista: 'pasa' (noche, TÚ camina frente al local) | 'cartel' (empuje al cartel) | 'dia' (de día, nieve vieja)
  async n3_yogur_cerrado(M, p) { const d = D(p), K = kit(M), v = p.vista || 'pasa', noche = v !== 'dia';
    await calle(M, {autos: false, arboles: false});
    const ctx = local(M, {cartel: null, interior: null, color: '#bfe3ea', toldo: ['#8b6fd6', '#f2ecfb']});
    ctx.G.traverse(o => { if (o.isPointLight) o.intensity = 0 });
    cartelTexto(M, 'FOR LEASE', {x: ctx.vx, y: 1.7, z: ctx.zf + .8, w: 1.7, h: .7, brillo: noche ? .9 : .3, parent: ctx.G}).material.userData.n3brilla = true;
    // cartel apagado de yogur (copa) arriba
    const g = K.grupo(0, ctx.alto + 1.2, ctx.zf - .3, {parent: ctx.G}); K.cy(.55, .7, '#d9d3e6', 0, 0, 0, {parent: g, r2: .25}); K.sp(.55, '#e9e4f2', 0, .55, 0, {parent: g, s: [1, .7, 1]}); K.co(.2, .4, '#e9e4f2', 0, .95, 0, {parent: g});
    M.box(80, .04, 6.6, '#f4f6f9', 0, .17, 1.6, {cast: false}); M.box(80, .03, 1.2, '#eef1f5', 0, .03, 5.9, {cast: false});
    luz(M, noche ? 'noche' : 'lluvia', {radio: 20}); if (noche) oscuro(M, .55, {lamparas: false, emis: .12}); if (noche) nieve(K, {centro: [0, 4, 4], area: [24, 9, 12], n: 2200, tam: .04, vel: .5});
    if (v === 'pasa') { await tu(M, {x: -6, y: .19, z: 2.6, h: 1.55, ry: Math.PI / 2, look: {delantal: null, saco: P.azulOsc, gorro: 'boina', gorroColor: P.rojo}, tramos: [[0, 'walk'], [d * .55, 'idle']], upd: (t, o) => { o.position.x = -6 + 1.05 * Math.min(t, d * .55); o.rotation.y = t > d * .55 ? Math.PI / 2 - 1.2 * ease(u01(t, d * .55, d * .55 + .6)) : Math.PI / 2 }});
      M.foco.set(-1, 1.5, 1.5); return {camara(t) { cam(M, u01(t, 0, d), [-7, 1.7, 10.5], [-1.5, 1.8, 9.5], [-4, 1.5, 1.5], [-1.2, 1.6, .5]) }} }
    M.foco.set(ctx.vx, 1.7, ctx.zf - 2.5 + .8);
    if (v === 'cartel') return {camara(t) { cam(M, u01(t, 0, d), [-3.8, 2.1, 9.5], [-2.7, 1.9, 6.0], [ctx.vx, 1.9, -.2], [ctx.vx, 1.75, -.2]) }};
    return {camara(t) { cam(M, u01(t, 0, d), [3, 2.2, 10], [1, 2, 8.5], [-.5, 2.2, 0], [-1, 2, 0]) }} },

  // TÚ sola haciendo cuentas a medianoche (laptop, calculadora, papeles, despertador 12:04), la cámara deriva
  async n3_tu_libros_medianoche(M, p) { const d = D(p), K = kit(M);
    await setHeladeria(M, {estacion: 'invierno'}); luz(M, 'interiorNoche', {radio: 10}); oscuro(M, .45, {emis: .15});
    PR.laptop(K, {x: -3.55, y: .78, z: 2.1, ry: -Math.PI / 2}); PR.calculadora(K, {x: -3.5, y: .78, z: 2.45, ry: -1.4}); PR.despertador(K, {x: -3.35, y: .78, z: 1.78, ry: -1.9, hora: '12:04'});
    for (let i = 0; i < 4; i++) PR.papel(K, {x: -3.75 + (i % 2) * .16, y: .785 + i * .002, z: 1.75 + i * .12, ry: i * .4, monto: ['$2,500', '$900', '$420', '$3,077'][i]});
    PR.lampEscritorio(K, {x: -3.95, y: .78, z: 2.5, ry: .6, luz: 1.4}); const fill = new M.THREE.PointLight('#ffd7a0', 3, 3.2, 1.5); fill.position.set(-3.6, 1.6, 2.3); M.S.add(fill);
    const o = await tu(M, {x: -4.55, y: ySentado(.48), z: 2.1, ry: Math.PI / 2, look: 'helado', tramos: [[0, 'sit']]}); cara(M, o, 'cansada');
    M.foco.set(-4.2, 1.1, 2.1);
    return {camara(t) { const u = u01(t, 0, d); cam(M, u, [-1.2, 2.0, 5.6], [-1.9, 1.75, 4.6], [-3.9, .95, 2.1], [-4.1, 1.0, 2.1]) }} },

  // ===== LEVEL 7 · THE OFFER =====
  // el hombre del saco bueno. p.vista: 'entra' (entra por la puerta) | 'mesa' (sentado, pistacho intacto) | 'habla' (primer plano, valija con plata) | 'habla2' (sobre el hombro de TÚ) | 'sale'
  async n3_hombre_oferta(M, p) { const d = D(p), K = kit(M), v = p.vista || 'mesa';
    const {marcas: m} = await setHeladeria(M, {estacion: 'invierno'}); luz(M, 'interior', {radio: 10});
    // vaso de pistacho intacto en la mesa 1
    const copa = (x, z) => { K.cy(.06, .08, '#ffffff', x, .82, z, {r2: .075}); K.sp(.075, PISTACHO, x, .89, z, {s: [1, .8, 1]}); K.cy(.006, .14, P.rosaFuerte, x + .03, .93, z, {rz: .3}) };
    if (v === 'entra') {
      await Promise.all([HOMBRE(M, {x: 5.4, y: 0, z: -.9, h: 1.6, ry: -Math.PI / 2, tramos: [[0, 'walk'], [d * .55, 'interact-right']], upd: (t, o) => { o.position.x = 5.4 - 3.6 * ease(u01(t, 0, d * .55)); o.rotation.y = -Math.PI / 2 - .9 * u01(t, d * .4, d * .55) }}),
        tu(M, {...m.detras, x: -.6, look: 'helado', tramos: [[0, 'idle'], [d * .6, 'interact-left']]})]);
      // el cucurucho de pistacho aparece en la mesada al final
      const cc = PR.cucurucho(K, {x: .3, y: .95, z: -1.0, gustos: [PISTACHO], s: 1.2}); M.foco.set(1, 1.2, -1);
      return {camara(t) { cc.visible = t > d * .7; cam(M, u01(t, 0, d), [4.8, 2.4, 6.5], [3.4, 2.0, 5.2], [2.4, 1.2, -1], [.6, 1.25, -1.1]) }} }
    copa(2.35, 1.05);
    const abierta = v === 'habla' || v === 'habla2' || v === 'sale';
    if (abierta) valija(K, {x: 2.55, y: .78, z: 1.3, ry: -.57, abierta: true});
    const sentado = v !== 'sale';
    await Promise.all([
      sentado ? HOMBRE(M, {x: 3.35, y: ySentado(.48), z: 1.2, h: 1.6, ry: -.85, tramos: [[0, v === 'habla' ? 'sit' : 'sit']]}).then(o => { cara(M, o, 'canchera'); return o })
              : HOMBRE(M, {x: 3.4, y: 0, z: 1.6, h: 1.6, ry: Math.PI / 2 + .3, tramos: [[0, 'walk']], upd: (t, o) => { o.position.x = 3.4 + .85 * t; o.position.z = 1.6 - .5 * t }}),
      v === 'habla2' ? tu(M, {x: 1.7, y: 0, z: 2.0, h: 1.5, ry: 2.0, look: 'helado', tramos: [[0, 'idle']]}).then(o => cara(M, o, 'preocupada'))
                                    : v === 'sale' ? tu(M, {x: 1.6, y: 0, z: 1.7, h: 1.5, ry: 1.9, look: 'helado', tramos: [[0, 'emote-no'], [1.2, 'idle']]}) : null]);
    if (v === 'habla') { M.foco.set(3.3, 1.25, 1.2); return {camara(t) { cam(M, u01(t, 0, d), [1.55, 1.45, 2.85], [1.75, 1.42, 2.55], [3.2, 1.05, 1.15], [3.25, 1.12, 1.15]) }} }
    if (v === 'habla2') { M.foco.set(3.3, 1.2, 1.2); return {camara(t) { cam(M, u01(t, 0, d), [.6, 1.85, 3.6], [.9, 1.75, 3.2], [3.2, 1.0, 1.1], [3.25, 1.05, 1.1]) }} }
    if (v === 'sale') { M.foco.set(2.5, 1, 1.2); return {camara(t) { cam(M, u01(t, 0, d), [6.2, 2.3, 6.2], [5.2, 2.0, 4.9], [3.2, 1.0, .8], [3.6, 1.0, .3]) }} }
    M.foco.set(2.6, 1, 1.2); return {camara(t) { cam(M, u01(t, 0, d), [1.0, 1.6, 4.4], [1.3, 1.4, 3.6], [2.9, 1.0, 1.1], [2.9, 1.0, 1.1]) }} },

  // la decisión: dos dioramas en pantalla partida. A (izq., frío): TÚ con la valija y la plata. B (der., verano): TÚ detrás del mostrador con conos.
  // p.lado: 'ambos' | 'a' | 'b' (empuje hacia ese lado)
  async n3_decision(M, p) { const d = D(p), K = kit(M); luz(M, 'manana', {radio: 10});
    M.skyU.a.value.set('#cfe4f5'); M.skyU.b.value.set('#fff3e3');
    // podios
    K.cy(2.3, .5, '#c9d6e6', -3, -.25, 0, {seg: 48}); K.cy(2.35, .06, '#eef3f8', -3, .03, 0, {seg: 48});
    K.cy(2.3, .5, '#f6d58e', 3, -.25, 0, {seg: 48}); K.cy(2.35, .06, '#fbe9bd', 3, .03, 0, {seg: 48});
    K.rb(.08, 3.4, .08, P.tinta, 0, 1.2, 0, {rad: .03}); // separador
    K.bx(7, 7, .1, '#9cc6ec', -3.5, 2.5, -3.2, {cast: false}); K.bx(7, 7, .1, '#ffd27a', 3.5, 2.5, -3.2, {cast: false}); K.rb(.16, 7, .2, '#ffffff', 0, 2.5, -3.1, {cast: false}); K.rb(1.2, .5, .9, '#f3e4d6', 3, .28, -1.0, {rad: .02});
    // A: fachada vendida, valija, fajos, nieve
    const fa = K.grupo(-3.4, 0, -1.1); K.rb(2.4, 2, .4, '#d9d3cc', 0, 1, 0, {parent: fa}); K.rb(2.5, .2, .5, '#9aa3b3', 0, 2.05, 0, {parent: fa}); K.rb(.8, 1.4, .05, '#8a5a44', .6, .76, .21, {parent: fa});
    cartelTexto(M, 'SOLD', {x: -.4, y: 1.25, z: .22, w: .9, h: .45, parent: fa});
    for (let i = 0; i < 5; i++) PR.pilaBilletes(K, {x: -2.0 + (i % 3) * .36, y: .06 + Math.floor(i / 3) * .07, z: .9 + Math.floor(i / 3) * .1, w: .32, d: .15, alto: .07, ry: .2});
    nieve(K, {centro: [-3, 2.5, 0], area: [4.2, 4, 3.5], n: 600, tam: .035, vel: .5});
    // B: mostrador con vitrina, conos, sol
    mostrador(K, {x: 3, z: -.2, w: 2.2, color: P.rosa}); vitrinaHelados(K, {x: 2.9, y: .95, z: -.15, w: 1.8});
    for (const [x, g] of [[3.8, [P.rosa, P.menta]], [3.95, [P.manteca]]]) PR.cucurucho(K, {x, y: .95, z: .15, gustos: g, s: 1.1});
    K.sp(.45, '#ffd66b', 4.6, 3.1, -1.4, {e: '#ffc94a', ei: 1.6, cast: false}); PR.lampColgante(K, {x: 3, y: 3.6, z: -.2, cable: .9, forma: 'globo', luz: 2});
    await Promise.all([tu(M, {x: -2.3, y: .06, z: .4, h: 1.5, ry: .35, look: {saco: P.azulOsc}, tramos: [[0, 'holding-right']]}).then(o => { enMano(M, o, g => valija(K, {parent: g, x: 0, y: -.1, z: .08, s: .35})); cara(M, o, 'preocupada') }),
      tu(M, {x: 3, y: .53, z: -1.0, h: 1.5, ry: 0, look: 'helado', tramos: [[0, 'emote-yes']]}).then(o => cara(M, o, 'feliz'))]);
    const lado = p.lado || 'ambos', obj = {ambos: [[0, 2.9, 11.2], [0, 2.6, 10.2], [0, 1.3, -.3]], a: [[-1.5, 2.6, 8.4], [-2.4, 2.2, 6.4], [-2.7, 1.1, 0]], b: [[1.5, 2.6, 8.4], [2.4, 2.2, 6.4], [2.9, 1.2, -.4]]}[lado];
    M.foco.set(...obj[2]); oscuro(M, 1, {lamparas: false, emis: 1, env: .4});
    return {camara(t) { cam(M, u01(t, 0, d), obj[0], obj[1], obj[2], obj[2]) }} },

  // "April: plus three thousand seventy-six. The sun is back.": calle de mañana, sin nieve, clientes que vuelven; TÚ en la puerta
  async n3_abril_sol(M, p) { const d = D(p);
    await calleN3(M, {clima: 'abril', gente: true}); luz(M, 'manana', {radio: 20});
    await Promise.all([tu(M, {x: 3.0, y: .15, z: .35, h: 1.55, ry: -.3, look: 'helado', tramos: [[0, 'emote-yes']]}).then(o => cara(M, o, 'feliz')),
      extra(M, 'mini_female_f', {x: -1, y: .15, z: 1.4, h: 1.5, ry: Math.PI / 2, tramos: [[0, 'walk'], [d * .7, 'idle']], upd: (t, o) => { o.position.x = -1 + 2.6 * ease(u01(t, 0, d * .75)) }})]);
    M.foco.set(2, 1.4, .6);
    return {camara(t) { cam(M, u01(t, 0, d), [3.9, 1.45, 8.8], [3.3, 1.8, 6.6], [1.9, 1.4, .6], [2.3, 1.45, .5]) }} },

  // ===== YEAR ONE · P&L =====
  // órbita lenta sobre la heladería mientras el HUD muestra el año. p.vista: 'orbita' | 'interior' (órbita del interior de verano) | 'barrio' (grúa sobre el barrio)
  async n3_pyl(M, p) { const d = D(p), v = p.vista || 'orbita';
    if (v === 'interior') { const {marcas: m} = await setHeladeria(M, {estacion: 'verano', techo: false}); luz(M, 'interior', {radio: 10});
      await Promise.all([tu(M, {...m.detras, look: 'helado', tramos: [[0, 'idle']]}), DANI(M, {...m.detras, x: .4, tramos: [[0, 'interact-right']]}),
        extra(M, 'mini_female_c', {...m.cliente, x: .2, tramos: [[0, 'interact-left']]})]);
      M.foco.set(-1, .8, -1); return {camara(t) { const a = .7 - t / d * .5; M.cam.position.set(-1 + Math.sin(a) * 12, 10, -1 + Math.cos(a) * 12); M.cam.lookAt(-1, .4, -1) }} }
    await calleN3(M, {clima: 'verano', gente: true}); luz(M, v === 'barrio' ? 'atardecer' : 'mediodia', {radio: 22});
    await tu(M, {x: 3.1, y: .15, z: .6, h: 1.55, ry: .1, look: 'helado', tramos: [[0, 'idle']]});
    M.foco.set(0, 2, 0);
    if (v === 'barrio') return {camara(t) { cam(M, u01(t, 0, d), [2, 5, 16], [-6, 22, 34], [0, 2, 0], [0, 0, -4]) }};
    return {camara(t) { const a = .25 - t / d * .6; M.cam.position.set(Math.sin(a) * 19, 9, 2 + Math.cos(a) * 19); M.cam.lookAt(0, 2, 0) }} },

  // TÚ y Dani detrás del mostrador en verano (para "$10.03/h vs $15/h")
  async n3_tu_y_dani(M, p) { const d = D(p);
    await setHeladeria(M, {estacion: 'verano'}); luz(M, 'interior', {radio: 10});
    await Promise.all([tu(M, {x: -.3, y: .2, z: -2.2, ry: .15, look: 'helado', tramos: [[0, 'idle']]}).then(o => cara(M, o, 'cansada')),
      DANI(M, {x: 1.6, y: .2, z: -2.2, ry: -.15, tramos: [[0, 'emote-yes']]}).then(o => cara(M, o, 'feliz'))]);
    M.foco.set(.65, 1.4, -2.2);
    return {camara(t) { cam(M, u01(t, 0, d), [.65, 1.8, 2.8], [.65, 1.75, 1.8], [.65, 1.3, -2.2], [.65, 1.3, -2.2]) }} },

  // ===== CLOSE =====
  // primer día de mayo: TÚ da vuelta el cartel, la fila vuelve; atardecer cálido. p.vista: 'cartel' | 'fila' | 'alta' ; p.flash: true = recuerdo de julio (mediodía, fila más larga)
  async n3_mayo_fila_vuelve(M, p) { const d = D(p), K = kit(M), v = p.vista || 'cartel', fl = !!p.flash;
    const ctx = await calleN3(M, {clima: fl ? 'verano' : 'mayo'}); luz(M, fl ? 'mediodia' : 'atardecer', {radio: 22});
    // cartel OPEN/CLOSED en la puerta (gira)
    const piv = K.grupo(ctx.G.position.x + ctx.ancho * .32, 1.75, ctx.G.position.z + ctx.zf + .2);
    cartelTexto(M, 'OPEN', {w: .62, h: .3, z: .012, col: P.verde, parent: piv, brillo: .35}); const cl = cartelTexto(M, 'CLOSED', {w: .62, h: .3, z: -.012, col: P.rojo, parent: piv, brillo: .35}); cl.rotation.y = Math.PI;
    const mods = ELENCO.clientes.concat(['mini_male_b', 'mini_female_c']); const n = fl ? 8 : 6;
    const fila = []; for (let i = 0; i < n; i++) { const x = 1.9 - i * 1.0, z = .85 + (i % 2) * .35; fila.push(extra(M, mods[i % mods.length], {x, y: .15, z, h: 1.45 + (i % 3) * .05, ry: Math.PI / 2 + (i % 3 - 1) * .2, tramos: [[0, i % 3 === 0 ? 'interact-left' : 'idle']]})) }
    fila.push(tu(M, {x: 3.95, y: .15, z: .45, h: 1.55, ry: -.4, look: 'helado', tramos: [[0, 'interact-left'], [d * .45, 'emote-yes']]}).then(o => cara(M, o, 'feliz')));
    await Promise.all(fila);
    const gira = t => { piv.rotation.y = Math.PI * (1 - ease(u01(t, d * .15, d * .4))) };
    M.foco.set(1, 1.4, .8);
    if (v === 'fila') return {camara(t) { gira(1e3); cam(M, u01(t, 0, d), [-3.8, 1.25, 7.0], [-2.6, 1.35, 5.6], [-.5, 1.2, .9], [.6, 1.25, .8]) }};
    if (v === 'alta') return {camara(t) { gira(1e3); cam(M, u01(t, 0, d), [-1, 3, 12], [-3, 10, 20], [0, 2, 0], [0, 2.4, 0]) }};
    return {camara(t) { gira(t); cam(M, u01(t, 0, d), [4.6, 1.55, 8.2], [4.2, 1.65, 6.5], [2.9, 1.5, .2], [2.6, 1.45, .5]) }} },

  // avance del próximo episodio: un food truck cruza la calle, grúa hacia arriba
  async n3_food_truck_teaser(M, p) { const d = D(p), K = kit(M);
    await calle(M, {autos: false}); local(M, {cartel: carteles.cucurucho, interior: interiores.heladeria}); luz(M, 'atardecer', {radio: 24});
    const ft = foodTruck(K, {x: -14, z: 8.2, color: P.menta, toldo: P.rosaFuerte, icono: 'hotdog'});
    const x0 = -14, x1 = 8; M.foco.set(0, 1.5, 8);
    return {camara(t) { const u = u01(t, 0, d); ft.g.position.x = lerp(x0, x1, u);
      cam(M, u, [-6, 1.4, 17], [-2, 9, 24], [ft.g.position.x + 1.5, 1.6, 8.2], [ft.g.position.x, 1.2, 7.5]) }} },
};

// EP03 (laundromat, Columbus) · secciones 7–10: HIDDEN COST #3 PASSIVE, THE DECISION, YEAR ONE P&L, CLOSE. Tomas e3c_*.
// Cada toma: async (M, p) => ({camara(t)}); p.dur = duración en el video; p trae los parámetros del plan (guiones/gen/ep03_plan_n3.py).
// p.ev = segundos (desde el inicio de la toma) en que pasa el evento físico sincronizado con la voz. Deterministas (rnd con semilla).
import {kit, P, rnd, extra, vestir, enMano, ease, lerp, u01, D, cam, TU, FRANK, DENISE, MARCUS, cara} from './ep03_comun.js';
import {setLaundromat, fachadaLaundromat, trapeador, baldeTrapeador, llaveInglesa, llaveroGigante, cartelPisoMojado, bolsaWDF, mesaDoblar, lavarropasFrontal, texCartel, cargarFuentes, LAV} from '../lib/sets_lavanderia.js';
import {setGimnasio} from '../lib/sets_servicios.js';
import {luz} from '../lib/luces.js';
import {vapor, lluvia} from '../lib/particulas.js';
import * as PR from '../lib/props.js';

// ---------- ayudas ----------
const conCara = async (pr, M, expr) => { const o = await pr; if (expr) cara(M, o, expr); return o };   // la clienta mini_female_f ya viene con cara (ep03_comun)
const YO = (M, o, expr = 'cansada') => conCara(TU(M, o), M, expr);
// recorrido de cámara a → b mirando ma → mb; f(t, d) = animación extra por cuadro
const plano = (M, p, a, b, ma, mb = ma, f = null) => { M.foco.set(...mb); const d = D(p); return {camara(t) { f?.(t, d); cam(M, u01(t, 0, d), a, b, ma, mb) }} };
// saca del set lo que tapa la cámara (carros, canastos, mesas), por posición
const quitar = (h, ...pts) => { for (const [x, z] of pts) for (const c of h.root.children) if (Math.hypot(c.position.x - x, c.position.z - z) < .08) c.visible = false };
const DELANTE = [[4.95, 1.3], [3.45, 2.25], [4.95, 2.4]];                                     // carro, canasto y tacho frente al mostrador
const MESAS = [[-2.1, 3.7], [-3.75, 3.65], [-5.4, 3.7], [-5.9, 2.78]];                        // mesas de doblar, canasto y silla
const relleno = (M, x, y, z, int = 5, alcance = 6, color = '#ffe9cf') => { const l = new M.THREE.PointLight(color, int, alcance, 1.3); l.position.set(x, y, z); M.S.add(l); return l };
const JORDAN = (M, o = {}) => extra(M, 'mini_male_b', {look: {delantal: LAV.azul, gorro: 'visera', gorroColor: LAV.amarillo}, ...o});   // part-time de noche: siempre delantal azul y visera amarilla
const ABRIGO = {buzo: '#8a5a3c'};
const trapo = K => g => { const t = trapeador(K, {parent: g}); t.scale.setScalar(.42); t.position.set(0, -.3, .1); t.rotation.x = -.25 };
// acuesta un personaje boca arriba con la cabeza hacia +x
function acostar(M, o, x, y, z) { const V = M.THREE.Vector3; o.quaternion.setFromRotationMatrix(new M.THREE.Matrix4().makeBasis(new V(0, 0, 1), new V(1, 0, 0), new V(0, 1, 0))); o.position.set(x, y, z); return o }
// fondo de estudio: piso y pared de un color
function estudio(M, {piso = '#f3e7d3', pared = '#bfe0f2', preset = 'manana', radio = 9, zp = -4} = {}) { const K = kit(M); luz(M, preset, {radio, brillo: .55});
  K.bx(60, .2, 60, piso, 0, -.1, 0, {cast: false}); K.bx(60, 20, .2, pared, 0, 10, zp, {cast: false}); K.rb(60, .3, .12, '#ffffff', 0, .15, zp + .17, {cast: false}); return K }
// cartelito de texto con borde (Fredoka del canal; antes hay que esperar cargarFuentes o el set)
const pastilla = (M, txt, {w = 1.6, h = .5, x = 0, y = 0, z = 0, col = '#e4513f', parent, ry, rx} = {}) => { const K = kit(M); return K.panel(w, h, texCartel(K, [{t: txt, col}], {w: Math.round(w * 420), h: Math.round(h * 420), fondo: '#fff8ec', borde: [col, 14]}), x, y, z, {parent, ry, rx, alpha: true, ei: .3}) };
const SILLAS = [[.8, 3.55], [1.45, 3.55], [2.1, 3.55], [2.75, 3.55]];
const TARIMA = .34;   // detrás del mostrador y de las mesas altas los personajes van subidos a una tarima: si no, se tapa la cara
const autos = M => Promise.all([M.put('sedan', {x: -9.4, y: -.15, z: 6.0, h: 1.45, ry: Math.PI, tint: '#ffd6e0'}), M.put('van', {x: 9.4, y: -.15, z: 6.0, h: 1.7, ry: Math.PI})]);
// pila de sábanas dobladas de n capas; g.userData.ver(k) muestra las primeras k
const pilaRopa = (K, n, o = {}) => { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {parent: o.parent, ry: o.ry}), C = [P.cielo, P.rosa, P.manteca, '#ffffff', P.menta, P.lila], r = rnd(o.seed ?? 4), hs = [];
  for (let i = 0; i < n; i++) hs.push(K.rb(.4, .05, .3, C[(i + (o.seed ?? 0)) % 6], (r() - .5) * .03, .027 + i * .054, (r() - .5) * .03, {parent: g, rad: .02, ry: (r() - .5) * .12})); g.userData = {hs, ver(k) { hs.forEach((h, i) => h.visible = i < k) }}; return g };
const ALTO = 2.7;   // alto de la torre de billetes completa (e3c_torre)

export const TOMAS = {
  // ===== 7 · HIDDEN COST #3: PASSIVE =====
  // el local de noche. p.vista: 'vacio' | 'trapea' (TÚ trapeando) | 'cara' | 'echa' (un tipo dormido sobre la mesa de doblar) | 'reloj' (el reloj corre mientras trapeás) | 'final' (un tambor gira → TÚ dormida) | 'final2' (se aleja)
  async e3c_noche(M, p) { const K = kit(M), v = p.vista || 'trapea', final = v.startsWith('final');
    const h = await setLaundromat(M, {noche: true, luces: final ? [8] : v === 'echa' ? [8, 9] : v === 'reloj' ? [3, 11] : [10, 11, 9], vacio: true, girando: final ? [21] : [24], reloj: final ? [0, 0] : [10, 5], bolsas: 12, trastienda: false});
    if (v === 'vacio') return plano(M, p, [2.2, 2.7, 11.5], [.8, 2.3, 9.5], [-1.4, 1.1, -1]);
    if (final) { await YO(M, {...h.marcas.dormido, tramos: [[0, 'sit']]}); relleno(M, -5.2, 1.9, 6.0, 5, 5);
      if (v === 'final2') return plano(M, p, [-4.4, 1.55, 7.4], [-3.6, 2.2, 10.2], [-5.7, .95, 2.9], [-4.6, 1.1, 2]);
      const w = h.posLavarropas(21); // arranca pegada al tambor y sale por arriba de las mesas (la ropa doblada llega a 1,1)
      const d = D(p); M.foco.set(-4.9, .95, 2.4); return {camara(t) { const u = u01(t, 0, d); cam(M, u, [w.x + .3, .8, w.z + 1.9], [-3.2, 1.7, 8.4], [w.x, .62, w.z], [-4.9, .95, 2.4]); M.cam.position.y += 1.1 * Math.sin(Math.PI * ease(u)); const e = ease(u); M.cam.lookAt(lerp(w.x, -4.9, e), lerp(.62, .95, e), lerp(w.z, 2.4, e)) }} }
    if (v === 'echa') { quitar(h, ...MESAS); PR.mesa(K, {x: -5.4, z: 3.7, w: 2.6, d: 1.0, h: .8, color: P.blanco}); const o = await extra(M, 'mini_male_f', {x: -5.4, y: 0, z: 3.7, tramos: [[0, 'static']]}); acostar(M, o, -6.2, 1.1, 3.72); const y0 = o.position.y;
      await YO(M, {x: -3.75, y: 0, z: 3.5, ry: -.75, tramos: [[0, 'idle'], [.5, 'attack-melee-right']]}, 'preocupada'); relleno(M, -4.6, 2.2, 6.4, 5, 6);
      return plano(M, p, [-5.6, 2.5, 8.6], [-5.3, 2.3, 7.7], [-5.0, .95, 3.6], [-4.9, .98, 3.6], t => o.position.y = y0 + .012 * Math.sin(t * 1.8)) }
    quitar(h, ...DELANTE); const x = v === 'reloj' ? 6.3 : 4.0, z = v === 'reloj' ? -3.7 : 1.7;
    const yo = await YO(M, {x, y: 0, z, ry: .3, tramos: [[0, 'interact-right']]}); enMano(M, yo, trapo(K)); baldeTrapeador(K, {x: x - 1.0, z: z + .1, ry: .3}); if (v !== 'reloj') cartelPisoMojado(K, {x: x + 1.05, z: z - .1, ry: -.3});
    K.tick(t => { yo.position.x = x + .16 * Math.sin(t * 1.5) }); relleno(M, x + .6, 2.0, z + 2.6, 5, 6);
    if (v === 'reloj') return plano(M, p, [6.0, 2.5, -1.2], [5.95, 2.1, 1.6], [6.0, 2.7, -5.8], [6.2, 1.55, -4.6], (t, d) => { const m = u01(t, 0, d) * 60 * 14; h.reloj.poner(8 + Math.floor(m / 60), m % 60) });
    if (v === 'cara') return plano(M, p, [4.7, 1.25, 5.2], [4.4, 1.2, 4.6], [4.0, .9, 1.7]);
    return plano(M, p, [6.0, 1.6, 6.8], [4.9, 1.4, 5.7], [3.9, .85, 1.7]) },

  // la semana del local en cubos: 7 días × 16 horas = 112. Denise 40 (azul), 72 sin cubrir (naranja). p.modo: 'denise' | 'tu48' (solo 48 naranjas, con TÚ) ; p.ev1 / p.ev2 = segundos en que se pintan ; p.cerca
  async e3c_semana(M, p) { const K = estudio(M, {pared: '#2f3a5e', piso: '#55618c'}); await cargarFuentes(); const modo = p.modo || 'denise', ev1 = p.ev1 ?? 0, ev2 = p.ev2 ?? 99;
    K.rb(5.4, 2.72, .12, '#fff8ec', -.55, 1.62, -.4, {rad: .06});
    ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'].forEach((n, j) => K.panel(.44, .2, texCartel(K, [{t: n, col: P.tinta}], {w: 260, h: 120, fondo: '#fff8ec', radio: 0}), -2.95, 2.54 - j * .31, -.315, {ei: .3}));
    ['6 AM', 'NOON', '6 PM', '10 PM'].forEach((n, k) => K.panel(.5, .16, texCartel(K, [{t: n, col: '#7a6a5c'}], {w: 300, h: 100, fondo: '#fff8ec', radio: 0}), -2.42 + [0, 6, 12, 14.8][k] * .285, 2.83, -.315, {ei: .3}));
    const cs = []; for (let j = 0; j < 7; j++) for (let i = 0; i < 16; i++) { const den = j < 5 && i >= 2 && i < 10, c = den ? '#2f6fd0' : '#ffb21a', g = K.grupo(-2.42 + i * .285, 2.54 - j * .31, -.22);
      cs.push({g, den, i, j, A: K.rb(.23, .25, .2, '#e2dccf', 0, 0, 0, {parent: g, rad: .04}), B: K.rb(.23, .25, .2, c, 0, 0, 0, {parent: g, rad: .04, e: c, ei: .15})}) }
    // orden de pintado: primero las noches y el domingo; en 'tu48' se pintan solo 48 de las 72
    const pri = c => (c.i >= 10 || c.j === 6) ? 0 : 1, libres = cs.filter(c => !c.den).sort((a, b) => pri(a) - pri(b) || b.i - a.i || a.j - b.j);
    libres.forEach((c, k) => { c.k = k; c.on = modo !== 'tu48' || k < 48 }); cs.filter(c => c.den).forEach((c, k) => { c.k = k; c.on = true });
    if (modo === 'denise') await conCara(DENISE(M, {x: 3.05, y: 0, z: .6, ry: -.25, tramos: [[0, 'idle'], [Math.max(.01, ev1 - .2), 'emote-yes']]}), M, 'feliz');
    else await YO(M, {x: 3.05, y: 0, z: .6, ry: -.25, tramos: [[0, 'idle']]}, 'cansada');
    const f = t => { for (const c of cs) { const t0 = c.den ? ev1 + c.k * .0175 : ev2 + c.k * .0125, on = c.on && t >= t0, u = u01(t, t0, t0 + .3); c.B.visible = on; c.A.visible = !on; c.g.scale.setScalar(on ? 1 + .35 * Math.sin(u * Math.PI) : 1) } };
    return p.cerca ? plano(M, p, [.9, 1.9, 8.8], [.3, 1.8, 8.1], [.35, 1.42, 0], [.35, 1.42, 0], f) : plano(M, p, [-1.2, 1.9, 9.0], [.1, 1.8, 8.5], [.2, 1.45, 0], [.35, 1.4, 0], f) },

  // EVENTO #3: la valla "PASSIVE INCOME" se cae y atrás estás vos con el trapeador. p.vista: 'cae' (en p.ev) | 'piso' (la valla tirada, vos trapeándole encima)
  async e3c_poster(M, p) { const K = kit(M), piso = p.vista === 'piso', ev = p.ev ?? .7; await cargarFuentes(); await fachadaLaundromat(M, {hora: 'noche', autos: false});
    const piv = K.grupo(0, piso ? .14 : .02, piso ? 9.0 : 5.2), W = 4.6, H = 2.6; K.rb(W + .2, H + .2, .1, '#ffffff', 0, H / 2 + .1, 0, {parent: piv, rad: .04});
    const tx = K.tex(1150, 650, (c, w, hh) => { const g = c.createLinearGradient(0, 0, 0, hh); g.addColorStop(0, '#4fc3e8'); g.addColorStop(.62, '#bdeef5'); g.addColorStop(.63, '#ffe1a0'); g.addColorStop(1, '#ffc76b'); c.fillStyle = g; c.fillRect(0, 0, w, hh);
      c.fillStyle = '#ffd23c'; c.beginPath(); c.arc(1010, 110, 70, 0, 7); c.fill(); c.lineCap = 'round';
      for (const [x, s] of [[190, 1], [850, -1]]) { c.strokeStyle = '#8a5a33'; c.lineWidth = 26; c.beginPath(); c.moveTo(x, 610); c.quadraticCurveTo(x + 30 * s, 500, x - 10 * s, 390); c.stroke(); c.fillStyle = '#2fae74'; for (let i = 0; i < 6; i++) { c.save(); c.translate(x - 10 * s, 390); c.rotate(i * 1.05); c.beginPath(); c.ellipse(60, 0, 65, 18, 0, 0, 7); c.fill(); c.restore() } }
      c.strokeStyle = '#ffffff'; c.lineWidth = 10; c.fillStyle = '#ff7f95'; c.beginPath(); c.moveTo(205, 470); c.quadraticCurveTo(510, 660, 835, 470); c.quadraticCurveTo(510, 590, 205, 470); c.fill(); c.stroke();
      c.textAlign = 'center'; c.lineJoin = 'round'; c.strokeStyle = '#1b3a63'; c.lineWidth = 26; c.fillStyle = '#ffffff'; c.font = '700 124px Fredoka, Arial'; c.strokeText('PASSIVE INCOME', w / 2, 185, 1060); c.fillText('PASSIVE INCOME', w / 2, 185, 1060);
      c.font = '700 60px Fredoka, Arial'; c.lineWidth = 16; c.strokeText('BUY A LAUNDROMAT', w / 2, 275); c.fillStyle = '#ffe27a'; c.fillText('BUY A LAUNDROMAT', w / 2, 275) }, 'e3c_valla');
    K.panel(W, H, tx, 0, H / 2 + .1, .075, {parent: piv, ei: .55}); for (const s of [-1, 1]) K.rb(.12, 2.2, .12, P.grisOsc, s * 1.7, 1.1, -.13, {parent: piv, rad: .02});
    const yo = await YO(M, {x: 0, y: -.15, z: piso ? 5.6 : 4.3, ry: .15, tramos: [[0, piso ? 'interact-right' : 'idle']]}, 'cansada'); enMano(M, yo, trapo(K));
    relleno(M, .8, 3, 8.2, 14, 9); relleno(M, -2, 2.6, 6.6, 6, 7, '#bcd4ff');
    const r = rnd(8), polvo = []; for (let i = 0; i < 16; i++) polvo.push({m: K.sp(.16 + r() * .14, K.mat('#d8d3cc', {op: .55, r: 1}), 0, 0, 0, {cast: false, seg: 12}), a: r() * 6.28, d: 1.2 + r() * 1.8});
    const f = t => { const u = piso ? 1 : u01(t, ev - .28, ev + .22); piv.rotation.x = piso ? -Math.PI / 2 : (Math.PI / 2 - .015) * u * u - .07 * Math.sin(u01(t, ev + .22, ev + .6) * Math.PI);
      for (const q of polvo) { const w = piso ? 1 : u01(t, ev + .2, ev + 1.3); q.m.visible = w > 0 && w < 1; q.m.position.set(Math.cos(q.a) * (1.6 + q.d * w), .1 + .7 * w, 6.4 + Math.sin(q.a) * (1.2 + q.d * w * .6)); q.m.scale.setScalar(1.3 * (1 - w) + .1) } };
    return piso ? plano(M, p, [1.4, 4.4, 13.6], [.5, 3.9, 12.8], [0, .4, 6.6], [0, .5, 6.5], f) : plano(M, p, [.7, 1.8, 13.4], [.3, 1.65, 11.6], [0, 1.25, 5], [0, .95, 4.6], f) },

  // domingo a la noche. p.vista: 'piso' (TÚ en el piso con la llave inglesa) | 'celular' (el teléfono en altavoz, FRANK) | 'frank' (Frank en su sillón, se ríe) | 'antes' (así era: Frank arreglando un domingo)
  async e3c_domingo(M, p) { const K = kit(M), v = p.vista || 'piso'; await cargarFuentes();
    if (v === 'frank') { luz(M, 'interiorNoche', {radio: 6}); K.bx(12, .2, 10, '#b98a5e', 0, -.1, 0, {cast: false}); K.bx(12, 5, .2, '#5b7a8f', 0, 2.5, -1.5, {cast: false}); K.rb(12, .25, .06, '#ffffff', 0, .125, -1.36, {cast: false});
      PR.alfombra(K, {x: 0, z: .4, w: 3.4, d: 2.2}); PR.sillon(K, {x: 0, z: -.3, w: 1.7, color: '#b5523b'}); PR.lampPie(K, {x: 1.5, z: -.6}); PR.cuadro(K, {x: -1.25, y: 2.0, z: -1.37}); PR.planta(K, {x: -1.7, z: -.7, h: 1});
      const f = await conCara(FRANK(M, {x: 0, y: .3, z: .02, ry: .1, tramos: [[0, 'sit']]}), M, 'feliz'), y = f.position.y; enMano(M, f, g => { const c = PR.celular(K, {parent: g}); c.scale.setScalar(.9); c.position.set(0, 0, .06) });
      relleno(M, 1.2, 1.9, 1.6, 9, 7, '#ffcf8f'); return plano(M, p, [.9, 1.35, 4.9], [.5, 1.3, 4.1], [0, .95, 0], [0, .98, 0], t => { f.position.y = y + .025 * Math.sin(t * 5) ** 2; f.rotation.z = .03 * Math.sin(t * 2.6) }) }
    const h = await setLaundromat(M, {noche: true, luces: [8, 9], vacio: true, girando: v === 'antes' ? [18, 24] : [24], reloj: v === 'antes' ? [8, 30] : [9, 40], abiertas: [20], trastienda: false});
    quitar(h, ...MESAS); const q = h.posLavarropas(20), m = {x: q.x + .15, y: 0, z: q.z + 1.05};
    const caja = K.grupo(q.x + 1.15, 0, q.z + .75, {ry: -.3}); K.rb(.55, .26, .28, P.rojo, 0, .13, 0, {parent: caja, rad: .03}); K.to(.1, .015, P.tinta, 0, .28, 0, {parent: caja, arc: Math.PI});
    const mano = g => { const l = llaveInglesa(K, {parent: g, tam: .9}); l.position.set(0, -.12, .1) }; relleno(M, q.x + 1, 1.9, q.z + 3.2, 7, 6);
    if (v === 'antes') { const f = await conCara(FRANK(M, {...m, ry: .35, tramos: [[0, 'crouch']]}), M, 'feliz'); enMano(M, f, mano); return plano(M, p, [q.x + 1.7, 1.35, q.z + 4.6], [q.x + 1.2, 1.2, q.z + 3.9], [q.x + .3, .68, q.z + .8]) }
    const tel = K.grupo(q.x - .65, 0, q.z + 1.75, {ry: .25}); K.rb(.34, .025, .62, P.negro, 0, .013, 0, {parent: tel, rad: .012});
    K.panel(.3, .56, K.tex(300, 560, c => { c.fillStyle = '#16324f'; c.fillRect(0, 0, 300, 560); c.fillStyle = '#8a92a3'; c.beginPath(); c.arc(150, 170, 74, 0, 7); c.fill(); c.fillStyle = '#f3c9a0'; c.beginPath(); c.arc(150, 185, 48, 0, 7); c.fill(); c.fillStyle = '#5f7fb5'; c.fillRect(92, 120, 116, 34);
      c.textAlign = 'center'; c.fillStyle = '#ffffff'; c.font = '700 58px Fredoka, Arial'; c.fillText('FRANK', 150, 320); c.font = '600 34px Fredoka, Arial'; c.fillStyle = '#9fe0b8'; c.fillText('SPEAKER', 150, 368); c.fillStyle = '#e4513f'; c.beginPath(); c.arc(150, 466, 46, 0, 7); c.fill() }, 'e3c_tel'), 0, .046, 0, {parent: tel, rx: -Math.PI / 2, ei: .9});
    relleno(M, tel.position.x, .5, tel.position.z, 1.2, 2, '#7fc4ff');
    const ondas = [0, 1, 2].map(() => K.to(.3, .012, K.mat('#9fd3ff', {e: '#9fd3ff', ei: 1, op: .7}), tel.position.x, .05, tel.position.z, {rx: Math.PI / 2, cast: false}));
    const yo = await YO(M, {...m, ry: .1, tramos: [[0, 'crouch']]}, v === 'celular' ? 'preocupada' : 'cansada'); enMano(M, yo, mano);
    const f = t => ondas.forEach((o, i) => { const u = (t * .55 + i / 3) % 1; o.scale.setScalar(.75 + u * 1.3); o.position.y = .07 + .28 * u; o.visible = u < .93 });
    if (v === 'celular') return plano(M, p, [q.x - .95, 1.25, q.z + 3.7], [q.x - .85, 1.05, q.z + 3.3], [q.x - .3, .4, q.z + 1.45], [q.x - .22, .46, q.z + 1.4], f);
    return plano(M, p, [q.x + 2.2, 1.7, q.z + 5.6], [q.x + 1.3, 1.35, q.z + 4.5], [q.x + .1, .6, q.z + .9], [q.x + .05, .62, q.z + .9], f) },

  // octubre: DENISE te sienta a hablar. p.vista: 'sienta' (las dos en las sillas, ella con abrigo) | 'habla' (primer plano) | 'habla2' (más cerca, dice que no) | 'tu' (escuchás)
  async e3c_denise(M, p) { const K = kit(M), v = p.vista || 'sienta'; const h = await setLaundromat(M, {hora: 'tarde', vacio: true, girando: [17, 19, 21, 24, 26, 28], reloj: [5, 40], bolsas: 3, trastienda: false});
    if (v === 'sienta') { const de = await conCara(DENISE(M, {...h.marcas.silla3, ry: -.35, tramos: [[0, 'sit']]}), M, 'preocupada'); vestir(M, de, ABRIGO); await YO(M, {...h.marcas.silla1, ry: .35, tramos: [[0, 'sit']]}, 'preocupada');
      return plano(M, p, [2.6, 1.7, 9.2], [1.9, 1.45, 7.9], [1.45, .8, 3.6]) }
    if (v === 'tu') { await YO(M, {...h.marcas.silla1, ry: .4, tramos: [[0, 'sit']]}, 'preocupada'); return plano(M, p, [1.9, 1.35, 6.7], [1.7, 1.28, 6.2], [.8, .92, 3.6]) }
    const de = await conCara(DENISE(M, {x: 1.5, y: 0, z: 5.0, ry: -.15, tramos: v === 'habla2' ? [[0, 'emote-no']] : [[0, 'interact-left'], [1.4, 'idle'], [1.9, 'interact-right']]}), M, 'preocupada'); vestir(M, de, ABRIGO);
    enMano(M, de, g => { const l = llaveroGigante(K, {parent: g, tam: .32}); l.position.set(0, -.12, .06) });
    return v === 'habla2' ? plano(M, p, [.8, 1.25, 7.9], [.95, 1.22, 7.4], [1.5, .92, 5.0]) : plano(M, p, [1.2, 1.4, 8.8], [1.25, 1.3, 8.1], [1.5, .85, 5.0]) },

  // JORDAN, el part-time de noche. p.vista: 'llega' (TÚ y él junto al mostrador) | 'cartel' (sube al cartel WASH · DRY · FOLD $2.00/lb) | 'dobla' (dobla y la pila crece)
  async e3c_jordan(M, p) { const K = kit(M), v = p.vista || 'llega'; const h = await setLaundromat(M, {hora: v === 'dobla' ? 'noche' : 'tarde', vacio: true, girando: [17, 19, 21, 24, 26, 28, 30], reloj: [6, 10], bolsas: v === 'dobla' ? 8 : 4, trastienda: false}); quitar(h, ...DELANTE);
    if (v === 'dobla') { await conCara(JORDAN(M, {x: -2.3, y: TARIMA, z: 2.8, ry: 0, tramos: [[0, 'interact-right']]}), M, 'feliz'); quitar(h, [-3.75, 3.65]); const a = pilaRopa(K, 16, {x: -1.35, y: .93, z: 4.0, seed: 3}), b = pilaRopa(K, 12, {x: -3.05, y: .93, z: 4.0, seed: 1}); relleno(M, -1.6, 2.4, 6.2, 3, 6);
      return plano(M, p, [-.6, 1.75, 7.4], [-1.1, 1.6, 6.7], [-2.2, 1.05, 3.2], [-2.2, 1.05, 3.2], (t, d) => { a.userData.ver(3 + Math.floor(u01(t, 0, d) * 13.9)); b.userData.ver(2 + Math.floor(u01(t, .3, d) * 7)) }) }
    if (v === 'cartel') { await conCara(JORDAN(M, {x: 7.95, y: TARIMA, z: -.95, ry: -Math.PI / 2, tramos: [[0, 'emote-yes']]}), M, 'feliz'); return plano(M, p, [3.4, 1.7, -.1], [4.0, 2.0, -.25], [8.2, 1.4, -.5], [8.6, 1.68, -.45]) }
    await conCara(JORDAN(M, {x: 6.0, y: 0, z: .1, ry: -.35, tramos: [[0, 'emote-yes'], [1.6, 'idle']]}), M, 'feliz'); await YO(M, {x: 4.7, y: 0, z: 1.6, ry: .55, tramos: [[0, 'interact-left'], [1.2, 'idle']]}, 'feliz');
    return plano(M, p, [3.9, 1.7, 7.2], [4.3, 1.55, 6.2], [5.4, .95, .8]) },

  // una libra de ropa = $2.00. p.vista: 'balanza' (la libra cae en la balanza) | 'corte' (barra de billetes en proporción exacta: en p.ev se separan $0.67 de sueldo y jabón y quedan $1.33)
  async e3c_libra(M, p) { const K = estudio(M, {pared: '#4f7fc4', piso: '#f0c56a', radio: 6}), v = p.vista || 'corte', ev = p.ev ?? D(p) * .5; await cargarFuentes();
    if (v === 'balanza') { K.rb(1.5, .16, 1.1, P.acero, 0, .08, 0, {rad: .05, m: .4}); K.rb(1.3, .04, .8, '#e9edf2', 0, .2, -.08, {rad: .015, m: .5, r: .3}); K.rb(.7, .26, .12, '#1c2230', 0, .2, .56, {rad: .03, rx: -.3}); K.panel(.6, .19, texCartel(K, [{t: '1.0 lb', col: '#7dffb0'}], {w: 480, h: 150, fondo: '#0f1a22'}), 0, .23, .64, {rx: -.3, ei: .9});
      const g = pilaRopa(K, 5, {x: 0, y: .23, z: -.1}); g.scale.set(1.9, 1.9, 1.7); pastilla(M, '$2.00 / lb', {w: 1.3, h: .44, x: 1.45, y: .75, z: -.2, ry: -.25, col: LAV.azulOsc}); K.cy(.03, .55, P.tinta, 1.45, .27, -.24);
      return plano(M, p, [-1.3, 1.5, 4.4], [-.5, 1.35, 3.9], [.35, .45, 0], [.45, .5, 0], t => { g.position.y = .23 + .9 * (1 - ease(u01(t, .1, .55))) }) }
    const L = 3.0, fr = 1.33 / 2, A = K.grupo(0, 0, 0), B = K.grupo(0, 0, 0), bil = (par, x0, w) => { const n = Math.max(1, Math.round(w / .5)); for (let k = 0; k < 5; k++) for (let i = 0; i < n; i++) PR.pilaBilletes(K, {parent: par, x: x0 + (i + .5) * w / n, y: k * .1, z: 0, w: w / n - .004, d: .62, alto: .098, valor: '1', banda: false}) };
    bil(A, -L / 2, L * fr); bil(B, -L / 2 + L * fr, L * (1 - fr));
    const ca = pastilla(M, 'YOU KEEP $1.33', {w: 1.5, h: .34, x: -L / 2 + L * fr / 2, y: .9, z: 0, col: '#2fae74', parent: A}), cb = pastilla(M, 'WAGE + SOAP $0.67', {w: 1.3, h: .34, x: -L / 2 + L * (1 + fr) / 2, y: .9, z: 0, parent: B}), c0 = pastilla(M, '1 lb = $2.00', {w: 1.5, h: .4, x: 0, y: 1.0, z: .02, col: LAV.azulOsc});
    return plano(M, p, [-.4, 1.9, 5.6], [.15, 1.6, 4.9], [.1, .55, 0], [.2, .6, 0], t => { const u = ease(u01(t, ev - .15, ev + .5)); A.position.x = -.12 * u; B.position.x = .6 * u; ca.visible = cb.visible = t >= ev - .1; c0.visible = !ca.visible; const s = .6 + .4 * ease(u01(t, ev - .1, ev + .2)); ca.scale.setScalar(s); cb.scale.setScalar(s) }) },

  // bolsas de wash-dry-fold con nombre. p.vista: 'estante' (de p.de a p.a bolsas, aparecen de a una) | 'etiquetas' (la cámara recorre los nombres) | 'entrega' (DENISE y una clienta se ríen) | 'mostrador' (bolsas también delante, JORDAN atiende)
  async e3c_bolsas(M, p) { const K = kit(M), v = p.vista || 'estante', de = p.de ?? 3, a = p.a ?? 18; const h = await setLaundromat(M, {hora: p.hora || 'dia', vacio: true, girando: true, bolsas: de, trastienda: false}); quitar(h, ...DELANTE);
    if (v === 'etiquetas') { h.wdf.llenar(18); return plano(M, p, [7.0, 2.02, .75], [7.0, 2.02, -1.75], [8.6, 1.84, .55], [8.6, 1.84, -1.45]) }
    if (v === 'entrega') { h.wdf.llenar(14); await conCara(DENISE(M, {x: 7.95, y: TARIMA, z: -1.05, ry: -Math.PI / 2 + .75, tramos: [[0, 'emote-yes']]}), M, 'feliz'); await conCara(extra(M, 'mini_female_c', {x: 6.05, y: 0, z: -.6, ry: Math.PI / 2 - .7, tramos: [[0, 'emote-yes']]}), M, 'feliz'); bolsaWDF(K, {x: 7.0, y: .95, z: -.5, nombre: 'TESS', color: P.rosa, ry: 0, tam: 1.1});
      return plano(M, p, [6.5, 2.0, 4.7], [6.75, 1.85, 3.9], [7.0, 1.12, -.8]) }
    if (v === 'mostrador') { h.wdf.llenar(18); const r = rnd(3); ['NINA', 'COLE', 'ROSA', 'DEV', 'JUNE'].forEach((n, i) => bolsaWDF(K, {x: 6.0 + (i % 2) * .1, y: 0, z: 1.15 - i * .6, nombre: n, tam: 1.45, color: [P.menta, P.manteca, P.rosa, P.cielo, P.lila][i], ry: -Math.PI / 2 + (r() - .5) * .3})); await conCara(JORDAN(M, {x: 7.95, y: TARIMA, z: -1.0, ry: -Math.PI / 2, tramos: [[0, 'interact-right']]}), M, 'feliz');
      return plano(M, p, [2.6, 2.2, 1.9], [3.3, 2.0, 1.2], [7.4, 1.1, -.45]) }
    return plano(M, p, [4.0, 1.75, .5], [4.7, 1.75, -.35], [8.5, 1.35, -.45], [8.5, 1.35, -.45], (t, d) => { const n = de + (a - de) * u01(t, .15, d * .85); h.wdf.bolsas.forEach((b, i) => { b.visible = i < n; b.scale.setScalar(ease(Math.min(1, Math.max(.01, (n - i) * 1.2)))) }) }) },

  // el frente del local mes a mes. p.mes: 'oct' (hojas) | 'nov' (lluvia) | 'dic' (noche con nieve y guirnalda) | 'ene' (nieve, vuelven los estudiantes) | 'feb'
  async e3c_mes(M, p) { const K = kit(M), m = p.mes || 'oct', inv = ['dic', 'ene', 'feb'].includes(m); await fachadaLaundromat(M, {hora: {oct: 'tarde', nov: 'dia', dic: 'noche', ene: 'dia', feb: 'manana'}[m], invierno: inv, nevando: inv, nieveZ: {dic: 9.5, ene: 6.5, feb: 11}[m], autos: false, ...(m === 'nov' ? {luz: 'lluvia'} : {})}); await autos(M); const r = rnd(21), H = ['#e8792b', '#d9a02c', '#c8402f', '#f0b83c'];
    if (m === 'oct') { for (let i = 0; i < 90; i++) K.rb(.16, .02, .11, H[i % 4], -9 + r() * 18, i % 3 ? .03 : -.12, i % 3 ? .1 + r() * 2.9 : 3.8 + r() * 6, {ry: r() * 6, rad: .008, cast: false});
      for (let i = 0; i < 14; i++) { const x = -6 + r() * 12, z = 3 + r() * 5, y0 = r() * 5, k = r() * 6, q = K.rb(.17, .02, .12, H[i % 3], 0, 0, 0, {rad: .008}); K.tick(t => { q.position.set(x + .5 * Math.sin(t * 1.1 + k), ((y0 - t * .9) % 5 + 5) % 5, z); q.rotation.set(t * 1.2 + k, k, .5 * Math.sin(t + k)) }) } }
    if (m === 'nov') lluvia(K, {centro: [0, 0, 6], area: [34, 11, 18], n: 1500});
    if (m === 'dic') { const C = ['#ff5a4e', '#ffd23c', '#4fd08a', '#5fb8ff']; for (let i = 0; i < 40; i++) { const c = C[i % 4], b = K.sp(.075, K.mat(c, {e: c, ei: 2.2}), -4 + i * .205, 3.32 - .12 * Math.abs(Math.sin(i * .62)), .14, {cast: false, seg: 10}); K.tick(t => b.scale.setScalar(1 + .25 * Math.sin(t * 2 + i * 1.57))) } }
    for (const [mod, x, z, ry] of {oct: [['mini_female_c', -1.5, 1.6, 1.2]], nov: [['mini_male_f', 3.2, 1.6, -1.3]], dic: [['mini_female_f', 1.2, 1.7, 1.2]], ene: [['mini_female_c', -2.6, 1.5, 1.4], ['mini_male_f', -3.8, 2.1, 1.4], ['mini_female_f', -5.0, 1.4, 1.4]], feb: []}[m]) {
      const o = await extra(M, mod, {x, y: 0, z, ry, tramos: [[0, 'walk']]}), s = Math.sign(ry); enMano(M, o, g => { const b = bolsaWDF(K, {parent: g, tam: .55, nombre: 'WASH', color: P.cielo}); b.position.set(0, -.2, .08) }); K.tick(t => o.position.x = x + s * t * .75) }
    return plano(M, p, ...{oct: [[-5.5, 1.8, 13], [-3.8, 2.0, 11.8], [0, 1.9, 0]], nov: [[5.5, 2.4, 12], [4.2, 2.1, 10.6], [.4, 1.9, 0]], dic: [[-1.5, 1.5, 14.5], [-.5, 2.2, 12.5], [0, 2.3, 0]], ene: [[-6.5, 2.6, 10.5], [-4.2, 2.1, 9.6], [-.8, 1.7, 0]], feb: [[6, 5.5, 16], [3.5, 4.2, 14], [0, 1.9, 0]]}[m]) },

  // once de la noche, TÚ doblando sábanas sola. p.vista: 'ancho' | 'cara' (primer plano)
  async e3c_dobla(M, p) { const K = kit(M); const h = await setLaundromat(M, {noche: true, luces: [8], vacio: true, girando: [19, 22], reloj: [11, 0], bolsas: 16, trastienda: false}); quitar(h, [-5.9, 2.78], [-3.75, 3.65]);
    await YO(M, {x: -5.4, y: TARIMA, z: 2.85, ry: 0, tramos: [[0, 'interact-right']]}); const a = pilaRopa(K, 18, {x: -4.45, y: .93, z: 3.95, seed: 2}), b = pilaRopa(K, 13, {x: -6.35, y: .93, z: 4.0, seed: 5}); relleno(M, -4.8, 2.3, 6.2, 6, 6);
    const f = (t, d) => { a.userData.ver(9 + Math.floor(u01(t, 0, d) * 9)); b.userData.ver(8 + Math.floor(u01(t, 0, d) * 5)) };
    if (p.vista === 'cara') return plano(M, p, [-5.0, 1.5, 6.4], [-5.15, 1.42, 5.9], [-5.4, 1.15, 2.9], [-5.4, 1.15, 2.9], f);
    return plano(M, p, [-1.8, 2.2, 10.0], [-3.2, 1.8, 8.4], [-4.9, 1.0, 2.6], [-5.1, 1.05, 2.9], f) },

  // el equipo: DENISE, JORDAN y TÚ delante de los lavarropas; la cámara pasa de uno a otro y termina en vos
  async e3c_equipo(M, p) { const h = await setLaundromat(M, {vacio: true, girando: true, bolsas: 18, trastienda: false}); quitar(h, ...MESAS);
    await Promise.all([conCara(DENISE(M, {x: -5.2, y: 0, z: 2.3, ry: .1, tramos: [[0, 'emote-yes']]}), M, 'feliz'), conCara(JORDAN(M, {x: -3.4, y: 0, z: 2.3, ry: 0, tramos: [[0, 'idle'], [.8, 'emote-yes']]}), M, 'canchera'), YO(M, {x: -1.4, y: 0, z: 2.6, ry: -.05, tramos: [[0, 'idle']]}, 'cansada')]);
    return plano(M, p, [-4.7, 1.35, 7.4], [-1.7, 1.2, 6.0], [-4.6, .9, 2.3], [-1.5, .9, 2.5]) },

  // más de un tercio de los dueños pasa más de 40 horas por semana en el local: tres dueños en pedestales, el del medio con trapeador y cartel "40+ h" (en p.ev)
  async e3c_duenos(M, p) { const K = estudio(M, {pared: '#a9d8c4', piso: '#fff1d6'}), ev = p.ev ?? .8; await cargarFuentes();
    for (const [i, mod] of [[0, 'mini_female_f'], [1, 'mini_male_f'], [2, 'mini_female_c']]) { const x = (i - 1) * 2.3; K.cy(.85, .3, i === 1 ? LAV.amarillo : '#ffffff', x, .15, 0, {seg: 40}); const o = await conCara(extra(M, mod, {x, y: .3, z: .1, ry: (1 - i) * .12, look: {delantal: LAV.azul}, tramos: [[0, i === 1 ? 'interact-right' : 'emote-yes']]}), M, [null, 'cansada', 'feliz'][i]); if (i === 1) enMano(M, o, trapo(K)) }
    const c = K.grupo(0, 2.42, 0); PR.relojPared(K, {parent: c, x: -.62, y: 0, z: 0, r: .3}); pastilla(M, '40+ h', {parent: c, x: .32, y: 0, z: 0, w: 1.15, h: .5}); baldeTrapeador(K, {x: .95, z: 1.0, ry: -.2});
    return plano(M, p, [-1.2, 1.9, 8.6], [-.2, 1.75, 7.4], [0, 1.3, 0], [0, 1.35, 0], t => { const s = ease(u01(t, ev - .1, ev + .3)); c.scale.setScalar(Math.max(.001, s)); c.visible = s > 0 }) },

  // ===== 8 · THE DECISION =====
  // MARCUS, el de la oferta. p.vista: 'nieve' (llega con nieve) | 'camina' (recorre la fila) | 'puerta' (abre una puerta y mira) | 'habla' (en el mostrador, a cámara) | 'cheque' (la oferta de $450,000 sobre el mostrador) | 'espera'
  async e3c_marcus(M, p) { const K = kit(M), v = p.vista || 'habla';
    if (v === 'nieve') { await fachadaLaundromat(M, {hora: 'dia', invierno: true, nevando: true, autos: false}); await M.put('sedan_sports', {x: 9.4, y: -.15, z: 5.6, h: 1.35, ry: Math.PI, tint: '#6b7286'}); const o = await MARCUS(M, {x: 4.2, y: 0, z: 2.0, ry: -1.5, tramos: [[0, 'walk']]}); K.tick(t => o.position.x = 4.2 - t * .8);
      return plano(M, p, [7.2, 1.7, 11.5], [5.2, 1.8, 10.2], [2.6, 1.4, 1], [1.6, 1.5, .5]) }
    if (v === 'camina' || v === 'puerta') { const h = await setLaundromat(M, {vacio: true, girando: [17, 18, 20, 24, 25, 28], bolsas: 16, trastienda: false}); quitar(h, ...MESAS);
      if (v === 'camina') { const o = await conCara(MARCUS(M, {x: -6.4, y: 0, z: 1.5, ry: 1.15, tramos: [[0, 'walk']]}), M, 'canchera'); return plano(M, p, [-5.2, 1.5, 6.8], [-1.9, 1.45, 6.2], [-6.0, .9, 1.3], [-2.9, .9, 1.3], (t, d) => o.position.x = -6.4 + 3.2 * t / d) }
      const w = h.posLavarropas(22), L = h.lavarropas[22]; await conCara(MARCUS(M, {x: w.x + 1.0, y: 0, z: w.z + .7, ry: -1.25, tramos: [[0, 'interact-right'], [1.5, 'idle'], [2.0, 'emote-yes']]}), M, 'canchera');
      return plano(M, p, [w.x - 1.5, 1.35, w.z + 4.0], [w.x - 1.15, 1.2, w.z + 3.4], [w.x + .3, .8, w.z + .3], [w.x + .3, .75, w.z + .3], t => L.puerta.rotation.y = -1.85 * ease(u01(t, .5, 1.3))) }
    const h = await setLaundromat(M, {vacio: true, girando: true, bolsas: 18, trastienda: false}); quitar(h, ...DELANTE);
    if (v === 'cheque') { const c = K.grupo(7.05, .975, -.95, {ry: Math.PI / 2 + .12}); K.bx(1.0, .008, .46, '#ffffff', 0, 0, 0, {parent: c});   // se lee desde atrás del mostrador (cámara en +x mirando a −x)
      K.panel(.98, .44, K.tex(980, 440, x => { x.fillStyle = '#eaf6ef'; x.fillRect(0, 0, 980, 440); x.strokeStyle = '#2f8f62'; x.lineWidth = 14; x.strokeRect(14, 14, 952, 412); x.fillStyle = '#1f5d42'; x.font = '700 50px Fredoka, Arial'; x.fillText('OFFER · WASH & GO', 50, 88); x.fillStyle = '#ffffff'; x.fillRect(46, 126, 888, 170); x.strokeStyle = '#9fcfb6'; x.lineWidth = 6; x.strokeRect(46, 126, 888, 170); x.fillStyle = '#1b2a22'; x.textAlign = 'center'; x.font = '700 158px Fredoka, Arial'; x.fillText('$450,000', 490, 266);
        x.textAlign = 'left'; x.fillStyle = '#1f5d42'; x.font = '600 40px Fredoka, Arial'; x.fillText('Signed: Marcus', 50, 372); x.strokeStyle = '#26406b'; x.lineWidth = 7; x.beginPath(); x.moveTo(560, 370); x.bezierCurveTo(620, 290, 660, 420, 710, 345); x.bezierCurveTo(760, 300, 780, 410, 900, 345); x.stroke() }, 'e3c_oferta'), 0, .026, 0, {parent: c, rx: -Math.PI / 2, ei: .25});
      await conCara(MARCUS(M, {x: 6.0, y: 0, z: -.95, ry: Math.PI / 2, tramos: [[0, 'idle']]}), M, 'canchera');
      return plano(M, p, [8.0, 2.35, -.95], [7.85, 2.2, -.95], [6.95, .98, -.95], [6.95, .99, -.95], t => c.position.x = lerp(6.55, 7.05, ease(u01(t, 0, .5)))) }
    await conCara(MARCUS(M, {x: 5.75, y: 0, z: -1.0, ry: Math.PI / 2, tramos: v === 'espera' ? [[0, 'idle']] : [[0, 'interact-right'], [1.5, 'idle'], [2.1, 'interact-left']]}), M, 'canchera');
    return v === 'espera' ? plano(M, p, [8.3, 1.5, -1.6], [8.15, 1.45, -1.4], [5.75, 1.12, -1.0]) : plano(M, p, [8.75, 1.65, -.3], [8.5, 1.55, -.55], [5.75, 1.02, -1.0]) },

  // torre de billetes proporcional que se reparte desde arriba. p.total ; p.txt (cartel del total) ; p.partes = [{v, txt, monto, col, colTxt, ev}] (la última se queda en el medio) ; p.vista: 'ancho' | 'lado' (hacia la segunda parte) | 'resto' (cerca de lo que queda) ; p.expr de TÚ ; p.solo = sin TÚ
  async e3c_torre(M, p) { const K = estudio(M, {pared: p.pared || '#c7d9ee', piso: '#fff1d6', radio: 10}); await cargarFuentes(); const N = p.partes.length, X = i => i === N - 1 ? 0 : N === 2 ? -2.5 : [-2.6, 2.6][i]; let y = ALTO;
    const G = p.partes.map((q, i) => { const alto = ALTO * q.v / p.total; y -= alto; const g = K.grupo(0, y, 0), n = Math.max(1, Math.round(alto / .18)); for (let k = 0; k < n; k++) for (const s of [-1, 1]) PR.pilaBilletes(K, {parent: g, x: s * .36, y: k * alto / n, z: 0, w: .7, d: .42, alto: alto / n - .003, bandaColor: q.col || '#f4d58d'});
      K.rb(1.75, .08, 1.0, q.col || '#ffffff', X(i), -.02, 0, {rad: .03}); pastilla(M, q.txt, {x: X(i), w: 1.7, h: .34, y: .15, z: .85, rx: -.75, col: P.tinta}); return {g, y0: y, i, q, m: pastilla(M, q.monto, {x: X(i), w: 1.75, h: .5, y: alto + .42, z: .1, col: q.colTxt || '#e4513f'})} });
    const arriba = pastilla(M, p.txt, {w: 1.9, h: .5, y: ALTO + .42, col: LAV.azulOsc});
    if (!p.solo) await YO(M, {x: N === 2 ? 2.0 : 1.25, y: 0, z: N === 2 ? .7 : -1.3, ry: -.3, tramos: [[0, 'idle']]}, p.expr || 'preocupada');
    const f = t => { for (const a of G) { const ev = a.q.ev ?? 0, fin = a.i === N - 1, u = fin ? 0 : ease(u01(t, ev - .1, ev + .7)); a.g.position.set(X(a.i) * u, lerp(a.y0, 0, u) + .03 + .5 * Math.sin(u * Math.PI), -.1); a.m.visible = t >= ev - .05 && !(p.vista === 'lado' && a.i !== 1) && !(p.vista === 'resto' && !fin); a.m.scale.setScalar(.7 + .3 * ease(u01(t, ev - .05, ev + .25))) } arriba.visible = t < (p.partes[0].ev ?? 0) + .1 };
    if (p.vista === 'lado') return plano(M, p, [3.4, 1.9, 8.2], [2.4, 1.7, 7.4], [1.0, .95, 0], [1.1, .9, 0], f);
    if (p.vista === 'resto') return plano(M, p, [.3, 1.5, 5.6], [.1, 1.35, 4.8], [0, .6, 0], [0, .62, 0], f);
    return plano(M, p, [-.6, 2.0, 11.0], [.1, 1.9, 10.3], [0, 1.75, 0], [0, 1.72, 0], f) },

  // la decisión en pantalla partida. A (izq.): vendés, le das las llaves a MARCUS, cartel SOLD y tu plata. B (der.): seguís, doblando ropa a medianoche. p.lado: 'ambos' | 'a' | 'b'
  async e3c_decision(M, p) { const K = kit(M); luz(M, 'manana', {radio: 12, brillo: .6}); await cargarFuentes(); K.bx(8, .2, 20, '#d9ecf7', -4, -.1, 0, {cast: false}); K.bx(8, .2, 20, '#4a4f80', 4, -.1, 0, {cast: false}); K.bx(8, 9, .1, '#9cc6ec', -4, 4.4, -3.4, {cast: false}); K.bx(8, 9, .1, '#28305c', 4, 4.4, -3.4, {cast: false}); K.rb(.16, 9, .3, '#ffffff', 0, 4.4, -3.2, {cast: false}); K.rb(.16, .06, 12, '#ffffff', 0, .02, 2.8, {cast: false});
    for (const g of [-1, 1]) for (let i = 0; i < 4; i++) { const w = lavarropasFrontal(K, {x: g * 3.9 - 1.6 + i * .92, y: 0, z: -2.4, n: i + 20}); if (g > 0) K.tick(t => w.userData.tambor.rotation.z = -t * (2 + i * .2)) }
    pastilla(M, 'SOLD', {x: -3.9, y: 1.85, z: -2.0, w: 1.9, h: .8}); for (let i = 0; i < 6; i++) PR.pilaBilletes(K, {x: -1.6 + (i % 2) * .5, y: Math.floor(i / 2) * .12, z: 1.0, w: .46, d: .22, alto: .118});
    K.sp(.5, K.mat('#fff6d8', {e: '#fff1c0', ei: .9}), 6.2, 3.4, -3.0, {cast: false}); K.sp(.46, '#28305c', 5.95, 3.5, -2.82, {cast: false}); mesaDoblar(K, {x: 3.7, z: 1.2, w: 2.4}); pilaRopa(K, 13, {x: 4.6, y: .93, z: 1.35, seed: 2}); pilaRopa(K, 9, {x: 2.85, y: .93, z: 1.35, seed: 5}); PR.relojPared(K, {x: 3.6, y: 2.75, z: -3.25, r: .42, h: 12, m: 0});
    const llaves = g => { const l = llaveroGigante(K, {parent: g, tam: .32}); l.position.set(0, -.1, .06) };
    await Promise.all([YO(M, {x: -3.1, y: 0, z: .7, ry: -.75, tramos: [[0, 'holding-right']]}, 'preocupada').then(o => enMano(M, o, llaves)), conCara(MARCUS(M, {x: -4.8, y: 0, z: .5, ry: .85, tramos: [[0, 'holding-left']]}), M, 'canchera'), YO(M, {x: 3.7, y: TARIMA, z: .4, ry: 0, tramos: [[0, 'interact-right']]}, 'cansada')]);
    return plano(M, p, ...{ambos: [[0, 2.6, 13.4], [0, 2.4, 12.2], [0, 1.45, 0]], a: [[-2.2, 1.9, 8.2], [-3.0, 1.7, 7.0], [-3.6, 1.1, 0]], b: [[2.4, 2.1, 8.4], [3.2, 1.8, 7.0], [3.8, 1.25, 0]]}[p.lado || 'ambos']) },

  // lo que falta pagar. p.vista: 'anios' (nueve bloques de alquiler, YEAR 2 a YEAR 10, caen uno por uno) | 'agua' (canilla y medidor: en p.ev salta el +18%)
  async e3c_alquiler(M, p) { const v = p.vista || 'anios', K = estudio(M, {pared: v === 'agua' ? '#a9dcea' : '#f0c9a4', piso: '#fff1d6'}); await cargarFuentes(); const ev = p.ev ?? .5;
    if (v === 'agua') { K.cy(.14, 2.4, P.acero, -1.4, 2.5, -.9, {rz: Math.PI / 2, m: .7, r: .25}); K.cy(.17, .5, P.acero, -.3, 2.35, -.9, {m: .7, r: .25}); K.cy(.07, .3, P.dorado, -.3, 2.72, -.9); for (const a of [0, Math.PI / 2]) K.rb(.7, .09 + a * .01, .12, LAV.rojo, -.3, 2.9, -.9, {ry: a});
      const ch = K.cy(.1, 1.75, K.mat('#6fc3f2', {op: .85, r: .1}), -.3, 1.25, -.9, {cast: false}); K.cy(.62, .7, LAV.azul, -.3, .35, -.9, {r2: .75, seg: 28}); const agua = K.cy(.66, .04, '#8fd3f7', -.3, .72, -.9, {seg: 28, r: .1});
      const med = K.grupo(1.75, 1.35, -.9); K.cy(.62, .25, LAV.azulOsc, 0, 0, 0, {parent: med, rx: Math.PI / 2, seg: 36}); K.cy(.54, .04, '#ffffff', 0, 0, .13, {parent: med, rx: Math.PI / 2, seg: 36}); for (let i = 0; i < 10; i++) K.bx(.025, .09, .012, P.tinta, Math.sin(i * .628) * .45, Math.cos(i * .628) * .45, .17, {parent: med, rz: -i * .628}); const ag = K.grupo(0, 0, .2, {parent: med}); K.rb(.05, .44, .02, LAV.rojo, 0, .16, 0, {parent: ag}); K.cy(.12, .72, P.grisOsc, 1.75, .36, -.9);
      const c = pastilla(M, 'WATER +18%', {x: 1.75, y: 2.45, z: -.7, w: 1.9, h: .6});
      return plano(M, p, [-.6, 1.8, 7.4], [.5, 1.7, 6.3], [.4, 1.45, -.8], [.7, 1.5, -.8], (t, d) => { ch.scale.x = ch.scale.z = 1 + .06 * Math.sin(t * 2.6) + .5 * ease(u01(t, ev, ev + .5)); agua.position.y = .72 + .04 * u01(t, 0, d); ag.rotation.z = -t * .8 - 3 * ease(u01(t, ev, ev + 1)); const s = ease(u01(t, ev - .1, ev + .25)); c.visible = s > 0; c.scale.setScalar(Math.max(.01, s)) }) }
    const B = []; for (let i = 0; i < 9; i++) { const g = K.grupo((i % 5 - 2) * 1.2 + (i > 4 ? .6 : 0), 0, i > 4 ? -.05 : 0); K.rb(1.1, .86, .5, [LAV.azul, '#d8323f', LAV.azulOsc][i % 3], 0, .43, 0, {parent: g, rad: .05}); K.panel(.96, .7, texCartel(K, [{t: `YEAR ${i + 2}`, col: P.tinta}, {t: 'RENT', col: '#d8323f'}], {w: 480, h: 350, fondo: '#fff8ec'}), 0, .43, .272, {parent: g, ei: .25}); B.push({g, y: i > 4 ? .88 : 0}) }
    await YO(M, {x: 3.75, y: 0, z: .5, ry: -.5, tramos: [[0, 'idle']]}, 'preocupada'); const dt = Math.min(.24, D(p) * .55 / 9);
    return plano(M, p, [-1.4, 1.7, 9.4], [0, 1.6, 8.3], [.5, 1.1, 0], [.6, 1.1, 0], t => B.forEach((b, i) => { const u = u01(t, i * dt, i * dt + .35); b.g.visible = u > 0; b.g.position.y = b.y + 2.6 * (1 - u * u) })) },

  // lo que mejora. p.vista: 'pasillo' (la fila entera girando) | 'estudiantes' (vuelven con sus bolsas)
  async e3c_crece(M, p) { const K = kit(M); if ((p.vista || 'pasillo') === 'pasillo') { const h = await setLaundromat(M, {vacio: true, girando: true, ola: {t0: -.5, dt: .06}, trastienda: false}); quitar(h, ...MESAS); return plano(M, p, [-8.2, 1.25, 2.9], [-3.6, 1.1, 2.7], [-4.6, .7, .3], [.4, .7, .3]) }
    await fachadaLaundromat(M, {hora: 'dia', autos: false}); await autos(M); for (const [i, mod] of ['mini_female_c', 'mini_male_f', 'mini_female_f'].entries()) { const x = -3.2 - i * 1.25, o = await conCara(extra(M, mod, {x, y: 0, z: 1.3 + (i % 2) * .6, ry: .95, tramos: [[0, 'walk']]}), M, i === 2 ? null : 'feliz'); K.rb(.2, .2, .1, [P.coral, P.verde, P.lila][i], 0, .08, -.15, {parent: o.getObjectByName('torso'), rad: .03}); enMano(M, o, g => { const b = bolsaWDF(K, {parent: g, tam: .6, nombre: 'WASH', color: [P.cielo, P.manteca, P.menta][i]}); b.position.set(0, -.2, .08) }); K.tick(t => o.position.x = x + t * .85) }
    return plano(M, p, [-1.5, 1.6, 9.6], [0, 1.5, 8.6], [-2.8, 1.1, 1.2], [-1.0, 1.1, 1.2]) },

  // las clientas de siempre. p.vista: 'martes' (TÚ entrega la bolsa, calendario TUE) | 'uniformes' (perchero de uniformes, listos antes de las 6)
  async e3c_clientas(M, p) { const K = kit(M), v = p.vista || 'martes'; const h = await setLaundromat(M, {hora: v === 'martes' ? 'dia' : 'tarde', vacio: true, girando: true, bolsas: 17, reloj: [5, 45], trastienda: false}); quitar(h, ...DELANTE, ...SILLAS);
    if (v === 'uniformes') { K.cy(.03, 2.6, P.acero, 3.6, 1.72, 2.2, {rz: Math.PI / 2, m: .7}); for (const x of [2.35, 4.85]) { K.cy(.03, 1.72, P.acero, x, .86, 2.2, {m: .7}); K.rb(.08, .05, .7, P.grisOsc, x, .03, 2.2) }
      const U = []; for (let i = 0; i < 6; i++) { const g = K.grupo(2.65 + i * .38, 1.7, 2.2, {ry: -.35}), c = ['#3f9fb0', '#3f9fb0', '#4d6fbf', '#4d6fbf', '#7a5fb0', '#7a5fb0'][i]; K.to(.05, .01, P.acero, 0, 0, 0, {parent: g, arc: 4}); K.rb(.62, .62, .09, c, 0, -.42, 0, {parent: g, rad: .04}); for (const s of [-1, 1]) K.rb(.2, .3, .05, c, s * .36, -.27, 0, {parent: g, rad: .02, rz: s * .5}); K.rb(.16, .13, .02, '#ffffff', .15, -.32, .06, {parent: g, rad: .005}); U.push(g) }
      pastilla(M, 'READY BY 6', {x: 3.6, y: 2.12, z: 2.2, w: 1.7, h: .5, col: LAV.azulOsc}); await YO(M, {x: 1.55, y: 0, z: 2.5, ry: .45, tramos: [[0, 'interact-left']]}, 'feliz');
      return plano(M, p, [1.6, 1.7, 8.6], [2.4, 1.55, 7.4], [2.9, 1.15, 2.2], [2.9, 1.15, 2.2], t => U.forEach((g, i) => g.rotation.z = .05 * Math.sin(t * 1.8 + i))) }
    const cal = K.grupo(7.0, 1.42, -2.0); K.rb(.7, .8, .05, '#ffffff', 0, 0, 0, {parent: cal, rad: .03}); K.panel(.64, .74, texCartel(K, [{t: 'TUE', col: '#ffffff', px: 150}], {w: 400, h: 460, fondo: '#d8323f'}), 0, 0, .05, {parent: cal, ei: .3}); K.rb(.08, .1, .3, P.grisOsc, 0, -.44, -.05, {parent: cal});
    await YO(M, {x: 7.95, y: TARIMA, z: -1.1, ry: -Math.PI / 2 + .75, tramos: [[0, 'emote-yes']]}, 'feliz'); await extra(M, 'mini_female_f', {x: 6.0, y: 0, z: -.6, ry: Math.PI / 2 - .7, tramos: [[0, 'emote-yes']]}); bolsaWDF(K, {x: 7.0, y: .95, z: -.35, nombre: 'RUTH', color: P.menta, ry: 0, tam: 1});
    return plano(M, p, [7.6, 2.0, 4.6], [7.3, 1.85, 3.9], [7.0, 1.15, -.8]) },

  // decís que no: primer plano de TÚ negando con la cabeza detrás del mostrador
  async e3c_no(M, p) { const h = await setLaundromat(M, {vacio: true, girando: true, bolsas: 18, trastienda: false}); quitar(h, ...DELANTE); await YO(M, {x: 7.95, y: TARIMA, z: -1.0, ry: -Math.PI / 2, tramos: [[0, 'emote-no']]}, 'canchera'); return plano(M, p, [5.0, 1.5, -.8], [5.35, 1.45, -.9], [7.95, 1.32, -1.0]) },

  // TÚ hace la cuenta en una mesa del local. p.vista: 'mesa' (fajos y calculadora) | 'feb' (en p.ev cae el fajo del mes)
  async e3c_cuenta(M, p) { const K = kit(M), feb = p.vista === 'feb', ev = p.ev ?? .6; const h = await setLaundromat(M, {hora: 'tarde', vacio: true, girando: [17, 19, 22, 24, 27], reloj: [9, 50], bolsas: 18, trastienda: false}); quitar(h, ...MESAS, [.8, 3.55]);
    PR.mesa(K, {x: -2.0, z: 3.6, w: 2.4, d: .9, color: P.blanco}); await YO(M, {x: -2.0, y: 0, z: 2.7, ry: 0, tramos: [[0, feb ? 'emote-yes' : 'interact-right']]}, feb ? 'feliz' : 'preocupada');
    for (let i = 0; i < 9; i++) PR.pilaBilletes(K, {x: -2.85 + (i % 3) * .3, y: .76 + Math.floor(i / 3) * .07, z: 3.75 + (i % 3) * .02, w: .28, d: .13, alto: .068}); PR.calculadora(K, {x: -1.75, y: .76, z: 3.8, cifra: feb ? '7,108' : '67,630'}); const n = feb ? PR.pilaBilletes(K, {x: -1.2, y: .76, z: 3.75, w: .4, d: .19, alto: .14}) : PR.papel(K, {x: -1.2, y: .765, z: 3.75, monto: '$30,178'});
    return plano(M, p, [-1.2, 1.8, 7.4], [-1.5, 1.6, 6.5], [-2.0, .98, 3.1], [-2.0, 1.0, 3.1], t => { if (feb) n.position.y = .76 + 1.4 * (1 - ease(u01(t, ev - .3, ev))) }) },

  // ===== 9 · YEAR ONE =====
  // casa de muñecas: el local entero sin techo. p.vista: 'orbita' | 'alta' (la cámara sube) | 'baja' (la cámara entra)
  async e3c_pyl(M, p) { const v = p.vista || 'orbita', d = D(p); await setLaundromat(M, {techo: false, girando: true, extras: 4, bolsas: 18, trastienda: false}); M.foco.set(0, 1, 0); await conCara(DENISE(M, {x: 7.95, y: TARIMA, z: -1, ry: -1.57, tramos: [[0, 'interact-right']]}), M, 'feliz'); await YO(M, {x: -.4, y: 0, z: 1.7, ry: .2, tramos: [[0, 'interact-left']]}, 'feliz');
    if (v === 'alta') return plano(M, p, [1, 6, 15], [-1, 14, 21], [0, .5, -.5], [0, 0, 0]); if (v === 'baja') return plano(M, p, [-7, 12, 18], [-3.5, 6.5, 14.5], [-1, 0, 0], [-1.5, .6, 0]);
    return {camara(t) { const a = .5 - ease(u01(t, 0, d)) * .75; M.cam.position.set(Math.sin(a) * 20, 11, Math.cos(a) * 20); M.cam.lookAt(0, .4, 0) }} },

  // sueldo por hora en monedas (alturas exactas): TÚ $3.63, con capital $14.05, DENISE $16.78. p.evs = [s, s, s] ; p.vista: 'ancho' | 'denise'
  async e3c_hora(M, p) { const K = estudio(M, {pared: '#cfc3ea', piso: '#fff1d6'}), evs = p.evs || [.4, 1.6, 2.6]; await cargarFuentes(); const V = [3.63, 14.05, 16.78], E = .135, X = [-1.5, .55, 2.6], T = ['YOU', 'YOU + PRINCIPAL', 'DENISE'], S = [];
    V.forEach((v, i) => { const g = K.grupo(X[i], 0, 0), alto = v * E, n = Math.max(1, Math.round(alto / .07)), ms = []; K.cy(.62, .06, i === 2 ? LAV.azul : LAV.amarillo, 0, .03, 0, {parent: g, seg: 36}); for (let k = 0; k < n; k++) ms.push(K.cy(.42, alto / n - .008, i === 1 && k * alto / n >= V[0] * E ? '#e9d9a8' : P.dorado, 0, .06 + (k + .5) * alto / n, 0, {parent: g, m: .6, r: .35, seg: 28}));
      pastilla(M, T[i], {parent: g, w: 1.7, h: .3, y: .14, z: .82, rx: -.75, col: P.tinta}); S.push({ms, ev: evs[i], c: pastilla(M, `$${v.toFixed(2)}/h`, {parent: g, w: 1.35, h: .42, y: .06 + alto + .32, col: ['#e4513f', '#b07a12', '#2fae74'][i]})}) });
    await YO(M, {x: -3.0, y: 0, z: .3, ry: .3, tramos: [[0, 'idle']]}, 'cansada'); await conCara(DENISE(M, {x: 4.0, y: 0, z: .3, ry: -.3, tramos: [[0, 'emote-yes']]}), M, 'feliz');
    const f = t => { for (const s of S) { s.ms.forEach((m, k) => m.visible = t >= s.ev - .1 + k * .5 / s.ms.length); s.c.visible = t >= s.ev && !(p.vista === 'denise' && s === S[0]); s.c.scale.setScalar(.6 + .4 * ease(u01(t, s.ev, s.ev + .25))) } };
    return p.vista === 'denise' ? plano(M, p, [1.6, 1.8, 9.2], [2.1, 1.7, 8.4], [1.9, 1.12, 0], [2.2, 1.1, 0], f) : plano(M, p, [-.6, 1.9, 10.4], [.3, 1.85, 9.6], [.4, 1.42, 0], [.5, 1.42, 0], f) },

  // ===== 10 · CLOSE =====
  // marzo otra vez. p.vista: 'persiana' (6 a.m., TÚ la sube) | 'cafe' (DENISE levanta el café y guiña) | 'nombres' (cada lavarropas con su nombre) | 'todas' (vista general con gente) | 'frente' (frente del local a la mañana)
  async e3c_marzo(M, p) { const K = kit(M), v = p.vista || 'persiana', d = D(p); await cargarFuentes();
    if (v === 'persiana') { const f = await fachadaLaundromat(M, {hora: 'manana', persiana: 1, autos: false}); await TU(M, {...f.marcas.persiana, x: -.6, tramos: [[0, 'interact-right']]}); return plano(M, p, [-3.4, 1.6, 8.8], [-2.0, 1.7, 7.4], [-.2, 1.6, 0], [-.2, 1.65, 0], t => f.persiana(1 - .95 * ease(u01(t, .2, d * .8)))) }
    if (v === 'frente') { await fachadaLaundromat(M, {hora: 'manana', autos: false}); await autos(M); const o = await extra(M, 'mini_female_c', {x: -4, y: 0, z: 1.6, ry: 1.4, tramos: [[0, 'walk']]}); K.tick(t => o.position.x = -4 + t * .7); return plano(M, p, [-5.5, 2.0, 15], [-2.5, 3.6, 17], [0, 2.0, 0], [0, 2.2, 0]) }
    const h = await setLaundromat(M, {hora: v === 'cafe' ? 'manana' : 'dia', vacio: v !== 'todas', extras: 4, girando: v === 'cafe' ? [17, 24] : true, bolsas: 18, reloj: [6, 2], trastienda: false}); quitar(h, ...DELANTE);
    if (v === 'cafe') { const o = await conCara(DENISE(M, {x: 7.95, y: TARIMA, z: -1.0, ry: -Math.PI / 2, tramos: [[0, 'idle'], [d * .2, 'holding-right']]}), M, 'canchera'); enMano(M, o, g => { const c = PR.taza(K, {parent: g, color: LAV.amarillo}); c.scale.setScalar(.62); c.position.set(0, -.03, .07) }); return plano(M, p, [5.1, 1.6, -.7], [5.4, 1.5, -.85], [7.95, 1.3, -1.0]) }
    if (v === 'nombres') { quitar(h, ...MESAS); const N = ['BETTY', 'GUS', 'OLD RED', 'PEARL', 'HANK', 'DOLLY', 'MOE', 'STELLA', 'RAY', 'TINA', 'BIG AL', 'LULU', 'FRANK JR', 'ROSIE', 'ACE', 'WANDA', 'SPIN', 'EARL', 'JUNE', 'BUBBA', 'IRIS', 'TANK', 'MABEL', 'CHIP', 'DOT', 'VERN', 'PIP', 'NELL', 'OTIS', 'GRACE'];
      N.forEach((n, i) => { const q = h.posLavarropas(i + 1); K.panel(.5, .17, texCartel(K, [{t: n, col: P.tinta}], {w: 500, h: 170, fondo: ['#ffe27a', '#ffc2d4', '#bfeeda'][i % 3], radio: 10}), q.x, .37, q.z + .035, {ei: .25, rz: ((i * 7) % 5 - 2) * .02}) });
      const yo = await YO(M, {x: -3.6, y: 0, z: 1.15, ry: 1.0, tramos: [[0, 'walk']]}, 'feliz'); return plano(M, p, [-6.3, 1.25, 5.6], [-3.0, 1.2, 5.3], [-5.4, .7, .4], [-2.1, .75, .4], t => yo.position.x = -4.2 + 3.3 * t / d) }
    await YO(M, {x: 3.4, y: 0, z: 2.6, ry: 0, tramos: [[0, 'emote-yes']]}, 'feliz'); return plano(M, p, [2.6, 2.4, 12.4], [1.0, 2.7, 13.2], [0, 1.1, 0], [-.3, 1.1, 0]) },

  // avance EP04: al lado se prende el cartel del gimnasio. p.vista: 'grua' (del lavadero al GYM, el cartel prende en p.ev) | 'cinta' (gimnasio vacío: la cinta corre sola) | 'enero' (en enero, lleno)
  async e3c_teaser(M, p) { const K = kit(M), v = p.vista || 'grua', ev = p.ev ?? D(p) * .5;
    if (v === 'grua') { await fachadaLaundromat(M, {hora: 'tarde', autos: false}); await M.put('sedan', {x: -4.1, y: -.15, z: 6.0, h: 1.45, ry: Math.PI}); const tapa = K.rb(5.1, .84, .02, '#14161f', 7.875, 4.02, .19, {rad: .01, cast: false}), l = relleno(M, 7.9, 4.0, 2.2, 0, 8, '#bfe3ff'); return plano(M, p, [.5, 2.0, 13.5], [7.2, 4.4, 14.5], [1.2, 2.2, 0], [7.6, 2.6, 0], t => { const on = t >= ev; tapa.visible = !on; l.intensity = 9 * u01(t, ev, ev + .3) }) }
    const {marcas: m} = await setGimnasio(M); luz(M, v === 'enero' ? 'manana' : 'interiorFrio', {radio: 11});
    if (v === 'cinta') return plano(M, p, [-.6, 1.7, 4.6], [-1.6, 1.5, 3.4], [-4.4, .95, -.6], [-4.6, .95, -.7]);
    await Promise.all([conCara(TU(M, {...m.coach, ry: .1, z: .4, look: 'gimnasio', tramos: [[0, 'emote-yes']]}), M, 'wow'), conCara(extra(M, 'mini_male_f', {...m.cinta1, tramos: [[0, 'sprint']]}), M, 'feliz'), conCara(extra(M, 'mini_female_c', {...m.cinta2, tramos: [[0, 'sprint']]}), M, 'feliz'), conCara(extra(M, 'mini_male_b', {...m.bolsa, tramos: [[0, 'attack-melee-right']]}), M, 'feliz'), extra(M, 'mini_female_f', {x: 1.7, y: 0, z: .6, ry: -.3, tramos: [[0, 'jump']]})]);
    return plano(M, p, [3.0, 2.4, 9.6], [1.8, 2.1, 8.6], [-.4, 1.2, -1], [-.5, 1.2, -1]) },
};

// EP07 (expendedoras, Tulsa) · secciones 0–3 (COLD OPEN, THE PREMISE, LEVEL 1 · THE HANDOVER, LEVEL 2 · THE STICKER). Tomas e7a_*.
// Cada toma: async (M, p) => ({dur, camara(t)}); la cámara se mueve según t / p.dur. Determinista. Elenco, sets y cámaras: ep07_comun.js.
import {kit, P, rnd, T, PR, luz, ySentado, cargarFuentes, texCartel, cara, caras, u01, D, ease, lerp, va, pop, cae, suma, lleva, estudio,
  setComedor, setGaraje, setDeposito, setMapaTulsa, setLavanderia, setMotel, setCocina, setVereda, toma, VEND,
  TU, BROCK, JEN, PRUITT, expendedora, calcomania, precinto, rolloPrecinto, portapapeles, lata, cajaLatas, llaves5, moneda, lataMonedas, libreta, lapicera,
  servilletaNota, folletoLancha, candado, carretilla, camioneta, termometro, placa, billete100, celular} from './ep07_comun.js';

const PI = Math.PI;
// ---------------------------------------------------------------- utilidades
const sit = [[0, 'sit']];
function habla(M, o, base = 'neutra') { const f = caras(M, o, [base, 'hablando']); kit(M).tick(t => f(Math.floor(t * 7.5) % 2 ? 'hablando' : base)) }
function cambia(M, o, a, b, t0) { const f = caras(M, o, [a, b]); kit(M).tick(t => f(t < t0 ? a : b)) }
const rot = (K, lineas, w, h, o = {}) => placa(K, lineas, w, h, o);
// mano de inserto (manga + mano); apunta hacia -x local
function mano(K, {x = 0, y = 0, z = 0, ry = 0, rz = 0, s = 1, manga = '#ffd23f', piel = '#d99a72', parent} = {}) { const g = K.grupo(x, y, z, {ry, rz, s, ...(parent ? {parent} : {})}), p = {parent: g};
  K.rb(.62, .17, .19, manga, .42, 0, 0, {...p, rad: .05}); K.rb(.05, .19, .21, '#2fc0b0', .12, 0, 0, {...p, rad: .012}); K.rb(.2, .12, .18, piel, 0, 0, 0, {...p, rad: .045}); K.rb(.09, .055, .15, piel, -.12, -.025, 0, {...p, rad: .022}); K.rb(.09, .05, .05, piel, -.06, .065, .07, {...p, rad: .02}); return g }
const manoBrock = (K, o = {}) => mano(K, {manga: '#3f7fb5', piel: '#e8ad88', ...o});
// comedor de noche con el elenco en sus lugares
async function comedor(M, {tu = {}, brock = {}, jen = {}, set = {}} = {}) { const s = await setComedor(M, {hora: 'interiorNoche', ...set}), m = s.marcas;
  const y = tu ? await TU(M, {...m.tu, look: 'casa', tramos: sit, ...tu}) : null, b = brock ? await BROCK(M, {...m.brock, tramos: sit, ...brock}) : null, j = jen ? await JEN(M, {...m.jen, ...jen}) : null;
  return {...s, y, b, j, K: kit(M)} }
// hoja de papel parada con título (trámites, listas)
function hoja(K, lineas, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 1.2, o.z ?? 0, {ry: o.ry, rx: o.rx, rz: o.rz}); rot(K, lineas, o.w ?? .7, o.h ?? .86, {parent: g, fondo: o.fondo ?? '#fffef6', col: o.col ?? P.tinta}); return g }
// chispitas (cruces doradas) que titilan
function chispas(K, puntos, t0 = 0) { puntos.forEach(([x, y, z], i) => { const g = K.grupo(x, y, z); for (const a of [0, PI / 2, PI, -PI / 2]) K.co(.016, .09, '#fff3b0', -Math.sin(a) * .045, Math.cos(a) * .045, 0, {parent: g, rz: a, e: '#ffe27a', ei: 2, cast: false}); K.tick(t => { g.visible = t > t0 + i * .08 && Math.sin(t * 8 + i * 2) > -.5; g.rotation.z = t * 1.5 }) }) }
// lluvia de monedas de dx hasta el piso y0
function lluvia(K, {x, y0, y1, z, n = 14, ancho = .2, t0 = 0, seed = 3}) { const r = rnd(seed); for (let i = 0; i < n; i++) { const q = moneda(K, {x: x + (r() - .5) * ancho, y: y1, z: z + (r() - .5) * .12, s: 1.4, color: i % 3 ? '#f5c542' : '#d7dbe3'}), ti = t0 + i * .11, fin = y0 + (i % 5) * .012;
  K.tick(t => { const u = u01(t, ti, ti + .45); q.visible = t >= ti; q.position.y = lerp(y1, fin, u * u); q.rotation.x = u < 1 ? t * 11 + i : 0 }) } }
const NOM = ['CALL CENTER', 'CALL CENTER', 'TIRE SHOP', 'LAUNDRY', 'MOTEL'];

// ---------------------------------------------------------------- COLD OPEN
const T0 = {
  // las velitas encendidas: la mano de BROCK suelta cinco llaves sobre el glaseado y salta crema
  async e7a_llaves(M, p) { const h = await comedor(M, {tu: null, brock: null, jen: null}), K = h.K, d = D(p), t1 = .55;
    const m = manoBrock(K, {x: .2, y: 1.14, z: .12, rz: .15, s: .45}), ll = K.grupo(.04, 1.2, .14); llaves5(K, {parent: ll, s: 1.35, rx: -PI / 2, z: -.1});
    K.tick(t => { const u = u01(t, t1 - .3, t1); ll.position.y = lerp(1.2, .975, u * u); ll.rotation.y = (1 - u) * 1.4; const w = ease(u01(t, t1, t1 + .5)); m.position.set(.16 + w * .45, 1.13 + w * .15, .14) });
    const r = rnd(8); for (let i = 0; i < 16; i++) { const a = r() * 6.28, v = .18 + r() * .25, s = K.sp(.01 + r() * .008, '#f7c1d3', 0, .96, .1, {cast: false}); K.tick(t => { const u = u01(t, t1, t1 + .5); s.visible = u > 0 && u < 1; s.position.set(.02 + Math.cos(a) * v * u * 1.3, .94 + Math.sin(u * PI) * .07, .08 + Math.sin(a) * v * u) }) }
    return va(M, p, [.35, 1.75, 1.55], [.1, 1.45, 1.05], [.04, 1.02, .08], [.03, .97, .08], {fov: 32, sacude: t => t > t1 && t < t1 + .2 ? .018 : 0}) },
  // la mesa entera del cumpleaños: TÚ con cara de susto, BROCK sonriendo, JEN detrás; la cámara entra rápido
  async e7a_mesa(M, p) { const h = await comedor(M, {tu: {expr: 'shock'}, brock: {expr: 'canchera', tramos: [[0, 'sit']]}, jen: {expr: 'neutra'}}); habla(M, h.b, 'canchera'); llaves5(h.K, {x: .04, y: .975, z: .04, s: 1.35, rx: -PI / 2});
    return va(M, p, [1.1, 2.5, 5.2], [.3, 2.0, 3.5], [0, 1.05, -.1], [.1, 1.05, -.1], {fov: 36}) },
  // BROCK en primer plano. v: 'dedo' (dedo en alto) | 'habla' | 'ancho' (él y tu cara) | 'pide' (se inclina a pedir)
  async e7a_brock(M, p) { const v = p.v ?? 'dedo', d = D(p), h = await comedor(M, {tu: {expr: v === 'pide' ? 'shock' : 'preocupada'}, brock: {expr: 'canchera', tramos: [[0, 'sit'], [.01, v === 'habla' || v === 'ancho' ? 'interact-right' : 'sit']]}}), K = h.K;
    const b = h.b, dedo = K.grupo(1.28, 1.08, .52); if (v !== 'ancho') { manoBrock(K, {parent: dedo, s: .38, rz: -1.35, ry: .3}); K.rb(.028, .13, .028, '#e8ad88', 0, .075, 0, {parent: dedo, rad: .012}); pop(K, dedo, .05, .25); K.tick(t => { dedo.position.y = 1.08 + Math.sin(t * 7) * .02; dedo.rotation.z = Math.sin(t * 7) * .06 }) }
    habla(M, b, 'canchera');
    if (v === 'habla') return va(M, p, [-.4, 1.6, 2.4], [-.05, 1.5, 2.05], [1.5, 1.18, .08], [1.5, 1.19, .08], {fov: 32});
    if (v === 'ancho') return va(M, p, [.4, 2.0, 4.4], [-.4, 1.9, 4.0], [0, 1.05, -.1], [0, 1.05, -.1], {fov: 36});
    if (v === 'pide') { suma(b, t => { b.rotation.z = ease(u01(t, .1, d * .5)) * .14 }); return va(M, p, [.2, 1.35, 1.9], [.55, 1.3, 1.4], [1.45, 1.17, .05], [1.48, 1.17, .05], {fov: 32}) }
    return va(M, p, [-.4, 1.62, 2.5], [.05, 1.5, 2.0], [1.45, 1.18, .12], [1.48, 1.19, .1], {fov: 32}) },
  // tu cara sobre la torta. v: 'shock' | 'mira' (mirás hacia JEN) | 'piensa' (se te ilumina la cara) | 'si' (decís que sí)
  async e7a_tu(M, p) { const v = p.v ?? 'shock', d = D(p), h = await comedor(M, {tu: {expr: v === 'si' ? 'feliz' : v === 'mira' ? 'preocupada' : 'shock', tramos: sit}});
    if (v === 'piensa') { cambia(M, h.y, 'neutra', 'wow', d * .45); chispas(h.K, [[-1.85, 1.5, .2], [-1.2, 1.55, .15], [-1.5, 1.68, .1]], d * .45) }
    if (v === 'mira') suma(h.y, t => { h.y.rotation.y = 1.25 + ease(u01(t, .2, d * .6)) * .38 });
    if (v === 'si') suma(h.y, t => { h.y.position.y = ySentado(.48) + Math.abs(Math.sin(t * 7)) * .02 });
    return va(M, p, [.35, 1.55, 2.0], [-.15, 1.45, 1.65], [-1.5, 1.14, .05], [-1.52, 1.15, .05], {fov: 32}) },
  // la alcancía dormida: el frasco de monedas con un gorro de dormir y letras Z que suben
  async e7a_ahorro(M, p) { const K = estudio(M, {fondo: '#5b6fb8'}); const j = lataMonedas(K, {x: 0, y: .752, z: 0, s: 1.15}); K.co(.13, .3, VEND.violeta, .16, 1.17, 0, {rz: -.9}); K.sp(.04, '#ffffff', .3, 1.26, 0);
    rot(K, ['SAVINGS', '$10,000'], .62, .34, {x: -.62, y: 1.0, z: .1, ry: .25, fondo: '#fff1b8'});
    for (let i = 0; i < 4; i++) { const z = rot(K, 'Z', .14, .15, {fondo: '#5b6fb8', col: '#ffffff'}); K.tick(t => { const u = (t * .45 + i * .25) % 1; z.position.set(.22 + u * .45, 1.2 + u * .6, .1); z.scale.setScalar(.5 + u * .9) }) }
    j.scale.setScalar(1.15); return va(M, p, [.5, 1.7, 2.6], [.1, 1.55, 2.1], [-.1, 1.12, 0], [-.08, 1.14, 0], {fov: 32}) },
  // la libreta violeta sobre el mantel. v: 'abre' (la mano de BROCK la abre) | 'circulo' ($2,000 rodeado tres veces) | 'cada' (dibuja el círculo, más cerca) | 'cierra' (se cierra de golpe frente a cámara)
  async e7a_libreta(M, p) { const v = p.v ?? 'circulo', d = D(p), h = await comedor(M, {tu: null, brock: null, jen: null, set: {torta: false, velas: false}}), K = h.K;
    const L = libreta(K, {x: -.01, y: .79, z: .12, pagina: '2000', f: v === 'abre' ? 1 : 0}); h.piezas.platos.forEach(q => { q.visible = false });
    if (v === 'abre') { const m = manoBrock(K, {x: .45, y: .9, z: .3, ry: -.3, s: .6}); K.tick(t => { const u = ease(u01(t, .1, d * .55)); L.cerrar(1 - u); m.position.set(lerp(-.34, .5, u), lerp(1.12, .88, u), .3) }); return va(M, p, [.5, 1.95, 1.5], [.15, 1.8, 1.15], [.02, .8, .1], [.08, .8, .1], {fov: 34}) }
    if (v === 'cierra') { L.pagina('2000', 1); K.tick(t => { const u = u01(t, d * .3, d * .3 + .2); L.cerrar(u * u) }); return va(M, p, [0, 1.75, 1.35], [0, 1.5, .9], [0, .8, .1], [0, .8, .1], {fov: 34, sacude: t => t > d * .3 + .18 && t < d * .3 + .42 ? .022 : 0}) }
    K.tick(t => L.pagina('2000', u01(t, .05, Math.min(1.3, d * .55))));
    if (v === 'cada') return va(M, p, [.34, 1.65, .85], [.24, 1.5, .68], [.2, .8, .22], [.2, .8, .26], {fov: 34});
    return va(M, p, [.55, 1.85, .95], [.3, 1.65, .68], [.2, .8, .12], [.2, .8, .12], {fov: 34}) },
  // JEN junto a la mesa. v: 'clic' (hace clic con la lapicera violeta, sin mirar) | 'torta' (mira la torta) | 'habla' (contesta) | 'platos' (junta los platos sola)
  async e7a_jen(M, p) { const v = p.v ?? 'clic', d = D(p), h = await comedor(M, {tu: {expr: v === 'torta' ? 'preocupada' : 'neutra'}, jen: {expr: 'neutra', tramos: [[0, v === 'platos' || v === 'clic' ? 'interact-right' : 'idle']]}}), K = h.K;
    if (v === 'clic') { const g = K.grupo(.05, 1.12, -.5, {rz: 1.15}); const l = lapicera(K, {parent: g, s: .8}); l.clic(.35); l.clic(.75); l.clic(1.15); for (let i = 0; i < 3; i++) { const c = rot(K, 'click', .16, .08, {x: -.22 + i * .04, y: 1.22 + i * .09, z: -.48, fondo: '#fff8ec', col: VEND.violeta}); c.visible = false; K.tick(t => { c.visible = t > .35 + i * .4 && t < .75 + i * .4 }) }
      return va(M, p, [.75, 1.7, 1.75], [.5, 1.55, 1.35], [.15, 1.12, -.85], [.15, 1.15, -.85], {fov: 32}) }
    if (v === 'platos') { const pl = K.grupo(0, 0, 0); for (let i = 0; i < 3; i++) K.cy(.16, .016, '#ffffff', 0, i * .03, 0, {parent: pl, seg: 24}); lleva(M, h.j, 'right', pl, [.05, .22, .2]); h.piezas.platos[2].visible = false;
      return va(M, p, [.9, 1.85, 2.6], [.35, 1.7, 2.2], [.2, 1.1, -.7], [.25, 1.1, -.7], {fov: 32}) }
    if (v === 'habla') { habla(M, h.j, 'neutra'); return va(M, p, [.75, 1.6, 1.6], [.55, 1.52, 1.2], [.34, 1.18, -.88], [.34, 1.2, -.88], {fov: 30}) }
    suma(h.j, t => { h.j.rotation.x = ease(u01(t, .1, d * .5)) * .1 }); return va(M, p, [-.2, 2.0, 2.9], [.2, 1.8, 2.4], [0, 1.05, -.4], [.05, 1.05, -.45], {fov: 34}) },
  // destellos de los tres costos. v: 'maquina' (la expendedora se abre) | 'calco' (la calcomanía se despega) | 'termo' (el termómetro al rojo) | 'candado' (el candado se cierra)
  async e7a_destello(M, p) { const v = p.v ?? 'maquina', d = D(p), K = estudio(M, {fondo: {maquina: '#5b3f8f', calco: '#3d6fa8', termo: '#a8463c', candado: '#2f6b62'}[v]});
    if (v === 'maquina') { const m = expendedora(K, {x: 0, y: .76, calco: 'vencida'}); K.tick(t => m.abrir(.75 * ease(u01(t, .05, d * .8)))); return va(M, p, [1.4, 2.2, 5.6], [.5, 2.0, 4.4], [0, 1.7, 0], [0, 1.7, 0], {fov: 34}) }
    if (v === 'calco') { const c = calcomania(K, {x: 0, y: 1.25, z: 0, w: .95}); K.tick(t => c.despegar(ease(u01(t, .15, d * .75)) * .85)); return va(M, p, [.6, 1.45, 2.3], [.25, 1.38, 1.9], [0, 1.22, 0], [0, 1.22, 0], {fov: 34}) }
    if (v === 'termo') { const g = termometro(K, {x: 0, y: 1.36, z: 0, s: 1.05}); K.tick(t => g.temp(.2 + .8 * ease(u01(t, 0, d * .65)))); return va(M, p, [.5, 1.5, 2.9], [.2, 1.55, 2.4], [0, 1.32, 0], [0, 1.38, 0], {fov: 32, sacude: t => t > d * .6 ? .006 : 0}) }
    const c = candado(K, {x: 0, y: 1.12, z: .05, s: 2.6, abierto: true}); K.tick(t => c.cerrar(u01(t, d * .3, d * .3 + .12))); return va(M, p, [.45, 1.5, 2.3], [.1, 1.4, 1.75], [0, 1.18, 0], [0, 1.18, 0], {fov: 32, sacude: t => t > d * .3 + .1 && t < d * .3 + .35 ? .018 : 0}) },
};

// ---------------------------------------------------------------- THE PREMISE
const T1 = {
  // el comedor entero: TÚ con la porción en el aire, BROCK recostado, JEN junta los platos sola
  async e7a_comedor(M, p) { const h = await comedor(M, {tu: {expr: 'neutra', tramos: [[0, 'sit']]}, brock: {expr: 'feliz'}, jen: {tramos: [[0, 'interact-right']]}}), K = h.K;
    const pz = K.grupo(-1.14, 1.12, .2); K.rb(.16, .11, .1, '#f7c1d3', 0, 0, 0, {parent: pz, rad: .02}); K.rb(.17, .03, .11, '#fff8f2', 0, .065, 0, {parent: pz, rad: .012}); K.bx(.015, .01, .2, P.acero, -.04, -.06, 0, {parent: pz}); K.tick(t => { pz.position.y = 1.12 + Math.sin(t * 2.4) * .02 });
    h.b.rotation.z = -.12; return va(M, p, [-1.3, 2.55, 6.4], [.5, 2.15, 5.2], [-.15, 1.05, -.4], [.05, 1.05, -.4], {fov: 36}) },
  // la mueblería donde trabajás: sillones con etiquetas de precio y TÚ de chaleco
  async e7a_muebleria(M, p) { const K = kit(M); await cargarFuentes(); luz(M, 'interior', {radio: 7, brillo: .85});
    K.bx(30, .1, 20, '#d6a87a', 0, -.05, 0, {cast: false}); K.bx(30, 8, .2, '#f7d9a8', 0, 4, -2.8, {cast: false}); rot(K, 'FURNITURE STORE', 2.6, .42, {x: 0, y: 2.5, z: -2.66, fondo: '#2f6b62', col: '#ffffff'});
    for (const [x, c] of [[-2.1, '#c4473f'], [1.0, '#3f6fb5'], [3.4, '#6a8f5a']]) { K.rb(1.5, .34, .8, c, x, .25, -1.7, {rad: .1}); K.rb(1.5, .6, .24, c, x, .66, -2.0, {rad: .1}); for (const s of [-1, 1]) K.rb(.22, .5, .8, c, x + s * .72, .4, -1.7, {rad: .09}); rot(K, 'SALE', .36, .2, {x: x + .4, y: .72, z: -1.6, fondo: '#ffd23f'}) }
    PR.planta(K, {x: -3.9, z: -1.6, tipo: 'alta', h: 1.3});
    const y = await TU(M, {x: -.55, y: 0, z: -.7, ry: .35, look: 'casa', expr: 'feliz', tramos: [[0, 'interact-right']]});
    return va(M, p, [1.4, 2.0, 4.8], [.2, 1.75, 3.9], [-.3, 1.05, -1.1], [-.45, 1.05, -1.1], {fov: 36}) },
  // seis años: la lata de monedas se llena y caen seis etiquetas de año
  async e7a_anios(M, p) { const K = estudio(M, {fondo: '#ffd9a0'}), d = D(p), j = lataMonedas(K, {x: 0, y: .752, z: .1, nivel: .1, s: 1.5}); K.tick(t => j.nivel(.1 + .9 * u01(t, 0, d * .85))); lluvia(K, {x: 0, y0: 1.0, y1: 1.9, z: .1, n: 16, ancho: .14});
    for (let i = 0; i < 6; i++) { const c = rot(K, ['YEAR ' + (i + 1)], .34, .16, {x: -.9 + i * .36, y: 1.6 + (i % 2) * .08, z: -.35, fondo: '#fff8ec'}); pop(K, c, .05 + i * d * .11, .25) }
    return va(M, p, [.4, 1.75, 2.9], [-.1, 1.65, 2.5], [0, 1.2, 0], [0, 1.22, 0], {fov: 34}) },
  // muchos sándwiches de casa: bolsa de almuerzo y una torre que crece
  async e7a_sandwich(M, p) { const K = estudio(M, {fondo: '#9bd6c8'}), d = D(p);
    PR.bolsaPapel(K, {x: -.55, y: .752, z: 0, s: 1.6}); rot(K, 'LUNCH', .24, .1, {x: -.55, y: 1.0, z: .13, fondo: '#fff8ec'});
    for (let i = 0; i < 8; i++) { const g = K.grupo(.2 + ((i * 5) % 3 - 1) * .015, .752 + i * .095, .05, {ry: ((i * 3) % 5 - 2) * .1}); K.rb(.36, .03, .3, '#e9c27a', 0, .016, 0, {parent: g, rad: .012}); K.bx(.38, .016, .32, '#6fbf5a', 0, .04, 0, {parent: g}); K.bx(.37, .012, .31, VEND.rojo, 0, .054, 0, {parent: g}); K.rb(.36, .03, .3, '#e9c27a', 0, .075, 0, {parent: g, rad: .012}); cae(K, g, i * d * .08, .7, .3) }
    return va(M, p, [.7, 1.75, 2.9], [.2, 1.65, 2.4], [-.1, 1.15, 0], [-.05, 1.2, 0], {fov: 34}) },
  // BROCK recostado en el sillón. v: 'general' (ojos cerrados, folleto en el pecho) | 'cara' (se acerca a la cara dormida) | 'habla' | 'antifaz' (con antifaz) | 'antifazhabla'
  async e7a_sillon(M, p) { const v = p.v ?? 'general', d = D(p), ant = v.startsWith('antifaz'), h = await setComedor(M, {hora: 'interiorNoche', velas: false}), K = kit(M), m = h.marcas.sillon;
    const b = await BROCK(M, {...m, tramos: sit, expr: v === 'habla' || v === 'antifazhabla' ? 'canchera' : 'ojosCerrados', antifaz: ant, pantuflas: true, folleto: false}); b.rotation.x = -.16;
    if (v === 'habla' || v === 'antifazhabla') habla(M, b, v === 'habla' ? 'canchera' : 'ojosCerrados'); else suma(b, t => { b.position.y = m.y + Math.sin(t * 2.2) * .012 });
    const f = folletoLancha(K, {w: .22, x: m.x + .07, y: 1.02, z: m.z + .31, rx: -.35, rz: -.16, ry: m.ry}); suma(b, t => { f.position.y = 1.0 + Math.sin(t * 2.2) * .012 });
    if (v !== 'habla' && v !== 'antifazhabla') for (let i = 0; i < 3; i++) { const z = rot(K, 'Z', .12, .13, {fondo: '#fff8ec', col: VEND.violeta}); K.tick(t => { const u = (t * .5 + i * .33) % 1; z.position.set(m.x + .3 + u * .4, 1.55 + u * .5, m.z + .3); z.scale.setScalar(.5 + u * .7) }) }
    if (v === 'cara' || v === 'antifazhabla') return va(M, p, [m.x + 1.1, 1.65, .9], [m.x + .8, 1.55, .45], [m.x + .05, 1.2, m.z], [m.x + .05, 1.22, m.z], {fov: 30});
    return va(M, p, [m.x + 1.5, 1.95, 2.0], [m.x + .8, 1.7, 1.4], [m.x, 1.0, m.z], [m.x, 1.02, m.z], {fov: 32}) },
  // el chaleco de once bolsillos: primer plano con un contador que recorre los bolsillos
  async e7a_chaleco(M, p) { const d = D(p), h = await comedor(M, {tu: null, brock: {expr: 'canchera', y: 0, tramos: [[0, 'idle']], x: 1.9, z: .85, ry: -.25}, jen: null}), K = h.K;
    const c = []; for (let i = 1; i <= 11; i++) { const g = rot(K, String(i), .24, .22, {x: 1.25, y: 1.12, z: 1.1, ry: -.2, fondo: '#ffd23f'}); g.visible = false; c.push(g) } K.tick(t => { const n = Math.min(10, Math.floor(u01(t, .1, d * .8) * 11)); c.forEach((g, i) => { g.visible = i === n }) });
    return va(M, p, [1.2, 1.55, 4.0], [1.35, 1.25, 3.2], [1.72, 1.02, .85], [1.72, .98, .85], {fov: 32}) },
  // el folleto de la lancha y la mano de BROCK marcando cuatro veces PASSIVE
  async e7a_passive(M, p) { const K = estudio(M, {fondo: '#f5a596'}), d = D(p); folletoLancha(K, {w: .5, x: -.6, y: 1.12, z: 0, ry: .25, rz: .06});
    for (let i = 0; i < 4; i++) { const c = rot(K, 'PASSIVE', .62, .2, {x: .35 + (i % 2) * .12, y: 1.72 - i * .24, z: .02 * i, rz: (i % 2 ? .07 : -.07), fondo: i % 2 ? '#fff1b8' : '#ffffff', col: VEND.violeta}); pop(K, c, .05 + i * d * .2, .22) }
    for (let i = 0; i < 7; i++) { const v = K.grupo(-.25 + i * .08, .79, .35); K.cy(.012, .1, ['#ff6fa8', '#7fd4ff', '#ffd23f'][i % 3], 0, 0, 0, {parent: v}); K.sp(.012, '#8a8f9a', 0, .065, 0, {parent: v}) }
    return va(M, p, [.3, 1.7, 2.9], [0, 1.55, 2.4], [0, 1.28, 0], [0, 1.25, 0], {fov: 34}) },
  // la plata te espera en una caja: llueven monedas dentro de una máquina
  async e7a_caja(M, p) { const K = estudio(M, {fondo: '#ffd27a'}), d = D(p), m = expendedora(K, {x: 0, y: .76, calco: 'nueva'}); lluvia(K, {x: .33, y0: 2.1, y1: 3.5, z: .5, n: 20, ancho: .1, seed: 5});
    K.tick(t => m.billete(u01(t, d * .55, d * .75))); chispas(K, [[-.65, 2.5, .3], [.68, 2.2, .4], [-.6, 1.4, .5]]);
    rot(K, ['MONEY', 'WAITING'], .7, .34, {x: -.95, y: 1.9, z: .3, ry: .2, fondo: '#ffffff', col: VEND.violeta});
    return va(M, p, [1.2, 2.3, 5.4], [.4, 2.1, 4.3], [-.1, 1.85, 0], [0, 1.85, 0], {fov: 34}) },
  // las cinco máquinas aparecen en fila con su lugar. v: 'arma' (una por una) | 'recorre' (paneo de izquierda a derecha) | 'precio' ($1,600 cada una)
  async e7a_fila(M, p) { const v = p.v ?? 'arma', d = D(p), K = estudio(M, {fondo: '#bfd9f0'}); K.bx(16, .05, 6, '#e6ded2', 0, .73, 0);
    for (let i = 0; i < 5; i++) { const x = (i - 2) * 1.25, g = K.grupo(x, .76, 0); expendedora(K, {parent: g, calco: 'nueva', tipo: i === 1 || i === 3 ? 'snacks' : 'bebidas'}); const et = rot(K, v === 'precio' ? '$1,600' : NOM[i], 1.02, .3, {x, y: 2.95, z: .2, fondo: v === 'precio' ? '#ffd23f' : '#fff8ec'}); const t0 = v === 'arma' ? .05 + i * Math.min(.5, d * .15) : v === 'precio' ? .1 + i * .16 : -1; pop(K, g, t0, .3); pop(K, et, t0 + .1, .25) }
    if (v === 'recorre') return va(M, p, [-3.0, 2.4, 5.2], [2.4, 2.4, 5.2], [-1.7, 1.85, 0], [1.6, 1.85, 0], {fov: 36});
    return va(M, p, [.4, 2.5, 9.0], [0, 2.35, 8.0], [0, 1.8, 0], [0, 1.8, 0], {fov: 34}) },
  // la máquina del motel de la Ruta 66, de noche. v: 'general' | 'cartel'
  async e7a_motel(M, p) { const h = await setMotel(M); await TU(M, {...h.marcas.tu, expr: 'feliz'}); if (p.v === 'cartel') return toma(M, p, 'motel.cartel'); return toma(M, p, 'motel.general', {k: .92}) },
  // el aviso de máquinas usadas publicado: tres precios y el de BROCK en el medio
  async e7a_aviso(M, p) { const K = estudio(M, {fondo: '#7a9fc4'}), d = D(p); hoja(K, ['USED VENDING', 'MACHINES', '$1,200 and up', 'for sale today'], {x: -.55, y: 1.42, w: .95, h: 1.15, ry: .15});
    const m = expendedora(K, {x: .65, y: .76, s: .62, ry: -.3, calco: 'nueva'}); const et = rot(K, '$1,600', .5, .24, {x: .65, y: 2.14, z: .2, fondo: '#ffd23f'}); pop(K, et, d * .35, .3);
    return va(M, p, [.6, 1.9, 3.5], [0, 1.75, 3.0], [0, 1.42, 0], [0, 1.45, 0], {fov: 34}) },
  // la máquina promedio según el censo: planilla al lado de una expendedora. v: 'maquina' | 'planilla'
  async e7a_censo(M, p) { const v = p.v ?? 'maquina', d = D(p), K = estudio(M, {fondo: '#c7a4e8'}); const m = expendedora(K, {x: -.95, y: .76, calco: 'nueva', tipo: 'snacks'}); m.caer(d * .3);
    const h = hoja(K, ['INDUSTRY', 'CENSUS', 'average', 'machine'], {x: .22, y: 1.6, w: .82, h: 1.0, ry: -.1}); pop(K, h, .05, .3); portapapeles(K, {x: 1.25, y: 1.0, z: .15, rz: -.15});
    if (v === 'planilla') return va(M, p, [.9, 1.85, 2.7], [.55, 1.75, 2.3], [.4, 1.58, 0], [.4, 1.6, 0], {fov: 34});
    return va(M, p, [1.1, 2.3, 5.4], [.3, 2.1, 4.6], [-.25, 1.7, 0], [-.2, 1.7, 0], {fov: 34}) },
  // TÚ firma la servilleta sobre la mesa
  async e7a_firma(M, p) { const d = D(p), h = await comedor(M, {tu: null, brock: null, jen: null, set: {torta: false, velas: false}}), K = h.K; h.piezas.platos.forEach(q => { q.visible = false });
    const s = servilletaNota(K, {x: 0, y: .782, z: .12, w: .5, texto: 'YES!', f: 0}); const m = mano(K, {x: .2, y: .92, z: .2, ry: -.7, rz: .15, s: .65}), l = K.grupo(0, 0, 0, {rz: 1.1}); lapicera(K, {parent: l, s: .7});
    K.tick(t => { const u = u01(t, .15, d * .7); s.escribir(u, 'YES!'); const x = lerp(-.16, .17, u), yy = .16 + Math.sin(t * 22) * .025; m.position.set(x + .19, .93, yy + .17); l.position.set(x + .04, .9, yy) });
    return va(M, p, [.15, 1.9, 1.25], [0, 1.7, .95], [.03, .8, .12], [.03, .8, .12], {fov: 34}) },
  // BROCK dobla la servilleta y la guarda en uno de los once bolsillos
  async e7a_bolsillo(M, p) { const d = D(p), h = await comedor(M, {tu: null, brock: {expr: 'canchera', y: 0, tramos: [[0, 'idle']], x: 1.9, z: .85, ry: -.2, folleto: false}, jen: null}), K = h.K;
    const s = K.grupo(0, 0, 0); K.rb(.16, .13, .012, '#fffaf0', 0, 0, 0, {parent: s, rad: .004}); rot(K, 'YES!', .13, .07, {parent: s, z: .012, col: VEND.violeta, fondo: '#fffaf0'}); const m = manoBrock(K, {s: .36});
    K.tick(t => { const u = ease(u01(t, .2, d * .65)), x = lerp(1.3, 1.83, u), yy = lerp(.92, .82, u), z = lerp(1.55, 1.05, u); s.position.set(x, yy, z); s.scale.set(1 - .35 * u, 1 - .45 * u, 1); s.visible = t < d * .75; m.position.set(x - .12 - u01(t, d * .68, d) * .25, yy, z + .03); m.rotation.y = PI });
    return va(M, p, [1.2, 1.55, 3.9], [1.45, 1.3, 3.1], [1.75, 1.05, .9], [1.78, 1.0, .9], {fov: 32}) },
};

// ---------------------------------------------------------------- LEVEL 1 · THE HANDOVER
const T2 = {
  // garaje, mañana fría. v: 'entrega' (BROCK en pantuflas con las llaves) | 'camioneta' (señala tu camioneta) | 'reposera' (se sienta) | 'clase' (da la clase con un dedo) | 'nuestro' (tu cara: "¿nuestro?") | 'general' (para la nivel)
  async e7a_garaje(M, p) { const v = p.v ?? 'entrega', d = D(p), h = await setGaraje(M), K = kit(M), sentado = v === 'reposera' || v === 'clase';
    const b = await BROCK(M, {...(sentado ? h.marcas.reposera : h.marcas.brock), tramos: sentado ? sit : [[0, v === 'camioneta' ? 'interact-left' : v === 'entrega' ? 'interact-right' : 'idle']], pantuflas: true, expr: 'feliz', folleto: v !== 'clase'});
    const y = await TU(M, {...h.marcas.tu, expr: v === 'nuestro' ? 'shock' : 'neutra'}); habla(M, b, 'feliz'); if (v === 'nuestro') habla(M, y, 'shock');
    if (v === 'entrega') { const ll = llaves5(K, {s: 1.5}); lleva(M, b, 'right', ll, [-.05, .02, .2]); const L = libreta(K, {x: .02, y: .92, z: -.55, s: .5, rx: .9, cerrada: true}); return va(M, p, [1.7, 1.9, 3.4], [.9, 1.6, 2.2], [.1, 1.0, -.9], [.15, 1.02, -1.0], {fov: 34}) }
    if (v === 'camioneta') return va(M, p, [1.7, 2.5, 6.8], [.4, 2.3, 5.8], [-.9, 1.05, .1], [-1.2, 1.0, .4], {fov: 38});
    if (v === 'nuestro') return va(M, p, [1.1, 1.55, 1.9], [.7, 1.48, 1.45], [-.35, 1.16, -.2], [-.35, 1.18, -.2], {fov: 30});
    if (v === 'reposera') { suma(b, t => { b.position.y = h.marcas.reposera.y + .35 * (1 - ease(u01(t, 0, d * .35))) }); return toma(M, p, 'garaje.reposera', {k: 1.15}) }
    if (v === 'clase') { const dd = K.grupo(1.3, .98, -.25); manoBrock(K, {parent: dd, s: .34, rz: -1.4}); K.rb(.025, .12, .025, '#e8ad88', 0, .07, 0, {parent: dd, rad: .01}); K.tick(t => { dd.rotation.z = Math.sin(t * 8) * .18 }); const uno = rot(K, 'RULE 1', .42, .2, {x: 2.3, y: 1.55, z: -.9, fondo: '#ffd23f'}), dos = rot(K, 'RULE 2', .42, .2, {x: 2.3, y: 1.55, z: -.89, fondo: '#ff8a2a'}); pop(K, uno, .2); pop(K, dos, d * .62); return va(M, p, [.6, 1.65, 2.2], [1.1, 1.5, 1.6], [1.8, 1.05, -.7], [1.78, 1.07, -.7], {fov: 34}) }
    return va(M, p, [2.4, 2.8, 8.4], [1.0, 2.3, 6.6], [-.2, 1.1, -.9], [0, 1.1, -1], {fov: 38}) },
  // inserto: las llaves, la libreta y las monedas que BROCK promete
  async e7a_herencia(M, p) { const K = estudio(M, {fondo: '#d9c1a0'}), d = D(p); libreta(K, {x: -.15, y: .752, z: .0, pagina: 'notas', cerrada: true, ry: .15}); const ll = llaves5(K, {x: .5, y: .79, z: -.1, s: 2.2, rx: -PI / 2}); cae(K, ll, .05, .7, .4);
    for (let i = 0; i < 10; i++) { const q = moneda(K, {x: -.6 + ((i * 7) % 5) * .06, y: .76 + (i % 3) * .01, z: .3 + ((i * 3) % 4) * .05, s: 1.4}); cae(K, q, d * .3 + i * .07, .6, .35) }
    const e = calcomania(K, {x: .1, y: 1.1, z: -.4, w: .55, estado: 'nueva'}); pop(K, e, .1, .3);
    return va(M, p, [.4, 2.25, 2.4], [.05, 2.05, 2.0], [0, .95, 0], [0, .92, 0], {fov: 34}) },
  // el teléfono del banco: salen $8,000 y quedan $2,000
  async e7a_banco(M, p) { const K = estudio(M, {fondo: '#3d4a6a'}), d = D(p), c = celular(K, {x: 0, y: 1.58, z: 0, s: 1.0}); c.chat({nombre: 'MY BANK', globos: ['Balance: $10,000']}); K.tick(t => { if (t > .25) c.chat({nombre: 'MY BANK', globos: ['Sent to Brock: −$8,000', 'Balance: $2,000']}) });
    for (let i = 0; i < 7; i++) { const b = K.grupo(0, 0, 0); billete100(K, {parent: b, rx: PI / 2, s: 1.2}); const t0 = .35 + i * .12; K.tick(t => { const u = u01(t, t0, t0 + .7); b.visible = u > 0 && u < 1; b.position.set(-.35 - u * 1.6, 1.4 + Math.sin(u * PI) * .35, .2); b.rotation.z = u * 3 + i }) }
    return va(M, p, [.4, 1.75, 3.4], [.05, 1.68, 2.9], [0, 1.6, 0], [0, 1.64, 0], {fov: 30}) },
  // "traeme un Snickers": la barra de chocolate cae en la mano de BROCK desde la reposera
  async e7a_barra(M, p) { const d = D(p), h = await setGaraje(M), K = kit(M); const b = await BROCK(M, {...h.marcas.reposera, tramos: sit, pantuflas: true, expr: 'feliz', folleto: false}); habla(M, b, 'feliz');
    const s = K.grupo(0, 0, 0, {rz: .3}); K.rb(.26, .085, .045, '#5a3a24', 0, 0, 0, {parent: s, rad: .02}); rot(K, 'SNACK', .18, .07, {parent: s, z: .04, fondo: VEND.azul, col: '#ffffff'}); K.tick(t => { const u = u01(t, .2, d * .5); s.position.set(1.3, lerp(1.9, .82, u * u), -.25) });
    return va(M, p, [.7, 1.6, 2.0], [1.0, 1.45, 1.5], [1.65, 1.05, -.6], [1.65, 1.02, -.6], {fov: 34}) },
  // los gastos de arranque. v: 'llc' (certificado) | 'permiso' (permiso de impuestos) | 'stock' (cajas de latas) | 'carro' (carretilla y candados) | 'queda' (lo que sobra en la lata)
  async e7a_arranque(M, p) { const v = p.v ?? 'llc', d = D(p), K = estudio(M, {fondo: {llc: '#5b7fa8', permiso: '#6a8f5a', stock: '#c4473f', carro: '#8a6a9f', queda: '#d9a066'}[v]});
    if (v === 'llc') { const h = hoja(K, ['OKLAHOMA', 'LLC', 'CERTIFICATE', '$100'], {x: -.1, y: 1.42, w: .9, h: 1.1, ry: .12}); cae(K, h, 0, .8, .35); const s = K.cy(.12, .05, VEND.rojo, .35, 1.0, .08, {rx: PI / 2, e: VEND.rojo, ei: .3}); pop(K, s, d * .45, .25); return va(M, p, [.5, 1.75, 3.2], [.15, 1.62, 2.7], [0, 1.38, 0], [0, 1.4, 0], {fov: 34, sacude: t => t > d * .45 && t < d * .45 + .2 ? .012 : 0}) }
    if (v === 'permiso') { const h = hoja(K, ['SALES TAX', 'PERMIT', 'VENDOR', '$20'], {x: .05, y: 1.42, w: .9, h: 1.1, ry: -.18}); cae(K, h, 0, .8, .35); return va(M, p, [-.6, 1.8, 3.2], [-.2, 1.65, 2.7], [0, 1.38, 0], [0, 1.4, 0], {fov: 34}) }
    if (v === 'stock') { let i = 0; for (let f = 0; f < 4; f++) for (let c = 0; c < 3; c++) { const g = cajaLatas(K, {x: -.55 + c * .55, y: .752 + f * .2, z: 0, color: [VEND.rojo, VEND.naranja, VEND.turquesa][(f + c) % 3]}); cae(K, g, i++ * d * .055, .9, .3) } return va(M, p, [.9, 2.0, 3.4], [.3, 1.85, 2.9], [0, 1.2, 0], [0, 1.22, 0], {fov: 34}) }
    if (v === 'carro') { const c = carretilla(K, {x: -.3, y: .77, z: 0, ry: .35}); cae(K, c, 0, 1.0, .4); for (let i = 0; i < 3; i++) { const q = candado(K, {x: .35 + i * .28, y: .86, z: .2, s: 1.2, abierto: true}); cae(K, q, .3 + i * .18, .8, .3); K.tick(t => q.cerrar(u01(t, d * .55 + i * .15, d * .55 + i * .15 + .1))) } return va(M, p, [.7, 2.0, 3.6], [.2, 1.85, 3.0], [.05, 1.35, 0], [.05, 1.35, 0], {fov: 34}) }
    const j = lataMonedas(K, {x: -.2, y: .752, z: .1, nivel: .55}); for (let i = 0; i < 4; i++) billete100(K, {x: .35 + (i % 2) * .05, y: .755 + i * .012, z: .15, ry: -.3 + i * .14, s: 1.2}); rot(K, ['LEFT', '$1,170'], .6, .36, {x: .05, y: 1.5, z: -.2, fondo: '#ffd23f'});
    return va(M, p, [.6, 1.9, 2.8], [.2, 1.75, 2.35], [0, 1.15, 0], [0, 1.17, 0], {fov: 34}) },
  // depósito mayorista: TÚ empuja el carro con las torres de latas
  async e7a_deposito(M, p) { const d = D(p), h = await setDeposito(M); const y = await TU(M, {x: -.55, y: 0, z: .15, ry: PI / 2, expr: 'canchera', tramos: [[0, 'walk']]});
    suma(y, t => { const u = u01(t, 0, d); y.position.x = -1.5 + u * 1.5; h.piezas.carro.position.x = -.45 + u * 1.5 });
    return va(M, p, [2.9, 2.0, 4.4], [1.9, 1.75, 3.4], [-.2, 1.0, 0], [.4, 1.0, 0], {fov: 36}) },
  // la lata: v: 'costo' (una lata de Coke con su etiqueta $0.53) | 'venta' (la máquina la vende a $1.50)
  async e7a_lata(M, p) { const v = p.v ?? 'costo', d = D(p), K = estudio(M, {fondo: v === 'costo' ? '#d9e4f0' : '#ffd27a'});
    if (v === 'costo') { for (let i = 0; i < 2; i++) cajaLatas(K, {x: -.75 + i * .08, y: .752 + i * .2, z: -.35}); const l = lata(K, {x: .05, y: .752, z: .25, s: 2.6}); K.tick(t => { l.rotation.y = t * 1.2 }); const e = rot(K, '$0.53', .5, .25, {x: .55, y: 1.35, z: .2, rz: -.08, fondo: '#ffd23f'}); pop(K, e, .1); return va(M, p, [.6, 1.65, 2.5], [.25, 1.5, 2.1], [.15, 1.08, 0], [.15, 1.1, 0], {fov: 34}) }
    const m = expendedora(K, {x: -.35, y: .76, calco: 'nueva'}); m.caer(d * .25); const e = rot(K, '$1.50', .62, .32, {x: .75, y: 2.0, z: .35, rz: -.08, fondo: '#ffd23f'}); pop(K, e, d * .3); chispas(K, [[.45, 2.35, .4], [1.1, 2.3, .4], [1.05, 1.65, .4]], d * .35);
    return va(M, p, [1.3, 2.2, 5.0], [.5, 1.95, 4.1], [0, 1.65, 0], [0, 1.65, 0], {fov: 34}) },
  // en el estacionamiento hacés la cuenta en el aire y te sentís una genia (la camioneta cargada de latas)
  async e7a_genia(M, p) { const d = D(p), h = await setGaraje(M, {carga: 'latas'}), K = kit(M); const y = await TU(M, {x: -.2, y: 0, z: 1.6, ry: .35, expr: 'wow', tramos: [[0, 'idle'], [d * .5, 'emote-yes']]}); cambia(M, y, 'neutra', 'canchera', d * .45);
    const c = rot(K, ['$1.50 − $0.53', '= GENIUS?'], .82, .42, {x: .65, y: 1.78, z: 1.5, ry: .25, fondo: '#fff8ec', col: VEND.violeta}); pop(K, c, d * .25); chispas(K, [[-.6, 1.72, 1.7], [.25, 1.95, 1.7]], d * .5);
    return va(M, p, [1.3, 1.8, 5.0], [.7, 1.65, 4.3], [.15, 1.2, 1.4], [.15, 1.22, 1.4], {fov: 34}) },
  // mapa de Tulsa: la camioneta recorre los cinco pines. v: 'tulsa' (cartel y ruta 66) | 'ruta' | 'siguiente'
  async e7a_mapa(M, p) { const v = p.v ?? 'ruta', d = D(p), h = await setMapaTulsa(M, {pines: v === 'tulsa' ? 0 : 5, camion: v !== 'tulsa'}), c = h.piezas.camion;
    if (v === 'tulsa') return va(M, p, [1.0, 5.4, 6.6], [.2, 3.0, 3.4], [0, 0, -.6], [0, .4, -2.4], {fov: 38});
    kit(M).tick(t => c.en(v === 'ruta' ? u01(t, 0, d) : .35 + .55 * u01(t, 0, d)));
    return toma(M, p, v === 'ruta' ? 'mapa.general' : 'mapa.ruta') },
  // la rutina del sábado en primer plano. v: 'abrir' | 'contar' | 'llenar' | 'limpiar' | 'cerrar'
  async e7a_rutina(M, p) { const v = p.v ?? 'abrir', d = D(p), K = estudio(M, {fondo: {abrir: '#7fc4e8', contar: '#f5b83d', llenar: '#e8766a', limpiar: '#9bd6c8', cerrar: '#8a6a9f'}[v]});
    if (v === 'contar') { for (let i = 0; i < 5; i++) for (let k = 0; k <= i + 1; k++) { const q = moneda(K, {x: -.5 + i * .24, y: .752 + k * .02, z: .1, s: 1.8}); cae(K, q, (i * 2 + k) * d * .04, .35, .18) } mano(K, {x: .68, y: .95, z: .25, ry: -.35}); return va(M, p, [.5, 1.9, 2.1], [.2, 1.75, 1.8], [0, .85, .05], [0, .86, .05], {fov: 34}) }
    const m = expendedora(K, {x: 0, y: .76, calco: 'nueva'});
    if (v === 'abrir') { K.tick(t => m.abrir(ease(u01(t, 0, d * .8)))); mano(K, {x: .75, y: 1.5, z: .75, ry: -.6}); return va(M, p, [1.4, 2.2, 4.6], [.9, 2.0, 4.0], [0, 1.65, 0], [0, 1.65, 0], {fov: 34}) }
    if (v === 'llenar') { m.abrir(.85); m.vaciar(6); K.tick(t => m.vaciar(6 - Math.floor(u01(t, 0, d * .85) * 6.9))); const l = lata(K, {s: 1.6}), mm = mano(K, {ry: -.8, s: .8}); K.tick(t => { const u = (t * 2.2) % 1; l.position.set(lerp(.7, .05, u), 1.75, lerp(1.2, .45, u)); mm.position.set(lerp(.82, .17, u), 1.82, lerp(1.3, .55, u)) }); return va(M, p, [1.3, 2.3, 4.4], [.9, 2.15, 3.9], [0, 1.75, .1], [0, 1.75, .1], {fov: 34}) }
    if (v === 'limpiar') { const pano = K.grupo(0, 0, 0); K.rb(.26, .2, .06, '#ffd23f', 0, 0, 0, {parent: pano, rad: .03}); const mm = mano(K, {ry: -1.0, s: .8}); K.tick(t => { const x = -.25 + Math.sin(t * 9) * .22, y = 1.95 - u01(t, 0, d) * .45; pano.position.set(x, y, .46); mm.position.set(x + .1, y - .02, .58) }); chispas(K, [[-.5, 2.25, .5], [.15, 2.1, .5], [-.35, 1.65, .5]], .2); return va(M, p, [.6, 2.1, 3.4], [.2, 2.0, 2.9], [-.05, 1.8, 0], [-.05, 1.8, 0], {fov: 34}) }
    const q = candado(K, {x: .33, y: 1.35, z: .52, s: 1.5, abierto: true}); K.tick(t => q.cerrar(u01(t, d * .35, d * .35 + .1))); mano(K, {x: .58, y: 1.35, z: .62, ry: -.6, s: .8}); return va(M, p, [1.1, 1.8, 2.7], [.8, 1.62, 2.1], [.3, 1.38, .3], [.32, 1.36, .35], {fov: 34, sacude: t => t > d * .35 + .08 && t < d * .35 + .25 ? .012 : 0}) },
  // la mesa de la cocina de noche. v: 'lata' (apilás monedas en la lata de café) | 'billetes' (alisás billetes contra el borde) | 'llama' (llamás a Brock)
  async e7a_cocina(M, p) { const v = p.v ?? 'lata', d = D(p), h = await setCocina(M), K = kit(M);
    const y = await TU(M, {...h.marcas.tu, look: 'casa', tramos: v === 'llama' ? sit : [[0, 'sit'], [.01, 'interact-right']], expr: v === 'llama' ? 'preocupada' : 'cansada'});
    const j = lataMonedas(K, {x: -.4, y: .752, z: .1, nivel: .2});
    if (v === 'llama') { j.nivel(.75); const c = K.grupo(0, 0, 0); K.rb(.09, .17, .025, '#22252f', 0, 0, 0, {parent: c, rad: .012}); lleva(M, y, 'right', c, [.02, .14, .1]); habla(M, y, 'preocupada'); const t = rot(K, ['BROCK', 'calling…'], .5, .27, {x: -.5, y: 1.58, z: -.35, fondo: '#2c3350', col: '#ffffff'}); pop(K, t, .15); K.tick(s => { t.rotation.z = Math.sin(s * 22) * .04 * (s % 1 < .4 ? 1 : 0) }); return va(M, p, [1.0, 1.75, 2.4], [.65, 1.65, 1.95], [.1, 1.15, -.35], [.1, 1.17, -.35], {fov: 34}) }
    if (v === 'billetes') { const b = K.grupo(0, 0, 0); billete100(K, {parent: b, s: 1.2}); const m = mano(K, {ry: -1.3, s: .7}); K.tick(t => { const u = (t * 1.1) % 1; b.position.set(.15, .765, lerp(.05, .38, ease(u))); m.position.set(.18, .84, lerp(.15, .5, ease(u))) }); for (let i = 0; i < 5; i++) billete100(K, {x: .58, y: .755 + i * .012, z: .05, ry: -.4 + i * .18}); return va(M, p, [.8, 1.75, 1.75], [.5, 1.6, 1.45], [.15, .8, .15], [.15, .8, .15], {fov: 34}) }
    K.tick(t => j.nivel(.2 + .75 * u01(t, 0, d * .9))); lluvia(K, {x: -.4, y0: 1.0, y1: 1.5, z: .1, n: 14, ancho: .14, seed: 9}); for (let i = 0; i < 4; i++) for (let k = 0; k < 5 - i; k++) moneda(K, {x: .0 + i * .11, y: .752 + k * .012, z: .25, s: 1.2});
    return va(M, p, [.9, 1.9, 2.5], [.5, 1.7, 2.0], [-.1, .98, -.05], [-.15, .96, 0], {fov: 34}) },
};

// ---------------------------------------------------------------- LEVEL 2 · THE STICKER
async function lavadero(M, {tu = {}, pruitt = {}, set = {}} = {}) { const s = await setLavanderia(M, set), m = s.marcas, K = kit(M);
  const y = tu ? await TU(M, {...m.tu, expr: 'preocupada', ...tu}) : null;
  const pr = pruitt ? await PRUITT(M, {...m.pruitt, ...pruitt}) : null;
  return {...s, y, pr, K} }
const T3 = {
  // lavadero. v: 'tambores' (los tambores giran) | 'rodilla' (PRUITT de rodillas mira con lupa) | 'entra' (general con TÚ)
  async e7a_lavado(M, p) { const v = p.v ?? 'tambores', d = D(p), h = await lavadero(M, {tu: v === 'entra' ? {tramos: [[0, 'walk'], [d * .5, 'idle']]} : null, pruitt: v === 'tambores' ? null : {x: 1.5, z: -1.3, ry: -2.3, tramos: [[0, 'sit']], y: 0}}), K = h.K;
    if (h.pr) { const g = K.grupo(1.32, 1.22, -1.55, {ry: -.5}); K.to(.1, .018, '#2b2f3d', 0, 0, 0, {parent: g}); K.cy(.095, .008, K.mat('#cfe8ff', {op: .35, r: .05}), 0, 0, 0, {parent: g, rx: PI / 2, cast: false}); K.rb(.035, .16, .03, '#6b4a3a', .09, -.13, 0, {parent: g, rz: .6, rad: .012}); K.tick(t => { g.position.x = 1.3 + Math.sin(t * 2.5) * .08 }); portapapeles(K, {x: 2.2, y: .2, z: -1.0, rx: -1.3, s: .9}) }
    if (v === 'tambores') return va(M, p, [-1.0, 1.6, 2.6], [-2.2, 1.35, 1.3], [-1.6, .85, -2.0], [-2.1, .85, -2.1], {fov: 38});
    if (v === 'entra') { suma(h.y, t => { h.y.position.x = lerp(-1.9, -.45, u01(t, 0, d * .5)) }); return toma(M, p, 'lavanderia.general') }
    return va(M, p, [-.2, 1.7, 1.5], [.3, 1.55, 1.0], [1.25, 1.02, -1.75], [1.3, 1.02, -1.75], {fov: 34}) },
  // la calcomanía vencida. v: 'calco' (primer plano en la máquina) | 'nueva' (la calcomanía válida: $75 por año) | 'meses' (julio a junio) | 'impuesto' (monedas de las ventas: es todo lo que cobra el estado)
  async e7a_calco(M, p) { const v = p.v ?? 'calco', d = D(p);
    if (v === 'calco') { const h = await lavadero(M, {tu: null, pruitt: null}); return toma(M, p, 'lavanderia.calco') }
    const K = estudio(M, {fondo: {nueva: '#3d6fa8', meses: '#6a8f5a', impuesto: '#8a6a9f'}[v]});
    if (v === 'nueva') { const c = calcomania(K, {x: 0, y: 1.35, z: 0, w: 1.05, estado: 'nueva'}); pop(K, c, .05, .35); const e = rot(K, '$75 A YEAR', .85, .26, {x: 0, y: .92, z: .15, fondo: '#ffd23f'}); pop(K, e, d * .4); return va(M, p, [.6, 1.6, 2.8], [.15, 1.45, 2.3], [0, 1.25, 0], [0, 1.25, 0], {fov: 34}) }
    if (v === 'meses') { ['JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC', 'JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN'].forEach((m, i) => { const c = rot(K, m, .3, .24, {x: (i % 6 - 2.5) * .34, y: 1.62 - Math.floor(i / 6) * .3, z: 0, fondo: i === 0 || i === 11 ? '#ffd23f' : '#ffffff'}); pop(K, c, .05 + i * d * .045, .2) }); const e = calcomania(K, {x: 0, y: .98, z: .2, w: .4, estado: 'nueva'}); return va(M, p, [.5, 1.7, 3.5], [-.1, 1.55, 3.0], [0, 1.35, 0], [0, 1.35, 0], {fov: 34}) }
    const m = expendedora(K, {x: -.6, y: .76, calco: 'nueva', tipo: 'snacks'}); lluvia(K, {x: -.27, y0: 2.1, y1: 3.4, z: .5, n: 14, ancho: .1, seed: 12});
    const a = rot(K, ['STATE DECAL', 'PAID'], .8, .36, {x: .7, y: 2.15, z: .2, fondo: '#fff1b8'}), b = rot(K, ['SALES TAX', 'ON SALES: $0'], .8, .36, {x: .7, y: 1.6, z: .2, fondo: '#ffffff'}); pop(K, a, .1); pop(K, b, d * .35);
    return va(M, p, [1.2, 2.3, 5.4], [.4, 2.1, 4.5], [0, 1.75, 0], [0, 1.75, 0], {fov: 34}) },
  // PRUITT habla. v: 'decal' (señala la calcomanía) | 'rollo' (enrolla el precinto en el dedo) | 'lista' (pide la lista) | 'cartel' (nadie lee el sticker)
  async e7a_pruitt(M, p) { const v = p.v ?? 'decal', d = D(p), h = await lavadero(M, {tu: null, pruitt: {ry: -.35, expr: 'neutra', tramos: [[0, v === 'rollo' ? 'interact-right' : 'idle']], rollo: v !== 'rollo'}}), K = h.K; habla(M, h.pr, 'neutra');
    if (v === 'rollo') { const r = rolloPrecinto(K, {s: 1.1}); lleva(M, h.pr, 'right', r, [-.04, .04, .14]); K.tick(t => { r.rotation.z = t * 5 }) }
    else { const c = portapapeles(K, {s: .8}); lleva(M, h.pr, 'left', c, [.02, .02, .16]) }
    if (v === 'lista') return va(M, p, [.7, 1.45, 1.25], [1.1, 1.4, .8], [1.9, 1.1, -1.25], [1.9, 1.12, -1.25], {fov: 32});
    if (v === 'cartel') return va(M, p, [1.25, 1.5, 1.35], [1.45, 1.45, 1.0], [1.9, 1.17, -1.25], [1.9, 1.19, -1.25], {fov: 32});
    return toma(M, p, 'lavanderia.pruitt', {k: 1.1}) },
  // tu cara en el lavadero. v: 'duena' (¿usted es la dueña?) | 'papitas' (con la bolsa de papitas, mirás a los costados) | 'shock' (al ver el total)
  async e7a_duena(M, p) { const v = p.v ?? 'duena', d = D(p), h = await lavadero(M, {tu: {ry: .35, expr: v === 'shock' ? 'shock' : 'preocupada'}, pruitt: null}), K = h.K;
    if (v === 'papitas') { const b = K.grupo(0, 0, 0); K.rb(.2, .27, .08, VEND.oro, 0, 0, 0, {parent: b, rad: .04}); rot(K, 'CHIPS', .16, .09, {parent: b, z: .06, fondo: VEND.rojo, col: '#ffffff'}); lleva(M, h.y, 'right', b, [-.02, .06, .14]); suma(h.y, t => { h.y.rotation.y = .35 + Math.sin(t * 4.5) * .45 }) }
    return va(M, p, [.5, 1.6, 2.0], [.15, 1.5, 1.5], [-.45, 1.13, -1.15], [-.45, 1.15, -1.15], {fov: 32}) },
  // el precinto rojo cruza la ranura de las monedas
  async e7a_sella(M, p) { const d = D(p), h = await lavadero(M, {tu: null, pruitt: null}), K = h.K, m = h.piezas.maquina; K.tick(t => m.sellar(ease(u01(t, .15, d * .55))));
    const mm = mano(K, {manga: '#cfe6ff', piel: '#c98a62', s: .5}); K.tick(t => { const u = ease(u01(t, .15, d * .55)); mm.position.set(lerp(1.1, 1.42, u), lerp(1.36, 1.25, u), -1.68); mm.rotation.y = -.45 });
    return va(M, p, [1.2, 1.5, .0], [1.15, 1.38, -.6], [1.2, 1.28, -1.85], [1.23, 1.28, -1.85], {fov: 30, sacude: t => t > d * .55 && t < d * .55 + .2 ? .012 : 0}) },
  // las cinco máquinas y sus calcomanías. v: 'numeros' (la lista de PRUITT: cinco máquinas) | 'multa' (cada una con +$100) | 'tilda' (se tildan las cinco en rojo) | 'sellada' (la del lavadero sigue sellada)
  async e7a_cinco(M, p) { const v = p.v ?? 'numeros', d = D(p);
    if (v === 'sellada') { const h = await lavadero(M, {tu: null, pruitt: null, set: {precinto: 1}}); const c = rot(h.K, 'OUT OF ORDER', .62, .2, {x: .75, y: 1.0, z: -1.74, fondo: '#fff8ec', col: VEND.rojo, rz: -.06}); pop(h.K, c, d * .35); return toma(M, p, 'lavanderia.maquina') }
    const K = estudio(M, {fondo: v === 'multa' ? '#a8463c' : '#d9c1a0'});
    for (let i = 0; i < 5; i++) { const x = (i - 2) * .52, y = 1.4 + (v === 'numeros' ? 0 : .05); const c = calcomania(K, {x, y, z: 0, w: .45, estado: 'vencida'}); const n = rot(K, '#' + (i + 1), .3, .2, {x, y: y + .34, z: .02, fondo: '#fff8ec'}); const t0 = .05 + i * d * .12; pop(K, c, t0, .25); pop(K, n, t0, .25);
      if (v === 'multa') { const e = rot(K, '+$100', .42, .2, {x, y: 1.0, z: .15, fondo: '#ffd23f'}); pop(K, e, d * .3 + i * .15) } else { const ok = K.grupo(x, 1.02, .15); for (const s of [-1, 1]) K.rb(.22, .055, .04, VEND.rojo, 0, 0, 0, {parent: ok, rz: s * .75, rad: .012}); pop(K, ok, d * .35 + i * d * .09, .2) } }
    const dx = v === 'tilda' ? .4 : 0, dz = v === 'tilda' ? .45 : 0; return va(M, p, [.35 + dx, 1.55, 3.5 + dz], [dx, 1.45, 2.95 + dz], [dx, 1.33, 0], [dx, 1.33, 0], {fov: 36}) },
  // TÚ en la vereda con el teléfono al oído. v: 'llama' | 'corta'
  async e7a_vereda(M, p) { const d = D(p), h = await setVereda(M, {auto: null}), K = kit(M); const y = await TU(M, {x: .35, y: .03, z: .85, ry: .35, expr: 'preocupada', tramos: [[0, 'idle']]});
    const c = K.grupo(0, 0, 0); K.rb(.09, .17, .03, '#22252f', 0, 0, 0, {parent: c, rad: .012}); lleva(M, y, 'right', c, [.08, .32, .08]); if (p.v === 'corta') cambia(M, y, 'neutra', 'cansada', d * .5); else habla(M, y, 'preocupada');
    return va(M, p, [1.4, 1.7, 3.8], [.9, 1.55, 3.0], [.35, 1.06, .85], [.35, 1.08, .85], {fov: 32}) },
  // pegás la calcomanía nueva y la alisás con el pulgar, lento
  async e7a_pega(M, p) { const d = D(p), K = estudio(M, {fondo: '#7fc4e8'}); const m = expendedora(K, {x: -.3, y: .76, tipo: 'snacks', calco: null, s: 1.0});
    const c = calcomania(K, {x: .04, y: 2.36, z: .42, w: .3, estado: 'nueva'}); const mm = mano(K, {ry: -1.1, rz: -.65, s: .5});
    K.tick(t => { const u = ease(u01(t, 0, d * .3)), w = u01(t, d * .35, d * .95); c.position.z = lerp(.75, .42, u); mm.position.set(w > 0 ? lerp(-.02, .16, w) : .18, w > 0 ? 2.24 + Math.sin(w * PI * 3) * .012 : 2.2, w > 0 ? .5 : lerp(.85, .52, u)) });
    return va(M, p, [.75, 2.55, 2.4], [.35, 2.42, 1.85], [.02, 2.3, .4], [.02, 2.33, .4], {fov: 30}) },
  // esa noche leés todas tus calcomanías. v: 'lee' (con lupa en la cocina) | 'tostadora' (hasta la de la tostadora)
  async e7a_lee(M, p) { const v = p.v ?? 'lee', d = D(p);
    if (v === 'lee') { const h = await setCocina(M), K = kit(M); const y = await TU(M, {...h.marcas.tu, look: 'casa', tramos: [[0, 'sit'], [.01, 'interact-right']], expr: 'preocupada'});
      for (let i = 0; i < 6; i++) calcomania(K, {x: -.5 + i * .2, y: .762 + i * .003, z: .12 + (i % 2) * .14, rx: -PI / 2, w: .17, estado: i % 2 ? 'nueva' : 'vencida'});
      const g = K.grupo(0, 1.0, .25, {rx: -1.0}); K.to(.11, .018, '#2b2f3d', 0, 0, 0, {parent: g}); K.rb(.035, .18, .03, '#6b4a3a', .1, -.14, 0, {parent: g, rz: .6, rad: .012}); K.tick(t => { g.position.x = -.3 + u01(t, 0, d) * .6 });
      return va(M, p, [.9, 2.0, 2.4], [.5, 1.8, 2.0], [0, .98, -.1], [0, .96, -.05], {fov: 34}) }
    const K = estudio(M, {fondo: '#f7d6e4'}); K.rb(.9, .55, .5, '#c7cfda', 0, 1.03, 0, {rad: .18, m: .6, r: .3}); for (const x of [-.18, .18]) { K.rb(.28, .03, .14, '#2b2f3d', x, 1.31, 0, {rad: .01}); const pan = K.rb(.25, .26, .07, '#e9c27a', x, 1.32, 0, {rad: .06}); K.tick(t => { pan.position.y = 1.28 + .22 * ease(u01(t, d * .15, d * .15 + .25)) }) } K.rb(.05, .14, .08, P.tinta, .48, 1.12, 0, {rad: .015}); for (const x of [-.32, .32]) K.rb(.1, .04, .35, '#2b2f3d', x, .77, 0, {rad: .01});
    const c = calcomania(K, {x: -.05, y: 1.05, z: .265, w: .38, estado: 'vencida'}); const q = rot(K, '?', .24, .28, {x: .65, y: 1.55, z: .2, fondo: '#ffd23f'}); pop(K, q, d * .45);
    return va(M, p, [.5, 1.7, 2.7], [.1, 1.45, 2.0], [0, 1.18, 0], [-.02, 1.13, 0], {fov: 34}) },
};

export const TOMAS = {...T0, ...T1, ...T2, ...T3};

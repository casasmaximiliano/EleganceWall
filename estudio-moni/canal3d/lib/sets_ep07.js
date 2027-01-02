// EP07 (expendedoras, Tulsa) · sets y piezas propias: comedor de Jen, garaje de Brock, depósito mayorista, mapa de Tulsa, sala de descanso del call center,
// gomería de Dale, lavandería, motel de la Ruta 66, taller de chapa, estudio de danza, ruta de noche; expendedora, libreta violeta, camioneta y las piezas que cuentan la historia.
// API documentada en escenas/ep07_comun.js. Origen de cada pieza: su base (salvo aclaración); o = {x,y,z,ry,rx,rz,s,parent}.
import {kit, P, rnd} from './kit.js';
import {sala} from './sala.js';
import * as PR from './props.js';
import {luz, contraluz} from './luces.js';
import {cargarFuentes, texCartel, lavarropasFrontal} from './sets_lavanderia.js';
import {ySentado} from './tu.js';

const PI = Math.PI;
export const VEND = {violeta: '#6b2fbf', turquesa: '#2fc0b0', rojo: '#d8343f', azul: '#2f6fd0', naranja: '#ff8a2a', crema: '#fff3dd', oro: '#f5b83d', tinta: '#2b2f3d'};
const clamp = v => Math.max(0, Math.min(1, v));
const G = (K, o) => K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, rx: o.rx, rz: o.rz, s: o.s, parent: o.parent});
function lienzoVivo(K, w, h, dibujar, inicial) { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const c = cv.getContext('2d'), tx = new K.THREE.CanvasTexture(cv); tx.colorSpace = K.THREE.SRGBColorSpace; tx.anisotropy = 8; let ult;
  const poner = (...a) => { const k = JSON.stringify(a); if (k === ult) return; ult = k; c.clearRect(0, 0, w, h); dibujar(c, w, h, ...a); tx.needsUpdate = true }; poner(...inicial); return {tx, poner} }
const escribir = (c, s, x, y, px, col, al = 'center', ancho = 1e9) => { c.fillStyle = col; c.textAlign = al; c.textBaseline = 'middle'; let f = px; c.font = `700 ${f}px Fredoka, Arial, sans-serif`; while (c.measureText(s).width > ancho && f > 10) c.font = `700 ${f -= 2}px Fredoka, Arial, sans-serif`; c.fillText(s, x, y) };
// placa con texto (mira a +z, centro en x,y,z)
// {kern: false} solo si el texto lleva 'IV' (PASSIVE, DRIVING, FIVE), para no cambiar los demás carteles
export const sinIV = lineas => [].concat(lineas).some(t => /IV/.test(t.t ?? t)) ? {kern: false} : {};
export function placa(K, lineas, w, h, o = {}) { const g = G(K, o); K.rb(w, h, .03, o.fondo ?? '#fff8ec', 0, 0, 0, {parent: g, rad: .012}); K.panel(w * .94, h * .86, texCartel(K, [].concat(lineas).map(t => ({t, col: o.col ?? P.tinta})), {w: 800, h: Math.max(60, Math.round(800 * h * .86 / (w * .94))), margen: .92, ...sinIV(lineas)}), 0, 0, .0365, {parent: g, alpha: true, ei: o.ei ?? .35}); return g }
function relleno(M, x, y, z, int = 6, color = '#ffdcae', alcance = 8) { const l = new M.THREE.PointLight(color, int, alcance, 1.3); l.position.set(x, y, z); M.S.add(l); return l }

// ================================================================= LA EXPENDEDORA
// 1.0 ancho × 1.9 alto × .7 fondo, mira a +z, origen en el piso. tipo: 'bebidas' (roja) | 'snacks' (azul). o: {tipo, color, calco:'vencida'|'nueva'|null, lector, precinto 0..1, abierta 0..1, apagada, naranja: false (sin naranjas en la fila de arriba)}
// g.abrir(f) · g.calco(estado) · g.sellar(f) cinta roja sobre la ranura · g.lector(bool, verde) · g.encendida(bool) · g.billete(f) (0 escondido, 1 afuera) · g.caer(t0) cae una lata/bolsa a la bandeja · g.vaciar(n) quita n productos
// g.puntos (locales): ranura, billete, bandeja, lector, calco, patada (abajo a la izquierda)
export function expendedora(K, o = {}) { const g = G(K, o), p = {parent: g}, beb = (o.tipo ?? 'bebidas') === 'bebidas', c = o.color ?? (beb ? '#d8343f' : '#2f6fd0');
  const W = 1.0, H = 1.9, D = .7, zf = .35, cuerpo = {...p, rad: .025, r: .35, m: .2};
  for (const s of [-1, 1]) K.rb(.045, H - .08, D, c, s * (W / 2 - .022), H / 2 + .04, 0, cuerpo); K.rb(W - .02, .06, D, c, 0, H - .03, 0, cuerpo); K.rb(W - .02, .16, D, c, 0, .12, 0, cuerpo); K.rb(W - .06, H - .1, .04, '#20252f', 0, H / 2 + .02, -D / 2 + .03, p); for (const s of [-1, 1]) K.rb(.09, .05, .09, '#23252d', s * .4, .025, .24, p);
  // interior: estantes y productos (detrás del vidrio)
  const luzInt = K.mat('#dfe9f5', {e: '#d6e8ff', ei: .55}).clone(); K.bx(.62, 1.3, .012, luzInt, -.15, 1.13, -.19, {...p, cast: false});
  const prods = [], cb = [o.naranja === false ? '#d8343f' : '#ff8a2a', '#d8343f', '#2fc0b0', '#eef6ff'], cs = ['#f5b83d', '#a45bd6', '#e8505f', '#44b07a'];
  for (let f = 0; f < 4; f++) { const y = 1.5 - f * .31; K.rb(.64, .018, .38, '#aab4c1', -.15, y - .015, .04, {...p, m: .6, rad: .004});
    for (let i = 0; i < 5; i++) { const q = K.grupo(-.39 + i * .12, y, .15, {parent: g}); if (beb) { K.cy(.042, .17, cb[f], 0, .09, 0, {parent: q, r: .25, m: .4, seg: 16}); K.cy(.036, .012, P.acero, 0, .18, 0, {parent: q, m: .8, seg: 16}); K.cy(.0427, .03, '#ffffff', 0, .1, 0, {parent: q, open: true, seg: 16, cast: false}) }
      else { K.rb(.095, .17, .045, cs[(f + i) % 4], 0, .09, 0, {parent: q, rad: .016, r: .35}); K.rb(.07, .04, .006, '#fff8ec', 0, .1, .026, {parent: q, rad: .002}); K.rb(.097, .018, .02, '#dfe3ea', 0, .18, 0, {parent: q, rad: .004}) } prods.push(q) } }
  // puerta (bisagra a la izquierda): marco + vidrio + columna de cobro
  const pu = K.grupo(-W / 2 + .03, 0, zf, {parent: g}), d = K.grupo(W / 2 - .03, 0, 0, {parent: pu}), q = {parent: d}, marco = {...q, rad: .012, r: .35, m: .2};
  K.rb(.06, 1.56, .05, c, -.45, 1.07, .025, marco); K.rb(.04, 1.56, .05, c, .175, 1.07, .025, marco); K.rb(.66, .12, .05, c, -.15, 1.8, .025, marco); K.rb(.66, .12, .05, c, -.15, .35, .025, marco);
  K.bx(.6, 1.34, .006, K.vidrio(.1, '#d8ecff'), -.14, 1.08, .03, {...q, cast: false, recv: false});
  K.panel(.6, .095, texCartel(K, [{t: beb ? 'COLD DRINKS' : 'SNACKS', col: '#ffffff'}], {w: 900, h: 140, fondo: beb ? '#a11f2a' : '#1f4c99', radio: 12}), -.15, 1.8, .0515, {...q, ei: .55});
  K.rb(.29, 1.56, .052, '#c7cfda', .335, 1.07, .026, {...q, rad: .018, m: .5, r: .35});
  // ranura de monedas, aceptador, botones
  K.rb(.13, .14, .02, '#3d4254', .335, 1.3, .058, {...q, rad: .008}); K.bx(.014, .075, .006, '#11131a', .335, 1.3, .071, q); K.panel(.13, .035, texCartel(K, [{t: 'COINS', col: VEND.tinta}], {w: 300, h: 80}), .335, 1.4, .0535, {...q, alpha: true, ei: .3});
  K.rb(.18, .1, .025, '#1c2230', .335, 1.12, .062, {...q, rad: .01}); K.bx(.13, .012, .006, '#4a5568', .335, 1.12, .078, q); const led = K.sp(.011, K.mat('#44e07a', {e: '#44e07a', ei: 1.6}), .41, 1.155, .075, q);
  for (let i = 0; i < 6; i++) K.rb(.055, .045, .018, '#eef2f7', .3 + (i % 2) * .07, .98 - ((i / 2) | 0) * .065, .056, {...q, rad: .006});
  // bandeja de salida (en el zócalo de la puerta) y cerradura
  K.rb(.9, .22, .05, '#3d4254', 0, .19, .02, {...q, rad: .012}); K.rb(.46, .13, .02, '#11131a', -.15, .19, .05, {...q, rad: .008}); K.cy(.022, .03, P.acero, .335, .55, .062, {...q, rx: PI / 2, m: .9});
  const bill = K.grupo(.335, 1.12, .072, {parent: d}); K.rb(.1, .004, .17, '#8ecfa2', 0, 0, 0, {parent: bill, rad: .002}); K.panel(.085, .14, texCartel(K, [{t: '$', col: '#1f5c3a'}, {t: '5', col: '#1f5c3a'}], {w: 170, h: 280, fondo: '#a9dcb8'}), 0, .004, 0, {parent: bill, rx: -PI / 2, ei: .25});
  // lector de tarjetas
  const lec = K.grupo(.335, .7, .075, {parent: d}); K.rb(.15, .2, .045, '#22252f', 0, 0, 0, {parent: lec, rad: .018}); const pl = K.mat('#6fa8ff', {e: '#6fa8ff', ei: .7}).clone(); K.rb(.11, .075, .006, pl, 0, .035, .026, {parent: lec, rad: .004}); K.panel(.11, .045, texCartel(K, [{t: 'TAP', col: '#ffffff'}], {w: 260, h: 110}), 0, -.045, .0245, {parent: lec, alpha: true, ei: .6});
  g.lector = (v, verde = false) => { lec.visible = v; pl.color.set(verde ? '#44e07a' : '#6fa8ff'); pl.emissive.set(verde ? '#44e07a' : '#6fa8ff'); pl.emissiveIntensity = verde ? 2 : .7 }; g.lector(!!o.lector);
  // calcomanía del estado (arriba de la columna)
  const cal = calcomania(K, {parent: d, x: .335, y: 1.62, z: .056, w: .25, estado: o.calco ?? 'vencida'}); g.calco = e => { cal.visible = !!e; if (e) cal.estado(e) }; g.calco(o.calco === undefined ? null : o.calco);
  // precinto rojo cruzado sobre la ranura
  const pre = K.grupo(.335, 1.3, .083, {parent: d}); const cinta = precinto(K, {parent: pre, w: .34, h: .06, rz: -.32}); g.sellar = f => { pre.visible = f > .01; cinta.estirar(f) }; g.sellar(o.precinto ?? 0);
  g.abrir = f => { pu.rotation.y = -clamp(f) * 1.95 }; g.abrir(o.abierta ?? 0);
  g.billete = f => { bill.visible = f > .01; bill.position.z = .0 + .16 * clamp(f) }; g.billete(0);
  g.encendida = v => { luzInt.emissiveIntensity = v ? .55 : .03; luzInt.color.set(v ? '#dfe9f5' : '#59606e'); led.visible = v }; g.encendida(!o.apagada);
  g.vaciar = n => prods.forEach((q2, i) => { q2.visible = i < prods.length - n });
  g.caer = t0 => { const it = beb ? lata(K, {parent: g, color: '#d8343f'}) : K.rb(.1, .16, .05, '#f5b83d', 0, 0, 0, {parent: g, rad: .016}); K.tick(t => { const u = clamp((t - t0) / .45), on = t >= t0; it.visible = on; it.position.set(-.15, 1.2 - u * u * 1.03, .26 + u * .16); it.rotation.z = PI / 2 * clamp(u * 1.6 - .3) }); return it };
  g.puntos = {ranura: [.335, 1.3, .43], billete: [.335, 1.12, .45], bandeja: [-.15, .19, .45], lector: [.335, .7, .45], calco: [.335, 1.62, .42], patada: [-.35, .25, .4]}; g.puerta = d; return g }

// calcomanía del decal estatal (mira a +z, centro). estado: 'vencida' (gastada, EXP. JUNE) | 'nueva'. g.estado(e) · g.despegar(f)
export function calcomania(K, o = {}) { const g = G(K, o), w = o.w ?? .5, h = w * .62, hoja = K.grupo(0, h / 2, 0, {parent: g}), d = K.grupo(0, -h / 2, 0, {parent: hoja}); K.rb(w, h, .006, '#ffffff', 0, 0, 0, {parent: d, rad: .002});
  const L = lienzoVivo(K, 500, 310, (c, W, H, e) => { const v = e === 'vencida'; c.fillStyle = v ? '#d9cfae' : '#fff1b8'; c.fillRect(0, 0, W, H); c.fillStyle = v ? '#8b8570' : '#1f6b4a'; c.fillRect(0, 0, W, 78); escribir(c, 'VENDING DECAL', W / 2, 42, 50, '#ffffff', 'center', W - 30); escribir(c, v ? 'EXP. JUNE' : 'VALID', W / 2, 150, 92, v ? '#7a4a40' : '#1f6b4a', 'center', W - 40); escribir(c, 'OKLAHOMA · JULY TO JUNE', W / 2, 245, 36, v ? '#6d6754' : '#2b2f3d', 'center', W - 30);
    if (v) { const r = rnd(9); c.strokeStyle = 'rgba(110,80,40,.35)'; c.lineWidth = 4; for (let i = 0; i < 20; i++) { const x = r() * W, y = r() * H; c.beginPath(); c.moveTo(x, y); c.lineTo(x + (r() - .5) * 90, y + (r() - .5) * 30); c.stroke() } c.fillStyle = '#c7cfda'; c.beginPath(); c.moveTo(W, H); c.lineTo(W - 80, H); c.lineTo(W, H - 60); c.fill() } }, [o.estado ?? 'vencida']);
  K.panel(w * .98, h * .97, L.tx, 0, 0, .0045, {parent: d, ei: .35}); g.estado = e => L.poner(e); g.despegar = f => { hoja.rotation.x = clamp(f) * .9 }; return g }
// cinta de precinto roja, horizontal, centrada (mira a +z). g.estirar(f) la despliega desde la izquierda
export function precinto(K, o = {}) { const g = G(K, o), w = o.w ?? 1, h = o.h ?? .09, b = K.grupo(-w / 2, 0, 0, {parent: g}); K.bx(w, h, .006, K.mat(VEND.rojo, {r: .4}), w / 2, 0, 0, {parent: b, cast: false});
  K.panel(w * .96, h * .82, texCartel(K, [{t: w > .6 ? 'SEALED · DO NOT REMOVE' : 'SEALED', col: '#ffffff'}], {w: Math.round(110 * w / h), h: 100, fondo: VEND.rojo}), w / 2, 0, .0045, {parent: b, ei: .4}); g.estirar = f => { b.scale.x = Math.max(.01, clamp(f)) }; return g }
export function rolloPrecinto(K, o = {}) { const g = G(K, o); K.to(.075, .04, VEND.rojo, 0, 0, 0, {parent: g, r: .35}); K.cy(.04, .07, '#d9b98a', 0, 0, 0, {parent: g, rx: PI / 2, open: true, side: 2}); K.rb(.16, .055, .006, VEND.rojo, .1, -.085, 0, {parent: g, rz: -.25, rad: .002}); return g }

// ================================================================= PIEZAS DE LA HISTORIA
export function lata(K, o = {}) { const g = G(K, o), p = {parent: g}, c = o.color ?? VEND.rojo; const cuerpo = K.cy(.048, .15, c, 0, .075, 0, {...p, m: .45, r: .3, seg: 20}); K.cy(.04, .014, P.acero, 0, .155, 0, {...p, m: .85, seg: 20}); K.cy(.0485, .03, '#ffffff', 0, .08, 0, {...p, open: true, seg: 20, cast: false}); g.abollar = f => { g.scale.x = (o.s ?? 1) * (1 - .35 * clamp(f)); g.rotation.z = (o.rz ?? 0) + .12 * clamp(f) }; g.cuerpo = cuerpo; return g }
// pack de latas (bandeja de cartón con latas). o: {nx, nz, color}
export function cajaLatas(K, o = {}) { const g = G(K, o), nx = o.nx ?? 4, nz = o.nz ?? 3, c = o.color ?? VEND.rojo; K.rb(nx * .11 + .03, .07, nz * .11 + .03, '#d6a463', 0, .035, 0, {parent: g, rad: .008}); for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) lata(K, {parent: g, x: (i - (nx - 1) / 2) * .11, y: .04, z: (j - (nz - 1) / 2) * .11, color: c}); return g }
// TUS llaves: argolla y cinco llaves de colores (origen = argolla, cuelgan hacia -y; s=1 → ~.25). g.tendido: usar rx:-PI/2 para dejarlas planas
export function llaves5(K, o = {}) { const g = G(K, o), p = {parent: g}; K.to(.06, .01, P.acero, 0, 0, 0, {...p, m: .85, r: .25}); [VEND.rojo, VEND.oro, VEND.turquesa, VEND.violeta, VEND.azul].forEach((c, i) => { const a = (i - 2) * .36, k = K.grupo(Math.sin(a) * .055, -Math.cos(a) * .055, (i - 2) * .006, {parent: g, rz: a}); K.cy(.032, .016, c, 0, -.03, 0, {parent: k, rx: PI / 2, r: .35}); K.rb(.018, .12, .009, '#d7dbe3', 0, -.11, 0, {parent: k, rad: .003, m: .8, r: .25}); K.rb(.028, .016, .009, '#d7dbe3', .018, -.15, 0, {parent: k, rad: .003, m: .8}); K.rb(.022, .014, .009, '#d7dbe3', .016, -.115, 0, {parent: k, rad: .003, m: .8}) }); return g }
// LA LIBRETA (tinta violeta), apoyada (y = superficie), .84 × .54 abierta. pagina: '2000' | 'dale' | 'coils' | 'notas' | 'cuenta' | 'blanco'. g.pagina(nombre, f) (f 0..1 dibuja el círculo/subrayado) · g.cerrar(f)
export function libreta(K, o = {}) { const g = G(K, o), w = .41, h = .54, tapa = '#33284f';
  const dib = (c, W, H, pg, f) => { const v = VEND.violeta; c.fillStyle = '#fbf6e6'; c.fillRect(0, 0, W, H); c.strokeStyle = '#cfd8ea'; c.lineWidth = 3; for (let y = 120; y < H - 20; y += 66) { c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke() } c.strokeStyle = '#e59a9a'; c.beginPath(); c.moveTo(70, 0); c.lineTo(70, H); c.stroke();
    const T2 = (s, x, y, px, al = 'left', an = W - x - 20) => escribir(c, s, x, y, px, v, al, an);
    const circ = (x, y, rx, ry) => { c.strokeStyle = v; c.lineWidth = 10; for (let i = 0; i < 3; i++) { const u = clamp(f * 3 - i); if (!u) continue; c.beginPath(); c.ellipse(x + i * 7 - 7, y + (i % 2) * 10 - 5, rx + i * 12, ry + i * 7, -.05 + i * .04, -2.4, -2.4 + u * PI * 2); c.stroke() } };
    if (pg === '2000') { T2('5 MACHINES', W / 2, 150, 70, 'center'); T2('a month:', W / 2, 260, 60, 'center'); T2('$2,000', W / 2, 450, 190, 'center', W - 130); circ(W / 2, 450, 245, 115); T2('$400 each', W / 2, 670, 64, 'center') }
    else if (pg === 'dale') { T2('Tire shop', 100, 150, 60); T2('Sat. before noon', 100, 280, 52); T2('DALE = ORANGE', W / 2 + 30, 430, 82, 'center', W - 110); c.strokeStyle = v; c.lineWidth = 9; c.beginPath(); c.moveTo(100, 490); c.lineTo(100 + (W - 140) * f, 482); c.stroke(); T2('cracker for Lugnut', 100, 610, 52); T2('(he can hear you)', 100, 710, 46) }
    else if (pg === 'coils') { T2('page 9', W - 60, 70, 44, 'right'); T2('Call center', 100, 180, 60); T2('CLEAN THE', W / 2 + 25, 340, 104, 'center', W - 110); T2('COILS,', W / 2 + 25, 450, 104, 'center'); T2('EVERY MAY', W / 2 + 25, 590, 104, 'center', W - 110); c.strokeStyle = v; c.lineWidth = 10; for (const d of [0, 28]) { c.beginPath(); c.moveTo(110, 660 + d); c.lineTo(110 + (W - 150) * f, 650 + d); c.stroke() } }
    else if (pg === 'notas') { ['Dale likes orange', 'Motel wants water', 'If it eats a dollar,', '  kick low left', 'Laundry: Fridays ok', 'Break room: 3 shifts'].forEach((s, i) => T2(s, 95, 130 + i * 100, 54)) }
    else if (pg === 'cuenta') { ['Sat  $112', 'Sat  $146', 'Sat  $98', 'Sat  $131', 'Sat  $120'].forEach((s, i) => T2(s, 120, 140 + i * 105, 60)) } };
  const L = lienzoVivo(K, 560, 740, dib, [o.pagina ?? '2000', o.f ?? 1]), I = lienzoVivo(K, 560, 740, dib, [o.izq ?? 'notas', 1]);
  K.rb(w, .03, h, tapa, w / 2, .016, 0, {parent: g, rad: .008}); K.panel(w - .02, h - .02, L.tx, w / 2, .0325, 0, {parent: g, rx: -PI / 2, ei: .25});
  const iz = K.grupo(0, .032, 0, {parent: g}); K.rb(w, .028, h, tapa, -w / 2, -.016, 0, {parent: iz, rad: .008}); K.panel(w - .02, h - .02, I.tx, -w / 2, .0015, 0, {parent: iz, rx: -PI / 2, ei: .25}); K.rb(.07, .005, h * .98, VEND.violeta, -w * .75, -.033, 0, {parent: iz, rad: .001});
  for (let i = 0; i < 9; i++) K.to(.016, .004, P.acero, 0, .036, -.22 + i * .055, {parent: g, m: .8});
  g.pagina = (pg, f = 1) => L.poner(pg, Math.round(clamp(f) * 40) / 40); g.cerrar = f => { iz.rotation.z = -PI * clamp(f); iz.position.y = .032 + .001 * clamp(f) }; g.cerrar(o.cerrada ? 1 : 0); return g }
// la lista de compras de JEN: misma letra, misma tinta (apoyada)
export function listaCompras(K, o = {}) { const g = G(K, o); K.bx(.32, .005, .5, '#fffef6', 0, .003, 0, {parent: g});
  K.panel(.31, .49, K.tex(440, 700, (c, W, H) => { c.fillStyle = '#fffef6'; c.fillRect(0, 0, W, H); ['GROCERIES', 'oranges', 'dog crackers', 'coffee', 'heat patches', '2 x eggs'].forEach((s, i) => escribir(c, s, i ? 55 : W / 2, 80 + i * 108, i ? 58 : 66, VEND.violeta, i ? 'left' : 'center', W - 70)) }, 'lista7'), 0, .0085, 0, {parent: g, rx: -PI / 2, ei: .25}); return g }
// lapicera violeta acostada (a lo largo de x, ~.34). g.clic(t0)
export function lapicera(K, o = {}) { const g = G(K, o), p = {parent: g}; K.cy(.022, .26, VEND.violeta, 0, 0, 0, {...p, rz: PI / 2, r: .25}); K.co(.022, .05, P.acero, .155, 0, 0, {...p, rz: -PI / 2, m: .8}); K.cy(.024, .04, '#d7dbe3', -.13, 0, 0, {...p, rz: PI / 2, m: .8}); const b = K.cy(.012, .04, '#d7dbe3', -.17, 0, 0, {...p, rz: PI / 2, m: .8}); K.rb(.13, .008, .014, '#d7dbe3', -.07, .028, 0, {...p, rad: .003, m: .8});
  g.clic = t0 => K.tick(t => { const d = t - t0; b.position.x = -.17 + (d > 0 && d < .18 ? .018 : 0) }); return g }
// folleto de lancha (parado, mira a +z, centro). plano: apoyar con rx:-PI/2
export function folletoLancha(K, o = {}) { const g = G(K, o), w = o.w ?? .34, h = w * 1.35; K.rb(w, h, .008, '#ffffff', 0, 0, 0, {parent: g, rad: .003});
  K.panel(w * .96, h * .96, K.tex(400, 540, (c, W, H) => { c.fillStyle = '#9fdcf5'; c.fillRect(0, 0, W, H); c.fillStyle = '#1f7fc0'; c.fillRect(0, 330, W, H - 330); c.fillStyle = '#ffd23f'; c.beginPath(); c.arc(320, 150, 42, 0, 7); c.fill(); c.fillStyle = '#fff'; c.fillRect(70, 280, 260, 45); c.fillStyle = '#d8343f'; c.fillRect(110, 215, 170, 20); for (const x of [120, 200, 270]) c.fillRect(x, 235, 8, 50); c.fillStyle = '#aab4c1'; c.beginPath(); c.roundRect(60, 330, 280, 30, 15); c.fill(); escribir(c, 'PONTOONS', W / 2, 60, 66, '#123a66', 'center', W - 30); escribir(c, 'USED · FAMILY FUN', W / 2, 440, 40, '#ffffff', 'center', W - 30) }, 'lancha7'), 0, 0, .0055, {parent: g, ei: .35}); return g }
// la lancha pontón (mira a +x; origen = casco apoyado)
export function ponton(K, o = {}) { const g = G(K, o), p = {parent: g}; for (const s of [-1, 1]) { K.cy(.18, 2.4, '#c7cfda', 0, .18, s * .45, {...p, rz: PI / 2, m: .6, r: .3}); K.co(.18, .35, '#c7cfda', 1.37, .18, s * .45, {...p, rz: -PI / 2, m: .6}) } K.rb(2.6, .12, 1.35, '#fff8ec', 0, .42, 0, {...p, rad: .04}); for (const s of [-1, 1]) K.rb(2.2, .3, .06, VEND.azul, -.1, .62, s * .62, {...p, rad: .025}); K.rb(.55, .3, .9, VEND.rojo, -.7, .62, 0, {...p, rad: .08}); K.rb(.3, .5, .35, '#eef2f7', .35, .72, .2, {...p, rad: .06}); for (const s of [-1, 1]) K.cy(.025, .9, P.acero, -.6, 1.2, s * .55, {...p, m: .8}); K.rb(1.2, .07, 1.3, VEND.azul, -.6, 1.66, 0, {...p, rad: .03}); return g }
// cheque (apoyado). monto. g.monto(s)
export function cheque(K, o = {}) { const g = G(K, o), w = o.w ?? .54, h = w * .45; K.bx(w, .005, h, '#eaf6ee', 0, .003, 0, {parent: g});
  K.panel(w - .008, h - .008, K.tex(720, 324, (c, W, H) => { c.fillStyle = '#eaf6ee'; c.fillRect(0, 0, W, H); c.strokeStyle = '#3f8f6a'; c.lineWidth = 8; c.strokeRect(14, 14, W - 28, H - 28); escribir(c, 'PAY TO:  YOU', 40, 66, 44, '#2b2f3d', 'left'); escribir(c, o.monto ?? '$6,000', W - 40, 150, 112, '#1f5c3a', 'right', W - 80); escribir(c, 'for: family price', 40, 240, 40, '#2b2f3d', 'left', 340); c.fillStyle = '#2b2f3d'; c.fillRect(420, 262, 260, 3); escribir(c, 'Brock', 550, 240, 46, '#1d3f8f') }, 'cheque7' + (o.monto ?? '')), 0, .0085, 0, {parent: g, rx: -PI / 2, ei: .25}); return g }
// servilleta escrita a mano (apoyada). texto grande (def '50 / 50'). g.escribir(f)
export function servilletaNota(K, o = {}) { const g = G(K, o), w = o.w ?? .46; K.bx(w, .006, w * .8, '#fffaf0', 0, .003, 0, {parent: g});
  const L = lienzoVivo(K, 500, 400, (c, W, H, f, s) => { c.fillStyle = '#fffaf0'; c.fillRect(0, 0, W, H); c.strokeStyle = '#eadfc8'; c.lineWidth = 8; c.strokeRect(20, 20, W - 40, H - 40); c.save(); c.beginPath(); c.rect(0, 0, W * f, H); c.clip(); escribir(c, s, W / 2, H / 2, 150, o.col ?? VEND.violeta, 'center', W - 60); c.restore() }, [o.f ?? 1, o.texto ?? '50 / 50']);
  K.panel(w - .01, w * .8 - .01, L.tx, 0, .0085, 0, {parent: g, rx: -PI / 2, ei: .25}); g.escribir = (f, s = o.texto ?? '50 / 50') => L.poner(Math.round(clamp(f) * 40) / 40, s); return g }
export function candado(K, o = {}) { const g = G(K, o), p = {parent: g}; K.rb(.18, .16, .07, VEND.oro, 0, 0, 0, {...p, rad: .025, m: .7, r: .3}); K.cy(.018, .04, VEND.tinta, 0, -.005, .035, {...p, rx: PI / 2}); const a = K.grupo(0, .08, 0, {parent: g}); K.to(.06, .018, P.acero, 0, .04, 0, {parent: a, arc: PI, m: .9, r: .25}); for (const s of [-1, 1]) K.cy(.018, .06, P.acero, s * .06, .01, 0, {parent: a, m: .9, r: .25}); g.cerrar = f => { a.position.y = .08 + .055 * (1 - clamp(f)) }; g.cerrar(o.abierto ? 0 : 1); return g }
// cadena horizontal centrada, con panza (w = ancho)
export function cadena(K, o = {}) { const g = G(K, o), w = o.w ?? 1, n = Math.round(w / .045); for (let i = 0; i <= n; i++) { const u = i / n, x = (u - .5) * w, y = -(o.panza ?? .12) * Math.sin(u * PI); K.to(.032, .012, '#c7cfda', x, y, 0, {parent: g, rx: i % 2 ? PI / 2 : 0, m: .9, r: .3, s: [1.3, 1, 1]}) } return g }
export function carretilla(K, o = {}) { const g = G(K, o), p = {parent: g}, c = o.color ?? VEND.rojo; for (const s of [-1, 1]) { K.cy(.022, 1.3, c, s * .2, .7, 0, {...p, r: .35, m: .4}); K.cy(.12, .07, '#23252d', s * .27, .12, -.05, {...p, rz: PI / 2}); K.cy(.05, .08, P.acero, s * .27, .12, -.05, {...p, rz: PI / 2, m: .8}); K.cy(.028, .13, '#23252d', s * .2, 1.4, 0, p) } for (const y of [.3, .7, 1.1]) K.rb(.42, .035, .03, c, 0, y, 0, {...p, rad: .01}); K.rb(.5, .03, .28, '#5b6475', 0, .04, .15, {...p, rad: .008, m: .6}); return g }
export function termometro(K, o = {}) { const g = G(K, o), p = {parent: g}; K.rb(.34, 1.1, .05, '#fff8ec', 0, 0, 0, {...p, rad: .025}); K.cy(.045, .8, K.mat('#eaf6ff', {op: .5, r: .1}), 0, .02, .045, {...p, cast: false}); K.sp(.08, VEND.rojo, 0, -.4, .055, {...p, e: VEND.rojo, ei: .4}); const col = K.grupo(0, -.38, .045, {parent: g}); K.cy(.028, 1, K.mat(VEND.rojo, {e: VEND.rojo, ei: .45}), 0, .5, 0, {parent: col, cast: false}); for (let i = 0; i < 8; i++) K.bx(.05, .008, .004, VEND.tinta, .095, -.28 + i * .095, .028, p);
  K.panel(.12, .09, texCartel(K, [{t: '°F', col: VEND.tinta}], {w: 160, h: 120}), -.105, .45, .028, {...p, alpha: true, ei: .3}); g.temp = f => { col.scale.y = .12 + .68 * clamp(f) }; g.temp(o.temp ?? .3); return g }
export function compresor(K, o = {}) { const g = G(K, o), p = {parent: g}, c = '#23252d'; K.cy(.13, .22, c, 0, .13, 0, {...p, m: .5, r: .4, seg: 22}); K.sp(.13, c, 0, .24, 0, {...p, s: [1, .55, 1], m: .5}); for (const s of [-1, 1]) K.rb(.1, .03, .07, '#5b6070', s * .13, .02, 0, {...p, rad: .008}); K.to(.07, .015, '#c9834a', .06, .31, 0, {...p, arc: PI, m: .8, r: .3}); K.cy(.015, .14, '#c9834a', -.13, .2, .05, {...p, rz: .6, m: .8}); return g }
// bola de pelusa del tamaño de un gato
export function pelusa(K, o = {}) { const g = G(K, o), r = rnd(14); for (let i = 0; i < 60; i++) { const a = r() * 6.28, b = r() * 3.14, d = .06 + r() * .1; K.sp(.045 + r() * .04, ['#9a9aa3', '#86868f', '#b0afb6'][i % 3], Math.cos(a) * Math.sin(b) * d * 1.4, .13 + Math.cos(b) * d * .8, Math.sin(a) * Math.sin(b) * d, {parent: g, seg: 8, flat: true}) } return g }
// hoja pegada con cinta (mira a +z, centro). tipo: 'why' | 'dibujo' (un monigote de TÚ) | texto
export function notaPegada(K, o = {}) { const g = G(K, o), w = o.w ?? .24, h = w * 1.2, t = o.tipo ?? 'why'; K.rb(w, h, .004, '#fffef6', 0, 0, 0, {parent: g, rad: .001});
  K.panel(w * .98, h * .98, K.tex(300, 360, (c, W, H) => { c.fillStyle = '#fffef6'; c.fillRect(0, 0, W, H); if (t === 'dibujo') { c.strokeStyle = '#2b2f3d'; c.lineWidth = 7; c.fillStyle = '#ff8a2a'; for (const x of [105, 195]) { c.beginPath(); c.arc(x, 78, 30, 0, 7); c.fill() } c.beginPath(); c.arc(150, 125, 55, 0, 7); c.stroke(); c.fillStyle = '#ffd23f'; c.fillRect(112, 190, 76, 85); c.fillStyle = '#2fc0b0'; c.fillRect(112, 180, 76, 20); for (const x of [128, 172]) { c.beginPath(); c.moveTo(x, 110); c.lineTo(x, 122); c.stroke() } c.beginPath(); c.arc(150, 165, 22, PI * 1.2, PI * 1.8); c.stroke(); c.beginPath(); c.moveTo(130, 275); c.lineTo(122, 340); c.moveTo(170, 275); c.lineTo(178, 340); c.stroke() } else escribir(c, t === 'why' ? 'WHY' : t, W / 2, H / 2, 150, '#c4332f', 'center', W - 30) }, 'nota7' + t), 0, 0, .003, {parent: g, ei: .3});
  K.rb(w * .4, .035, .006, K.mat('#f3e3a0', {op: .8}), 0, h / 2, .005, {parent: g, rad: .002}); return g }
export function moneda(K, o = {}) { const g = G(K, o); K.cy(.04, .008, o.color ?? '#d7dbe3', 0, .004, 0, {parent: g, m: .85, r: .25, seg: 20}); K.cy(.028, .009, '#b9bfca', 0, .0045, 0, {parent: g, m: .8, seg: 20}); return g }
// lata de café con monedas (abierta). g.nivel(f)
export function lataMonedas(K, o = {}) { const g = G(K, o), p = {parent: g}; K.cy(.17, .34, '#3f6fb5', 0, .17, 0, {...p, open: true, side: 2, m: .4, r: .4, seg: 30}); K.cy(.168, .012, '#3f6fb5', 0, .006, 0, p); K.to(.17, .009, P.acero, 0, .34, 0, {...p, rx: PI / 2, m: .8}); K.cy(.172, .13, VEND.crema, 0, .17, 0, {...p, open: true, side: 2, seg: 30}); K.panel(.2, .1, texCartel(K, [{t: 'COFFEE', col: '#6b4a3a'}], {w: 400, h: 200}), 0, .17, .174, {...p, alpha: true, ei: .3});
  const m = K.grupo(0, 0, 0, {parent: g}), r = rnd(4), ms = []; for (let i = 0; i < 90; i++) { const a = r() * 6.28, d = Math.sqrt(r()) * .125; ms.push(moneda(K, {parent: m, x: Math.cos(a) * d, y: .02 + i * .0033, z: Math.sin(a) * d, rx: (r() - .5) * .6, rz: (r() - .5) * .6, color: i % 5 ? '#d7dbe3' : '#c98d5a'})) } g.nivel = f => ms.forEach((q, i) => { q.visible = i < f * ms.length }); g.nivel(o.nivel ?? .9); return g }
export function neumaticos(K, o = {}) { const g = G(K, o), n = o.n ?? 4; for (let i = 0; i < n; i++) { const y = .11 + i * .21, x = ((i * 7) % 3 - 1) * .025; K.to(.28, .11, '#23252d', x, y, 0, {parent: g, rx: PI / 2, r: .85}); K.cy(.17, .16, '#8a92a5', x, y, 0, {parent: g, open: true, side: 2, m: .6, r: .35, seg: 24}) } return g }
export function portapapeles(K, o = {}) { const g = G(K, o), p = {parent: g}; K.rb(.26, .34, .018, '#a9744a', 0, 0, 0, {...p, rad: .008}); K.rb(.22, .28, .006, '#ffffff', 0, -.015, .012, {...p, rad: .002}); K.rb(.1, .04, .025, P.acero, 0, .155, .012, {...p, rad: .006, m: .8}); for (let i = 0; i < 5; i++) K.bx(.14, .01, .003, '#8b93ab', .015, .07 - i * .045, .0165, p); for (let i = 0; i < 5; i++) K.bx(.018, .018, .003, VEND.rojo, -.08, .07 - i * .045, .0167, p); return g }
// sobre con billetes (apoyado)
export function destornillador(K, o = {}) { const g = G(K, o), p = {parent: g}; K.cy(.032, .14, VEND.oro, -.09, 0, 0, {...p, rz: PI / 2}); K.cy(.012, .18, P.acero, .06, 0, 0, {...p, rz: PI / 2, m: .9}); return g }
export function lectorRoto(K, o = {}) { const g = G(K, o), p = {parent: g}; K.rb(.22, .12, .16, '#1c2230', 0, .06, 0, {...p, rad: .018}); K.bx(.15, .012, .008, '#4a5568', 0, .07, .084, p); for (const [x, c] of [[-.05, VEND.rojo], [0, VEND.oro], [.05, VEND.azul]]) K.to(.05, .008, c, x, .12, -.04, {...p, arc: PI}); return g }

// ================================================================= PERRO
// LUGNUT: el perro de DALE (sentado, mira a +z; ~.72 de alto). Origen = piso. g.orejas(f) 0 caídas → 1 paradas · g.mirar(yaw,pitch) · g.boca(obj) posición de la boca (local de la cabeza: g.cabeza)
export function lugnut(K, o = {}) { const g = G(K, o), p = {parent: g}, c = o.color ?? '#c9834a', osc = '#7a4a2c', cl = '#f1d9b5';
  K.sp(.19, c, 0, .23, -.07, {...p, s: [1.05, 1.05, 1.15]}); K.rb(.22, .34, .18, c, 0, .31, .05, {...p, rad: .09, rx: -.18}); K.sp(.09, cl, 0, .3, .13, {...p, s: [1, 1.35, .6]}); for (const s of [-1, 1]) { K.rb(.075, .3, .085, c, s * .085, .15, .13, {...p, rad: .035}); K.rb(.09, .06, .12, cl, s * .085, .03, .16, {...p, rad: .028}); K.rb(.1, .07, .22, c, s * .17, .045, -.02, {...p, rad: .034}) }
  const h = K.grupo(0, .57, .1, {parent: g}), q = {parent: h}; K.rb(.27, .24, .23, c, 0, 0, 0, {...q, rad: .1}); K.rb(.15, .11, .14, cl, 0, -.05, .15, {...q, rad: .045}); K.sp(.033, '#1d1a20', 0, -.012, .225, q); for (const s of [-1, 1]) { K.sp(.024, '#1d1a20', s * .065, .035, .115, q); K.sp(.007, '#ffffff', s * .058, .044, .136, q) } K.sp(.05, osc, .07, .035, .087, {...q, s: [1, 1, .45]}); K.sp(.024, '#f07a92', 0, -.105, .17, {...q, s: [1, .5, 1.4]});
  const or = [-1, 1].map(s => { const e = K.grupo(s * .11, .1, -.01, {parent: h}); K.rb(.085, .17, .045, osc, 0, .075, 0, {parent: e, rad: .025}); return [e, s] });
  K.to(.115, .022, VEND.rojo, 0, .455, .075, {...p, rx: PI / 2 - .2}); K.cy(.035, .012, VEND.oro, 0, .41, .19, {...p, rx: PI / 2, m: .7});
  const cola = K.grupo(0, .14, -.25, {parent: g}); K.rb(.06, .25, .06, osc, 0, .1, -.04, {parent: cola, rad: .028, rx: -.5}); K.tick(t => { cola.rotation.z = Math.sin(t * 11) * .45 });
  g.orejas = f => or.forEach(([e, s]) => { e.rotation.z = -s * (2.3 - 2.12 * clamp(f)) }); g.orejas(o.orejas ?? 0); g.mirar = (yaw = 0, pitch = 0) => { h.rotation.y = yaw; h.rotation.x = pitch }; g.cabeza = h; return g }

// ================================================================= CAMIONETA
function rueda(K, g, x, z, r = .34) { const w = K.grupo(x, r, z, {parent: g}); K.cy(r, .26, '#23252d', 0, 0, 0, {parent: w, rx: PI / 2, seg: 28}); K.cy(r * .52, .28, P.acero, 0, 0, 0, {parent: w, rx: PI / 2, seg: 20, m: .7, r: .35}); K.rb(r * .14, r * .85, .02, '#8a92a5', 0, 0, z > 0 ? .15 : -.15, {parent: w, rad: .005}); return w }
// TU camioneta vieja (pickup verde agua desteñida, mira a +x, ~3.5 × 1.5). o: {carga: 'carretilla'|'maquina'|'latas'|null, faros}
// g.ruedas(ang) · g.hundir(f) (la caja se hunde) · g.caja (grupo de la caja: piso en y=.78) · g.asiento · g.maquina (si carga 'maquina': bambolearla con .rotation)
export function camioneta(K, o = {}) { const g = G(K, o), c = o.color ?? '#6fae9f', osc = '#52897c', oxido = '#a8663c', cu = K.grupo(0, 0, 0, {parent: g}), p = {parent: cu}, m = {...p, rad: .06, r: .45};
  K.rb(3.5, .16, 1.3, '#3d4254', 0, .46, 0, {...p, rad: .04});
  // trompa y cabina (adelante, +x)
  K.rb(.75, .45, 1.46, c, 1.38, .76, 0, {...p, rad: .13, r: .45}); K.rb(.1, .22, 1.0, '#d7dbe3', 1.76, .74, 0, {...p, rad: .03, m: .8}); for (let i = 0; i < 4; i++) K.bx(.012, .02, .9, '#3d4254', 1.815, .66 + i * .05, 0, p);
  K.rb(1.0, .5, 1.48, c, .53, .79, 0, {...p, rad: .08, r: .45}); K.rb(1.05, .12, 1.44, c, .46, 1.86, 0, {...p, rad: .055, r: .45}); for (const s of [-1, 1]) { K.rb(.09, .82, .08, c, .98, 1.43, s * .68, {...p, rad: .025, rz: .3}); K.rb(.1, .82, .08, c, .02, 1.42, s * .69, m); K.bx(.86, .68, .006, K.vidrio(.18, '#bfe3ff'), .47, 1.41, s * .7, {...p, cast: false, recv: false}); K.rb(.13, .035, .02, P.acero, .2, .93, s * .755, {...p, rad: .008, m: .7}); K.bx(.012, .46, .006, osc, .06, .8, s * .744, p); K.rb(.07, .16, .1, '#23252d', 1.02, 1.17, s * .82, {...p, rad: .02}) }
  K.bx(.008, .72, 1.28, K.vidrio(.18, '#bfe3ff'), 1.0, 1.42, 0, {...p, rz: .3, cast: false, recv: false}); K.rb(.28, .24, 1.28, '#3d4254', .92, 1.06, 0, {...p, rad: .06}); K.to(.18, .025, '#23252d', .74, 1.18, .28, {...p, ry: PI / 2, rx: .2});
  // caja
  const caja = K.grupo(0, 0, 0, {parent: cu}), q = {parent: caja}; K.rb(1.75, .08, 1.38, osc, -.9, .74, 0, {...q, rad: .02}); for (const s of [-1, 1]) K.rb(1.75, .42, .09, c, -.9, .95, s * .7, {...q, rad: .035, r: .45}); K.rb(.09, .42, 1.46, c, -1.76, .95, 0, {...q, rad: .035}); K.rb(.08, .5, 1.4, c, -.02, .98, 0, {...q, rad: .03});
  for (const [x, y, w, z] of [[-1.35, .88, .24, .748], [-.5, .83, .13, .748], [1.3, .66, .18, .732]]) K.sp(w / 2, oxido, x, y, z, {...p, s: [1.4, .6, .06]});
  for (const s of [-1, 1]) { K.sp(.1, '#fff6c9', 1.74, .86, s * .54, {...p, e: '#ffefb0', ei: o.faros ? 2.2 : .35, s: [.4, 1, 1]}); K.rb(.04, .18, .12, VEND.rojo, -1.81, .93, s * .6, {...p, e: VEND.rojo, ei: .5, rad: .012}) }
  for (const x of [-1.84, 1.82]) K.rb(.1, .13, 1.5, '#c7cfda', x, .5, 0, {...p, rad: .04, m: .7, r: .35});
  for (const x of [1.22, -1.15]) for (const s of [-1, 1]) K.to(.4, .06, osc, x, .36, s * .74, {...p, arc: PI});
  const R = [[1.22, .7], [-1.15, .7], [1.22, -.7], [-1.15, -.7]].map(([x, z]) => rueda(K, g, x, z));
  let maquina = null;
  if (o.carga === 'carretilla') { carretilla(K, {parent: caja, x: -1.35, y: .86, z: .1, rz: -1.25, ry: 0, s: .9}); cajaLatas(K, {parent: caja, x: -.45, y: .78, z: -.3}); cajaLatas(K, {parent: caja, x: -.45, y: .9, z: -.3, color: VEND.naranja}) }
  if (o.carga === 'latas') for (let i = 0; i < 8; i++) cajaLatas(K, {parent: caja, x: -1.45 + (i % 3) * .5, y: .78 + ((i / 6) | 0) * .2, z: -.32 + (((i / 3) | 0) % 2) * .55, color: [VEND.rojo, VEND.naranja, VEND.turquesa][i % 3]});
  if (o.carga === 'maquina') { maquina = K.grupo(-.85, .78, 0, {parent: caja}); expendedora(K, {parent: maquina, s: .82, ry: PI / 2 - .5, calco: 'nueva'}); for (const y of [.5, 1.1]) for (const s of [-1, 1]) K.bx(1.5, .03, .02, VEND.oro, -.1, y * .8, s * .46, {parent: maquina, rz: s * .04}) }
  g.ruedas = a => R.forEach(w => { w.rotation.z = -a }); g.hundir = f => { cu.rotation.z = -.055 * clamp(f); cu.position.y = -.07 * clamp(f) }; g.caja = caja; g.maquina = maquina; g.asiento = {x: .45, y: .72, z: .3, ry: PI / 2}; return g }

// ================================================================= SETS
const silla = (K, x, z, ry, c) => PR.silla(K, {x, z, ry, color: c});
function vela(K, x, y, z, parent, i) { K.cy(.012, .12, ['#ff6fa8', '#7fd4ff', '#ffd23f'][i % 3], x, y + .06, z, {parent}); const f = K.co(.018, .055, K.mat('#ffd23f', {e: '#ff9a2a', ei: 2.4}), x, y + .15, z, {parent, cast: false}); K.tick(t => { f.scale.set(1 + Math.sin(t * 13 + i) * .12, 1 + Math.sin(t * 17 + i * 2) * .18, 1) }); return f }
// ---------- comedor de Jen ----------  o: {velas: true, torta: true, navidad, maquina (en el pasillo, a la derecha), hora}
// mesa 2.4×1.1 con mantel (tapa .77). marcas: tu (sentada al frente-izq), brock (sentado a la derecha), jen (parada detrás), jenSilla, sillon (BROCK recostado), brockParado, maquina (frente a la máquina)
export async function setComedor(M, o = {}) { const K = kit(M); await cargarFuentes(); const noche = (o.hora ?? 'interior') === 'interiorNoche';
  sala(K, {w: 10, d: 6.4, h: 3.4, pisoColor: '#a9714a', pared: '#e9b9a0', zocalo: '#fff1df', zocaloH: .7, rodapie: '#6b4030', ventanas: [{lado: 'fondo', x: -1.3, y: 1.15, w: 1.6, h: 1.25, cortina: '#c4473f'}], puertas: [{lado: 'fondo', x: 3.6, w: 1.5, h: 2.5, hoja: false}]});
  luz(M, o.hora ?? 'interior', {radio: 7, brillo: noche ? 1.4 : .85}); relleno(M, 0, 2.4, .8, noche ? 7 : 3);
  PR.lampColgante(K, {x: 0, y: 3.4, z: -.1, cable: .9, luz: 2.5, alcance: 4});
  PR.alfombra(K, {x: 0, z: .1, w: 3.6, d: 2.5, color: '#f3d2a0', borde: '#8f3b52'});
  K.rb(2.4, .06, 1.1, '#8a5a3c', 0, .71, 0, {rad: .02}); for (const a of [-1, 1]) for (const b of [-1, 1]) K.rb(.09, .69, .09, '#74482f', a * 1.08, .345, b * .43, {rad: .02});
  K.rb(2.5, .02, 1.18, '#fdf8ee', 0, .755, 0, {rad: .006}); for (const b of [-1, 1]) K.rb(2.5, .14, .012, '#f3ead8', 0, .69, b * .595, {rad: .004}); for (const a of [-1, 1]) K.rb(.012, .14, 1.18, '#f3ead8', a * 1.255, .69, 0, {rad: .004});
  const torta = K.grupo(0, .766, .05); const velas = []; K.cy(.26, .015, '#dfe3ea', 0, .008, 0, {parent: torta, seg: 30}); K.cy(.21, .14, '#f7c1d3', 0, .086, 0, {parent: torta, seg: 30}); K.cy(.215, .035, '#fff8f2', 0, .17, 0, {parent: torta, seg: 30}); for (let i = 0; i < 12; i++) K.sp(.028, '#fff8f2', Math.cos(i * .524) * .2, .15, Math.sin(i * .524) * .2, {parent: torta, s: [1, 1.4, 1]});
  if (o.velas !== false) for (let i = 0; i < 7; i++) velas.push(vela(K, Math.cos(i * .9) * (i ? .11 : 0), .185, Math.sin(i * .9) * (i ? .11 : 0), torta, i)); torta.visible = o.torta !== false;
  const platos = [[-.72, .28], [.72, .28], [0, -.35]].map(([x, z]) => { const g = K.grupo(x, .766, z); K.cy(.17, .014, '#ffffff', 0, .007, 0, {parent: g, seg: 28}); K.to(.15, .006, VEND.turquesa, 0, .015, 0, {parent: g, rx: PI / 2}); K.rb(.11, .06, .08, '#f7c1d3', 0, .045, 0, {parent: g, rad: .015}); K.bx(.015, .008, .16, P.acero, .23, .006, 0, {parent: g}); return g });
  silla(K, -1.6, .05, PI / 2, '#5f7f9f'); silla(K, 1.6, .05, -PI / 2, '#5f7f9f'); silla(K, 0, -.92, 0, '#5f7f9f');
  // sillón de BROCK (izquierda)
  const sx = -3.1, sz = -1.5, vs = '#6a8f5a'; K.rb(1.0, .3, .85, vs, sx, .22, sz, {rad: .1}); K.rb(.9, .12, .72, '#7ba069', sx, .43, sz + .05, {rad: .05}); K.rb(1.0, .75, .26, vs, sx, .75, sz - .34, {rad: .12, rx: -.15}); for (const s of [-1, 1]) K.rb(.2, .5, .85, vs, sx + s * .55, .38, sz, {rad: .09});
  PR.cuadro(K, {x: .9, y: 2.0, z: -3.16, w: .8, h: .55, tex: texCartel(K, [{t: 'HOME', col: '#6b4030'}], {w: 500, h: 340, fondo: '#fff1df'})});
  PR.planta(K, {x: -4.4, z: -2.6, tipo: 'alta', h: 1.4});
  if (o.navidad) { const cols = ['#ff5348', '#ffd23f', '#44e07a', '#6fa8ff']; for (let i = 0; i < 60; i++) { const x = -4.8 + i * .163, y = 2.95 - Math.abs(Math.sin(i * .314)) * .22; K.sp(.048, K.mat(cols[i % 4], {e: cols[i % 4], ei: 1.6}), x, y, -3.08, {cast: false, seg: 8}); K.sp(.028, '#2f7a4a', x + .08, y + .03, -3.12, {cast: false, seg: 8, flat: true}) }
    const a = K.grupo(4.35, 0, -2.0); for (let i = 0; i < 4; i++) K.co(.55 - i * .1, .6, '#2f7a4a', 0, .55 + i * .38, 0, {parent: a, seg: 10, flat: true}); K.sp(.09, K.mat(VEND.oro, {e: VEND.oro, ei: 1}), 0, 2.0, 0, {parent: a}); for (let i = 0; i < 16; i++) { const g = i * 2.4, y = .5 + i * .085, r = .48 - i * .022; K.sp(.045, cols[i % 4], Math.cos(g) * r, y, Math.sin(g) * r, {parent: a, m: .5, r: .25}) } }
  const maquina = o.maquina ? expendedora(K, {x: 2.35, z: -2.75, calco: 'nueva', lector: true}) : null;
  return {marcas: {tu: {x: -1.55, y: ySentado(.48), z: .05, ry: 1.25}, tuParada: {x: -1.75, y: 0, z: .25, ry: 1.0}, brock: {x: 1.55, y: ySentado(.48), z: .05, ry: -1.25}, brockParado: {x: 1.75, y: 0, z: .45, ry: -.75}, jen: {x: .35, y: 0, z: -.88, ry: .1}, jenSilla: {x: 0, y: ySentado(.48), z: -.92, ry: 0}, sillon: {x: sx, y: ySentado(.5), z: sz + .05, ry: .35}, maquina: {x: 2.0, y: 0, z: -1.75, ry: 2.7}}, piezas: {torta, velas, platos, maquina, tapa: .766}} }

// ---------- el garaje de Brock (entrada, mañana fría) ----------  marcas: brock (en el portón), reposera, tu; piezas: camioneta
export async function setGaraje(M, o = {}) { const K = kit(M); await cargarFuentes(); luz(M, o.hora ?? 'manana', {radio: 9, brillo: .6});
  K.bx(50, .2, 40, '#c9d3c4', 0, -.12, -6, {cast: false}); K.bx(5.4, .05, 8, '#b9bcc4', 0, 0, 1.6, {cast: false}); for (const z of [-.6, 1.4, 3.4]) K.bx(5.4, .052, .03, '#9a9da6', 0, .002, z, {cast: false});
  const pared = '#d9c1a0'; for (const s of [-1, 1]) K.rb(1.6, 2.8, .3, pared, s * 2.9, 1.4, -2.6, {rad: .02}); K.rb(7.4, .6, .3, pared, 0, 2.75, -2.6, {rad: .02}); K.rb(7.8, .14, .8, '#7a4a4a', 0, 3.12, -2.5, {rad: .04});
  K.bx(4.2, 2.45, .1, '#5b5560', 0, 1.22, -4.2, {cast: false}); for (const s of [-1, 1]) K.bx(.1, 2.45, 1.6, '#6d6672', s * 2.1, 1.22, -3.45, {cast: false}); for (let i = 0; i < 4; i++) K.rb(4.2, .14, .06, '#e9e2d6', 0, 2.38 - i * .035, -2.62 - i * .16, {rad: .015});
  PR.estante(K, {x: -1.35, z: -3.9, w: 1.2, h: 1.7}); for (let i = 0; i < 5; i++) K.rb(.55, .36, .45, '#d6a463', 1.2 + (i % 2) * .5, .2 + ((i / 2) | 0) * .37, -3.7, {rad: .02}); neumaticos(K, {x: .15, z: -3.7, n: 3}); relleno(M, 0, 2.2, -2.9, 5);
  placa(K, '1207', .5, .24, {x: 2.9, y: 2.0, z: -2.43, fondo: VEND.tinta, col: '#ffffff'});
  // reposera
  const rx = 1.75, rz = -.7; for (let i = 0; i < 5; i++) { K.rb(.6, .03, .1, i % 2 ? '#ffffff' : VEND.naranja, rx, .44, rz - .18 + i * .1, {rad: .01}); K.rb(.6, .1, .03, i % 2 ? '#ffffff' : VEND.naranja, rx, .56 + i * .1, rz - .24 - i * .045, {rad: .01}) } for (const s of [-1, 1]) { K.rb(.04, .04, .6, P.acero, rx + s * .34, .66, rz, {m: .8}); K.cy(.022, .66, P.acero, rx + s * .32, .32, rz + .22, {m: .8, rx: .2}); K.cy(.022, .66, P.acero, rx + s * .32, .32, rz - .24, {m: .8, rx: -.3}) }
  const cam = camioneta(K, {x: -2.0, y: 0, z: 1.3, ry: -.55, carga: o.carga === undefined ? 'carretilla' : o.carga});
  await Promise.all([M.put('tree_oak', {x: -6.5, z: -4, h: 4}), M.put('tree_fat', {x: 6.5, z: -3.5, h: 3.4})]);
  return {marcas: {brock: {x: .55, y: 0, z: -1.5, ry: -.2}, reposera: {x: rx, y: ySentado(.52), z: rz, ry: -.25}, tu: {x: -.35, y: 0, z: -.2, ry: .9}, llaves: [.2, 1.0, -.8]}, piezas: {camioneta: cam}} }

// ---------- depósito mayorista ----------  piezas: carro (grupo, mover con .position), torres
export async function setDeposito(M, o = {}) { const K = kit(M); await cargarFuentes(); luz(M, o.hora ?? 'interiorFrio', {radio: 8, brillo: .7});
  K.bx(30, .1, 20, '#b6b9c1', 0, -.05, 0, {cast: false}); K.bx(30, 8, .2, '#d8dde6', 0, 4, -4.6, {cast: false});
  const cols = [VEND.rojo, VEND.naranja, VEND.turquesa, VEND.azul, '#eef2f7']; for (let n = 0; n < 4; n++) { const y = .1 + n * .95; K.rb(11, .09, 1.0, '#e8862f', 0, y, -3.6, {rad: .01}); for (let i = 0; i < 12; i++) { const x = -5 + i * .91; if ((i + n * 3) % 7 === 6) continue; cajaLatas(K, {x, y: y + .05, z: -3.4, nx: 6, nz: 2, color: cols[(i + n) % 5]}); K.rb(.68, .3, .7, '#d6a463', x, y + .42, -3.7, {rad: .02}) } } for (let x = -5.5; x <= 5.6; x += 2.75) K.rb(.1, 4, .1, '#2f5fa8', x, 2, -3.1, {rad: .01});
  placa(K, 'WAREHOUSE CLUB', 2.6, .42, {x: 0, y: 3.4, z: -2.9, fondo: '#2d4f8a', col: '#ffffff'}); placa(K, 'DRINKS · AISLE 7', 1.5, .3, {x: -2.6, y: 2.95, z: -2.9, fondo: VEND.rojo, col: '#ffffff'});
  const torres = []; for (const [x, z, n, c] of [[-2.4, -1.6, 5, VEND.rojo], [-3.2, -.9, 3, VEND.naranja], [2.5, -1.7, 6, VEND.turquesa]]) { for (let i = 0; i < n; i++) torres.push(cajaLatas(K, {x, y: i * .2, z, nx: 5, nz: 4, color: c})) }
  const carro = K.grupo(.5, 0, .1), p = {parent: carro}; K.rb(1.25, .07, .75, '#8a92a5', 0, .24, 0, {...p, m: .6, rad: .02}); for (const a of [-1, 1]) for (const b of [-1, 1]) K.cy(.09, .07, '#23252d', a * .5, .09, b * .3, {...p, rx: PI / 2}); for (const s of [-1, 1]) K.cy(.022, .75, P.acero, -.62, .62, s * .3, {...p, m: .8}); K.cy(.022, .62, VEND.rojo, -.62, 1.0, 0, {...p, rx: PI / 2});
  for (let i = 0; i < 4; i++) for (let j = 0; j < (i < 2 ? 2 : 1); j++) cajaLatas(K, {parent: carro, x: -.3 + j * .55, y: .28 + i * .2, z: 0, nx: 4, nz: 5, color: cols[(i + j) % 3]});
  return {marcas: {tu: {x: -.4, y: 0, z: .15, ry: PI / 2}, frente: {x: -1.4, y: 0, z: .6, ry: .4}}, piezas: {carro, torres}} }

// ---------- mapa de Tulsa con la Ruta 66 (tablero, piso y=.1) ----------
// piezas.pines[0..4] = call center A, call center B, gomería, lavandería, motel (ocultos salvo o.pines = n) · nuevos.chapa / nuevos.danza · lugares · camion.en(u 0..1) recorre los cinco · tachar(f) tacha el call center
export async function setMapaTulsa(M, o = {}) { const K = kit(M); await cargarFuentes(); luz(M, o.hora ?? 'mediodia', {radio: 8, brillo: .55});
  K.bx(40, .1, 30, '#8a6a52', 0, -.2, 0, {cast: false}); K.rb(9.4, .2, 6.4, '#d6e6b6', 0, 0, 0, {rad: .06});
  for (let i = 0; i < 26; i++) { const u = i / 25, x = -4.5 + u * 9, z = 2.5 - u * 2.3 + Math.sin(u * 8) * .18; K.rb(.5, .03, .6, '#6fb8e8', x * .99, .11 + (i % 2) * .002, z + .35, {rad: .012, cast: false, ry: .25}) }
  for (let z = -2.4; z <= 2.4; z += 1.2) K.bx(8.9, .012, .09, '#b9bcc6', 0, .106, z, {cast: false}); for (let x = -3.9; x <= 4; x += 1.3) K.bx(.09, .013, 6.0, '#b9bcc6', x, .107, 0, {cast: false});
  // Ruta 66: diagonal oeste → este
  const r66 = K.grupo(0, .116, -.25, {ry: .1}); K.bx(9.2, .02, .34, '#5b6070', 0, 0, 0, {parent: r66, cast: false}); for (let x = -4.4; x < 4.5; x += .45) K.bx(.2, .005, .03, '#ffd23f', x, .014, 0, {parent: r66, cast: false});
  const escudo = (x) => placa(K, ['ROUTE', '66'], .42, .42, {x, y: .42, z: -.25 - x * .1 - .35, fondo: '#fff8ec', col: '#23252d'}); escudo(-3.4); escudo(3.5);
  placa(K, 'TULSA', 1.9, .5, {x: 0, y: .55, z: -2.95, fondo: '#2d4f8a', col: '#fff6ef'}); const r = rnd(29);
  const sitios = [[-2.3, -1.5], [-1.5, -1.7], [2.5, -1.1], [.5, 1.1], [-2.8, .6], [3.1, 1.4], [1.6, -2.0]];
  for (let i = 0; i < 90; i++) { const x = -4.4 + r() * 8.8, z = -2.6 + r() * 5.2, h = .12 + r() * (Math.hypot(x, z) < 1.2 ? .55 : .14); if (sitios.some(([a, b]) => Math.hypot(a - x, b - z) < .65) || Math.abs(z + .25 + x * .1) < .34) continue; K.rb(.22, h, .22, ['#e8766a', '#f5b83d', '#7aa7e0', '#d9a066', '#c7a4e8', '#eef2f7'][i % 6], x, .1 + h / 2, z, {rad: .018}) }
  const lugar = (i, nom, c, techo) => { const [x, z] = sitios[i], g = K.grupo(x, .1, z); K.rb(.62, .3, .46, c, 0, .15, 0, {parent: g, rad: .025}); K.rb(.68, .06, .52, techo, 0, .32, 0, {parent: g, rad: .015}); K.rb(.13, .18, .02, '#3a2f33', 0, .09, .235, {parent: g, rad: .004}); placa(K, nom, .72, .17, {parent: g, y: .03, z: .36, rx: -.9, fondo: '#fff8ec'}); return g };
  const lugares = {call: K.grupo(), gomeria: lugar(2, 'TIRE SHOP', '#8a92a5', '#3d4254'), lavanderia: lugar(3, 'LAUNDRY', '#7fc4e8', '#2f6fd0'), motel: lugar(4, 'MOTEL', '#f5a596', '#8f3b52'), chapa: lugar(5, 'BODY SHOP', '#f5b83d', '#5b6475'), danza: lugar(6, 'DANCE', '#f7c1d3', '#a45bd6')};
  const cc = lugares.call; K.rb(1.25, .42, .6, '#c7cfda', -1.9, .31, -1.65, {parent: cc, rad: .025}); for (let i = 0; i < 6; i++) K.bx(.13, .17, .012, '#6fb8e8', -2.35 + i * .18, .34, -1.345, {parent: cc}); placa(K, 'CALL CENTER', .95, .18, {parent: cc, x: -1.9, y: .13, z: -1.22, rx: -.9});
  const pin = (x, z, n, col) => { const g = K.grupo(x, .9, z); K.co(.11, .28, col, 0, 0, 0, {parent: g, rx: PI}); K.sp(.17, col, 0, .21, 0, {parent: g}); K.panel(.22, .22, texCartel(K, [{t: String(n), col: '#ffffff'}], {w: 200, h: 200}), 0, .21, .175, {parent: g, alpha: true, ei: .6}); g.visible = false; K.tick(t => { g.position.y = .9 + Math.sin(t * 2.4 + n) * .025 }); return g };
  const pines = [pin(-2.25, -1.65, 1, VEND.turquesa), pin(-1.55, -1.65, 2, VEND.turquesa), pin(2.5, -1.1, 3, VEND.turquesa), pin(.5, 1.1, 4, VEND.turquesa), pin(-2.8, .6, 5, VEND.turquesa)]; pines.slice(0, o.pines ?? 0).forEach(q => { q.visible = true });
  const nuevos = {chapa: pin(3.1, 1.4, 1, VEND.naranja), danza: pin(1.6, -2.0, 2, VEND.naranja)}; lugares.chapa.visible = lugares.danza.visible = !!o.nuevos; nuevos.chapa.visible = nuevos.danza.visible = !!o.nuevos;
  const cam = camioneta(K, {s: .24, y: .12, carga: 'latas'}); const ruta = [[-3.9, .3], [-2.25, -1.15], [-1.55, -1.2], [2.5, -.6], [.5, 1.65], [-2.8, 1.15]];
  cam.en = u => { const x = clamp(u) * (ruta.length - 1), i = Math.min(ruta.length - 2, x | 0), f = x - i, [a, b] = ruta[i], [c2, d] = ruta[i + 1]; cam.position.set(a + (c2 - a) * f, .12, b + (d - b) * f); cam.rotation.y = Math.atan2(-(d - b), c2 - a); cam.ruedas(u * 60) }; cam.en(0); cam.visible = o.camion !== false;
  const tach = K.grupo(-1.9, .82, -1.4); for (const s of [-1, 1]) K.rb(1.3, .09, .05, VEND.rojo, 0, 0, 0, {parent: tach, rz: s * .42, rad: .02}); const tachar = f => { tach.visible = f > .01; tach.scale.setScalar(Math.max(.01, clamp(f))) }; tachar(o.tachado ? 1 : 0);
  return {marcas: {sitios}, piezas: {pines, nuevos, lugares, camion: cam, tachar}} }

// ---------- sala de descanso del call center ----------
// o: {calor 0..1 (termómetro), puertas (frente de vidrio, para verla desde afuera), candado, apagada (luces apagadas: las máquinas brillan solas), hora}
// marcas: frente (TÚ frente a la máquina de bebidas, de espaldas a cámara), lado (TÚ de costado), gerente, tecnico (piso), vidrio (afuera, mirando adentro), cola[]
export async function setDescanso(M, o = {}) { const K = kit(M); await cargarFuentes(); const osc = !!o.apagada;
  sala(K, {w: 9, d: 5.6, h: 3.3, pisoColor: osc ? '#5a6070' : '#a8b0bd', pared: osc ? '#4d5570' : '#dfe6d2', zocalo: osc ? '#3d4560' : '#9fb8a0', zocaloH: .8, rodapie: '#3d4a44', ventanas: [{lado: 'fondo', x: -2.7, y: 1.3, w: 1.4, h: 1.0}]});
  luz(M, osc ? 'interiorNoche' : (o.hora ?? 'interior'), {radio: 6.5, brillo: osc ? 1.1 : .72});
  const bebidas = expendedora(K, {x: -.65, z: -2.4, calco: o.calco ?? 'nueva', lector: o.lector ?? false}), snacks = expendedora(K, {x: .65, z: -2.4, tipo: 'snacks', calco: o.calco ?? 'nueva', lector: o.lector ?? false});
  if (osc) { relleno(M, -.65, 1.3, -1.6, 4, '#ff8a80', 3); relleno(M, .65, 1.3, -1.6, 4, '#8ab4ff', 3) }
  placa(K, 'BREAK ROOM', 1.4, .32, {x: 0, y: 2.55, z: -2.72, fondo: '#2f6b62', col: '#ffffff'});
  const term = termometro(K, {x: 1.75, y: 1.6, z: -2.76, temp: o.calor ?? .3});
  // aire acondicionado que gotea
  const aire = K.grupo(2.9, 2.55, -2.62); K.rb(1.0, .36, .3, '#eef2f7', 0, 0, 0, {parent: aire, rad: .06}); for (let i = 0; i < 4; i++) K.bx(.85, .018, .01, '#8a93a5', 0, -.12 + i * .035, .156, {parent: aire}); const gota = K.sp(.028, K.mat('#9fd8ff', {e: '#7fc8ff', ei: .4, op: .9}), .3, -.2, .1, {parent: aire, s: [1, 1.5, 1]}); gota.visible = false; aire.gotear = (t0 = 0) => K.tick(t => { const u = ((t - t0) % .9) / .9; gota.visible = t >= t0; gota.position.y = -.2 - u * u * 2.3 });
  PR.mesaRedonda(K, {x: -2.9, z: -.6, r: .5, h: .72}); silla(K, -3.6, -.5, PI / 2, '#5b7fa8'); silla(K, -2.3, -.9, -PI / 3, '#5b7fa8'); PR.planta(K, {x: 3.9, z: -1.6, tipo: 'alta', h: 1.2});
  let puertas = null, cad = null, can = null;
  if (o.puertas) { puertas = K.grupo(0, 0, .9); for (const s of [-1, 1]) { const h = K.grupo(s * .93, 0, 0, {parent: puertas}); for (const a of [-1, 1]) K.rb(.08, 2.5, .07, '#5b6475', a * .89, 1.25, 0, {parent: h, rad: .015}); for (const y of [.04, .35, 2.46]) K.rb(1.84, .1, .07, '#5b6475', 0, y, 0, {parent: h, rad: .015}); K.bx(1.72, 2.36, .006, K.vidrio(.14, '#cfe6ff'), 0, 1.25, 0, {parent: h, cast: false, recv: false}); K.cy(.028, .5, P.acero, -s * .76, 1.15, .09, {parent: h, m: .9}) }
    for (const s of [-1, 1]) K.rb(2.7, 2.6, .25, '#b9b3a6', s * 3.2, 1.3, 0, {parent: puertas, rad: .02}); K.rb(9.2, .6, .27, '#b9b3a6', 0, 2.85, 0, {parent: puertas, rad: .02}); placa(K, 'CALL CENTER', 1.6, .34, {parent: puertas, y: 2.83, z: .15, fondo: '#2d4f8a', col: '#ffffff'}); K.bx(12, .06, 4, '#a8a4a0', 0, -.04, 2.2, {parent: puertas, cast: false});
    relleno(M, -.4, 1.9, 2.6, osc ? 5 : 2, '#c9d4ff', 6);
    if (o.candado) { cad = cadena(K, {parent: puertas, y: 1.18, z: .15, w: .42, panza: .14}); can = candado(K, {parent: puertas, y: .95, z: .2, s: 1.15}) } }
  return {marcas: {frente: {x: -.65, y: 0, z: -1.5, ry: PI}, lado: {x: -1.75, y: 0, z: -1.6, ry: 1.25}, tecnico: {x: .2, y: .14, z: -1.4, rz: PI / 2, ry: .15}, gerente: {x: 1.8, y: 0, z: -1.0, ry: -.5}, vidrio: {x: -.35, y: 0, z: 1.45, ry: PI}, cola: [{x: -1.6, y: 0, z: -.9, ry: 2.6}, {x: .5, y: 0, z: -.7, ry: -2.8}, {x: 1.5, y: 0, z: -1.5, ry: -1.8}]}, piezas: {bebidas, snacks, termometro: term, aire, puertas, cadena: cad, candado: can}} }

// ---------- gomería de Dale ----------  marcas: dale, tu, lugnut, maquinaF; piezas: maquina
export async function setGomeria(M, o = {}) { const K = kit(M); await cargarFuentes();
  sala(K, {w: 9, d: 5.6, h: 3.3, pisoColor: '#8b8f99', pared: '#c9a47a', zocalo: '#6d7486', zocaloH: .9, rodapie: '#3d4254', puertas: [{lado: 'fondo', x: -2.9, w: 2.0, h: 2.4, hoja: false}]});
  luz(M, o.hora ?? 'interior', {radio: 6.5, brillo: .85});
  placa(K, "DALE'S TIRES", 2.0, .45, {x: .1, y: 2.65, z: -2.72, fondo: '#23252d', col: '#ffd23f'});
  neumaticos(K, {x: -1.2, z: -2.3, n: 6}); neumaticos(K, {x: -.55, z: -2.35, n: 4}); neumaticos(K, {x: 3.2, z: -2.1, n: 5}); neumaticos(K, {x: 3.7, z: -1.2, n: 2});
  for (let i = 0; i < 3; i++) K.to(.28, .11, '#23252d', 2.2 + i * .02, 1.6 + (i % 2) * .03, -2.68, {r: .85, s: [.8, .8, .8]});
  const maquina = expendedora(K, {x: 1.0, z: -2.35, calco: o.calco ?? 'nueva', lector: o.lector ?? false});
  K.rb(1.3, .9, .6, '#b0443c', -2.6, .45, -.9, {rad: .04}); K.rb(1.4, .06, .68, '#d6a463', -2.6, .93, -.9, {rad: .015}); PR.registradora?.(K, {x: -2.9, y: .96, z: -.9, s: .6});
  return {marcas: {dale: {x: -1.6, y: 0, z: -.9, ry: .65}, tu: {x: .25, y: 0, z: -1.2, ry: .45}, lugnut: {x: -.6, y: 0, z: -.4, ry: .35}, maquinaF: {x: 1.0, y: 0, z: -1.45, ry: PI}}, piezas: {maquina}} }

// ---------- la lavandería (chica) ----------  marcas: tu, pruitt, maquinaF, rodilla; piezas: maquina, tambores (giran solos)
export async function setLavanderia(M, o = {}) { const K = kit(M); await cargarFuentes();
  sala(K, {w: 9, d: 5.4, h: 3.3, pisoColor: '#8fc4ea', pared: '#ffd093', zocalo: '#5f9fe8', zocaloH: 1.0, rodapie: '#244f9a', ventanas: [{lado: 'fondo', x: 3.0, y: 1.3, w: 1.6, h: 1.2}]});
  luz(M, o.hora ?? 'interior', {radio: 6.5, brillo: .82});
  const tambores = []; for (let i = 0; i < 4; i++) { const g = lavarropasFrontal(K, {x: -3.3 + i * .9, y: .12, z: -2.15, n: i + 1}); tambores.push(g.userData.tambor) } K.rb(3.7, .12, .85, '#244f9a', -1.95, .06, -2.18, {rad: .02}); K.tick(t => tambores.forEach((tb, i) => { if (i !== 2) tb.rotation.z = -t * (4 + i * .3) }));
  placa(K, 'COIN LAUNDRY', 2.2, .42, {x: -1.9, y: 2.5, z: -2.62, fondo: '#2f6fd0', col: '#ffffff'});
  const maquina = expendedora(K, {x: .9, z: -2.2, tipo: o.tipo ?? 'snacks', calco: o.calco ?? 'vencida', precinto: o.precinto ?? 0});
  K.rb(1.4, .06, .6, '#eef2f7', -2.4, .85, .1, {rad: .015}); for (const s of [-1, 1]) K.rb(.08, .84, .5, '#8a93a5', -2.4 + s * .6, .42, .1, {rad: .01}); for (let i = 0; i < 4; i++) K.rb(.42, .05, .36, [VEND.rojo, VEND.turquesa, '#fff8ec', VEND.violeta][i], -2.6, .91 + i * .052, .1, {rad: .02});
  silla(K, 2.9, -1.6, -.4, '#f5b83d');
  return {marcas: {tu: {x: -.45, y: 0, z: -1.15, ry: .55}, pruitt: {x: 1.9, y: 0, z: -1.25, ry: -.9}, maquinaF: {x: .9, y: 0, z: -1.3, ry: PI}}, piezas: {maquina, tambores}} }

// ---------- motel de la Ruta 66 ----------  o: {hora: 'noche'(def)|'atardecer'|'manana'}. marcas: tu, maquinaF; piezas: maquina, cartel
export async function setMotel(M, o = {}) { const K = kit(M); await cargarFuentes(); const hora = o.hora ?? 'noche', noche = hora === 'noche';
  K.bx(60, .2, 40, '#b98a63', 0, -.15, -8, {cast: false}); K.bx(40, .06, 5, '#4b4f5c', 0, -.04, 3.4, {cast: false}); K.bx(9, .1, 1.5, '#d9cdb8', 0, 0, -1.4, {cast: false}); for (let x = -8; x < 8; x += 1.1) K.bx(.5, .065, .08, '#ffd23f', x, -.035, 3.8, {cast: false});
  luz(M, hora, {radio: 10, brillo: noche ? 1.4 : .9});
  K.rb(8.2, 2.6, 1.2, '#f2b9a0', 0, 1.3, -2.75, {rad: .03}); K.rb(8.6, .18, 2.2, '#3f8f8a', 0, 2.68, -2.3, {rad: .04});
  [-3.1, -1.5, 1.9, 3.5].forEach((x, i) => { K.rb(.82, 1.75, .06, '#2f8f8a', x, .88, -2.13, {rad: .012}); K.sp(.04, P.dorado, x + .26, .85, -2.08, {m: .8}); placa(K, String(i + 2), .18, .16, {x, y: 1.45, z: -2.09, fondo: '#fff8ec'}); K.bx(.45, .55, .03, K.mat(noche && i % 3 === 0 ? '#ffd98a' : '#9fc4dc', noche && i % 3 === 0 ? {e: '#ffca6a', ei: .9} : {r: .2}), x + .68, 1.3, -2.13, {}) });
  for (const x of [-4, -.8, .95, 4]) K.cy(.05, 2.6, '#fff8ec', x, 1.3, -1.35);
  const maquina = expendedora(K, {x: .1, y: .05, z: -1.72, calco: o.calco ?? 'nueva', color: o.color ?? '#2f6fd0'});
  // cartel de neón
  const cartel = K.grupo(-3.6, 0, -.4, {ry: .3}); K.cy(.09, 3.4, '#5b6475', 0, 1.7, -.08, {parent: cartel}); const neon = (txt, w, h, y, fondo, col) => { K.rb(w, h, .14, fondo, 0, y, 0, {parent: cartel, rad: .06}); K.panel(w * .92, h * .86, texCartel(K, [{t: txt, col}], {w: 800, h: Math.round(800 * h / w), margen: .9}), 0, y, .075, {parent: cartel, alpha: true, ei: noche ? 1.3 : .4}) };
  neon('ROUTE 66', 1.7, .55, 3.35, '#23252d', '#ff6fa8'); neon('MOTEL', 1.7, .6, 2.72, '#23252d', '#7fffe0'); neon('VACANCY', 1.0, .26, 2.22, '#3a1f2a', '#ffd23f');
  if (noche) { relleno(M, .1, 2.2, -.7, 7, '#ffdcae', 6); relleno(M, -3.4, 2.8, .6, 6, '#ff8fc0', 7); relleno(M, 2.5, 2.5, 2.5, 7, '#c9d4ff', 10); contraluz(M, 8, 10, -6, {color: '#8fa6ff', int: .6}) }
  return {marcas: {tu: {x: -.95, y: .05, z: -1.15, ry: .6}, maquinaF: {x: .1, y: .05, z: -.9, ry: PI}}, piezas: {maquina, cartel}} }

// ---------- taller de chapa (fondo chico) ----------
export async function setTaller(M, o = {}) { const K = kit(M); await cargarFuentes();
  sala(K, {w: 8, d: 5, h: 3.2, pisoColor: '#8b8f99', pared: '#f0c36a', zocalo: '#5b6475', zocaloH: .9, rodapie: '#2b2f3d'}); luz(M, o.hora ?? 'interior', {radio: 6, brillo: .85});
  placa(K, 'BODY SHOP', 1.7, .4, {x: -1.4, y: 2.5, z: -2.42, fondo: '#23252d', col: '#ffffff'});
  const maquina = expendedora(K, {x: .9, z: -2.05, calco: 'nueva'});
  // puerta de auto suelta sobre caballetes, guardabarros y sopletes
  K.rb(1.3, .75, .1, '#d8343f', -1.8, .85, -1.2, {rad: .08, rx: -.18, r: .25}); K.bx(.9, .3, .02, K.vidrio(.4), -1.75, 1.05, -1.17, {rx: -.18}); K.rb(.2, .045, .04, P.acero, -1.4, .82, -1.12, {rad: .015, m: .8}); K.to(.16, .05, '#23252d', -2.25, .6, -1.1); for (const s of [-1, 1]) K.rb(.08, .5, .5, '#5b6475', -1.8 + s * .5, .25, -1.25, {rad: .02});
  K.to(.4, .1, '#2f6fd0', -3.0, .45, -2.2, {arc: PI}); neumaticos(K, {x: 2.6, z: -2.0, n: 2}); for (let i = 0; i < 3; i++) K.cy(.08, .24, [VEND.azul, VEND.rojo, '#eef2f7'][i], -.6 + i * .2, 1.4, -2.38); K.rb(.8, .04, .25, P.madera, -.4, 1.25, -2.38, {rad: .008});
  return {marcas: {tu: {x: -.15, y: 0, z: -1.2, ry: .35}, duenio: {x: 2.0, y: 0, z: -1.0, ry: -.6}}, piezas: {maquina}} }
// ---------- estudio de danza (fondo chico): espejo, barra y tutús alrededor de la máquina ----------
export async function setDanza(M, o = {}) { const K = kit(M); await cargarFuentes();
  sala(K, {w: 8, d: 5, h: 3.2, pisoColor: '#d6a87a', pared: '#f7d6e4', zocalo: '#ffffff', zocaloH: .6, rodapie: '#8a5a7a'}); luz(M, o.hora ?? 'interior', {radio: 6, brillo: .82});
  K.bx(3.4, 1.9, .03, K.mat('#d8e8f5', {m: .6, r: .1}), -2.1, 1.25, -2.45); K.cy(.035, 3.5, P.madera, -2.1, 1.0, -2.33, {rz: PI / 2}); placa(K, 'DANCE STUDIO', 1.9, .36, {x: -1.8, y: 2.6, z: -2.42, fondo: '#a45bd6', col: '#ffffff'});
  const maquina = expendedora(K, {x: .7, z: -2.05, tipo: 'snacks', calco: 'nueva'});
  const tutu = (x, y, z, c) => { const g = K.grupo(x, y, z); for (let i = 0; i < 3; i++) K.co(.3 - i * .04, .1, K.mat(c, {op: .85}), 0, -i * .03, 0, {parent: g, seg: 18, flat: true}); K.rb(.16, .2, .1, c, 0, .12, 0, {parent: g, rad: .05}); K.to(.05, .006, P.acero, 0, .28, 0, {parent: g, m: .8}); return g };
  K.cy(.022, 1.5, P.acero, 2.35, 1.5, -1.9, {rz: PI / 2, m: .8}); for (const s of [-1, 1]) K.cy(.022, 1.5, P.acero, 2.35 + s * .74, .75, -1.9, {m: .8}); [['#f79ac0', 1.85], ['#ffffff', 2.35], ['#c7a4e8', 2.85]].forEach(([c, x]) => tutu(x, 1.18, -1.88, c)); tutu(-.35, .75, -1.7, '#f79ac0');
  return {marcas: {tu: {x: -.35, y: 0, z: -.9, ry: .35}, alumnas: [{x: -1.8, y: 0, z: -1.5, ry: .6}, {x: 1.9, y: 0, z: -.7, ry: -.5}]}, piezas: {maquina}} }

// ---------- la Ruta 66 de noche (cierre) ----------
// La camioneta (con la máquina atada) queda quieta en x=0 mirando a +x; el mundo pasa hacia -x. piezas: camioneta (bambolea sola), pines[5] (grandes, ocultos; usar pop al subir la cámara)
export async function setRuta(M, o = {}) { const K = kit(M); await cargarFuentes(); luz(M, 'noche', {radio: 12, brillo: 1.5});
  K.bx(90, .2, 60, '#4a3a4f', 0, -.15, 0, {cast: false}); K.bx(90, .06, 3.4, '#33364a', 0, -.03, .3, {cast: false}); const vel = o.vel ?? 3, L = 24;
  const pasa = (g, x0) => K.tick(t => { g.position.x = ((x0 - t * vel + L / 2) % L + L) % L - L / 2 });
  for (let i = 0; i < 24; i++) { const b = K.bx(.5, .065, .07, '#ffd23f', i, -.025, 1.25, {cast: false}); pasa(b, i) }
  const txt = ['MOTEL', 'DINER', 'ROUTE 66', 'GAS', 'PIE', 'TIRES'], cols = ['#ff6fa8', '#7fffe0', '#ffd23f', '#6fa8ff', '#ff8a2a', '#b48cff'];
  txt.forEach((s, i) => { const g = K.grupo(0, 0, -2.6 - (i % 2) * .9); K.cy(.06, 2.0, '#5b6475', 0, 1.0, 0, {parent: g}); K.rb(1.4, .52, .12, '#181a2a', 0, 2.1, 0, {parent: g, rad: .05}); K.panel(1.3, .46, texCartel(K, [{t: s, col: cols[i]}], {w: 600, h: 210, margen: .9}), 0, 2.1, .065, {parent: g, alpha: true, ei: 1.6}); K.to(.9, .02, K.mat(cols[i], {e: cols[i], ei: 1.4}), 0, 2.1, -.02, {parent: g, s: [.9, .42, 1], cast: false}); pasa(g, i * 4) });
  for (let i = 0; i < 12; i++) { const h = .8 + ((i * 7) % 5) * .35, g = K.grupo(0, 0, -6 - (i % 3)); K.rb(1.3, h, .8, '#2f2a4a', 0, h / 2, 0, {parent: g, rad: .03}); for (let j = 0; j < 4; j++) K.bx(.14, .17, .02, K.mat('#ffd98a', {e: '#ffca6a', ei: .9}), -.4 + j * .27, h * (.4 + (j % 2) * .25), .41, {parent: g, cast: false}); pasa(g, i * 2) }
  const r = rnd(61); for (let i = 0; i < 90; i++) K.sp(.03, K.mat('#ffffff', {e: '#ffffff', ei: 2}), -20 + r() * 40, 4 + r() * 8, -14, {cast: false, seg: 6});
  const cam = camioneta(K, {faros: true, carga: 'maquina', z: .3}); K.tick(t => { cam.position.y = Math.abs(Math.sin(t * 7)) * .018; cam.maquina.rotation.z = Math.sin(t * 4.2) * .045; cam.maquina.rotation.x = Math.sin(t * 3.1) * .025; cam.ruedas(t * vel / .34) });
  relleno(M, .5, 2.4, 2.8, 9, '#ffd9b0', 8); relleno(M, -2.5, 2.2, 1.5, 5, '#ff8fc0', 7); contraluz(M, 8, 10, -6, {color: '#8fa6ff', int: .8});
  const pines = [[-4.5, -4], [-1.8, -5.2], [1.2, -4.4], [3.8, -5.6], [6, -3.8]].map(([x, z], i) => { const g = K.grupo(x, 3.4 + (i % 2) * .5, z), m = K.mat(VEND.turquesa, {e: VEND.turquesa, ei: .9}); K.co(.22, .55, m, 0, 0, 0, {parent: g, rx: PI}); K.sp(.33, m, 0, .42, 0, {parent: g}); K.sp(.12, '#ffffff', 0, .45, .3, {parent: g}); g.visible = false; return g });
  return {marcas: {caja: cam.caja}, piezas: {camioneta: cam, pines}} }

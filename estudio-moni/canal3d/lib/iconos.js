// Íconos planos dibujados en canvas (sin letras: solo dibujos, números y $) + texturas compuestas
// (menú con precios, pizarra, pantallas con gráfico, tablet de pedidos, calendario, billetes, recibos, contrato).
// Uso: icono(ctx, 'cono', cx, cy, tam);  const t = T.menu(K, [{ico:'cono', precio:'$4'}, ...])
import {P, rnd} from './kit.js';

const TINTA = '#2b2f3d';
function base(ctx, cx, cy, s, f) { ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s); ctx.lineJoin = ctx.lineCap = 'round'; ctx.lineWidth = .045; ctx.strokeStyle = TINTA; f(ctx); ctx.restore() }
const fs = (c, col) => { c.fillStyle = col; c.fill(); c.stroke() };
const circ = (c, x, y, r, col) => { c.beginPath(); c.arc(x, y, r, 0, Math.PI * 2); fs(c, col) };
const rr = (c, x, y, w, h, r, col) => { c.beginPath(); c.roundRect(x, y, w, h, r); fs(c, col) };
const poly = (c, pts, col) => { c.beginPath(); pts.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); c.closePath(); fs(c, col) };
const lin = (c, pts) => { c.beginPath(); pts.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); c.stroke() };

// Cada ícono se dibuja en un cuadrado unitario [-.5, .5]
export const ICONOS = {
  cono(c) { poly(c, [[-.2, -.02], [.2, -.02], [0, .48]], '#e8b06a'); lin(c, [[-.12, .08], [.06, .3]]); lin(c, [[.12, .08], [-.06, .3]]);
    circ(c, -.12, -.12, .16, P.rosa); circ(c, .12, -.12, .16, P.menta); circ(c, 0, -.3, .15, '#fff1d6'); circ(c, .03, -.45, .04, P.rojo) },
  taza(c) { c.beginPath(); c.arc(.26, .08, .1, -1.4, 1.4); c.lineWidth = .07; c.stroke(); c.lineWidth = .045;
    poly(c, [[-.3, -.08], [.3, -.08], [.24, .3], [-.24, .3]], P.crema); rr(c, -.36, .3, .72, .08, .04, P.madera);
    c.strokeStyle = '#b8a89a'; lin(c, [[-.08, -.18], [-.04, -.28], [-.08, -.4]]); lin(c, [[.08, -.18], [.12, -.28], [.08, -.4]]) },
  tijeras(c) { c.lineWidth = .07; lin(c, [[-.05, -.45], [.12, .12]]); lin(c, [[.05, -.45], [-.12, .12]]); c.lineWidth = .045;
    circ(c, -.18, .26, .14, P.rojo); circ(c, .18, .26, .14, P.rojo); circ(c, -.18, .26, .06, '#fff'); circ(c, .18, .26, .06, '#fff'); circ(c, 0, -.08, .035, P.acero) },
  pesa(c) { rr(c, -.32, -.04, .64, .08, .03, P.acero); rr(c, -.36, -.22, .1, .44, .04, P.tinta); rr(c, -.48, -.15, .1, .3, .04, P.tinta);
    rr(c, .26, -.22, .1, .44, .04, P.tinta); rr(c, .38, -.15, .1, .3, .04, P.tinta) },
  auto(c) { poly(c, [[-.44, .14], [-.44, -.02], [-.26, -.06], [-.14, -.24], [.16, -.24], [.3, -.06], [.44, -.02], [.44, .14]], P.cielo);
    poly(c, [[-.1, -.19], [.12, -.19], [.22, -.07], [-.2, -.07]], '#e9f6ff'); circ(c, -.24, .16, .1, TINTA); circ(c, .24, .16, .1, TINTA); circ(c, -.24, .16, .04, P.acero); circ(c, .24, .16, .04, P.acero) },
  hamburguesa(c) { c.beginPath(); c.ellipse(0, -.08, .4, .28, 0, Math.PI, 0); c.closePath(); fs(c, '#f0a34a');
    poly(c, [[-.42, -.06], [.42, -.06], [.36, .03], [.2, -.01], [0, .05], [-.2, -.01], [-.36, .03]], '#7cc35a'); rr(c, -.4, .02, .8, .1, .05, '#7a4a32');
    poly(c, [[-.38, .1], [.38, .1], [.2, .17], [-.2, .17]], P.manteca); rr(c, -.38, .16, .76, .14, .07, '#f0a34a');
    for (const [x, y] of [[-.15, -.2], [.05, -.25], [.2, -.17], [-.02, -.15]]) { c.beginPath(); c.ellipse(x, y, .025, .012, .3, 0, 7); c.fillStyle = '#fff3d0'; c.fill() } },
  papas(c) { for (const [x, a] of [[-.16, -.15], [-.06, -.05], [.04, .08], [.14, .18], [-.1, .1], [.1, -.1]]) { c.save(); c.translate(x, -.05); c.rotate(a); rr(c, -.035, -.38, .07, .4, .02, P.manteca); c.restore() }
    poly(c, [[-.28, -.04], [.28, -.04], [.22, .42], [-.22, .42]], P.rojo); circ(c, 0, .16, .07, '#fff') },
  llave(c) { circ(c, -.22, -.12, .18, P.dorado); circ(c, -.22, -.12, .07, '#fff'); poly(c, [[-.08, -.16], [.42, .28], [.36, .34], [.27, .26], [.22, .32], [.16, .26], [.2, .2], [-.12, -.08]], P.dorado) },
  casa(c) { poly(c, [[-.42, -.02], [0, -.42], [.42, -.02]], P.rojo); rr(c, -.32, -.04, .64, .44, .02, P.crema); rr(c, -.08, .14, .16, .26, .02, P.madera); rr(c, -.26, .04, .12, .12, .02, P.cielo); rr(c, .14, .04, .12, .12, .02, P.cielo) },
  grafico(c) { lin(c, [[-.42, -.42], [-.42, .4], [.44, .4]]); [[-.3, .3, P.rojo], [-.1, .45, P.manteca], [.1, .6, P.menta], [.3, .78, P.verde]].forEach(([x, h, col]) => rr(c, x - .07, .36 - h * .9, .14, h * .9, .02, col));
    c.lineWidth = .06; c.strokeStyle = P.verde; lin(c, [[-.32, .04], [-.1, -.04], [.1, -.2], [.36, -.4]]); poly(c, [[.38, -.46], [.42, -.3], [.27, -.38]], P.verde) },
  graficoBaja(c) { lin(c, [[-.42, -.42], [-.42, .4], [.44, .4]]); [[-.3, .78, P.verde], [-.1, .6, P.manteca], [.1, .42, P.naranja], [.3, .22, P.rojo]].forEach(([x, h, col]) => rr(c, x - .07, .36 - h * .9, .14, h * .9, .02, col));
    c.lineWidth = .06; c.strokeStyle = P.rojo; lin(c, [[-.32, -.4], [-.1, -.24], [.1, -.1], [.36, .1]]) },
  reloj(c, h = 10, m = 10) { circ(c, 0, 0, .44, '#fff'); for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; lin(c, [[Math.sin(a) * .34, -Math.cos(a) * .34], [Math.sin(a) * .39, -Math.cos(a) * .39]]) }
    const ah = (h % 12 + m / 60) / 12 * Math.PI * 2, am = m / 60 * Math.PI * 2; c.lineWidth = .06; lin(c, [[0, 0], [Math.sin(ah) * .2, -Math.cos(ah) * .2]]); c.lineWidth = .04; lin(c, [[0, 0], [Math.sin(am) * .3, -Math.cos(am) * .3]]); circ(c, 0, 0, .03, P.rojo) },
  dolar(c) { circ(c, 0, 0, .44, P.dorado); circ(c, 0, 0, .34, '#ffd36b'); signo(c, 0, .02, .5, '#b7791f') },
  billete(c) { c.save(); c.rotate(-.15); rr(c, -.46, -.26, .92, .52, .05, P.billete); circ(c, 0, 0, .16, '#d6f0dc'); signo(c, 0, .01, .26, P.billeteOsc); c.restore() },
  cupcake(c) { poly(c, [[-.28, .02], [.28, .02], [.2, .42], [-.2, .42]], P.cielo); for (const x of [-.12, 0, .12]) lin(c, [[x, .06], [x * .8, .38]]);
    c.beginPath(); c.moveTo(-.34, .04); c.quadraticCurveTo(-.36, -.22, -.12, -.24); c.quadraticCurveTo(0, -.42, .14, -.26); c.quadraticCurveTo(.38, -.2, .34, .04); c.closePath(); fs(c, P.rosa); circ(c, .02, -.38, .07, P.rojo) },
  dona(c) { circ(c, 0, 0, .42, '#e8b06a'); c.beginPath(); c.arc(0, 0, .38, 0, 7); c.fillStyle = P.rosa; c.fill(); circ(c, 0, 0, .13, '#fff');
    [[.2, -.2, P.manteca], [-.22, -.12, P.menta], [.05, .26, P.cielo], [-.18, .2, '#fff'], [.27, .1, P.lila]].forEach(([x, y, col]) => { c.save(); c.translate(x, y); c.rotate(x * 9); c.fillStyle = col; c.fillRect(-.05, -.015, .1, .03); c.restore() }) },
  gota(c) { c.beginPath(); c.moveTo(0, -.45); c.bezierCurveTo(.1, -.25, .34, -.02, .32, .14); c.arc(0, .14, .32, 0, Math.PI); c.bezierCurveTo(-.34, -.02, -.1, -.25, 0, -.45); fs(c, P.cielo); c.beginPath(); c.arc(-.12, .14, .1, Math.PI * .6, Math.PI * 1.1); c.strokeStyle = '#fff'; c.lineWidth = .05; c.stroke() },
  estrella(c) { const pts = []; for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2 - Math.PI / 2, r = i % 2 ? .2 : .46; pts.push([Math.cos(a) * r, Math.sin(a) * r + .03]) } poly(c, pts, P.manteca) },
  corazon(c) { c.beginPath(); c.moveTo(0, .4); c.bezierCurveTo(-.55, 0, -.35, -.45, 0, -.18); c.bezierCurveTo(.35, -.45, .55, 0, 0, .4); fs(c, P.rosaFuerte) },
  check(c) { circ(c, 0, 0, .44, P.verde); c.strokeStyle = '#fff'; c.lineWidth = .1; lin(c, [[-.2, 0], [-.05, .16], [.22, -.16]]) },
  cruz(c) { circ(c, 0, 0, .44, P.rojo); c.strokeStyle = '#fff'; c.lineWidth = .1; lin(c, [[-.16, -.16], [.16, .16]]); lin(c, [[.16, -.16], [-.16, .16]]) },
  bolsa(c) { c.beginPath(); c.arc(0, -.16, .14, Math.PI, 0); c.lineWidth = .06; c.stroke(); c.lineWidth = .045; poly(c, [[-.32, -.16], [.32, -.16], [.36, .42], [-.36, .42]], P.carton) },
  pizza(c) { poly(c, [[-.36, -.32], [.36, -.32], [0, .44]], P.manteca); rr(c, -.4, -.42, .8, .14, .07, '#e8a55a'); for (const [x, y] of [[-.12, -.15], [.1, -.12], [0, .1], [.02, -.2]]) circ(c, x, y, .055, P.rojo) },
  croissant(c) { c.beginPath(); c.moveTo(-.46, .14); c.quadraticCurveTo(-.3, -.36, 0, -.3); c.quadraticCurveTo(.3, -.36, .46, .14); c.quadraticCurveTo(.2, .02, 0, .1); c.quadraticCurveTo(-.2, .02, -.46, .14); fs(c, '#e8a55a');
    for (const x of [-.24, -.08, .08, .24]) lin(c, [[x, -.28 + Math.abs(x) * .4], [x * 1.1, .05]]) },
  telefono(c) { rr(c, -.22, -.44, .44, .88, .08, TINTA); rr(c, -.17, -.36, .34, .66, .03, P.cielo); circ(c, 0, .37, .03, '#fff') },
  moto(c) { circ(c, -.26, .2, .14, TINTA); circ(c, .26, .2, .14, TINTA); poly(c, [[-.2, .14], [-.12, -.04], [.18, -.04], [.3, .14]], P.rojo); rr(c, -.36, -.32, .26, .26, .03, P.naranja); lin(c, [[.18, -.04], [.22, -.2], [.32, -.22]]) },
  hotdog(c) { rr(c, -.42, -.06, .84, .24, .12, '#f0b062'); rr(c, -.46, -.12, .92, .14, .07, '#c8553d'); c.strokeStyle = P.manteca; c.lineWidth = .04; lin(c, [[-.32, -.05], [-.2, -.1], [-.08, -.05], [.04, -.1], [.16, -.05], [.28, -.1]]) },
  rayo(c) { poly(c, [[.08, -.46], [-.26, .06], [-.02, .06], [-.1, .46], [.26, -.08], [.02, -.08]], P.manteca) },
  copo(c) { c.strokeStyle = P.cielo; c.lineWidth = .07; for (let i = 0; i < 3; i++) { const a = i * Math.PI / 3; lin(c, [[Math.cos(a) * .42, Math.sin(a) * .42], [-Math.cos(a) * .42, -Math.sin(a) * .42]]) } },
  sol(c) { c.strokeStyle = P.dorado; c.lineWidth = .06; for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; lin(c, [[Math.cos(a) * .3, Math.sin(a) * .3], [Math.cos(a) * .44, Math.sin(a) * .44]]) } c.strokeStyle = TINTA; c.lineWidth = .045; circ(c, 0, 0, .22, P.manteca) },
  persona(c) { circ(c, 0, -.2, .16, P.piel); c.beginPath(); c.arc(0, .38, .3, Math.PI, 0); c.closePath(); fs(c, P.azul) },
  documento(c) { poly(c, [[-.3, -.42], [.16, -.42], [.3, -.28], [.3, .42], [-.3, .42]], '#fff'); c.strokeStyle = P.gris; for (let i = 0; i < 5; i++) lin(c, [[-.2, -.22 + i * .12], [.2 - (i === 4) * .15, -.22 + i * .12]]); c.strokeStyle = P.azul; lin(c, [[-.18, .32], [-.08, .26], [0, .33], [.1, .27]]) },
  peine(c) { rr(c, -.4, -.2, .8, .14, .04, P.lila); for (let i = 0; i < 9; i++) rr(c, -.36 + i * .09, -.08, .04, .3, .02, P.lila) },
  tarjeta(c) { rr(c, -.44, -.28, .88, .56, .07, P.azul); c.fillStyle = TINTA; c.fillRect(-.44, -.16, .88, .1); rr(c, -.32, .02, .16, .12, .02, P.manteca) },
  carrito(c) { lin(c, [[-.46, -.34], [-.32, -.34], [-.2, .16], [.3, .16]]); poly(c, [[-.28, -.22], [.42, -.22], [.34, .06], [-.22, .06]], P.manteca); circ(c, -.14, .3, .07, TINTA); circ(c, .24, .3, .07, TINTA) },
  escuela(c) { poly(c, [[-.44, -.04], [0, -.32], [.44, -.04]], P.rojo); rr(c, -.36, -.06, .72, .46, .02, P.manteca); rr(c, -.08, .14, .16, .26, .02, P.madera); circ(c, 0, -.12, .06, '#fff'); lin(c, [[0, -.32], [0, -.46], [.14, -.42], [0, -.38]]) },
  sandwich(c) { poly(c, [[-.4, .3], [.4, .3], [0, -.38]], '#f3d39a'); poly(c, [[-.36, .24], [.36, .24], [0, -.3]], '#7cc35a'); poly(c, [[-.3, .2], [.3, .2], [0, -.22]], '#fbe8c8') },
  jugo(c) { rr(c, -.24, -.3, .48, .72, .04, P.naranja); rr(c, -.16, -.1, .32, .3, .04, '#fff'); circ(c, 0, .05, .1, P.manteca); c.lineWidth = .05; lin(c, [[.1, -.3], [.14, -.46], [.24, -.46]]) },
  manzana(c) { circ(c, -.1, .06, .3, P.rojo); circ(c, .1, .06, .3, P.rojo); c.beginPath(); c.ellipse(.12, -.32, .12, .06, -.5, 0, 7); fs(c, P.verde) },
  caja(c) { poly(c, [[-.4, -.16], [0, -.36], [.4, -.16], [0, .04]], '#e8b878'); poly(c, [[-.4, -.16], [0, .04], [0, .44], [-.4, .24]], P.carton); poly(c, [[.4, -.16], [0, .04], [0, .44], [.4, .24]], '#c08a4e') },
  lluvia(c) { c.beginPath(); c.arc(-.12, -.1, .2, Math.PI * .8, Math.PI * 1.8); c.arc(.12, -.14, .22, Math.PI * 1.2, Math.PI * .2); c.lineTo(.3, .06); c.lineTo(-.3, .06); c.closePath(); fs(c, P.grisClaro);
    c.strokeStyle = P.cielo; c.lineWidth = .05; for (const x of [-.2, 0, .2]) lin(c, [[x, .16], [x - .05, .32]]) },
  campana(c) { c.beginPath(); c.moveTo(-.32, .22); c.quadraticCurveTo(-.26, -.36, 0, -.36); c.quadraticCurveTo(.26, -.36, .32, .22); c.closePath(); fs(c, P.dorado); circ(c, 0, .3, .07, P.dorado) },
  flechaArriba(c) { poly(c, [[0, -.44], [.34, -.04], [.14, -.04], [.14, .42], [-.14, .42], [-.14, -.04], [-.34, -.04]], P.verde) },
  flechaAbajo(c) { poly(c, [[0, .44], [.34, .04], [.14, .04], [.14, -.42], [-.14, -.42], [-.14, .04], [-.34, .04]], P.rojo) },
  ubicacion(c) { c.beginPath(); c.arc(0, -.14, .28, Math.PI * .8, Math.PI * .2); c.lineTo(0, .44); c.closePath(); fs(c, P.rojo); circ(c, 0, -.14, .1, '#fff') },
  wifi(c) { c.lineWidth = .07; for (const r of [.14, .28, .42]) { c.beginPath(); c.arc(0, .3, r, -Math.PI * .75, -Math.PI * .25); c.stroke() } circ(c, 0, .3, .05, TINTA) },
  apreton(c) { rr(c, -.46, -.08, .4, .24, .1, P.piel); rr(c, .06, -.08, .4, .24, .1, '#c98a5e'); rr(c, -.2, -.14, .4, .3, .14, P.piel) },
  porcentaje(c) { circ(c, -.2, -.22, .12, P.lila); circ(c, .2, .22, .12, P.lila); c.lineWidth = .08; lin(c, [[.26, -.34], [-.26, .34]]) },
};
// signo $ dibujado (no es letra de un idioma)
function signo(c, x, y, s, col) { c.save(); c.translate(x, y); c.fillStyle = col; c.font = `900 ${s}px Arial`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('$', 0, 0); c.restore() }

export function icono(ctx, nombre, cx, cy, tam, ...args) { const f = ICONOS[nombre]; if (!f) throw new Error('icono? ' + nombre); base(ctx, cx, cy, tam, c => f(c, ...args)) }
// números y precios (solo cifras y símbolos)
export function num(ctx, txt, x, y, px, col = TINTA, al = 'center', peso = 900) { ctx.save(); ctx.fillStyle = col; ctx.font = `${peso} ${px}px "Arial Rounded MT Bold", Arial, sans-serif`; ctx.textAlign = al; ctx.textBaseline = 'middle'; ctx.fillText(txt, x, y); ctx.restore() }
const rrect = (ctx, x, y, w, h, r, col, borde) => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); ctx.fillStyle = col; ctx.fill(); if (borde) { ctx.strokeStyle = borde[0]; ctx.lineWidth = borde[1]; ctx.stroke() } };

// ---------- Texturas compuestas (todas devuelven CanvasTexture) ----------
export const T = {
  // ícono solo sobre fondo (círculo o cuadrado)
  icono(K, nombre, {fondo = '#fff6ef', forma = 'circulo', borde = null, px = 256, args = []} = {}) {
    return K.tex(px, px, (c, w) => { if (fondo) { if (forma === 'circulo') { c.beginPath(); c.arc(w / 2, w / 2, w * .48, 0, 7); c.fillStyle = fondo; c.fill(); if (borde) { c.strokeStyle = borde; c.lineWidth = w * .04; c.stroke() } } else rrect(c, 4, 4, w - 8, w - 8, w * .12, fondo, borde && [borde, w * .04]) }
      icono(c, nombre, w / 2, w / 2, w * .72, ...args) }, `ico-${nombre}-${fondo}-${forma}-${borde}-${args}`) },
  // menú: filas de [ícono, precio]; cols = columnas
  menu(K, items, {fondo = '#fff6ef', tinta = TINTA, acento = P.rosaFuerte, cols = 2, w = 1024, h = 640, oscuro = false} = {}) {
    return K.tex(w, h, (c) => { rrect(c, 0, 0, w, h, 30, oscuro ? '#2f3a36' : fondo); if (!oscuro) { c.fillStyle = acento; c.fillRect(0, 0, w, 26); c.fillRect(0, h - 26, w, 26) }
      if (oscuro) { c.strokeStyle = '#8a5a44'; c.lineWidth = 30; c.strokeRect(0, 0, w, h); const R = rnd(7); for (let i = 0; i < 400; i++) { c.fillStyle = `rgba(255,255,255,${R() * .04})`; c.fillRect(R() * w, R() * h, 30, 2) } }
      const filas = Math.ceil(items.length / cols), cw = (w - 60) / cols, rh = (h - 80) / filas, s = Math.min(rh * .8, cw * .4);
      items.forEach((it, i) => { const cx = 30 + (i % cols) * cw, cy = 40 + Math.floor(i / cols) * rh + rh / 2;
        if (oscuro) { c.beginPath(); c.arc(cx + s * .6, cy, s * .52, 0, 7); c.fillStyle = 'rgba(255,255,255,.12)'; c.fill() }
        icono(c, it.ico, cx + s * .6, cy, s * .9); if (!oscuro) { c.strokeStyle = 'rgba(0,0,0,.12)'; c.setLineDash([6, 10]); c.lineWidth = 4; c.beginPath(); c.moveTo(cx + s * 1.25, cy + 6); c.lineTo(cx + cw - 190, cy + 6); c.stroke(); c.setLineDash([]) }
        num(c, it.precio, cx + cw - 40, cy, s * .62, oscuro ? (it.col || '#ffe08a') : (it.col || tinta), 'right') }) }) },
  // pantalla con gráfico de barras (laptop, celular, TV). sube=false para tendencia en baja
  grafico(K, {barras = [3, 4, 3.5, 5, 6, 7.5], sube = true, fondo = '#f7fbff', barra = P.azul, w = 512, h = 320, cifra = null} = {}) {
    return K.tex(w, h, (c) => { c.fillStyle = fondo; c.fillRect(0, 0, w, h); c.fillStyle = '#e6edf6'; c.fillRect(0, 0, w, h * .12);
      for (const [i, col] of [P.rojo, P.manteca, P.verde].entries()) { c.beginPath(); c.arc(20 + i * 22, h * .06, 6, 0, 7); c.fillStyle = col; c.fill() }
      const mx = Math.max(...barras), n = barras.length, x0 = w * .1, y0 = h * .9, bw = (w * .8) / n;
      c.strokeStyle = '#d5dde8'; c.lineWidth = 2; for (let i = 1; i <= 4; i++) { const y = y0 - i * (h * .65) / 4; c.beginPath(); c.moveTo(x0, y); c.lineTo(w * .92, y); c.stroke() }
      barras.forEach((v, i) => { const bh = v / mx * h * .62; rrect(c, x0 + i * bw + bw * .18, y0 - bh, bw * .64, bh, 6, i === n - 1 ? (sube ? P.verde : P.rojo) : barra) });
      c.strokeStyle = sube ? P.verde : P.rojo; c.lineWidth = 6; c.beginPath(); barras.forEach((v, i) => { const x = x0 + i * bw + bw / 2, y = y0 - v / mx * h * .62 - 18; i ? c.lineTo(x, y) : c.moveTo(x, y) }); c.stroke();
      if (cifra) num(c, cifra, w * .9, h * .24, h * .13, sube ? P.verdeOsc : P.rojo, 'right') }, null) },
  // tablet de pedidos: filas [ícono, cantidad, estado]
  pedidos(K, filas, {w = 512, h = 384} = {}) {
    return K.tex(w, h, (c) => { c.fillStyle = '#1f2433'; c.fillRect(0, 0, w, h); c.fillStyle = P.rojo; c.fillRect(0, 0, w, 44); icono(c, 'moto', 34, 22, 36); num(c, String(filas.length), w - 30, 23, 30, '#fff', 'right');
      const rh = (h - 60) / filas.length; filas.forEach(([ic, n, est], i) => { const y = 54 + i * rh; rrect(c, 12, y, w - 24, rh - 8, 10, '#2e3546'); icono(c, ic, 50, y + rh / 2 - 4, rh * .6); num(c, '×' + n, 110, y + rh / 2 - 4, rh * .4, '#fff', 'left');
        rrect(c, w - 130, y + 10, 110, rh - 28, 10, est === 'ok' ? P.verde : est === 'tarde' ? P.rojo : P.dorado); icono(c, est === 'ok' ? 'check' : 'reloj', w - 75, y + rh / 2 - 4, rh * .4, 3, 40) }) }, null) },
  // calendario de pared: dias tachados, uno marcado con círculo
  calendario(K, {tachados = 14, marcado = 20, color = P.rojo, w = 400, h = 460} = {}) {
    return K.tex(w, h, (c) => { c.fillStyle = '#fff'; c.fillRect(0, 0, w, h); c.fillStyle = color; c.fillRect(0, 0, w, 90); num(c, '12', w / 2, 48, 56, '#fff');
      for (let d = 0; d < 35; d++) { const x = 30 + (d % 7) * 49, y = 130 + Math.floor(d / 7) * 64, n = d - 1; if (n < 1 || n > 31) continue; num(c, String(n), x + 12, y, 26, n % 7 === 0 ? P.rojo : TINTA, 'center', 700);
        if (n <= tachados) { c.strokeStyle = 'rgba(232,80,95,.8)'; c.lineWidth = 4; c.beginPath(); c.moveTo(x - 6, y - 14); c.lineTo(x + 30, y + 14); c.stroke() }
        if (n === marcado) { c.strokeStyle = P.verde; c.lineWidth = 6; c.beginPath(); c.arc(x + 12, y, 24, 0, 7); c.stroke() } } }, `cal${tachados},${marcado},${color}`) },
  // reloj digital
  digital(K, hora = '6:30', {col = '#ff5a4e', fondo = '#14161c'} = {}) { return K.tex(256, 112, (c, w, h) => { c.fillStyle = fondo; c.fillRect(0, 0, w, h); c.shadowColor = col; c.shadowBlur = 16; num(c, hora, w / 2, h / 2 + 4, 84, col) }, 'dig' + hora + col) },
  // cara de reloj analógico (agujas aparte para poder animarlas)
  esfera(K, {fondo = '#fff', marcas = TINTA} = {}) { return K.tex(256, 256, (c, w) => { c.beginPath(); c.arc(w / 2, w / 2, w * .49, 0, 7); c.fillStyle = fondo; c.fill();
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; c.save(); c.translate(w / 2, w / 2); c.rotate(a); c.fillStyle = marcas; c.fillRect(-4, -w * .44, 8, i % 3 ? 18 : 32); c.restore() } }, 'esf' + fondo) },
  // billete (cara superior) y canto de la pila
  billete(K, valor = '100') { return K.tex(512, 224, (c, w, h) => { c.fillStyle = '#9ed6ae'; c.fillRect(0, 0, w, h); c.strokeStyle = P.billeteOsc; c.lineWidth = 10; c.strokeRect(14, 14, w - 28, h - 28); c.lineWidth = 3; c.strokeRect(30, 30, w - 60, h - 60);
    c.beginPath(); c.ellipse(w / 2, h / 2, 60, 74, 0, 0, 7); c.fillStyle = '#c8ebd2'; c.fill(); c.stroke(); c.beginPath(); c.arc(w / 2, h / 2 - 14, 22, 0, 7); c.fillStyle = '#5fae7c'; c.fill(); c.beginPath(); c.ellipse(w / 2, h / 2 + 40, 36, 22, 0, Math.PI, 0); c.fill();
    num(c, valor, 80, 62, 46, P.billeteOsc); num(c, valor, w - 80, h - 60, 46, P.billeteOsc); c.beginPath(); c.arc(w - 90, 70, 26, 0, 7); c.strokeStyle = P.billeteOsc; c.stroke(); signo(c, 90, h - 62, 50, P.billeteOsc) }, 'bill' + valor) },
  canto(K) { return K.tex(64, 64, (c, w, h) => { for (let y = 0; y < h; y += 4) { c.fillStyle = (y / 4) % 2 ? '#8fcca0' : '#d8efdd'; c.fillRect(0, y, w, 4) } }, 'canto') },
  // recibo / ticket largo con renglones y total
  recibo(K, total = '$18') { return K.tex(160, 512, (c, w, h) => { c.fillStyle = '#fffdf6'; c.fillRect(0, 0, w, h); c.fillStyle = '#c9ccd4';
    for (let i = 0; i < 14; i++) { c.fillRect(16, 40 + i * 26, 60 + (i * 37 % 40), 8); c.fillRect(w - 50, 40 + i * 26, 34, 8) } c.fillStyle = TINTA; c.fillRect(16, 430, w - 32, 4); num(c, total, w / 2, 468, 40) }, 'rec' + total) },
  // contrato: hojas con renglones grises, firma y sello
  contrato(K, {firmado = true} = {}) { return K.tex(400, 520, (c, w, h) => { c.fillStyle = '#fffdf8'; c.fillRect(0, 0, w, h); c.fillStyle = '#c4c9d3'; c.fillRect(40, 40, 200, 18);
    for (let i = 0; i < 13; i++) c.fillRect(40, 90 + i * 24, w - 80 - (i % 4 === 3 ? 120 : 0), 7);
    c.fillStyle = '#9aa3b2'; c.fillRect(40, h - 80, 140, 3); c.fillRect(w - 180, h - 80, 140, 3);
    if (firmado) { c.strokeStyle = P.azul; c.lineWidth = 4; c.beginPath(); c.moveTo(48, h - 92); c.bezierCurveTo(70, h - 130, 90, h - 70, 110, h - 100); c.bezierCurveTo(130, h - 120, 150, h - 90, 175, h - 104); c.stroke() }
    c.strokeStyle = P.rojo; c.lineWidth = 5; c.beginPath(); c.arc(w - 110, h - 140, 34, 0, 7); c.stroke(); icono(c, 'estrella', w - 110, h - 140, 40) }, 'contrato' + firmado) },
  // hoja de cuentas (facturas): renglones con montos en rojo
  factura(K, monto = '$420') { return K.tex(300, 400, (c, w, h) => { c.fillStyle = '#fff'; c.fillRect(0, 0, w, h); c.fillStyle = P.cielo; c.fillRect(0, 0, w, 54); icono(c, 'rayo', 34, 27, 40);
    c.fillStyle = '#ccd2dc'; for (let i = 0; i < 7; i++) { c.fillRect(24, 90 + i * 30, 120, 9); c.fillRect(w - 80, 90 + i * 30, 56, 9) } num(c, monto, w - 24, h - 60, 54, P.rojo, 'right') }, 'fac' + monto) },
  // póster enmarcable: ícono grande sobre color con forma decorativa
  poster(K, nombre, fondo = P.rosa, {acento = '#ffffff55', args = []} = {}) { return K.tex(300, 400, (c, w, h) => { c.fillStyle = fondo; c.fillRect(0, 0, w, h); c.beginPath(); c.arc(w / 2, h * .45, w * .4, 0, 7); c.fillStyle = acento; c.fill();
    for (let i = 0; i < 6; i++) { c.beginPath(); c.arc((i * 71) % w, (i * 113) % h, 10 + i * 3, 0, 7); c.fillStyle = '#ffffff22'; c.fill() } icono(c, nombre, w / 2, h * .45, w * .62, ...args) }, `post${nombre}${fondo}${args}`) },
  // cartel de alquiler sin palabras: casa + llave + teléfono con números
  alquiler(K, tel = '555-0192') { return K.tex(512, 384, (c, w, h) => { rrect(c, 0, 0, w, h, 30, P.rojo); rrect(c, 18, 18, w - 36, h - 36, 20, '#fff');
    icono(c, 'casa', 150, 150, 190); icono(c, 'llave', 360, 150, 180); rrect(c, 40, 270, w - 80, 80, 16, '#fde7ea'); icono(c, 'telefono', 90, 310, 60); num(c, tel, 290, 312, 60, P.rojo) }, 'alq' + tel) },
  // precio en una etiqueta
  precio(K, txt, {fondo = P.manteca, col = TINTA, w = 256, h = 128} = {}) { return K.tex(w, h, (c) => { rrect(c, 4, 4, w - 8, h - 8, 24, fondo); num(c, txt, w / 2, h / 2 + 4, h * .55, col) }, `pre${txt}${fondo}${col}`) },
  // número grande (cuenta en 3D, números de turno, etc.)
  numero(K, txt, {col = TINTA, fondo = null, w = 256, h = 128, px = null} = {}) { return K.tex(w, h, (c) => { if (fondo) rrect(c, 0, 0, w, h, 20, fondo); num(c, txt, w / 2, h / 2 + 4, px || h * .7, col) }, `num${txt}${col}${fondo}${w}`) },
};

// ---------- Texturas de superficies (repetibles) ----------
export const SUP = {
  madera(K, rep, {a = '#d9a273', b = '#c98d5a'} = {}) { return K.tex(256, 256, (c, w, h) => { for (let i = 0; i < 8; i++) { c.fillStyle = i % 2 ? a : b; c.fillRect(0, i * 32, w, 32);
    c.fillStyle = 'rgba(0,0,0,.08)'; c.fillRect(0, i * 32, w, 2); const off = (i * 97) % 256; c.fillRect(off, i * 32, 2, 32); c.fillStyle = 'rgba(255,255,255,.06)'; for (let k = 0; k < 3; k++) c.fillRect((off + k * 60) % w, i * 32 + 8 + k * 6, 40, 2) } }, `mad${a}${b}`, rep ?? [1, 1]) },
  damero(K, rep, {a = '#fbf4ea', b = '#f2b8c6'} = {}) { return K.tex(128, 128, (c, w) => { c.fillStyle = a; c.fillRect(0, 0, w, w); c.fillStyle = b; c.fillRect(0, 0, 64, 64); c.fillRect(64, 64, 64, 64); c.fillStyle = 'rgba(0,0,0,.08)'; c.fillRect(0, 63, w, 2); c.fillRect(63, 0, 2, w) }, `dam${a}${b}`, rep ?? [1, 1]) },
  baldosa(K, rep, {a = '#eef0f2', junta = '#c9ced6'} = {}) { return K.tex(128, 128, (c, w) => { c.fillStyle = junta; c.fillRect(0, 0, w, w); c.fillStyle = a; c.fillRect(3, 3, w - 6, w - 6); c.fillStyle = 'rgba(255,255,255,.25)'; c.fillRect(6, 6, w - 30, 10) }, `bal${a}${junta}`, rep ?? [1, 1]) },
  azulejos(K, rep, {a = '#ffffff', junta = '#d7dbe2'} = {}) { return K.tex(128, 128, (c, w) => { c.fillStyle = junta; c.fillRect(0, 0, w, w); c.fillStyle = a; for (let r = 0; r < 4; r++) { const off = r % 2 ? 32 : 0; for (let k = -1; k < 3; k++) { c.beginPath(); c.roundRect(off + k * 64 + 2, r * 32 + 2, 60, 28, 4); c.fill() } } }, `azu${a}${junta}`, rep ?? [1, 1]) },
  ladrillo(K, rep, {a = '#d9785b', b = '#c96a4f', junta = '#ecdcc8'} = {}) { return K.tex(256, 256, (c, w) => { c.fillStyle = junta; c.fillRect(0, 0, w, w); for (let r = 0; r < 8; r++) { const off = r % 2 ? 32 : 0; for (let k = -1; k < 4; k++) { c.fillStyle = (r * 7 + k * 3) % 5 ? a : b; c.beginPath(); c.roundRect(off + k * 64 + 3, r * 32 + 3, 58, 26, 3); c.fill() } } }, `lad${a}${b}`, rep ?? [1, 1]) },
  rayas(K, rep, {a = '#fff6ef', b = '#ffe3ea', ancho = 32} = {}) { return K.tex(128, 128, (c, w) => { c.fillStyle = a; c.fillRect(0, 0, w, w); c.fillStyle = b; for (let x = 0; x < w; x += ancho * 2) c.fillRect(x, 0, ancho, w) }, `ray${a}${b}${ancho}`, rep ?? [1, 1]) },
  lunares(K, rep, {a = '#fff6ef', b = '#ffd9e2'} = {}) { return K.tex(128, 128, (c, w) => { c.fillStyle = a; c.fillRect(0, 0, w, w); c.fillStyle = b; for (const [x, y] of [[32, 32], [96, 96], [96, 32], [32, 96]].slice(0, 2)) { c.beginPath(); c.arc(x, y, 12, 0, 7); c.fill() } }, `lun${a}${b}`, rep ?? [1, 1]) },
  hormigon(K, rep, {a = '#b9bcc2'} = {}) { return K.tex(256, 256, (c, w) => { c.fillStyle = a; c.fillRect(0, 0, w, w); const R = rnd(3); for (let i = 0; i < 900; i++) { c.fillStyle = `rgba(${R() < .5 ? '0,0,0' : '255,255,255'},${R() * .06})`; c.fillRect((i * 53) % w, (i * 97) % w, 3 + i % 5, 3 + i % 4) } c.fillStyle = 'rgba(0,0,0,.12)'; c.fillRect(0, 0, w, 2); c.fillRect(0, 0, 2, w) }, `hor${a}`, rep ?? [1, 1]) },
  goma(K, rep, {a = '#3b3f4a'} = {}) { return K.tex(128, 128, (c, w) => { c.fillStyle = a; c.fillRect(0, 0, w, w); c.fillStyle = 'rgba(255,255,255,.05)'; for (let i = 0; i < 60; i++) c.fillRect((i * 37) % w, (i * 71) % w, 3, 3); c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(0, 0, w, 2); c.fillRect(0, 0, 2, w) }, `gom${a}`, rep ?? [1, 1]) },
  alfombra(K, rep, {a = '#9fc4e8', b = '#8db5dc'} = {}) { return K.tex(64, 64, (c, w) => { c.fillStyle = a; c.fillRect(0, 0, w, w); c.fillStyle = b; for (let i = 0; i < w; i += 8) c.fillRect(i, 0, 4, w) }, `alf${a}${b}`, rep ?? [1, 1]) },
  terrazo(K, rep, {a = '#f3ece4'} = {}) { return K.tex(256, 256, (c, w) => { c.fillStyle = a; c.fillRect(0, 0, w, w); const cols = ['#e3a08f', '#9fc9b5', '#d8c3a5', '#b9b2c9', '#f0c97a']; for (let i = 0; i < 160; i++) { c.fillStyle = cols[i % 5]; c.beginPath(); c.arc((i * 61) % w, (i * 113 + i * i) % w, 2 + (i % 4), 0, 7); c.fill() } }, `ter${a}`, rep ?? [1, 1]) },
};

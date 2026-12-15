// Biblioteca de props (sin letras). Cada función crea un grupo apoyado en y (base = 0 local) y lo devuelve.
// Firma común: prop(K, {x, y, z, ry, parent, ...opciones}).  Ej: registradora(K, {x: 1, y: .95, z: 0, ry: .3})
import {P, rnd} from './kit.js';
import {T} from './iconos.js';

const G = (K, o) => K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent, s: o.s});

// ---------- Dinero ----------
export function registradora(K, o = {}) { const g = G(K, o), p = {parent: g}; const c = o.color ?? P.menta;
  K.rb(.62, .16, .5, c, 0, .08, 0, p);                        // cajón
  K.rb(.5, .02, .02, P.tinta, 0, .1, .26, p);
  K.rb(.6, .2, .42, c, 0, .26, -.02, {...p, rx: -.25});       // cuerpo inclinado
  const k = rnd(3); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) K.rb(.07, .03, .06, j === 3 ? [P.rojo, P.manteca, P.verde, P.blanco][i] : (k() > .5 ? P.blanco : P.grisClaro), -.16 + j * .1, .38 - i * .025, .08 - i * .085, {...p, rx: -.25, rad: .012});
  K.rb(.36, .2, .06, P.tinta, 0, .5, -.18, {...p, rx: -.15});
  K.panel(.3, .14, T.numero(K, o.monto ?? '$12', {col: '#7dffb0', fondo: '#16302a'}), 0, .505, -.145, {...p, rx: -.15, ei: .9});
  K.cy(.05, .14, P.blanco, .22, .45, -.12, {...p, rz: Math.PI / 2});           // rollo de papel
  K.panel(.08, .2, T.recibo(K), .22, .53, -.1, {...p, ei: .2});
  return g }

export function posnet(K, o = {}) { const g = G(K, o), p = {parent: g};
  K.rb(.14, .05, .26, P.negro, 0, .025, 0, {...p, rad: .02});
  K.panel(.1, .07, T.icono(K, 'tarjeta', {fondo: '#d9f0ff', forma: 'cuadrado'}), 0, .052, -.06, {...p, rx: -Math.PI / 2, ei: .8});
  for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) K.bx(.025, .012, .022, P.grisClaro, -.035 + j * .035, .053, .02 + i * .03, p);
  return g }

// pila de billetes: alto en metros (≈ .01 por fajo). banda = faja de papel
export function pilaBilletes(K, o = {}) { const g = G(K, o), p = {parent: g}; const h = o.alto ?? .06, w = o.w ?? .32, d = o.d ?? .14;
  const top = T.billete(K, o.valor ?? '100'), side = T.canto(K);
  const ms = [K.mat('#fff', {map: side}), K.mat('#fff', {map: side}), K.matTex(top, {ei: .15}), K.mat(P.billete), K.mat('#fff', {map: side}), K.mat('#fff', {map: side})];
  const m = new K.THREE.Mesh(new K.THREE.BoxGeometry(w, h, d), ms); m.position.y = h / 2; m.castShadow = m.receiveShadow = true; g.add(m);
  if (o.banda !== false) K.bx(.06, h + .004, d + .004, o.bandaColor ?? '#f4d58d', 0, h / 2, 0, p);
  return g }
// montón de fajos (n fajos en desorden prolijo)
export function monton(K, o = {}) { const g = G(K, o); const r = rnd(o.seed ?? 5); const n = o.n ?? 6;
  for (let i = 0; i < n; i++) { const capa = Math.floor(i / 3); pilaBilletes(K, {parent: g, x: (i % 3 - 1) * .34 + (r() - .5) * .04, y: capa * .065, z: (r() - .5) * .1, ry: (r() - .5) * .25, alto: .06}) }
  return g }
export function monedas(K, o = {}) { const g = G(K, o), p = {parent: g}; const n = o.n ?? 8, r = rnd(o.seed ?? 2);
  for (let i = 0; i < n; i++) K.cy(o.r ?? .07, .018, P.dorado, (r() - .5) * .012, .009 + i * .019, (r() - .5) * .012, {...p, m: .6, r: .35, seg: 18});
  return g }
export function alcancia(K, o = {}) { const g = G(K, o), p = {parent: g}; const c = o.color ?? P.rosa, c2 = o.color2 ?? '#ef8aa6';
  const b = K.sp(.25, c, 0, .26, 0, {...p, r: .45, seg: 24}); b.scale.set(1.25, 1, 1);
  K.cy(.09, .08, c2, .32, .27, 0, {...p, rz: Math.PI / 2}); for (const z of [-.035, .035]) K.sp(.018, P.tinta, .365, .27, z, p);
  for (const z of [-.11, .11]) { K.sp(.025, P.tinta, .26, .36, z, p); K.co(.06, .1, c2, .12, .48, z * 1.2, {...p, rz: -.4}) }
  for (const [x, z] of [[-.16, -.1], [-.16, .1], [.14, -.1], [.14, .1]]) K.cy(.055, .1, c2, x, .05, z, p);
  K.rb(.14, .02, .03, P.tinta, 0, .51, 0, p); K.to(.04, .012, c2, -.33, .3, 0, {...p, ry: Math.PI / 2});
  return g }
export function calculadora(K, o = {}) { const g = G(K, o), p = {parent: g};
  K.rb(.2, .03, .28, o.color ?? P.grisOsc, 0, .015, 0, {...p, rad: .015});
  K.panel(.16, .06, T.numero(K, o.cifra ?? '1,250', {col: '#203028', fondo: '#bfe3c8', px: 64}), 0, .031, -.08, {...p, rx: -Math.PI / 2, ei: .4});
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) K.rb(.03, .012, .028, j === 3 ? P.naranja : P.grisClaro, -.06 + j * .04, .034, -.02 + i * .038, {...p, rad: .005});
  return g }

// ---------- Pantallas y papeles ----------
export function laptop(K, o = {}) { const g = G(K, o), p = {parent: g}; const c = o.color ?? P.acero;
  K.rb(.5, .025, .34, c, 0, .0125, 0, {...p, m: .3, r: .4});
  K.bx(.4, .002, .16, P.grisOsc, 0, .026, -.04, p);
  const tapa = K.grupo(0, .025, -.17, {parent: g, rx: -(o.angulo ?? 1.85) + Math.PI / 2});
  K.rb(.5, .34, .02, c, 0, .17, 0, {parent: tapa, m: .3, r: .4});
  K.panel(.45, .29, o.tex ?? T.grafico(K, o.grafico ?? {}), 0, .17, .011, {parent: tapa, ei: .9});
  return g }
export function celular(K, o = {}) { const g = G(K, o), p = {parent: g};
  K.rb(.09, .18, .012, P.negro, 0, .09, 0, {...p, rad: .01});
  K.panel(.08, .165, o.tex ?? T.grafico(K, {w: 256, h: 512, ...(o.grafico || {})}), 0, .09, .0065, {...p, ei: 1});
  if (o.acostado) { g.rotation.x = -Math.PI / 2; g.position.y += .007 }
  return g }
export function tablet(K, o = {}) { const g = G(K, o), p = {parent: g};
  K.rb(.36, .26, .02, P.negro, 0, .13, 0, {...p, rad: .02});
  K.panel(.33, .23, o.tex ?? T.grafico(K), 0, .13, .011, {...p, ei: 1});
  return g }
export function monitor(K, o = {}) { const g = G(K, o), p = {parent: g}; const w = o.w ?? .6, h = o.h ?? .38;
  K.rb(.18, .02, .14, P.grisOsc, 0, .01, 0, p); K.rb(.04, .18, .03, P.grisOsc, 0, .1, -.02, p);
  K.rb(w + .03, h + .03, .03, P.negro, 0, .18 + h / 2, 0, p); K.panel(w, h, o.tex ?? T.grafico(K), 0, .18 + h / 2, .016, {...p, ei: 1});
  return g }
// TV/pantalla de pared (y = centro)
export function pantallaPared(K, o = {}) { const g = G(K, o), p = {parent: g}; const w = o.w ?? 1.6, h = o.h ?? .9;
  K.rb(w + .06, h + .06, .05, P.negro, 0, 0, .025, p); K.panel(w, h, o.tex ?? T.grafico(K), 0, 0, .052, {...p, ei: 1}); return g }
export function calendarioPared(K, o = {}) { const g = G(K, o), p = {parent: g}; const s = o.tam ?? .5;
  K.bx(s, s * 1.15, .01, '#fff', 0, 0, .005, p); K.panel(s * .96, s * 1.1, T.calendario(K, o), 0, 0, .012, {...p, ei: .25});
  for (let i = 0; i < 5; i++) K.to(.015, .004, P.gris, -s * .3 + i * s * .15, s * .57, .012, p); return g }
// reloj de pared con agujas reales; g.hora(h, m) las mueve
export function relojPared(K, o = {}) { const g = G(K, o), p = {parent: g}; const r = o.r ?? .28;
  K.cy(r + .03, .05, o.marco ?? P.rojo, 0, 0, .025, {...p, rx: Math.PI / 2, seg: 32});
  K.panel(r * 2, r * 2, T.esfera(K), 0, 0, .052, {...p, ei: .4, alpha: true});
  const ah = K.grupo(0, 0, .06, {parent: g}), am = K.grupo(0, 0, .065, {parent: g});
  K.rb(.035, r * .55, .012, P.tinta, 0, r * .25, 0, {parent: ah, rad: .005}); K.rb(.022, r * .8, .012, P.tinta, 0, r * .38, 0, {parent: am, rad: .005}); K.sp(.025, P.rojo, 0, 0, .07, p);
  g.hora = (h, m = 0) => { am.rotation.z = -m / 60 * Math.PI * 2; ah.rotation.z = -((h % 12) + m / 60) / 12 * Math.PI * 2 };
  g.hora(o.h ?? 10, o.m ?? 10); return g }
export function despertador(K, o = {}) { const g = G(K, o), p = {parent: g};
  K.rb(.3, .14, .1, o.color ?? P.tinta, 0, .07, 0, {...p, rad: .03}); K.panel(.24, .095, T.digital(K, o.hora ?? '6:30'), 0, .072, .051, {...p, ei: 1.4}); return g }
export function despertadorClasico(K, o = {}) { const g = G(K, o), p = {parent: g}; const c = o.color ?? P.rojo;
  K.cy(.12, .07, c, 0, .14, 0, {...p, rx: Math.PI / 2, seg: 28}); K.panel(.2, .2, T.esfera(K), 0, .14, .036, {...p, ei: .4, alpha: true});
  for (const s of [-1, 1]) { K.sp(.055, c, s * .09, .26, 0, {...p, m: .5, r: .3}); K.cy(.01, .06, P.tinta, s * .08, .03, 0, {...p, rz: s * .4}) }
  const h = o.h ?? 6, m = o.m ?? 30; K.rb(.012, .07, .005, P.tinta, Math.sin(h / 12 * 6.283) * .035, .14 + Math.cos(h / 12 * 6.283) * .035, .04, {...p, rz: -h / 12 * 6.283});
  K.rb(.008, .1, .005, P.tinta, Math.sin(m / 60 * 6.283) * .05, .14 + Math.cos(m / 60 * 6.283) * .05, .042, {...p, rz: -m / 60 * 6.283}); return g }
export function papel(K, o = {}) { const g = G(K, o); K.panel(o.w ?? .21, o.h ?? .28, o.tex ?? T.factura(K, o.monto), 0, .002, 0, {parent: g, rx: -Math.PI / 2, ei: .15, cast: false}); return g }
export function contrato(K, o = {}) { const g = G(K, o), p = {parent: g}; const n = o.hojas ?? 6;
  for (let i = 0; i < n; i++) K.bx(.3, .004, .4, '#f4f1ea', (i % 2) * .006, .002 + i * .005, -(i % 3) * .004, {...p, ry: (i % 3 - 1) * .02});
  K.panel(.3, .4, T.contrato(K, {firmado: o.firmado ?? false}), 0, .004 + n * .005, 0, {...p, rx: -Math.PI / 2, ei: .15});
  K.rb(.03, .02, .06, P.gris, 0, .004 + n * .005, -.19, {...p, m: .7, r: .3}); return g }
export function boligrafo(K, o = {}) { const g = G(K, o); K.cy(.008, .15, o.color ?? P.azul, 0, .008, 0, {parent: g, rz: Math.PI / 2, ry: .4}); return g }
export function rolloRecibo(K, o = {}) { const g = G(K, o), p = {parent: g}; K.cy(.05, .08, '#fffdf6', 0, .05, 0, {...p, rz: Math.PI / 2});
  const tira = K.panel(.08, .5, T.recibo(K, o.total), 0, .004, .27, {...p, rx: -Math.PI / 2, ei: .2}); return g }

// ---------- Cajas, bolsas, cajones ----------
export function cajaCarton(K, o = {}) { const g = G(K, o), p = {parent: g}; const w = o.w ?? .5, h = o.h ?? .4, d = o.d ?? .4, c = o.color ?? P.carton;
  K.rb(w, h, d, c, 0, h / 2, 0, {...p, rad: .015}); K.bx(.1, .006, d + .004, '#e8c48a', 0, h + .002, 0, p);
  if (o.icono) K.panel(w * .4, w * .4, T.icono(K, o.icono, {fondo: null}), 0, h * .5, d / 2 + .003, {...p, ei: .1, alpha: true});
  if (o.abierta) for (const s of [-1, 1]) K.bx(w * .48, .01, d, c, s * (w / 2 + w * .2), h + .05, 0, {...p, rz: s * -.5});
  return g }
// pila de cajas (seed para variar)
export function pilaCajas(K, o = {}) { const g = G(K, o); const r = rnd(o.seed ?? 9); let y = 0;
  for (let i = 0; i < (o.n ?? 3); i++) { const w = .45 + r() * .2, h = .28 + r() * .15; cajaCarton(K, {parent: g, y, ry: (r() - .5) * .4, w, h, d: .35 + r() * .1, icono: i === 0 ? o.icono : null, color: r() > .5 ? P.carton : '#c99a5b'}); y += h }
  return g }
export function cajon(K, o = {}) { const g = G(K, o), p = {parent: g}; const w = o.w ?? .6, h = o.h ?? .32, d = o.d ?? .4, c = o.color ?? '#d9a66b';
  K.bx(w - .04, .02, d - .04, '#9d6b40', 0, .03, 0, p);
  for (let i = 0; i < 3; i++) for (const s of [-1, 1]) { K.bx(w, h / 3.6, .025, c, 0, .05 + i * h / 3, s * d / 2, p); K.bx(.025, h / 3.6, d, c, s * w / 2, .05 + i * h / 3, 0, p) }
  for (const [sx, sz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) K.bx(.04, h, .04, '#b07d4c', sx * (w / 2 - .01), h / 2, sz * (d / 2 - .01), p);
  if (o.relleno) { const r = rnd(4); for (let i = 0; i < 12; i++) K.sp(.06, o.relleno[i % o.relleno.length], (r() - .5) * (w - .15), h * .8, (r() - .5) * (d - .15), {...p, r: .5}) }
  return g }
export function bolsa(K, o = {}) { const g = G(K, o), p = {parent: g}; const c = o.color ?? P.carton, w = o.w ?? .3, h = o.h ?? .38;
  K.rb(w, h, w * .55, c, 0, h / 2, 0, {...p, rad: .01});
  K.to(w * .2, .01, o.asa ?? c, 0, h, 0, {...p, arc: Math.PI});
  if (o.icono) K.panel(w * .6, w * .6, T.icono(K, o.icono, {fondo: '#fff6ef'}), 0, h * .55, w * .275 + .003, {...p, ei: .15, alpha: true});
  return g }
// bolsa de delivery térmica (cubo con tapa)
export function bolsaDelivery(K, o = {}) { const g = G(K, o), p = {parent: g}; const c = o.color ?? P.rojo;
  K.rb(.42, .38, .36, c, 0, .19, 0, {...p, rad: .04}); K.rb(.44, .05, .38, new K.THREE.Color(c).multiplyScalar(.8).getStyle(), 0, .385, 0, {...p, rad: .02});
  K.panel(.18, .18, T.icono(K, o.icono ?? 'hamburguesa', {fondo: '#fff6ef'}), 0, .2, .183, {...p, ei: .2, alpha: true}); K.to(.08, .015, P.tinta, 0, .41, 0, {...p, arc: Math.PI}); return g }
export function bolsaPapel(K, o = {}) { const g = G(K, o), p = {parent: g}; K.rb(.2, .26, .14, P.carton, 0, .13, 0, {...p, rad: .008});
  for (let i = 0; i < 4; i++) K.bx(.05, .02, .14, P.carton, -.075 + i * .05, .27 + (i % 2) * .01, 0, {...p, rz: (i % 2 - .5) * .3}); if (o.sello !== false) K.panel(.1, .1, T.icono(K, o.icono ?? 'hamburguesa', {fondo: P.rojo}), 0, .14, .071, {...p, ei: .15, alpha: true}); return g }
export function tacho(K, o = {}) { const g = G(K, o), p = {parent: g}; K.cy(.2, .55, o.color ?? P.grisOsc, 0, .275, 0, {...p, r2: .22}); K.cy(.23, .05, P.tinta, 0, .57, 0, p); return g }

// ---------- Muebles ----------
export function silla(K, o = {}) { const g = G(K, o), p = {parent: g}; const c = o.color ?? P.madera, a = o.asiento ?? c;
  K.rb(.42, .06, .42, a, 0, .45, 0, p); K.rb(.42, .44, .05, c, 0, .7, -.19, p);
  for (const [x, z] of [[-.18, -.18], [.18, -.18], [-.18, .18], [.18, .18]]) K.cy(.022, .44, o.patas ?? c, x, .22, z, p); return g }
export function banqueta(K, o = {}) { const g = G(K, o), p = {parent: g}; const h = o.h ?? .7;
  K.cy(.2, .07, o.color ?? P.rojo, 0, h, 0, {...p, r: .5}); K.cy(.035, h, P.acero, 0, h / 2, 0, {...p, m: .7, r: .3}); K.cy(.18, .03, P.acero, 0, .015, 0, {...p, m: .7, r: .3});
  if (h > .55) K.to(.13, .015, P.acero, 0, h * .35, 0, {...p, rx: Math.PI / 2, m: .7, r: .3}); return g }
export function sillaOficina(K, o = {}) { const g = G(K, o), p = {parent: g}; const c = o.color ?? P.tinta;
  K.rb(.46, .08, .44, c, 0, .48, 0, {...p, rad: .04}); K.rb(.44, .5, .07, c, 0, .82, -.22, {...p, rad: .05}); K.cy(.03, .36, P.acero, 0, .27, 0, {...p, m: .7, r: .3});
  for (let i = 0; i < 5; i++) { const a = i / 5 * 6.283; K.rb(.26, .03, .04, P.grisOsc, Math.cos(a) * .13, .06, Math.sin(a) * .13, {...p, ry: -a}); K.sp(.03, P.negro, Math.cos(a) * .25, .03, Math.sin(a) * .25, p) } return g }
export function sillon(K, o = {}) { const g = G(K, o), p = {parent: g}; const w = o.w ?? 1.6, c = o.color ?? P.azul;
  K.rb(w, .3, .7, c, 0, .3, 0, {...p, rad: .08}); K.rb(w, .55, .22, c, 0, .65, -.26, {...p, rad: .1});
  for (const s of [-1, 1]) K.rb(.2, .42, .72, c, s * (w / 2 - .06), .45, 0, {...p, rad: .08});
  const n = Math.max(1, Math.round(w / .7)); for (let i = 0; i < n; i++) K.rb((w - .4) / n - .03, .12, .56, new K.THREE.Color(c).offsetHSL(0, 0, .05).getStyle(), -w / 2 + .2 + ((w - .4) / n) * (i + .5), .5, .05, {...p, rad: .05});
  for (const s of [-1, 1]) for (const z of [-.28, .28]) K.cy(.03, .15, P.maderaOsc, s * (w / 2 - .1), .075, z, p);
  if (o.cojin) K.rb(.32, .3, .12, o.cojin, -w / 2 + .45, .7, -.08, {...p, rz: .15, rad: .06}); return g }
export function bancoEspera(K, o = {}) { const g = G(K, o), p = {parent: g}; const w = o.w ?? 1.8;
  K.rb(w, .07, .45, o.color ?? P.madera, 0, .45, 0, p); K.rb(w, .32, .05, o.color ?? P.madera, 0, .72, -.2, p);
  for (const s of [-1, 1]) { K.rb(.06, .45, .4, P.grisOsc, s * (w / 2 - .12), .225, 0, p) } return g }
export function mesaRedonda(K, o = {}) { const g = G(K, o), p = {parent: g}; const r = o.r ?? .45, h = o.h ?? .75;
  K.cy(r, .05, o.color ?? P.blanco, 0, h, 0, {...p, seg: 32, r: .4}); K.cy(.04, h, o.pata ?? P.grisOsc, 0, h / 2, 0, p); K.cy(.22, .04, o.pata ?? P.grisOsc, 0, .02, 0, p); return g }
export function mesa(K, o = {}) { const g = G(K, o), p = {parent: g}; const w = o.w ?? 1.2, d = o.d ?? .7, h = o.h ?? .75, c = o.color ?? P.madera;
  K.rb(w, .06, d, c, 0, h - .03, 0, {...p, rad: .02}); for (const [sx, sz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) K.rb(.06, h - .06, .06, o.pata ?? c, sx * (w / 2 - .07), (h - .06) / 2, sz * (d / 2 - .07), {...p, rad: .015}); return g }
export function escritorio(K, o = {}) { const g = G(K, o), p = {parent: g}; const w = o.w ?? 1.4, d = o.d ?? .7, c = o.color ?? P.maderaClara;
  K.rb(w, .05, d, c, 0, .75, 0, {...p, rad: .02}); K.rb(.45, .7, d - .06, o.cajones ?? P.blanco, w / 2 - .25, .36, 0, p);
  for (let i = 0; i < 3; i++) { K.rb(.41, .2, .01, o.cajones ?? P.blanco, w / 2 - .25, .15 + i * .22, d / 2 - .025, p); K.rb(.12, .02, .02, P.grisOsc, w / 2 - .25, .2 + i * .22, d / 2 - .01, p) }
  K.rb(.05, .72, d - .1, c, -w / 2 + .05, .36, 0, p); return g }
export function estante(K, o = {}) { const g = G(K, o), p = {parent: g}; const w = o.w ?? 1.2, h = o.h ?? 1.8, d = o.d ?? .35, n = o.niveles ?? 4, c = o.color ?? P.blanco;
  for (const s of [-1, 1]) K.rb(.04, h, d, c, s * w / 2, h / 2, 0, p); K.bx(w, h, .02, o.fondo ?? c, 0, h / 2, -d / 2 + .01, p);
  const ys = []; for (let i = 0; i <= n; i++) { const y = .04 + i * (h - .06) / n; K.rb(w, .035, d, c, 0, y, 0, {...p, rad: .01}); ys.push(y + .02) }
  g.niveles = ys; return g }
// repisa de pared con frascos/latas de colores
export function repisa(K, o = {}) { const g = G(K, o), p = {parent: g}; const w = o.w ?? 1.2; const r = rnd(o.seed ?? 6);
  K.rb(w, .04, .22, o.color ?? P.madera, 0, 0, 0, p); for (const s of [-1, 1]) K.bx(.03, .12, .15, P.grisOsc, s * (w / 2 - .1), -.07, -.02, p);
  const cols = o.colores ?? [P.rosa, P.menta, P.manteca, P.cielo, P.lila, P.coral];
  for (let x = -w / 2 + .1; x < w / 2 - .08; x += .1 + r() * .06) { const t = r(), c = cols[Math.floor(r() * cols.length)];
    if (t < .45) { K.cy(.04, .14, c, x, .09, 0, {...p, r: .3}); K.cy(.042, .03, P.blanco, x, .17, 0, p) } else if (t < .75) { K.rb(.07, .16, .07, c, x, .1, 0, {...p, rad: .015}) } else { K.cy(.035, .18, c, x, .11, 0, {...p, r2: .015, r: .2, phys: {transmission: 0}}) } }
  return g }
export function perchero(K, o = {}) { const g = G(K, o), p = {parent: g}; K.cy(.025, 1.7, P.maderaOsc, 0, .85, 0, p); K.cy(.2, .04, P.maderaOsc, 0, .02, 0, p);
  for (let i = 0; i < 4; i++) K.sp(.035, P.maderaOsc, Math.cos(i * 1.57) * .1, 1.62, Math.sin(i * 1.57) * .1, p);
  if (o.ropa !== false) { K.rb(.3, .55, .12, o.color ?? P.coral, .12, 1.3, 0, {...p, rz: .12, rad: .05}) } return g }
export function alfombra(K, o = {}) { const g = G(K, o), p = {parent: g}; const w = o.w ?? 2, d = o.d ?? 1.4;
  K.rb(w, .02, d, o.borde ?? P.lila, 0, .01, 0, {...p, rad: .01, cast: false}); K.rb(w - .16, .022, d - .16, o.color ?? P.crema, 0, .012, 0, {...p, rad: .01, cast: false}); return g }

// ---------- Plantas y luz ----------
export function planta(K, o = {}) { const g = G(K, o), p = {parent: g}; const tipo = o.tipo ?? 'maceta', h = o.h ?? 1, mc = o.maceta ?? P.coral, r = rnd(o.seed ?? 11);
  const verdes = ['#4fb37a', '#3d9e6a', '#6cc48a', '#2f8a5c'];
  if (tipo === 'suculenta') { K.cy(.09, .1, mc, 0, .05, 0, {...p, r2: .11}); for (let i = 0; i < 7; i++) K.sp(.045, verdes[i % 4], Math.cos(i) * .05, .12 + (i % 3) * .02, Math.sin(i) * .05, {...p, s: [1, 1.4, 1]}); return g }
  if (tipo === 'colgante') { K.cy(.16, .16, mc, 0, 0, 0, {...p, r2: .2}); for (let i = 0; i < 3; i++) K.cy(.004, .6, P.tinta, Math.cos(i * 2.1) * .15, .38, Math.sin(i * 2.1) * .15, p);
    for (let i = 0; i < 9; i++) { const a = i / 9 * 6.283, L = .3 + r() * .5; for (let k = 0; k < 4; k++) K.sp(.055, verdes[(i + k) % 4], Math.cos(a) * (.18 + k * .02), .06 - k * L / 4, Math.sin(a) * (.18 + k * .02), {...p, s: [1, .7, 1]}) } return g }
  if (tipo === 'alta') { K.cy(.2, .4, mc, 0, .2, 0, {...p, r2: .25}); K.cy(.21, .04, '#6b4a33', 0, .39, 0, p); K.cy(.03, h * .6, P.maderaOsc, 0, .4 + h * .3, 0, p);
    for (let i = 0; i < 9; i++) { const a = i * 2.4, yy = .5 + (i / 9) * h * .75; K.sp(.16 + r() * .08, verdes[i % 4], Math.cos(a) * .18, yy + .2, Math.sin(a) * .18, {...p, s: [1, .75, 1], seg: 12, flat: true}) } return g }
  // maceta con hojas (monstera simple)
  K.cy(.16, .3, mc, 0, .15, 0, {...p, r2: .19}); K.cy(.17, .03, '#6b4a33', 0, .29, 0, p);
  for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283 + r() * .4, L = .25 + r() * .25 * h, hoja = K.grupo(0, .3, 0, {parent: g, ry: a});
    K.cy(.008, L, '#3d8a5a', 0, L / 2, 0, {parent: hoja, rz: -.4}); const lf = K.sp(.13 * h, verdes[i % 4], .4 * L, L * .95, 0, {parent: hoja, s: [1.2, .25, .8], rz: -.3, seg: 14, flat: true}) }
  return g }
// lámpara colgante: luz = intensidad del PointLight (0 = sin luz)
export function lampColgante(K, o = {}) { const g = G(K, o), p = {parent: g}; const L = o.cable ?? .8, c = o.color ?? P.manteca;
  K.cy(.006, L, P.tinta, 0, -L / 2, 0, {...p, cast: false}); K.cy(.05, .05, P.tinta, 0, -.02, 0, p);
  if (o.forma === 'globo') K.sp(.16, P.blanco, 0, -L - .1, 0, {...p, e: '#fff1c9', ei: 1.4, cast: false});
  else { K.cy(.24, .22, c, 0, -L - .08, 0, {...p, r2: .05, open: true, side: 2, cast: false}); K.sp(.07, '#fff', 0, -L - .16, 0, {...p, e: '#fff1c9', ei: 3, cast: false}) }
  if ((o.luz ?? 3) > 0) { const l = new K.THREE.PointLight(o.luzColor ?? '#ffdcaa', o.luz ?? 3, o.alcance ?? 6, 1.6); l.position.set(0, -L - .35, 0); g.add(l); K.luces.push(l) }
  return g }
export function lampPie(K, o = {}) { const g = G(K, o), p = {parent: g}; K.cy(.16, .03, P.tinta, 0, .015, 0, p); K.cy(.018, 1.4, P.tinta, 0, .72, 0, p);
  K.cy(.22, .3, o.color ?? P.crema, 0, 1.5, 0, {...p, r2: .14, open: true, side: 2, e: '#fff1c9', ei: .5});
  if ((o.luz ?? 2) > 0) { const l = new K.THREE.PointLight('#ffd7a0', o.luz ?? 2, 4, 1.6); l.position.set(0, 1.4, 0); g.add(l); K.luces.push(l) } return g }
export function lampEscritorio(K, o = {}) { const g = G(K, o), p = {parent: g}; const c = o.color ?? P.manteca;
  K.cy(.08, .02, c, 0, .01, 0, p); K.cy(.012, .3, c, 0, .16, 0, {...p, rz: .3}); K.cy(.012, .25, c, -.11, .38, 0, {...p, rz: -.8});
  K.cy(.07, .1, c, -.2, .42, 0, {...p, r2: .03, rz: 2.2, open: true, side: 2}); K.sp(.03, '#fff', -.21, .4, 0, {...p, e: '#fff1c9', ei: 3, cast: false});
  if ((o.luz ?? 1.2) > 0) { const l = new K.THREE.PointLight('#ffd7a0', o.luz ?? 1.2, 2.2, 1.6); l.position.set(-.22, .3, 0); g.add(l); K.luces.push(l) } return g }
// tubo/fluorescente de techo (y = altura del techo)
export function tuboLuz(K, o = {}) { const g = G(K, o), p = {parent: g}; const w = o.w ?? 1.4;
  K.rb(w, .06, .18, P.blanco, 0, -.03, 0, p); K.rb(w - .1, .03, .12, '#fff', 0, -.07, 0, {...p, e: '#f4fbff', ei: 2, cast: false});
  if ((o.luz ?? 2) > 0) { const l = new K.THREE.PointLight(o.luzColor ?? '#f2f6ff', o.luz ?? 2, 6, 1.4); l.position.set(0, -.4, 0); g.add(l); K.luces.push(l) } return g }

// ---------- Carteles con íconos ----------
// caja de luz (y = centro). forma: 'circulo' | 'cuadrado'
export function letrero(K, o = {}) { const g = G(K, o), p = {parent: g}; const s = o.tam ?? .8, c = o.marco ?? P.blanco;
  if (o.forma === 'cuadrado') K.rb(s + .08, s + .08, .1, c, 0, 0, 0, p); else K.cy(s / 2 + .05, .1, c, 0, 0, 0, {...p, rx: Math.PI / 2, seg: 32});
  K.panel(s, s, T.icono(K, o.icono ?? 'cono', {fondo: o.fondo ?? P.crema, forma: o.forma ?? 'circulo', args: o.args ?? []}), 0, 0, .052, {...p, ei: o.brillo ?? .6, alpha: true});
  return g }
// cartel bandera perpendicular a la pared (y = centro)
export function cartelBandera(K, o = {}) { const g = G(K, o), p = {parent: g}; const s = o.tam ?? .7;
  K.rb(.06, .06, s * .9, P.tinta, 0, s * .6, s * .45, p); const c = K.grupo(0, 0, s * .55, {parent: g, ry: Math.PI / 2});
  letrero(K, {parent: c, tam: s, icono: o.icono, fondo: o.fondo, marco: o.marco}); const d = K.grupo(0, 0, s * .55, {parent: g, ry: -Math.PI / 2}); letrero(K, {parent: d, tam: s, icono: o.icono, fondo: o.fondo, marco: o.marco}); return g }
// cartel "SE ALQUILA" sin texto: llave + casa + número de teléfono
export function cartelAlquiler(K, o = {}) { const g = G(K, o), p = {parent: g};
  K.rb(.9, .68, .04, P.rojo, 0, 0, 0, p); K.panel(.84, .62, T.alquiler(K, o.tel ?? '555-0192'), 0, 0, .021, {...p, ei: .4});
  if (o.poste) { K.cy(.03, o.poste, P.grisOsc, 0, -o.poste / 2, -.04, p) } return g }
// cuadro/póster enmarcado (y = centro)
export function cuadro(K, o = {}) { const g = G(K, o), p = {parent: g}; const w = o.w ?? .5, h = o.h ?? .66;
  K.rb(w + .06, h + .06, .04, o.marco ?? P.tinta, 0, 0, .02, p); K.panel(w, h, o.tex ?? T.poster(K, o.icono ?? 'estrella', o.fondo ?? P.rosa), 0, 0, .042, {...p, ei: .25}); return g }

// banderines colgantes entre dos puntos (guirnalda de fiesta)
export function banderines(K, {desde = [-3, 3, 0], hasta = [3, 3, 0], n = 14, caida = .35, colores = [P.rosaFuerte, P.manteca, P.menta, P.cielo, P.lila], parent} = {}) {
  const {THREE} = K, g = K.grupo(0, 0, 0, {parent}), a = new THREE.Vector3(...desde), b = new THREE.Vector3(...hasta), pts = [];
  for (let i = 0; i <= 24; i++) { const u = i / 24, p = a.clone().lerp(b, u); p.y -= Math.sin(u * Math.PI) * caida; pts.push(p) }
  const cuerda = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 32, .008, 4), K.mat(P.tinta)); g.add(cuerda);
  const tri = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(-.12, 0, 0), new THREE.Vector3(.12, 0, 0), new THREE.Vector3(0, -.26, 0)]); tri.computeVertexNormals();
  const ry = Math.atan2(-(b.z - a.z), b.x - a.x);
  for (let i = 0; i < n; i++) { const u = (i + .5) / n, p = a.clone().lerp(b, u); p.y -= Math.sin(u * Math.PI) * caida; const m = new THREE.Mesh(tri, K.mat(colores[i % colores.length], {side: THREE.DoubleSide, r: .6})); m.position.copy(p); m.rotation.y = ry; m.castShadow = true; g.add(m) }
  return g }

// ---------- Comida y vajilla ----------
export function taza(K, o = {}) { const g = G(K, o), p = {parent: g}; const c = o.color ?? P.blanco;
  K.cy(.045, .08, c, 0, .04, 0, {...p, r2: .05}); K.cy(.042, .005, '#6b3e26', 0, .078, 0, p); K.to(.022, .008, c, .052, .045, 0, {...p, ry: 0});
  if (o.plato !== false) K.cy(.075, .01, c, 0, .005, 0, p); return g }
export function vaso(K, o = {}) { const g = G(K, o), p = {parent: g}; const c = o.color ?? P.blanco, h = o.h ?? .16;
  K.cy(.04, h, c, 0, h / 2, 0, {...p, r2: .055}); K.cy(.058, .02, o.tapa ?? P.tinta, 0, h + .01, 0, p); K.cy(.045, .05, o.faja ?? P.carton, 0, h * .5, 0, {...p, r2: .05});
  if (o.sorbete) K.cy(.006, .12, o.sorbete, .01, h + .06, 0, {...p, rz: .15}); return g }
export function botella(K, o = {}) { const g = G(K, o), p = {parent: g}; const c = o.color ?? P.cielo;
  K.cy(.04, .18, c, 0, .09, 0, {...p, r: .15}); K.cy(.015, .06, c, 0, .21, 0, {...p, r2: .04}); K.cy(.018, .02, o.tapa ?? P.rojo, 0, .25, 0, p); K.cy(.041, .06, '#fff', 0, .1, 0, p); return g }
// cucurucho de helado hecho a mano (para manos y mostrador)
export function cucurucho(K, o = {}) { const g = G(K, o), p = {parent: g}; const s = o.s ?? 1;
  K.co(.05 * s, .16 * s, '#e3a65b', 0, .08 * s, 0, {...p, rx: Math.PI}); const cols = o.gustos ?? [P.rosa];
  cols.forEach((c, i) => K.sp(.055 * s, c, 0, (.18 + i * .07) * s, 0, {...p, r: .45})); return g }
export function servilletero(K, o = {}) { const g = G(K, o), p = {parent: g}; K.rb(.14, .12, .08, P.acero, 0, .06, 0, {...p, m: .7, r: .3}); K.bx(.12, .04, .06, '#fff', 0, .13, 0, p); return g }

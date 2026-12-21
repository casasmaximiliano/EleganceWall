// EP02 (food truck en Austin) · secciones 0–3 (COLD OPEN, THE PREMISE, LEVEL 1 · THE SETUP, LEVEL 2 · OPENING MONTH). Tomas e2a_*.
// Cada toma: async (M, p) => ({dur, camara(t)}); la cámara recorre su movimiento en función de t / p.dur. Determinista (rnd de lib/kit.js).
// Exporta piezas para los otros módulos del EP02 (continuidad): LOOK_ROSA / MODELO_ROSA, INSPECTORA_BOMBEROS, camionEP2 (el camión con wrap
// amarillo y turquesa, persiana, toldo, menú de tacos y aire en el techo), parqueEP2 (plaza del food truck park), cocinaCamionEP2 (interior),
// galponEP2 (commissary de noche), dibTaco (ícono de taco en canvas).
import {calle} from '../lib/calle.js';
import {foodTruck, plancha, freidora, campana, cubeteras} from '../lib/sets_comida.js';
import {tu, extra} from '../lib/tu.js';
import {luz, PRESETS} from '../lib/luces.js';
import {vapor, confeti} from '../lib/particulas.js';
import {kit, P, rnd} from '../lib/kit.js';
import {sala} from '../lib/sala.js';
import {T, SUP, icono} from '../lib/iconos.js';
import * as PR from '../lib/props.js';
import {ease, lerp} from '../motor.js';
import {caraDibujada, enMano} from './mini_comun.js';

// ---------------------------------------------------------------- elenco del EP02
export const MODELO_ROSA = 'mini_female_c';
// ROSA, la cocinera (24, venía de la parrilla de un bodegón de barbacoa): vincha roja y delantal oscuro de parrillera
export const LOOK_ROSA = {delantal: P.tinta, gorro: 'vincha', gorroColor: P.rojo};
// la inspectora de bomberos: saco bordó, gorra roja, anteojos
export const INSPECTORA_BOMBEROS = ['mini_female_d', {saco: '#8a2f2a', gorro: 'gorra', gorroColor: P.rojo, anteojos: true}];
export const TURQUESA = '#2fc0b0';
const rosa = (M, o) => extra(M, MODELO_ROSA, {look: LOOK_ROSA, h: 1.48, ...o});
const inspectora = (M, o) => extra(M, INSPECTORA_BOMBEROS[0], {look: INSPECTORA_BOMBEROS[1], h: 1.55, ...o});

// ---------------------------------------------------------------- utilidades (mismas que EP01)
const cl = x => Math.min(1, Math.max(0, x));
const u01 = (t, a, b) => cl((t - a) / (b - a));
const suave = u => .45 * u + .55 * ease(u);
const rebote = x => { if (x >= 1) return 1; const n = 7.5625, d = 2.75; if (x < 1 / d) return n * x * x; if (x < 2 / d) return n * (x -= 1.5 / d) * x + .75; if (x < 2.5 / d) return n * (x -= 2.25 / d) * x + .9375; return n * (x -= 2.625 / d) * x + .984375 };
const L3 = (a, b, u) => [lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u)];
const D = p => Math.max(.6, p.dur || 5);
const E2 = u => u <= 0 ? 0 : 1 + 2.7 * Math.pow(u - 1, 3) + 1.7 * Math.pow(u - 1, 2);   // pop con rebote chico (escala)
function viaje(M, p, A, B, MA, MB = MA, {f = suave, fov = 30, foco = null} = {}) {
  M.cam.fov = fov; M.cam.updateProjectionMatrix(); if (foco) M.foco.set(...foco); else M.foco.set(...MB);
  return t => { const u = f(cl(t / D(p))); M.cam.position.set(...L3(A, B, u)); M.cam.lookAt(...L3(MA, MB, u)) } }
function orbita(M, p, c, r, y, a0, a1, mira = c, {f = suave, fov = 30, r1 = r, y1 = y} = {}) {
  M.cam.fov = fov; M.cam.updateProjectionMatrix(); M.foco.set(...mira);
  return t => { const u = f(cl(t / D(p))), a = lerp(a0, a1, u), rr = lerp(r, r1, u); M.cam.position.set(c[0] + Math.sin(a) * rr, lerp(y, y1, u), c[2] + Math.cos(a) * rr); M.cam.lookAt(...mira) } }
// caída suave: duración ≥ .7 s y altura ≤ .8 (lección del QA del EP01)
function caida(objs, {t0 = 0, en = 1, alto = .7, dur = .75} = {}) {
  objs.forEach((o, i) => { o.userData.y0 ??= o.position.y; o.userData.tc = t0 + i * en / Math.max(1, objs.length) });
  return t => objs.forEach(o => { const u = cl((t - o.userData.tc) / dur); o.visible = u > 0; o.position.y = o.userData.y0 + Math.min(.8, alto) * (1 - rebote(u)) }) }
// aparición con escala (para carteles, X, etiquetas): sin saltos
function pop(objs, ts, d = .45) { return t => objs.forEach((o, i) => { const s = E2(u01(t, ts[i], ts[i] + d)); o.visible = s > .001; o.scale.setScalar(Math.max(.001, s)) }) }
const junto = (...fs) => t => fs.forEach(f => f(t));
function rrect(c, x, y, w, h, r, col) { c.beginPath(); c.roundRect(x, y, w, h, r); c.fillStyle = col; c.fill() }
function txt(c, s, x, y, px, col, {peso = 900, al = 'center'} = {}) { c.font = `${peso} ${px}px Arial`; c.textAlign = al; c.textBaseline = 'middle'; c.fillStyle = col; c.fillText(s, x, y) }

// ---------------------------------------------------------------- dibujos en canvas
// taco de costado (media luna de tortilla con relleno). cx, cy = centro del borde de arriba; s = ancho
export function dibTaco(c, cx, cy, s) {
  c.save(); c.translate(cx, cy); const w = s / 2, h = s * .42; const r = rnd(5);
  for (let i = 0; i < 9; i++) { c.fillStyle = ['#7a3b22', '#5fae4a', '#e8505f'][i % 3]; c.beginPath(); c.arc(-w * .8 + i * w * .2, -s * .02 - (i % 2) * s * .035, s * .09, 0, 7); c.fill() }
  c.fillStyle = '#f3c46b'; c.strokeStyle = '#c98d2a'; c.lineWidth = s * .04; c.beginPath(); c.ellipse(0, 0, w, h, 0, 0, Math.PI); c.closePath(); c.fill(); c.stroke();
  c.fillStyle = 'rgba(160,100,30,.45)'; for (let i = 0; i < 7; i++) { c.beginPath(); c.arc((r() - .5) * w * 1.2, h * (.25 + r() * .45), s * .025, 0, 7); c.fill() }
  c.restore() }
function dibLlama(c, cx, cy, s, col = '#ff7a2f') { c.save(); c.translate(cx, cy); c.fillStyle = col; c.beginPath(); c.moveTo(0, -s * .5); c.bezierCurveTo(s * .45, -s * .1, s * .35, s * .45, 0, s * .45); c.bezierCurveTo(-s * .35, s * .45, -s * .45, -s * .1, 0, -s * .5); c.fill();
  c.fillStyle = '#ffd66b'; c.beginPath(); c.moveTo(0, -s * .1); c.bezierCurveTo(s * .22, s * .1, s * .18, s * .4, 0, s * .4); c.bezierCurveTo(-s * .18, s * .4, -s * .22, s * .1, 0, -s * .1); c.fill(); c.restore() }
function dibEstrella(c, cx, cy, r, col) { c.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * .42 : r; c.lineTo(cx + Math.cos(a) * rr, cy + Math.sin(a) * rr) } c.closePath(); c.fillStyle = col; c.fill() }
// wrap del camión: amarillo con ola turquesa, lunares y el logo del taco
function texWrap(K, wm, hm, {logo = true, seed = 1} = {}) { const W = Math.round(wm * 200), H = Math.round(hm * 200);
  return K.tex(W, H, (c, w, h) => { c.fillStyle = P.manteca; c.fillRect(0, 0, w, h);
    c.fillStyle = TURQUESA; c.beginPath(); c.moveTo(0, h); for (let x = 0; x <= w; x += 8) c.lineTo(x, h * .62 + Math.sin(x / 70 + seed) * h * .07); c.lineTo(w, h); c.fill();
    c.fillStyle = '#ffffff'; c.beginPath(); for (let x = 0; x <= w; x += 8) c.lineTo(x, h * .62 + Math.sin(x / 70 + seed) * h * .07 - 10); for (let x = w; x >= 0; x -= 8) c.lineTo(x, h * .62 + Math.sin(x / 70 + seed) * h * .07 + 4); c.fill();
    const r = rnd(seed * 7 + 3); c.fillStyle = 'rgba(255,255,255,.35)'; for (let i = 0; i < w * h / 9000; i++) { c.beginPath(); c.arc(r() * w, r() * h * .55, 6 + r() * 10, 0, 7); c.fill() }
    if (logo && w > 200 && h > 120) { const s = Math.min(h * .6, w * .4); c.beginPath(); c.arc(w / 2, h * .42, s * .62, 0, 7); c.fillStyle = '#fff6ef'; c.fill(); c.lineWidth = 12; c.strokeStyle = P.rojo; c.stroke(); dibTaco(c, w / 2, h * .4, s * .85) } }, `wrap${wm.toFixed(2)},${hm.toFixed(2)},${logo},${seed}`) }
// menú: 2 tacos de brisket + bebida = $13
function texMenu(K) { return K.tex(400, 560, (c, w, h) => { rrect(c, 0, 0, w, h, 30, '#fff6ef'); c.fillStyle = TURQUESA; c.fillRect(0, 0, w, 26); c.fillRect(0, h - 26, w, 26);
  dibTaco(c, 120, 120, 150); dibTaco(c, 270, 120, 150); c.fillStyle = P.rojo; c.beginPath(); c.roundRect(170, 230, 60, 90, 10); c.fill(); c.fillStyle = '#fff'; c.fillRect(194, 205, 10, 30);
  txt(c, '+', 120, 275, 70, P.tinta); txt(c, '+', 285, 275, 70, P.tinta); rrect(c, 60, 360, 280, 130, 26, P.manteca); txt(c, '$13', w / 2, 428, 100, P.tinta) }, 'menuTacos') }
function texPersiana(K) { return K.tex(256, 128, (c, w, h) => { c.fillStyle = '#cfd5dd'; c.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 10) { c.fillStyle = '#b3bbc6'; c.fillRect(0, y, w, 3); c.fillStyle = '#e4e8ee'; c.fillRect(0, y + 3, w, 2) } }, 'persiana') }
function texCartel(K, s, fondo) { return K.tex(512, 256, (c, w, h) => { rrect(c, 8, 8, w - 16, h - 16, 40, fondo); c.strokeStyle = '#fff'; c.lineWidth = 12; c.beginPath(); c.roundRect(26, 26, w - 52, h - 52, 28); c.stroke(); txt(c, s, w / 2, h / 2 + 6, 112, '#fff') }, 'cartel' + s) }
function texPrecio(K, s, {fondo = P.manteca, col = P.tinta, tachado = false} = {}) { return K.tex(512, 220, (c, w, h) => {
  rrect(c, 6, 6, w - 12, h - 12, 34, fondo); rrect(c, 22, 22, w - 44, h - 44, 24, 'rgba(255,255,255,.18)'); txt(c, s, w / 2, h / 2 + 6, s.length > 7 ? 96 : 120, col);
  if (tachado) { c.strokeStyle = P.rojo; c.lineWidth = 18; c.lineCap = 'round'; c.beginPath(); c.moveTo(40, h * .72); c.lineTo(w - 40, h * .3); c.stroke() } }) }
function etiquetaPrecio(K, s, x, y, z, o = {}) { const g = K.grupo(x, y, z, {ry: o.ry, parent: o.parent}); const w = o.w ?? .6;
  if (o.base != null) K.cy(.012, y - o.base, P.grisOsc, 0, -(y - o.base) / 2, -.045, {parent: g}); K.rb(w + .04, w * .43 + .04, .03, P.blanco, 0, 0, -.02, {parent: g, rad: .01});
  K.panel(w, w * .43, texPrecio(K, s, o), 0, 0, .0, {parent: g, ei: .35}); return g }

// ================================================================== EL CAMIÓN (mismas medidas que foodTruck de lib/sets_comida.js)
// o.wrap: amarillo y turquesa con logo (false = camión usado blanco, sin toldo ni cartel) · o.color: color del cuerpo sin wrap
// o.abierta: persiana arriba · o.toldo / o.cartel / o.menu: mostrar · Devuelve piezas para animar (stickers, toldo, persiana, menú, cartel, cabina, ac)
export function camionEP2(K, o = {}) {
  const {THREE} = K; const g = K.grupo(o.x ?? -.5, o.y ?? 0, o.z ?? 0, {ry: o.ry, parent: o.parent}), p = {parent: g};
  const wrap = o.wrap ?? true, L = 5.2, H = 2.6, Dd = 2.3, y0 = .55, vw = 2.4, vh = 1.1, vy = y0 + 1.1, vx = -.5, zf = Dd / 2 - .06;
  const mBody = new THREE.MeshStandardMaterial({color: o.color ?? '#eef0f2', roughness: .6}), blanco = P.blanco;
  const mCab = new THREE.MeshStandardMaterial({color: wrap ? TURQUESA : (o.color ?? '#eef0f2'), roughness: .55});
  K.rb(L - .04, .25, Dd - .04, P.grisOsc, 0, y0 + .12, 0, p); K.rb(L, H, .12, mBody, 0, y0 + H / 2, -Dd / 2 + .06, p); K.rb(.12, H, Dd, mBody, -L / 2 + .06, y0 + H / 2, 0, p); K.rb(.12, H, Dd, mBody, L / 2 - .06, y0 + H / 2, 0, p);
  K.rb(L + .04, .2, Dd + .04, blanco, 0, y0 + H, 0, p);   // QA v3: techo un poco más grande que las paredes (sin z-fighting)
  K.rb(L, vy - y0 - vh / 2 + .02, .12, mBody, 0, (y0 + vy - vh / 2) / 2 + .01, zf, p); K.rb(L, y0 + H - (vy + vh / 2), .12, mBody, 0, (vy + vh / 2 + y0 + H) / 2, zf, p);
  K.rb((L / 2 + vx - vw / 2), vh, .12, mBody, (-L / 2 + vx - vw / 2) / 2, vy, zf, p); K.rb((L / 2 - vx - vw / 2), vh, .12, mBody, (L / 2 + vx + vw / 2) / 2, vy, zf, p);
  // stickers del wrap (cada uno en un grupo anclado en su borde izquierdo, para desenrollarlo con scale.x)
  const zs = zf + .066, stickers = [];
  const sticker = (xl, yc, z, w, h, ry, seed, logo) => { const gg = K.grupo(xl, yc, z, {parent: g, ry}); K.panel(w, h, texWrap(K, w, h, {logo, seed}), w / 2, 0, 0, {parent: gg, ei: .12}); stickers.push(gg); return gg };
  sticker(-L / 2, (y0 + .05 + vy - vh / 2) / 2, zs, L, vy - vh / 2 - y0 - .05, 0, 1, false);
  sticker(-L / 2, (vy + vh / 2 + y0 + H - .1) / 2, zs, L, y0 + H - .1 - vy - vh / 2, 0, 2, true);
  sticker(-L / 2, vy, zs, L / 2 + vx - vw / 2, vh, 0, 3, false);
  sticker(vx + vw / 2, vy, zs, L / 2 - vx - vw / 2, vh, 0, 4, false);
  sticker(L / 2, y0 + H / 2, -zs, L, H - .1, Math.PI, 5, true);
  sticker(-L / 2 - .006, y0 + H / 2, -Dd / 2 + .02, Dd - .04, H - .1, -Math.PI / 2, 6, true);
  stickers.forEach(s => s.visible = wrap);
  // persiana enrollable (adentro): cerrada tapa la ventanilla; abierta sube y se esconde detrás de la pared
  const pers = K.grupo(vx, vy, zf - .085, {parent: g}); K.panel(vw - .02, vh, texPersiana(K), 0, 0, 0, {parent: pers, ei: .05}); K.rb(vw, .05, .04, P.grisOsc, 0, -vh / 2, 0, {parent: pers});
  pers.abrir = u => { pers.position.y = vy + vh * cl(u) }; pers.abrir(o.abierta ?? true ? 1 : 0);
  // toldo (se despliega de -π/2 a -1.15) y mostrador
  const toldo = K.grupo(vx, vy + vh / 2 + .05, zf + .05, {parent: g}); for (let i = 0; i < 8; i++) K.rb(vw / 8, .04, 1, i % 2 ? P.blanco : (o.toldoColor ?? TURQUESA), -vw / 2 + (i + .5) * vw / 8, 0, .5, {parent: toldo, rad: .01});
  toldo.abrir = u => { toldo.rotation.x = lerp(-1.55, -1.15, ease(cl(u))); toldo.visible = u > 0 }; toldo.abrir((o.toldo ?? wrap) ? 1 : 0);
  K.rb(vw + .1, .06, .45, blanco, vx, vy - vh / 2 - .02, zf + .25, p); for (const s of [-1, 1]) K.rb(.03, .03, .45, P.grisOsc, vx + s * vw / 2.2, vy - vh / 2 - .2, zf + .2, {...p, rx: .7});
  // menú de tacos (se enciende)
  const menu = K.grupo(L / 2 - .9, vy + .05, zf + .07, {parent: g}); K.rb(1.1, .8, .05, P.tinta, 0, 0, 0, {parent: menu});
  const mMenu = new THREE.MeshStandardMaterial({map: texMenu(K), emissive: '#ffffff', emissiveMap: texMenu(K), emissiveIntensity: .45, roughness: .6});
  const pm = new THREE.Mesh(new THREE.PlaneGeometry(1, .7), mMenu); pm.position.z = .03; menu.add(pm); menu.encender = u => { mMenu.emissiveIntensity = lerp(.02, .5, cl(u)); mMenu.color.setScalar(lerp(.35, 1, cl(u))) };
  menu.visible = o.menu ?? wrap;
  // cartel redondo del techo con el taco
  const cartel = K.grupo(vx, y0 + H + .8, 0, {parent: g}); K.cy(.6, .1, P.blanco, 0, 0, 0, {parent: cartel, rx: Math.PI / 2, seg: 32}); K.to(.6, .035, P.rojo, 0, 0, .05, {parent: cartel});
  const tc = K.tex(256, 256, (c, w) => { c.beginPath(); c.arc(w / 2, w / 2, w * .48, 0, 7); c.fillStyle = '#fff6ef'; c.fill(); dibTaco(c, w / 2, w * .48, w * .7) }, 'cartelTaco');
  K.panel(1.1, 1.1, tc, 0, 0, .056, {parent: cartel, ei: .5, alpha: true}); K.panel(1.1, 1.1, tc, 0, 0, -.056, {parent: cartel, ry: Math.PI, ei: .5, alpha: true});
  const poste = K.rb(.1, .5, .1, P.grisOsc, vx, y0 + H + .25, 0, p); cartel.visible = poste.visible = o.cartel ?? wrap;
  // aire acondicionado del techo (lo usa la sección del calor)
  const ac = K.grupo(vx + 1.55, y0 + H + .1, -.25, {parent: g}); K.rb(1.1, .36, .85, P.grisClaro, 0, .18, 0, {parent: ac, rad: .05}); K.cy(.25, .04, P.grisOsc, .15, .37, 0, {parent: ac, seg: 24});
  for (let i = 0; i < 6; i++) K.bx(.02, .2, .6, P.gris, -.45 + i * .06, .18, 0, {parent: ac});
  // cabina (vidrios transparentes)
  const cb = K.grupo(L / 2 + .75, 0, 0, {parent: g}); K.rb(1.5, 1.4, Dd - .1, mCab, 0, y0 + .75, 0, {parent: cb, rad: .15});
  K.rb(1.2, .25, Dd - .2, mCab, -.15, y0 + 2.27, 0, {parent: cb, rad: .1}); for (const z of [-1, 1]) for (const x of [-.7, .4]) K.rb(.1, .8, .1, mCab, x, y0 + 1.85, z * (Dd / 2 - .15), {parent: cb});
  K.bx(.02, .7, Dd - .5, K.vidrio(.16), .46, y0 + 1.85, 0, {parent: cb, cast: false}); for (const z of [-1, 1]) K.bx(1.0, .6, .02, K.vidrio(.16), -.15, y0 + 1.85, z * (Dd / 2 - .1), {parent: cb, cast: false});
  K.rb(.2, .25, Dd - .2, P.acero, .77, y0 + .45, 0, {parent: cb, m: .6}); for (const z of [-.8, .8]) K.sp(.1, P.manteca, .76, y0 + .9, z, {parent: cb, e: '#fff1b0', ei: .6});
  K.cy(.17, .03, P.tinta, .12, y0 + 1.6, -.45, {parent: cb, rz: Math.PI / 2 - .5, seg: 20}); K.rb(.4, .12, Dd - .4, P.grisOsc, .3, y0 + 1.45, 0, {parent: cb});   // volante y tablero
  // ruedas (z = ±1.03: la cara exterior queda en ±1.18 y no es coplanar con la carrocería, Dd/2 = 1.15 → sin z-fighting)
  for (const [x, z] of [[-1.6, 1.03], [-1.6, -1.03], [1.3, 1.03], [1.3, -1.03], [3.25, 1.03], [3.25, -1.03]]) { K.cy(.42, .3, P.tinta, x, .42, z, {...p, rx: Math.PI / 2, r: .9}); K.cy(.2, .32, P.acero, x, .42, z, {...p, rx: Math.PI / 2, m: .6}) }
  // propano en la cola + calco de inflamable
  const prop = K.grupo(-L / 2 - .3, .42, .45, {parent: g}); K.rb(.45, .05, 1.1, P.grisOsc, 0, 0, 0, {parent: prop});
  for (const z of [-.25, .25]) { K.cy(.17, .55, '#f2f2ee', 0, .31, z, {parent: prop, seg: 24}); K.sp(.17, '#f2f2ee', 0, .58, z, {parent: prop, s: [1, .4, 1]}); K.cy(.05, .08, P.acero, 0, .66, z, {parent: prop, m: .7}); K.to(.06, .012, P.grisOsc, 0, .72, z, {parent: prop, rx: Math.PI / 2}) }
  const calco = K.tex(256, 256, (c, w) => { c.save(); c.translate(w / 2, w / 2); c.rotate(Math.PI / 4); rrect(c, -86, -86, 172, 172, 12, P.rojo); c.restore(); dibLlama(c, w / 2, w / 2 + 6, 90, '#fff6ef') }, 'calcoLlama');
  K.panel(.32, .32, calco, -L / 2 - .008, y0 + 1.25, .45, {parent: g, ry: -Math.PI / 2, ei: .3, alpha: true});
  // interior: mesada, plancha, repisa y luz
  const inn = K.grupo(vx, y0 + .25, -.2, {parent: g}); K.rb(3, .85, .6, P.acero, 0, .425, -.5, {parent: inn, m: .7, r: .3}); K.rb(1, .03, .5, '#2b2d33', -.6, .86, -.5, {parent: inn});
  for (let i = 0; i < 4; i++) K.cy(.022, .26, '#c8553d', -.9 + i * .16, .89, -.5, {parent: inn, rz: Math.PI / 2});
  if (o.vapor !== false) vapor(K, {parent: inn, x: -.6, y: .9, z: -.5, alto: .8, n: 5, tam: .08}); PR.repisa(K, {parent: K.grupo(.2, 1.6, -.95, {parent: inn}), w: 2.4, seed: 4});
  K.rb(4.8, .02, 2, '#fff6ef', 0, y0 + .25, 0, p);
  const l = new THREE.PointLight('#ffd7a0', 3, 4); l.position.set(vx, y0 + 2.2, 0); g.add(l); K.luces.push(l);
  // marcas en coordenadas del camión (sumar la posición del grupo)
  const W = (x, y, z) => ({x: g.position.x + x, y: g.position.y + y, z: g.position.z + z});
  return {g, stickers, toldo, persiana: pers, menu, cartel, poste, ac, cabina: cb, mCab, mBody, propano: prop,
    ventana: W(vx, vy, zf), mostrador: W(vx, vy - vh / 2 + .01, zf + .25), adentro: W(vx, y0 + .25, .1)} }

// ================================================================== PLAZA (food truck park en Austin)
// o.clima: preset de luz · o.camion: opciones de camionEP2 · o.otros: otros dos camiones al fondo · o.estacionamiento: autos en primer plano lejano
export async function parqueEP2(M, o = {}) {
  const K = kit(M);
  K.bx(80, .2, 60, '#8ccf7e', 0, -.1, 0, {cast: false}); K.bx(80, .06, 6, '#e8dccb', 0, .03, 4, {cast: false});
  for (let i = -40; i < 40; i += 1.2) K.bx(.04, .07, 6, '#d6c8b4', i, .03, 4, {cast: false});
  K.bx(9.5, .03, 4.2, '#b9b2a6', .2, .015, -.3, {cast: false});            // grava bajo el camión
  const ft = camionEP2(K, {x: -.5, z: 0, ...(o.camion || {})});
  const mesas = [[-5.5, 7.5], [3.8, 7.8]];
  for (const [x, z] of mesas) { const g = K.grupo(x, 0, z); PR.mesa(K, {parent: g, w: 1.8, d: .8, color: P.madera}); for (const s of [-1, 1]) K.rb(1.8, .06, .3, P.madera, 0, .45, s * .65, {parent: g}); PR.vaso(K, {parent: g, x: .6, y: .75, faja: TURQUESA, sorbete: P.manteca}) }
  PR.banderines(K, {desde: [-9, 4.2, 2.5], hasta: [8, 4.2, 2.5], n: 30, caida: .6});
  for (let i = 0; i < 14; i++) K.sp(.07, '#fff', -8.5 + i * 1.25, 4.05 - Math.sin(i / 13 * Math.PI) * .58, 2.6, {e: '#ffe3a0', ei: 1.5, cast: false});
  for (const x of [-9, 8]) K.cy(.06, 4.4, P.grisOsc, x, 2.2, 2.5);
  const ps = [M.put('tree_oak', {x: -9, z: -4, h: 5.5}), M.put('tree_fat', {x: 7, z: -5, h: 4.8}), M.put('tree_oak', {x: 12, z: 1, h: 5}), M.put('tree_oak', {x: -14, z: 3, h: 5.2}),
    M.put('building_b', {x: -6, z: -18, h: 10, tint: '#ffd8a8'}), M.put('building_e', {x: 6, z: -20, h: 9, tint: '#cdeccb'}), M.put('skyscraper_a', {x: 18, z: -30, h: 24}), M.put('skyscraper_c', {x: -20, z: -34, h: 28})];
  if (o.estacionamiento) { K.bx(30, .05, 9, '#5d616c', 0, .02, 16, {cast: false}); for (let i = -6; i <= 6; i++) K.bx(.1, .01, 3.5, '#f3efe6', i * 2.4, .05, 15, {cast: false});
    ps.push(M.put('sedan', {x: -4.8, z: 14.6, h: 1.5, ry: .05}), M.put('suv', {x: 2.4, z: 15, h: 1.8, ry: -.05}), M.put('hatchback_sports', {x: 7.2, z: 14.7, h: 1.4}), M.put('taxi', {x: -9.6, z: 15.2, h: 1.6})) }
  await Promise.all(ps);
  for (const x of [-7.5, -6.6]) PR.planta(K, {x, z: 4.5, tipo: 'alta', h: 1.2, maceta: P.coral});
  PR.tacho(K, {x: 2.8, z: 2.6, color: P.verde});
  if (o.otros !== false) { foodTruck(K, {x: -11.5, z: -1.4, ry: .3, color: P.lila, toldo: P.manteca, icono: 'pizza', menu: [{ico: 'pizza', precio: '$'}, {ico: 'jugo', precio: '$'}]});
    foodTruck(K, {x: 11, z: -1.2, ry: -.35, color: P.cielo, toldo: P.rojo, icono: 'hamburguesa', menu: [{ico: 'hamburguesa', precio: '$'}, {ico: 'papas', precio: '$'}]}) }
  if (o.clima !== null) luz(M, o.clima ?? 'atardecer', {radio: o.radio ?? 14});
  return {K, ft, mesas} }
// gente en el parque: [x, z, ry, modelo?, anim?]
const CLI = ['mini_female_f', 'mini_male_b', 'mini_female_e', 'mini_male_e', 'mini_male_a', 'mini_male_f', 'mini_female_d', 'mini_male_d'];
function gente(M, pts, o = {}) { return Promise.all(pts.map(([x, z, ry, mod, an], i) => extra(M, mod ?? CLI[(i + (o.off ?? 0)) % CLI.length], {x, y: o.y ?? 0, z, ry, h: [1.5, 1.45, 1.5, 1.55][i % 4], tramos: [[0, an ?? 'idle'], [1.2 + (i * .43) % 1.3, i % 3 ? 'idle' : 'emote-yes']]}))) }
// fila frente a la ventanilla (crece hacia la vereda)
const FILA = [[-1.2, 2.25], [-1.6, 3.0], [-2.1, 3.7], [-2.7, 4.35], [-3.4, 4.9], [-4.15, 5.35], [-4.95, 5.7], [-5.8, 5.95], [-6.6, 6.1]];
function puntosFila(n) { return FILA.slice(0, n).map(([x, z], i) => { const pr = i === 0 ? [-1.0, 1.2] : FILA[i - 1]; return [x, z, Math.atan2(pr[0] - x, pr[1] - z)] }) }
// hojas/papelitos que vuela el viento (movimiento lento)
function hojas(M, {n = 24, centro = [0, 1.2, 3], area = [14, 2, 4], seed = 4} = {}) { const K = kit(M), r = rnd(seed), d = [];
  for (let i = 0; i < n; i++) { const m = K.bx(.1, .01, .07, ['#d9a14a', '#c9733c', '#e6c15a', '#9bb35a'][i % 4], 0, 0, 0, {cast: false}); d.push([m, r(), r(), r(), r() * 6]) }
  K.tick(t => d.forEach(([m, a, b, c, f]) => { const x = ((a * area[0] + t * (1.6 + b)) % area[0]) - area[0] / 2; m.position.set(centro[0] + x, centro[1] + (b - .5) * area[1] + Math.sin(t * 1.5 + f) * .2, centro[2] + (c - .5) * area[2]); m.rotation.set(t * 2 + f, t * 1.2 + f, t * 1.6) })) }

// ================================================================== INTERIOR DEL CAMIÓN (línea de cocina contra el fondo; la cámara mira desde la ventanilla)
// o.sistema: 'viejo' | 'nuevo' | null (sin) · devuelve piezas del sistema nuevo para animarlas
export function cocinaCamionEP2(M, o = {}) {
  const K = kit(M);
  sala(K, {w: 5, d: 2.4, h: 2.5, pared: '#e8ecf0', piso: SUP.goma(K, null, {a: '#3a3f4b'}), pisoTile: .6, zocalo: P.acero, zocaloH: .95, guarda: TURQUESA, rodapie: P.grisOsc, molduraColor: P.acero, techo: false,
    ventanas: [{lado: 'izq', x: -.1, y: 1.05, w: .9, h: .75, cruz: false}], base: false});
  plancha(K, {x: -1.15, z: -.8, w: 1.3, carnes: 6}); freidora(K, {x: .2, z: -.82});
  const mb = K.grupo(1.45, 0, -.82); K.rb(1.4, .9, .7, P.acero, 0, .45, 0, {parent: mb, m: .7, r: .3}); K.rb(1.45, .04, .72, '#e8eaee', 0, .92, 0, {parent: mb});
  for (const x of [-.34, .34]) { K.rb(.62, .7, .02, '#dfe3ea', x, .43, .36, {parent: mb, m: .4}); K.rb(.3, .03, .03, P.grisOsc, x, .72, .38, {parent: mb}) }
  cubeteras(K, {parent: mb, y: .94, colores: ['#7cc35a', P.rojo, '#fff1d6', '#c8553d'], ry: 0});
  campana(K, {x: -.45, y: 2.12, z: -.78, w: 2.5});
  const r = rnd(3); for (let i = 0; i < 10; i++) K.bx(.18 + r() * .2, .005, .08, '#5a4a32', -1.6 + r() * 2.4, 1.865, -.7 + r() * .5, {cast: false});   // manchas de grasa en la campana
  PR.repisa(K, {x: 1.5, y: 1.75, z: -1.12, w: 1.3, seed: 8}); K.rb(.9, .03, .25, P.acero, -2.2, 1.5, -.95, {m: .6});
  for (let i = 0; i < 4; i++) K.cy(.06, .22, [P.rojo, P.manteca, '#7cc35a', '#fff6ef'][i], -2.5 + i * .2, 1.63, -.95);
  vapor(K, {x: -1.4, y: .92, z: -.7, alto: .8, n: 6, tam: .09}); vapor(K, {x: -.9, y: .92, z: -.75, alto: .7, n: 4, tam: .08});
  const hood = new K.THREE.PointLight('#ffd9a8', 4, 3.2, 1.5); hood.position.set(-.5, 1.75, -.55); M.S.add(hood);
  const piezas = [];
  if (o.sistema === 'viejo') { K.cy(.13, .7, '#9a5a4e', -2.25, 1.1, -.95, {r: .9}); K.sp(.06, '#d9d3c4', -2.25, 1.5, -.85, {s: [1, 1, .4]}); K.cy(.014, .9, '#8a8f96', -2.25, 1.85, -.95);
    K.cy(.014, 2.2, '#8a8f96', -1.15, 1.86, -.98, {rz: Math.PI / 2}); for (const x of [-1.4, -.85]) { K.cy(.014, .12, '#8a8f96', x, 1.8, -.98); K.co(.03, .05, '#6b6f75', x, 1.72, -.98, {rx: Math.PI}) } }
  if (o.sistema === 'nuevo') { const gt = K.grupo(-2.25, 0, -.95); K.cy(.14, .75, P.rojo, 0, 1.1, 0, {parent: gt, m: .3, r: .3}); K.sp(.14, P.rojo, 0, 1.47, 0, {parent: gt, s: [1, .4, 1], m: .3, r: .3}); K.sp(.06, '#fff', 0, 1.25, .13, {parent: gt, s: [1, 1, .3]});
    K.panel(.12, .16, K.tex(96, 128, (c, w, h) => { c.fillStyle = P.manteca; c.fillRect(0, 0, w, h); icono(c, 'check', w / 2, h / 2, 70) }, 'tagCheck'), .1, 1.05, .12, {parent: gt, ry: .5, ei: .3}); piezas.push(gt);
    const caño = K.grupo(0, 0, 0); K.cy(.016, .7, P.acero, -2.25, 1.86, -.98, {parent: caño, m: .85, r: .2}); K.cy(.016, 2.3, P.acero, -1.1, 2.2, -.98, {parent: caño, rz: Math.PI / 2, m: .85, r: .2}); piezas.push(caño);
    for (const x of [-1.6, -1.05, -.5, .2]) { const n = K.grupo(x, 1.8, -.98); K.cy(.016, .3, P.acero, 0, .2, 0, {parent: n, m: .85, r: .2}); K.co(.035, .06, P.acero, 0, .03, 0, {parent: n, rx: Math.PI, m: .85}); K.sp(.02, P.azul, 0, 0, 0, {parent: n}); piezas.push(n) } }
  luz(M, o.clima ?? 'interior', {radio: 6});
  return {K, piezas} }

// ================================================================== COCINA DE TU DEPARTAMENTO (copia de EP01 con la laptop mostrando el aviso del camión)
function texAviso(K) { return K.tex(640, 400, (c, w, h) => { c.fillStyle = '#f7fbff'; c.fillRect(0, 0, w, h); c.fillStyle = '#e6edf6'; c.fillRect(0, 0, w, 40);
  rrect(c, 14, 6, 200, 34, 8, '#ffffff'); rrect(c, 222, 6, 200, 34, 8, '#d4dde9'); c.fillStyle = P.azul; c.beginPath(); c.arc(34, 23, 9, 0, 7); c.fill(); c.fillStyle = P.verde; c.beginPath(); c.arc(242, 23, 9, 0, 7); c.fill();
  rrect(c, 24, 60, 330, 220, 14, '#cfe6f7'); c.fillStyle = '#eef0f2'; c.fillRect(60, 120, 220, 110); c.fillRect(280, 150, 60, 80); c.fillStyle = '#9fd3f5'; c.fillRect(290, 160, 40, 30); c.fillStyle = P.tinta; for (const x of [100, 240, 310]) { c.beginPath(); c.arc(x, 236, 18, 0, 7); c.fill() }
  c.fillStyle = '#c9d2de'; for (let i = 0; i < 4; i++) c.fillRect(380, 80 + i * 34, 200 - (i % 2) * 50, 14);
  txt(c, '$45,000', 480, 250, 54, P.verdeOsc); rrect(c, 24, 300, w - 48, 80, 14, '#e9f7ef'); icono(c, 'dolar', 66, 340, 52); txt(c, '$75,000', w - 50, 342, 52, P.tinta, {al: 'right'}) }, 'avisoCamion') }
async function cocinaDepto(M, {cara = null, conTu = true} = {}) {
  const K = kit(M);
  sala(K, {w: 7, d: 5, h: 3, paredTex: SUP.rayas(K, null, {a: '#fdf0e0', b: '#f7e2c9', ancho: 20}), piso: SUP.madera(K, null, {a: '#c99566', b: '#b98257'}), pisoTile: 1.4,
    zocaloTex: SUP.azulejos(K, null, {a: '#d6ecf8', junta: '#a9cfe6'}), zocaloH: .9, guarda: P.coral, ventanas: [{lado: 'fondo', x: 1.4, y: 1.05, w: 1.6, h: 1.3, cortina: P.coral}], techo: false});
  K.rb(2.6, .88, .6, P.blanco, -1.9, .44, -2.15); K.rb(2.7, .05, .66, '#e9e2d6', -1.9, .9, -2.12, {r: .3}); for (let i = 0; i < 4; i++) K.rb(.6, .7, .02, P.menta, -3.0 + i * .65, .45, -1.84, {rad: .02});
  K.rb(2.4, .7, .36, P.menta, -1.9, 2.15, -2.3); K.rb(.8, 1.9, .7, '#eef2f6', 3.0, .95, -2.1);
  PR.cuadro(K, {x: -2.5, y: 1.95, z: -1.98, icono: 'casa', fondo: P.cielo, w: .5, h: .6}); PR.planta(K, {x: 2.4, z: .9, tipo: 'alta', h: 1.3, maceta: P.coral});
  PR.mesa(K, {x: 0, z: 0, w: 1.2, d: .8, h: .75, color: P.maderaClara}); PR.silla(K, {x: -.82, z: 0, ry: Math.PI / 2, color: P.coral}); PR.silla(K, {x: .82, z: 0, ry: -Math.PI / 2, color: P.coral});
  PR.laptop(K, {x: -.25, y: .75, z: 0, ry: -Math.PI / 2, tex: texAviso(K)}); PR.taza(K, {x: -.3, y: .75, z: .3, color: P.manteca}); PR.calculadora(K, {x: .22, y: .75, z: -.22, ry: .3, cifra: '75,000'});
  PR.lampColgante(K, {x: 0, y: 3, z: 0, cable: 1.05, luz: 3, alcance: 3.2});
  const glow = new M.THREE.PointLight('#a8d4ff', .9, 2.2, 1.5); glow.position.set(-.45, 1.0, 0); M.S.add(glow);
  luz(M, 'interiorNoche', {radio: 6, brillo: .8});
  let yo = null; if (conTu) { yo = await tu(M, {x: -.82, y: .3, z: 0, ry: Math.PI / 2, look: 'casa', tramos: [[0, 'sit']]}); if (cara) caraDibujada(M, yo, cara) }
  return {K, yo} }

// ================================================================== MESA DE ESTUDIO (insertos)
function estudio(M, {fondo = '#f6d8de', mesa = P.maderaClara, preset = 'interior'} = {}) {
  const K = kit(M); K.rb(5, .1, 3, mesa, 0, .7, 0, {rad: .03}); K.bx(12, 6, .1, fondo, 0, 2.5, -1.6, {cast: false}); K.bx(12, .1, 8, fondo, 0, .1, 0, {cast: false});
  luz(M, preset, {radio: 4}); return K }
// plato giratorio
function giratorio(K, {x = 0, y = .75, z = 0, r = .32, color = P.blanco} = {}) { const g = K.grupo(x, y, z); K.cy(r, .07, color, 0, .035, 0, {parent: g, seg: 40}); K.cy(r * .25, .1, P.tinta, 0, -.02, 0, {parent: g}); const top = K.grupo(0, .07, 0, {parent: g}); return top }

// ================================================================== GALPÓN DEL COMMISSARY (de noche, luces de sodio)
export async function galponEP2(M, o = {}) {
  const K = kit(M), {THREE} = M;
  K.bx(80, .2, 60, '#3d4049', 0, -.1, 0, {cast: false}); for (let i = -4; i <= 4; i++) K.bx(.12, .01, 4, '#d9c46a', i * 3.2, .01, 9, {cast: false});
  const chapa = K.tex(128, 128, (c, w, h) => { for (let x = 0; x < w; x += 16) { c.fillStyle = '#7e8a98'; c.fillRect(x, 0, 8, h); c.fillStyle = '#6a7684'; c.fillRect(x + 8, 0, 8, h) } }, 'chapa', [10, 3]);
  const mCh = K.mat('#ffffff', {map: chapa, r: .6});
  const W = 14, Dg = 9, Hg = 5;
  K.bx(W, Hg, .2, mCh, 0, Hg / 2, -Dg / 2); K.bx(.2, Hg, Dg, mCh, -W / 2, Hg / 2, 0); K.bx(.2, Hg, Dg, mCh, W / 2, Hg / 2, 0);
  K.bx(W + .6, .3, Dg + .6, '#5b6475', 0, Hg + .15, 0); K.bx(W, .02, Dg, '#8c8f96', 0, .02, 0, {cast: false});
  if (o.cerrado) { K.bx(4.2, 3.2, .1, mCh, -2, 1.6, Dg / 2); K.bx(W / 2 - 4.1, Hg, .2, mCh, -W / 2 + (W / 2 - 4.1) / 2, Hg / 2, Dg / 2); K.bx(W / 2 - .1, Hg, .2, mCh, (W / 2 + .1) / 2 + .02, Hg / 2, Dg / 2); K.bx(4.2, Hg - 3.2, .2, mCh, -2, (Hg + 3.2) / 2, Dg / 2) }
  // piletas, tanques (agua limpia / gris), manguera y desagüe
  for (let i = 0; i < 3; i++) { const g = K.grupo(-4.5 + i * 1.6, 0, -Dg / 2 + .5); K.rb(1.4, .95, .7, P.acero, 0, .475, 0, {parent: g, m: .7, r: .3}); K.rb(1.1, .05, .5, '#9aa3ad', 0, .96, 0, {parent: g, m: .6}); K.cy(.02, .35, P.acero, 0, 1.15, -.25, {parent: g, m: .8}) }
  for (const [x, c] of [[3.2, '#e8eef4'], [4.7, '#9aa0a8']]) { K.cy(.65, 2.2, c, x, 1.1, -Dg / 2 + .9, {seg: 32}); K.cy(.67, .12, c === '#e8eef4' ? P.azul : P.grisOsc, x, 1.6, -Dg / 2 + .9, {seg: 32}) }
  K.cy(.25, .02, P.tinta, 1, .02, 0, {seg: 24});
  // luces de sodio: lámparas + luces puntuales naranjas
  for (const [x, z] of [[-3.5, -1], [3.5, -1], [0, 2]]) { K.cy(.4, .2, P.grisOsc, x, Hg - .5, z, {r2: .12}); K.sp(.18, '#ffb347', x, Hg - .65, z, {e: '#ff9a2a', ei: 2, cast: false});
    const l = new THREE.PointLight('#ffad4a', 14, 12, 1.4); l.position.set(x, Hg - .9, z); M.S.add(l) }
  const ext = new THREE.PointLight('#ffad4a', o.cerrado ? 18 : 8, 10, 1.4); ext.position.set(-2, 4.4, Dg / 2 + 1.2); M.S.add(ext); K.sp(.16, '#ffb347', -2, 4.3, Dg / 2 + .25, {e: '#ff9a2a', ei: 2.4, cast: false});
  if (!o.cerrado) foodTruck(K, {x: -3.6, z: -.6, ry: 0, color: P.lila, toldo: P.manteca, icono: 'pizza'});
  luz(M, 'noche', {radio: 16});
  return {K, W, Dg, Hg} }
// texto/ícono sobre la puerta: signo de pregunta
function signoPregunta(K, x, y, z, s = .8) { const tx = K.tex(256, 256, (c, w) => { c.beginPath(); c.arc(w / 2, w / 2, w * .46, 0, 7); c.fillStyle = P.manteca; c.fill(); txt(c, '?', w / 2, w / 2 + 10, 190, P.tinta) }, 'pregunta');
  return K.panel(s, s, tx, x, y, z, {ei: .7, alpha: true}) }

// ================================================================== TOMAS
export const TOMAS = {};

// ---------------------------------------------------------- 0 · COLD OPEN
Object.assign(TOMAS, {
  // negro → se enciende un reflector sobre el camión usado (sin wrap, persiana baja); órbita de ~85°
  async e2a_luz_camion(M, p) { const dur = D(p); await parqueEP2(M, {clima: 'noche', camion: {wrap: false, abierta: false}, otros: false});
    const sp = new M.THREE.SpotLight('#fff1d6', 0, 30, .42, .55, 1.1); sp.position.set(.5, 12, 6); sp.target.position.set(-.2, .8, .2); sp.castShadow = true; M.S.add(sp, sp.target);
    const orb = orbita(M, p, [-.2, 0, .3], 11.5, 3.0, .95, -.55, [-.1, 1.5, .2], {y1: 2.5}); const exp0 = M.R.toneMappingExposure, t1 = .2;
    return {dur, camara(t) { const on = t >= t1; sp.intensity = on ? 340 : 0; M.R.toneMappingExposure = on ? exp0 * 1.05 : exp0 * .1; orb(t) }} },
  // dolly-in a la ventanilla cerrada (camión todavía sin wrap)
  async e2a_ventanilla_dolly(M, p) { await parqueEP2(M, {clima: 'manana', camion: {wrap: false, abierta: false}});
    return {dur: D(p), camara: viaje(M, p, [4.4, 1.95, 9.6], [.2, 1.8, 6.2], [-.4, 1.7, 1], [-.9, 1.65, 1.1], {foco: [-1, 1.65, 1.1]})} },
  // "Just you, a grill and a window": TÚ en la plancha, adentro del camión
  async e2a_tu_plancha(M, p) { const dur = D(p); cocinaCamionEP2(M, {sistema: 'nuevo'});
    const yo = await tu(M, {x: -.55, y: 0, z: -.05, ry: .95, look: 'foodtruck', tramos: [[0, 'interact-right'], [dur * .5, 'interact-left']]}); caraDibujada(M, yo, 'feliz');
    return {dur, camara: viaje(M, p, [1.75, 1.7, 2.1], [1.3, 1.62, 1.75], [-.75, 1.05, -.35], [-.8, 1.05, -.38], {foco: [-.55, 1.3, -.05]})} },
  // montaje: el wrap se desenrolla panel por panel, la cabina se pinta, baja el toldo, se enciende el menú, aparece el cartel. p.cam: 'frente' | 'lado'
  async e2a_montaje_wrap(M, p) { const dur = D(p); const {ft} = await parqueEP2(M, {clima: 'manana'});
    const ts = [.05, .17, .29, .41, .41, .41].map(f => f * dur), base = new M.THREE.Color('#eef0f2'), tq = new M.THREE.Color(TURQUESA);
    const anim = t => { ft.stickers.forEach((s, i) => { const u = ease(u01(t, ts[i], ts[i] + .4)); s.visible = u > .001; s.scale.x = Math.max(.001, u) });
      ft.mCab.color.copy(base).lerp(tq, ease(u01(t, dur * .45, dur * .6))); ft.toldo.abrir(u01(t, dur * .55, dur * .55 + .45)); ft.menu.encender(u01(t, dur * .7, dur * .7 + .2));
      const s = E2(u01(t, dur * .82, dur * .82 + .45)); ft.cartel.visible = s > .001; ft.cartel.scale.setScalar(Math.max(.001, s)) };
    const cam = p.cam === 'lado' ? viaje(M, p, [-5.0, 1.8, 6.4], [-3.6, 1.65, 5.0], [-.8, 1.6, 1.1], [-.4, 1.6, 1.1], {foco: [-.6, 1.6, 1.1]})
      : viaje(M, p, [6.8, 2.7, 10.8], [4.8, 2.35, 8.4], [-.2, 1.9, .5], [-.4, 1.85, .5], {foco: [-.5, 1.8, 1]});
    return {dur, camara: junto(anim, cam)} },
  // primer plano: TÚ al volante, sonriendo (cabina armada aparte, cámara del otro lado del parabrisas)
  async e2a_tu_volante(M, p) { const dur = D(p); const K = kit(M); luz(M, 'manana', {radio: 6});
    K.bx(60, .2, 60, '#8ccf7e', 0, -.1, 0, {cast: false}); await Promise.all([M.put('tree_oak', {x: -6, z: -5, h: 5}), M.put('tree_fat', {x: -8, z: 4, h: 4.5}), M.put('building_b', {x: -16, z: -2, h: 9, tint: '#ffd8a8'})]);
    const cab = K.grupo(0, 0, 0); const c = {parent: cab};
    K.rb(2.2, .5, 2.0, TURQUESA, 0, .25, 0, c); K.rb(.7, .2, .7, P.tinta, -.15, .42, -.4, c); K.rb(.15, .8, .7, P.tinta, -.55, .85, -.4, c);
    K.rb(.45, .38, 1.9, P.grisOsc, .82, .78, 0, c); K.rb(.5, .06, 1.9, P.tinta, .78, .98, 0, c);
    const vol = K.grupo(.45, .92, -.4, {parent: cab, rz: .75}); K.to(.17, .025, P.tinta, 0, 0, 0, {parent: vol, ry: Math.PI / 2}); K.cy(.02, .3, P.tinta, 0, 0, 0, {parent: vol, rx: Math.PI / 2}); K.cy(.03, .3, P.grisOsc, .12, -.12, 0, {parent: cab, rz: .9});
    for (const z of [-.95, .95]) { K.rb(.1, 1.1, .1, TURQUESA, 1.05, 1.5, z, c); K.rb(1.9, .12, .1, TURQUESA, .1, 1.95, z, c); K.bx(1.8, .6, .02, K.vidrio(.12), .1, 1.55, z, {...c, cast: false}) }
    K.rb(2.2, .12, 2.0, TURQUESA, 0, 2.08, 0, c); K.rb(.1, 1.0, 2.0, TURQUESA, -1.05, 1.5, 0, c); K.bx(.02, .85, 1.8, K.vidrio(.1), 1.06, 1.5, 0, {...c, cast: false});
    PR.planta(K, {x: .85, y: .97, z: .6, tipo: 'suculenta', parent: cab});
    const yo = await tu(M, {x: -.15, y: ySent(.52), z: -.4, ry: Math.PI / 2, look: 'foodtruck', tramos: [[0, 'drive']], parent: cab}); caraDibujada(M, yo, 'feliz');
    const cam = viaje(M, p, [2.2, 1.9, .3], [1.85, 1.82, -.05], [-.15, 1.08, -.4], [-.15, 1.1, -.4], {foco: [-.1, 1.3, -.4]});
    return {dur, camara(t) { cab.rotation.z = .006 * Math.sin(t * 2.2); cab.position.y = .008 * Math.sin(t * 2.9); cam(t) }} },
  // teaser #1: el commissary de noche, el camión entra con las luces prendidas
  async e2a_teaser_commissary(M, p) { const dur = D(p); const K = kit(M); await galponEP2(M);
    const ft = camionEP2(K, {x: 0, z: 12, ry: Math.PI / 2, vapor: false}); const z0 = 13.5, z1 = 7.5;
    for (const s of [-1, 1]) { const l = new M.THREE.SpotLight('#fff3d0', 60, 18, .5, .6, 1.2); l.position.set(s * .8, .95, 0); const tg = new M.THREE.Object3D(); tg.position.set(s * .8, .5, -8); ft.g.add(l, tg); l.target = tg; tg.updateMatrixWorld() }
    const cam = viaje(M, p, [8.4, 2.3, 19.5], [6.8, 2.25, 17.2], [-1.2, 2.1, 2], [-1.3, 2.1, 2], {foco: [0, 1.5, 8]});
    return {dur, camara(t) { ft.g.position.z = lerp(z0, z1, ease(u01(t, 0, dur))); ft.g.children.forEach(o => o.isSpotLight && o.target.updateMatrixWorld()); cam(t) }} },
  // teaser #2: termómetro a 104° en la plaza vacía, mediodía
  async e2a_teaser_calor(M, p) { const dur = D(p); const K = kit(M); await parqueEP2(M, {clima: 'mediodia', camion: {abierta: false}});
    const g = K.grupo(2.2, 0, 7.2, {ry: -.35}); K.cy(.05, 1.3, P.grisOsc, 0, .65, -.05, {parent: g}); K.rb(.55, 1.7, .06, P.blanco, 0, 2.0, 0, {parent: g, rad: .03});
    K.panel(.5, 1.6, K.tex(160, 512, (c, w, h) => { c.fillStyle = '#fff'; c.fillRect(0, 0, w, h); c.fillStyle = P.tinta; for (let i = 0; i < 12; i++) c.fillRect(w * .62, 40 + i * 34, i % 2 ? 20 : 34, 5); }, 'termEscala'), 0, 2.0, .032, {parent: g, ei: .2});
    K.cy(.045, 1.3, K.vidrio(.25), -.08, 2.05, .07, {parent: g}); K.sp(.1, P.rojo, -.08, 1.33, .07, {parent: g, e: P.rojo, ei: .3});
    const liq = K.cy(.03, 1, P.rojo, -.08, 1.4, .07, {parent: g, e: P.rojo, ei: .3});
    const lab = K.grupo(0, 3.15, .05, {parent: g}); K.rb(.95, .42, .05, P.rojo, 0, 0, 0, {parent: lab, rad: .04}); K.panel(.9, .38, K.tex(300, 128, (c, w, h) => txt(c, '104°F', w / 2, h / 2 + 4, 84, '#fff'), 'f104'), 0, 0, .03, {parent: lab, ei: .5});
    const cam = viaje(M, p, [6.4, 2.5, 13.4], [5.5, 2.45, 12.2], [1.3, 2.05, 6.2], [1.5, 2.1, 6.4], {foco: [2.2, 2.3, 7.2]});
    return {dur, camara(t) { const u = ease(u01(t, 0, dur * .8)), hh = .2 + 1.15 * u; liq.scale.y = hh; liq.position.y = 1.4 + hh / 2 - .5 * 0; liq.position.y = 1.38 + hh / 2;
      const s = E2(u01(t, dur * .55, dur * .55 + .4)); lab.scale.setScalar(Math.max(.001, s)); lab.visible = s > .001; cam(t) }} },
  // teaser #3: la pulsera de festival sobre una mesa, luces de escenario detrás (desenfocadas)
  async e2a_teaser_pulsera(M, p) { const dur = D(p); const K = estudio(M, {fondo: '#1e2340', mesa: '#4a3a5a', preset: 'interiorNoche'});
    const pul = K.grupo(0, .79, 0, {rx: -Math.PI / 2 + .25}); K.to(.11, .018, P.rosaFuerte, 0, 0, 0, {parent: pul, s: [1, 1, 1.9]}); K.to(.112, .006, P.manteca, 0, 0, .02, {parent: pul}); K.to(.112, .006, P.manteca, 0, 0, -.02, {parent: pul});
    const tab = K.grupo(.0, -.115, 0, {parent: pul}); K.rb(.09, .04, .07, P.manteca, 0, 0, 0, {parent: tab, rad: .01});
    K.panel(.075, .055, K.tex(128, 96, (c, w, h) => { c.fillStyle = P.manteca; c.fillRect(0, 0, w, h); dibEstrella(c, w / 2, h / 2, 36, P.tinta) }, 'pulsTab'), 0, -.021, 0, {parent: tab, rx: Math.PI / 2, ei: .4});
    const r = rnd(9), luces = []; for (let i = 0; i < 14; i++) { const c = [P.rosaFuerte, P.cielo, P.manteca, P.lila, TURQUESA][i % 5]; const m = K.sp(.09 + r() * .08, c, -2.4 + r() * 4.8, .95 + r() * 1.0, -1.4, {e: c, ei: 2.5, cast: false}); luces.push([m, r() * 6]) }
    for (const [x, c] of [[-1.2, '#ff6fa0'], [1.2, '#6fc8ff']]) { const l = new M.THREE.PointLight(c, 3, 4, 1.4); l.position.set(x, 1.6, .2); M.S.add(l) }
    const cam = orbita(M, p, [0, .8, 0], .62, .93, .5, -.25, [0, .84, -.1], {r1: .52, y1: .9, fov: 32});
    return {dur, camara(t) { luces.forEach(([m, f]) => m.position.y += 0 * f); pul.rotation.z = .15 * t; cam(t) }} },
  // grúa que sube sobre el parque con gente
  async e2a_grua_parque(M, p) { const dur = D(p); await parqueEP2(M, {clima: 'atardecer'});
    await Promise.all([tu(M, {...{x: -1.0, y: .8, z: .1}, ry: 0, look: 'foodtruck', tramos: [[0, 'interact-right']]}), gente(M, [...puntosFila(5), [-5.5, 6.85, 0, null, 'sit'], [3.8, 7.15, 0, null, 'sit']].map(([x, z, ry, m, a]) => [x, z, ry, m, a]))]);
    M.S.children.forEach(o => { if (o.userData.ent && Math.abs(o.position.z - 6.85) < .05) o.position.y = .3; if (o.userData.ent && Math.abs(o.position.z - 7.15) < .05) o.position.y = .3 });
    return {dur, camara: viaje(M, p, [3.2, 1.3, 10.5], [5.5, 10.5, 20.5], [-1.2, 1.6, 1.8], [-.6, .8, 1.5], {foco: [-1, 1.2, 2], f: u => ease(u)})} },
});
const ySent = a => a - .18;

// ---------------------------------------------------------- 1 · THE PREMISE
// calendario de pared (sin letras): encabezado con el número de mes, días que se tachan, un día marcado
function calendarioMes(K, {x = 0, y = 1.6, z = -1.5, mes = '4', dias = 30, color = P.coral, ico = 'sol', marcado = 0} = {}) {
  const g = K.grupo(x, y, z); const W = 1.1, H = 1.3; K.rb(W + .08, H + .08, .04, P.blanco, 0, 0, -.03, {parent: g, rad: .02});
  const base = K.tex(440, 520, (c, w, h) => { c.fillStyle = '#fff'; c.fillRect(0, 0, w, h); c.fillStyle = color; c.fillRect(0, 0, w, 96); icono(c, ico, 70, 48, 70); txt(c, mes, w - 70, 50, 64, '#fff');
    for (let i = 0; i < dias; i++) { const cx = 40 + (i % 7) * 60, cy = 140 + Math.floor(i / 7) * 74; txt(c, String(i + 1), cx + 10, cy, 30, P.tinta, {peso: 700}) }
    if (marcado) { const i = marcado - 1, cx = 40 + (i % 7) * 60 + 10, cy = 140 + Math.floor(i / 7) * 74; c.strokeStyle = P.verde; c.lineWidth = 7; c.beginPath(); c.arc(cx, cy, 27, 0, 7); c.stroke() } });
  K.panel(W, H, base, 0, 0, 0, {parent: g, ei: .25});
  const cruz = K.tex(64, 64, (c, w) => { c.strokeStyle = P.rojo; c.lineWidth = 9; c.lineCap = 'round'; c.beginPath(); c.moveTo(10, 10); c.lineTo(w - 10, w - 10); c.moveTo(w - 10, 10); c.lineTo(10, w - 10); c.stroke() }, 'cruzCal');
  const xs = []; for (let i = 0; i < dias; i++) { const px = 40 + (i % 7) * 60 + 10, py = 140 + Math.floor(i / 7) * 74; const m = K.panel(.13, .13, cruz, (px / 440 - .5) * W, (.5 - py / 520) * H, .005, {parent: g, ei: .3, alpha: true}); m.visible = false; xs.push(m) }
  g.tachar = u => xs.forEach((m, i) => m.visible = u * dias > i); return g }

Object.assign(TOMAS, {
  // por encima del hombro: el aviso del camión usado y la pestaña de ahorros
  async e2a_laptop(M, p) { await cocinaDepto(M);
    return {dur: D(p), camara: viaje(M, p, [-.5, 1.5, 1.25], [-.45, 1.33, .88], [-.22, .95, -.02], [-.24, .96, 0], {foco: [-.22, .98, 0]})} },
  // dos tacos de brisket + bebida en un plato giratorio ($13) · p.v = 'costo': la tabla con lo que cuesta hacerlos ($4.16)
  async e2a_tacos(M, p) { const dur = D(p), costo = p.v === 'costo'; const K = estudio(M, {fondo: costo ? '#ffe0d6' : '#ffe9c4'});
    if (!costo) { const top = giratorio(K, {r: .34}); K.cy(.26, .02, P.blanco, 0, .01, 0, {parent: top, seg: 32});
      await Promise.all([M.put('taco', {x: -.09, y: .79, z: .02, h: .14, ry: .3, parent: top}), M.put('taco', {x: .1, y: .79, z: -.04, h: .14, ry: -.2, parent: top})]);
      top.children.forEach(o => { if (o.position.y > .5) o.position.y -= .75 });
      PR.vaso(K, {parent: top, x: .02, y: .02, z: -.2, color: P.rojo, faja: P.blanco, sorbete: P.manteca});
      etiquetaPrecio(K, '$13.00', .55, 1.0, .15, {ry: -.3, w: .36, base: .75, fondo: P.verde, col: '#fff'});
      K.tick(t => { top.rotation.y = t * .9 }) }
    else { const tabla = K.grupo(0, .75, 0, {ry: .15}); K.rb(.8, .04, .45, P.madera, 0, .02, 0, {parent: tabla, rad: .02});
      K.rb(.3, .08, .16, '#6b3a26', -.15, .08, -.05, {parent: tabla, rad: .03}); for (let i = 0; i < 4; i++) K.rb(.04, .085, .16, '#8a4a2e', .04 + i * .05, .085, -.05, {parent: tabla, rad: .015, rz: .2});
      for (let i = 0; i < 5; i++) K.cy(.09, .006, '#f3d39a', .25, .045 + i * .007, .1, {parent: tabla, seg: 24});
      const r = rnd(4); for (let i = 0; i < 12; i++) K.sp(.012, i % 2 ? '#5fae4a' : '#fff6ef', -.25 + r() * .15, .05, .12 + r() * .06, {parent: tabla, seg: 6});
      PR.vaso(K, {x: .5, y: .75, z: -.15, color: P.rojo, faja: P.blanco}); etiquetaPrecio(K, '$4.16', -.55, 1.0, .1, {ry: .3, w: .36, base: .75, fondo: P.rojo, col: '#fff'}) }
    return {dur, camara: viaje(M, p, [.1, 1.32, 1.9], [.04, 1.22, 1.5], [0, .9, 0], [.05, .88, 0], {foco: [0, .85, 0]})} },
  // un restaurante de ladrillo en miniatura junto a una torre de billetes
  async e2a_restaurante(M, p) { const dur = D(p); const K = estudio(M, {fondo: '#dfe7f3'}); const top = giratorio(K, {r: .45});
    const R = K.grupo(0, 0, 0, {parent: top}); K.rb(.62, .42, .45, K.mat('#ffffff', {map: SUP.ladrillo(K, [2, 1.5])}), 0, .21, 0, {parent: R}); K.rb(.66, .05, .49, P.tinta, 0, .44, 0, {parent: R});
    for (const x of [-.18, .18]) K.bx(.16, .14, .01, K.vidrio(.5, '#ffe7a8'), x, .22, .226, {parent: R}); K.rb(.12, .2, .01, P.maderaOsc, 0, .1, .228, {parent: R});
    for (let i = 0; i < 6; i++) K.rb(.1, .02, .1, i % 2 ? P.blanco : P.rojo, -.25 + i * .1, .34, .26, {parent: R, rx: .5});
    PR.letrero(K, {parent: K.grupo(0, .56, .1, {parent: R}), icono: 'hamburguesa', tam: .14, marco: P.rojo});
    const pila = K.grupo(.7, .75, -.1); for (let i = 0; i < 9; i++) PR.pilaBilletes(K, {parent: pila, y: i * .065, alto: .06, ry: (i % 3 - 1) * .12});
    const sube = caida(pila.children.slice(), {t0: dur * .2, en: dur * .5, alto: .5, dur: .7});
    K.tick(t => { top.rotation.y = .4 + t * .7 });
    return {dur, camara: junto(sube, viaje(M, p, [.6, 1.4, 2.5], [.5, 1.3, 2.05], [.25, .98, 0], [.3, 1.0, 0], {foco: [.2, .95, 0]}))} },
  // el camión en miniatura girando: usado $45,000 · p.nuevo: nuevo y brillante, $100,000 tachado
  async e2a_camion_gira(M, p) { const dur = D(p), nuevo = !!p.nuevo; const K = estudio(M, {fondo: nuevo ? '#e6e1f5' : '#d9f2ec'}); const top = giratorio(K, {r: .42});
    const h = K.grupo(0, 0, 0, {parent: top, s: .085}); const ft = camionEP2(K, {parent: h, x: -.5, wrap: false, color: nuevo ? P.azul : '#eef0f2', vapor: false});
    if (nuevo) { ft.mBody.metalness = .35; ft.mBody.roughness = .25; ft.mCab.color.set(P.azul); ft.mCab.metalness = .35; ft.mCab.roughness = .25 }
    etiquetaPrecio(K, nuevo ? '$100,000' : '$45,000', .62, 1.08, .2, {ry: -.35, w: .44, base: .75, fondo: nuevo ? P.blanco : P.verde, col: nuevo ? P.rojo : '#fff', tachado: nuevo});
    K.tick(t => { top.rotation.y = .6 + t * .8 });
    return {dur, camara: viaje(M, p, [.15, 1.3, 2.05], [.13, 1.24, 1.7], [.1, .95, 0], [.15, .95, 0], {foco: [0, .95, 0]})} },
  // la alcancía con todos tus ahorros, sin préstamo
  async e2a_alcancia(M, p) { const K = estudio(M, {fondo: '#e9f7ef'});
    PR.alcancia(K, {parent: K.grupo(-.1, .75, 0, {s: 1.1, ry: -.5})}); PR.pilaBilletes(K, {x: .35, y: .75, z: .18, alto: .14, ry: .2}); PR.pilaBilletes(K, {x: .45, y: .75, z: -.15, alto: .1, ry: -.4});
    PR.monedas(K, {x: -.45, y: .75, z: .3, n: 8}); PR.calculadora(K, {x: .05, y: .75, z: .45, ry: -.15, cifra: '75,000'});
    return {dur: D(p), camara: orbita(M, p, [0, .9, .1], 1.55, 1.35, .55, -.2, [0, .95, .1], {r1: 1.3, y1: 1.25})} },
  // mapa de Austin: el río, el Capitolio y pines de food trucks que aparecen por toda la ciudad
  async e2a_mapa_austin(M, p) { const dur = D(p); const K = kit(M); luz(M, 'mediodia', {radio: 9}); const r = rnd(31);
    K.rb(14, .5, 10, '#e9dccb', 0, -.25, 0, {rad: .08});
    for (let i = 0; i < 28; i++) { const x = -7 + i * .5, z = 1.4 + Math.sin(i * .35) * .8; K.bx(.56, .05, .7, K.mat('#5fb6e8', {r: .2}), x, .01, z, {cast: false, ry: -Math.cos(i * .35) * .3}) }
    for (const z of [-3.6, -1.2, 3.4]) K.bx(14, .03, .3, '#6d717c', 0, .015, z, {cast: false}); for (const x of [-4.8, -1.6, 1.6, 4.8]) K.bx(.3, .03, 10, '#6d717c', x, .016, 0, {cast: false});
    for (const x of [-6.3, -3.2, 0, 3.2, 6.3]) for (const z of [-2.4, 4.3]) { if (x === 0 && z === -2.4) continue; const n = 2 + (r() * 2 | 0);
      for (let k = 0; k < n; k++) { const h = .3 + r() * 1.1; K.rb(.7, h, .7, ['#ffb38a', '#8cc8f0', '#9bdca0', '#f59e8a', '#c8a8f0'][(r() * 5) | 0], x - .6 + k * .8, h / 2, z + (r() - .5) * .4, {rad: .05}) } }
    for (let i = 0; i < 12; i++) K.sp(.2, '#4fb37a', -6.5 + i * 1.15, .25, 2.9 + (i % 2) * .2);
    const cap = K.grupo(0, 0, -2.4); K.rb(1.6, .35, .9, '#f3e6cf', 0, .175, 0, {parent: cap}); K.cy(.32, .35, '#f3e6cf', 0, .5, 0, {parent: cap, seg: 24}); K.sp(.32, '#f6ead6', 0, .68, 0, {parent: cap, s: [1, 1.1, 1]}); K.cy(.03, .3, '#f3e6cf', 0, 1.1, 0, {parent: cap}); cap.scale.setScalar(1.6);
    const pins = [], pos = [[-5.5, -.4], [-3.3, .3], [-2.2, -3.0], [-.8, -.6], [.9, .4], [2.3, -3.0], [3.4, -.3], [5.6, .5], [-6.2, 3.6], [-2.4, 3.8], [1.1, 3.6], [4.0, 4.1], [6.2, -2.8], [-.4, 5.0]];
    pos.forEach(([x, z], i) => { const g = K.grupo(x, 0, z); const c = i === 4 ? P.manteca : [P.rojo, P.azul, P.lila, P.naranja][i % 4]; K.co(.14, .45, c, 0, .22, 0, {parent: g, rx: Math.PI}); K.sp(.22, c, 0, .55, 0, {parent: g}); K.rb(.22, .13, .12, i === 4 ? TURQUESA : '#fff', 0, .56, .19, {parent: g, rad: .03}); g.scale.setScalar(i === 4 ? 2.6 : 1.9); pins.push(g) });
    let pp = pop(pins, pins.map((_, i) => dur * .12 + i * dur * .05), .5); const esc = pins.map(g => g.scale.x); const pp0 = pp; pp = t => { pp0(t); pins.forEach((g, i) => g.scale.multiplyScalar(esc[i])) };
    return {dur, camara: junto(pp, viaje(M, p, [0, 14, 9], [-2.4, 7.5, 11.5], [0, 0, .2], [.2, .3, 1.0], {foco: [0, .5, .5]}))} },
  // el camión maneja por la ciudad (la cámara lo acompaña)
  async e2a_camion_maneja(M, p) { const dur = D(p); const K = kit(M); await calle(M, {autos: false}); luz(M, 'manana', {radio: 22});
    const ft = camionEP2(K, {x: -8, z: 9.6, vapor: false}); const x0 = -9, v = 2.6; M.cam.fov = 30; M.cam.updateProjectionMatrix();
    return {dur, camara(t) { const x = x0 + v * t; ft.g.position.x = x; ft.g.position.y = .015 * Math.sin(t * 2.5); const u = t / dur; M.foco.set(x + 1, 1.6, 9.6); M.cam.position.set(x + lerp(6.5, 3.5, u), lerp(2.0, 2.4, u), lerp(17.5, 16.5, u)); M.cam.lookAt(x + .6, 1.6, 9.6) }} },
  // órbita del parque (p.clima, p.gente)
  async e2a_parque_orbita(M, p) { await parqueEP2(M, {clima: p.clima || 'atardecer'});
    if (p.gente) await Promise.all([tu(M, {x: -1.0, y: .8, z: .1, ry: 0, look: 'foodtruck', tramos: [[0, 'interact-right']]}), gente(M, puntosFila(4))]);
    return {dur: D(p), camara: orbita(M, p, [0, 0, 1], 17, 6.5, .32, -.3, [-.3, 1.8, .5], {y1: 4.6, r1: 15})} },
});

// ---------------------------------------------------------- 2 · LEVEL 1 · THE SETUP
// lote de camiones usados, febrero gris. p.v = 'orbita' (para la tarjeta de nivel)
async function lote(M) { const K = kit(M);
  K.bx(80, .2, 60, '#a7a29a', 0, -.1, 0, {cast: false}); K.bx(40, .03, 22, '#6a6e78', 0, .015, -2, {cast: false}); for (let i = -4; i <= 4; i++) K.bx(.1, .01, 4.5, '#e9e4d8', i * 3.4 - 1.7, .04, 3.4, {cast: false});
  const cols = [['#d9cfbf', -7.2, -.4, .12], ['#b9c6cf', 7.4, -.6, -.15], ['#c9b8a6', -3.8, -7.4, .08], ['#e3d5c0', 4.4, -7.8, -.06]];
  for (const [c, x, z, ry] of cols) { const t = camionEP2(K, {x, z, ry, wrap: false, color: c, abierta: false, vapor: false}); K.panel(.5, .3, K.tex(200, 120, (cc, w, h) => { rrect(cc, 0, 0, w, h, 14, P.manteca); txt(cc, '$', w / 2, h / 2 + 4, 90, P.rojo) }, 'cartelSale'), 3.32, 1.9, .0, {parent: t.cabina.parent ? t.g : t.g, ry: Math.PI / 2, ei: .4}).position.set(3.62, 2.35, 0) }
  const ft = camionEP2(K, {x: 0, z: 0, wrap: false, abierta: false, vapor: false});
  etiquetaPrecio(K, '$45,000', 2.6, 2.0, 2.0, {ry: -.2, w: 1.25, base: 0, fondo: P.verde, col: '#fff'});
  PR.banderines(K, {desde: [-12, 4, 5.5], hasta: [12, 4, 5.5], n: 34, caida: .5, colores: [P.rojo, '#ffffff', P.azul]}); for (const x of [-12, 12]) K.cy(.06, 4.2, P.grisOsc, x, 2.1, 5.5);
  const ps = []; for (let i = -5; i <= 5; i++) ps.push(M.put('fence', {x: i * 2.4, z: -12, h: 1.2})); ps.push(M.put('building_d', {x: -14, z: -22, h: 9, tint: '#c9c4bb'}), M.put('building_f', {x: 10, z: -24, h: 12, tint: '#c4ccd6'}), M.put('tree_dark', {x: 15, z: -6, h: 5}));
  await Promise.all(ps); luz(M, 'invierno', {radio: 18}); return {K, ft} }

Object.assign(TOMAS, {
  async e2a_lote(M, p) { const dur = D(p); await lote(M);
    if (p.v === 'orbita') return {dur, camara: orbita(M, p, [0, 0, -1], 18, 7, .5, -.2, [0, 1.6, -1], {y1: 5.2, r1: 15.5})};
    const tl = dur * .6; await tu(M, {x: 6, y: 0, z: 6, ry: -2.2, look: 'casa', tramos: [[0, 'walk'], [tl, 'idle'], [tl + .5, 'emote-yes']], upd: (t, o) => { const u = u01(t, 0, tl); o.position.x = lerp(6.2, 1.4, u); o.position.z = lerp(6.4, 3.0, u); o.rotation.y = lerp(-2.25, -2.75, u01(t, tl - .3, tl + .3)) }});
    return {dur, camara: viaje(M, p, [9.5, 2.4, 13], [6.2, 2.0, 9.6], [2.5, 1.2, 2.5], [.6, 1.4, 1.5], {foco: [1.4, 1.2, 3]})} },
  // paneo por la cocina vieja del camión: plancha, freidora, heladera y la campana
  async e2a_interior_pan(M, p) { const dur = D(p); cocinaCamionEP2(M, {sistema: 'viejo'}); M.cam.fov = 32; M.cam.updateProjectionMatrix();
    return {dur, camara(t) { const u = suave(cl(t / dur)); const x = lerp(-1.5, 1.3, u); M.cam.position.set(x, 1.55, 1.55); M.cam.lookAt(x - .1, lerp(1.0, 1.55, u01(t, dur * .55, dur)), -.8); M.foco.set(x, 1.1, -.8) }} },
  // el cheque de $45,000: la firma se escribe
  async e2a_cheque(M, p) { const dur = D(p); const K = estudio(M, {fondo: '#dbe7f3', mesa: P.madera});
    const g = K.grupo(0, .752, 0, {ry: .1}); K.panel(.62, .27, K.tex(620, 270, (c, w, h) => { c.fillStyle = '#e9f5ee'; c.fillRect(0, 0, w, h); c.strokeStyle = P.verdeOsc; c.lineWidth = 6; c.strokeRect(6, 6, w - 12, h - 12);
      c.fillStyle = '#b9c9bf'; c.fillRect(30, 40, 200, 12); c.fillRect(30, 110, 320, 6); c.fillRect(380, 225, 210, 4); rrect(c, 400, 92, 190, 56, 8, '#fff'); txt(c, '$45,000', 495, 121, 40, P.tinta); icono(c, 'dolar', 560, 46, 50) }, 'cheque45'), 0, 0, 0, {parent: g, rx: -Math.PI / 2, ei: .2});
    const firma = K.panel(.2, .06, K.tex(200, 60, (c, w, h) => { c.strokeStyle = P.azulOsc; c.lineWidth = 4; c.beginPath(); c.moveTo(6, 40); c.bezierCurveTo(30, 0, 50, 60, 80, 30); c.bezierCurveTo(100, 10, 120, 50, 150, 25); c.lineTo(194, 30); c.stroke() }, 'firma'), .18, .002, .075, {parent: g, rx: -Math.PI / 2, alpha: true, ei: .2});
    const tapa = K.grupo(.28, .003, .075, {parent: g}); K.panel(.21, .07, K.tex(8, 8, c => { c.fillStyle = '#e9f5ee'; c.fillRect(0, 0, 8, 8) }, 'tapaCheque'), -.105, 0, 0, {parent: tapa, rx: -Math.PI / 2, ei: .2});
    const bol = K.grupo(0, 0, 0, {parent: g}); K.cy(.008, .14, P.azulOsc, 0, .07, 0, {parent: bol, rz: -.5}); K.co(.008, .02, P.tinta, -.035, .005, 0, {parent: bol, rz: -.5 + Math.PI});
    const cam = viaje(M, p, [.15, 1.35, .7], [.1, 1.2, .5], [.05, .75, .02], [.12, .75, .05], {foco: [.1, .76, .05]});
    return {dur, camara(t) { const u = u01(t, dur * .15, dur * .75); tapa.scale.x = Math.max(.001, 1 - u); bol.position.set(lerp(.08, .28, u), .01 + .01 * Math.sin(t * 9), .075 + .01 * Math.sin(t * 7)); cam(t) }} },
  // permisos: p.v = 'estado' (permiso de Texas, sello con estrella, $876, tipo III) | 'insp' (planilla de inspección que se tilda, $500)
  async e2a_permiso(M, p) { const dur = D(p), insp = p.v === 'insp'; const K = estudio(M, {fondo: insp ? '#e9eefa' : '#e4f2e8', mesa: P.maderaClara});
    if (!insp) { K.panel(.3, .39, K.tex(400, 520, (c, w, h) => { c.fillStyle = '#fffdf6'; c.fillRect(0, 0, w, h); c.strokeStyle = P.azulOsc; c.lineWidth = 14; c.strokeRect(14, 14, w - 28, h - 28); dibEstrella(c, w / 2, 120, 70, P.azulOsc);
        c.fillStyle = '#ccd3dc'; for (let i = 0; i < 5; i++) c.fillRect(60, 220 + i * 34, 280 - (i % 2) * 60, 12); txt(c, '$876', w / 2, 440, 60, P.tinta) }, 'permisoTX'), -.05, .752, 0, {rx: -Math.PI / 2, ei: .15});
      const marca = K.panel(.12, .12, K.tex(128, 128, (c, w) => { c.strokeStyle = 'rgba(232,80,95,.9)'; c.lineWidth = 8; c.beginPath(); c.arc(w / 2, w / 2, 54, 0, 7); c.stroke(); dibEstrella(c, w / 2, w / 2, 36, 'rgba(232,80,95,.9)') }, 'selloTX'), .05, .754, .08, {rx: -Math.PI / 2, ei: .3, alpha: true}); marca.visible = false;
      const sello = K.grupo(.05, 1.2, .08); K.rb(.13, .05, .13, P.rojo, 0, 0, 0, {parent: sello, rad: .01}); K.cy(.03, .12, P.maderaOsc, 0, .08, 0, {parent: sello}); K.sp(.05, P.maderaOsc, 0, .17, 0, {parent: sello});
      const th = dur * .5; K.tick(t => { const d = u01(t, th - .35, th), up = u01(t, th + .15, th + .6); sello.position.y = .78 + (1 - d * d) * .4 + up * .35; marca.visible = t >= th });
      return {dur, camara: viaje(M, p, [.12, 1.5, .78], [.06, 1.3, .55], [0, .75, 0], [0, .76, .02], {foco: [0, .76, 0]})} }
    const tabla = K.grupo(0, .752, 0, {ry: -.12}); K.rb(.34, .012, .46, P.madera, 0, .006, 0, {parent: tabla, rad: .01}); K.rb(.12, .03, .04, P.acero, 0, .02, -.21, {parent: tabla, m: .7});
    K.panel(.3, .4, K.tex(400, 520, (c, w, h) => { c.fillStyle = '#fffdf6'; c.fillRect(0, 0, w, h); c.fillStyle = P.azulOsc; c.fillRect(0, 0, w, 60); icono(c, 'documento', 40, 30, 44);
      for (let i = 0; i < 6; i++) { c.strokeStyle = '#9aa3b2'; c.lineWidth = 4; c.strokeRect(40, 100 + i * 50, 30, 30); c.fillStyle = '#ccd3dc'; c.fillRect(90, 110 + i * 50, 200 - (i % 3) * 40, 12) } txt(c, '$500', w / 2, 460, 60, P.tinta) }, 'planillaInsp'), 0, .013, .01, {parent: tabla, rx: -Math.PI / 2, ei: .15});
    const tick = K.tex(64, 64, (c, w) => icono(c, 'check', w / 2, w / 2, 56), 'tickV'); const ts = [];
    for (let i = 0; i < 6; i++) { const m = K.panel(.03, .03, tick, -.105, .015, -.2 + (100 + i * 50 + 15) / 520 * .4 + .0, {parent: tabla, rx: -Math.PI / 2, alpha: true, ei: .4}); ts.push(m) }
    const pp = pop(ts, ts.map((_, i) => dur * (.12 + i * .1)), .3);
    return {dur, camara: junto(pp, viaje(M, p, [-.08, 1.45, .72], [-.04, 1.28, .52], [0, .75, 0], [0, .76, .02], {foco: [0, .76, 0]}))} },
  // los tanques de propano en la cola del camión
  async e2a_propano(M, p) { await parqueEP2(M, {clima: 'manana'});
    return {dur: D(p), camara: viaje(M, p, [-6.7, 1.75, 4.9], [-6.0, 1.55, 4.0], [-3.3, .95, .45], [-3.35, 1.0, .45], {foco: [-3.4, 1.0, .45]})} },
  // llega la inspectora de bomberos (el camión de bomberos estacionado)
  async e2a_bomberos(M, p) { const dur = D(p); await parqueEP2(M, {clima: 'manana'}); await M.put('firetruck', {x: 8.6, z: 5.6, h: 2.6, ry: -Math.PI / 2});
    const tl = dur * .75;
    const [ins] = await Promise.all([inspectora(M, {x: 6, y: 0, z: 4.2, ry: -Math.PI / 2, tramos: [[0, 'walk'], [tl, 'idle']], upd: (t, o) => { o.position.x = lerp(6.2, 1.6, u01(t, 0, tl)) }}),
      tu(M, {x: -1.0, y: .8, z: .1, ry: .4, look: 'foodtruck', tramos: [[0, 'idle'], [dur * .5, 'emote-yes']]})]);
    enMano(M, ins, g => { const k = kit(M); k.rb(.12, .16, .01, P.madera, 0, 0, .04, {parent: g, rad: .005}) }, {lado: 'left'});
    return {dur, camara: viaje(M, p, [4.8, 1.7, 11.5], [3.4, 1.65, 10.2], [2.4, 1.3, 3], [1.8, 1.3, 3], {foco: [2.5, 1.2, 3.8]})} },
  // la inspectora adentro, linterna a la campana; TÚ atrás, preocupada
  async e2a_insp_adentro(M, p) { const dur = D(p); const {K} = cocinaCamionEP2(M, {sistema: 'viejo'});
    const [ins, yo] = await Promise.all([inspectora(M, {x: -.75, y: 0, z: -.02, ry: Math.PI + .25, tramos: [[0, 'holding-right']]}), tu(M, {x: 1.95, y: 0, z: -.15, ry: -1.85, look: 'foodtruck', tramos: [[0, 'idle']]})]);
    caraDibujada(M, yo, 'shock'); linterna(M, ins, dur);
    return {dur, camara: viaje(M, p, [2.4, 2.1, 3.9], [2.0, 2.0, 3.5], [.2, 1.15, -.4], [.1, 1.2, -.45], {foco: [-.6, 1.4, -.3]})} },
  // la luz de la linterna recorre la campana: picos viejos y grasa
  async e2a_linterna(M, p) { const dur = D(p); cocinaCamionEP2(M, {sistema: 'viejo'});
    linterna(M, null, dur, true);
    return {dur, camara: viaje(M, p, [.75, 1.3, .55], [.5, 1.32, .35], [-1.1, 1.85, -.8], [-1.0, 1.86, -.8], {foco: [-1.0, 1.85, -.75], fov: 34})} },
  // la inspectora habla (de frente)
  async e2a_insp_habla(M, p) { const dur = D(p); cocinaCamionEP2(M, {sistema: 'viejo'}); const g = dur / 3;
    const ins = await inspectora(M, {x: -.5, y: 0, z: .05, ry: .3, tramos: [[0, 'interact-right'], [g, 'idle'], [g * 1.6, 'interact-left'], [g * 2.5, 'emote-no']]});
    return {dur, camara: viaje(M, p, [-.1, 1.5, 2.65], [-.2, 1.48, 2.35], [-.5, .92, .05], [-.5, .94, .05], {foco: [-.5, 1.35, .05]})} },
  // la freidora sin sistema que la cubra: una X roja aparece arriba
  async e2a_freidora_x(M, p) { const dur = D(p); const {K} = cocinaCamionEP2(M, {sistema: 'viejo'});
    const x = K.grupo(.2, 1.42, -.6); K.panel(.34, .34, K.tex(256, 256, (c, w) => { c.beginPath(); c.arc(w / 2, w / 2, w * .46, 0, 7); c.fillStyle = P.rojo; c.fill(); c.strokeStyle = '#fff'; c.lineWidth = 30; c.lineCap = 'round'; c.beginPath(); c.moveTo(80, 80); c.lineTo(176, 176); c.moveTo(176, 80); c.lineTo(80, 176); c.stroke() }, 'xRoja'), 0, 0, 0, {parent: x, ei: .5, alpha: true});
    const pp = pop([x], [dur * .3], .45);
    return {dur, camara: junto(pp, viaje(M, p, [.95, 1.55, 1.15], [.75, 1.5, .9], [.2, 1.1, -.75], [.2, 1.15, -.75], {foco: [.2, 1.1, -.8]}))} },
  // el formulario y el sello FAIL
  async e2a_sello_fail(M, p) { const dur = D(p); const K = estudio(M, {fondo: '#f3e3e1', mesa: P.acero});
    const tabla = K.grupo(0, .752, 0, {ry: .1}); K.rb(.34, .012, .46, P.madera, 0, .006, 0, {parent: tabla, rad: .01}); K.rb(.12, .03, .04, P.acero, 0, .02, -.21, {parent: tabla, m: .7});
    K.panel(.3, .4, K.tex(400, 520, (c, w, h) => { c.fillStyle = '#fffdf6'; c.fillRect(0, 0, w, h); c.fillStyle = P.rojo; c.fillRect(0, 0, w, 60); dibLlama(c, 40, 30, 40, '#fff');
      for (let i = 0; i < 6; i++) { c.strokeStyle = '#9aa3b2'; c.lineWidth = 4; c.strokeRect(40, 100 + i * 50, 30, 30); c.fillStyle = '#ccd3dc'; c.fillRect(90, 110 + i * 50, 200 - (i % 3) * 40, 12) } }, 'planillaFuego'), 0, .013, .01, {parent: tabla, rx: -Math.PI / 2, ei: .15});
    const marca = K.panel(.26, .13, K.tex(512, 256, (c, w, h) => { c.save(); c.translate(w / 2, h / 2); c.rotate(-.15); c.strokeStyle = 'rgba(228,81,63,.92)'; c.lineWidth = 16; c.strokeRect(-220, -90, 440, 180); txt(c, 'FAIL', 0, 8, 150, 'rgba(228,81,63,.92)'); c.restore() }, 'fail'), 0, .016, .03, {parent: tabla, rx: -Math.PI / 2, alpha: true, ei: .35}); marca.visible = false;
    const sello = K.grupo(0, 1.2, .03, {parent: tabla}); K.rb(.28, .06, .15, P.rojo, 0, 0, 0, {parent: sello, rad: .01}); K.cy(.035, .14, P.maderaOsc, 0, .1, 0, {parent: sello}); K.sp(.06, P.maderaOsc, 0, .2, 0, {parent: sello});
    const th = Math.min(.55, dur * .35);
    K.tick(t => { const d = u01(t, th - .25, th), up = u01(t, th + .15, th + .6); sello.position.y = .045 + (1 - d * d) * .4 + up * .35; marca.visible = t >= th });
    return {dur, camara: viaje(M, p, [.1, 1.45, .75], [.06, 1.32, .58], [0, .75, 0], [0, .76, .02], {foco: [0, .76, 0]})} },
  // el sistema nuevo cae en su lugar: tanque rojo, caño y picos
  async e2a_sistema_nuevo(M, p) { const dur = D(p); const {piezas} = cocinaCamionEP2(M, {sistema: 'nuevo'});
    const cae = caida(piezas, {t0: dur * .05, en: dur * .5, alto: .7, dur: .75});
    return {dur, camara: junto(cae, orbita(M, p, [-1.0, 1.5, -.7], 2.7, 1.75, .55, -.05, [-1.0, 1.55, -.75]))} },
  // primer plano: TÚ en shock (la segunda inspección)
  async e2a_tu_shock(M, p) { const dur = D(p); cocinaCamionEP2(M, {sistema: 'nuevo'});
    const yo = await tu(M, {x: .55, y: 0, z: .15, ry: .25, look: 'foodtruck', tramos: [[0, 'idle'], [dur * .3, 'emote-no']]}); caraDibujada(M, yo, 'shock');
    return {dur, camara: viaje(M, p, [1.0, 1.55, 2.65], [.9, 1.52, 2.4], [.55, .98, .15], [.55, 1.0, .15], {foco: [.55, 1.35, .15]})} },
  // nueve días cerrado: persiana baja con el cartel CLOSED, viento, la tarde cae
  async e2a_cerrado(M, p) { const dur = D(p); const {K} = await parqueEP2(M, {clima: 'atardecer', camion: {abierta: false}}); hojas(M, {centro: [0, 1.1, 3.5]});
    const c = K.grupo(-1.0, 1.95, 1.17); K.cy(.006, .3, P.tinta, -.2, .2, 0, {parent: c, rz: -.6, cast: false}); K.cy(.006, .3, P.tinta, .2, .2, 0, {parent: c, rz: .6, cast: false}); K.panel(.62, .31, texCartel(K, 'CLOSED', P.rojo), 0, 0, .01, {parent: c, ei: .3});
    const e0 = M.R.toneMappingExposure, orb = orbita(M, p, [-.6, 0, .8], 9, 2.4, .45, .1, [-.8, 1.6, .9]);
    return {dur, camara(t) { c.rotation.z = .05 * Math.sin(t * 1.8); M.R.toneMappingExposure = e0 * lerp(1, .78, u01(t, 0, dur)); orb(t) }} },
  // papeles: carnet de manipulador, permisos e inspecciones ($2,000)
  async e2a_papeles(M, p) { const dur = D(p); const K = estudio(M, {fondo: '#e4ecf7'});
    const hojas_ = [['documento', P.azulOsc, -.22, -.05, .15], ['persona', P.verde, .02, .06, -.1], ['check', P.rojo, .24, -.04, .2]].map(([ic, col, x, z, ry], i) => { const g = K.grupo(x, .752 + i * .002, z, {ry});
      K.panel(.22, .29, K.tex(300, 400, (c, w, h) => { c.fillStyle = '#fffdf6'; c.fillRect(0, 0, w, h); c.fillStyle = col; c.fillRect(0, 0, w, 64); icono(c, ic, 40, 32, 46); c.fillStyle = '#ccd3dc'; for (let k = 0; k < 6; k++) c.fillRect(30, 100 + k * 36, 200 - (k % 2) * 50, 10);
        if (i === 0) dibEstrella(c, w - 60, h - 70, 36, P.azulOsc) }, 'papel' + ic), 0, 0, 0, {parent: g, rx: -Math.PI / 2, ei: .2}); return g });
    const pp = pop(hojas_, [.05, .25, .45].map(f => f * dur), .45); etiquetaPrecio(K, '$2,000', .0, .99, -.12, {w: .4, base: .75, fondo: P.manteca});
    return {dur, camara: junto(pp, viaje(M, p, [.05, 1.95, .95], [.02, 1.8, .8], [0, .76, -.18], [0, .78, -.2], {foco: [0, .76, 0]}))} },
  // el posnet cae en el mostrador de la ventanilla
  async e2a_posnet(M, p) { const dur = D(p); const {K, ft} = await parqueEP2(M, {clima: 'manana'}); const m = ft.mostrador;
    const pos = PR.posnet(K, {x: m.x + .45, y: m.y + .02, z: m.z + .02, ry: .3}); pos.scale.setScalar(1.4); const cae = caida([pos], {t0: dur * .2, alto: .6, dur: .75});
    const yo = await tu(M, {...ft.adentro, ry: .15, look: 'foodtruck', tramos: [[0, 'idle'], [dur * .5, 'emote-yes']]}); caraDibujada(M, yo, 'feliz');
    return {dur, camara: junto(cae, viaje(M, p, [.9, 1.75, 3.6], [.5, 1.7, 3.1], [-.55, 1.4, 1.2], [-.6, 1.42, 1.2], {foco: [m.x + .45, m.y, m.z]}))} },
  // primera carga de mercadería: cajas que caen dentro del camión; TÚ carga una
  async e2a_inventario(M, p) { const dur = D(p); const {K} = cocinaCamionEP2(M, {sistema: 'nuevo'}); const r = rnd(8), cajas = [];
    // QA v2 (toma 41): TÚ a la izquierda-centro mirando a cámara (el recibo del HUD queda arriba a la derecha y no le tapa la cara) y las cajas a su derecha, a ≥ .8 de los brazos
    for (const [x, z] of [[1.5, .2], [2.0, .15], [1.15, .8], [1.65, .75], [2.15, .8]]) { let y = 0; for (let n = 0; n < 2; n++) { const h = .3 + r() * .08; cajas.push(PR.cajaCarton(K, {x: x + (r() - .5) * .05, y, z, w: .46, h, d: .4, ry: (r() - .5) * .3, icono: ['caja', 'jugo', 'manzana'][(n + cajas.length) % 3]})); y += h + .005 } }
    cajas.sort((a, b) => a.position.y - b.position.y); const cae = caida(cajas, {t0: dur * .05, en: dur * .5, alto: .7, dur: .75});
    const yo = await tu(M, {x: .7, y: 0, z: -.1, ry: -.49, look: 'foodtruck', tramos: [[0, 'holding-both']]}); caraDibujada(M, yo, 'feliz');
    enMano(M, yo, g => PR.cajaCarton(K, {parent: g, w: .28, h: .2, d: .2, x: .25, y: -.12, z: .12, icono: 'caja'}), {lado: 'right', x: .02, y: 0, z: .05});
    return {dur, camara: junto(cae, viaje(M, p, [-1.6, 2.2, 4.4], [-1.2, 2.1, 4.0], [1.25, .95, .25], [1.3, .95, .25], {foco: [.8, 1, 0]}))} },
  // la puerta del commissary, cerrada, de noche, con un signo de pregunta
  async e2a_commissary_puerta(M, p) { const dur = D(p); const {K, Dg} = await galponEP2(M, {cerrado: true}); signoPregunta(K, -2, 3.7, Dg / 2 + .12, .9);
    return {dur, camara: viaje(M, p, [4.5, 1.6, 16], [1.5, 1.8, 11.5], [-1.5, 2.3, 4.5], [-2, 2.4, 4.5], {foco: [-2, 2, 4.6]})} },
  // el camión terminado, TÚ adelante con cara de asombro (órbita)
  async e2a_total(M, p) { await parqueEP2(M, {clima: 'manana'});
    const yo = await tu(M, {x: -1.4, y: 0, z: 2.5, ry: .35, look: 'foodtruck', tramos: [[0, 'idle']]}); caraDibujada(M, yo, 'wow');
    return {dur: D(p), camara: orbita(M, p, [-.6, 0, 1.2], 9.2, 2.5, .55, -.15, [-.4, 1.6, .9], {r1: 8.2, y1: 2.2})} },
  // el camión solo, encuadrado a la izquierda (deja lugar para las barras)
  async e2a_camion_solo(M, p) { await parqueEP2(M, {clima: 'manana'});
    return {dur: D(p), camara: viaje(M, p, [7.5, 2.4, 11.5], [6.2, 2.2, 10.6], [4.0, 1.8, .5], [3.6, 1.75, .5], {foco: [0, 1.5, 1]})} },
  // la ventanilla abierta y nadie: TÚ esperando, el viento
  async e2a_ventanilla_vacia(M, p) { const dur = D(p); const {ft} = await parqueEP2(M, {clima: 'manana'}); hojas(M, {centro: [0, 1.0, 3.2], n: 18});
    await tu(M, {...ft.adentro, ry: 0, look: 'foodtruck', tramos: [[0, 'idle'], [dur * .5, 'emote-no']]});
    return {dur, camara: viaje(M, p, [-.4, 1.85, 5.6], [-.85, 1.8, 4.6], [-1.0, 1.6, 1.0], [-1.0, 1.62, 1.0], {foco: [-1.0, 1.8, .4]})} },
  // entrevista a ROSA en la mesa de picnic. p.cam = 'rosa': más cerca de ella (por encima del hombro, abierto)
  async e2a_rosa_mesa(M, p) { const dur = D(p); const {K} = await parqueEP2(M, {clima: 'manana'}); const [mx, mz] = [3.8, 7.8];
    const [yo, ro] = await Promise.all([tu(M, {x: mx, y: ySent(.48), z: mz - .65, ry: 0, look: 'casa', tramos: [[0, 'sit']]}), rosa(M, {x: mx, y: ySent(.48), z: mz + .65, ry: Math.PI, tramos: [[0, 'sit']]})]);
    caraDibujada(M, ro, 'feliz'); PR.papel(K, {x: mx - .1, y: .752, z: mz - .2, ry: .3});
    if (p.cam === 'rosa') return {dur, camara: viaje(M, p, [mx - 2.3, 1.85, mz - 2.5], [mx - 2.0, 1.78, mz - 2.15], [mx + .05, .95, mz + .6], [mx + .05, .98, mz + .62], {foco: [mx, 1.15, mz + .65]})};
    return {dur, camara: viaje(M, p, [mx + 4.0, 2.0, mz + 1.6], [mx + 3.2, 1.85, mz + 1.2], [mx, .95, mz], [mx, .98, mz], {foco: [mx, 1, mz]})} },
  // ROSA habla junto al camión. p.cam = 'ac': contrapicado, ella y el aire acondicionado del techo
  async e2a_rosa_habla(M, p) { const dur = D(p); await parqueEP2(M, {clima: 'manana'}); const g = dur / 3;
    const ro = await rosa(M, {x: -.9, y: 0, z: 2.9, ry: .3, tramos: p.cam === 'ac' ? [[0, 'interact-right'], [g * 1.5, 'emote-yes']] : [[0, 'interact-right'], [g, 'idle'], [g * 1.7, 'interact-left'], [g * 2.5, 'emote-yes']]}); caraDibujada(M, ro, 'feliz');
    if (p.cam === 'ac') return {dur, camara: viaje(M, p, [-3.6, 3.7, 7.0], [-3.1, 3.55, 6.4], [-.1, 2.3, .8], [0, 2.4, .7], {foco: [-.9, 1.4, 2.9]})};
    return {dur, camara: viaje(M, p, [-.35, 1.5, 6.0], [-.5, 1.48, 5.5], [-.9, 1.0, 2.9], [-.9, 1.02, 2.9], {foco: [-.9, 1.35, 2.9]})} },
  // el trato: TÚ y ROSA frente a frente, asienten
  async e2a_trato(M, p) { const dur = D(p); await parqueEP2(M, {clima: 'manana'});
    const [yo, ro] = await Promise.all([tu(M, {x: -2.3, y: 0, z: 2.9, ry: Math.PI / 2 - .25, look: 'foodtruck', tramos: [[0, 'emote-yes'], [dur * .5, 'interact-right']]}), rosa(M, {x: -1.1, y: 0, z: 2.9, ry: -Math.PI / 2 + .25, tramos: [[0, 'idle'], [dur * .3, 'emote-yes'], [dur * .55, 'interact-right']]})]);
    caraDibujada(M, yo, 'feliz'); caraDibujada(M, ro, 'feliz');
    return {dur, camara: viaje(M, p, [-1.6, 1.6, 7.4], [-1.7, 1.55, 6.7], [-1.7, .85, 2.9], [-1.7, .88, 2.9], {foco: [-1.7, 1.3, 2.9]})} },
});
// linterna en la mano de la inspectora: cono de luz que recorre la campana despacio
function linterna(M, ins, dur, cerca = false) { const K = kit(M), {THREE} = M;
  if (ins) enMano(M, ins, g => { K.cy(.022, .09, P.negro, 0, .02, .04, {parent: g, rx: Math.PI / 2}); K.sp(.02, '#fff6c8', 0, .02, .09, {parent: g, e: '#fff6c8', ei: 2}) });
  const sp = new THREE.SpotLight('#fff2c4', 40, 5, .22, .4, 1.2); sp.position.set(-.55, 1.35, -.15); M.S.add(sp, sp.target);
  const haz = new THREE.Mesh(new THREE.ConeGeometry(.16, 1, 20, 1, true), new THREE.MeshBasicMaterial({color: '#fff3c8', transparent: true, opacity: .13, depthWrite: false, side: THREE.DoubleSide})); M.S.add(haz);
  const a = new THREE.Vector3(), b = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0);
  K.tick(t => { const u = .5 - .5 * Math.cos(Math.min(1, t / dur) * Math.PI); sp.target.position.set(lerp(-1.6, -.2, u), 1.86, -.75); sp.target.updateMatrixWorld();
    a.copy(sp.position); b.copy(sp.target.position); const d = b.clone().sub(a), L = d.length(); haz.scale.set(1, L, 1); haz.position.copy(a).addScaledVector(d, .5); haz.quaternion.setFromUnitVectors(up, d.normalize().negate()) }) }

// ---------------------------------------------------------- 3 · LEVEL 2 · OPENING MONTH
// factura de papel: encabezado de color + ícono + renglones
function texFactura(K, ic, col) { return K.tex(300, 400, (c, w, h) => { c.fillStyle = '#fffdf6'; c.fillRect(0, 0, w, h); c.fillStyle = col; c.fillRect(0, 0, w, 80); icono(c, ic, 50, 40, 56);
  txt(c, '$', w - 46, 42, 60, '#fff'); c.fillStyle = '#ccd3dc'; for (let k = 0; k < 5; k++) c.fillRect(30, 120 + k * 40, 210 - (k % 2) * 60, 12); rrect(c, 150, 330, 120, 44, 10, col) }, 'factura' + ic) }
const FACTURAS = [['casa', P.azulOsc], ['persona', P.coral], ['rayo', '#e0a020'], ['check', P.verde], ['llave', P.grisOsc], ['telefono', P.lila]];
// bandeja de cartón con dos tacos (para el mostrador)
async function bandeja(M, K, x, y, z, ry = 0) { const g = K.grupo(x, y, z, {ry}); K.rb(.34, .05, .2, '#e8d2a8', 0, .025, 0, {parent: g, rad: .01}); K.rb(.3, .02, .16, '#f6ead0', 0, .05, 0, {parent: g});
  await Promise.all([M.put('taco', {x: x - .07, y: y + .05, z, h: .1, ry: ry + .2}), M.put('taco', {x: x + .08, y: y + .05, z, h: .1, ry: ry - .2})]); return g }

Object.assign(TOMAS, {
  // calendario de pared. Por defecto: marzo se tacha entero y se da vuelta hacia arriba; abajo aparece abril con el 1 marcado.
  // p.mes = 'abril_fin': abril se tacha entero
  async e2a_calendario(M, p) { const dur = D(p); const K = estudio(M, {fondo: '#fbe7d4'}); const fin = p.mes === 'abril_fin';
    PR.planta(K, {x: -1.25, y: .75, z: -.5, tipo: 'alta', h: .5, maceta: P.coral}); PR.taza(K, {x: .9, y: .75, z: -.3, color: P.manteca});
    const abr = calendarioMes(K, {y: 1.75, z: -1.5, mes: '4', ico: 'sol', color: P.coral, marcado: fin ? 0 : 1}); K.cy(.03, .04, P.rojo, 0, 2.47, -1.5, {rx: Math.PI / 2});
    let anim = t => abr.tachar(u01(t, dur * .05, dur * .8));
    if (!fin) { abr.tachar(0); const piv = K.grupo(0, 1.75 + .69, -1.46); const mar = calendarioMes(K, {mes: '3', ico: 'lluvia', color: P.verde}); piv.add(mar); mar.position.set(0, -.69, 0);
      anim = t => { mar.tachar(u01(t, dur * .02, dur * .4)); piv.rotation.x = -2.9 * ease(u01(t, dur * .45, dur * .45 + .75)); piv.visible = piv.rotation.x > -2.2 } }
    return {dur, camara: junto(anim, viaje(M, p, [.15, 1.8, 2.7], [.05, 1.78, 2.25], [0, 1.72, -1.5], [0, 1.74, -1.5], {foco: [0, 1.75, -1.5]}))} },
  // abre la persiana: TÚ adentro, el menú se enciende (mañana de abril)
  async e2a_ventanilla_sube(M, p) { const dur = D(p); const {ft} = await parqueEP2(M, {clima: 'manana', camion: {abierta: false}});
    const yo = await tu(M, {...ft.adentro, ry: 0, look: 'foodtruck', tramos: [[0, 'idle'], [dur * .55, 'emote-yes']]}); caraDibujada(M, yo, 'feliz');
    const anim = t => { ft.persiana.abrir(ease(u01(t, dur * .1, dur * .1 + 1.1))); ft.menu.encender(u01(t, dur * .5, dur * .5 + .3)) };
    return {dur, camara: junto(anim, viaje(M, p, [-.3, 1.75, 6.2], [-.6, 1.72, 5.3], [-1.0, 1.55, 1.0], [-1.0, 1.58, 1.0], {foco: [-1.0, 1.7, .4]}))} },
  // la primera clienta en la ventanilla (por encima del hombro, abierto); dos más esperan
  async e2a_primera_clienta(M, p) { const dur = D(p); const {K, ft} = await parqueEP2(M, {clima: 'manana'}); const m = ft.mostrador;
    const [yo] = await Promise.all([tu(M, {...ft.adentro, ry: .1, look: 'foodtruck', tramos: [[0, 'interact-right'], [dur * .45, 'emote-yes']]}), gente(M, puntosFila(3), {off: 2})]); caraDibujada(M, yo, 'feliz');
    const b = await bandeja(M, K, m.x + .1, m.y, m.z - .05); const pb = pop([b], [dur * .3], .4);
    return {dur, camara: junto(pb, viaje(M, p, [1.6, 2.35, 6.6], [1.2, 2.3, 6.0], [-1.2, 1.45, 1.4], [-1.2, 1.47, 1.4], {foco: [-1.0, 1.6, 1.0]}))} },
  // el parque de día con gente: fila corta, mesas ocupadas
  async e2a_parque_dia(M, p) { await parqueEP2(M, {clima: 'manana'});
    await Promise.all([tu(M, {x: -1.0, y: .8, z: .1, ry: 0, look: 'foodtruck', tramos: [[0, 'interact-right']]}), gente(M, puntosFila(4)), gente(M, [[-5.5, 6.85, 0, null, 'sit'], [-5.5, 8.15, Math.PI, null, 'sit'], [3.8, 7.15, 0, null, 'sit']], {off: 4, y: .3})]);
    return {dur: D(p), camara: viaje(M, p, [9.5, 3.4, 15], [6.8, 3.1, 13.6], [-1.2, 1.3, 2.5], [-1.5, 1.3, 2.5], {foco: [-1, 1.4, 3]})} },
  // el generador que ronronea junto al camión (vibración chica y lenta)
  async e2a_generador(M, p) { const dur = D(p); const {K} = await parqueEP2(M, {clima: 'manana'});
    const gen = K.grupo(-4.0, 0, 2.5, {ry: .6}); K.rb(.9, .55, .55, P.rojo, 0, .42, 0, {parent: gen, rad: .06}); K.rb(.8, .3, .45, P.grisOsc, 0, .3, 0, {parent: gen});
    for (const x of [-.48, .48]) { K.cy(.025, .7, P.tinta, x, .45, -.3, {parent: gen}); K.cy(.025, .7, P.tinta, x, .45, .3, {parent: gen}); K.cy(.025, .62, P.tinta, x, .8, 0, {parent: gen, rx: Math.PI / 2}) }
    for (const z of [-.3, .3]) K.cy(.025, .98, P.tinta, 0, .8, z, {parent: gen, rz: Math.PI / 2}); K.cy(.06, .2, P.acero, -.35, .78, -.1, {parent: gen, m: .7}); K.rb(.18, .1, .02, P.manteca, .2, .5, .285, {parent: gen});
    for (const x of [-.35, .35]) K.cy(.09, .08, P.tinta, x, .09, .3, {parent: gen, rx: Math.PI / 2}); K.cy(.03, 2.2, P.tinta, .9, .05, -.6, {parent: gen, rz: Math.PI / 2 - .2, ry: .8}); vapor(K, {x: -4.3, y: .9, z: 2.35, alto: .7, n: 5, tam: .06});
    const cam = viaje(M, p, [-1.8, 1.4, 5.4], [-2.2, 1.3, 4.9], [-3.9, .55, 2.4], [-4.0, .55, 2.45], {foco: [-4.0, .5, 2.5]});
    const y0 = gen.position.y; return {dur, camara(t) { gen.position.y = y0 + .004 * Math.sin(t * 2.6); cam(t) }} },
  // primer plano de TÚ en la ventanilla: alivio (cara arriba, tercio superior)
  async e2a_tu_alivio(M, p) { const dur = D(p); const {ft} = await parqueEP2(M, {clima: 'atardecer'});
    const yo = await tu(M, {...ft.adentro, ry: 0, look: 'foodtruck', tramos: [[0, 'idle'], [dur * .4, 'emote-yes']]}); caraDibujada(M, yo, p.cara || 'feliz');
    return {dur, camara: viaje(M, p, [-.85, 2.1, 3.6], [-.95, 2.05, 3.1], [-1.0, 1.72, .1], [-1.0, 1.74, .1], {foco: [-1.0, 2.0, .1]})} },
  // el pedido en el mostrador: bandeja con dos tacos y bebida
  async e2a_ticket(M, p) { const dur = D(p); const {K, ft} = await parqueEP2(M, {clima: 'manana'}); const m = ft.mostrador;
    await bandeja(M, K, m.x - .1, m.y, m.z, .1); PR.vaso(K, {x: m.x + .22, y: m.y, z: m.z - .02, color: P.rojo, faja: P.blanco, sorbete: P.manteca});
    return {dur, camara: orbita(M, p, [m.x, m.y + .1, m.z], 1.15, m.y + .45, .35, -.25, [m.x, m.y + .12, m.z], {r1: 1.0})} },
  // el posnet: una tarjeta se apoya y aparece el check. p.v = 'tablet': la tablet del software de ventas
  async e2a_posnet_tap(M, p) { const dur = D(p); const {K, ft} = await parqueEP2(M, {clima: 'manana'}); const m = ft.mostrador;
    if (p.v === 'tablet') { const tb = PR.tablet(K, {x: m.x, y: m.y + .01, z: m.z - .05, ry: 0}); tb.rotation.x = -.5; tb.scale.setScalar(1.4); PR.celular(K, {x: m.x + .4, y: m.y + .01, z: m.z + .05, ry: -.3, acostado: true});
      return {dur, camara: viaje(M, p, [m.x + .25, m.y + .6, m.z + 1.05], [m.x + .15, m.y + .55, m.z + .9], [m.x, m.y + .15, m.z - .05], [m.x, m.y + .15, m.z - .05], {foco: [m.x, m.y + .15, m.z]})} }
    const pos = PR.posnet(K, {x: m.x, y: m.y + .01, z: m.z + .02, ry: 0}); pos.scale.setScalar(1.4);
    const tar = K.grupo(m.x + .5, m.y + .5, m.z + .3); K.rb(.12, .004, .08, P.azul, 0, 0, 0, {parent: tar, rad: .006}); K.bx(.025, .005, .02, P.manteca, -.03, .003, 0, {parent: tar});
    const ok = K.panel(.12, .12, K.tex(128, 128, (c, w) => { c.beginPath(); c.arc(w / 2, w / 2, w * .46, 0, 7); c.fillStyle = P.verde; c.fill(); icono(c, 'check', w / 2, w / 2, 80) }, 'okTap'), m.x, m.y + .3, m.z + .02, {ei: .5, alpha: true});
    const pk = pop([ok], [dur * .5], .4);
    const anim = t => { const u = ease(u01(t, dur * .1, dur * .45)); tar.position.set(lerp(m.x + .5, m.x, u), lerp(m.y + .5, m.y + .12, u), lerp(m.z + .3, m.z + .02, u)); tar.rotation.z = lerp(.5, 0, u); pk(t) };
    return {dur, camara: junto(anim, viaje(M, p, [m.x + .55, m.y + .55, m.z + .95], [m.x + .45, m.y + .5, m.z + .8], [m.x, m.y + .1, m.z], [m.x, m.y + .1, m.z], {foco: [m.x, m.y + .1, m.z]}))} },
  // la entrega: la bolsa pasa del mostrador a la mano del cliente
  async e2a_entrega(M, p) { const dur = D(p); const {K, ft} = await parqueEP2(M, {clima: 'manana'}); const m = ft.mostrador;
    const [yo, cli] = await Promise.all([tu(M, {...ft.adentro, ry: 0, look: 'foodtruck', tramos: [[0, 'interact-right'], [dur * .6, 'emote-yes']]}), extra(M, 'mini_male_e', {x: -1.0, y: 0, z: 2.15, ry: Math.PI, h: 1.5, tramos: [[0, 'idle'], [dur * .3, 'interact-right']]})]);
    caraDibujada(M, yo, 'feliz'); const bol = PR.bolsaPapel(K, {x: m.x, y: m.y, z: m.z - .1, icono: 'estrella'}); bol.scale.setScalar(1.2);
    const anim = t => { const u = ease(u01(t, dur * .3, dur * .65)); bol.position.set(m.x, m.y + Math.sin(u * Math.PI) * .12 - u * .2, lerp(m.z - .1, m.z + .55, u)) };
    return {dur, camara: junto(anim, viaje(M, p, [2.9, 2.2, 5.0], [2.5, 2.1, 4.5], [-1.0, 1.4, 1.6], [-1.0, 1.42, 1.6], {foco: [-1.0, 1.5, 1.5]}))} },
  // facturas que caen sobre la mesa, una tras otra (caída ≤ .8, ≥ .75 s)
  async e2a_facturas(M, p) { const dur = D(p); const K = estudio(M, {fondo: '#e9e4f6'}); const n = p.n ?? 6, r = rnd(12);
    const fs = FACTURAS.slice(0, n).map(([ic, col], i) => { const g = K.grupo(-.42 + (i % 3) * .42 + (r() - .5) * .06, .76 + i * .003, (i < 3 ? -.15 : .2) + (r() - .5) * .05, {ry: (r() - .5) * .5}); K.panel(.27, .36, texFactura(K, ic, col), 0, 0, 0, {parent: g, rx: -Math.PI / 2, ei: .2}); return g });
    const cae = caida(fs, {t0: .05, en: Math.max(.6, dur - 1.0), alto: .7, dur: .75});
    return {dur, camara: junto(cae, viaje(M, p, [.1, 2.45, 1.7], [.05, 2.35, 1.5], [0, .76, .0], [0, .76, -.02], {foco: [0, .76, 0]}))} },
  // tu lugar en el parque: el camión estacionado sobre su lote numerado, grúa que baja
  async e2a_parque_lugar(M, p) { const dur = D(p); const {K} = await parqueEP2(M, {clima: 'manana'});
    for (const [x, w] of [[-5.25, .12], [4.65, .12]]) K.bx(w, .02, 4.2, '#ffffff', x, .04, -.3, {cast: false}); K.bx(10, .02, .12, '#ffffff', -.3, .04, -2.4, {cast: false});
    const g = K.grupo(4.2, 0, 1.6); K.cy(.04, 1.4, P.grisOsc, 0, .7, 0, {parent: g}); K.cy(.32, .05, P.blanco, 0, 1.6, 0, {parent: g, rx: Math.PI / 2, seg: 32});
    K.panel(.56, .56, K.tex(256, 256, (c, w) => { c.beginPath(); c.arc(w / 2, w / 2, w * .47, 0, 7); c.fillStyle = TURQUESA; c.fill(); txt(c, '7', w / 2, w / 2 + 8, 170, '#fff') }, 'lote7'), 0, 1.6, .03, {parent: g, ei: .4, alpha: true});
    return {dur, camara: viaje(M, p, [5.5, 9.5, 13], [6.5, 4.2, 10.5], [-.4, .8, .2], [-.2, 1.2, .5], {foco: [-.5, 1.2, .5], f: u => ease(u)})} },
  // ROSA en la plancha (cocina del camión)
  async e2a_rosa_plancha(M, p) { const dur = D(p); cocinaCamionEP2(M, {sistema: 'nuevo'});
    const ro = await rosa(M, {x: -.75, y: 0, z: -.05, ry: .9, tramos: [[0, 'interact-right'], [dur * .5, 'interact-left']]}); caraDibujada(M, ro, 'canchera');
    return {dur, camara: viaje(M, p, [2.3, 1.75, 2.7], [1.9, 1.7, 2.35], [-.85, .9, -.35], [-.9, .9, -.38], {foco: [-.75, 1.25, -.05]})} },
  // mantenimiento: TÚ agachada junto a la rueda delantera con una llave
  async e2a_mantenimiento(M, p) { const dur = D(p); const {K} = await parqueEP2(M, {clima: 'manana'});
    const yo = await tu(M, {x: .85, y: 0, z: 1.95, ry: Math.PI - .6, look: 'foodtruck', tramos: [[0, 'crouch']]});
    enMano(M, yo, g => { K.cy(.012, .18, P.acero, 0, 0, .06, {parent: g, rx: Math.PI / 2, m: .8}); K.to(.025, .01, P.acero, 0, 0, .15, {parent: g, m: .8}) }, {lado: 'right'});
    PR.cajaCarton(K, {x: 1.6, y: 0, z: 2.1, w: .4, h: .22, d: .28, ry: .3, icono: 'caja'});
    return {dur, camara: viaje(M, p, [3.6, 1.5, 5.2], [3.2, 1.4, 4.8], [.7, .6, 1.4], [.7, .6, 1.4], {foco: [.85, .6, 1.7]})} },
  // TÚ en la mesa de picnic con la libreta y la calculadora (5,959), cara canchera. p.v = 'calc': inserto de la calculadora
  async e2a_tu_libreta(M, p) { const dur = D(p); const {K} = await parqueEP2(M, {clima: 'atardecer'}); const [mx, mz] = [-5.5, 7.5];
    PR.papel(K, {x: mx - .15, y: .752, z: mz - .2, ry: .2}); PR.boligrafo(K, {x: mx - .02, y: .752, z: mz - .15, ry: .7});
    const calc = PR.calculadora(K, {x: mx + .2, y: .752, z: mz - .1, ry: .25, cifra: '5,959'});
    if (p.v === 'calc') { calc.scale.setScalar(1.6); return {dur, camara: viaje(M, p, [mx + .35, 1.2, mz + .5], [mx + .3, 1.12, mz + .42], [mx + .2, .76, mz - .1], [mx + .2, .76, mz - .1], {foco: [mx + .2, .77, mz - .1]})} }
    const yo = await tu(M, {x: mx, y: ySent(.48), z: mz - .65, ry: 0, look: 'foodtruck', tramos: [[0, 'sit']]}); caraDibujada(M, yo, 'canchera');
    return {dur, camara: viaje(M, p, [mx + .6, 1.8, mz + 2.4], [mx + .5, 1.72, mz + 2.1], [mx, .85, mz - .65], [mx, .87, mz - .65], {foco: [mx, 1.15, mz - .65]})} },
  // la fila de nueve hasta la vereda; grúa que sube
  async e2a_fila(M, p) { const dur = D(p); await parqueEP2(M, {clima: 'manana'});
    await Promise.all([tu(M, {x: -1.0, y: .8, z: .1, ry: 0, look: 'foodtruck', tramos: [[0, 'interact-right']]}), gente(M, puntosFila(9))]);
    return {dur, camara: viaje(M, p, [3.4, 1.7, 9.6], [6.6, 7.2, 15.5], [-2.6, 1.1, 3.8], [-2.2, .6, 3.2], {foco: [-2.6, 1, 4], f: u => ease(u)})} },
  // la ganancia de abril: billetes que se apilan + calculadora 3,821
  async e2a_ganancia(M, p) { const dur = D(p); const K = estudio(M, {fondo: '#dff3e6'});
    const pil = [[-.25, 0], [.05, -.05], [.32, .02]].map(([x, z], i) => PR.pilaBilletes(K, {x, y: .75, z, alto: .08 + i * .03, ry: (i - 1) * .2}));
    PR.calculadora(K, {x: .05, y: .75, z: .38, ry: -.1, cifra: '3,821'}).scale.setScalar(1.3); PR.monedas(K, {x: -.5, y: .75, z: .3, n: 6});
    const pp = pop(pil, [.05, .2, .35].map(f => f * dur), .45);
    return {dur, camara: junto(pp, orbita(M, p, [0, .8, .15], 1.2, 1.3, .5, -.2, [0, .84, .15], {r1: 1.05, y1: 1.22}))} },
  // festejo: TÚ en la ventanilla y ROSA afuera, confeti al atardecer
  async e2a_palmas(M, p) { const dur = D(p); const {K, ft} = await parqueEP2(M, {clima: 'atardecer'});
    const [yo, ro] = await Promise.all([tu(M, {...ft.adentro, ry: -.3, look: 'foodtruck', tramos: [[0, 'emote-yes'], [dur * .35, 'interact-right']]}), rosa(M, {x: -2.6, y: 0, z: 2.5, ry: 2.5, tramos: [[0, 'emote-yes'], [dur * .35, 'interact-right']]})]);
    caraDibujada(M, yo, 'feliz'); caraDibujada(M, ro, 'feliz'); confeti(K, {centro: [-1.5, 2.6, 1.9], t0: dur * .3, n: 180, radio: 2});
    return {dur, camara: viaje(M, p, [2.8, 1.9, 5.9], [2.3, 1.8, 5.4], [-1.7, 1.35, 1.7], [-1.7, 1.37, 1.7], {foco: [-1.6, 1.6, 1.8]})} },
});

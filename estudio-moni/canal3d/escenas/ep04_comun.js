// EP04 (gimnasio, Milwaukee) · lo que comparten ep04_n1, n2 y n3: cámara, caras, elenco y multitud. Lo mantiene la sesión principal.
//
// ============================ API (para quien escribe tomas) ============================
// UTILIDADES (importar todo desde acá):  kit, P, rnd, ease, lerp, u01(t,a,b), D(p) (duración), cam(M,u,a,b,ma,mb), plano(M,p,a,b,ma,mb,fn)
//   cartelTexto(M, 'TXT', {w,h,x,y,z,ry,col,fondo}) · enMano(M,o,g=>{...},{lado}) → g · derecho(M,o,g) lo mantiene vertical (llavero, taza) · ySentado(altoAsiento) · luz(M, preset, {...})
//   plano() devuelve la toma entera: cámara de a → b en p.dur (sigue moviéndose hasta el final) y fn(t) por cuadro.
//
// ELENCO: cada función es  await NOMBRE(M, {x, y, z, ry, tramos: [[0,'idle'],[2,'walk']], expr})  → Object3D (alto ya fijado).
//   Todos salen con la cara dibujada puesta (expr inicial). Expresiones: feliz · wow · triste · shock · canchera · preocupada · cansada · dormida · neutra · ojosCerrados · hablando
//   TU            look 'gimnasio' (vincha roja, remera amarilla, pañuelo turquesa). expr def 'feliz'. look: 'casa' para la premisa.
//   HAL           71, gorra azul de chofer con chapa, bigote y pelo blancos, cárdigan bordó. baston: true | nuevas: true (zapatillas blancas; def) | llavero: true (el 001 en alto, mano izquierda)
//   TESS          rubia, vincha azul, campera de hockey azul y blanca con el 88. o.userData.chicle(f 0..1) infla el globo (def 0 = sin globo)
//   BRANDT        guardapolvo blanco, lupas en la frente, guantes celestes. pesas: true → sin guardapolvo, con cinturón de levantar. lupas: 'puestas' | 'frente' (def) | false
//   KYLE          rubio, buzo violeta, auriculares con micrófono. Para la tablet: await tabletKyle(M, {...}) (abajo)
//   DIANE         pelo plateado con rodete, tapado camel, pañuelo, zapatillas blancas
//   DUENO_VIEJO   flaco, canoso, campera deportiva gastada, cara de cansado
//   LEVANTADOR    await LEVANTADOR(M, i 0..5, {...}): seis enormes (h ≈ 1.95), musculosa, cinturón, manos con tiza. LEVANTADORES(M, [marcas]) trae los seis
//   MAMA          pelo cobrizo con canas (parecida a TÚ), saquito lila
//   PACIENTE      hombre con la servilleta de dentista puesta y cara de shock
//   SOCIO         await SOCIO(M, i 0..15, {...}): gente común del gimnasio, 16 combinaciones fijas (i distinto = persona distinta)
//
// CARAS   cara(M, o, 'shock') cambia la cara (reemplaza la anterior).   const f = caras(M, o, ['feliz','shock']); f('shock') dentro de la toma cambia sin costo.
//   Los del elenco guardan su estilo (color de cejas, pestañas, arrugas) solos.
//
// MULTITUD (liviana: gente "horneada" sin esqueleto, un dibujo por persona + la cara)
//   const g = await multitud(M, 44, {semilla, expr: ['feliz','shock']})   → {lista, root}
//   cada persona p de g.lista: {o (Mesh: position, rotation, visible, scale), anim: 'idle'|'walk'|'sprint'|'sit'|'jump'|'emote-yes'|…, fase, vel, expr}
//   Cambiar p.anim o p.expr en cualquier cuadro anda. poner(p, {x,y,z,ry,anim}) la ubica.
//   ubicar(g, marcas)  reparte la gente en una lista de marcas {x,y,z,ry,anim} (las que sobran se esconden). Marcas listas: h.puestos44 de setGym, f.cola(n) de fachadaTriple.
//   estampida(g, {puerta: [x,z], hasta: [marcas], t0, dt, vel}) → (t) => …  entran corriendo por la puerta de a uno y cada uno va a su marca. Se llama en cada cuadro.
//   fantasmas(M, marcas, {color, op})  siluetas dormidas traslúcidas (instanciadas: 139 = pocas llamadas). Devuelve {root, mostrar(f 0..1)}.
//
// await tabletKyle(M, {x,y,z,ry,s,parent,expr,tramos}) → {g, kyle, expr(nombre)}  tablet con Kyle vivo adentro (textura en vivo). La pantalla mira a +z local, pie en y=0.
//   s = 1 → pantalla de .62 × .42 (más grande que una real, para que se lea). Para el primer plano, acercar la cámara o s: 3.
//
// Unidades de accesorios en huesos: nativas del modelo (alto total ≈ .62). 'torso' y 'head' son los huesos.
import {kit, P, rnd} from '../lib/kit.js';
import {tu, extra as extraBase, vestir, ELENCO, ySentado} from '../lib/tu.js';
import {luz} from '../lib/luces.js';
import {T} from '../lib/iconos.js';
import {cargarFuentes, texCartel} from '../lib/sets_lavanderia.js';
import {enMano} from './mini_comun.js';
import {cara as cara03, cartelTexto, cam, u01, D, ease, lerp} from './ep03_comun.js';
export {kit, P, rnd, T, luz, tu, vestir, ELENCO, ySentado, enMano, cartelTexto, cam, u01, D, ease, lerp, cargarFuentes, texCartel};

// toma completa con un solo movimiento de cámara
export const plano = (M, p, a, b, ma, mb = ma, fn = null, {fov = 30} = {}) => { M.cam.fov = fov; M.cam.updateProjectionMatrix(); const d = D(p); M.foco.set(...mb);
  return {dur: d, camara(t) { cam(M, u01(t, 0, d), a, b, ma, mb); fn?.(t) }} };

// ================= recoloreo: el colormap de los mini_* es una grilla de 16 × 4 celdas; cada prenda usa las suyas =================
// tinte: {c: {'1,3': '#fff'}, b: {...}} (c = cabeza, b = cuerpo), clave 'columna,fila'. Conserva el degradé de cada celda. quitar: celdas de la cabeza cuyos triángulos se sacan (anteojos).
function tenir(M, o, tinte = {}, quitar = null, quitarB = null) { const C = M._tinte04 ??= {};
  for (const [nom, k] of [['head-mesh', 'c'], ['body-mesh', 'b']]) { const m = o.getObjectByName(nom), sp = tinte[k]; if (!m) continue;
    if (sp) { const id = m.geometry.uuid + JSON.stringify(sp); m.material.map = C[id] ??= (() => { const img = m.material.map.image, cv = document.createElement('canvas'); cv.width = img.width; cv.height = img.height;
      const c = cv.getContext('2d', {willReadFrequently: true}); c.drawImage(img, 0, 0); const w = cv.width / 16, h = cv.height / 4;
      for (const [cel, col] of Object.entries(sp)) { const [i, j] = cel.split(',').map(Number), d = c.getImageData(i * w, j * h, w, h), a = d.data, n = new M.THREE.Color(col).convertLinearToSRGB(), L = q => .3 * a[q] + .59 * a[q + 1] + .11 * a[q + 2];
        let s = 0; for (let q = 0; q < a.length; q += 4) s += L(q); s /= a.length / 4;
        for (let q = 0; q < a.length; q += 4) { const f = .35 + .65 * L(q) / s; a[q] = n.r * 255 * f; a[q + 1] = n.g * 255 * f; a[q + 2] = n.b * 255 * f } c.putImageData(d, i * w, j * h) }
      const t = m.material.map.clone(); t.image = cv; t.source = new M.THREE.Source(cv); t.needsUpdate = true; return t })() }
    if (quitar && k === 'c') { const id = 'q' + m.geometry.uuid + quitar; m.geometry = C[id] ??= (() => { const g = m.geometry.clone(), uv = g.attributes.uv, ix = g.index.array, v = [];
      const fuera = i => quitar.includes(Math.floor(uv.getX(i) * 16) + ',' + Math.floor(uv.getY(i) * 4)); for (let i = 0; i < ix.length; i += 3) if (!fuera(ix[i])) v.push(ix[i], ix[i + 1], ix[i + 2]); g.setIndex(v); return g })() } }
  if (quitarB) { const m = o.getObjectByName('body-mesh'), id = 'qb' + m.geometry.uuid + quitarB; m.geometry = C[id] ??= (() => { const [cel, y0] = quitarB, g = m.geometry.clone(), uv = g.attributes.uv, ix = g.index.array, v = new M.THREE.Vector3(), n = [];
    const fuera = i => Math.floor(uv.getX(i) * 16) + ',' + Math.floor(uv.getY(i) * 4) === cel && m.getVertexPosition(i, v).y > y0; for (let i = 0; i < ix.length; i += 3) if (!(fuera(ix[i]) && fuera(ix[i + 1]) && fuera(ix[i + 2]))) n.push(ix[i], ix[i + 1], ix[i + 2]); g.setIndex(n); return g })() }
  return o }

// ================= caras =================
// estilo: {ceja: color, pestanas: bool, arrugas: bool, pecas: bool, piel}. Se guarda en o.userData.estilo
const mateada = r => { if (r?.rasgos?.material) r.rasgos.material.roughness = 1; return r };   // con brillo, la cara se lava en blanco al inclinar la cabeza
export function cara(M, o, expr = 'feliz') { for (const m of o.userData._cara ?? []) m.removeFromParent(); const r = mateada(armarCara(M, o, expr)); o.userData._cara = r ? [r.parche, r.rasgos] : []; o.userData.expr = expr; return r }
export function caras(M, o, exprs) { for (const m of o.userData._cara ?? []) m.removeFromParent(); const R = {}; exprs.forEach((e, i) => { const r = mateada(armarCara(M, o, e)); R[e] = r.rasgos; if (i) r.parche.removeFromParent(); else o.userData._cara = [r.parche]; o.userData._cara.push(r.rasgos) });
  const f = e => { for (const k in R) R[k].visible = k === e }; f(exprs[0]); return f }
const X = x => (x + .15) * 2000, Y = y => (.215 - y) * 2000, R = v => v * 2000, TINTA = '#2a2230';
// el parche del molde elige "el color más saturado" y con pelo o ropa de colores se equivoca: se toma la celda de piel del modelo
function pielParche(o, parche) { const cel = o.userData.pc ?? '15,3', m = o.getObjectByName('head-mesh'), uv = m.geometry.attributes.uv, nn = {}; let k0 = null; for (let i = 0; i < uv.count; i++) { const a = uv.getX(i), b = uv.getY(i); if (Math.floor(a * 16) + ',' + Math.floor(b * 4) !== cel || m.geometry.attributes.normal.getZ(i) < .9) continue; const k = a.toFixed(4) + '|' + b.toFixed(4); nn[k] = (nn[k] ?? 0) + 1; if (!k0 || nn[k] > nn[k0]) k0 = k }
  if (k0) { const [a, b] = k0.split('|').map(Number), u = parche.geometry.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, a, b); u.needsUpdate = true } }
function armarCara(M, o, expr) { const e = o.userData.estilo ?? {}, propia = {neutra: 'canchera', ojosCerrados: 'dormida', hablando: 'feliz'}[expr];
  const r = cara03(M, o, propia ?? expr); if (!r) return; const tx = r.rasgos.material.map, cv = tx.image, c = cv.getContext('2d'); c.lineCap = 'round'; c.lineJoin = 'round';
  const linea = (pts, w, col = TINTA) => { c.strokeStyle = col; c.lineWidth = R(w); c.beginPath(); c.moveTo(X(pts[0]), Y(pts[1])); if (pts.length > 4) c.quadraticCurveTo(X(pts[2]), Y(pts[3]), X(pts[4]), Y(pts[5])); else c.lineTo(X(pts[2]), Y(pts[3])); c.stroke() };
  const ceja = (x, y, a, w = .052) => { c.save(); c.translate(X(x), Y(y)); c.rotate(-a); c.fillStyle = '#7a3b22'; c.beginPath(); c.roundRect(R(-w / 2), R(-.007), R(w), R(.014), R(.007)); c.fill(); c.restore() };
  pielParche(o, r.parche);
  if (expr === 'neutra') { c.clearRect(0, 0, cv.width, cv.height); for (const s of [-1, 1]) { c.fillStyle = TINTA; c.beginPath(); c.ellipse(X(s * .072), Y(.138), R(.026), R(.032), 0, 0, 7); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.arc(X(s * .072 + .008), Y(.15), R(.009), 0, 7); c.fill(); ceja(s * .072, .19, 0) }
    linea([-.028, .056, .028, .056], .01) }
  if (expr === 'ojosCerrados') { c.clearRect(0, 0, cv.width, cv.height); for (const s of [-1, 1]) { linea([s * .072 - .034, .142, s * .072, .112, s * .072 + .034, .142], .011); ceja(s * .072, .188, s * -.05) } linea([-.034, .064, 0, .046, .034, .064], .01) }
  if (expr === 'hablando') { c.clearRect(X(-.06), Y(.093), R(.12), R(.075)); c.fillStyle = '#7a1f2e'; c.beginPath(); c.ellipse(X(0), Y(.058), R(.032), R(.024), 0, 0, 7); c.fill(); c.fillStyle = '#ff7f95'; c.beginPath(); c.ellipse(X(0), Y(.045), R(.018), R(.009), 0, 0, 7); c.fill() }
  if (e.arrugas) { for (const s of [-1, 1]) { linea([s * .108, .128, s * .118, .122], .005, 'rgba(120,70,50,.55)'); linea([s * .106, .118, s * .116, .108], .005, 'rgba(120,70,50,.55)'); linea([s * .058, .1, s * .076, .094, s * .092, .102], .005, 'rgba(120,70,50,.45)') } }
  if (e.pestanas && !['shock', 'cansada'].includes(expr)) for (const s of [-1, 1]) { const cer = ['dormida', 'ojosCerrados'].includes(expr), y = cer ? .134 : .158; if (expr === 'canchera' && s > 0) continue; linea([s * .096, y, s * .112, y + (cer ? -.008 : .012)], .008); linea([s * .1, y - .012, s * .117, y - (cer ? .02 : .003)], .007) }
  if (e.pecas) { c.fillStyle = 'rgba(170,90,50,.55)'; for (const s of [-1, 1]) for (const [a, b] of [[.05, .098], [.066, .09], [.08, .1]]) { c.beginPath(); c.arc(X(s * a), Y(b), R(.0045), 0, 7); c.fill() } }
  // cejas al color del pelo (el molde las dibuja castañas)
  if (e.ceja) { const n = parseInt(e.ceja.slice(1), 16), hh = R(.085) | 0, d = c.getImageData(0, 0, cv.width, hh), a = d.data; for (let i = 0; i < a.length; i += 4) if (a[i + 3] && Math.abs(a[i] - 122) < 26 && Math.abs(a[i + 1] - 59) < 22 && Math.abs(a[i + 2] - 34) < 22) { a[i] = n >> 16; a[i + 1] = n >> 8 & 255; a[i + 2] = n & 255 } c.putImageData(d, 0, 0) }
  tx.needsUpdate = true; r.rasgos.castShadow = false; return r }

// ================= personajes =================
const oscuro = (c, d = -.12) => '#' + new kit._C(c).offsetHSL(0, 0, d).getHexString();
// persona genérica del EP04: modelo + tinte + estilo de cara + accesorios de vestir()
export async function persona04(M, modelo, {tinte, quitar, quitarB, estilo = {}, expr = 'feliz', look = null, ancho = 1, h = 1.5, ...o} = {}) {
  kit._C ??= M.THREE.Color; const p = await extraBase(M, modelo, {h, look, ...o}); tenir(M, p, tinte, quitar, quitarB); p.scale.x *= ancho; p.scale.z *= (1 + ancho) / 2; p.userData.estilo = estilo; p.userData.pc = {mini_male_a: '13,3', mini_male_f: '11,3', mini_female_c: '11,3'}[modelo]; cara(M, p, expr); return p }
// mantiene vertical un objeto que va en la mano (bastón, llavero, taza): derecho(M, o, g, {piso: true}) además lo estira hasta el piso (g mide 1 unidad nativa = largo)
export function derecho(M, o, g, {piso = null, fijo = 0} = {}) { const e = o.userData.ent, u0 = e.upd, q = new M.THREE.Quaternion(), q2 = new M.THREE.Quaternion(), v = new M.THREE.Vector3(), s = new M.THREE.Vector3();
  e.upd = (t, ob) => { u0?.(t, ob); o.updateMatrixWorld(true); g.parent.getWorldQuaternion(q); o.getWorldQuaternion(q2); g.quaternion.copy(q.invert().multiply(q2)); if (piso !== null) { g.getWorldPosition(v); g.parent.getWorldScale(s); g.scale.y = Math.max(.2, (v.y - (o.position.y + fijo)) / (piso * s.y)) } }; return g }
const hueso = (o, n) => ({parent: o.getObjectByName(n)});

// vincha fina (la de vestir() sobresale como un ala de sombrero)
const vinchaFina = (M, p, c, y = .235, w = .356, d = .35) => kit(M).rb(w, .05, d, c, 0, y, .006, {...hueso(p, 'head'), rad: .02});
export const TU = async (M, {expr = 'feliz', look = 'gimnasio', ...o} = {}) => { const g = look === 'gimnasio', p = await tu(M, {look: g ? {} : look, ...o}); if (g) vinchaFina(M, p, P.rojo, .235, .382, .382); p.userData.estilo = {pestanas: true}; cara(M, p, expr); return p };

export async function HAL(M, {expr = 'feliz', baston = false, nuevas = true, llavero = false, ...o} = {}) { if (llavero) await cargarFuentes();
  const p = await persona04(M, 'mini_male_c', {expr, estilo: {ceja: '#f2f2f4', arrugas: true}, h: 1.58, ...o,
    tinte: {c: {'11,2': '#2c4576', '11,3': '#f0f1f5', '1,3': '#1e2a45', '5,2': '#f5b83d'}, b: {'11,2': '#8f3347', '1,3': '#5b6680', '5,2': '#e9d9b8', '3,3': nuevas ? '#ffffff' : '#6b4a3a'}}});
  const K = kit(M);
  if (nuevas) for (const l of ['leg-left', 'leg-right']) zapatilla(K, p, l, '#ffffff', '#e8505f');
  if (baston) derecho(M, p, enMano(M, p, g => piezaBaston(K, {parent: g}), {x: .27, y: -.005, z: .03}), {piso: .245});
  if (llavero) derecho(M, p, enMano(M, p, g => llaveroFob(K, {parent: g, s: .85, z: .05}), {lado: 'left', x: .27, y: 0, z: .02}));
  return p }
// zapatilla: cubre el pie del modelo (hueso leg-*). Unidades nativas
function zapatilla(K, p, l, c, raya) { const t = hueso(p, l); if (!t.parent) return; const g = K.grupo(0, 0, 0, t); g.name = 'zapatilla'; K.rb(.108, .056, .15, c, 0, -.118, .018, {parent: g, rad: .022, r: .5}); K.rb(.114, .018, .158, '#eef1f6', 0, -.148, .018, {parent: g, rad: .008}); for (const s of [-1, 1]) K.rb(.006, .014, .06, raya, s * .056, -.115, .01, {parent: g, rad: .002, rx: .4}) }
// bastón (unidades nativas del modelo; el puño está en el origen)
export function piezaBaston(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {parent: o.parent, s: o.s, rz: o.rz}); K.cy(.011, .26, '#8a5a34', 0, -.1, .02, {parent: g, seg: 10}); K.to(.03, .011, '#8a5a34', 0, .03, -.01, {parent: g, arc: Math.PI, ry: Math.PI / 2}); K.cy(.014, .02, '#2b2f3d', 0, -.235, .02, {parent: g, seg: 10}); return g }
// llavero con chapita 001 (o el número que sea). Cuelga de y=0 hacia abajo; s=1 → chapa de .16 de alto. Antes: await cargarFuentes()
export function llaveroFob(K, o = {}) { const g = K.grupo(o.x ?? 0, o.y ?? 0, o.z ?? 0, {parent: o.parent, s: o.s, ry: o.ry}), c = o.color ?? P.rojo; K.to(.035, .006, P.acero, 0, -.035, 0, {parent: g, m: .7, r: .3}); K.rb(.12, .16, .026, c, 0, -.15, 0, {parent: g, rad: .012, r: .4});
  const tx = texCartel(K, [{t: o.num ?? '001', col: '#ffffff'}], {w: 256, h: 160, margen: .92}); for (const s of [1, -1]) K.panel(.11, .07, tx, 0, -.15, s * .0165, {parent: g, alpha: true, ei: .5, ry: s < 0 ? Math.PI : 0}); return g }

export async function TESS(M, {expr = 'canchera', ...o} = {}) { await cargarFuentes(); const az = '#2d6fd2';
  const p = await persona04(M, 'mini_female_c', {expr, quitarB: ['9,3', .07], estilo: {ceja: '#c99a3f', pestanas: true, pecas: true}, h: 1.5, ...o,
    tinte: {c: {'3,3': '#f6d27a', '9,2': az, '11,3': '#f3bd96'}, b: {'11,2': az, '9,2': '#27304a', '11,3': '#f3bd96', '10,3': '#f3bd96', '9,3': '#27304a', '3,3': '#27304a', '15,3': '#e9edf5'}}});
  const K = kit(M), t = hueso(p, 'torso'); K.rb(.276, .03, .224, '#ffffff', 0, .012, .004, {...t, rad: .008}); K.rb(.28, .012, .228, '#f5b83d', 0, .012, .004, {...t, rad: .005});
  for (const s of [-1, 1]) K.panel(.125, .095, texCartel(K, [{t: '88', col: '#ffffff', trazo: ['#17325f', 16]}], {w: 256, h: 200, margen: .95}), 0, .078, s > 0 ? .1215 : -.1215, {...t, alpha: true, ei: .3, ry: s > 0 ? 0 : Math.PI});
  const ch = K.sp(.05, K.mat('#ff8fc0', {r: .25, op: .92}), 0, .052, .19, {...hueso(p, 'head'), seg: 18}); ch.visible = false; p.userData.chicle = f => { ch.visible = f > .02; ch.scale.setScalar(Math.max(.05, f)); ch.position.z = .165 + .045 * f }; return p }

export async function BRANDT(M, {expr = 'neutra', pesas = false, lupas = 'frente', ...o} = {}) { const piel = '#a56a48', am = '#35b0b8';
  const p = await persona04(M, 'mini_female_e', {expr, estilo: {ceja: '#2a1c1c', pestanas: true}, h: 1.55, ...o,
    tinte: {c: {'1,3': '#3a2530', '15,3': piel}, b: {'9,3': pesas ? am : '#ffffff', '7,3': pesas ? '#27304a' : '#ffffff', '11,3': pesas ? am : '#e3e8f0', '11,2': pesas ? piel : '#6fcfe0', '1,3': am, '15,3': piel}}});
  const K = kit(M), t = hueso(p, 'torso'), c = hueso(p, 'head');
  if (pesas) { K.rb(.29, .075, .235, '#8a4f2c', 0, .018, .006, {...t, rad: .02, r: .55}); K.rb(.075, .06, .016, P.dorado, 0, .018, .126, {...t, rad: .008, m: .5, r: .35}); K.rb(.04, .032, .02, '#8a4f2c', 0, .018, .1265, {...t, rad: .005}) }
  else { for (const s of [-1, 1]) K.rb(.03, .1, .01, '#dfe6ef', s * .052, .115, .113, {...t, rad: .004, rz: s * .32}); K.rb(.055, .045, .01, '#dfe6ef', .07, .03, .117, {...t, rad: .004}); K.cy(.006, .05, am, .06, .062, .124, {...t, seg: 8}); K.cy(.006, .045, P.rojo, .078, .06, .124, {...t, seg: 8}) }
  if (lupas) { const y = lupas === 'puestas' ? .142 : .262, z = lupas === 'puestas' ? .185 : .215, g = K.grupo(0, y, z, {...c, rx: lupas === 'puestas' ? 0 : -.25}); K.rb(.34, .022, .02, '#2b2f3d', 0, 0, -.004, {parent: g, rad: .008});
    for (const s of [-1, 1]) { K.cy(.036, .05, '#2b2f3d', s * .068, 0, .025, {parent: g, rx: Math.PI / 2}); K.cy(.029, .008, K.mat('#bff1ff', {e: '#8fe4ff', ei: .35, r: .15}), s * .068, 0, .0525, {parent: g, rx: Math.PI / 2, cast: false}); K.rb(.02, .022, .2, '#2b2f3d', s * .166, 0, -.1, {parent: g, rad: .006}) }
    K.sp(.016, K.mat('#fffbe8', {e: '#fff2b8', ei: 1.2}), 0, .03, .012, {parent: g}) }
  return p }

export async function KYLE(M, {expr = 'feliz', ...o} = {}) {
  const p = await persona04(M, 'mini_male_d', {expr, estilo: {ceja: '#c58a2a'}, h: 1.5, ...o, tinte: {c: {'11,3': '#ffd35e', '15,3': '#f7c9a4'}, b: {'1,3': '#7a52d6', '9,3': '#ffffff', '9,2': '#7a52d6', '15,3': '#f7c9a4'}}});
  const K = kit(M), c = hueso(p, 'head'), t = hueso(p, 'torso'); K.to(.205, .016, '#2b2f3d', 0, .15, -.01, {...c, arc: Math.PI}); for (const s of [-1, 1]) { K.cy(.055, .045, '#2b2f3d', s * .205, .14, -.01, {...c, rz: Math.PI / 2}); K.cy(.03, .05, '#39d0a0', s * .212, .14, -.01, {...c, rz: Math.PI / 2}) }
  K.cy(.008, .12, '#2b2f3d', .19, .085, .07, {...c, rx: 1.15, seg: 8}); K.sp(.018, '#2b2f3d', .165, .06, .15, {...c, seg: 10}); for (const s of [-1, 1]) K.cy(.006, .07, '#ffffff', s * .035, .12, .114, {...t, seg: 6}); return p }

export async function DIANE(M, {expr = 'feliz', ...o} = {}) {
  const p = await persona04(M, 'mini_female_d', {expr, estilo: {ceja: '#7f8696', pestanas: true, arrugas: false}, h: 1.58, ...o,
    tinte: {c: {'11,3': '#b4bccd', '15,3': '#e8ac86', '9,3': '#f5b83d'}, b: {'3,3': '#cf9a5f', '1,3': '#ffffff', '9,3': '#4f63bd', '15,3': '#e8ac86'}}});
  const K = kit(M), t = hueso(p, 'torso'); K.rb(.25, .1, .215, '#cf9a5f', 0, -.045, .004, {...t, rad: .02}); K.rb(.262, .026, .226, '#8a5a34', 0, .02, .004, {...t, rad: .008});   // faldón y cinturón del tapado
  for (const y of [.055, -.03]) K.sp(.009, '#f2d9a8', .025, y, y > 0 ? .112 : .116, {...t, seg: 10}); K.to(.08, .02, '#4f63bd', 0, .165, .012, {...t, rx: Math.PI / 2, s: [1.15, 1, 1]});
  for (const l of ['leg-left', 'leg-right']) zapatilla(K, p, l, '#ffffff', '#dfe3ec'); return p }

export async function DUENO_VIEJO(M, {expr = 'cansada', ...o} = {}) {
  const p = await persona04(M, 'mini_male_a', {expr, quitar: ['7,3', '9,3'], estilo: {ceja: '#c9ccd4', arrugas: true}, h: 1.66, ancho: .8, ...o,
    tinte: {c: {'1,3': '#c3c7d0', '13,3': '#d9a27c'}, b: {'13,3': '#d9a27c', '12,3': '#d9a27c', '3,2': '#a8605c', '11,3': '#e9dcc0', '11,2': '#7b8296', '5,2': '#cfd3dc'}}});
  const K = kit(M), t = hueso(p, 'torso'); K.bx(.008, .15, .006, '#e9dcc0', 0, .075, .1095, t); for (const s of [-1, 1]) K.rb(.016, .15, .01, '#e9dcc0', s * .118, .08, .06, {...t, rad: .003}); return p }

export async function MAMA(M, {expr = 'feliz', ...o} = {}) {
  const p = await persona04(M, 'mini_female_f', {expr, estilo: {ceja: '#a8653f', pestanas: true, arrugas: true}, h: 1.48, ...o,
    tinte: {c: {'13,3': '#c98560', '11,3': '#e9c3a4', '15,2': '#ce8b63'}, b: {'1,3': '#b79be0', '5,2': '#b79be0', '7,3': '#b79be0', '11,2': '#5f7fb8', '15,2': '#f4a7b9', '3,3': '#8d76bd'}}});
  const K = kit(M), t = hueso(p, 'torso'); K.to(.075, .009, '#fff6ef', 0, .165, .02, {...t, rx: Math.PI / 2 - .2, s: [1.15, 1, 1]}); return p }

export async function PACIENTE(M, {expr = 'shock', ...o} = {}) {
  const p = await persona04(M, 'mini_male_e', {expr, quitar: ['7,3', '9,3'], estilo: {}, ...o, tinte: {b: {'9,3': '#9fb7d8', '5,2': '#5b6b8c', '1,3': '#e3a884', '3,3': '#6b4a3a'}}});
  const K = kit(M), t = hueso(p, 'torso'); K.rb(.18, .16, .01, '#bfe9f2', 0, .075, .118, {...t, rad: .004}); K.rb(.15, .012, .012, '#ffffff', 0, .13, .1235, {...t, rad: .003}); K.to(.08, .006, P.acero, 0, .16, .02, {...t, rx: Math.PI / 2 - .25, s: [1.1, 1, 1]}); for (const l of ['leg-left', 'leg-right']) zapatilla(K, p, l, '#6b4a3a', '#4d342a'); return p }

// ---------- levantadores ----------
const LEV = [
  ['mini_male_b', {c: {'11,3': '#5a3423', '13,3': '#3d2418'}, b: {'9,2': '#e8505f', '11,2': '#2b2f3d', '11,3': '#2b2f3d'}}, '#5a3423', 'neutra'],
  ['mini_male_f', {c: {'1,3': '#26242c', '11,3': '#c98a62'}, b: {'3,2': '#2fae74', '15,3': '#3a4152', '11,3': '#c98a62', '1,3': '#f5b83d'}}, '#26242c', 'neutra'],
  ['mini_male_a', {c: {'1,3': '#2a2730', '13,3': '#8b5335'}, b: {'3,2': '#f5b83d', '11,2': '#2b2f3d', '5,2': '#e8505f', '13,3': '#8b5335', '12,3': '#8b5335'}}, '#2a2730', 'feliz'],
  ['mini_male_d', {c: {'11,3': '#e8703a'}, b: {'1,3': '#4f8fe0', '9,3': '#f2c7a0', '9,2': '#f2c7a0'}}, '#a34a22', 'canchera'],
  ['mini_female_d', {c: {'11,3': '#8b3fc0', '9,3': '#f5b83d'}, b: {'3,3': '#ef6f8e', '9,3': '#f2c7a0', '1,3': '#2b2f3d'}}, '#6b2f95', 'neutra'],
  ['mini_male_e', {c: {'13,3': '#e9c46a'}, b: {'9,3': '#8b6fd6', '5,2': '#2b2f3d', '1,3': '#f2c7a0', '3,3': '#e8505f'}}, '#b8862f', 'neutra']];
export async function LEVANTADOR(M, i = 0, {expr, tiza = true, ...o} = {}) { const [m, tinte, ceja, ex] = LEV[((i % 6) + 6) % 6];
  const p = await persona04(M, m, {tinte, quitar: ['mini_male_a', 'mini_male_e'].includes(m) ? ['7,3', '9,3'] : null, estilo: {ceja, pestanas: m === 'mini_female_d'}, expr: expr ?? ex, h: 1.98 - (i % 3) * .05, ancho: 1.2, ...o});
  const K = kit(M), t = hueso(p, 'torso'); K.rb(.3, .07, .24, '#6b3f28', 0, .012, .004, {...t, rad: .02, r: .6}); K.rb(.07, .055, .014, P.acero, 0, .012, .127, {...t, rad: .008, m: .4, r: .4});
  if (m === 'mini_male_e') for (const l of ['leg-left', 'leg-right']) zapatilla(K, p, l, '#e8505f', '#ffffff');
  if (tiza) for (const s of [-1, 1]) K.rb(.084, .088, .094, K.mat('#fbfbfd', {r: 1}), s * .272, .004, .012, {...hueso(p, s < 0 ? 'arm-right' : 'arm-left'), rad: .03, cast: false}); return p }
export const LEVANTADORES = (M, marcas = []) => Promise.all([0, 1, 2, 3, 4, 5].map(i => LEVANTADOR(M, i, marcas[i] ?? {x: (i - 2.5) * 1.35, z: 0})));

// ---------- socios ----------
const PIEL = ['#f3c6a2', '#e3a87e', '#c07f56', '#8a5638', '#f8d5ba', '#a96c48'], PELO = ['#2f2a33', '#6b3e26', '#a8603a', '#e8bd5c', '#c9ccd4', '#8c3b2a', '#3f3a55', '#d9824a'], ROPA = ['#4f8fe0', '#e8505f', '#3fb27f', '#8b6fd6', '#ff9f5a', '#ef6f8e', '#2fb6c4', '#f3f4f8', '#5b6b8c', '#c7d94c'], PANT = ['#2f3548', '#5b6475', '#3d4d86', '#7a4a8a', '#2f6b62'];
// celdas de cada modelo: pelo/piel de la cabeza; piel, remera, pantalón y calzado del cuerpo
const CEL = {
  mini_male_a: {q: ['7,3', '9,3'], pelo: ['1,3'], pc: ['13,3'], piel: ['13,3', '12,3'], rem: ['3,2'], cin: ['11,3'], pan: ['11,2'], zap: ['5,2']},
  mini_male_b: {pelo: ['11,3', '13,3'], pc: ['15,3'], piel: ['14,3', '15,3'], rem: ['9,2'], pan: ['11,2'], zap: ['11,3']},
  mini_male_d: {pelo: ['11,3'], pc: ['15,3'], piel: ['15,3'], rem: ['1,3'], cin: ['9,3'], pan: [], zap: [], x: {'9,2': '#ffffff'}},
  mini_male_e: {q: ['7,3', '9,3'], pelo: ['13,3'], pc: ['15,3'], piel: [], rem: ['9,3'], pan: ['5,2'], zap: ['1,3', '3,3']},
  mini_male_f: {pelo: ['1,3'], pc: ['11,3'], piel: ['11,3'], rem: ['3,2'], pan: ['15,3'], zap: ['3,3'], cin: ['1,3']},
  mini_female_c: {pelo: ['3,3'], pc: ['11,3'], piel: ['11,3', '10,3'], rem: ['11,2'], cin: ['9,2'], pan: ['9,3', '3,3'], zap: ['15,3'], vin: ['9,2']},
  mini_female_d: {pelo: ['11,3'], pc: ['15,3'], piel: ['15,3'], rem: ['3,3'], cin: ['9,3'], pan: [], zap: ['1,3']},
  mini_female_e: {pelo: ['1,3'], pc: ['15,3'], piel: ['11,2'], rem: ['9,3', '7,3'], cin: ['11,3'], pan: ['1,3'], zap: []},
  mini_female_f: {pelo: ['13,3', '11,3'], pc: ['15,3', '15,2'], piel: ['15,3', '14,3'], rem: ['1,3', '5,2', '7,3'], pan: ['11,2'], zap: ['15,2'], cin: ['3,3']}};
const SM = ['mini_male_a', 'mini_female_c', 'mini_male_f', 'mini_female_e', 'mini_male_b', 'mini_female_f', 'mini_male_d', 'mini_female_d', 'mini_male_e'];
export const SOCIO = (M, i = 0, {expr, vincha, ...o} = {}) => { i = ((i % 16) + 16) % 16; const m = SM[i % 9], c = CEL[m], r = rnd(1000 + i * 77); r(); r(); const de = a => a[Math.floor(r() * a.length) % a.length];
  const piel = de(PIEL), pelo = de(PELO), rem = ROPA[(i * 3 + 1) % ROPA.length], pan = de(PANT), zap = de(['#ffffff', '#e8505f', '#5aa9e6', '#ffd66b']), t = (l, col, x = {}) => Object.fromEntries([...(l ?? []).map(k => [k, col]), ...Object.entries(x)]);
  return persona04(M, m, {quitar: c.q, estilo: {ceja: oscuroHex(pelo), pestanas: m.includes('female')}, expr: expr ?? ['feliz', 'canchera', 'feliz', 'wow'][i % 4], h: 1.42 + r() * .2, ...o,
    tinte: {c: {...t(c.pelo, pelo), ...t(c.pc, piel), ...t(c.vin, ROPA[(i + 5) % 7])}, b: {...t(c.zap, zap), ...t(c.pan, pan), ...t(c.cin, oscuroHex(rem)), ...t(c.rem, rem, c.x), ...t(c.piel, piel)}}}).then(p => { if ((vincha ?? i % 3 === 0) && !c.vin) vinchaFina(M, p, ROPA[(i + 4) % 7]); return p }) };
const oscuroHex = h => { const n = parseInt(h.slice(1), 16); return '#' + [n >> 16, n >> 8 & 255, n & 255].map(v => Math.round(v * .68).toString(16).padStart(2, '0')).join('') };

// ================= multitud horneada =================
// convierte una persona con esqueleto (con sus accesorios) en geometría con colores por vértice, cuadro por cuadro de la animación
function horno(M, p) { const {THREE} = M, ent = p.userData.ent, mx = ent.mx; ent.mx = null; const v = new THREE.Vector3(), col = new THREE.Color(), pix = new Map();
  const datos = img => pix.get(img) ?? (() => { const cv = document.createElement('canvas'); cv.width = img.width; cv.height = img.height; const c = cv.getContext('2d'); c.drawImage(img, 0, 0); const r = {w: img.width, h: img.height, d: c.getImageData(0, 0, img.width, img.height).data}; pix.set(img, r); return r })();
  const piezas = [], rasgos = p.userData._cara?.[1]; p.traverse(m => { if (m.isMesh && m !== rasgos) piezas.push(m) });
  const fijo = new Map();   // colores e índices no cambian entre cuadros
  const prep = m => { if (fijo.has(m)) return fijo.get(m); const g = m.geometry, n = g.attributes.position.count, C = new Float32Array(n * 3), mp = m.material.map, d = mp && datos(mp.image), uv = g.attributes.uv, mc = m.material.color;
    for (let i = 0; i < n; i++) { if (d) { const q = (Math.min(d.h - 1, uv.getY(i) * d.h | 0) * d.w + Math.min(d.w - 1, uv.getX(i) * d.w | 0)) * 4; col.setRGB(d.d[q] / 255, d.d[q + 1] / 255, d.d[q + 2] / 255, THREE.SRGBColorSpace).multiply(mc) } else col.copy(mc); C[i * 3] = col.r; C[i * 3 + 1] = col.g; C[i * 3 + 2] = col.b }
    const ix = g.index ? [...g.index.array] : [...Array(n).keys()]; const f = {n, C, ix}; fijo.set(m, f); return f };
  const nm = new THREE.Matrix3();
  function cuadro(clip, t) { mx.stopAllAction(); const a = mx.clipAction(clip); a.play(); mx.setTime(t); p.updateMatrixWorld(true); p.traverse(m => m.isSkinnedMesh && m.skeleton.update());
    const L = rasgos ? [...piezas, rasgos] : piezas, F = L.map(m => m === rasgos ? {n: 4, C: new Float32Array(12).fill(1), ix: [...rasgos.geometry.index.array]} : prep(m)), N = F.reduce((s, f) => s + f.n, 0), pos = new Float32Array(N * 3), nor = new Float32Array(N * 3), co = new Float32Array(N * 3), uv = new Float32Array(N * 2), idx = []; let b = 0, corte = 0;
    L.forEach((m, k) => { const f = F[k], g = m.geometry; if (m === rasgos) { corte = idx.length; for (let i = 0; i < 4; i++) { uv[(b + i) * 2] = g.attributes.uv.getX(i); uv[(b + i) * 2 + 1] = g.attributes.uv.getY(i) } }
      const NA = g.attributes.normal; nm.getNormalMatrix(m.matrixWorld);
      for (let i = 0; i < f.n; i++) { if (m.isSkinnedMesh) m.getVertexPosition(i, v); else v.fromBufferAttribute(g.attributes.position, i); v.applyMatrix4(m.matrixWorld); v.toArray(pos, (b + i) * 3); if (!m.isSkinnedMesh) { v.fromBufferAttribute(NA, i).applyMatrix3(nm).normalize(); v.toArray(nor, (b + i) * 3) } }
      if (m.isSkinnedMesh) { const tg = new THREE.BufferGeometry(); tg.setAttribute('position', new THREE.BufferAttribute(pos.slice(b * 3, (b + f.n) * 3), 3)); tg.setIndex(f.ix); tg.computeVertexNormals(); nor.set(tg.attributes.normal.array, b * 3) }
      co.set(f.C, b * 3); for (const i of f.ix) idx.push(i + b); b += f.n });
    const G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.BufferAttribute(pos, 3)); G.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); G.setAttribute('color', new THREE.BufferAttribute(co, 3)); G.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); G.setIndex(idx);
    if (rasgos) { G.addGroup(0, corte, 0); G.addGroup(corte, idx.length - corte, 1) } G.computeBoundingSphere(); return G }
  const memo = {}; return {geo(anim, t) { const clip = ent.g.animations.find(a => a.name === anim) ?? ent.g.animations.find(a => a.name === 'idle'), n = Math.max(1, Math.min(24, Math.round(clip.duration * 24))), k = ((Math.floor(t / clip.duration * n) % n) + n) % n; return memo[anim + k] ??= cuadro(clip, (k + .001) / n * clip.duration) }} }

const nuevoFuera = M => new M.THREE.Group();
async function moldes(M, n, expr) { const C = M._moldes04 ??= {}; const L = []; for (let i = 0; i < n; i++) L.push(C[i + expr] ??= (async () => { const p = await SOCIO(M, i, {expr, parent: nuevoFuera(M)}); const cara = p.userData._cara[1].material; return {h: horno(M, p), cara} })()); return Promise.all(L) }
export async function multitud(M, n = 44, {semilla = 5, expr = ['feliz', 'wow', 'canchera', 'preocupada'], variantes = 16, sombra = true, parent} = {}) {
  const K = kit(M), {THREE} = M, root = K.grupo(0, 0, 0, {parent}), r = rnd(semilla), mat = new THREE.MeshStandardMaterial({vertexColors: true, roughness: .8}), ex = [].concat(expr), base = await moldes(M, variantes, 'feliz'), carasM = {};
  for (const e of ex) carasM[e] = await matCara(M, e); const lista = [];
  for (let i = 0; i < n; i++) { const b = base[(i * 7 + (r() * 3 | 0)) % variantes], o = new THREE.Mesh(b.h.geo('idle', 0), [mat, carasM[ex[i % ex.length]]]); o.castShadow = sombra; o.receiveShadow = true; root.add(o); lista.push({o, b, anim: 'idle', fase: r() * 3, vel: .92 + r() * .16, expr: ex[i % ex.length]}) }
  const faltan = {}; K.tick(t => { for (const p of lista) { if (!p.o.visible) continue; p.o.geometry = p.b.h.geo(p.anim, Math.max(0, t * p.vel + p.fase)); const c = carasM[p.expr] ?? carasM[ex[0]]; if (p.o.material[1] !== c) p.o.material = [mat, c] } });
  return {lista, root, async expresiones(...L) { for (const e of L) carasM[e] ??= await matCara(M, e) }} }
async function matCara(M, e) { const C = M._matcara04 ??= {}; return C[e] ??= (async () => (await SOCIO(M, 1, {expr: e, parent: nuevoFuera(M)})).userData._cara[1].material)() }
export const poner = (p, {x, y, z, ry, anim, expr} = {}) => { const q = p.o.position; q.set(x ?? q.x, y ?? q.y, z ?? q.z); if (ry !== undefined) p.o.rotation.y = ry; if (anim) p.anim = anim; if (expr) p.expr = expr; p.o.visible = true; return p };
export const ubicar = (g, marcas) => g.lista.forEach((p, i) => marcas[i] ? poner(p, {y: 0, ...marcas[i]}) : p.o.visible = false);
// entran por la puerta de a uno, corriendo, y frenan en su marca. via: puntos intermedios opcionales [[x,z],…]. Las marcas más lejanas entran primero
export function estampida(g, {puerta = [0, 0], hasta = [], t0 = 0, dt = .12, vel = 4.2, afuera = [-3, 0], via = []} = {}) { const orden = hasta.map((m, i) => [Math.hypot(m.x - puerta[0], m.z - puerta[1]), i]).sort((a, b) => b[0] - a[0]).map(q => q[1]);
  const R = orden.map((im, k) => { const m = hasta[im], j = ((k * 37) % 10 / 10 - .45) * .9, pts = [[puerta[0] + afuera[0], puerta[1] + afuera[1] + j], [puerta[0], puerta[1] + j], ...via.map(v => [v[0], v[1] + j]), [m.x, m.z]], L = [0]; for (let i = 1; i < pts.length; i++) L.push(L[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1])); return {m, pts, L, t0: t0 + k * dt} });
  return t => R.forEach((q, k) => { const p = g.lista[k]; if (!p) return; const s = (t - q.t0) * vel; if (s < 0) { p.o.visible = false; return } const F = q.L[q.L.length - 1];
    if (s >= F) return poner(p, {y: 0, anim: 'idle', ...q.m}); let i = 1; while (q.L[i] < s) i++; const u = (s - q.L[i - 1]) / (q.L[i] - q.L[i - 1]), a = q.pts[i - 1], b = q.pts[i]; poner(p, {x: lerp(a[0], b[0], u), y: 0, z: lerp(a[1], b[1], u), ry: Math.atan2(b[0] - a[0], b[1] - a[1]), anim: 'sprint'}) }) }
// siluetas dormidas: instancias traslúcidas sin cara, solo los ojos cerrados se dibujan aparte
export async function fantasmas(M, marcas, {color = '#7fb8ff', op = .5, variantes = 5} = {}) { const K = kit(M), {THREE} = M, root = K.grupo(), base = await moldes(M, variantes, 'dormida'), partes = [], o = new THREE.Object3D(), por = {};
  marcas.forEach((m, i) => (por[(i * 3 % variantes) + '|' + (m.anim ?? 'sit')] ??= []).push({...m, i}));
  const mt = new THREE.MeshStandardMaterial({color, emissive: color, emissiveIntensity: .28, transparent: true, opacity: op, roughness: 1}), mc = base[0].cara.clone(); mc.opacity = .85; mc.depthWrite = false; mc.polygonOffset = true; mc.polygonOffsetFactor = -1;
  for (const [k, L] of Object.entries(por)) { const [v, an] = k.split('|'), G = base[+v].h.geo(an, .3), im = new THREE.InstancedMesh(G, [mt, mc], L.length); im.frustumCulled = false; im.castShadow = im.receiveShadow = false; im.renderOrder = 3; root.add(im); partes.push([im, L]) }
  let f = 1; K.tick(t => { for (const [im, L] of partes) { L.forEach((m, j) => { const u = ease(u01(f * 1.25 - (m.i % 17) / 17 * .25, 0, 1)), re = 1 + Math.sin(t * 1.7 + m.i * .7) * .018; o.position.set(m.x, (m.y ?? 0) + (1 - u) * .35, m.z); o.rotation.y = m.ry ?? 0; o.scale.set(u, u * re, u).multiplyScalar(m.s ?? 1); if (u < .01) o.scale.setScalar(0); o.updateMatrix(); im.setMatrixAt(j, o.matrix) }); im.instanceMatrix.needsUpdate = true; im.visible = f > 0 } });
  return {root, mostrar(v) { f = v }} }

// ================= Kyle en la tablet =================
export async function tabletKyle(M, {x = 0, y = 0, z = 0, ry = 0, s = 1, parent, expr = 'feliz', exprs, tramos = [[0, 'interact-right']], fondo = '#ffcf6b'} = {}) { const {THREE} = M, K = kit(M), S2 = new THREE.Scene();
  S2.background = new THREE.Color(fondo); S2.add(new THREE.HemisphereLight('#ffffff', '#c9a98a', 1.5)); const l = new THREE.DirectionalLight('#fff3dc', 1.7); l.position.set(-2, 3, 4); S2.add(l);
  const kyle = await KYLE(M, {tramos, parent: S2, expr}), f = exprs ? caras(M, kyle, exprs) : e => cara(M, kyle, e);
  // oficina de fondo: anillo de luz, planta, cuadro
  for (const [w, h, c, px, py, pz] of [[3.4, .5, '#ff9f5a', 0, .3, -1.6], [.7, .9, '#7a52d6', 1.05, 1.5, -1.55], [.55, .7, '#39d0a0', -1.1, 1.35, -1.55]]) K.rb(w, h, .06, c, px, py, pz, {parent: S2, rad: .03}); K.to(.36, .035, K.mat('#ffffff', {e: '#ffffff', ei: 1.2}), -1.1, 1.0, -1.3, {parent: S2});
  const rt = new THREE.WebGLRenderTarget(744, 504, {samples: 4}); const c2 = new THREE.PerspectiveCamera(26, 744 / 504, .1, 20); c2.position.set(0, 1.2, 3.5); c2.lookAt(0, .98, 0);
  const g = K.grupo(x, y, z, {ry, s, parent}); const c = K.grupo(0, .03, 0, {parent: g, rx: -.12}); K.rb(.68, .48, .03, '#22252f', 0, .25, 0, {parent: c, rad: .028}); K.pl(.62, .42, new THREE.MeshBasicMaterial({map: rt.texture}), 0, .25, .0185, {parent: c}); K.sp(.007, '#59627a', 0, .478, .0155, {parent: c, seg: 8}); K.rb(.34, .05, .16, '#9aa3b2', 0, .025, -.03, {parent: g, rad: .015}); K.rb(.08, .26, .02, '#9aa3b2', 0, .15, -.055, {parent: g, rad: .008, rx: .18});
  // la textura se dibuja después de actualizar la animación de Kyle y antes del cuadro principal
  const e = kyle.userData.ent, upd0 = e.upd; e.upd = (t, o) => { upd0?.(t, o); const antes = M.R.getRenderTarget(), au = M.R.shadowMap.autoUpdate; M.R.shadowMap.autoUpdate = false; M.R.setRenderTarget(rt); M.R.render(S2, c2); M.R.setRenderTarget(antes); M.R.shadowMap.autoUpdate = au };
  return {g, kyle, expr: f, escena: S2, camara: c2} }

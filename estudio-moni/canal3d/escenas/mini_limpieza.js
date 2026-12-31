// Miniaturas EP06 (limpieza de casas, Louisville). ?toma=A..F: seis bocetos de "TÚ contra GAIL, que se ríe".
//   A TÚ seria con el balde, Gail a carcajadas · B TÚ en shock con el rociador sobre el mármol, Gail riéndose
//   C primeros planos cara a cara · D TÚ con los cinco billetes · E vereda: TÚ y Gail delante del auto · F Gail en su escritorio
import {Q, camaraMini} from './mini_comun.js';
import {kit, TU, GAIL, setAgencia, setLois, setVereda, rociador, balde, billete100, linterna, enMano, cara} from './ep06_comun.js';
export {opciones} from './mini_comun.js';

// carcajada: ojos cerrados en arco, cejas altas y la boca bien abierta (se ve grande en el celular)
function risa(M, o) { const r = cara(M, o, 'feliz'); const tx = r.rasgos.material.map, c = tx.image.getContext('2d'), X = x => (x + .15) * 2000, Y = y => (.215 - y) * 2000, R = v => v * 2000;
  c.clearRect(0, 0, tx.image.width, tx.image.height); c.lineCap = 'round'; c.strokeStyle = '#2a2230'; c.lineWidth = R(.014);
  for (const s of [-1, 1]) { c.beginPath(); c.moveTo(X(s * .072 - .034), Y(.128)); c.quadraticCurveTo(X(s * .072), Y(.178), X(s * .072 + .034), Y(.128)); c.stroke();
    c.fillStyle = '#6b4a40'; c.save(); c.translate(X(s * .074), Y(.195)); c.rotate(s * .12); c.fillRect(R(-.028), R(-.006), R(.056), R(.012)); c.restore();
    c.fillStyle = 'rgba(255,100,120,.6)'; c.beginPath(); c.ellipse(X(s * .115), Y(.085), R(.026), R(.016), 0, 0, 7); c.fill() }
  c.fillStyle = '#5e1522'; c.beginPath(); c.moveTo(X(-.075), Y(.098)); c.lineTo(X(.075), Y(.098)); c.bezierCurveTo(X(.07), Y(.0), X(-.07), Y(.0), X(-.075), Y(.098)); c.fill();
  c.fillStyle = '#fff'; c.fillRect(X(-.062), Y(.097), R(.124), R(.016)); c.fillStyle = '#ff7f95'; c.beginPath(); c.ellipse(X(0), Y(.039), R(.034), R(.015), 0, 0, 7); c.fill(); tx.needsUpdate = true }
const pose = (o, f) => { const e = o.userData.ent, prev = e.upd; e.upd = (t, ob) => { prev?.(t, ob); f(n => o.getObjectByName(n)) } };

export default async function (M) {
  const t = Q.get('toma') || 'A', K = kit(M);
  let z0 = 1.3, y0 = 0;
  if (t === 'B') await setLois(M, {manchas: 1});
  else if (t === 'E') { await setVereda(M, {hora: 'manana', auto: 'tu', iman: 'tu'}); z0 = 1.2; y0 = .03 }
  else await setAgencia(M, {credencial: false, papeles: 6});
  if (t === 'B') z0 = 1.15;
  const sep = t === 'C' ? .52 : t === 'B' ? .95 : .82;
  const yo = await TU(M, {x: -sep, y: y0, z: z0, ry: t === 'C' ? .35 : .2, h: 1.55, expr: {A: 'preocupada', B: 'shock', C: 'canchera', D: 'canchera', E: 'canchera', F: 'shock'}[t], tramos: [[0, 'idle']]});
  const gail = await GAIL(M, {x: sep, y: y0, z: t === 'C' ? z0 - .1 : z0, ry: t === 'C' ? -.35 : -.28, h: t === 'F' ? 1.7 : 1.62, expr: 'feliz', tramos: [[0, 'idle']]});
  risa(M, gail);
  pose(gail, n => { n('head').rotation.set(-.14, 0, .12); n('arm-right').rotation.set(-1.45, 0, .15); n('arm-left').rotation.set(t === 'F' ? -1.45 : -.35, 0, t === 'F' ? -.15 : .45) });
  const mano = (x, y, z, f) => { const g = K.grupo(x, y, z); f(g); return g };
  if (t === 'A' || t === 'C' || t === 'E') { pose(yo, n => n('arm-left').rotation.set(-1.1, 0, .3)); balde(K, {x: -sep + .46, y: y0 + .5, z: z0 + .42, s: t === 'C' ? .85 : 1}) }
  if (t === 'B') { pose(yo, n => n('arm-left').rotation.set(-1.4, 0, .25)); rociador(K, {x: -sep + .45, y: .78, z: z0 + .5, s: 1.7, etiqueta: null}) }
  if (t === 'D' || t === 'F') { pose(yo, n => n('arm-left').rotation.set(-1.3, 0, .3)); for (let i = 0; i < 5; i++) { const b = billete100(K, {x: -sep + .5 + (i - 2) * .06, y: .93 + i * .012, z: z0 + .42 + i * .004, s: 1.25}); b.rotation.set(1.35, 0, (i - 2) * -.28) } }
  for (const [x, i] of [[-sep, 1.1], [sep, 1.0]]) { const l = new M.THREE.PointLight('#fff1dc', i, 5, 1.3); l.position.set(x, 1.85, z0 + 1.5); M.S.add(l) }
  const C = t === 'C', d = C ? 2.9 : 3.7, my = y0 + (C ? 1.34 : 1.33);
  return {dur: 4, camara: camaraMini(M, {pos: [0, y0 + (t === 'B' ? 2.25 : 1.6), z0 + d], mira: [0, my - (t === 'B' ? .06 : 0), z0], foco: [0, y0 + 1.15, z0 + .2], fov: 33, apertura: .0012, maxblur: .008})} }

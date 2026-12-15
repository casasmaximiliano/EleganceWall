// Base común de las escenas de marca y miniaturas (escenas/marca_*.js, escenas/mini_*.js).
// - Tamaño del lienzo por URL: plano.html?esc=mini_heladeria&W=1920&H=1080  (cada escena hace `export {opciones} from './mini_comun.js'`)
// - Q: parámetros de la URL (toma, emo, etc.)
// - camaraMini: cámara de miniatura con tilt-shift fuerte (apertura amplia) y foco en el personaje
// - cara: cejas / lágrima / mejillas 3D pegadas al hueso de la cabeza (la cara del modelo Kenney es fija)
export const Q = new URLSearchParams(location.search);
export const opciones = {W: +(Q.get('W') || 1920), H: +(Q.get('H') || 1080)};
export const qn = (k, d) => Q.has(k) ? +Q.get(k) : d;

// pos/mira: [x,y,z]. foco: [x,y,z] (punto nítido). apertura: .002 suave · .005 diorama marcado · .008 extremo
export function camaraMini(M, {pos, mira, foco = mira, fov = 30, apertura = .0045, maxblur = .014}) {
  const {cam} = M; cam.fov = fov; cam.aspect = M.W / M.H; cam.updateProjectionMatrix();
  M.foco.set(...foco);
  if (M.dof) { M.dof.uniforms.aperture.value = apertura; M.dof.uniforms.maxblur.value = maxblur }
  return () => { cam.position.set(...pos); cam.lookAt(...mira) } }

// Expresiones extra sobre la cara (unidades nativas del modelo, cabeza ≈ .4 de ancho, cara en z ≈ .2)
export function cara(M, o, {cejas = null, lagrima = false, mejillas = false, sudor = false} = {}) {
  const {THREE} = M; const head = o.getObjectByName('head'); if (!head) return;
  const mat = c => new THREE.MeshStandardMaterial({color: c, roughness: .6});
  const add = (geo, c, x, y, z, rz = 0) => { const m = new THREE.Mesh(geo, mat(c)); m.position.set(x, y, z); m.rotation.z = rz; head.add(m); return m };
  // cejas: 'triste' (caen hacia afuera), 'enojo' (caen hacia adentro), 'sorpresa' (altas)
  if (cejas) { const g = new THREE.BoxGeometry(.075, .016, .01); const a = {triste: .38, enojo: -.4, sorpresa: 0}[cejas] ?? 0, dy = cejas === 'sorpresa' ? .035 : 0;
    for (const s of [-1, 1]) add(g, '#7a3b22', s * .075, .215 + dy, .205, s * a) }
  if (lagrima) { const m = new THREE.Mesh(new THREE.SphereGeometry(.018, 16, 10), new THREE.MeshStandardMaterial({color: '#6cc8ff', roughness: .1, emissive: '#3aa0e0', emissiveIntensity: .4}));
    m.scale.set(1, 1.5, .6); m.position.set(.1, .12, .207); head.add(m) }
  if (sudor) { const m = new THREE.Mesh(new THREE.SphereGeometry(.02, 16, 10), new THREE.MeshStandardMaterial({color: '#9fdcff', roughness: .1})); m.scale.set(1, 1.5, .6); m.position.set(-.17, .26, .16); head.add(m) }
  if (mejillas) { const g = new THREE.CircleGeometry(.028, 20); for (const s of [-1, 1]) { const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({color: '#ff8fa0', transparent: true, opacity: .55})); m.position.set(s * .12, .1, .206); head.add(m) } }
}

// prop en la mano (sigue la animación). El brazo de los mini_* va por -x del hueso (derecho) / +x (izquierdo); el puño está en |x|≈.25.
// f(g) arma el objeto en unidades nativas del modelo (alto total ≈ .62), con y hacia arriba en la pose idle.
export function enMano(M, o, f, {lado = 'right', x = .25, y = .04, z = .03} = {}) {
  const arm = o.getObjectByName('arm-' + lado); if (!arm) return; const g = new M.THREE.Group(); g.position.set(lado === 'right' ? -x : x, y, z); arm.add(g); f(g); return g }

// ===== Cara dibujada (reemplaza ojos y boca del modelo Kenney por una cara expresiva) =====
// expr: 'feliz' (ojos grandes con brillo + boca abierta) · 'wow' (ojos enormes + boca O) · 'triste' (cejas caídas, lágrimas, puchero)
//       'shock' (pupilas chicas, boca abierta temblorosa) · 'canchera' (guiño + sonrisa de costado)
// Calibrado para mini_* de Kenney: cara frontal en z≈.162 del hueso 'head', piel x∈[-.148,.147], y∈[.012,.21].
const FX0 = -.15, FY1 = .215, FW = .3, FH = .21, PX = 2000;
export function caraDibujada(M, o, expr = 'feliz', {lagrimas3d = true} = {}) {
  const {THREE} = M; const head = o.getObjectByName('head'), hm = o.getObjectByName('head-mesh'); if (!head || !hm) return;
  // 1) parche de piel con el mismo material y el UV de la piel (vértice frontal del mentón)
  const g = hm.geometry, pos = g.attributes.position, nor = g.attributes.normal, uv = g.attributes.uv, v = new THREE.Vector3();
  o.updateMatrixWorld(true); const inv = new THREE.Matrix4().copy(head.matrixWorld).invert(); let best = [.03, .6]; const cnt = {};
  for (let i = 0; i < pos.count; i++) { if (nor.getZ(i) < .9) continue; hm.getVertexPosition(i, v); v.applyMatrix4(hm.matrixWorld).applyMatrix4(inv);
    if (Math.abs(v.z - .162) > .004 || Math.abs(v.x) > .16 || v.y < 0 || v.y > .22) continue; const k = uv.getX(i).toFixed(4) + ',' + uv.getY(i).toFixed(4); cnt[k] = (cnt[k] || 0) + 1 }
  // la piel = el candidato más saturado del colormap (los ojos/boca del modelo son grises)
  const img = hm.material.map?.image; if (img) { const cc = document.createElement('canvas'); cc.width = img.width; cc.height = img.height; const x2 = cc.getContext('2d'); x2.drawImage(img, 0, 0); let ms = -1;
    for (const k of Object.keys(cnt)) { const [a, b2] = k.split(',').map(Number); const d = x2.getImageData(Math.min(img.width - 1, a * img.width | 0), Math.min(img.height - 1, b2 * img.height | 0), 1, 1).data;
      const sat = Math.max(d[0], d[1], d[2]) - Math.min(d[0], d[1], d[2]); if (sat > ms) { ms = sat; best = [a, b2] } } }
  const pg = new THREE.PlaneGeometry(.284, .19); const u = pg.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, best[0], best[1]);
  const parche = new THREE.Mesh(pg, hm.material); parche.position.set(0, .112, .1635); head.add(parche);
  // 2) rasgos en canvas (transparente)
  const cv = document.createElement('canvas'); cv.width = FW * PX; cv.height = FH * PX; const c = cv.getContext('2d');
  const X = x => (x - FX0) * PX, Y = y => (FY1 - y) * PX, R = r => r * PX;
  const TINTA = '#2a2230';
  const ojo = (x, y, rx, ry, {brillo = true, mira = 0} = {}) => { c.fillStyle = TINTA; c.beginPath(); c.ellipse(X(x), Y(y), R(rx), R(ry), 0, 0, 7); c.fill();
    if (brillo) { c.fillStyle = '#fff'; c.beginPath(); c.ellipse(X(x + rx * .28 + mira), Y(y + ry * .35), R(rx * .42), R(ry * .4), 0, 0, 7); c.fill(); c.beginPath(); c.arc(X(x - rx * .35 + mira), Y(y - ry * .45), R(rx * .18), 0, 7); c.fill() } };
  const ceja = (x, y, ang, w = .05) => { c.save(); c.translate(X(x), Y(y)); c.rotate(-ang); c.fillStyle = '#7a3b22'; c.beginPath(); c.roundRect(R(-w / 2), R(-.007), R(w), R(.014), R(.007)); c.fill(); c.restore() };
  const rubor = () => { c.fillStyle = 'rgba(255,110,130,.55)'; for (const s of [-1, 1]) { c.beginPath(); c.ellipse(X(s * .112), Y(.083), R(.026), R(.014), 0, 0, 7); c.fill() } };
  c.lineCap = 'round'; c.lineJoin = 'round';
  if (expr === 'feliz' || expr === 'wow') {
    const big = expr === 'wow' ? 1.18 : 1;
    for (const s of [-1, 1]) { ojo(s * .072, .142, .03 * big, .038 * big); ceja(s * .072, .198, s * -.18) }
    rubor();
    if (expr === 'feliz') { c.fillStyle = '#7a1f2e'; c.beginPath(); c.moveTo(X(-.05), Y(.088)); c.quadraticCurveTo(X(0), Y(.082), X(.05), Y(.088)); c.quadraticCurveTo(X(.045), Y(.035), X(0), Y(.032)); c.quadraticCurveTo(X(-.045), Y(.035), X(-.05), Y(.088)); c.fill();
      c.fillStyle = '#ff7f95'; c.beginPath(); c.ellipse(X(0), Y(.045), R(.024), R(.012), 0, 0, 7); c.fill(); c.fillStyle = '#fff'; c.fillRect(X(-.036), Y(.087), R(.072), R(.011)) }
    else { c.fillStyle = '#7a1f2e'; c.beginPath(); c.ellipse(X(0), Y(.058), R(.022), R(.028), 0, 0, 7); c.fill() } }
  if (expr === 'triste') {
    for (const s of [-1, 1]) { ojo(s * .072, .135, .029, .034, {mira: 0}); c.fillStyle = 'rgba(120,200,255,.85)'; c.beginPath(); c.ellipse(X(s * .072), Y(.112), R(.03), R(.009), 0, 0, 7); c.fill(); ceja(s * .068, .19, s * -.42, .056) }
    c.strokeStyle = TINTA; c.lineWidth = R(.011); c.beginPath(); c.moveTo(X(-.035), Y(.048)); c.quadraticCurveTo(X(-.018), Y(.072), X(0), Y(.064)); c.quadraticCurveTo(X(.018), Y(.072), X(.035), Y(.048)); c.stroke();
    c.fillStyle = 'rgba(100,190,255,.9)'; for (const s of [-1, 1]) { c.beginPath(); c.roundRect(X(s * .072 - .012), Y(.112), R(.024), R(.09), R(.012)); c.fill() } }
  if (expr === 'shock') {
    for (const s of [-1, 1]) { c.fillStyle = '#fff'; c.strokeStyle = TINTA; c.lineWidth = R(.007); c.beginPath(); c.ellipse(X(s * .072), Y(.14), R(.034), R(.04), 0, 0, 7); c.fill(); c.stroke(); c.fillStyle = TINTA; c.beginPath(); c.arc(X(s * .072), Y(.14), R(.011), 0, 7); c.fill(); ceja(s * .072, .205, s * -.1) }
    c.fillStyle = '#7a1f2e'; c.beginPath(); c.ellipse(X(0), Y(.055), R(.03), R(.035), 0, 0, 7); c.fill() }
  if (expr === 'canchera') {
    ojo(-.072, .142, .03, .038); c.strokeStyle = TINTA; c.lineWidth = R(.012); c.beginPath(); c.moveTo(X(.045), Y(.14)); c.quadraticCurveTo(X(.072), Y(.165), X(.1), Y(.14)); c.stroke();
    ceja(-.072, .2, .15); ceja(.072, .19, -.05); rubor(); c.beginPath(); c.moveTo(X(-.04), Y(.075)); c.quadraticCurveTo(X(.0), Y(.035), X(.05), Y(.08)); c.stroke() }
  const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8;
  const rasgos = new THREE.Mesh(new THREE.PlaneGeometry(FW, FH), new THREE.MeshStandardMaterial({map: tx, transparent: true, alphaTest: .05, roughness: .35, depthWrite: false}));
  rasgos.position.set(FX0 + FW / 2, FY1 - FH / 2, .165); head.add(rasgos);
  if (expr === 'triste' && lagrimas3d) { const m = new THREE.MeshStandardMaterial({color: '#7fd0ff', roughness: .05, emissive: '#3aa0e0', emissiveIntensity: .35});
    for (const [x, y] of [[.085, .03], [-.06, .015]]) { const d = new THREE.Mesh(new THREE.SphereGeometry(.017, 16, 10), m); d.scale.set(1, 1.45, .7); d.position.set(x, y, .17); head.add(d) } }
  return {parche, rasgos} }

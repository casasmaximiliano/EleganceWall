// Generador de locales a la calle (fachada, vidriera con interior, puerta, toldo, cartel-ícono). Sin texto.
export function local(M, {x = 0, z = -2.5, ancho = 9, alto = 5.2, fondo = 4, color = '#f4b9c6', toldo = ['#e8505f', '#fff8f0'], marco = '#fff6ef', cartel = null, interior = null} = {}) {
  const {THREE, box, cyl} = M; const G = new THREE.Group(); G.position.set(x, 0, z); M.S.add(G); const o = {parent: G};
  const zf = fondo / 2;   // frente de la fachada (relativo al grupo)
  box(ancho, alto, fondo, color, 0, alto / 2, 0, o);
  box(ancho + .3, .5, fondo + .3, marco, 0, alto + .15, 0, o);
  box(ancho + .1, .5, fondo + .1, new THREE.Color(color).multiplyScalar(.92).getStyle(), 0, .25, 0, o);
  const vw = ancho * .58, vx = -ancho * .155, zv = zf + .85;
  const vidrio = new THREE.MeshPhysicalMaterial({color: '#bfe6f5', roughness: .05, transparent: true, opacity: .1, metalness: .1});
  box(vw, 2.6, .06, vidrio, vx, 2.1, zv, o);
  box(vw + .1, 2.7, .02, '#fff1e2', vx, 2.1, zf + .02, {...o, x: {emissive: new THREE.Color('#ffe2b8'), emissiveIntensity: .1}});
  box(vw + .2, .12, .9, new THREE.Color(color).multiplyScalar(.9).getStyle(), vx, .74, zf + .45, o);
  for (const dx of [-vw / 2 - .05, vw / 2 + .05]) { box(.12, 2.8, .9, marco, vx + dx, 2.1, zf + .45, o); box(.18, 2.8, .2, marco, vx + dx, 2.1, zv + .05, o) }
  box(vw + .3, .18, .2, marco, vx, .75, zv + .05, o); box(vw + .3, .18, .2, marco, vx, 3.45, zv + .05, o); box(vw + .1, .1, .9, marco, vx, 3.5, zf + .45, o);
  const luz = new THREE.PointLight('#ffd9a0', 14, 8); luz.position.set(vx, 3, zf + .6); G.add(luz);
  const px = ancho * .32; box(1.6, 3, .15, '#8a5a44', px, 1.55, zf + .05, o); box(1.1, 1.6, .05, vidrio, px, 1.95, zf + .14, o); cyl(.07, .5, '#e9c46a', px + .6, 1.5, zf + .2, {...o, m: .8, r: .3});
  const n = Math.round(ancho / .75), sw = ancho / n;
  for (let i = 0; i < n; i++) { const c = toldo[i % 2]; const s = box(sw, .08, 1.9, c, -ancho / 2 + sw / 2 + i * sw, 3.95, zf + .95, o); s.rotation.x = .42; box(sw, .4, .08, c, -ancho / 2 + sw / 2 + i * sw, 3.42, zf + 1.8, o) }
  const ctx = {G, zf, vx, vw, ancho, alto, o};
  if (interior) interior(M, ctx);
  if (cartel) { const g = new THREE.Group(); g.position.set(0, alto + 1.7, zf - .3); G.add(g); cartel(M, g) }
  return ctx;
}
// Carteles-ícono
export const carteles = {
  cucurucho(M, g) { const {cyl, esf} = M; const c = cyl(0, 1.6, '#e3a65b', 0, -.4, 0, {parent: g, r2: .62, seg: 20}); c.rotation.z = Math.PI;
    esf(.62, M.mat('#f7a8c0', {r: .45}), -.35, .55, 0, {parent: g}); esf(.62, M.mat('#fff1d6', {r: .45}), .38, .55, 0, {parent: g}); esf(.62, M.mat('#8a5a44', {r: .45}), 0, 1.1, 0, {parent: g}) },
};
// Interiores vistos por la vidriera
export const interiores = {
  heladeria(M, {zf, vx, vw, o}) { const {box, cyl} = M;
    box(vw - .6, .9, .45, '#fff6ef', vx, 1.25, zf + .45, o);
    for (let i = 0; i < 3; i++) box(vw - .4, .06, .3, '#d9a7b3', vx, 2.3 + i * .45, zf + .15, o);
    for (let i = 0; i < 9; i++) cyl(.12, .3, ['#f7a8c0', '#ffd36b', '#b6e3a8', '#c7a4e8', '#8a5a44'][i % 5], vx - 2 + i * .5, 2.5 + (i % 3) * .45, zf + .15, o);
    ['#f7a8c0', '#fff1d6', '#8a5a44', '#b6e3a8', '#ffd36b', '#c7a4e8'].forEach((c, i) => box(.6, .12, .3, c, vx - 1.8 + i * .72, 1.76, zf + .45, o)) },
};

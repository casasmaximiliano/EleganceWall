// Calle de barrio: suelo, vereda, cordón, calle con líneas y senda peatonal, faroles, árboles y edificios de fondo.
export async function calle(M, {largo = 80, edificios = true, autos = true, arboles = true} = {}) {
  const {box, cyl, esf, put, THREE, S} = M;
  box(200, .2, 200, '#c9b79c', 0, -.1, 0, {cast: false});
  box(largo, .25, 7, '#d9cdb8', 0, .02, 1.5, {cast: false});
  box(largo, .3, .35, '#bdb3a3', 0, .05, 5.1, {cast: false});
  box(largo, .1, 10, '#4b4f5c', 0, -.02, 10.3, {cast: false});
  for (let i = -largo / 2; i < largo / 2; i += 4) box(2, .02, .25, '#f3efe6', i, .04, 10.3, {cast: false});
  for (let i = 0; i < 7; i++) box(.7, .02, 8, '#f3efe6', 10 + i * 1.3, .04, 10.3, {cast: false});
  for (let i = -largo / 2; i < largo / 2; i += 2) box(.05, .01, 7, '#bfae94', i, .15, 1.5, {cast: false});
  for (const x of [-15, 5.5, 25]) { cyl(.09, 4.6, '#3d4452', x, 2.45, 4.6); box(.9, .08, .08, '#3d4452', x + .4, 4.7, 4.6);
    esf(.22, new THREE.MeshStandardMaterial({color: '#fff3c9', emissive: '#ffd27a', emissiveIntensity: .6}), x + .8, 4.55, 4.6) }
  const P = [];
  if (edificios) P.push(put('building_b', {x: -11, z: -4, h: 9, tint: '#ffd8a8'}), put('building_f', {x: 11.5, z: -4, h: 11, tint: '#b9dcf2'}),
    put('building_e', {x: 22, z: -5, h: 7, tint: '#cdeccb'}), put('building_d', {x: -21, z: -5, h: 8, tint: '#f6c9a0'}),
    put('skyscraper_a', {x: 4, z: -24, h: 26}), put('skyscraper_c', {x: -16, z: -28, h: 30}));
  if (arboles) P.push(put('tree_oak', {x: -6.5, z: 4.2, h: 4.2}), put('tree_oak', {x: -18, z: 4.2, h: 4.4}), put('tree_oak', {x: 7, z: 4.2, h: 4.6, ry: 1}), put('tree_fat', {x: 17, z: 4.2, h: 4}));
  if (autos) P.push(put('sedan', {x: -9, z: 8.2, h: 1.5, ry: Math.PI / 2}), put('taxi', {x: 16, z: 12.3, h: 1.6, ry: -Math.PI / 2}),
    put('hatchback_sports', {x: -20, z: 8.3, h: 1.4, ry: Math.PI / 2}));
  await Promise.all(P);
}

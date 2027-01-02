// "TÚ" (YOU): la protagonista de todos los episodios = mini_female_b (pelo naranja con rodetes, remera amarilla).
// Se reconoce siempre por: el modelo, la remera amarilla y el pañuelo turquesa al cuello (marca personal, nunca cambia).
// Cada negocio le suma accesorios (delantal, gorra, visera, gorro de papel, saco...) pegados a los huesos del modelo,
// así siguen la animación.  Uso:  const yo = await tu(M, {x, y, z, ry, look: 'helado', tramos: [[0,'idle']]})
import {kit, P} from './kit.js';

export const MODELO_TU = 'mini_female_b';
export const PANUELO = '#2fc0b0';        // turquesa: color propio de TÚ
// Elenco secundario fijo (para continuidad entre episodios)
export const ELENCO = {
  tu: 'mini_female_b', socio: 'mini_male_e', banquero: 'mini_male_d', franquicia: 'mini_female_d', inspector: 'mini_male_c',
  empleado: 'mini_male_a', empleada: 'mini_female_e', clientes: ['mini_female_c', 'mini_female_f', 'mini_male_b', 'mini_male_f', 'mini_male_a', 'mini_female_e'],
  // OJO: mini_female_a lleva un arma en la mano → no usar nunca.
};

// Looks por negocio. Unidades nativas del modelo Kenney (alto total ≈ .62). Colores en paleta.
export const LOOKS = {
  casa: {},
  helado: {delantal: P.rosa, gorro: 'papel', gorroColor: '#ffffff'},
  cafe: {delantal: '#6b4a3a', gorro: 'boina', gorroColor: '#3a3f4b'},
  burger: {delantal: P.rojo, gorro: 'gorra', gorroColor: P.rojo},
  lavadero: {delantal: P.azul, gorro: 'gorra', gorroColor: P.azul, botas: true},
  barberia: {delantal: P.tinta, gorro: null},
  gimnasio: {gorro: 'vincha', gorroColor: P.rojo},
  foodtruck: {delantal: P.verde, gorro: 'gorra', gorroColor: P.manteca},
  kiosco: {delantal: P.lila, gorro: 'visera', gorroColor: P.lila},
  oficina: {saco: '#3b4a6b'},
  // EP06: limpieza de casas. Guantes de goma amarillos y mochila con rociadores (asoman sobre los hombros)
  limpieza: {guantes: '#ffd23f', mochila: '#2f6b62'},
  // EP07: expendedoras. Riñonera llena de monedas y llavero de cinco llaves (colores)
  vending: {rinonera: '#5b3f8f', llavero5: true},
  // EP03: dueña de laundromat. Buzo con capucha abierto (deja ver la remera amarilla), llavero del local en la cadera
  laundromat: {buzo: '#2f6fd0', llavero: true},
};

// pega accesorios a un personaje mini_* ya cargado (sirve también para el elenco)
export function vestir(M, o, look = {}) {
  const K = kit(M); const torso = o.getObjectByName('torso'), cabeza = o.getObjectByName('head'); if (!torso || !cabeza) return o;
  const t = {parent: torso}, c = {parent: cabeza};
  if (look.panuelo) { K.to(.085, .025, look.panuelo, 0, .16, .01, {...t, rx: Math.PI / 2, r: .6, s: [1.15, 1, 1]}); K.co(.035, .07, look.panuelo, .02, .13, .1, {...t, rx: Math.PI + .3, rz: .2}) }
  if (look.delantal) { K.rb(.21, .17, .014, look.delantal, 0, .04, .112, {...t, rad: .005}); K.rb(.14, .09, .014, look.delantal, 0, .15, .108, {...t, rad: .005});
    K.rb(.08, .04, .008, '#ffffff', 0, .05, .121, {...t, rad: .003}); for (const s of [-1, 1]) K.bx(.014, .1, .012, look.delantal, s * .06, .19, .06, {...t, rx: -.35}) }
  if (look.saco) { for (const s of [-1, 1]) K.rb(.085, .18, .014, look.saco, s * .06, .07, .092, {...t, rad: .005}); K.bx(.04, .1, .008, P.rojo, 0, .1, .1, t) }
  if (look.buzo) { const b = look.buzo, bo = new K.THREE.Color(b).offsetHSL(0, 0, -.1).getStyle();
    for (const s of [-1, 1]) { K.rb(.075, .21, .02, b, s * .082, .062, .113, {...t, rad: .007}); K.bx(.008, .2, .006, bo, s * .046, .062, .125, t) }   // delanteros abiertos + cierre
    for (const s of [-1, 1]) K.rb(.03, .21, .2, b, s * .122, .062, .015, {...t, rad: .008});                                              // costados
    K.rb(.26, .21, .03, b, 0, .062, -.1, {...t, rad: .01});                                                                               // espalda
    K.to(.075, .03, b, 0, .2, -.07, {...t, rx: Math.PI / 2 + .5, s: [1.2, 1, 1]}); K.sp(.075, bo, 0, .19, -.12, {...t, s: [1.25, .7, .8], seg: 14});   // capucha caída
    for (const s of [-1, 1]) K.cy(.005, .07, '#ffffff', s * .03, .13, .118, {...t, seg: 6});                                             // cordones
    K.rb(.13, .045, .014, bo, 0, -.005, .119, {...t, rad: .006}) }                                                                            // bolsillo canguro
  if (look.llavero) { const k = K.grupo(.142, -.02, .05, t); K.to(.022, .004, P.acero, 0, 0, 0, {parent: k, m: .8, r: .25});
    for (let i = 0; i < 4; i++) K.rb(.008, .04, .003, [P.dorado, P.acero, P.rosaFuerte, P.cielo][i], -.015 + i * .01, -.035, 0, {parent: k, rz: (i - 1.5) * .25, rad: .0015}) }
  if (look.rinonera) { const r = look.rinonera; K.rb(.275, .032, .232, '#3a2f55', 0, -.002, .004, {...t, rad: .01}); K.rb(.15, .085, .055, r, -.035, -.012, .135, {...t, rad: .024}); K.rb(.12, .008, .008, '#dfe3ea', -.035, .014, .165, {...t, rad: .002}); K.rb(.016, .024, .008, '#dfe3ea', .012, .002, .167, {...t, rad: .002});
    for (const [x, y, z] of [[-.08, .036, .135], [-.045, .043, .145], [-.01, .037, .133], [-.062, .05, .125]]) K.cy(.019, .007, '#f2c23a', x, y, z, {...t, rx: Math.PI / 2 - .25, m: .6, r: .3, seg: 14}) }
  if (look.llavero5) { const k = K.grupo(.125, -.012, .128, t); K.to(.026, .006, P.acero, 0, 0, 0, {parent: k, m: .8, r: .25});
    ['#d8343f', '#f5b83d', '#2fc0b0', '#6b2fbf', '#2f6fd0'].forEach((c, i) => { const a = (i - 2) * .36, g2 = K.grupo(Math.sin(a) * .025, -Math.cos(a) * .025, (i - 2) * .003, {parent: k, rz: a}); K.cy(.014, .008, c, 0, -.012, 0, {parent: g2, rx: Math.PI / 2, seg: 12}); K.rb(.008, .052, .004, '#d7dbe3', 0, -.048, 0, {parent: g2, rad: .0015, m: .8, r: .25}) }) }
  if (look.guantes) for (const s of [-1, 1]) { const a = o.getObjectByName(s < 0 ? 'arm-right' : 'arm-left'); if (!a) continue; const q = {parent: a};
    K.rb(.095, .098, .104, look.guantes, s * .272, .004, .012, {...q, rad: .034, r: .35}); K.rb(.036, .108, .114, '#e8b21e', s * .218, .004, .012, {...q, rad: .012, r: .4}) }
  if (look.mochila) { const m = look.mochila; K.rb(.24, .2, .11, m, 0, .09, -.155, {...t, rad: .035});
    for (const s of [-1, 1]) { K.rb(.028, .17, .014, m, s * .092, .09, .117, {...t, rad: .006}); K.rb(.028, .03, .24, m, s * .092, .18, .0, {...t, rad: .008});
      const x = s * .15; K.cy(.032, .1, s < 0 ? '#e4efb8' : '#9fd8ff', x, .17, -.14, t); K.cy(.014, .03, '#ffffff', x, .235, -.14, t); K.rb(.06, .032, .032, s < 0 ? '#ff6b5e' : '#ffffff', x + s * .012, .26, -.14, {...t, rad: .008}) } }
  // muñequera (EP06, diciembre)
  if (look.munequera) { const a = o.getObjectByName('arm-right'); if (a) { K.rb(.07, .108, .114, '#3d4254', -.215, .004, .012, {parent: a, rad: .016}); K.rb(.02, .114, .12, '#8b93ab', -.215, .004, .012, {parent: a, rad: .004}) } }
  const g = look.gorro, gc = look.gorroColor ?? P.rojo;
  if (g === 'gorra') { K.sp(.2, gc, 0, .31, -.01, {...c, s: [1.06, .42, 1.03], seg: 20}); K.rb(.3, .025, .2, gc, 0, .3, .24, {...c, rad: .012}); K.rb(.36, .05, .2, '#ffffff', 0, .31, -.12, {...c, rad: .02}); K.sp(.022, P.blanco, 0, .395, -.01, c) }
  if (g === 'visera') { K.rb(.42, .06, .4, gc, 0, .25, 0, {...c, rad: .02}); K.rb(.3, .02, .16, gc, 0, .24, .26, {...c, rad: .008}) }
  if (g === 'papel') { K.rb(.36, .11, .34, gc, 0, .36, 0, {...c, rad: .012}); K.rb(.37, .03, .35, P.rosa, 0, .32, 0, {...c, rad: .01}) }
  if (g === 'boina') { K.cy(.2, .07, gc, .02, .35, -.01, {...c, r2: .14, rz: -.12}); K.sp(.018, gc, .03, .4, 0, c) }
  if (g === 'vincha') K.rb(.47, .07, .45, gc, 0, .22, 0, {...c, rad: .025});
  if (look.anteojos) { for (const s of [-1, 1]) K.to(.04, .008, P.tinta, s * .065, .15, .2, c); K.bx(.05, .008, .008, P.tinta, 0, .155, .2, c) }
  return o }

// alto del asiento → y para la animación 'sit' (calibrado con silla de .48)
export const ySentado = asiento => asiento - .18;

// TÚ con el look de un negocio. look: nombre de LOOKS o un objeto propio. Devuelve el Object3D (con .userData.ent)
export async function tu(M, {look = 'casa', h = 1.5, ...o} = {}) {
  const p = await M.persona(MODELO_TU, {h, ...o});
  const L = typeof look === 'string' ? LOOKS[look] : look;
  return vestir(M, p, {panuelo: PANUELO, ...L}) }
// cualquier otro personaje del elenco con accesorios opcionales
export async function extra(M, modelo, {look = null, h = 1.5, ...o} = {}) { const p = await M.persona(modelo, {h, ...o}); return look ? vestir(M, p, look) : p }

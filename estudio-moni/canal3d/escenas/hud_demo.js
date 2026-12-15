// Demo del HUD (31 s) sobre la toma de la heladería: gancho, nivel, caja, recibo, "YOU", callouts, barras, calendario, línea y pregunta final.
// node foto.js "hud_demo&q=media" out/hud_demo 1.5,4,9   ·   &lang=es para la versión en español.
// Números de ejemplo (verificados con Python): 18,000 − 2,400 − 6,800 − 1,900 − 3,200 − 450 = 3,250; +840 = 4,090; 6,300/25,200 = 25 % (−75 %).
import base from './heladeria_calle.js';
import {crearHud, COL} from '../lib/hud.js';

export const GASTOS = [
  {t: 6.6, icon: 'key', label: 'rent', amount: -2400},
  {t: 7.4, icon: 'fridge', label: 'equipment', amount: -6800},
  {t: 8.2, icon: 'supplies', label: 'supplies', amount: -1900},
  {t: 9.0, icon: 'staff', label: 'staff', amount: -3200},
  {t: 9.8, icon: 'power', label: 'power', amount: -450},
  {t: 13.6, icon: 'cone', label: 'sales', amount: 840},
];
export const MESES = [5200, 6100, 5800, 2400, 300, -1500, -2900, -3400, -2600, -600, 1800, 3900];   // jun → may

// arma toda la línea de tiempo del HUD; anclas = {you, vidriera, cartel} (funciones t→{x,y} o puntos fijos)
export function armar(hud, anclas) {
  let saldo = 18000; const keys = [{t: 5.4, v: saldo}];
  for (const g of GASTOS) { saldo += g.amount; keys.push({t: g.t + .45, v: saldo}) }
  hud.caja({t0: 5.4, t1: 28.3, keys});
  hud.recibo({t0: 6.0, t1: 16.0, no: '0001', icon: 'cone', lines: GASTOS, states: [{t: 6.0, mode: 'big', x: 1560, y: 110}, {t: 11.2, mode: 'small'}]});
  hud.etiqueta({t0: 6.2, t1: 11.0, at: anclas.you});
  hud.subtitulos({cues: [
    {t0: 6.0, t1: 8.4, text: {en: 'First, the rent and the machines.', es: 'Primero, el alquiler y las máquinas.'}},
    {t0: 8.4, t1: 11.0, text: {en: 'Then supplies, staff and power.', es: 'Después insumos, personal y luz.'}}]});
  hud.callout({t0: 12.0, t1: 15.8, at: anclas.vidriera, dx: -230, dy: -170, icon: 'cone', value: 840, unit: 'perDay'});
  hud.callout({t0: 12.5, t1: 15.8, at: anclas.cartel, dx: -200, dy: -110, icon: 'power', value: -450, unit: 'perMonth'});
  hud.etiqueta({t0: 12.2, t1: 15.8, mode: 'lower', name: 'you', sub: 4090, at: {x: 90, y: 850}});
  hud.barras({t0: 16.3, t1: 20.2, items: [{v: 25200, icon: 'sun', color: COL.oro}, {v: 6300, icon: 'snow', color: COL.azul}], icon: 'cone', badge: '−75%', w: 760, h: 640, y: 560});
  hud.linea({t0: 23.4, t1: 28.3, y: 560, data: MESES, start: 6, letters: true, draw: [24.0, 27.2], icon: 'up',
    marks: [0, 1, 2].map(m => ({m, icon: 'sun', color: COL.oro})).concat([6, 7, 8].map(m => ({m, icon: 'snow', color: COL.azul})))});
  hud.pregunta({t0: 28.5, amount: 18000, icon: 'cone'});
  hud.calendario({t0: 20.5, dur: 2.6, n: 6, unit: 'months', from: 'sun', to: 'snow'});
  hud.nivel({t0: 3.0, dur: 2.2, n: 1, icon: 'store', sub: '$18,000', of: 5});
  hud.gancho({t0: 0, t1: 2.9, amount: 18000, icon: 'cone', then: ['arrow', 'snow', 'question']});
}

export default async function (M) {
  const esc = await base(M);
  const hud = await crearHud({fecha: '06/01'});
  const V = (x, y, z) => new M.THREE.Vector3(x, y, z);
  armar(hud, {you: hud.ancla3d(V(1.2, 1.95, .9), M.cam), vidriera: hud.ancla3d(V(-1.4, 1.6, .4), M.cam), cartel: hud.ancla3d(V(2.6, 4.2, -.4), M.cam)});
  return {dur: 31, hud, camara: t => esc.camara(Math.min(t, 10))};
}

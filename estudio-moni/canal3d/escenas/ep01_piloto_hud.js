// HUD del piloto EP01 (57 s, tiempo global). Se renderiza aparte con fondo transparente (hud.html) y se superpone a las tomas.
// Montos (ep01_numeros.py): ahorro 60,000 · apertura 45,500 → quedan 14,500 · depósito+1er mes 7,500 · obra 18,000 · vitrina usada 4,500 (nueva 8,500).
// Voz: voz/piloto.wav empieza en t=0.3; los inicios de frase (piloto_tiempos.json + 0.3) están en EDL.
import {crearHud, COL, chip, env, E, pulse} from '../lib/hud.js';

export const DUR = 57;
// toma, inicio global (la duración de cada toma es hasta el inicio de la siguiente)
export const EDL = [['A', 0], ['B', 5.2], ['C', 9.94], ['D', 11.87], ['E', 15.81], ['F1', 17.68], ['F2', 19.7], ['F3', 21.7],
  ['G', 23.73], ['H', 26.94], ['I', 29.3], ['J', 35.69], ['K', 41.2], ['L', 50.06]];

const div = (cls, parent, css = '') => { const d = document.createElement('div'); d.className = cls; d.style.cssText = css; parent.appendChild(d); return d };

// #1 #2 #3: tres costos ocultos, tapados con "?"
function ocultos(hud, {t0, t1, ts}) {
  const box = div('', hud.root, 'position:absolute;left:0;right:0;top:120px;display:flex;justify-content:center;gap:56px;');
  const cs = ts.map((t, i) => { const c = div('', box, 'display:flex;flex-direction:column;align-items:center;gap:10px;');
    const n = div('', c, `font:600 54px HudDisplay;color:${COL.crema};background:${COL.tinta};border-radius:999px;padding:10px 34px;box-shadow:0 10px 0 rgba(0,0,0,.25);`); n.textContent = '#' + (i + 1);
    c.insertAdjacentHTML('beforeend', chip('question', {size: 92, bg: COL.rojo, fg: COL.crema})); return {c, t} });
  hud.add(t => { const e = env(t, t0, t1); box.style.display = e.on ? 'flex' : 'none'; if (!e.on) return;
    for (const {c, t: tc} of cs) { const u = E.outBack(Math.min(1, Math.max(0, (t - tc) / .45))); const out = 1 - e.o;
      c.style.opacity = Math.min(u * 3, 1) * out; c.style.transform = `translateY(${(1 - u) * -60}px) scale(${.6 + .4 * u + .12 * pulse(t - tc - .3, .35)})` } });
}
// píldora inferior "Every number is real · Sources ↓"
function fuentes(hud, {t0, t1}) {
  const p = div('', hud.root, `position:absolute;left:50%;bottom:110px;font:800 44px HudText;color:${COL.tinta};background:${COL.oro};border-radius:999px;padding:16px 40px;box-shadow:0 10px 0 rgba(0,0,0,.25);white-space:nowrap;`);
  p.textContent = hud.lang === 'es' ? 'Cada número es real · Fuentes ↓' : 'Every number is real · Sources ↓';
  hud.add(t => { const e = env(t, t0, t1, .45, .35); p.style.display = e.on ? 'block' : 'none'; const u = E.outBack(e.i);
    p.style.opacity = Math.min(1, e.i * 3) * (1 - e.o); p.style.transform = `translateX(-50%) translateY(${(1 - u) * 80}px)` });
}

export default async function () {
  const hud = await crearHud();
  // ---- cold open
  hud.caja({t0: 5.2, t1: 26.8, keys: [{t: 5.2, v: 60000}, {t: 12.4, v: 14500}], ref: 60000});
  hud.subtitulos({karaoke: false, cues: [
    {t0: 9.94, t1: 11.8, text: {en: 'You open an ice cream shop.', es: 'Abrís una heladería.'}},
    {t0: 12.6, t1: 15.7, text: {en: 'By opening day: $45,500 gone.', es: 'Antes de abrir: $45,500 gastados.'}},
    {t0: 15.85, t1: 17.6, text: {en: "That's not the scary part.", es: 'Y eso no es lo que asusta.'}},
    {t0: 29.4, t1: 32.9, text: {en: "It's April. You sign a lease.", es: 'Es abril. Firmás el alquiler.'}},
    {t0: 33.0, t1: 35.6, text: {en: 'Rent: $2,500 a month.', es: 'Alquiler: $2,500 por mes.'}},
    {t0: 38.6, t1: 41.1, text: {en: 'Deposit + first month: $7,500', es: 'Depósito + primer mes: $7,500'}},
    {t0: 47.15, t1: 50.0, text: {en: 'Plumbing and build-out: $18,000', es: 'Plomería y obra: $18,000'}},
    {t0: 52.3, t1: 56.6, text: {en: 'Used 12-flavor cabinet: $4,500', es: 'Vitrina usada de 12 gustos: $4,500'}}]});
  ocultos(hud, {t0: 17.68, t1: 23.6, ts: [17.85, 19.85, 21.85]});
  fuentes(hud, {t0: 24.0, t1: 26.8});
  // ---- level 1
  hud.caja({t0: 29.3, t1: DUR, keys: [{t: 29.3, v: 60000}, {t: 39.1, v: 52500}, {t: 48.7, v: 34500}, {t: 52.9, v: 30000}], ref: 60000});
  hud.callout({t0: 33.6, t1: 35.15, at: {x: 640, y: 300}, dx: 320, dy: -120, icon: 'key', value: -2500, unit: 'perMonth'});
  hud.recibo({t0: 36.0, t1: DUR, no: '0001', icon: 'cone', max: 6, lines: [
    {t: 38.7, icon: 'key', label: {en: 'Deposit', es: 'Depósito'}, amount: -7500},
    {t: 48.3, icon: 'build', label: {en: 'Build-out', es: 'Obra'}, amount: -18000},
    {t: 52.5, icon: 'fridge', label: {en: 'Cabinet', es: 'Vitrina'}, amount: -4500}],
    states: [{t: 36.0, mode: 'big', x: 1380, y: 150}, {t: 41.0, mode: 'small'}]});
  hud.callout({t0: 52.4, t1: 56.6, at: {x: 760, y: 560}, dx: -300, dy: -230, icon: 'fridge', value: -4500});
  hud.callout({t0: 54.0, t1: 56.6, at: {x: 1180, y: 600}, dx: 260, dy: -250, icon: 'sparkles', text: {en: 'New: $8,500', es: 'Nueva: $8,500'}});
  hud.nivel({t0: 26.94, dur: 2.36, n: 1, icon: 'store', sub: {en: 'THE SETUP', es: 'LA PREPARACIÓN'}, of: 7});
  hud.gancho({t0: 0, t1: 4.9, y: 300, amount: 60000, icon: 'piggy', then: ['store', 'cone', 'question']});
  return {dur: DUR, hud};
}

// HUD genérico de un episodio: lee out/<ep>/hud_datos.js (lo genera episodio.py) y crea los componentes con tiempos absolutos.
// hud.html?hud=episodio_hud&ep=ep01&lang=en
import {crearHud, COL, chip, env, E, pulse} from '../lib/hud.js';
const q = new URLSearchParams(location.search);
const div = (cls, parent, css = '') => { const d = document.createElement('div'); d.className = cls; d.style.cssText = css; parent.appendChild(d); return d };

// #1 #2 #3 tapados con "?"; revela: [{n, t, icon}] destapa el número n en t con un ícono
function ocultos(hud, {t0, t1, ts = [], revela = [], y = 120, dx = 0}) {   // dx: corre el grupo a los costados (px); por defecto, centrado
  const box = div('', hud.root, `position:absolute;left:${dx}px;right:${-dx}px;top:${y}px;display:flex;justify-content:center;gap:56px;`);
  const cs = ts.map((t, i) => { const c = div('', box, 'display:flex;flex-direction:column;align-items:center;gap:10px;');
    const n = div('', c, `font:600 54px HudDisplay;color:${COL.crema};background:${COL.tinta};border-radius:999px;padding:10px 34px;box-shadow:0 10px 0 rgba(0,0,0,.25);`); n.textContent = '#' + (i + 1);
    const r = revela.find(x => x.n === i + 1);
    c.insertAdjacentHTML('beforeend', chip('question', {size: 92, bg: COL.rojo, fg: COL.crema})); const qq = c.lastElementChild;
    let rv = null; if (r) { c.insertAdjacentHTML('beforeend', chip(r.icon || 'alert', {size: 92, bg: COL.oro, fg: COL.tinta})); rv = c.lastElementChild; rv.style.display = 'none' }
    return {c, t, r, qq, rv} });
  hud.add(t => { const e = env(t, t0, t1); box.style.display = e.on ? 'flex' : 'none'; if (!e.on) return;
    for (const {c, t: tc, r, qq, rv} of cs) { const u = E.outBack(Math.min(1, Math.max(0, (t - tc) / .45)));
      c.style.opacity = Math.min(u * 3, 1) * (1 - e.o); c.style.transform = `translateY(${(1 - u) * -60}px) scale(${.6 + .4 * u + .12 * pulse(t - tc - .3, .35)})`;
      if (rv) { const on = t >= r.t; qq.style.display = on ? 'none' : ''; rv.style.display = on ? '' : 'none'; if (on) rv.style.transform = `scale(${1 + .25 * pulse(t - r.t, .4)})` } } });
}
function fuentes(hud, {t0, t1, text, bottom = 110}) {   // bottom: px desde abajo (por defecto 110; 170 la deja arriba de los subtítulos)
  const p = div('', hud.root, `position:absolute;left:50%;bottom:${bottom}px;font:800 44px HudText;color:${COL.tinta};background:${COL.oro};border-radius:999px;padding:16px 40px;box-shadow:0 10px 0 rgba(0,0,0,.25);white-space:nowrap;`);
  p.textContent = text ? (text[hud.lang] || text.en) : (hud.lang === 'es' ? 'Cada número es real · Fuentes ↓' : 'Every number is real · Sources ↓');
  hud.add(t => { const e = env(t, t0, t1, .45, .35); p.style.display = e.on ? 'block' : 'none'; const u = E.outBack(e.i);
    p.style.opacity = Math.min(1, e.i * 3) * (1 - e.o); p.style.transform = `translateX(-50%) translateY(${(1 - u) * 80}px)` });
}

export default async function () {
  const ep = q.get('ep') || 'ep01';
  const D = (await import(`../out/${ep}/hud_datos.js`)).default;
  const hud = await crearHud();
  const ev = D.hud.slice();
  // capas: primero lo de fondo, al final lo que tapa toda la pantalla
  const orden = {sub: 1, caja: 2, callout: 3, etiqueta: 3, recibo: 4, barras: 5, linea: 5, ocultos: 6, fuentes: 6, calendario: 8, pregunta: 9, nivel: 10, gancho: 11};
  ev.sort((a, b) => (orden[a.c] || 5) - (orden[b.c] || 5));
  // subtítulos: un solo componente con todos los cues, sin karaoke
  const subs = ev.filter(e => e.c === 'sub').map(e => ({t0: e.t0, t1: e.t1, text: e.text}));
  if (subs.length) hud.subtitulos({karaoke: false, cues: subs});
  // caja: una sola, desde el primer valor
  // caja: un componente por tramo; "reset" (p. ej. el cold open es un salto al futuro) arranca otra caja sin globito de diferencia
  if (D.caja.length) { const ref = Math.max(...D.caja.map(c => Math.abs(c.v))), tramos = [[]];
    D.caja.forEach(c => { if (c.reset && tramos.at(-1).length) tramos.push([]); tramos.at(-1).push(c) });
    tramos.forEach((ks, i) => hud.caja({t0: ks[0].t, t1: i + 1 < tramos.length ? tramos[i + 1][0].t - .02 : D.caja_hasta ?? D.dur, keys: ks, ref})) }
  const recibos = {};
  for (const e of ev.filter(e => e.c === 'recibo_linea')) (recibos[e.id] ??= []).push({t: e.ya ? -99 : e.t0, icon: e.icon, label: e.label, amount: e.amount});
  for (const e of ev) {
    const {c, ...a} = e;
    if (c === 'sub' || c === 'recibo_linea') continue;
    if (c === 'ocultos') { if (!a.ts?.length) a.ts = [0, 1, 2].map(i => a.t0 + .15 + i * (a.t1 - a.t0) / 3); ocultos(hud, a); continue }
    if (c === 'fuentes') { fuentes(hud, a); continue }
    if (c === 'recibo') { const {id, ...r} = a, lines = recibos[id] || []; hud.recibo({...r, lines, fijo: lines.some(l => l.t < 0)}); continue }   // fijo: el recibo que sigue no vuelve a entrar
    if (c === 'etiqueta' && a.mode === 'lower' && !a.at) a.at = {x: 90, y: 830};
    if (!hud[c]) throw new Error('componente HUD? ' + c);
    hud[c](a);
  }
  return {dur: D.dur, hud};
}

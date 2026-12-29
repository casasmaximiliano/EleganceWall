// HUD / gráficos en pantalla de "You Open a Business" (capa HTML sobre el canvas WebGL de 1920x1080).
// Todo es función de t: cada componente arma su DOM una vez y en hud.update(t) recalcula estilos y textos. Nada de reloj real.
// Uso en una escena:  const hud = await crearHud();  hud.recibo({...}); ...;  return {dur, camara, hud}
// (plano.html llama esc.hud.update(t) después de M.render(t)). Idioma: ?lang=en|es (inglés por defecto). Ver HUD.md.
import {ICONOS} from './hud_iconos.js';

export const COL = {crema: '#FFF6EF', tinta: '#1F2433', verde: '#2FAE74', rojo: '#E4513F', oro: '#F5B83D', azul: '#5AA9E6', gris: '#7A8194'};

// ---------- Diccionario bilingüe (los gráficos usan números e íconos; estas son las únicas palabras) ----------
export const DIC = {
  level: {en: 'LEVEL', es: 'NIVEL'},
  total: {en: 'TOTAL', es: 'TOTAL'},
  later: {en: 'LATER', es: 'DESPUÉS'},
  hours: {en: ['HOUR', 'HOURS'], es: ['HORA', 'HORAS']},
  days: {en: ['DAY', 'DAYS'], es: ['DÍA', 'DÍAS']},
  weeks: {en: ['WEEK', 'WEEKS'], es: ['SEMANA', 'SEMANAS']},
  months: {en: ['MONTH', 'MONTHS'], es: ['MES', 'MESES']},
  years: {en: ['YEAR', 'YEARS'], es: ['AÑO', 'AÑOS']},
  you: {en: 'YOU', es: 'TÚ'},
  disclaimer: {en: 'Educational story · Not financial advice', es: 'Historia educativa · No es asesoramiento financiero'},
  monthLetters: {en: 'JFMAMJJASOND', es: 'EFMAMJJASOND'},
  perDay: {en: '/day', es: '/día'}, perMonth: {en: '/mo', es: '/mes'}, perYear: {en: '/yr', es: '/año'},
  rent: {en: 'Rent', es: 'Alquiler'}, staff: {en: 'Staff', es: 'Personal'}, supplies: {en: 'Supplies', es: 'Insumos'},
  power: {en: 'Power', es: 'Luz'}, equipment: {en: 'Equipment', es: 'Equipos'}, ads: {en: 'Ads', es: 'Publicidad'},
  sales: {en: 'Sales', es: 'Ventas'}, savings: {en: 'Savings', es: 'Ahorros'}, profit: {en: 'Profit', es: 'Ganancia'},
  loss: {en: 'Loss', es: 'Pérdida'}, permits: {en: 'Permits', es: 'Permisos'}, repairs: {en: 'Repairs', es: 'Arreglos'},
  wouldYou: {en: 'Would you open it?', es: '¿La abrirías?'},
};
const qs = new URLSearchParams(typeof location !== 'undefined' ? location.search : '');
export let LANG = ['en', 'es'].includes(qs.get('lang')) ? qs.get('lang') : 'en';
export function setLang(l) { if (['en', 'es'].includes(l)) LANG = l }
// tr('level') | tr({en, es}) | tr('months', 6) → texto en el idioma actual. Un string que no es clave se devuelve tal cual.
export function tr(x, n) {
  if (x == null) return '';
  if (typeof x === 'number') return String(x);
  if (typeof x === 'string') { if (!(x in DIC)) return x; x = DIC[x] }
  let v = x[LANG] ?? x.en;
  if (Array.isArray(v)) v = v[n === 1 ? 0 : 1];
  return v;
}

// ---------- Tiempo y curvas ----------
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const k01 = (t, a, b) => clamp((t - a) / (b - a));
export const lerp = (a, b, u) => a + (b - a) * u;
export const E = {
  lin: u => u, outCubic: u => 1 - Math.pow(1 - u, 3), inCubic: u => u * u * u, outQuint: u => 1 - Math.pow(1 - u, 5),
  inOutCubic: u => u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2,
  outBack: (u, s = 1.70158) => 1 + (s + 1) * Math.pow(u - 1, 3) + s * Math.pow(u - 1, 2),
  inBack: (u, s = 1.70158) => (s + 1) * u * u * u - s * u * u,
  outElastic: u => u <= 0 ? 0 : u >= 1 ? 1 : Math.pow(2, -10 * u) * Math.sin((u * 10 - .75) * 2 * Math.PI / 3) + 1,
};
// env: i = entrada 0→1 en [t0, t0+din]; o = salida 0→1 en [t1, t1+dout]; on = visible
export function env(t, t0, t1 = Infinity, din = .5, dout = .4) { return {on: t >= t0 && t < t1 + dout, i: k01(t, t0, t0 + din), o: k01(t, t1, t1 + dout), dt: t - t0} }
export const pulse = (dt, d = .4) => dt < 0 || dt > d ? 0 : Math.sin(Math.PI * dt / d);
export const shake = (dt, amp = 10, d = .5, f = 34) => dt < 0 || dt > d ? 0 : amp * Math.sin(dt * f) * (1 - dt / d);
// valor que salta entre keyframes [{t, v}] con count-up de duración d
export function animVal(keys, t, d = .9, ease = E.outCubic) {
  let v = keys[0].v;
  for (let i = 1; i < keys.length; i++) { const k = keys[i]; if (t < k.t) break; v = lerp(keys[i - 1].v, k.v, ease(k01(t, k.t, k.t + (k.d ?? d)))) }
  return v;
}

// ---------- Formato ----------
// money(-1200) → "−$1,200"; money(840, {sign: true}) → "+$840"; money(18000, {short: true}) → "$18K"
export function money(v, {sign = false, dec = 0, short = false} = {}) {
  const neg = v < 0, a = Math.abs(v); let s;
  if (short && a >= 1000) { const k = a >= 1e6 ? a / 1e6 : a / 1e3; s = (Math.round(k * 10) / 10).toString() + (a >= 1e6 ? 'M' : 'K') }
  else { const [i, d] = a.toFixed(dec).split('.'); s = i.replace(/\B(?=(\d{3})+(?!\d))/g, ',') + (d ? '.' + d : '') }
  return (neg ? '−' : sign && v > 0 ? '+' : '') + '$' + s;
}
const colorDe = v => v < 0 ? COL.rojo : v > 0 ? COL.verde : COL.tinta;
export function mix(a, b, u) {
  const p = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)); const A = p(a), B = p(b);
  return '#' + A.map((x, i) => Math.round(lerp(x, B[i], clamp(u))).toString(16).padStart(2, '0')).join('');
}
const rgba = (h, a) => { const n = parseInt(h.slice(1), 16); return `rgba(${n >> 16},${(n >> 8) & 255},${n & 255},${a})` };

// ---------- DOM ----------
export function icon(name, size = 48, sw = 2.3) {
  return `<svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round">${ICONOS[name] || ICONOS.question}</svg>`;
}
export function chip(name, {size = 64, bg = COL.tinta, fg = COL.crema, sw = 2.3, cls = ''} = {}) {
  return `<div class="chip ${cls}" style="width:${size}px;height:${size}px;background:${bg};color:${fg}">${icon(name, Math.round(size * .56), sw)}</div>`;
}
function el(tag, cls, parent, html = '') { const n = document.createElement(tag); if (cls) n.className = cls; if (html) n.innerHTML = html; parent.appendChild(n); return n }
const show = (n, on) => { const d = on ? '' : 'none'; if (n.style.display !== d) n.style.display = d; return on };
const setText = (n, s) => { if (n.textContent !== s) n.textContent = s };
const hash = i => { let x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x) };
// borde de papel cortado en zig-zag (SVG) de ancho w
function zigzag(w, arriba, color = COL.crema, diente = 22, h = 13) {
  const pts = []; for (let x = 0, k = 0; x <= w + .1; x += diente / 2, k++) pts.push(`${x.toFixed(1)},${k % 2 ? 1 : h}`);
  const d = arriba ? `M0,${h} L${pts.map(p => { const [x, y] = p.split(','); return `${x},${h - y + 1}` }).join(' L')} L${w},${h} Z`
    : `M0,0 L${w},0 L${pts.reverse().join(' L')} Z`;
  return `<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><path d="${d}" fill="${color}"/></svg>`;
}
// posición: {x,y} fija o función t → {x,y,visible}
const posDe = (at, t) => typeof at === 'function' ? at(t) : at;

// proyecta un THREE.Vector3 (mundo) a píxeles de pantalla con la cámara dada
export function proyectar(v3, cam, W = 1920, H = 1080) {
  cam.updateMatrixWorld(); const p = v3.clone().project(cam);
  return {x: (p.x + 1) / 2 * W, y: (1 - p.y) / 2 * H, visible: p.z > -1 && p.z < 1};
}

// ================================================================================================
// 1. EL RECIBO: papel que entra, líneas que se "imprimen" (ícono + monto), total con count-up, zig-zag.
//    lines: [{t, icon, amount, label?}]  states: [{t, mode: 'big'|'small', x?, y?, s?}] (cambia de lugar con transición)
function recibo(hud, p) {
  const {t0 = 0, t1 = Infinity, lines = [], icon: ic = 'store', no = '0001', max = 6, width = 560, title = null} = p;
  const states = p.states || [{t: t0, mode: 'big'}];
  const ROW = 76;
  const w = el('div', 'abs rc', hud.root);
  const paper = el('div', 'rc-paper', w); paper.style.width = width + 'px';
  el('div', 'rc-edge', paper, zigzag(width, true));
  const body = el('div', 'rc-body', paper);
  el('div', 'rc-head', body, chip(ic, {size: 74, bg: COL.tinta, fg: COL.oro}) + (title ? `<div class="rc-title">${tr(title)}</div>` : '') +
    `<div class="rc-no">№ ${no}<br>${'·'.repeat(3)} ${hud.fecha || ''}</div>`);
  el('div', 'rc-rule', body);
  const rows = lines.map(L => {
    const col = colorDe(L.amount), wrap = el('div', 'rc-line', body);
    const row = el('div', 'rc-row', wrap, chip(L.icon, {size: 54, bg: rgba(col, .14), fg: col, sw: 2.5}) +
      `<div class="rc-lab">${L.label ? tr(L.label) : ''}</div><div class="rc-amt" style="color:${col}"><span></span><span class="rc-ghost"></span></div>`);
    const [a, g] = row.querySelectorAll('.rc-amt span');
    return {L, wrap, row, a, g, str: money(L.amount, {sign: true})};
  });
  el('div', 'rc-rule2', body);
  const tot = el('div', 'rc-total', body, `<div class="rc-tl">${tr(p.totalLabel || 'total')}</div><div class="rc-tv"></div>`);
  const tv = tot.querySelector('.rc-tv');
  let bars = ''; for (let i = 0, x = 0; x < width - 120; i++) { const bw = 2 + Math.floor(hash(i + no.length) * 4); if (i % 2 === 0) bars += `<rect x="${x}" y="0" width="${bw}" height="44" fill="${COL.tinta}"/>`; x += bw + 1 }
  el('div', 'rc-bar', body, `<svg width="${width - 120}" height="44">${bars}</svg>`);
  el('div', 'rc-edge', paper, zigzag(width, false));
  const modo = st => st.mode === 'small' ? {x: st.x ?? 1880 - width * (st.s ?? .55) / 2, y: st.y ?? 34, s: st.s ?? .55, r: 0}
    : {x: st.x ?? 960, y: st.y ?? 80, s: st.s ?? 1, r: -1.2};
  return hud.add(t => {
    const e = env(t, t0, t1, .7, .5); if (!show(w, e.on)) return;
    let i = 0; while (i + 1 < states.length && t >= states[i + 1].t) i++;
    let P = modo(states[i]);
    if (i > 0) { const A = modo(states[i - 1]), u = E.inOutCubic(k01(t, states[i].t, states[i].t + .8)); P = {x: lerp(A.x, P.x, u), y: lerp(A.y, P.y, u), s: lerp(A.s, P.s, u), r: lerp(A.r, P.r, u)} }
    const ei = p.fijo ? 1 : E.outCubic(e.i), eo = E.inCubic(e.o);
    let total = 0, bump = 0, feed = 0;
    rows.forEach((r, k) => {
      const tl = r.L.t, a = k01(t, tl, tl + .35), nx = rows[k + max], c = nx ? E.inOutCubic(k01(t, nx.L.t, nx.L.t + .4)) : 0;
      r.wrap.style.height = (ROW * E.outCubic(a) * (1 - c)).toFixed(2) + 'px';
      total += r.L.amount * E.outCubic(k01(t, tl + .45, tl + 1.05));   // las líneas plegadas también suman
      if (a <= 0 || c >= 1) { r.row.style.opacity = 0; return }
      r.row.style.opacity = (1 - c).toFixed(3);
      const n = Math.round(r.str.length * k01(t, tl + .08, tl + .42)); setText(r.a, r.str.slice(0, n)); setText(r.g, r.str.slice(n));
      r.row.style.background = rgba(COL.oro, .38 * (1 - k01(t, tl + .25, tl + 1.2)));
      r.row.style.transform = `translateX(${((1 - E.outBack(a)) * -40).toFixed(2)}px)`;
      bump = Math.max(bump, pulse(t - tl - .95, .35));
      feed += 7 * pulse(t - tl, .22);
    });
    setText(tv, money(Math.round(total))); tv.style.color = colorDe(Math.round(total));
    tot.style.transform = `scale(${1 + .07 * bump})`;
    w.style.transformOrigin = `${width / 2}px 0`;
    w.style.transform = `translate(${(P.x - width / 2 + eo * 900).toFixed(1)}px, ${(P.y + (1 - ei) * 1100 + feed).toFixed(1)}px) rotate(${(P.r + (1 - ei) * -9 + eo * 10).toFixed(2)}deg) scale(${P.s})`;
    w.style.opacity = (1 - eo).toFixed(3);
  });
}

// ================================================================================================
// 2. TARJETA DE NIVEL: barrido diagonal a pantalla completa, "LEVEL" + número gigante + ícono, subtítulo, puntitos de progreso.
function nivel(hud, p) {
  const {t0 = 0, dur = 2.6, n = 1, icon: ic = 'flag', sub = null, of = 0, color = COL.oro} = p;
  const w = el('div', 'full', hud.root);
  const stripe = el('div', 'full lv-stripe', w); stripe.style.background = color;
  const panel = el('div', 'full lv-panel', w);
  el('div', 'lv-wm', panel, icon(ic, 760, 1.6));
  const cont = el('div', 'lv-cont', w);
  const row = el('div', 'lv-row', cont, chip(ic, {size: 230, bg: color, fg: COL.tinta, sw: 2}) +
    `<div style="text-align:center"><div class="lv-word" style="color:${color}">${tr('level')}</div><div class="num lv-num">${n}</div></div>`);
  const icn = row.querySelector('.chip'), word = row.querySelector('.lv-word'), num = row.querySelector('.lv-num');
  const subN = sub != null ? el('div', 'lv-sub', cont, tr(sub)) : null;
  const dots = of ? el('div', 'lv-dots', cont, Array.from({length: of}, (_, i) => `<i class="${i + 1 === n ? 'on' : i + 1 < n ? 'done' : ''}"></i>`).join('')) : null;
  const sk = 300, A = -sk - 40, B = 1920 + sk + 40;
  const clip = (L, R) => `polygon(${L + sk}px 0, ${R + sk}px 0, ${R}px 1080px, ${L}px 1080px)`;
  return hud.add(t => {
    const t1 = t0 + dur; if (!show(w, t >= t0 - .1 && t < t1 + .7)) return;
    const R1 = lerp(A, B, E.inOutCubic(k01(t, t0, t0 + .55))), R2 = lerp(A, B, E.inOutCubic(k01(t, t0 - .08, t0 + .47)));
    const L1 = lerp(A, B, E.inOutCubic(k01(t, t1, t1 + .55))), L2 = lerp(A, B, E.inOutCubic(k01(t, t1 + .1, t1 + .65)));
    panel.style.clipPath = clip(L1, R1); stripe.style.clipPath = clip(L2, Math.min(B, R2 + 90));
    const ci = k01(t, t0 + .25, t0 + .8), co = E.inCubic(k01(t, t1 - .15, t1 + .3));
    cont.style.opacity = ci > 0 ? 1 - co : 0;
    cont.style.transform = `translateX(${(co * 1300).toFixed(1)}px)`;
    num.style.transform = `scale(${(.4 + .6 * E.outBack(ci, 2.2)).toFixed(3)})`;
    icn.style.transform = `rotate(${((1 - E.outBack(k01(t, t0 + .3, t0 + .85))) * -120).toFixed(1)}deg) scale(${E.outBack(k01(t, t0 + .3, t0 + .85)).toFixed(3)})`;
    word.style.opacity = k01(t, t0 + .45, t0 + .75); word.style.letterSpacing = `${lerp(.6, .3, E.outCubic(k01(t, t0 + .45, t0 + 1.1)))}em`;
    if (subN) { const s = E.outCubic(k01(t, t0 + .65, t0 + 1.1)); subN.style.opacity = s; subN.style.transform = `translateY(${(1 - s) * 30}px)` }
    if (dots) dots.style.opacity = k01(t, t0 + .8, t0 + 1.2);
  });
}

// ================================================================================================
// 3. CAJA: saldo con count-up, color rojo si es negativo, barra de saldo y globitos +$840 / −$1,200 que suben.
//    keys: [{t, v}] (el primero es el saldo inicial); ref = saldo que llena la barra (por defecto el inicial)
function caja(hud, p) {
  const {t0 = 0, t1 = Infinity, x = 48, y = 40, keys, icon: ic = 'wallet', pops = true} = p;
  const ref = p.ref ?? (Math.abs(keys[0].v) || 1);
  const w = el('div', 'abs', hud.root);
  const pill = el('div', 'card mb-pill', w, chip(ic, {size: 96, bg: COL.verde, fg: COL.crema}) + `<div><div class="num mb-val"></div><div class="mb-track"><div class="mb-fill"></div></div></div>`);
  const val = pill.querySelector('.mb-val'), fill = pill.querySelector('.mb-fill'), chp = pill.querySelector('.chip');
  const popsN = pops ? keys.slice(1).map((k, i) => { const d = k.v - keys[i].v; const n = el('div', 'abs num mb-pop', w, money(d, {sign: true})); n.style.background = d < 0 ? COL.rojo : COL.verde; return {k, d, n} }).filter(q => q.d || (q.n.remove(), false)) : [];
  return hud.add(t => {
    const e = env(t, t0, t1, .55, .4); if (!show(w, e.on)) return;
    const v = animVal(keys, t), neg = clamp(-v / Math.max(150, ref * .01));
    setText(val, money(Math.round(v)));
    val.style.color = mix(COL.tinta, COL.crema, neg);
    pill.style.background = mix(COL.crema, COL.rojo, neg);
    chp.style.background = mix(COL.verde, COL.tinta, neg);
    fill.style.width = (clamp(Math.abs(v) / ref) * 100).toFixed(2) + '%'; fill.style.background = v < 0 ? COL.crema : COL.verde;
    fill.parentNode.style.background = rgba(neg > .5 ? COL.crema : COL.tinta, neg > .5 ? .3 : .12);
    let sx = 0, bump = 0;
    for (const q of popsN) {
      const dt = t - q.k.t, on = dt >= 0 && dt < 1.9; show(q.n, on); if (q.d < 0) sx += shake(dt, 12, .45); bump = Math.max(bump, pulse(dt - .1, .3));
      if (!on) continue;
      const a = E.outBack(k01(dt, 0, .3)), f = k01(dt, 1.2, 1.9);
      q.n.style.transform = `translate(${pill.offsetWidth + 18}px, ${(76 - 60 * E.outCubic(k01(dt, 0, 1.9))).toFixed(1)}px) scale(${a.toFixed(3)})`; q.n.style.opacity = 1 - f;
    }
    const ei = E.outBack(e.i), eo = E.inCubic(e.o);
    w.style.transform = `translate(${(x + sx - eo * 600).toFixed(1)}px, ${(y + (1 - ei) * -180).toFixed(1)}px)`;
    pill.style.transform = `scale(${1 + .05 * bump})`; pill.style.transformOrigin = '0 50%';
  });
}

// ================================================================================================
// 4. CALLOUT: punto en un objeto + línea + globo con ícono y número. at: {x,y} o función t→{x,y,visible} (ver hud.ancla3d)
function callout(hud, p) {
  const {t0 = 0, t1 = Infinity, at, dx = 190, dy = -150, icon: ic = 'cash', value = null, text = null, unit = null, color = null, sign = true} = p;
  const col = color || (value != null ? colorDe(value) : COL.tinta);
  const w = el('div', 'full', hud.root);
  w.innerHTML = `<svg width="1920" height="1080" style="position:absolute;left:0;top:0;overflow:visible"><line class="l0" stroke="${COL.crema}" stroke-width="11" stroke-linecap="round"/><line class="l1" stroke="${COL.tinta}" stroke-width="5" stroke-linecap="round"/><circle class="rg" fill="none" stroke="${COL.tinta}" stroke-width="4"/><circle class="dt" r="10" fill="${col}" stroke="${COL.crema}" stroke-width="5"/></svg>`;
  const [l0, l1] = w.querySelectorAll('line'), rg = w.querySelector('.rg'), dot = w.querySelector('.dt');
  const b = el('div', 'abs card co-b', w, chip(ic, {size: 76, bg: col, fg: COL.crema}) + `<div class="num co-v" style="color:${col}"></div>` + (unit ? `<div class="co-u">${tr(unit)}</div>` : ''));
  const v = b.querySelector('.co-v');
  const set = (n, o) => { for (const k in o) n.setAttribute(k, typeof o[k] === 'number' ? o[k].toFixed(1) : o[k]) };
  return hud.add(t => {
    const e = env(t, t0, t1, 1, .4), P = posDe(at, t); if (!show(w, e.on && P && P.visible !== false)) return;
    const eo = E.inCubic(e.o), dot_s = E.outBack(k01(t, t0, t0 + .3)) * (1 - eo), lu = E.outCubic(k01(t, t0 + .1, t0 + .45)) * (1 - k01(e.o, 0, .6));
    const X = P.x + dx * lu, Y = P.y + dy * lu;
    set(l0, {x1: P.x, y1: P.y, x2: X, y2: Y}); set(l1, {x1: P.x, y1: P.y, x2: X, y2: Y});
    set(dot, {cx: P.x, cy: P.y, r: 12 * dot_s});
    const ph = ((t - t0) % 1.4) / 1.4; set(rg, {cx: P.x, cy: P.y, r: 10 + 30 * E.outCubic(ph), 'stroke-opacity': (1 - ph) * (1 - eo)});
    const bs = E.outBack(k01(t, t0 + .35, t0 + .75)) * (1 - E.inBack(k01(e.o, 0, 1)));
    const bw = b.offsetWidth, bh = b.offsetHeight, ox = dx >= 0 ? 0 : bw;
    b.style.transformOrigin = `${ox}px 50%`;
    b.style.transform = `translate(${(X - ox).toFixed(1)}px, ${(Y - bh / 2).toFixed(1)}px) scale(${Math.max(0, bs).toFixed(3)})`;
    if (value != null) setText(v, money(Math.round(value * E.outCubic(k01(t, t0 + .4, t0 + 1.2))), {sign})); else setText(v, tr(text));
  });
}

// ================================================================================================
// 5a. BARRAS: comparación simple. items: [{v, icon, color?, label?}]; badge: texto/número que aparece al final (ej. '−75%')
function barras(hud, p) {
  const {t0 = 0, t1 = Infinity, x = 960, y = 540, w: W = 820, h: H = 600, items, icon: ic = null, title = null, badge = null, badgeColor = COL.rojo} = p;
  const vmax = p.max ?? Math.max(...items.map(i => Math.abs(i.v)));
  const w = el('div', 'abs card ch', hud.root); w.style.width = W + 'px'; w.style.height = H + 'px';
  if (ic || title) el('div', 'ch-head', w, (ic ? chip(ic, {size: 64}) : '') + (title ? `<div class="ch-title">${tr(title)}</div>` : ''));
  const areaH = H - 64 - (ic || title ? 72 : 0) - 120, area = el('div', 'br-area', w); area.style.height = areaH + 120 + 'px';
  const n = items.length, gap = (W - 88) / n, bw = Math.min(170, gap * .56), plotH = areaH - 70;
  const cols = items.map((it, i) => {
    const c = it.color || colorDe(it.v), cx = gap * (i + .5);
    const col = el('div', 'br-col', area, `<div class="num br-v" style="color:${c}"></div><div class="br-bar" style="width:${bw}px;background:${c}"></div>`);
    col.style.left = cx - bw / 2 + 'px'; col.style.width = bw + 'px'; col.style.bottom = '120px';
    const icn = el('div', 'br-ic', area, chip(it.icon, {size: 84, bg: c, fg: it.iconColor || (c === COL.oro ? COL.tinta : COL.crema), sw: 2.4}) + (it.label ? `<div class="br-lab">${tr(it.label)}</div>` : ''));
    icn.style.left = cx - 60 + 'px'; icn.style.width = '120px'; icn.style.bottom = it.label ? '0px' : '14px';
    return {it, col, bar: col.querySelector('.br-bar'), v: col.querySelector('.br-v'), icn};
  });
  const base = el('div', 'br-base', area); base.style.bottom = '114px';
  const bd = badge != null ? el('div', 'br-badge num', area, tr(badge)) : null; if (bd) { bd.style.background = badgeColor }
  return hud.add(t => {
    const e = env(t, t0, t1, .5, .4); if (!show(w, e.on)) return;
    const ei = E.outBack(e.i, 1.4), eo = E.inCubic(e.o);
    w.style.transform = `translate(${x - W / 2}px, ${(y - H / 2 + (1 - ei) * 60 + eo * 80).toFixed(1)}px) scale(${(.92 + .08 * ei).toFixed(3)})`; w.style.opacity = Math.min(e.i * 2, 1) * (1 - eo);
    cols.forEach((c, i) => {
      const u = E.outCubic(k01(t, t0 + .35 + i * .22, t0 + 1.25 + i * .22));
      c.bar.style.height = (plotH * Math.abs(c.it.v) / vmax * u).toFixed(1) + 'px';
      setText(c.v, c.it.num ? String(Math.round(c.it.v * u)) : money(Math.round(c.it.v * u), {short: c.it.short})); c.v.style.opacity = k01(u, 0, .2);
      const s = E.outBack(k01(t, t0 + .2 + i * .22, t0 + .6 + i * .22)); c.icn.style.transform = `scale(${s.toFixed(3)})`;
    });
    if (bd) {
      const s = E.outBack(k01(t, t0 + 1.4 + n * .22, t0 + 1.8 + n * .22), 2.5); bd.style.transform = `scale(${s.toFixed(3)}) rotate(-4deg)`;
      bd.style.left = (W - 88) / 2 - bd.offsetWidth / 2 + 'px'; bd.style.top = (areaH * .42).toFixed(0) + 'px';
    }
  });
}

// 5b. LÍNEA de 12 meses (ganancia mensual) que se dibuja; área verde/roja; cabeza con valor; meses en números o letras del diccionario.
//     data: 12 valores; draw: [ta, tb] tramo en que se dibuja; marks: [{m: índice 0-11, icon}] (ej. nieve en invierno)
function linea(hud, p) {
  const {t0 = 0, t1 = Infinity, x = 960, y = 540, w: W = 1180, h: H = 600, data, icon: ic = 'up', title = null, letters = false, marks = [], total = true, start = 1} = p;
  const draw = p.draw || [t0 + .6, t0 + 4];
  const w = el('div', 'abs card ch', hud.root); w.style.width = W + 'px'; w.style.height = H + 'px';
  const head = el('div', 'ch-head', w, chip(ic, {size: 64}) + (title ? `<div class="ch-title">${tr(title)}</div>` : '') + (total ? `<div class="ch-tot"><b>${tr('total')}</b><span class="num"></span></div>` : ''));
  const totN = head.querySelector('.ch-tot span');
  const PW = W - 88, PH = H - 64 - 72 - 20, n = data.length;
  const L = 30, R = PW - 30, T = 70, Bm = PH - 70; // márgenes de la zona de dibujo
  const lo = Math.min(0, ...data), hi = Math.max(0, ...data), pad = (hi - lo) * .08;
  const Y = v => lerp(Bm, T, (v - lo + pad) / (hi - lo + 2 * pad)), X = i => lerp(L, R, i / (n - 1)), y0 = Y(0);
  const id = 'ln' + hud.items.length;
  const letras = tr('monthLetters');
  const mlab = data.map((_, i) => { const m = (start - 1 + i) % 12; return `<text class="ml" x="${X(i)}" y="${PH - 18}" text-anchor="middle" font-size="30">${letters ? letras[m] : m + 1}</text>` }).join('');
  const mk = marks.map(m => `<g transform="translate(${X(m.m) - 20},8)"><g class="mk" color="${m.color || COL.azul}">${icon(m.icon, 40, 2.4)}</g></g>`).join('');
  const grid = [lo, hi].filter(v => v !== 0).map(v => `<line x1="${L}" x2="${R}" y1="${Y(v)}" y2="${Y(v)}" stroke="rgba(31,36,51,.08)" stroke-width="2"/>`).join('');
  el('div', '', w, `<svg class="ln-svg" width="${PW}" height="${PH}" style="display:block;margin-top:20px;overflow:visible">
    <defs><clipPath id="${id}a"><rect x="0" y="-100" width="${PW}" height="${y0 + 100}"/></clipPath><clipPath id="${id}b"><rect x="0" y="${y0}" width="${PW}" height="${PH}"/></clipPath></defs>
    ${grid}${mk}
    <path class="ar" clip-path="url(#${id}a)" fill="${rgba(COL.verde, .22)}"/><path class="ar" clip-path="url(#${id}b)" fill="${rgba(COL.rojo, .22)}"/>
    <line x1="${L - 10}" x2="${R + 10}" y1="${y0}" y2="${y0}" stroke="${COL.tinta}" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round"/>
    <path class="pl" fill="none" stroke="${COL.tinta}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>
    <g class="dots">${data.map(v => `<circle r="9" fill="${colorDe(v)}" stroke="${COL.crema}" stroke-width="4"/>`).join('')}</g>
    <circle class="hd" r="15" fill="${COL.crema}" stroke="${COL.tinta}" stroke-width="7"/>
    <g class="tg"><rect rx="26" height="52" y="-80"/><text class="tgt" y="-43" text-anchor="middle" font-size="34" fill="${COL.crema}"></text></g>
    ${mlab}</svg>`);
  const svg = w.querySelector('.ln-svg'), ars = svg.querySelectorAll('.ar'), pl = svg.querySelector('.pl'), dots = svg.querySelectorAll('.dots circle'),
    hd = svg.querySelector('.hd'), tg = svg.querySelector('.tg'), tgr = tg.querySelector('rect'), tgt = tg.querySelector('text'), mls = svg.querySelectorAll('.ml'), mks = svg.querySelectorAll('.mk');
  return hud.add(t => {
    const e = env(t, t0, t1, .5, .4); if (!show(w, e.on)) return;
    const ei = E.outBack(e.i, 1.4), eo = E.inCubic(e.o);
    w.style.transform = `translate(${x - W / 2}px, ${(y - H / 2 + (1 - ei) * 60 + eo * 80).toFixed(1)}px) scale(${(.92 + .08 * ei).toFixed(3)})`; w.style.opacity = Math.min(e.i * 2, 1) * (1 - eo);
    const hpos = (n - 1) * E.inOutCubic(k01(t, draw[0], draw[1])), k = Math.floor(hpos), f = hpos - k;
    const pts = []; for (let i = 0; i <= k; i++) pts.push([X(i), Y(data[i])]);
    let hv = data[k]; if (k < n - 1 && f > 0) { hv = lerp(data[k], data[k + 1], f); pts.push([lerp(X(k), X(k + 1), f), Y(hv)]) }
    const d = 'M' + pts.map(q => q[0].toFixed(1) + ',' + q[1].toFixed(1)).join(' L');
    pl.setAttribute('d', d); const hx = pts[pts.length - 1][0], hy = pts[pts.length - 1][1];
    const area = d + ` L${hx.toFixed(1)},${y0} L${X(0)},${y0} Z`; ars.forEach(a => a.setAttribute('d', area));
    let acc = 0;
    dots.forEach((c, i) => { const s = E.outBack(clamp((hpos - i) * 3 + 1)); c.setAttribute('cx', X(i)); c.setAttribute('cy', Y(data[i])); c.setAttribute('r', (9 * s).toFixed(2)) });
    for (let i = 0; i <= k; i++) acc += data[i]; if (k < n - 1) acc += data[k + 1] * f;
    const started = t >= draw[0];
    hd.setAttribute('cx', hx); hd.setAttribute('cy', hy); hd.style.opacity = started ? 1 : 0;
    const s = money(Math.round(hv), {sign: true}); setText(tgt, s);
    const tw = 26 + s.length * 19.5, above = hv >= 0 || hy > PH - 160; tgr.setAttribute('width', tw); tgr.setAttribute('x', -tw / 2); tgr.setAttribute('fill', colorDe(Math.round(hv)) === COL.tinta ? COL.tinta : colorDe(hv));
    tg.setAttribute('transform', `translate(${clamp(hx, tw / 2, PW - tw / 2).toFixed(1)},${(above ? hy : hy + 132).toFixed(1)})`); tg.style.opacity = started ? 1 : 0;
    mls.forEach((m, i) => { m.setAttribute('fill', Math.round(hpos) === i && started ? COL.tinta : i <= hpos ? '#4a5063' : 'rgba(31,36,51,.25)') });
    mks.forEach((m, i) => { const u = E.outBack(k01(t, t0 + .3 + i * .1, t0 + .7 + i * .1)); m.style.opacity = u > 0 ? 1 : 0; m.style.transform = `scale(${u})`; m.style.transformBox = 'fill-box'; m.style.transformOrigin = 'center' });
    if (totN) { setText(totN, money(Math.round(acc))); totN.style.color = colorDe(Math.round(acc)) }
  });
}

// ================================================================================================
// 6. CALENDARIO / RELOJ: salto de tiempo "+6 MONTHS LATER" con hoja que se arranca y estación que cambia (sol → nieve).
//    unit: 'hours'|'days'|'weeks'|'months'|'years'; from/to: ícono de estación ('sun','snow','leaf','flower','rain') o null
const SEASON = {sun: [COL.oro, COL.tinta], snow: [COL.azul, COL.crema], leaf: ['#E88A3C', COL.crema], flower: ['#F4B9C6', COL.tinta], rain: ['#7C8AA8', COL.crema]};
function calendario(hud, p) {
  const {t0 = 0, dur = 2.8, n = 6, unit = 'months', from = null, to = null, x = 960, y = 540, dim = true, plus = true, word = null, word2 = 'later'} = p;   // plus/word/word2 opcionales (por defecto: "+N MONTHS LATER")
  const w = el('div', 'full', hud.root);
  const bg = dim ? el('div', 'full dim', w) : null;
  const cx = x - 280 - (to ? 70 : 0), cy = y - 250;
  const card = el('div', 'card cal-card', w); card.style.left = cx + 'px'; card.style.top = cy + 'px';
  const ico = unit === 'hours' ? 'clock' : 'calendar';
  el('div', 'cal-top', card, `<div class="cal-ring" style="left:120px"></div><div class="cal-ring" style="right:120px"></div><div style="position:absolute;left:0;right:0;top:20px;display:flex;justify-content:center;color:${COL.crema}">${icon(ico, 54, 2.6)}</div>`);
  const body = el('div', 'cal-body', card, `<div class="num cal-n">${plus ? '<small>+</small>' : ''}<span></span></div><div class="cal-w">${word != null ? tr(word) : tr(unit, n)}<br><span style="color:${COL.gris}">${tr(word2)}</span></div>`);
  const nN = body.querySelector('.cal-n span');
  const flip = el('div', 'cal-sheet', card, `<div class="cal-body">${body.innerHTML}</div>`); flip.style.background = COL.crema; flip.style.zIndex = 5;
  const fN = flip.querySelector('.cal-n span');
  let sea = null, sa = null, sb = null;
  if (to) {
    sea = el('div', 'cal-sea', w); sea.style.left = cx + 560 - 40 + 'px'; sea.style.top = cy + 300 + 'px';
    const mk = k => { const [b, f] = SEASON[k] || [COL.gris, COL.crema]; const d = el('div', 'full', sea, icon(k, 130, 2.2)); Object.assign(d.style, {width: '230px', height: '230px', borderRadius: '50%', background: b, color: f, display: 'flex', alignItems: 'center', justifyContent: 'center', backfaceVisibility: 'hidden'}); return d };
    sa = from ? mk(from) : null; sb = mk(to);
  }
  return hud.add(t => {
    const t1 = t0 + dur, e = env(t, t0, t1, .5, .45); if (!show(w, e.on)) return;
    const ei = E.outBack(e.i, 1.6), eo = E.inBack(e.o);
    if (bg) bg.style.opacity = Math.min(1, e.i * 2) * (1 - e.o);
    card.style.transform = `translateY(${((1 - ei) * 120 + eo * -40).toFixed(1)}px) scale(${(.7 + .3 * ei - .3 * eo).toFixed(3)}) rotate(${(-2 + (1 - ei) * 6).toFixed(2)}deg)`; card.style.opacity = Math.min(1, e.i * 3) * (1 - e.o);
    const c = n * E.inOutCubic(k01(t, t0 + .35, t0 + 1.35)), ci = Math.floor(c + 1e-6), fr = c - ci;
    const flipping = c > 0 && ci < n;
    setText(nN, String(Math.min(n, flipping ? ci + 1 : ci))); setText(fN, String(ci));
    flip.style.opacity = flipping ? (1 - fr).toFixed(3) : 0;
    flip.style.transform = `perspective(1200px) rotateX(${(fr * 110).toFixed(1)}deg)`;
    if (sea) {
      const si = E.outBack(k01(t, t0 + .25, t0 + .7)) * (1 - E.inBack(e.o)), sw = E.inOutCubic(k01(t, t0 + 1.0, t0 + 1.45));
      sea.style.transform = `scale(${si.toFixed(3)}) perspective(800px) rotateY(${(sw * 180).toFixed(1)}deg)`;
      if (sa) sa.style.transform = 'rotateY(0deg)'; sb.style.transform = 'rotateY(180deg)';
      if (sa) sa.style.display = sw < .5 ? 'flex' : 'none'; sb.style.display = sw >= .5 || !sa ? 'flex' : 'none';
      sea.style.transformStyle = 'preserve-3d';
    }
  });
}

// ================================================================================================
// 7. SUBTÍTULOS palabra por palabra (opcional). cues: [{t0, t1, text}]; el tiempo de cada palabra es proporcional a su largo.
function subtitulos(hud, p) {
  const {cues = [], y = 930, color = COL.oro, karaoke = true} = p;   // karaoke:false → sin resaltado por palabra; los montos ($…) van en oro
  const w = el('div', 'cap', hud.root); w.style.top = y + 'px';
  let cur = -1, spans = [], tiempos = [];
  return hud.add(t => {
    const i = cues.findIndex(c => t >= c.t0 && t < c.t1); if (!show(w, i >= 0)) return;
    const c = cues[i];
    if (i !== cur) {
      cur = i; const words = tr(c.text).split(/\s+/).filter(Boolean); w.innerHTML = words.map(x => `<span>${x}</span>`).join(' '); spans = [...w.children];
      const lens = words.map(x => x.length + 2), tot = lens.reduce((a, b) => a + b, 0), D = c.t1 - c.t0; let acc = c.t0; tiempos = lens.map(l => { const a = acc; acc += D * l / tot; return a });
    }
    const pop = E.outBack(k01(t, c.t0, c.t0 + .15)); w.style.transform = `scale(${(.9 + .1 * pop).toFixed(3)})`; w.style.transformOrigin = '50% 100%';
    if (!karaoke) { spans.forEach(s => { const m = /\$|\d/.test(s.textContent); s.style.color = m ? color : '#fff'; s.style.transform = '' }); return }
    let act = 0; tiempos.forEach((a, j) => { if (t >= a) act = j });
    spans.forEach((s, j) => { const on = j === act, dt = t - tiempos[j]; s.style.color = on ? color : '#fff'; s.style.transform = `scale(${on ? 1 + .1 * E.outBack(k01(dt, 0, .12)) - .04 * k01(dt, .12, .3) : 1})` });
  });
}

// ================================================================================================
// 8. PREGUNTA FINAL / END CARD: monto grande + pregunta (diccionario) + opciones 1/2 + "Educational story · Not financial advice".
function pregunta(hud, p) {
  const {t0 = 0, t1 = Infinity, amount = null, q = 'wouldYou', icon: ic = 'question', options = [{icon: 'check', color: COL.verde}, {icon: 'x', color: COL.rojo}], disclaimer = true, x = 960, y = 500} = p;
  const w = el('div', 'full', hud.root);
  const bg = el('div', 'full dim', w);
  const card = el('div', 'card end-card', w, chip(ic, {size: 110, bg: COL.oro, fg: COL.tinta}) + (amount != null ? `<div class="num end-amt"></div>` : '') + `<div class="end-q">${tr(q)}</div>` +
    (options.length ? `<div class="end-opts">${options.map((o, i) => `<div class="end-opt">${chip(o.icon, {size: 130, bg: o.color, fg: COL.crema, sw: 3})}<b>${i + 1}</b></div>`).join('')}</div>` : ''));
  const amt = card.querySelector('.end-amt'), opts = card.querySelectorAll('.end-opt');
  const disc = disclaimer ? el('div', 'end-disc', w, tr('disclaimer')) : null; if (disc) disc.style.top = '1010px';
  return hud.add(t => {
    const e = env(t, t0, t1, .6, .5); if (!show(w, e.on)) return;
    const ei = E.outBack(e.i, 1.5), eo = E.inCubic(e.o);
    bg.style.opacity = Math.min(1, e.i * 2) * (1 - eo);
    const cw = card.offsetWidth, chh = card.offsetHeight;
    card.style.transform = `translate(${x - cw / 2}px, ${(y - chh / 2 + (1 - ei) * 100).toFixed(1)}px) scale(${(.85 + .15 * ei).toFixed(3)})`; card.style.opacity = Math.min(1, e.i * 3) * (1 - eo);
    if (amt) { const v = amount * E.outQuint(k01(t, t0 + .3, t0 + 1.2)); setText(amt, money(Math.round(v))); amt.style.color = colorDe(amount) }
    opts.forEach((o, i) => { const s = E.outBack(k01(t, t0 + .9 + i * .15, t0 + 1.3 + i * .15), 2.2); o.style.transform = `scale(${s.toFixed(3)}) rotate(${(Math.sin((t - t0) * 2.4 + i * 2) * 3).toFixed(2)}deg)` });
    if (disc) disc.style.opacity = (k01(t, t0 + 1, t0 + 1.5) * (1 - eo) * .9).toFixed(3);
  });
}

// ================================================================================================
// 9a. GANCHO (primeros 3 s): número grande que golpea + ícono, y una fila de íconos (ej. → ❄ ?).
function gancho(hud, p) {
  const {t0 = 0, t1 = 3, amount = 0, icon: ic = 'store', then = ['arrow', 'snow', 'question'], y = 470} = p;
  const w = el('div', 'full', hud.root);
  const bg = el('div', 'full dim', w);
  const pill = el('div', 'abs hk-pill', w, chip(ic, {size: 220, bg: COL.oro, fg: COL.tinta, sw: 2}) + `<div class="num hk-num"></div>`);
  const num = pill.querySelector('.hk-num'), icn = pill.querySelector('.chip');
  const row = el('div', 'abs card hk-row', w); row.style.padding = '18px 44px 18px 18px'; row.style.borderRadius = '999px';
  const parts = then.map(k => k === 'question' ? `<div class="num hk-q">?</div>` : k === 'arrow' ? `<div style="color:${COL.tinta}">${icon('arrow', 90, 3)}</div>` : chip(k, {size: 150, bg: (SEASON[k] || [COL.tinta])[0], fg: (SEASON[k] || [0, COL.crema])[1], sw: 2.2}));
  row.innerHTML = parts.join(''); const kids = [...row.children];
  setText(num, money(amount)); const PW = () => pill.offsetWidth;
  return hud.add(t => {
    const e = env(t, t0, t1, .45, .35); if (!show(w, e.on)) return;
    const eo = E.inCubic(e.o);
    bg.style.opacity = (1 - eo) * .9;
    const slam = k01(t, t0 + .05, t0 + .5), s = lerp(1.5, 1, E.outBack(slam, 1.2)) + shake(t - t0 - .5, .025, .4, 40);
    setText(num, money(Math.round(amount * E.outQuint(k01(t, t0 + .05, t0 + .75)))));
    const pw = PW();
    pill.style.transformOrigin = `${pw / 2}px 50%`;
    pill.style.transform = `translate(${960 - pw / 2}px, ${y - 140 - eo * 60}px) scale(${s.toFixed(3)}) rotate(-2deg)`; pill.style.opacity = Math.min(1, slam * 3) * (1 - eo);
    icn.style.transform = `rotate(${((1 - E.outBack(k01(t, t0 + .3, t0 + .8))) * -90).toFixed(1)}deg)`;
    const ri = k01(t, t0 + .9, t0 + 1.3), rw = row.offsetWidth;
    row.style.transform = `translate(${960 - rw / 2}px, ${(y + 170 + (1 - E.outCubic(ri)) * 40 + eo * 40).toFixed(1)}px)`; row.style.opacity = Math.min(1, ri * 2) * (1 - eo);
    kids.forEach((k, i) => { const u = E.outBack(k01(t, t0 + 1.0 + i * .28, t0 + 1.4 + i * .28), 2.4); k.style.transform = `scale(${u.toFixed(3)})` });
  });
}

// 9b. ETIQUETA "YOU" (o cualquier nombre del diccionario) que sigue a un personaje: at = {x,y} o hud.ancla3d(vec, cam) = punta de la flecha.
//     mode 'lower' = zócalo inferior izquierdo (sin flecha) con sub-línea opcional (ej. un monto).
function etiqueta(hud, p) {
  const {t0 = 0, t1 = Infinity, at = {x: 960, y: 600}, name = 'you', icon: ic = 'you', color = COL.oro, mode = 'tag', sub = null, subColor = COL.verde} = p;
  const w = el('div', 'abs', hud.root);
  if (mode === 'lower') {
    const box = el('div', 'card lt', w, chip(ic, {size: 104, bg: color, fg: COL.tinta}) + `<div><div class="lt-name">${tr(name)}</div>${sub != null ? `<div class="num lt-sub" style="color:${typeof sub === 'number' ? colorDe(sub) : subColor}">${typeof sub === 'number' ? money(sub) : tr(sub)}</div>` : ''}</div>`);
    const bar = el('div', 'abs', w); Object.assign(bar.style, {width: '14px', height: '100px', borderRadius: '7px', background: color, left: '-34px', top: '18px'});
    return hud.add(t => {
      const e = env(t, t0, t1, .5, .4); if (!show(w, e.on)) return;
      const u = E.outCubic(e.i), eo = E.inCubic(e.o);
      w.style.transform = `translate(${(at.x ?? 90) + (1 - u) * -700 - eo * 700}px, ${at.y ?? 850}px)`;
      bar.style.transform = `scaleY(${E.outBack(k01(t, t0 + .3, t0 + .6)).toFixed(3)})`;
    });
  }
  const tag = el('div', 'tag', w, `<div class="tag-pill">${chip(ic, {size: 60, bg: color, fg: COL.tinta, sw: 2.6})}<div class="tag-name">${tr(name)}</div></div><div class="tag-tip"></div>`);
  return hud.add(t => {
    const e = env(t, t0, t1, .45, .3), P = posDe(at, t); if (!show(w, e.on && P && P.visible !== false)) return;
    const s = E.outBack(e.i, 2) * (1 - E.inBack(e.o)), bob = Math.sin((t - t0) * 2.6) * 5;
    const tw = tag.offsetWidth, th = tag.offsetHeight;
    w.style.transform = `translate(${(P.x - tw / 2).toFixed(1)}px, ${(P.y - th + bob).toFixed(1)}px)`;
    tag.style.transform = `scale(${Math.max(0, s).toFixed(3)})`;
  });
}

const COMPONENTES = {recibo, nivel, caja, callout, barras, linea, calendario, subtitulos, pregunta, gancho, etiqueta};
// Alias en inglés para quien escriba escenas en inglés
const ALIAS = {receipt: 'recibo', level: 'nivel', cash: 'caja', bars: 'barras', line: 'linea', calendar: 'calendario', captions: 'subtitulos', endCard: 'pregunta', hook: 'gancho', label: 'etiqueta'};

// ================================================================================================
export async function crearHud({lang = null, parent = document.body, W = 1920, H = 1080, fecha = ''} = {}) {
  if (lang) setLang(lang);
  if (!document.querySelector('link[data-hud]')) {
    const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = new URL('./hud.css', import.meta.url).href; l.dataset.hud = '1';
    const ok = new Promise(r => { l.onload = r; l.onerror = r }); document.head.appendChild(l); await ok;
  }
  await Promise.all(['500', '600', '700'].map(wt => document.fonts.load(`${wt} 80px HudDisplay`, '$0123456789')).concat(['700', '800', '900'].map(wt => document.fonts.load(`${wt} 40px HudText`, 'AÑáé'))).concat([document.fonts.load('800 40px "JetBrains Mono"', '$0')]));
  await document.fonts.ready;
  const root = el('div', 'hud', parent); root.lang = LANG; root.style.width = W + 'px'; root.style.height = H + 'px';
  const items = [];
  const hud = {root, W, H, items, fecha, lang: LANG, tr, money,
    add(f) { items.push(f); return f },
    update(t) { for (const f of items) f(t) },
    proyectar: (v, cam) => proyectar(v, cam, W, H),
    ancla3d: (v, cam, off = {x: 0, y: 0}) => () => { const p = proyectar(typeof v === 'function' ? v() : v, cam, W, H); return {x: p.x + off.x, y: p.y + off.y, visible: p.visible} }};
  for (const [k, f] of Object.entries(COMPONENTES)) hud[k] = p => f(hud, p);
  for (const [a, k] of Object.entries(ALIAS)) hud[a] = hud[k];
  return hud;
}

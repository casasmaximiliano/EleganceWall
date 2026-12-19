#!/usr/bin/env python3
"""Arma un episodio a partir de la voz real (voz/EP/lineas.json) y del plan (guiones/EP_plan*.json).
Salidas en out/EP/: timeline.json (cada línea con su inicio), edl.json (tomas), hud_datos.js (eventos HUD con tiempos absolutos)
y, con --audio, la mezcla final (voz + música por sección + SFX, con ducking, a -14 LUFS).
    python3 episodio.py ep01 [--audio] [--lang en]

PLAN (guiones/ep01_plan_*.json, se fusionan todos):
{"secciones": {"<i>": {"musica": "tema_verano", "antes": {"dur": 2.4, "toma": "H", "p": {}, "hud": [{"c": "nivel", ...}], "sfx": [...]}}},
 "lineas": {"s02_l03": {
     "toma": "K" | {"k": "K", "p": {...}} | [{"k": "K", "en": 0}, {"k": "L", "en": 0.5}],   # en = fracción de la línea donde corta
     "pausa": 0.45,                      # silencio después de la línea (por defecto PAUSA)
     "sub": {"en": "Rent: $2,500 a month.", "es": "..."},   # subtítulo corto (opcional), dura la línea
     "hud": [{"c": "callout", "palabra": "two thousand", "hasta": "fin", ...args del componente}],
     "caja": [{"v": 52500, "palabra": "seven thousand"}],   # nuevos valores de la caja
     "sfx": [{"s": "ka_ching", "palabra": "...", "gan": -8}]}}}
Tiempos dentro de una línea: "palabra" (texto que aparece en la línea; el tiempo es proporcional a su posición) o "en" (fracción 0–1).
"hasta": "fin" (fin de la línea), "seccion" (fin de la sección), "linea:sXX_lYY" (inicio de esa línea), o segundos de duración (número).
Componentes HUD: los de lib/hud.js (recibo, nivel, caja, callout, barras, linea, calendario, subtitulos, pregunta, gancho, etiqueta) + ocultos, fuentes.
Para el recibo: {"c": "recibo", "id": "n1", ...} crea uno; {"c": "recibo_linea", "id": "n1", "icon": "key", "label": {...}, "amount": -7500, "palabra": "..."} le suma líneas.
"""
import json, sys, os, glob, re, subprocess
import numpy as np

AQ = os.path.dirname(os.path.abspath(__file__))
EP = sys.argv[1]
LANG = sys.argv[sys.argv.index('--lang') + 1] if '--lang' in sys.argv else 'en'
OUT = f'{AQ}/out/{EP}'
os.makedirs(OUT, exist_ok=True)
T0 = 0.3            # la primera palabra arranca acá
PAUSA = 0.42        # entre líneas
PAUSA_SEC = 0.9     # entre secciones
PREVIO_CORTE = 0.12  # el corte de toma va un poco antes de la voz

lineas = json.load(open(f'{AQ}/voz/{EP}/lineas.json'))
lineas.sort(key=lambda r: (r['sec'], r['n']))
plan = {'secciones': {}, 'lineas': {}}
for f in sorted(glob.glob(f'{AQ}/guiones/{EP}_plan*.json')):
    d = json.load(open(f))
    for k in ('secciones', 'lineas'):
        for kk, v in d.get(k, {}).items():
            if kk in plan[k]:
                raise SystemExit(f'{f}: {k}.{kk} repetido')
            plan[k][kk] = v
clave = lambda r: f"s{r['sec']:02d}_l{r['n']:02d}"


def t_en(r, ev):
    """tiempo absoluto de un evento dentro de la línea r"""
    if 'palabra' in ev:
        txt = r['texto'].lower(); i = txt.find(ev['palabra'].lower())
        if i < 0:
            raise SystemExit(f"{clave(r)}: no encuentro «{ev['palabra']}» en «{r['texto']}»")
        return r['t0'] + r['dur'] * (i / max(1, len(txt)))
    return r['t0'] + r['dur'] * ev.get('en', 0) + ev.get('mas', 0)


# ---------- línea de tiempo
t = T0; secs = sorted({r['sec'] for r in lineas}); tl = []; edl = []; hud = []; cajas = []; sfx = []; musica = []; antes_sec = {}
for s in secs:
    ps = plan['secciones'].get(str(s), {})
    if s != secs[0]:
        t += PAUSA_SEC
    if 'antes' in ps:      # tarjeta de nivel u otro bloque sin voz
        a = ps['antes']; antes_sec[s] = (t, t + a['dur'])
        if a.get('toma'):
            edl.append({'k': a['toma'], 'p': a.get('p', {}), 't0': t})
        for ev in a.get('hud', []):
            e = dict(ev); e['t0'] = t + e.pop('mas', 0)
            if e['c'] == 'nivel': e.setdefault('dur', a['dur'])
            hud.append(e)
        for ev in a.get('sfx', []):
            sfx.append({'s': ev['s'], 't': t + ev.get('mas', 0), 'gan': ev.get('gan', -6)})
        t += a['dur']
    if ps.get('musica'):
        musica.append({'tema': ps['musica'], 't0': antes_sec.get(s, (t, 0))[0], 'gan': ps.get('musica_gan', 0)})
    for r in [r for r in lineas if r['sec'] == s]:
        pl = plan['lineas'].get(clave(r), {})
        r = dict(r, t0=round(t, 3), t1=round(t + r['dur'], 3), clave=clave(r)); tl.append(r)
        tomas = pl.get('toma')
        if tomas is not None:
            tomas = tomas if isinstance(tomas, list) else [tomas]
            for tk in tomas:
                tk = {'k': tk} if isinstance(tk, str) else tk
                ini = r['t0'] + r['dur'] * tk.get('en', 0) - (PREVIO_CORTE if not tk.get('en') else 0)
                if edl and edl[-1]['k'] == tk['k'] and edl[-1]['p'] == tk.get('p', {}) and not tk.get('corte'):
                    continue   # misma toma: sigue sin corte
                edl.append({'k': tk['k'], 'p': tk.get('p', {}), 't0': round(max(0, ini), 3)})
        r['_pl'] = pl
        t = r['t1'] + pl.get('pausa', PAUSA)
DUR = round(t + 1.5, 3)
if not edl or edl[0]['t0'] > 1.0:
    raise SystemExit('la primera línea necesita una toma')
edl[0]['t0'] = 0
for i, e in enumerate(edl):
    e['t1'] = edl[i + 1]['t0'] if i + 1 < len(edl) else DUR
    e['dur'] = round(e['t1'] - e['t0'], 3)
    if e['dur'] < .5:
        print(f"AVISO toma {e['k']} dura {e['dur']} s en {e['t0']}")

# ---------- eventos por línea
def resolver(v):
    """tiempos anidados: {"linea": "sXX_lYY", "palabra"|"en": ...} → "t" absoluto (p. ej. ocultos.revela[].t, recibo.states[].t)"""
    if isinstance(v, list):
        return [resolver(x) for x in v]
    if isinstance(v, dict):
        if 'linea' in v and ('palabra' in v or 'en' in v):
            r = next(x for x in tl if x['clave'] == v['linea'])
            out = {k: resolver(x) for k, x in v.items() if k not in ('linea', 'palabra', 'en', 'mas')}
            out['t'] = round(t_en(r, v), 3)
            return out
        return {k: resolver(x) for k, x in v.items()}
    return v


fin_sec = {}
for r in tl:
    fin_sec[r['sec']] = r['t1']
for r in tl:
    pl = r.pop('_pl')
    if pl.get('sub'):
        hud.append({'c': 'sub', 't0': r['t0'] + pl.get('sub_en', 0) * r['dur'], 't1': r['t1'] + .15, 'text': pl['sub']})
    for ev in pl.get('hud', []):
        e = {k: resolver(v) for k, v in ev.items() if k not in ('palabra', 'en', 'mas', 'hasta')}
        e['t0'] = round(t_en(r, ev), 3)
        h = ev.get('hasta')
        if h == 'fin': e['t1'] = r['t1'] + .2
        elif h == 'seccion': e['t1'] = fin_sec[r['sec']] + .3
        elif isinstance(h, str) and h.startswith('linea:'):
            e['t1'] = next(x['t0'] for x in tl if x['clave'] == h[6:]) - .05
        elif isinstance(h, (int, float)): e['t1'] = e['t0'] + h
        hud.append(e)
    for ev in pl.get('caja', []):
        cajas.append({'t': round(t_en(r, ev), 3), 'v': ev['v'], **({'reset': True} if ev.get('reset') else {})})
    for ev in pl.get('sfx', []):
        sfx.append({'s': ev['s'], 't': round(t_en(r, ev), 3), 'gan': ev.get('gan', -6), 'hasta': ev.get('hasta')})

json.dump({'dur': DUR, 'lineas': tl}, open(f'{OUT}/timeline.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'dur': DUR, 'fps': 24, 'tomas': edl}, open(f'{OUT}/edl.json', 'w'), ensure_ascii=False, indent=1)
datos = {'dur': DUR, 'hud': hud, 'caja': sorted(cajas, key=lambda c: c['t'])}
open(f'{OUT}/hud_datos.js', 'w').write('export default ' + json.dumps(datos, ensure_ascii=False) + ';\n')
print(f'{EP}: {len(tl)} líneas, {len(edl)} tomas, {len(hud)} eventos HUD, {len(cajas)} cambios de caja, {len(sfx)} SFX · {DUR / 60:.2f} min')
faltan = [r['clave'] for r in tl if r['clave'] not in plan['lineas']]
if faltan:
    print('líneas sin plan:', len(faltan), faltan[:8])

# ---------- audio
if '--audio' in sys.argv:
    SR = 48000

    def leer(p):
        raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
        return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()

    def media(x, w):
        c = np.cumsum(np.concatenate([[0.], x.astype(np.float64)])); r = (c[w:] - c[:-w]) / w; pad = len(x) - len(r)
        return np.pad(r, (pad // 2, pad - pad // 2), 'edge').astype(np.float32)

    db = lambda x: 10 ** (x / 20)
    N = int(DUR * SR)
    voz = np.zeros((N, 2), np.float32); mus = np.zeros((N, 2), np.float32); fx = np.zeros((N, 2), np.float32)

    def poner(dst, a, t, g=0.0, hasta=None):
        i = int(t * SR)
        if hasta:
            a = a[:int(hasta * SR)].copy(); n = min(len(a), int(.25 * SR)); a[-n:] *= np.linspace(1, 0, n)[:, None]
        j = min(N, i + len(a)); dst[i:j] += a[:j - i] * db(g)

    for r in tl:
        poner(voz, leer(f"{AQ}/voz/{EP}/{r['wav']}"), r['t0'])
    for i, m in enumerate(musica):
        t1 = musica[i + 1]['t0'] + .8 if i + 1 < len(musica) else DUR
        a = leer(f"{AQ}/musica/{m['tema']}.wav"); L = int((t1 - m['t0']) * SR)
        a = np.tile(a, (L // len(a) + 1, 1))[:L] * db(m['gan'])
        fi, fo = int(.8 * SR), int(1.2 * SR)
        a[:fi] *= np.linspace(0, 1, fi)[:, None]; a[-fo:] *= np.linspace(1, 0, fo)[:, None]
        poner(mus, a, m['t0'])
    cache = {}
    for e in sfx:
        f = f"{AQ}/sfx/{e['s']}.wav" if os.path.exists(f"{AQ}/sfx/{e['s']}.wav") else f"{AQ}/musica/{e['s']}.wav"
        cache.setdefault(f, leer(f)); poner(fx, cache[f], e['t'], e['gan'], e.get('hasta'))
    env = media((media(np.abs(voz).max(1), int(.05 * SR)) > .02).astype(np.float32), int(.3 * SR))
    pista = voz + mus * (1 - env * (1 - db(-10)))[:, None] * db(-3) + fx * (1 - env * (1 - db(-10)))[:, None]
    pk = np.abs(pista).max()
    if pk > .98: pista *= .98 / pk
    wav = f'{OUT}/mezcla_{LANG}.wav'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), wav],
                   input=pista.tobytes(), check=True)
    print('audio', wav)

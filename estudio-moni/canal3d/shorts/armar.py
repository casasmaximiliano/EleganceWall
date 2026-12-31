"""python3 shorts/armar.py  → out/shorts/<id>/{plan.json,audio.wav}: tomas (a cuadros), subtítulos alineados con la voz (pocketsphinx) y audio cortado de la mezcla."""
import json, os, re, subprocess, sys, wave
import numpy as np
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, 'shorts')
from datos import SHORTS
from pocketsphinx import Decoder
FPS, SR, COLA = 24, 48000, 1.5
SECO = {'ep04', 'ep05', 'ep06'}   # terminan en el remate: sin cola de música ni placa final
FUENTE = {'ep01': '../youopen/publicar/ep01/ep01_en.mp4', 'ep02': 'out/ep02/mezcla_en.wav', 'ep03': 'out/ep03/mezcla_en.wav', 'ep04': 'out/ep04/mezcla_en.wav', 'ep05': 'out/ep05/mezcla_en.wav', 'ep06': 'out/ep06/mezcla_en.wav'}   # la mezcla ya trae voz_gan y fondo_gan
AJ = json.load(open('shorts/encuadres.json')) if os.path.exists('shorts/encuadres.json') else {}
def leer(f, sr, ch):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ar', str(sr), '-ac', str(ch), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.int16).reshape(-1, ch)
MIX, M16, TL, EDL = {}, {}, {}, {}
for ep in {SHORTS[s]['ep'] for s in (sys.argv[1:] or SHORTS)}:
    MIX[ep] = leer(FUENTE[ep], SR, 2).astype(np.float32); M16[ep] = leer(FUENTE[ep], 16000, 1)[:, 0]
    TL[ep] = json.load(open(f'out/{ep}/timeline.json'))['lineas']; EDL[ep] = json.load(open(f'out/{ep}/edl.json'))['tomas']
TEMAS = {}
def cola_limpia(A, corte, ep):
    '''la cola no puede traer la voz de la línea siguiente del largo: desde `corte` (muestras) sigue solo la música, en fase y al mismo nivel (se busca por correlación)'''
    if corte >= len(A): return A
    if not TEMAS:
        for t in ('apertura', 'cierre', 'construccion', 'invierno', 'tension', 'verano'): TEMAS[t] = leer(f'musica/tema_{t}.wav', SR, 2).astype(np.float32)
    h = min(corte, 14 * SR); v = A[corte - h:corte].mean(1); v = v - v.mean(); mejor = (0, None, 0)
    for t, m in TEMAS.items():
        x = m.mean(1); L = len(x); x2 = np.concatenate([x, x[:h]]); n = 1 << int(np.ceil(np.log2(len(x2) + h)))
        c = np.fft.irfft(np.fft.rfft(x2, n) * np.conj(np.fft.rfft(v, n)), n)[:L]; cs = np.r_[0, (x2.astype(np.float64) ** 2).cumsum()]; e = np.sqrt(np.maximum(1, cs[h:h + L] - cs[:L])); q = c / e / np.sqrt((v ** 2).sum()); k = int(q.argmax())
        if q[k] > mejor[0]: mejor = (q[k], t, k)
    q, t, k = mejor; m = TEMAS[t]; idx = lambda a, b: np.arange(k + a, k + b) % len(m)
    w = m[idx(0, h)].mean(1); gan = float((w * v).sum() / (w * w).sum()) * 1.5; B = A.copy(); n = len(A) - corte; f = int(.09 * SR); r = np.linspace(0, 1, f)[:, None]
    B[corte:] = m[idx(h, h + n)] * gan; B[corte - f:corte] = A[corte - f:corte] * (1 - r) + m[idx(h - f, h)] * gan * r
    print(f'   cola: {t}, correlación {q:.2f}, ganancia {gan:.2f}, corte {corte / SR:.2f} s de {len(A) / SR:.2f}'); return B
DEC = {None: Decoder(samprate=16000, lm=None, loglevel='FATAL'), 1e-120: Decoder(samprate=16000, lm=None, loglevel='FATAL', beam=1e-120, wbeam=1e-100, pbeam=1e-120)}
EXTRA = {"russ's": 'R AH S AH Z', "rent's": 'R EH N T S', 'brandt': 'B R AE N T', 'soundproof': 'S AW N D P R UW F', 'politest': 'P AH L AY T AH S T', 'pm': 'P IY EH M', 'unjam': 'AH N JH AE M', 'microfiber': 'M AY K R OW F AY B ER'}
norm = lambda w: re.sub(r"[^a-z']", '', w.lower().replace('’', "'"))
def palabras(s): return [w for w in (norm(x) for x in re.split(r'[\s\-]+', s)) if w]
def casar(seg, ws):
    '''si faltan palabras sueltas, las ubica entre las vecinas que sí se alinearon'''
    pos, j = {}, 0
    for w, a, b in seg:
        while j < len(ws) and ws[j] != w: j += 1
        if j == len(ws): return None
        pos[j] = (a, b); j += 1
    ks = sorted(pos)
    if not ks or ks[0] > 2 or ks[-1] < len(ws) - 3: return None
    out = []
    for i, w in enumerate(ws):
        if i in pos: out.append((w, *pos[i])); continue
        ant = [k for k in ks if k < i]; sig = [k for k in ks if k > i]
        a = pos[ant[-1]][1] if ant else pos[sig[0]][0] - .15 * (sig[0]); b = pos[sig[0]][0] if sig else a + .2 * (len(ws) - 1 - ant[-1])
        ia = ant[-1] if ant else -1; ib = sig[0] if sig else len(ws); u = (b - a) / (ib - ia - 1)
        out.append((w, a + u * (i - ia - 1), a + u * (i - ia)))
    return out
def alinear(ep, l):
    """[(palabra, t0, t1)] relativo al episodio. Prueba varios márgenes y haces de búsqueda; si nada sirve, reparte por largo."""
    ws = palabras(re.sub(r'\b202([456])\b', lambda m: 'twenty twenty-' + {'4': 'four', '5': 'five', '6': 'six'}[m.group(1)], l['texto'])); t0, t1 = l['t0'], l['t1']; err = ''; mejor = None
    for beam in (None, 1e-120):
        for m0, m1 in ((.1, .15), (.0, .05), (.25, .3), (.05, .4)):
            a = max(0, t0 - m0); pcm = M16[ep][int(a * 16000):int((t1 + m1) * 16000)].tobytes()
            D = DEC[beam]
            for w, f in EXTRA.items():
                if D.lookup_word(w) is None: D.add_word(w, f, True)
            try:
                D.set_align_text(' '.join(ws)); D.start_utt(); D.process_raw(pcm, full_utt=True); D.end_utt()
                seg = [(re.sub(r'\(\d+\)', '', s.word), a + s.start_frame / 100, a + (s.end_frame + 1) / 100) for s in (D.seg() or []) if s.word[0] not in '<[(' ]
                if [s[0] for s in seg] == ws: return seg, True
                m = casar(seg, ws)
                if m and (mejor is None or len(seg) > mejor[1]): mejor = (m, len(seg))
                err = f'{len(seg)}/{len(ws)} ' + ' '.join(x[0] for x in seg)
            except Exception as e: err = str(e)
    v = f"voz/{ep}/{l.get('wav', '')}"   # si la mezcla no alcanza (música o efectos encima), se alinea contra la voz sola, que arranca en t0
    if l.get('wav') and os.path.exists(v):
        D = DEC[1e-120]; D.set_align_text(' '.join(ws)); D.start_utt(); D.process_raw(leer(v, 16000, 1)[:, 0].tobytes(), full_utt=True); D.end_utt()
        seg = [(re.sub(r'\(\d+\)', '', s.word), t0 + s.start_frame / 100, t0 + (s.end_frame + 1) / 100) for s in (D.seg() or []) if s.word[0] not in '<[(']
        if [s[0] for s in seg] == ws: return seg, True
    if mejor and mejor[1] >= len(ws) * .6: return mejor[0], True
    print('  proporcional', l['clave'], err); c = np.cumsum([0] + [len(w) + 1.5 for w in ws]); c = c / c[-1] * (t1 - t0) + t0
    return [(w, c[i], c[i + 1]) for i, w in enumerate(ws)], False
def trozos(txt):
    out = []
    for tr in txt.split(' / '):
        toks = []
        rojo = False
        for m in re.finditer(r'(\*?[“]?)\{([^=}]+)=([^}]+)\}([^\s]*)|(\S+)', tr):
            if m.group(2): d, s = m.group(1) + m.group(2) + m.group(4), m.group(3)
            else: d = s = m.group(5)
            if '*' in d and not rojo: rojo = True; r = True; cierra = d.count('*') > 1 or (d.rstrip('.,”:')[-1:] == '*' and d[0] != '*')
            else: r = rojo; cierra = '*' in d
            if cierra: rojo = False
            toks.append({'d': d.replace('*', ''), 'n': len(palabras(s)), 's': palabras(s), 'r': r})
        out.append(toks)
    return out
solo = sys.argv[1:]
for sid, S in SHORTS.items():
    if solo and sid not in solo: continue
    ep = S['ep']; tl = {l['clave']: i for i, l in enumerate(TL[ep])}; L = TL[ep]; tomas, caps, bigs, audio = [], [], [], []; g = 0   # g = cuadro global
    segs = []
    for clave, txt, big in S['lineas']:
        i = tl[clave]; l = L[i]; prox = L[i + 1]['t0'] if i + 1 < len(L) else l['t1'] + .5
        a = l['t0'] - .08; b = min(prox - .08, l['t1'] + .45)
        if segs and segs[-1]['ult'] == i - 1 and a - segs[-1]['b'] < .3: segs[-1]['b'] = b; segs[-1]['ult'] = i; segs[-1]['ls'].append((l, txt, big))
        else: segs.append({'a': max(0, a), 'b': b, 'ult': i, 'ls': [(l, txt, big)]})
    if ep not in SECO: segs[-1]['b'] = segs[-1]['ls'][-1][0]['t1'] + COLA
    for k, s in enumerate(segs):
        fa = round(s['a'] * FPS); n = round((s['b'] - s['a']) * FPS); base = g / FPS - fa / FPS; fb = fa + n
        E = EDL[ep]; ini = [round(t['t0'] * FPS) for t in E] + [10**9]
        x = fa
        fin_real = round((s['ls'][-1][0]['t1'] + .45) * FPS) if k == len(segs) - 1 else fb
        while x < fb:
            j = max(q for q in range(len(E)) if ini[q] <= x); y = min(fb, ini[j + 1])
            if k == len(segs) - 1 and y < fb and fb - y < 1.6 * FPS and y >= fin_real - 12: y = fb          # la cola se queda en la última toma
            tomas.append({'i': j, 'k': E[j]['k'], 'p': E[j]['p'], 'dur': (ini[j + 1] - ini[j]) / FPS if j + 1 < len(E) else E[j]['dur'], 'l0': x - ini[j], 'n': y - x, 'g': g + x - fa}); x = y
        A = MIX[ep][round(fa / FPS * SR):round(fb / FPS * SR)].copy()
        if ep not in SECO and k == len(segs) - 1 and s['ult'] + 1 < len(L): A = cola_limpia(A, round((L[s['ult'] + 1]['t0'] - .1 - fa / FPS) * SR), ep)
        f = int(.05 * SR); r = np.linspace(0, 1, f)[:, None]; A[:f] *= r; A[-f:] *= r[::-1]
        audio.append(A)
        for l, txt, big in s['ls']:
            al, ok = alinear(ep, l); p = 0; tr = trozos(txt); tot = sum(t['n'] for c in tr for t in c)
            dichas = [w for c in tr for t in c for w in t['s']]
            assert dichas == [w for w, *_ in al], (sid, l['clave'], dichas, [w for w, *_ in al])
            for ci, c in enumerate(tr):
                T = []
                for t in c: T.append({'d': t['d'], 'r': t['r'], 't0': round(al[p][1] + base, 3), 't1': round(al[p + t['n'] - 1][2] + base, 3)}); p += t['n']
                caps.append({'t0': T[0]['t0'], 't1': T[-1]['t1'], 'w': T})
                if ci in big:
                    q = next((t for t in T if re.search(r'\d', t['d'])), T[0]); bigs.append({'t': q['t0'], 'txt': big[ci][0], 'col': big[ci][1]})
        g += n
    # tomas de menos de 10 cuadros: las absorbe la vecina
    j = 0
    while j < len(tomas):
        if tomas[j]['n'] < 10 and len(tomas) > 1:
            if j > 0: tomas[j - 1]['n'] += tomas[j]['n']
            else: tomas[1]['l0'] -= tomas[0]['n']; tomas[1]['n'] += tomas[0]['n']; tomas[1]['g'] = 0
            tomas.pop(j)
        else: j += 1
    for a, b in zip(caps, caps[1:]): a['t1'] = min(b['t0'], a['t1'] + .5) if b['t0'] - a['t1'] < .5 else a['t1'] + .35
    caps[-1]['t1'] += .3
    for t in tomas:
        t['aj'] = {**{'f': .5, 'px': 0, 'py': 0}, **AJ.get(ep + ':' + t['k'], {}), **AJ.get(f"{ep}:{t['i']}", {})}
    for t in tomas:   # "k" en encuadres.json cambia la toma entera (p reemplaza); "l0" corre su arranque en cuadros
        if 'k' in t['aj']: t['k'] = t['aj'].pop('k'); t['p'] = {}
        t['l0'] += t['aj'].pop('l0', 0)
        if 'p' in t['aj']: t['p'] = {**(t['p'] or {}), **t['aj'].pop('p')}
    lar = []
    for t in tomas:   # más de 4 s: a mitad, en el comienzo de un trozo de subtítulo, salto a un plano más cerrado
        cs = [round(c['t0'] * FPS) - t['g'] for c in caps]; cs = [c for c in cs if 36 <= c <= t['n'] - 36]
        if t['n'] >= 96 and cs and not t['aj'].get('entera'):
            c = min(cs, key=lambda c: abs(c - t['n'] / 2)); lar.append({**t, 'n': c})
            lar.append({**t, 'n': t['n'] - c, 'l0': t['l0'] + c, 'g': t['g'] + c, 'aj': {**t['aj'], 'f': round(t['aj']['f'] * t['aj'].get('z', .74), 3), 'py': t['aj'].get('py2', t['aj']['py']), 'px': t['aj'].get('px2', t['aj']['px'])}})
        else: lar.append(t)
    tomas = lar
    for a, b in zip(bigs, bigs[1:]): a['t1'] = min(a['t'] + 2.2, b['t'] - .1)
    if bigs: bigs[-1]['t1'] = min(bigs[-1]['t'] + 2.2, g / FPS)
    A = np.concatenate(audio); f = int((.12 if ep in SECO else .4) * SR); A[-f:] *= np.linspace(1, 0, f)[:, None]
    d = f'out/shorts/{sid}'; os.makedirs(d, exist_ok=True)
    w = wave.open(d + '/audio.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.clip(A, -32767, 32767).astype(np.int16).tobytes()); w.close()
    json.dump({'id': sid, 'ep': ep, 'n': g, 'fps': FPS, 'gancho': S['gancho'], 'tomas': tomas, 'caps': caps, 'bigs': bigs, 'fin': 1e9 if ep in SECO else segs[-1]['ls'][-1][0]['t1'] - segs[-1]['b'] + g / FPS}, open(d + '/plan.json', 'w'), ensure_ascii=False, indent=1)
    print(sid, f'{g / FPS:.1f}s', len(tomas), 'tomas', g, 'cuadros')

"""Corta cada tanda de voz (voces_ep.py) en un .wav por línea del guion.
1) fronteras en las pausas del audio con programación dinámica (peso por largo de la línea);
2) verificación: transcribe cada recorte con Gemini (flash-lite) y compara con el texto. Las dudosas se listan.
Salida: voz/epNN/lineas/sSS_lLL.wav (sin silencio al borde) y voz/epNN/lineas.json [{sec, n, quien, texto, wav, dur, sim}]
Uso: python3 alinear_ep.py ep01 [--sin-verificar]
"""
import json, sys, re, os, subprocess, base64, urllib.request, difflib, time, glob

EP = sys.argv[1]
VERIF = '--sin-verificar' not in sys.argv
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), EP)
os.makedirs(f'{D}/lineas', exist_ok=True)


def dur_de(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)


def peso(f):
    return len(f) + 9 * (f.count(':') + f.count('. ') + f.count('?') + f.count(', '))


def cortes(wav, textos):
    dur = dur_de(wav)
    sil = subprocess.run(['ffmpeg', '-i', wav, '-af', 'silencedetect=noise=-38dB:d=0.18', '-f', 'null', '-'], capture_output=True, text=True).stderr
    S = [(float(a), float(b)) for a, b in zip(re.findall(r'silence_start: ([\d.]+)', sil), re.findall(r'silence_end: ([\d.]+)', sil))]
    S = [(a, b) for a, b in S if 0.2 < a < dur - 0.2]
    if len(textos) == 1:
        return [(0.0, dur)]
    W = [peso(f) for f in textos]; tot = sum(W); esp = []; acc = 0
    for w in W[:-1]:
        acc += w; esp.append(acc / tot * dur)
    n, m = len(esp), len(S); INF = 1e9
    assert m >= n, f'{wav}: {m} pausas para {n} fronteras'
    dp = [[INF] * m for _ in range(n)]; prev = [[-1] * m for _ in range(n)]
    c = lambda i, j: abs((S[j][0] + S[j][1]) / 2 - esp[i]) - (S[j][1] - S[j][0]) * 6.0
    for j in range(m):
        dp[0][j] = c(0, j)
    for i in range(1, n):
        best, bj = INF, -1
        for j in range(m):
            if j > 0 and dp[i - 1][j - 1] < best:
                best, bj = dp[i - 1][j - 1], j - 1
            if bj >= 0:
                dp[i][j] = best + c(i, j); prev[i][j] = bj
    j = min(range(m), key=lambda j: dp[n - 1][j]); idx = []
    for i in range(n - 1, -1, -1):
        idx.append(j); j = prev[i][j]
    idx.reverse()
    fr = [S[j] for j in idx]
    out = []; a = 0.0
    for (s0, s1) in fr:
        out.append((a, s0 + .06)); a = s1 - .06
    out.append((a, dur))
    return out


def transcribir(p):
    body = {'contents': [{'parts': [{'inlineData': {'mimeType': 'audio/mp3', 'data': base64.b64encode(open(p, 'rb').read()).decode()}},
                                    {'text': 'Transcribe exactly what is said in this English audio. Write every number in words (e.g. sixty thousand, two point six percent), no digits or symbols. Only the words, no labels. If there is no speech, answer with nothing.'}]}], 'generationConfig': {'temperature': 0}}
    for k in range(6):
        try:
            mod = ['gemini-3.5-flash-lite', 'gemini-3.8-flash'][k % 2]
            r = urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{mod}:generateContent', data=json.dumps(body).encode(),
                                       headers={'Content-Type': 'application/json'})
            return json.load(urllib.request.urlopen(r, timeout=120))['candidates'][0]['content']['parts'][0]['text'].strip()
        except Exception:
            time.sleep(5)
    return ''


norm = lambda s: re.sub(r'[^a-z0-9 ]', '', s.lower().replace('-', ' '))


def segmentos(wav):
    """tramos de habla separados por pausas >= 0.16 s"""
    dur = dur_de(wav)
    sil = subprocess.run(['ffmpeg', '-i', wav, '-af', 'silencedetect=noise=-38dB:d=0.16', '-f', 'null', '-'], capture_output=True, text=True).stderr
    S = [(float(x), float(y)) for x, y in zip(re.findall(r'silence_start: ([\d.]+)', sil), re.findall(r'silence_end: ([\d.]+)', sil))]
    segs, a = [], 0.0
    for s0, s1 in S:
        if s0 - a > .12: segs.append([a, s0])
        a = s1
    if dur - a > .12: segs.append([a, dur])
    return segs


def asignar(trs, textos):
    """DP: reparte los tramos consecutivos entre las líneas maximizando la similitud de texto"""
    n, m = len(textos), len(trs); INF = -1e9
    sim = lambda i, a, b: difflib.SequenceMatcher(None, norm(' '.join(trs[a:b])), norm(textos[i])).ratio()
    best = [[INF] * (m + 1) for _ in range(n + 1)]; prev = [[0] * (m + 1) for _ in range(n + 1)]; best[0][0] = 0
    for i in range(1, n + 1):
        for b in range(1, m + 1):
            for a in range(max(0, b - 14), b):
                if best[i - 1][a] == INF: continue
                v = best[i - 1][a] + sim(i - 1, a, b) * len(norm(textos[i - 1]))
                if v > best[i][b]: best[i][b] = v; prev[i][b] = a
    cuts, b = [], m
    for i in range(n, 0, -1):
        a = prev[i][b]; cuts.append((a, b)); b = a
    return cuts[::-1]


res = []
for tj in sorted(glob.glob(f'{D}/tanda_*.json'), key=lambda p: int(re.findall(r'(\d+)\.json', p)[0])):
    t = json.load(open(tj)); wav = tj.replace('.json', '.wav'); segs = segmentos(wav); trs = []
    for a, b in segs:
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', wav, '-ac', '1', '-ar', '16000', '/tmp/_seg.mp3'], check=True)
        trs.append(transcribir('/tmp/_seg.mp3') if VERIF else '')
    textos = [x['texto'] for x in t['lineas']]
    for (a, b), l in zip(asignar(trs, textos), t['lineas']):
        t0, t1 = max(0, segs[a][0] - .04), segs[b - 1][1] + .06
        o = f"{D}/lineas/s{l['sec']:02d}_l{l['n']:02d}.wav"
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{t0:.3f}', '-to', f'{t1:.3f}', '-i', wav, o], check=True)
        oido = ' '.join(trs[a:b])
        r = {'sec': l['sec'], 'n': l['n'], 'quien': l['quien'], 'texto': l['texto'], 'wav': os.path.relpath(o, D), 'dur': round(t1 - t0, 3),
             'oido': oido, 'sim': round(difflib.SequenceMatcher(None, norm(oido), norm(l['texto'])).ratio(), 2)}
        print(f"s{l['sec']:02d}_l{l['n']:02d} {r['dur']:5.1f}s {r['sim']} | {l['texto'][:48]:48} | {oido[:48]}", flush=True)
        res.append(r)
res.sort(key=lambda r: (r['sec'], r['n']))
json.dump(res, open(f'{D}/lineas.json', 'w'), ensure_ascii=False, indent=1)
mal = [r for r in res if r.get('sim', 1) < .8]
print('líneas', len(res), 'dudosas', len(mal))
for r in mal:
    print('  DUDOSA', r['wav'], r['sim'], '|', r['texto'][:60], '|', r.get('oido', '')[:60])

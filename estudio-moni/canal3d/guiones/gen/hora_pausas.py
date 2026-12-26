# Hora de cada palabra dentro de su línea, según las pausas REALES del .wav (lo usan los planes de ep03).
#   from hora_pausas import reloj; seg = reloj(LIN, f'{AQ}/voz/ep03'); seg('s01_l01', 'three fifty') → segundos desde el inicio de la línea
import os, re, subprocess

def reloj(LIN, dir_voz):
    letras = lambda s: len(re.sub(r'[^a-z0-9 ]', '', s.lower().replace('-', ' ')))
    def pausas(k):
        f = f"{dir_voz}/{LIN[k]['wav']}"
        if not os.path.exists(f): return []
        e = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'silencedetect=noise=-36dB:d=0.14', '-f', 'null', '-'], capture_output=True, text=True).stderr
        return [(a, b) for a, b in zip(map(float, re.findall(r'silence_start: (-?[\d.]+)', e)), map(float, re.findall(r'silence_end: ([\d.]+)', e))) if a > .15 and b < LIN[k]['dur'] - .15]
    def anclas(k):   # [(posición en el texto, segundo)] con cada frontera de frase pegada a su pausa (programación dinámica)
        r = LIN[k]; t, d = r['texto'], r['dur']; cor = [m.end() for m in re.finditer(r'[.,:?](?=\s)', t)]; ps = pausas(k); A = [(0, 0.0, 0.0)]; tot = letras(t)
        hab = d - sum(b - a for a, b in ps); N, M = len(cor), len(ps)
        esp = [letras(t[:c]) / tot * hab for c in cor]; voz = [ps[j][0] - sum(b - a for a, b in ps[:j]) for j in range(M)]   # segundos de voz hasta cada pausa
        best = {(0, 0): (0.0, [])}
        for i in range(N + 1):
            for j in range(M + 1):
                if (i, j) not in best: continue
                c, l = best[(i, j)]
                for q, w, ll in (((i + 1, j), .55, l), ((i, j + 1), (ps[j][1] - ps[j][0]) if j < M else 0, l), ((i + 1, j + 1), abs(esp[i] - voz[j]) if i < N and j < M else 0, l + [(i, j)])):
                    if q[0] <= N and q[1] <= M and (q not in best or c + w < best[q][0]): best[q] = (c + w, ll)
        return A + [(cor[i], *ps[j]) for i, j in best[(N, M)][1]] + [(len(t), d, d)]
    ANC = {k: anclas(k) for k in LIN}
    def seg(k, w):   # segundo de la línea k en que empieza la palabra w
        t = LIN[k]['texto']; i = t.lower().find(w.lower()); assert i >= 0, f'{k}: no está «{w}» en «{t}»'
        for (c0, _, s0), (c1, s1, _) in zip(ANC[k], ANC[k][1:]):
            if c0 <= i < c1: return s0 + (s1 - s0) * letras(t[c0:i]) / max(1, letras(t[c0:c1]))
    return seg

"""python3 shorts/qa.py <salida_dir> ids…  → hoja de cuadros por short + chequeos técnicos (tamaño, duración, audio, negros, cortes contra el plan, parpadeo de 1 cuadro)."""
import json, subprocess, sys
import numpy as np
from concurrent.futures import ThreadPoolExecutor
def rev(s):
    f = f'out/shorts/{s}/{s}.mp4'; P = json.load(open(f'out/shorts/{s}/plan.json')); R = lambda *a: subprocess.run(a, capture_output=True, text=True)
    inf = R('ffprobe', '-v', 'error', '-show_entries', 'stream=width,height,nb_frames,duration', '-of', 'csv=p=0', f).stdout.split()
    lo = [l.strip() for l in R('ffmpeg', '-i', f, '-af', 'ebur128=peak=true', '-vn', '-f', 'null', '-').stderr.splitlines()[-14:] if 'I:' in l or 'Peak:' in l]
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', 'scale=108:192,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
    V = np.frombuffer(raw, np.uint8).reshape(-1, 192, 108).astype(np.float32); d = np.abs(np.diff(V, axis=0)).mean((1, 2)); cor = {t['g'] for t in P['tomas']}
    raros = [i + 1 for i in np.nonzero(d > 14)[0] if not any(abs(i + 1 - c) <= 1 for c in cor)]
    pop = [i for i in range(1, len(V) - 1) if ((np.abs(V[i] - V[i-1]) > 40) & (np.abs(V[i] - V[i+1]) > 40) & (np.abs(V[i-1] - V[i+1]) < 10)).mean() > .004]
    n = 24; ts = [(i + .5) * P['n'] / n / 24 for i in range(n)]; sel = '+'.join(f'eq(n\\,{int(t * 24)})' for t in ts)
    R('ffmpeg', '-v', 'error', '-y', '-i', f, '-vf', f"select='{sel}',scale=160:-1,tile=12x2", '-frames:v', '1', '-q:v', '3', f'{sys.argv[1]}/qa_{s}.jpg')
    return f"{s}: {inf} plan {P['n']} | {lo} | negros {int((V.mean((1, 2)) < 6).sum())} | cortes raros {raros} | pops {pop}"
with ThreadPoolExecutor(3) as ex: [print(x) for x in ex.map(rev, sys.argv[2:])]

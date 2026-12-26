"""python3 shorts/arreglar_cola.py <salida_dir> ids…  → copia de un Short ya armado con la cola limpia (solo música después de la última palabra). La imagen no se toca."""
import json, os, subprocess, sys
import numpy as np
src = open('shorts/armar.py').read(); i = src.index('TEMAS = {}'); j = src.index('DEC = {None:')
SR = 48000
def leer(f, sr, ch): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ar', str(sr), '-ac', str(ch), '-f', 's16le', '-'], capture_output=True, check=True).stdout, np.int16).reshape(-1, ch)
exec(src[i:j]); sys.path.insert(0, 'shorts'); from datos import SHORTS
for s in sys.argv[2:]:
    ep = s[:4]; f = f'out/shorts/{s}/{s}.mp4'; P = json.load(open(f'out/shorts/{s}/plan.json')); L = json.load(open(f'out/{ep}/timeline.json'))['lineas']
    k = next(n for n, l in enumerate(L) if l['clave'] == SHORTS[s]['lineas'][-1][0]); corte = P['fin'] + L[k + 1]['t0'] - L[k]['t1'] - .1; print(s, f'corte {corte:.2f} s de {P["n"] / 24:.2f}')
    A = cola_limpia(leer(f, SR, 2).astype(np.float32), round(corte * SR), ep); n = int(.4 * SR); A[-n:] *= np.linspace(1, 0, n)[:, None]
    sal = f'{sys.argv[1]}/{s}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', sal], input=np.clip(A, -32767, 32767).astype(np.int16).tobytes(), check=True)

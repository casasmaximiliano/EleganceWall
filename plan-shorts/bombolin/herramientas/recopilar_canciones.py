"""Recopilación de canciones: comprime cada tramo una sola vez (HEVC), corta los finales mudos, mide SSIM y une con el audio limpio.
Uso: python3 herramientas/recopilar_canciones.py ficha.json comp|unir
ficha: {"dir": "...", "salida": "nombre.mp4", "canciones": [{"id": "shhh", "video": "ruta.mp4", "ini": 352.776, "audio": "opcional.wav", "callada": false}]}"""
import json, os, re, subprocess as sp, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
F = json.load(open(sys.argv[1])); D = F["dir"]; SR = 48000
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def au(p): return np.frombuffer(sp.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
def audio(c):
    """«salta»: segundos que se sacan del comienzo, en imagen y sonido (p. ej. 0.35 si el tramo empieza con el círculo amarillo)"""
    x = au(c.get("audio") or f"{B}/canciones/{c['id']}/cancion.mp3")
    if c.get("salta"):
        x = x[int(c["salta"] * SR):]; x[:1440] *= np.linspace(0, 1, 1440)[:, None]
    return x
def cuadros(c, x):
    """hasta 0,4 s después de lo último que suena (o el fin de la canción)"""
    e = np.abs(x).max(1); k = np.nonzero(e > 0.012)[0][-1] / SR
    return int(round(min(k + 0.4, len(x) / SR - 0.05) * 60))
def nf(p): return int(sp.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip().strip(","))
def comp(c):
    h = f"{D}/h_{c['id']}.mp4"; n = cuadros(c, audio(c)); ss = max(0, round((c.get("ini", 0) + c.get("salta", 0)) * 60) / 60 - 0.004)
    ent = ["-ss", f"{ss:.4f}", "-i", c["video"]]
    if not os.path.exists(h):
        t = h[:-4] + "_t.mp4"
        sp.run(["nice", "ffmpeg", "-nostdin", "-v", "error", "-y", *ent, "-an", "-frames:v", str(n), "-c:v", "libx265", "-preset", "fast", "-crf", "23", "-g", "120", "-x265-params", "log-level=error:pools=2:open-gop=0", "-tag:v", "hvc1", "-pix_fmt", "yuv420p", t], check=True); os.rename(t, h)
    # «-t»: sin él seguía leyendo el capítulo entero y llenó la memoria (13 GB, 28/12)
    st = f"{D}/ss_{c['id']}.txt"
    sp.run(["ffmpeg", "-nostdin", "-v", "error", "-i", h, "-t", f"{n / 60 + 0.1:.3f}", *ent, "-lavfi", f"[0:v]setpts=N/60/TB,scale=1280:-2[a];[1:v]trim=end_frame={n},setpts=N/60/TB,scale=1280:-2[b];[a][b]ssim=stats_file={st}:shortest=1", "-f", "null", "-"], check=True)
    v = [float(q) for q in re.findall(r"All:([\d.]+)", open(st).read())]; s = [np.mean(v[k:k + 60]) for k in range(0, len(v), 60)]
    print(c["id"], "SSIM %.3f peor %.3f (s %d)" % (np.mean(v), min(s), int(np.argmin(s))), "MB %.1f" % (os.path.getsize(h) / 1e6), nf(h), n, flush=True)
def unir():
    ch = au(B + "/sfx/brillito.mp3"); ch = ch / np.abs(ch).max() * 0.42; ch = ch[:int(2.4 * SR)]; k = int(.5 * SR); ch[-k:] *= np.linspace(1, 0, k)[:, None]
    A, L, t = [], [], 0
    for c in F["canciones"]:
        h = f"{D}/h_{c['id']}.mp4"; n = nf(h); x = audio(c); m = n * SR // 60
        x = np.pad(x, ((0, max(0, m - len(x))), (0, 0)))[:m]; q = int(.25 * SR); x[-q:] *= np.linspace(1, 0, q)[:, None]
        if c.get("callada"): x[:len(ch)] += ch
        A.append(np.clip(x * 0.95, -1, 1)); L.append(f"file '{h}'\n"); print(f"{int(t // 60)}:{int(t % 60):02d}", c["id"], n); t += n / 60
    open(D + "/lista.txt", "w").writelines(L)
    sp.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", D + "/todo.wav"], input=np.concatenate(A).astype(np.float32).tobytes(), check=True)
    sp.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", D + "/lista.txt", "-i", D + "/todo.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-tag:v", "hvc1", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{D}/{F['salida']}"], check=True)
    print("total", round(t, 1), "s", round(os.path.getsize(f"{D}/{F['salida']}") / 1e6, 1), "MB")
if sys.argv[2] == "comp":
    with ThreadPoolExecutor(2) as e: list(e.map(comp, F["canciones"]))
else: unir()

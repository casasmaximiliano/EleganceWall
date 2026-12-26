"""Une una recopilación entrelazada sin recodificar los capítulos: cada tramo ya está en HEVC con los mismos parámetros
(ver HEVC abajo) y solo se recodifican las uniones, con un fundido corto a azul noche. El sonido se arma entero aparte, con
cada tramo a -16 LUFS y fundido de 0,25 s en cada corte.
Uso: unir_entrelazada.py SALIDA.mp4 TRAMO…    TRAMO = u:VIDEO  (unión, se codifica)  |  c:HEVC:ORIGINAL:INICIO  (capítulo)
HEVC: ffmpeg -ss INICIO -to FIN -i ORIGINAL -an -vf fps=60 -c:v libx265 -preset fast -crf 21 -pix_fmt yuv420p
      -x265-params keyint=240:repeat-headers=1:open-gop=0:vbv-maxrate=5000:vbv-bufsize=10000 -tag:v hvc1 SALIDA
Deja SALIDA.json con el segundo en que empieza cada tramo."""
import json
import os
import subprocess
import sys

SAL, TR, D = sys.argv[1], sys.argv[2:], 0.3
X = "log-level=error:keyint=240:repeat-headers=1:open-gop=0:vbv-maxrate=5000:vbv-bufsize=10000"


def run(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], check=True)


def cuadros(f):
    return int(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries",
                                        "stream=nb_read_packets", "-of", "csv=p=0", f]).decode().strip().strip(","))


ts, wavs, ini, t = [], [], [], 0.0
for k, tr in enumerate(TR):
    p = tr.split(":")
    if p[0] == "u":
        v, orig, a = f"{SAL}.u{k}.mp4", p[1], 0.0
        n = cuadros(orig) / 60
        f = ("" if k == 0 else f"fade=t=in:st=0:d={D}:color=0x14205a,") + f"fade=t=out:st={n - D:.3f}:d={D}:color=" + ("black" if k == len(TR) - 1 else "0x14205a")
        run("-i", orig, "-an", "-vf", "fps=60," + f, "-c:v", "libx265", "-preset", "fast", "-crf", 20, "-pix_fmt", "yuv420p", "-x265-params", X, "-tag:v", "hvc1", v)
    else:
        v, orig, a = p[1], p[2], float(p[3])
    n = cuadros(v) / 60
    r = subprocess.run(["ffmpeg", "-nostats", "-ss", str(a), "-t", str(n), "-i", orig, "-vn", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    g = max(-8.0, min(8.0, -16.0 - float(r.rsplit("I:", 1)[1].split("LUFS")[0])))
    w, m = f"{SAL}.{k}.wav", f"{SAL}.{k}.ts"
    run("-ss", a, "-t", n, "-i", orig, "-vn", "-af", f"volume={g:.2f}dB,alimiter=limit=0.95:level=0,aresample=48000,apad,atrim=0:{n:.5f},afade=t=in:d=0.08,afade=t=out:st={n - 0.25:.3f}:d=0.25",
        "-ac", 2, "-c:a", "pcm_s16le", w)
    run("-i", v, "-c", "copy", "-bsf:v", "hevc_mp4toannexb", "-f", "mpegts", m)
    print(f"tramo {k}: empieza {t:.2f}, dura {n:.2f}, volumen {g:+.1f} dB", flush=True)
    ts.append(m), wavs.append(w), ini.append(round(t, 2))
    t += n
for ext, xs in (("v", ts), ("a", wavs)):
    open(f"{SAL}.{ext}.txt", "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in xs))
run("-f", "concat", "-safe", 0, "-i", SAL + ".a.txt", "-c:a", "aac", "-b:a", "160k", SAL + ".m4a")
run("-fflags", "+genpts", "-f", "concat", "-safe", 0, "-i", SAL + ".v.txt", "-i", SAL + ".m4a", "-map", "0:v", "-map", "1:a", "-c", "copy", "-tag:v", "hvc1", "-movflags", "+faststart", SAL)
for x in ts + wavs + [SAL + ".v.txt", SAL + ".a.txt", SAL + ".m4a"]:
    os.remove(x)
json.dump(dict(inicios=ini, total=round(t, 2)), open(SAL + ".json", "w"))
print("LISTO", SAL, ini, round(t, 1), f"{os.path.getsize(SAL) / 1e6:.0f} MB")

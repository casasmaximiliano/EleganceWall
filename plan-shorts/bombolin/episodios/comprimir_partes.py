"""Comprime un video largo por partes (retoma si se corta) y controla la calidad de cada una.

Un especial de 20 min con comprimir.py (dos pasadas) no entra en las 2 h de una tarea; esto tarda cerca de la mitad
o menos. Cada parte se comprime en H.265 con calidad fija, se compara cuadro por cuadro (SSIM) y al final se unen con
el audio del video completo.

Uso: python3 comprimir_partes.py CARPETA_PARTES ORIGINAL_UNIDO.mp4 SALIDA.mp4 [--crf 23] [--max-mb 440]
"""
import argparse, glob, json, os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comprimir import MEAN_MIN, SEC_MIN, check


def cuadros(p):
    return int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                               "stream=nb_read_packets", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip().strip(","))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("partes"); ap.add_argument("orig"); ap.add_argument("out")
    ap.add_argument("--crf", type=int, default=23); ap.add_argument("--max-mb", type=float, default=440)
    a = ap.parse_args()
    ps = sorted(glob.glob(os.path.join(a.partes, "t??de*.mp4")))
    d = a.out + f".partes{a.crf}"
    os.makedirs(d, exist_ok=True)
    res = []
    for p in ps:
        o = os.path.join(d, os.path.basename(p)); j = o + ".json"
        if not os.path.exists(j) or os.path.getmtime(j) < os.path.getmtime(p):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-an", "-c:v", "libx265", "-preset", "superfast", "-crf", str(a.crf),
                            "-pix_fmt", "yuv420p", "-x265-params", "aq-mode=3:log-level=error", "-fps_mode", "passthrough",
                            "-tag:v", "hvc1", o], check=True)
            m, w, bad = check(p, o)
            json.dump([m, w, bad, cuadros(p), cuadros(o)], open(j, "w"))
        r = json.load(open(j)); res.append(r)
        print(time.strftime("%H:%M"), os.path.basename(p), f"{os.path.getsize(o) / 2**20:.1f} MB", [round(x, 3) for x in r[:2]], r[2], r[3] == r[4], flush=True)
    lst = os.path.join(d, "lista.txt")
    open(lst, "w").write("".join(f"file '{os.path.abspath(os.path.join(d, os.path.basename(p)))}'\n" for p in ps))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", a.orig, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-tag:v", "hvc1", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", a.out], check=True)
    mb = os.path.getsize(a.out) / 2 ** 20
    n, n0 = cuadros(a.out), cuadros(a.orig)
    mean = sum(r[0] * r[3] for r in res) / sum(r[3] for r in res)
    print(f"{os.path.basename(a.out)}: {mb:.1f} MB, SSIM promedio {mean:.3f}, peor segundo {min(r[1] for r in res):.3f}, cuadros {n}/{n0}")
    if mb > a.max_mb or mean < MEAN_MIN or any(r[2] for r in res) or n != n0:
        print("NO PASA EL CONTROL"); sys.exit(1)
    print("OK calidad")


if __name__ == "__main__":
    main()

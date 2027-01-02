"""Renderiza escenas sueltas (uniones de una recopilación, pruebas) con el motor y las voces de verdad.
Uso: uniones.py MODULO CACHE hoja SALIDA.jpg [ESCENA…] | uniones.py MODULO CACHE video CARPETA [ESCENA…]
El módulo trae UNIONES (escenas como en eps_*.py) y STAGE (puesta en escena de cada una). BOMBOLIN_RES=1440."""
import importlib
import os
import subprocess
import sys
import wave
from multiprocessing import Pool

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import programa as PG  # noqa: E402
import taller as T  # noqa: E402

E, R, RT = PG.E, PG.R, PG.RT


def armar(mod, k, cache):
    R.set_lang("es")
    m = importlib.import_module(mod)
    PG.STAGE[(mod, k)] = m.STAGE[k]
    segs = [PG.scene_seg(m.UNIONES[k], (mod, k))]
    ev, total = PG.timeline(segs, "voces", cache)
    return segs, ev, total


def pintor(mod, k, cache, W, H):
    segs, ev, total = armar(mod, k, cache)
    n = max(E.EPISODES)
    P = E.Painter(W, H, E.EPISODES[n], "es", segs, ev, int(total * 60) + 1, False)
    luz, mis = RT.Luz(segs, ev, W, H), RT.Mision(segs, ev, W, H)
    return lambda f: mis.aplicar(luz.aplicar(P.frame(f, None), f / 60), f / 60).convert("RGB"), segs, ev, total


def _hoja(a):
    mod, k, cache = a
    cu, _, ev, _ = pintor(mod, k, cache, 1280, 720)
    out = []
    for i, e in enumerate(ev):
        d = len(e["a"]) / E.SR
        for p in (0.25, 0.8):
            f = int((e["t"] + p * d) * 60)
            for g in range(max(0, f - 5), f):
                cu(g)
            im = cu(f)
            out.append(((k, i, p), im.resize((640, 360)).tobytes(), (640, 360), f"{k}.{i} {e['sp']}: {e['text']}"))
    return out


def _tramo(a):
    mod, k, cache, f0, f1, sal, W, H = a
    cu, *_ = pintor(mod, k, cache, W, H)
    for f in range(max(0, f0 - 90), f0):
        cu(f)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "60", "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-pix_fmt", "yuv420p", sal], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(cu(f).tobytes())
    p.stdin.close()
    return p.wait()


def main():
    mod, cache, cmd, sal = sys.argv[1:5]
    N = len(importlib.import_module(mod).UNIONES)
    ks = [int(x) for x in sys.argv[5:]] or list(range(N))
    D = {k: armar(mod, k, cache) for k in ks}  # genera acá las voces que falten (una sola vez)
    for k in ks:
        print(f"unión {k}: {D[k][2]:.1f} s", flush=True)
    if cmd == "tiempos":
        return
    if cmd == "hoja":
        with Pool(min(4, len(ks))) as p:
            T._paginas([c for r in p.map(_hoja, [(mod, k, cache) for k in ks]) for c in r], sal)
        return
    os.makedirs(sal, exist_ok=True)
    W, H = T._res()
    for k in ks:
        segs, ev, total = D[k]
        nf, j = int(total * 60), 4
        ct = [round(nf * i / j) for i in range(j + 1)]
        with Pool(int(os.environ.get("BOMBOLIN_UNION_J", 4))) as p:
            assert not any(p.map(_tramo, [(mod, k, cache, ct[i], ct[i + 1], f"{sal}/u{k}_{i}.mp4", W, H) for i in range(j)]))
        mix = RT.mezclar(max(E.EPISODES), segs, ev, total, False)
        mix = E.mix_audio(segs, ev, total, False) if mix is None else mix
        with wave.open(f"{sal}/u{k}.wav", "wb") as w:
            w.setnchannels(1), w.setsampwidth(2), w.setframerate(PG.SR)
            w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
        open(f"{sal}/u{k}.txt", "w").write("".join(f"file '{sal}/u{k}_{i}.mp4'\n" for i in range(j)))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{sal}/u{k}.txt", "-i", f"{sal}/u{k}.wav", "-map", "0:v",
                        "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", f"{sal}/union{k}.mp4"], check=True)
        print("LISTO", f"{sal}/union{k}.mp4", flush=True)


if __name__ == "__main__":
    main()

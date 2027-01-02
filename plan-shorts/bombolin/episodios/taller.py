"""Herramientas de render de los programas (20/12; antes vivían en el scratchpad y se perdieron con el contenedor).
Cargar antes el entorno: `. ../env_motor.sh`. Durante el render conviene bloquear ElevenLabs:
    HTTPS_PROXY=http://127.0.0.1:9 https_proxy=http://127.0.0.1:9 BOMBOLIN_SOLO_CACHE=1

  python3 taller.py tiempos DIA VOCES CACHE
      Duración del programa y de cada tramo. Genera las voces que falten (¡gasta ElevenLabs si no se bloquea!).
      Correrlo ANTES de `partes`, si no los tramos en paralelo generan la misma voz a la vez y ffmpeg falla.
  python3 taller.py hoja DIA VOCES CACHE SALIDA.jpg [JOBS]
      Hoja de control: un cuadro por frase (en la mitad de la frase) con quién habla y el texto.
      Si son muchas, salen varias páginas (SALIDA_1.jpg, SALIDA_2.jpg…).
  python3 taller.py cuadros DIA VOCES CACHE SALIDA.jpg T1,T2,…
      Cuadros sueltos en esos segundos (para revisar un arreglo sin hacer toda la hoja).
  python3 taller.py partes DIA VOCES CACHE SALIDA_DIR [K]
      Render final en K tramos en paralelo (cada uno con 3 s de calentamiento para que la cámara llegue
      suavizada), unión sin recomprimir y audio mezclado. Escribe también el .srt y el .json de capítulos.
Resolución: BOMBOLIN_RES=1440 (2560x1440) o 1080 por defecto."""
import json
import os
import subprocess
import sys
import wave
from multiprocessing import Pool

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import programa as PG  # noqa: E402

E, R, RT = PG.E, PG.R, PG.RT
FPS = PG.FPS  # 60 (E.FPS es el viejo de 24)
WARM = 3.0


def _res():
    return (2560, 1440) if os.environ.get("BOMBOLIN_RES") == "1440" else (1920, 1080)


def _armar(n, vdir, cache):
    R.set_lang("es")
    segs, events, total = PG.build_program(n, vdir, cache)
    return segs, events, total


def _painter(n, segs, events, total, W, H):
    ep = E.EPISODES[n]
    nf = int(total * FPS) + 1
    P = E.Painter(W, H, ep, "es", segs, events, nf, False)
    hook = ep["thumb"]["t1_es"] if E.STYLE2 else None
    luz, mision = RT.Luz(segs, events, W, H), RT.Mision(segs, events, W, H)

    def cuadro(fi):
        img = P.frame(fi, hook)
        return mision.aplicar(luz.aplicar(img, fi / FPS), fi / FPS).convert("RGB")
    return cuadro, nf


def tiempos(n, vdir, cache):
    segs, events, total = _armar(n, vdir, cache)
    for i, sg in enumerate(segs):
        lab = sg.get("kind")
        if sg.get("clip"):
            lab = "canción"
        nl = len(sg.get("lines") or [])
        print(f"{i:3d} {lab:8s} {sg['t0']:7.1f}–{sg.get('t1', 0):7.1f}  {nl:2d} frases  {sg.get('theme', '')}")
    print(f"TOTAL {total:.1f} s = {int(total // 60)}:{int(total % 60):02d}  ({len(events)} frases)")
    return total


# ---------------------------------------------------------------- hoja de control
def _hoja_job(args):
    n, vdir, cache, items, W, H = args
    segs, events, total = _armar(n, vdir, cache)
    cuadro, nf = _painter(n, segs, events, total, W, H)
    out = []
    for (k, t, rot) in items:
        fi = min(nf - 1, int(t * FPS))
        im = cuadro(fi)
        im.thumbnail((640, 360))
        out.append((k, im.tobytes(), im.size, rot))
    return out


def _paginas(cuadros, salida, cols=4, por_pag=24):
    from PIL import Image, ImageDraw, ImageFont
    try:
        fnt = ImageFont.truetype(os.path.join(os.path.dirname(__file__), "..", "branding", "fonts", "fredoka-latin-600-normal.woff"), 17)
    except OSError:
        fnt = ImageFont.load_default()
    pags = [cuadros[i:i + por_pag] for i in range(0, len(cuadros), por_pag)]
    rutas = []
    for pi, pg in enumerate(pags):
        filas = (len(pg) + cols - 1) // cols
        hoja = Image.new("RGB", (cols * 650, filas * 430), (30, 30, 36))
        d = ImageDraw.Draw(hoja)
        for j, (k, b, sz, rot) in enumerate(pg):
            im = Image.frombytes("RGB", sz, b)
            x, y = (j % cols) * 650 + 5, (j // cols) * 430 + 5
            hoja.paste(im, (x, y))
            txt = rot if len(rot) < 150 else rot[:147] + "…"
            lineas, cur = [], ""
            for w in txt.split():
                if len(cur) + len(w) > 62:
                    lineas.append(cur)
                    cur = w
                else:
                    cur = (cur + " " + w).strip()
            lineas.append(cur)
            for li, ln in enumerate(lineas[:3]):
                d.text((x, y + 364 + li * 20), ln, fill=(240, 240, 240), font=fnt)
        ruta = salida if len(pags) == 1 else salida.replace(".jpg", f"_{pi + 1}.jpg")
        hoja.save(ruta, quality=85)
        rutas.append(ruta)
    return rutas


# BOMBOLIN_FRASES="0-12,30-45": en la hoja, solo esas frases (número # de la hoja)
FRASES = [tuple(int(x) for x in (r + "-" + r).split("-")[:2]) for r in os.environ.get("BOMBOLIN_FRASES", "").split(",") if r]


def hoja(n, vdir, cache, salida, jobs=4, tiempos_fijos=None):
    segs, events, total = _armar(n, vdir, cache)
    items = []
    if tiempos_fijos:
        for k, t in enumerate(tiempos_fijos):
            items.append((k, t, f"{t:.1f} s"))
    else:
        for k, ev in enumerate(events):
            dur = len(ev["a"]) / PG.SR
            t = ev["t"] + dur * 0.55
            sg = segs[ev["seg"]]
            if FRASES and not any(a <= k <= b for a, b in FRASES):
                continue
            rot = f"#{k} esc{ev['seg']} {t:.1f}s {ev['sp']}: {ev['text']}"
            if sg.get("clip"):
                if k and events[k - 1].get("seg") == ev["seg"] and k % 3:
                    continue  # en las canciones, un cuadro cada 3 renglones
                rot = f"#{k} canción {t:.1f}s: {ev['text']}"
            items.append((k, t, rot))
    W, H = _res()
    trozos = [items[i::jobs] for i in range(jobs)]
    trab = [(n, vdir, cache, tr, W, H) for tr in trozos if tr]
    if jobs == 1:  # sin procesos aparte: si falta memoria se corta con un error en vez de quedar colgado
        res = _hoja_job(trab[0]) if trab else []
    else:
        with Pool(jobs) as p:
            res = [c for r in p.map(_hoja_job, trab) for c in r]
    res.sort(key=lambda c: c[0])
    for r in _paginas(res, salida):
        print("HOJA", r)


# ---------------------------------------------------------------- render en tramos
def _parte_job(args):
    n, vdir, cache, a, b, ruta, W, H = args
    if os.path.exists(ruta):  # ya hecho antes de un reinicio (si cambió el guion, usar otra carpeta de salida)
        return ruta, 0
    final, ruta = ruta, ruta[:-4] + ".tmp.mp4"
    segs, events, total = _armar(n, vdir, cache)
    cuadro, nf = _painter(n, segs, events, total, W, H)
    b = min(b, nf)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18" if W >= 2560 else "21", "-g", "120",
           "-pix_fmt", "yuv420p", ruta]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fi in range(max(0, a - int(WARM * FPS)), b):
        img = cuadro(fi)
        if fi >= a:
            pr.stdin.write(img.tobytes())
        if fi % 600 == 0:
            print(f"  tramo {os.path.basename(ruta)}: cuadro {fi}/{b}", flush=True)
    pr.stdin.close()
    pr.wait()
    if not pr.returncode:
        os.replace(ruta, final)
    return final, pr.returncode


def partes(n, vdir, cache, out, k=4):
    os.makedirs(out, exist_ok=True)
    segs, events, total = _armar(n, vdir, cache)
    W, H = _res()
    fecha = PG.START + PG.dt.timedelta(days=n - 1)
    ep = E.EPISODES[n]
    name = f"Bombolin_Dia{n:02d}_{fecha.strftime('%d-%m')}_{R.safe(ep['tes'])}"
    mix = RT.mezclar(n, segs, events, total, False)
    if mix is None:
        mix = E.mix_audio(segs, events, total, False)
    wav_p = os.path.join(out, name + ".wav")
    with wave.open(wav_p, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(PG.SR)
        w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
    nf = int(total * FPS) + 1
    cortes = [round(nf * i / k) for i in range(k + 1)]
    trabajos = [(n, vdir, cache, cortes[i], cortes[i + 1], os.path.join(out, f"{name}_parte{i}.mp4"), W, H)
                for i in range(k)]
    with Pool(min(4, k)) as p:  # como mucho 4 a la vez; con más tramos se puede retomar después de un reinicio
        res = p.map(_parte_job, trabajos, chunksize=1)
    if any(rc for _, rc in res):
        raise SystemExit(f"falló un tramo: {res}")
    lista = os.path.join(out, name + "_partes.txt")
    open(lista, "w").write("".join(f"file '{r}'\n" for r, _ in res))
    mp4 = os.path.join(out, name + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-i", wav_p,
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-shortest", "-movflags", "+faststart", mp4], check=True)
    for r, _ in res:
        os.remove(r)
    os.remove(lista)
    os.remove(wav_p)
    E.write_srt(events, mp4[:-4] + ".srt")
    chapters, last = [], None
    for sg in segs:
        lab = {"title": "Presentación", "album": "Libro de Descubrimientos"}.get(sg["kind"])
        if sg is segs[0]:
            lab = "¡Empieza!"
        if lab and lab != last:
            chapters.append((sg["t0"], lab))
            last = lab
    json.dump({"duration": total, "chapters": chapters, "fecha": fecha.isoformat()},
              open(mp4[:-4] + ".json", "w"), ensure_ascii=False)
    print("LISTO", mp4, round(total, 1))


def main():
    cmd, n, vdir, cache = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
    os.makedirs(cache, exist_ok=True)
    if cmd == "tiempos":
        tiempos(n, vdir, cache)
    elif cmd == "hoja":
        hoja(n, vdir, cache, sys.argv[5], int(sys.argv[6]) if len(sys.argv) > 6 else int(os.environ.get("BOMBOLIN_JOBS", 4)))
    elif cmd == "cuadros":
        hoja(n, vdir, cache, sys.argv[5], int(os.environ.get("BOMBOLIN_JOBS", 4)), [float(x) for x in sys.argv[6].split(",")])
    elif cmd == "partes":
        partes(n, vdir, cache, sys.argv[5], int(sys.argv[6]) if len(sys.argv) > 6 else 4)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()

"""Controles de un video terminado en un solo comando y con salida corta.

Uso: python3 herramientas/verificar_video.py VIDEO.mp4 [--hoja MARCADOS.jpg] [--sin-movimiento]
Comprueba: tamaño (< 450 MB), duración, resolución, silencios (> 1,2 s), pantalla negra, parpadeos
(episodios/detectar_saltos.py) y tirones de cámara (episodios/tirones.py).
--hoja arma UNA imagen de 1200 px de ancho con los cuadros marcados (máximo 12).
--sin-movimiento saltea los dos últimos (son los que más procesador usan).
Termina con 0 si todo pasa y 1 si hay algo para mirar. No compara calidad: eso lo hace comprimir.py."""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

E = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "episodios")


def run(cmd):
    cmd = cmd[:1] + ["-nostdin"] + cmd[1:] if cmd[0] == "ffmpeg" else cmd
    return subprocess.run(["nice"] + cmd, capture_output=True, text=True)


def seg(m):
    return int(m[0]) * 60 + float(m[1])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--hoja")
    ap.add_argument("--sin-movimiento", action="store_true")
    a = ap.parse_args()
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,avg_frame_rate",
             "-of", "json", a.video])
    if r.returncode:
        sys.exit("No se pudo leer el video: " + r.stderr.strip()[-200:])
    info = json.loads(r.stdout)
    d = float(info["format"]["duration"])
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    audio = any(s["codec_type"] == "audio" for s in info["streams"])
    mb = os.path.getsize(a.video) / 1e6
    print(f"{os.path.basename(a.video)}: {int(d // 60)}:{int(d % 60):02d}, {v['width']}x{v['height']} "
          f"{v['avg_frame_rate']} fps, {mb:.1f} MB")
    mal, marcas = [], []
    if mb >= 450:
        mal.append(f"pesa {mb:.0f} MB (Metricool admite ~450)")
    if not audio:
        mal.append("no tiene audio")
    else:
        t = run(["ffmpeg", "-v", "info", "-nostats", "-i", a.video, "-map", "0:a:0", "-af", "silencedetect=n=-45dB:d=1.2",
                 "-f", "null", "-"]).stderr
        sil = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", t)]
        if sil:
            mal.append(f"{len(sil)} silencios en los segundos {[round(x, 1) for x in sil[:8]]}")
    # el video grande se abre UNA vez: los demás controles usan una copia de 640x360 (antes, 45 minutos por video)
    chico = os.path.join(tempfile.mkdtemp(prefix="verif_", dir=os.path.dirname(os.path.abspath(a.video))), "chico.mp4")
    r = run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-an", "-vf", "scale=640:360:flags=area", "-c:v", "libx264", "-preset", "ultrafast",
             "-crf", "8", "-g", "60", "-bf", "0", chico])
    if r.returncode:
        sys.exit("No se pudo hacer la copia chica: " + r.stderr.strip()[-200:])
    t = run(["ffmpeg", "-v", "info", "-nostats", "-i", chico, "-an", "-vf", "blackdetect=d=0.3:pix_th=0.10",
             "-f", "null", "-"]).stderr
    negro = [float(x) for x in re.findall(r"black_start:([\d.]+)", t)]
    if negro:
        mal.append(f"pantalla negra en {[round(x, 1) for x in negro[:8]]} s")
        marcas += negro
    if not a.sin_movimiento:
        # en cuatro partes a la vez, con 0,1 s de más para no perder el cuadro de la unión
        q = d / 4
        with ThreadPoolExecutor(4) as ex:
            rs = list(ex.map(lambda k: run([sys.executable, os.path.join(E, "detectar_saltos.py"), chico, "--desde", f"{k * q:.3f}",
                                            "--hasta", f"{min(d, (k + 1) * q + 0.1):.3f}"]), range(4)))
        lineas = {}
        for r in rs:
            for m, sg, tipo in re.findall(r"^(\d+):([\d.]+).*(GRANDE|chico)$", r.stdout, re.M):
                lineas[round(seg((m, sg)), 1)] = tipo
        tot = all("TOTAL" in r.stdout for r in rs)
        g = [t for t, tipo in sorted(lineas.items()) if tipo == "GRANDE"]
        print("parpadeos:", f"{len(lineas)} ({len(g)} grandes)" if tot else "NO SE PUDO MEDIR " + " ".join(r.stderr[-200:] for r in rs))
        if g or not tot:
            mal.append(f"saltos grandes en {[round(x, 1) for x in g[:10]]} s")
            marcas += g
        r = run([sys.executable, os.path.join(E, "tirones.py"), chico])
        ti = [(eje, seg((m, s))) for eje, m, s in re.findall(r"^([xy]) (\d+):([\d.]+)", r.stdout, re.M)]
        x = [s for eje, s in ti if eje == "x"]
        print(f"tirones: {len(x)} de costado (mirar), {len(ti) - len(x)} verticales (suelen ser el golpe de zoom)")
        if r.returncode:
            mal.append("tirones.py falló: " + r.stderr.strip()[-200:])
        if x:
            mal.append(f"tirones de costado en {[round(s, 1) for s in x[:10]]} s")
            marcas += x
    if a.hoja and marcas:
        with tempfile.TemporaryDirectory() as td:
            ts = sorted(marcas)[:12]
            for i, s in enumerate(ts):
                run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, s):.3f}", "-i", a.video, "-frames:v", "1",
                     "-vf", "scale=400:-2", os.path.join(td, f"{i:02d}.png")])
            n = len([f for f in os.listdir(td)])
            if n:
                run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(td, "%02d.png"), "-vf",
                     f"tile=3x{(n + 2) // 3}", "-frames:v", "1", "-q:v", "4", a.hoja])
                print("hoja:", a.hoja, "segundos:", [round(s, 1) for s in ts])
    os.remove(chico)
    os.rmdir(os.path.dirname(chico))
    print("PASA" if not mal else "PARA MIRAR:")
    for m in mal:
        print(" -", m)
    sys.exit(1 if mal else 0)


if __name__ == "__main__":
    main()

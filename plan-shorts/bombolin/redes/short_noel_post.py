"""Termina el short navideño 3D (3d/short_noel.py): cielo en degradé detrás de los cuadros de Blender, copos de nieve
cayendo, el nombre del canal arriba, la letra karaoke (palabra cantada en amarillo) y la canción desde el segundo 0.

La letra va a ~70 % del alto y el nombre a ~6 %: fuera de los botones y textos de YouTube, TikTok e Instagram.
Uso: python3 short_noel_post.py CUADROS SALIDA.mp4 [--hasta 36.3]
"""
import json
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(AQUI)
CANC = os.path.join(BASE, "canciones", "noel")
FONT = os.path.join(BASE, "branding", "fonts", "fredoka-latin-700-normal.woff")
FPS = 60
W, H = 1080, 1920
CIELO = ((92, 150, 232), (205, 228, 255))


def lineas():
    al = json.load(open(os.path.join(CANC, "cancion_align.json")))["words"]
    out, cur = [], []
    for w in al:
        if w["text"] == "\n" or "\n" in w["text"]:
            if cur:
                out.append(cur)
            cur = []
            continue
        if w["text"].strip():
            cur.append((w["text"].strip(), w["start"], w["end"]))
    if cur:
        out.append(cur)
    return out


def main():
    src, salida = sys.argv[1], sys.argv[2]
    hasta = float(sys.argv[sys.argv.index("--hasta") + 1]) if "--hasta" in sys.argv else 36.3
    nf = int(hasta * FPS)
    LS = lineas()
    f_letra = ImageFont.truetype(FONT, 60)
    f_marca = ImageFont.truetype(FONT, 34)
    # cielo
    g = np.linspace(0, 1, H)[:, None]
    cielo = np.zeros((H, W, 3), np.float32)
    for k in range(3):
        cielo[..., k] = CIELO[0][k] + (CIELO[1][k] - CIELO[0][k]) * g
    cielo = Image.fromarray(cielo.astype(np.uint8)).convert("RGBA")
    rnd = np.random.RandomState(3)
    copos = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(3, 9), rnd.uniform(40, 110), rnd.uniform(0, 6.28))
             for _ in range(70)]
    mp3 = os.path.join(CANC, "cancion.mp3")
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-t", str(hasta), "-i", mp3, "-af", f"afade=t=out:st={hasta - 0.5}:d=0.5",
           "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-g", "120", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", salida]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    ultimo = None
    for fi in range(nf):
        t = fi / FPS
        p = os.path.join(src, f"f_{fi:04d}.png")
        if os.path.exists(p):
            ultimo = p
        fr = Image.open(ultimo).convert("RGBA")
        if fr.size != (W, H):
            fr = fr.resize((W, H), Image.LANCZOS)
        im = cielo.copy()
        im.alpha_composite(fr)
        d = ImageDraw.Draw(im, "RGBA")
        for (x, y, r, v, ph) in copos:  # nieve que cae (delante de todo, suave)
            yy = (y + v * t) % (H + 20) - 10
            xx = x + 18 * math.sin(t * 1.3 + ph)
            d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=(255, 255, 255, 170))
        # nombre del canal
        tx = "Bombolín y sus amigos"
        bw = d.textlength(tx, font=f_marca)
        d.rounded_rectangle([W / 2 - bw / 2 - 26, 92, W / 2 + bw / 2 + 26, 150], 29, fill=(255, 255, 255, 235))
        d.text((W / 2 - bw / 2, 98), tx, font=f_marca, fill=(40, 140, 90))
        # letra karaoke
        for k, ln in enumerate(LS):
            t0 = ln[0][1] - 0.25
            t1 = (LS[k + 1][0][1] - 0.25) if k + 1 < len(LS) else ln[-1][2] + 0.8
            if not (t0 <= t < t1):
                continue
            esp = d.textlength(" ", font=f_letra)
            anchos = [d.textlength(w_, font=f_letra) for w_, _, _ in ln]
            tot = sum(anchos) + esp * (len(ln) - 1)
            sc = min(1.0, (W - 140) / tot)
            fnt = f_letra if sc >= 1.0 else ImageFont.truetype(FONT, int(60 * sc))
            anchos = [d.textlength(w_, font=fnt) for w_, _, _ in ln]
            esp = d.textlength(" ", font=fnt)
            tot = sum(anchos) + esp * (len(ln) - 1)
            y = int(0.70 * H)
            d.rounded_rectangle([W / 2 - tot / 2 - 30, y - 16, W / 2 + tot / 2 + 30, y + fnt.size + 26], 26,
                                fill=(55, 45, 85, 215))
            x = W / 2 - tot / 2
            for (w_, a, b), aw in zip(ln, anchos):
                col = (255, 222, 60) if t >= a else (255, 255, 255)
                d.text((x, y), w_, font=fnt, fill=col, stroke_width=3, stroke_fill=(40, 30, 60))
                x += aw + esp
        pr.stdin.write(im.convert("RGB").tobytes())
    pr.stdin.close()
    pr.wait()
    print("OK", salida)


if __name__ == "__main__":
    main()

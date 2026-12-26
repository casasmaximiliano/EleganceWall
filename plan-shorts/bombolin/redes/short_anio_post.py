"""Termina el short de Año Nuevo (3d/short_anio.py): cielo de noche con estrellas, fuegos artificiales detrás del paisaje (que lo
alumbran), sombras, papel picado, nombre del canal, letra karaoke y la canción cortada en el compás.
Uso: python3 short_anio_post.py CUADROS SALIDA.mp4 [--cuadros 0,30,90 HOJA.jpg]   (para probar sin video)
"""
import json
import math
import os
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(BASE, "episodios"))
from fuegos import Fuego, destello, pintar  # noqa: E402

CANC = os.path.join(BASE, "canciones", "anonuevo")
FONT = os.path.join(BASE, "branding", "fonts", "fredoka-latin-700-normal.woff")
FPS, W, H = 30, 1080, 1920
TRAMOS = [(0.0, 8.0), (12.0, 20.0), (24.0, 32.8)]
FIN = sum(b - a for a, b in TRAMOS)
L0, SY0 = 33.0, 33.0 * (1.42 - 1.8) / 6.3 / 36.0     # cámara de referencia de los fuegos (la del comienzo)

_f = lambda tipo, t0, x, y, r, col, col2=None, sube=0.8: Fuego(tipo, t0, x, y, r, col, col2, sube=sube)  # noqa: E731
FUEGOS = [
    _f("peonia", -0.35, 0.20, 0.31, 0.075, "dorado"), _f("peonia", 0.85, 0.83, 0.33, 0.07, "celeste"), _f("anillo", 1.95, 0.16, 0.30, 0.065, "rosa", "blanco"),
    _f("peonia", 3.0, 0.84, 0.30, 0.075, "verde"), _f("chispas", 4.0, 0.17, 0.31, 0.065, "blanco"),
    # ¡pum, pum, pum!
    _f("peonia", 5.08, 0.24, 0.24, 0.115, "rojo", sube=0.7), _f("doble", 5.37, 0.77, 0.21, 0.115, "azul", "blanco", sube=0.7), _f("crisantemo", 5.62, 0.50, 0.17, 0.165, "dorado", sube=0.8),
    _f("flor", 6.35, 0.14, 0.33, 0.08, "rosa", "dorado"), _f("anillo", 6.75, 0.86, 0.33, 0.08, "violeta", "blanco"), _f("peonia", 7.3, 0.22, 0.13, 0.08, "verde"), _f("estrella", 7.55, 0.80, 0.14, 0.075, "dorado"),
    # una luz sube, ¡fiu, fiu, fiu! … ¡pinta de rojo el cielo azul!
    _f("doble", 10.62, 0.50, 0.24, 0.20, "rojo", "dorado", sube=1.7), _f("peonia", 11.15, 0.18, 0.33, 0.10, "rojo", sube=0.7), _f("peonia", 11.45, 0.83, 0.30, 0.11, "naranja", sube=0.7),
    # otra luz sube … ¡llueven estrellas, cuento cien!
    _f("lluvia", 14.06, 0.50, 0.19, 0.22, "dorado", sube=1.6), _f("lluvia", 14.55, 0.17, 0.27, 0.13, "blanco", sube=0.7), _f("lluvia", 14.95, 0.84, 0.25, 0.13, "dorado", sube=0.7), _f("chispas", 15.4, 0.5, 0.33, 0.11, "celeste", sube=0.6),
    _f("peonia", 16.6, 0.15, 0.30, 0.07, "violeta"), _f("peonia", 17.7, 0.86, 0.31, 0.07, "rosa"), _f("anillo", 18.8, 0.16, 0.29, 0.07, "celeste", "blanco"), _f("peonia", 19.8, 0.85, 0.30, 0.07, "dorado"),
    # ¡pum, pum, pum!: gran final
    _f("corazon", 21.08, 0.24, 0.23, 0.115, "rojo", sube=0.7), _f("estrella", 21.37, 0.77, 0.21, 0.115, "dorado", sube=0.7), _f("crisantemo", 21.62, 0.50, 0.17, 0.19, "dorado", sube=0.8),
    _f("doble", 22.15, 0.15, 0.32, 0.10, "azul", "rosa"), _f("doble", 22.4, 0.86, 0.32, 0.10, "verde", "blanco"), _f("palmera", 22.75, 0.25, 0.14, 0.12, "dorado"), _f("palmera", 23.0, 0.77, 0.13, 0.12, "naranja"),
    _f("peonia", 23.4, 0.12, 0.25, 0.10, "violeta"), _f("peonia", 23.65, 0.88, 0.24, 0.10, "rojo"), _f("crisantemo", 23.95, 0.50, 0.16, 0.18, "dorado"), _f("flor", 24.2, 0.2, 0.34, 0.09, "celeste", "blanco"), _f("flor", 24.3, 0.82, 0.34, 0.09, "rosa", "dorado"),
]
PAPEL = [(6.05, 9.4), (22.05, FIN + 9)]        # cuándo cae papel picado


def al_short(t):
    s = 0.0
    for a, b in TRAMOS:
        if a <= t < b:
            return s + t - a
        s += b - a
    return None


def lineas():
    out, cur = [], []
    for w in json.load(open(os.path.join(CANC, "cancion_align.json")))["words"]:
        if "\n" in w["text"]:
            if cur:
                out.append(cur)
            cur = []
        elif w["text"].strip():
            a, b = w["start"], w["end"]
            if b - a > 2.0:
                a = b - 0.27
            s = al_short(a)
            if s is not None:
                cur.append((w["text"].strip(), s, s + b - a))
    return out + ([cur] if cur else [])


def cielo():
    g = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    c = np.zeros((H, W, 3), np.float32)
    for k, (a, b, d) in enumerate(((14, 44, 96), (18, 40, 74), (62, 118, 150))):
        c[..., k] = np.interp(g, [0, 0.42, 0.75], [a, b, d])
    return c


def a_pantalla(u0, v0, cj):
    """De la cámara de referencia a la de este cuadro (los fuegos están lejísimos: solo cuentan lente y desplazamiento)."""
    sw = 36.0 * W / H
    x, y = (u0 - 0.5) * sw / L0, ((0.5 - v0) * 36.0 + SY0 * 36.0) / L0
    return 0.5 + (x * cj["lens"] - cj["sx"] * 36.0) / sw, 0.5 - (y * cj["lens"] - cj["sy"] * 36.0) / 36.0


def recorte(fondo, f0, cj):
    bh, bw = fondo.shape[:2]
    sw, k = 36.0 * W / H, f0 / cj["lens"]
    cx, cy = (0.5 + cj["sx"] * 36.0 * k / sw) * bw, (0.5 - cj["sy"] * 36.0 * k / 36.0) * bh
    ex, ey = k * bw / W, k * bh / H
    m = np.float32([[ex, 0, cx - ex * W / 2], [0, ey, cy - ey * H / 2]])
    return cv2.warpAffine(fondo, m, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)


class Armado:
    def __init__(self, src):
        self.src = src
        fj = json.load(open(os.path.join(src, "fondo.json")))
        fo = np.asarray(Image.open(os.path.join(src, "fondo.png")).convert("RGBA")).astype(np.float32)
        fo[..., :3] *= fo[..., 3:] / 255.0
        esc = fj["f"] / 31.0 * fo.shape[1] / W   # se achica una sola vez a la resolución que se usa (sin titileo)
        if esc > 1.15:
            fo = cv2.resize(fo, None, fx=1 / esc, fy=1 / esc, interpolation=cv2.INTER_AREA)
        self.fondo, self.f0 = fo, fj["f"]
        self.cielo, self.LS = cielo(), lineas()
        r = np.random.RandomState(5)
        self.est = [(r.uniform(-0.1, 1.1), r.uniform(-0.2, 0.62), r.uniform(0.8, 2.6), r.uniform(0, 6.3), r.uniform(1.5, 4)) for _ in range(170)]
        self.papel = [(r.uniform(-0.05, 1.05), r.uniform(0, 1.15), r.uniform(0.16, 0.30), r.uniform(0, 6.3), r.uniform(3, 8), r.uniform(9, 17),
                       [(255, 206, 64), (240, 74, 110), (66, 170, 250), (84, 214, 130), (180, 120, 250), (255, 150, 60)][r.randint(6)]) for _ in range(90)]
        self.f_letra, self.f_marca = ImageFont.truetype(FONT, 64), ImageFont.truetype(FONT, 34)

    def cuadro(self, i):
        t, p = i / FPS, os.path.join(self.src, f"f_{i:04d}")
        cj = json.load(open(p + ".json"))
        fr = Image.open(p + ".png").convert("RGBA")
        if fr.size != (W, H):
            fr = fr.resize((W, H), Image.LANCZOS)
        fr = np.asarray(fr).astype(np.float32)
        im = self.cielo.copy()
        for (x, y, r, ph, v) in self.est:
            u, w = a_pantalla(x, y, cj)
            if 0 < u < 1 and 0 < w < 0.7:
                b = 0.55 + 0.45 * math.sin(ph + v * t)
                cv2.circle(im, (int(u * W * 16), int(w * H * 16)), int(r * 16), (235 * b + 20, 235 * b + 20, 255 * b), -1, cv2.LINE_AA, 4)
        vivos = [f for f in FUEGOS if f.activo(t)]
        orig = [(f.x, f.y, f.r) for f in vivos]
        for f in vivos:
            f.x, f.y = a_pantalla(f.x, f.y, cj)
            f.r *= cj["lens"] / L0
        im += pintar(vivos, t, W, H)
        for f, (x, y, r) in zip(vivos, orig):
            f.x, f.y, f.r = x, y, r
        fz, col = destello(FUEGOS, t)
        luz = 1 + fz * 0.75 * (col / 255.0)
        fo = recorte(self.fondo, self.f0, cj)
        a = fo[..., 3:] / 255.0
        im = im * (1 - a) + np.minimum(fo[..., :3] * luz + 14 * fz * a * (col / 255.0), 255)
        som = np.zeros((H, W), np.float32)
        for s in cj["sombras"]:
            r = s["r"] * W
            cv2.ellipse(som, (int(s["u"] * W), int(s["v"] * H)), (int(r), int(r * 0.26)), 0, 0, 360, 0.55 * s["k"], -1, cv2.LINE_AA)
        im *= (1 - cv2.GaussianBlur(som, (0, 0), 11))[..., None]
        a = fr[..., 3:] / 255.0
        im = np.minimum(im, 255) * (1 - a) + np.minimum(fr[..., :3] * (0.97 + 0.16 * fz * col / 255.0), 255) * a
        im = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8))
        d = ImageDraw.Draw(im, "RGBA")
        for t0, t1 in PAPEL:
            if t0 <= t < t1:
                for (x, y, v, ph, w, tam, c) in self.papel:
                    yy = -0.08 - y * 0.75 + v * 2.1 * (t - t0)
                    if not -0.05 < yy < 1.05:
                        continue
                    xx = (x + 0.03 * math.sin(ph + 2.2 * t)) * W
                    g, an = abs(math.cos(ph + w * t)) * 0.9 + 0.1, ph + 1.7 * t
                    ux, uy, vx, vy = math.cos(an) * tam, math.sin(an) * tam, -math.sin(an) * tam * 0.6 * g, math.cos(an) * tam * 0.6 * g
                    q = [(xx + a_ * ux + b_ * vx, yy * H + a_ * uy + b_ * vy) for a_, b_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
                    d.polygon(q, fill=tuple(int(k * (0.7 + 0.3 * g)) for k in c) + (255,))
        tx = "Bombolín y sus amigos"
        bw = d.textlength(tx, font=self.f_marca)
        d.rounded_rectangle([W / 2 - bw / 2 - 26, 92, W / 2 + bw / 2 + 26, 150], 29, fill=(255, 255, 255, 235))
        d.text((W / 2 - bw / 2, 98), tx, font=self.f_marca, fill=(40, 140, 90))
        for k, ln in enumerate(self.LS):
            t1 = min(ln[-1][2] + 0.8, self.LS[k + 1][0][1] - 0.12 if k + 1 < len(self.LS) else FIN)
            if not ln[0][1] - 0.12 <= t < t1:
                continue
            esp = d.textlength(" ", font=self.f_letra)
            tot = sum(d.textlength(w, font=self.f_letra) for w, _, _ in ln) + esp * (len(ln) - 1)
            fnt = self.f_letra if tot <= W - 130 else ImageFont.truetype(FONT, int(64 * (W - 130) / tot))
            esp = d.textlength(" ", font=fnt)
            an = [d.textlength(w, font=fnt) for w, _, _ in ln]
            tot, y = sum(an) + esp * (len(ln) - 1), int(0.735 * H)
            d.rounded_rectangle([W / 2 - tot / 2 - 30, y - 16, W / 2 + tot / 2 + 30, y + fnt.size + 26], 28, fill=(40, 30, 84, 225))
            x = W / 2 - tot / 2
            for (w, a_, _), aw in zip(ln, an):
                d.text((x, y), w, font=fnt, fill=(255, 222, 60) if t >= a_ else (255, 255, 255), stroke_width=3, stroke_fill=(30, 20, 60))
                x += aw + esp
        return im


def audio(ruta):
    """Los tres tramos pegados en el compás, con un cruce de 12 ms para que no haga clic."""
    sr = 48000
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", os.path.join(CANC, "cancion.mp3"), "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout
    x = np.frombuffer(raw, np.float32).reshape(-1, 2)
    out, c = np.zeros((int(FIN * sr) + sr, 2), np.float32), int(0.012 * sr)
    pos = 0
    for a, b in TRAMOS:
        i0, i1 = int(a * sr), int(b * sr)
        pre = min(c, i0)
        s = x[i0 - pre:i1].copy()
        if pre:
            s[:pre] *= np.linspace(0, 1, pre)[:, None]
        s[-c:] *= np.linspace(1, 0, c)[:, None] if b < 32 else np.ones((c, 1))
        out[pos - pre:pos - pre + len(s)] += s
        pos += i1 - i0
    out = out[:int(FIN * sr)]
    n = int(0.6 * sr)
    out[-n:] *= np.linspace(1, 0, n)[:, None]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "2", "-i", "pipe:0", ruta], input=out.tobytes(), check=True)


def main():
    src, salida = sys.argv[1], sys.argv[2]
    A = Armado(src)
    if "--cuadros" in sys.argv:
        k = sys.argv.index("--cuadros")
        fs = [int(x) for x in sys.argv[k + 1].split(",")]
        n = min(6, len(fs))
        hoja = Image.new("RGB", (405 * n, 720 * ((len(fs) + n - 1) // n)))
        for j, f in enumerate(fs):
            hoja.paste(A.cuadro(f).resize((405, 720), Image.LANCZOS), (405 * (j % n), 720 * (j // n)))
        hoja.save(salida, quality=90)
        return
    wav = salida[:-4] + ".wav"
    audio(wav)
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                           "-g", "60", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", salida], stdin=subprocess.PIPE)
    for i in range(int(FIN * FPS)):
        pr.stdin.write(np.asarray(A.cuadro(i)).tobytes())
    pr.stdin.close()
    pr.wait()
    print("OK", salida)


if __name__ == "__main__":
    main()

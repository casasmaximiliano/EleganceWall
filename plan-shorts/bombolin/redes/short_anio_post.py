"""Termina el short de Año Nuevo (3d/short_anio.py): cielo de noche con estrellas, fuegos artificiales detrás del paisaje (que lo
alumbran), sombras, papel picado, nombre del canal, letra karaoke y la canción cortada en el compás.
Uso: python3 short_anio_post.py CUADROS SALIDA.mp4 [--cuadros 0,30,90 HOJA.jpg]   (para probar sin video)
"""
import json
import math
import multiprocessing
import os
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(BASE, "episodios"))
from fuegos_hd import destello, luz, mezclar  # noqa: E402
sys.path.insert(0, AQUI)
from anio_fuegos import FUEGOS, T  # noqa: E402

CANC = os.path.join(BASE, "canciones", "anonuevo")
FONT = os.path.join(BASE, "branding", "fonts", "fredoka-latin-700-normal.woff")
FPS, W, H = 60, 1080, 1920
TRAMOS = [(0.0, 8.0), (12.0, 20.0)]
FIN = sum(b - a for a, b in TRAMOS)
L0, SY0 = 33.0, 33.0 * (1.74 - 2.3) / 6.3 / 36.0     # cámara de referencia de los fuegos (la del comienzo)
CAM_Y, CAM_Z = -7.9, 2.3
HOR0 = 0.5 + SY0                                     # el horizonte en la cámara de referencia
for _f in FUEGOS:
    _f.suelo = HOR0
PAPEL = [(6.05, 10.0)]        # cuándo cae papel picado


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
                cur.append((w["text"].strip().replace("!,", "!"), s, s + b - a))
    return out + ([cur] if cur else [])


def cielo():
    g = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    c = np.zeros((H, W, 3), np.float32)
    for k, (a, b, d, e) in enumerate(((5, 14, 46, 96), (8, 18, 44, 74), (34, 62, 104, 132))):
        c[..., k] = np.interp(g, [0, 0.25, 0.46, 0.60], [a, b, d, e])
    r = np.random.default_rng(3).normal(0, 0.9, (H, W, 1)).astype(np.float32)      # grano mínimo: sin franjas en el degradado
    return c + r


def a_pantalla(u0, v0, cj):
    """De la cámara de referencia a la de este cuadro (los fuegos están lejísimos: solo cuentan lente y desplazamiento)."""
    sw = 36.0 * W / H
    x, y = (u0 - 0.5) * sw / L0, ((0.5 - v0) * 36.0 + SY0 * 36.0) / L0
    return 0.5 + (x * cj["lens"] - cj["sx"] * 36.0) / sw, 0.5 - (y * cj["lens"] - cj["sy"] * 36.0) / 36.0


def recorte(fondo, f0, cj):
    """La cámara no se mueve de lugar: lente y desplazamiento son un recorte exacto del fondo."""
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
        ag = cv2.imread(os.path.join(src, "agua.png"), cv2.IMREAD_UNCHANGED).astype(np.float32)
        ag = ag[..., 0] * ag[..., 3] / 255.0 / 255.0
        self.agua = cv2.resize(ag, (fo.shape[1], fo.shape[0]), interpolation=cv2.INTER_LINEAR)
        self.vin = np.interp(np.linspace(0, 1, H), [0, 0.68, 1], [1, 1, 0.55]).astype(np.float32)[:, None, None]
        self.cielo, self.LS = cielo(), lineas()
        r = np.random.RandomState(5)
        self.est = [(r.uniform(-0.1, 1.1), r.uniform(-0.2, 0.62), r.uniform(0.8, 2.6), r.uniform(0, 6.3), 2 * math.pi * r.randint(4, 11) / T) for _ in range(230)]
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
        orig = [(f.x, f.y, f.r, f.x0, f.suelo) for f in FUEGOS]
        for f in FUEGOS:
            f.x, f.y = a_pantalla(f.x, f.y, cj)
            f.x0, f.suelo = a_pantalla(f.x0, f.suelo, cj)
            f.r *= cj["lens"] / L0
        Lz = luz(FUEGOS, t, W, H, T)
        fz, col = destello(FUEGOS, t, T)
        for f, o in zip(FUEGOS, orig):
            f.x, f.y, f.r, f.x0, f.suelo = o
        im += (np.linspace(0.6, 1.5, H, dtype=np.float32)[:, None, None] * fz * 20) * (col / 255.0)     # el cielo entero se tiñe un poco
        im = mezclar(im, Lz)
        fo = recorte(self.fondo, self.f0, cj)
        a = fo[..., 3:] / 255.0
        tierra = fo[..., :3] * (np.array([0.66, 0.68, 0.82], np.float32) + fz * 1.05 * (col / 255.0)) * self.vin + 12 * fz * a * (col / 255.0)
        ag = recorte(self.agua, self.f0, cj)
        # el mar es un espejo con olas: el cielo dado vuelta desde el horizonte, estirado y roto en brillitos
        hor = 0.5 + cj["sy"]
        yy, xx = np.mgrid[0:H // 2, 0:W // 2].astype(np.float32)
        d = np.maximum(yy - hor * H / 2, 0.0)
        dist = np.clip(120.0 / (d + 1.2), 1.0, 60.0)
        w1, w2, w3 = (2 * math.pi * q / T for q in (9, 14, 23))
        ola = np.sin(dist * 5.1 + 0.012 * xx + w1 * t) + 0.7 * np.sin(dist * 9.7 - 0.021 * xx - w2 * t) + 0.5 * np.sin(yy * 1.9 + 0.05 * xx + w3 * t)
        esp = cv2.GaussianBlur(cv2.resize(im + 255 * np.minimum(Lz, 3) * 0.10, (W // 2, H // 2), interpolation=cv2.INTER_AREA).astype(np.float32), (0, 0), 1.2, sigmaY=5)
        rf = cv2.remap(esp, xx + ola * (1.0 + d * 0.10), hor * H / 2 - d * 2.7 - 2, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        rf *= (0.80 + 0.30 * np.clip(ola, -1.4, 1.6))[..., None]
        rf = cv2.resize(rf, (W, H), interpolation=cv2.INTER_LINEAR)
        mz = (ag * 0.80)[..., None]
        tierra = tierra * (1 - mz) + (tierra * 0.30 + rf * 1.05) * mz
        im = im * (1 - a) + np.minimum(tierra, 255) * a
        som = np.zeros((H, W), np.float32)
        for s in cj["sombras"]:
            r = s["r"] * W
            cv2.ellipse(som, (int(s["u"] * W), int(s["v"] * H)), (int(r), int(r * 0.26)), 0, 0, 360, 0.62 * s["k"], -1, cv2.LINE_AA)
        im *= (1 - cv2.GaussianBlur(som, (0, 0), 11))[..., None]
        a = fr[..., 3:] / 255.0
        im = np.minimum(im, 255) * (1 - a) + np.minimum(fr[..., :3], 255) * a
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
            tot, y = sum(an) + esp * (len(ln) - 1), int(0.800 * H)
            d.rounded_rectangle([W / 2 - tot / 2 - 30, y - 16, W / 2 + tot / 2 + 30, y + fnt.size + 26], 28, fill=(40, 30, 84, 225))
            x = W / 2 - tot / 2
            for (w, a_, _), aw in zip(ln, an):
                d.text((x, y), w, font=fnt, fill=(255, 222, 60) if t >= a_ else (255, 255, 255), stroke_width=3, stroke_fill=(30, 20, 60))
                x += aw + esp
        return im


def audio(ruta):
    """Los dos tramos pegados en el compás, con un cruce de 12 ms para que no haga clic."""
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
    N = int(FIN * sr)
    out = out[:N]
    k = int(0.05 * sr)                                   # la cola de la última nota sigue sobre la primera: el bucle no se nota
    i1 = int(TRAMOS[-1][1] * sr)
    out[:k] += x[i1:i1 + k] * np.linspace(1, 0, k)[:, None]
    r, ef = np.random.default_rng(9), np.zeros((N, 2), np.float32)

    def pon(t, s, pan, vol):                             # circular: lo que pasa del final suena al comienzo
        i = (int(t * sr) + np.arange(len(s))) % N
        ef[i, 0] += s * vol * math.sqrt(1 - pan)
        ef[i, 1] += s * vol * math.sqrt(pan)
    for f in FUEGOS:
        if f.tipo == "junta":
            continue
        pan, v = min(0.85, max(0.15, f.x)), (f.r / 0.22) ** 0.8 * f.fuerza
        tt = np.arange(int(1.1 * sr)) / sr
        ru = np.cumsum(r.normal(0, 1, len(tt)))          # ruido grave
        ru = ru - np.convolve(ru, np.ones(900) / 900, "same")
        ru /= np.abs(ru).max()
        s = np.sin(2 * math.pi * (46 * tt + 5.0 * (1 - np.exp(-tt * 16)))) * np.exp(-tt * 7) * 0.8 + ru * np.exp(-tt * 5) * 0.8
        s[:96] *= np.linspace(0, 1, 96)
        pon(f.t0, s, pan, 0.30 * v)
        if f.tipo in ("sauce", "crepita", "crisantemo", "cruz", "letras"):      # chisporroteo
            for _ in range(int(46 * min(1.6, v))):
                m = int(r.uniform(0.002, 0.006) * sr)
                pon(f.t0 + 0.35 + r.uniform(0, 1.3), r.normal(0, 1, m) * np.exp(-np.arange(m) / m * 5), r.uniform(0.2, 0.8), 0.035 * r.uniform(0.4, 1))
        if f.giro:                                       # silbido de la luz que sube
            d = f.sube
            tt = np.arange(int(d * sr)) / sr
            fr = 900 + 1500 * (tt / d) ** 0.8 + 45 * np.sin(2 * math.pi * 7 * tt)
            pon(f.t0 - d, np.sin(2 * math.pi * np.cumsum(fr) / sr) * np.sin(math.pi * np.clip(tt / d, 0, 1)) ** 1.5, pan, 0.045)
    out = np.tanh((out + ef * 0.75) * 0.95)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "2", "-i", "pipe:0", "-af", "volume=0dB", ruta], input=out.tobytes(), check=True)


_A = None


def _bytes(i):
    return np.asarray(_A.cuadro(i)).tobytes()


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
    global _A
    _A = A
    cv2.setNumThreads(1)
    with multiprocessing.get_context("fork").Pool(4) as pool:     # cuatro cuadros a la vez, en orden
        for b in pool.imap(_bytes, range(int(FIN * FPS)), chunksize=4):
            pr.stdin.write(b)
    pr.stdin.close()
    pr.wait()
    print("OK", salida)


if __name__ == "__main__":
    main()

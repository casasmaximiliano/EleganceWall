"""Remolino de arena travieso (día 34, 4/1/2027): dict(mode="remolino", pts=[(x, y) | (x, y, z), …], frm, hasta, alto=2.4, dt=0, sale=0.5).
Va de punto en punto del mundo durante la ventana de frases, girando y hamacándose, levanta arena y hojitas y tiene sombra.
apaga=True: al final se deshace (la lluvia de Lula). dibujar(P, frame, it, k, t, alfa): P = Painter."""
import math
import numpy as np
import cv2
from PIL import Image


def _imagen(h, t):
    """El embudo en h px de alto: un cono con volumen y vetas que suben girando, borde de arena arriba y bolas de polvo abajo."""
    w = int(h * 0.95)
    cx = w / 2
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    u = np.clip((0.97 - yy / h) / 0.84, 0, 1)  # 0 abajo, 1 arriba
    vaiven = lambda q: w * 0.06 * np.sin(t * 5.0 - q * 7.0) * (0.3 + q)
    radio = lambda q: w * (0.045 + 0.34 * q ** 1.25)
    rx = radio(u) * (1 + 0.05 * np.sin(u * 42 - t * 9))  # perfil con rollos
    dx = (xx - cx - vaiven(u)) / rx
    an = np.arcsin(np.clip(dx, -1, 1))
    veta = 0.5 + 0.5 * np.sin(an * 2.2 + u * 30 - t * 14)
    fina = 0.5 + 0.5 * np.sin(an * 5 + u * 75 - t * 21)
    vol = 0.70 + 0.34 * np.cos(an + 0.5)  # luz desde la izquierda
    luz = vol * (0.80 + 0.20 * veta + 0.07 * fina)
    borde = np.clip((1 - np.abs(dx)) * rx / (0.02 * h), 0, 1)
    al = borde * (0.80 + 0.18 * veta) * np.clip((yy / h - 0.10) / 0.03, 0, 1) * np.clip((0.985 - yy / h) / 0.03, 0, 1)
    o = np.dstack([np.clip(np.stack([252 * luz, 212 * luz, 142 * luz], -1), 0, 255), al]).astype(np.float32)
    # la boca de arriba: un óvalo con su hueco más oscuro
    y1, r1, x1 = h * 0.135, float(radio(1.0)), cx + float(vaiven(1.0))
    d = np.sqrt(((xx - x1) / r1) ** 2 + ((yy - y1) / (r1 * 0.24)) ** 2)
    a1 = np.arctan2((yy - y1) / 0.24, xx - x1)
    esp = 0.5 + 0.5 * np.sin(a1 * 2 + d * 11 + t * 13)
    tapa = np.clip((1.04 - d) / 0.08, 0, 1)
    hueco = np.clip((0.80 - d) / 0.18, 0, 1)
    lz = (0.92 + 0.14 * esp) * (1 - 0.42 * hueco)
    col = np.clip(np.stack([255 * lz, 220 * lz, 152 * lz], -1), 0, 255)
    o[..., :3] = o[..., :3] * (1 - tapa[..., None]) + col * tapa[..., None]
    o[..., 3] = np.maximum(o[..., 3], tapa * 0.96)
    for k in range(9):  # bolas de polvo en la base
        a = k * 0.7 + t * 3.0
        x, y = cx + math.cos(a) * w * 0.17, h * 0.945 + math.sin(a) * h * 0.022
        r = h * (0.030 + 0.014 * math.sin(k * 2.1 + t * 4))
        cv2.circle(o, (int(x), int(y)), int(r), (238, 200, 140, 0.9), -1, cv2.LINE_AA)
        cv2.circle(o, (int(x - r * 0.25), int(y - r * 0.28)), int(r * 0.6), (252, 222, 168, 0.95), -1, cv2.LINE_AA)
    for k in range(18):  # granitos y hojitas que dan vueltas por delante
        a = (t * (5.0 + (k % 3)) + k * 2.4) % math.tau
        q = (k * 0.37 + t * 0.22) % 1.0
        x = cx + float(vaiven(q)) + math.cos(a) * float(radio(q)) * 1.25
        y = h * (0.95 - 0.82 * q) + math.sin(a) * h * 0.05
        if math.sin(a) < -0.2 and abs(x - cx) < float(radio(q)):
            continue
        r = h * (0.011 + 0.006 * (k % 3))
        c = (104, 186, 78, 1.0) if k % 4 == 0 else (224, 170, 92, 1.0)
        cv2.ellipse(o, (int(x), int(y)), (max(1, int(r * 1.5)), max(1, int(r))), math.degrees(a), 0, 360, c, -1, cv2.LINE_AA)
    o = cv2.GaussianBlur(o, (0, 0), max(0.5, h / 420))
    o[..., 3] *= 255
    return Image.fromarray(o.clip(0, 255).astype(np.uint8), "RGBA")


def dibujar(P, frame, it, k, t, alfa=1.0):
    V, ox = P.mcur["V"], P.mcur["ox"]
    pts = [tuple(p) + (0.0,) * (3 - len(p)) for p in it["pts"]]
    q = max(0.0, min(1.0, k)) * (len(pts) - 1)
    j = min(int(q), max(0, len(pts) - 2))
    f = q - j
    f = f * f * (3 - 2 * f)
    a, b = pts[j], pts[min(j + 1, len(pts) - 1)]
    x, y, z = (a[i] + (b[i] - a[i]) * f for i in range(3))
    z0 = V.piso + P.mcur["esc"].terreno(x, y)
    u, v, dep = (float(c) for c in V.project((x, y, z0 + z), P.W, P.H, ox))
    if dep < 0.8:
        return
    ppu = V.ppu(dep, P.W, P.H)
    h = int(it.get("alto", 2.4) * ppu * (0.35 + 0.65 * alfa))
    if h < 12 or not (-h < u < P.W + h):
        return
    H = min(h, 620)
    im = _imagen(H, t)
    if H != h:
        im = im.resize((int(im.width * h / H), h), Image.BILINEAR)
    if alfa < 0.99:
        im.putalpha(im.getchannel("A").point(lambda c: int(c * alfa)))
    sw = int(0.42 * h)  # sombra y polvareda en la base
    us, vs, _ = (float(c) for c in V.project((x, y, z0), P.W, P.H, ox))
    s_ = np.zeros((sw, sw * 2), np.float32)
    cv2.ellipse(s_, (sw, sw // 2), (int(sw * 0.7), int(sw * 0.2)), 0, 0, 360, 0.42 * alfa, -1, cv2.LINE_AA)
    s_ = cv2.GaussianBlur(s_, (0, 0), max(1.0, sw * 0.07))
    so = np.zeros((sw, sw * 2, 4), np.uint8)
    so[..., 0], so[..., 1], so[..., 2], so[..., 3] = 60, 45, 40, (s_ * 255).astype(np.uint8)
    P._put(frame, Image.fromarray(so, "RGBA"), (int(us - sw), int(vs - sw // 2)), dep, eps=0.3)
    P._put(frame, im, (int(u - im.width / 2), int(v - h * 0.96)), dep, eps=0.25)


def activos(P, tt):
    """[(profundidad, función que lo dibuja)] de los remolinos de la escena en este momento."""
    evs, out = P._evs_de(P._si), []
    for it in P._todo_stage:
        if it.get("mode") != "remolino" or not evs:
            continue
        a = evs[min(it.get("frm", 0), len(evs) - 1)]
        b = evs[min(it.get("hasta", it.get("frm", 0)), len(evs) - 1)]
        ta, tb = a["t"] + it.get("dt", 0.0), b["t"] + b["dur"] + it.get("cola", 0.0)
        if not ta <= tt <= tb + 0.6:
            continue
        k = (tt - ta) / max(0.1, tb - ta)
        alfa = min(1.0, (tt - ta) / max(0.01, it.get("sale", 0.4))) if it.get("sale", 0.4) else 1.0
        if it.get("apaga"):
            alfa *= max(0.0, min(1.0, (tb + 0.5 - tt) / 1.2))
        elif tt > tb:
            continue
        pts = it["pts"]
        q = max(0.0, min(1.0, k)) * (len(pts) - 1)
        j = min(int(q), max(0, len(pts) - 2))
        p0, p1 = pts[j], pts[min(j + 1, len(pts) - 1)]
        V = P.mcur["V"]
        x, y = (p0[i] + (p1[i] - p0[i]) * (q - j) for i in (0, 1))
        z = float(V.project((x, y, V.piso), P.W, P.H, P.mcur["ox"])[2])
        out.append((z, lambda fr, *a_, it=it, k=k, alfa=alfa: dibujar(P, fr, it, k, tt, alfa)))
    return out


def tormenta(P, layer, tt):
    """dict(mode="tormenta", frm, hasta, fuerza=1.0): viento con arena que cruza la pantalla de derecha a izquierda (entra y se va de a poco)."""
    evs = P._evs_de(P._si)
    for it in P._todo_stage:
        if it.get("mode") != "tormenta" or not evs:
            continue
        a, b = (evs[min(it.get(c, 0), len(evs) - 1)] for c in ("frm", "hasta"))
        ta, tb = a["t"], b["t"] + b["dur"]
        q = min(1.0, (tt - ta + 0.2) / 0.8, (tb + 0.5 - tt) / 1.0)
        if q <= 0:
            continue
        q *= it.get("fuerza", 1.0)
        W, H = layer.size
        w, h = W // 2, H // 2
        rng = np.random.default_rng(7)
        o = np.zeros((h, w, 4), np.float32)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        nube = 0.5 + 0.25 * np.sin(xx / w * 9 + tt * 6 + np.sin(yy / h * 5) * 1.5) + 0.25 * np.sin(xx / w * 17 + tt * 11 - yy / h * 7)
        o[..., :3] = (236, 196, 128)
        o[..., 3] = (0.20 + 0.26 * nube * (0.55 + 0.45 * yy / h)) * q
        # rayas de arena: máscaras de 8 bits con posición fina (16 avos de píxel) y bordes suaves; las cercanas, más largas y gruesas
        capas = {(255, 236, 190): np.zeros((h, w), np.uint8), (206, 152, 84): np.zeros((h, w), np.uint8)}
        for _ in range(170):
            v, y0, x0, L = rng.uniform(0.9, 1.9), rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(0.03, 0.11)
            x = ((x0 - tt * v) % 1.25) * w
            y = (y0 + 0.025 * math.sin(tt * 3 + x0 * 20)) * h
            col, al = ((255, 236, 190), 190) if rng.uniform() < 0.6 else ((206, 152, 84), 165)
            cv2.line(capas[col], (int(x * 16), int(y * 16)), (int((x + L * w) * 16), int((y - L * h * 0.25) * 16)), int(al * min(1.0, 0.5 + 0.4 * v)), 2 if v > 1.5 else 1, cv2.LINE_AA, 4)
        for col, m in capas.items():
            a = (cv2.GaussianBlur(m, (0, 0), 0.8).astype(np.float32) / 255 * q)[..., None]
            o[..., :3] = o[..., :3] * (1 - a) + np.array(col, np.float32) * a
            o[..., 3:] = o[..., 3:] + (1 - o[..., 3:]) * a
        o[..., 3] *= 255
        im = Image.fromarray(o.clip(0, 255).astype(np.uint8), "RGBA").resize((W, H), Image.BILINEAR)
        layer.alpha_composite(im) if layer.mode == "RGBA" else layer.paste(im, (0, 0), im)

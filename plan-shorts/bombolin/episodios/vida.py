"""Vida de los escenarios de afuera nuevos (26/12): mariposas, humito de la chimenea, hojas que caen, luciérnagas, farolitos
que laten y brillos en el mar. Todo en su lugar del mundo 3D: lo que está adelante lo tapa. No cuesta renders."""
import math

VIDA = {
    "meadow": dict(humo=(3.17, 26.2, 9.0), mariposas=[(-5.8, 5.0), (4.4, 7.5), (8.5, 4.6)]),
    "night": dict(luciernagas=(-9, 9, 2.5, 12), humo=(3.17, 26.2, 9.0), luces=[(-2.0, 22.8, 2.65, 1.5), (3.25, 22.8, 2.65, 1.5)]),
    "plaza": dict(mariposas=[(-8.4, 9.6), (0.4, 9.8), (8.2, 8.8)]),
    "bosque": dict(mariposas=[(-7.0, 3.6), (6.6, 0.4)], hojas=(-9, 9, 1.0, 11), luces=[(3.32, 4.4, 1.6, 0.8), (5.02, 8.6, 1.6, 0.8), (9.82, 8.9, 1.6, 0.8), (-2.28, 5.82, 3.75, 0.7), (-7.0, 7.1, 3.6, 0.7)]),
    "noche_bosque": dict(luciernagas=(-9, 6, 1.5, 12), luces=[(3.32, 4.4, 1.6, 1.5), (5.02, 8.6, 1.6, 1.5), (9.82, 8.9, 1.6, 1.5), (-2.28, 5.82, 3.75, 1.3), (-7.0, 7.1, 3.6, 1.3)]),
    "playa": dict(brillos=(-26, 26, 12, 46)),
    "noche_playa": dict(brillos=(-26, 26, 12, 46), luces=[(x, y, 1.08, 1.1) for x, y in [(-6.2, 3.4), (-10.4, 0.4), (9.6, 0.6), (10.6, 5.4), (-2.2, 9.0), (3.8, 9.2)]]),
    "noche_nieve": dict(luces=[(-2.7, 4.6, 2.05, 1.3), (3.4, 6.2, 2.05, 1.3), (-1.9, 14.5, 2.05, 1.1), (2.5, 14.0, 2.05, 1.1)]),
    "noche_plaza": dict(luciernagas=(-10, 10, 3, 12), luces=[(3.6, 9.4, 2.7, 1.5), (-9.8, -2.8, 2.7, 1.5), (10.4, -1.6, 2.7, 1.5)]),
    "desierto": dict(laguna=(9.0, 8.0, 1.75)),
    "noche_desierto": dict(luces=[(-3.6, 12.2, 1.08, 1.2), (1.0, 13.6, 1.08, 1.2), (5.6, 13.9, 1.08, 1.2), (6.0, 9.6, 1.08, 1.2)], laguna=(9.0, 8.0, 1.75)),
    "noche_desierto_seco": dict(luces=[(-3.6, 12.2, 1.08, 1.2), (1.0, 13.6, 1.08, 1.2), (5.6, 13.9, 1.08, 1.2), (6.0, 9.6, 1.08, 1.2)]),
}


def _r(n, k):
    return (math.sin(n * 127.1 + k * 311.7) * 43758.5453) % 1.0


def mariposa(P, fr, px, py, alto, k, tt, emoji):
    """Cada una de otro color, tamaño y ritmo; aletean las alas, no el cuerpo (2/1/2027: eran tres copias iguales que se aplastaban)."""
    from PIL import Image
    import numpy as np
    alto = max(8, int(alto * (1.0, 0.8, 0.9)[k % 3]) // 4 * 4)
    key = ("mariposa", alto, k % 3)
    if key not in P._mbg:
        e = emoji("🦋", alto).convert("RGBA")
        giro = (0, 150, 90)[k % 3]  # corrimiento de color (de 256)
        if giro:
            h, s, v = e.convert("RGB").convert("HSV").split()
            h = Image.fromarray(((np.asarray(h).astype(int) + giro) % 256).astype(np.uint8))
            c = Image.merge("HSV", (h, s, v)).convert("RGB")
            c.putalpha(e.getchannel("A"))
            m = int(e.width * 0.13)  # la cara y el cuerpo quedan con su color
            c.paste(e.crop((e.width // 2 - m, 0, e.width // 2 + m, e.height)), (e.width // 2 - m, 0))
            e = c
        P._mbg[key] = e
    e = P._mbg[key]
    ab = 0.30 + 0.70 * abs(math.sin(tt * (8.0, 9.4, 7.1)[k % 3] + k * 1.7))
    if math.sin(tt * 0.9 + k * 2.4) > 0.55:  # de a ratos planea con las alas abiertas
        ab = 0.92
    m = max(1, int(e.width * 0.13))
    c, la = e.width // 2, max(1, int((e.width // 2 - m) * ab))
    o = Image.new("RGBA", (2 * (la + m), e.height), (0, 0, 0, 0))
    o.paste(e.crop((0, 0, c - m, e.height)).resize((la, e.height), Image.BILINEAR), (0, 0))
    o.paste(e.crop((c - m, 0, c + m, e.height)), (la, 0))
    o.paste(e.crop((c + m, 0, e.width, e.height)).resize((la, e.height), Image.BILINEAR), (la + 2 * m, 0))
    o = o.rotate(14 * math.sin(tt * 0.42 + k * 2.1 + 1.2) + (-8, 6, 0)[k % 3], expand=True, resample=Image.BICUBIC)
    fr.paste(o, (int(px - o.width / 2), int(py - o.height / 2)), o)


def vida(P, fr, theme, win, tt, emoji):
    from PIL import Image, ImageDraw
    c = VIDA[theme]
    W, H = P.W, P.H
    x0, y0, sx = win
    V, ox, D = P.mcur["V"], P.mcur["ox"], P.mcur["D"]
    noche = theme in ("night", "noche_bosque", "noche_playa", "noche_plaza", "noche_nieve", "noche_desierto", "noche_desierto_seco")

    def punto(x, y, h, tol=0.4):
        u, v, z = V.project((x, y, h), W, H, ox)
        ve = z > 0.6 and -0.2 * W < u < 1.2 * W and -0.4 * H < v < 1.2 * H
        tap = ve and 0 <= u < W and 0 <= v < H and float(D[int(v), int(u)]) < z - tol
        return (u - x0) * sx, (v - y0) * sx, V.ppu(max(z, 0.6), W, H) * sx, ve and not tap
    if "humo" in c:
        x, y, h = c["humo"]
        for k in range(6):
            q = (tt / 7.5 + k / 6) % 1.0
            px, py, u, ve = punto(x + 1.5 * q ** 1.3 + 0.16 * math.sin(tt * 0.7 + k * 2), y, h + 2.8 * q)
            if ve:
                P._bola_suave(fr, px, py, (0.26 + 0.75 * q) * u, (120, 126, 178) if noche else (255, 255, 255), 170 * min(1, q * 7) * (1 - q))
    for k, (x, y, h, r) in enumerate(c.get("luces", [])):
        px, py, u, ve = punto(x, y, h, 0.7)
        if ve:
            P._bola_suave(fr, px, py, r * u, (255, 196, 96), (80 if noche else 46) * (0.88 + 0.12 * math.sin(tt * 1.6 + k * 1.9)))
    if "luciernagas" in c:
        a0, a1, b0, b1 = c["luciernagas"]
        for k in range(26):
            px, py, u, ve = punto(a0 + (a1 - a0) * _r(k, 1) + 0.7 * math.sin(tt * 0.33 + k * 1.3), b0 + (b1 - b0) * _r(k, 2), 0.5 + 1.8 * _r(k, 3) + 0.25 * math.sin(tt * 0.7 + k))
            a = 0.5 + 0.5 * math.sin(tt * 2.1 + k * 1.7)
            if ve:
                P._bola_suave(fr, px, py, 0.17 * u, (255, 236, 120), 120 * a)
                P._bola_suave(fr, px, py, 0.05 * u, (255, 252, 210), 255 * a)
    d = ImageDraw.Draw(fr, "RGBA")
    if "hojas" in c:
        a0, a1, b0, b1 = c["hojas"]
        for k in range(12):
            T = 7.5 + 4 * _r(k, 4)
            q = (tt / T + _r(k, 5)) % 1.0
            n = int(tt / T + _r(k, 5)) + 13 * k
            x, y = a0 + (a1 - a0) * _r(n, 6) + 0.7 * math.sin(q * 9 + k), b0 + (b1 - b0) * _r(n, 7)
            px, py, u, ve = punto(x, y, 6.5 * (1 - q))
            if not ve:
                continue
            g, L, w = q * 11 + k, 0.11 * u, 0.055 * u * (0.35 + 0.65 * abs(math.cos(q * 14 + k)))
            pts = []
            for j in range(16):
                t = j * math.tau / 16
                a, b = L * math.cos(t), w * math.sin(t)
                pts.append((px + a * math.cos(g) - b * math.sin(g), py + a * math.sin(g) + b * math.cos(g)))
            col = [(140, 206, 84), (110, 186, 78), (236, 196, 82)][k % 3]
            d.polygon(pts, fill=col + (int(235 * min(1, 10 * q, 12 * (1 - q))),))
    if "brillos" in c:
        a0, a1, b0, b1 = c["brillos"]
        for k in range(64):
            f = tt * 0.55 + _r(k, 1) * 9
            n, q = int(f) * 71 + k, f % 1.0
            px, py, u, ve = punto(a0 + (a1 - a0) * _r(n, 2), b0 + (b1 - b0) * _r(n, 3) ** 1.6, 0.14, 1.5)
            if ve and 0 < px < W and 0 < py < H:
                a, L = math.sin(math.pi * q) ** 2, max(3.0, 0.30 * u)
                h = max(1.0, 0.13 * L)
                d.polygon([(px - L, py), (px, py - h), (px + L, py), (px, py + h)], fill=(255, 255, 255, int(215 * a)))
    if "laguna" in c:  # agua chica y redonda: pocos destellos finitos y ondas que se abren, siempre adentro del agua (2/1/2027)
        cx, cy, R = c["laguna"]
        cap = Image.new("RGBA", (W * 2, H * 2), (255, 255, 255, 0))
        dc, hay = ImageDraw.Draw(cap), False
        for k in range(3):  # ondas
            f = tt * 0.22 + k / 3
            n, q = int(f) * 31 + k, f % 1.0
            ang, rr = _r(n, 2) * math.tau, R * 0.45 * _r(n, 3)
            pts = []
            for j in range(33):
                t = j * math.tau / 32
                px, py, u, ve = punto(cx + rr * math.cos(ang) + R * 0.5 * q * math.cos(t), cy + rr * math.sin(ang) + R * 0.5 * q * math.sin(t), 0.02, 1.5)
                pts.append((px * 2, py * 2) if ve else None)
            for p1, p2 in zip(pts, pts[1:]):
                if p1 and p2:
                    hay = True
                    dc.line([p1, p2], fill=(225, 246, 255, int(120 * math.sin(math.pi * q))), width=max(2, int(0.016 * u * 2)))
        for k in range(11):  # destellos
            f = tt * 0.5 + _r(k, 1) * 9
            n, q = int(f) * 71 + k, f % 1.0
            ang, rr = _r(n, 2) * math.tau, R * 0.86 * math.sqrt(_r(n, 3))
            px, py, u, ve = punto(cx + rr * math.cos(ang), cy + rr * math.sin(ang), 0.02, 1.5)
            if ve:
                hay = True
                al, L = math.sin(math.pi * q) ** 2, (0.05 + 0.06 * _r(k, 5)) * u
                h = max(0.8, 0.14 * L)
                dc.ellipse([px * 2 - L * 2, py * 2 - h * 2, px * 2 + L * 2, py * 2 + h * 2], fill=(255, 255, 255, int(200 * al)))
        if hay:
            cap = cap.resize((W, H), Image.BOX)
            fr.paste(cap, (0, 0), cap)
    for k, (mx, my) in enumerate(c.get("mariposas", [])):
        f = tt * 0.42 + k * 2.1
        px, py, u, ve = punto(mx + 1.4 * math.sin(f), my, 1.55 + 0.35 * math.sin(2 * f + k) + 0.05 * math.sin(tt * 9))
        alto = int(0.40 * u)
        if not ve or alto < 6 or alto > 0.09 * H:  # muy cerca de la cámara no se dibuja (quedaba gigante)
            continue
        mariposa(P, fr, px, py, alto, k, tt, emoji)

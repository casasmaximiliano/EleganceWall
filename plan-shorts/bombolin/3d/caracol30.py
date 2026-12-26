"""Lolo, el caracol que se cree rapidísimo (día 30: «Toto no se anima al TOBOGÁN gigante»). Cuerpo lila fundido en una sola piel,
ojos grandes en la punta de dos cuernitos y caparazón turquesa con una espiral crema en relieve. Mira a -Y, apoyado en z = 0."""
import math

from mathutils import Vector

import modelos as M
from modelos import eye, mat, sphere
from rosaura import bolas, fundir, mezcla, ojo_cerrado, piel, smooth

LILA, LILA2, PANZA = (196, 158, 246), (168, 124, 232), (255, 236, 206)
TURQ, TURQ2, CREMA = (38, 190, 200), (20, 150, 176), (255, 240, 196)
CEN, GIRO = Vector((0.0, 0.34, 0.66)), math.radians(38)     # centro del caparazón y cuánto se abre hacia la cámara


def _concha():
    """Espiral de tubo que se achica y sobresale hacia el costado (como la de un caracol de verdad)."""
    vueltas, n = 2.6, 150
    ej, ar = Vector((math.cos(GIRO), -math.sin(GIRO), 0)), Vector((math.sin(GIRO), math.cos(GIRO), 0))
    P = []
    for i in range(n + 1):
        u = i / n
        a = -0.5 * math.pi - 2 * math.pi * vueltas * u
        r = 0.40 * (1 - u) ** 0.82 + 0.012
        g = 0.225 * (1 - u) ** 0.72 + 0.045
        for lado in (1, -1):
            P.append((CEN + ar * (r * math.cos(a)) + Vector((0, 0, r * math.sin(a))) + ej * (lado * 0.2 * u ** 0.8), (g,) * 3, None))
    B = piel("concha30", 0.26, 0.0, 20)

    def color(p, n_):
        q = p - CEN
        x, z = q.dot(ar), q.z
        r, a = math.hypot(x, z), math.atan2(z, x)
        mejor = 9.0
        for k in range(4):  # la línea crema corre por el surco de la espiral
            u = (-0.5 * math.pi - a + 2 * math.pi * k) / (2 * math.pi * vueltas)
            if 0 <= u <= 1:
                rr = 0.40 * (1 - u) ** 0.82 + 0.012
                mejor = min(mejor, abs(r - rr) / (0.105 * (1 - u) ** 0.7 + 0.02))
        c = mezcla(TURQ, TURQ2, smooth(0.15, -0.5, z))
        return mezcla(c, CREMA, smooth(0.62, 0.44, mejor) * smooth(0.12, 0.3, abs(n_.dot(ej))))
    fundir(P, color, "shell", B, voxel=0.013, suave=5)


def lolo_geo(o, ojos="abiertos", adentro=False):
    _concha()
    B = piel("lolo", 0.5, 0.008, 30)
    if adentro:      # escondido: solo el borde del cuerpo y dos ojitos que espían
        P = [((0, -0.02, 0.15), (0.3, 0.42, 0.13), None), ((0, 0.4, 0.1), (0.26, 0.45, 0.09), None)]
        ojos_en, cue = [(s * 0.12, -0.36, 0.30) for s in (-1, 1)], None
        for q in ojos_en:
            P += [(((q[0], q[1] + 0.05, 0.2)), (0.1, 0.1, 0.12), None)]
    else:
        lomo = lambda t: (0, -0.42 + 1.35 * t, 0.13 - 0.06 * t)  # noqa: E731
        cuello = lambda t: (0, -0.30 - 0.16 * math.sin(math.pi * t * 0.8), 0.14 + 0.60 * t)  # noqa: E731
        P = bolas(lomo, lambda t: 0.225 * (1 - t) ** 0.55 + 0.05, 16) + bolas(cuello, lambda t: 0.25 - 0.05 * math.sin(math.pi * t), 12)
        P += [((0, -0.40, 0.84), (0.34, 0.29, 0.27), None), ((-0.2, -0.46, 0.76), (0.15, 0.15, 0.13), None), ((0.2, -0.46, 0.76), (0.15, 0.15, 0.13), None)]
        ojos_en = [(s * 0.20, -0.44, 1.30) for s in (-1, 1)]
        for s in (-1, 1):
            P += bolas(lambda t, s=s: (s * (0.14 + 0.06 * t), -0.38 - 0.03 * t, 0.98 + 0.28 * t), lambda t: 0.085 - 0.012 * t, 8)

    def color(p, n):
        c = mezcla(LILA2, LILA, smooth(0.0, 0.3, p.z))
        if p.z < 0.66:
            c = mezcla(c, PANZA, smooth(0.19, 0.13, abs(p.x)) * smooth(-0.35, -0.65, n.y) * smooth(0.68, 0.58, p.z))
        return mezcla(c, PANZA, smooth(0.05, 0.02, p.z))
    fundir(P, color, "body", B, voxel=0.013, suave=8)
    for (x, y, z) in ojos_en:
        r = 0.165 if not adentro else 0.12
        if ojos == "cerrados":
            ojo_cerrado((x, y, z), r, mat("lolop", LILA, 0.5), mat("ink", (60, 36, 92), 0.6))
        else:
            eye(x, y, z, r, (40, 130, 150), False, None)
    if adentro:
        return
    for s in (-1, 1):
        sphere((s * 0.26, -0.64, 0.80), (0.066, 0.035, 0.046), mat("cheek", (255, 150, 185), 0.6), name="cheek")
    M.mouth(0, -0.685, 0.80, 0.24, o, tooth=False)


def lolo(o, ojos="abiertos", adentro=False):
    import invitados as I
    sc = I.setup()
    lolo_geo(o, ojos, adentro)
    I.frame(sc)
    return sc

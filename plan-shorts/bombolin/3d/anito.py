"""Añito, el Año Nuevo bebé (especial del 31/12): un relojito despertador con patas de resorte, dos campanitas y gorrito de fiesta.
La esfera es su cara. Mira a -Y con los pies en z = 0; ~1,5 de alto. Variantes: dormido y con orejeras de nube."""
import math

from mathutils import Vector

import modelos as M
from modelos import cone, cyl, eye, mat, sphere, torus
from rosaura import ojo_cerrado

TURQ, ORO, CREMA, ROJO, AZUL = (44, 190, 206), (255, 196, 58), (255, 248, 226), (240, 76, 92), (92, 104, 236)
C = Vector((0, 0, 0.76))


def anito_geo(o, ojos="abiertos", orejeras=False):
    T, G = mat("turqa", TURQ, 0.28), mat("oroa", ORO, 0.22, metal=0.25)
    # cuerpo: caja redonda, aro dorado y esfera crema apenas abombada
    sphere((0, 0.12, C.z), (0.50, 0.28, 0.50), T, seg=64, name="body")
    torus((0, -0.13, C.z), 0.425, 0.062, G, rot=(math.pi / 2, 0, 0), name="aro")
    sphere((0, -0.13, C.z), (0.42, 0.10, 0.42), mat("esferaa", CREMA, 0.35, emis=0.10), seg=64, name="cara")
    for k in range(12):  # las horas: puntitos, más grandes en las 12, 3, 6 y 9
        a, r = 2 * math.pi * k / 12, 0.355
        x, z = r * math.sin(a), r * math.cos(a)
        y = -0.13 - 0.10 * math.sqrt(max(0.0, 1 - (r / 0.42) ** 2))
        g = 0.030 if k % 3 == 0 else 0.017
        sphere((x, y, C.z + z), (g, 0.012, g), mat("hora", AZUL if k % 3 == 0 else TURQ, 0.4), seg=16, name="hora")
    for x in (-0.145, 0.145):
        if ojos == "cerrados":
            ojo_cerrado((x, -0.235, C.z + 0.07), 0.098, mat("parpa", (255, 232, 196), 0.5), mat("ink", (40, 35, 70), 0.6))
        else:
            eye(x, -0.235, C.z + 0.07, 0.108, (70, 110, 220), False, None)
        sphere((x * 1.62, -0.215, C.z - 0.065), (0.052, 0.02, 0.034), mat("cheek", (255, 150, 170), 0.6), name="cheek")
    M.mouth(0, -0.252, C.z - 0.10, 0.20, o)
    # campanitas con su palito
    for s in (-1, 1):
        a = math.radians(38) * s
        b = Vector((math.sin(a) * 0.50, 0.04, C.z + math.cos(a) * 0.50))
        q = Vector((math.sin(a), 0, math.cos(a)))
        cyl(tuple(b + q * 0.03), 0.028, 0.12, G, rot=(0, a, 0), name="palito")
        cam_ = sphere(tuple(b + q * 0.10), (0.17, 0.17, 0.125), mat("campana", ROJO, 0.22), seg=40, name="campana")
        cam_.rotation_euler = (0, a, 0)
        torus(tuple(b + q * 0.075), 0.155, 0.02, G, rot=(0, a, 0), name="campana")
        sphere(tuple(b + q * 0.235), (0.034,) * 3, G, name="campana")
        if orejeras:  # dos pedacitos de Lula sobre las campanitas
            N = mat("nubea", (196, 230, 255), 0.75, sss=0.1)
            for (dx, dy, dz, r) in [(0.02, -0.05, 0.08, 0.17), (0.12, 0.02, 0.0, 0.14), (-0.09, -0.02, 0.12, 0.13), (0.07, -0.1, -0.03, 0.12), (0.03, 0.09, 0.07, 0.14)]:
                sphere(tuple(b + q * 0.09 + Vector((s * dx, dy, dz))), (r, r, r * 0.92), N, seg=32, name="orejera")
    # gorrito de fiesta
    cone((0, 0.03, C.z + 0.64), 0.135, 0.0, 0.32, mat("gorro", AZUL, 0.4), name="gorro")
    for k in range(3):
        torus((0, 0.03, C.z + 0.525 + 0.085 * k), 0.122 - 0.036 * k, 0.014, mat("raya", ORO, 0.35), name="gorro")
    sphere((0, 0.03, C.z + 0.81), (0.05,) * 3, mat("pompon", (255, 250, 240), 0.8), name="gorro")
    # brazos cortitos con guantes
    for s in (-1, 1):
        I_ = __import__("invitados")
        I_.chain(I_.bez((s * 0.46, -0.02, 0.70), (s * 0.60, -0.06, 0.62), (s * 0.60, -0.14, 0.52)), lambda t: 0.042, G, n=14, name="arm")
        sphere((s * 0.60, -0.15, 0.48), (0.085, 0.08, 0.085), mat("guante", (255, 253, 248), 0.5), name="arm")
    # patas de resorte y zapatos
    for s in (-1, 1):
        x = s * 0.2
        for k in range(170):  # resorte de verdad: alambre continuo de cuatro vueltas
            a = k * 2 * math.pi * 4 / 169
            sphere((x + 0.062 * math.cos(a), 0.0 + 0.062 * math.sin(a), 0.12 + 0.21 * k / 169), (0.019,) * 3, G, seg=10, name="leg")
        sphere((x, -0.06, 0.07), (0.125, 0.19, 0.082), mat("zapato", ROJO, 0.35), name="foot")
        sphere((x, -0.07, 0.022), (0.130, 0.195, 0.026), mat("suela", (255, 252, 244), 0.5), name="foot")


def anito(o, ojos="abiertos", orejeras=False):
    import invitados as I
    sc = I.setup()
    anito_geo(o, ojos, orejeras)
    I.frame(sc)
    return sc

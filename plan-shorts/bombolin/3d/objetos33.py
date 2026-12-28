"""Objetos del especial de Año Nuevo (31/12): puerta33 (la puertita del reloj grande, abierta y con luz mágica adentro), flor33 (un
fuego artificial chiquitito, para mirar de cerca) y orejeras33 (dos pedacitos de nube). Uso: python3 objetos33.py CARPETA [objeto ...]"""
import math
import os

import modelos as M
from modelos import cyl, mat, sphere, torus
from objetos import cam, setup
from objetos4 import fit, link  # noqa: F401

ORO, MAD, OSC = (255, 196, 58), (190, 118, 66), (60, 38, 74)


def _arco(w, z0, z1, y, e, m, name):
    """Placa con la punta redonda: rectángulo + disco."""
    import bpy
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, y, (z0 + z1) / 2))
    o = bpy.context.object
    o.scale, o.name = (2 * w, e, z1 - z0), name
    o.data.materials.append(m)
    d = cyl((0, y, z1), w, e, m, rot=(math.pi / 2, 0, 0), name=name)
    return [o, d]


def puerta33():
    sc = setup()
    _arco(0.50, 0.0, 0.92, 0.10, 0.08, mat("marco", ORO, 0.25), "marco")
    _arco(0.41, 0.05, 0.92, 0.055, 0.06, mat("adentro", OSC, 0.8), "adentro")
    sphere((0, 0.02, 0.62), (0.30, 0.03, 0.42), mat("luzm", (255, 224, 130), 0.4, emis=0.9), name="luz")
    for k in range(9):
        a = 2.4 * k
        sphere((0.27 * math.cos(a) * (0.5 + k / 18), -0.02, 0.62 + 0.42 * math.sin(a) * (0.5 + k / 18)), (0.022,) * 3, mat("chis", (255, 252, 226), 0.3, emis=1.2), seg=14, name="chispa")
    # la hoja, abierta hacia afuera a la izquierda
    import bpy
    P = bpy.data.objects.new("bisagra", None)
    sc.collection.objects.link(P)
    hoja = _arco(0.40, 0.05, 0.92, 0.0, 0.06, mat("hoja", MAD, 0.45), "hoja")
    hoja.append(sphere((0.28, -0.06, 0.55), (0.045,) * 3, mat("perilla", ORO, 0.2), seg=24, name="perilla"))
    hoja.append(torus((0, -0.035, 0.92), 0.2, 0.022, mat("perilla", ORO, 0.2), rot=(math.pi / 2, 0, 0), name="adorno"))
    for o in hoja:
        o.location.x += 0.40
        o.parent = P
    P.location, P.rotation_euler = (-0.44, 0.0, 0), (0, 0, -math.radians(112))
    cam(sc, (-0.12, 0, 0.68), 1.75, height=0.9)
    return sc


def _nube(x, z, esc=1.0):
    N = mat("nube", (206, 234, 255), 0.75, sss=0.1)
    for (dx, dy, dz, r) in [(0, 0, 0, 0.25), (0.2, 0.03, -0.03, 0.19), (-0.2, 0.02, -0.02, 0.2), (0.08, -0.06, 0.15, 0.18), (-0.09, -0.03, 0.13, 0.16), (0.03, -0.12, -0.05, 0.18)]:
        sphere((x + dx * esc, dy, z + dz * esc), (r * esc,) * 3, N, seg=40, name="nube")


def orejeras33():
    sc = setup()
    _nube(-0.38, 0.5)
    _nube(0.38, 0.5)
    cam(sc, (0, 0, 0.5), 1.6, height=0.6)
    return sc


def sandia33():
    """Sandía redonda con rayas onduladas y rabito (Toto la trae creyendo que es el reloj grande)."""
    sc = setup()
    sphere((0, 0, 0.6), (0.62, 0.6, 0.58), mat("sandia", (72, 178, 84), 0.3), seg=96, name="sandia")
    raya = mat("sandia2", (28, 112, 58), 0.32)
    for k in range(10):
        a = 2 * math.pi * k / 10 + 0.2
        for i in range(26):
            u = math.pi * (0.07 + 0.86 * i / 25)
            b = a + 0.09 * math.sin(i * 1.5 + k)
            r = 0.052 * math.sin(u) + 0.012
            sphere((0.60 * math.sin(u) * math.cos(b), 0.58 * math.sin(u) * math.sin(b), 0.6 + 0.56 * math.cos(u)), (r * 1.25,) * 3, raya, seg=18, name="raya")
    torus((0.07, 0, 1.2), 0.075, 0.03, mat("rabito", (116, 92, 48), 0.7), rot=(math.pi / 2, 0, 0), name="rabito")
    cam(sc, (0, 0, 0.62), 1.6, height=0.75)
    return sc


def hielo31():
    """Cubo de hielo grande con las puntas redondas, medio transparente, y dos cubitos al lado (el hielo de Copito)."""
    import bpy
    sc = setup()
    H = mat("hielo", (150, 226, 255), 0.12, emis=0.12)
    n = H.node_tree.nodes["Principled BSDF"].inputs
    n["Transmission Weight"].default_value, n["IOR"].default_value = 0.12, 1.2
    for (x, y, z, l, g) in [(0, 0, 0.44, 0.84, 0.25), (-0.62, -0.18, 0.17, 0.32, 0.7), (0.60, -0.22, 0.14, 0.27, -0.4)]:
        bpy.ops.mesh.primitive_cube_add(size=l, location=(x, y, z), rotation=(0, 0, g))
        o = bpy.context.object
        o.name = "hielo"
        o.data.materials.append(H)
        b = o.modifiers.new("b", "BEVEL")
        b.width, b.segments = l * 0.14, 8
        bpy.ops.object.shade_smooth()
    B = mat("brillo", (255, 255, 255), 0.3, emis=0.6)
    for (x, z, r) in [(-0.24, 0.66, 0.05), (-0.15, 0.72, 0.03), (0.22, 0.25, 0.03)]:
        sphere((x, -0.42, z), (r, 0.02, r * 1.5), B, seg=20, name="brillo")
    cam(sc, (0, 0, 0.45), 1.7, height=0.75)
    return sc


def charco31():
    """Charquito de agua derretida, visto desde un poco arriba, con brillos."""
    sc = setup()
    A = mat("agua", (96, 186, 246), 0.06)
    for (x, y, r) in [(0, 0, 0.55), (0.42, 0.08, 0.32), (-0.44, -0.05, 0.34), (0.12, -0.28, 0.34), (-0.12, 0.27, 0.32), (0.86, -0.14, 0.09), (-0.88, 0.12, 0.07)]:
        sphere((x, y, 0.02), (r, r * 0.8, 0.035), A, seg=48, name="agua")
    B = mat("brillo", (240, 250, 255), 0.2, emis=0.5)
    for (x, y, r) in [(-0.25, 0.1, 0.11), (0.3, 0.02, 0.06)]:
        sphere((x, y, 0.055), (r, r * 0.35, 0.008), B, seg=24, name="brillo")
    cam(sc, (0, 0, 0.03), 2.0, height=1.3)
    return sc


def galletas31():
    """Montaña de galletas con chispas: pirámide de filas (6-5-4-3-2-1) y otra detrás que llena los huecos."""
    import random
    import bpy
    sc = setup()
    random.seed(31)
    G = [mat("galleta1", (232, 176, 104), 0.8), mat("galleta2", (210, 146, 78), 0.8), mat("galleta3", (242, 196, 128), 0.8)]
    K = mat("chispa_c", (84, 48, 34), 0.45)
    for m in G:
        n = m.node_tree.nodes["Principled BSDF"].inputs
        n["Coat Weight"].default_value, n["Specular IOR Level"].default_value = 0.0, 0.15
    k = 0
    for capa, (y0, filas) in enumerate([(0.24, 6), (0.0, 6)]):
        for f in range(filas):
            n = filas - f - (1 - capa) * (f < filas - 1)
            for c in range(n):
                x = (c - (n - 1) / 2) * 0.33 + random.uniform(-0.02, 0.02)
                P = bpy.data.objects.new("galleta", None)
                sc.collection.objects.link(P)
                L = [sphere((0, 0, 0), (0.215, 0.215, 0.07), G[k % 3], seg=32, name="galleta")]
                k += 1
                pts = []
                while len(pts) < 6:
                    b, r = random.uniform(0, 6.28), random.uniform(0.02, 0.16)
                    q = (r * math.cos(b), r * math.sin(b))
                    if all(math.hypot(q[0] - w[0], q[1] - w[1]) > 0.09 for w in pts):
                        pts.append(q)
                        L.append(sphere((q[0], q[1], 0.07 * math.sqrt(1 - (r / 0.215) ** 2)), (0.032, 0.032, 0.022), K, seg=12, name="chispa_c"))
                for o in L:
                    o.parent = P
                P.location = (x, y0 + random.uniform(-0.03, 0.03), 0.2 + 0.235 * f)
                P.rotation_euler = (math.radians(74 + random.uniform(-9, 9)), 0, math.radians(random.uniform(-16, 16)))
    cam(sc, (0, 0, 0.8), 2.3, height=0.95)
    return sc


def carrito31(giro=0.0):
    """Carrito rojo de madera visto de costado, con soga adelante (izquierda): Rosaura tira y los amigos van sentados adentro.
    Se dibuja DELANTE de ellos: solo se ve la pared de este lado, así parecen metidos en el cajón."""
    import bpy
    sc = setup()
    R_, V, A_, S_ = mat("rojo", (226, 58, 62), 0.35), mat("borde", (255, 206, 72), 0.35), mat("rueda", (52, 116, 214), 0.4), mat("soga", (222, 184, 122), 0.8)

    def caja(x, y, z, w, d, h, m, b=0.04):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z))
        o = bpy.context.object
        o.scale = (w, d, h)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        o.data.materials.append(m)
        k = o.modifiers.new("b", "BEVEL")
        k.width, k.segments = b, 6
        bpy.ops.object.shade_smooth()
        o.name = "carro"
        return o
    for i in range(3):
        caja(0, 0, 0.38 + 0.165 * i, 2.1, 0.08, 0.155, R_)
    caja(0, -0.02, 0.87, 2.24, 0.14, 0.09, V)
    for x in (-1.02, 1.02):
        caja(x, -0.03, 0.55, 0.12, 0.14, 0.62, V)
    for x in (-0.66, 0.66):
        cyl((x, -0.14, 0.27), 0.27, 0.12, A_, rot=(math.pi / 2, 0, 0), name="rueda")
        torus((x, -0.2, 0.27), 0.225, 0.045, mat("goma", (40, 44, 62), 0.6), rot=(math.pi / 2, 0, 0), name="goma")
        sphere((x, -0.21, 0.27), (0.085, 0.05, 0.085), V, seg=32, name="eje")
        for k in range(6):  # seis rayos: se ve girar (carrito31_r0..r9 = una sexta parte de vuelta)
            a = math.radians(60 * k - giro)
            cyl((x + 0.125 * math.sin(a), -0.205, 0.27 + 0.125 * math.cos(a)), 0.024, 0.18, V, rot=(0, a, 0), name="rayo")
    for (x, z, r) in [(-0.36, 0.56, 0.1), (0.36, 0.56, 0.1)]:   # dos lunares amarillos: chiquito y alegre
        sphere((x, -0.045, z), (r, 0.02, r), V, seg=32, name="lunar")
    P0, P1 = (-1.06, 0.44), (-1.86, 0.92)
    for k in range(46):  # la soga, con su panza
        u = k / 45
        sphere((P0[0] + (P1[0] - P0[0]) * u, -0.02, P0[1] + (P1[1] - P0[1]) * u - 0.10 * math.sin(math.pi * u)), (0.036 + 0.006 * (k % 2),) * 3, S_, seg=14, name="soga")
    torus((-1.88, -0.02, 0.95), 0.11, 0.036, S_, rot=(math.pi / 2, 0, 0.5), name="nudo")
    cam(sc, (-0.35, 0, 0.55), 3.5, height=0.6)
    return sc


def _carro_r(k):
    return lambda: carrito31(6.0 * k)


OBJS = dict(**{f"carrito31_r{k}": _carro_r(k) for k in range(10)}, puerta33=puerta33, orejeras33=orejeras33, sandia33=sandia33, hielo31=hielo31, charco31=charco31, galletas31=galletas31, carrito31=carrito31)

if __name__ == "__main__":
    for name, fn in OBJS.items():
        if M.ONLY and name not in M.ONLY:
            continue
        p = os.path.join(M.OUT, name + ".png")
        if os.path.exists(p):
            continue
        sc = fn()
        fit(sc, 0.02)
        M.render(sc, p)
        print("OK", name, flush=True)

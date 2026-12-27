"""Objetos de los shorts planificados (tanda 3): siete34 (número 7 dorado con cara, despierto), siete34_z (dormido), zapato34 (zapato
gigante de Toto), zapatito34 (el chiquito) nube34 (nube del jardín, sin cara), paraguas34, hoja34, hoja34_d (doblada), sombrero34 y sol34. Uso: python3 objetos34.py CARPETA [objeto ...]"""
import math
import os

import bpy

import modelos as M
from modelos import cyl, mat, sphere, torus
from objetos import cam, setup
from objetos4 import fit, link  # noqa: F401

ORO, ROJO, ROJ2, BLA = (255, 196, 58), (232, 66, 62), (190, 40, 46), (255, 250, 240)


def _tubo(pts, r, m, name):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.use_fill_caps = "3D", r, 10, True
    s = cu.splines.new("POLY")
    s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts):
        p.co = (*q, 1)
    o = bpy.data.objects.new(name, cu)
    bpy.context.scene.collection.objects.link(o)
    cu.materials.append(m)
    return o


def _siete(dormido):
    sc = setup()
    m = mat("oro7", ORO, 0.28, metal=0.25)
    a, b, c = (-0.52, 0, 1.66), (0.52, 0, 1.66), (-0.16, 0, 0.2)
    _tubo([a, b], 0.24, m, "siete")
    _tubo([b, c], 0.24, m, "siete2")
    for p in (a, b, c):
        sphere(p, (0.24,) * 3, m, name="punta")
    for x in (-0.17, 0.2):
        if dormido:
            _tubo([(x + 0.085 * math.cos(t), -0.245, 1.69 + 0.05 * math.sin(t)) for t in [math.pi + k * math.pi / 10 for k in range(11)]], 0.018, mat("ojo", (50, 35, 60), 0.4), "parpado")
        else:
            sphere((x, -0.235, 1.7), (0.09, 0.05, 0.11), mat("ojo", (50, 35, 60), 0.2), name="ojo")
            sphere((x + 0.028, -0.28, 1.745), (0.03,) * 3, mat("brillo", (255, 255, 255), 0.2, emis=0.6), name="brillo")
    bo = [(0.015 + 0.09 * math.cos(t), -0.235, 1.57 + 0.055 * math.sin(t)) for t in [math.pi + k * math.pi / 10 for k in range(11)]]
    if dormido:
        sphere((0.015, -0.24, 1.56), (0.035, 0.02, 0.04), mat("ojo", (50, 35, 60), 0.4), name="boca")
    else:
        _tubo(bo, 0.016, mat("ojo", (50, 35, 60), 0.4), "boca")
    cam(sc, (0, 0, 0.95), 2.3, height=0.7)
    return sc


def _zapato():
    sc = setup()
    r, r2, w = mat("cuero", ROJO, 0.35), mat("cuero2", ROJ2, 0.45), mat("suela", BLA, 0.6)
    s = sphere((0.02, 0, 0.12), (1.06, 0.44, 0.13), w, name="suela")
    s.name = "suela"
    sphere((0.52, 0, 0.36), (0.54, 0.41, 0.34), r, name="punta")
    sphere((-0.5, 0, 0.42), (0.5, 0.39, 0.42), r, name="talon")
    sphere((0.0, 0, 0.44), (0.62, 0.37, 0.34), r, name="empeine")
    cyl((-0.48, 0, 0.72), 0.34, 0.36, r, name="cuello")
    torus((-0.48, 0, 0.9), 0.33, 0.065, w, name="borde")
    cyl((-0.48, 0, 0.905), 0.31, 0.02, mat("adentro", (110, 30, 36), 0.8), name="adentro")
    sphere((0.8, -0.05, 0.34), (0.3, 0.34, 0.25), w, name="puntera")
    for k in range(3):
        x, z = 0.0 + 0.17 * k, 0.8 - 0.075 * k
        _tubo([(x, -0.24, z - 0.1), (x + 0.03, -0.1, z), (x + 0.03, 0.1, z), (x, 0.24, z - 0.1)], 0.035, w, "cordon")
    for sg in (-1, 1):
        torus((0.02 + sg * 0.12, -0.2, 0.84), 0.1, 0.03, w, rot=(math.pi / 2.4, 0, sg * 0.4), name="mono")
    sphere((-0.55, -0.38, 0.45), (0.13, 0.03, 0.13), r2, name="parche")
    cam(sc, (0, 0, 0.5), 2.5, height=1.1)
    return sc


def nube34():
    sc = setup()
    n = mat("nube", (244, 250, 255), 0.8, sss=0.1)
    for (x, y, z, r) in [(0, 0, 0.62, 0.52), (0.5, 0.05, 0.5, 0.4), (-0.5, 0.04, 0.5, 0.42), (0.24, -0.1, 0.86, 0.36), (-0.22, -0.06, 0.88, 0.34), (0.1, -0.22, 0.42, 0.36), (-0.24, -0.2, 0.4, 0.33), (0.85, 0.06, 0.42, 0.24), (-0.86, 0.06, 0.42, 0.25)]:
        sphere((x, y, z), (r,) * 3, n, name="nube")
    cam(sc, (0, 0, 0.62), 2.4, height=0.9)
    return sc


def paraguas34():
    """Paraguas de gajos de colores; el palo va a un costado para no cruzar la cara de quien está debajo."""
    sc = setup()
    cols = [(255, 92, 92), (255, 205, 60), (90, 200, 120), (80, 170, 255)]
    me = [mat(f"gajo{i}", c, 0.45) for i, c in enumerate(cols)]
    n, R, al = 8, 1.0, 0.62
    for g in range(n):
        vs, fs, K, J = [], [], 14, 10
        for i in range(K + 1):
            f = i / K
            for j in range(J + 1):
                t = 2 * math.pi * (g + j / J) / n
                onda = 1 - 0.09 * math.sin(math.pi * j / J) * f ** 3
                r = R * math.sin(f * math.pi / 2) * onda
                vs.append((r * math.cos(t), r * math.sin(t), 1.2 + al * math.cos(f * math.pi / 2)))
        for i in range(K):
            for j in range(J):
                a = i * (J + 1) + j
                fs.append((a, a + 1, a + J + 2, a + J + 1))
        ms = bpy.data.meshes.new("gajo")
        ms.from_pydata(vs, [], fs)
        o = bpy.data.objects.new("gajo", ms)
        bpy.context.scene.collection.objects.link(o)
        ms.materials.append(me[g % 4])
        for q in ms.polygons:
            q.use_smooth = True
        o.modifiers.new("s", "SOLIDIFY").thickness = 0.03
    sphere((0, 0, 1.86), (0.06, 0.06, 0.1), mat("punta", ORO, 0.3), name="punta")
    m = mat("palo", (150, 92, 52), 0.5)
    pts = [(0.8, 0, 1.5), (0.8, 0, 0.12)] + [(0.92 - 0.12 * math.cos(t), 0, 0.12 - 0.12 * math.sin(t)) for t in [k * math.pi / 10 for k in range(1, 11)]]
    _tubo(pts, 0.04, m, "palo")
    cam(sc, (0, 0, 0.95), 2.4, height=0.5)
    return sc


def _hoja(doblada):
    sc = setup()
    v, v2 = mat("hoja", (92, 200, 88), 0.5), mat("vena", (58, 150, 66), 0.6)
    vs, fs, K, J = [], [], 30, 12
    def pto(f, s):
        x = -1.1 + 2.2 * f
        w = 0.62 * math.sin(math.pi * min(1, f * 0.96 + 0.02)) ** 0.7
        z = 0.75 + 0.22 * math.sin(math.pi * f) - 0.12 * s * s
        if doblada:
            z -= 1.0 * max(0, abs(f - 0.5) - 0.12) ** 1.1 * 1.9
            x *= 0.8
        return (x, s * w * 0.75, z + s * w * 0.65)      # inclinada: se ve la cara de arriba
    for i in range(K + 1):
        for j in range(J + 1):
            vs.append(pto(i / K, 2 * j / J - 1))
    for i in range(K):
        for j in range(J):
            a = i * (J + 1) + j
            fs.append((a, a + 1, a + J + 2, a + J + 1))
    ms = bpy.data.meshes.new("hoja")
    ms.from_pydata(vs, [], fs)
    o = bpy.data.objects.new("hoja", ms)
    bpy.context.scene.collection.objects.link(o)
    ms.materials.append(v)
    for q in ms.polygons:
        q.use_smooth = True
    o.modifiers.new("s", "SOLIDIFY").thickness = 0.05
    _tubo([(a, b - 0.045, c + 0.055) for a, b, c in (pto(k / 20, 0) for k in range(1, 20))], 0.035, v2, "vena")
    for k in range(3, 18, 3):
        for sg in (-1, 1):
            _tubo([(a, b - 0.045, c + 0.055) for a, b, c in (pto(k / 20 + 0.1 * u, sg * 0.85 * u) for u in (0, 0.33, 0.66, 1))], 0.024, v2, "vena")
    cam(sc, (0, 0, 0.7), 2.5, height=1.5)
    return sc


def sombrero34():
    sc = setup()
    p, c = mat("paja", (245, 208, 120), 0.8), mat("cinta", (232, 66, 62), 0.5)
    sphere((0, 0, 0.42), (1.0, 1.0, 0.07), p, name="ala")
    torus((0, 0, 0.42), 0.97, 0.05, p, name="borde")
    o = sphere((0, 0, 0.56), (0.52, 0.52, 0.48), p, name="copa")
    bpy.context.view_layer.update()
    mw, inv = o.matrix_world.copy(), o.matrix_world.inverted()
    for v in o.data.vertices:            # la copa no asoma por debajo del ala
        q = mw @ v.co
        if q.z < 0.42:
            q.z = 0.42
            v.co = inv @ q
    torus((0, 0, 0.55), 0.5, 0.06, c, name="cinta")
    cam(sc, (0, 0, 0.6), 2.5, height=0.9)
    return sc


def sol34():
    sc = setup()
    a, b = mat("sol", (255, 214, 64), 0.35, emis=0.25), mat("rayo", (255, 160, 40), 0.45, emis=0.15)
    sphere((0, 0, 0.9), (0.55, 0.4, 0.55), a, name="sol")
    for k in range(12):
        t = 2 * math.pi * k / 12
        sphere((0.78 * math.cos(t), 0.05, 0.9 + 0.78 * math.sin(t)), (0.1, 0.08, 0.1) if k % 2 else (0.13, 0.1, 0.13), b, name="rayo")
    cam(sc, (0, 0, 0.9), 2.2, height=0.4)
    return sc



def helado34(n=0):
    """Helado que se derrite (gotas que chorrean por el cono) y se come: n = mordidas (0 entero, 1 sin la punta, 2 casi nada)."""
    sc = setup()
    ro, cr = mat("fresa34", (255, 150, 185), 0.28), mat("crema34", (255, 244, 212), 0.28)
    M.cone((0, 0, 0.45), 0.02, 0.32, 0.9, mat("cono34", (225, 170, 95), 0.8))
    for a in range(3):  # rejilla del cono
        torus((0, 0, 0.42 + 0.18 * a), 0.155 + 0.064 * a, 0.012, mat("cono34b", (190, 130, 65), 0.8))
    if n < 2:
        sphere((0, 0, 1.0), (0.38, 0.38, 0.33), ro, seg=48)
    else:  # queda un poquito, con el hueco del mordisco
        sphere((0, 0, 0.9), (0.33, 0.33, 0.14), ro, seg=48)
    for x, z, h in ((-0.26, 0.76, 0.17), (-0.05, 0.7, 0.24), (0.17, 0.75, 0.16), (0.29, 0.83, 0.1)):  # chorros
        y = -math.sqrt(max(0.0, 0.33 ** 2 - x * x))
        sphere((x, y * 0.92, z), (0.055, 0.05, h), ro, seg=24)
        sphere((x, y * 0.92 - 0.01, z - h * 0.8), (0.066, 0.06, 0.07), ro, seg=24)
    if n == 0:
        sphere((0, 0, 1.45), (0.32, 0.32, 0.29), cr, seg=48)
        for x, z in ((-0.2, 1.24), (0.1, 1.18), (0.25, 1.28)):
            sphere((x, -0.25, z), (0.05, 0.05, 0.12), cr, seg=24)
        sphere((0, -0.05, 1.8), (0.1, 0.1, 0.1), mat("cereza34", (220, 30, 45), 0.2), seg=24)
    if n == 1:  # la bocha de arriba mordida: queda la mitad, con las marcas del mordisco
        sphere((-0.1, 0.02, 1.33), (0.27, 0.28, 0.2), cr, seg=48)
        for x, z in ((0.02, 1.47), (0.14, 1.4), (0.2, 1.3)):
            sphere((x, -0.12, z), (0.09, 0.09, 0.07), mat("crema34b", (240, 222, 180), 0.5), seg=24)
    cam(sc, (0, 0, 0.95), 2.2, height=1.0)
    return sc


def mancha34():
    """Mancha de helado alrededor de la boca (se pega a la cara con ON; el centro queda libre)."""
    sc = setup()
    ro, cr = mat("fresa34", (255, 150, 185), 0.25), mat("crema34", (255, 244, 212), 0.25)
    for k in range(13):
        t = math.radians(150 + k * 20)
        r = 0.62 + 0.05 * math.sin(k * 2.3)
        q = 0.1 + 0.045 * math.sin(k * 1.7 + 1)
        sphere((r * math.cos(t), 0, 0.9 + 0.62 * r * math.sin(t)), (q * 1.25, 0.05, q), ro if k % 3 else cr, seg=24)
    sphere((0.42, 0, 0.36), (0.07, 0.05, 0.13), ro, seg=24)
    cam(sc, (0, 0, 0.75), 1.9, height=0.4)
    return sc


def brazo34():
    """Bracito verde de Bombolín doblado hacia arriba con la mano en la oreja (lado izquierdo de la pantalla)."""
    sc = setup()
    v = mat("brazo34", (70, 215, 150), 0.5, sss=0.05)
    for k in range(61):  # del hombro (abajo) al codo (afuera) y a la mano (arriba, hacia adentro)
        u = k / 60
        sphere((0.1 - 0.42 * math.sin(math.pi * min(1.0, u * 0.95)) + 0.16 * u, 0, 0.2 + 0.85 * u), (0.17, 0.15, 0.17), v, seg=32)
    sphere((0.2, -0.12, 1.12), (0.25, 0.2, 0.24), v, seg=48)
    cam(sc, (0, 0, 0.7), 1.8, height=0.6)
    return sc


def vaso34():
    """Vaso celeste con agua para enjuagarse los dientes (con una estrellita)."""
    sc = setup()
    v = mat("vaso34", (60, 160, 250), 0.25)
    cyl((0, 0, 0.55), 0.4, 1.1, v)
    torus((0, 0, 0.04), 0.37, 0.05, v)
    torus((0, 0, 1.1), 0.43, 0.04, mat("vaso34b", (225, 245, 255), 0.25))
    sphere((0, 0, 1.08), (0.4, 0.4, 0.05), mat("agua34", (170, 230, 255), 0.08), seg=48)
    for k, (x, z) in enumerate(((-0.16, 0.7), (0.14, 0.85), (0.1, 0.45), (-0.14, 0.32))):
        sphere((x, -0.37, z), (0.07, 0.05, 0.07), mat("lunar34", (255, 255, 255), 0.4), seg=24)
    cam(sc, (0, 0, 0.6), 1.7, height=1.1)
    return sc

OBJS = dict(siete34=lambda: _siete(False), siete34_z=lambda: _siete(True), zapato34=_zapato, zapatito34=_zapato, nube34=nube34, paraguas34=paraguas34, hoja34=lambda: _hoja(False), hoja34_d=lambda: _hoja(True), sombrero34=sombrero34, sol34=sol34,
            helado34=helado34, helado34_1=lambda: helado34(1), helado34_2=lambda: helado34(2), mancha34=mancha34, brazo34=brazo34, vaso34=vaso34)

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

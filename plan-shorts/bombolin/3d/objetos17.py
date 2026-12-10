"""Objetos 3D del día 17 («¡Toto rompió el jarrón!»): el jarrón grande de piso de Abu (morado con lunares
amarillos y girasoles), el jarrón roto en el piso, un pedacito suelto, las etapas del arreglo (mitad pegada, con un
agujero y arreglado con rayitas doradas), el pegamento y el ramo de girasoles. Todas las etapas comparten el mismo
perfil y la misma base para que, al cambiar de una a otra en la escena, el jarrón «se arme» en el mismo lugar.
Uso: python3 objetos17.py CARPETA_SALIDA [objeto ...]   (no pisa archivos que ya existan)
"""
import math
import os
import random

import bpy
import bmesh

from objetos import box, cam, setup
from objetos4 import fit, R
from modelos import mat, sphere, cyl, cone
import modelos as M

MORADO = (140, 70, 200)
MORADO2 = (105, 45, 160)
AMARILLO = (255, 210, 50)
ORO = (245, 190, 40)

# perfil del jarrón (radio, altura): base, panza redonda, cuello angosto y boca abierta
PERFIL = [(0.0, 0.0), (0.30, 0.0), (0.36, 0.06), (0.50, 0.30), (0.56, 0.55), (0.53, 0.82), (0.42, 1.05),
          (0.26, 1.25), (0.22, 1.40), (0.26, 1.52), (0.34, 1.60), (0.31, 1.63)]
ALTO = 1.63


def radio(z):
    for (r0, z0), (r1, z1) in zip(PERFIL, PERFIL[1:]):
        if z0 <= z <= z1 and z1 > z0:
            t = (z - z0) / (z1 - z0)
            t = t * t * (3 - 2 * t)
            return r0 + (r1 - r0) * t
    return PERFIL[-1][0]


def _torno(m, a0=0.0, a1=2 * math.pi, z0=0.0, z1=ALTO, n=64, nz=48, grosor=0.035, name="jarron", jag=0.0, seed=1,
           rim=None, escala=1.0):
    """Superficie de revolución del perfil entre los ángulos a0..a1 y las alturas z0..z1 (con grosor).
    jag > 0 hace dientes en el borde de arriba (y en el de abajo si no es la base): borde roto.
    rim = material del canto (la cerámica clara que se ve donde se rompió)."""
    rnd = random.Random(seed)
    me = bpy.data.meshes.new(name)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    bm = bmesh.new()
    full = abs(a1 - a0 - 2 * math.pi) < 1e-6
    na = n if full else max(4, int(n * (a1 - a0) / (2 * math.pi)) + 1)
    rows = []
    for j in range(nz + 1):
        z = z0 + (z1 - z0) * j / nz
        r = radio(z) * escala
        row = []
        for i in range(na):
            a = a0 + (a1 - a0) * i / (na if full else na - 1)
            zz = z
            if jag and (j == nz or (j == 0 and z0 > 0)):
                d = jag * (rnd.uniform(0.7, 1.0) if i % 2 else rnd.uniform(-1.0, -0.6))
                zz += d * (1 if j == 0 else -1)
            row.append(bm.verts.new((r * math.cos(a), r * math.sin(a), zz)))
        rows.append(row)
    for j in range(nz):
        for i in range(na if full else na - 1):
            i2 = (i + 1) % na
            bm.faces.new((rows[j][i], rows[j][i2], rows[j + 1][i2], rows[j + 1][i]))
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    me.materials.append(m)
    for p in me.polygons:
        p.use_smooth = True
    sol = ob.modifiers.new("grosor", "SOLIDIFY")
    sol.thickness = grosor
    sol.offset = 1.0
    if rim is not None:
        me.materials.append(rim)
        sol.material_offset_rim = 1
    return ob


def _canto():
    """la cerámica de adentro, clara: se ve en los bordes rotos"""
    return mat("canto17", (240, 225, 250), 0.6)


def _contorno(rnd, esquinas, dientes=3, amp=0.035):
    """contorno de pedazo roto: cada lado entre esquinas se parte en dientes irregulares (alto y largo al azar)"""
    pts = []
    for k, p in enumerate(esquinas):
        q = esquinas[(k + 1) % len(esquinas)]
        dx, dy = q[0] - p[0], q[1] - p[1]
        L = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / L, dx / L
        n = dientes * 2
        for t in range(n):
            f = 0.0 if t == 0 else (t + rnd.uniform(-0.35, 0.35)) / n
            o = 0.0 if t == 0 else amp * rnd.uniform(0.25, 1.0) * (1 if t % 2 else -1)
            pts.append((p[0] + dx * f + nx * o, p[1] + dy * f + ny * o))
    return pts


def _prisma(poly, ac, zc, r0=0.15, r1=0.9, name="cortador"):
    """prisma con la forma de poly (x a lo ancho, y en altura) que atraviesa la pared del jarrón en el ángulo ac"""
    tx, ty = -math.sin(ac), math.cos(ac)
    ux, uy = math.cos(ac), math.sin(ac)
    me = bpy.data.meshes.new(name)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    bm = bmesh.new()
    lo = [bm.verts.new((ux * r0 + tx * x, uy * r0 + ty * x, zc + y)) for x, y in poly]
    hi = [bm.verts.new((ux * r1 + tx * x, uy * r1 + ty * x, zc + y)) for x, y in poly]
    bm.faces.new(lo)
    bm.faces.new(hi[::-1])
    for k in range(len(poly)):
        k2 = (k + 1) % len(poly)
        bm.faces.new((lo[k], lo[k2], hi[k2], hi[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(_canto())
    ob.hide_render = True
    return ob


def _cortar(ob, cutter, op):
    """aplica un booleano (DIFFERENCE o INTERSECT) y deja una malla común; las caras cortadas quedan color canto"""
    md = ob.modifiers.new("corte", "BOOLEAN")
    md.operation = op
    md.object = cutter
    md.solver = "EXACT"
    md.material_mode = "TRANSFER"
    dg = bpy.context.evaluated_depsgraph_get()
    dg.update()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    ob.modifiers.clear()
    ob.data = me
    bpy.data.objects.remove(cutter)
    return ob


def _boca_oscura(z=ALTO - 0.03):
    """el interior oscuro de la boca del jarrón (para que no se vea hueco)"""
    cyl((0, 0, z), radio(z) * 0.9, 0.02, mat("interior17", (60, 30, 80), 0.8), name="boca")


def _lunares(a0=0.0, a1=2 * math.pi, z0=0.12, z1=1.15, falta=None):
    """lunares amarillos pegados a la panza (planos, siguiendo la superficie)"""
    Y = mat("lunar17", AMARILLO, 0.4)
    k = 0
    for fila, z in enumerate((0.22, 0.48, 0.74, 0.98)):
        if not (z0 <= z <= z1):
            continue
        for i in range(9):
            a = (i + 0.5 * (fila % 2)) / 9 * 2 * math.pi
            if not (a0 <= a <= a1):
                continue
            if falta and falta(a, z):
                continue
            r = radio(z) + 0.03
            s = sphere((r * math.cos(a), r * math.sin(a), z), (0.075, 0.075, 0.018), Y, seg=24, name="lunar")
            s.rotation_euler = (0, R(90), a)
            k += 1


def _girasol(x, y, z, s=1.0, rot=(0, 0, 0)):
    """un girasol: pétalos amarillos, centro marrón y tallo verde que baja"""
    P = mat("petalo17", (255, 200, 40), 0.45)
    P2 = mat("petalo17b", (250, 160, 30), 0.45)
    C = mat("centro17", (120, 70, 30), 0.7)
    parts = []
    for ring, (nn, L, m, dy) in enumerate([(14, 0.26, P2, 0.01), (12, 0.21, P, -0.01)]):
        for k in range(nn):
            a = (k + 0.5 * ring) / nn * 2 * math.pi
            p = sphere((math.cos(a) * L * 0.62, dy, math.sin(a) * L * 0.62), (L * 0.5, 0.025, 0.06 * s / s), m,
                       seg=24, name="pet")
            p.rotation_euler = (0, -a, 0)
            parts.append(p)
    parts.append(sphere((0, -0.03, 0), (0.12, 0.05, 0.12), C, name="centro"))
    root = bpy.data.objects.new("girasol", None)
    bpy.context.scene.collection.objects.link(root)
    for p in parts:
        p.parent = root
    root.location = (x, y, z)
    root.rotation_euler = rot
    root.scale = (s, s, s)
    return root


def _ramo(z0=1.45, alto=0.85):
    """tres girasoles con tallos y hojas que salen de la boca del jarrón"""
    V = mat("tallo17", (70, 170, 70), 0.5)
    H = mat("hoja17", (80, 190, 80), 0.5)
    for (x, h, ang, s) in ((-0.28, 0.75, -18, 0.9), (0.02, 1.0, 0, 1.1), (0.30, 0.7, 20, 0.85)):
        top = (x * 1.6, -0.05, z0 + h * alto)
        cyl(((x * 0.8), -0.02, z0 + h * alto / 2), 0.028, h * alto + 0.1, V, rot=(0, R(ang), 0), name="tallo")
        _girasol(top[0], top[1] - 0.05, top[2], s, rot=(0, 0, 0))
    for sx in (-1, 1):
        sphere((sx * 0.22, -0.05, z0 + 0.2), (0.17, 0.03, 0.07), H, name="hoja").rotation_euler = (0, R(sx * 35), 0)


def _jarron_base(m=None):
    m = m or mat("jarron17", MORADO, 0.3)
    _torno(m)
    _boca_oscura()


# el agujero (el último pedacito que falta): de frente a la cámara, con contorno roto
HUECO_A = -math.pi / 2 + 0.28
HUECO_Z = 0.66


def _hueco_poly():
    rnd = random.Random(5)
    esq = [(-0.22, -0.12), (-0.03, -0.22), (0.19, -0.15), (0.23, 0.07), (0.05, 0.21), (-0.18, 0.15)]
    return _contorno(rnd, esq, dientes=2, amp=0.04)


def _en_hueco(a, z, margen=0.06):
    """¿el punto (ángulo, altura) de la panza cae en el agujero (con margen)?"""
    da = (a - HUECO_A + math.pi) % (2 * math.pi) - math.pi
    x, y = da * radio(HUECO_Z), z - HUECO_Z
    return abs(x) < 0.23 + margen and abs(y) < 0.22 + margen


def _sobre_panza(pts, m, grosor=0.02, cerrar=False):
    """una línea dorada pegada a la panza que pasa por los puntos (ángulo, altura)"""
    from mathutils import Vector
    P = []
    for a, z in pts:
        r = radio(z) + 0.045
        P.append(Vector((r * math.cos(a), r * math.sin(a), z)))
    if cerrar:
        P.append(P[0])
    for p, q in zip(P, P[1:]):
        d = q - p
        o = cyl(tuple((p + q) / 2), grosor, d.length + grosor, m, name="costura")
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d.normalized())
    for p in P:
        sphere(tuple(p), (grosor, grosor, grosor), m, seg=12, name="nudo")


def _grieta(a0, z0, a1, z1, m, seed, pasos=9, amp=0.035):
    """grieta pegada con oro: una línea quebrada e irregular (no un zigzag parejo) entre dos puntos"""
    rnd = random.Random(seed)
    pts = []
    for k in range(pasos + 1):
        f = k / pasos
        a = a0 + (a1 - a0) * f
        z = z0 + (z1 - z0) * f
        if 0 < k < pasos:
            z += rnd.uniform(-amp, amp)
            a += rnd.uniform(-0.04, 0.04)
        pts.append((a, z))
    _sobre_panza(pts, m)


def _oro():
    return mat("oro17", ORO, 0.25, metal=0.8, emis=0.08)


GRIETA_ABAJO = (-2.25, 0.30, -0.75, 0.46, 31)   # donde se pegó la mitad de abajo
GRIETA_ARRIBA = (-2.0, 0.98, -0.95, 0.86, 32)   # donde se pegaron los pedazos de arriba


def _cam_jarron(sc, flores=True):
    if flores:
        cam(sc, (0, 0, 1.25), 2.7, height=1.25)
    else:
        cam(sc, (0, 0, 0.85), 1.9, height=0.85)


def _marco_fantasma():
    """el jarrón entero y sus girasoles, invisibles: solo para que fit() encuadre todas las etapas igual que el
    jarrón entero (así se «arman» en el mismo lugar)"""
    antes = set(bpy.data.objects)
    _torno(mat("jarron17", MORADO, 0.3))
    _lunares()
    _ramo()
    for o in set(bpy.data.objects) - antes:
        o.hide_render = True


def vase_full():
    """el jarrón entero de Abu con sus girasoles"""
    sc = setup()
    _jarron_base()
    _lunares()
    _ramo()
    _cam_jarron(sc)
    return sc


def vase_fixed():
    """el jarrón arreglado: los mismos girasoles y rayitas doradas donde se pegaron los pedazos"""
    sc = setup()
    _jarron_base()
    _lunares()
    G = _oro()
    _grieta(*GRIETA_ABAJO[:4], G, GRIETA_ABAJO[4])
    _grieta(*GRIETA_ARRIBA[:4], G, GRIETA_ARRIBA[4])
    # el contorno del último pedacito, pegado
    rz = radio(HUECO_Z)
    _sobre_panza([(HUECO_A + x / rz, HUECO_Z + y) for x, y in _hueco_poly()], G, cerrar=True)
    _ramo()
    _cam_jarron(sc)
    return sc


def vase_half():
    """la mitad de abajo pegada (dos pedazos, con una rayita dorada); el borde de arriba, roto"""
    sc = setup()
    m = mat("jarron17", MORADO, 0.3)
    _torno(m, z1=0.78, jag=0.05, seed=3, rim=_canto())
    _torno(mat("interior17", (60, 30, 80), 0.8), z0=0.05, z1=0.74, escala=0.9, grosor=0.01, name="adentro")
    _lunares(z1=0.73)
    _grieta(*GRIETA_ABAJO[:4], _oro(), GRIETA_ABAJO[4])
    # mismo encuadre que el jarrón entero (para que no salte de tamaño)
    _marco_fantasma()
    _cam_jarron(sc)
    return sc


def vase_hole():
    """el jarrón casi armado: le falta un pedacito adelante (se ve el agujero oscuro, con borde roto)"""
    sc = setup()
    m = mat("jarron17", MORADO, 0.3)
    ob = _torno(m, rim=_canto())
    _cortar(ob, _prisma(_hueco_poly(), HUECO_A, HUECO_Z), "DIFFERENCE")
    # adentro oscuro (lo que se ve por el agujero)
    _torno(mat("interior17", (45, 20, 60), 0.9), z0=0.1, z1=1.3, escala=0.88, grosor=0.01, name="adentro")
    _boca_oscura()
    _lunares(falta=_en_hueco)
    G = _oro()
    _grieta(*GRIETA_ABAJO[:4], G, GRIETA_ABAJO[4])
    _grieta(*GRIETA_ARRIBA[:4], G, GRIETA_ARRIBA[4])
    _ramo()
    _cam_jarron(sc)
    return sc


# forma de cada pedazo (esquinas en el plano de la panza: x a lo ancho, y en altura)
FORMAS = [
    [(-0.26, -0.18), (0.05, -0.24), (0.27, -0.10), (0.20, 0.17), (-0.08, 0.22), (-0.24, 0.05)],
    [(-0.24, -0.20), (0.24, -0.16), (0.10, 0.22), (-0.16, 0.16)],
    [(-0.22, -0.12), (0.00, -0.22), (0.25, -0.04), (0.06, 0.20), (-0.18, 0.14)],
    [(-0.27, -0.06), (0.04, -0.21), (0.24, 0.00), (0.02, 0.21)],
    [(-0.20, -0.18), (0.22, -0.20), (0.24, 0.10), (-0.02, 0.22), (-0.22, 0.08)],
]


def _shard(x, y, rotz, ac, zc, m, seed, forma=0, lun=True, tilt=0.0, escala=1.0):
    """un pedazo curvo: la pared del jarrón recortada con un contorno roto en todos los lados"""
    rnd = random.Random(seed)
    poly = _contorno(rnd, [(px * escala, py * escala) for px, py in FORMAS[forma % len(FORMAS)]], dientes=2,
                     amp=0.03 * escala)
    ob = _torno(m, z0=max(0.02, zc - 0.4), z1=min(ALTO - 0.02, zc + 0.4), n=96, nz=40, grosor=0.05,
                name="pedazo")
    _cortar(ob, _prisma(poly, ac, zc), "INTERSECT")
    rc = radio(zc)
    piv = bpy.data.objects.new("piv", None)
    bpy.context.scene.collection.objects.link(piv)
    piv.location = (rc * math.cos(ac), rc * math.sin(ac), zc)
    ob.parent = piv
    ob.location = (-piv.location[0], -piv.location[1], -piv.location[2])
    if lun:
        Y = mat("lunar17", AMARILLO, 0.4)
        r = rc + 0.055
        s = sphere((r * math.cos(ac) - piv.location[0], r * math.sin(ac) - piv.location[1], 0.0),
                   (0.075, 0.075, 0.018), Y, seg=24, name="lunar")
        s.rotation_euler = (0, R(90), ac)
        s.parent = piv
    # la cara de afuera mira a -y (hacia la cámara); después se inclina
    piv.rotation_euler = (R(tilt), 0, -math.pi / 2 - ac + rotz)
    piv.location = (x, y, 0.06)
    return piv


def vase_broken():
    """el jarrón roto en el piso: la base, pedazos grandes alrededor y los girasoles caídos (visto desde arriba)"""
    sc = setup()
    m = mat("jarron17", MORADO, 0.3)
    _torno(m, z1=0.42, jag=0.07, seed=7, rim=_canto())  # la base que quedó parada
    _torno(mat("interior17", (45, 20, 60), 0.9), z0=0.03, z1=0.38, escala=0.9, grosor=0.01, name="adentro")
    _lunares(z1=0.3)
    specs = [(-0.80, -0.30, R(15), 0.0, 0.62, 41, 0), (0.80, -0.35, R(-20), 1.6, 0.70, 42, 1),
             (-0.30, -0.85, R(-10), 3.1, 0.95, 43, 2), (0.45, -0.85, R(-5), 4.4, 0.72, 44, 3),
             (-1.05, 0.30, R(40), 5.4, 0.75, 45, 4)]
    for (x, y, rz, ac, zc, sd, f) in specs:
        _shard(x, y, rz, ac, zc, m, sd, forma=f, tilt=-62, escala=1.15)
    # girasoles caídos en el piso, cerca de la base
    V = mat("tallo17", (70, 170, 70), 0.5)
    for (x, y, ang, s) in ((0.25, 0.55, 20, 0.95), (0.95, 0.35, -40, 0.85)):
        cyl((x, y + 0.2, 0.05), 0.028, 0.7, V, rot=(R(90), 0, R(ang)), name="tallo")
        _girasol(x - 0.3 * math.sin(R(ang)), y - 0.15, 0.13, s, rot=(R(-60), 0, 0))
    cam(sc, (0, -0.2, 0.2), 2.6, height=2.5)
    return sc


def shard():
    """un pedacito suelto del jarrón (curvo, morado con un lunar amarillo y bordes rotos claros)"""
    sc = setup()
    m = mat("jarron17", MORADO, 0.3)
    piv = _shard(0, 0, R(-25), -math.pi / 2, 0.62, m, 21, forma=0, tilt=-25)
    piv.location = (0, 0, 0)
    cam(sc, (0, 0, 0.0), 0.75, height=1.6)
    return sc


def glue():
    """el frasco de pegamento: botella blanca, tapa naranja en punta y etiqueta con una gota azul"""
    sc = setup()
    W = mat("glue17", (250, 250, 245), 0.35)
    O = mat("tapa17", (250, 130, 40), 0.4)
    Bz = mat("etiq17", (80, 150, 240), 0.45)
    cyl((0, 0, 0.55), 0.32, 1.1, W, name="botella")
    sphere((0, 0, 1.1), (0.32, 0.32, 0.12), W, name="hombro")
    cyl((0, 0, 1.22), 0.15, 0.16, O, name="tapa")
    cone((0, 0, 1.42), 0.13, 0.02, 0.28, O, name="punta")
    cyl((0, 0, 0.55), 0.325, 0.55, Bz, name="etiqueta")
    sphere((0, -0.33, 0.55), (0.11, 0.03, 0.13), W, name="gota")
    cone((0, -0.33, 0.69), 0.075, 0.0, 0.13, W, rot=(0, 0, 0), name="gota_punta")
    cam(sc, (0, 0, 0.75), 1.75, height=0.9)
    return sc


def sunflowers():
    """un ramito de girasoles sueltos (Toto se lo pone en la cabeza para disfrazarse de jarrón)"""
    sc = setup()
    _ramo(z0=0.0, alto=0.9)
    cam(sc, (0, 0, 0.55), 1.7, height=0.6)
    return sc


OBJS = dict(vase_full=vase_full, vase_broken=vase_broken, shard=shard, vase_half=vase_half, vase_hole=vase_hole,
            vase_fixed=vase_fixed, glue=glue, sunflowers=sunflowers)

if __name__ == "__main__":
    for name, fn in OBJS.items():
        if M.ONLY and name not in M.ONLY:
            continue
        p = os.path.join(M.OUT, name + ".png")
        if os.path.exists(p):
            continue
        sc = fn()
        fit(sc, 0.05)
        M.render(sc, p)
        print("OK", name, flush=True)

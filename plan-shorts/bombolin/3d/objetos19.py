"""Objetos 3D del día 19 («¡El muñeco de nieve!»): el muñeco de nieve en sus etapas de armado, para que en la
escena se arme en el mismo lugar parte por parte (misma cámara y misma base en todas las etapas):
  snow_b1 = la bola grande · snow_b2 = + la mediana · snow_b3 = + la cabeza (sin cara)
  snow_b4 = + ojos, boca, nariz de zanahoria, botones y bracitos · snow_b5 = + la bufanda roja de Toto
  snow_b6 = + el gorro azul (completo) · snowball19 = una bola de nieve suelta (la cabeza que rueda por la loma)
Uso: python3 objetos19.py CARPETA_SALIDA [objeto ...]   (no pisa archivos que ya existan)
"""
import math
import os

import bpy  # noqa: F401
from mathutils import Vector

from objetos import cam, setup
from objetos4 import fit, R, box, deform, tube
from modelos import mat, sphere, cyl, torus, cone
import modelos as M

COAL = (45, 40, 50)


def _snowman(etapa):
    """Muñeco de nieve de tres bolas con ojos y botones de carbón, nariz de zanahoria, bufanda roja a rayas,
    gorro de lana azul con pompón y bracitos de rama."""
    sc = setup()
    Sn = mat("snowman6", (245, 250, 255), 0.55)
    Sn2 = mat("snowshade6", (215, 232, 250), 0.6)
    Co = mat("coal6", COAL, 0.6)
    # tres bolas bien separadas (se marca el pliegue entre una y otra)
    sphere((0, 0, 0.57), (0.6, 0.6, 0.58), Sn, seg=64)
    _base()
    if etapa >= 2:
        sphere((0, 0, 1.4), (0.45, 0.45, 0.42), Sn, seg=64)
    if etapa >= 3:
        sphere((0, 0, 2.05), (0.33, 0.33, 0.32), Sn, seg=64)
    if etapa < 4:
        cam(sc, (0, 0, 1.3), 3.0, height=1.7)
        return sc
    # carita: ojos de carbón grandes con brillo, boca de piedritas y cachetes
    for sx in (-1, 1):
        sphere((sx * 0.12, -0.3, 2.12), (0.055, 0.04, 0.065), Co)
        sphere((sx * 0.12 - 0.015, -0.335, 2.145), (0.016, 0.01, 0.016), mat("eyeshine6", (255, 255, 255), 0.1, emis=1.0))
        sphere((sx * 0.21, -0.26, 1.98), (0.06, 0.02, 0.04), mat("cheek", (255, 140, 160), 0.6))
    for k in range(5):
        a = R(-60 + k * 30)
        sphere((0.13 * math.sin(a), -0.31, 1.92 - 0.06 * math.cos(a)), (0.022, 0.02, 0.022), Co)
    _nariz()
    # botones de carbón
    for z, y in [(1.5, -0.44), (1.3, -0.45), (1.1, -0.41)]:
        sphere((0, y, z), (0.055, 0.03, 0.055), Co)
    if etapa >= 5:
        _bufanda()
    if etapa >= 6:
        _gorro()
    _brazos()
    cam(sc, (0, 0, 1.3), 3.0, height=1.7)
    return sc


def _base():
    # nieve aplastada debajo (desde la primera bola: se arma en el mismo lugar), azulada para que se lea sobre
    # el piso blanco
    sphere((0, 0, 0.05), (0.7, 0.66, 0.1), mat("snowbase19", (188, 208, 240), 0.6))


def _nariz(z=2.03, y0=-0.3, largo=0.4):
    # nariz de zanahoria en punta, casi de frente (un poquito a la izquierda para que se lea el largo)
    Or = mat("carrot", (255, 130, 30), 0.45)
    d = Vector((-0.32, -0.94, -0.05)).normalized()
    nose = cone((0, 0, 0), 0.085, 0.01, largo, Or)
    nose.rotation_mode = "QUATERNION"
    nose.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d)
    nose.location = Vector((0.0, y0, z)) + d * (largo / 2)
    for t in (0.1, 0.18, 0.26):  # rayitas de la zanahoria
        o = torus(tuple(Vector((0.0, y0, z)) + d * t), 0.085 * (1 - t / (largo + 0.02)) + 0.006, 0.008,
                  mat("carrotl", (220, 95, 20), 0.5))
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d)


def _bufanda():
    # bufanda roja con rayas blancas: anillo en el cuello y una punta que cae
    Rd = mat("scarfred6", (235, 55, 70), 0.6)
    Wt = mat("scarfwht6", (255, 245, 235), 0.6)
    ring = torus((0, 0, 1.73), 0.36, 0.09, Rd)
    ring.scale = (1.0, 1.0, 0.85)
    for k in range(10):  # rayitas sobre el anillo
        a = R(k * 36 + 18)
        o = torus((0.37 * math.cos(a), 0.37 * math.sin(a), 1.73), 0.093, 0.025, Wt)
        o.rotation_euler = (R(90), 0, a + R(90))
    for k in range(5):  # punta que cuelga adelante, a la derecha
        z = 1.66 - k * 0.12
        box((0.22 + k * 0.012, -0.4 - k * 0.012, z), (0.2, 0.08, 0.12), Rd if k % 2 == 0 else Wt, 0.03,
            rot=(R(-12), R(8), 0))
    for j in range(4):  # flequito
        cyl((0.16 + j * 0.045 + 0.06, -0.47, 1.06), 0.013, 0.1, Rd)


def _gorro():
    # gorro de lana azul con borde doblado y pompón amarillo
    Bl = mat("hatblue6", (60, 130, 245), 0.7)
    # (alto: el borde amarillo queda sobre la frente y se ven los dos ojos)
    hat = sphere((0, 0, 2.27), (0.31, 0.31, 0.32), Bl)
    deform(hat, lambda v: Vector((v.x, v.y, max(v.z, 0.0))))
    torus((0, 0, 2.28), 0.3, 0.055, mat("hatrim6", (255, 210, 60), 0.7))
    for z in (2.39, 2.48):
        torus((0, 0, z), 0.29 - (z - 2.36) * 0.9, 0.02, mat("hatrim6", (255, 210, 60), 0.7))
    sphere((0, 0, 2.64), (0.1, 0.1, 0.1), mat("pompom6", (255, 210, 60), 0.9))


def _brazos():
    # bracitos de rama con deditos
    Br = mat("branch6", (120, 80, 50), 0.8)
    for sx in (-1, 1):
        p0 = (sx * 0.4, -0.02, 1.45)
        p1 = (sx * 0.78, -0.05, 1.7)
        p2 = (sx * 1.0, -0.05, 1.9)
        tube([p0, p1, p2], 0.035, Br)
        tube([p1, (sx * 0.9, -0.05, 1.6)], 0.025, Br, poly=True)
        tube([p2, (sx * 1.08, -0.05, 2.0)], 0.02, Br, poly=True)
        tube([p2, (sx * 1.1, -0.05, 1.88)], 0.02, Br, poly=True)


def snowball19():
    """una bola de nieve suelta (la cabeza del muñeco cuando rueda por la loma), con sombrita celeste"""
    sc = setup()
    sphere((0, 0, 0.33), (0.33, 0.33, 0.32), mat("snowman6", (245, 250, 255), 0.55), seg=64)
    sphere((0.1, -0.2, 0.42), (0.08, 0.05, 0.06), mat("snowshade6", (215, 232, 250), 0.6))
    cam(sc, (0, 0, 0.33), 1.0, height=0.6)
    return sc


def scarf19():
    """la bufanda roja con rayas blancas de Toto, suelta: UNA tira blanda y continua doblada en «U» invertida (las
    rayas son caras de la misma malla, sin huecos), con flecos pegados a las puntas y la misma raya que la puesta"""
    import bpy as _b
    sc = setup()
    Rd = mat("scarfred6", (235, 55, 70), 0.6)
    Wt = mat("scarfwht19", (250, 238, 228), 0.6)
    # camino: punta izquierda larga y ondulada -> pliegue achatado y torcido arriba -> punta derecha corta
    path = []
    for k in range(15):
        path.append((-0.34 + 0.015 * math.sin(k * 0.6), 0.0, k * 0.065))
    for k in range(1, 10):
        a = math.pi - k * math.pi / 10
        path.append((-0.06 + 0.3 * math.cos(a) + 0.04 * math.sin(2 * a), -0.04 * math.sin(a),
                     0.91 + 0.1 * math.sin(a) - 0.05 * max(0.0, math.cos(a))))
    for k in range(8):
        path.append((0.24 + 0.006 * k - 0.012 * math.sin(k * 0.8), 0.0, 0.86 - k * 0.07))
    verts, faces, mats = [], [], []
    for i, p in enumerate(path):
        q0 = path[max(i - 1, 0)]
        q1 = path[min(i + 1, len(path) - 1)]
        tx, tz = q1[0] - q0[0], q1[2] - q0[2]
        n = math.hypot(tx, tz) or 1.0
        nx, nz = -tz / n, tx / n
        W = 0.15 + 0.012 * math.sin(i * 1.7)  # medio ancho, con el borde un poco ondulado
        verts += [(p[0] - nx * W, p[1], p[2] - nz * W), (p[0] + nx * W, p[1], p[2] + nz * W)]
        if i:
            faces.append([2 * i - 2, 2 * i - 1, 2 * i + 1, 2 * i])
            mats.append(((i - 1) // 3) % 2)
    me = _b.data.meshes.new("scarf19")
    me.from_pydata(verts, [], faces)
    me.materials.append(Rd)
    me.materials.append(Wt)
    for f, m in zip(me.polygons, mats):
        f.material_index = m
    o = _b.data.objects.new("scarf19", me)
    _b.context.scene.collection.objects.link(o)
    sol = o.modifiers.new("sol", "SOLIDIFY")
    sol.thickness = 0.06
    sol.offset = 0
    sub = o.modifiers.new("sub", "SUBSURF")
    sub.levels = sub.render_levels = 1
    for f in me.polygons:
        f.use_smooth = True
    # flecos pegados a las dos puntas (salen del borde de abajo)
    for (x0, z0) in ((path[0][0], path[0][2]), (path[-1][0], path[-1][2])):
        for j in range(5):  # flecos gruesos y un poco abiertos
            c = cyl((x0 - 0.11 + j * 0.055, 0, z0 - 0.08), 0.024, 0.17, Rd)
            c.rotation_euler = (0, R((j - 2) * 9), 0)
    cam(sc, (0, 0, 0.5), 1.5, height=1.3)
    return sc


def woolhat19():
    """el gorro de lana azul con borde y pompón amarillos, suelto (el mismo de snow_b6)"""
    sc = setup()
    import bpy as _b
    _gorro()
    for o in _b.data.objects:
        if o.type == "MESH":
            o.location.z -= 2.2
    cam(sc, (0, 0, 0.2), 1.0, height=0.6)
    return sc


def coal19():
    """un puñadito de piedritas de carbón (los ojos, la boca y los botones del muñeco)"""
    sc = setup()
    Co = mat("coal6", COAL, 0.6)
    pts = [(-0.18, 0.0, 0.06), (0.0, 0.05, 0.06), (0.18, -0.02, 0.06), (-0.09, -0.12, 0.06), (0.1, -0.13, 0.06),
           (0.0, -0.04, 0.16), (-0.25, -0.15, 0.05), (0.27, -0.12, 0.05)]
    for i, p in enumerate(pts):
        r = 0.075 + 0.015 * (i % 3)
        st = sphere(p, (r, r * 0.9, r * 0.75), mat("coalmate19", (50, 46, 54), 0.95), seg=10)
        st.rotation_euler = (R(17 * i), R(29 * i), R(41 * i))  # facetas de carbón (pocas caras, mate)
        for f in st.data.polygons:
            f.use_smooth = False
    cam(sc, (0, 0, 0.08), 0.8, height=0.4)
    return sc


OBJS = {f"snow_b{k}": (lambda k=k: _snowman(k)) for k in range(1, 7)}
OBJS["snowball19"] = snowball19
OBJS.update(scarf19=scarf19, woolhat19=woolhat19, coal19=coal19)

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

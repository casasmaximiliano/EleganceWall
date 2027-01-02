"""El valle de los dinosaurios (día 28): volcán que humea, palmeras, helechos gigantes, nido de Rosaura, laguna y rocas.
Rosaura duerme a la derecha (ROSA); el claro del medio queda libre para los personajes."""
import math
import random

import bpy

import escenarios as S
from escenarios import mat, torus

_MALLA = {}


def _obj(clave, hacer, loc, esc, m, rot=(0, 0, 0)):
    """Objeto con malla compartida (sin bpy.ops: con miles de piezas tardaba 10 minutos, así tarda segundos)."""
    me = _MALLA.get(clave)
    if me is None:
        import bmesh
        me = bpy.data.meshes.new("m")
        bm = bmesh.new()
        hacer(bm)
        for f in bm.faces:
            f.smooth = True
        bm.to_mesh(me)
        bm.free()
        me.materials.append(m)
        _MALLA[clave] = me
    o = bpy.data.objects.new("o", me)
    bpy.context.scene.collection.objects.link(o)
    o.location, o.scale, o.rotation_euler = loc, esc, rot
    o.material_slots[0].link = "OBJECT"
    o.material_slots[0].material = m
    return o


def sph(loc, sc, m, seg=32):
    import bmesh
    return _obj(("s", seg), lambda b: bmesh.ops.create_uvsphere(b, u_segments=seg, v_segments=max(4, seg // 2), radius=1), loc, sc, m)


def cone(loc, r1, r2, d, m, rot=(0, 0, 0), v=24):
    import bmesh
    k = max(r1, r2)
    return _obj(("c", round(r1 / k, 2), round(r2 / k, 2), v), lambda b: bmesh.ops.create_cone(
        b, cap_ends=True, segments=v, radius1=r1 / k, radius2=r2 / k, depth=1), loc, (k, k, d), m, rot)


def cyl(loc, r, d, m, rot=(0, 0, 0), v=24):
    return cone(loc, r, r, d, m, rot, v)


def rod(p1, p2, r, m, v=16):
    from mathutils import Vector
    a, b = Vector(p1), Vector(p2)
    return cone(tuple((a + b) / 2), r, r, (b - a).length, m, (b - a).to_track_quat("Z", "Y").to_euler(), v)

ROSA = (4.7, 4.6)
NIDO = (9.6, 3.2)


def hoja(base, az, largo, ancho, sube, cae, m, folio=0, n=14):
    """Hoja arqueada (palmera o helecho). folio > 0: con foliolos a los lados (en vez de una hoja lisa)."""
    x0, y0, z0 = base
    ca, sa = math.cos(az), math.sin(az)
    P = []
    for i in range(n + 1):
        t = i / n
        P.append((x0 + ca * largo * t, y0 + sa * largo * t, z0 + sube * math.sin(t * math.pi * 0.62) - cae * t * t))
    vs, fs = [], []
    if folio:
        for i in range(1, n + 1):
            t = i / n
            w = ancho * math.sin(math.pi * min(1, 0.12 + 0.88 * t) ** 0.8) + 0.03
            a, b = P[i - 1], P[i]
            for s in (-1, 1):
                k = len(vs)
                punta = (b[0] - sa * s * w + ca * 0.18 * largo / n * 3, b[1] + ca * s * w + sa * 0.18 * largo / n * 3, b[2] - w * 0.45)
                q = 0.72
                vs += [a, tuple(a[j] + (b[j] - a[j]) * q for j in range(3)), punta]
                fs.append((k, k + 1, k + 2) if s < 0 else (k, k + 2, k + 1))
        rodp = P
        for i in range(n):
            rod(rodp[i], rodp[i + 1], 0.028 * (1 - 0.6 * i / n) * max(1, largo / 1.6), m, v=6)
    else:
        for i in range(n + 1):
            t = i / n
            w = ancho * math.sin(math.pi * (0.06 + 0.94 * t)) ** 0.8 if t < 1 else 0.0
            p = P[i]
            vs += [(p[0] + sa * w, p[1] - ca * w, p[2] - w * 0.25), p, (p[0] - sa * w, p[1] + ca * w, p[2] - w * 0.25)]
        for i in range(n):
            a, b = i * 3, (i + 1) * 3
            fs += [(a, a + 1, b + 1, b), (a + 1, a + 2, b + 2, b + 1)]
    me = bpy.data.meshes.new("hoja")
    me.from_pydata([tuple(map(float, v)) for v in vs], [], fs)
    me.update()
    o = bpy.data.objects.new("hoja", me)
    bpy.context.scene.collection.objects.link(o)
    me.materials.append(m)
    if not folio:
        for f in me.polygons:
            f.use_smooth = True
    so = o.modifiers.new("s", "SOLIDIFY")
    so.thickness = 0.025
    return o


def palmera(x, y, s=1.0, inc=0.25, az=0.0, seed=0, hojas=9):
    r = random.Random(seed)
    T1, T2 = mat("palmt", (176, 120, 72), 0.8), mat("palmt2", (150, 98, 58), 0.8)
    n = 11
    for i in range(n):
        t = i / (n - 1)
        c = (x + math.cos(az) * inc * 3.4 * s * t * t, y + math.sin(az) * inc * 3.4 * s * t * t, 3.6 * s * t)
        cone((c[0], c[1], c[2] + 0.16 * s), (0.27 - 0.1 * t) * s, (0.33 - 0.1 * t) * s, 0.38 * s, T1 if i % 2 else T2)
    top = (c[0], c[1], c[2] + 0.35 * s)
    for k in range(hojas):
        a = 2 * math.pi * k / hojas + r.uniform(-0.15, 0.15)
        hoja(top, a, r.uniform(1.9, 2.3) * s, 0.5 * s, 0.75 * s, r.uniform(1.0, 1.5) * s,
             mat(f"palmh{k % 3}", [(84, 204, 92), (120, 222, 88), (62, 186, 104)][k % 3], 0.6, emis=0.12), folio=1, n=16)
    for k in range(3):
        a = k * 2.1 + 0.6
        sph((top[0] + 0.24 * s * math.cos(a), top[1] + 0.24 * s * math.sin(a), top[2] - 0.12 * s), (0.17 * s,) * 3,
            mat("coco", (120, 76, 46), 0.7), seg=20)


def helecho(x, y, s=1.0, seed=0, col=((70, 190, 90), (110, 215, 80))):
    r = random.Random(seed)
    for k in range(9):
        a = 2 * math.pi * k / 9 + r.uniform(-0.2, 0.2)
        hoja((x, y, 0.05), a, r.uniform(0.9, 1.25) * s, 0.3 * s, 0.85 * s, 0.55 * s, mat(f"hele{k % 2}{col}", col[k % 2], 0.65), folio=1, n=12)


def hojota(x, y, s=1.0, seed=0, col=(52, 168, 96)):
    """Planta de hojas anchas y lisas."""
    r = random.Random(seed)
    for k in range(7):
        a = 2 * math.pi * k / 7 + r.uniform(-0.25, 0.25)
        hoja((x, y, 0.02), a, r.uniform(0.8, 1.15) * s, 0.27 * s, 1.0 * s, 0.35 * s, mat(f"hojota{k % 2}{col}", tuple(min(255, c + 22 * (k % 2)) for c in col), 0.45))


def roca(x, y, r, seed=0, z=0.0, col=(178, 168, 190)):
    o = sph((x, y, z + 0.25 * r), (r, 0.85 * r, 0.75 * r), mat(f"roca{col}", col, 0.9), seg=40)
    t = bpy.data.textures.new("roca", "CLOUDS")
    t.noise_scale = 0.7
    d = o.modifiers.new("d", "DISPLACE")
    d.texture, d.strength = t, 0.28
    o.rotation_euler = (0, 0, seed * 1.3)
    return o


def _lava():
    """Lava (1/1): costra oscura partida en placas sobre fuego que va del amarillo al rojo. Usa el atributo «rio»: (a lo ancho, a lo largo, calor)."""
    m = bpy.data.materials.new("lavaq")
    m.use_nodes = True
    nt = m.node_tree
    L, N = nt.links.new, lambda t: nt.nodes.new("ShaderNode" + t)
    b = nt.nodes["Principled BSDF"]

    def cuenta(op, p, q, r=None):
        n = N("Math")
        n.operation = op
        for k, v in enumerate((p, q, r)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[k].default_value = v
            else:
                L(v, n.inputs[k])
        return n.outputs[0]
    at, sp = N("Attribute"), N("SeparateXYZ")
    at.attribute_name = "rio"
    L(at.outputs["Vector"], sp.inputs[0])
    no = N("TexNoise")
    no.inputs["Scale"].default_value, no.inputs["Detail"].default_value = 1.1, 3
    L(at.outputs["Vector"], no.inputs["Vector"])
    mz, mp = N("VectorMath"), N("Mapping")
    mz.operation = "MULTIPLY_ADD"
    mz.inputs[1].default_value = (0.5, 0.5, 0)
    L(no.outputs["Color"], mz.inputs[0]), L(at.outputs["Vector"], mz.inputs[2])
    mp.inputs["Scale"].default_value = (1.0, 0.72, 0.0)
    L(mz.outputs[0], mp.inputs[0])
    vo = N("TexVoronoi")
    vo.feature = "DISTANCE_TO_EDGE"
    vo.inputs["Scale"].default_value = 1.15
    L(mp.outputs[0], vo.inputs["Vector"])
    placa = N("MapRange")                                  # 1 en el medio de cada placa, 0 en la grieta
    placa.interpolation_type = "SMOOTHSTEP"
    placa.inputs[1].default_value, placa.inputs[2].default_value = 0.06, 0.17
    L(vo.outputs["Distance"], placa.inputs[0])
    frio = N("MapRange")                                   # dónde hay costra: hacia los bordes y abajo
    frio.interpolation_type = "SMOOTHSTEP"
    frio.inputs[1].default_value, frio.inputs[2].default_value = 0.66, 0.40
    cal = cuenta("ADD", sp.outputs[2], cuenta("MULTIPLY", cuenta("SUBTRACT", no.outputs["Fac"], 0.5), 0.55))
    L(cal, frio.inputs[0])
    costra = cuenta("MULTIPLY", placa.outputs[0], frio.outputs[0])
    fac = cuenta("SUBTRACT", cuenta("MULTIPLY_ADD", cal, 0.62, 0.36), cuenta("MULTIPLY", costra, 0.66))
    ra = N("ValToRGB")
    C = [(0.0, (70, 26, 34)), (0.16, (112, 34, 32)), (0.34, (226, 52, 24)), (0.56, (255, 120, 20)), (0.78, (255, 196, 48)), (1.0, (255, 242, 150))]
    for _ in range(4):
        ra.color_ramp.elements.new(0.5)
    for e, (p, c) in zip(ra.color_ramp.elements, C):
        e.position, e.color = p, (*[S.srgb2lin(v) for v in c], 1)
    L(fac, ra.inputs["Fac"])
    L(ra.outputs["Color"], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = 0.80
    b.inputs["Base Color"].default_value = (0.10, 0.02, 0.01, 1)
    b.inputs["Roughness"].default_value = 0.5
    bp = N("Bump")
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 0.8, 0.25
    L(costra, bp.inputs["Height"]), L(bp.outputs["Normal"], b.inputs["Normal"])
    return m


def volcan(x, y, R, H):
    """Volcán (1/1): roca tallada en facetas con costillas, ríos de lava gordos con costra, charco que rebalsa y humo."""
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    rnd = random.Random(5)
    n, k = 108, 30
    f1, f2, f3 = (rnd.uniform(0, 6.28) for _ in range(3))

    def radio(a, t):
        rr = R * (0.17 + 0.83 * (1 - t) ** 1.7)
        cos = abs(math.sin(4.5 * a + f1 + 0.9 * t)) * 0.13 + abs(math.sin(8 * a + f2 - 1.3 * t)) * 0.07 + 0.035 * math.sin(3 * a + f3)
        return rr * (1 + (cos - 0.11) * (0.45 + 1.1 * (1 - t)) * (1 if t < 0.93 else 0.5))

    def alto(a, t):
        boca = 0.30 * math.sin(3 * a + f2) + 0.22 * math.sin(5 * a + f1) + 0.16 * math.sin(9 * a)
        return -1 + (H + 1) * t + boca * max(0.0, (t - 0.8) / 0.2) ** 2
    vs, fs = [], []
    for j in range(k + 1):
        t = j / k
        for i in range(n):
            a = 2 * math.pi * (i + 0.5 * (j % 2)) / n + rnd.uniform(-0.30, 0.30) * 2 * math.pi / n
            q = radio(a, t) * (1 + rnd.uniform(-0.020, 0.020))
            vs.append((x + q * math.cos(a), y + q * math.sin(a), alto(a, t) + (rnd.uniform(-0.14, 0.14) if 0 < j < k else 0)))
    for j in range(k):
        for i in range(n):
            q = (i + 1) % n
            a, b, c, d = j * n + i, j * n + q, (j + 1) * n + q, (j + 1) * n + i
            fs += [(a, b, d), (b, c, d)] if j % 2 == 0 else [(a, b, c), (a, c, d)]
    c0 = len(vs)
    for i in range(n):
        a = 2 * math.pi * i / n
        vs.append((x + R * 0.12 * math.cos(a), y + R * 0.12 * math.sin(a), H - 0.7))
    fs += [(k * n + i, k * n + (i + 1) % n, c0 + (i + 1) % n, c0 + i) for i in range(n)]
    me = bpy.data.meshes.new("volcan")
    me.from_pydata(vs, [], fs)
    me.update()
    o = bpy.data.objects.new("volcan", me)
    bpy.context.scene.collection.objects.link(o)
    TONOS = [(98, 68, 108), (116, 80, 118), (136, 94, 126), (156, 108, 134), (176, 122, 142), (112, 62, 84), (86, 46, 70)]
    ROCA = [mat(f"volr{i}", c, 0.95) for i, c in enumerate(TONOS)]
    for m in ROCA:
        me.materials.append(m)
    for f in me.polygons:      # las facetas de las canaletas, más oscuras; cerca de la boca, roca quemada
        px, py, pz = f.center
        t = (pz + 1) / (H + 1)
        a = math.atan2(py - y, px - x)
        sal = (math.hypot(px - x, py - y) / (R * (0.17 + 0.83 * (1 - min(t, 1)) ** 1.7)) - 1) / (0.16 * (0.45 + 1.1 * (1 - min(t, 1))))
        v = 2.0 + 1.7 * sal + 1.0 * t + rnd.uniform(-0.55, 0.55) + 0.5 * math.sin(t * 22 + 1.5 * math.sin(3 * a))
        f.material_index = (5 if rnd.random() < 0.55 else 6) if t > 0.94 + 0.03 * math.sin(7 * a) else max(0, min(4, int(round(v))))
        f.use_smooth = False
    bv = BVHTree.FromPolygons([Vector(v) for v in vs], fs)

    def piel(a, t):            # radio real de la ladera (con sus facetas), suavizado
        z, tot, q = alto(a, t), 0.0, 0
        for da, dt in ((0, 0), (0.05, 0), (-0.05, 0), (0, 0.03), (0, -0.03), (0.025, 0.015), (-0.025, -0.015)):
            zz = z + dt * (H + 1)
            h = bv.ray_cast(Vector((x, y, min(zz, H - 0.05))) + Vector((math.cos(a + da), math.sin(a + da), 0)) * 60, Vector((-math.cos(a + da), -math.sin(a + da), 0)))
            if h[0] is not None:
                r = math.hypot(h[0].x - x, h[0].y - y)
                tot, q = max(tot, r) if not q else max(tot, r * 0.985), q + 1
        return tot or radio(a, t)
    LAVA = _lava()
    luces = []

    def rio(g, largo, ancho, sd, t0=1.0, desvio=0.10, na=22):
        """Río que baja por la ladera: g = ángulo de salida (grados; 270 mira a la cámara), ancho en unidades."""
        nt = int(150 * largo) + 24
        V_, F_, A_, run = [], [], [], 0.0
        prev = None
        for j in range(nt + 1):
            u = j / nt
            t = t0 - largo * u
            c = math.radians(g) + desvio * math.sin(5.2 * u + sd) * (0.3 + u) + 0.04 * math.sin(13 * u + 2 * sd)
            punta = math.sqrt(max(0.0, 1 - max(0.0, (u - 0.90) / 0.10) ** 2))
            w = ancho * (0.80 + 0.30 * u + 0.16 * math.sin(9 * u + sd) + 0.10 * math.sin(21 * u + 3 * sd) + 0.30 * math.exp(-((u - 0.93) / 0.07) ** 2)) * max(0.03, punta)
            r0 = piel(c, t)
            p = (r0 * math.cos(c), r0 * math.sin(c), alto(c, t))
            run += math.dist(p, prev) if prev else 0.0
            prev = p
            gordo = (0.30 + 0.16 * math.sin(7 * u + sd) ** 2 + 0.38 * math.exp(-((u - 0.94) / 0.06) ** 2)) * ancho * 0.85 * max(0.15, punta)
            for i in range(na + 1):
                v = 2 * i / na - 1
                av = c + v * w / max(r0, 1)
                q = r0 + (piel(c + math.copysign(w / max(r0, 1), v or 1), t) - r0) * abs(v) ** 1.5
                e = gordo * (1 - abs(v) ** 2.6) ** 0.5 - 0.10 * abs(v) ** 6 if abs(v) < 1 else -0.25
                V_.append((x + (q + e) * math.cos(av), y + (q + e) * math.sin(av), alto(c, t) + 0.45 * e))
                A_.append((v * w, run, (1 - abs(v) ** 2.2) * 0.60 + 0.34 * (1 - u) ** 1.2 - 0.04))
            if j % 12 == 6:
                luces.append((x + (r0 + 1.5) * math.cos(c), y + (r0 + 1.5) * math.sin(c), alto(c, t) + 0.3, ancho * (1.15 - 0.5 * u)))
        for j in range(nt):
            for i in range(na):
                q = j * (na + 1) + i
                F_.append((q, q + na + 1, q + na + 2, q + 1))
        _malla_lava(V_, F_, A_)

    def _malla_lava(V_, F_, A_):
        ml = bpy.data.meshes.new("rio")
        ml.from_pydata(V_, [], F_)
        ml.update()
        at = ml.attributes.new("rio", "FLOAT_VECTOR", "POINT")
        at.data.foreach_set("vector", [c for a in A_ for c in a])
        for f in ml.polygons:
            f.use_smooth = True
        ml.materials.append(LAVA)
        ob = bpy.data.objects.new("rio", ml)
        bpy.context.scene.collection.objects.link(ob)
        ob.visible_shadow = False
    rio(272, 0.68, 0.78, 1.0), rio(232, 0.42, 0.50, 2.6), rio(311, 0.50, 0.56, 4.1), rio(196, 0.34, 0.5, 0.4), rio(345, 0.30, 0.5, 5.2)
    rio(261, 0.24, 0.34, 3.3, t0=0.64, desvio=0.34)
    # el charco: un borde gordo de lava que asoma por la boca y burbujas
    na, nb, V_, F_, A_ = 120, 14, [], [], []
    for i in range(na):
        a = 2 * math.pi * i / na
        rb, zb = radio(a, 1.0) * 0.90, alto(a, 1.0) + 0.02
        g = 0.34 + 0.08 * math.sin(5 * a + 1) + 0.05 * math.sin(11 * a)
        for j in range(nb):
            b = 2 * math.pi * j / nb
            V_.append((x + (rb + g * 1.15 * math.cos(b)) * math.cos(a), y + (rb + g * 1.15 * math.cos(b)) * math.sin(a), zb + g * math.sin(b)))
            A_.append((b * 0.6, a * 5, 0.80 + 0.18 * math.sin(b)))
    for i in range(na):
        for j in range(nb):
            F_.append((i * nb + j, ((i + 1) % na) * nb + j, ((i + 1) % na) * nb + (j + 1) % nb, i * nb + (j + 1) % nb))
    _malla_lava(V_, F_, A_)
    for (a, d, r) in [(4.3, 0.55, 0.55), (4.9, 0.5, 0.42), (5.4, 0.62, 0.34), (3.9, 0.66, 0.3)]:
        V_, F_, A_, q = [], [], [], 20
        for j in range(q + 1):
            for i in range(q):
                b, e = 2 * math.pi * i / q, math.pi * j / q
                V_.append((x + d * 2.2 * math.cos(a) + r * math.sin(e) * math.cos(b), y + d * 2.2 * math.sin(a) + r * math.sin(e) * math.sin(b), H + 0.15 + r * math.cos(e)))
                A_.append((b, e, 0.86))
        F_ = [(j * q + i, j * q + (i + 1) % q, (j + 1) * q + (i + 1) % q, (j + 1) * q + i) for j in range(q) for i in range(q)]
        _malla_lava(V_, F_, A_)
    for (a, b, c, e) in luces:   # resplandor de la lava sobre la ladera
        L = bpy.data.lights.new("lava", "POINT")
        L.energy, L.color, L.shadow_soft_size, L.use_shadow = 75 * e, (1.0, 0.36, 0.10), 0.6, False
        L.use_custom_distance, L.cutoff_distance = True, 7.0
        ob = bpy.data.objects.new("lava", L)
        bpy.context.scene.collection.objects.link(ob)
        ob.location = (a, b, c)
    for _ in range(20):          # piedras sueltas al pie
        a, t = rnd.uniform(math.pi * 1.02, math.pi * 1.98), rnd.uniform(0.05, 0.25)
        q = piel(a, t)
        r = rnd.uniform(0.18, 0.5)
        ob = sph((x + q * math.cos(a), y + q * math.sin(a), alto(a, t)), (r, r * 0.9, r * 0.8), ROCA[rnd.randint(0, 3)], seg=7)
        ob.rotation_euler = (rnd.uniform(0, 3), rnd.uniform(0, 3), 0)
    H2 = mat("humo", (255, 250, 252), 0.95, emis=0.35)
    for (dx, dz, r) in [(0.0, 0.3, 0.9), (0.5, 1.2, 1.2), (1.4, 2.2, 1.6), (0.3, 2.3, 1.1), (2.9, 3.2, 1.9), (1.7, 3.6, 1.4), (4.6, 3.9, 1.6)]:
        q = sph((x + dx * R * 0.12, y + 0.8, H + 0.5 + dz * H * 0.09), (r * H * 0.075,) * 3, H2, seg=32)
        q.visible_shadow = False


def nido(x, y, s=1.0):
    r = random.Random(3)
    P = [mat(f"paja{k}", c, 0.9) for k, c in enumerate([(214, 160, 84), (190, 134, 66), (232, 186, 104)])]
    torus((x, y, 0.2 * s), 0.95 * s, 0.2 * s, P[1])
    cyl((x, y, 0.1 * s), 0.9 * s, 0.12 * s, P[0], v=48)
    for k in range(110):
        a = r.uniform(0, 6.283)
        R_ = s * r.uniform(0.86, 1.1)
        L = r.uniform(0.25, 0.42) * s
        z = s * (0.1 + r.uniform(0, 0.33))
        t = a + math.pi / 2 + r.uniform(-0.35, 0.35)
        cx, cy = x + R_ * math.cos(a), y + R_ * math.sin(a)
        dz = r.uniform(-0.07, 0.07) * s
        rod((cx - L * math.cos(t), cy - L * math.sin(t), z - dz), (cx + L * math.cos(t), cy + L * math.sin(t), z + dz), 0.028 * s, P[k % 3], v=6)


def huella(x, y, az, s, m):
    for (dx, dy, rx, ry) in [(0, 0, 0.24, 0.2), (-0.2, 0.32, 0.075, 0.17), (0, 0.38, 0.08, 0.19), (0.2, 0.32, 0.075, 0.17)]:
        c, q = math.cos(az), math.sin(az)
        o = sph((x + s * (dx * c - dy * q), y + s * (dx * q + dy * c), 0.075), (rx * s, ry * s, 0.012), m, seg=24)
        o.rotation_euler = (0, 0, az - dx * 1.2)


def valle_build():
    _MALLA.clear()
    viejo = S.sph, S.cyl, S.cone
    S.sph, S.cyl, S.cone = sph, cyl, cone
    try:
        _armar()
    finally:
        S.sph, S.cyl, S.cone = viejo


def _armar():
    PA = mat("grass", (158, 222, 92), 0.9)
    nt = PA.node_tree  # pasto con manchones de dos verdes
    no = nt.nodes.new("ShaderNodeTexNoise")
    no.inputs["Scale"].default_value = 0.55
    tc = nt.nodes.new("ShaderNodeNewGeometry")
    nt.links.new(tc.outputs["Position"], no.inputs["Vector"])
    ra = nt.nodes.new("ShaderNodeValToRGB")
    ra.color_ramp.elements[0].position, ra.color_ramp.elements[1].position = 0.38, 0.62
    ra.color_ramp.elements[0].color = (*[S.srgb2lin(v) for v in (138, 208, 78)], 1)
    ra.color_ramp.elements[1].color = (*[S.srgb2lin(v) for v in (176, 232, 104)], 1)
    nt.links.new(no.outputs["Fac"], ra.inputs["Fac"])
    nt.links.new(ra.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
    g = S.ground(PA, bumps=0.1)
    cyl((0, 0, -0.42), 160, 0.5, PA, v=96)
    # lomas y mesetas lejanas, y el volcán atrás a la izquierda del centro
    for (x, y, sx, sz, c) in [(-30, 58, 22, 9, (150, 200, 190)), (24, 60, 26, 10, (155, 205, 190)), (0, 50, 26, 5, (130, 200, 150)),
                              (-22, 36, 14, 4.4, (112, 200, 118)), (22, 36, 16, 5, (120, 206, 110)), (4, 32, 14, 2.6, (136, 214, 104)),
                              (-46, 14, 16, 8, (150, 205, 170)), (46, 14, 16, 8, (150, 205, 175)), (-40, -14, 14, 6, (140, 205, 150)),
                              (40, -14, 14, 6, (140, 205, 150))]:
        sph((x, y, -1), (6, sx, sz) if abs(x) > abs(y) else (sx, 6, sz), mat("hill" + str(c), c, 0.9, emis=0.4 if x > 20 else 0.1), seg=48)
    rb = random.Random(12)
    for _ in range(46):  # bosquecitos en las lomas
        x, y = rb.uniform(-34, 34), rb.uniform(27, 31)
        if -16 < x < 3:
            continue
        sph((x, y, rb.uniform(0.2, 0.7)), (rb.uniform(0.8, 1.5), 0.9, rb.uniform(0.9, 1.6)), mat(f"bosq{_ % 3}", [(96, 190, 96), (74, 178, 108), (120, 206, 92)][_ % 3], 0.9, emis=0.1), seg=20)
    volcan(-6.5, 44, 13, 13.5)
    S.strip_on(g, [(-1.2, -7), (-0.8, 0), (-1.8, 7), (0.2, 13), (-2.5, 20), (-4.5, 28)], lambda t: 2.3 * (1 - t) + 0.8 * t,
               mat("path", (242, 210, 146), 0.95))
    HU = mat("huella", (206, 164, 104), 0.95)
    for (x, y, a) in [(-1.5, 7.2, 0.1), (-0.9, 8.6, 0.0), (-0.7, 10.2, -0.2), (0.1, 11.7, 0.0)]:
        huella(x, y, a, 0.95, HU)
    # palmeras y helechos: marcan los costados, el claro del medio queda libre
    for a in [(-8.4, 8.0, 1.25, 0.22, 0.3, 1), (-12.4, 13.5, 1.5, 0.2, 2.6, 2), (11.8, 9.6, 1.45, 0.24, 2.8, 3), (7.2, 15.5, 1.25, 0.2, 0.2, 4),
              (3.4, 20.5, 1.1, 0.25, 0.4, 5), (15.5, 16, 1.5, 0.2, 2.9, 6), (-15.5, 4.5, 1.4, 0.2, 0.3, 7), (15.6, 2.6, 1.4, 0.25, 2.8, 8),
              (-18.5, -3, 1.4, 0.2, 0.2, 9), (18.5, -4, 1.4, 0.2, 2.9, 10), (-20, 12, 1.6, 0.2, 1, 11), (21, 11, 1.6, 0.2, 2, 12)]:
        palmera(*a)
    AZ = ((60, 178, 128), (92, 204, 136))
    for (x, y, s, q) in [(-9.8, 4.6, 1.5, 0), (-6.9, 11.4, 1.3, 1), (9.7, 8.6, 1.5, 0), (12.2, 4.6, 1.4, 1), (3.4, 11.5, 1.2, 0), (-11.8, 0.4, 1.3, 1),
                         (12.0, -0.6, 1.2, 0), (-14.5, 9, 1.6, 0), (15, 8, 1.6, 1), (-15, -4, 1.4, 0), (15.5, -5, 1.4, 1), (0.6, 21, 1.2, 1)]:
        helecho(x, y, s, int(x * 10), AZ if q else ((74, 192, 84), (122, 218, 78)))
    for (x, y, s, c) in [(-10.6, 6.6, 1.25, (52, 168, 96)), (10.6, 11.0, 1.4, (40, 150, 104)), (-7.6, 14.6, 1.3, (52, 168, 96)), (13.4, 6.4, 1.3, (60, 176, 80)),
                         (-13, -2.2, 1.2, (60, 176, 80)), (13.6, 1.6, 1.1, (40, 150, 104)), (5.4, 18.5, 1.3, (60, 176, 80))]:
        hojota(x, y, s, int(y * 7), c)
    # el arbusto del escondite (tupido, dos tonos, con frutitas moradas)
    for (x, y) in [(-5.6, 3.1)]:
        for (dx, dy, dz, r, q) in [(0, 0, 0.5, 0.82, 0), (-0.75, 0.05, 0.36, 0.62, 1), (0.75, 0.0, 0.4, 0.64, 1), (0.3, 0.1, 0.92, 0.52, 1), (-0.35, 0.05, 0.86, 0.5, 0)]:
            o = sph((x + dx, y + dy, dz), (r, r * 0.8, r * 0.85), mat(f"arbv{q}", [(64, 176, 92), (88, 198, 96)][q], 0.85), seg=40)
            t = bpy.data.textures.new("arb", "VORONOI")
            t.noise_scale = 0.22
            d = o.modifiers.new("d", "DISPLACE")
            d.texture, d.strength, d.mid_level = t, -0.12, 0.4
        rr = random.Random(8)
        for _ in range(13):
            a, z = rr.uniform(-1.25, 1.25), rr.uniform(0.25, 1.05)
            sph((x + a, y - 0.62 + 0.22 * abs(a), z), (0.075,) * 3, mat("baya", (150, 84, 210), 0.35), seg=14)
    # rocas, laguna con vapor, hongos y flores tropicales
    for (x, y, r, sd) in [(-9.0, 2.0, 0.7, 1), (-8.2, 1.7, 0.42, 2), (8.8, 7.4, 0.95, 3), (2.6, 13.6, 0.9, 5), (-3.6, 13.0, 0.7, 6), (11.2, -2.6, 0.7, 7), (-11.6, -3.6, 0.8, 8)]:
        roca(x, y, r, sd)
    cyl((-7.6, 17.4, 0.0), 1.0, 0.3, mat("pond", (84, 200, 236), 0.08), v=64).scale = (3.0, 1.7, 0.3)
    torus((-7.6, 17.4, 0.13), 1.0, 0.06, mat("pondrim", (220, 196, 140), 0.8), sc=(3.05, 1.75, 1.5))
    nido(*NIDO, 1.15)
    cols = [(255, 110, 150), (255, 206, 70), (255, 140, 60), (190, 130, 255), (255, 255, 255)]
    C = lambda c: c  # noqa: E731
    for (cx, cy, n, sd) in [(-7.4, 0.2, 8, 1), (-10.2, 3.0, 6, 2), (9.2, -0.6, 8, 3), (-4.4, 6.2, 6, 4), (1.6, 9.2, 6, 5), (11.4, 2.2, 6, 6),
                            (-5.6, 9.2, 6, 7), (6.8, 9.2, 5, 8), (-13.5, 2, 7, 9), (14, -2.5, 7, 10)]:
        rr = random.Random(sd)
        for _ in range(n):
            S.big_flower(cx + rr.uniform(-0.9, 0.9), cy + rr.uniform(-0.6, 0.6), rr.uniform(0.35, 0.62), cols[rr.randint(0, 4)], C, rr)
    rr = random.Random(4)
    for _ in range(420):  # matitas de pasto
        x, y = rr.uniform(-16, 16), rr.uniform(-5.5, 20)
        if abs(x + 1) < 1.9 or (1.6 < x < 9 and 2.4 < y < 7):
            continue
        for k in (-1, 0, 1):
            cone((x + k * 0.06, y, 0.13), 0.028, 0.0, 0.27, mat("mata", (112, 196, 72), 0.9), rot=(0, k * 0.35, 0))
    S.clouds()
    sph((14, 40, 14), (2.2, 2.2, 2.2), mat("sunball", (255, 225, 90), 0.5, emis=3))


def R(*p):
    return [list(map(float, q)) for q in p]


TEMA = dict(
    build=valle_build, sun="meadow", near=0.1, far=120.0, armar_una_vez=True,
    vistas={
        "general": dict(loc=(0, -10, 2.2), target=(0, 6, 1.3), lens=32),
        "izq": dict(loc=(3.6, -8.2, 2.4), target=(-7.4, 6.2, 1.3), lens=32),
        # Rosaura entera, con los personajes adelante
        "der": dict(loc=(-3.4, -7.6, 2.4), target=(6.4, 5.2, 1.5), lens=32),
        # la cabeza de Rosaura de cerca
        "detalle": dict(loc=(-0.6, -2.4, 1.7), target=(3.6, 5.0, 1.2), lens=30),
        # desde abajo: Rosaura de pie, gigante
        "abajo": dict(loc=(-1.0, -8.2, 0.8), target=(3.0, 5.0, 2.7), lens=26),
        # de frente al nido
        "nido": dict(loc=(3.6, -4.6, 2.3), target=(9.0, 3.4, 0.9), lens=32),
    },
    caminable=R((-12, -6), (12, -6), (12, 8.0), (-12, 8.0)),
    obstaculos=[dict(c=[-5.6, 3.1], r=1.15, nombre="arbusto", alto=1.45), dict(c=[-8.4, 8.0], r=0.45, nombre="palmera"),
                dict(c=[-9.8, 4.6], r=0.9, nombre="helecho", alto=0.9), dict(c=[-10.6, 6.6], r=0.8, nombre="planta"),
                dict(c=[-8.8, 1.9], r=0.85, nombre="rocas", alto=0.7), dict(c=[8.8, 7.4], r=0.95, nombre="roca", alto=0.9),
                dict(c=[NIDO[0], NIDO[1]], r=1.3, nombre="nido", alto=0.45), dict(c=[-11.8, 0.4], r=0.8, nombre="helecho", alto=0.8),
                dict(c=[12.0, -0.6], r=0.8, nombre="helecho", alto=0.8), dict(c=[11.2, -2.6], r=0.7, nombre="roca", alto=0.6)],
    lugares={"centro": (-0.6, 0.6), "frente": (0, -2.6), "izquierda": (-4.0, 0.2), "derecha": (4.0, 0.2), "fondo": (-1.4, 7.0),
             "cabeza": (1.5, 2.6), "rosaura": ROSA, "arbusto": (-5.4, 1.6), "detras_arbusto": (-5.6, 4.75), "nido": (7.9, 2.0), "en_nido": (9.6, 3.0),
             "huellas": (-1.2, 6.4), "volcan": (-1.6, 7.4), "palmera": (-7.6, 6.9)},
    lugares_z={"en_nido": 0.24},
)


S.SUN["tarde"] = (3.1 * 1.3, (1.0, 0.74, 0.50))


def valle_tarde():
    """El valle al atardecer (1/1): sol bajo y dorado, sombras largas y cálidas."""
    valle_build()
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.data.type == "SUN":
            o.rotation_euler = (1.12, 0.1, 0.95)


TEMA_TARDE = dict(TEMA, build=valle_tarde, sun="tarde")
HONGOS_LUZ = [(-3.5, 3.4, 0.62), (-3.1, 3.8, 0.4), (2.2, 9.6, 0.6), (2.6, 9.9, 0.4), (-7.0, 5.4, 0.7), (-3.6, 9.6, 0.6), (11.0, 1.1, 0.6)]


def hongo_luz(Z, x, y, h, k):
    """Hongo de cuento que alumbra suave: tallo gordito con volado, sombrero con borde, lunares en relieve y láminas abajo."""
    R = 0.62 * h
    cap = mat(("luzh1", "luzh2")[k], ((28, 150, 200), (214, 60, 150))[k], 0.35, emis=0.32)
    lun = mat(("luzl1", "luzl2")[k], ((196, 246, 255), (255, 222, 240))[k], 0.4, emis=0.55)
    lam = mat(("luzm1", "luzm2")[k], ((120, 226, 240), (255, 160, 210))[k], 0.5, emis=0.5)
    ta = mat("tallo", (236, 226, 206), 0.7)
    Z.torno((x, y, 0), [(0.30 * h, 0), (0.25 * h, 0.06 * h), (0.15 * h, 0.3 * h), (0.13 * h, 0.7 * h), (0.16 * h, 0.95 * h)], ta, n=40)
    Z.torno((x, y, 0.60 * h), [(0.13 * h, 0.06 * h), (0.24 * h, 0.0), (0.25 * h, 0.02 * h), (0.13 * h, 0.12 * h)], ta, n=40)
    n = 18
    perf = [(R * 0.93, 0.0), (R, 0.05 * h)] + [(R * math.cos(a), 0.05 * h + 0.62 * h * math.sin(a)) for a in [math.pi / 2 * j / n for j in range(1, n)]] + [(0.012, 0.67 * h)]
    Z.torno((x, y, 0.84 * h), perf, cap, n=64)
    Z.torno((x, y, 0.84 * h), [(0.14 * h, 0.10 * h), (R * 0.95, 0.012 * h)], lam, n=64)
    for j in range(26):
        a = 2 * math.pi * j / 26
        rod((x + 0.16 * h * math.cos(a), y + 0.16 * h * math.sin(a), 0.92 * h), (x + 0.92 * R * math.cos(a), y + 0.92 * R * math.sin(a), 0.845 * h), 0.012 * h, lun)
    for a, e, r in [(-1.57, .55, .17), (-.7, .35, .12), (-2.45, .38, .13), (-1.2, 1.0, .13), (-2.2, .95, .1), (.2, .7, .15), (1.4, .5, .16), (2.6, .7, .14), (-.35, .95, .1), (0, 1.5, .15), (-1.75, .16, .08), (-1.1, .14, .07)]:
        nx, ny, nz = math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)
        sph((x + R * nx, y + R * ny, 0.89 * h + 0.62 * h * nz), (r * h, r * h, r * h * 0.55), lun, seg=28).rotation_euler = (0, math.pi / 2 - e, a)


def valle_noche():
    """El valle de noche (28/12): luna, lava que alumbra el volcán y hongos de luz junto al camino."""
    import piezas as Z
    valle_build()
    for i, (x, y, h) in enumerate(HONGOS_LUZ):
        hongo_luz(Z, x, y, h, i % 2)
    Z.anochecer(luces=("lava", "luzh"))
    Z.luna((15, 60, 19), 1.4)
    Z.faroles([(-6.5, 36, 13.5, 3400), (-6.5, 35, 5.0, 900)], (1.0, 0.45, 0.18), 1.5)
    Z.faroles([(-3.3, 2.9, 1.3, 55), (2.2, 9.0, 1.5, 60), (-7.0, 4.8, 1.6, 60), (10.9, 0.5, 1.5, 55)], (0.55, 0.85, 1.0))
    Z.faroles([(-0.5, 7.5, 4.5, 90), (7.6, 1.0, 3.6, 85), (3.0, 2.5, 4.5, 75)], (1.0, 0.78, 0.5))
    Z.relleno(0.5, (0.62, 0.74, 1.0))


TEMA_NOCHE = dict(TEMA, build=valle_noche, sun="night",
                  obstaculos=TEMA["obstaculos"] + [dict(c=[x, y], r=0.3, nombre="hongo de luz", alto=0.6) for (x, y, _) in HONGOS_LUZ])

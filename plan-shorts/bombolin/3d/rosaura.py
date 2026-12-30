"""Rosaura, la mamá T-Rex gigante, y Rorro, su bebé (día 28: «¡SHHH! No despiertes al T-REX»).
El cuerpo se funde en una sola piel (remesh de vóxeles + suavizado) y los colores (panza, rayas) van pintados por
vértice, con un relieve suave de escamas: nada de pelotitas superpuestas. Miran a -Y con los pies en z = 0.
Poses de Rosaura: dormida, ojo (dormida con un ojo abierto), lengua (dormida, lame), pie (despierta), mimo (de pie,
ojos cerrados contenta), acostada (despierta, echada en el piso)."""
import math

import bpy
from mathutils import Vector

import modelos as M
from modelos import mat, sphere, eye, torus

ROJO, RAYA, PANZA = (222, 48, 66), (150, 18, 52), (255, 226, 170)
CRESTA, GARRA, IRIS = (255, 196, 50), (255, 246, 226), (90, 175, 60)
R_ROJO, R_RAYA = (255, 118, 108), (232, 70, 86)


def smooth(a, b, v):
    t = max(0.0, min(1.0, (v - a) / (b - a)))
    return t * t * (3 - 2 * t)


def mezcla(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def piel(nombre, rough=0.5, escamas=0.05, escala=16):
    m = bpy.data.materials.new(nombre)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    at = nt.nodes.new("ShaderNodeAttribute")
    at.attribute_name = "col"
    nt.links.new(at.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough
    b.inputs["Subsurface Weight"].default_value = 0.04
    if "Coat Weight" in b.inputs:
        b.inputs["Coat Weight"].default_value = 0.12
    v = nt.nodes.new("ShaderNodeTexVoronoi")
    v.inputs["Scale"].default_value = escala
    v.feature = "SMOOTH_F1"
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nt.links.new(tc.outputs["Object"], v.inputs["Vector"])
    bu = nt.nodes.new("ShaderNodeBump")
    bu.inputs["Strength"].default_value = escamas * 4
    bu.inputs["Distance"].default_value = 0.03
    bu.invert = True
    nt.links.new(v.outputs["Distance"], bu.inputs["Height"])
    nt.links.new(bu.outputs["Normal"], b.inputs["Normal"])
    return m


def bolas(f, rf, n):
    """Centros y radios de un tubo suave f(t) con radio rf(t)."""
    return [(f(i / n), (rf(i / n),) * 3, None) for i in range(n + 1)]


def fundir(partes, color, nombre, m, voxel=0.03, suave=10):
    """partes = [(centro, radios, rot|None)] -> una sola malla suave, con color(p, normal) por vértice."""
    tmp = mat("tmp", (200, 200, 200))
    obs = []
    for c, r, rot in partes:
        o = sphere(tuple(c), tuple(r), tmp, seg=32, name="tmp")
        if rot:
            o.rotation_euler = [math.radians(a) for a in rot]
        obs.append(o)
    bpy.ops.object.select_all(action="DESELECT")
    for o in obs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]
    bpy.ops.object.join()
    ob = bpy.context.object
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    r = ob.modifiers.new("r", "REMESH")
    r.mode, r.voxel_size = "VOXEL", voxel
    s = ob.modifiers.new("s", "SMOOTH")
    s.factor, s.iterations = 0.6, suave
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    bpy.data.objects.remove(ob, do_unlink=True)
    ob = bpy.data.objects.new(nombre, me)
    bpy.context.scene.collection.objects.link(ob)
    me.materials.clear()
    me.materials.append(m)
    at = me.color_attributes.new("col", "FLOAT_COLOR", "POINT")
    ns = [v.normal.copy() for v in me.vertices]
    for i, v in enumerate(me.vertices):
        c = color(v.co, ns[i])
        at.data[i].color = (*[M.srgb2lin(q) for q in c], 1.0)
    for p in me.polygons:
        p.use_smooth = True
    return ob


def girar(objs, ang, centro=(0, 0), z=0.0):
    e = bpy.data.objects.new("giro", None)
    bpy.context.scene.collection.objects.link(e)
    e.location = (*centro, 0)
    bpy.context.view_layer.update()
    for o in objs:
        if o.parent is None:
            mw = o.matrix_world.copy()
            o.parent = e
            o.matrix_parent_inverse = e.matrix_world.inverted()
            o.matrix_world = mw
    e.rotation_euler = (0, 0, math.radians(ang))
    e.location.z = z
    bpy.context.view_layer.update()
    return e


def rayas(p, y0, y1, n=6):
    """0..1: rayas del lomo a lo largo de y, más angostas al bajar."""
    if not y0 <= p.y <= y1:
        return 0.0
    u = (p.y - y0) / (y1 - y0) * n
    return 0.5 + 0.5 * math.cos(2 * math.pi * u)


def cresta(pts, m, k=1.0):
    for (y, z, r) in pts:
        sphere((0, y, z), (r * 0.5 * k, r, r), m, name="crest")


def cabeza_rosaura(c, abierta, ojos, S=1.0, rugido=False):
    """Cabeza en c (centro del cráneo), mirando a -Y. ojos: 'abiertos', 'cerrados', 'uno'. Devuelve partes de piel."""
    x, y, z = c
    P = [((x, y, z), (0.66, 0.66, 0.56), None), ((x, y - 0.5, z - 0.12), (0.56, 0.56, 0.36), None),
         ((x, y - 0.86, z - 0.12), (0.47, 0.34, 0.31), None)]
    for s in (-1, 1):
        P.append(((x + s * 0.34, y - 0.36, z + 0.38), (0.25, 0.26, 0.24), None))      # arco del ojo
        P.append(((x + s * 0.2, y - 1.02, z + 0.08), (0.14, 0.12, 0.1), None))         # nariz
    return P


def ojo_cerrado(c, r, piel_, ink, feliz=False):
    """Párpado redondo con su línea pegada: curva hacia abajo y pestañas (dormida) o hacia arriba (contenta)."""
    sphere(c, (r * 1.02, r * 0.95, r * 1.04), piel_, name="lid")
    sg = 1 if feliz else -1

    def en(a, k=1.0):  # punto sobre el párpado
        x, z = r * 0.72 * k * math.cos(a), r * (0.72 * k * math.sin(a) * sg * 0.75 - (0.3 if feliz else -0.12)) - r * 0.12
        y = -r * 0.95 * math.sqrt(max(0.02, 1 - (x / (r * 1.02)) ** 2 - (z / (r * 1.04)) ** 2))
        return (c[0] + x, c[1] + y - r * 0.02, c[2] + z)
    for i in range(41):
        sphere(en(math.radians(12 + 156 * i / 40)), (r * 0.075,) * 3, ink, seg=12, name="lidline")
    if not feliz:
        for a in (50, 90, 130):
            for j in range(7):
                p = en(math.radians(a), 1.0 + 0.09 * j)
                sphere((p[0], p[1] - 0.004 * j, p[2]), (r * 0.055 * (1 - j * 0.08),) * 3, ink, seg=10, name="lash")


def cara_rosaura(c, abre, ojos, piel_m, G, lengua=False, feliz=False):
    """Ojos, nariz, dientes, mandíbula y boca (piezas sueltas). abre: 0..1."""
    x, y, z = c
    ink = mat("ink", (40, 35, 55), 0.6)
    for s in (-1, 1):
        cerr = ojos == "cerrados" or (ojos == "uno" and s == 1)
        ex, ey, ez, r = x + s * 0.34, y - 0.5, z + 0.42, 0.22
        if cerr:
            ojo_cerrado((ex, ey, ez), r, mat("rosal", ROJO, 0.5), ink, feliz=feliz)
        else:
            eye(ex, ey, ez, r, IRIS, False, None)
            for k in (-1, 0, 1):
                a = math.radians(90 + s * (-35) + k * 24)
                o = sphere((ex + r * 1.15 * math.cos(a), ey - r * 0.25, ez + r * 1.2 * math.sin(a)),
                           (r * 0.055, r * 0.055, r * 0.22), ink, seg=16, name="lash")
                o.rotation_euler = (0, math.radians(90) - a, 0)
        sphere((x + s * 0.2, y - 1.125, z + 0.1), (0.055, 0.03, 0.035), mat("rosan", (95, 10, 35), 0.6), name="nostril")
        sphere((x + s * 0.47, y - 0.66, z + 0.02), (0.1, 0.12, 0.075), mat("cheekr", (255, 130, 130), 0.6), name="cheek")
    # mandíbula: gira hacia abajo desde la bisagra
    a = math.radians(1 + 32 * abre)
    by, bz = y - 0.2, z - 0.27

    def mand(q):  # punto relativo a la bisagra
        return (x + q[0], by + q[1] * math.cos(a) - q[2] * math.sin(a) * -1 * 0 + 0.0,
                bz + q[2] * math.cos(a) + q[1] * math.sin(a))
    sup = z - 0.36
    if abre > 0.05:
        sphere((x, y - 0.55, z - 0.36 - 0.1 * abre), (0.44, 0.5, 0.1 + 0.2 * abre), mat("mouth", (110, 18, 42), 0.7), name="mouth")
        t = sphere(mand((0, -0.52, 0.07)), (0.26, 0.36, 0.07), mat("tongue", (245, 110, 135), 0.45), name="tongue")
        t.rotation_euler = (a, 0, 0)
    if lengua:
        t = sphere((x - 0.12, y - 1.22, z - 0.4), (0.17, 0.3, 0.06), mat("tongue", (245, 110, 135), 0.45), name="tongue")
        t.rotation_euler = (math.radians(18), 0, math.radians(-12))
    # dientes redonditos asomando del labio de arriba
    n = 7
    for i in range(n):
        th = math.radians(-78 + 156 * i / (n - 1))
        tx, ty = x + 0.43 * math.sin(th), y - 0.62 - 0.47 * math.cos(th)
        largo = 0.1 if i % 2 else 0.075
        d = M.cone((tx, ty, sup + 0.02), 0.052, 0.012, largo * 2, mat("tooth", (255, 253, 245), 0.3),
                   rot=(math.pi, 0, 0), name="tooth")
    j = fundir([(mand((0, -0.42, -0.02)), (0.47, 0.5, 0.15), (math.degrees(a), 0, 0)),
                (mand((0, -0.72, -0.02)), (0.36, 0.28, 0.13), (math.degrees(a), 0, 0)),
                (mand((0, 0.05, 0.0)), (0.42, 0.32, 0.2), None)],
               lambda p, nn: mezcla(ROJO, PANZA, smooth(0.15, -0.5, nn.z)), "jaw", piel_m, voxel=0.025, suave=8)
    return j


PASO, APOYO, ALZA = 0.50, 0.60, 0.34   # medio paso, parte del ciclo con la pata apoyada y cuánto la levanta


def paso_rosaura(fase):
    """Caminata (28/12). fase 0..1 -> (pie de cada lado: corrimiento en y, altura, inclinación), subida del cuerpo, vaivén de la cola.
    Mira a -Y: la pata apoyada va para atrás pareja con el piso (no patina) y en el aire vuelve adelante con un arco."""
    pies = {}
    for s_, f in ((-1, fase % 1.0), (1, (fase + 0.5) % 1.0)):
        if f < APOYO:
            pies[s_] = (-PASO + 2 * PASO * f / APOYO, 0.0, 0.0 if f < APOYO * 0.75 else 22 * (f / APOYO - 0.75) / 0.25)
        else:
            u = (f - APOYO) / (1 - APOYO)
            v = u * u * (3 - 2 * u)
            pies[s_] = (PASO - 2 * PASO * v, ALZA * math.sin(math.pi * u) ** 0.9, 22 * (1 - u) ** 2 - 14 * math.sin(math.pi * u) * u)
    return pies, -0.045 * math.cos(4 * math.pi * (fase - 0.05)), math.sin(2 * math.pi * fase)


def rosaura_geo(o, pose, fase=None):
    AND, SUBE, VAI = ({-1: (0.0, 0.0, 0.0), 1: (0.0, 0.0, 0.0)}, 0.0, 0.0) if fase is None else paso_rosaura(fase)
    G = mat("garra", GARRA, 0.35)
    Y = mat("rcresta", CRESTA, 0.5)
    B = piel("rosaura")
    abre = [0.0, 0.42][o] if pose != "mimo" else [0.35, 0.6][o]
    ojos = {"dormida": "cerrados", "ojo": "uno", "lengua": "cerrados", "pie": "abiertos", "mimo": "cerrados",
            "acostada": "abiertos", "rugido": "cerrados"}[pose]
    if pose in ("pie", "mimo", "rugido"):
        if pose == "rugido":
            abre = [0.75, 1.0][o]
        hc = (0, -0.62 - 0.4 * SUBE, 2.75 + 1.25 * SUBE)
        P = [((0, 0.15, 1.35 + SUBE), (0.72, 0.78, 0.82), None), ((0, 0.05, 1.05 + SUBE), (0.66, 0.68, 0.6), None),
             ((0, -0.12, 2.0 + SUBE), (0.5, 0.5, 0.62), (14, 0, 0))]
        for s in (-1, 1):
            dy, dz, inc = AND[s]
            if fase is None:
                P += [((s * 0.55, 0.22, 0.86), (0.34, 0.5, 0.52), None), ((s * 0.58, 0.1, 0.42), (0.23, 0.26, 0.34), None),
                      ((s * 0.6, -0.12, 0.15), (0.28, 0.42, 0.16), None)]
            else:  # muslo que acompaña, rodilla adelante al levantar y pantorrilla que llega hasta el tobillo
                cad, tob = (0.22 + 0.22 * dy, 0.88 + SUBE + 0.12 * dz), (0.10 + dy, 0.26 + dz)
                rod = ((cad[0] + tob[0]) / 2 - 0.10 - 0.55 * dz, (cad[1] + tob[1]) / 2 + 0.25 * dz)
                P += [((s * 0.55, cad[0], cad[1]), (0.34, 0.5, 0.52), (-14 * dy, 0, 0)), ((s * 0.6, -0.12 + dy, 0.15 + dz), (0.28, 0.42, 0.16), (inc, 0, 0))]
                P += bolas(lambda t, s=s: (s * (0.56 + 0.03 * t), (1 - t) ** 2 * cad[0] + 2 * t * (1 - t) * rod[0] + t * t * tob[0], (1 - t) ** 2 * (cad[1] - 0.2) + 2 * t * (1 - t) * rod[1] + t * t * tob[1]),
                           lambda t: 0.33 - 0.10 * t, 9)
            br = -0.25 * dy * (0 if fase is None else 1)
            P += bolas(lambda t, s=s: (s * (0.5 + 0.2 * t), -0.42 - 0.38 * t + br * t, 1.62 + SUBE - 0.12 * t + 0.1 * t * t + 0.4 * abs(br) * t), lambda t: 0.13 - 0.03 * t, 8)
        P += bolas(lambda t: (0.25 * math.sin(t * 2.2) + 0.42 * VAI * t * t, 0.6 + 2.1 * t, 1.05 + SUBE - 0.75 * t + 0.75 * t * t - 1.4 * SUBE * t), lambda t: 0.52 * (1 - t) ** 0.9 + 0.09, 22)
        P += cabeza_rosaura(hc, abre, ojos)

        def color(p, n):
            c = ROJO
            lomo = smooth(0.05, 0.6, n.z) if p.y > 0.6 else smooth(-0.1, 0.55, n.y)
            if p.z < 2.6:
                r = rayas(Vector((0, p.z if p.y < 0.6 else p.y + 1.2, 0)), 0.2, 4.4, 9)
                c = mezcla(c, RAYA, 0.9 * lomo * smooth(0.5, 0.66, r))
            d = math.hypot(p.x / 0.5, 0)
            if p.y < 0.1 and p.z < 2.25 and n.y < 0:
                c = mezcla(c, PANZA, smooth(1.0, 0.86, d) * smooth(0.0, -0.3, n.y) * smooth(0.5, 0.7, p.z))
            if p.z > 1.9 and p.y < -0.6 and n.z < -0.2:
                c = mezcla(c, PANZA, smooth(-0.2, -0.6, n.z))
            return c
        cr = [(-0.55, 3.3, 0.17), (-0.2, 3.22, 0.2), (0.08, 2.92, 0.2), (0.28, 2.55, 0.2), (0.45, 2.2, 0.21), (0.75, 1.92, 0.22),
              (1.05, 1.5, 0.2), (1.4, 1.12, 0.17), (1.75, 0.85, 0.14), (2.1, 0.7, 0.11)]
        cr = [(y - 0.4 * SUBE * (y < 0), z + SUBE * (1.25 if y < 0 else 1.0 - 0.5 * max(0, y - 0.6)), r) for y, z, r in cr]
        pies = [(s * 0.6, -0.12 + AND[s][0], 0.15 + AND[s][1]) for s in (-1, 1)]
        manos = [(s * 0.71, -0.82 - 0.25 * AND[s][0], 1.6 + SUBE + 0.1 * abs(AND[s][0])) for s in (-1, 1)]
    else:
        # echada panza abajo: la cabeza apoyada en el piso mirando a cámara, el cuerpo doblado hacia el costado, las
        # patas dobladas y la cola enroscada por delante. FI = giro del cuerpo respecto de la cabeza
        up = 0.95 if pose == "acostada" else 0.0
        FI, C0, K = math.radians(-52), (0.0, -0.75), 0.84

        def rz(q, f=FI, k=None):
            k = K if k is None else k
            dx, dy = (q[0] - C0[0]) * k, (q[1] - C0[1]) * k
            return (C0[0] + dx * math.cos(f) - dy * math.sin(f), C0[1] + dx * math.sin(f) + dy * math.cos(f), q[2] * k)
        gr = math.degrees(FI)
        hc = (0, -1.15, 0.7 + up)
        Q = [((0, 0.8, 0.95), (0.92, 1.0, 0.95), (0, 0, gr)), ((0, 0.1, 0.8), (0.74, 0.72, 0.72), (0, 0, gr))]
        for s in (-1, 1):
            Q += [((s * 0.82, 1.0, 0.58), (0.38, 0.62, 0.58), (0, 0, gr)), ((s * 1.02, 0.5, 0.15), (0.26, 0.5, 0.15), (0, 0, gr - s * 8))]
            Q += bolas(lambda t, s=s: (s * (0.62 + 0.24 * t), -0.1 - 0.5 * t, 0.46 - 0.33 * t), lambda t: 0.15 - 0.03 * t, 8)
        Q += bolas(lambda t: (1.9 * smooth(0.12, 1.0, t), 1.6 + 1.15 * math.sin(t * 2.75) - 0.25 * t, 0.6 - 0.47 * t),
                   lambda t: 0.6 * (1 - t) ** 0.8 + 0.1, 34)
        P = [(rz(c), tuple(K * v for v in r), g) for c, r, g in Q]
        n0 = rz((0, 0.0, 0.85))
        P += bolas(lambda t: (n0[0] * (1 - t) + hc[0] * t, n0[1] * (1 - t) + (hc[1] + 0.2) * t, 0.72 * (1 - t) + hc[2] * t),
                   lambda t: 0.56 - 0.02 * t, 10)
        P += cabeza_rosaura(hc, abre, ojos)

        def color(p, n):
            q = Vector(rz(p, -FI, 1 / K))
            c = ROJO
            cola = q.y > 2.0 or q.x > 1.15
            r = rayas(Vector((0, 2.0 + max(0, q.x) if cola else q.y, 0)), -0.4, 5.0, 9)
            if q.y > -0.35:
                c = mezcla(c, RAYA, 0.9 * smooth(0.05, 0.55, n.z) * smooth(0.5, 0.66, r))
            return mezcla(c, PANZA, smooth(-0.25, -0.65, n.z))
        cr = [(hc[1] - 0.05, 1.27 + up, 0.17)]
        cr2 = [(-0.45, 1.42 + 0.45 * up, 0.2), (-0.05, 1.56 + 0.1 * up, 0.23), (0.38, 1.83, 0.26), (0.85, 1.94, 0.27),
               (1.32, 1.8, 0.25), (1.72, 1.5, 0.21)]
        for (y, z, r) in cr2:
            o_ = sphere(rz((0, y, z)), (r * 0.46, r * 0.92, r * 0.92), Y, name="crest")
            o_.rotation_euler = (0, 0, FI)
        pies = [rz((s * 1.05, 0.44, 0.15)) for s in (-1, 1)]
        manos = [rz((s * 0.86, -0.66, 0.14)) for s in (-1, 1)]
    fundir(P, color, "body", B, voxel=0.034, suave=9)
    if fase is None:
        cresta(cr, Y)
    else:  # la cresta sigue el vaivén de la cola
        for (y, z, r) in cr:
            t = max(0.0, (y - 0.6) / 2.1)
            sphere((0.42 * VAI * t * t, y, z), (r * 0.5, r, r), Y, name="crest")
    for (x, y, z) in pies:
        for k in (-1, 0, 1):
            sphere((x + k * 0.15, y - 0.4 + abs(k) * 0.05, z - 0.05), (0.07, 0.12, 0.075), G, seg=24, name="claw")
    for (x, y, z) in manos:
        for k in (-0.6, 0.6):
            sphere((x + k * 0.1, y - 0.07, z - 0.02), (0.045, 0.09, 0.045), G, seg=24, name="claw")
    cara_rosaura(hc, abre, ojos, B, G, lengua=pose == "lengua", feliz=pose == "mimo")


def _luces(sc, rot, pad=1.04, res=1500):
    import invitados as I
    girar([o for o in sc.objects if o.type == "MESH"], rot)
    for a in [q for q in sc.objects if q.type == "EMPTY"]:  # a escala del encuadre de siempre (luces a 5 m)
        a.scale = (0.62,) * 3
    bpy.context.view_layer.update()
    I.frame(sc, pad=pad)
    sc.render.resolution_x = sc.render.resolution_y = res


def rosaura(o, pose="pie", giro=True):
    import invitados as I
    sc = I.setup()
    rosaura_geo(o, pose)
    if not giro:  # para los giros en 360° (perfiles.py la gira)
        _luces(sc, 0)
        return sc
    _luces(sc, -34 if pose in ("pie", "mimo", "rugido") else -26)
    return sc


# ------------------------------------------------------------------ Rorro
def rorro_geo(o, ojos="abiertos", llora=False):
    """Bebé T-Rex recién nacido: cabezón, con el cascarón de pañal. 1,5 de alto."""
    B = piel("rorro", 0.5, 0.03, 22)
    Y = mat("rcresta2", (255, 205, 80), 0.5)
    G = mat("garra", GARRA, 0.35)
    P = [((0, 0.02, 0.5), (0.3, 0.29, 0.32), None), ((0, -0.03, 1.02), (0.43, 0.4, 0.38), None),
         ((0, -0.3, 0.92), (0.31, 0.24, 0.2), None)]
    P += bolas(lambda t: (0, 0.2 + 0.5 * t, 0.42 - 0.2 * t + 0.28 * t * t), lambda t: 0.17 - 0.12 * t, 10)

    def color(p, n):
        r = rayas(Vector((0, p.z if p.y < 0.25 else p.y, 0)), 0.1, 1.6, 7)
        c = mezcla(R_ROJO, R_RAYA, 0.85 * smooth(0.0, 0.6, n.y) * smooth(0.5, 0.68, r))
        if p.z < 0.8:
            c = mezcla(c, PANZA, smooth(0.24, 0.19, abs(p.x)) * smooth(0.0, -0.4, n.y))
        return c
    fundir(P, color, "body", B, voxel=0.016, suave=8)
    for (y, z, r) in [(-0.16, 1.41, 0.075), (0.02, 1.43, 0.09), (0.2, 1.36, 0.085), (0.33, 1.2, 0.075), (0.36, 0.98, 0.065)]:
        sphere((0, y, z), (r * 0.55, r, r), Y, name="crest")
    for s in (-1, 1):
        I_ = __import__("invitados")
        I_.chain(I_.bez((s * 0.24, -0.1, 0.62), (s * 0.36, -0.2, 0.62), (s * 0.36, -0.3, 0.68)), lambda t: 0.06 - 0.01 * t,
                 mat("rorrop", R_ROJO, 0.5), n=14, name="arm")
        for k in (-1, 1):
            sphere((s * 0.36 + k * 0.03, -0.345, 0.69), (0.02, 0.035, 0.02), G, seg=16, name="arm")
        sphere((s * 0.17, -0.1, 0.085), (0.13, 0.2, 0.09), mat("rorrop", R_ROJO, 0.5), name="foot")
        for k in (-1, 0, 1):
            sphere((s * 0.17 + k * 0.07, -0.28 + abs(k) * 0.02, 0.055), (0.034, 0.045, 0.036), G, seg=16, name="foot")
        sphere((s * 0.16, 0.0, 0.2), (0.125, 0.13, 0.17), mat("rorrop", R_ROJO, 0.5), name="foot")
        cerr = ojos == "cerrados"
        if cerr:
            ojo_cerrado((s * 0.185, -0.31, 1.13), 0.125, mat("rorrop", R_ROJO, 0.5), mat("ink", (40, 35, 55), 0.6))
        else:
            eye(s * 0.185, -0.33, 1.13, 0.13, IRIS, False, None)
        sphere((s * 0.3, -0.36, 0.95), (0.065, 0.045, 0.045), mat("cheek", (255, 160, 175), 0.6), name="cheek")
        sphere((s * 0.07, -0.527, 1.0), (0.018, 0.012, 0.014), mat("rosan", (150, 30, 50), 0.6), name="nostril")
        if llora:
            sphere((s * 0.26, -0.45, 0.98), (0.04, 0.03, 0.06), mat("lagrima", (120, 205, 255), 0.1), name="tear")
    emo0 = M.EMO  # la cara pedida de afuera (BOMBOLIN_CARA, caras_invitados.py): antes se pisaba con None y las cinco caras salían iguales (30/12)
    M.EMO = "triste" if llora else emo0
    M.mouth(0, -0.54, 0.9, 0.27 if M.EMO else 0.2, o, tooth=bool(o))
    M.EMO = emo0
    # cascarón de pañal con el borde roto en picos
    n = 72
    vs, fs = [], []
    for i in range(n):
        a = 2 * math.pi * i / n
        pico = 0.52 + 0.05 * (abs((i % 12) / 6 - 1) * 2 - 1)
        for k in range(9):
            z = 0.2 + (pico - 0.2) * k / 8
            rr = 0.39 * math.sqrt(max(0.02, 1 - ((z - 0.46) / 0.36) ** 2))
            vs.append((rr * math.cos(a), 0.02 + rr * 0.97 * math.sin(a), z))
    for i in range(n):
        for k in range(8):
            q, w = i * 9 + k, ((i + 1) % n) * 9 + k
            fs.append((q, w, w + 1, q + 1))
    me = bpy.data.meshes.new("panal")
    me.from_pydata(vs, [], fs)
    me.update()
    for f in me.polygons:
        f.use_smooth = True
    ob = bpy.data.objects.new("panal", me)
    bpy.context.scene.collection.objects.link(ob)
    me.materials.append(mat("cascara", HUEVO, 0.4))
    sm = ob.modifiers.new("sol", "SOLIDIFY")
    sm.thickness = 0.025
    for a, z, r in [(-90, 0.36, 0.055), (-48, 0.42, 0.045), (-135, 0.4, 0.05), (-15, 0.36, 0.05), (-165, 0.33, 0.045), (40, 0.4, 0.05),
                    (90, 0.36, 0.055), (140, 0.4, 0.05), (-68, 0.28, 0.035), (-112, 0.27, 0.035)]:
        q = math.radians(a)
        rr = 0.39 * math.sqrt(1 - ((z - 0.46) / 0.36) ** 2) + 0.002
        d = sphere((rr * math.cos(q), 0.02 + rr * 0.97 * math.sin(q), z), (0.012, r, r), mat("hlunar", LUNAR, 0.45), seg=24, name="panal")
        d.rotation_euler = (0, 0, q)


HUEVO, LUNAR = (240, 70, 80), (255, 244, 224)


def rorro(o, ojos="abiertos", llora=False):
    import invitados as I
    sc = I.setup()
    rorro_geo(o, ojos, llora)
    I.frame(sc)
    return sc


def camina(carpeta, fases, n=48, res=900):
    """Cuadros del paso de Rosaura: carpeta/Rosaura camina_{k}.png (misma cámara y mismo lienzo para todos).
    Uso: python3 -c "import rosaura" no; python3 rosaura.py CARPETA k0-k1 [n]"""
    import json
    import os
    import invitados as I
    for k in fases:
        p = os.path.join(carpeta, f"Rosaura camina_{k:02d}.png")
        if os.path.exists(p):
            continue
        sc = I.setup()
        rosaura_geo(0, "pie", None)          # el encuadre y las luces se calculan siempre con la pose quieta
        _luces(sc, -34, pad=1.22, res=res)
        for ob in [q for q in sc.objects if q.type == "MESH"]:
            bpy.data.objects.remove(ob, do_unlink=True)
        for e in [q for q in sc.objects if q.name.startswith("giro")]:
            bpy.data.objects.remove(e, do_unlink=True)
        rosaura_geo(0, "pie", k / n)
        e = girar([q for q in sc.objects if q.type == "MESH"], -52)
        e.scale = (0.62,) * 3                 # la misma escala que le da _luces
        bpy.context.view_layer.update()       # más de costado que quieta: se ven los pasos
        cam = sc.camera.data                  # lienzo 20 % más grande a la MISMA escala: la cola no se corta al balancearse (29/12)
        if cam.type == "ORTHO":
            cam.ortho_scale *= 1.2
        else:
            cam.lens /= 1.2
        sc.render.resolution_x = sc.render.resolution_y = round(res * 1.2)
        M.render(sc, p)
        print("OK", k, flush=True)


if __name__ == "__main__":
    import sys
    a = sys.argv[1:]
    k0, k1 = (int(q) for q in a[1].split("-"))
    paso = int(a[3]) if len(a) > 3 else 1
    camina(a[0], range(k0, k1 + 1, paso), int(a[2]) if len(a) > 2 else 48)

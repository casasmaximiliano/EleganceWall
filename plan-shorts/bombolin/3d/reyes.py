"""Los tres Reyes Magos (capítulos del 4 y 5/1): Melchor (barba blanca, capa roja, la corona de corona38), Gaspar (barba
castaño-rojiza, capa verde) y Baltasar (piel oscura, barba corta negra, capa violeta). Chiquitos, cabezones y sin cejas.
Miran a -Y con los pies en z = 0; ~2,1 de alto con la corona. Barbas y pelo fundidos en una sola piel (rosaura.fundir)."""
import math
import random

import bpy
from mathutils import Vector

import modelos as M
from modelos import eye, mat
from rosaura import fundir, mezcla, ojo_cerrado, piel, smooth

ORO = (255, 196, 48)
HC, HR = (0, 0, 1.33), (0.47, 0.44, 0.43)
TINTA = (40, 35, 55)
_UNI = {}

REYES = {
    "Melchor": dict(piel=(255, 212, 184), pelo=(250, 248, 242), ojos=(70, 130, 215), capa=(206, 28, 44), forro=(150, 14, 34),
                    tunica=(255, 236, 190), manga=(244, 120, 96), faja=(206, 28, 44), bota=(140, 62, 40), cuello=(252, 250, 244),
                    nariz=(246, 168, 148), labio=TINTA),
    "Gaspar": dict(piel=(252, 200, 164), pelo=(186, 84, 36), ojos=(64, 150, 80), capa=(24, 142, 74), forro=(12, 92, 52),
                   tunica=(255, 222, 130), manga=(120, 196, 96), faja=(232, 104, 40), bota=(122, 74, 40), cuello=(226, 176, 112),
                   nariz=(238, 150, 122), labio=TINTA),
    "Baltasar": dict(piel=(156, 98, 64), pelo=(36, 28, 34), ojos=(112, 62, 30), capa=(104, 52, 190), forro=(64, 28, 130),
                     tunica=(150, 222, 244), manga=(70, 130, 232), faja=(255, 150, 50), bota=(70, 48, 110), cuello=(255, 214, 110),
                     nariz=(128, 74, 48), labio=(44, 14, 24)),
}


# ------------------------------------------------------------------ piezas
def esf(c, r, m, name="s", seg=32, rot=None):
    """Esfera rápida: comparte la malla (bpy.ops se pone lento con cientos de piezas)."""
    r = (r, r, r) if isinstance(r, (int, float)) else r
    k = (seg, m.name)
    me = _UNI.get(k)
    try:
        me and me.name
    except ReferenceError:
        me = None
    if me is None or me.name not in bpy.data.meshes:
        import bmesh
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=1.0)
        me = bpy.data.meshes.new("esf")
        bm.to_mesh(me)
        bm.free()
        for p in me.polygons:
            p.use_smooth = True
        me.materials.append(m)
        _UNI[k] = me
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    o.location, o.scale = c, r
    if rot:
        o.rotation_euler = [math.radians(a) for a in rot]
    return o


def malla(vs, fs, m, name, grosor=0.0, suave=True):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in vs], [], fs)
    me.update()
    for p in me.polygons:
        p.use_smooth = suave
    me.materials.append(m)
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    if grosor:
        s = o.modifiers.new("g", "SOLIDIFY")
        s.thickness, s.offset = grosor, 0
    return o


def cordon(pts, r, m, name="cordon", cerrado=False, seg=14, aplasta=1.0):
    """Tubo de una sola malla por los puntos; r: número o función de t (0..1). Puntas redondeadas."""
    P = [Vector(p) for p in pts]
    n = len(P)
    rf = r if callable(r) else (lambda t: r)
    vs, fs = [], []
    nor = None
    for i, p in enumerate(P):
        a = P[(i - 1) % n] if (cerrado or i) else p
        b = P[(i + 1) % n] if (cerrado or i < n - 1) else p
        t = (b - a).normalized()
        if nor is None:
            nor = t.orthogonal().normalized()
        nor = (nor - t * nor.dot(t)).normalized()
        bi = t.cross(nor)
        q = rf(i / (n - 1))
        for k in range(seg):
            w = 2 * math.pi * k / seg
            vs.append(p + nor * (q * math.cos(w)) + bi * (q * aplasta * math.sin(w)))
    for i in range(n if cerrado else n - 1):
        j = (i + 1) % n
        for k in range(seg):
            fs.append((i * seg + k, i * seg + (k + 1) % seg, j * seg + (k + 1) % seg, j * seg + k))
    o = malla(vs, fs, m, name)
    if not cerrado:
        esf(P[0], rf(0), m, name, 20)
        esf(P[-1], rf(1), m, name, 20)
    return o


def curva(ps, n=40):
    """Puntos de una curva suave (Catmull-Rom) que pasa por ps."""
    P = [Vector(p) for p in ps]
    P = [P[0] * 2 - P[1]] + P + [P[-1] * 2 - P[-2]]
    out, s = [], len(P) - 3
    for i in range(n + 1):
        u = s * i / n
        k = min(int(u), s - 1)
        t = u - k
        a, b, c, d = P[k:k + 4]
        out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return out


def torno(perfil, m, name, ry=0.92, ang=(0, 360), pliegues=(0, 0.0), n=144, nz=40, grosor=0.0, abre=None):
    """Tela de revolución: perfil [(radio, z)] de abajo hacia arriba; ang en grados (270 = adelante, -Y); los pliegues crecen hacia
    abajo. abre(t): grados que se corre el borde a cada lado. Devuelve (objeto, función punto(grados, t))."""
    pr = curva([(r, 0, z) for r, z in perfil], nz)
    cer = abs(ang[1] - ang[0]) >= 359.9

    def pto(a, t, sale=0.0):
        k = t * nz
        i = min(int(k), nz - 1)
        q = pr[i].lerp(pr[i + 1], k - i)
        w = math.radians(a)
        r = q.x + sale + pliegues[1] * math.sin(pliegues[0] * w) * (1 - t) ** 1.5
        return Vector((r * math.cos(w), r * ry * math.sin(w), q.z))
    vs, fs = [], []
    nn = n if cer else n + 1
    for j in range(nz + 1):
        d = abre(j / nz) if abre else 0.0
        for i in range(nn):
            vs.append(pto(ang[0] + d + (ang[1] - ang[0] - 2 * d) * i / n, j / nz))
    for j in range(nz):
        for i in range(n):
            k = (i + 1) % nn
            fs.append((j * nn + i, j * nn + k, (j + 1) * nn + k, (j + 1) * nn + i))
    return malla(vs, fs, m, name, grosor), pto


def frente(x, z, nombres, y0=-4.0):
    """y de la superficie de adelante de los objetos `nombres` en (x, z)."""
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    o, d = Vector((x, y0, z)), Vector((0, 1, 0))
    for _ in range(40):
        hit, loc, _n, _i, ob, _m = bpy.context.scene.ray_cast(dg, o, d)
        if not hit:
            return 0.0
        if ob.name.split(".")[0] in nombres:
            return loc.y
        o = loc + d * 1e-3
    return 0.0


def juntar():
    """Une las piezas con el mismo nombre, lado y pata: menos objetos = render más rápido. Las de la cara quedan sueltas."""
    bpy.context.view_layer.update()
    gr = {}
    for o in [q for q in bpy.context.scene.objects if q.type == "MESH"]:
        b = o.name.split(".")[0]
        if b in ("eyew", "iris", "pupil", "glint", "glint2", "lid", "lidline", "mouth", "smile", "tongue"):
            continue
        x = o.matrix_world.translation.x
        centro = sum((o.matrix_world @ Vector(v) for v in o.bound_box), Vector()) / 8
        lado = (1 if (x if abs(x) > 1e-4 else centro.x) > 0 else -1) if b in ("arm", "foot", "leg", "tear") else 0
        gr.setdefault((b, lado, tuple(o.get("pata", ()))), []).append(o)
    dg = bpy.context.evaluated_depsgraph_get()
    for (b, lado, pata), obs in gr.items():
        vs, fs, mi, sm, ms = [], [], [], [], []
        cols = []
        for o in obs:
            ev = o.evaluated_get(dg)
            me = ev.to_mesh()
            mw, k = o.matrix_world, len(vs)
            inv = mw.determinant() < 0
            vs += [mw @ v.co for v in me.vertices]
            at = me.color_attributes.get("col")
            cols += [tuple(at.data[i].color) for i in range(len(me.vertices))] if at else [(1, 1, 1, 1)] * len(me.vertices)
            im = []
            for m in o.data.materials:
                if m not in ms:
                    ms.append(m)
                im.append(ms.index(m))
            for p in me.polygons:
                q = [k + i for i in p.vertices]
                fs.append(q[::-1] if inv else q)
                mi.append(im[min(p.material_index, len(im) - 1)] if im else 0)
                sm.append(p.use_smooth)
            ev.to_mesh_clear()
        cen = sum(vs, Vector()) / max(1, len(vs))
        me = bpy.data.meshes.new(b)
        me.from_pydata([tuple(v - cen) for v in vs], [], fs)
        for m in ms:
            me.materials.append(m)
        me.polygons.foreach_set("material_index", mi)
        me.polygons.foreach_set("use_smooth", sm)
        at = me.color_attributes.new("col", "FLOAT_COLOR", "POINT")
        at.data.foreach_set("color", [c for q in cols for c in q])
        me.update()
        for o in obs:
            bpy.data.objects.remove(o, do_unlink=True)
        n = bpy.data.objects.new(b, me)
        n.location = cen
        if pata:
            n["pata"] = pata
        bpy.context.scene.collection.objects.link(n)
    bpy.context.view_layer.update()


def oro(nombre="oro39", rough=0.2):
    m = mat(nombre, ORO, rough)
    m.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.5
    return m


# ------------------------------------------------------------------ coronas
def corona_rey(quien, z, y=0.0, r=0.37):
    """Tres coronas distintas. Melchor: la misma de corona38 (cinco puntas y perlas)."""
    if quien == "Melchor":
        import objetos38
        antes = set(bpy.context.scene.objects)
        objetos38._corona(z, r / 0.52, y)
        for o in [q for q in bpy.context.scene.objects if q not in antes]:
            o.name = "corona"
        esf((0, y, z + 0.06), (r * 0.9, r * 0.9, 0.17), mat("gorro39M", (190, 24, 48), 0.7), "corona")
        return
    G = oro("corona39" + quien)
    if quien == "Gaspar":   # seis ondas redondas con bolita de esmeralda
        n, alto = 6, lambda a: 0.15 + 0.15 * (0.5 + 0.5 * math.cos(6 * a)) ** 0.8
        gem, cap, bola = (40, 190, 110), (18, 120, 64), (40, 200, 120)
    elif quien == "Camilo":  # chiquita, de cinco puntas redondas y gemas de todos los colores (corona39)
        n, alto = 5, lambda a: (0.17 + 0.20 * (0.5 + 0.5 * math.cos(5 * a)) ** 1.1) * r / 0.38
        gem, cap, bola = (236, 50, 84), (150, 24, 60), (80, 170, 255)
    else:                    # Baltasar: cuatro puntas altas y afinadas, con zafiros
        n, alto = 4, lambda a: 0.16 + 0.27 * (0.5 + 0.5 * math.cos(4 * a)) ** 2.6
        gem, cap, bola = (60, 130, 250), (92, 44, 176), (255, 120, 70)
    N = 288
    capas = [(1.0, 0.0), (1.0, 1.0), (0.96, 1.03), (0.92, 1.0), (0.92, 0.0)]
    vs, fs = [], []
    for rr, h in capas:
        for j in range(N):
            a = 2 * math.pi * j / N
            q = r * rr * (1 + 0.16 * alto(a) / 0.4 * h)
            vs.append((q * math.sin(a), y - q * math.cos(a), z + alto(a) * h))
    for f in range(len(capas)):
        g = (f + 1) % len(capas)
        fs += [(f * N + j, f * N + (j + 1) % N, g * N + (j + 1) % N, g * N + j) for j in range(N)]
    malla(vs, fs, G, "corona")
    e = r / 0.38 if quien == "Camilo" else 1.0
    for zz, q in ((0.02 * e, 0.028 * e), (0.125 * e, 0.02 * e)):
        cordon([(r * 1.03 * math.sin(a), y - r * 1.03 * math.cos(a), z + zz) for a in [2 * math.pi * j / 96 for j in range(96)]], q, G, "corona", True)
    for j in range(2 * n):
        a = math.pi * j / n
        esf((r * 1.05 * math.sin(a), y - r * 1.05 * math.cos(a), z + 0.073 * e), (0.037 if j % 2 == 0 else 0.026) * e * (1.25 if e < 1 else 1),
            mat("gema39" + quien + str(j % 2), gem if j % 2 == 0 else (255, 250, 240), 0.1), "corona", 24)
    for j in range(n):
        a = 2 * math.pi * j / n
        q, h = r * (1 + 0.16 * alto(a) / 0.4), alto(a)
        esf((q * math.sin(a), y - q * math.cos(a), z + h + 0.03 * e), (0.05 if quien != "Baltasar" else 0.045) * e, mat("bola39" + quien, bola, 0.12), "corona", 24)
        if quien == "Baltasar":
            esf((q * 1.0 * math.sin(a), y - q * 1.0 * math.cos(a), z + h * 0.56), (0.03, 0.03, 0.045), mat("gota39", (120, 220, 255), 0.1), "corona", 24)
    esf((0, y, z + 0.10 * e), (r * 0.9, r * 0.9, 0.11 * e), mat("gorro39" + quien, cap, 0.7), "corona")


# ------------------------------------------------------------------ cuerpo
def _rizos(c, r, pts, t):
    """Bolitas sobre el elipsoide (rulos): pts = [(az, el)], az 0 = adelante."""
    out = []
    for az, el in pts:
        a, e = math.radians(az), math.radians(el)
        out.append(((c[0] + r[0] * math.sin(a) * math.cos(e), c[1] - r[1] * math.cos(a) * math.cos(e), c[2] + r[2] * math.sin(e)), (t, t, t), None))
    return out


def rey_geo(quien, o, ojos="abiertos", corona=True, llora=False):
    K = REYES[quien]
    _UNI.clear()
    G = oro()
    Sk = mat("piel39" + quien, K["piel"], 0.55, sss=0.06)
    Ca = mat("capa39" + quien, K["capa"], 0.62)
    Tu = mat("tun39" + quien, K["tunica"], 0.7)
    Ma = mat("manga39" + quien, K["manga"], 0.62)
    Bo = mat("bota39" + quien, K["bota"], 0.4)
    # botitas con puño dorado
    for s in (-1, 1):
        esf((s * 0.19, -0.13, 0.095), (0.15, 0.235, 0.1), Bo, "foot", 40)
        esf((s * 0.19, -0.02, 0.17), (0.125, 0.13, 0.13), Bo, "foot", 40)
        esf((s * 0.19, -0.13, 0.05), (0.153, 0.238, 0.05), mat("suela39", (92, 58, 40), 0.7), "foot", 40)
        esf((s * 0.19, -0.335, 0.125), (0.035, 0.03, 0.035), G, "foot", 20)
    # túnica redondita con guarda dorada
    _, tu = torno([(0.41, 0.185), (0.45, 0.26), (0.455, 0.46), (0.40, 0.72), (0.27, 0.97)], Tu, "body", 0.90, pliegues=(9, 0.012))
    malla([tu(360 * i / 72, 0) for i in range(72)], [tuple(range(72))], Tu, "body")
    for t, q in ((0.03, 0.034), (0.20, 0.016)):
        cordon([tu(360 * i / 120, t, 0.006) for i in range(120)], q, G, "body", True)
    for i in range(18):  # puntitos del bordado entre las dos líneas
        p = tu(20 * i + 10, 0.115, 0.004)
        esf(p, 0.026, mat("bord39" + quien, K["capa"], 0.4), "body", 20)
    for i in range(3):  # botones
        t = 0.60 + 0.105 * i
        esf(tu(270, t, 0.012), 0.027, G, "body", 20)
    # faja con nudo y dos puntas
    Fa = mat("faja39" + quien, K["faja"], 0.6)
    cordon([tu(360 * i / 96, 0.47, 0.0) for i in range(96)], 0.052, Fa, "body", True, aplasta=1.0)
    nu = tu(285, 0.47, 0.03)
    esf(nu, (0.062, 0.05, 0.062), Fa, "body", 24)
    for d, l in ((-0.045, 0.20), (0.05, 0.25)):
        a = nu + Vector((d * 0.3, 0, -0.02))
        cordon(curva([a, a + Vector((d, -0.025, -l * 0.5)), a + Vector((d * 1.5, -0.02, -l))], 16), lambda t: 0.026 + 0.014 * t, Fa, "body")
        esf(a + Vector((d * 1.5, -0.02, -l - 0.035)), 0.026, G, "body", 20)
    # capa abierta adelante, con vuelo, forro y borde dorado
    ab = lambda t: 14 * t  # noqa: E731
    _, cp = torno([(0.61, 0.17), (0.57, 0.30), (0.50, 0.55), (0.43, 0.80), (0.30, 0.98)], Ca, "capa", 0.93, (-32, 212), (11, 0.030), grosor=0.022, abre=lambda t: 0)
    _, ci = torno([(0.58, 0.185), (0.545, 0.30), (0.475, 0.55), (0.405, 0.80), (0.28, 0.97)], mat("forro39" + quien, K["forro"], 0.7), "capa", 0.93, (-31, 211), (11, 0.030))
    cordon([cp(-32 + 244 * i / 120, 0.0, 0.0) for i in range(121)], 0.03, G, "capa")
    for a in (-32, 212):
        cordon([cp(a, i / 40, 0.0) for i in range(41)], 0.024, G, "capa")
    for i in range(7):  # estrellitas/lunares dorados repartidos en la capa
        for t, d in ((0.24, 0), (0.50, 17)):
            a = -14 + 36 * i + d
            if a < 205:
                p = cp(a, t, 0.012)
                esf(p, (0.032,) * 3, G, "capa", 16)
    # cuello de la capa
    Cu = mat("cuello39" + quien, K["cuello"], 0.85 if quien != "Baltasar" else 0.35)
    ani = [(0.365 * math.cos(2 * math.pi * i / 72), 0.02 + 0.335 * math.sin(2 * math.pi * i / 72), 0.915 + 0.035 * math.sin(2 * math.pi * i / 72)) for i in range(72)]
    cordon(ani, 0.092, Cu, "capa", True, 20)
    pun = mat("punto39" + quien, {"Melchor": (52, 44, 56), "Gaspar": (255, 244, 220), "Baltasar": (232, 60, 110)}[quien], 0.3)
    for i in range(12):
        a = 2 * math.pi * (i + 0.5) / 12
        for dz, q in ((0.02, 0.026),):
            p = Vector((0.365 * math.cos(a), 0.02 + 0.335 * math.sin(a), 0.915 + 0.035 * math.sin(a) + dz)) + Vector((math.cos(a), math.sin(a), 0)) * 0.088
            esf(p, (0.024, 0.024, 0.034), pun, "capa", 16)
    # brazos: manga ancha, puño dorado y manito con pulgar
    for s in (-1, 1):
        b = curva([(s * 0.35, -0.10, 0.83), (s * 0.50, -0.18, 0.70), (s * 0.53, -0.30, 0.56)], 30)
        cordon(b, lambda t: 0.10 + 0.022 * t, Ma, "arm", seg=24)
        d = (b[-1] - b[-3]).normalized()
        e = b[-1] + d * 0.055
        nn = d.orthogonal().normalized()
        bb = d.cross(nn)
        cordon([e + (nn * math.cos(w) + bb * math.sin(w)) * 0.105 for w in [2 * math.pi * i / 40 for i in range(40)]], 0.028, G, "arm", True)
        h = e + d * 0.07
        esf(h, (0.088, 0.085, 0.088), Sk, "arm", 32)
        esf(h + Vector((-s * 0.065, -0.045, 0.045)), (0.034, 0.034, 0.05), Sk, "arm", 20, (0, -s * 35, 0))
    _cabeza(quien, K, Sk, o, ojos, corona, llora)
    juntar()


def _cabeza(quien, K, Sk, o, ojos, corona, llora):
    import invitados as I
    zb = {"Melchor": 1.075, "Gaspar": 1.095, "Baltasar": 1.10}[quien]     # altura de la boca
    for s in (-1, 1):  # orejas
        esf((s * 0.478, 0.06, 1.32), (0.075, 0.062, 0.095), Sk, "ear", 24)
        esf((s * 0.518, 0.028, 1.32), (0.03, 0.04, 0.055), mat("oreja39" + quien, mezcla(K["piel"], K["nariz"], 0.7), 0.6), "ear", 20)
    PB = piel("pelo39" + quien, 0.8, 0.10 if quien != "Baltasar" else 0.06, 15)
    pelo, skin = K["pelo"], K["piel"]
    rnd = random.Random(7)
    if quien == "Baltasar":  # cabeza con la barba corta pintada, un poquito más afuera
        P = [(HC, HR, None), ((0, -0.015, 1.235), (0.448, 0.43, 0.35), None), ((0, -0.20, 1.0), (0.20, 0.17, 0.12), None)]

        def color(p, n):   # la barba corta va pintada en la misma piel: borde limpio de patilla a patilla
            f = smooth(0.96, 1.03, math.hypot(p.x / 0.275, (p.z - 1.16) / 0.125))
            zl = 1.085 + 0.20 * smooth(0.22, 0.45, abs(p.x)) + 0.10 * smooth(-0.05, 0.10, p.y)
            return mezcla(skin, pelo, f * smooth(zl + 0.008, zl - 0.008, p.z))
        fundir(P, color, "head", piel("cabeza39B", 0.55, 0.0, 15), voxel=0.011, suave=8)
        pts = [(az, el) for el, paso in ((-12, 24), (8, 24), (26, 22), (44, 24)) for az in range({-12: 118, 8: 96}.get(el, 84), {-12: 250, 8: 265}.get(el, 277), paso)]
        pts += [(az, 42) for az in range(-72, 73, 24)] + [(az, 60) for az in range(0, 360, 36)] + [(az, 78) for az in range(0, 360, 90)]
        H = _rizos(HC, (0.455, 0.43, 0.42), pts, 0.088) + [((0, 0.06, 1.42), (0.44, 0.40, 0.36), None)]
        fundir(H, lambda p, n: pelo, "hair", PB, voxel=0.016, suave=3)
    else:
        esf(HC, HR, Sk, "head", 64)
        if quien == "Melchor":   # barba larga y esponjosa
            P = [((0, -0.20, 1.06), (0.36, 0.25, 0.20), None), ((0, -0.29, 0.90), (0.29, 0.19, 0.20), None), ((0, -0.31, 0.75), (0.19, 0.14, 0.15), None),
                 ((0.015, -0.33, 0.63), (0.085, 0.075, 0.09), None)]
            P += [((s * (0.445 - 0.05 * t * t * 2.2), -0.02 - 0.17 * t, 1.31 - 0.24 * t), (0.098, 0.12, 0.11), None) for s in (-1, 1) for t in (0, 0.33, 0.66, 1.0)]
            for s in (-1, 1):
                P += [((s * 0.30, -0.27, 0.99), (0.10, 0.09, 0.10), None), ((s * 0.24, -0.34, 0.86), (0.09, 0.08, 0.09), None), ((s * 0.15, -0.37, 0.74), (0.075, 0.065, 0.08), None),
                      ((s * 0.09, -0.42, 0.90), (0.085, 0.06, 0.10), None)]
        else:                    # Gaspar: barba mediana de ondas, partida en dos puntitas
            P = [((0, -0.19, 1.07), (0.37, 0.25, 0.19), None), ((0, -0.26, 0.96), (0.28, 0.19, 0.15), None)]
            P += [((s * (0.448 - 0.05 * t * t * 2.2), -0.02 - 0.17 * t, 1.33 - 0.25 * t), (0.085, 0.11, 0.10), None) for s in (-1, 1) for t in (0, 0.33, 0.66, 1.0)]
            for s in (-1, 1):
                P += [((s * 0.33, -0.23, 1.0), (0.095, 0.09, 0.10), None), ((s * 0.24, -0.32, 0.91), (0.09, 0.085, 0.09), None)]
                P += [((s * (0.10 + 0.035 * math.sin(3 * t)), -0.35 - 0.02 * t, 0.90 - 0.15 * t), (0.095 - 0.05 * t,) * 3, None) for t in (0, 0.25, 0.5, 0.75, 1.0)]

        def color(p, n):
            if quien == "Melchor":
                return pelo
            f = math.hypot(p.x / 0.165, (p.z - 1.075) / 0.088)   # alrededor de la boca se ve la piel
            c = mezcla(pelo, (224, 128, 62), 0.45 * smooth(0.25, 0.9, 0.5 + 0.5 * math.sin(p.x * 34 + 5 * math.sin(p.z * 14))))
            return mezcla(skin, c, smooth(0.92, 1.10, f) if p.y < -0.1 else 1.0)
        fundir(P, color, "beard", PB, voxel=0.014, suave=7)
        # pelo: a los costados y por detrás
        H = [((0, 0.08, 1.37), (0.462, 0.42, 0.40), None)]
        H += _rizos((0, 0.05, 1.30), (0.44, 0.40, 0.30), [(az, el) for el in (-48, -28, -5, 22) for az in range(86, 275, 21)], 0.10)
        if quien == "Gaspar":
            H += _rizos((0, 0.05, 1.12), (0.36, 0.33, 0.1), [(az, -10) for az in range(105, 256, 25)], 0.095)
        if not corona:  # sin corona: coronilla con pelito y un mechón parado gracioso
            H += [((0, 0.04, 1.62), (0.36, 0.34, 0.17), None)]
            H += [((0.02 + 0.10 * math.sin(2.4 * t), -0.04 - 0.05 * t, 1.76 + 0.20 * t), (0.075 - 0.05 * t,) * 3, None) for t in (0, 0.2, 0.4, 0.6, 0.8, 1.0)]
            H += [((s * 0.16, -0.20, 1.69), (0.11, 0.09, 0.07), (0, s * 25, 0)) for s in (-1, 1)]
        h = fundir(H, lambda p, n: pelo, "hair", PB, voxel=0.016, suave=5)
        if corona:
            _recortar(h, lambda p: p.z < 1.66)
        # la frente queda libre: la corona o el flequillo terminan arriba de los ojos
        # bigote
        ym = frente(0.06, zb + 0.095, ("beard", "head"))
        for s in (-1, 1):
            if quien == "Melchor":
                c = curva([(s * 0.01, ym - 0.03, zb + 0.095), (s * 0.12, ym - 0.045, zb + 0.10), (s * 0.235, ym + 0.02, zb + 0.07), (s * 0.30, ym + 0.085, zb + 0.10)], 30)
                f = lambda t: 0.018 + 0.05 * math.sin(math.pi * min(1, 0.22 + 0.74 * t))  # noqa: E731
            else:
                c = curva([(s * 0.01, ym - 0.02, zb + 0.10), (s * 0.12, ym - 0.03, zb + 0.095), (s * 0.235, ym + 0.01, zb + 0.06), (s * 0.315, ym + 0.02, zb + 0.10), (s * 0.30, ym + 0.01, zb + 0.165), (s * 0.255, ym, zb + 0.155)], 40)
                f = lambda t: 0.046 * (1 - t) ** 0.7 * min(1, 0.6 + 3 * t) + 0.011  # noqa: E731
            cordon(c, f, mat("bigote39" + quien, pelo if quien == "Melchor" else (196, 92, 40), 0.75), "moustache", seg=20)
    # ojos grandes y parejos
    for s in (-1, 1):
        x, z = s * 0.178, 1.395
        y = I.surf_y(HC, HR, x, z) + 0.035
        if ojos == "cerrados":
            ojo_cerrado((x, y + 0.01, z), 0.118, Sk, mat("ink", TINTA, 0.6))
        else:
            eye(x, y, z, 0.132, K["ojos"], False, Sk)
        cx, cz = s * 0.315, 1.245
        esf((cx, I.surf_y(HC, HR, cx, cz) + 0.005, cz), (0.066, 0.03, 0.046), mat("cheek", (255, 150, 165) if quien != "Baltasar" else (206, 104, 92), 0.6), "cheek", 24)
        if llora:
            esf((s * 0.25, I.surf_y(HC, HR, s * 0.25, 1.24) - 0.012, 1.245), (0.036, 0.028, 0.055), mat("lagrima", (120, 205, 255), 0.1), "tear", 20)
    yn = I.surf_y(HC, HR, 0, 1.262)
    Na = mat("nariz39" + quien, K["nariz"], 0.45)
    esf((0, yn - 0.022, 1.262), (0.064, 0.055, 0.054), Na, "nose", 32)
    esf((-0.02, yn - 0.07, 1.282), (0.014, 0.008, 0.011), mat("glint", (255, 255, 255), 0.1, emis=1.0), "nglint", 16)
    emo0 = M.EMO
    if llora:
        M.EMO = "triste"
    w = 0.20 if not M.EMO else 0.23
    y = frente(0, zb, ("beard", "head"))
    dz = {"Melchor": -0.005, "Gaspar": 0.0, "Baltasar": 0.03}[quien]
    M.mouth(0, y - (0.008 if quien != "Baltasar" else 0.0 if o or M.EMO else 0.03), zb + dz, w, o, lip=K["labio"])
    M.EMO = emo0
    if corona:
        corona_rey(quien, 1.60, 0.015, {"Melchor": 0.385, "Gaspar": 0.39, "Baltasar": 0.40}[quien])


def _recortar(ob, queda):
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not queda(v.co)], context="VERTS")
    bm.to_mesh(ob.data)
    bm.free()


def rey(quien, o, **kw):
    import invitados as I
    sc = I.setup()
    rey_geo(quien, o, **kw)
    I.frame(sc)
    return sc


INVITADOS = {}
for _q in REYES:
    INVITADOS[_q] = lambda o, q=_q: rey(q, o)
    INVITADOS[_q + " dormido"] = lambda o, q=_q: rey(q, o, ojos="cerrados")
INVITADOS["Melchor sin corona"] = lambda o: rey("Melchor", o, corona=False)
INVITADOS["Melchor llora"] = lambda o: rey("Melchor", o, llora=True)

"""Short épico de Año Nuevo en 3D de verdad (27/12), en BUCLE de 16 s: los cinco cuentan 10, 9, 8… en la playa de noche.
Todo es Blender cuadro por cuadro. La playa se hace UNA vez con la cámara fija (--fondo); cada cuadro son los personajes y los
números dorados gigantes. El cielo, los fuegos (episodios/fuegos.py), las sombras, el papel picado y la letra los pone
redes/short_anio_post.py.
  0–8    estribillo: cada número cae cuando se canta; en «¡pum, pum, pum!» saltan; «2027» lo escriben los fuegos
  8–16   estrofa: siguen con la mirada las luces, se sorprenden y giran con la lluvia dorada; las chispas forman el 10 y vuelve a empezar
La luz de los fuegos (redes/anio_fuegos.py) cae de verdad sobre los personajes.
Uso: python3 short_anio.py CARPETA DESDE HASTA [--samples 6] [--prueba] [--fondo] [--lista a,b]   [--paso 2]   (cuadros a 60 fps)
"""
import json
import math
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
ARG = list(sys.argv)
OUT, A0, B0 = ARG[1], int(ARG[2]), int(ARG[3])
SAMPLES = int(ARG[ARG.index("--samples") + 1]) if "--samples" in ARG else 6
PRUEBA, FONDO = "--prueba" in ARG, "--fondo" in ARG
LISTA = [int(x) for x in ARG[ARG.index("--lista") + 1].split(",")] if "--lista" in ARG else None
sys.argv = [ARG[0], os.path.join(OUT, "_tmp"), "__ninguno__"]
import bpy  # noqa: E402
from mathutils import Euler, Vector  # noqa: E402
import modelos as M  # noqa: E402
import escenarios as S  # noqa: E402
import piezas as Z  # noqa: E402
import playa as PL  # noqa: E402
sys.path[:0] = [os.path.join(os.path.dirname(AQUI), "redes")]
from anio_fuegos import FUEGOS  # noqa: E402
from fuegos_hd import destello  # noqa: E402

FPS = 60
PASO = int(ARG[ARG.index("--paso") + 1]) if "--paso" in ARG else 1
W, H = (540, 960) if PRUEBA else (1080, 1920)
TRAMOS = [(0.0, 8.0), (12.0, 20.0)]   # bucle de 16 s: partes de la canción que se usan, pegadas en el compás
FIN = sum(b - a for a, b in TRAMOS)
CANC = os.path.join(os.path.dirname(AQUI), "canciones", "anonuevo")


def al_short(t):
    s = 0.0
    for a, b in TRAMOS:
        if a <= t < b:
            return s + t - a
        s += b - a
    return None


def palabras():
    out = []
    for w in json.load(open(os.path.join(CANC, "cancion_align.json")))["words"]:
        if not w["text"].strip():
            continue
        a, b = w["start"], w["end"]
        if b - a > 2.0:      # la alineación estira el primer «¡Diez,» sobre el interludio
            a = b - 0.27
        s = al_short(a)
        if s is not None:
            out.append((w["text"].strip(), s, s + b - a))
    return out


PAL = palabras()
CUENTA = {"diez": "10", "nueve": "9", "ocho": "8", "siete": "7", "seis": "6", "cinco": "5", "cuatro": "4", "tres": "3", "dos": "2", "uno": "1"}
NUM = []                                              # (texto, desde, hasta)
for w_, a_, b_ in PAL:
    k_ = w_.lower().strip("¡!,.¿?")
    if k_ in CUENTA:
        NUM.append([CUENTA[k_], a_, None])
for i_, n_ in enumerate(NUM):
    sig = NUM[i_ + 1][1] if i_ + 1 < len(NUM) else FIN + 1
    n_[2] = min(sig, n_[1] + (2.0 if n_[0] == "2027" and n_[1] < 12 else 9.0 if n_[0] == "2027" else 0.80 if n_[0] == "4" else 0.36 if n_[0] == "1" else 0.75))
PUM = [a for w, a, b in PAL if w.lower().strip("¡!,") == "pum"]

PIPO_ALTO, TOTO_ALTO = 1.778, 1.60
ABU_ALTO, LULA_ALTO, ZUMBI_ALTO = 1.75, 0.80, 0.92
Y0 = -1.6
IZQ, DER = Vector((-0.98, Y0, 0)), Vector((0.98, Y0, 0))
CENTRO = Vector((0.0, Y0, 1.05))
CAM_LOC = CENTRO + Vector((0.0, -6.3, 1.25))
NUM_EN = Vector((0.0, Y0 + 0.9, 3.62))
F_FONDO = 11.0
FONDO_RES = (3240, 5760) if not PRUEBA else (1080, 1920)
LUCES = [("key", (-3, -4, 5), 260, 4, (1, 0.96, 0.9)), ("fill", (4, -3, 2.5), 90, 5, (0.85, 0.9, 1)), ("rim", (0, 4, 4), 220, 3, (1, 1, 1))]


def suave(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def lerp(a, b, u):
    return a + (b - a) * u


def grabar(nombre, *a, **k):
    """Llama a una función de modelos.py y devuelve los objetos que creó."""
    antes = {o.name for o in bpy.data.objects}
    getattr(M, nombre)(*a, **k)
    return [o for o in bpy.data.objects if o.name not in antes]


def personaje(fn, boca, ojos, alto, brazos=False):
    """Modelo con dos bocas (cerrada y abierta) y dos ojos (abiertos y cerrados), todo colgado de un vacío."""
    reg = {"mouth": [], "eye": []}
    orig = {n: getattr(M, n) for n in reg}
    antes = {o.name for o in bpy.data.objects}

    def envuelve(n):
        def f(*a, **k):
            x = {o.name for o in bpy.data.objects}
            r = orig[n](*a, **k)
            reg[n] += [o for o in bpy.data.objects if o.name not in x]
            return r
        return f
    for n in reg:
        setattr(M, n, envuelve(n))
    fn(False, False)
    for n in reg:
        setattr(M, n, orig[n])
    p = dict(cerrada=list(reg["mouth"]), ojos=list(reg["eye"]))
    p["abierta"] = grabar("mouth", *boca[0], **boca[1])
    p["dormidos"] = []
    for a in ojos:
        p["dormidos"] += grabar("eye", *a)
    objs = [o for o in bpy.data.objects if o.name not in antes and o.parent is None]
    bpy.context.view_layer.update()
    zs = [(ob.matrix_world @ Vector(c)).z for o in objs for ob in [o, *o.children_recursive] if ob.type == "MESH" for c in ob.bound_box]
    e = bpy.data.objects.new(fn.__name__, None)
    bpy.context.scene.collection.objects.link(e)
    for o in objs:
        o.parent = e
    p.update(e=e, k=alto / (max(zs) - min(zs)), brazos=[(o, o.location.copy(), o.rotation_euler.copy()) for o in objs if o.name.startswith("arm")] if brazos else [])
    return p


def contorno(txt, font):
    """La letra como curva limpia: la fuente trae microvueltas cruzadas (la cintura del 8) que al engordar sacaban puntas."""
    cu = bpy.data.curves.new("num", "FONT")
    cu.body, cu.font, cu.size, cu.align_x, cu.align_y = txt, font, 1.0, "CENTER", "CENTER"
    o = bpy.data.objects.new("num", cu)
    bpy.context.scene.collection.objects.link(o)
    bpy.ops.object.select_all(action="DESELECT")
    o.select_set(True)
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.convert(target="CURVE")
    o = bpy.context.view_layer.objects.active
    o.data.dimensions, o.data.fill_mode = "2D", "BOTH"
    for sp in list(o.data.splines):
        pts = [(p.co.copy(), p.handle_left.copy(), p.handle_right.copy()) for p in sp.bezier_points]
        lado = max(max(c.x for c, _, _ in pts) - min(c.x for c, _, _ in pts), max(c.y for c, _, _ in pts) - min(c.y for c, _, _ in pts))
        if lado < 0.02:
            o.data.splines.remove(sp)
            continue
        corta = [(c - pts[i - 1][0]).length < 0.016 or (c - pts[(i + 1) % len(pts)][0]).length < 0.016 for i, c in enumerate(q[0] for q in pts)]
        if not any(corta):
            continue
        queda = []
        for q, k in zip(pts, corta):
            if not k or not any((q[0] - w[0]).length < 0.03 for w in queda):
                queda.append((*q, k))
        n = o.data.splines.new("BEZIER")
        n.use_cyclic_u, n.resolution_u = True, sp.resolution_u
        n.bezier_points.add(len(queda) - 1)
        for b, (c, hl, hr, k) in zip(n.bezier_points, queda):
            b.co, b.handle_left, b.handle_right = c, hl, hr
            if k:
                b.handle_left_type = b.handle_right_type = "AUTO"
        o.data.splines.remove(sp)
    return o


def numero(txt, col):
    """Número gigante: frente dorado y un borde grueso de color detrás."""
    font = bpy.data.fonts.get("Fredoka") or bpy.data.fonts.load(os.path.join(os.path.dirname(AQUI), "branding", "fonts", "fredoka-700.ttf"))
    e = bpy.data.objects.new("num", None)
    bpy.context.scene.collection.objects.link(e)
    oro = M.mat("oro_num", (255, 196, 46), 0.24, emis=0.22, metal=0.25)
    for m, off, ext, y in ((oro, 0.0, 0.16, -0.12), (M.mat("borde" + str(col), col, 0.4, emis=0.12), 0.055, 0.12, 0.1)):
        o = contorno(txt, font)
        cu = o.data
        cu.extrude, cu.offset, cu.bevel_depth, cu.bevel_resolution, cu.resolution_u = ext, off, 0.035, 4, 16
        cu.materials.clear()
        cu.materials.append(m)
        bpy.context.view_layer.update()
        if o.dimensions.y > 1.0:
            print("OJO: el número", txt, "tiene puntas", tuple(round(v, 2) for v in o.dimensions), flush=True)
        o.location, o.rotation_euler, o.parent = (0, y, 0), (math.radians(90), 0, 0), e
    return e


def armar():
    sc = S.reset(W, H)
    sc.eevee.taa_render_samples = SAMPLES
    sc.render.fps = FPS
    sc.render.film_transparent = True
    S.camera(sc, True)
    if FONDO:
        sc.view_settings.exposure = 0.55
        S.sun(sc, *S.SUN["night"])
        PL.FAROLES = [q for q in PL.FAROLES if abs(q[0]) > 4.2]     # los del medio quedaban justo detrás del gorrito
        PL.TEMA_NOCHE["build"]()
        for o in list(bpy.data.objects):    # sin la luna redonda (va dibujada en el armado) ni el velero, y las palmeras enmarcan el cuadro
            n = o.material_slots[0].material.name if o.material_slots and o.material_slots[0].material else ""
            if n.startswith(("moon", "vel", "cloud", "nube")):
                bpy.data.objects.remove(o, do_unlink=True)
        PL.V.palmera(-4.9, 6.2, 1.15, 0.30, 0.25, 41), PL.V.palmera(5.3, 7.4, 1.25, 0.28, 2.95, 42)
        return sc, None
    for o in [o for o in bpy.data.objects if o.type == "LIGHT"]:
        bpy.data.objects.remove(o, do_unlink=True)
    for nom, loc, tam in (("fuego_atras", (0, 5.5, 6.5), 5.0), ("fuego_frente", (0, -5.5, 6.0), 6.0)):   # la luz de los fuegos: cambia en cada cuadro
        L = bpy.data.lights.new(nom, "AREA")
        L.energy, L.size, L.use_shadow = 0.0, tam, False
        o = bpy.data.objects.new(nom, L)
        sc.collection.objects.link(o)
        o.location = CENTRO + Vector(loc)
        o.rotation_euler = (CENTRO - o.location).normalized().to_track_quat("-Z", "Y").to_euler()
    sc.view_settings.exposure = 0.22      # la misma luz con que se hicieron los personajes de los capítulos
    bg = sc.world.node_tree.nodes["Background"]
    bg.inputs[0].default_value, bg.inputs[1].default_value = (0.85, 0.9, 1.0, 1), 0.35
    for name, loc, energy, size, color in LUCES:
        L = bpy.data.lights.new(name, "AREA")
        L.energy, L.size, L.color, L.use_shadow = energy * 2.2, size * 1.8, color, name == "key"
        o = bpy.data.objects.new("luz_" + name, L)
        sc.collection.objects.link(o)
        o.location = CENTRO + Vector(loc) * 1.4
        o.rotation_euler = (CENTRO - o.location).normalized().to_track_quat("-Z", "Y").to_euler()
    M.reset = lambda: bpy.context.scene
    M.camera_and_lights = lambda *a, **k: None
    G, Or = (70, 215, 150), (255, 135, 30)
    P = personaje(M.bombolin, ((0, -0.56, 1.2, 0.26, True), {}), [(x, -0.38, 1.5, 0.14, (140, 85, 40), True, M.mat("pipo", G, 0.5, sss=0.05)) for x in (-0.24, 0.24)],
                  PIPO_ALTO, True)
    T = personaje(M.toto, ((0, -0.74, 0.7, 0.34, True), dict(tooth=True)), [(x, -0.62, 1.05, 0.16, (95, 60, 170), True, M.mat("toto", Or, 0.85)) for x in (-0.24, 0.24)], TOTO_ALTO)
    A = personaje(M.abu, ((-0.6, -0.74, 1.2, 0.2, True), {}), [(x, -0.68, 1.42, 0.1, (90, 60, 40), True, M.mat("abuskin", (120, 205, 85), 0.6)) for x in (-0.76, -0.44)], ABU_ALTO)
    L_ = personaje(lambda a, b: M.lula(a, b, "happy"), ((0, -0.56, 0.92, 0.2, True), {}), [(x, -0.46, 1.12, 0.12, (60, 120, 210), True, M.mat("cloudhappy", M.LULA_COL["happy"], 0.7, sss=0.1)) for x in (-0.22, 0.22)], LULA_ALTO)
    Zu = personaje(lambda a, b: M.zumbi(a, b, 0), ((0, -0.6, 0.83, 0.18, True), {}), [(x, -0.55, 1.0, 0.12, (60, 40, 20), True, M.mat("beeface", (255, 210, 50), 0.45)) for x in (-0.18, 0.18)], ZUMBI_ALTO)
    Zu["alas"] = [(o, o.rotation_euler.copy()) for o in Zu["e"].children if o.name.startswith("wing")]
    cols = [(236, 62, 96), (64, 110, 240), (40, 170, 110), (150, 80, 226), (240, 110, 40)]
    nums = [numero(n[0], cols[i % 5]) for i, n in enumerate(NUM)]
    # todo a malla fija (la nube y las letras se recalculaban en cada cuadro) y se dibuja solo la franja donde hay algo
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    for o in list(bpy.data.objects):
        if o.type in ("META", "FONT", "CURVE") or (o.type == "MESH" and o.modifiers):
            me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
            n = bpy.data.objects.new(o.name + "_m", me)
            sc.collection.objects.link(n)
            n.parent, n.matrix_parent_inverse, n.matrix_basis = o.parent, o.matrix_parent_inverse.copy(), o.matrix_basis.copy()
            for h in list(o.children):
                h.parent = n
            for p in (P, T, A, L_, Zu):
                for k in ("cerrada", "abierta", "ojos", "dormidos"):
                    p[k] = [n if x == o else x for x in p[k]]
                p["brazos"] = [(n if x == o else x, a, b) for x, a, b in p["brazos"]]
            Zu["alas"] = [(n if x == o else x, a) for x, a in Zu["alas"]]
            bpy.data.objects.remove(o, do_unlink=True)
    for p in (P, T, L_, Zu):
        p["pegar"] = rasgos(p)
    A["pegar"] = []
    sc.render.use_border, sc.render.use_crop_to_border = True, False
    return sc, (P, T, A, L_, Zu, nums)


def rasgos(p):
    """Cuánto está separado del cuerpo cada rasgo de la cara (ojos, boca, mejillas): de frente no se nota, pero de perfil
    quedaban flotando en el aire. Devuelve [(objeto, lugar, corrimiento)]: se pegan al cuerpo cuando el personaje gira."""
    bpy.context.view_layer.update()
    hijos = [o for o in p["e"].children if o.type == "MESH"]
    cara = [o for k in ("cerrada", "abierta", "ojos", "dormidos") for o in p[k] if o.parent == p["e"]]
    mej = [o for o in hijos if o.name.startswith("cheek")]
    cuerpo = [o for o in hijos if o not in cara and o not in mej and not o.name.startswith(("arm", "wing", "horn", "ant", "rain"))]

    def frente(x, z):
        ys = []
        for o in cuerpo:
            inv = o.matrix_world.inverted()
            a, b = inv @ Vector((x, -4, z)), inv @ Vector((x, 4, z))
            ok, loc, _, _ = o.ray_cast(a, (b - a).normalized())
            if ok:
                ys.append((o.matrix_world @ loc).y)
        return min(ys) if ys else None

    grupos = [[o for o in p[k]] for k in ("cerrada", "abierta")] + [[o] for o in mej]
    for k in ("ojos", "dormidos"):
        for s in (-1, 1):
            grupos.append([o for o in p[k] if o.matrix_world.translation.x * s > 0])
    out = []
    for g in grupos:
        ms = [ob for o in g for ob in [o, *o.children_recursive] if ob.type == "MESH"]
        if not ms:
            continue
        v = [ob.matrix_world @ Vector(c) for ob in ms for c in ob.bound_box]
        lo, hi = [min(q[i] for q in v) for i in range(3)], [max(q[i] for q in v) for i in range(3)]
        y0 = frente((lo[0] + hi[0]) / 2, (lo[2] + hi[2]) / 2)
        if y0 is None:
            print("RASGO sin cuerpo detrás", p["e"].name, g[0].name, flush=True)
            continue
        medio, r = (lo[1] + hi[1]) / 2, (hi[1] - lo[1]) / 2
        d = max(0.0, y0 + 0.15 * r - medio)
        if g[0] in p["dormidos"]:     # el párpado es una bola de piel: se hunde para que no salga de la silueta
            d = max(d, y0 + 0.6 * r - medio)
        print("RASGO", p["e"].name, g[0].name, "medio", round(medio, 3), "cuerpo", round(y0, 3), "grosor", round(r, 3), "se pega", round(d, 3), flush=True)
        out += [(o, o.location.copy(), Vector((0, d, 0))) for o in g]
    return out


# ---------------------------------------------------------------- animación (función pura del tiempo)
def cam_at(t):
    """Lente y desplazamiento: respira con la música, se abre al cielo en la estrofa y se acerca en el último estribillo."""
    cielo = suave((t - 8.0) / 0.9) * (1 - suave((t - 14.9) / 1.05))
    cerca = suave((t - 16.2) / 4.0) * (1 - suave((t - 21.0) / 0.35))
    lens = 33.0 - 3.6 * cielo + 2.6 * cerca + 0.35 * math.sin(math.pi * t)
    alto = 1.74 + 0.22 * cielo - 0.10 * cerca
    sy = lens * (alto - CAM_LOC.z) / 6.3 / 36.0
    sx = 0.010 * math.sin(2 * math.pi * t / 8.0)
    for p in PUM:
        s = t - p
        if 0 <= s < 0.25:
            sy += 0.006 * math.sin(s * 75) * (1 - s / 0.25)
    return lens, sx, sy


def brinco(t, t0, dur, alto):
    u = (t - t0) / dur
    return alto * 4 * u * (1 - u) if 0 < u < 1 else 0.0


def pose(t, quien):
    """(lugar, giro en z, inclinación x, y, alto z, aplastado, brazos 0..1) de cada uno. quien: 0 = Bombolín, 1 = Toto."""
    if quien >= 2:
        return pose_atras(t, quien)
    s = 1 if quien == 0 else -1
    b = t / 0.5
    fb = b % 1.0
    reb = abs(math.sin(math.pi * fb))
    # de qué lado está: en 16,2–18,2 cruzan (Bombolín por delante, Toto por atrás)
    u = suave((t - 16.1) / 1.9)
    a, c = (IZQ, DER) if quien == 0 else (DER, IZQ)
    q = a.lerp(c, u)
    q.y += (-0.75 if quien == 0 else 0.85) * math.sin(math.pi * u)
    yaw, rx, ry, z, sz, br = 0.0, 0.0, 0.0, 0.06 * reb, 1 - 0.05 * (1 - reb), 0.0
    c1 = t if t < 8 else t - 16 if t >= 16 else None
    if c1 is not None:
        if c1 < 2.0:                       # 10, 9, 8, 7, 6: salta uno y después el otro
            if int(b) % 2 == quien:
                z = 0.42 * math.sin(math.pi * fb)
                br = math.sin(math.pi * fb)
            ry = math.radians(7) * math.sin(math.pi * b / 2) * s
        elif c1 < 4.0:                     # 5, 4: vuelta entera, uno y después el otro
            v = suave((c1 - 2.0 - 0.9 * quien) / 0.95)
            yaw = 2 * math.pi * v * s
            ry = math.radians(9) * math.sin(math.pi * b / 2) * s
            br = 0.6 * suave((c1 - 2.0) / 0.16) * (1 - suave((c1 - 3.84) / 0.16))
        elif c1 < 5.0:                     # 3, 2, 1: se agachan de a poco
            k = suave((c1 - 4.0) / 0.9)
            sz, z, br = 1 - 0.24 * k, 0.0, 0.0
            rx = math.radians(5) * k
        elif c1 < 6.18:                     # ¡pum, pum, pum!: tres saltos, el último con vuelta
            for j, (d, h) in enumerate(((0.30, 0.45), (0.26, 0.55), (0.62, 1.15))):
                p0 = (5.06, 5.36, 5.62)[j] - 0.06
                if p0 <= c1 < p0 + d:
                    z = brinco(c1, p0, d, h)
                    sz = 1 + 0.10 * math.sin(math.pi * (c1 - p0) / d)
                    if j == 2:
                        yaw = 2 * math.pi * suave((c1 - p0) / d) * s
            br = suave((c1 - 5.0) / 0.12)
        else:                              # ¡Año Nuevo, ya llegaste tú!: brazos arriba, de lado a lado
            z = 0.16 * reb
            ry = math.radians(13) * math.sin(math.pi * (b - 12) / 2)
            br = 1 - suave((c1 - 7.75) / 0.25)
    else:
        v = t - 8.0
        mira = suave((v - 0.5) / 0.5) * (1 - suave((v - 2.55) / 0.15)) + suave((v - 4.4) / 0.4) * (1 - suave((v - 6.0) / 0.15))
        rx = math.radians(-13) * mira
        yaw = math.radians(20) * mira * s
        br = 0.55 * mira
        if 2.6 <= v < 3.2:                 # estalla: salto de sorpresa
            z, br = brinco(v, 2.6, 0.6, 0.6), max(br, suave((v - 2.6) / 0.12))
        elif 3.2 <= v < 4.4:
            ry = math.radians(11) * math.sin(math.pi * b / 2) * s * suave((v - 3.2) / 0.22) * (1 - suave((v - 4.15) / 0.25))
            br = 1 - suave((v - 3.2) / 0.2)
        elif v >= 6.0:                     # llueven estrellas: giran con los brazos abiertos
            yaw = 2 * math.pi * suave((v - 6.05) / 1.5) * s
            z, br = 0.12 * reb, max(0.55 * mira, suave((v - 6.0) / 0.2)) * (1 - suave((v - 7.72) / 0.28))     # baja los brazos: así une con el comienzo
    if 0 < u < 1:                          # al cruzar mira para donde va
        yaw += math.radians(42) * math.sin(math.pi * u) * s
    yaw += math.radians(9) * s * (1 - 2 * u)
    return q + Vector((0, 0, z)), yaw, rx, ry, sz, br


def pose_atras(t, quien):
    """Abu (2) baila en el medio, atrás; Lula (3) y Zumbi (4) vuelan a los costados. Todo se repite cada 16 s."""
    b, reb = t / 0.5, abs(math.sin(math.pi * t / 0.5))
    pum = max(brinco(t, p - 0.06, d, 1) for p, d in ((PUM[0], 0.30), (PUM[1], 0.26), (PUM[2], 0.62), (10.04, 0.6), (14.0, 0.6)))
    mira = suave((t - 8.5) / 0.5) * (1 - suave((t - 9.95) / 0.12)) + suave((t - 12.4) / 0.4) * (1 - suave((t - 13.9) / 0.12))
    if quien == 2:
        return Vector((0.30, Y0 + 2.0, 0.05 * reb + 0.28 * pum)), math.radians(6) * math.sin(math.pi * b / 2), math.radians(-9) * mira, math.radians(5) * math.sin(math.pi * b / 2), 1 - 0.04 * (1 - reb), 0.0
    s = -1 if quien == 3 else 1
    giro = 2 * math.pi * (suave((t - PUM[2]) / 0.9) + suave((t - 14.05) / 1.2)) * s
    z = (1.72 if quien == 3 else 1.86) + 0.10 * math.sin(math.pi * b / 2 + quien) + 0.40 * pum
    return Vector((s * ((1.66 if quien == 3 else 1.76) + 0.05 * math.sin(math.pi * b / 4)), Y0 + 1.35, z)), giro + math.radians(-14) * s, math.radians(-12) * mira, math.radians(8) * math.sin(math.pi * b / 2 + s), 1.0, 0.0


def canta(t):
    for _, a, b in PAL:
        if a - 0.03 <= t < a + max(0.13, (b - a) * 0.72):
            return True
    return False


def parpadea(t, q):
    return any(0 <= t - x < 0.12 for x in ((2.9, 9.0, 12.3), (3.3, 8.6, 13.1), (1.7, 7.4, 11.6), (2.3, 9.4, 12.9), (3.7, 7.9, 11.9))[q]) or 5.68 <= t < 6.05


def aplicar(t, sc, P, T, A, L_, Zu, nums):
    lens, sx, sy = cam_at(t)
    camara(sc.camera, lens, sx, sy)
    for i, p in enumerate((P, T, A, L_, Zu)):
        q, yaw, rx, ry, sz, br = pose(t, i)
        e = p["e"]
        e.location, e.rotation_euler, e.scale = q, Euler((rx, ry, yaw), "XYZ"), (p["k"] * (1 + (1 - sz) * 0.45),) * 2 + (p["k"] * sz,)
        g = abs((yaw + math.pi) % (2 * math.pi) - math.pi)     # de perfil o de espaldas: la cara, pegada al cuerpo
        w = suave((g - math.radians(24)) / math.radians(26))
        for o, l0, d in p["pegar"]:
            o.location = l0 + d * w
        ab, ce = canta(t), parpadea(t, i)
        for k, v in (("abierta", not ab), ("cerrada", ab), ("ojos", ce), ("dormidos", not ce)):
            for o in p[k]:
                for ob in [o, *o.children_recursive]:
                    ob.hide_render = v
        for o, l0, r0 in p["brazos"]:      # los bracitos suben hacia afuera
            s = 1 if l0.x > 0 else -1
            w = br * (0.86 + 0.14 * math.sin(t * 12 + i))
            o.location = l0 + Vector((s * 0.09, 0, 0.27)) * w
            o.rotation_euler = Euler((r0.x, r0.y + s * math.radians(38) * w, r0.z))
    for o, r0 in Zu["alas"]:
        o.rotation_euler = Euler((r0.x, r0.y + math.copysign(0.30, r0.y) * math.sin(2 * math.pi * 11 * t), r0.z))
    k, col = destello(FUEGOS, t, FIN)
    for nom, e_ in (("fuego_atras", 1500), ("fuego_frente", 620)):
        L = bpy.data.objects[nom].data
        L.energy, L.color = e_ * k, [(c / 255.0) ** 1.6 for c in col]
    for e, (txt, a, b) in zip(nums, NUM):
        vis = a - 0.03 <= t < b
        for ob in e.children:
            ob.hide_render = not vis
        if not vis:
            continue
        s, grande = t - a + (0.16 if txt == "10" else 0.03), False
        u = min(1.0, s / (0.34 if grande else 0.2))
        k = (1.62 if grande else 2.35) * (suave(u) + 0.24 * math.sin(math.pi * u) * (1 - u) * 2)
        sale = suave((t - (b - 0.09)) / 0.09)
        k *= 1 - 0.9 * sale
        giro = math.radians(-75) * (1 - suave(u)) + math.radians(9) * math.sin(2 * math.pi * s / 1.0)
        e.location = NUM_EN + Vector((0, 0, 0.9 * (1 - suave(u)) + (0.06 * math.sin(math.pi * 2 * s) if grande else 0)))
        e.rotation_euler, e.scale = Euler((0, 0, giro), "XYZ"), (k, k, k)


def camara(cam, lens, sx, sy):
    cam.location = CAM_LOC
    cam.rotation_euler = Euler((math.radians(90), 0, 0))     # derecha al fondo: subir o bajar es desplazamiento (el fondo es un recorte exacto)
    d = cam.data
    d.type, d.lens, d.sensor_fit, d.sensor_height, d.sensor_width = "PERSP", lens, "VERTICAL", 36.0, 36.0
    d.shift_x, d.shift_y, d.clip_start, d.clip_end = sx, sy, 0.1, 400.0


def sombras(sc, P, T, A):
    from bpy_extras.object_utils import world_to_camera_view as w2c
    bpy.context.view_layer.update()
    out = []
    for p, ancho in ((P, 1.05), (T, 1.35), (A, 1.75)):
        q = p["e"].location
        a, b = (w2c(sc, sc.camera, Vector((q.x + d, q.y, 0))) for d in (0, ancho / 2))
        out.append(dict(u=a.x, v=1 - a.y, r=abs(b.x - a.x), k=max(0.15, 1 - q.z / 1.6)))
    return out


def mascara(agua):
    n = "_agua" if agua else "_resto"
    m = bpy.data.materials.get(n)
    if not m:
        m = bpy.data.materials.new(n)
        m.use_nodes = True
        nt = m.node_tree
        nt.nodes.clear()
        e, s_ = nt.nodes.new("ShaderNodeEmission"), nt.nodes.new("ShaderNodeOutputMaterial")
        e.inputs[0].default_value = (1, 1, 1, 1) if agua else (0, 0, 0, 1)
        nt.links.new(e.outputs[0], s_.inputs[0])
    return m


def main():
    os.makedirs(OUT, exist_ok=True)
    sc, esc = armar()
    if FONDO:
        sc.render.resolution_x, sc.render.resolution_y = FONDO_RES
        sc.eevee.taa_render_samples = max(SAMPLES, 24)
        camara(sc.camera, F_FONDO, 0.0, 0.0)
        sc.render.filepath = os.path.join(OUT, "fondo.png")
        bpy.ops.render.render(write_still=True)
        for o in bpy.data.objects:            # máscara: blanco = agua que se ve
            for k in o.material_slots:
                if k.material:
                    ag = k.material.name.startswith(("mar0", "mar1", "mar2", "espumam"))
                    k.material = mascara(ag)
        for o in list(bpy.data.objects):
            if o.type == "LIGHT":
                bpy.data.objects.remove(o, do_unlink=True)
        sc.render.resolution_x, sc.render.resolution_y = [v // 2 for v in FONDO_RES]
        sc.render.filepath = os.path.join(OUT, "agua.png")
        bpy.ops.render.render(write_still=True)
        json.dump(dict(f=F_FONDO, res=FONDO_RES), open(os.path.join(OUT, "fondo.json"), "w"))
        print("LISTO fondo", flush=True)
        return
    for f in LISTA or range(A0, min(B0, int(FIN * FPS)), PASO):
        ruta = os.path.join(OUT, f"f_{f:04d}.png")
        if os.path.exists(ruta) and os.path.exists(ruta[:-4] + ".json"):
            continue
        t = f / FPS
        aplicar(t, sc, *esc)
        num = any(a - 0.03 <= t < b for _, a, b in NUM)
        sc.render.border_min_x, sc.render.border_max_x, sc.render.border_min_y, sc.render.border_max_y = 0, 1, 0.15, 0.93 if num else 0.78
        sc.render.filepath = ruta
        bpy.ops.render.render(write_still=True)
        lens, sx, sy = cam_at(t)
        json.dump(dict(lens=lens, sx=sx, sy=sy, sombras=sombras(sc, *esc[:3])), open(ruta[:-4] + ".json", "w"))
        print("CUADRO", f, flush=True)
    print("LISTO", A0, B0, flush=True)


if __name__ == "__main__":
    main()

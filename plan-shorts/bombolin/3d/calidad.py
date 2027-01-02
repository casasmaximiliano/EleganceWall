"""Terminación de los escenarios (1/1): césped tupido, tierra con piedritas, copas con hojas, corteza, lomas con arbolitos,
nubes esponjosas, sol y luna con halo, arena con ondas, nieve con brillo y vetas de madera.

Se llama UNA vez, después de armar el tema y antes de renderizar:  calidad.rematar(tema, cfg)
No mueve cámaras, objetos ni el relieve del piso: viste lo que ya está. Lo chiquito va en mallas únicas hechas con numpy
(un millón de triángulos en segundos). Los objetos de `SIN_PROFUNDIDAD` no entran en el archivo de profundidad: el pasto
fino nunca tapa los pies."""
import math
import time
import zlib

import bpy
import numpy as np

import escenarios as S

SIN_PROFUNDIDAD = []      # objetos que se ocultan al medir la profundidad
NOCHES = ("night", "noche_", "valle_noche")
ZONA = (-26.0, 26.0, -9.5, 32.0)   # x0, x1, y0, y1 de la zona con detalle
PASO = 0.1
NOCHE = [False]


def lin(c):
    return np.array([S.srgb2lin(v) for v in c], np.float32)


# ------------------------------------------------------------------ mallas grandes con numpy
def malla_np(nombre, V, T, col, nor, m, sombra=False, profundidad=False):
    """Malla de triángulos con color y normal por vértice (la normal va aparte: no se da vuelta en las caras de atrás)."""
    V, T = np.asarray(V, np.float32), np.asarray(T, np.int32)
    me = bpy.data.meshes.new(nombre)
    me.vertices.add(len(V))
    me.vertices.foreach_set("co", V.ravel())
    me.loops.add(T.size)
    me.loops.foreach_set("vertex_index", T.ravel())
    me.polygons.add(len(T))
    me.polygons.foreach_set("loop_start", np.arange(0, T.size, 3, dtype=np.int32))
    me.update(calc_edges=True)
    a = me.attributes.new("color_q", "FLOAT_COLOR", "POINT")
    a.data.foreach_set("color", np.hstack([np.asarray(col, np.float32), np.ones((len(V), 1), np.float32)]).ravel())
    b = me.attributes.new("normal_q", "FLOAT_VECTOR", "POINT")
    b.data.foreach_set("vector", np.asarray(nor, np.float32).ravel())
    o = bpy.data.objects.new(nombre, me)
    bpy.context.scene.collection.objects.link(o)
    me.materials.append(m)
    o.visible_shadow = sombra
    if not profundidad:
        SIN_PROFUNDIDAD.append(o)
    return o


def mat_color(nombre, luz=0.0, brillo=0.0):
    """Material mate que toma el color y la normal de los vértices."""
    m = bpy.data.materials.new(nombre)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    c, n = nt.nodes.new("ShaderNodeAttribute"), nt.nodes.new("ShaderNodeAttribute")
    c.attribute_name, n.attribute_name = "color_q", "normal_q"
    d, out = nt.nodes.new("ShaderNodeBsdfDiffuse"), nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(c.outputs["Color"], d.inputs["Color"])
    nt.links.new(n.outputs["Vector"], d.inputs["Normal"])
    sh = d.outputs[0]
    if luz:
        e, s = nt.nodes.new("ShaderNodeEmission"), nt.nodes.new("ShaderNodeAddShader")
        nt.links.new(c.outputs["Color"], e.inputs["Color"])
        e.inputs["Strength"].default_value = luz
        nt.links.new(sh, s.inputs[0]), nt.links.new(e.outputs[0], s.inputs[1])
        sh = s.outputs[0]
    nt.links.new(sh, out.inputs["Surface"])
    return m


def ruido(rng, forma, celdas):
    """Ruido suave 0..1 (suma de grillas al azar agrandadas)."""
    import cv2
    h, w = forma
    a, tot = np.zeros(forma, np.float32), 0.0
    for k, c in enumerate(celdas):
        g = rng.random((max(2, int(c * h / w)) + 1, c + 1)).astype(np.float32)
        p = 0.55 ** k
        a += p * cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)
        tot += p
    a /= tot
    lo, hi = np.percentile(a, [2, 98])
    return np.clip((a - lo) / (hi - lo), 0, 1)


def dentro(poly, x, y):
    r = np.zeros(x.shape, bool)
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[i - 1]
        if y1 == y2:
            continue
        r ^= ((y1 > y) != (y2 > y)) & (x < (x2 - x1) * (y - y1) / (y2 - y1) + x1)
    return r


def _mat0(o):
    return o.material_slots[0].material if getattr(o, "material_slots", None) and len(o.material_slots) else None


def _nombre(o):
    m = _mat0(o)
    return m.name if m else ""


def _color(m):
    """Color base. Las plantas de la casa de Abu usan otro nodo (con su color en «Color») o lo tienen dibujado: ahí, el color del visor."""
    nodos = list(m.node_tree.nodes) if m.node_tree else []
    for clave in ("Base Color", "Color"):
        for n in nodos:
            if clave in n.inputs and not n.inputs[clave].is_linked:
                c = np.array(n.inputs[clave].default_value[:3], np.float32)
                if c.max() > 0.02:
                    return c
    return np.array(m.diffuse_color[:3], np.float32)


def triangulos(o, dg):
    """Vértices, normales y triángulos del objeto ya con sus modificadores, en coordenadas del mundo."""
    e = o.evaluated_get(dg)
    me = e.to_mesh()
    me.calc_loop_triangles()
    V = np.empty(len(me.vertices) * 3, np.float32)
    me.vertices.foreach_get("co", V)
    NV = np.empty(len(me.vertices) * 3, np.float32)
    me.vertices.foreach_get("normal", NV)
    T = np.empty(len(me.loop_triangles) * 3, np.int32)
    me.loop_triangles.foreach_get("vertices", T)
    e.to_mesh_clear()
    M = np.array(o.matrix_world, np.float32)
    V = V.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]
    NV = NV.reshape(-1, 3) @ np.linalg.inv(M[:3, :3])
    NV /= np.maximum(np.linalg.norm(NV, axis=1, keepdims=True), 1e-9)
    T = T.reshape(-1, 3)
    return V, NV, T


class Piso:
    """Qué hay en cada punto del piso (pasto, camino u otra cosa) y a qué altura: se mide tirando rayos hacia abajo."""

    def __init__(s, suelo, camino):
        x0, x1, y0, y1 = ZONA
        s.nx, s.ny = int((x1 - x0) / PASO), int((y1 - y0) / PASO)
        s.tipo, s.z = np.zeros((s.ny, s.nx), np.uint8), np.zeros((s.ny, s.nx), np.float32)
        from mathutils import Vector
        from mathutils.bvhtree import BVHTree
        dg = bpy.context.evaluated_depsgraph_get()
        VV, TT, tt, k = [], [], [], 0            # todo lo que está a ras del piso, en un solo árbol de búsqueda
        for o in bpy.data.objects:
            if o.type != "MESH" or o.hide_render:
                continue
            e = o.evaluated_get(dg)
            M = o.matrix_world
            q = np.array([M @ Vector(c) for c in e.bound_box])
            if q[:, 2].min() > 0.5 or q[:, 2].max() < -0.9 or q[:, 0].max() < x0 or q[:, 0].min() > x1 or q[:, 1].max() < y0 or q[:, 1].min() > y1:
                continue
            V, _, T = triangulos(o, dg)
            T = T[V[T][:, :, 2].min(1) < 0.55]
            if not len(T):
                continue
            n = _nombre(o)
            VV.append(V), TT.append(T + k), tt.append(np.full(len(T), 1 if n.startswith(suelo) else 2 if n.startswith(camino) else 3, np.uint8))
            k += len(V)
        tt = np.concatenate(tt)
        bv = BVHTree.FromPolygons(np.concatenate(VV).tolist(), np.concatenate(TT).tolist(), all_triangles=True)
        abajo = Vector((0, 0, -1))
        for j in range(s.ny):
            y = y0 + (j + 0.5) * PASO
            for i in range(s.nx):
                p, _, q, _ = bv.ray_cast(Vector((x0 + (i + 0.5) * PASO, y, 0.55)), abajo, 2)
                if p is not None:
                    s.tipo[j, i], s.z[j, i] = tt[q], p.z

    def ij(s, x, y):
        return (np.clip(((y - ZONA[2]) / PASO).astype(int), 0, s.ny - 1), np.clip(((x - ZONA[0]) / PASO).astype(int), 0, s.nx - 1))


def dist_camara(cfg, x, y, z=0.0):
    d = np.full(np.shape(x), 1e9, np.float32)
    for v in cfg["vistas"].values():
        if v.get("res"):
            continue
        cx, cy, cz = v["loc"]
        d = np.minimum(d, np.sqrt((x - cx) ** 2 + (y - cy) ** 2 + (z - cz) ** 2))
    return d


def sembrar(rng, piso, cfg, dens, cerca=9.0, pot=1.35, tope=900000):
    """Puntos al azar en la zona: `dens` por unidad cuadrada cerca de alguna cámara y cada vez menos hacia el fondo."""
    x0, x1, y0, y1 = ZONA
    n = int(min(tope * 3, dens * (x1 - x0) * (y1 - y0)))
    x, y = rng.uniform(x0, x1, n).astype(np.float32), rng.uniform(y0, y1, n).astype(np.float32)
    d = dist_camara(cfg, x, y)
    k = rng.random(n) < np.minimum(1, (cerca / np.maximum(d, 1)) ** pot)
    return x[k], y[k], d[k]


def briznas(x, y, z, h, w, az, inc, c0, c1):
    """Briznas curvas de 3 triángulos; c0 color de la base, c1 de la punta. Devuelve V, T, color, normal."""
    n = len(x)
    ux, uy = np.cos(az), np.sin(az)             # ancho de la hoja
    lx, ly = -uy * inc * h, ux * inc * h        # hacia dónde se inclina
    V = np.empty((n, 5, 3), np.float32)
    V[:, 0] = np.stack([x - ux * w, y - uy * w, z], -1)
    V[:, 1] = np.stack([x + ux * w, y + uy * w, z], -1)
    V[:, 2] = np.stack([x - ux * w * 0.75 + 0.35 * lx, y - uy * w * 0.75 + 0.35 * ly, z + 0.58 * h], -1)
    V[:, 3] = np.stack([x + ux * w * 0.75 + 0.35 * lx, y + uy * w * 0.75 + 0.35 * ly, z + 0.58 * h], -1)
    V[:, 4] = np.stack([x + lx, y + ly, z + h], -1)
    T = (np.arange(n, dtype=np.int32)[:, None, None] * 5 + np.array([[0, 1, 3], [0, 3, 2], [2, 3, 4]], np.int32)).reshape(-1, 3)
    C = np.empty((n, 5, 3), np.float32)
    C[:, 0] = C[:, 1] = c0
    C[:, 2] = C[:, 3] = 0.45 * c0 + 0.55 * c1
    C[:, 4] = c1
    N = np.empty((n, 5, 3), np.float32)
    N[:] = np.stack([-uy * 0.22, ux * 0.22 - 0.12, np.full(n, 0.95)], -1)[:, None]
    return V.reshape(-1, 3), T, C.reshape(-1, 3), N.reshape(-1, 3)


def juntar(partes):
    V, T, C, N, k = [], [], [], [], 0
    for (v, t, c, n) in partes:
        V.append(v), T.append(t + k), C.append(c), N.append(n)
        k += len(v)
    return np.concatenate(V), np.concatenate(T), np.concatenate(C), np.concatenate(N)


# ------------------------------------------------------------------ pasto y tierra
def _plantilla_flor(petalos=6):
    """Margarita plana vista de arriba: centro + pétalos redondeados (x, y, qué parte es)."""
    vs, ts, pa = [], [], []
    for k in range(petalos):
        a = 2 * math.pi * k / petalos
        b = len(vs)
        for (r, da) in [(0.18, 0), (0.62, -0.36), (1.0, -0.22), (1.06, 0), (1.0, 0.22), (0.62, 0.36)]:
            vs.append((r * math.cos(a + da), r * math.sin(a + da), 0.0)), pa.append(0)
        ts += [(b, b + 1, b + 2), (b, b + 2, b + 3), (b, b + 3, b + 4), (b, b + 4, b + 5)]
    b = len(vs)
    vs.append((0, 0, 0.3)), pa.append(1)
    for k in range(8):
        vs.append((0.36 * math.cos(k * math.pi / 4), 0.36 * math.sin(k * math.pi / 4), 0.12)), pa.append(1)
    ts += [(b, b + 1 + k, b + 1 + (k + 1) % 8) for k in range(8)]
    return np.array(vs, np.float32), np.array(ts, np.int32), np.array(pa)


def _plantilla_trebol():
    vs, ts = [], []
    for k in range(3):
        a = 2 * math.pi * k / 3
        b = len(vs)
        for (r, da) in [(0.05, 0), (0.55, -0.55), (1.0, -0.4), (0.9, 0), (1.0, 0.4), (0.55, 0.55)]:
            vs.append((r * math.cos(a + da), r * math.sin(a + da), 0.1 * r))
        ts += [(b, b + 1, b + 2), (b, b + 2, b + 3), (b, b + 3, b + 4), (b, b + 4, b + 5)]
    return np.array(vs, np.float32), np.array(ts, np.int32), np.zeros(len(vs), int)


def estampar(pl, x, y, z, s, col, rng, normal=(0, -0.15, 0.98), zs=1.0):
    """Repite una plantilla en cada punto, girada al azar y de tamaño s. col: (n, partes, 3)."""
    P, T, pa = pl
    n, a = len(x), rng.uniform(0, 6.283, len(x))
    c, q = np.cos(a)[:, None], np.sin(a)[:, None]
    sx = np.broadcast_to(np.asarray(s, np.float32), (n,))[:, None]
    V = np.stack([x[:, None] + sx * (P[None, :, 0] * c - P[None, :, 1] * q), y[:, None] + sx * (P[None, :, 0] * q + P[None, :, 1] * c),
                  np.asarray(z)[:, None] + sx * zs * P[None, :, 2]], -1)
    TT = (np.arange(n, dtype=np.int32)[:, None, None] * len(P) + T[None]).reshape(-1, 3)
    C = col[:, pa]
    N = np.broadcast_to(np.array(normal, np.float32), V.shape)
    return V.reshape(-1, 3), TT, C.reshape(-1, 3), N.reshape(-1, 3)


def _bolita(seg=8, an=5):
    """Esferita de pocas caras (piedritas, bayas, copas lejanas): vértices = normales."""
    vs, ts = [(0, 0, 1.0)], []
    for j in range(1, an):
        f = math.pi * j / an
        vs += [(math.sin(f) * math.cos(2 * math.pi * k / seg), math.sin(f) * math.sin(2 * math.pi * k / seg), math.cos(f)) for k in range(seg)]
    vs.append((0, 0, -1.0))
    u = len(vs) - 1
    for k in range(seg):
        q = (k + 1) % seg
        ts.append((0, 1 + k, 1 + q)), ts.append((u, 1 + (an - 2) * seg + q, 1 + (an - 2) * seg + k))
        for j in range(an - 2):
            a, b = 1 + j * seg, 1 + (j + 1) * seg
            ts += [(a + k, b + k, b + q), (a + k, b + q, a + q)]
    return np.array(vs, np.float32), np.array(ts, np.int32)


def bolas(P, R, col, seg=8, an=5, oscuro=0.72):
    """Muchas bolitas: P (n,3) centros, R (n,3) radios, col (n,3). Más oscuras abajo."""
    B, T = _bolita(seg, an)
    n = len(P)
    V = P[:, None] + R[:, None] * B[None]
    N = B[None] / np.maximum(R[:, None], 1e-4)
    N = N / np.linalg.norm(N, axis=-1, keepdims=True)
    C = col[:, None] * (oscuro + (1 - oscuro) * (0.5 + 0.5 * B[None, :, 2:]))
    TT = (np.arange(n, dtype=np.int32)[:, None, None] * len(B) + T[None]).reshape(-1, 3)
    return V.reshape(-1, 3), TT, C.reshape(-1, 3), N.reshape(-1, 3)


def _imagen_suelo(nombre, A):
    h, w = A.shape[:2]
    im = bpy.data.images.new(nombre, w, h, float_buffer=True, is_data=True)
    im.pixels.foreach_set(np.dstack([A, np.ones((h, w), np.float32)]).astype(np.float32).ravel())
    im.update()
    im.pack()
    return im


def pintar_suelo(m, im):
    """El material del piso toma su color de la imagen de la zona (en metros del mundo)."""
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    for l_ in list(b.inputs["Base Color"].links):
        nt.links.remove(l_)
    g, mp, tx = nt.nodes.new("ShaderNodeNewGeometry"), nt.nodes.new("ShaderNodeMapping"), nt.nodes.new("ShaderNodeTexImage")
    x0, x1, y0, y1 = ZONA
    mp.inputs["Location"].default_value = (-x0 / (x1 - x0), -y0 / (y1 - y0), 0)
    mp.inputs["Scale"].default_value = (1 / (x1 - x0), 1 / (y1 - y0), 1)
    tx.image, tx.extension, tx.interpolation = im, "EXTEND", "Cubic"
    nt.links.new(g.outputs["Position"], mp.inputs[0]), nt.links.new(mp.outputs[0], tx.inputs[0])
    nt.links.new(tx.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Specular IOR Level"].default_value = 0.1


def _tonos_pasto(m):
    """Los dos verdes del pasto del tema (ya oscurecidos si es de noche)."""
    for n in m.node_tree.nodes:
        if n.type == "VALTORGB":
            return [np.array(e.color[:3], np.float32) for e in n.color_ramp.elements][:2]
    c = _color(m)
    return [c * 0.9, c * 1.08]


def cesped(tema, cfg, rng, noche):
    """Pasto corto y parejo donde pisan los personajes (≤ 0,05), más alto en los bordes; tréboles, margaritas y hojitas."""
    import cv2
    mg = [m for m in bpy.data.materials if m.name.startswith("grass")]
    if not mg:
        return None
    for o in list(bpy.data.objects):        # las matitas de tres conos se cambian por matas de verdad
        if o.type == "MESH" and _nombre(o).startswith("mata") and "(" not in _nombre(o)[4:5] or o.type == "MESH" and _nombre(o).startswith("mata("):
            bpy.data.objects.remove(o, do_unlink=True)
    P = Piso(("grass",), ("path", "camino"))
    a, b = _tonos_pasto(mg[0])
    gris = lambda c, k: c * (1 - k) + k * c.dot([0.3, 0.59, 0.11])  # noqa: E731
    a, b = gris(a, 0.05) * 0.98, gris(b, 0.05) * 1.10               # algo menos saturado que los personajes
    if noche:                               # el pasto a la luz de la luna tira al azul verdoso
        a, b = a * np.array([0.66, 0.98, 1.42], np.float32), b * np.array([0.70, 1.00, 1.28], np.float32)
    amar = b * np.array([1.22, 1.05, 0.70], np.float32)
    N1, N2 = ruido(rng, (P.ny, P.nx), (9, 21, 50)), ruido(rng, (P.ny, P.nx), (26, 60))
    f = N1[..., None]
    mapa = a * (1 - f) + b * f
    mapa = mapa * (1 - 0.22 * N2[..., None] ** 3) + amar * 0.22 * N2[..., None] ** 3
    # sombra suave alrededor de lo que está apoyado en el pasto
    sol = (P.tipo == 3).astype(np.float32)
    cerca = cv2.GaussianBlur(sol, (0, 0), 3.0)
    mapa *= (1 - 0.30 * np.clip(cerca * 1.5, 0, 1))[..., None]
    borde = np.ones(P.tipo.shape, np.float32)
    k = 30
    for q in range(k):                      # hacia el límite de la zona: el verde medio (lo que sigue es un solo color)
        w = q / k
        borde[q], borde[-1 - q] = np.minimum(borde[q], w), np.minimum(borde[-1 - q], w)
        borde[:, q], borde[:, -1 - q] = np.minimum(borde[:, q], w), np.minimum(borde[:, -1 - q], w)
    medio = (a + b) / 2
    mapa = mapa * borde[..., None] + medio * (1 - borde[..., None])
    mapa = mapa.astype(np.float32)
    im = _imagen_suelo("suelo_pasto", mapa * 0.90)
    for m in mg:
        pintar_suelo(m, im)
    # briznas
    poly = cfg["caminable"]
    lib = cv2.GaussianBlur((P.tipo == 1).astype(np.float32), (0, 0), 0.8)
    x, y, d = sembrar(rng, P, cfg, 620, cerca=7.0, pot=1.45)
    i = P.ij(x, y)
    k = (P.tipo[i] == 1) & (rng.random(len(x)) < np.clip(lib[i] * 1.6 - 0.1, 0.25, 1))
    x, y, d = x[k], y[k], d[k]
    i = P.ij(x, y)
    adentro = dentro(poly, x, y)
    lejos = np.clip((d - 7) / 20, 0, 1)
    h = np.where(adentro, rng.uniform(0.026, 0.050, len(x)), rng.uniform(0.045, 0.10, len(x)) * (1 + 0.8 * lejos))
    w = (0.0078 + 0.0013 * np.maximum(0, d - 5)) * rng.uniform(0.8, 1.25, len(x))
    az, inc = rng.uniform(-1.1, 1.1, len(x)), rng.uniform(-0.9, 0.9, len(x))
    base = mapa[i]
    v = rng.uniform(-1, 1, len(x))[:, None] * np.clip((d - 3) / 9, 0.40, 1.0)[:, None]      # cerca de la cámara, parejo
    c1 = base * (1.10 + 0.15 * v) * np.where(rng.random(len(x)) < 0.10, 1.0, 0.0)[:, None] * np.array([1.06, 1.02, 0.92], np.float32) + 0
    liso = base * (1.06 + 0.16 * v)
    c1 = np.where(c1 > 0, c1, liso)
    partes = [briznas(x, y, P.z[i] - 0.004, h, w, az, inc, base * 0.84, c1)]
    n_br = len(x)
    # matas altas: fuera de donde se camina, junto a las cosas y al borde del camino
    cam = cv2.GaussianBlur((P.tipo == 2).astype(np.float32), (0, 0), 2.5)
    alto_ = cv2.GaussianBlur(((P.tipo == 3) & (P.z > 0.16)).astype(np.float32), (0, 0), 3.0)   # al pie de lo que tiene altura; no junto a pisos ni manteles
    bajo_ = cv2.dilate(((P.tipo == 3) & (P.z <= 0.16) & (P.z > 0.02)).astype(np.uint8), np.ones((9, 9), np.uint8))
    x, y, d = sembrar(rng, P, cfg, 5.0, cerca=12, pot=0.7)
    i = P.ij(x, y)
    ad = dentro(poly, x, y)
    pr = np.where(ad, 0.0, 0.35) + 0.9 * np.clip(alto_[i] * 3.0, 0, 1) * (bajo_[i] == 0) + 0.25 * np.clip(cam[i] * 2, 0, 1) * (~ad)
    k = (P.tipo[i] == 1) & (rng.random(len(x)) < pr)
    x, y, d = x[k], y[k], d[k]
    q = 18
    X, Y, D = np.repeat(x, q), np.repeat(y, q), np.repeat(d, q)
    i = P.ij(X, Y)
    r, t = 0.075 * np.sqrt(rng.random(len(X))) * (1 + D / 30), rng.uniform(0, 6.283, len(X))
    hh = np.repeat(rng.uniform(0.13, 0.26, len(x)), q) * rng.uniform(0.6, 1.1, len(X))
    base = mapa[i]
    az = t + math.pi / 2
    partes.append(briznas(X + r * np.cos(t), Y + r * np.sin(t), P.z[i] - 0.01, hh, 0.010 + 0.0008 * D, az, -rng.uniform(0.2, 0.75, len(X)),
                          base * 0.60, base * (1.12 + 0.16 * rng.uniform(-1, 1, len(X))[:, None])))
    # tréboles en manchones y margaritas
    x, y, d = sembrar(rng, P, cfg, 60, cerca=7, pot=1.2)
    i = P.ij(x, y)
    N3 = ruido(rng, (P.ny, P.nx), (30, 70))
    k = (P.tipo[i] == 1) & (N3[i] > 0.74)
    x, y, d = x[k], y[k], d[k]
    i = P.ij(x, y)
    col = (mapa[i] * np.array([0.72, 0.98, 0.80], np.float32) * rng.uniform(0.9, 1.15, len(x))[:, None])[:, None]
    partes.append(estampar(_plantilla_trebol(), x, y, P.z[i] + rng.uniform(0.028, 0.046, len(x)), rng.uniform(0.022, 0.034, len(x)) * (1 + 0.02 * d), col, rng))
    x, y, d = sembrar(rng, P, cfg, 9, cerca=10, pot=0.5)
    i = P.ij(x, y)
    N4 = ruido(rng, (P.ny, P.nx), (24, 55))
    ad = dentro(poly, x, y)
    k = (P.tipo[i] == 1) & (N4[i] > np.where(ad, 0.78, 0.58))
    x, y, d = x[k], y[k], d[k]
    i = P.ij(x, y)
    tin = np.array([0.46, 0.55, 0.95], np.float32) if noche else np.ones(3, np.float32)
    pet = np.array([lin(c) * tin for c in [(255, 255, 250), (255, 255, 250), (255, 232, 130), (255, 196, 216), (214, 198, 255)]], np.float32)[rng.integers(0, 5, len(x))]
    cen = np.broadcast_to(lin((255, 200, 60)) * tin, pet.shape)
    partes.append(estampar(_plantilla_flor(), x, y, P.z[i] + 0.045, rng.uniform(0.032, 0.050, len(x)) * (1 + 0.025 * d), np.stack([pet, cen], 1), rng, zs=0.5))
    malla_np("cesped", *juntar(partes), mat_color("cesped_q", 0.03))
    print(f"césped: {n_br} briznas, {len(x)} margaritas", flush=True)
    return P, mapa


def tierra(P, cfg, rng, noche):
    """Camino: textura de tierra, orilla más oscura, piedritas y huellitas."""
    ms = [m for m in bpy.data.materials if m.name.startswith(("path", "camino"))]
    if not ms or P is None:
        return
    import cv2
    c = _color(ms[0])
    ad = cv2.distanceTransform((P.tipo == 2).astype(np.uint8), cv2.DIST_L2, 5) * PASO   # distancia al borde del camino
    for m in ms:
        nt = m.node_tree
        b = nt.nodes["Principled BSDF"]
        g = nt.nodes.new("ShaderNodeNewGeometry")
        n1, n2 = nt.nodes.new("ShaderNodeTexNoise"), nt.nodes.new("ShaderNodeTexNoise")
        n1.inputs["Scale"].default_value, n1.inputs["Detail"].default_value = 0.9, 3
        n2.inputs["Scale"].default_value, n2.inputs["Detail"].default_value = 16, 4
        su = nt.nodes.new("ShaderNodeMath")
        su.operation = "MULTIPLY_ADD"
        su.inputs[1].default_value = 0.65
        pr = nt.nodes.new("ShaderNodeMath")
        pr.operation = "MULTIPLY"
        pr.inputs[1].default_value = 0.35
        for n in (n1, n2):
            nt.links.new(g.outputs["Position"], n.inputs["Vector"])
        nt.links.new(n2.outputs["Fac"], pr.inputs[0])
        nt.links.new(n1.outputs["Fac"], su.inputs[0]), nt.links.new(pr.outputs[0], su.inputs[2])
        ra = nt.nodes.new("ShaderNodeValToRGB")
        ra.color_ramp.elements[0].position, ra.color_ramp.elements[1].position = 0.34, 0.66
        ra.color_ramp.elements[0].color = (*(c * np.array([0.74, 0.66, 0.55])), 1)
        ra.color_ramp.elements[1].color = (*(c * np.array([0.98, 0.95, 0.90])), 1)
        nt.links.new(su.outputs[0], ra.inputs["Fac"]), nt.links.new(ra.outputs["Color"], b.inputs["Base Color"])
        bp = nt.nodes.new("ShaderNodeBump")
        bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 0.35, 0.03
        nt.links.new(n2.outputs["Fac"], bp.inputs["Height"]), nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
        b.inputs["Specular IOR Level"].default_value = 0.1
    x, y, d = sembrar(rng, P, cfg, 70, cerca=9, pot=0.9)
    i = P.ij(x, y)
    pr = np.where(ad[i] < 0.22, 0.55, 0.05)
    k = (P.tipo[i] == 2) & (rng.random(len(x)) < pr)
    x, y, d, b = x[k], y[k], d[k], ad[i][k]
    r = rng.uniform(0.012, 0.034, len(x)) * np.where(b < 0.22, 1.35, 0.8) * (1 + 0.02 * d)
    R = np.stack([r, r * rng.uniform(0.7, 1, len(x)), np.minimum(r * 0.6, 0.022)], -1)
    g = c.mean()
    tono = np.stack([c * 0.62, c * 0.80, np.array([g, g, g * 1.06], np.float32) * 0.9, np.array([g, g, g], np.float32) * 0.62, c * 1.0])
    col = tono[rng.integers(0, 5, len(x))]
    malla_np("piedritas", *bolas(np.stack([x, y, P.z[P.ij(x, y)] + 0.002], -1), R, col.astype(np.float32)), mat_color("piedritas_q", 0.02))


# ------------------------------------------------------------------ hojas sobre las copas, los arbustos y los pinos
REDONDAS = ("copa", "arb(", "arbv", "bosq", "leaves", "bush", "kcopa", "jcopa")
PINOS = ("pino", "pine(")


def _superficie(o, dg, rng, n):
    """n puntos al azar sobre la superficie del objeto, con su normal."""
    V, NV, T = triangulos(o, dg)
    A = np.linalg.norm(np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]), axis=1) / 2
    area = float(A.sum())
    n = int(n(area)) if callable(n) else n
    k = rng.choice(len(T), n, p=A / A.sum())
    u, v = rng.random(n), rng.random(n)
    f = u + v > 1
    u[f], v[f] = 1 - u[f], 1 - v[f]
    u, v = u[:, None].astype(np.float32), v[:, None].astype(np.float32)
    a, b, c = T[k].T
    Q = V[a] * (1 - u - v) + V[b] * u + V[c] * v
    N = NV[a] * (1 - u - v) + NV[b] * u + NV[c] * v
    return Q, N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)


def _hojas(Q, N, L, dirn, col, rng, ancho=0.42, normal=None):
    """Hojita de 6 vértices con nervadura (dos mitades apenas plegadas) en cada punto Q, apuntando a dirn."""
    n = len(Q)
    d = dirn / np.maximum(np.linalg.norm(dirn, axis=1, keepdims=True), 1e-9)
    s = np.cross(d, N)
    s /= np.maximum(np.linalg.norm(s, axis=1, keepdims=True), 1e-9)
    up = np.cross(s, d)
    L = L[:, None]
    P = [(0, 0, 0), (0.38, -1, 0.10), (0.38, 1, 0.10), (0.42, 0, -0.02), (0.78, -0.62, 0.02), (0.78, 0.62, 0.02), (1.06, 0, -0.16)]
    V = np.stack([Q + L * (a * d + b * ancho * s + c * up) for a, b, c in P], 1)
    T = np.array([[0, 1, 3], [0, 3, 2], [1, 4, 3], [3, 4, 6], [2, 3, 5], [3, 6, 5]], np.int32)
    TT = (np.arange(n, dtype=np.int32)[:, None, None] * 7 + T[None]).reshape(-1, 3)
    C = col[:, None] * np.array([0.78, 1.0, 0.95, 0.86, 1.05, 1.0, 1.10], np.float32)[None, :, None]
    NN = (N if normal is None else normal)[:, None] + 0.22 * np.array([0, -1, 1, 0, -1, 1, 0], np.float32)[None, :, None] * s[:, None]
    return V.reshape(-1, 3), TT, C.reshape(-1, 3), np.asarray(NN, np.float32).reshape(-1, 3)


def follaje(cfg, rng):
    """Miles de hojitas sobre cada copa, arbusto y pino; lo de adentro queda más oscuro (sombra entre las hojas)."""
    dg = bpy.context.evaluated_depsgraph_get()
    R_, P_ = [], []
    for o in bpy.data.objects:
        if o.type != "MESH":
            continue
        n = _nombre(o)
        if n.startswith(REDONDAS):
            R_.append(o)
        elif n.startswith(PINOS):
            P_.append(o)
    if not R_ and not P_:
        return
    cen = np.array([o.matrix_world.translation for o in R_], np.float32).reshape(-1, 3)
    rad = np.array([o.scale for o in R_], np.float32).reshape(-1, 3)
    fru = [o for o in bpy.data.objects if o.type == "MESH" and _nombre(o).startswith(("plfr", "arbf", "arbc", "baya", "fruit", "berry"))]
    fc = np.array([o.matrix_world.translation for o in fru], np.float32).reshape(-1, 3)
    fr = np.array([max(o.scale) for o in fru], np.float32)
    partes, usados = [], {}
    for j, o in enumerate(R_):
        m = _mat0(o)
        d = float(dist_camara(cfg, *cen[j][:2], cen[j][2])) - float(rad[j].max())
        if d > 60:
            continue
        L0 = float(np.clip(0.0105 * d, 0.085, 0.34)) * min(1.0, 0.45 + 0.55 * float(rad[j].max()))
        Q, N = _superficie(o, dg, rng, lambda ar: min(26000, ar / (L0 * L0 * 0.45) * 1.9))
        k = N[:, 2] > -0.75
        cerca = np.where(np.linalg.norm(cen - cen[j], axis=1) < rad.max(1) + rad[j].max())[0]
        prof = np.full(len(Q), 9.0, np.float32)     # qué tan hundido está entre las otras bolas de la copa
        for q in cerca:
            if q == j or _nombre(R_[q])[:4] != m.name[:4]:
                continue
            e = np.linalg.norm((Q - cen[q]) / rad[q], axis=1)
            k &= e > 0.93
            prof = np.minimum(prof, e - 0.93)
        for q in np.where(np.linalg.norm(fc - cen[j], axis=1) < rad[j].max() * 1.3 + fr)[0] if len(fc) else ():   # las frutas y flores quedan a la vista
            k &= np.linalg.norm(Q - fc[q], axis=1) > fr[q] * 1.15 + L0 * 0.75
        Q, N, prof = Q[k], N[k], prof[k]
        n = len(Q)
        if not n:
            continue
        base = usados.setdefault(m.name, _color(m).copy())
        al = np.clip((Q[:, 2] - cen[j][2]) / rad[j][2], -1, 1)
        ton = (0.82 + 0.20 * al) * (0.62 + 0.38 * np.clip(prof / 0.28, 0, 1)) * rng.uniform(0.84, 1.16, n)
        col = base[None] * ton[:, None]
        calid = (rng.random(n) < 0.22)[:, None] * np.array([0.16, 0.05, -0.12], np.float32)
        col = np.clip(col * (1 + calid), 0, 1)
        azar = rng.normal(0, 1, (n, 3)).astype(np.float32)
        tan = azar - N * (azar * N).sum(1, keepdims=True)
        tan /= np.linalg.norm(tan, axis=1, keepdims=True)
        dirn = tan * 0.85 + N * rng.uniform(0.15, 0.75, n)[:, None] + np.array([0, 0, -0.35], np.float32)
        Ns = (Q - cen[j]) / rad[j]
        Ns /= np.linalg.norm(Ns, axis=1, keepdims=True)
        partes.append(_hojas(Q - 0.01 * N, N, L0 * rng.uniform(0.75, 1.25, n).astype(np.float32), dirn, col, rng, normal=0.72 * Ns + 0.28 * N))
    for o in P_:                                  # pinos: agujas anchas que caen sobre cada piso
        m = _mat0(o)
        p = o.matrix_world.translation
        d = float(dist_camara(cfg, p.x, p.y, p.z))
        if d > 60:
            continue
        L0 = float(np.clip(0.0125 * d, 0.12, 0.42))
        Q, N = _superficie(o, dg, rng, lambda ar: min(14000, ar / (L0 * L0 * 0.30) * 1.6))
        k = N[:, 2] > -0.2
        Q, N = Q[k], N[k]
        n = len(Q)
        base = usados.setdefault(m.name, _color(m).copy())
        z0, z1 = Q[:, 2].min(), Q[:, 2].max()
        al = (Q[:, 2] - z0) / max(1e-3, z1 - z0)
        col = np.clip(base[None] * ((0.98 - 0.34 * al ** 1.5) * rng.uniform(0.82, 1.18, n))[:, None], 0, 1)
        az = rng.normal(0, 0.28, (n, 3)).astype(np.float32)
        dirn = N * np.array([1, 1, 0], np.float32) * 0.75 + np.array([0, 0, -0.62], np.float32) + az
        partes.append(_hojas(Q, N, L0 * rng.uniform(0.8, 1.2, n).astype(np.float32), dirn, col, rng, ancho=0.26, normal=N + np.array([0, 0, 0.35], np.float32)))
    for nm, c in usados.items():                  # lo de adentro, oscuro
        b = bpy.data.materials[nm].node_tree.nodes.get("Principled BSDF")
        if b is None:
            continue
        b.inputs["Base Color"].default_value = [*(c * 0.52), 1]
        b.inputs["Specular IOR Level"].default_value = 0.0
    if partes:
        q = juntar(partes)
        malla_np("hojas", *q, mat_color("hojas_q", 0.13 if not NOCHE[0] else 0.05), sombra=False, profundidad=True)
        print("hojitas:", len(q[1]) // 6, flush=True)


# ------------------------------------------------------------------ materiales con textura: corteza, lomas, madera, nieve, arena
def _ramp(nt, fac, c0, c1, p0=0.35, p1=0.65):
    ra = nt.nodes.new("ShaderNodeValToRGB")
    ra.color_ramp.elements[0].position, ra.color_ramp.elements[1].position = p0, p1
    ra.color_ramp.elements[0].color, ra.color_ramp.elements[1].color = (*c0, 1), (*c1, 1)
    nt.links.new(fac, ra.inputs["Fac"])
    return ra


def _ruido_nodo(nt, escala, vec="Object", estira=(1, 1, 1), detalle=3, dist=0.0):
    if vec == "Position":
        v = nt.nodes.new("ShaderNodeNewGeometry").outputs["Position"]
    else:
        v = nt.nodes.new("ShaderNodeTexCoord").outputs[vec]
    mp, no = nt.nodes.new("ShaderNodeMapping"), nt.nodes.new("ShaderNodeTexNoise")
    mp.inputs["Scale"].default_value = estira
    no.inputs["Scale"].default_value, no.inputs["Detail"].default_value, no.inputs["Distortion"].default_value = escala, detalle, dist
    nt.links.new(v, mp.inputs[0]), nt.links.new(mp.outputs[0], no.inputs["Vector"])
    return no


def _relieve(nt, b, alto, fuerza, dist):
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = fuerza, dist
    nt.links.new(alto, bp.inputs["Height"]), nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])


def texturas():
    for m in list(bpy.data.materials):
        if not m.node_tree or "Principled BSDF" not in m.node_tree.nodes:
            continue
        nt, n = m.node_tree, m.name
        b = nt.nodes["Principled BSDF"]
        if b.inputs["Base Color"].is_linked:
            continue
        c = _color(m)
        if n.startswith(("tronco", "trunk")) and not n.startswith("tronc("):   # corteza: estrías a lo largo
            no = _ruido_nodo(nt, 2.6, "Position", (2.6, 2.6, 0.42), 4, 0.6)
            ra = _ramp(nt, no.outputs["Fac"], c * np.array([0.50, 0.44, 0.42]), c * 1.16, 0.38, 0.60)
            nt.links.new(ra.outputs["Color"], b.inputs["Base Color"])
            _relieve(nt, b, no.outputs["Fac"], 0.8, 0.12)
        elif n.startswith("hill"):                                          # lomas: manchones suaves
            no = _ruido_nodo(nt, 0.28, "Position", (1, 1, 2.2), 4)
            ra = _ramp(nt, no.outputs["Fac"], c * np.array([0.84, 0.90, 0.88]), np.minimum(c * 1.07, 1), 0.36, 0.64)
            nt.links.new(ra.outputs["Color"], b.inputs["Base Color"])
            if b.inputs["Emission Strength"].default_value:
                nt.links.new(ra.outputs["Color"], b.inputs["Emission Color"])
        elif n.startswith("tabla") and not n.startswith("tablab"):          # piso de tablas: veta a lo largo
            no = _ruido_nodo(nt, 1.0, "Position", (0.55, 9.0, 1), 4, 0.9)
            ra = _ramp(nt, no.outputs["Fac"], c * np.array([0.86, 0.82, 0.76]), np.minimum(c * 1.05, 1), 0.36, 0.62)
            nt.links.new(ra.outputs["Color"], b.inputs["Base Color"])
        elif n.startswith(("tablab", "huem", "madb", "fence", "sfence")):
            no = _ruido_nodo(nt, 2.2, "Position", (2.0, 2.0, 2.0), 4, 1.5)
            ra = _ramp(nt, no.outputs["Fac"], c * np.array([0.80, 0.75, 0.68]), np.minimum(c * 1.06, 1), 0.38, 0.62)
            nt.links.new(ra.outputs["Color"], b.inputs["Base Color"])
        elif n.startswith(("roca", "pied", "rock")):
            no = _ruido_nodo(nt, 1.7, "Position", (1, 1, 1.5), 2)
            ra = _ramp(nt, no.outputs["Fac"], c * np.array([0.72, 0.72, 0.80]), np.minimum(c * 1.10, 1), 0.36, 0.64)
            nt.links.new(ra.outputs["Color"], b.inputs["Base Color"])
            _relieve(nt, b, no.outputs["Fac"], 0.5, 0.06)
        elif n in ("mar0", "mar1", "mar2"):                                 # mar: brillos alargados
            no = _ruido_nodo(nt, 0.8, "Position", (0.22, 1.5, 1), 4, 0.5)
            ra = _ramp(nt, no.outputs["Fac"], c * np.array([0.78, 0.90, 0.95]), np.minimum(c * 1.10 + 0.05 * c.max(), 1), 0.38, 0.64)
            nt.links.new(ra.outputs["Color"], b.inputs["Base Color"]), nt.links.new(ra.outputs["Color"], b.inputs["Emission Color"])
        elif n.startswith("snowg"):
            no = _ruido_nodo(nt, 0.7, "Position", (1, 1, 1), 3)
            ra = _ramp(nt, no.outputs["Fac"], c * np.array([0.86, 0.92, 1.0]), c, 0.34, 0.62)
            nt.links.new(ra.outputs["Color"], b.inputs["Base Color"])
            n2 = _ruido_nodo(nt, 2.2, "Position", (1, 1, 1), 5)
            _relieve(nt, b, n2.outputs["Fac"], 0.45, 0.10)
        elif n.startswith("snowpath"):
            no = _ruido_nodo(nt, 3.2, "Position", (1, 1, 1), 5)
            ra = _ramp(nt, no.outputs["Fac"], c * np.array([0.84, 0.90, 1.0]), np.minimum(c * 1.03, 1), 0.36, 0.62)
            nt.links.new(ra.outputs["Color"], b.inputs["Base Color"])
            _relieve(nt, b, no.outputs["Fac"], 0.8, 0.10)


def lomas_vida(rng, noche, nieve):
    """Arbolitos lejanos sobre las lomas del fondo, del color de cada loma (perspectiva de aire)."""
    partes = []
    for o in list(bpy.data.objects):
        n = _nombre(o)
        if o.type != "MESH" or not n.startswith("hill"):
            continue
        cx, cy, cz = o.location
        sx, sy, sz = o.scale
        if max(sx, sy) < 9:
            continue
        m = _mat0(o)
        c = _color(m)
        g = int(0.16 * max(sx, sy)) + 2                      # montecitos: grupos de árboles juntos
        gt, ge = rng.uniform(-0.8, 0.8, g), rng.uniform(0.12, 0.88, g)
        q = rng.integers(5, 12, g)
        t = np.clip(np.repeat(gt, q) + rng.normal(0, 1.5 / max(sx, sy), q.sum()), -0.95, 0.95)          # a lo ancho
        e = np.clip(np.repeat(ge, q) + rng.normal(0, 0.05, q.sum()), 0.04, 0.96)                       # altura en la ladera
        k = len(t)
        lado = np.sign(-cx) if sx < sy else -1.0
        hz = np.sqrt(np.maximum(0, 1 - t ** 2))
        z = cz + sz * hz * np.sin(e * math.pi / 2)
        prof = hz * np.cos(e * math.pi / 2)
        if sx < sy:
            x, y = cx + lado * sx * prof, cy + sy * t
        else:
            x, y = cx + sx * t, cy - sy * prof
        dist = np.hypot(x, y + 10)
        al = rng.uniform(0.6, 1.05, k) * np.clip(dist / 45, 0.6, 1.5) * 0.92
        aire = np.clip((dist - 45) / 90, 0, 0.22)[:, None]
        cielo = lin((60, 80, 150)) * 0.5 if noche else lin((176, 218, 250))
        cc = c[None] * np.stack([rng.uniform(0.50, 0.70, k), rng.uniform(0.70, 0.88, k), rng.uniform(0.50, 0.68, k)], -1)
        if nieve:
            cc = lin((92, 160, 140)) * (np.array([0.42, 0.5, 0.78]) if noche else 1) * np.ones((k, 1))
        cc = (cc * (1 - aire) + cielo * aire).astype(np.float32)
        z0 = z - 0.25 * al
        if nieve:                                            # pinitos
            for (dz, r, hh) in [(0.35, 0.50, 0.55), (0.85, 0.36, 0.5), (1.25, 0.20, 0.42)]:
                P = np.stack([x, y, z0 + dz * al], -1)
                partes.append(bolas(P.astype(np.float32), np.stack([r * al, r * al, hh * al], -1).astype(np.float32), cc, 10, 6))
            continue
        for (dx, dz, r) in [(0, 0.42, 0.66), (-0.38, 0.22, 0.44), (0.40, 0.20, 0.46), (0.08, 0.82, 0.44)]:
            P = np.stack([x + (dx * al if sx >= sy else 0), y + (dx * al if sx < sy else 0), z0 + dz * al], -1)
            q = (r * al * rng.uniform(0.85, 1.15, k))[:, None] * np.array([1, 1, 0.95])
            P, q, cb = P.astype(np.float32), q.astype(np.float32), cc * (1 + 0.10 * dz)
            partes.append(bolas(P, q * 0.93, cb * 0.6, 12, 8, 0.66))
            h = 46                                           # hojitas solo del lado que se ve
            N = rng.normal(0, 1, (k * h, 3)).astype(np.float32)
            N /= np.linalg.norm(N, axis=1, keepdims=True)
            ve = np.repeat(np.stack([-P[:, 0], -10 - P[:, 1], np.full(k, 12.0)], -1), h, 0)
            N *= np.where((N * ve).sum(1) < 0, -1, 1)[:, None]
            Q, R = np.repeat(P, h, 0) + N * np.repeat(q, h, 0), np.repeat(al, h)
            tan = rng.normal(0, 1, N.shape).astype(np.float32)
            dirn = tan - N * (tan * N).sum(1, keepdims=True) * 0.6 + np.array([0, 0, -0.5], np.float32)
            col = np.repeat(cb, h, 0) * ((0.80 + 0.24 * N[:, 2]) * rng.uniform(0.84, 1.16, len(N)))[:, None]
            partes.append(_hojas(Q, N, (0.25 * R * rng.uniform(0.8, 1.2, len(R))).astype(np.float32), dirn, col.astype(np.float32), rng, ancho=0.45))
    if partes:
        malla_np("arbolitos", *juntar(partes), mat_color("arbolitos_q", 0.10), profundidad=True)


# ------------------------------------------------------------------ cielo: nubes, sol y luna
def nube(cx, cy, z, ancho, sd, m):
    """Nube de dibujo: bolas de distinto tamaño fundidas en una sola malla, con la base plana."""
    import bmesh
    rng = np.random.default_rng(sd)
    bm = bmesh.new()
    from mathutils import Matrix
    k = int(rng.integers(6, 9))
    B = []
    for i in range(k):
        t = (i + 0.5) / k * 2 - 1
        r = ancho * (0.17 + 0.17 * (1 - t * t) ** 0.8) * rng.uniform(0.85, 1.12)
        B.append((t * ancho * 0.82, rng.uniform(-0.12, 0.12) * ancho, r * 0.45, r))
    for _ in range(4):
        t = rng.uniform(-0.45, 0.45)
        r = ancho * rng.uniform(0.17, 0.27)
        B.append((t * ancho, rng.uniform(-0.12, 0.05) * ancho, ancho * rng.uniform(0.24, 0.42) * (1 - t * t), r))
    for _ in range(5):
        t = rng.uniform(-0.75, 0.75)
        r = ancho * rng.uniform(0.12, 0.17)
        B.append((t * ancho, -rng.uniform(0.12, 0.28) * ancho, ancho * rng.uniform(0.05, 0.30) * (1 - t * t), r))
    for (x, y, h, r) in B:
        bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=14, radius=r, matrix=Matrix.Translation((x, y, h)))
    base = -0.02 * ancho
    for v in bm.verts:
        if v.co.z < base:
            v.co.z = base + (v.co.z - base) * 0.16
    me = bpy.data.meshes.new("nube")
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new("nube", me)
    bpy.context.scene.collection.objects.link(o)
    o.location = (cx, cy, z)
    re = o.modifiers.new("r", "REMESH")
    re.mode, re.voxel_size, re.use_smooth_shade = "VOXEL", ancho * 0.026, True
    su = o.modifiers.new("s", "SMOOTH")
    su.factor, su.iterations = 0.5, 9
    me.materials.append(m)
    o.visible_shadow = False
    return o


def mat_nube(noche, tarde):
    """La luz de la nube sale de hacia dónde mira cada punto: blanca arriba, celeste o lila abajo."""
    m = bpy.data.materials.new("nubeq")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    g, sp, mr = nt.nodes.new("ShaderNodeNewGeometry"), nt.nodes.new("ShaderNodeSeparateXYZ"), nt.nodes.new("ShaderNodeVectorMath")
    mr.operation = "DOT_PRODUCT"
    mr.inputs[1].default_value = (0.38, -0.30, 0.87)
    nt.links.new(g.outputs["Normal"], mr.inputs[0])
    C = [(0.0, (62, 70, 128)), (0.55, (88, 100, 168)), (1.0, (140, 154, 218))] if noche else \
        [(0.0, (226, 150, 170)), (0.5, (255, 204, 180)), (1.0, (255, 242, 220))] if tarde else \
        [(0.0, (176, 204, 240)), (0.5, (228, 240, 255)), (1.0, (255, 255, 255))]
    ra = nt.nodes.new("ShaderNodeValToRGB")
    ra.color_ramp.elements.new(0.5)
    for e, (p, c) in zip(ra.color_ramp.elements, C):
        e.position, e.color = p, (*lin(c), 1)
    mm = nt.nodes.new("ShaderNodeMapRange")
    mm.inputs[1].default_value, mm.inputs[2].default_value = -0.75, 0.85
    nt.links.new(mr.outputs["Value"], mm.inputs[0]), nt.links.new(mm.outputs[0], ra.inputs["Fac"])
    e, out = nt.nodes.new("ShaderNodeEmission"), nt.nodes.new("ShaderNodeOutputMaterial")
    e.inputs["Strength"].default_value = 0.81          # la exposición de la escena (+0,3) lo lleva a 1
    nt.links.new(ra.outputs["Color"], e.inputs["Color"]), nt.links.new(e.outputs[0], out.inputs["Surface"])
    return m


def nubes(tema, noche, tarde):
    """Cambia las nubes de metabolas por nubes esponjosas, distintas en cada tema; mismas zonas del cielo."""
    viejas = [o for o in bpy.data.objects if o.type == "META" and _nombre(o).startswith("cloud")]
    if not viejas:
        return
    for o in viejas:
        bpy.data.objects.remove(o, do_unlink=True)
    lugar = tema.replace("noche_", "").replace("_noche", "").replace("_tarde", "").replace("_dinos", "").replace("night", "meadow")
    sd = zlib.crc32(lugar.encode()) % 1000
    rng = np.random.default_rng(sd)
    m = mat_nube(noche, tarde)
    atras = 74 if "valle" in tema else 62                  # en el valle, detrás del volcán
    L = [(-21, 1.0), (-4, 0.62), (11, 0.85), (27, 1.05), (-38, 0.9), (44, 0.9)]
    for k, (x, e) in enumerate(L):
        nube(x * atras / 50 + rng.uniform(-4, 4), atras + rng.uniform(-4, 4), atras * (0.155 + 0.10 * ((k * 0.618 + sd * 0.13) % 1.0) + 0.02 * rng.random()), 7.4 * e * rng.uniform(0.85, 1.15) * atras / 62, sd + k, m)
    for l_ in (-1, 1):                                     # para las vistas de los costados
        for k in range(3):
            o = nube(l_ * 62, -24 + 26 * k + rng.uniform(-5, 5), rng.uniform(11, 18), 6.4 * rng.uniform(0.8, 1.2), sd + 20 + k + 5 * l_, m)
            o.rotation_euler = (0, 0, -l_ * math.pi / 2)


def halo(loc, r, col, fuerza, pot):
    """Resplandor redondo que se deshace hacia afuera: una esfera más transparente cuanto más de costado se la mira."""
    m = bpy.data.materials.new("haloq")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    lw, pw, mu = nt.nodes.new("ShaderNodeLayerWeight"), nt.nodes.new("ShaderNodeMath"), nt.nodes.new("ShaderNodeMath")
    lw.inputs["Blend"].default_value = 0.5
    iv = nt.nodes.new("ShaderNodeMath")
    iv.operation, pw.operation, mu.operation = "SUBTRACT", "POWER", "MULTIPLY"
    iv.inputs[0].default_value, pw.inputs[1].default_value, mu.inputs[1].default_value = 1.0, pot, fuerza
    nt.links.new(lw.outputs["Facing"], iv.inputs[1]), nt.links.new(iv.outputs[0], pw.inputs[0]), nt.links.new(pw.outputs[0], mu.inputs[0])
    e, t, mx, out = (nt.nodes.new("ShaderNode" + n) for n in ("Emission", "BsdfTransparent", "MixShader", "OutputMaterial"))
    e.inputs["Color"].default_value, e.inputs["Strength"].default_value = (*lin(col), 1), 0.81
    nt.links.new(mu.outputs[0], mx.inputs[0]), nt.links.new(t.outputs[0], mx.inputs[1]), nt.links.new(e.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs["Surface"])
    m.surface_render_method, m.use_backface_culling = "BLENDED", True
    o = S.sph(loc, (r,) * 3, m, 64)
    o.visible_shadow = False
    SIN_PROFUNDIDAD.append(o)
    return o


def _degrade_astro(m, centro, borde):
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.5
    ra = _ramp(nt, lw.outputs["Facing"], lin(centro), lin(borde), 0.15, 0.95)
    b.inputs["Base Color"].default_value = (0, 0, 0, 1)
    b.inputs["Specular IOR Level"].default_value = 0
    nt.links.new(ra.outputs["Color"], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = 0.81


def astros(tarde):
    for o in list(bpy.data.objects):
        n = _nombre(o)
        if o.type != "MESH" or not n.startswith(("sunball", "moon")):
            continue
        r = o.scale[0]
        if n.startswith("sunball"):
            if tarde:
                _degrade_astro(_mat0(o), (255, 226, 140), (255, 150, 84))
                halo(o.location, r * 3.2, (255, 184, 120), 0.75, 3.0), halo(o.location, r * 1.5, (255, 206, 130), 0.6, 1.6)
            else:
                _degrade_astro(_mat0(o), (255, 246, 170), (255, 206, 74))
                halo(o.location, r * 3.4, (255, 250, 214), 0.6, 4.0), halo(o.location, r * 1.45, (255, 238, 150), 0.6, 1.6)
        else:
            _degrade_astro(_mat0(o), (255, 252, 232), (236, 226, 196))
            M = S.mat("lunaq", (226, 216, 186), 0.9)
            b = M.node_tree.nodes["Principled BSDF"]
            b.inputs["Base Color"].default_value = (0, 0, 0, 1)
            b.inputs["Emission Color"].default_value, b.inputs["Emission Strength"].default_value = (*lin((228, 218, 190)), 1), 0.81
            for (a, h, q) in [(-0.36, 0.28, 0.20), (0.30, 0.42, 0.13), (0.38, -0.22, 0.22), (-0.16, -0.34, 0.15), (-0.5, -0.12, 0.10), (0.05, 0.1, 0.09)]:
                yy = -math.sqrt(max(0.0, 1 - a * a - h * h))
                c = S.sph((o.location.x + r * a * 0.985, o.location.y + r * yy * 0.985, o.location.z + r * h * 0.985), (r * q, r * q, r * 0.03), M, 24)
                from mathutils import Vector
                c.rotation_euler = Vector((a, yy, h)).to_track_quat("Z", "Y").to_euler()
                c.visible_shadow = False
            halo(o.location, r * 3.4, (150, 176, 255), 0.55, 2.6), halo(o.location, r * 1.5, (226, 232, 255), 0.45, 1.6)
        o.visible_shadow = False


# ------------------------------------------------------------------ arena y nieve
def arena_fina(tema, cfg, rng, noche):
    import cv2
    ms = [m for m in bpy.data.materials if m.name == "arena" or m.name.startswith("arena.")]
    if not ms or "playa" not in tema:
        return
    P = Piso(("arena",), ("arenam",))
    P.tipo[P.tipo == 0] = 3
    a, b = _tonos_pasto(ms[0])
    a, b = a * np.array([0.93, 0.90, 0.86], np.float32), b * np.array([0.99, 0.97, 0.94], np.float32)
    f = ruido(rng, (P.ny, P.nx), (10, 24, 56))[..., None]
    mapa = a * (1 - f) + b * f
    cerca = cv2.GaussianBlur((P.tipo == 3).astype(np.float32), (0, 0), 2.6)
    Y = ZONA[2] + (np.arange(P.ny) + 0.5) * PASO
    cerca[Y > 8.0] = 0
    mapa *= (1 - 0.22 * np.clip(cerca * 1.5, 0, 1))[..., None]
    im = _imagen_suelo("suelo_arena", mapa.astype(np.float32))
    for m in ms:
        nt = m.node_tree
        pintar_suelo(m, im)
        p = nt.nodes["Principled BSDF"]
        g = nt.nodes.new("ShaderNodeNewGeometry")
        mp, wv, no, su = (nt.nodes.new("ShaderNode" + k) for k in ("Mapping", "TexWave", "TexNoise", "Math"))
        mp.inputs["Scale"].default_value = (0.20, 1.0, 1)
        wv.bands_direction = "Y"
        wv.inputs["Scale"].default_value, wv.inputs["Distortion"].default_value, wv.inputs["Detail"].default_value = 0.62, 9.0, 2.0
        wv.inputs["Detail Scale"].default_value = 0.55
        no.inputs["Scale"].default_value, no.inputs["Detail"].default_value = 30, 3
        nt.links.new(g.outputs["Position"], mp.inputs[0]), nt.links.new(mp.outputs[0], wv.inputs["Vector"]), nt.links.new(g.outputs["Position"], no.inputs["Vector"])
        su.operation = "MULTIPLY_ADD"
        su.inputs[1].default_value = 0.16
        gr, mr, pr = _ruido_nodo(nt, 0.32, "Position", (1, 1, 1), 2), nt.nodes.new("ShaderNodeMapRange"), nt.nodes.new("ShaderNodeMath")
        mr.interpolation_type, pr.operation = "SMOOTHSTEP", "MULTIPLY"      # las ondas vienen en manchones, no en todo el piso
        mr.inputs[1].default_value, mr.inputs[2].default_value = 0.46, 0.64
        nt.links.new(gr.outputs["Fac"], mr.inputs[0]), nt.links.new(mr.outputs[0], pr.inputs[0]), nt.links.new(wv.outputs["Fac"], pr.inputs[1])
        nt.links.new(no.outputs["Fac"], su.inputs[0]), nt.links.new(pr.outputs[0], su.inputs[2])
        _relieve(nt, p, su.outputs[0], 0.5, 0.035)
    tin = np.array([0.46, 0.55, 0.95], np.float32) if noche else np.ones(3, np.float32)
    x, y, d = sembrar(rng, P, cfg, 5.5, cerca=9, pot=0.8)
    i = P.ij(x, y)
    k = (P.tipo[i] == 1) & (ruido(rng, (P.ny, P.nx), (18, 40))[i] > 0.45)
    x, y, d = x[k], y[k], d[k]
    r = rng.uniform(0.010, 0.030, len(x)) * (1 + 0.02 * d)
    tono = np.array([lin(c) * tin for c in [(252, 232, 196), (236, 200, 150), (220, 178, 128), (246, 204, 176), (214, 194, 172)]], np.float32)
    partes = [bolas(np.stack([x, y, P.z[P.ij(x, y)] + 0.002], -1), np.stack([r, r * 0.8, r * 0.55], -1).astype(np.float32), tono[rng.integers(0, 5, len(x))])]
    # conchitas en abanico
    vs, ts = [(0, 0, 0.0)], []
    for j in range(9):
        t = -1.0 + 2.0 * j / 8
        vs.append((math.sin(t), math.cos(t), 0.34 if j % 2 else 0.16))
    ts = [(0, j + 2, j + 1) for j in range(8)]
    pa = np.array([0] + [1 + j % 2 for j in range(9)])
    x, y, d = sembrar(rng, P, cfg, 0.55, cerca=12, pot=0.4)
    i = P.ij(x, y)
    k = P.tipo[i] == 1
    x, y, d = x[k], y[k], d[k]
    c0 = np.array([lin(c) * tin for c in [(255, 186, 190), (255, 244, 232), (244, 200, 150), (206, 180, 244)]], np.float32)[rng.integers(0, 4, len(x))]
    partes.append(estampar((np.array(vs, np.float32), np.array(ts, np.int32), pa), x, y, P.z[P.ij(x, y)] + 0.008, rng.uniform(0.05, 0.085, len(x)),
                           np.stack([c0 * 0.7, np.minimum(c0 * 1.1, 1), c0 * 0.78], 1), rng, zs=0.9))
    malla_np("conchitas", *juntar(partes), mat_color("conchitas_q", 0.03))


def nieve_fina(tema, cfg, rng, noche):
    if "snow" not in tema and "nieve" not in tema:
        return
    P = Piso(("snowg",), ("snowpath",))
    x, y, d = sembrar(rng, P, cfg, 26, cerca=8, pot=0.9)
    i = P.ij(x, y)
    k = (P.tipo[i] == 1) | (P.tipo[i] == 2)
    x, y, d = x[k], y[k], d[k]
    # destellos: rombitos que brillan
    pl = (np.array([(1, 0, 0), (0, 0.28, 0), (-1, 0, 0), (0, -0.28, 0), (0, 1, 0), (0.28, 0, 0), (0, -1, 0), (-0.28, 0, 0)], np.float32),
          np.array([(0, 1, 2), (0, 2, 3), (4, 7, 6), (4, 6, 5)], np.int32), np.zeros(8, int))
    c = np.array([lin(q) for q in ([(200, 220, 255), (236, 240, 255), (180, 206, 255)] if noche else [(255, 255, 255), (255, 250, 236), (196, 226, 255)])], np.float32)[rng.integers(0, 3, len(x))]
    v = estampar(pl, x, y, P.z[P.ij(x, y)] + 0.010, rng.uniform(0.008, 0.022, len(x)) * (1 + 0.05 * d), c[:, None], rng)
    malla_np("destellos", *v, mat_color("destellos_q", 1.1 if noche else 0.9))
    # montículos bajos fuera de donde se camina y bolitas de nieve sueltas
    x, y, d = sembrar(rng, P, cfg, 1.4, cerca=14, pot=0.4)
    i = P.ij(x, y)
    k = P.tipo[i] == 1
    x, y, d = x[k], y[k], d[k]
    ad = dentro(cfg["caminable"], x, y)
    r = np.where(ad, rng.uniform(0.03, 0.07, len(x)), rng.uniform(0.15, 0.55, len(x)))
    base = [m for m in bpy.data.materials if m.name.startswith("snowg")][0]
    cn = np.array(lin((232, 238, 255)), np.float32)  # de noche el material es liso, sin degradé
    for n in base.node_tree.nodes:
        if n.type == "VALTORGB":
            cn = np.array(n.color_ramp.elements[1].color[:3], np.float32)
    R = np.stack([r, r, np.where(ad, r * 0.5, r * 0.32)], -1).astype(np.float32)
    malla_np("bolitas", *bolas(np.stack([x, y, P.z[P.ij(x, y)]], -1), R, np.broadcast_to(cn, (len(x), 3)).astype(np.float32), 16, 10, 0.86), mat_color("bolitas_q", 0.02))


# ------------------------------------------------------------------ noche
def luz_de_luna(nieve):
    """Noche de cuento: luna azul que de verdad alumbra, sombras azul profundo y colores con vida (antes, gris y marrón)."""
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.data.type == "SUN" and o.name.startswith("sun"):
            o.data.energy, o.data.color = (0.75, (0.66, 0.78, 1.0)) if nieve else (2.0, (0.42, 0.61, 1.0))
        elif o.type == "LIGHT" and o.data.type == "POINT" and o.data.color[0] > o.data.color[2] * 1.3 and o.name.split(".")[0] != "lava":
            o.data.energy *= 2.4                 # faroles: charco de luz cálida en el piso
    S.world((70, 96, 210), 0.30 if nieve else 0.55)
    if nieve:
        return
    for m in bpy.data.materials:                 # más saturados: la noche les había sacado el color
        b = m.node_tree and m.node_tree.nodes.get("Principled BSDF")
        if not b or b.inputs["Base Color"].is_linked or b.inputs["Emission Strength"].default_value > 1:
            continue
        c = np.array(b.inputs["Base Color"].default_value[:3])
        g = c.dot([0.3, 0.59, 0.11])
        azul = c[2] >= c.max() - 1e-6                    # lo azul ya lo enciende la luna: sin refuerzo
        c = np.clip(g + (c - g) * (0.95 if azul else 1.30), 0, 1)
        if m.name.startswith("mar"):
            c = c * np.array([0.9, 0.80, 0.52])
        if m.name.startswith(("sand", "arena")):
            c = c * np.array([1.30, 1.12, 1.02])
        if m.name.startswith("hill"):
            c = c * np.array([0.74, 0.74, 0.70])
        if m.name.startswith(("path", "camino")):
            c = c * np.array([0.92, 0.92, 1.20]) * 1.20
        b.inputs["Base Color"].default_value = [*c, 1]


# ------------------------------------------------------------------ todo junto
def rematar(tema, cfg):
    SIN_PROFUNDIDAD.clear()
    bpy.context.view_layer.update()
    rng = np.random.default_rng(zlib.crc32(tema.replace("noche_", "").replace("_noche", "").encode()))
    noche, tarde = tema.startswith(NOCHES), tema.endswith("_tarde")
    NOCHE[0] = noche
    if cfg.get("sun") == "meadow":       # de día, el cielo también alumbra: las sombras no quedan negras
        S.world((176, 208, 255), 0.16)
    elif cfg.get("sun") == "tarde":
        S.world((206, 180, 220), 0.26)
    if noche and cfg.get("sun") == "night":
        luz_de_luna("nieve" in tema)
    reloj = [time.time()]

    def paso(nombre, f, *a):
        r = f(*a)
        print(f"  {nombre}: {time.time() - reloj[0]:.1f} s", flush=True)
        reloj[0] = time.time()
        return r
    q = paso("césped", cesped, tema, cfg, rng, noche)
    if q:
        paso("tierra", tierra, q[0], cfg, rng, noche)
    paso("arena", arena_fina, tema, cfg, rng, noche), paso("nieve", nieve_fina, tema, cfg, rng, noche)
    paso("follaje", follaje, cfg, rng)
    if cfg.get("sun") in ("meadow", "night", "snow", "tarde"):
        paso("lomas", lomas_vida, rng, noche, "snow" in tema or "nieve" in tema)
        paso("nubes", nubes, tema, noche, tarde), paso("astros", astros, tarde)
    paso("texturas", texturas)

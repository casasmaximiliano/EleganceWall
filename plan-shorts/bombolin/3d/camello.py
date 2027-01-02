"""Camilo, el camello bebé de los Reyes (5/1: «El camello de los Reyes NO quiere caminar»): dos jorobas, pestañas, jopo, manta de
colores con flecos y collar de cascabeles. Mira a -Y con los pies en z = 0; ~1,9 de alto. Poses: de pie, echado y dormido.
De frente se lo ve girado (se ven las jorobas) con la cara hacia la cámara; con giro=False queda derecho para perfiles.py."""
import math

import bpy
from mathutils import Matrix, Vector

import modelos as M
from modelos import eye, mat
from reyes import TINTA, _UNI, corona_rey, cordon, curva, esf, frente, juntar, malla, oro
from rosaura import bolas, fundir, mezcla, ojo_cerrado, piel, smooth

ARENA, CLARO, MARRON, PEZUNA = (240, 186, 118), (255, 230, 190), (178, 108, 58), (120, 74, 48)
OJO = (116, 68, 34)
PIV = (0, 0.14)
CABEZA = {"corona", "head", "ear", "jopo", "nostril", "cheek", "tear"}
CARA = {"eyew", "iris", "pupil", "glint", "glint2", "lid", "lidline", "lash", "mouth", "tongue", "tooth", "smile"}


def _cascabel(p, r, G):
    esf(p, r, G, "collar", 24)
    esf((p[0], p[1] - r * 0.25, p[2] - r * 0.45), (r * 0.62, r * 0.8, r * 0.22), mat("ranura", (112, 70, 20), 0.5), "collar", 16)


def _manta(cuerpo, zc, baja, panza=False):
    """Manta que sigue el lomo (rayos contra el cuerpo ya fundido); las jorobas la atraviesan."""
    dg = bpy.context.evaluated_depsgraph_get()
    inv = cuerpo.matrix_world.inverted()
    y0, y1, ny, na = -0.24, 0.56, 36, 72
    col = [(226, 44, 62), (255, 196, 50), (40, 150, 214), (255, 196, 50), (132, 70, 196), (255, 120, 60), (226, 44, 62)]
    R = []
    for j in range(ny + 1):
        y = y0 + (y1 - y0) * j / ny
        fila = []
        for i in range(na + 1):
            a = math.radians(-96 + 192 * i / na)
            d = Vector((math.sin(a), 0, math.cos(a)))
            ok, loc, _n, _k = cuerpo.ray_cast(inv @ (Vector((0, y, zc)) + d * 2), -d)
            fila.append(min((loc - Vector((0, y, zc))).length if ok else 0.33, 0.362 if not panza else 0.375 + 0.28 * smooth(22, 62, abs(-96 + 192 * i / na))))
        R.append(fila)
    for _ in range(6):   # alisar: la manta no marca cada bulto
        R = [[sum(R[max(0, min(ny, j + q))][max(0, min(na, i + w))] for q in (-1, 0, 1) for w in (-1, 0, 1)) / 9 for i in range(na + 1)] for j in range(ny + 1)]
    cae = 10
    vs, fs, u = [], [], []
    for j in range(ny + 1):
        y = y0 + (y1 - y0) * j / ny
        arco = [(y, (R[j][i] + 0.035) * math.sin(math.radians(-96 + 192 * i / na)), zc + (R[j][i] + 0.035) * math.cos(math.radians(-96 + 192 * i / na))) for i in range(na + 1)]
        izq = [(y, arco[0][1] - 0.02 * k / cae * (1 + 0.6 * math.sin(j * 0.9)), arco[0][2] - baja * k / cae) for k in range(cae, 0, -1)]
        der = [(y, arco[-1][1] + 0.02 * k / cae * (1 + 0.6 * math.sin(j * 0.9)), arco[-1][2] - baja * k / cae) for k in range(1, cae + 1)]
        fila = izq + arco + der
        for (yy, x, z) in fila:
            vs.append((x, yy, z))
    n = na + 1 + 2 * cae
    for j in range(ny):
        for i in range(n - 1):
            fs.append((j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i))
            u.append(abs((i + 0.5) / (n - 1) * 2 - 1))
    o = malla(vs, fs, mat("manta39_0", col[0], 0.75), "manta")
    for k in range(1, 7):
        o.data.materials.append(mat("manta39_%d" % k, col[k], 0.75))
    cortes = (0.20, 0.27, 0.50, 0.57, 0.80, 0.87)
    me = o.data
    for f, t in zip(me.polygons, u):
        f.material_index = sum(t > c for c in cortes)
    s = o.modifiers.new("g", "SOLIDIFY")
    s.thickness, s.offset = 0.022, 1
    G = oro()
    for j in (0, ny):
        cordon([Vector(vs[j * n + i]) for i in range(0, n)], 0.022, G, "manta", seg=12)
    for lado in (0, n - 1):
        b = [Vector(vs[j * n + lado]) for j in range(ny + 1)]
        cordon(b, 0.022, G, "manta", seg=12)
        for k in range(7):   # flecos con pompón
            p = b[round(ny * (k + 0.5) / 7)]
            c = mat("fleco%d" % (k % 3), [(255, 196, 50), (40, 150, 214), (132, 70, 196)][k % 3], 0.7)
            esf(p + Vector((0, 0, -0.045)), (0.03, 0.03, 0.038), c, "manta", 20)
    # almohadón-montura entre las jorobas
    esf((0, 0.17, zc + 0.385), (0.235, 0.115, 0.07), mat("monta39", (196, 30, 70), 0.6), "manta", 40)
    cordon([(0.235 * math.cos(w), 0.17 + 0.115 * math.sin(w), zc + 0.385) for w in [2 * math.pi * i / 60 for i in range(60)]], 0.017, G, "manta", True)


def camello_geo(o, pose="pie", ojos="abiertos", giro=True, llora=False, corona=False, panza=False, patita=False):
    _UNI.clear()
    G = oro()
    P_ = piel("camilo", 0.62, 0.02, 26)
    Mr = mat("jopo39", MARRON, 0.8)
    Pz = mat("pezuna39", PEZUNA, 0.45)
    echado = pose != "pie"
    zb = 0.73 if not echado else 0.40
    hc = {"pie": (0, -0.66, 1.47), "echado": (0, -0.68, 1.14), "dormido": (0, -0.90, 0.36)}[pose]
    # ---- cuerpo: panza, pecho, ancas, jorobas y cuello
    P = [((0, 0.14, zb), (0.345, 0.54, 0.32), None), ((0, -0.22, zb + 0.03), (0.285, 0.27, 0.285), None), ((0, 0.48, zb + 0.01), (0.325, 0.29, 0.31), None)]
    if panza:   # se tomó todo el oasis: panza redonda de agua que casi toca el piso
        P += [((0, 0.12, zb - 0.10), (0.60, 0.58, 0.45), None)]
    for y in (-0.10, 0.44):
        P += [((0, y, zb + 0.34), (0.175, 0.165, 0.20), None), ((0, y, zb + 0.49), (0.115, 0.11, 0.13), None)]
    if pose == "dormido":
        cu = curva([(0, -0.30, zb + 0.06), (0, -0.52, zb + 0.10), (0, -0.74, zb - 0.02), (hc[0], hc[1] + 0.06, hc[2])], 20)
    else:
        cu = curva([(0, -0.30, zb + 0.06), (0, -0.52, zb + 0.20), (0, -0.60, zb + 0.42), (hc[0], hc[1] + 0.05, hc[2] - 0.05)], 20)
    P += [(c, (0.205 - 0.055 * i / 20,) * 3, None) for i, c in enumerate(cu)]
    if echado:   # patas dobladas debajo
        for s in (-1, 1):
            P += [((s * 0.25, -0.33, 0.115), (0.115, 0.25, 0.11), None), ((s * 0.30, 0.50, 0.17), (0.14, 0.27, 0.165), None), ((s * 0.34, 0.34, 0.085), (0.10, 0.25, 0.085), None)]

    def color(p, n):
        c = ARENA
        if p.z > zb + 0.30 and p.y > -0.33:
            c = mezcla(c, MARRON, 0.75 * smooth(zb + 0.42, zb + 0.58, p.z))
        if p.z < zb + 0.05:
            c = mezcla(c, CLARO, smooth(-0.35, -0.75, n.z))
        if p.y < -0.40 and p.z > zb:   # pecho y cuello claros por delante
            c = mezcla(c, CLARO, 0.85 * smooth(-0.35, -0.75, n.y) * smooth(0.13, 0.07, abs(p.x)))
        return c
    cuerpo = fundir(P, color, "body", P_, voxel=0.017, suave=8)
    _manta(cuerpo, zb, 0.10 if not echado else 0.02, panza)
    # cola con mechón
    c0 = [(0, 0.74, zb + 0.12), (0, 0.86, zb + 0.08), (0, 0.90, zb - 0.12), (0, 0.87, zb - 0.25)] if not echado else [(0, 0.74, zb + 0.10), (0.06, 0.88, zb - 0.02), (0.16, 0.95, zb - 0.22), (0.28, 0.92, zb - 0.31)]
    c0 = curva(c0, 24)
    cordon(c0, lambda t: 0.042 - 0.014 * t, mat("camilo2", ARENA, 0.62), "cola")
    esf(c0[-1] + Vector((0, 0.005, -0.03)), (0.055, 0.055, 0.085), Mr, "cola", 24)
    # patas con rodilla y pezuña de dos dedos
    if not echado:
        Ar = mat("camilo2", ARENA, 0.62)
        for a, y in ((1, -0.24), (-1, 0.52)):
            for s in (-1, 1):
                x = s * (0.215 if not panza else 0.32)
                if patita and a == 1 and s == PATITA:   # la pata que duele, levantada y doblada
                    cordon(curva([(x * 0.9, y, 0.60), (x * 1.25, y - 0.24, 0.58), (x * 1.45, y - 0.44, 0.53), (x * 1.5, y - 0.50, 0.40)], 30), lambda t: 0.13 - 0.045 * t, Ar, "leg", seg=24)["pata"] = (a, s)
                    for d in (-1, 1):
                        esf((x * 1.5 + d * 0.052, y - 0.55, 0.352), (0.075, 0.125, 0.073), Pz, "foot", 32)["pata"] = (a, s)
                    esf((x * 1.5, y - 0.50, 0.415), (0.098, 0.098, 0.045), Mr, "foot", 32)["pata"] = (a, s)
                    continue
                cordon(curva([(x * 0.9, y, 0.60), (x, y - 0.015, 0.36), (x, y, 0.13)], 30), lambda t: 0.135 - 0.045 * t + 0.018 * math.exp(-((t - 0.5) / 0.10) ** 2), Ar, "leg", seg=24)["pata"] = (a, s)
                for d in (-1, 1):
                    esf((x + d * 0.052, y - 0.045, 0.072), (0.075, 0.125, 0.073), Pz, "foot", 32)["pata"] = (a, s)
                esf((x, y, 0.145), (0.098, 0.098, 0.045), Mr, "foot", 32)["pata"] = (a, s)
        for q in bpy.context.scene.objects:   # las tapas redondas del cordón también son de la pata
            if q.name.split(".")[0] == "leg" and "pata" not in q:
                t = q.location
                q["pata"] = (1 if t.y < 0.14 else -1, 1 if t.x > 0 else -1)
    else:
        for s in (-1, 1):
            for x, y in ((s * 0.25, -0.57), (s * 0.35, 0.10)):
                for d in (-1, 1):
                    esf((x + d * 0.045, y, 0.065), (0.06, 0.10, 0.063), Pz, "pezuna", 32)
    # collar rojo con cascabeles en la base del cuello
    k = 7 if pose != "dormido" else 5
    c, d = cu[k], (cu[k + 1] - cu[k - 1]).normalized()
    lx = Vector((1, 0, 0))
    ab = d.cross(lx).normalized()
    if ab.y > 0:
        ab = -ab
    rr = 0.205 - 0.055 * k / 20 + 0.012
    aro = [c + (lx * math.sin(w) + ab * math.cos(w)) * rr for w in [2 * math.pi * i / 72 for i in range(72)]]
    cordon(aro, 0.034, mat("collar39", (222, 40, 62), 0.5), "collar", True, 18)
    for g in (-100, -62, -28, 0, 28, 62, 100):
        w = math.radians(g)
        p = c + (lx * math.sin(w) + ab * math.cos(w)) * (rr + 0.035) + Vector((0, 0, -0.045))
        _cascabel(tuple(p), 0.058 if g == 0 else 0.046, G)
    _cabeza(hc, o, ojos, Mr, llora, P_, corona)
    juntar()
    if giro:
        bpy.context.view_layer.update()
        gb, gc = (-30, 22) if pose != "dormido" else (-32, 14)
        giros(gb, gc, hc)


def giros(gb, gc, hc):
    """El cuerpo gira gb grados alrededor del centro de las patas y la cabeza vuelve gc hacia la cámara."""
    def rz(g, c):
        T = Matrix.Translation((c[0], c[1], 0))
        return T @ Matrix.Rotation(math.radians(g), 4, "Z") @ T.inverted()
    B = rz(gb, PIV)
    H = B @ rz(gc, hc)
    for q in bpy.context.scene.objects:
        if q.type in ("MESH", "CURVE"):
            q.matrix_world = (H if q.name.split(".")[0] in CABEZA | CARA else B) @ q.matrix_world
    bpy.context.view_layer.update()


def _cabeza(hc, o, ojos, Mr, llora, P_, corona=False):
    x0, y0, z0 = hc
    hr = (0.315, 0.30, 0.29)
    P = [(hc, hr, None), ((0, y0 - 0.20, z0 - 0.10), (0.255, 0.20, 0.185), None), ((0, y0 - 0.31, z0 - 0.115), (0.235, 0.17, 0.155), None)]
    for s in (-1, 1):   # belfo de camello: dos cachetitos
        P.append(((s * 0.095, y0 - 0.40, z0 - 0.085), (0.115, 0.085, 0.095), None))

    def color(p, n):
        d = smooth(y0 - 0.14, y0 - 0.25, p.y) * smooth(z0 + 0.075, z0 + 0.01, p.z)
        return mezcla(ARENA, CLARO, d)
    fundir(P, color, "head", P_, voxel=0.013, suave=8)
    Ar = mat("camilo2", ARENA, 0.62)
    for s in (-1, 1):
        # orejas de hoja, hacia los costados
        esf((s * 0.335, y0 + 0.07, z0 + 0.175), (0.145, 0.05, 0.075), Ar, "ear", 32, (0, -s * 28, s * 8))
        esf((s * 0.345, y0 + 0.034, z0 + 0.178), (0.098, 0.03, 0.045), mat("oreja39c", (255, 170, 160), 0.6), "ear", 24, (0, -s * 28, s * 8))
        x, z, r = s * 0.168, z0 + 0.115, 0.142
        y = y0 - hr[1] * math.sqrt(max(0, 1 - (x / hr[0]) ** 2 - ((z - z0) / hr[2]) ** 2)) + 0.045
        if ojos == "cerrados":
            ojo_cerrado((x, y + 0.045, z), r * 0.92, Ar, mat("ink", TINTA, 0.6))
        else:
            eye(x, y, z, r, OJO, False, Ar)
            for k, g in enumerate((40, 66, 92) if M.EMO != "enojo" else ()):   # pestañas largas y curvas
                a = math.radians(g) if s == 1 else math.radians(180 - g)
                u = Vector((math.cos(a), 0, math.sin(a)))
                b = Vector((x, y - r * 0.30, z)) + u * r * 1.0
                cordon(curva([b, b + u * 0.016 + Vector((s * 0.006, -0.014, 0)), b + u * 0.024 + Vector((s * 0.016, -0.020, 0.008))], 10), lambda t: 0.0085 - 0.0055 * t, mat("ink", TINTA, 0.6), "lash", seg=10)
        yn = frente(s * 0.075, z0 - 0.035, ("head",))
        esf((s * 0.075, yn - 0.001, z0 - 0.035), (0.026, 0.012, 0.016), mat("nariz39c", (120, 66, 44), 0.6), "nostril", 20, (0, s * 28, 0))
        yc = frente(s * 0.225, z0 - 0.055, ("head",))
        esf((s * 0.225, yc + 0.008, z0 - 0.055), (0.052, 0.026, 0.038), mat("cheek", (255, 150, 160), 0.6), "cheek", 24)
        if llora:
            esf((s * 0.24, y - 0.055, z0 - 0.035), (0.036, 0.028, 0.055), mat("lagrima", (120, 205, 255), 0.1), "tear", 20)
    # flequillo bajo: cinco rulitos desparejos que caen hacia la frente (nada sube más que las orejas)
    def casco(x, y, sale):   # punto apoyado en la cabeza, y relativo al centro
        k = max(0.0, 1 - (x / hr[0]) ** 2 - (y / hr[1]) ** 2)
        return Vector((x, y0 + y, z0 + hr[2] * math.sqrt(k))) + Vector((x / hr[0], y / hr[1], math.sqrt(k))).normalized() * sale
    J = [(casco(x, y, -0.035), (r,) * 3, None) for x, y, r in ((0, 0.02, 0.075), (-0.07, 0.03, 0.065), (0.07, 0.03, 0.065), (0, 0.11, 0.065))]
    for xa, xb, yb, r, g in ((-0.10, -0.145, -0.085, 0.036, -1), (-0.05, -0.075, -0.175, 0.040, -1), (0.0, 0.012, -0.215, 0.044, 1), (0.05, 0.085, -0.155, 0.038, 1), (0.10, 0.150, -0.075, 0.034, 1)):
        for q in range(15):   # baja por la frente y termina en gancho
            t = q / 14
            w = max(0.0, t - 0.62) / 0.38
            J.append((casco(xa + (xb - xa) * t + g * 0.045 * w * w, yb * math.sin(1.45 * t) + 0.045 * w * w * 0.8, 0.008 + 0.018 * math.sin(math.pi * t)), (r * (1 - 0.45 * t),) * 3, None))
    fundir(J, lambda p, n: mezcla(MARRON, (206, 134, 78), smooth(y0 - 0.10, y0 - 0.24, p.y)), "jopo", piel("jopo39b", 0.75, 0.03, 18), voxel=0.008, suave=3)
    if corona:
        corona_rey("Camilo", z0 + 0.262, y0 + 0.045, 0.175)
    emo0 = M.EMO
    if llora:
        M.EMO = "triste"
    zm = z0 - 0.150
    y = frente(0, zm - 0.02, ("head",))
    M.mouth(0, y - 0.010, zm + (0.02 if M.EMO == "sorpresa" else 0), 0.19 if M.EMO == "sorpresa" else 0.24 if M.EMO else 0.21, o, tooth=bool(o) and M.EMO in (None, "risa"))
    M.EMO = emo0
    bpy.context.view_layer.update()
    c = Vector(hc)
    Z = Matrix.Translation(c) @ Matrix.Scale(1.2, 4) @ Matrix.Translation(-c)   # cabezón
    for q in bpy.context.scene.objects:
        if q.type in ("MESH", "CURVE") and q.name.split(".")[0] in CABEZA | CARA:
            q.matrix_world = Z @ q.matrix_world
    bpy.context.view_layer.update()


def camello(o, **kw):
    import invitados as I
    sc = I.setup()
    camello_geo(o, **kw)
    I.frame(sc, pad=1.08 if kw.get("giro", True) else 1.24)   # de costado es más largo que alto: que entre la cola
    return sc


PATITA = 1   # la que se ve entera desde la cámara

INVITADOS = {
    "Camilo corona patita": lambda o, **k: camello(o, corona=True, patita=True, **k),
    "Camilo corona": lambda o, **k: camello(o, corona=True, **k), "Camilo corona echado": lambda o, **k: camello(o, pose="echado", corona=True, **k),
    "Camilo panza": lambda o, **k: camello(o, panza=True, **k),
    "Camilo": lambda o, **k: camello(o, **k), "Camilo llora": lambda o, **k: camello(o, llora=True, **k),
    "Camilo echado": lambda o, **k: camello(o, pose="echado", **k), "Camilo dormido": lambda o, **k: camello(o, pose="dormido", ojos="cerrados", **k),
}

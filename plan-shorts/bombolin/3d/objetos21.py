"""Objetos 3D del día 21 («¡Se apagaron las luces del árbol!», Navidad, de noche):
  bulb21_off = lucecita de árbol estilo C9 (gota con punta y rosca verde) QUEMADA: vidrio gris opaco con brillo,
               filamento negro cortado, rajadura clara y una voluta de humo que sale de la punta
  bulb21_on  = la misma lucecita NUEVA y prendida: vidrio amarillo dorado que brilla, con rayitos de luz
  lights21   = tira de luces suelta en el piso: cable verde oscuro en S con 7 lucecitas C9 de colores (apagadas)
  ornbox21   = caja de cartón abierta con solapas, llena de adornos: bolitas roja, dorada y azul, estrella dorada y
               guirnalda que cuelga del borde
Uso: python3 objetos21.py CARPETA_SALIDA [objeto ...]   (no pisa archivos que ya existan)
"""
import math
import os

import bpy  # noqa: F401

from objetos import cam, setup
from objetos4 import fit, R, box, shape, tube, group, since, star_pts, meta
from modelos import mat, sphere, cyl, torus
import modelos as M

ORO = (250, 195, 45)
VERDE_ROSCA = (45, 120, 65)


# ------------------------------------------------------------------ lucecita C9
def _lathe(name, prof, m, seg=48):
    """Sólido de revolución alrededor del eje z. prof = [(radio, z), ...] de abajo hacia arriba."""
    verts, faces = [], []
    n = len(prof)
    for j in range(seg):
        a = 2 * math.pi * j / seg
        for (r, z) in prof:
            verts.append((r * math.cos(a), r * math.sin(a), z))
    for j in range(seg):
        j2 = (j + 1) % seg
        for i in range(n - 1):
            faces.append([j * n + i, j2 * n + i, j2 * n + i + 1, j * n + i + 1])
    # tapas
    verts.append((0, 0, prof[0][1]))
    verts.append((0, 0, prof[-1][1]))
    b, t = len(verts) - 2, len(verts) - 1
    for j in range(seg):
        j2 = (j + 1) % seg
        faces.append([j2 * n, j * n, b])
        faces.append([j * n + n - 1, j2 * n + n - 1, t])
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.materials.append(m)
    for f in me.polygons:
        f.use_smooth = True
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    return o


def _r_gota(t, Rm=0.3):
    """radio de la gota C9 a la altura relativa t (0 = rosca, 1 = punta)"""
    if t < 0.3:
        return Rm * (0.62 + 0.38 * math.sin(math.pi / 2 * t / 0.3))
    u = (t - 0.3) / 0.7
    return Rm * max(0.0, 1 - u ** 1.7) ** 0.7


def _perfil_gota(H=1.0, Rm=0.3, z0=0.0):
    """perfil de la gota C9: sale de la rosca, se infla y termina en una punta redondeada"""
    k = 40
    return [(_r_gota(i / k, Rm), z0 + H * i / k) for i in range(k + 1)]


def _bulbo(vidrio, sc_=1.0, tag="", rosca=VERDE_ROSCA):
    """lucecita C9 parada sobre su rosca (base en z=0). Devuelve (objetos, z de la base del vidrio, alto total)."""
    objs = []
    Rs = mat("rosca" + tag, rosca, 0.35)
    Hr = 0.3 * sc_
    rr = 0.17 * sc_
    objs.append(cyl((0, 0, Hr / 2), rr, Hr, Rs))
    for k in range(3):  # roscas (anillos gorditos)
        objs.append(torus((0, 0, 0.06 * sc_ + k * 0.085 * sc_), rr + 0.005 * sc_, 0.028 * sc_, Rs))
    objs.append(cyl((0, 0, Hr + 0.02 * sc_), rr + 0.03 * sc_, 0.05 * sc_, Rs))  # collar
    zg = Hr + 0.03 * sc_
    H = 1.0 * sc_
    objs.append(_lathe("vidrio" + tag, _perfil_gota(H, 0.3 * sc_, zg), vidrio))
    return objs, zg, zg + H


def _radio_gota(t, Rm=0.3):
    return _r_gota(t, Rm)


def bulb21_off():
    """lucecita C9 quemada: vidrio gris, filamento negro cortado, rajadura clara, brillo y voluta de humo"""
    sc = setup()
    Gr = mat("glassoff21", (95, 98, 108), 0.55)
    Bk = mat("burn21", (14, 12, 14), 0.8)
    Ck = mat("crack21", (205, 210, 220), 0.5)
    Sm = mat("smoke21", (215, 218, 226), 0.9)
    Hl = mat("hloff21", (235, 238, 245), 0.2, emis=0.4)
    objs, zg, ztop = _bulbo(Gr, tag="off")
    def sup(dx, tt, off=0.01):
        """punto sobre el frente del vidrio (dx = corrimiento lateral, tt = altura relativa)"""
        rr = _radio_gota(tt) + off
        ang = math.asin(max(-0.95, min(0.95, dx / max(rr, 0.01))))
        return (rr * math.sin(ang), -rr * math.cos(ang), zg + tt)
    # chamuscado chiquito en la panza (no una mancha grande, que parecía un agujero)
    objs.append(sphere(sup(-0.02, 0.33, -0.012), (0.075, 0.03, 0.06), Bk, seg=24))
    # filamento cortado: dos patitas negras que suben y terminan en puntas rotas que no se tocan
    for (x0, tips) in [(-0.07, [(-0.07, 0.48), (-0.04, 0.53), (-0.065, 0.57)]),
                       (0.07, [(0.07, 0.46), (0.045, 0.5), (0.075, 0.53)])]:
        pts = [sup(x0, 0.24)] + [sup(dx, tt) for (dx, tt) in tips]
        objs.append(tube(pts, 0.017, Bk, poly=True))
    # rajadura en zigzag por el frente, al lado del filamento
    pts = [sup(dx, tt, 0.012) for (dx, tt) in [(0.1, 0.5), (0.16, 0.58), (0.09, 0.64), (0.14, 0.72), (0.07, 0.8)]]
    objs.append(tube(pts, 0.014, Ck, poly=True))
    # brillo especular: rayita clara a la izquierda del vidrio, para que el gris se lea de noche
    hl = [sup(-0.15, tt, 0.006) for tt in (0.2, 0.32, 0.44, 0.55)]
    objs.append(tube(hl, 0.02, Hl, radii=[0.4, 1.0, 1.0, 0.4]))
    # voluta de humo continua: cadena de elipsoides fundidos (metaball) que nace de la punta, se enrosca en S y se
    # ensancha hacia arriba, terminando en un rulito redondo
    els = []
    n = 16
    for i in range(n + 1):
        t = i / n
        x = 0.1 * math.sin(t * 2.4 * math.pi) + 0.05 * t
        z = ztop - 0.03 + 0.6 * t
        r = 0.035 + 0.06 * t
        els.append(((x, 0, z), (r, r * 0.8, r)))
    els.append(((0.02, 0, ztop + 0.66), (0.1, 0.08, 0.085)))
    els.append(((0.14, 0, ztop + 0.68), (0.08, 0.07, 0.075)))
    objs.append(meta("humo21", Sm, els, res=0.012, thr=0.6))
    group(objs, rot=(0, R(14), 0))
    cam(sc, (0, 0, 0.7), 2.0, height=1.4)
    return sc


def bulb21_on():
    """la lucecita nueva y prendida: vidrio amarillo dorado que brilla fuerte, con rayitos de luz alrededor (sin halo
    transparente: sobre fondo oscuro quedaba como un disco gris)"""
    sc = setup()
    Ye = mat("glasson21", (255, 190, 20), 0.25, emis=0.55)
    Hi = mat("glasshi21", (255, 250, 215), 0.1, emis=4.0)
    Ry = mat("rays21", (255, 220, 70), 0.3, emis=2.0)
    objs, zg, ztop = _bulbo(Ye, tag="on")
    zc = zg + 0.42
    # centro más claro (filamento encendido) que se asoma por el frente
    objs.append(sphere((0, -0.2, zc), (0.12, 0.08, 0.18), Hi, seg=32))
    # rayitos cortos alrededor (como en los dibujos)
    for k in range(8):
        a = R(k * 45 + 22.5)
        x0, z0 = 0.62 * math.cos(a), zc + 0.05 + 0.78 * math.sin(a)
        x1, z1 = 0.9 * math.cos(a), zc + 0.05 + 1.1 * math.sin(a)
        if z0 < 0.25:
            continue
        objs.append(tube([(x0, -0.3, z0), (x1, -0.3, z1)], 0.05, Ry, poly=True))
    cam(sc, (0, 0, 0.7), 2.0, height=1.4)
    return sc


# ------------------------------------------------------------------ tira de luces
def lights21():
    """tira de luces suelta en el piso: cable verde oscuro en S con 7 lucecitas C9 de colores, acostadas apuntando
    hacia afuera del cable, vista un poco desde arriba"""
    sc = setup()
    Cb = mat("cable21", (30, 95, 50), 0.4)
    cols = [(235, 35, 50), (255, 200, 30), (40, 105, 245), (40, 190, 80), (255, 130, 25), (235, 35, 50),
            (40, 105, 245)]
    # camino del cable en S sobre el piso
    n = 60
    path = []
    for i in range(n + 1):
        t = i / n
        x = -1.5 + 3.0 * t
        y = 0.6 * math.sin(t * 2 * math.pi * 1.25)
        path.append((x, y, 0.06))
    tube(path, 0.06, Cb, res=8)
    # enchufe en una punta
    ex, ey, _ = path[0]
    box((ex - 0.12, ey, 0.09), (0.22, 0.16, 0.14), mat("plug21", (25, 80, 45), 0.4), 0.03)
    for dy in (-0.04, 0.04):
        box((ex - 0.28, ey + dy, 0.09), (0.12, 0.018, 0.045), mat("prong21", (200, 200, 205), 0.3, metal=0.8), 0.005)
    for k in range(7):
        t = (k + 0.6) / 7.4
        i = int(t * n)
        x, y, _ = path[i]
        x2, y2, _ = path[min(i + 1, n)]
        dx, dy = x2 - x, y2 - y
        L = math.hypot(dx, dy)
        nx, ny = -dy / L, dx / L  # normal del cable
        lado = 1 if k % 2 == 0 else -1
        ang = math.atan2(ny * lado, nx * lado)
        C = mat(f"bulbc21_{k}", cols[k], 0.22, emis=0.12)
        hi = mat("bulbhi21", (255, 255, 255), 0.1, emis=0.6)

        def una(C=C):
            ob, zg, zt = _bulbo(C, sc_=0.6, tag=f"t{k}")
            ob.append(sphere((-0.07, -0.1, zg + 0.24), (0.035, 0.03, 0.08), hi, seg=16))
            return ob
        objs = since(una)
        # acostada (apunta hacia afuera), con la rosca sobre el cable
        group(objs, loc=(x, y, 0.18), rot=(0, R(90), ang), scale=1.0)
    cam(sc, (0, 0, 0.1), 4.0, height=3.6)
    return sc


# ------------------------------------------------------------------ caja de adornos
def ornbox21():
    """caja de cartón abierta (marrón claro, solapas abiertas) llena de adornos que asoman: bolitas roja, dorada y
    azul, estrella dorada y una guirnalda plateada/dorada que cuelga del borde"""
    sc = setup()
    Ca = mat("carton21", (205, 150, 90), 0.75)
    Ci = mat("cartonin21", (150, 100, 55), 0.8)
    Cs = mat("cartonsol21", (220, 168, 108), 0.75)
    Tp = mat("cinta21", (235, 210, 160), 0.5)
    W, D, H, t = 1.4, 1.0, 0.8, 0.05
    # paredes y fondo (caja hueca)
    box((0, 0, t / 2), (W, D, t), Ci, 0.01)
    box((0, -D / 2 + t / 2, H / 2), (W, t, H), Ca, 0.015)
    box((0, D / 2 - t / 2, H / 2), (W, t, H), Ca, 0.015)
    box((-W / 2 + t / 2, 0, H / 2), (t, D, H), Ca, 0.015)
    box((W / 2 - t / 2, 0, H / 2), (t, D, H), Ca, 0.015)
    # interior más oscuro (para que se lea hueca)
    box((0, D / 2 - t - 0.005, H / 2), (W - 2 * t, 0.01, H - 0.02), Ci, 0.002)
    box((-W / 2 + t + 0.005, 0, H / 2), (0.01, D - 2 * t, H - 0.02), Ci, 0.002)
    box((W / 2 - t - 0.005, 0, H / 2), (0.01, D - 2 * t, H - 0.02), Ci, 0.002)
    # cinta de embalar despegada en el frente
    box((0, -D / 2 - 0.004, H - 0.12), (0.3, 0.01, 0.24), Tp, 0.005)
    # solapas abiertas, inclinadas hacia afuera
    fl = 0.42
    for (loc, size, rot) in [
        ((0, -D / 2 - 0.13, H + 0.15), (W - 0.04, 0.03, fl), (R(-38), 0, 0)),
        ((0, D / 2 + 0.13, H + 0.15), (W - 0.04, 0.03, fl), (R(38), 0, 0)),
        ((-W / 2 - 0.12, 0, H + 0.12), (0.03, D - 0.04, fl * 0.8), (0, R(32), 0)),
        ((W / 2 + 0.12, 0, H + 0.12), (0.03, D - 0.04, fl * 0.8), (0, R(-32), 0)),
    ]:
        box(loc, size, Cs, 0.012, rot=rot)
    # relleno: montón de adornos que asoman sobre el borde
    Rd = mat("ornred21", (230, 30, 45), 0.18, metal=0.2)
    Au = mat("orngold21", ORO, 0.22, metal=0.6, emis=0.05)
    Bl = mat("ornblue21", (40, 110, 245), 0.18, metal=0.2)
    Pu = mat("ornpurple21", (175, 70, 215), 0.2, metal=0.2)
    Cap = mat("orncap21", (215, 215, 225), 0.25, metal=0.8)
    Wh = mat("ornshine21", (255, 255, 255), 0.05, emis=1.5)

    def bola(x, y, z, r, m):
        sphere((x, y, z), (r, r, r), m, seg=40)
        cyl((x, y, z + r * 0.95), r * 0.25, r * 0.25, Cap)
        torus((x, y, z + r * 1.15), r * 0.12, r * 0.04, Cap, rot=(R(90), 0, 0))
        sphere((x - r * 0.35, y - r * 0.72, z + r * 0.38), (r * 0.12, r * 0.06, r * 0.16), Wh, seg=16)

    bola(-0.38, -0.12, H + 0.12, 0.27, Rd)
    bola(0.18, -0.18, H + 0.1, 0.25, Bl)
    bola(0.46, 0.15, H + 0.08, 0.22, Au)
    bola(-0.12, 0.22, H + 0.14, 0.24, Au)
    bola(-0.5, 0.25, H + 0.02, 0.18, Bl)
    bola(0.22, 0.3, H + 0.04, 0.18, Pu)
    bola(0.5, -0.25, H + 0.0, 0.16, Rd)
    # estrella dorada parada atrás, asomando por arriba
    shape(star_pts(5, 0.36, 0.16), Au, depth=0.05, bevel=0.03, loc=(0.02, 0.05, H + 0.48), rot=(R(80), 0, R(-8)))
    # guirnalda: tubo dorado con flecos (bolitas) que sale de adentro y cuelga por el frente
    Ti = mat("tinsel21", (235, 235, 245), 0.2, metal=0.7)
    Tg = mat("tinselg21", (255, 205, 60), 0.2, metal=0.7)
    gpts = [(-0.05, -0.1, H + 0.12), (-0.25, -0.4, H + 0.06), (-0.45, -D / 2 - 0.05, H - 0.02),
            (-0.4, -D / 2 - 0.08, H - 0.3), (-0.2, -D / 2 - 0.08, H - 0.45), (0.05, -D / 2 - 0.08, H - 0.32),
            (0.3, -D / 2 - 0.06, H - 0.12), (0.45, -D / 2 - 0.02, H + 0.02)]
    tube(gpts, 0.045, Tg)
    # flecos: bolitas plateadas/doradas a lo largo de la guirnalda (aprox. por interpolación lineal)
    for i in range(len(gpts) - 1):
        a, b = gpts[i], gpts[i + 1]
        for s in range(5):
            u = s / 5
            p = [a[j] + (b[j] - a[j]) * u for j in range(3)]
            for k in range(3):
                ang = R(k * 120 + s * 40 + i * 17)
                sphere((p[0] + 0.06 * math.cos(ang), p[1] - 0.02 + 0.04 * math.sin(ang), p[2] + 0.06 * math.sin(ang)),
                       (0.035, 0.035, 0.035), Ti if (k + s) % 2 else Tg, seg=12)
    cam(sc, (0, 0, 0.6), 2.6, height=2.4)
    return sc


OBJS = dict(bulb21_off=bulb21_off, bulb21_on=bulb21_on, lights21=lights21, ornbox21=ornbox21)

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

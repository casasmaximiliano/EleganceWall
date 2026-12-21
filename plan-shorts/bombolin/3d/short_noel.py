"""Short navideño en 3D DE VERDAD (21/12/2026, pedido del usuario: «el trineo y los personajes tienen que ser 360»).
Todo es Blender cuadro por cuadro (no sprites): el pueblo navideño, el trineo con Ramito, Papá Noel y Bombolín.

  0,0–3,4 s  solo el cielo: el trineo con Papá Noel baja en espiral (da una vuelta entera: se ve de todos lados)
  3,4–5,6 s  la cámara baja con él, aparece Bombolín mirando para arriba y el trineo aterriza en «¿Quién llegó?»
             con una explosión de nieve
  5,8–6,8 s  Papá Noel salta del trineo dando una vuelta en el aire y cae al lado de Bombolín («¡Ya llegó!»)
  7,0–fin    bailan los dos (rebote al compás, vaivén, giros de 360°, saltos) con la cámara girando despacito

Salida: CARPETA/f_0000.png … (RGBA, el cielo y la letra los pone redes/short_noel_post.py).
Uso: python3 short_noel.py CARPETA DESDE HASTA [--samples 12] [--prueba]   (cuadros a 60 fps; HASTA exclusivo)
"""
import json
import math
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys_argv0 = list(sys.argv)
OUT = sys.argv[1]
A0, B0 = int(sys.argv[2]), int(sys.argv[3])
SAMPLES = int(sys.argv[sys.argv.index("--samples") + 1]) if "--samples" in sys.argv else 12
PRUEBA = "--prueba" in sys.argv
FONDO = "--fondo" in sys.argv   # renderiza UNA vez el pueblo (sin personajes) con la cámara fija y lente muy abierto
LISTA = [int(x) for x in sys.argv[sys.argv.index("--lista") + 1].split(",")] if "--lista" in sys.argv else None
sys.argv = [sys.argv[0], os.path.join(OUT, "_tmp"), "__ninguno__"]
import bpy  # noqa: E402
from mathutils import Euler, Matrix, Vector  # noqa: E402
import modelos as M  # noqa: E402
import escenarios as S  # noqa: E402
import vistas as VI  # noqa: E402
import invitados as I  # noqa: E402
import objetos25 as O25  # noqa: E402

FPS = 60
W, H = (540, 960) if PRUEBA else (1080, 1920)
BEAT = 0.5  # 120 bpm
CANC = os.path.join(os.path.dirname(AQUI), "canciones", "noel")
ALIGN = json.load(open(os.path.join(CANC, "cancion_align.json")))
PALABRAS = [(w["start"], w["end"]) for w in ALIGN["words"] if w["text"].strip()]

PIPO_ALTO = 1.778
NOEL_ALTO = PIPO_ALTO * 1.55
PIPO_EN = Vector((1.15, 1.0, 0.0))
NOEL_EN = Vector((3.05, 1.35, 0.0))
TRINEO_EN = Vector((3.4, 4.3, 0.0))     # donde aterriza (detrás de los dos)
T_ATERRIZA = 5.55
T_SALTO0, T_SALTO1 = 5.85, 6.75


def smooth(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def lerp(a, b, u):
    return a + (b - a) * u


# ------------------------------------------------------------------ armado de la escena
def nuevos(antes):
    return [o for o in bpy.data.objects if o.name not in antes and o.parent is None]


def agrupar(objs, nombre):
    e = bpy.data.objects.new(nombre, None)
    bpy.context.scene.collection.objects.link(e)
    for o in objs:
        o.parent = e
    return e


def alto_de(objs):
    bpy.context.view_layer.update()
    zs = []
    for o in objs:
        for ob in [o] + list(o.children_recursive):
            if ob.type == "MESH":
                zs += [(ob.matrix_world @ Vector(c)).z for c in ob.bound_box]
    return max(zs) - min(zs), min(zs)


LUCES = [("key", (-3, -4, 5), 260, 4, (1, 0.96, 0.9)), ("fill", (4, -3, 2.5), 90, 5, (0.85, 0.9, 1)),
         ("rim", (0, 4, 4), 220, 3, (1, 1, 1))]   # las de modelos.camera_and_lights


def armar():
    sc = S.reset(W, H)
    sc.eevee.taa_render_samples = SAMPLES
    sc.render.fps = FPS
    sc.render.film_transparent = True
    sc.view_settings.exposure = 0.55
    S.camera(sc, True)
    cfg = VI.TEMAS["pueblo_navidad"]
    e, c = S.SUN[cfg["sun"]]
    S.sun(sc, e, c)
    if FONDO:
        cfg["build"]()
        return sc, None, None, None, [], [], []
    # personajes con LA MISMA luz y exposición con que se hicieron sus sprites de los episodios (modelos.py):
    # tres luces de área (principal, relleno y contraluz) que acompañan a quien está en foco; sin el sol azulado
    for o in [o for o in bpy.data.objects if o.type == "LIGHT"]:
        bpy.data.objects.remove(o, do_unlink=True)
    sc.view_settings.exposure = 0.35
    bg_ = sc.world.node_tree.nodes["Background"]
    bg_.inputs[0].default_value = (0.85, 0.9, 1.0, 1)
    bg_.inputs[1].default_value = 0.35
    for name, loc, energy, size, color in LUCES:
        L = bpy.data.lights.new(name, "AREA")
        L.energy, L.size, L.color = energy * 2.2, size * 1.8, color
        o = bpy.data.objects.new("luz_" + name, L)
        sc.collection.objects.link(o)
        o["rel"] = loc
    # los modelos de personajes arman su geometría en la escena actual (sin borrar nada ni poner cámara)
    M.reset = lambda: bpy.context.scene
    M.camera_and_lights = lambda *a, **k: None
    I.setup = lambda: bpy.context.scene
    # --- Bombolín (con la boca cerrada; la abierta aparte, para cantar)
    bocas = []
    m_orig = M.mouth

    def m_rec(*a, **k):
        antes_ = set(o.name for o in bpy.data.objects)
        r = m_orig(*a, **k)
        bocas.append([o for o in bpy.data.objects if o.name not in antes_])
        return r
    M.mouth = m_rec
    a = set(o.name for o in bpy.data.objects)
    M.bombolin(False, False)
    cerrada = [o for g in bocas for o in g]
    bocas.clear()
    M.mouth(0, -0.56, 1.2, 0.26, True)
    abierta = [o for g in bocas for o in g]
    M.mouth = m_orig
    pipo_objs = nuevos(a)
    h, z0 = alto_de(pipo_objs)
    pipo = agrupar(pipo_objs, "PIPO")
    pipo["k"] = PIPO_ALTO / h
    # --- Papá Noel (boca abierta: «¡jo, jo, jo!»)
    a = set(o.name for o in bpy.data.objects)
    I._noel_geo(0.7, saluda=True)
    noel_objs = nuevos(a)
    h, z0 = alto_de(noel_objs)
    noel = agrupar(noel_objs, "NOEL")
    noel["k"] = NOEL_ALTO / h
    # --- el trineo con Ramito y la bolsa (como sleigh25_vuelo, pero sin Papá Noel: él va aparte para saltar)
    a = set(o.name for o in bpy.data.objects)
    O25._trineo()
    b0 = set(o.name for o in bpy.data.objects)
    O25._bolsa((-0.85, 0.45, 0.95), 0.55)
    r0 = set(o.name for o in bpy.data.objects)
    I._reno_geo(0)
    reno = nuevos(r0)
    O25.group(reno, (2.7, 0.0, 0.55), (0, 0, math.radians(90)), 0.72)
    Rp = M.mat("reins25", (120, 70, 40), 0.7)
    O25.tube([(0.8, -0.3, 1.05), (1.6, -0.2, 1.0), (2.3, -0.15, 0.85)], 0.02, Rp)
    O25.tube([(0.8, 0.3, 1.05), (1.6, 0.2, 1.0), (2.3, 0.15, 0.85)], 0.02, Rp)
    trineo = agrupar(nuevos(a), "TRINEO")
    # tamaño: Papá Noel sentado tiene el mismo tamaño que parado (no cambia al saltar)
    trineo["k"] = noel["k"] / 0.72 * 0.95
    # --- la nube de nieve del aterrizaje
    Sn = M.mat("puff", (250, 252, 255), 0.9)
    puff = []
    for j in range(22):
        ang = j * 2 * math.pi / 22 + 0.4 * (j % 2)
        o = M.sphere((0, 0, 0), (1, 1, 0.8), Sn, seg=16, name="puff")
        o["ang"] = ang
        o["r"] = 0.9 + 0.3 * (j % 4)
        o["zz"] = 0.2 + 0.25 * (j % 3)
        puff.append(o)
    return sc, pipo, noel, trineo, cerrada, abierta, puff


# ------------------------------------------------------------------ animación (función pura del tiempo)
def vuelo(t):
    """Posición, rumbo (yaw) y alabeo del trineo. Baja en espiral (una vuelta entera) y planea hasta aterrizar."""
    C = Vector((2.5, 15.0, 0.0))
    t0, t1 = 0.0, T_ATERRIZA
    u = min(1.0, max(0.0, (t - t0) / (t1 - t0)))
    th = lerp(math.radians(-30), math.radians(-30 - 400), u)     # da más de una vuelta
    r = lerp(6.0, 3.0, u)
    z = 17.0 * (1.0 - u ** 2.4)
    p = C + Vector((r * math.cos(th), r * math.sin(th), 0.0))
    # el último tramo se funde con la recta de aterrizaje
    w = smooth((u - 0.62) / 0.38)
    p = p.lerp(TRINEO_EN, w)
    p.z = z
    # rumbo = tangente de la espiral (sentido horario)
    yaw_sp = th - math.pi / 2
    yaw_fin = math.radians(-8)  # aterriza casi de costado a la cámara, mirando a la derecha
    yaw = lerp(yaw_sp, yaw_fin + 2 * math.pi * round((yaw_sp - yaw_fin) / (2 * math.pi)), w)
    roll = math.radians(24) * (1 - w)
    pitch = math.radians(-10) * (1 - w)
    return p, yaw, roll, pitch


CENTRO = (PIPO_EN + NOEL_EN) / 2 + Vector((0, 0, 1.05))
CAM_LOC = CENTRO + Vector((0.0, -6.3, 0.55))
F_FONDO = 10.0                      # lente del fondo (muy abierto: tiene todo el cielo por donde baja el trineo)
FONDO_RES = (4320, 7680) if not PRUEBA else (1080, 1920)


def cam_rot():
    return (CENTRO - CAM_LOC).normalized().to_track_quat("-Z", "Y").to_euler()


def a_camara(P):
    """Punto del mundo en coordenadas de la cámara fija (x derecha, y arriba, z hacia atrás)."""
    R = cam_rot().to_matrix()
    return R.transposed() @ (P - CAM_LOC)


def cam_at(t):
    """Lente y desplazamiento (shift) de la cámara fija: mira al cielo siguiendo al trineo, baja hasta Bombolín y
    después acompaña el baile con un zoom y un vaivén suaves."""
    p, *_ = vuelo(min(t, T_ATERRIZA))
    u_baile = smooth((t - 4.3) / 1.6)
    tgt = (p + Vector((0, 0, 1.6))).lerp(CENTRO + Vector((0, 0, 0.1)), u_baile)
    lens = lerp(40.0, 33.0, u_baile)
    if t > 7.0:
        lens += 2.5 * smooth((t - 7.0) / 20.0) + 0.6 * math.sin((t - 7.0) * 2 * math.pi / 8.0)
    q = a_camara(tgt)
    sx = lens * q.x / -q.z / 36.0
    sy = lens * q.y / -q.z / 36.0
    if t > 7.0:
        sx += 0.012 * math.sin((t - 7.0) * 2 * math.pi / 11.0)
    s = t - T_ATERRIZA
    if 0 <= s < 0.35:  # golpe del aterrizaje
        sy += 0.006 * math.sin(s * 70) * (1 - s / 0.35)
    return lens, sx, sy


def paso(t, lado):
    """Baile al compás: devuelve (dz, rot_x, rot_y, yaw, escala_z). lado = +1/-1 (espejo entre los dos)."""
    if t < 7.0:
        return 0.0, 0.0, 0.0, 0.0, 1.0
    b = (t - 7.0) / BEAT
    compas = int(b // 4) % 4
    fb = b % 1.0
    rebote = abs(math.sin(math.pi * fb))
    dz, rx, ry, yaw, sz = 0.07 * rebote, 0.0, 0.0, 0.0, 1.0 - 0.06 * (1 - rebote)
    bb = b % 4
    if compas == 0:    # vaivén de lado a lado
        ry = math.radians(12) * math.sin(math.pi * b / 2) * lado
    elif compas == 1:  # vuelta entera (360°) en los tiempos 2 y 3
        if 1.0 <= bb < 3.0:
            yaw = 2 * math.pi * smooth((bb - 1.0) / 2.0) * lado
    elif compas == 2:  # saltitos
        dz = 0.45 * abs(math.sin(math.pi * fb))
        sz = 1.0 + 0.08 * math.sin(math.pi * fb) - 0.1 * (fb < 0.12 or fb > 0.88)
    else:              # se inclinan uno hacia el otro y se miran
        ry = math.radians(14) * smooth(min(bb, 4 - bb)) * lado
        yaw = math.radians(28) * math.sin(math.pi * bb / 2) * lado
    return dz, rx, ry, yaw, sz


def poner_camara(cam, lens, sx, sy):
    cam.location = CAM_LOC
    cam.rotation_euler = cam_rot()
    cam.data.lens = lens
    cam.data.sensor_fit = "VERTICAL"
    cam.data.sensor_height = 36.0
    cam.data.sensor_width = 36.0
    cam.data.shift_x, cam.data.shift_y = sx, sy
    cam.data.clip_start, cam.data.clip_end = 0.1, 400.0


def cantando(t):
    return any(a - 0.03 <= t < b + 0.05 for a, b in PALABRAS)


def poner(o, loc, rot, k, sz=1.0):
    o.location = loc
    o.rotation_euler = Euler(rot, "XYZ")
    o.scale = (k, k, k * sz)


def aplicar(t, sc, pipo, noel, trineo, cerrada, abierta, puff):
    cam = sc.camera
    lens, sx, sy = cam_at(t)
    poner_camara(cam, lens, sx, sy)
    # las luces acompañan al foco (el trineo en el cielo, después los dos que bailan); a la escala de los personajes
    pv, *_ = vuelo(min(t, T_ATERRIZA))
    foco = (pv + Vector((0, 0, 1.0))).lerp(CENTRO, smooth((t - 4.3) / 1.6))
    for o in bpy.data.objects:
        if o.name.startswith("luz_"):
            rel = Vector(o["rel"]) * 1.4
            o.location = foco + rel
            o.rotation_euler = (foco - o.location).normalized().to_track_quat("-Z", "Y").to_euler()
    # trineo
    p, yaw, roll, pitch = vuelo(t)
    kt = trineo["k"]
    s = t - T_ATERRIZA
    sq = 1.0
    if 0 <= s < 0.5:  # aplastado y rebote al tocar el piso
        sq = 1.0 - 0.18 * math.exp(-s * 9) * math.cos(s * 30)
    trineo.location = p
    trineo.rotation_euler = Euler((roll, pitch, yaw), "XYZ")
    trineo.scale = (kt, kt, kt * sq)
    # Papá Noel: sentado en el trineo, después salta dando una vuelta y baila
    kn = noel["k"]
    mt = Matrix.Translation(p) @ Euler((roll, pitch, yaw), "XYZ").to_matrix().to_4x4() @ Matrix.Diagonal((kt, kt, kt * sq, 1))
    seat = mt @ Vector((-0.4, 0.0, 0.4))
    yaw_seat = yaw + math.radians(70)  # sentado mirando un poco a la cámara
    if t < T_SALTO0:
        poner(noel, seat, (roll, pitch, yaw_seat), kn)
    elif t < T_SALTO1:
        u = (t - T_SALTO0) / (T_SALTO1 - T_SALTO0)
        q = seat.lerp(NOEL_EN, smooth(u))
        q.z = lerp(seat.z, 0.0, u) + 1.5 * 4 * u * (1 - u)
        y_fin = 2 * math.pi * 1 + 0.0
        poner(noel, q, (0, 0, lerp(yaw_seat, y_fin, smooth(u))), kn)
    else:
        dz, rx, ry, yw, sz = paso(t, -1)
        cara = math.radians(-12)  # un poquito hacia Bombolín
        poner(noel, NOEL_EN + Vector((0, 0, dz)), (rx, ry, cara + yw), kn, sz)
    # Bombolín: mira el cielo, salta de sorpresa al aterrizar y baila
    kp = pipo["k"]
    if t < 7.0:
        mira = smooth((t - 3.0) / 0.8) * (1 - smooth((t - 6.0) / 0.6))
        dz = 0.5 * max(0.0, math.sin(math.pi * (t - 5.6) / 0.5)) if 5.6 <= t < 6.1 else 0.0
        poner(pipo, PIPO_EN + Vector((0, 0, dz)), (math.radians(-14) * mira, 0, math.radians(18) * mira), kp)
    else:
        dz, rx, ry, yw, sz = paso(t, 1)
        poner(pipo, PIPO_EN + Vector((0, 0, dz)), (rx, ry, math.radians(12) + yw), kp, sz)
    abre = t >= 4.0 and cantando(t)
    for o in cerrada:
        o.hide_render = abre
    for o in abierta:
        o.hide_render = not abre
    # nube de nieve
    for o in puff:
        if 0 <= s < 0.9:
            g = smooth(s / 0.15)
            fade = 1.0 - smooth((s - 0.25) / 0.6)
            rr = o["r"] * (0.5 + 1.2 * g + 0.8 * s)
            o.location = TRINEO_EN + Vector((math.cos(o["ang"]) * rr * 1.3, math.sin(o["ang"]) * rr * 0.6,
                                             o["zz"] + 0.9 * s))
            k = (0.2 + 0.3 * g) * fade
            o.scale = (k, k, k * 0.8)
            o.hide_render = k < 0.02
        else:
            o.hide_render = True


def sombras(sc, objs, t):
    """Dónde van las sombras de contacto (las dibuja el armado final): pie de cada uno en píxeles y su ancho."""
    from bpy_extras.object_utils import world_to_camera_view
    cam = sc.camera
    bpy.context.view_layer.update()
    out = []
    pipo, noel, trineo = objs[0], objs[1], objs[2]
    for o, ancho, alto_max in ((pipo, 1.0, 1.2), (noel, 1.3, 1.6), (trineo, 3.4, 4.0)):
        P = o.matrix_world.translation
        if P.z > alto_max:
            continue
        a = world_to_camera_view(sc, cam, Vector((P.x, P.y, 0.0)))
        b = world_to_camera_view(sc, cam, Vector((P.x + ancho / 2, P.y, 0.0)))
        if a.z <= 0:
            continue
        out.append(dict(u=a.x, v=1 - a.y, r=abs(b.x - a.x), k=max(0.0, 1 - P.z / alto_max)))
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    escena = armar()
    sc = escena[0]
    objs = escena[1:]
    if FONDO:
        sc.render.resolution_x, sc.render.resolution_y = FONDO_RES
        sc.eevee.taa_render_samples = max(SAMPLES, 24)
        poner_camara(sc.camera, F_FONDO, 0.0, 0.0)
        sc.render.filepath = os.path.join(OUT, "fondo.png")
        bpy.ops.render.render(write_still=True)
        json.dump(dict(f=F_FONDO, res=FONDO_RES), open(os.path.join(OUT, "fondo.json"), "w"))
        print("LISTO fondo", flush=True)
        return
    a = A0
    paso_ = int(sys_argv0[sys_argv0.index("--paso") + 1]) if "--paso" in sys_argv0 else 1
    for f in (LISTA or range(A0, B0, paso_)):
        if os.path.exists(os.path.join(OUT, f"f_{f:04d}.png")):
            continue
        sc.frame_set(f)
        aplicar(f / FPS, sc, *objs)
        sc.render.filepath = os.path.join(OUT, f"f_{f:04d}.png")
        bpy.ops.render.render(write_still=True)
        lens, sx, sy = cam_at(f / FPS)
        json.dump(dict(lens=lens, sx=sx, sy=sy, sombras=sombras(sc, objs, f / FPS)),
                  open(os.path.join(OUT, f"f_{f:04d}.json"), "w"))
        print("CUADRO", f, flush=True)
        a = f
    print("LISTO", A0, B0, a, flush=True)


if __name__ == "__main__":
    main()

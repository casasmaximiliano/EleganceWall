"""Momentos clave en 3D de verdad (fase 4 del plan de objetos, 13/12/2026): física de Blender (cuerpos rígidos
pegados con uniones que se rompen con el golpe) renderizada con la MISMA cámara y la MISMA luz de una vista del
mundo 3D, para componerla en el video encima del fondo y junto con los personajes (episodios/vivos.py).

Salida en CARPETA/<nombre>/:
  c_0000.png ...  el objeto (fondo transparente), a 60 cuadros por segundo
  s_0000.png ...  la sombra que hace sobre el piso y los muebles (gris = cuánto oscurece; transparente = nada)
  info.json       fps, cuadros, resolución, tema, vista, profundidad del objeto en cada cuadro y el cuadro del golpe
El primer cuadro es el objeto entero y quieto (se usa también antes del momento: así el objeto ya está «en el
cuarto», con su luz y su perspectiva) y el último, los pedazos quietos en el piso.

Uso: python3 momentos.py CARPETA nombre [--prueba]
"""
import json
import math
import os
import random
import sys

import bpy
from mathutils import Matrix, Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
OUT, NOMBRE = sys.argv[1], sys.argv[2]
PRUEBA = "--prueba" in sys.argv
SOLO_FISICA = "--solo-fisica" in sys.argv  # simula y muestra dónde quedan los pedazos, sin renderizar
sys.argv = [sys.argv[0], os.path.join(OUT, "_tmp"), "__ninguno__"]  # escenarios.py no renderiza nada al importarlo
import modelos as M  # noqa: E402
import escenarios as S  # noqa: E402
import objetos17 as J  # noqa: E402
from modelos import mat  # noqa: E402

VISTAS = os.environ.get("BOMBOLIN_VISTAS", "")
FPS = 60
POR_CORRIDA = 10  # cuadros nuevos por corrida (correr de nuevo hasta que diga LISTO)

# ------------------------------------------------------------------ momentos disponibles
MOMENTOS = {
    # el jarrón de Abu en la mesita del cuarto: se inclina, cae al piso y se rompe en pedazos
    "jarron_mesita": dict(tema="room", vista="general", sol="room", objeto="jarron", x=-2.45, y=4.05, z=0.67,
                          alto=0.95, hacia=(0.25, -1.0), mesa=dict(c=(-2.6, 4.6), r=0.85, alto=0.67), dur=2.6),
    # el mismo jarrón parado en el piso, que se cae para adelante (lo choca alguien)
    "jarron_piso": dict(tema="room", vista="general", sol="room", objeto="jarron", x=1.2, y=1.0, z=0.0, alto=1.1,
                        hacia=(-0.2, -1.0), mesa=None, dur=2.4),
}


def _sel(obs, activo):
    bpy.ops.object.select_all(action="DESELECT")
    for o in obs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = activo


def _aplicar(o):
    _sel([o], o)
    for md in list(o.modifiers):
        bpy.ops.object.modifier_apply(modifier=md.name)


def jarron_en_pedazos(k, seed=3):
    """El jarrón de objetos17 partido en pedazos (bandas de altura × sectores con dientes), cada uno con sus
    lunares; más el ramo de girasoles aparte. Devuelve la lista de objetos (todavía sin escalar)."""
    rnd = random.Random(seed)
    m, rim = mat("jarron17", J.MORADO, 0.3), mat("canto17", (245, 235, 225), 0.7)
    piezas = []
    bandas = [(0.0, 0.42), (0.42, 0.9), (0.9, 1.3), (1.3, J.ALTO)]
    for b, (z0, z1) in enumerate(bandas):
        n = 1 if b == 0 else (5 if b < 3 else 3)  # la base sale entera (como pasa de verdad)
        off = rnd.uniform(0, 2 * math.pi / n)
        cortes = sorted(off + 2 * math.pi * (i + rnd.uniform(-0.18, 0.18)) / n for i in range(n))
        for i in range(n):
            a0 = cortes[i] if n > 1 else 0.0
            a1 = (cortes[(i + 1) % n] + (2 * math.pi if i == n - 1 else 0)) if n > 1 else 2 * math.pi
            antes = set(bpy.data.objects)
            p = J._torno(m, a0, a1, z0, z1, n=64, nz=10, grosor=0.04, name=f"pedazo{b}_{i}", jag=0.05 if b else 0.0,
                         seed=rnd.randint(1, 999), rim=rim)
            try:
                J._lunares(a0, a1, z0, z1)
            except Exception:
                pass
            extra = [o for o in set(bpy.data.objects) - antes if o is not p and o.type == "MESH"]
            _aplicar(p)
            for o in extra:
                _aplicar(o)
            if extra:
                _sel([p] + extra, p)
                bpy.ops.object.join()
            piezas.append(p)
    antes = set(bpy.data.objects)
    J._ramo()
    ramo = [o for o in set(bpy.data.objects) - antes if o.type == "MESH"]
    for o in ramo:
        _aplicar(o)
    _sel(ramo, ramo[0])
    bpy.ops.object.join()
    ramo[0].name = "ramo"
    piezas.append(ramo[0])
    bpy.context.scene.cursor.location = (0, 0, 0)
    for p in piezas:  # escala desde el origen del mundo (la base del jarrón) y origen en el centro de cada pedazo
        _sel([p], p)
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
        p.scale = (k, k, k)
        bpy.ops.object.transform_apply(scale=True)
        bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
    return piezas


def camara_de_vista(sc, tema, vista, W, H):
    with open(os.path.join(VISTAS, f"{tema}_{vista}.json")) as f:
        js = json.load(f)
    c = js["camara"]
    S.camera(sc, False)
    cam = sc.camera
    cam.location = c["loc"]
    cam.rotation_euler = c["rot_euler"]
    cam.data.lens, cam.data.sensor_width, cam.data.sensor_fit = c["lens_mm"], c["sensor_w_mm"], "HORIZONTAL"
    cam.data.shift_x, cam.data.shift_y = c["shift"]
    sc.render.resolution_x, sc.render.resolution_y = W, H
    return js


def profundidad(cam, p):
    """Profundidad de cámara (como la de mundo.py): distancia a lo largo de la mirada."""
    v = cam.matrix_world.inverted() @ Vector(p)
    return -v.z


def main():
    cfg = MOMENTOS[NOMBRE]
    W, H = (960, 540) if PRUEBA else (1920, 1080)
    dst = os.path.join(OUT, NOMBRE)
    os.makedirs(dst, exist_ok=True)
    sc = S.reset(W, H)
    sc.render.film_transparent = True
    sc.eevee.taa_render_samples = 8 if PRUEBA else 24
    camara_de_vista(sc, cfg["tema"], cfg["vista"], W, H)
    e, col = S.SUN[cfg["sol"]]
    S.sun(sc, e, col)
    M._mats.clear()
    k = cfg["alto"] / J.ALTO
    piezas = jarron_en_pedazos(k)
    base = Vector((cfg["x"], cfg["y"], cfg["z"]))
    for p in piezas:
        p.location += base
    # piso y mesa: chocan, reciben la sombra (en la pasada de sombra) y no se ven en la del objeto
    blanco = mat("sombra_piso", (255, 255, 255), 0.95)
    bpy.ops.mesh.primitive_plane_add(size=30, location=(cfg["x"], cfg["y"], 0.0))
    piso = bpy.context.object
    piso.data.materials.append(blanco)
    receptores = [piso]
    if cfg.get("mesa"):
        mz = cfg["mesa"]
        bpy.ops.mesh.primitive_cylinder_add(radius=mz["r"], depth=0.08, location=(mz["c"][0], mz["c"][1],
                                                                                    mz["alto"] - 0.04))
        mesa = bpy.context.object
        mesa.data.materials.append(blanco)
        receptores.append(mesa)
    # física en dos simulaciones (si los pedazos caen pegados, sus dientes se pisan y la física los hace saltar):
    # 1) el jarrón ENTERO como un solo cuerpo se inclina, cae de la mesa y pega en el piso;
    # 2) en el cuadro del golpe se cambia por los pedazos (en la misma pose) y un estallido corto los desparrama.
    QUIETO, EMPUJE = 18, 14  # cuadros quieto y cuadros de empujón
    N = int(cfg["dur"] * FPS)
    sc.render.fps = FPS
    cam = sc.camera
    m0 = {p.name: p.matrix_world.copy() for p in piezas}
    # la trayectoria se guarda la primera vez: la física no sale igual en cada corrida y Blender se cierra solo
    # cada ~16 renders, así que los reintentos renderizan exactamente la misma caída
    trayf = os.path.join(dst, "trayectoria.json")
    if os.path.exists(trayf) and not SOLO_FISICA:
        with open(trayf) as f:
            js_ = json.load(f)
        golpe, vel = js_["golpe"], Vector(js_["vel"])
        tray = [{n: Matrix(m) for n, m in fr.items()} for fr in js_["tray"]]
    else:

        def mundo_fisico(n):
            sc.frame_start, sc.frame_end = 0, n
            bpy.ops.rigidbody.world_add()
            rw = sc.rigidbody_world
            rw.point_cache.frame_start, rw.point_cache.frame_end = 0, n
            rw.substeps_per_frame, rw.solver_iterations = 20, 20
            for r in receptores:
                _sel([r], r)
                bpy.ops.rigidbody.object_add()
                r.rigid_body.type = "PASSIVE"
                r.rigid_body.friction, r.rigid_body.restitution = 0.8, 0.15
                r.rigid_body.collision_collections[1] = True

        def sin_fisica(obs):
            for o in obs:
                o.animation_data_clear()
                if o.rigid_body:
                    _sel([o], o)
                    bpy.ops.rigidbody.object_remove()
            for r in receptores:
                if r.rigid_body:
                    _sel([r], r)
                    bpy.ops.rigidbody.object_remove()
            bpy.ops.rigidbody.world_remove()

        # --- 1) entero
        copias = []
        for p in piezas:
            o = p.copy()
            o.data = p.data.copy()
            sc.collection.objects.link(o)
            copias.append(o)
        _sel(copias, copias[0])
        bpy.ops.object.join()
        ent = copias[0]
        ent.name = "entero"
        _sel([ent], ent)
        bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
        mundo_fisico(N)
        _sel([ent], ent)
        bpy.ops.rigidbody.object_add()
        rb = ent.rigid_body
        rb.mass, rb.collision_shape, rb.collision_margin = 1.0, "CONVEX_HULL", 0.005
        rb.friction, rb.restitution = 0.6, 0.2
        hx, hy = cfg["hacia"]
        n = math.hypot(hx, hy)
        hx, hy = hx / n, hy / n
        piv = base + Vector((hx, hy, 0)) * 0.32 * k
        eje = Vector((-hy, hx, 0))
        e0 = ent.matrix_world.copy()
        for f in range(0, QUIETO + EMPUJE + 1):
            ang = 0.0 if f <= QUIETO else math.radians(24) * ((f - QUIETO) / EMPUJE) ** 1.5
            ent.matrix_world = Matrix.Translation(piv) @ Matrix.Rotation(ang, 4, eje) @ Matrix.Translation(-piv) @ e0
            ent.keyframe_insert("location", frame=f)
            ent.keyframe_insert("rotation_euler", frame=f)
            rb.kinematic = True
            rb.keyframe_insert("kinematic", frame=f)
        rb.kinematic = False
        rb.keyframe_insert("kinematic", frame=QUIETO + EMPUJE + 1)
        vs = [v.co.copy() for v in list(ent.data.vertices)[::max(1, len(ent.data.vertices) // 400)]]
        E, golpe = [], None
        for f in range(0, N + 1):
            sc.frame_set(f)
            M_ = ent.matrix_world.copy()
            E.append(M_)
            if f > QUIETO + EMPUJE and min((M_ @ v).z for v in vs) < 0.04:
                golpe = f
                break
        if golpe is None:
            raise SystemExit("el jarrón no llegó al piso")
        if SOLO_FISICA:
            print("e0", tuple(e0.translation), "E0", tuple(E[0].translation), "Eg", tuple(E[golpe].translation),
                  "minz", min((E[golpe] @ v).z for v in vs), "maxz", max((E[golpe] @ v).z for v in vs), flush=True)
            print("m0", [tuple(round(x, 2) for x in m0[p.name].translation) for p in piezas[:4]], flush=True)
        sin_fisica([ent])
        bpy.data.objects.remove(ent)
        tray = []
        for f in range(golpe):
            D = E[f] @ E[0].inverted()
            tray.append({p.name: D @ m0[p.name] for p in piezas})
        vel = (E[golpe].translation - E[golpe - 1].translation) * FPS
        D = E[golpe] @ E[0].inverted()
        # --- 2) pedazos
        mundo_fisico(N - golpe)
        centro = Vector()
        for p in piezas:
            M_ = D @ m0[p.name]
            loc, rot, esc = M_.decompose()
            p.matrix_world = Matrix.LocRotScale(loc, rot, esc * 0.94)  # un poquito más chicos: sin dientes pisados
            centro += loc
        centro /= len(piezas)
        for p in piezas:
            _sel([p], p)
            bpy.ops.rigidbody.object_add()
            rb = p.rigid_body
            rb.mass = 0.3 if p.name != "ramo" else 0.15
            rb.collision_shape, rb.collision_margin = "CONVEX_HULL", 0.004
            rb.friction, rb.restitution = 0.85, 0.2
            rb.linear_damping, rb.angular_damping = 0.3, 0.4
            if p.name == "ramo":
                rb.collision_collections[0], rb.collision_collections[1] = False, True
            # el impulso: 3 cuadros cinemáticos que siguen la caída y se abren hacia afuera (la física hereda la velocidad)
            fuera = (p.matrix_world.translation - centro)
            fuera.z = 0
            if fuera.length > 1e-4:
                fuera.normalize()
            alto_p = p.matrix_world.translation.z
            vz = vel.z * 0.8 if alto_p > 0.3 * k * J.ALTO else 0.9  # los de arriba siguen cayendo; los del piso rebotan
            v = Vector((vel.x * 0.3, vel.y * 0.3, vz)) + fuera * (0.7 if p.name != "ramo" else 0.3)
            mp = p.matrix_world.copy()
            giro = Matrix.Rotation(0.0, 4, "Z")
            for f in range(0, 3):
                t = f / FPS
                giro = Matrix.Rotation(0.12 * f, 4, (fuera.cross(Vector((0, 0, 1))) or Vector((1, 0, 0))).normalized())
                p.matrix_world = Matrix.Translation(v * t) @ Matrix.Translation(mp.translation) @ giro @ \
                    Matrix.Translation(-mp.translation) @ mp
                p.keyframe_insert("location", frame=f)
                p.keyframe_insert("rotation_euler", frame=f)
                rb.kinematic = True
                rb.keyframe_insert("kinematic", frame=f)
            rb.kinematic = False
            rb.keyframe_insert("kinematic", frame=3)
        for f in range(0, N - golpe + 1):
            sc.frame_set(f)
            tray.append({p.name: p.matrix_world.copy() for p in piezas})
        sin_fisica(piezas)
        with open(trayf, "w") as f:
            json.dump(dict(golpe=golpe, vel=list(vel), tray=[{n: [list(r) for r in m] for n, m in fr.items()}
                                                              for fr in tray]), f)
    zs = []
    for fr in tray:
        cen = sum((m.translation for m in fr.values()), Vector()) / len(fr)
        zs.append(round(profundidad(cam, cen), 4))
    print("golpe", golpe, "vel", tuple(round(x, 2) for x in vel), "fin",
          [tuple(round(x, 2) for x in m.translation) for m in tray[-1].values()][:6], flush=True)
    if SOLO_FISICA:
        for f in range(golpe - 2, len(tray), 6):
            print(f, [tuple(round(x, 2) for x in tray[f][p.name].translation) for p in piezas[:4]], flush=True)
        return
    paso = 4 if PRUEBA else 1
    # se renderiza solo el rectángulo por donde pasan los pedazos (más margen para la sombra): mucho más rápido
    from bpy_extras.object_utils import world_to_camera_view
    us, vs_ = [], []
    for fr in tray[::2]:
        for p in piezas:
            for c in p.bound_box:
                q = world_to_camera_view(sc, cam, fr[p.name] @ Vector(c))
                us.append(q.x)
                vs_.append(q.y)
    mu, mv = 0.12 * (max(us) - min(us)) + 0.02, 0.12 * (max(vs_) - min(vs_)) + 0.02
    sc.render.use_border, sc.render.use_crop_to_border = True, False
    sc.render.border_min_x, sc.render.border_max_x = max(0.0, min(us) - mu), min(1.0, max(us) + mu)
    sc.render.border_min_y, sc.render.border_max_y = max(0.0, min(vs_) - mv), min(1.0, max(vs_) + mv)
    import shutil

    def igual(a, b):
        return all(all(abs(a[n][i][j] - b[n][i][j]) < 1e-5 for i in range(4) for j in range(4)) for n in a)
    hechos = 0
    for f in range(0, len(tray), paso):
        if os.path.exists(os.path.join(dst, f"c_{f:04d}.png")) and \
                os.path.exists(os.path.join(dst, f"_s1_{f:04d}.png")) and os.path.exists(os.path.join(dst, "_s0.png")):
            continue  # ya estaba (Blender a veces se cierra solo en renders largos: se vuelve a correr y sigue)
        hechos += 1
        if hechos > POR_CORRIDA:  # Blender se cierra solo después de ~16 renders: se corta antes y se vuelve a correr
            print("SIGUE", f, flush=True)
            sys.exit(3)
        if f >= paso and igual(tray[f], tray[f - paso]):  # quieto: el mismo cuadro que el anterior
            shutil.copy(os.path.join(dst, f"c_{f - paso:04d}.png"), os.path.join(dst, f"c_{f:04d}.png"))
            shutil.copy(os.path.join(dst, f"_s1_{f - paso:04d}.png"), os.path.join(dst, f"_s1_{f:04d}.png"))
            continue
        for p in piezas:
            p.matrix_world = tray[f][p.name]
        # pasada del objeto
        for r in receptores:
            r.hide_render = True
        for p in piezas:
            p.hide_render, p.visible_camera = False, True
        sc.render.filepath = os.path.join(dst, f"c_{f:04d}.png")
        bpy.ops.render.render(write_still=True)
        # pasada de sombra: el piso blanco con la sombra de los pedazos (que no se ven) y sin ellos
        for r in receptores:
            r.hide_render = False
        for p in piezas:
            p.visible_camera = False
        sc.render.filepath = os.path.join(dst, f"_s1_{f:04d}.png")
        bpy.ops.render.render(write_still=True)
        if f == 0:
            for p in piezas:
                p.hide_render = True
            sc.render.filepath = os.path.join(dst, "_s0.png")
            bpy.ops.render.render(write_still=True)
        print("cuadro", f, flush=True)
    # sombra = cuánto se oscurece el piso blanco
    import numpy as np
    from PIL import Image
    s0 = np.asarray(Image.open(os.path.join(dst, "_s0.png")).convert("RGBA")).astype(np.float32)
    for f in range(0, len(tray), paso):
        p1 = os.path.join(dst, f"_s1_{f:04d}.png")
        s1 = np.asarray(Image.open(p1).convert("RGBA")).astype(np.float32)
        l0 = s0[..., :3].mean(-1) + 1.0
        l1 = s1[..., :3].mean(-1) + 1.0
        a = np.clip(1.0 - l1 / l0, 0, 1) * (s0[..., 3] / 255.0)
        a = np.where(a > 0.03, a, 0) * 0.75
        out = np.zeros(s0.shape, np.uint8)
        out[..., 0:3] = (30, 20, 40)
        out[..., 3] = (a * 255).astype(np.uint8)
        Image.fromarray(out).save(os.path.join(dst, f"s_{f:04d}.png"))
        os.remove(p1)
    os.remove(os.path.join(dst, "_s0.png"))
    info = dict(fps=FPS, cuadros=len(tray), paso=paso, res=[W, H], tema=cfg["tema"], vista=cfg["vista"], z=zs,
                golpe=golpe, quieto=QUIETO, x=cfg["x"], y=cfg["y"])
    with open(os.path.join(dst, "info.json"), "w") as f:
        json.dump(info, f)
    print("LISTO", NOMBRE, "golpe en el cuadro", golpe, flush=True)


if __name__ == "__main__":
    main()

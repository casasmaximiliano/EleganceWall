"""Objetos que pertenecen al escenario (fase 2 del plan de objetos, 14/12/2026).

Renderiza un objeto 3D (de los OBJS de 3d/objetos*.py) DENTRO del escenario del mundo 3D: se arma el tema completo
(con sus luces), se pone el objeto en su lugar y se renderiza con la cámara de cada vista. El escenario queda como
«holdout» (no se ve, pero tapa lo que tiene delante), así el objeto sale con la luz del cuarto, la perspectiva justa
y cortado por los muebles que están delante. La sombra se saca comparando el escenario con y sin el objeto: cae de
verdad sobre la mesa, la alfombra o la cama.

Salida en CARPETA/<tema>/<clave>/ (clave = escena3d.clave(sp, x, y, z, alto, giro)):
  <vista>_c.png   el objeto (fondo transparente), del tamaño de la vista escalada a --ancho
  <vista>_s.png   su sombra (gris con alfa)
  info.json       sp, x, y, z, alto, giro, ancho y por vista: profundidad del centro del objeto

Uso: python3 en_escena.py CARPETA TEMA SP X Y Z ALTO [--giro G] [--vistas general,izq] [--ancho 2560]
Cada vista se renderiza en un proceso aparte (Blender se cierra solo después de muchos renders).
"""
import json
import math
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
ARGS = sys.argv[1:]
OUT, TEMA, SP = ARGS[0], ARGS[1], ARGS[2]
X, Y, Z, ALTO = (float(a) for a in ARGS[3:7])


def _op(nombre, defecto=None):
    return ARGS[ARGS.index(nombre) + 1] if nombre in ARGS else defecto


GIRO = float(_op("--giro", 0.0))
ANCHO = int(_op("--ancho", 2560))
UNA_VISTA = _op("--vista")
SAMPLES = int(_op("--samples", 20))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "episodios"))
import escena3d as E3  # noqa: E402  (sin Blender: claves y rutas)

DST = os.path.join(OUT, TEMA, E3.clave(SP, X, Y, Z, ALTO, GIRO))
TMP = os.path.join(OUT, "_tmp")
sys.argv = [sys.argv[0], TMP]  # vistas.py, escenarios.py y objetos*.py leen su carpeta de salida al importarse
import vistas as VI  # noqa: E402

VISTAS = (_op("--vistas") or ",".join(VI.TEMAS[TEMA]["vistas"])).split(",")

MODULOS = ["objetos", "objetos2", "objetos3", "objetos4", "objetos5", "objetos6", "objetos7", "objetos8", "objetos9",
           "objetos11", "objetos13", "objetos14", "objetos15", "objetos16", "objetos17", "objetos19", "objetos20", "objetos21",
           "objetos22", "objetos24", "objetos25", "objetos26", "objetos27", "objetos28", "objetos29", "objetos32", "objetos33", "objetos34", "objetos36", "objetos37", "objetos38", "objetos39"]


def constructor(sp):
    for m in MODULOS:
        if not os.path.exists(os.path.join(AQUI, m + ".py")):
            continue
        with open(os.path.join(AQUI, m + ".py")) as f:
            txt = f.read()
        if sp not in txt:
            continue
        mod = __import__(m)
        if sp in getattr(mod, "OBJS", {}):
            return mod.OBJS[sp]
    raise SystemExit(f"no encuentro el objeto «{sp}» en 3d/objetos*.py")


def armar_objeto(lib):
    """Construye el objeto, lo escala a ALTO, lo apoya en (X, Y, Z) girado GIRO grados y lo guarda en una .blend."""
    import bpy
    from mathutils import Matrix, Vector
    constructor(SP)()
    obs = [o for o in bpy.context.scene.objects if o.type in ("MESH", "CURVE", "META", "SURFACE", "FONT", "EMPTY")]
    dg = bpy.context.evaluated_depsgraph_get()
    pts = []
    for o in obs:
        if o.type == "EMPTY":
            continue
        ev = o.evaluated_get(dg)
        me = ev.to_mesh()
        if me is None:
            continue
        pts += [ev.matrix_world @ v.co for v in me.vertices]
        ev.to_mesh_clear()
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    k = ALTO / max(1e-6, mx.z - mn.z)
    c = Vector(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z))
    T = Matrix.Translation((X, Y, Z)) @ Matrix.Rotation(math.radians(GIRO), 4, "Z") @ Matrix.Scale(k, 4) @ \
        Matrix.Translation(-c)
    for o in obs:
        if o.parent is None:
            o.matrix_world = T @ o.matrix_world
    for o in obs:
        o.name = "OBJ_" + o.name
    bpy.data.libraries.write(lib, set(obs), fake_user=True)
    return [((mn.x - c.x) * k, (mn.y - c.y) * k, 0.0), ((mx.x - c.x) * k, (mx.y - c.y) * k, (mx.z - mn.z) * k)]


def render_vista(vn, lib, caja):
    import bpy
    import numpy as np
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Matrix, Vector
    from PIL import Image
    cfg = VI.TEMAS[TEMA]
    vc = cfg["vistas"][vn]
    rw, rh = vc.get("res", (2560, 1440))
    W, H = ANCHO, round(ANCHO * rh / rw)
    sc = VI.S.reset(W, H)
    sc.eevee.taa_render_samples = SAMPLES
    VI.S.camera(sc, False)
    cam = sc.camera
    cam.location = vc["loc"]
    cam.data.lens = vc.get("lens", VI.LENS)
    cam.data.sensor_width = VI.SENSOR
    cam.data.sensor_fit = "HORIZONTAL"
    cam.rotation_euler = VI.look_euler(vc["loc"], vc["target"])
    cam.data.clip_start, cam.data.clip_end = cfg["near"], 400.0
    e, col = VI.S.SUN[cfg["sun"]]
    VI.S.sun(sc, e, col)
    cfg["build"]()
    escenario = [o for o in sc.objects if o.type not in ("LIGHT", "CAMERA")]
    with bpy.data.libraries.load(lib) as (src, dst):
        dst.objects = [n for n in src.objects if n.startswith("OBJ_")]
    obj = [o for o in dst.objects if o is not None]
    for o in obj:
        sc.collection.objects.link(o)
    # el rectángulo que ocupa el objeto (con margen para la sombra)
    G = Matrix.Translation((X, Y, Z)) @ Matrix.Rotation(math.radians(GIRO), 4, "Z")
    (x0, y0, z0), (x1, y1, z1) = caja
    us, vs = [], []
    for cx in (x0, x1):
        for cy in (y0, y1):
            for cz in (z0, z1):
                q = world_to_camera_view(sc, cam, G @ Vector((cx, cy, cz)))
                if q.z > 0:
                    us.append(q.x)
                    vs.append(q.y)
    info = dict(vista=vn, res=[W, H])
    if not us or max(us) < 0 or min(us) > 1 or max(vs) < 0 or min(vs) > 1:
        info["fuera"] = True  # en esta vista no se ve
        return info
    mu, mv = 0.35 * (max(us) - min(us)) + 0.02, 0.25 * (max(vs) - min(vs)) + 0.02
    sc.render.use_border, sc.render.use_crop_to_border = True, False
    sc.render.border_min_x, sc.render.border_max_x = max(0.0, min(us) - mu), min(1.0, max(us) + mu)
    sc.render.border_min_y, sc.render.border_max_y = max(0.0, min(vs) - 0.6 * mv), min(1.0, max(vs) + 0.3 * mv)
    os.makedirs(DST, exist_ok=True)
    pc, p1, p0 = (os.path.join(DST, f"{vn}_{s}.png") for s in ("c", "_s1", "_s0"))
    # 1) el objeto, con el escenario invisible que tapa lo de adelante
    for o in escenario:
        o.is_holdout = True
    sc.render.filepath = pc
    bpy.ops.render.render(write_still=True)
    # 2) el escenario con la sombra del objeto (el objeto no se ve pero hace sombra) y 3) sin el objeto
    for o in escenario:
        o.is_holdout = False
    for o in obj:
        o.visible_camera = False
    sc.render.filepath = p1
    bpy.ops.render.render(write_still=True)
    for o in obj:
        o.hide_render = True
    sc.render.filepath = p0
    bpy.ops.render.render(write_still=True)
    s0 = np.asarray(Image.open(p0).convert("RGBA")).astype(np.float32)
    s1 = np.asarray(Image.open(p1).convert("RGBA")).astype(np.float32)
    a = np.clip(1.0 - (s1[..., :3].mean(-1) + 1.0) / (s0[..., :3].mean(-1) + 1.0), 0, 1) * (s0[..., 3] / 255.0)
    c = np.asarray(Image.open(pc).convert("RGBA"))
    from PIL import ImageFilter
    a = np.where(a > 0.05, a, 0)  # el ruido del render no es sombra
    a = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))) / 255.0
    a = a * (1.0 - c[..., 3] / 255.0)  # donde se ve el objeto no hace falta sombra
    out = np.zeros(s0.shape, np.uint8)
    out[..., 0:3] = (30, 20, 40)
    out[..., 3] = np.clip(a * 1.15 * 255, 0, 255).astype(np.uint8)
    Image.fromarray(out).save(os.path.join(DST, f"{vn}_s.png"))
    os.remove(p0)
    os.remove(p1)
    cen = G @ Vector(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
    v = cam.matrix_world.inverted() @ cen
    info["z"] = round(-v.z, 4)
    return info


def main():
    lib = os.path.join(DST, "objeto.blend")
    os.makedirs(DST, exist_ok=True)
    os.makedirs(TMP, exist_ok=True)
    if UNA_VISTA:  # proceso hijo: una vista
        with open(os.path.join(DST, "caja.json")) as f:
            caja = json.load(f)
        info = render_vista(UNA_VISTA, lib, caja)
        with open(os.path.join(DST, f"{UNA_VISTA}.json"), "w") as f:
            json.dump(info, f)
        print("VISTA", UNA_VISTA, "fuera" if info.get("fuera") else info["z"], flush=True)
        return
    if not os.path.exists(lib):
        caja = armar_objeto(lib)
        with open(os.path.join(DST, "caja.json"), "w") as f:
            json.dump(caja, f)
    todo = dict(sp=SP, tema=TEMA, x=X, y=Y, z=Z, alto=ALTO, giro=GIRO, ancho=ANCHO, vistas={})
    for vn in VISTAS:
        pj = os.path.join(DST, f"{vn}.json")
        for _ in range(3):
            if os.path.exists(pj):
                break
            subprocess.run([sys.executable, os.path.abspath(__file__)] + ARGS + ["--vista", vn],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if os.path.exists(pj):
            with open(pj) as f:
                todo["vistas"][vn] = json.load(f)
        else:
            print("AVISO en_escena: no salió la vista", vn, flush=True)
    with open(os.path.join(DST, "info.json"), "w") as f:
        json.dump(todo, f)
    print("LISTO", DST, flush=True)


if __name__ == "__main__":
    main()

"""El puente en una capa aparte, para que baile de verdad (28/12).
Uso: python3 3d/capa_puente.py CARPETA_VISTAS vista [vista…]
Saca noche_bosque_VISTA_sinpuente.png/_z.png (el fondo que queda detrás) y noche_bosque_VISTA_solopuente.png (RGBA, ya tapado
por lo que tiene adelante). Las usa episodios/puente.py."""
import glob, os, shutil, sys
OUT, NOM = sys.argv[1], sys.argv[2:]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv = [sys.argv[0], OUT, "__ninguno__"]
import bpy
import vistas as VI
import bosque as B
import escenarios as S



def unir(base):
    """Fuera del puente queda el fondo de siempre (sus sombras y sus bordes); detrás del puente, el dibujo sin él."""
    import cv2
    import numpy as np
    from PIL import Image
    a = np.asarray(Image.open(base + ".png").convert("RGBA")).astype(np.float32)
    im = Image.open(base + "_sinpuente.png")
    b = np.asarray(im.convert("RGBA")).astype(np.float32)
    if im.mode == "RGB":                                  # se dibujó con el cielo opaco: se saca con la profundidad
        b[..., 3] = 255 * (np.asarray(Image.open(base + "_sinpuente_z.png")) < 65535)
    m = np.asarray(Image.open(base + "_solopuente.png"))[..., 3]
    m = cv2.GaussianBlur(cv2.dilate((m > 3).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), 2)[..., None]
    Image.fromarray(np.clip(a * (1 - m) + b * m, 0, 255).astype(np.uint8), "RGBA").save(base + "_sinpuente.png")


PZ = []
_p = B.puente


def _marcado():
    a = set(bpy.data.objects)
    _p()
    PZ.extend(o for o in bpy.data.objects if o not in a)


B.puente = _marcado
cfg = B.TEMA_NOCHE
sc = S.reset(2560, 1440)
sc.eevee.taa_render_samples = 40
S.camera(sc, False)
cam = sc.camera
S.sun(sc, *S.SUN[cfg["sun"]])
cfg["build"]()
VI.Q.rematar("noche_bosque", cfg)   # 1/1: césped, hojas, corteza… igual que en las vistas
print("piezas del puente:", len(PZ), flush=True)
OTROS = [o for o in bpy.data.objects if o.type in ("MESH", "CURVE") and o not in PZ]
VI.depth_compositor(sc, OUT)
fo = [n for n in sc.compositing_node_group.nodes if n.bl_idname == "CompositorNodeOutputFile"][0]
for v in NOM:
    vc, base = cfg["vistas"][v], os.path.join(OUT, f"noche_bosque_{v}")
    cam.location, cam.data.lens, cam.data.sensor_width, cam.data.sensor_fit = vc["loc"], vc["lens"], VI.SENSOR, "HORIZONTAL"
    cam.rotation_euler = VI.look_euler(vc["loc"], vc["target"])
    cam.data.clip_start, cam.data.clip_end = cfg["near"], 400.0
    for modo in ("sin", "solo"):
        for o in PZ:
            o.visible_camera = modo == "solo"
        for o in OTROS:
            o.is_holdout = modo == "solo"
        sc.render.film_transparent = True
        sc.render.image_settings.color_mode = "RGBA"
        tmp = f"{base}_{modo}_tmpz"
        shutil.rmtree(tmp, ignore_errors=True)
        os.makedirs(tmp)
        fo.directory = tmp + "/"
        sc.render.filepath = f"{base}_{modo}puente.png"
        bpy.ops.render.render(write_still=True)
        if modo == "sin":
            VI.medir(sc, fo, tmp, f"{base}_sinpuente", cfg)
        shutil.rmtree(tmp, ignore_errors=True)
        print("OK", v, modo, flush=True)
    unir(base)

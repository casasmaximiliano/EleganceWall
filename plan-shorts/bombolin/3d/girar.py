"""Objetos en 360 (22/12/2026): SP_g00..SP_g15.png = el objeto visto dando toda la vuelta (cada 22,5 grados), con la
cámara y la luz quietas, a 1440 px. El motor (episode.py, prop_lado) elige el lado según hacia dónde mira quien lo
lleva o según su puesta en escena (rumbo=grados).
La cámara y la luz son las de siempre; gira el objeto sobre su eje vertical, así la sombra y el brillo quedan donde
tienen que estar. Uso: python3 girar.py CARPETA SP[,SP...] [N=16]  (saltea los que ya existen)
"""
import math
import os
import sys

OUT, SPS = sys.argv[1], sys.argv[2].split(",")
N = int(sys.argv[3]) if len(sys.argv) > 3 else 16
RES = int(os.environ.get("GIRAR_RES", "1440"))
sys.argv = [sys.argv[0], OUT]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402
import modelos as M  # noqa: E402
from objetos4 import fit  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
MODULOS = sorted((f[:-3] for f in os.listdir(AQUI) if f.startswith("objetos") and f.endswith(".py")), reverse=True)


def constructor(sp):
    for m in MODULOS:
        with open(os.path.join(AQUI, m + ".py")) as f:
            if sp not in f.read():
                continue
        fn = getattr(__import__(m), "OBJS", {}).get(sp)
        if fn:
            return fn
    raise SystemExit(f"no encuentro el objeto «{sp}» en 3d/objetos*.py")


for SP in SPS:
    if all(os.path.exists(os.path.join(OUT, f"{SP}_g{i:02d}.png")) for i in range(N)):
        continue
    sc = constructor(SP)()
    fit(sc, 0.05)
    sc.render.resolution_x = sc.render.resolution_y = RES
    tipos = ("MESH", "CURVE", "META", "SURFACE", "FONT")
    todos = [o for o in sc.objects if o.type in tipos]
    raiz = [o for o in sc.objects if o.parent is None and (o.type in tipos or o.type == "EMPTY")]
    pts = [o.matrix_world @ Vector(c) for o in todos for c in o.bound_box]
    lo = [min(p[k] for p in pts) for k in range(3)]
    hi = [max(p[k] for p in pts) for k in range(3)]
    c = Vector([(a + b) / 2 for a, b in zip(lo, hi)])
    # margen: de costado puede ocupar más ancho que de frente
    cam = sc.camera.data
    k = max(1.0, math.hypot(hi[0] - lo[0], hi[1] - lo[1]) / max(hi[0] - lo[0], hi[2] - lo[2]))
    if cam.type == "ORTHO":
        cam.ortho_scale *= k
    else:
        cam.lens /= k
    base = {o: o.matrix_world.copy() for o in raiz}
    for i in range(N):
        p = os.path.join(OUT, f"{SP}_g{i:02d}.png")
        if os.path.exists(p):
            continue
        R = Matrix.Translation(c) @ Matrix.Rotation(2 * math.pi * i / N, 4, "Z") @ Matrix.Translation(-c)
        for o, mw in base.items():
            o.matrix_world = R @ mw
        M.render(sc, p)
        print("OK", p, flush=True)

"""Contenedores 3D (fase 1 de objetos con vida propia): cajas, canastas y bolsas donde los personajes guardan cosas.
Cada contenedor se renderiza en dos capas que coinciden píxel a píxel:
  <nombre>_atras.png   todo menos la pared de adelante (fondo, paredes de atrás y de los costados, tapa abierta)
  <nombre>_frente.png  solo la pared de adelante (tapa lo que está adentro)
  <nombre>.json        boca: centro de la abertura (x, y en fracciones de la imagen), ancho de la boca, alto de la
                       pared de adelante y fondo (y del piso de adentro), todo en fracciones del alto de la imagen.
El compositor (episodios/vivos.py) dibuja atrás → lo que está adentro → frente.
Uso: python3 contenedores.py CARPETA_SALIDA [nombre ...]"""
import json
import math
import os

import bpy  # noqa: F401
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

from objetos import cam, setup
from objetos4 import fit, box
from modelos import mat, sphere, cyl
import modelos as M


def _estrella(x, y, z, r, m, rotx=math.pi / 2):
    import objetos4 as O4
    pts = O4.star_pts(5, r, r * 0.45)
    me = bpy.data.meshes.new("estrella")
    vs = [(px, 0, py) for px, py in pts]
    me.from_pydata(vs, [], [list(range(len(vs)))])
    ob = bpy.data.objects.new("estrella", me)
    bpy.context.scene.collection.objects.link(ob)
    ob.location = (x, y, z)
    sol = ob.modifiers.new("s", "SOLIDIFY")
    sol.thickness = 0.03
    ob.data.materials.append(m)
    return ob


def toybox():
    """Caja de juguetes de madera pintada, abierta: tapa echada hacia atrás, adentro más oscuro, estrella amarilla
    al frente. Ancho 1.7, fondo 1.0, alto 0.9."""
    sc = setup()
    A, D, H, T = 1.7, 1.0, 0.9, 0.09
    Wd = mat("tb_wall", (70, 150, 235), 0.5)     # azul: contrasta con el piso de madera y con los juguetes
    In = mat("tb_in", (40, 85, 150), 0.97)        # adentro, más oscuro
    Rb = mat("tb_rim", (255, 205, 60), 0.4)      # borde amarillo
    St = mat("tb_star", (255, 215, 50), 0.35)
    partes = {}
    partes["piso"] = box((0, 0, 0.06), (A - 2 * T, D - 2 * T, 0.05), In, 0.01)
    partes["atras"] = box((0, D / 2 - T / 2, H / 2), (A, T, H), Wd, 0.03)
    partes["izq"] = box((-A / 2 + T / 2, 0, H / 2), (T, D, H), Wd, 0.03)
    partes["der"] = box((A / 2 - T / 2, 0, H / 2), (T, D, H), Wd, 0.03)
    # cara interna de las paredes: oscura (se ve adentro)
    partes["in_atras"] = box((0, D / 2 - T - 0.005, H / 2), (A - 2 * T, 0.01, H - 0.02), In, 0.0)
    partes["in_izq"] = box((-A / 2 + T + 0.005, 0, H / 2), (0.01, D - 2 * T, H - 0.02), In, 0.0)
    partes["in_der"] = box((A / 2 - T - 0.005, 0, H / 2), (0.01, D - 2 * T, H - 0.02), In, 0.0)
    for k, (x, y, sx, sy) in enumerate([(0, D / 2 - T / 2, A + 0.04, T + 0.04), (-A / 2 + T / 2, 0, T + 0.04, D),
                                        (A / 2 - T / 2, 0, T + 0.04, D)]):
        partes[f"borde{k}"] = box((x, y, H + 0.02), (sx, sy, 0.06), Rb, 0.02)
    # tapa abierta, echada hacia atrás (apoyada en la bisagra de atrás)
    tapa = box((0, 0, 0), (A + 0.06, D + 0.04, 0.1), Wd, 0.04)
    L = (D + 0.04) / 2  # bisagra en el borde de arriba de la pared de atrás; la tapa sube inclinada 20° hacia atrás
    tapa.location = (0, D / 2 + L * math.sin(math.radians(20)), H + 0.06 + L * math.cos(math.radians(20)))
    tapa.rotation_euler = (math.radians(70), 0, 0)
    partes["tapa"] = tapa
    # pared de adelante (capa «frente»): con su borde y la estrella
    fr = [box((0, -D / 2 + T / 2, H / 2), (A, T, H), Wd, 0.03),
          box((0, -D / 2 + T / 2, H + 0.02), (A + 0.04, T + 0.04, 0.06), Rb, 0.02),
          _estrella(0, -D / 2 - 0.02, H * 0.5, 0.24, St)]
    cam(sc, (0, 0, 0.55), 2.6, height=1.8)
    datos = dict(boca=(0.0, 0.0, H), ancho=A - 2 * T, fondo=0.08, alto=H)
    return sc, fr, datos


CONT = dict(toybox=toybox)


def _px(sc, p):
    co = world_to_camera_view(sc, sc.camera, Vector(p))
    return co.x, 1 - co.y


def main():
    for name, fn in CONT.items():
        if M.ONLY and name not in M.ONLY:
            continue
        sc, frente, d = fn()
        fit(sc, 0.04)
        ids = {o.name for o in frente}
        p_at, p_fr = (os.path.join(M.OUT, f"{name}_{k}.png") for k in ("atras", "frente"))
        for o in sc.objects:
            if o.type == "MESH":
                o.hide_render = o.name in ids
        M.render(sc, p_at)
        for o in sc.objects:
            if o.type == "MESH":
                o.hide_render = o.name not in ids
        M.render(sc, p_fr)
        bx, by, bz = d["boca"]
        u0, v0 = _px(sc, (bx - d["ancho"] / 2, by, bz))
        u1, v1 = _px(sc, (bx + d["ancho"] / 2, by, bz))
        _, vf = _px(sc, (bx, by, d["fondo"]))
        _, vp = _px(sc, (bx, -0.5, 0.0))  # el piso, abajo de la pared de adelante
        _, vt = _px(sc, (bx, -0.5, bz))
        js = dict(boca=((u0 + u1) / 2, (v0 + v1) / 2), ancho=u1 - u0, fondo=vf, piso=vp, borde_frente=vt,
                  alto_mundo=d["alto"], ancho_mundo=d["ancho"])
        with open(os.path.join(M.OUT, name + ".json"), "w") as f:
            json.dump(js, f, indent=1)
        print("OK", name, js, flush=True)


if __name__ == "__main__":
    main()

"""Poses de cuerpo entero (26/12), con el mismo modelo, cámara y lienzo del rig de frente (partes.py):

  sentarse   PIPO, TOTO: body_sinpies.png + pies_sent_1..4.png (los pies van para adelante, con la punta arriba)
             ABU: body_sent_1..4.png (dobla las patas y baja) y rig.json «sentado»: {baja: [px por paso]}
  rodar      TOTO: rodar_00..23.png (una vuelta entera, riéndose, con la luz quieta)
  caparazon  ABU: capa_0..8.png (0 = parada, 4 = asomada, 8 = guardada) y capa_4_m1.png, capa_4_c1.png (habla y parpadea)
La cabeza, los brazos, la boca y los ojos siguen siendo las capas de siempre: sentados hablan, miran y se ríen.
Uso: BOMBOLIN_HD=160 python3 poses.py CARPETA_RIG [PIPO TOTO ABU]   (PRUEBA=1: hojas chicas en CARPETA_RIG)"""
import json
import math
import os

import bpy
from mathutils import Matrix, Vector

import partes as PA

M = PA.M
IR = lambda o: PA.base(o) in PA.IRIS  # noqa: E731
MOV = lambda o: PA.is_arm(o) or PA.base(o) == "wing"  # noqa: E731


def mover(objs, mx):
    for o in objs:
        o.matrix_world = mx @ o.matrix_world
    bpy.context.view_layer.update()


def prueba(sc):
    if os.environ.get("PRUEBA"):
        sc.render.resolution_percentage = 40
        sc.eevee.taa_render_samples = 8
    return sc


def sentar_pies(who, u):
    """Lleva los pies hacia adelante y les levanta la punta (u de 0 a 1)."""
    pies = {"PIPO": {"shoe", "lace"}, "TOTO": {"foot"}}[who]
    for s in ("L", "R"):
        g = [o for o in PA.geo() if PA.base(o) in pies and PA.side(o) == s]
        sg = -1 if s == "L" else 1
        c = sum((o.matrix_world.translation for o in g), Vector()) / len(g)
        dst = {"PIPO": Vector((sg * 0.3, -0.6, 0.17)), "TOTO": Vector((sg * 0.42, -0.8, 0.24))}[who]
        d = (dst - c) * u + Vector((0, 0, 0.05 * math.sin(math.pi * u)))
        giro = Matrix.Rotation(math.radians(-62 * u), 4, "X") @ Matrix.Identity(4)
        lado = Matrix.Rotation(math.radians(sg * 16 * u), 4, "Y")
        mover(g, Matrix.Translation(c + d) @ lado @ giro @ Matrix.Translation(-c))


def hacer_sentado(who, d):
    pies = {"PIPO": {"shoe", "lace"}, "TOTO": {"foot"}}[who]
    es = lambda o: PA.base(o) in pies  # noqa: E731
    head = PA.HEAD.get(who, set())
    cuerpo = lambda o: PA.base(o) not in head and not IR(o) and not MOV(o) and not es(o)  # noqa: E731
    M.EMO = None
    sc = prueba(PA.build(who, 0, 0))
    PA.render_pass(sc, os.path.join(d, "body_sinpies.png"), cuerpo, lambda o: PA.base(o) in head)
    for k in range(1, 5):
        sc = prueba(PA.build(who, 0, 0))
        sentar_pies(who, k / 4)
        PA.render_pass(sc, os.path.join(d, f"pies_sent_{k}.png"), es, holdout=cuerpo)


def abu_patas(u, baja):
    """Dobla las patas de Abu: se achican hacia arriba y el resto del cuerpo baja «baja» (el bastón queda parado)."""
    patas = [o for o in PA.geo() if PA.base(o) in ("leg", "foot", "toe")]
    resto = [o for o in PA.geo() if o not in patas and PA.base(o) not in ("cane", "leaf")]
    k = 1 - (baja / 0.46) * 0.92
    mover(patas, Matrix.Diagonal((1 + 0.12 * u, 1 + 0.12 * u, max(0.05, k), 1)))
    mover(resto, Matrix.Translation((0, 0, -baja)))


def hacer_abu(d):
    head = PA.HEAD["ABU"]
    M.EMO = None
    bajas = []
    for k in range(1, 5):
        sc = prueba(PA.build("ABU", 0, 0))
        a = PA.px(sc, (0, 0, 1.0))
        baja = 0.27 * k / 4
        abu_patas(k / 4, baja)
        bajas.append(round(PA.px(sc, (0, 0, 1.0 - baja))[1] - a[1], 1))
        PA.render_pass(sc, os.path.join(d, f"body_sent_{k}.png"),
                       lambda o: PA.base(o) not in head and not IR(o) and not MOV(o), lambda o: PA.base(o) in head)
    j = os.path.join(d, "rig.json")
    cfg = json.load(open(j))
    cfg["sentado"] = {"baja": bajas}
    json.dump(cfg, open(j, "w"), indent=1)

    def capa(k, m, c, f):
        if os.path.exists(os.path.join(d, f)):
            return
        u = k / 8
        sc = prueba(PA.build("ABU", m, c))
        cab = [o for o in PA.geo() if PA.base(o) in head or IR(o) or PA.base(o) in ("neck", "scarf")]
        c0 = Vector((-0.6, -0.35, 1.35))
        medio, fin = Vector((-0.5, -0.62, 0.93)), Vector((0.15, 0.1, 0.95))  # (antes de bajar el cuerpo)
        if u <= 0.5:
            v = u * 2
            p, e = c0.lerp(medio, v), 1 - 0.08 * v
        else:
            v = u * 2 - 1
            p, e = medio.lerp(fin, v), 0.92 - 0.42 * v
        mover(cab, Matrix.Translation(p) @ Matrix.Scale(e, 4) @ Matrix.Translation(-c0))
        for o in cab:  # el cuello y la bufanda se guardan primero
            if PA.base(o) in ("neck", "scarf"):
                n = Vector((0.0, 0.0, 0.8))
                o.matrix_world = Matrix.Translation(n * min(1, 2 * u)) @ Matrix.Scale(max(0.05, 1 - 1.9 * u), 4) @ \
                    Matrix.Translation(-n * min(1, 2 * u)) @ o.matrix_world
        bast = [o for o in PA.geo() if PA.base(o) in ("cane", "leaf")]
        abu_patas(u, 0.42 * min(1, 1.6 * u))
        b = Vector((0.08, -0.72, 0.03))  # el bastón se acuesta en el piso, adelante
        mover(bast, Matrix.Translation(b + Vector((0.0, -0.12 * u, 0.02))) @
              Matrix.Rotation(math.radians(86 * min(1, 1.5 * u)), 4, "Y") @ Matrix.Translation(-b))
        PA.render_pass(sc, os.path.join(d, f), lambda o: True)
    for k in range(9):
        capa(k, 0, 0, f"capa_{k}.png")
    capa(4, 1, 0, "capa_4_m1.png")
    capa(4, 0, 1, "capa_4_c1.png")


def hacer_rodar(d):
    n = 24
    for k in range(n):
        f = os.path.join(d, f"rodar_{k:02d}.png")
        if os.path.exists(f):
            continue
        M.EMO = "risa"
        sc = prueba(PA.build("TOTO", 1, 1))
        for o in PA.geo():  # los pies se juntan con el cuerpo para rodar parejo
            if PA.base(o) == "foot":
                o.location = Vector((o.location.x * 0.75, -0.3, 0.13))
                o.scale = [v * 0.85 for v in o.scale]
        bpy.context.view_layer.update()
        c = Vector((0, 0, 0.8))
        eje = sc.camera.matrix_world.to_quaternion() @ Vector((0, 0, 1))
        eje.z = 0
        mover([o for o in PA.geo()], Matrix.Translation(c) @ Matrix.Rotation(-2 * math.pi * k / n, 4, eje.normalized()) @
              Matrix.Translation(-c))
        PA.render_pass(sc, f, lambda o: True)
    M.EMO = None


if __name__ == "__main__":
    for w in PA.CHARS:
        d = os.path.join(PA.OUT, w)
        os.makedirs(d, exist_ok=True)
        if w in ("PIPO", "TOTO"):
            hacer_sentado(w, d)
        if w == "TOTO" and not os.environ.get("SIN_RODAR"):
            hacer_rodar(d)
        if w == "ABU":
            hacer_abu(d)
        print("LISTO", w, flush=True)

"""Rig (seis lados) y caras de los invitados de Reyes: las mismas pasadas de perfiles.py, sin tocarlo, y más rápido: cada capa se
renderiza solo en el rectángulo que ocupa. Uso: BOMBOLIN_HD=160 python3 rig39.py CARPETA_RIG "Melchor" --orient leve,tres4,perfil,atras4,espalda
Caras de costado: ... --caras sorpresa,triste (como caras_invitados.py). Muestra rápida: --prueba"""
import os
import sys

CARAS = None
if "--caras" in sys.argv:
    k = sys.argv.index("--caras")
    CARAS = sys.argv[k + 1].split(",")
    del sys.argv[k:k + 2]
import perfiles as F  # noqa: E402
import invitados39  # noqa: E402
from mathutils import Vector  # noqa: E402

invitados39.registrar(F)


def _borde(sc, visible):
    us, vs = [], []
    for o in F.geo():
        if visible(o):
            for c in o.bound_box:
                x, y = F.px(sc, o.matrix_world @ Vector(c))
                us.append(x / F.W)
                vs.append(1 - y / F.H)
    r = sc.render
    if not us:
        return
    m = 0.012
    r.border_min_x, r.border_max_x = max(0.0, min(us) - m), min(1.0, max(us) + m)
    r.border_min_y, r.border_max_y = max(0.0, min(vs) - m), min(1.0, max(vs) + m)
    r.use_border, r.use_crop_to_border = True, False


_pasada = F.P.render_pass


def render_pass(sc, path, visible, shadow=lambda o: False, holdout=lambda o: False):
    _borde(sc, visible)
    _pasada(sc, path, visible, shadow, holdout)
    sc.render.use_border = False


F.P.render_pass = render_pass

_escena, _ult = F.scene, {}


def scene(who, orient, m=0, c=0, v=None, cycle=None, k=0):
    """Los cuadros del paso reutilizan el personaje ya armado: solo se mueven los pies (mismas cuentas que perfiles.pose_feet)."""
    cf = F.CHAR[who]
    clave = (who, orient, m, F.M.EMO)
    if _ult.get("clave") != clave:
        _ult.clear()
        sc = _escena(who, orient, m, c, v)
        if orient in F.ATRAS:   # de espalda no asoman los ojos ni los cachetes por el costado
            for o in list(F.geo()):
                if F.base(o) in F.FACE_EYES | {"cheek", "tear"}:
                    F.bpy.data.objects.remove(o, do_unlink=True)
        _ult.update(clave=clave, sc=sc, Mb=F.XF["cuerpo"].copy(), pies={o.name: o.matrix_world.copy() for o in F.geo() if F.is_foot(who, o)})
    Mb = _ult["Mb"]
    for o in F.geo():
        if o.name in _ult["pies"]:
            o.matrix_world = Mb.inverted() @ _ult["pies"][o.name]
    F.bpy.context.view_layer.update()
    if cycle:
        F.pose_feet(who, F.feet_groups(who, cf["front"]), cf["front"], cycle, k)
    F.apply([o for o in F.geo() if o.name in _ult["pies"]], Mb)
    F.bpy.context.view_layer.update()
    return _ult["sc"]


F.scene = scene

if __name__ == "__main__":
    if CARAS:
        for who in F.CHARS:
            for ori in F.ORIENTS:
                for e in CARAS:
                    for m in (0, 1):
                        p = os.path.join(F.OUT, who, ori, f"body_{e}_m{m}.png")
                        if os.path.exists(p):
                            continue
                        F.M.EMO = e
                        sc = F.scene(who, ori, m, 0, None)
                        F.ojo_cercano(sc)
                        F.render_pass(sc, p, lambda o: not F.mov_kind(who, o) and not F.is_foot(who, o), shadow=lambda o: F.mov_kind(who, o) is not None)
                        F.M.EMO = None
    else:
        F.main()

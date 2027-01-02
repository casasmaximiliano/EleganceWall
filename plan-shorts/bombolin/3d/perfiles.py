"""Bombolín y sus amigos: personajes de PERFIL y de 3/4 en capas, con ciclos de caminar y correr.

Uso: python3 perfiles.py CARPETA_RIG [PIPO TOTO LULA ZUMBI ABU Pingüino Guepardo Canguro] [--orient perfil,tres4]
     [--prueba]   (solo los renders completos de muestra, a media resolución, en CARPETA_RIG/_prueba/)

Usa los mismos constructores (modelos.py / invitados.py) y las mismas pasadas de partes.py (que no cambia):
misma cámara, mismo lienzo de 900x900, misma luz. El personaje se gira alrededor de un eje vertical que pasa por
el centro de sus pies (el «ancla»): como la cámara es ortográfica, el ancla cae en el MISMO píxel en el frente,
el perfil y el 3/4, y el tamaño no cambia.

Orientaciones (ángulo respecto de la cámara: 0 = mira a cámara, 90 = mira a la derecha de la pantalla):
  perfil: cuerpo 90°, cara 72° (la cara se gira un poco hacia la cámara, como en los dibujos animados, para que
          se vea el ojo y la boca al hablar);
  tres4:  cuerpo 45°, cara 35°.
La izquierda la hace el motor espejando la imagen.

Salida en CARPETA_RIG/<PERSONAJE>/<orient>/ (contrato completo en mundo3d.md, «Orientaciones y ciclos»):
  body_m{m}_c{c}.png       cuerpo sin piernas/pies ni partes que se mueven (TOTO, ZUMBI, LULA, invitados)
  body_{ánimo}_m{m}_c{c}   LULA (además body_m{m}_c{c} = calm)
  body.png + head_m{m}_c{c}.png   PIPO y ABU (cabeza aparte, como de frente)
  legs_parado.png, legs_caminar_{k}.png, legs_correr_{k}.png (k = 0..7) y los mismos con _front
  shadow_parado.png, shadow_caminar_{k}.png, shadow_correr_{k}.png: sombra de los pies en el piso
  arm_atras / arm_adelante, wing_atras / wing_adelante, tail (+ _front): partes que el motor gira
  pupil.png, eyes_mask.png, rig.json; _ref/ con los renders completos usados para verificar
Los archivos que ya existen no se vuelven a renderizar (Blender sin GPU a veces se cae: volver a correrlo).
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
_ARGS = [a for a in sys.argv[1:]]
OUT = _ARGS[0]
_rest = _ARGS[1:]
ORIENTS = ["perfil", "tres4"]
PRUEBA = "--prueba" in _rest
if "--orient" in _rest:
    ORIENTS = _rest[_rest.index("--orient") + 1].split(",")
    _rest = [a for i, a in enumerate(_rest) if a != "--orient" and (i == 0 or _rest[i - 1] != "--orient")]
CHARS = [a for a in _rest if not a.startswith("-")] or ["PIPO", "TOTO", "ABU", "LULA", "ZUMBI"]
# partes.py y modelos.py leen sys.argv[1] al importarse: se les pasa la carpeta y nada más
sys.argv = [sys.argv[0], OUT]
import partes as P  # noqa: E402
import modelos as M  # noqa: E402
import bpy  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402

W = H = 900
# (cuerpo, cara) respecto de la cámara. Con el espejo son diez direcciones: 0, ±24, ±45, ±90, ±135 y 180 (vuelta 360°)
ANG = {"leve": (24.0, 18.0), "tres4": (45.0, 35.0), "perfil": (90.0, 72.0), "atras4": (135.0, 135.0),
       "espalda": (180.0, 180.0)}
ATRAS = ("atras4", "espalda")  # no se ve la cara: un solo cuerpo, sin bocas ni pupilas
CAM_AZ = 18.0  # modelos.camera_and_lights pone la cámara 18° hacia +X
TO_CAM = -90.0 + CAM_AZ  # ángulo (en planta) de la dirección «hacia la cámara»: -72°

# ------------------------------------------------------------------ cómo es cada personaje
# front: dirección (en planta, grados) hacia donde mira el cuerpo/cara en el modelo original
# pivot: centro de los pies (eje de giro); face: objetos de la cara que se giran hacia la cámara y su centro
# feet: nombres de las piezas de cada pie; hip: altura de la cadera (pata que pivota) o None (pie que se desliza)
# amp: (avance, altura, inclinación del pie) para caminar y correr
FACE_EYES = {"eyew", "iris", "pupil", "glint", "glint2", "lid", "lidline", "lash"}
FACE_MOUTH = {"mouth", "tongue", "tooth", "smile", "cheek"}
CHAR = {
    "PIPO": dict(pivot=(0, 0), front=-90, face=P.HEAD["PIPO"] | P.IRIS, face_c=(0, -0.02), sep_head=True,
                 feet={"shoe", "lace"}, hip=None, mov={"arm": "arm", "tail": "tail"},
                 amp={"caminar": (0.13, 0.12, 22), "correr": (0.22, 0.24, 38)}),
    "TOTO": dict(pivot=(0, 0), front=-90, cara={"perfil": 60.0}, face=FACE_EYES | FACE_MOUTH | {"horn"}, face_c=(0, 0),
                 feet={"foot"}, hip=None, mov={}, hundir_parpados=True, drop={"sock"}, incl={"correr": 14.0},
                 amp={"caminar": (0.15, 0.13, 20), "correr": (0.25, 0.25, 34)}),
    "ABU": dict(pivot=(0.25, 0.25), front=None, face=P.HEAD["ABU"] | P.IRIS, face_c=None, sep_head=True,
                feet={"leg", "foot", "toe"}, hip=0.45, quad=True, mov={}, drop={"canearm", "canepaw"},
                amp={"caminar": (0.1, 0.08, 14), "correr": (0.16, 0.14, 22)}),
    # Lula es una nube plana: girada quedaba finita y con la cara flotando. No se gira el cuerpo; la cara se desliza
    # hacia el costado sobre la superficie de la nube (cara_sobre="cloud")
    "LULA": dict(pivot=(0, 0), front=-90, face=FACE_EYES | FACE_MOUTH, face_c=(0, 0), feet=set(), mov={},
                 cara_sobre="cloud", desliz={"perfil": (0.36, 40.0), "tres4": (0.2, 22.0), "leve": (0.1, 11.0)}),
    "ZUMBI": dict(pivot=(0, 0), front=-90, face=FACE_EYES | FACE_MOUTH | {"face", "ant", "heart", "heartc"},
                  face_c=(0, 0), feet=set(), mov={"wing": "wing"}, hundir_parpados=True),
    # invitados (3d/invitados.py): cuerpo chibi, pies «foot»
    "Pingüino": dict(pivot=(0, 0), front=-90, face=FACE_EYES | FACE_MOUTH | {"beakU", "beakL", "mouthin"},
                     face_c=(0, 0), feet={"foot"}, hip=None, mov={"flipper": "arm"}, guest=True,
                     mate="peng",  # el azul oscuro brillante parecía de vidrio: material mate
                     amp={"caminar": (0.09, 0.08, 18), "correr": (0.15, 0.16, 28)}),
    # vincha: gira con la cara y se ajusta a la cabeza (de perfil parecía un aro flotando); cara más a cámara
    "Guepardo": dict(pivot=(0, 0), front=-90, face=None, face_c=(0, 0), sep_head=False, cara={"perfil": 60.0},
                     face_extra={"headband"}, ajustar={"headband": (0.95, 0.86)},
                     feet={"foot", "sole", "lace"}, hip=None, mov={"arm": "arm"}, guest=True,
                     amp={"caminar": (0.13, 0.12, 20), "correr": (0.24, 0.26, 38)}),
    "Canguro": dict(pivot=(0, 0), front=-90, face=None, face_c=(0, 0), feet={"foot"}, hip=None,
                    mov={"arm": "arm"}, guest=True, hop=True,
                    amp={"caminar": (0.12, 0.14, 18), "correr": (0.2, 0.3, 30)}),
    # Jengibrito (día 22): galleta de jengibre; piernas «foot» y brazos «arm» con su glaseado; corre mucho
    "Jengibrito": dict(pivot=(0, 0), front=-90, face=FACE_EYES | FACE_MOUTH | {"bow"}, face_c=(0, 0),
                       feet={"foot"}, hip=0.46, mov={"arm": "arm"}, guest=True, cara={"perfil": 36.0, "tres4": 30.0}, drop_lejos={"perfil": {"cheek"}},
                       incl={"correr": 12.0},
                       amp={"caminar": (0.2, 0.12, 24), "correr": (0.34, 0.22, 40)}),
    # Ramito y Papá Noel (día 26): vuelta completa
    "Reno": dict(pivot=(0, 0), front=-90, face=None, face_c=(0, 0), feet={"foot"}, hip=None, mov={"arm": "arm"},
                 guest=True, amp={"caminar": (0.13, 0.12, 20), "correr": (0.22, 0.24, 36)}),
}
for _n in ("Papá Noel", "Papá Noel resfriado"):
    CHAR[_n] = dict(pivot=(0, 0), front=-90, face=FACE_EYES | FACE_MOUTH | {"nose", "nglint", "moustache"},
                    face_c=(0, 0), cara={"perfil": 70.0}, feet={"foot"}, hip=None, mov={"arm": "arm"}, guest=True,
                    hombro=(0.56, -0.02, 1.02), kw=dict(saluda=False), incl={"correr": 7.0},
                    amp={"caminar": (0.13, 0.1, 18), "correr": (0.2, 0.18, 28)})
# Rugi (día 27): dinosaurio de juguete a cuerda, con los brazos abiertos
CHAR["Rugi"] = dict(pivot=(0, 0), front=-90, face=None, face_c=(0, 0), feet={"foot"}, hip=None, mov={"arm": "arm"},
                    guest=True, hombro=(0.38, -0.04, 0.86), cara={"perfil": 55.0}, brazo_aparte=True,
                    drop_lejos={"perfil": {"cheek"}, "tres4": {"cheek"}},
                    amp={"caminar": (0.12, 0.11, 20), "correr": (0.2, 0.22, 34)})
# Rosaura y Rorro (día 28): la cabeza está fundida con el cuerpo, así que la cara gira igual que el cuerpo
_IGUAL = {"leve": 24.0, "tres4": 45.0, "perfil": 90.0}
CHAR["Rosaura"] = dict(pivot=(0, 0.1), front=-90, face=None, face_c=(0, 0), feet=set(), hip=None, mov={}, guest=True,
                       cara=_IGUAL, kw=dict(giro=False), drop_lejos={"perfil": {"cheek"}})
CHAR["Rorro"] = dict(pivot=(0, 0), front=-90, face=None, face_c=(0, 0), feet={"foot"}, hip=None, mov={"arm": "arm"}, guest=True,
                     cara=_IGUAL, hombro=(0.24, -0.1, 0.62), brazo_aparte=True, drop_lejos={"perfil": {"cheek"}},
                     amp={"caminar": (0.1, 0.09, 18), "correr": (0.16, 0.17, 30)})
# Nino (día 29): el mapache bebé, fundido como Rorro
CHAR["Nino"] = dict(pivot=(0, 0), front=-90, face=None, face_c=(0, 0), feet={"foot"}, hip=None, mov={"arm": "arm"}, guest=True,
                    cara=_IGUAL, hombro=(0.25, -0.04, 0.6), brazo_aparte=True, drop_lejos={"perfil": {"cheek"}},
                    amp={"caminar": (0.1, 0.09, 18), "correr": (0.16, 0.17, 30)})
# Lolo (día 30): el caracol, se desliza sin patas; el caparazón gira con el cuerpo
CHAR["Lolo"] = dict(pivot=(0, 0.1), front=-90, face=None, face_c=(0, 0), feet=set(), hip=None, mov={}, guest=True, cara=_IGUAL,
                    drop_lejos={"perfil": {"cheek"}})
# Añito (31/12): el relojito; variante con orejeras de nube
_AN = dict(pivot=(0, 0), front=-90, face=None, face_c=(0, 0), feet={"foot", "leg"}, hip=None, mov={"arm": "arm"}, guest=True, cara=_IGUAL, hombro=(0.46, -0.02, 0.70),
           brazo_aparte=True, drop_lejos={"perfil": {"cheek"}}, amp={"caminar": (0.12, 0.1, 22), "correr": (0.18, 0.19, 36)})
CHAR["Añito"], CHAR["Añito orejeras"] = dict(_AN), dict(_AN)
DUTY = {"caminar": 0.5, "correr": 0.375}  # fracción del ciclo con el pie apoyado
NK = 8
XF = {}  # matrices del último armado: giro del cuerpo y de la cara


def ciclos_de(who, orient):
    """Ciclos que se renderizan: correr solo de costado (perfil y 3/4); en el resto alcanza con caminar."""
    return [cy for cy in CHAR[who].get("amp", {}) if cy == "caminar" or orient in ("perfil", "tres4")]


def base(o):
    return o.name.split(".")[0]


def geo():
    return P.geo()


def rz(deg, c):
    """Matriz 4x4 de giro alrededor del eje vertical que pasa por c=(x, y)."""
    T = Matrix.Translation(Vector((c[0], c[1], 0)))
    return T @ Matrix.Rotation(math.radians(deg), 4, "Z") @ T.inverted()


def apply(objs, Mx):
    for o in objs:
        o.matrix_world = Mx @ o.matrix_world


# ------------------------------------------------------------------ armado de la escena girada
def guest_build(name, m):
    import invitados as I
    M._mats.clear()
    sc = I.ANIMALS[name](m, **CHAR[name].get("kw", {}))
    cf = CHAR[name]
    if cf.get("mate"):
        for mt in bpy.data.materials:
            if mt.name.startswith(cf["mate"]) and mt.node_tree:
                b = mt.node_tree.nodes.get("Principled BSDF")
                if b:
                    b.inputs["Roughness"].default_value = 0.72
                    if "Coat Weight" in b.inputs:
                        b.inputs["Coat Weight"].default_value = 0.0
                    if "Specular IOR Level" in b.inputs:
                        b.inputs["Specular IOR Level"].default_value = 0.3
    for o in list(sc.objects):
        k = cf.get("ajustar", {}).get(o.name.split(".")[0])
        if k:  # (x, y): la cabeza es más angosta de adelante hacia atrás que de lado a lado
            o.scale = (o.scale[0] * k[0], o.scale[1] * k[1], o.scale[2])
    bpy.context.view_layer.update()
    return sc


def guest_face(sc, who):
    """Invitados: la cara son los objetos que están adelante (y < -0.15) y arriba de la mitad del cuerpo."""
    out = set()
    for o in geo():
        t = o.matrix_world.translation
        if CHAR[who].get("brazo_aparte") and mov_kind(who, o):
            continue  # manos levantadas (Rugi): no giran con la cara, si no se separan del brazo
        if base(o) in FACE_EYES | FACE_MOUTH or (t.z > 0.95 and t.y < -0.2 and base(o) not in ("head", "body")):
            out.add(o.name)
    return out


def head_center():
    hs = [o for o in geo() if base(o) == "head"]
    return tuple(hs[0].matrix_world.translation[:2]) if hs else (0, 0)


def scene(who, orient, m=0, c=0, v=None, cycle=None, k=0):
    """Construye el personaje y lo gira. cycle/k: pose de los pies (None = parado)."""
    cf = CHAR[who]
    if cf.get("guest"):
        sc = guest_build(who, m)
    else:
        sc = P.build(who, m, c, v)
    bpy.context.view_layer.update()
    for o in list(geo()):
        o["lado"] = 1 if o.matrix_world.translation.x > cf["pivot"][0] else -1
        if base(o) in cf.get("drop", ()):
            bpy.data.objects.remove(o, do_unlink=True)
        elif base(o) in cf.get("drop_lejos", {}).get(orient, ()) and o["lado"] == cf.get("lado_lejos", 1):
            bpy.data.objects.remove(o, do_unlink=True)  # de perfil, el cachete del lado lejano se salía de la cara
    piv = cf["pivot"]
    th_b, th_f = ANG[orient]
    th_f = cf.get("cara", {}).get(orient, th_f)  # Toto: la boca casi no se veía de perfil
    if who == "ABU":
        hc = head_center()
        neck_dir = math.degrees(math.atan2(hc[1] - piv[1], hc[0] - piv[0]))  # ≈ 215°: la cabeza va adelante
        front_b, front_f = neck_dir, -90.0
        _abu_legs(neck_dir, piv)
    else:
        front_b = front_f = cf["front"]
    feet = feet_groups(who, front_b)
    if cycle:
        pose_feet(who, feet, front_b, cycle, k)
    # la cara se elige ANTES de girar (los invitados la eligen por posición: adelante y arriba)
    if cf.get("guest"):
        face = guest_face(sc, who) | {o.name for o in geo() if base(o) in cf.get("face_extra", ())}
        fobjs = [o for o in geo() if o.name in face]
    else:
        fobjs = [o for o in geo() if base(o) in cf["face"]]
    desliz = cf.get("desliz", {}).get(orient)  # (corrimiento a la derecha, giro de cada rasgo)
    if desliz:
        for o in fobjs:  # los trazos (boca de miedo) nacen con el ancla en (0,0,0) y no acompañaban el giro (2/1)
            if base(o) == "smile" and o.matrix_world.translation.length < 1e-3:
                bpy.ops.object.select_all(action="DESELECT")
                o.select_set(True)
                bpy.context.view_layer.objects.active = o
                bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
        bpy.context.view_layer.update()
        anclas = _anclas_cara(sc, cf["cara_sobre"], fobjs)
    # 1) giro de todo el cuerpo alrededor del ancla
    rot_b = 0.0 if desliz else (TO_CAM + th_b) - front_b
    Mb = rz(rot_b, piv)
    apply(geo(), Mb)
    bpy.context.view_layer.update()
    # 2) la cara (o la cabeza entera) se gira además hacia la cámara alrededor de su centro
    rot_f = (TO_CAM + th_f) - (front_f + rot_b)
    rot_f = (rot_f + 180) % 360 - 180
    if desliz:
        rot_f = 0.0
    if who == "ABU":
        fc = head_center()
    else:
        fc = tuple((Mb @ Vector((*cf["face_c"], 0)))[:2])
    Mf = rz(rot_f, fc)
    apply(fobjs, Mf)
    bpy.context.view_layer.update()
    if desliz:
        _pegar_cara(sc, cf["cara_sobre"], anclas, *desliz)
    XF["cuerpo"], XF["cara"] = Mb, Mf
    sc["fwd_deg"] = (TO_CAM + th_b) if desliz else front_b + rot_b
    if c and cf.get("hundir_parpados"):
        hundir_parpados(cf)
    encuadre(sc, who)
    return sc


def _frente(sc, nombre, x, z):
    """y de la cara de adelante (-Y) del objeto `nombre` en (x, z), con un rayo desde adelante."""
    dg = bpy.context.evaluated_depsgraph_get()
    o, d = Vector((x, -4, z)), Vector((0, 1, 0))
    for _ in range(20):
        hit, loc, _n, _i, ob, _m = sc.ray_cast(dg, o, d)
        if not hit:
            return None
        if base(ob) == nombre:
            return loc.y
        o = loc + d * 1e-3  # pasa de largo lo que no es la nube (ojos, mejillas)
    return None


def _anclas_cara(sc, nombre, fobjs):
    """Grupos de la cara (cada ojo, la boca, cada mejilla) con cuánto sobresalen del frente de la nube."""
    bpy.context.view_layer.update()
    heads = [o for o in fobjs if base(o) in ("eyew", "lid", "mouth", "smile", "cheek")]
    grupos = {h.name: [h] for h in heads}
    for o in fobjs:
        if o in heads:
            continue
        t = o.matrix_world.translation
        h = min(heads, key=lambda h: (h.matrix_world.translation - t).length)
        grupos[h.name].append(o)
    out = []
    for h in heads:
        t = h.matrix_world.translation
        y0 = _frente(sc, nombre, t.x, t.z)
        out.append((grupos[h.name], (t.y - y0) if y0 is not None else 0.0))
    return out


def _pegar_cara(sc, nombre, anclas, dx, giro):
    """La cara se corre dx hacia la derecha por el frente de la nube (queda igual de pegada) y cada rasgo gira
    `giro` grados mirando hacia la derecha."""
    bpy.context.view_layer.update()
    for objs, sale in anclas:
        t = objs[0].matrix_world.translation.copy()
        y1 = _frente(sc, nombre, t.x + dx, t.z)
        if y1 is None:
            continue
        nt = Vector((t.x + dx, y1 + sale, t.z))
        Mx = Matrix.Translation(nt) @ Matrix.Rotation(math.radians(giro), 4, "Z") @ Matrix.Translation(-t)
        for o in objs:
            o.matrix_world = Mx @ o.matrix_world
    bpy.context.view_layer.update()


def hundir_parpados(cf):
    """Ojos cerrados de costado: el párpado (una esfera de piel del tamaño del ojo) salía de la silueta como un disco
    y parecían anteojos. Se lo mete en el cuerpo, hacia el centro, junto con su rayita."""
    bpy.context.view_layer.update()
    lids = [o for o in geo() if base(o) == "lid"]
    for o in geo():
        if base(o) not in ("lid", "lidline") or not lids:
            continue
        lid = o if base(o) == "lid" else min(lids, key=lambda l: (l.matrix_world.translation
                                                                  - o.matrix_world.translation).length)
        t = lid.matrix_world.translation
        dirr = Vector((t.x - cf["face_c"][0], t.y - cf["face_c"][1], 0)).normalized()
        r = lid.dimensions.x / 2.08
        o.matrix_world = Matrix.Translation(-dirr * r * 0.6) @ o.matrix_world
    bpy.context.view_layer.update()


MARGEN = 60  # px libres a cada lado del lienzo


def encuadre(sc, who):
    """Si el personaje girado no entra en el lienzo (Abu de perfil: la cabeza se salía por la derecha), se corre la
    cámara de costado lo justo, SIN cambiar la escala. Se mide solo con piezas que no cambian entre pasadas (sin pies,
    ojos, boca ni adornos de los ánimos), así todas las capas quedan con el mismo corrimiento."""
    cf = CHAR[who]
    skip = cf["feet"] | FACE_EYES | FACE_MOUTH | P.IRIS | {"rainbow", "drop", "bolt"}
    xs = []
    for o in geo():
        if base(o) in skip:
            continue
        for v in o.bound_box:
            xs.append(px(sc, o.matrix_world @ Vector(v))[0])
    x0, x1 = min(xs), max(xs)
    sh = 0.0
    if x1 > W - MARGEN or x0 < MARGEN:
        sh = max(x1 - (W - MARGEN), 0) - max(MARGEN - x0, 0)
        if x0 - sh < MARGEN or x1 - sh > W - MARGEN:  # no entra de ninguna forma: centrado
            sh = (x0 + x1) / 2 - W / 2
        sh = round(sh / 5) * 5
    if sh:
        cam = sc.camera
        right = cam.matrix_world.to_3x3() @ Vector((1, 0, 0))
        cam.location = cam.location + right * (sh * cam.data.ortho_scale / W)
        bpy.context.view_layer.update()
    sc["corrimiento_px"] = sh


def _abu_legs(neck_dir, piv):
    """Patas de Abu: se reubican en un rectángulo alineado con la marcha (dos adelante, dos atrás) y los deditos
    apuntan hacia donde camina. Cada pata = cilindro + piecito + deditos (los agrega partes.fix_abu)."""
    legs = [o for o in geo() if base(o) == "leg"]
    parts = [o for o in geo() if base(o) in ("leg", "foot", "toe")]
    groups = {id(l): [] for l in legs}
    for o in parts:
        t = o.matrix_world.translation
        lg = min(legs, key=lambda l: (l.matrix_world.translation.x - t.x) ** 2 + (l.matrix_world.translation.y - t.y) ** 2)
        groups[id(lg)].append(o)
    f = Vector((math.cos(math.radians(neck_dir)), math.sin(math.radians(neck_dir)), 0))
    lat = Vector((-f.y, f.x, 0))
    for lg in legs:
        t = lg.matrix_world.translation
        rel = Vector((t.x - piv[0], t.y - piv[1], 0))
        a = 1 if rel.dot(f) > 0 else -1  # adelante / atrás
        b = 1 if rel.dot(lat) > 0 else -1
        new = Vector((piv[0], piv[1], 0)) + f * (0.42 * a) + lat * (0.4 * b)
        Mx = Matrix.Translation(Vector((new.x, new.y, 0))) @ Matrix.Rotation(math.radians(neck_dir + 90), 4, "Z") \
            @ Matrix.Translation(Vector((-t.x, -t.y, 0)))
        for o in groups[id(lg)]:
            o.matrix_world = Mx @ o.matrix_world
            o["pata"] = (a, b)
    bpy.context.view_layer.update()


def feet_groups(who, front_deg):
    """Pies agrupados: {clave: [objetos]} con su fase en el ciclo."""
    cf = CHAR[who]
    out = {}
    for o in geo():
        if base(o) not in cf["feet"]:
            continue
        if "pata" in o:
            a, b = o["pata"]
            key = (a, b)
        else:
            key = (o["lado"],)
        out.setdefault(key, []).append(o)
    return out


def foot_phase(who, key):
    cf = CHAR[who]
    if cf.get("hop"):
        return 0.0  # el canguro salta con los dos pies juntos
    if len(key) == 2:  # cuadrúpedo: diagonales en fase
        a, b = key
        return 0.0 if a * b > 0 else 0.5
    return 0.0 if key[0] < 0 else 0.5


def foot_curve(t, duty, A, Hl, Pd):
    """Posición del pie a lo largo del ciclo (t en 0..1): avance u, altura z, inclinación (grados, + = punta arriba)."""
    t %= 1.0
    if t < duty:
        s = t / duty
        return A * (1 - 2 * s), 0.0, 0.0
    s = (t - duty) / (1 - duty)
    u = A * (-1 + 2 * (0.5 - 0.5 * math.cos(math.pi * s)))
    return u, Hl * math.sin(math.pi * s), -Pd * math.sin(2 * math.pi * s)


def pose_feet(who, feet, front_deg, cycle, k):
    cf = CHAR[who]
    A, Hl, Pd = cf["amp"][cycle]
    duty = DUTY[cycle]
    f = Vector((math.cos(math.radians(front_deg)), math.sin(math.radians(front_deg)), 0))
    ax = f.cross(Vector((0, 0, 1)))  # giro + alrededor de f×z = punta hacia arriba / pie hacia adelante
    for key, objs in feet.items():
        u, z, pitch = foot_curve(k / NK + foot_phase(who, key), duty, A, Hl, Pd)
        cen = sum((o.matrix_world.translation for o in objs), Vector()) / len(objs)
        if cf.get("hip"):
            hip = Vector((cen.x, cen.y, cf["hip"]))
            ang = math.atan2(u, cf["hip"])
            Mx = Matrix.Translation(hip) @ Matrix.Rotation(ang, 4, ax) @ Matrix.Translation(-hip)
            # pie que se levanta (además del péndulo) y que apoya plano
            Mx = Matrix.Translation(Vector((0, 0, z))) @ Mx
        else:
            pc = Vector((cen.x, cen.y, 0.02))
            Mx = Matrix.Translation(f * u + Vector((0, 0, z))) @ Matrix.Translation(pc) @ \
                Matrix.Rotation(math.radians(pitch), 4, ax) @ Matrix.Translation(-pc)
        for o in objs:
            o.matrix_world = Mx @ o.matrix_world
    bpy.context.view_layer.update()


# ------------------------------------------------------------------ pasadas
def is_foot(who, o):
    return base(o) in CHAR[who]["feet"]


def mov_kind(who, o):
    return CHAR[who]["mov"].get(base(o))


def mov_side(sc, o):
    """atras / adelante según la distancia a la cámara (después del giro)."""
    cam = sc.camera
    d = (cam.matrix_world.inverted() @ o.matrix_world.translation).z
    return d


def render_pass(sc, path, visible, shadow=lambda o: False, holdout=lambda o: False, samples=None):
    if os.path.exists(path):
        return
    old = sc.eevee.taa_render_samples
    if samples:
        sc.eevee.taa_render_samples = samples
    P.render_pass(sc, path, visible, shadow, holdout)
    sc.eevee.taa_render_samples = old


def px(sc, co):
    return P.px(sc, co)


def eye_groups(who):
    """Objetos de iris/pupila/brillos agrupados por ojo (el blanco más cercano)."""
    whites = [o for o in geo() if base(o) == "eyew"]
    g = {o.name: [] for o in whites}
    for o in geo():
        if base(o) in P.IRIS and whites:
            t = o.matrix_world.translation
            w = min(whites, key=lambda e: (e.matrix_world.translation - t).length)
            g[w.name].append(o.name)
    return whites, g


FIJO = set()  # iris del ojo de ATRÁS: va pintado fijo en la cabeza/cuerpo (casi no se ve; una pupila móvil no entra)


def ojo_cercano(sc):
    """De costado solo el ojo más cercano a la cámara lleva pupila móvil; el de atrás queda fijo (FIJO)."""
    FIJO.clear()
    whites, eg = eye_groups(None)
    if len(whites) < 2:
        return whites, eg
    inv = sc.camera.matrix_world.inverted()
    near = max(whites, key=lambda w: (inv @ w.matrix_world.translation).z)
    for w in whites:
        if w is not near:
            FIJO.update(eg[w.name])
    return [near], {near.name: eg[near.name]}


HOMBRO = None


def passes(who, orient):
    global HOMBRO
    cf = CHAR[who]
    HOMBRO = cf.get("hombro")
    d = os.path.join(OUT, who, orient)
    ref = os.path.join(d, "_ref")
    os.makedirs(ref, exist_ok=True)
    guest = cf.get("guest")
    esp = orient in ATRAS  # de espalda no se ve la cara: un solo body.png, sin bocas ni pupilas
    head = cf.get("sep_head") and not guest and not esp
    hset = P.HEAD.get(who, set())
    moods = [None]
    if who == "LULA":  # BOMBOLIN_LULA_ANIMOS=calm para hacer primero solo ese ánimo
        moods = [a for a in os.environ.get("BOMBOLIN_LULA_ANIMOS", ",".join(M.LULA_COL)).split(",") if a]
    mcs = [(m, 0) for m in (0, 1)] if guest else [(m, c) for m in (0, 1) for c in (0, 1)]
    if esp:
        moods, mcs = (["calm"] if who == "LULA" else [None]), [(0, 0)]
    iris = lambda o: base(o) in P.IRIS and not guest and not esp and o.name not in FIJO  # noqa: E731
    mov = lambda o: mov_kind(who, o) is not None  # noqa: E731
    foot = lambda o: is_foot(who, o)  # noqa: E731
    rig = {"canvas": [W, H], "orient": orient}
    for v in moods:
        for (m, c) in mcs:
            tag = (f"{v}_" if v else "") + (f"m{m}" if guest else f"m{m}_c{c}")
            if esp:
                tag = "m0_c0"
            fullp = os.path.join(ref, f"full_{tag}.png")
            bodyp = None if head else os.path.join(d, "body.png" if esp else f"body_{tag}.png")
            headp = os.path.join(d, f"head_m{m}_c{c}.png") if head else None
            first = v == moods[0] and m == 0 and c == 0
            todo = [p for p in (fullp, bodyp, headp) if p]
            if not first and all(os.path.exists(p) for p in todo):
                continue
            sc = scene(who, orient, m, c, v)
            near_w, near_g = ojo_cercano(sc)
            if v in (None, "calm"):
                render_pass(sc, fullp, lambda o: True)
            if bodyp:
                render_pass(sc, bodyp, lambda o: not iris(o) and not mov(o) and not foot(o),
                            shadow=lambda o: mov(o))
            if headp:
                render_pass(sc, headp, lambda o: base(o) in hset or o.name in FIJO,
                            holdout=lambda o: not iris(o) and not mov(o) and not foot(o))
            if not first:
                continue
            if head:
                render_pass(sc, os.path.join(d, "body.png"),
                            lambda o: base(o) not in hset and o.name not in FIJO and not iris(o) and not mov(o)
                            and not foot(o),
                            shadow=lambda o: base(o) in hset or mov(o))
            # partes que el motor gira: la de atrás y la de adelante (respecto de la cámara) por separado
            kinds = {}
            for o in geo():
                kd = mov_kind(who, o)
                if kd:
                    kinds.setdefault(kd, []).append(o)
            rig["moviles"] = {}
            for kd, objs in kinds.items():
                if kd == "tail":
                    sides = {"": objs}
                else:
                    byl = {}
                    for o in objs:
                        byl.setdefault(o["lado"], []).append(o)
                    if len(byl) == 2:
                        dl = {l: sum(mov_side(sc, o) for o in ob) / len(ob) for l, ob in byl.items()}
                        far = min(dl, key=dl.get)  # z de cámara más negativo = más lejos
                        sides = {"_atras": byl[far], "_adelante": byl[-far]}
                    else:
                        sides = {"": objs}
                for sfx, objs2 in sides.items():
                    names = {o.name for o in objs2}
                    nm = kd + sfx
                    mine = lambda o, names=names: o.name in names  # noqa: E731
                    rest = lambda o: not mov(o) and not iris(o)  # noqa: E731
                    render_pass(sc, os.path.join(d, nm + ".png"), mine, rest)
                    render_pass(sc, os.path.join(d, nm + "_front.png"), mine, lambda o: False,
                                lambda o: not mov(o) and not iris(o))
                    pv = pivot_of(sc, kd, objs2)
                    rig["moviles"][nm] = {"tipo": kd, "pivot": pv}
                    if kd in ("arm", "wing") and sfx:
                        rig.setdefault(kd + "s", {})[sfx[1:]] = {"pivot": pv}
                    elif kd == "tail":
                        rig["tail"] = {"pivot": pv}
            if not guest and not esp:
                whites, eg = near_w, near_g
                wn = {w.name for w in whites}
                for i, w in enumerate(whites):
                    names = set(eg[w.name])
                    render_pass(sc, os.path.join(ref, f"iris_{i}.png"), lambda o, names=names: o.name in names,
                                holdout=lambda o: not iris(o))
                render_pass(sc, os.path.join(d, "eyes_mask.png"), lambda o: o.name in wn,
                            holdout=lambda o: not iris(o))
                rig["_eyes_raw"] = [{"c": px(sc, _iris_center(eg[w.name])), "ref": f"iris_{i}.png"}
                                    for i, w in enumerate(whites)]
            rig.update(geometry(sc, who, orient))
    # pies: parado + ciclos
    cycles = ["parado"] + [f"{cy}_{k}" for cy in ciclos_de(who, orient) for k in range(NK)]
    if cf["feet"]:
        for cyk in cycles:
            lp = os.path.join(d, f"legs_{cyk}_entera.png")  # pies enteros (detrás del cuerpo, opcional)
            lf = os.path.join(d, f"legs_{cyk}.png")  # solo lo que se ve (delante del cuerpo)
            entera = cyk == "parado"  # los pies enteros solo de la pose quieta (cada render tarda 1-2 min sin GPU)
            if (os.path.exists(lp) or not entera) and os.path.exists(lf) and \
                    os.path.exists(os.path.join(d, f"shadow_{cyk}.png")):
                continue
            cy, k = (None, 0) if cyk == "parado" else (cyk.split("_")[0], int(cyk.split("_")[1]))
            sc = scene(who, orient, 0, 0, "calm" if who == "LULA" else None, cy, k)
            ojo_cercano(sc)
            if entera:
                render_pass(sc, lp, foot, shadow=lambda o: not foot(o) and not iris(o), samples=32)
            render_pass(sc, lf, foot, holdout=lambda o: not foot(o) and not iris(o), samples=32)
            shadow_layer(sc, who, os.path.join(d, f"shadow_{cyk}.png"))
        # renders completos con los pies en movimiento, para verificar el armado
        for cyk in [f"{cy}_2" for cy in ciclos_de(who, orient)]:
            p = os.path.join(ref, f"full_{cyk}.png")
            if not os.path.exists(p) and os.path.exists(os.path.join(d, "legs_parado_entera.png")):
                cy, k = cyk.split("_")
                sc = scene(who, orient, 0, 0, None, cy, int(k))
                render_pass(sc, p, lambda o: True)
    if who == "LULA":  # body_m{m}_c{c} = calm (para el motor, que busca primero body_{ánimo})
        for m in (0, 1):
            for c in (0, 1):
                src, dst = os.path.join(d, f"body_calm_m{m}_c{c}.png"), os.path.join(d, f"body_m{m}_c{c}.png")
                if os.path.exists(src) and not os.path.exists(dst):
                    Image.open(src).save(dst)
    return rig


def _iris_center(names):
    obs = [bpy.data.objects[n] for n in names if base(bpy.data.objects[n]) == "iris"]
    return obs[0].matrix_world.translation if obs else Vector((0, 0, 0))


def pivot_of(sc, kind, objs):
    o = max(objs, key=lambda o: o.dimensions.length)
    if kind == "arm" and HOMBRO:  # brazos en cadena (Papá Noel): el hombro va anotado a mano
        x, y, z = HOMBRO
        return px(sc, XF["cuerpo"] @ Vector((o["lado"] * x, y, z)))
    if kind == "arm":  # hombro: punta de arriba del brazo, hacia adentro
        return px(sc, o.matrix_world @ Vector((-o["lado"] * 0.4, 0, 0.6)))
    if kind == "wing":  # raíz del ala, pegada al cuerpo
        return px(sc, o.matrix_world @ Vector((-o["lado"] * 0.85, 0, 0)))
    if kind == "tail":  # base del cono de la cola
        return px(sc, o.matrix_world @ Vector((0, 0, -0.3)))
    return px(sc, o.matrix_world.translation)


def geometry(sc, who, orient):
    bpy.context.view_layer.update()
    cf = CHAR[who]
    g = {}
    piv = cf["pivot"]
    a = px(sc, (piv[0], piv[1], 0))
    g["ancla"] = a
    g["corrimiento_px"] = sc.get("corrimiento_px", 0.0)  # cámara corrida de costado: el ancla queda a esa distancia
    g["pies_y"] = a[1]
    fwd = math.radians(sc["fwd_deg"])
    b = px(sc, (piv[0] + math.cos(fwd), piv[1] + math.sin(fwd), 0))
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy)
    g["adelante"] = [round(dx / n, 3), round(dy / n, 3)]
    g["px_por_unidad"] = round(n, 2)
    g["px_por_unidad_real"] = round(W / sc.camera.data.ortho_scale, 2)  # largo real (sin escorzo)  # px de lienzo por unidad del mundo a lo largo de la marcha (proyectada)
    g["px_por_unidad_vertical"] = round(px(sc, (piv[0], piv[1], 0))[1] - px(sc, (piv[0], piv[1], 1))[1], 2)
    g["eyes_on"] = "head" if cf.get("sep_head") and not cf.get("guest") else "body"
    if cf.get("sep_head") and not cf.get("guest"):
        if who == "PIPO":  # el mismo punto del cuello que usa partes.py, girado como la cabeza
            g["head_pivot"] = px(sc, XF["cara"] @ (XF["cuerpo"] @ Vector((0, -0.05, 1.08))))
        else:
            neck = [o for o in geo() if base(o) == "neck"][0]
            g["head_pivot"] = px(sc, neck.matrix_world @ Vector((0, 0, 0.22)))
    return g


def shadow_layer(sc, who, path):
    """Sombra suave de cada pie en el piso: más chica y clara cuanto más alto está el pie."""
    if os.path.exists(path):
        return
    cf = CHAR[who]
    img = Image.new("L", (W, H), 0)
    dr = ImageDraw.Draw(img)
    feet = feet_groups(who, 0)
    ppu = W / sc.camera.data.ortho_scale
    for key, objs in feet.items():
        if cf.get("hip"):
            objs = [o for o in objs if base(o) != "leg"] or objs
        cen = sum((o.matrix_world.translation for o in objs), Vector()) / len(objs)
        zmin = min((o.matrix_world @ Vector(v)).z for o in objs for v in o.bound_box)
        x, y = px(sc, (cen.x, cen.y, 0))
        rx = max(max(o.dimensions.x, o.dimensions.y) for o in objs) * 0.55 * ppu
        h = max(0.0, zmin)
        k = max(0.25, 1 - h * 3)
        rx *= 0.7 + 0.3 * k
        ry = rx * 0.28
        dr.ellipse([x - rx, y - ry, x + rx, y + ry], fill=int(150 * k))
    img = img.filter(ImageFilter.GaussianBlur(6))
    out = Image.new("RGBA", (W, H), (20, 25, 40, 0))
    out.putalpha(img)
    out.save(path)


# ------------------------------------------------------------------ armado con PIL y verificación
def load(p):
    return Image.open(p).convert("RGBA")


def pupil_sprite(d, rig):
    """Sprite de pupila: el iris del ojo más visible, recortado alrededor de su centro."""
    best = None
    vis = []
    for e in rig["_eyes_raw"]:
        a = np.array(load(os.path.join(d, "_ref", e["ref"])))
        vis.append(float(a[..., 3].sum()) / 255)
    mx = max(vis)
    eyes = [e for e, v in zip(rig["_eyes_raw"], vis) if v > 0.2 * mx]
    rig["eyes"] = [e["c"] for e in sorted(eyes, key=lambda e: e["c"][0])]
    rig["eyes_visibles"] = len(rig["eyes"])
    best = rig["_eyes_raw"][int(np.argmax(vis))]
    a = np.array(load(os.path.join(d, "_ref", best["ref"])))
    ys, xs = np.nonzero(a[..., 3] > 2)
    cx, cy = int(round(best["c"][0])), int(round(best["c"][1]))
    hw = int(max(cx - xs.min(), xs.max() - cx)) + 3
    hh = int(max(cy - ys.min(), ys.max() - cy)) + 3
    crop = a[cy - hh: cy + hh + 1, cx - hw: cx + hw + 1].copy()
    img = Image.fromarray(crop)
    img.save(os.path.join(d, "pupil.png"))
    P.pupila_hd(os.path.join(d, "_ref", best["ref"]), (cx, cy), hw, hh, os.path.join(d, "pupil.png"))
    rig["pupil_size"] = [img.width, img.height]
    rig["pupil_anchor"] = "center"
    return img


def pupil_range(d, rig, pup):
    mask = np.asarray(load(os.path.join(d, "eyes_mask.png")))[..., 3] > 128
    pa = np.asarray(pup)[..., 3] > 128
    ph, pw = pa.shape

    def cover(dx, dy, e):
        ex, ey = rig["eyes"][e]
        x0 = int(round(ex + dx - pw / 2 + 0.5))
        y0 = int(round(ey + dy - ph / 2 + 0.5))
        win = mask[y0: y0 + ph, x0: x0 + pw]
        return (pa & win).sum() / pa.sum() if win.shape == pa.shape else 0.0

    dirs = {"x": (1, 0), "-x": (-1, 0), "y": (0, 1), "-y": (0, -1)}
    per = []
    for e in range(len(rig["eyes"])):
        b0 = cover(0, 0, e)
        rng = {}
        for nm, (ux, uy) in dirs.items():
            r = 0
            for k in range(1, 80):
                if cover(ux * k, uy * k, e) < b0 * 0.75:
                    break
                r = k
            rng[nm] = r
        per.append(rng)
    rig["pupil_range_per_eye"] = per
    rig["pupil_range_xy"] = {k: min(p[k] for p in per) for k in dirs}
    rig["pupil_range"] = min(rig["pupil_range_xy"].values())


def put_pupils(cv, rig, pup, mask, look=(0, 0), rot=0, pivot=None):
    lay = Image.new("RGBA", cv.size, (0, 0, 0, 0))
    for ex, ey in rig["eyes"]:
        lay = P.paste(lay, pup, ex + look[0] - pup.width / 2 + 0.5, ey + look[1] - pup.height / 2 + 0.5)
    if rot and pivot:
        lay = lay.rotate(rot, resample=Image.BICUBIC, center=tuple(pivot))
        mask = mask.rotate(rot, resample=Image.BICUBIC, center=tuple(pivot))
    a = np.asarray(lay).copy()
    a[..., 3] = (a[..., 3].astype(np.uint16) * np.asarray(mask.getchannel("A")) // 255).astype(np.uint8)
    return Image.alpha_composite(cv, Image.fromarray(a))


def compose(who, rig, d, tag, order, legs="parado", rot=None, head_rot=0, look=(0, 0), shadow=True):
    """Arma un cuadro con las capas, como lo haría el motor. tag = m{m}_c{c} (LULA: calm_m0_c0)."""
    cf = CHAR[who]
    guest = cf.get("guest") or rig.get("orient") in ATRAS  # de espalda no hay pupilas ni máscara de ojos
    closed = tag.endswith("c1")
    m_c = tag[-5:]
    rot = rot or {}
    cv = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pup = None if guest else load(os.path.join(d, "pupil.png"))
    mask = None if guest else load(os.path.join(d, "eyes_mask.png"))
    if shadow and os.path.exists(os.path.join(d, f"shadow_{legs}.png")):
        cv = P.paste(cv, load(os.path.join(d, f"shadow_{legs}.png")))
    for lay in order:
        if lay == "body":
            f = "body.png" if ((cf.get("sep_head") and not guest) or rig.get("orient") in ATRAS) \
                else f"body_{tag}.png"
            cv = P.paste(cv, load(os.path.join(d, f)))
            if rig["eyes_on"] == "body" and not closed and not guest and "eyes" in rig:
                cv = put_pupils(cv, rig, pup, mask, look)
        elif lay == "head":
            cv = P.paste(cv, load(os.path.join(d, f"head_{m_c}.png")), rot=head_rot, pivot=rig["head_pivot"])
            if not closed:
                cv = put_pupils(cv, rig, pup, mask, look, head_rot, rig["head_pivot"])
        elif lay == "legs":
            cv = P.paste(cv, load(os.path.join(d, f"legs_{legs}.png")))
        elif lay == "legs_entera":
            pe = os.path.join(d, f"legs_{legs}_entera.png")
            if os.path.exists(pe):
                cv = P.paste(cv, load(pe))
        else:
            nm = lay[:-6] if lay.endswith("_front") else lay
            cv = P.paste(cv, load(os.path.join(d, lay + ".png")), rot=rot.get(nm, 0),
                         pivot=rig["moviles"][nm]["pivot"])
    return cv


def choose_order(who, rig, d, tag):
    ref = load(os.path.join(d, "_ref", f"full_{tag}.png"))
    cf = CHAR[who]
    order = ["body"] + (["head"] if cf.get("sep_head") and not cf.get("guest") and rig.get("orient") not in ATRAS
                        else [])
    if cf["feet"]:  # pies enteros detrás de todo y la parte visible justo delante del cuerpo
        order = ["legs_entera"] + order[:1] + ["legs"] + order[1:]
    parts = sorted(rig.get("moviles", {}), key=lambda n: (0 if "adelante" in n else 1, n))
    for p in parts:
        back = [p] + order
        i = order.index("body") + 1
        both = [p] + order[:i] + [p + "_front"] + order[i:]
        eb, ef = (P.err(compose(who, rig, d, tag, o, shadow=False), ref)[0] for o in (back, both))
        order = both if ef < eb - 0.02 else back
    return order


SHEET_BG = {"verde": (90, 170, 90), "cielo": (150, 205, 245), "noche": (25, 30, 60)}


def contact(who, rig, d, tags):
    cf = CHAR[who]
    order = rig["order"]
    tiles = []
    for tag in tags:
        ref = load(os.path.join(d, "_ref", f"full_{tag}.png"))
        comp = compose(who, rig, d, tag, order, shadow=False)
        e = P.err(comp, ref)
        rig.setdefault("verify", {})[tag] = {"mean": round(e[0], 3), "p99.9": round(e[1], 1)}
        dif = np.abs(np.asarray(comp, np.int16) - np.asarray(ref, np.int16))[..., :4].max(-1)
        dimg = Image.fromarray(np.clip(dif * 4, 0, 255).astype(np.uint8)).convert("RGBA")
        tiles += [(f"ref {tag}", ref), ("capas", comp), (f"dif x4 ({e[0]:.2f})", dimg)]
    t0 = tags[0]
    for cy in ciclos_de(who, rig["orient"]):
        p = os.path.join(d, "_ref", f"full_{cy}_2.png")
        if os.path.exists(p):
            ref = load(p)
            comp = compose(who, rig, d, t0, order, legs=f"{cy}_2", shadow=False)
            e = P.err(comp, ref)
            rig["verify"][f"{cy}_2"] = {"mean": round(e[0], 3), "p99.9": round(e[1], 1)}
            tiles += [(f"ref {cy} k=2", ref), (f"capas ({e[0]:.2f})", comp)]
    S = 300
    cols = 6
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGBA", (cols * S, rows * (S + 22)), SHEET_BG["verde"] + (255,))
    dr = ImageDraw.Draw(sheet)
    for i, (name, im) in enumerate(tiles):
        x, y = (i % cols) * S, (i // cols) * (S + 22)
        bg = Image.new("RGBA", im.size, (0, 0, 0, 255) if name.startswith("dif") else SHEET_BG["verde"] + (255,))
        sheet.paste(Image.alpha_composite(bg, im).resize((S, S), Image.LANCZOS), (x, y + 22))
        dr.text((x + 4, y + 4), name, fill=(255, 255, 255, 255))
    p = os.path.join(OUT, who, f"contact_{rig['orient']}.png")
    sheet.convert("RGB").save(p)
    return p


def cycle_frames(who, rig, d, tag, cy, arms=True):
    """Los 8 cuadros de un ciclo armados con capas (con balanceo de brazos y rebote, como haría el motor)."""
    out = []
    for k in range(NK):
        ph = 2 * math.pi * k / NK
        amp = 35 if cy == "correr" else 18
        rot = {}
        for nm, mv in rig.get("moviles", {}).items():
            if mv["tipo"] == "arm":
                sg = 1 if nm.endswith("adelante") else -1
                rot[nm] = sg * amp * math.cos(ph)
            elif mv["tipo"] == "tail":
                rot[nm] = 8 * math.sin(ph * 2)
        bob = rig["ciclos_info"][cy]["rebote_px"][k]
        body = compose(who, rig, d, tag, rig["order"], legs=f"{cy}_{k}", rot=rot, shadow=False)
        body = body.transform(body.size, Image.AFFINE, (1, 0, 0, 0, 1, -bob), resample=Image.BICUBIC)
        inc = rig["ciclos_info"][cy].get("inclinacion_grados", 0)
        if inc:  # se inclina hacia adelante, girando alrededor de los pies (como lo haría el motor)
            body = body.rotate(-inc, resample=Image.BICUBIC, center=tuple(rig["ancla"]))
        # la sombra no rebota
        im2 = Image.alpha_composite(load(os.path.join(d, f"shadow_{cy}_{k}.png")), body)
        out.append(im2)
    return out


def review_sheets(who, rig, d):
    """Hojas de revisión a 300 y 110 px sobre verde, cielo y noche (en perfiles_rev/)."""
    rev = os.path.join(os.path.dirname(OUT.rstrip("/")), "perfiles_rev")
    os.makedirs(rev, exist_ok=True)
    cf = CHAR[who]
    tag = "calm_m0_c0" if who == "LULA" else ("m0" if cf.get("guest") else "m0_c0")
    if rig["orient"] in ATRAS:
        tag = "m0_c0"
    tiles = [("parado", compose(who, rig, d, tag, rig["order"]))]
    if rig["orient"] in ATRAS:
        pass
    elif not cf.get("guest"):
        tiles.append(("habla, ojos cerr.", compose(who, rig, d, tag.replace("m0_c0", "m1_c1"), rig["order"])))
        r = rig["pupil_range_xy"]
        tiles.append(("mira adelante", compose(who, rig, d, tag, rig["order"], look=(r["x"], 0))))
    else:
        tiles.append(("habla", compose(who, rig, d, "m1", rig["order"])))
    for cy in ciclos_de(who, rig["orient"]):
        fr = cycle_frames(who, rig, d, tag, cy)
        tiles += [(f"{cy} {k}", fr[k]) for k in range(NK)]
    paths = []
    for S in (300, 110):
        cols = 6 if S == 300 else 11
        for bgn, bgc in SHEET_BG.items():
            rows = (len(tiles) + cols - 1) // cols
            sheet = Image.new("RGB", (cols * S, rows * (S + 16)), bgc)
            dr = ImageDraw.Draw(sheet)
            for i, (name, im) in enumerate(tiles):
                x, y = (i % cols) * S, (i // cols) * (S + 16)
                bg = Image.new("RGBA", im.size, bgc + (255,))
                sheet.paste(Image.alpha_composite(bg, im).convert("RGB").resize((S, S), Image.LANCZOS), (x, y + 16))
                if S == 300:
                    dr.text((x + 4, y + 2), name, fill=(255, 255, 255) if bgn == "noche" else (20, 20, 20))
            p = os.path.join(rev, f"{who}_{rig['orient']}_{S}_{bgn}.png")
            sheet.save(p)
            paths.append(p)
    # tira animada (GIF) de cada ciclo, para mirarla en el navegador
    for cy in ciclos_de(who, rig["orient"]):
        fr = [Image.alpha_composite(Image.new("RGBA", (W, H), SHEET_BG["verde"] + (255,)), f).resize((300, 300))
              for f in cycle_frames(who, rig, d, tag, cy)]
        fr[0].save(os.path.join(rev, f"{who}_{rig['orient']}_{cy}.gif"), save_all=True, append_images=fr[1:],
                   duration=1000 // (8 if cy == "caminar" else 12), loop=0)
    return paths


def cycle_info(who, rig):
    cf = CHAR[who]
    info = {}
    ppu = rig["px_por_unidad"]
    for cy, (A, Hl, Pd) in cf.get("amp", {}).items():
        if cy not in ciclos_de(who, rig["orient"]):
            continue
        duty = DUTY[cy]
        adv = 2 * A / duty  # el pie apoyado recorre 2A en «duty» del ciclo: el cuerpo avanza 2A/duty por ciclo
        b = (0.035 if cy == "caminar" else 0.07) * rig["px_por_unidad_vertical"]
        if cf.get("hop"):
            reb = [-b * 2.2 * max(0.0, math.sin(math.pi * ((k / NK - duty) / (1 - duty)))) if k / NK >= duty else 0.0
                   for k in range(NK)]
        else:
            reb = [-b * abs(math.sin(math.pi * ((k % (NK // 2)) / (NK / 2)))) for k in range(NK)]
        real = rig.get("px_por_unidad_real", ppu)
        info[cy] = {"cuadros": NK, "avance_por_ciclo_px": round(adv * real, 1),
                    "avance_en_pantalla_px": round(adv * ppu, 1),
                    "rebote_px": [round(r, 1) for r in reb],
                    "cuadros_por_segundo_sugerido": 8 if cy == "caminar" else 14,
                    "brazos_grados_sugerido": 18 if cy == "caminar" else 35,
                    # inclinación hacia adelante del personaje entero (alrededor del ancla, hacia «adelante»)
                    "inclinacion_grados": round(cf.get("incl", {}).get(cy, 3.0 if cy == "caminar" else 9.0)
                                                * abs(rig["adelante"][0]), 1)}
    return info


def finish(who, orient, rig):
    cf = CHAR[who]
    d = os.path.join(OUT, who, orient)
    guest = cf.get("guest")
    esp = orient in ATRAS
    if not guest and not esp:
        pup = pupil_sprite(d, rig)
        pupil_range(d, rig, pup)
    rig.pop("_eyes_raw", None)
    for kk in ("arms", "wings"):  # rig.py gira el primero con +brazos y el otro al revés: «adelante» primero
        if kk in rig:
            rig[kk] = {s_: rig[kk][s_] for s_ in ("adelante", "atras") if s_ in rig[kk]}
    rig["centro_x"] = rig["ancla"][0]
    rig["escala"] = 1.0  # misma cámara y lienzo que el frente: mismo tamaño
    tag0 = "calm_m0_c0" if who == "LULA" and not esp else ("m0" if guest and not esp else "m0_c0")
    rig["order"] = choose_order(who, rig, d, tag0)
    rig["ciclos_info"] = cycle_info(who, rig)
    rig["ciclos"] = {cy: {"n": NK, "zancada": i["avance_por_ciclo_px"], "inclinacion": i["inclinacion_grados"]}
                     for cy, i in rig["ciclos_info"].items()}
    tags = ["m0", "m1"] if guest else [f"m{m}_c{c}" for m in (0, 1) for c in (0, 1)]
    if esp:
        tags = ["m0_c0"]
    elif who == "LULA":
        tags = [f"calm_{t}" for t in tags]
    contact(who, rig, d, tags)
    if who == "LULA":
        for v in M.LULA_COL:
            for t in [f"m{m}_c{c}" for m in (0, 1) for c in (0, 1)]:
                tg = f"{v}_{t}"
                if tg not in rig["verify"] and os.path.exists(os.path.join(d, "_ref", f"full_{tg}.png")):
                    e = P.err(compose(who, rig, d, tg, rig["order"], shadow=False),
                              load(os.path.join(d, "_ref", f"full_{tg}.png")))
                    rig["verify"][tg] = {"mean": round(e[0], 3), "p99.9": round(e[1], 1)}
    rig["angulos"] = {"cuerpo": ANG[orient][0], "cara": cf.get("cara", {}).get(orient, ANG[orient][1]),
                      "nota": "grados respecto de la cámara: 0 = mira a cámara, 90 = mira a la derecha de la pantalla"}
    if esp:
        rig["body_files"] = "body.png (de espalda: una sola imagen para todas las bocas y ojos; Lula en calm)"
    elif who == "LULA":
        rig["body_files"] = "body_{ánimo}_m{m}_c{c}.png (ánimos: " + ", ".join(M.LULA_COL) + "); body_m{m}_c{c}.png = calm"
    elif cf.get("sep_head") and not guest:
        rig["body_files"] = "body.png (fija) + head_m{m}_c{c}.png"
    elif guest:
        rig["body_files"] = "body_m{m}.png (m = boca cerrada/abierta; los ojos van pintados en el cuerpo)"
    else:
        rig["body_files"] = "body_m{m}_c{c}.png"
    rig["notes"] = {
        "order": "capas de atrás hacia adelante. 'legs' = legs_<ciclo>_<k>.png (o legs_parado.png): SOLO la parte de "
                 "los pies que se ve (lo que tapa el cuerpo ya está recortado), va delante del cuerpo. 'legs_entera' = "
                 "legs_<ciclo>_<k>_entera.png: los pies enteros, detrás de todo (opcional: tapa huecos si el motor "
                 "inclina el cuerpo). X_front.png se dibuja además de X.png con la misma rotación",
        "sombra": "shadow_<ciclo>_<k>.png va debajo de todo y NO rebota (es la sombra de los pies en el piso)",
        "ancla": "punto del piso bajo el centro de los pies: es el MISMO píxel que en el frente; alinear por ahí y "
                 "usar la misma escala que el frente (no recalcular el tamaño con el recorte de estas capas)",
        "adelante": "vector unitario en pantalla hacia donde mira/camina (espejar en x para ir a la izquierda)",
        "moviles": "arm_atras/arm_adelante (lejos/cerca de la cámara), wing_*, tail: girar alrededor de 'pivot' "
                   "(grados antihorarios, como PIL). Al correr: brazos opuestos en contrafase",
        "rebote": "ciclos_info.<ciclo>.rebote_px: corrimiento vertical del cuerpo (y de las piernas) por cuadro",
        "avance": "ciclos_info.<ciclo>.avance_por_ciclo_px: lo que avanza el personaje en un ciclo de 8 cuadros "
                  "(en px de lienzo de 900) para que los pies no patinen",
    }
    with open(os.path.join(d, "rig.json"), "w") as f:
        json.dump(rig, f, indent=1, ensure_ascii=False)
    paths = review_sheets(who, rig, d)
    print("RIG", who, orient, json.dumps(rig["verify"]), flush=True)
    return paths


def prueba(who, orient):
    d = os.path.join(OUT, "_prueba")
    os.makedirs(d, exist_ok=True)
    poses = [(None, 0)] + [(cy, 2) for cy in list(CHAR[who].get("amp", {}))[:1]]
    for cy, k in poses:
        p = os.path.join(d, f"{who}_{orient}_{cy or 'parado'}_{k}.png")
        if os.path.exists(p):
            continue
        sc = scene(who, orient, 0, 0, "calm" if who == "LULA" else None, cy, k)
        sc.render.resolution_percentage = 50
        sc.eevee.taa_render_samples = 16
        M.render(sc, p)
        print("OK", p, flush=True)


def main():
    for who in CHARS:
        for orient in ORIENTS:
            if PRUEBA:
                prueba(who, orient)
                continue
            rig = passes(who, orient)
            if "ancla" not in rig:
                raise SystemExit("faltan pasadas de " + who)
            finish(who, orient, rig)


if __name__ == "__main__":
    main()

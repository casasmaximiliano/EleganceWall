"""Miniaturas en 3D DE VERDAD (22/12/2026, pedido del usuario): cada miniatura es una escena de Blender propia, con su
cámara (de abajo, de arriba, de costado, inclinada…), su lente, su lugar del escenario y sus poses. Así no se repiten.
Reglas: se entiende sin leer; personaje principal con emoción grande; formas claras en la tele y en el celular;
NO repetir de una miniatura a la otra: lado del personaje, ángulo de cámara, lugar ni color dominante.

Uso: python3 mini3d.py SALIDA.png ESCENA [--samples 32] [--prueba]
Después: python3 ../episodios/mini3d_post.py SALIDA.png FINAL.jpg MINUTOS [--logo der|izq]
"""
import math
import os
import sys
import time

if os.environ.get("BOMBOLIN_MINI3D_VIEJO") != "1":   # pedido del usuario (26/12 y 28/12): la miniatura sale del motor del capítulo
    sys.exit("RETIRADO: las miniaturas se arman con el motor, la luz y los fuegos del capítulo → episodios/mini_escena.py (ver mini30.py, mini31.py)")

T0 = time.time()

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
ARGS = list(sys.argv)
OUT, ESC = os.path.abspath(ARGS[1]), ARGS[2]
PRUEBA = "--prueba" in ARGS
SAMPLES = int(ARGS[ARGS.index("--samples") + 1]) if "--samples" in ARGS else (12 if PRUEBA else 32)
sys.argv = [sys.argv[0], os.path.join(os.path.dirname(OUT), "_tmp"), "__ninguno__"]
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402
import modelos as M  # noqa: E402
import escenarios as S  # noqa: E402
import vistas as VI  # noqa: E402
import invitados as I  # noqa: E402

W, H = (960, 540) if PRUEBA else (1600, 900)
G = math.radians
_escena = lambda *a, **k: bpy.context.scene  # noqa: E731
_nada = lambda *a, **k: None  # noqa: E731


def grupo(fn):
    """Corre fn (que crea objetos) y los agrupa en un vacío con el piso en z=0. Devuelve el vacío y sus objetos."""
    antes = {o.name for o in bpy.data.objects}
    fn()
    bpy.context.view_layer.update()
    objs = [o for o in bpy.data.objects if o.name not in antes and o.parent is None and o.type not in ("CAMERA", "LIGHT")]
    e = bpy.data.objects.new("grupo", None)
    bpy.context.scene.collection.objects.link(e)
    for o in objs:
        o.parent = e
    return e, objs


def poner(e, loc, giro=0, inclina=(0, 0), k=1.0):
    """giro = hacia dónde mira (grados; 0 = a la cámara de frente, + = a su izquierda); inclina = (adelante, costado)."""
    e.location, e.scale = loc, (k, k, k)
    e.rotation_euler = (G(inclina[0]), G(inclina[1]), G(giro))
    return e


def tambor():
    """El tambor de Navidad sin los palillos (cruzaban la cara de quien está atrás)."""
    import objetos27 as O27
    antes = {o.name for o in bpy.data.objects}
    O27.drum27()
    for o in list(bpy.data.objects):
        if o.name not in antes and o.type in ("MESH", "CURVE"):
            mats = {m.name.split(".")[0] for m in o.data.materials if m}
            zs = [(o.matrix_world @ Vector(c)).z for c in o.bound_box]
            if "drumst27" in mats or ("drumw27" in mats and o.location.z > 0.9):
                bpy.data.objects.remove(o, do_unlink=True)


def nota(col, doble=True):
    """Nota musical de juguete, gorda y brillante."""
    m = M.mat(f"nota{col}", col, 0.22)

    def geo():
        for x in ((-0.42, 0.42) if doble else (0,)):
            c = M.sphere((x, 0, 0.24), (0.33, 0.2, 0.24), m, name="nota")
            c.rotation_euler = (0, G(-20), 0)
            M.cyl((x + 0.27, 0, 0.92), 0.07, 1.35, m)
        if doble:
            b = S.cube((0.27, 0, 1.56), (0.49, 0.1, 0.13), m, 0.05)
            b.rotation_euler = (0, G(-8), 0)
        else:
            f = S.cube((0.47, 0, 1.35), (0.27, 0.08, 0.11), m, 0.05)
            f.rotation_euler = (0, G(38), 0)
    return grupo(geo)[0]


def luces(foco, k=1.0):
    """Luz principal, relleno y contraluz alrededor de los personajes (como en sus sprites)."""
    for loc, en, tam, col in (((-3, -4, 4.5), 420, 5, (1, .95, .88)), ((4, -3.5, 2.5), 170, 6, (.85, .9, 1)),
                              ((0.5, 4, 5), 420, 3, (1, 1, 1))):
        L = bpy.data.lights.new("mini", "AREA")
        L.energy, L.size, L.color = en * k, tam, col
        L.specular_factor = 0.22  # sin brillo de plástico (pedido del usuario)
        o = bpy.data.objects.new("mini", L)
        bpy.context.scene.collection.objects.link(o)
        o.location = Vector(foco) + Vector(loc)
        o.rotation_euler = (-Vector(loc)).to_track_quat("-Z", "Y").to_euler()


def camara(loc, mira, lente=30, ladeo=0, foco=None, f=2.8):
    c = bpy.context.scene.camera
    c.location = loc
    q = (Vector(mira) - Vector(loc)).normalized().to_track_quat("-Z", "Y")
    c.rotation_euler = q.to_euler()
    c.rotation_euler.rotate_axis("Z", G(ladeo))
    d = c.data
    d.type, d.lens, d.sensor_fit, d.sensor_width = "PERSP", lente, "HORIZONTAL", 36
    d.shift_x = d.shift_y = 0
    d.clip_start, d.clip_end = 0.05, 400
    if foco is not None:
        d.dof.use_dof = True
        d.dof.focus_distance = (Vector(foco) - Vector(loc)).length
        d.dof.aperture_fstop = f


def brazo(objs, lado, loc, rot=(0, 0, 0), largo=0.27):
    """Mueve un brazo de Bombolín (lado -1 = a la izquierda de la pantalla) y lo estira un poco."""
    for o in objs:
        if o.name.startswith("arm") and (o.location.x > 0) == (lado > 0):
            o.location, o.rotation_euler = loc, tuple(G(r) for r in rot)
            o.scale = (o.scale[0], o.scale[1], o.scale[2] * largo / 0.2)


def _unir():
    """Une las piezas quietas del escenario en pocas mallas: sin esto, crear cada pieza nueva tarda cada vez más."""
    dg = bpy.context.evaluated_depsgraph_get()
    por_mat = {}
    for o in list(bpy.data.objects):
        if o.type == "MESH" and not o.hide_render:
            me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg)
            me.transform(o.matrix_world)
            if o.matrix_world.determinant() < 0:
                me.flip_normals()
            usa_objeto = any(n.type == "TEX_COORD" for m in me.materials if m and m.use_nodes for n in m.node_tree.nodes)
            clave = ("solo", o.name) if usa_objeto else tuple(m.name if m else "" for m in me.materials)
            por_mat.setdefault(clave, []).append((o, me))
    import bmesh
    for clave, lst in por_mat.items():
        if clave[0:1] == ("solo",) or len(lst) < 2:
            continue
        bm = bmesh.new()
        for o, me in lst:
            bm.from_mesh(me)
        nm = bpy.data.meshes.new("set")
        bm.to_mesh(nm)
        bm.free()
        for m in lst[0][1].materials:
            nm.materials.append(m)
        bpy.context.scene.collection.objects.link(bpy.data.objects.new("set", nm))
        for o, me in lst:
            bpy.data.objects.remove(o, do_unlink=True)


def escenario(tema):
    """Arma el escenario (la primera vez tarda; después se carga del archivo guardado en BOMBOLIN_SETS)."""
    dir_ = os.environ.get("BOMBOLIN_SETS", os.path.join(os.path.dirname(OUT), "_sets"))
    os.makedirs(dir_, exist_ok=True)
    blend = os.path.join(dir_, tema + ".blend")
    if not os.path.exists(blend):
        sc = S.reset(W, H)
        S.camera(sc, False)
        cfg = VI.TEMAS[tema]
        e, c = S.SUN[cfg["sun"]]
        S.sun(sc, e, c)
        cfg["build"]()
        _unir()
        tmp = blend + ".%d.blend" % os.getpid()
        bpy.ops.wm.save_as_mainfile(filepath=tmp, copy=True)
        os.replace(tmp, blend)
    bpy.ops.wm.open_mainfile(filepath=blend)
    M._mats.clear()
    S._m.clear()
    sc = bpy.context.scene
    sc.eevee.taa_render_samples = SAMPLES
    sc.render.film_transparent = False
    M.reset = _escena
    M.camera_and_lights = _nada
    I.setup = _escena
    import objetos4 as O4
    import objetos27 as O27
    import objetos28 as O28
    for m in (O4, O27, O28):
        m.setup, m.cam = _escena, _nada
    return sc


def cielo(arriba, abajo):
    """Cielo en degradé (color de arriba y del horizonte), solo para la cámara."""
    nt = bpy.context.scene.world.node_tree
    bg = nt.nodes["Background"]
    tc, sep, ramp = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeSeparateXYZ"), nt.nodes.new("ShaderNodeValToRGB")
    lp, b2, mx = nt.nodes.new("ShaderNodeLightPath"), nt.nodes.new("ShaderNodeBackground"), nt.nodes.new("ShaderNodeMixShader")
    ramp.color_ramp.elements[0].color = M.srgb(abajo) + (1,)
    ramp.color_ramp.elements[1].color = M.srgb(arriba) + (1,)
    ramp.color_ramp.elements[1].position = 0.6
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], b2.inputs[0])
    nt.links.new(lp.outputs["Is Camera Ray"], mx.inputs[0])
    nt.links.new(bg.outputs[0], mx.inputs[1])
    nt.links.new(b2.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], nt.nodes["World Output"].inputs[0])


# ------------------------------------------------------------------ escenas
def banda_navidad():
    """Recopilación de canciones del 24/12: la banda toca en la plaza nevada, vista desde abajo; notas gigantes."""
    import objetos4 as O4
    sc = escenario("pueblo_navidad")
    sc.view_settings.exposure = 0.45
    cielo((30, 60, 190), (120, 190, 255))
    pipo, po = grupo(lambda: M.bombolin(True, False))   # bocas de los capítulos (pedido del usuario, 23/12)
    poner(pipo, (-1.15, -1.35, 0.38), giro=8, inclina=(-3, -9), k=1.08)
    brazo(po, 1, (0.56, -0.42, 0.72), (70, 0, 10), 0.27)
    brazo(po, -1, (-0.68, -0.1, 1.05), (0, -50, 0), 0.32)
    mic, _ = grupo(O4.microphone)
    mic.parent = pipo
    poner(mic, (0.66, -0.78, 0.46), giro=0, inclina=(0, -22), k=0.42)
    toto, _ = grupo(lambda: M.toto(False, False))
    poner(toto, (1.72, -0.75, 0.16), giro=-8, inclina=(8, 9), k=1.1)
    tam, _ = grupo(tambor)
    poner(tam, (0.42, -1.75, 0.12), giro=0, inclina=(6, -5), k=0.68)
    noel, _ = grupo(lambda: I._noel_geo(0.7, saluda=True))
    poner(noel, (0.45, 1.9, 0.0), giro=0, inclina=(0, -4), k=1.45)
    for col, dob, loc, g_, ang, k in (((255, 60, 110), True, (-0.42, 0.6, 2.5), 10, -14, 0.6),
                                      ((255, 205, 30), False, (2.15, 0.6, 2.55), -10, 10, 0.68),
                                      ((60, 215, 90), True, (1.72, 2.2, 3.12), -6, 10, 0.68)):
        poner(nota(col, dob), loc, giro=g_, inclina=(0, ang), k=k)
    luces((0.2, -0.6, 1.0))
    camara((0.1, -5.7, 0.85), (0.08, 0, 1.52), lente=29, ladeo=-3, foco=(-0.6, -1.9, 1.3), f=3.2)
    return sc


def lula_noel():
    """Día 25: Papá Noel, grande, se agacha con un regalo; Lula, chiquita, se esconde a un costado del regalo gigante."""
    import objetos25 as O25
    sc = escenario("pueblo_navidad")
    sc.view_settings.exposure = 0.45
    cielo((40, 70, 200), (150, 205, 255))
    noel, _ = grupo(lambda: I._noel_geo(1, saluda=True))
    poner(noel, (1.05, -0.4, 0.05), giro=-24, inclina=(5, -6), k=1.2)
    caja, _ = grupo(lambda: O25._regalo((0, 0, 0), 1.0, ((40, 170, 90), (255, 215, 60)), 0.2))
    poner(caja, (-2.35, -0.9, 0.42), giro=14, k=0.95)
    lula, _ = grupo(lambda: M.lula(True, False, "shy"))
    poner(lula, (-1.0, -1.7, -0.02), giro=12, inclina=(0, 8), k=1.12)
    luces((0, -0.8, 1.0))
    camara((-0.4, -6.6, 1.9), (-0.1, 0, 1.4), lente=36, ladeo=2, foco=(0, -1.0, 1.2), f=4)
    return sc


def regalo_monstruo():
    """Día 27: en el cuarto, Bombolín se asusta: el regalo violeta gigante se abre solo y adentro hay dos ojos."""
    import objetos27 as O27
    sc = escenario("cuarto_navidad")
    sc.view_settings.exposure = -0.12
    reg, _ = grupo(lambda: O27._regalo27("ojos"))
    poner(reg, (1.35, -0.1, 0.03), giro=-14, inclina=(0, 6), k=1.12)

    def asustado():
        M.EMO = "sorpresa"
        M.bombolin(True, False)
        M.EMO = None
    pipo, po = grupo(asustado)
    poner(pipo, (-1.6, -0.9, 0.03), giro=26, inclina=(-6, -9), k=1.12)
    brazo(po, 1, (0.62, -0.3, 0.98), (0, 50, 0), 0.32)
    brazo(po, -1, (-0.62, -0.3, 0.98), (0, -50, 0), 0.32)
    luces((0, -0.6, 1.2), 0.55)
    camara((-0.5, -6.2, 1.95), (0.12, 0.4, 1.46), lente=30, ladeo=3, foco=(0, -0.4, 1.2), f=4)
    return sc


def shhh_rex():
    """Día 28: Rosaura, enorme, abre UN ojo; Toto, en puntitas y con el huevo a cuestas, se queda duro del susto."""
    import objetos28 as O28
    import rosaura as RO
    sc = escenario("valle_dinos")
    sc.view_settings.exposure = 0.25
    cielo((40, 140, 255), (190, 235, 255))
    rex, _ = grupo(lambda: RO.rosaura_geo(0, "ojo"))
    poner(rex, (2.0, 1.0, 0.0), giro=-26, k=1.5)

    def asustado():
        M.EMO = "sorpresa"
        M.toto(True, False)
        M.EMO = None
    toto, _ = grupo(asustado)
    poner(toto, (-1.62, -1.2, 0.05), giro=30, inclina=(-4, -8), k=1.15)

    def huevo():
        O28.cascara()
        O28.lunares()
    hue, _ = grupo(huevo)
    poner(hue, (-1.45, -1.1, 1.56), giro=10, inclina=(0, 10), k=0.78)
    luces((0, -0.6, 1.2), 0.6)
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.name.startswith("mini"):
            o.data.specular_factor = 0.05
    camara((-0.4, -6.4, 1.25), (0.1, 0.4, 1.42), lente=30, ladeo=-3, foco=(-0.8, -0.6, 1.2), f=5)
    return sc


def caparazon_tambor():
    """Recopilación de canciones del 30/12: en la playa, Bombolín toca la batería en el caparazón de Abu Tortu; notas gigantes."""
    sc = escenario("playa")
    sc.view_settings.exposure = 0.0
    for o in list(bpy.data.objects):   # el sol quedaba justo arriba de la cabeza
        if o.material_slots and o.material_slots[0].material and o.material_slots[0].material.name.startswith("sunball"):
            o.hide_render = True
    cielo((40, 150, 255), (190, 238, 255))

    def con(fn, emo=None):
        def f():
            M.EMO = emo
            fn()
            M.EMO = None
        return f
    abu, _ = grupo(con(lambda: M.abu(True, False), "sorpresa"))
    poner(abu, (-0.75, -1.0, 0.03), giro=0, inclina=(0, 0), k=1.2)
    pipo, po = grupo(con(lambda: M.bombolin(True, False)))
    poner(pipo, (1.66, -1.05, 0.03), giro=-6, inclina=(4, -9), k=1.12)
    brazo(po, -1, (-0.62, -0.32, 1.08), (0, -42, 0), 0.32)
    brazo(po, 1, (0.62, -0.3, 1.05), (0, 40, 0), 0.32)
    madera, punta = M.mat("palillo", (232, 170, 96), 0.45), M.mat("puntap", (255, 90, 90), 0.35)
    for (x0, z0), (x1, z1) in (((-0.76, 1.22), (-1.3, 1.3)), ((0.74, 1.2), (0.58, 1.86))):   # palillos: uno pega, el otro arriba
        def palo():
            a_, b_ = Vector((x0, -0.42, z0)), Vector((x1, -0.42, z1))
            bpy.ops.mesh.primitive_cylinder_add(radius=0.045, depth=(b_ - a_).length, location=(a_ + b_) / 2, vertices=24)
            o = bpy.context.object
            o.rotation_euler = (b_ - a_).to_track_quat("Z", "Y").to_euler()
            o.data.materials.append(madera)
            M.sphere(tuple(b_), (0.115,) * 3, punta, name="punta")
        g_, _ = grupo(palo)
        g_.parent = pipo
    for col, dob, loc, g_, ang, k in (((255, 60, 110), True, (-2.7, 0.7, 2.5), 10, -14, 0.6), ((255, 205, 30), False, (-0.55, 0.9, 2.62), -8, 10, 0.62),
                                      ((150, 90, 255), True, (0.85, 1.1, 2.85), -6, 10, 0.6)):
        poner(nota(col, dob), loc, giro=g_, inclina=(0, ang), k=k)
    luces((0.2, -0.6, 1.0))
    camara((0.0, -6.2, 1.15), (0.1, 0, 1.42), lente=30, ladeo=3, foco=(0.2, -0.9, 1.1), f=4)
    return sc


def fuego(loc, r, col, col2, n=26, mira=None):
    """Fuego artificial de verdad para la miniatura: rayos de chispas que se afinan hacia el centro."""
    import random
    al = random.Random(int(loc[0] * 100 + r * 10))
    m1 = M.mat(f"chispa{col}", col, 0.5, emis=2.2)
    m2 = M.mat(f"chispa{col2}", col2, 0.5, emis=2.6)

    def geo():
        for k in range(n):
            a = 2 * math.pi * k / n + al.uniform(-0.05, 0.05)
            R = r * (1.0 if k % 2 else 0.68)
            for j in range(17):
                t = (0.26 + 0.74 * j / 16)
                q = (R * t * math.cos(a), 0.0, R * t * math.sin(a) - 0.10 * R * t * t)
                M.sphere(q, (r * (0.012 + 0.030 * t),) * 3, m2 if j == 16 else m1, seg=12, name="chispa")
        M.sphere((0, 0, 0), (r * 0.07,) * 3, m2, seg=20, name="chispa")
    return poner(grupo(geo)[0], loc)


def escapa_anio():
    """Especial de Año Nuevo: Añito se escapa corriendo hacia la cámara y Toto, asustado, lo corre de atrás; fuegos gigantes."""
    import anito as AN
    sc = escenario("valle_noche")
    sc.view_settings.exposure = 0.35
    cielo((10, 16, 78), (86, 70, 176))
    anio, ao = grupo(lambda: AN.anito_geo(1))
    for o in ao:   # corre: una pierna adelante y la otra atrás, brazos abiertos
        if o.name.startswith(("leg", "foot")):
            s_ = 1 if o.location.x > 0 else -1
            o.location.y += -0.26 * s_
            o.location.z += 0.05 if s_ > 0 else 0.10
    poner(anio, (1.42, -1.5, 0.12), giro=-14, inclina=(8, 13), k=1.62)

    def susto():
        M.EMO = "sorpresa"
        M.toto(True, False)
        M.EMO = None
    toto, _ = grupo(susto)
    poner(toto, (-1.52, -0.9, 0.34), giro=30, inclina=(-4, 9), k=1.18)
    for loc, r, c1, c2 in (((-3.4, 9.0, 6.0), 2.1, (255, 70, 130), (255, 190, 215)), ((0.9, 10.0, 7.1), 2.4, (255, 200, 40), (255, 240, 170)),
                           ((1.0, 9.0, 3.5), 1.15, (60, 215, 255), (200, 250, 255))):
        fuego(loc, r, c1, c2)
    luces((0.1, -0.9, 1.1), 0.62)
    camara((0.0, -6.4, 0.95), (0.05, 0, 1.5), lente=29, ladeo=-4, foco=(0.6, -1.3, 1.1), f=5)
    return sc


ESCENAS = {k: v for k, v in globals().items() if callable(v) and k in ("banda_navidad", "lula_noel", "regalo_monstruo", "shhh_rex", "caparazon_tambor", "escapa_anio")}

if __name__ == "__main__":
    sc = ESCENAS[ESC]()
    print("escena armada %.0f s" % (time.time() - T0), flush=True)
    sc.render.resolution_x, sc.render.resolution_y = W, H
    sc.render.resolution_percentage = 100
    sc.render.filepath = OUT
    bpy.ops.render.render(write_still=True)
    print("LISTO", OUT, flush=True)

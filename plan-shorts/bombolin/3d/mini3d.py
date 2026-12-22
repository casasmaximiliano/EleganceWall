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


def sonrisa(c, rad, z, ancho, alto, diente=False, borde=0.02):
    """Boca abierta y FELIZ (labio de arriba curvado hacia arriba en las puntas, abajo redonda), pegada a la cara.
    c, rad = centro y radios de la esfera de la cara; z = altura de las comisuras."""
    def y_sup(x, zz, d):
        q = max(0.0, 1 - ((x - c[0]) / rad[0]) ** 2 - ((zz - c[2]) / rad[2]) ** 2)
        return c[1] - rad[1] * math.sqrt(q) - d

    def capa(m, x0, w, sube, baja, d, n=48, k=14):
        """Lámina entre dos curvas: arriba sube(u) y abajo baja(u), u de -1 a 1."""
        vs, fs = [], []
        for i in range(n + 1):
            u = -1 + 2 * i / n
            for j in range(k + 1):
                zz = sube(u) + (baja(u) - sube(u)) * j / k
                x = c[0] + x0 + u * w
                vs.append((x, y_sup(x, zz, d), zz))
        for i in range(n):
            for j in range(k):
                a = i * (k + 1) + j
                fs.append((a, a + 1, a + k + 2, a + k + 1))
        me = bpy.data.meshes.new("mouth")
        me.from_pydata(vs, [], fs)
        for q in me.polygons:
            q.use_smooth = True
        me.materials.append(m)
        o = bpy.data.objects.new("mouth", me)
        bpy.context.scene.collection.objects.link(o)
    arr = lambda u: z - 0.16 * alto * (1 - u * u)  # noqa: E731
    aba = lambda u: z - alto * max(0.0, 1 - abs(u) ** 2.3) ** 0.62  # noqa: E731
    capa(M.mat("mouth", (95, 20, 40), 0.7), 0, ancho, arr, aba, borde)
    t = 0.62   # la lengua: loma rosada apoyada en el labio de abajo
    capa(M.mat("tongue", (240, 100, 125), 0.5), 0, ancho * t,
         lambda u: aba(u * t) * (1 - 0.0) + 0.36 * alto * math.sqrt(max(0.0, 1 - u * u)), lambda u: aba(u * t) + 0.012,
         borde + 0.012)
    if diente:
        capa(M.mat("tooth", (255, 255, 255), 0.3), 0, ancho * 0.15, lambda u: arr(u * 0.15),
             lambda u: arr(u * 0.15) - 0.24 * alto * max(0.0, 1 - u ** 4) ** 0.5, borde + 0.02, 16)


def sin_boca(fn):
    """Corre un modelo sin su boca (la pone después sonrisa())."""
    b = M.mouth
    M.mouth = _nada
    try:
        fn()
    finally:
        M.mouth = b


def toto_feliz():
    sin_boca(lambda: M.toto(True, False))
    sonrisa((0, 0, 0.8), (0.78, 0.72, 0.78), 0.86, 0.36, 0.42, diente=True, borde=0.035)


def pipo_feliz():
    sin_boca(lambda: M.bombolin(True, False))
    sonrisa((0, -0.33, 1.3), (0.34, 0.26, 0.24), 1.3, 0.25, 0.2, borde=0.012)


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
    for m in (O4, O27):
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
    pipo, po = grupo(pipo_feliz)
    poner(pipo, (-1.15, -1.35, 0.38), giro=8, inclina=(-3, -9), k=1.08)
    brazo(po, 1, (0.56, -0.42, 0.72), (70, 0, 10), 0.27)
    brazo(po, -1, (-0.68, -0.1, 1.05), (0, -50, 0), 0.32)
    mic, _ = grupo(O4.microphone)
    mic.parent = pipo
    poner(mic, (0.66, -0.78, 0.46), giro=0, inclina=(0, -22), k=0.42)
    toto, _ = grupo(toto_feliz)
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


ESCENAS = {k: v for k, v in globals().items() if callable(v) and k in ("banda_navidad",)}

if __name__ == "__main__":
    sc = ESCENAS[ESC]()
    print("escena armada %.0f s" % (time.time() - T0), flush=True)
    sc.render.resolution_x, sc.render.resolution_y = W, H
    sc.render.resolution_percentage = 100
    sc.render.filepath = OUT
    bpy.ops.render.render(write_still=True)
    print("LISTO", OUT, flush=True)

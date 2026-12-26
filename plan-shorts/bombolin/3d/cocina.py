"""La cocina navideña de Abu Tortu (tema `cocina_navidad` del mundo 3D, día 22 «¡La galleta se escapó!»).

Mismo marco que el cuarto (pared del fondo en y = 9, paredes de los costados en x = ±11, piso en z = 0), así la vista
general usa la cámara de siempre. Lo que pide la historia:
- mesa del medio con mantel a cuadros que cuelga hasta cerca del piso (Jengibrito se esconde DEBAJO: el mantel lo tapa);
- mesada con fregadero a la izquierda del fondo (lavarse las manos);
- puerta-ventana grande al jardín nevado en el centro-derecha del fondo (Copito golpea, entra la magia);
- horno a la derecha del fondo, con puerta de vidrio y luz naranja, y una perilla ROJA grande (la que gira Toto);
- heladera en la pared derecha, puerta de la casa con corona en la pared izquierda;
- Navidad: guirnalda de lucecitas, casita de jengibre en el estante (anticipa a Jengibrito), corona y flor de Pascua.
Colores pensados para que los personajes contrasten: paredes manteca, muebles celestes, mantel rojo y blanco.
"""
import math
import random

import bpy

import escenarios as S
from escenarios import mat, sph, cyl, cone, cube, rod, torus, disc, flat, star, slab, tiles

# medidas que usa vistas.py (obstáculos y lugares)
MESA = dict(x=0.0, y=2.6, hx=1.9, hy=1.0, alto=0.94)
HORNO_X = 7.4
VENTANA_X = 2.6
FREG_X = -5.0
HELADERA = dict(x=10.0, y=3.4)

# MISMA CASA que el cuarto de Bombolín (escenarios.room): empapelado amarillo con lunares y estrellitas, zócalo
# celeste de friso con moldura blanca, piso de madera, banderines y muebles gruesos de colores fuertes
WALL, WALL2 = (255, 236, 150), (255, 214, 120)
CAB = (120, 195, 255)
CAB2 = (255, 250, 235)
WHITE = (255, 255, 255)
WOOD = (225, 170, 110)


NAVIDAD = [True]  # TEMA_DIA (tema «cocina», 26/12) la arma sin adornos de Navidad y con jardín verde


def _floor():
    """Piso de madera igual al del cuarto y una alfombra redonda grande (menta con borde blanco) bajo la mesa."""
    wood = bpy.data.materials.new("wood")
    wood.use_nodes = True
    nt = wood.node_tree
    b = nt.nodes["Principled BSDF"]
    wv = nt.nodes.new("ShaderNodeTexWave")
    wv.inputs["Scale"].default_value = 8.0
    rp = nt.nodes.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].color = (0.66, 0.43, 0.25, 1)
    rp.color_ramp.elements[1].color = (0.85, 0.62, 0.40, 1)
    nt.links.new(wv.outputs["Fac"], rp.inputs["Fac"])
    nt.links.new(rp.outputs["Color"], b.inputs["Base Color"])
    bpy.ops.mesh.primitive_plane_add(size=40)
    bpy.context.object.data.materials.append(wood)
    cyl((0, 1.9, 0.02), 4.6, 0.04, mat("krug", (140, 215, 185), 0.95), v=64)
    torus((0, 1.9, 0.05), 4.35, 0.12, mat("krugrim", WHITE, 0.95), sc=(1, 1, 0.4))
    torus((0, 1.9, 0.05), 3.5, 0.05, mat("krugrim2", (200, 240, 220), 0.95), sc=(1, 1, 0.4))


def _walls():
    X0, X1, ZT = VENTANA_X - 1.3, VENTANA_X + 1.3, 4.4  # hueco de la puerta-ventana (se ve el jardín 3D)
    Wm = mat("kwall", WALL, 0.9)
    cube(((-20 + X0) / 2, 9, 8), ((X0 + 20) / 2, 0.2, 9), Wm, 0.01)
    cube(((X1 + 20) / 2, 9, 8), ((20 - X1) / 2, 0.2, 9), Wm, 0.01)
    cube((VENTANA_X, 9, (ZT + 17) / 2), (1.3, 0.2, (17 - ZT) / 2), Wm, 0.01)
    cube((-11, -5.4, 8), (0.2, 14.6, 9), mat("kwall2", WALL2, 0.9), 0.01)
    cube((11, -5.4, 8), (0.2, 14.6, 9), mat("kwall2", WALL2, 0.9), 0.01)
    # zócalo de friso celeste con moldura blanca (como en el cuarto), en las tres paredes
    for (a, b) in [(-20, X0), (X1, 20)]:
        cube(((a + b) / 2, 8.78, 0.9), ((b - a) / 2, 0.06, 0.9), mat("wainscot", (150, 210, 245), 0.7), 0.02)
    for (x0, x1) in [(-0.4, 1.05), (4.15, 6.2), (10.6, 20)]:  # la moldura no cruza los azulejos de las mesadas
        rod((x0, 8.7, 1.82), (x1, 8.7, 1.82), 0.09, mat("trim", WHITE, 0.4))
    for k in range(-24, 25):
        if X0 - 0.1 < k * 0.8 < X1 + 0.1:
            continue
        cube((k * 0.8, 8.72, 0.9), (0.03, 0.03, 0.8), mat("wainline", (130, 195, 235), 0.7), 0.01)
    for s in (-1, 1):
        cube((s * 10.78, -5.4, 0.9), (0.06, 14.6, 0.9), mat("wainscot", (150, 210, 245), 0.7), 0.02)
        rod((s * 10.7, -20, 1.82), (s * 10.7, 9, 1.82), 0.09, mat("trim", WHITE, 0.4))
        for k in range(-12, 12):
            cube((s * 10.72, k * 0.8, 0.9), (0.03, 0.03, 0.8), mat("wainline", (130, 195, 235), 0.7), 0.01)
    # empapelado: lunares y estrellitas alternados (igual al cuarto), sin tapar la ventana ni la campana
    rnd = random.Random(21)
    for row in range(10):
        z = 2.8 + row * 1.0
        for col in range(-12, 13):
            x = col * 1.0 + (0.5 if row % 2 else 0)
            if abs(x - VENTANA_X) < 1.9 and z < 5.9 or abs(x - HORNO_X) < 1.5 and z < 6.3 or z < 4.5 and x < -0.3:
                continue
            if (col + row) % 2:
                disc((x, 8.79, z), 0.12, mat("dot", WHITE, 0.8, emis=0.25), 0.02)
            else:
                star((x, 8.79, z), 0.16, mat("wstar", (255, 200, 110), 0.8), 0.02, spin=rnd.uniform(-0.3, 0.3))


def _counter(x0, x1, sink_x=None):
    """Mueble bajo con puertas, mesada de madera y azulejos detrás."""
    xm, hw = (x0 + x1) / 2, (x1 - x0) / 2
    cube((xm, 8.15, 0.55), (hw, 0.62, 0.55), mat("kcab", CAB, 0.5), 0.1)
    n = max(1, round((x1 - x0) / 1.1))
    KC = [(255, 120, 140), (255, 210, 70), (130, 215, 120), (190, 140, 255)]
    for k in range(n):
        cx = x0 + (k + 0.5) * (x1 - x0) / n
        cube((cx, 7.5, 0.58), ((x1 - x0) / n / 2 - 0.1, 0.05, 0.4), mat("kcabdoor", CAB2, 0.6), 0.08)
        sph((cx, 7.4, 0.85), (0.1,) * 3, mat(f"kknob{k % 4}", KC[k % 4], 0.35), seg=16)
    cube((xm, 8.08, 1.16), (hw + 0.08, 0.74, 0.08), mat("ktop", (255, 180, 90), 0.45), 0.05)
    slab((xm, 8.62, 1.95), (hw, 0.03, 0.72), tiles("ksplash", WHITE, (255, 200, 215), (240, 225, 230), size=0.42, rough=0.2), 0.0)
    if sink_x is not None:  # fregadero: pileta de acero, canilla en arco y jabón
        cube((sink_x, 8.0, 1.06), (0.75, 0.45, 0.06), mat("ksteel", (205, 215, 225), 0.25), 0.04)
        cube((sink_x, 8.0, 1.08), (0.62, 0.34, 0.05), mat("ksink", (120, 135, 150), 0.3), 0.03)
        rod((sink_x, 8.55, 1.1), (sink_x, 8.55, 1.75), 0.05, mat("kchrome", (230, 235, 240), 0.15))
        rod((sink_x, 8.55, 1.75), (sink_x, 8.2, 1.62), 0.05, mat("kchrome", (230, 235, 240), 0.15))
        for s in (-1, 1):
            sph((sink_x + s * 0.32, 8.55, 1.2), (0.09,) * 3, mat("ktap", (255, 120, 120) if s < 0 else (110, 170, 255), 0.3), seg=12)
        cyl((sink_x + 1.05, 8.3, 1.3), 0.13, 0.4, mat("ksoap", (255, 160, 200), 0.3), v=20)
        cyl((sink_x + 1.05, 8.3, 1.55), 0.04, 0.12, mat("kchrome", (230, 235, 240), 0.15), v=10)
        # alfombrita delante de la pileta
        cyl((sink_x, 6.6, 0.015), 1.0, 0.03, mat("kmat", (255, 150, 170), 0.95), v=40).scale = (1.3, 0.7, 1)


def _shelves():
    """Estante sobre la mesada: frascos de colores, platos y la casita de jengibre."""
    cube((-5.6, 8.55, 3.55), (4.6, 0.35, 0.06), mat("kshelf", WHITE, 0.4), 0.03)
    for k, (dx, c, h) in enumerate([(-3.6, (255, 240, 220), 0.55), (-2.9, (255, 205, 120), 0.45), (-2.25, (210, 160, 120), 0.5),
                                    (2.4, (255, 140, 150), 0.42), (3.1, (160, 215, 140), 0.5)]):
        x = -5.6 + dx
        cyl((x, 8.55, 3.6 + h / 2), 0.24, h, mat(f"kjar{k}", c, 0.25), v=24)
        cyl((x, 8.55, 3.62 + h), 0.26, 0.08, mat(f"klid{k}", (255, 110, 110) if k % 2 else (120, 180, 255), 0.4), v=24)
    for k in range(3):  # platitos parados
        o = cyl((-5.6 - 0.9 + k * 0.32, 8.7, 3.95), 0.33, 0.04, mat("kplate", WHITE, 0.3), rot=(math.pi / 2, 0, 0), v=32)
        torus((-5.6 - 0.9 + k * 0.32, 8.67, 3.95), 0.27, 0.025, mat("kplaterim", (120, 180, 255), 0.4), rot=(math.pi / 2, 0, 0))
    if not NAVIDAD[0]:  # sin Navidad: tetera y taza
        T = mat("ktetera", (110, 190, 235), 0.3)
        sph((-5.0, 8.45, 3.98), (0.4, 0.3, 0.36), T)
        sph((-5.0, 8.45, 4.36), (0.09,) * 3, mat("kteterab", (255, 210, 80), 0.35), seg=14)
        rod((-4.7, 8.4, 3.9), (-4.35, 8.35, 4.2), 0.06, T)
        torus((-5.42, 8.45, 4.0), 0.18, 0.045, T, rot=(math.pi / 2, 0, 0))
        cyl((-4.0, 8.45, 3.78), 0.17, 0.32, mat("ktaza", (255, 150, 170), 0.35))
        torus((-3.82, 8.45, 3.78), 0.1, 0.03, mat("ktaza", (255, 150, 170), 0.35), rot=(math.pi / 2, 0, 0))
        return
    # casita de jengibre con glaseado blanco y caramelos
    gx, gy, gz = -5.6 + 0.6, 8.5, 3.61
    G = mat("gbread", (190, 115, 60), 0.6)
    cube((gx, gy, gz + 0.35), (0.42, 0.3, 0.35), G, 0.04)
    for s in (-1, 1):
        o = cube((gx + s * 0.24, gy, gz + 0.85), (0.32, 0.36, 0.04), mat("gicing", WHITE, 0.6), 0.03)
        o.rotation_euler = (0, s * 0.85, 0)
    cube((gx, gy - 0.31, gz + 0.22), (0.1, 0.02, 0.18), mat("gdoor", (130, 75, 40), 0.6), 0.02)
    for (dx, dz, c) in [(-0.25, 0.45, (255, 80, 90)), (0.25, 0.45, (110, 210, 120)), (0.0, 0.6, (255, 220, 80))]:
        sph((gx + dx, gy - 0.32, gz + dz), (0.06,) * 3, mat(f"gcandy{c}", c, 0.3), seg=12)


def _window():
    """Puerta-ventana al jardín nevado (hasta el piso): marco blanco, vidrio de cielo de invierno con copos y nieve."""
    X = VENTANA_X
    Fr = mat("kwframe", WHITE, 0.4)
    for (loc, sc) in [((X - 1.35, 8.82, 2.25), (0.12, 0.16, 2.25)), ((X + 1.35, 8.82, 2.25), (0.12, 0.16, 2.25)),
                      ((X, 8.82, 4.4), (1.47, 0.16, 0.12)), ((X, 8.82, 0.1), (1.47, 0.16, 0.1))]:
        cube(loc, sc, Fr, 0.04)
    cube((X, 8.82, 2.3), (1.25, 0.01, 2.08), mat("kglass", (200, 230, 255), 0.05, alpha=0.12), 0.0)
    _jardin(X)
    cube((X, 8.6, 2.3), (0.06, 0.06, 2.08), mat("kwframe", WHITE, 0.4), 0.02)  # parante del medio
    cube((X, 8.6, 3.05), (1.25, 0.05, 0.05), mat("kwframe", WHITE, 0.4), 0.02)
    sph((X + 0.25, 8.5, 1.9), (0.08,) * 3, mat("kbrass", (240, 190, 90), 0.3), seg=12)
    # cortinitas cortas a cuadros arriba y nieve acumulada en el marco de abajo
    for s in (-1, 1):
        o = cube((X + s * 1.05, 8.55, 4.0), (0.32, 0.06, 0.45), mat("kcurt", (255, 120, 130), 0.8), 0.08)
    rod((X - 1.6, 8.5, 4.5), (X + 1.6, 8.5, 4.5), 0.05, mat("kbrass", (240, 190, 90), 0.3))
    if not NAVIDAD[0]:
        return
    # corona navideña sobre la puerta-ventana
    torus((X, 8.62, 5.05), 0.5, 0.16, mat("kwreath", (50, 140, 80), 0.8), rot=(math.pi / 2, 0, 0))
    for k in range(8):
        a = k * math.pi / 4
        sph((X + 0.5 * math.cos(a), 8.5, 5.05 + 0.5 * math.sin(a)), (0.07,) * 3, mat("kberry", (235, 50, 60), 0.3), seg=10)
    flat([(-0.25, 0), (0.25, 0), (0, -0.3)], mat("kbow", (235, 50, 60), 0.5), (X, 8.48, 4.62), 0.04)


def _jardin(X):
    """El jardín de afuera en 3D, con los mismos pinos nevados, lomas y muñeco del escenario de nieve: se ve por
    la puerta-ventana con profundidad de verdad (cambia con cada vista), no un dibujo pegado en el vidrio."""
    antes = set(bpy.data.objects)
    if not NAVIDAD[0]:
        return _jardin_verde(X)
    Sn = mat("snowg", (236, 243, 255), 0.65)
    cube((X, 26, -0.02), (22, 16.8, 0.04), Sn, 0.0)  # piso de nieve (empieza detrás de la pared)
    for (x, y, sx, sz, c) in [(X - 10, 38, 12, 5, (225, 235, 255)), (X + 9, 40, 14, 6, (215, 228, 252)),
                              (X - 4, 24, 8, 2.2, (240, 246, 255)), (X + 6, 26, 9, 2.6, (232, 240, 255))]:
        sph((x, y, -0.6), (sx, 5, sz), mat("hill" + str(c), c, 0.8), seg=48)
    for (dx, y, sc_, g) in [(-2.2, 12.5, 0.85, (45, 150, 100)), (2.4, 14.0, 1.0, (55, 160, 95)),
                            (-0.4, 18.5, 1.25, (40, 140, 105)), (4.8, 19.5, 1.1, (50, 155, 110)),
                            (-4.6, 16.5, 1.2, (60, 165, 100)), (1.6, 24.0, 1.3, (45, 150, 100)),
                            (-7.0, 22.0, 1.4, (55, 155, 95)), (7.5, 14.5, 0.9, (65, 170, 100))]:
        S.snowy_pine(X + dx, y, sc_, g)
    # cielo de invierno y copos cayendo
    cube((X, 46, 12), (110, 0.1, 40), mat("ksky", (170, 205, 250), 0.9, emis=0.9), 0.0)
    rnd = random.Random(23)
    for _ in range(70):
        sph((X + rnd.uniform(-6, 6), rnd.uniform(9.6, 20), rnd.uniform(0.4, 6)), (rnd.uniform(0.04, 0.08),) * 3,
            mat("kflake", WHITE, 0.6, emis=0.8), seg=8)
    _luz_propia(antes)


def _pintado(name, col, luz=1.0):
    """Material del jardín: no usa las luces de adentro; el volumen sale de hacia dónde mira la superficie (arriba y a la
    izquierda, sol; abajo, sombra azulada), así los árboles se ven redondos sin que se filtre luz por la pared."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    ge, vm = nt.nodes.new("ShaderNodeNewGeometry"), nt.nodes.new("ShaderNodeVectorMath")
    vm.operation = "DOT_PRODUCT"
    vm.inputs[1].default_value = (-0.45, -0.42, 0.79)
    nt.links.new(ge.outputs["Normal"], vm.inputs[0])
    mr, cr = nt.nodes.new("ShaderNodeMapRange"), nt.nodes.new("ShaderNodeValToRGB")
    mr.inputs[1].default_value = -1.0
    nt.links.new(vm.outputs["Value"], mr.inputs[0])
    nt.links.new(mr.outputs[0], cr.inputs[0])
    el = cr.color_ramp.elements
    lin = lambda c: tuple(S.srgb2lin(max(0, min(255, v))) for v in c) + (1,)  # noqa: E731
    r, g, b = col
    el[0].position, el[0].color = 0.15, lin((r * 0.58, g * 0.66, b * 0.80))
    el[1].position, el[1].color = 1.0, lin((r * 1.12 + 26, g * 1.06 + 20, b * 1.02 + 14))
    el.new(0.62).color = lin(col)
    e, o = nt.nodes.new("ShaderNodeEmission"), nt.nodes.new("ShaderNodeOutputMaterial")
    e.inputs["Strength"].default_value = luz
    nt.links.new(cr.outputs[0], e.inputs["Color"])
    nt.links.new(e.outputs[0], o.inputs["Surface"])
    return m


def _jardin_verde(X, alto=1.0):
    """El jardín de todos los días: pasto, lomas, árboles redondos con manzanas, cerca blanca y flores. El cielo queda
    liso: las nubes que pasan las pone el motor (episodios/hogar.py)."""
    cube((X, 26, -0.02), (60, 16.8, 0.04), _pintado("jpasto", (118, 200, 100)), 0.0)
    for (x, y, sx, sz, c) in [(X - 13, 38, 15, 4.6, (150, 215, 135)), (X + 11, 37, 16, 5.4, (132, 206, 124)), (X + 32, 38, 15, 4.8, (145, 212, 130)),
                              (X - 4, 28, 9, 2.4, (126, 205, 108)), (X + 9, 29, 10, 2.7, (138, 212, 116))]:
        sph((x, y, -0.6), (sx, 5, sz * (0.55 + 0.45 * alto)), _pintado("jloma" + str(c), c), seg=64)
    rnd = random.Random(8)
    for (dx, y, k, c) in [(-3.0, 15.0, 1.0, (84, 180, 92)), (3.3, 17.0, 1.2, (110, 196, 88)), (-7.4, 20.0, 1.4, (70, 170, 105)),
                          (8.4, 16.0, 1.1, (98, 190, 96)), (0.1, 25.0, 1.15, (130, 200, 96)), (14.5, 19.0, 1.3, (80, 178, 100))]:
        k *= alto  # desde una ventana alta solo se ven las copas
        x = X + dx
        cyl((x, y, 0.8 * k), 0.2 * k, 1.6 * k, _pintado("jtronco", (168, 112, 76)), v=16)
        C = _pintado(f"jcopa{c}", c)
        for (a, b, h, r_) in [(0, 0, 2.55, 0.95), (-0.68, 0.1, 2.05, 0.7), (0.68, 0.1, 2.1, 0.7), (-0.38, -0.35, 2.75, 0.58), (0.42, -0.35, 2.7, 0.6),
                              (0.02, -0.5, 2.1, 0.68), (0.05, -0.1, 3.15, 0.55)]:
            sph((x + a * k, y + b * k, h * k), (r_ * k,) * 3, C, seg=32)
        for (a, h) in [(-0.5, 2.25), (0.3, 2.65), (0.62, 2.0), (-0.15, 1.95), (-0.35, 2.85)]:
            sph((x + a * k, y - 1.02 * k, h * k), (0.1 * k,) * 3, _pintado("jmanzana", (236, 72, 76)), seg=14)
    for k in range(-14, 24):
        cube((X + k * 0.62, 12.6, 0.45), (0.13, 0.04, 0.45), _pintado("jcerca", (244, 246, 250)), 0.05)
    for h in (0.3, 0.66):
        cube((X + 3, 12.66, h), (12.0, 0.03, 0.06), _pintado("jcerca", (244, 246, 250)), 0.02)
    FC = [(255, 110, 150), (255, 215, 80), (190, 140, 255), (255, 150, 80)]
    for k in range(34):
        x, y = X + rnd.uniform(-4, 6), rnd.uniform(10.0, 12.1)
        rod((x, y, 0), (x, y, 0.32), 0.025, _pintado("jtallo", (70, 170, 80)), v=6)
        sph((x, y, 0.38), (0.12, 0.12, 0.1), _pintado(f"jflor{k % 4}", FC[k % 4]), seg=12)
    m = _pintado("jcielo", (140, 205, 252))
    rp = next(n for n in m.node_tree.nodes if n.type == "VALTORGB").color_ramp
    for e in rp.elements:
        e.color = tuple(S.srgb2lin(v) for v in (140, 205, 252)) + (1,)
    cube((X, 46, 12), (110, 0.1, 40), m, 0.0)


def _luz_propia(antes):
    # sin luz propia afuera: en EEVEE una luz fuerte detrás de la pared se filtra y deja una trama de cuadritos
    # en su lugar, todo lo de afuera tiene un poco de luz propia (día nublado de invierno), con materiales copiados
    # para no iluminar las cosas de adentro que comparten material
    copias = {}
    for o in set(bpy.data.objects) - antes:
        for sl in getattr(o, "material_slots", []):
            m = sl.material
            if m is None or m.name.startswith("ksky") or m.name.startswith("kflake"):
                continue
            if m.name not in copias:
                c = m.copy()
                c.name = m.name + "_afuera"
                b = c.node_tree.nodes.get("Principled BSDF")
                if b is not None:
                    col = b.inputs["Base Color"].default_value
                    b.inputs["Emission Color"].default_value = (col[0], col[1], col[2], 1)
                    b.inputs["Emission Strength"].default_value = 0.55
                copias[m.name] = c
            sl.material = copias[m.name]


def _oven():
    """Cocina con horno: cuerpo crema, hornallas, puerta con vidrio y luz naranja adentro, manija y 3 perillas
    (la del medio, ROJA y grande: la que gira Toto). Campana arriba y mesada chiquita al lado."""
    X = HORNO_X
    C = mat("koven", (240, 80, 85), 0.35)
    cube((X, 8.1, 0.62), (1.1, 0.66, 0.62), C, 0.12)
    cube((X, 8.1, 1.27), (1.12, 0.68, 0.04), mat("kstovetop", (70, 70, 80), 0.3), 0.02)
    for (dx, dy) in [(-0.5, -0.25), (0.5, -0.25), (-0.5, 0.3), (0.5, 0.3)]:
        torus((X + dx, 8.1 + dy, 1.32), 0.2, 0.03, mat("kburner", (40, 40, 45), 0.4))
    cube((X, 8.6, 1.55), (1.1, 0.12, 0.25), C, 0.04)  # panel de atrás
    # puerta del horno con vidrio iluminado
    cube((X, 7.42, 0.6), (0.98, 0.04, 0.48), mat("kovendoor", (255, 235, 220), 0.35), 0.04)
    cube((X, 7.39, 0.58), (0.7, 0.02, 0.3), mat("kovenglass", (255, 150, 60), 0.2, emis=1.6), 0.03)
    rod((X - 0.7, 7.3, 1.0), (X + 0.7, 7.3, 1.0), 0.045, mat("kchrome", (230, 235, 240), 0.15))
    for s in (-1, 1):
        rod((X + s * 0.6, 7.42, 1.0), (X + s * 0.6, 7.3, 1.0), 0.035, mat("kchrome", (230, 235, 240), 0.15))
    # perillas en el frente de arriba: la del medio roja y grande
    for (dx, r, c) in [(-0.7, 0.09, (255, 255, 255)), (0.0, 0.15, (255, 210, 60)), (0.7, 0.09, (255, 255, 255))]:
        cyl((X + dx, 7.4, 1.16), r, 0.08, mat(f"kknob{c}", c, 0.3), rot=(math.pi / 2, 0, 0), v=24)
        cube((X + dx, 7.34, 1.16 + r * 0.45), (0.015, 0.02, r * 0.45), mat("kknobline", WHITE, 0.3), 0.005)
    # pies
    for s in (-1, 1):
        cyl((X + s * 0.95, 7.6, 0.03), 0.06, 0.06, mat("kfoot", (60, 60, 65), 0.5))
    # campana extractora cobre y luz cálida
    cone((X, 8.3, 4.1), 1.25, 0.35, 0.9, mat("khood", (230, 140, 80), 0.3))
    cube((X, 8.55, 5.3), (0.35, 0.3, 0.9), mat("khood", (230, 140, 80), 0.3), 0.04)
    # mesadita al lado del horno con frasco de cucharas y flor de Pascua
    cube((9.75, 8.15, 0.52), (0.95, 0.62, 0.5), mat("kcab", CAB, 0.5), 0.04)
    cube((9.75, 7.5, 0.55), (0.82, 0.04, 0.38), mat("kcabdoor", CAB2, 0.5), 0.05)
    cube((9.75, 8.08, 1.07), (1.0, 0.72, 0.06), mat("ktop", WOOD, 0.45), 0.03)
    cyl((9.5, 8.3, 1.35), 0.2, 0.5, mat("kutjar", (255, 200, 90), 0.4), v=24)
    for k, a in enumerate((-0.25, 0.0, 0.25)):
        rod((9.5, 8.3, 1.5), (9.5 + a, 8.3 + 0.05 * k, 2.05), 0.03, mat("kspoon", (200, 140, 90), 0.5), v=8)
        sph((9.5 + a * 1.05, 8.3 + 0.05 * k, 2.1), (0.08, 0.05, 0.1), mat("kspoon", (200, 140, 90), 0.5), seg=10)
    S.cone((10.1, 8.3, 1.3), 0.22, 0.28, 0.4, mat("kpotp", (240, 240, 240), 0.5))
    if not NAVIDAD[0]:  # hierbas verdes en la maceta y una olla en el fuego (el vapor lo pone el motor)
        for k in range(9):
            a = k * 2.4
            sph((10.1 + 0.16 * math.cos(a), 8.3 + 0.16 * math.sin(a), 1.62 + 0.05 * (k % 3)), (0.13, 0.13, 0.15),
                mat("khierba", (95, 195, 100), 0.7), seg=12)
        P = mat("kolla", (90, 160, 235), 0.3)
        cyl((X - 0.45, 7.95, 1.58), 0.38, 0.46, P, v=40)
        torus((X - 0.45, 7.95, 1.81), 0.38, 0.035, mat("kchrome", (230, 235, 240), 0.15))
        cyl((X - 0.45, 7.95, 1.79), 0.35, 0.03, mat("ksopa", (255, 170, 70), 0.4), v=40)
        for s in (-1, 1):
            torus((X - 0.45 + s * 0.44, 7.95, 1.68), 0.1, 0.03, P)
        return
    for k in range(7):  # flor de Pascua: hojas rojas en estrella
        a = k * 2 * math.pi / 7
        o = sph((10.1 + 0.22 * math.cos(a), 8.3 + 0.22 * math.sin(a), 1.6), (0.24, 0.09, 0.03), mat("kpoins", (225, 40, 55), 0.6), seg=12)
        o.rotation_euler = (0.35, 0, a)
    sph((10.1, 8.3, 1.62), (0.07,) * 3, mat("kpoinc", (255, 220, 70), 0.4), seg=10)


def _fridge():
    X, Y = HELADERA["x"], HELADERA["y"]
    F = mat("kfridge", (150, 220, 190), 0.35)
    cube((X, Y, 1.75), (0.75, 1.05, 1.75), F, 0.25)
    cube((X - 0.77, Y, 2.65), (0.02, 1.0, 0.02), mat("kfline", (110, 185, 155), 0.4), 0.005)  # unión de las puertas
    for z0, z1 in ((0.4, 2.4), (2.9, 3.3)):
        rod((X - 0.82, Y - 0.75, z0), (X - 0.82, Y - 0.75, z1), 0.05, mat("kchrome", (230, 235, 240), 0.15))
    for (dy, dz, c) in [(0.3, 3.0, (255, 220, 80)), (0.0, 1.7, (120, 190, 255)), (0.45, 1.3, (130, 215, 120)),
                        (-0.2, 2.1, (255, 255, 255))]:
        o = star((0, 0, 0), 0.13, mat(f"kmag{c}", c, 0.4), 0.04)
        o.location = (X - 0.79, Y + dy, dz)
        o.rotation_euler = (0, 0, -math.pi / 2)
    # dibujito pegado con un imán (Bombolín y Toto)
    o = cube((X - 0.79, Y + 0.35, 2.3), (0.01, 0.32, 0.4), mat("kpaper", (255, 255, 248), 0.9), 0.005)
    sph((X - 0.8, Y + 0.25, 2.2), (0.01, 0.12, 0.15), mat("kdrawg", (140, 225, 190), 0.6), seg=12)
    sph((X - 0.8, Y + 0.5, 2.15), (0.01, 0.12, 0.12), mat("kdrawo", (255, 150, 60), 0.6), seg=12)


def _left_wall():
    x, y, facing = -10.72, 1.2, 1
    col = (120, 200, 160)
    w, h = 1.9, 3.7
    fx = x + facing * 0.06
    cube((x, y, h / 2 + 0.1), (0.12, w / 2 + 0.22, h / 2 + 0.2), mat("kdoorframe", WHITE, 0.4), 0.05)
    cube((fx, y, h / 2), (0.1, w / 2, h / 2), mat("kdoor", col, 0.5), 0.05)
    for dz in (0.9, 2.4):
        cube((fx + 0.08, y, dz), (0.04, w / 2 - 0.25, 0.55), mat("kdoorp", (145, 220, 180), 0.5), 0.04)
    sph((fx + 0.16, y - (w / 2 - 0.25), 1.75), (0.11,) * 3, mat("kbrass", (240, 190, 90), 0.3))
    if not NAVIDAD[0]:
        e = star((0, 0, 0), 0.32, mat("doorstar", (255, 220, 90), 0.4), 0.05)
        e.location, e.rotation_euler = (fx + 0.13, y, 3.2), (0, 0, math.pi / 2)
    o = None if not NAVIDAD[0] else torus((fx + 0.15, y, 2.9), 0.42, 0.13, mat("kwreath", (50, 140, 80), 0.8), rot=(0, math.pi / 2, 0))
    for k in range(8 if NAVIDAD[0] else 0):
        a = k * math.pi / 4
        sph((fx + 0.27, y + 0.42 * math.cos(a), 2.9 + 0.42 * math.sin(a)), (0.065,) * 3, mat("kberry", (235, 50, 60), 0.3), seg=10)
    # reloj de pared grande (amarillo) y ollas colgadas
    cyl((-10.68, -2.4, 4.6), 0.75, 0.12, mat("kclock", (255, 210, 80), 0.4), rot=(0, math.pi / 2, 0), v=48)
    cyl((-10.6, -2.4, 4.6), 0.62, 0.04, mat("kclockface", WHITE, 0.5), rot=(0, math.pi / 2, 0), v=48)
    if NAVIDAD[0]:
        rod((-10.55, -2.4, 4.6), (-10.55, -2.4, 5.05), 0.035, mat("kclockh", (60, 60, 70), 0.4), v=8)
        rod((-10.55, -2.4, 4.6), (-10.55, -2.1, 4.6), 0.035, mat("kclockh", (60, 60, 70), 0.4), v=8)
    else:  # las agujas las mueve el motor (hogar.py); puntitos de las horas
        for k in range(12):
            a = k * math.pi / 6
            sph((-10.57, -2.4 + 0.5 * math.sin(a), 4.6 + 0.5 * math.cos(a)), (0.05 if k % 3 == 0 else 0.028,) * 3,
                mat("kclockp" + str(k % 3 == 0), (235, 85, 100) if k % 3 == 0 else (150, 140, 150), 0.4), seg=12)
    rod((-10.6, -5.2, 5.2), (-10.6, -3.6, 5.2), 0.04, mat("kchrome", (230, 235, 240), 0.15))
    for k, c in enumerate([(235, 90, 80), (90, 160, 230), (240, 180, 70)]):
        yy = -5.0 + k * 0.6
        rod((-10.6, yy, 5.2), (-10.6, yy, 4.75), 0.015, mat("kchrome", (230, 235, 240), 0.15), v=6)
        cyl((-10.45, yy, 4.45), 0.26, 0.4, mat(f"kpot{k}", c, 0.35), rot=(0, math.pi / 2, 0), v=24)
    # mesada en la pared izquierda (de la puerta hacia el fondo, unida a la del fondo)
    cube((-10.15, 5.2, 0.52), (0.62, 2.0, 0.5), mat("kcab", CAB, 0.5), 0.04)
    cube((-10.1, 5.2, 1.07), (0.72, 2.06, 0.06), mat("ktop", WOOD, 0.45), 0.03)
    for k in range(2):
        cube((-9.5, 4.2 + k * 2.0, 0.55), (0.04, 0.9, 0.38), mat("kcabdoor", CAB2, 0.5), 0.05)
    # tarro de galletas y paño
    cyl((-10.1, 4.2, 1.45), 0.32, 0.7, mat("kcookiejar", (240, 250, 255), 0.15, alpha=0.6), v=32)
    cyl((-10.1, 4.2, 1.85), 0.34, 0.1, mat("kjarlid", (255, 110, 110), 0.4), v=32)
    for k in range(5):
        cyl((-10.1 + 0.12 * math.cos(k), 4.2 + 0.12 * math.sin(k), 1.25 + k * 0.08), 0.13, 0.04,
            mat("kcookie", (215, 150, 80), 0.6), v=16)


def _gingham(name, plane, size=0.26):
    """Mantel vichy de verdad: rojo donde se cruzan dos franjas, rosado donde hay una, blanco donde no hay."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.85
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep.inputs[0])
    if plane == "wall":
        add = nt.nodes.new("ShaderNodeMath"); add.operation = "ADD"
        nt.links.new(sep.outputs[0], add.inputs[0]); nt.links.new(sep.outputs[1], add.inputs[1])
        ejes = (add.outputs[0], sep.outputs[2])
    else:
        ejes = (sep.outputs[0], sep.outputs[1])
    banda = []
    for e in ejes:
        d = nt.nodes.new("ShaderNodeMath"); d.operation = "DIVIDE"; d.inputs[1].default_value = 2 * size
        nt.links.new(e, d.inputs[0])
        f = nt.nodes.new("ShaderNodeMath"); f.operation = "FRACT"
        nt.links.new(d.outputs[0], f.inputs[0])
        lt = nt.nodes.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = 0.5
        nt.links.new(f.outputs[0], lt.inputs[0])
        banda.append(lt.outputs[0])
    sm = nt.nodes.new("ShaderNodeMath"); sm.operation = "ADD"
    nt.links.new(banda[0], sm.inputs[0]); nt.links.new(banda[1], sm.inputs[1])
    hf = nt.nodes.new("ShaderNodeMath"); hf.operation = "MULTIPLY"; hf.inputs[1].default_value = 0.5
    nt.links.new(sm.outputs[0], hf.inputs[0])
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.interpolation = "CONSTANT"
    el = cr.color_ramp.elements
    el[0].position = 0.0; el[0].color = tuple(S.srgb2lin(c) for c in (255, 252, 248)) + (1,)
    el[1].position = 0.75; el[1].color = tuple(S.srgb2lin(c) for c in (205, 25, 40)) + (1,)
    mid = el.new(0.25); mid.color = tuple(S.srgb2lin(c) for c in (238, 120, 128)) + (1,)
    nt.links.new(hf.outputs[0], cr.inputs[0])
    nt.links.new(cr.outputs[0], b.inputs["Base Color"])
    return m


def _table():
    """Mesa con mantel a cuadros rojo y blanco que cuelga hasta 0,32 del piso (debajo se esconde Jengibrito)."""
    x, y, hx, hy, top = MESA["x"], MESA["y"], MESA["hx"], MESA["hy"], MESA["alto"]
    T = _gingham("kcloth", "floor")
    TW = _gingham("kclothw", "wall")
    slab((x, y, top - 0.03), (hx + 0.12, hy + 0.12, 0.03), T, 0.02)
    sk = 0.32  # el mantel termina a esta altura del piso
    h = (top - sk) / 2
    slab((x, y - hy - 0.12, sk + h), (hx + 0.12, 0.02, h), TW, 0.0)
    slab((x, y + hy + 0.12, sk + h), (hx + 0.12, 0.02, h), TW, 0.0)
    for s in (-1, 1):
        slab((x + s * (hx + 0.12), y, sk + h), (0.02, hy + 0.12, h), TW, 0.0)
    # borde con puntilla blanca (bolitas) para que el mantel se lea en la TV
    for k in range(int((2 * hx + 0.24) / 0.22)):
        sph((x - hx - 0.12 + 0.11 + k * 0.22, y - hy - 0.15, sk + 0.02), (0.06,) * 3, mat("klace", WHITE, 0.7), seg=8)
    for s in (-1, 1):  # patas (se ven abajo del mantel)
        for t in (-1, 1):
            cyl((x + s * (hx - 0.2), y + t * (hy - 0.2), sk / 2), 0.09, sk, mat("kleg", WOOD, 0.45), v=16)
    # lámpara colgante sobre la mesa
    rod((x, y, 9.0), (x, y, 5.6), 0.02, mat("kwire", (60, 60, 60), 0.5), v=6)
    cone((x, y, 5.3), 0.75, 0.15, 0.6, mat("kshade", (255, 200, 90), 0.5, emis=0.25))
    sph((x, y, 5.05), (0.2,) * 3, mat("kbulb", (255, 240, 200), 0.3, emis=3.0), seg=16)
    # banquitos en las puntas (no tapan el frente)
    for s in (-1, 1):
        cyl((x + s * 2.7, y + 0.6, 0.3), 0.36, 0.6, mat(f"kstool{s}", (255, 200, 80) if s < 0 else (150, 215, 140), 0.5), v=32)


def _xmas():
    BC = [(255, 110, 140), (255, 210, 70), (110, 190, 255), (130, 215, 120), (190, 140, 255)]
    S.bunting(-10.5, 10.5, 6.8, 8.6, 0.2, BC, n=24, size=0.38)  # la guirnalda de banderines de toda la casa
    S.potted_plant(9.7, 5.9, 0, 1.2, pot=(255, 255, 255), leaf=(70, 180, 90), seed=6)
    S.potted_plant(-1.0, 8.2, 1.24, 0.42, pot=(255, 160, 90), leaf=(90, 190, 90))  # plantita en la mesada
    if not NAVIDAD[0]:
        return
    LC = [(255, 80, 80), (255, 215, 70), (90, 180, 255), (120, 230, 120), (255, 130, 220)]
    pts = [(-10.6, 8.6, 7.8), (-6.0, 8.6, 7.8), (-1.6, 8.6, 7.8), (1.0, 8.6, 7.6), (4.2, 8.6, 7.6), (6.4, 8.6, 7.8), (10.6, 8.6, 7.8)]
    for a, b in zip(pts, pts[1:]):
        S.light_string(a, b, 0.4, 10, LC)
    for zz in (6.6,):
        S.light_string((-10.8, -3.0, zz), (-10.8, 7.8, zz), 0.45, 14, LC)
        S.light_string((10.8, -3.0, zz), (10.8, 7.8, zz), 0.45, 14, LC)
    # medias colgadas en la campana del horno
    for k, c in enumerate([(235, 50, 60), (60, 170, 90), (90, 150, 240)]):
        xx = HORNO_X - 0.7 + k * 0.7
        cube((xx, 7.75, 3.25), (0.17, 0.08, 0.32), mat(f"ksock{k}", c, 0.8), 0.06)
        cube((xx + 0.1, 7.75, 2.95), (0.22, 0.08, 0.1), mat(f"ksock{k}", c, 0.8), 0.06)
        cube((xx, 7.73, 3.55), (0.2, 0.09, 0.08), mat("ksocktop", WHITE, 0.9), 0.04)


def cocina_build():
    _floor()
    _walls()
    _counter(-10.6, -0.4, sink_x=FREG_X)
    _shelves()
    _window()
    _oven()
    _fridge()
    _left_wall()
    _table()
    _xmas()
    # luz: la de siempre de los interiores + un brillo cálido del horno y de la lámpara de la mesa
    S.area_light((0, 2, 9), 1100, 10)
    S.area_light((0, 3, 15), 900, 12, (1, 0.97, 0.9))
    S.area_light((0, -6, 5), 500, 8, (1, 0.95, 0.85)).rotation_euler = (math.radians(70), 0, 0)
    S.point((HORNO_X, 6.9, 0.7), 60, (255, 150, 70), 0.4, shadow=False)
    S.point((MESA["x"], MESA["y"], 4.6), 140, (255, 220, 160), 0.6, shadow=False)


def R(*p):
    return [list(map(float, q)) for q in p]


TEMA = dict(
    build=cocina_build, sun="room", near=0.1, far=40.0,
    vistas={
        "general": dict(loc=(0, -10, 2.2), target=(0, 6, 1.3), lens=32),
        # la pileta, la puerta y la mesada de la izquierda
        "izq": dict(loc=(3.6, -8.2, 2.6), target=(-7.2, 4.6, 1.5), lens=32),
        # el horno y la heladera
        "der": dict(loc=(-2.4, -6.4, 2.4), target=(7.8, 5.2, 1.3), lens=32),
        # la mesa de cerca y desde arriba (amasar, recortar, pintar: se ve lo que hay sobre la mesa)
        "detalle": dict(loc=(0.0, 0.0, 2.45), target=(0.0, 4.2, 1.25), lens=26),
        # la puerta-ventana al jardín nevado (Copito, la magia que entra)
        "ventana": dict(loc=(-0.6, 4.3, 1.5), target=(2.6, 8.6, 1.85), lens=18),
        # cámara baja a la altura de Jengibrito (la persecución)
        "piso": dict(loc=(0.0, -3.0, 0.55), target=(0.0, 6.0, 0.9), lens=26),
    },
    caminable=R((-10.5, -6), (10.5, -6), (10.5, 7.25), (8.6, 7.25), (8.6, 7.1), (6.2, 7.1), (6.2, 7.25), (4.1, 7.25),
                (4.1, 8.4), (1.1, 8.4), (1.1, 7.25), (-0.4, 7.25), (-0.4, 7.25), (-9.45, 7.25), (-9.45, 3.1), (-10.5, 3.1)),
    obstaculos=[dict(rect=[MESA["x"] - MESA["hx"] - 0.15, MESA["y"] - MESA["hy"] - 0.15,
                           MESA["x"] + MESA["hx"] + 0.15, MESA["y"] + MESA["hy"] + 0.15], nombre="mesa", alto=MESA["alto"]),
                dict(rect=[HELADERA["x"] - 0.8, HELADERA["y"] - 1.1, 10.8, HELADERA["y"] + 1.1], nombre="heladera"),
                dict(c=[9.7, 5.9], r=0.9, nombre="planta"),
                dict(c=[MESA["x"] - 2.7, MESA["y"] + 0.6], r=0.4, nombre="banquito", alto=0.6),
                dict(c=[MESA["x"] + 2.7, MESA["y"] + 0.6], r=0.4, nombre="banquito", alto=0.6)],
    lugares={"centro": (0, 0.4), "frente": (0, -2.6), "izquierda": (-4.5, 0.5), "derecha": (4.5, 0.5), "fondo": (0, 6.4),
             "mesa": (0, 0.6), "mesa_izq": (-2.4, 1.0), "mesa_der": (2.4, 1.0), "detras_mesa": (0, 4.7),
             "detras_mesa_izq": (-1.4, 4.7), "detras_mesa_der": (1.4, 4.7), "bajo_mesa": (0.0, 2.7),
             "fregadero": (FREG_X, 6.8), "pileta": (FREG_X, 6.8), "horno": (HORNO_X, 6.5), "junto_horno": (5.6, 6.3),
             "ventana": (VENTANA_X, 7.9), "junto_ventana": (VENTANA_X - 1.5, 6.9), "puerta": (-9.6, 1.2),
             "heladera": (8.6, 3.4), "tarro": (-8.8, 4.2), "reloj": (-9.2, -2.4),
             "sobre_mesa": (0.4, 2.5)},
    lugares_z={"sobre_mesa": MESA["alto"]},
)


def cocina_dia_build():
    NAVIDAD[0] = False
    try:
        cocina_build()
    finally:
        NAVIDAD[0] = True


TEMA_DIA = dict(TEMA, build=cocina_dia_build)

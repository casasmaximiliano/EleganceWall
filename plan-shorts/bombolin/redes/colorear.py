"""Dibujos para colorear de los personajes: el modelo 3D con materiales blancos y líneas negras (Freestyle de Blender),
armado en una hoja A4 vertical (2480x3508, 300 ppp) con título y logo.
Uso: python3 colorear.py CARPETA_SALIDA [PIPO TOTO LULA ZUMBI ABU]"""
import os, sys
OUT = sys.argv[1]
QUIENES = sys.argv[2:] or ["PIPO", "TOTO", "LULA", "ZUMBI", "ABU"]
sys.argv = [sys.argv[0], os.path.join(OUT, "_tmp")]
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "3d"))
import bpy
import modelos as M
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
F700 = os.path.join(RAIZ, "branding", "fonts", "fredoka-latin-700-normal.woff")
NOMBRE = {"PIPO": "Bombolín", "TOTO": "Toto", "LULA": "Lula", "ZUMBI": "Zumbi", "ABU": "Abu Tortu"}
ARMAR = {"PIPO": lambda: M.bombolin(0, 0), "TOTO": lambda: M.toto(0, 0), "LULA": lambda: M.lula(0, 0, "happy"),
         "ZUMBI": lambda: M.zumbi(0, 0, 0), "ABU": lambda: M.abu(0, 0)}


def a_ids(sc, px=2400):
    """Cada pieza del modelo con un color plano propio (sin luz ni suavizado): las líneas salen después donde se
    tocan dos piezas, así aparecen también la panza, el hocico, los ojos y las zapatillas."""
    import random
    rnd = random.Random(7)
    for o in sc.objects:
        for md in list(getattr(o, "modifiers", [])):
            if md.type == "DISPLACE":
                o.modifiers.remove(md)
        if o.type == "LIGHT" or "rainbow" in o.name:  # el arcoíris de Lula parecía patas a rayas
            o.hide_render = True
    oscuros = set()
    for o in sc.objects:
        if o.type != "MESH" or not o.material_slots:
            continue
        m0 = o.material_slots[0].material
        if m0 and m0.name.startswith("beestripes"):  # rayas de Zumbi: dos colores planos para que salga el borde
            nt = m0.node_tree
            ramp = [n for n in nt.nodes if n.type == "VALTORGB"][0]
            ramp.color_ramp.elements[0].color = (0.9, 0.7, 0.2, 1)
            ramp.color_ramp.elements[1].color = (0.3, 0.6, 0.9, 1)
            e = nt.nodes.new("ShaderNodeEmission")
            nt.links.new(ramp.outputs["Color"], e.inputs[0])
            out = [n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"][0]
            nt.links.new(e.outputs[0], out.inputs[0])
            continue
        b = m0.node_tree.nodes.get("Principled BSDF") if m0 else None
        c = b.inputs["Base Color"].default_value if b else (1, 1, 1, 1)
        oscuro = (0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]) < 0.03 and "glint" not in m0.name
        m = bpy.data.materials.new("id_" + o.name)
        nt = m.node_tree
        for n in list(nt.nodes):
            nt.nodes.remove(n)
        e = nt.nodes.new("ShaderNodeEmission")
        col = (0, 0, 0) if oscuro else (rnd.uniform(0.05, 0.95), rnd.uniform(0.05, 0.95), rnd.uniform(0.05, 0.95))
        e.inputs[0].default_value = col + (1,)
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        nt.links.new(e.outputs[0], out.inputs[0])
        for sl in o.material_slots:
            sl.material = m
    sc.render.film_transparent = False
    sc.world.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1)
    sc.world.node_tree.nodes["Background"].inputs[1].default_value = 1.0
    sc.view_settings.exposure = 0.0
    sc.render.resolution_x = sc.render.resolution_y = px
    sc.render.image_settings.color_mode = "RGB"
    sc.render.filter_size = 0.0
    sc.render.dither_intensity = 0.0
    sc.eevee.taa_render_samples = 1


def lineas(png_ids, dst, grosor=7):
    import numpy as np
    from PIL import ImageFilter
    a = np.asarray(Image.open(png_ids).convert("RGB")).astype(np.int32)
    borde = np.zeros(a.shape[:2], bool)  # con tolerancia: el render puede tener un poquito de ruido
    borde[:, 1:] |= np.abs(a[:, 1:] - a[:, :-1]).sum(-1) > 24
    borde[1:, :] |= np.abs(a[1:, :] - a[:-1, :]).sum(-1) > 24
    negro = a.sum(-1) < 30
    im = Image.fromarray(np.where(borde, 0, 255).astype(np.uint8))
    im = im.filter(ImageFilter.MinFilter(grosor))  # engrosar la línea
    im = Image.fromarray(np.minimum(np.asarray(im), np.where(negro, 0, 255)).astype(np.uint8))
    im = im.filter(ImageFilter.GaussianBlur(1.6)).point(lambda v: 0 if v < 110 else (255 if v > 200 else int((v - 110) * 255 / 90)))
    im.save(dst)


def hoja(png, quien, dst):
    W, H = 2480, 3508
    pg = Image.new("RGB", (W, H), "white")
    fig = Image.open(png).convert("L")
    bb = Image.eval(fig, lambda v: 255 - v).getbbox()
    fig = fig.crop(bb)
    k = min((W - 300) / fig.width, (H - 1100) / fig.height)
    fig = fig.resize((int(fig.width * k), int(fig.height * k)), Image.LANCZOS)
    pg.paste(fig, ((W - fig.width) // 2, 620 + (H - 1100 - fig.height) // 2))
    d = ImageDraw.Draw(pg)
    f = ImageFont.truetype(F700, 190)
    # título con letras huecas (también para colorear)
    d.text((W // 2, 330), f"¡Colorea a {NOMBRE[quien]}!", font=f, fill="white", stroke_width=9, stroke_fill="black", anchor="mm")
    f2 = ImageFont.truetype(F700, 70)
    d.text((W // 2, H - 200), "Bombolín y sus amigos · YouTube", font=f2, fill=(60, 60, 60), anchor="mm")
    pg.save(dst, dpi=(300, 300), quality=95)


if __name__ == "__main__":
    os.makedirs(os.path.join(OUT, "_tmp"), exist_ok=True)
    for q in QUIENES:
        M._mats.clear()
        sc = ARMAR[q]()
        a_ids(sc)
        pid = os.path.join(OUT, "_tmp", f"{q}_ids.png")
        M.render(sc, pid)
        p = os.path.join(OUT, "_tmp", f"{q}_linea.png")
        lineas(pid, p)
        hoja(p, q, os.path.join(OUT, f"Colorear_{NOMBRE[q].replace(' ', '_').replace('í', 'i')}.jpg"))
        print("OK", q, flush=True)

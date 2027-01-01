"""Caras con emoción de los cinco de siempre CUANDO GIRAN (1/1/2027): hasta hoy solo existían de frente, y al girar 24° ya volvían a la
sonrisa aunque la escena pidiera tristeza o miedo. Mismas pasadas que perfiles.py; solo cambia la cara.
Uso: BOMBOLIN_HD=160 python3 caras_lado.py CARPETA_RIG TOTO leve,tres4,perfil risa,miedo,sorpresa,triste,enojo,verguenza     (saltea lo que ya existe)
Archivos en CARPETA_RIG/<PERSONAJE>/<costado>/: head_<cara>_m_c.png (Bombolín, Abu) | body_<cara>_m_c.png (Toto, Zumbi, Lula) y eyes_mask_enojo.png."""
import os
import shutil
import sys

rig, who, orients, emos = sys.argv[1:5]
sys.argv = [sys.argv[0], rig, who, "--orient", orients]
import perfiles as F  # noqa: E402
from mathutils import Vector  # noqa: E402
from PIL import Image  # noqa: E402

P = F.P
P.M.GRITO = (0.72, 0.3) if who == "PIPO" else (1.0, 0.0)
hset = P.HEAD.get(who, set())
head = bool(F.CHAR[who].get("sep_head"))
iris = lambda o: F.base(o) in P.IRIS and o.name not in F.FIJO  # noqa: E731
mov = lambda o: F.mov_kind(who, o) is not None  # noqa: E731
foot = lambda o: F.is_foot(who, o)  # noqa: E731


def caja(sc, margen=34):
    """Recuadro de la cara (px de 900): ojos, boca y cachetes, con margen."""
    x, y = [], []
    for o in F.geo():
        if F.base(o) in F.FACE_EYES | F.FACE_MOUTH:
            for v in o.bound_box:
                u, w = F.px(sc, o.matrix_world @ Vector(v))
                x.append(u), y.append(w)
    return max(0, int(min(x)) - margen), max(0, int(min(y)) - margen), min(900, int(max(x)) + margen), min(900, int(max(y)) + margen)


def bajo_ojos(sc):
    """Dónde terminan los ojos (px de 900)."""
    return max(F.px(sc, o.matrix_world @ Vector(v))[1] for o in F.geo() if F.base(o) == "eyew" for v in o.bound_box)


def cara(sc, p, neutra, *a, **k):
    """Dibuja solo el recuadro de la cara y lo pega sobre la capa neutra ya hecha (el resto es idéntico): cinco veces más rápido."""
    b, r = caja(sc), sc.render
    r.use_border, r.use_crop_to_border = True, False
    r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = b[0] / 900, b[2] / 900, 1 - b[3] / 900, 1 - b[1] / 900
    d, f = os.path.split(p)
    t = os.path.join(d, "_t_" + f)
    F.render_pass(sc, t, *a, **k)
    r.use_border = False
    for c in ("hd", ""):
        im, ne = (Image.open(os.path.join(d, c, n)).convert("RGBA") for n in ("_t_" + f, neutra))
        e = im.width / 900
        q = tuple(int(round(v * e)) + m for v, m in zip(b, (3, 3, -3, -3)))
        ne.paste(im.crop(q), q[:2])
        ne.save(os.path.join(d, c, f + ".tmp.png"))
        os.replace(os.path.join(d, c, f + ".tmp.png"), os.path.join(d, c, f))
        os.remove(os.path.join(d, c, "_t_" + f))


for ori in orients.split(","):
    d = os.path.join(rig, who, ori)
    for e in emos.split(","):
        for m in (0, 1):
            for c in ((1,) if e == "risa" else (0,)):
                p = os.path.join(d, f"{'head' if head else 'body'}_{e}_m{m}_c{c}.png")
                mk = os.path.join(d, "eyes_mask_enojo.png") if e == "enojo" and m == 0 and c == 0 else None
                if os.path.exists(p) and (not mk or os.path.exists(mk)):
                    continue
                P.M.EMO = e
                sc = F.scene(who, ori, m, c, "happy" if e == "risa" else ("calm" if who == "LULA" else None))
                near, _ = F.ojo_cercano(sc)
                if head:
                    cara(sc, p, f"head_m{m}_c{c}.png", lambda o: F.base(o) in hset or o.name in F.FIJO, holdout=lambda o: not iris(o) and not mov(o) and not foot(o))
                else:
                    cara(sc, p, f"body_{'calm_' if who == 'LULA' else ''}m{m}_c{c}.png", lambda o: not iris(o) and not mov(o) and not foot(o), shadow=mov)
                if mk:
                    wn = {w.name for w in near}
                    F.render_pass(sc, mk, lambda o: o.name in wn, holdout=lambda o: not iris(o))
                if e == "risa":  # siempre con los ojos cerrados
                    for a in (p, os.path.join(d, "hd", os.path.basename(p))):
                        if os.path.exists(a):
                            shutil.copy(a, a.replace("_c1", "_c0"))
                else:  # parpadeo: los ojos cerrados de la neutra con la boca de esta cara
                    for h in ("hd", ""):
                        q = os.path.join(d, h, os.path.basename(p))
                        if not os.path.exists(q):
                            continue
                        im = Image.open(q).convert("RGBA")
                        ne = Image.open(os.path.join(d, h, f"head_m{m}_c1.png" if head else f"body_{'calm_' if who == 'LULA' else ''}m{m}_c1.png")).convert("RGBA")
                        y = int((bajo_ojos(sc) + 2) * im.width / 900)
                        ne.paste(im.crop((0, y, im.width, im.height)), (0, y))
                        ne.save(q.replace("_c0.png", "_c1.png"))
                print("OK", p, flush=True)

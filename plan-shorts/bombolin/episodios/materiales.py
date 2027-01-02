"""Cada cosa suena a lo que es (2/1/2027, pedido del usuario: «que el jarrón suene a cerámica, la pelota a pelota, el fogón a chispas»).

golpes(sg, esc, evs): lista de (t, sonido, volumen) de lo que pasa solo en la escena:
  - objetos que vuelan, rebotan, caen, se tiran o se sueltan: el golpe de su material, en el cuadro en que tocan algo
  - patear: la pelota suena a goma y pica cada vez que toca el piso; patear o empujar otra cosa, a su material
  - empujar: el arrastre según el piso (arena, madera) o las ruedas
  - alguien que se cae: arena, pasto, madera o nieve debajo del «plop»
  - rozar un arbusto: hojas (las mismas plantas que se sacuden en viento.py)
  - el lugar: la lava burbujea, el fuego chispea, gotea la laguna
Objeto nuevo: agregar su nombre (o cómo empieza) a MATERIAL. Lo usa sonidos.py; un efecto puesto a mano igual no se repite."""
import math
import re

MATERIAL = {  # cómo empieza el nombre del objeto -> sonido al golpear
    "golpe_ceramica": "jarron vase mug plate bowl pot26 shard taza maceta egg shell28 huevo",
    "golpe_metal": "balde bell lid spoon flashlight steto medal corona star24 key llave rollpin_m clock steto26 thermo cascabel olla",
    "golpe_madera": "ruler easel rollpin sled sleigh tabla dice puerta podium house cofre guitar brush pencil car carrito31 toybox mailbox rueda39 drum tambor baston farol",
    "golpe_carton": "gift regalo caja box paper papel recipe letter book monton39 botiquin toyb ornbox curita list etiqueta pizza",
    "golpe_tela": "bolsa sack hat scarf sock mitt pajamas blanket cobija sombrero gorro bow ribbon slippers sneakers zapato melena teddy pillow almohada flag kite orejeras",
    "golpe_vidrio": "bulb bombilla hourglass magnifier globe crystal glitter vaso milk ornament jar frasco",
    "golpe_plastico": "paint glue pepper lotion comb duck bus rocket keyboard microphone scissors cutter soap germ siete sponge",
    "golpe_piedra": "rock roca piedra coal hielo painted_rock bone",
    "golpe_coco": "coco",
    "golpe_goma": "sock_goma wheel",
    "golpe_fruta": "apple banana strawberry grapes carrot potato sandia helado ice_cream bola36 cake cookie galleta dough honey mushroom mushr bite fruit",
    "pique_pelota": "ball pelota",
    "cae_nieve": "snow",
    "splash": "drop bubble mudball",
}
LIVIANO = "feather leaf leaves hoja petal confetti balloon globo cloud nube heart sparkle star sun moon music figurita germ estrella39 rainbow curita".split()
_P = sorted(((p, m) for m, ps in MATERIAL.items() for p in ps.split()), key=lambda q: -len(q[0]))


def material(sp):
    sp = re.sub(r"^sil_", "", sp or "")
    for p, m in _P:
        if sp.startswith(p):
            return m
    return None if any(sp.startswith(p) for p in LIVIANO) else "golpe_plastico" if sp else None


def suelo(theme):
    import sonidos
    return {"paso_nieve": "cae_nieve", "paso_arena": "cae_arena", "paso_madera": "cae_madera"}.get(sonidos.piso(theme), "cae_pasto")


def _vuela(it, evs):
    """Los toques de un objeto que va por el aire: al llegar al piso, a la cabeza de alguien o a un punto más bajo que los de al lado (rebota)."""
    a, b = it.get("frm", 0), it.get("frm", 0) + it.get("frases", 1) - 1
    m = material(it.get("sp"))
    if m is None or a >= len(evs) or it.get("rueda"):
        return []
    t0 = evs[a]["t"] + it.get("demora", 0.0)
    t1 = evs[b + 1]["t"] if b + 1 < len(evs) else evs[-1]["t"] + evs[-1]["dur"]
    if it.get("t0") is not None:
        t0, t1 = float(it["t0"]), float(it.get("t1", t1))
    ps, out = it["pts"], []
    alto = [p["obj"][2] if isinstance(p, dict) and len(p.get("obj", ())) > 2 else None for p in ps]
    for k in range(1, len(ps)):
        p, h = ps[k], alto[k]
        toca = isinstance(p, dict) and "who" in p or h is not None and h < 0.65 and ps[k] != ps[k - 1]
        if h is not None and 0 < k < len(ps) - 1 and alto[k - 1] is not None and alto[k + 1] is not None:
            toca = toca or h < alto[k - 1] - 0.25 and h < alto[k + 1] - 0.25
        if toca:
            out.append((t0 + max(0.4, t1 - t0) * k / (len(ps) - 1) - 0.04, m, 0.75 if k == len(ps) - 1 else 0.6))
    return out


def _vivos(sg, esc, evs):
    """Objetos con verbos (vivos.py): los mismos tiempos que el dibujo."""
    st = sg.get("stage") or []
    if not any(it.get("mode") == "vivo" for it in st):
        return []
    import episode as E
    import vivos as VV
    out, arrastra = [], "arrastra_piso" if suelo(sg.get("theme")) == "cae_madera" else "arrastra_arena"
    for o in VV.Vivos(st, evs, esc, E.OBJ3D_DIR).objs:
        m = material(o["it"]["sp"])
        for s in o["segs"]:
            v, t0, d = s["v"], s["t0"], s["t1"] - s["t0"]
            if v == "patea":
                out.append((t0, "patada_pelota" if m == "pique_pelota" else m or "choque", 0.95))
                n = 0
                for tg, g in s.get("golpes", []):
                    if n < 5 and tg > 0.12:
                        out.append((t0 + tg, m or "pelota", 0.75 * 0.78 ** n))
                        n += 1
            elif v == "empuja":
                nom, t = ("ruedas" if s.get("rueda") or "carrito" in o["it"]["sp"] else arrastra), t0
                while t < s["t1"] - 0.3:
                    out.append((t, nom, 0.6))
                    t += 1.5
            elif m and v == "tira":
                out += [(t0 + 0.62 * d, m, 0.85), (t0 + 0.85 * d, m, 0.45)]
            elif m and v in ("suelta", "guarda"):
                out.append((t0 + 0.94 * d, m, 0.5))
    return out


def _cerca(sg, who, esc, t):
    """El objeto apoyado más cerca de alguien (para patear o empujar algo que no es un objeto vivo)."""
    if esc is None or who not in esc.tracks:
        return None
    x, y = esc._track_raw(who, t)[:2]
    mejor = None
    for it in sg.get("stage") or []:
        at = it.get("at")
        if it.get("mode") == "ground" and it.get("sp") and isinstance(at, (tuple, list)):
            d = math.hypot(at[0] - x, at[1] - y)
            if d < 2.2 and (mejor is None or d < mejor[0]):
                mejor = (d, it["sp"])
    return mejor and mejor[1]


def golpes(sg, esc, evs):
    import acciones as AC
    if not evs or sg.get("kind") != "scene":
        return []
    out, st, theme = [], sg.get("stage") or [], sg.get("theme") or ""
    for it in st:
        if it.get("mode") == "vuela" and it.get("sp"):
            out += _vuela(it, evs)
        elif it.get("mode") == "accion" and it.get("que") in ("caer", "empujar", "patear"):
            a, _ = AC.ventana(it, evs)
            if it["que"] == "caer":
                out.append((a + 0.42, suelo(theme), 0.7))
                continue
            sp = it.get("hacia") if isinstance(it.get("hacia"), str) and material(it.get("hacia")) and not it["hacia"].startswith("G:") and not it["hacia"].isupper() else _cerca(sg, it.get("who"), esc, a)
            if it["que"] == "patear" and sp:
                m = material(sp)
                out.append((a + 0.3, "patada_pelota" if m == "pique_pelota" else m or "choque", 0.9))
            elif it["que"] == "empujar" and not any(o.get("mode") == "vivo" for o in st):
                out.append((a + 0.25, "arrastra_piso" if suelo(theme) == "cae_madera" else "arrastra_arena", 0.5))
    try:
        out += _vivos(sg, esc, evs) if esc is not None else []
    except Exception as e:  # noqa: BLE001
        print("AVISO materiales:", repr(e), flush=True)
    if esc is not None and not esc.g.tira:
        import viento
        pl = viento._lista(esc.g, theme)
        out += [(t, "roce_hojas" if k % 2 else "roce_hojas2", 0.7) for t, k, _ in viento.lista_roces(pl, esc)] if pl else []
    return out


def lugar(theme, vista=None):
    """Sonidos sueltos del lugar: (nombre, cada cuántos segundos, volumen). Van solo en los huecos, sin nadie hablando."""
    t = theme or ""
    if t.startswith("valle"):
        return "burbuja_lava", 11.0, 0.28
    if t.startswith("casaabu"):
        return "chispas_fuego", 9.0, 0.35
    if "desierto" in t and "seco" not in t:
        return "goteo", 13.0, 0.28
    return None


def segundo_ambiente(theme):
    """Además del ambiente de siempre (sonidos.ambiente), el del fuego o la lava, más bajito."""
    t = theme or ""
    return "amb_lava" if t.startswith("valle") else "amb_fuego" if t.startswith("casaabu") else "amb_viento" if t.split("_")[-1] in ("plaza", "bosque", "meadow") else None

"""Día 13: la planta mágica que crece por etapas en el mismo lugar del jardín (la usan cancion.py y eps_13_nuevo.py)."""
PLANTA_13 = (-1.5, -0.3)
# alto en el mundo de cada etapa (guardan la proporción del sprite para que la tierra no cambie de ancho)
ALTO_13 = dict(soil=0.42, sprout=1.03, bud=1.96, flower_magic=3.21)


def planta13(etapa, frm=0, hasta=None, mostrar=True):
    d = dict(sp=etapa, em="•", mode="ground", at=PLANTA_13, alto=ALTO_13[etapa], frm=frm, mostrar=mostrar)
    if hasta is not None:
        d["hasta"] = hasta
    return d


# Lugares cerca de la cámara alrededor de la planta (los del jardín quedaban lejos y Zumbi y Lula salían chiquitas).
# Se usan los nombres de siempre en la puesta en escena y acá se cambian por estos puntos.
LUG13 = {"frente": (0.6, -2.6), "centro": (-0.4, -1.5), "hongos": (-3.0, -1.2), "detras_hongos": (-3.4, 0.4),
         "izquierda": (-2.6, -2.7), "derecha": (2.4, -1.0), "piedras": (3.8, 0.2)}


def lug13(items):
    """Cambia los lugares con nombre de pos y walk por los puntos de LUG13 (las acciones «hacia» no se tocan)."""
    for it in items:
        if isinstance(it, dict):
            if it.get("mode") == "pos" and it.get("at") in LUG13:
                it["at"] = LUG13[it["at"]]
            if it.get("mode") == "walk" and it.get("to") in LUG13:
                it["to"] = LUG13[it["to"]]
    return items

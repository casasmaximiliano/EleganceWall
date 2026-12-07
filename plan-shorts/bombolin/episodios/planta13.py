"""Día 13: la planta mágica que crece por etapas en el mismo lugar del jardín (la usan cancion.py y eps_13_nuevo.py)."""
PLANTA_13 = (-1.4, 2.6)
# alto en el mundo de cada etapa (guardan la proporción del sprite para que la tierra no cambie de ancho)
ALTO_13 = dict(soil=0.54, sprout=0.97, bud=1.91, flower_magic=3.12)


def planta13(etapa, frm=0, hasta=None, mostrar=True):
    d = dict(sp=etapa, em="•", mode="ground", at=PLANTA_13, alto=ALTO_13[etapa], frm=frm, mostrar=mostrar)
    if hasta is not None:
        d["hasta"] = hasta
    return d

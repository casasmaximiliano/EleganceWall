"""Prueba de los escenarios nuevos y de los movimientos (26/12): empujar, asomarse, trepar a la casa del árbol, bañarse.
python3 episodios/uniones.py prueba_lugares CACHE hoja SALIDA.jpg [0 1 …]. Usa voces ya guardadas."""
from eps_26_nuevo import A, CAM, CARA, G, L, MU, WALK, _cast
from juegos import JUEGO
from vivos import OBJ

_V = [L("PIPO", "¡Toto, cuidado con el farol!"), L("ZUMBI", "¡Zzzí! ¡Faltan dos, faltan dos!"), L("ABU", "¿Y cuándo fueron valientes en casa?"),
      L("TOTO", "¡Uy! ¡Qué lindo! ¡Ruedo de alegría!"), L("PIPO", "¡El farol brilla otra vez!")]
UNIONES = [(t, ["🌳"], "TOTO PIPO LULA:happy ZUMBI ABU", _V) for t in ("meadow",) * 6]


def T(tema, vs, pos, *mas):
    return [MU, dict(mode="theme", name=tema), *_cast(*pos), *[CAM(v, k, fija=True, abierto=True) for k, v in enumerate(vs)], *mas]


STAGE = [
    T("bath", ["general", "detalle", "banera", "banera", "der"], [("PIPO", "lavabo"), ("TOTO", "dentro_banera"), ("LULA", (1.6, 3.0)), ("ZUMBI", (-2.4, 3.4)), ("ABU", (-1.6, 0.2))],
      A("PIPO", "aplaudir", 1), CARA("TOTO", "risa", 2), A("TOTO", "saltitos", 3)),
    T("meadow", ["general", "izq", "der", "casa", "huerta"], [("PIPO", (1.0, 0.6)), ("TOTO", (-2.0, 0.4)), ("LULA", (3.0, 1.6)), ("ZUMBI", (-0.4, 2.4)), ("ABU", (5.4, 0.6))],
      A("TOTO", "asomarse", 0, hasta=1), WALK("PIPO", (1.6, 12.0), 2), WALK("ABU", "huerta", 3), CARA("TOTO", "verguenza", 2)),
    T("bosque", ["general", "casa", "casa", "casa", "der"], [("PIPO", (1.2, 1.0)), ("TOTO", (-2.4, 3.2)), ("LULA", (3.4, 2.0)), ("ZUMBI", (0.6, 2.6)), ("ABU", (-0.8, 0.6))],
      JUEGO("casa_arbol", "TOTO", 0, hasta=3, lugar="balcon")),
    T("casaabu", ["general", "sillon", "chimenea", "der", "izq"], [("ABU", (0.6, 3.4)), ("PIPO", (2.6, 1.8)), ("TOTO", (-1.0, 0.6)), ("LULA", (4.2, 4.0)), ("ZUMBI", (-1.6, 3.2))],
      A("ABU", "sentarse", 1, hasta=2), CARA("TOTO", "verguenza", 0, hasta=3)),
    T("playa", ["general", "izq", "castillo", "orilla", "helados"], [("PIPO", (0.2, 0.6)), ("TOTO", (-2.4, 1.4)), ("LULA", (2.0, 2.0)), ("ZUMBI", (-1.0, 3.0)), ("ABU", (-4.6, 0.6))],
      WALK("PIPO", "orilla", 2), A("TOTO", "saltitos", 1)),
    # empujar: Bombolín lleva el regalo grande por el piso y Toto espía detrás de la mesita
    T("room", ["general"] * 5, [("PIPO", (-3.4, -1.6)), ("TOTO", (2.6, 1.2)), ("LULA", (4.4, 1.6)), ("ZUMBI", (-0.6, 2.6)), ("ABU", (4.8, -1.2))],
      OBJ("regalo", "gift", en=(-1.6, -1.6), alto=1.1, pasa=[("empuja", "PIPO", 1, dict(hacia=(1.6, -1.6), dur=2.6))]),
      A("TOTO", "asomarse", 3, hasta=4, lado=-1), *[CARA(w, "verguenza", 0, hasta=1) for w in ("TOTO", "PIPO", "ZUMBI", "ABU")]),
]

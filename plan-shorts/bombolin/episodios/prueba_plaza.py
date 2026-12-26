"""Prueba de la plaza: hoja o video de cada juego (python3 episodios/uniones.py prueba_plaza CACHE hoja SALIDA.jpg). Usa voces ya guardadas."""
from eps_26_nuevo import CAM, MU, L, _cast
from juegos import JUEGO

TH = dict(mode="theme", name="plaza")
UNIONES = [("meadow", ["🛝"], "TOTO PIPO LULA:happy ZUMBI ABU", [L("PIPO", "¡Toto, cuidado con el farol!"), L("ZUMBI", "¡Zzzí! ¡Faltan dos, faltan dos!"),
            L("ABU", "¿Y cuándo fueron valientes en casa?"), L("TOTO", "¡Uy! ¡Qué lindo! ¡Ruedo de alegría!"), L("PIPO", "¡El farol brilla otra vez!")])] * 3
_P = _cast(("TOTO", (-2.4, 1.0)), ("PIPO", (1.4, 1.6)), ("LULA", (3.6, 1.0)), ("ZUMBI", (2.6, 2.4)), ("ABU", (0.6, 2.6)))
STAGE = [[MU, TH, *_P, *[CAM(v, k, fija=True, abierto=True, **(dict(sigue="TOTO", zoom=1.5) if k in (1, 2, 3) else {})) for k, v in enumerate(vs)], *j] for vs, j in [
    (["arenero", "arenero", "tobogan", "tobogan", "tobogan"], [JUEGO("tobogan", "TOTO", 0, para=3)]),
    (["general", "columpio", "columpio", "columpio", "columpio"], [JUEGO("columpio_izq", "TOTO", 0, hasta=3), JUEGO("columpio_der", "PIPO", 0, hasta=3)]),
    (["general", "subibaja", "subibaja", "subibaja", "subibaja"], [JUEGO("subibaja_izq", "TOTO", 0, hasta=3), JUEGO("subibaja_der", "PIPO", 0, hasta=3)])]]

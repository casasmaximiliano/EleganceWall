"""Miniatura del día 32 (viernes 1/1), versión c: la abejita quiere una lamidita"""
from eps_26_nuevo import CARA, GIRO, L, MU, ON, _cast

RR = "G:Rorro"
MINI = ("meadow", ["🍦"], "G:Rorro ZUMBI", [L("ZUMBI", "¡Mío!")])
MINI_STAGE = [MU, dict(mode="theme", name="playa"), dict(mode="cam", vista="general", frm=0, fija=True, abierto=True), dict(mode="quietos"),
              *_cast((RR, (-0.75, -4.7)), ("ZUMBI", (1.1, -3.9))), CARA("ZUMBI", "risa", 0), CARA(RR, "sorpresa", 0), GIRO(RR, 0, 0, ang=0), ON("helado36_5", RR, 0, at=(0.78, 0.98), w=0.72, anchor="bottom", mano=False, detras=False, fijo=True)]
ZOOM = (0.24, 0.36, 0.88, 1.0)

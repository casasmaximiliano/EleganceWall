"""Miniatura del día 32 (viernes 1/1), versión b: Bombolín quiere probar y Rorro se asusta"""
from eps_26_nuevo import CARA, GIRO, L, MU, ON, _cast

RR = "G:Rorro"
MINI = ("meadow", ["🍦"], "G:Rorro PIPO", [L("PIPO", "¡Mío!")])
MINI_STAGE = [MU, dict(mode="theme", name="playa"), dict(mode="cam", vista="general", frm=0, fija=True, abierto=True), dict(mode="quietos"),
              *_cast((RR, (0.6, -4.7)), ("PIPO", (-1.2, -3.7))), CARA("PIPO", "risa", 0), CARA(RR, "miedo", 0), GIRO(RR, 0, 0, ang=0), ON("helado36_5", RR, 0, at=(0.78, 0.98), w=0.72, anchor="bottom", mano=False, detras=False, fijo=True)]
ZOOM = (0.18, 0.36, 0.82, 1.0)

"""Miniatura del día 32 (viernes 1/1), versión a: Rorro no comparte y Bombolín tiene la rosa en la cabeza"""
from eps_26_nuevo import CARA, GIRO, L, MU, ON, _cast

RR = "G:Rorro"
MINI = ("meadow", ["🍦"], "G:Rorro PIPO", [L("PIPO", "¡Mío!")])
MINI_STAGE = [MU, dict(mode="theme", name="playa"), dict(mode="cam", vista="general", frm=0, fija=True, abierto=True), dict(mode="quietos"),
              *_cast((RR, (-0.95, -3.5)), ("PIPO", (0.95, -3.4))), CARA("PIPO", "sorpresa", 0), CARA(RR, "risa", 0), GIRO(RR, 0, 0, ang=0), ON("gorro36_rosa", "PIPO", 0, at=(0.0, 0.05), w=0.62, mano=False, detras=False, fijo=True), ON("helado36_4", RR, 0, at=(0.78, 0.98), w=0.72, anchor="bottom", mano=False, detras=False, fijo=True)]
ZOOM = (0.21, 0.38, 0.83, 1.0)

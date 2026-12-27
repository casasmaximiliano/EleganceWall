"""Miniatura del día 30: Toto muerto de miedo en lo más alto del tobogán y Lolo, el caracol, que lo mira tranquilo (mini_escena.py mini30 …)."""
from eps_26_nuevo import A, CAM, CARA, GIRO, L, MU, _cast
from eps_30_nuevo import ARR, EN, O, TOB
MINI = ("meadow", ["🛝"], f"TOTO {O}", [L("TOTO", "¡AAAH! ¡Está altísimo!")])
MINI_STAGE = [MU, dict(mode="theme", name="plaza"), CAM("arriba", 0, fija=True, abierto=True), *_cast((O, EN(9))), TOB("TOTO", 0, **ARR), CARA("TOTO", "grito", 0), GIRO(O, 0, ang=35)]
ZOOM = (0.09, 0.17, 0.92, 1.0)

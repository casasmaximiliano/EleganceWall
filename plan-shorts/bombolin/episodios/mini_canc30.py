"""Miniaturas de la recopilación de canciones del 30/12, con el motor de los capítulos: tres versiones (MINI_V=a|b|c)."""
import os

from eps_26_nuevo import A, CAM, CARA, G, L, MU, _cast
V = os.environ.get("MINI_V", "a")
RS = "G:Rosaura"
NOTAS = lambda w, n=3, s=0.10: dict(sp="music_notes", em="🎵", mode="orbit", who=w, n=n, size=s, frm=0)  # noqa: E731
if V in "ade":  # valle de día: Rosaura canta al ritmo del tambor de Bombolín (elegida: el título nombra al T-Rex)
    BAILE = {"a": A(RS, "balancearse", 0), "d": A(RS, "saltitos", 0), "e": A(RS, "balancearse", 0)}[V]
    MINI = ("valle_dinos", ["🥁"], f"PIPO {RS}", [L(RS, "¡La, la, la!")])
    MINI_STAGE = [MU, dict(mode="theme", name="valle_dinos"), CAM("abajo", 0, fija=True, abierto=True), *_cast((RS, (2.7, -0.7) if V != "e" else (2.5, 0.2)), ("PIPO", (-1.75, -2.1))),
                  G("drum27", (-0.55, -2.75), 0.85, 0), A("PIPO", "brazos_arriba", 0), CARA("PIPO", "risa", 0), BAILE, NOTAS("PIPO", 2, 0.12)]
    ZOOM = (0.07, 0.14, 0.87, 0.94)
elif V == "b":  # playa: Abu Tortu baila y Bombolín toca
    MINI = ("playa", ["🥁"], "PIPO ABU ZUMBI", [L("ABU", "¡A bailar!")])
    MINI_STAGE = [MU, dict(mode="theme", name="playa"), CAM("general", 0, fija=True, abierto=True), *_cast(("ABU", (1.9, -1.6)), ("PIPO", (-1.8, -1.8)), ("ZUMBI", (0.2, 0.4))),
                  G("drum27", (-0.7, -2.7), 0.85, 0), A("PIPO", "brazos_arriba", 0), A("ABU", "saltitos", 0), NOTAS("ABU"), NOTAS("PIPO", 2)]
    ZOOM = (0.12, 0.16, 0.90, 0.94)
else:           # plaza: Lula y Zumbi cantan con la guitarra y el tambor
    MINI = ("plaza", ["🎸"], "PIPO LULA ZUMBI", [L("LULA", "¡La, la, la!")])
    MINI_STAGE = [MU, dict(mode="theme", name="plaza"), CAM("general", 0, fija=True, abierto=True), *_cast(("LULA", (1.6, -1.4)), ("PIPO", (-1.7, -1.8)), ("ZUMBI", (0.0, 0.6))),
                  G("drum27", (-0.6, -2.7), 0.85, 0), A("PIPO", "brazos_arriba", 0), A("LULA", "balancearse", 0), NOTAS("LULA"), NOTAS("PIPO", 2)]
    ZOOM = (0.12, 0.16, 0.90, 0.94)

"""Día 33 (sábado 2/1, 17:00): canción nueva en 3D «¡Ay, me lastimé! 🩹 Canción de la curita» (canciones/curita, 120 bpm).
Va como un capítulo del motor (canción entera y una despedida corta) para usar todos los controles, el render por tramos y los
sonidos automáticos. Escenas en cancion_curita.py; objetos en 3d/objetos37.py."""
from cancion_curita import CUR, TODAS
from eps_26_nuevo import A, CAM, CARA, L, MU, SFX, _cast

S33 = [
    ("SONGCLIP", "curita", 0.0, 149.5, "ESCENAS_CURITA"),
    ("meadow", ["🩹"], "PIPO TOTO ZUMBI LULA:happy ABU G:Rorro", [
        L("TOTO", "¡Uy, uy, uy! ¡Quiero otra curita!"),
        L("PIPO", "¡Suscríbanse para otra aventura!")]),
]
STAGE33 = {
    1: [MU, dict(mode="theme", name="plaza"), CAM("general", 0, fija=True, abierto=True, punto=(-0.4, -1.6, 0.95), zoom=1.5), CAM("general", 1, fija=True, abierto=True, punto=(0.0, -1.2, 1.1), zoom=1.1), *TODAS,
        *_cast(("PIPO", (0.5, -1.6)), ("TOTO", (-1.3, -1.4)), ("ZUMBI", (3.9, -0.6)), ("LULA", (-3.0, 0.4)), ("ABU", (-4.0, -1.5)), ("G:Rorro", (2.3, -1.5))),
        A("TOTO", "mirar_camara", 0), A("TOTO", "saltitos", 0), CARA("PIPO", "risa", 0), CARA("TOTO", "risa", 1), A("PIPO", "mirar_camara", 1), A("PIPO", "brazos_arriba", 1), A("TOTO", "saltar_alto", 1), A("G:Rorro", "saltitos", 1), SFX("tada", 1)],
}

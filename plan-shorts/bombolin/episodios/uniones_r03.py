"""Escenas de unión de la recopilación entrelazada del domingo 3/1: «El cofre de los tres candados».
Toto encuentra un cofre en la plaza y no se abre. Cada candado tiene un dibujo: helado (día 32), tobogán (día 30) y estrella
(Año Nuevo, día 31). Después de cada aventura se abre uno; al final aparece una corona… ¡de los Reyes Magos! (capítulo del lunes)."""
from eps_26_nuevo import A, CAM, CARA, G, L, MU, SFX, WALK, _cast

TH = dict(mode="theme", name="plaza")
COF = (0.3, -2.6)
_B = [MU, TH, CAM("general")]


def AB(*f, x=0.0, z=1.35):
    return [CAM("general", k, fija=True, abierto=True, punto=(x, -2.0, 0.9), zoom=z) for k in f]


def CER(*f, x=0.3, z=2.5, al=0.75):
    """El cofre de cerca: los candados tienen que verse cuando se nombran."""
    return [CAM("general", k, fija=True, abierto=True, punto=(x, -2.6, al), zoom=z) for k in f]


def COFRE(n, frm=0, hasta=None):
    return G(f"cofre38_{n}", COF, 1.15, frm, hasta, mostrar=False)


RONDA = _cast(("PIPO", (2.1, -2.4)), ("TOTO", (-1.7, -2.5)), ("LULA", (-3.0, -0.4)), ("ZUMBI", (3.6, -1.4)), ("ABU", (-4.0, -2.4)))

UNIONES = [
    ("meadow", ["🧰"], "TOTO PIPO ZUMBI LULA:calm ABU", [
        L("TOTO", "¡Uy, uy, uy! ¡Un cofre!"),
        L("ZUMBI", "¡Zzzí! ¡Tiene tres candados!"),
        L("TOTO", "¡Yo lo abro! ¡Uno, dos y…!"),
        L("ALL", "¡PUUUM!"),
        L("PIPO", "¡Toto! ¿Estás bien?"),
        L("TOTO", "¡Uy! ¡No se abre!"),
        L("ABU", "Cada candado recuerda una aventura."),
        L("LULA", "¡Un helado, un tobogán y una estrella!"),
        L("PIPO", "¡El helado! ¡El de Rorro!"),
        L("TOTO", "¡Ese me cayó en la cabeza!")]),
    ("meadow", ["🧰"], "TOTO PIPO ZUMBI LULA:happy ABU", [
        L("PIPO", "¡Clic! ¡Se abrió un candado!"),
        L("ZUMBI", "¡Zzzí! ¡Faltan dos, faltan dos!"),
        L("LULA", "¡Ay! ¡El cofre se movió!"),
        L("TOTO", "¿Hay alguien ahí adentro?"),
        L("PIPO", "¡Ja, ja, ja! ¡Lo empujaste tú!"),
        L("ABU", "¿Y el tobogán, Toto?"),
        L("TOTO", "¡Era altísimo! ¡Me temblaba todo!")]),
    ("meadow", ["🧰"], "TOTO PIPO ZUMBI LULA:happy ABU", [
        L("PIPO", "¡Clic! ¡Ya son dos!"),
        L("TOTO", "¡Falta uno! ¡Yo lo empujo!"),
        L("ALL", "¡PUUUM!"),
        L("TOTO", "¡Uy! ¡Otra vez no!"),
        L("LULA", "La estrella brilla de noche."),
        L("PIPO", "¡La noche de Año Nuevo!"),
        L("ZUMBI", "¡Zzzí! ¡Añito se escapó corriendo!")]),
    ("meadow", ["🧰"], "TOTO PIPO ZUMBI LULA:happy ABU", [
        L("ALL", "¡Uno, dos y tres!"),
        L("TOTO", "¡Oooh! ¡Una corona de oro!"),
        L("LULA", "¿Quién la perdió?"),
        L("ABU", "Tres amigos que viajan en camello."),
        L("ZUMBI", "¡Zzzí! ¡Los Reyes Magos!"),
        L("PIPO", "¡Tenemos que devolverla!"),
        L("PIPO", "¡Suscríbanse para otra aventura!")]),
]
STAGE = [
    [*_B, *AB(0, 2, 3, 4, 5), *CER(1, 7), *AB(6, x=-1.8, z=1.7), *AB(8, 9, x=0.2, z=1.7), *_cast(("PIPO", (2.1, -2.4)), ("TOTO", (-3.6, -2.5)), ("LULA", (-3.0, -0.4)), ("ZUMBI", (3.6, -1.4)), ("ABU", (-4.9, -2.4))),
     COFRE(0), SFX("brillito", 0), WALK("TOTO", (-1.9, -2.5), 0, correr=True), CARA("TOTO", "sorpresa", 0), A("PIPO", "saltitos", 0), A("ZUMBI", "senalar", 1, hacia="TOTO"),
     WALK("TOTO", (-1.2, -2.6), 2, correr=True), A("TOTO", "caer", 3), SFX("choque", 3), CARA("PIPO", "miedo", 4), CARA("TOTO", "verguenza", 5), A("ABU", "mirar_camara", 6),
     A("LULA", "saltitos", 7), A("PIPO", "saltar_alto", 8), CARA("PIPO", "risa", 8), A("TOTO", "temblar", 9), A("PIPO", "carcajada", 9)],
    [*_B, *RONDA, COFRE(1), *CER(0), *AB(1, 3, 4), *AB(2, x=-1.2, z=1.6), *AB(5, 6, x=-2.2, z=1.6), SFX("clic", 0), SFX("brillito", 0), A("ZUMBI", "girar", 1),
     CARA("LULA", "miedo", 2), A("LULA", "temblar", 2), SFX("temblor", 2), CARA("TOTO", "miedo", 3), A("PIPO", "carcajada", 4), CARA("TOTO", "verguenza", 4), A("ABU", "mirar_camara", 5),
     A("TOTO", "temblar", 6), CARA("TOTO", "miedo", 6)],
    [*_B, *RONDA, COFRE(2), *CER(0, 4), *AB(1, 2, 3), *AB(5, 6, x=1.6, z=1.6), SFX("clic", 0), SFX("brillito", 0), WALK("TOTO", (-1.2, -2.6), 1, correr=True), A("TOTO", "caer", 2), SFX("choque", 2),
     CARA("TOTO", "verguenza", 3), A("PIPO", "carcajada", 3), A("PIPO", "saltar_alto", 5), CARA("PIPO", "risa", 5), A("ZUMBI", "girar", 6)],
    [*_B, *RONDA, COFRE(2, 0, 0), COFRE(3, 1), *AB(0, 3, 4), *CER(1, 2, al=1.0, z=2.1), *AB(5, 6, x=0.3, z=1.5), A("TOTO", "saltitos", 0), A("PIPO", "aplaudir", 0), A("ZUMBI", "saltitos", 0),
     SFX("clic", 0), SFX("tada", 1), CARA("TOTO", "sorpresa", 1), dict(mode="sparkle", who="TOTO", frm=1), A("LULA", "balancearse", 2), A("ABU", "mirar_camara", 3),
     A("ZUMBI", "girar", 4), A("PIPO", "saltar_alto", 5), A("PIPO", "mirar_camara", 6), A("PIPO", "brazos_arriba", 6), A("TOTO", "saltar_alto", 6)],
]

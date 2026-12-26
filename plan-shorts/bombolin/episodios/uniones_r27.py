"""Escenas de unión de la recopilación entrelazada del domingo 27/12: «El farol de los recuerdos».
Toto rueda, choca con el farol y se apaga. Se prende con tres recuerdos valientes: el T-REX (día 28), el regalo que gruñe
(día 27) y Papá Noel enfermo (día 26). Todo pasa en cuarto_noche. Estrena las poses y las caras del 26/12."""
from eps_26_nuevo import A, CAM, CARA, G, L, MU, SFX, WALK, _cast

TH = dict(mode="theme", name="cuarto_noche")
FAR = (0.1, -3.0)
_B = [MU, TH, CAM("general")]
SENT = lambda ws, f=0, h=20: [A(w, "sentarse", f, hasta=h) for w in ws]  # noqa: E731
AB = lambda *f: [CAM("general", k, fija=True, abierto=True) for k in f]  # todos en cuadro  # noqa: E731
SIG = lambda w, a, b, z=1.45: [CAM("general", k, fija=True, abierto=True, sigue=w, zoom=z, hasta=b) if k == a else CAM("general", k, fija=True, abierto=True) for k in range(a, b + 1)]  # noqa: E731
RONDA = _cast(("PIPO", (1.25, -2.2)), ("TOTO", (-1.45, -3.0)), ("LULA", (-0.9, 0.8)), ("ZUMBI", (3.9, -0.9)), ("ABU", (2.75, -2.9)))


def FAROL(n, frm=0, hasta=None):
    return G(f"farol30_{n}", FAR, 1.45, frm, hasta, mostrar=False,
             **(dict(brillo=(255, 214, 120, 50 + 45 * n)) if n else {}))


UNIONES = [
    ("room", ["🏮"], "TOTO PIPO ZUMBI LULA:calm ABU", [
        L("TOTO", "¡Yupi! ¡Ruedo como una pelota!"),
        L("PIPO", "¡Toto, cuidado con el farol!"),
        L("ALL", "¡PUUUM!"),
        L("TOTO", "¡Uy, uy, uy! ¡Se apagó!"),
        L("ZUMBI", "¡Zzzí! ¿Y esa montañita verde?"),
        L("ABU", "¡Soy yo! ¡Ja, ja, ja!"),
        L("ABU", "Este farol se enciende con recuerdos valientes."),
        L("PIPO", "¿Cuántos recuerdos hacen falta?"),
        L("ABU", "¡Tres! Uno, dos y tres."),
        L("TOTO", "¡Yo sé uno! ¡El T-REX dormido!"),
        L("PIPO", "¡Shhh! Ese se cuenta bajito.")]),
    ("room", ["🏮"], "TOTO PIPO ZUMBI LULA:happy ABU", [
        L("LULA", "¡Miren el farol! ¡Una estrellita!"),
        L("ZUMBI", "¡Zzzí! ¡Faltan dos, faltan dos!"),
        L("TOTO", "Rorro todavía me dice mamá."),
        L("PIPO", "¡Ja, ja, ja! ¡Mamá Toto!"),
        L("TOTO", "¡No es gracioso! Bueno… ¡ja, ja, ja!"),
        L("ABU", "¿Y cuándo fueron valientes en casa?"),
        L("LULA", "¡Cuando el regalo hizo GRRR!"),
        L("PIPO", "¡Qué miedo! ¡Se movía solo!")]),
    ("room", ["🏮"], "TOTO PIPO ZUMBI LULA:happy ABU", [
        L("PIPO", "¡Otra estrellita! ¡Ya son dos!"),
        L("ZUMBI", "¡Falta una! ¡Rápido, rápido!"),
        L("TOTO", "Mmm… no me acuerdo de ninguna."),
        L("TOTO", "Aaa… aaa… ¡ACHÍS!"),
        L("LULA", "¡Toto! ¿Estás enfermo?"),
        L("TOTO", "No. ¡Me acordé de Papá Noel!"),
        L("PIPO", "¡Sí! ¡Estaba enfermo y lo cuidamos!"),
        L("ABU", "Cuidar a un amigo también es valiente.")]),
    ("room", ["🏮"], "TOTO PIPO ZUMBI LULA:happy ABU", [
        L("ALL", "¡Tres estrellitas!"),
        L("PIPO", "¡El farol brilla otra vez!"),
        L("TOTO", "¡Uy! ¡Qué lindo! ¡Ruedo de alegría!"),
        L("LULA", "Con amigos, el miedo se achica."),
        L("PIPO", "¿Y tú? ¡Cuenta tu recuerdo valiente!"),
        L("ALL", "¡Un, dos, tres, a descubrir otra vez!"),
        L("ABU", "Aaauh… Buenas noches, chiquitos.")]),
]
STAGE = [
    [*_B, *AB(0, 1, 2, 4, 5, 8), *SIG("TOTO", 3, 3, 1.4), *SIG("PIPO", 10, 10, 1.2), *_cast(("PIPO", (1.25, -2.2)), ("TOTO", (-4.6, -0.2)), ("LULA", (-0.9, 0.8)), ("ZUMBI", (3.9, -0.9)), ("ABU", (2.75, -2.9))),
     FAROL(0, 1), FAROL(3, 0, 1), A("ABU", "caparazon", 0, hasta=4),
     A("TOTO", "rodar", 0, hasta=1), WALK("TOTO", (-1.45, -3.0), 0, dur=3.6), CARA("PIPO", "miedo", 1), A("PIPO", "senalar", 1, hacia="TOTO"),
     A("TOTO", "caer", 2), SFX("boing", 2), CARA("TOTO", "verguenza", 3), A("ZUMBI", "senalar", 4, hacia="ABU"),
     A("ABU", "carcajada", 5), A("PIPO", "mirar_camara", 7), A("ABU", "mirar_camara", 8),
     *SENT(("PIPO", "TOTO"), 6), A("ZUMBI", "sentarse", 6, hasta=20), CARA("TOTO", "risa", 9), CARA("PIPO", "miedo", 10)],
    [*_B, *RONDA, FAROL(1), *AB(0, 1, 3, 5, 6), *SIG("TOTO", 2, 2, 1.4), *SIG("TOTO", 4, 4, 1.4), *SIG("PIPO", 7, 7, 1.2), *SENT(("PIPO", "TOTO", "ABU")), SFX("brillito", 0), dict(mode="sparkle", who="LULA", frm=0), A("LULA", "saltitos", 0),
     A("ZUMBI", "girar", 1), CARA("TOTO", "verguenza", 2), A("PIPO", "carcajada", 3), CARA("TOTO", "enojo", 4), A("TOTO", "carcajada", 4, delay=1.6),
     CARA("LULA", "miedo", 6), A("LULA", "temblar", 6), CARA("PIPO", "miedo", 7), A("TOTO", "temblar", 7)],
    [*_B, *RONDA, FAROL(2), *AB(0, 1, 4, 6, 7), *SIG("TOTO", 2, 3, 1.4), *SENT(("PIPO", "TOTO", "ABU")), SFX("brillito", 0), A("PIPO", "aplaudir", 0), A("ZUMBI", "girar", 1), CARA("TOTO", "verguenza", 2),
     A("TOTO", "estornudar", 3), dict(mode="rafaga", who="TOTO", frm=3, lado=-1, chico=True), SFX("whoosh", 3), CARA("LULA", "sorpresa", 4),
     CARA("TOTO", "risa", 5), A("PIPO", "mirar_camara", 6), A("ABU", "mirar_camara", 7)],
    [*_B, *RONDA, FAROL(3), *AB(0, 1, 2, 3, 5, 6), *SIG("PIPO", 4, 4, 1.2), *SENT(("PIPO", "ABU")), A("TOTO", "sentarse", 0, hasta=1), SFX("tada", 0), SFX("brillito", 1), dict(mode="sparkle", who="PIPO", frm=0),
     A("LULA", "saltitos", 0), A("ZUMBI", "girar", 0), A("TOTO", "rodar", 2, delay=1.5), A("LULA", "mirar_camara", 3), A("PIPO", "mirar_camara", 4),
     A("TOTO", "saltitos", 5), A("PIPO", "aplaudir", 5), A("ZUMBI", "saltitos", 5), A("ABU", "bostezar", 6), A("TOTO", "dormir", 6), A("PIPO", "dormir", 6)],
]

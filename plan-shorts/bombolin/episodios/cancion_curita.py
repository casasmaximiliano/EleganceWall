"""Escenas de «¡Ay, me lastimé!» (canciones/curita, folk pop con ukelele, 120 bpm; sábado 2/1).
Cada estrofa es un accidente chiquito que se cura con una curita de otro color; las curitas se quedan puestas hasta el final.
El último problema (la tristeza de Lula) no se arregla con curita sino con un abrazo. No importa cancion.py."""
from cancion_miohelado import P as _P, caras, corre, saltan
from eps_26_nuevo import A, CARA, G, GIRO, ON, POSE, SFX, WALK, _vuela
from juegos import JUEGO

RR = "G:Rorro"
PL, BO, JA, VA, YA = "plaza", "bosque", "meadow", "valle_dinos", "playa"
TARDE = dict(mode="luz", nivel="atardecer", frm=0, at="escena")


def P(tema, vista, pos, *mas, sigue=None, zoom=None, cerca_de=True):
    """Como P del helado, pero en la vista general la cámara se acerca al grupo (personajes grandes)."""
    t, cast, st = _P(tema, vista, pos, *mas, sigue=sigue, zoom=zoom)
    if vista == "general" and not sigue and cerca_de:
        xs = [x["at"][0] for x in st if x.get("mode") == "pos"] + [x["to"][0] for x in st if x.get("mode") == "walk"]
        a, b = min(xs), max(xs)
        z = max(1.0, min(1.75, 10.2 / (b - a + 3.4)))
        for x in st:
            if x.get("mode") == "cam":
                x.update(punto=((a + b) / 2, -1.6, 0.95), zoom=z, abierto=True)
    return t, cast, st


def CUR(col, who, at=(0.0, 0.8), w=0.34, rot=-14, **k):
    return ON(f"curita37_{col}", who, 0, at=at, w=w, rot=rot, **{"mano": False, "detras": False, "fijo": True, "piel": True, **k})


ROSA = CUR("rosa", "PIPO", (0.0, 0.70), 0.36, 14)                    # pancita de Bombolín
AMA = CUR("amarilla", "TOTO", (0.0, 0.78), 0.34)                     # panza de Toto
ROJA = CUR("roja", "ZUMBI", (0.10, 0.80), 0.40, 12)                  # pancita de Zumbi
AZUL = CUR("azul", "PIPO", (0.0, 0.84), 0.40, 8, lado=180, radio=0.5)  # colita
PIE = CUR("roja", RR, (0.20, 0.93), 0.30, 0)
GIGA = CUR("gigante", "ABU", (0.14, 0.36), 0.50, 0, piel=False, lomo=True)
PI = [ROSA, AZUL]
TODAS = [*PI, AMA, ROJA, PIE, GIGA]
BOT = lambda x, y: G("botiquin37", (x, y), 0.8, 0, solido=False)  # noqa: E731
FU = lambda w, lado=1: [CARA(w, "sorpresa", 0), *[x for n in (2, 3, 4) for x in (A(w, "soplar", 0, palabra=n), dict(mode="rafaga", who=w, frm=0, lado=lado, chico=True, palabra=n))]]  # noqa: E731


def vcur(col, who, de, size=0.12, dy=0.10, **k):
    """La curita aparece grande, da una vuelta y va a pegarse en el cuerpo de «who»."""
    return _vuela(f"curita37_{col}", 0, [dict(obj=de), dict(obj=(de[0] * 0.6, de[1], de[2] + 0.45)), dict(who=who, dx=k.pop("dx", 0.0), dy=dy)], 1, size, gira=k.pop("gira", 360), **k)


def coro(tema, her, a, b, puestas, x=0.0, vista="general", col="amarilla", c=None):
    """«¡Ay, ay, ay, me lastimé! / ¡Mi curita me pondré! / ¡Sopla, sopla: fu, fu, fu! / ¡Ya no duele! ¡Sopla tú!» con her de protagonista."""
    alas = {"ZUMBI", "LULA"}
    vu = lambda w, xx, y=-0.2: (xx, y)  # noqa: E731
    return [
        P(tema, vista, {her: (x, -0.5), a: vu(a, x - 2.2), b: vu(b, x + 2.3)}, puestas, A(her, "saltitos", 0), CARA(her, "triste", 0), caras("sorpresa", a, b), corre(a, (x - 1.7, -0.3)) if a not in alas else A(a, "balancearse", 0), SFX("boing", 0)),
        P(tema, vista, {her: (x, -0.5)}, puestas, A(her, "mirar_camara", 0), A(her, "meneo", 0, bpm=120), CARA(her, "risa", 0), SFX("brillito", 0), sigue=her, zoom=2.7 if her == RR else 2.3 if her == "ZUMBI" else 1.9),
        P(tema, vista, {her: (x + (1.5 if her == "ZUMBI" else 0.9), -0.4), a: (x - 1.2, -0.5)}, puestas, GIRO(a, 0, hacia=her), *FU(a), A(her, "balancearse", 0), CARA(her, "risa", 0), SFX("soplido", 0)),
        P(tema, vista, {her: (x, -0.6), a: (x - 2.0, -0.3), b: (x + 2.1, -0.3), **({c: (x + 3.9, 0.3)} if c else {})}, puestas, A(her, "mirar_camara", 0), A(her, "saltar_alto", 0), *[A(w, q, 0, bpm=120) for w, q in ((a, "palmas"), (b, "ola"))], caras("risa", her, a)),
    ]


ESCENAS_CURITA = {
    "Chorus": [
        # «¡Ay, ay, ay, me lastimé!» la pelota gigante rebota en la panza de Bombolín
        P(PL, "general", {"PIPO": (0.4, -0.5), "TOTO": (-2.2, -0.2), "ZUMBI": (2.8, 0.2)}, _vuela("ball", 0, [dict(obj=(-3.4, -0.4, 1.9)), dict(obj=(-1.2, -0.4, 2.3)), dict(who="PIPO", dy=0.17), dict(obj=(3.6, -0.8, 1.4))], 1, 0.11, gira=540),
          A("PIPO", "caer", 0, delay=1.35), CARA("PIPO", "miedo", 0), caras("sorpresa", "TOTO", "ZUMBI"), A("TOTO", "saltar_alto", 0, delay=1.5), SFX("boing", 0, at="mitad")),
        # «¡Mi curita me pondré!»
        P(PL, "general", {"PIPO": (0.3, -0.5), "TOTO": (-1.9, -0.3)}, BOT(1.5, -0.9), _vuela("curita37_rosa", 0, [dict(obj=(1.45, -0.9, 0.75)), dict(obj=(1.3, -0.9, 0.8)), dict(who="PIPO", dy=0.21)], 1, 0.10, gira=360), A("TOTO", "saltitos", 0), CARA("PIPO", "triste", 0), CARA("TOTO", "sorpresa", 0), SFX("whoosh", 0), SFX("plop", 0, at="fin")),
        # «¡Sopla, sopla: fu, fu, fu!»
        P(PL, "general", {"PIPO": (0.9, -0.4), "TOTO": (-1.2, -0.5)}, ROSA, GIRO("TOTO", 0, hacia="PIPO"), *FU("TOTO"), A("PIPO", "balancearse", 0), CARA("PIPO", "risa", 0), SFX("soplido", 0)),
        # «¡Ya no duele! ¡Sopla tú!»
        P(PL, "general", {"PIPO": (0.0, -0.6), "TOTO": (-2.1, -0.3), "ZUMBI": (2.2, 0.0), "LULA": (3.9, 0.6)}, ROSA, A("PIPO", "mirar_camara", 0), A("PIPO", "saltar_alto", 0), A("TOTO", "palmas", 0, bpm=120), caras("risa", "PIPO", "TOTO"), A("ZUMBI", "ola", 0, bpm=120)),
    ],
    "Verse 1": [
        # «¡Fiu, fiu, fiu!, ¡qué tobogán!»
        P(PL, "tobogan", {"TOTO": (-8.0, 8.0), "PIPO": (-0.9, 2.3)}, ROSA, JUEGO("tobogan", "TOTO", 0, ya=True, para=0), CARA("TOTO", "risa", 0), A("PIPO", "brazos_arriba", 0), SFX("deslizar", 0)),
        # «¡Pum!, la panza fue a parar.»
        P(PL, "general", {"TOTO": (0.0, -0.5), "PIPO": (2.6, -0.2), "LULA": (-2.9, 0.4)}, ROSA, A("TOTO", "caer", 0), CARA("TOTO", "miedo", 0), caras("sorpresa", "PIPO"), CARA("LULA", "miedo", 0), SFX("choque", 0)),
        # «La curita es amarilla:»
        P(PL, "general", {"TOTO": (0.9, -0.5), "PIPO": (-1.3, -0.3)}, ROSA, vcur("amarilla", "TOTO", (-1.0, -0.8, 1.5), 0.12, 0.13), CARA("TOTO", "sorpresa", 0), A("PIPO", "senalar", 0, hacia="TOTO"), SFX("whoosh", 0), SFX("plop", 0, at="fin")),
        # «¡pega, pega!, ¡cómo brilla!»
        P(PL, "general", {"TOTO": (0.0, -0.5)}, AMA, A("TOTO", "mirar_camara", 0), A("TOTO", "saltitos", 0), CARA("TOTO", "risa", 0), dict(mode="sparkle", who="TOTO"), SFX("brillito", 0, at="mitad"), sigue="TOTO", zoom=1.9),
    ],
    "Chorus 2": coro(PL, "TOTO", "PIPO", "ZUMBI", [ROSA, AMA], 0.0, c="LULA"),
    "Verse 2": [
        # «¡Zum, zum, zum!, voy a volar…»
        P(BO, "general", {"ZUMBI": (3.4, 0.2), "TOTO": (1.0, -0.6)}, AMA, WALK("ZUMBI", (-2.4, 0.6), 0, alto=1.3, libre=True, correr=True), CARA("ZUMBI", "risa", 0), A("TOTO", "senalar", 0, hacia="ZUMBI"), SFX("zumbido", 0)),
        # «¡poc!, un árbol fui a chocar.»
        P(BO, "general", {"ZUMBI": (-2.7, 0.9), "TOTO": (-0.4, 0.0)}, AMA, A("ZUMBI", "caer", 0), CARA("ZUMBI", "miedo", 0), CARA("TOTO", "sorpresa", 0), SFX("choque", 0)),
        # «Curita roja, chiquitita:»
        P(BO, "general", {"ZUMBI": (0.9, -0.4), "TOTO": (-1.4, -0.4)}, AMA, vcur("roja", "ZUMBI", (-1.0, -0.8, 1.6), 0.12, 0.12), CARA("ZUMBI", "sorpresa", 0), A("TOTO", "saltitos", 0), SFX("whoosh", 0), SFX("plop", 0, at="fin")),
        # «¡pega, pega!, ¡qué bonita!»
        P(BO, "general", {"ZUMBI": (0.0, -0.5)}, ROJA, A("ZUMBI", "mirar_camara", 0), A("ZUMBI", "saltitos", 0), CARA("ZUMBI", "risa", 0), dict(mode="sparkle", who="ZUMBI"), SFX("brillito", 0, at="mitad"), sigue="ZUMBI", zoom=2.3),
    ],
    "Chorus 3": coro(BO, "ZUMBI", "TOTO", "PIPO", [ROSA, AMA, ROJA], 0.0),
    "Verse 3": [
        # «¡Hop, hop, hop!, voy a saltar…»
        P(JA, "general", {"PIPO": (-2.6, -0.4), "TOTO": (2.6, 0.0)}, AMA, ROSA, corre("PIPO", (0.4, -0.5)), *saltan("PIPO"), CARA("PIPO", "risa", 0), A("TOTO", "palmas", 0, bpm=120), SFX("boing", 0), SFX("boing", 0, at="mitad")),
        # «¡plaf!, la cola fui a aplastar.»
        P(JA, "general", {"PIPO": (0.2, -0.5), "TOTO": (2.4, -0.2)}, AMA, ROSA, A("PIPO", "sentarse", 0), A("PIPO", "temblar", 0, hz=8, amp=0.5), CARA("PIPO", "miedo", 0), CARA("TOTO", "sorpresa", 0), A("TOTO", "saltar_alto", 0), SFX("choque", 0)),
        # «Curita azul y suavecita:»
        P(JA, "general", {"PIPO": (0.9, -0.5), "TOTO": (-1.4, -0.4)}, AMA, ROSA, GIRO("PIPO", 0, ang=125), vcur("azul", "PIPO", (-1.2, -0.8, 1.6), 0.12, 0.24, dx=-0.05), CARA("TOTO", "sorpresa", 0), SFX("whoosh", 0), SFX("plop", 0, at="fin")),
        # «¡pega, pega en la colita!» mueve la cola
        P(JA, "general", {"PIPO": (0.0, -0.5)}, *PI, GIRO("PIPO", 0, ang=125), A("PIPO", "meneo", 0, bpm=120), dict(mode="sparkle", who="PIPO"), SFX("brillito", 0, at="mitad"), sigue="PIPO", zoom=1.7),
    ],
    "Chorus 4": coro(JA, "PIPO", "TOTO", "LULA", [*PI, AMA], 0.0),
    "Verse 4": [
        # «¡Grrr, grrr, grrr!, me tropecé,»
        P(VA, "general", {RR: (-3.2, -0.4), "PIPO": (3.4, 0.2)}, *PI, G("rock36", (0.9, -0.9), 0.42, 0, solido=False), corre(RR, (0.1, -0.5)), CARA(RR, "risa", 0), SFX("rugido", 0)),
        # «¡poc!, me duele todo el pie.»
        P(VA, "general", {RR: (0.0, -0.5), "PIPO": (2.6, 0.0), "TOTO": (-2.5, 0.0)}, *PI, AMA, G("rock36", (-1.1, -0.9), 0.42, 0, solido=False), A(RR, "caer", 0), CARA(RR, "miedo", 0), caras("sorpresa", "PIPO", "TOTO"), SFX("choque", 0)),
        # «¡Mis bracitos no me llegan!»
        P(VA, "general", {RR: (0.0, -0.5)}, G("curita37_roja", (1.0, -0.9), 0.3, 0, solido=False), A(RR, "mirar_camara", 0), A(RR, "agacharse", 0), A(RR, "temblar", 0, hz=6, amp=0.5), CARA(RR, "triste", 0), SFX("boing", 0), SFX("boing", 0, at="mitad"), sigue=RR, zoom=2.5),
        # «¡Mis amigos me la pegan!»
        P(VA, "general", {RR: (0.0, -0.5), "PIPO": (1.9, -0.4), "TOTO": (-1.9, -0.4), "ZUMBI": (3.8, 0.2)}, *PI, AMA, ROJA, PIE, A("PIPO", "recoger", 0), A("TOTO", "saltitos", 0), CARA(RR, "risa", 0), caras("risa", "TOTO"), SFX("plop", 0), SFX("brillito", 0, at="mitad")),
    ],
    "Chorus 5": coro(VA, RR, "TOTO", "PIPO", [PIE, AMA, *PI], 0.0, c="ZUMBI"),
    "Verse 5": [
        # «¡Toc, toc, toc!, mi caparazón» la pelota rebota en el caparazón
        P(YA, "general", {"ABU": (0.2, -0.3), "TOTO": (3.0, 0.2)}, AMA, _vuela("ball", 0, [dict(obj=(0.5, -0.3, 1.25)), dict(obj=(0.5, -0.3, 2.05)), dict(obj=(0.5, -0.3, 1.25)), dict(obj=(0.5, -0.3, 1.95)), dict(obj=(0.5, -0.3, 1.25)), dict(obj=(2.0, -0.6, 2.2))], 1, 0.09, gira=500),
          CARA("ABU", "sorpresa", 0), CARA("TOTO", "sorpresa", 0), SFX("toctoc", 0)),
        # «¡pum!, se dio un gran coscorrón.» cae una sandía
        P(YA, "general", {"ABU": (0.2, -0.3), "TOTO": (3.0, 0.0), "PIPO": (-3.0, 0.0)}, AMA, *PI, _vuela("sandia33", 0, [dict(obj=(0.5, -0.3, 5.0)), dict(obj=(0.5, -0.3, 1.45)), dict(obj=(-1.2, -0.9, 1.7)), dict(obj=(-2.0, -1.0, 0.3))], 1, 0.15, gira=300), A("ABU", "caparazon", 0, delay=0.5), caras("miedo", "TOTO", "PIPO"), SFX("choque", 0)),
        # «Curita gigante y fuerte:» la traen entre todos
        P(YA, "general", {"ABU": (1.8, -0.3), "TOTO": (-3.6, -0.3), "PIPO": (-1.9, -0.3)}, AMA, *PI, _vuela("curita37_gigante", 0, [dict(obj=(-2.7, -0.5, 2.45)), dict(obj=(-1.2, -0.5, 2.6)), dict(obj=(0.3, -0.5, 2.45))], 1, 0.24, gira=0), corre("TOTO", (-1.3, -0.4)), corre("PIPO", (0.2, -0.4)), CARA("ABU", "sorpresa", 0), SFX("suspenso", 0)),
        # «¡uno, dos y tres, qué suerte!»
        P(YA, "general", {"ABU": (0.0, -0.4), "TOTO": (2.3, -0.2), "PIPO": (-2.3, -0.2)}, AMA, *PI, GIGA, *saltan("TOTO", "PIPO"), caras("risa", "TOTO", "PIPO"), A("ABU", "balancearse", 0), CARA("ABU", "risa", 0), SFX("plop", 0), SFX("tada", 0, at="mitad")),
    ],
    "Bridge": [
        # «¿Duele mucho? ¡Un poquitín!»
        P(YA, "general", {"TOTO": (-0.9, -0.5), "PIPO": (1.2, -0.4)}, AMA, *PI, GIRO("PIPO", 0, hacia="TOTO"), A("PIPO", "alcanzar", 0), A("TOTO", "temblar", 0), CARA("TOTO", "verguenza", 0), SFX("boing", 0, at="mitad")),
        # «¿Duele ahora? ¡Chiquitín!»
        P(YA, "general", {RR: (-0.8, -0.5), "ZUMBI": (1.1, -0.4)}, PIE, ROJA, A(RR, "saltitos", 0), GIRO("ZUMBI", 0, hacia=RR), CARA(RR, "sorpresa", 0), A("ZUMBI", "balancearse", 0), SFX("boing", 0)),
        # «¿Duele ahora? ¡No, no, no!»
        P(YA, "general", {"TOTO": (-2.0, -0.5), RR: (0.0, -0.6), "ZUMBI": (2.0, -0.3)}, AMA, PIE, ROJA, *[A(w, "meneo", 0, bpm=120) for w in ("TOTO", RR, "ZUMBI")], caras("risa", "TOTO", RR, "ZUMBI")),
        # «¡La curita lo curó!»
        P(YA, "general", {"TOTO": (-2.2, -0.4), RR: (-0.3, -0.7), "ZUMBI": (3.4, 0.1), "PIPO": (1.5, -0.5), "ABU": (-4.0, 0.3)}, *TODAS, *saltan("TOTO", RR, "PIPO"), A("ZUMBI", "ola", 0), caras("risa", "PIPO", RR), SFX("tada", 0)),
    ],
    "Verse 6": [
        # «Lula llora: plic, plic, ploc,»
        ("meadow", "LULA:sad", [dict(mode="quietos"), dict(mode="mundo", tema=JA), dict(mode="cam", vista="general", frm=0, fija=True, abierto=True, sigue="LULA", zoom=1.5), TARDE, dict(mode="pos", who="LULA", at=(0.0, -0.5)), dict(mode="rain", who="LULA", n=20), A("LULA", "mirar_camara", 0), CARA("LULA", "triste", 0), SFX("plop", 0), SFX("plop", 0, at="mitad")]),
        # «le duele el corazón.»
        ("meadow", "LULA:sad PIPO TOTO", [dict(mode="quietos"), dict(mode="mundo", tema=JA), dict(mode="cam", vista="general", frm=0, fija=True, abierto=True, punto=(0.2, -1.6, 0.95), zoom=1.3), TARDE, AMA, *PI, *[dict(mode="pos", who=w, at=a) for w, a in (("LULA", (0.6, -1.4)), ("PIPO", (-0.9, -1.6)), ("TOTO", (-3.3, -1.2)))], CARA("LULA", "triste", 0), caras("triste", "PIPO", "TOTO")[0], caras("triste", "PIPO", "TOTO")[1], WALK("PIPO", (-0.3, -1.6), 0)]),
        # «No hace falta una curita:» Toto trae una y Bombolín dice que no
        ("meadow", "LULA:sad PIPO TOTO", [dict(mode="quietos"), dict(mode="mundo", tema=JA), dict(mode="cam", vista="general", frm=0, fija=True, abierto=True, punto=(0.2, -1.6, 0.95), zoom=1.3), TARDE, AMA, *PI, *[dict(mode="pos", who=w, at=a) for w, a in (("LULA", (2.0, -1.3)), ("PIPO", (0.5, -1.7)), ("TOTO", (-1.3, -1.5)))],
                                          _vuela("curita37_amarilla", 0, [dict(who="TOTO", dx=-0.125, dy=0.04), dict(who="TOTO", dx=-0.125, dy=-0.05), dict(who="TOTO", dx=-0.125, dy=0.04)], 1, 0.10, gira=40), CARA("TOTO", "sorpresa", 0), A("PIPO", "girar", 0), CARA("LULA", "triste", 0)]),
        # «¡con abrazos se le quita!»
        ("meadow", "LULA:happy PIPO TOTO ZUMBI", [dict(mode="quietos"), dict(mode="mundo", tema=JA), dict(mode="cam", vista="general", frm=0, fija=True, abierto=True, punto=(0.2, -1.6, 0.95), zoom=1.3), TARDE, AMA, *PI, ROJA, *[dict(mode="pos", who=w, at=a) for w, a in (("LULA", (0.2, -1.4)), ("PIPO", (-2.3, -1.7)), ("TOTO", (2.7, -1.7)), ("ZUMBI", (4.3, -1.0)))],
                                                  WALK("LULA", (0.2, -1.5), 0, alto=0.1, libre=True, ya=True), A("PIPO", "abrazar", 0, hacia="LULA"), A("TOTO", "abrazar", 0, hacia="LULA"), dict(mode="heart", who="LULA"), SFX("abrazo", 0), SFX("brillito", 0, at="mitad")]),
    ],
    "Final Chorus": [
        # «¡Ay, ay, ay, qué bien estoy!»
        P(PL, "general", {"PIPO": (1.1, -0.7), "TOTO": (-1.6, -0.5), RR: (3.0, -0.5), "ZUMBI": (4.6, 0.1), "LULA": (-3.0, 1.6), "ABU": (-4.8, -0.5)}, *TODAS, *[A(w, "paso", 0, bpm=120) for w in ("PIPO", "TOTO", RR)], A("ZUMBI", "balancearse", 0), A("LULA", "balancearse", 0), SFX("tada", 0)),
        # «¡Mi curita muestro hoy!» Abu y Bombolín muestran la suya
        P(PL, "general", {"PIPO": (1.3, -0.6), "ABU": (-1.3, -0.3)}, *PI, GIGA, GIRO("PIPO", 0, ang=125), A("PIPO", "meneo", 0, bpm=120), A("ABU", "balancearse", 0), CARA("ABU", "risa", 0), SFX("brillito", 0)),
        # «¡Sopla, sopla: fu, fu, fu!»
        P(PL, "general", {"TOTO": (-1.2, -0.5), RR: (0.9, -0.5)}, AMA, PIE, GIRO("TOTO", 0, hacia=RR), *FU("TOTO"), A(RR, "balancearse", 0), CARA(RR, "risa", 0), SFX("soplido", 0)),
        # «¡Ya no duele! ¡Baila tú!»
        P(PL, "general", {"PIPO": (1.1, -0.7), "TOTO": (-1.6, -0.5), RR: (3.0, -0.5), "ZUMBI": (4.6, 0.1), "LULA": (-3.0, 1.6), "ABU": (-4.8, -0.5)}, *TODAS, *saltan("PIPO", "TOTO", RR), A("ZUMBI", "ola", 0), A("LULA", "ola", 0), A("PIPO", "mirar_camara", 0), caras("risa", "PIPO", "TOTO", RR), SFX("tada", 0)),
    ],
}

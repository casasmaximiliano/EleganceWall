"""Escenas de «¡Mío, mío, es mi helado!» (canciones/miohelado, twist infantil, 132 bpm; día 32, viernes 1/1).
La canción CUENTA la historia: cada verso es un plano con una acción grande (nadie baila en el lugar). No importa cancion.py."""
from eps_26_nuevo import A, CARA, ON, POSE, SFX, WALK, _vuela
from juegos import JUEGO

RR = "G:Rorro"
TARDE = dict(mode="luz", nivel="atardecer", frm=0, at="escena")


def H(n, who=RR, at=(0.52, 0.72), w=0.52, sp=None, **k):
    d = dict(anchor="bottom", mano=False, detras=False, fijo=True, adelante=True, tambalea=4.0)
    d.update(k)
    return ON(sp or f"helado36_{n}", who, 0, at=at, w=w, **d)


def GO(who, col):
    at, w = dict(TOTO=((0.0, 0.10), 0.50), ZUMBI=((0.0, 0.10), 0.50), PIPO=((0.0, 0.05), 0.60), ABU=((0.05, 0.12), 0.34)).get(who, ((0.0, 0.03), 0.62))
    return ON(f"gorro36_{col}", who, 0, at=at, w=w, mano=False, detras=False, fijo=True, magia=True)


def P(tema, vista, pos, *mas, sigue=None, zoom=None):
    """Un plano: tema, vista, {personaje: (x, y)} y lo que pasa."""
    c = dict(mode="cam", vista=vista, frm=0, fija=True, abierto=True)
    if sigue:
        c.update(sigue=sigue, zoom=zoom or 1.5)
    cast = " ".join(w + (":happy" if w == "LULA" else "") for w in pos)
    luz = [TARDE] if tema == "valle_tarde" else []
    st = [dict(mode="quietos"), dict(mode="mundo", tema=tema), c, *luz, *[dict(mode="pos", who=w, at=a) for w, a in pos.items()]]
    for x in mas:
        st += x if isinstance(x, list) else [x]
    return (tema, cast, cerca(st) if vista == "general" and not sigue else st)


def cerca(st, dy=-1.25, kx=0.88):
    """Los personajes más cerca de la cámara (se ven más grandes): baja y, junta un poco las x. Rosaura no se mueve."""
    def q(v):
        return (round(v[0] * kx, 2), round(v[1] + dy, 2), *v[2:]) if isinstance(v, tuple) and not isinstance(v[0], str) and v[1] < 2.3 else v
    out = []
    for it in st:
        it = dict(it)
        for k in ("at", "to", "en"):
            if k in it and it.get("mode") in ("pos", "ground", "walk", "vivo") and not str(it.get("who")).startswith("G:Rosaura"):
                it[k] = q(it[k])
        if it.get("mode") == "vuela":
            it["pts"] = [dict(z, obj=q(z["obj"])) if isinstance(z, dict) and "obj" in z else z for z in it["pts"]]
        out.append(it)
    return out


def corre(w, a, **k):
    return WALK(w, a, 0, correr=True, **k)


def saltan(*ws, **k):
    return [A(w, "saltar_alto", 0, **k) for w in ws]


def caras(emo, *ws):
    return [CARA(w, emo, 0) for w in ws]


Y, PL, VA, VT = "playa", "plaza", "valle_dinos", "valle_tarde"
_h = [GO("TOTO", "rosa"), GO("ZUMBI", "verde")]
_hats = [GO("PIPO", "rosa"), GO("ZUMBI", "verde"), GO("TOTO", "azul"), GO("ABU", "amarilla"), GO(RR, "choco")]

ESCENAS_MIOHELADO = {
    "Chorus": [
        # «¡Mío, mío, es mi helado!» Rorro escapa con la torre y todos detrás
        P(Y, "general", {RR: (-3.4, 0.0), "TOTO": (-5.2, 0.2), "PIPO": (-6.6, 0.6)}, H(5), corre(RR, (1.6, -0.2)), corre("TOTO", (-0.8, 0.0)), corre("PIPO", (-2.6, 0.4)), CARA(RR, "risa", 0), SFX("whoosh", 0)),
        # «¡No te doy ningún bocado!» Toto se acerca con la boca abierta y Rorro lo esquiva
        P(Y, "general", {RR: (0.8, -0.4), "TOTO": (-1.4, -0.2), "PIPO": (-3.2, 0.4)}, H(5), corre("TOTO", (0.4, -0.2)), corre(RR, (2.6, -0.5)), CARA("TOTO", "sorpresa", 0), SFX("boing", 0, at="mitad")),
        # «¡Mis bracitos son cortitos!» se estira y no llega
        P(Y, "general", {RR: (0.2, -0.4)}, H(5), A(RR, "mirar_camara", 0), A(RR, "estirarse", 0), CARA(RR, "sorpresa", 0), sigue=RR, zoom=1.9),
        # «¡No me llegan ni un poquito!» saltitos, y los amigos miran
        P(Y, "general", {RR: (0.6, -0.4), "TOTO": (-1.8, 0.0), "PIPO": (2.8, 0.2), "ZUMBI": (-3.6, 0.6)}, H(5), A(RR, "saltitos", 0), caras("sorpresa", "TOTO", "PIPO"), SFX("boing", 0), SFX("boing", 0, at="mitad")),
    ],
    "Verse 1": [
        # «¡Cinco sabores! Salto yo…» toma carrera y salta
        P(Y, "general", {RR: (-2.4, -0.2), "TOTO": (1.8, 0.0), "PIPO": (3.6, 0.6)}, H(5, tambalea=8.0), corre(RR, (0.2, -0.3)), A(RR, "saltar_alto", 0, delay=2.6), SFX("suspenso", 0), caras("sorpresa", "TOTO", "PIPO")),
        # «¡plof!, el rosa se cayó.»
        P(Y, "general", {RR: (0.0, -0.2), "TOTO": (2.0, -0.2), "PIPO": (-2.2, 0.2)}, H(4), caras("miedo", RR), caras("sorpresa", "TOTO", "PIPO"), A("PIPO", "saltar_alto", 0),
          _vuela("bola36_rosa", 0, [dict(who=RR, dx=-0.05, dy=-0.10), dict(who=RR, dx=0.06, dy=-0.30), dict(who="TOTO", dy=-0.22), dict(who="TOTO", dy=-0.04)], 1, 0.085, gira=200), SFX("pegote", 0, at="fin")),
        # «Un sombrero de color» Toto con el gorro
        P(Y, "castillo", {"TOTO": (4.6, 0.7)}, GO("TOTO", "rosa"), A("TOTO", "mirar_camara", 0), CARA("TOTO", "sorpresa", 0), A("TOTO", "temblar", 0, hz=9, amp=0.6), SFX("plop", 0), sigue="TOTO", zoom=1.15),
        # «tiene Toto, ¡huele a flor!»
        P(Y, "castillo", {"TOTO": (4.6, 0.9), "PIPO": (3.2, 1.3), "ZUMBI": (6.2, 1.2)}, GO("TOTO", "rosa"), A("TOTO", "girar", 0), caras("risa", "PIPO", "TOTO"), A("PIPO", "saltitos", 0), A("ZUMBI", "saltitos", 0)),
    ],
    "Chorus 2": [
        P(Y, "general", {RR: (3.2, 0.2), "TOTO": (5.0, 0.4), "ZUMBI": (6.4, 1.0)}, H(4), GO("TOTO", "rosa"), corre(RR, (-1.6, 0.0)), corre("TOTO", (0.8, 0.2)), corre("ZUMBI", (2.4, 0.8), alto=0.8, libre=True), CARA(RR, "risa", 0), SFX("whoosh", 0)),
        P(Y, "helados", {RR: (-6.2, 4.2), "ABU": (-9.2, 4.4)}, H(4), corre(RR, (-7.5, 3.5)), A("ABU", "girar", 0), CARA("ABU", "sorpresa", 0)),
        P(Y, "castillo", {RR: (4.6, 0.6)}, H(4), A(RR, "mirar_camara", 0), A(RR, "estirarse", 0), CARA(RR, "sorpresa", 0), sigue=RR, zoom=1.9),
        P(Y, "castillo", {RR: (4.0, 0.6), "PIPO": (5.8, 0.9)}, H(4), A(RR, "saltitos", 0), A("PIPO", "alcanzar", 0), SFX("boing", 0), SFX("boing", 0, at="mitad")),
    ],
    "Verse 2": [
        # «¡Cuatro sabores! Corro ya…» llegan corriendo a la plaza
        P(PL, "general", {RR: (-4.2, 0.0), "TOTO": (-5.8, 0.2), "ZUMBI": (-7.0, 0.8)}, H(4, tambalea=9.0), GO("TOTO", "rosa"), corre(RR, (1.8, -0.2)), corre("TOTO", (-1.4, 0.0)), corre("ZUMBI", (-3.0, 0.6), alto=0.8, libre=True), CARA(RR, "risa", 0), SFX("whoosh", 0)),
        # «¡plof!, el verde se me va.»
        P(PL, "general", {RR: (1.0, -0.2), "TOTO": (-1.4, 0.0)}, H(3), GO("TOTO", "rosa"), caras("miedo", RR), CARA("TOTO", "sorpresa", 0), A("TOTO", "saltar_alto", 0),
          _vuela("bola36_verde", 0, [dict(who=RR, dx=0.03, dy=-0.10), dict(who=RR, dx=0.09, dy=-0.20), dict(obj=(3.0, -1.0, 0.15))], 1, 0.08, gira=200), SFX("pegote", 0, at="mitad")),
        # «¡Rueda, rueda, qué veloz!»
        P(PL, "general", {"ZUMBI": (-4.6, 0.4), RR: (-1.0, 1.4)}, H(3), _vuela("bola36_verde", 0, [dict(obj=(-2.6, -0.8, 0.1)), dict(obj=(0.4, -1.0, 0.1)), dict(obj=(3.4, -0.6, 0.1))], 1, 0.08, gira=900, rueda=True), corre("ZUMBI", (1.6, 0.0), alto=0.4, libre=True), CARA(RR, "sorpresa", 0), SFX("whoosh", 0)),
        # «¡Zum, zum, zum!, y dice adiós.» la tapa el helado
        P(PL, "general", {"ZUMBI": (0.4, 0.0), "TOTO": (-2.0, 0.2)}, GO("TOTO", "rosa"), GO("ZUMBI", "verde"), A("ZUMBI", "girar", 0), CARA("ZUMBI", "sorpresa", 0), CARA("TOTO", "risa", 0), A("TOTO", "saltitos", 0), SFX("plop", 0), sigue="ZUMBI", zoom=1.4),
    ],
    "Chorus 3": [
        P(PL, "columpio", {RR: (0.2, 2.4), "TOTO": (-3.0, 2.4)}, H(3), GO("TOTO", "rosa"), corre(RR, (3.8, 2.2)), corre("TOTO", (0.2, 2.0)), CARA(RR, "risa", 0), SFX("whoosh", 0)),
        P(PL, "general", {RR: (2.4, 0.0), "PIPO": (-0.2, 0.0)}, H(3), corre("PIPO", (1.0, -0.1)), corre(RR, (-1.6, -0.6)), CARA("PIPO", "sorpresa", 0), SFX("boing", 0, at="mitad")),
        P(PL, "tobogan", {RR: (-1.4, 1.6)}, H(3), A(RR, "mirar_camara", 0), A(RR, "estirarse", 0), CARA(RR, "sorpresa", 0), sigue=RR, zoom=1.9),
        P(PL, "tobogan", {RR: (-1.8, 1.8), "TOTO": (-0.2, 1.2)}, H(3), GO("TOTO", "rosa"), A(RR, "saltitos", 0), A(RR, "senalar", 0, hacia="cielo"), CARA("TOTO", "sorpresa", 0), SFX("boing", 0)),
    ],
    "Verse 3": [
        # «¡Tres sabores! Subo así…» trepa la escalera del tobogán
        P(PL, "escalera", {RR: (-7.6, 9.4), "PIPO": (-5.0, 9.0)}, H(3, tambalea=7.0), JUEGO("tobogan", RR, 0, sube=4.4, trepa=True), CARA("PIPO", "sorpresa", 0), SFX("pasos", 0), SFX("suspenso", 0, at="mitad")),
        # «¡plof!, el azul cayó de aquí.»
        P(PL, "arriba", {RR: (-6.6, 7.6), "LULA": (-4.2, 8.0)}, H(2), JUEGO("tobogan", RR, 0, ya=True, queda=True), WALK("LULA", (-4.4, 7.8), 0, alto=0.9, libre=True, ya=True), CARA(RR, "miedo", 0),
          _vuela("bola36_azul", 0, [dict(who=RR, dx=0.03, dy=-0.12), dict(who=RR, dx=0.10, dy=-0.16), dict(who="LULA", dy=-0.02)], 1, 0.10, gira=160), SFX("pegote", 0, at="fin")),
        # «Lula prueba: ¡qué frescor!»
        P(PL, "general", {"LULA": (0.2, 0.2), "ZUMBI": (2.4, 0.2)}, GO("ZUMBI", "verde"), A("LULA", "mirar_camara", 0), A("LULA", "balancearse", 0), A("ZUMBI", "senalar", 0, hacia="LULA"), SFX("nam", 0), sigue="LULA", zoom=1.3),
        # «¡Se le cambia el color!»
        ("plaza", "LULA:happy PIPO ZUMBI", [dict(mode="quietos"), dict(mode="mundo", tema=PL), dict(mode="cam", vista="general", frm=0, fija=True, abierto=True), *[dict(mode="pos", who=w, at=a) for w, a in (("LULA", (0.2, 0.2)), ("PIPO", (-2.0, 0.0)), ("ZUMBI", (2.4, 0.2)))],
                                           GO("ZUMBI", "verde"), A("LULA", "girar", 0), dict(mode="sparkle", who="LULA"), CARA("LULA", "verguenza", 0), CARA("PIPO", "sorpresa", 0), *saltan("PIPO"), SFX("brillito", 0)]),
    ],
    "Verse 4": [
        # «¡Dos sabores! ¡Qué calor!» (el helado se inclina cada vez más)
        P(VA, "general", {RR: (-1.4, -0.4), "TOTO": (-3.6, 0.0), "PIPO": (3.0, 0.2)}, H(2, tambalea=12.0), GO("TOTO", "rosa"), corre(RR, (1.0, -0.5)), CARA(RR, "miedo", 0), caras("sorpresa", "TOTO", "PIPO"), SFX("suspenso", 0)),
        # «¡Se derriten, ay, qué horror!»
        P(VA, "general", {RR: (0.4, -0.4)}, H(2, tambalea=14.0), A(RR, "temblar", 0), CARA(RR, "miedo", 0), dict(sp="drop", em="•", mode="drip", who=RR), SFX("plop", 0), SFX("plop", 0, at="mitad"), sigue=RR, zoom=1.3),
        # «¡Plof!, el amarillo cayó…» Abu llega caminando justo abajo
        P(VA, "general", {RR: (0.8, -0.3), "ABU": (-3.4, -0.2)}, H(1), CARA(RR, "miedo", 0), WALK("ABU", (-1.8, -0.3), 0), CARA("ABU", "sorpresa", 0),
          _vuela("bola36_amarilla", 0, [dict(who=RR, dx=-0.03, dy=-0.10), dict(who=RR, dx=-0.09, dy=-0.30), dict(who="ABU", dx=0.04, dy=-0.05)], 1, 0.085, gira=200), SFX("pegote", 0, at="fin")),
        # «¡Abu Tortu lo atrapó!»
        P(VA, "general", {"ABU": (-0.6, -0.3), "TOTO": (-3.0, 0.2), "PIPO": (2.0, 0.2)}, GO("ABU", "amarilla"), GO("TOTO", "rosa"), A("ABU", "saltitos", 0), CARA("ABU", "risa", 0), *saltan("TOTO", "PIPO"), SFX("tada", 0), SFX("plop", 0)),
    ],
    "Verse 5": [
        # «Uno solo me quedó…»
        P(VT, "nido", {RR: (6.4, 1.2)}, H(1, sp="derretido36_1", tambalea=1.5), CARA(RR, "triste", 0), A(RR, "balancearse", 0), sigue=RR, zoom=1.2),
        # «y mirándolo estoy yo.»
        P(VT, "nido", {RR: (6.4, 1.2)}, H(1, sp="derretido36_1", tambalea=1.5), CARA(RR, "triste", 0), A(RR, "estirarse", 0), SFX("plop", 0)),
        # «¿Quién me ayuda, por favor?»
        P(VT, "general", {RR: (0.4, -0.4), "TOTO": (-2.4, 0.0), "PIPO": (-4.2, 0.4)}, H(1, sp="derretido36_1", tambalea=1.5), GO("TOTO", "rosa"), A(RR, "mirar_camara", 0), CARA(RR, "verguenza", 0), WALK("TOTO", (-1.6, -0.1), 0)),
        # «¡Con amigos es mejor!»
        P(VT, "general", {RR: (0.4, -0.4), "TOTO": (-1.6, -0.1), "PIPO": (-3.6, 0.2), "ZUMBI": (2.6, 0.2), "LULA": (4.4, 1.0)}, H(1, sp="derretido36_1", tambalea=1.5), *_h, corre("PIPO", (-2.9, 0.0)), *saltan("TOTO", "ZUMBI"), CARA(RR, "sorpresa", 0), dict(mode="heart", who="TOTO")),
    ],
    "Bridge": [
        # «¿Quién lo agarra? ¡Lo agarro yo!» Bombolín sostiene
        P(VT, "general", {"PIPO": (-0.8, -0.5), RR: (0.9, -0.4), "TOTO": (-3.0, 0.0)}, H(1, who="PIPO", at=(0.62, 0.72), w=0.42, adelante=False, tambalea=1.5), GO("TOTO", "rosa"), dict(mode="giro", who="PIPO", hacia=RR, frm=0, hasta=0), A(RR, "saltitos", 0), CARA("PIPO", "risa", 0)),
        # «¿Quién lo prueba? ¡Lo pruebo yo!» Rorro lame
        P(VT, "general", {"PIPO": (-0.8, -0.5), RR: (0.7, -0.4)}, H(1, who="PIPO", at=(0.62, 0.72), w=0.42, adelante=False, tambalea=1.5), dict(mode="giro", who="PIPO", hacia=RR, frm=0, hasta=0), dict(mode="giro", who=RR, hacia="PIPO", frm=0, hasta=0), CARA(RR, "risa", 0), A(RR, "saltitos", 0), SFX("nam", 0), SFX("nam", 0, at="fin"), sigue=RR, zoom=1.9),
        # «¿Uno tú y uno yo? ¡Que sí!» le toca a Toto
        P(VT, "general", {RR: (0.8, -0.4), "TOTO": (-1.0, -0.4), "ZUMBI": (2.8, 0.2)}, H(1), *_h, dict(mode="giro", who=RR, hacia="TOTO", frm=0, hasta=0), CARA("TOTO", "risa", 0), A("TOTO", "saltitos", 0), SFX("nam", 0)),
        # «¿Los dos juntos? ¡Juntos, así!»
        P(VT, "general", {RR: (0.6, -0.4), "TOTO": (-0.9, -0.4)}, H(1), GO("TOTO", "rosa"), A(RR, "saltar_alto", 0), A("TOTO", "saltar_alto", 0), *caras("risa", RR, "TOTO"), dict(mode="heart", who=RR), sigue=RR, zoom=1.2),
    ],
    "Final Chorus": [
        # «¡Tuyo y mío es el helado!» ronda de turnos
        P(VT, "general", {RR: (0.2, -0.5), "TOTO": (-1.7, -0.2), "PIPO": (1.9, -0.2), "ZUMBI": (3.6, 0.4), "LULA": (-3.8, 0.8)}, H(1), *_h, dict(mode="giro", who=RR, hacia="PIPO", frm=0, hasta=0), CARA("PIPO", "risa", 0), A("PIPO", "saltitos", 0), A("TOTO", "saltitos", 0), SFX("nam", 0)),
        # «¡Un bocado y un bocado!» le toca a Zumbi
        P(VT, "general", {RR: (0.2, -0.5), "ZUMBI": (2.6, 0.2), "PIPO": (-2.2, 0.0)}, H(1, tambalea=2.0), GO("ZUMBI", "verde"), corre("ZUMBI", (1.6, -0.3), alto=0.3, libre=True), dict(mode="giro", who=RR, hacia="ZUMBI", frm=0, hasta=0), CARA("ZUMBI", "risa", 0), A("PIPO", "aplaudir", 0), SFX("nam", 0), SFX("nam", 0, at="fin")),
        # «¡Mis bracitos son cortitos,» el paso del T-Rex
        P(VT, "general", {RR: (0.0, -0.5), "PIPO": (-2.0, -0.2), "TOTO": (2.0, -0.2)}, H(0, w=0.43, tambalea=2.0), GO("TOTO", "rosa"), A(RR, "mirar_camara", 0), A(RR, "saltitos", 0), A("PIPO", "meneo", 0, bpm=132), A("TOTO", "paso", 0, bpm=132), CARA(RR, "risa", 0)),
        # «pero juntos, qué larguitos!» abrazo de todos
        P(VT, "general", {RR: (0.0, -0.5), "PIPO": (-1.7, -0.4), "TOTO": (1.7, -0.4), "ZUMBI": (3.4, 0.4), "LULA": (-3.6, 0.6)}, H(0, w=0.43, tambalea=2.0), *_h, A("PIPO", "abrazar", 0, hacia=RR), *saltan(RR, "TOTO", "ZUMBI"), *caras("risa", RR, "TOTO", "PIPO"), dict(mode="heart", who=RR), SFX("tada", 0)),
    ],
}

# De la plaza al valle: la misma pregunta de siempre, con Abu que llega última
ESCENAS_MIOHELADO_VALLE = dict(ESCENAS_MIOHELADO, Chorus=[
    P(PL, "general", {RR: (-1.0, -0.2), "TOTO": (-3.0, 0.0), "PIPO": (-5.6, 0.4)}, H(2), GO("TOTO", "rosa"), corre(RR, (4.6, 0.0)), corre("TOTO", (2.2, 0.2)), corre("PIPO", (-1.0, 0.4)), CARA(RR, "risa", 0), SFX("whoosh", 0)),
    P(VA, "izq", {RR: (-4.6, 1.0), "TOTO": (-6.4, 1.4), "ZUMBI": (-7.2, 2.4)}, H(2), *_h, corre(RR, (-0.6, -0.6)), corre("TOTO", (-2.8, 0.0)), corre("ZUMBI", (-4.0, 1.2), alto=0.8, libre=True), SFX("whoosh", 0)),
    P(VA, "general", {RR: (0.0, -0.4)}, H(2), A(RR, "mirar_camara", 0), A(RR, "estirarse", 0), CARA(RR, "sorpresa", 0), sigue=RR, zoom=1.9),
    P(VA, "general", {RR: (0.6, -0.4), "TOTO": (-1.6, 0.0), "PIPO": (2.8, 0.2), "ABU": (-6.0, 1.0)}, H(2), GO("TOTO", "rosa"), A(RR, "saltitos", 0), WALK("ABU", (-4.4, 0.6), 0), caras("sorpresa", "TOTO", "PIPO"), SFX("boing", 0), SFX("boing", 0, at="mitad")),
])

# Final: todos con su gorro de sabor
ESCENAS_MIOHELADO_FIN = dict(ESCENAS_MIOHELADO, **{"Final Chorus": [
    P(VT, "general", {RR: (0.0, -0.5), "TOTO": (-1.8, -0.3), "PIPO": (1.8, -0.3), "ZUMBI": (0.9, 2.1), "ABU": (-4.0, 0.2)}, *_hats, *[A(w, "paso", 0, bpm=132) for w in ("TOTO", "PIPO")], A(RR, "saltitos", 0), A("ABU", "meneo", 0, bpm=132), *caras("risa", RR, "TOTO", "PIPO")),
    P(VT, "der", {RR: (2.4, 1.0), "TOTO": (0.8, 1.2), "PIPO": (4.0, 1.2)}, *_hats, A(RR, "girar", 0), A("TOTO", "girar", 0), A("PIPO", "girar", 0), *caras("risa", RR, "TOTO", "PIPO"), SFX("nam", 0)),
    P(VT, "general", {RR: (0.0, -0.6)}, GO(RR, "choco"), A(RR, "mirar_camara", 0), A(RR, "saltitos", 0), CARA(RR, "risa", 0), sigue=RR, zoom=1.9),
    P(VT, "general", {RR: (0.0, -0.5), "TOTO": (-1.8, -0.3), "PIPO": (1.8, -0.3), "ZUMBI": (0.9, 2.1), "ABU": (-4.0, 0.2), "G:Rosaura": (4.8, 3.2)}, *_hats, *saltan(RR, "TOTO", "PIPO", "ZUMBI"), POSE("G:Rosaura", "Rosaura mimo", 0), *caras("risa", RR, "TOTO", "PIPO"), dict(sp="confetti", em="•", mode="rain", confeti=True, n=50, frm=0), SFX("tada", 0)),
]})

# «¡Dos sabores!»: el segundo de música de antes de cantar también se ve en el valle (antes aparecía la plaza de la estrofa 3)
ESCENAS_MIOHELADO_CALOR = dict(ESCENAS_MIOHELADO, **{"Verse 3": ESCENAS_MIOHELADO["Verse 3"][:3] + [
    P(VA, "general", {RR: (-1.4, -0.4), "TOTO": (-3.6, 0.0), "PIPO": (3.0, 0.2)}, H(2, tambalea=12.0), GO("TOTO", "rosa"), A(RR, "mirar_camara", 0), CARA(RR, "miedo", 0))]})

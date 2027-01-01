"""Escenas de «¡Un, dos, Camilo!» (canciones/camilo, marcha de circo, 120 bpm; día 35, martes 5/1).
El estribillo se marcha y se corta de golpe cuando Camilo se sienta; cada estrofa es un intento que termina en caída. No importa cancion.py."""
from cancion_curita import P as _P
from cancion_miohelado import caras, corre, saltan
from eps_26_nuevo import A, CARA, G, GIRO, ON, POSE, SFX, WALK, _vuela

CA, ME, GA, BA = "G:Camilo", "G:Melchor", "G:Gaspar", "G:Baltasar"
DE, VA, PL, NP = "desierto", "valle_dinos", "plaza", "noche_plaza"
BPM = 120


def P(tema, vista, pos, *mas, **k):
    """Un plano con Camilo siempre coronado."""
    return _P(tema, vista, pos, *([POSE(CA, "Camilo corona", 0)] if CA in pos else []), *mas, **k)


def BOL(who=CA, at=(0.0, 0.27), w=0.52):
    return ON("bolsa39", who, 0, at=at, w=w, mano=False, fijo=True)


def marcha(*ws):
    return [A(w, "paso", 0, bpm=BPM) for w in ws]


def _estribillo(t, a, b, c):
    """Cuatro planos: marcha, la bolsa, ¿qué pasó?, ¡se sentó! (a, b, c: los que acompañan)."""
    return [
        P(t, "general", {CA: (-3.4, 0.5), a: (-0.8, -0.3), b: (1.2, -0.3)}, WALK(CA, (-1.8, 0.5), 0), WALK(a, (1.0, -0.3), 0), WALK(b, (3.0, -0.3), 0), SFX("tambor", 0)),
        P(t, "general", {CA: (0.4, 0.3), c: (-2.2, 0.0), b: (3.0, -0.3)}, BOL(), *marcha(c, b), A(CA, "balancearse", 0)),
        P(t, "general", {a: (-1.6, -0.4), b: (0.2, -0.4), CA: (3.0, 0.6)}, GIRO(a, 0, 0, hacia=CA), GIRO(b, 0, 0, hacia=CA), *caras("sorpresa", a, b), A(a, "pensar", 0)),
        P(t, "general", {CA: (0.6, 0.2), a: (-2.0, -0.3), c: (3.2, 0.0)}, A(CA, "sentarse", 0), SFX("plop", 0, at="mitad"), *saltan(a), CARA(c, "risa", 0)),
    ]


ESCENAS_CAMILO = {
    "Chorus": _estribillo(DE, "PIPO", "TOTO", "ZUMBI"),
    "Verse 1": [
        P(DE, "general", {CA: (1.8, 0.4), "PIPO": (-0.4, -0.2), "TOTO": (-2.2, -0.2), ME: (-4.0, 0.0)}, A("PIPO", "empujar", 0), A("TOTO", "empujar", 0), A(ME, "empujar", 0)),
        P(DE, "general", {"TOTO": (0.0, -0.4), CA: (2.6, 0.5)}, A("TOTO", "cansado", 0), CARA("TOTO", "verguenza", 0), SFX("jadeo", 0), A(CA, "balancearse", 0)),
        P(DE, "general", {CA: (1.8, 0.4), "PIPO": (-4.0, -0.2), "TOTO": (-5.6, -0.2), ME: (-7.0, 0.0)}, corre("PIPO", (-0.2, -0.2)), corre("TOTO", (-1.8, -0.2)), corre(ME, (-3.6, 0.0)), SFX("whoosh", 0)),
        P(DE, "general", {CA: (2.2, 0.5), "PIPO": (-0.2, -0.3), "TOTO": (-2.0, -0.4), ME: (-3.9, 0.0)}, A("PIPO", "caer", 0), A("TOTO", "caer", 0), A(ME, "caer", 0), SFX("plaf", 0), CARA(CA, "risa", 0)),
    ],
    "Chorus 2": _estribillo(PL, "TOTO", "PIPO", "ABU"),
    "Verse 2": [
        P(DE, "general", {CA: (3.4, 0.5), GA: (0.2, -0.1), BA: (-1.8, 0.0), "TOTO": (-3.8, -0.3)}, ON("soga39_larga", GA, 0, at=(0.55, 0.62), w=1.5, mano=False, detras=False, fijo=True), *[A(w, "jalar", 0) for w in (GA, BA, "TOTO")], SFX("soga", 0)),
        P(DE, "general", {GA: (1.6, 0.0), "TOTO": (-0.4, -0.4), "ZUMBI": (-2.4, 0.4)}, ON("soga39_larga", GA, 0, at=(0.55, 0.62), w=1.5, mano=False, detras=False, fijo=True), A(GA, "jalar", 0), A("TOTO", "jalar", 0), CARA("TOTO", "enojo", 0), A("ZUMBI", "girar", 0), SFX("soga", 0)),
        P(DE, "general", {CA: (2.8, 0.5), "TOTO": (-0.6, -0.3), GA: (-2.6, 0.0)}, A(CA, "girar", 0), *caras("sorpresa", "TOTO", GA), A(GA, "caer", 0), SFX("resorte", 0)),
        P(DE, "general", {"TOTO": (3.0, -0.2), "PIPO": (-1.4, -0.4), "ZUMBI": (-3.0, 0.4)}, WALK("TOTO", (-5.0, 3.6), 0, alto=3.6, libre=True), A("PIPO", "mirar_arriba", 0), A("ZUMBI", "mirar_arriba", 0), *caras("sorpresa", "PIPO", "ZUMBI"), SFX("boing", 0)),
    ],
    "Chorus 3": _estribillo(VA, "PIPO", "ZUMBI", "TOTO"),
    "Verse 3": [
        P(DE, "general", {CA: (-4.4, 0.5), "PIPO": (2.0, -0.3)}, ON("carrito31", CA, 0, at=(0.0, 0.98), w=0.95, mano=False, detras=False, fijo=True, anchor="bottom"), corre(CA, (1.0, 0.4)), A("PIPO", "saltitos", 0), SFX("rodar", 0)),
        P(VA, "general", {CA: (-5.0, 0.6), "TOTO": (-5.1, 0.55), "ZUMBI": (-6.4, 1.2)}, ON("carrito31", CA, 0, at=(0.0, 0.98), w=0.95, mano=False, detras=False, fijo=True, anchor="bottom"), corre(CA, (3.4, 0.6)), corre("TOTO", (3.3, 0.55), alto=1.5, libre=True), corre("ZUMBI", (0.4, 1.2), alto=1.0, libre=True), *caras("risa", "TOTO", "ZUMBI"), SFX("whoosh3", 0)),
        P(VA, "general", {CA: (-6.0, 0.4), "TOTO": (-6.1, 0.35)}, ON("carrito31", CA, 0, at=(0.0, 0.98), w=0.95, mano=False, detras=False, fijo=True, anchor="bottom"), corre(CA, (2.0, -0.2)), corre("TOTO", (1.9, -0.25), alto=1.5, libre=True), *caras("miedo", "TOTO", CA), SFX("frenar", 0, at="fin")),
    ],
    "Bridge": [
        P(NP, "general", {"TOTO": (-1.2, -0.4), CA: (1.4, 0.3)}, ON("pasto39", "TOTO", 0, at=(0.0, 0.04), w=0.5, mano=False, detras=False, fijo=True), A(CA, "decir_no", 0), CARA(CA, "triste", 0)),
        P(NP, "general", {"LULA": (-1.0, 0.6), CA: (1.4, 0.3), "ZUMBI": (-3.0, 0.2)}, ON("cobija26", CA, 0, at=(0.0, 0.42), w=0.7, mano=False, detras=False, fijo=True), A(CA, "decir_no", 0), CARA(CA, "triste", 0), A("LULA", "balancearse", 0)),
        P(NP, "general", {"PIPO": (-0.8, -0.3), CA: (1.3, 0.3)}, GIRO("PIPO", 0, 0, hacia=CA), A("PIPO", "abrazar", 0, hacia=CA), dict(mode="heart", who="PIPO"), CARA(CA, "triste", 0)),
    ],
    "Final Chorus": [
        P(NP, "general", {CA: (-6.0, 0.4), "PIPO": (1.0, -0.4), "TOTO": (3.0, -0.3)}, BOL(), corre(CA, (-0.8, 0.4)), *saltan("PIPO", "TOTO"), SFX("trompeta", 0)),
        P(NP, "der", {CA: (-3.0, 1.2), "ZUMBI": (-5.0, 1.8)}, BOL(), corre(CA, (4.6, 1.2)), corre("ZUMBI", (2.4, 1.8), alto=1.0, libre=True), CARA(CA, "risa", 0), SFX("whoosh3", 0)),
        P(NP, "general", {"LULA": (0.6, 0.5), "TOTO": (-1.4, -0.3), CA: (3.4, 0.6)}, CARA("TOTO", "triste", 0), CARA("LULA", "triste", 0), GIRO("LULA", 0, 0, hacia="TOTO"), A("LULA", "escuchar", 0)),
        P(NP, "general", {CA: (0.4, 0.3), "PIPO": (-1.8, -0.4), "TOTO": (2.6, -0.4), "ABU": (-4.0, 0.1), "ZUMBI": (4.4, 0.4)}, *saltan("PIPO", "TOTO", "ZUMBI"), A(CA, "saltitos", 0), *caras("risa", "PIPO", "TOTO", "ABU"), dict(mode="heart", who=CA), SFX("tada", 0)),
    ],
}

ESCENAS_CAMILO_FIN = dict(ESCENAS_CAMILO, **{"Final Chorus": [
    P("meadow", "general", {CA: (-5.6, 0.5), "PIPO": (0.8, -0.4), ME: (3.2, 0.1)}, corre(CA, (-1.2, 0.5)), *saltan("PIPO"), A(ME, "aplaudir", 0), SFX("trompeta", 0)),
    P("meadow", "general", {CA: (1.6, 0.4), "TOTO": (-0.8, -0.4), "ZUMBI": (-2.6, 0.3), GA: (4.2, 0.4)}, *marcha("TOTO", "ZUMBI"), A(CA, "saltitos", 0), A(GA, "aplaudir", 0), SFX("tambor", 0)),
    P("meadow", "general", {"PIPO": (-0.6, -0.4), "TOTO": (1.4, -0.4)}, GIRO("PIPO", 0, 0, hacia="TOTO"), A("PIPO", "abrazar", 0, hacia="TOTO"), *caras("risa", "PIPO", "TOTO"), dict(mode="heart", who="TOTO")),
    P("meadow", "general", {CA: (0.0, 0.3), "PIPO": (-2.0, -0.4), "TOTO": (2.2, -0.4), ME: (-4.2, 0.2), BA: (4.4, 0.2), "LULA": (-0.2, 2.4)}, *saltan("PIPO", "TOTO", CA), A(ME, "aplaudir", 0), A(BA, "aplaudir", 0), *caras("risa", "PIPO", "TOTO"), SFX("tada", 0)),
]})

"""Escenas de «¿De quién es?» (canciones/dequienes, cumbia con aire del desierto, 116 bpm; día 34, lunes 4/1).
Es una adivinanza: en cada verso Camilo está a la vista haciendo justo lo que dice la pista, y nadie se da cuenta.
No importa cancion.py."""
from cancion_curita import P
from cancion_miohelado import caras, corre, saltan
from eps_26_nuevo import A, CARA, G, GIRO, ON, POSE, SFX, WALK, _vuela

CA, CC, ME, GA, BA = "G:Camilo", "G:Camilo", "G:Melchor", "G:Gaspar", "G:Baltasar"
PL, DE, DN = "plaza", "desierto", "noche_desierto"
BPM = 116


def R(who, **k):
    """El regalo celeste en los brazos (o arriba de la cabeza, los que no tienen brazos)."""
    at, w = dict(PIPO=((0.0, 0.66), 0.46), TOTO=((0.0, 0.05), 0.40), ZUMBI=((0.0, 1.02), 0.5), ABU=((0.0, 0.05), 0.3), LULA=((0.0, 0.08), 0.3)).get(who, ((0.0, 0.10), 0.34))
    return ON("regalo39", who, 0, at=at, w=w, **{"mano": False, "detras": False, "fijo": True, "adelante": who == "PIPO", **k})


def REG(at, alto=1.0):
    return G("regalo39", at, alto, 0, solido=False, mostrar=True)


def baile(*ws, que="paso"):
    return [A(w, que, 0, bpm=BPM) for w in ws]


def toca(who):
    """«¡Toca, toca, tac, tac, tac!»: golpecitos en la caja."""
    return [A(who, "aplaudir", 0), SFX("toctoc", 0)]


_hue = [dict(sp="etiqueta39_pies", em="•", mode="ficha", x=0.87, y=0.20, size=0.26, frm=0, hasta=9)]
_pes = [dict(sp="etiqueta39_pestanas", em="•", mode="ficha", x=0.87, y=0.20, size=0.26, frm=0, hasta=9)]
_jor = [dict(sp="etiqueta39_jorobas", em="•", mode="ficha", x=0.87, y=0.20, size=0.26, frm=0, hasta=9)]

ESCENAS_DEQUIENES = {
    "Chorus": [
        P(PL, "general", {"PIPO": (-1.7, -0.4), "TOTO": (1.9, -0.3), "ZUMBI": (3.7, 0.2), CA: (-4.4, 1.0)}, REG((0.2, -0.9), 0.7), *baile("PIPO", "TOTO", "ZUMBI"), A(CA, "balancearse", 0)),
        P(PL, "general", {"TOTO": (-1.9, -0.4), "PIPO": (1.5, -0.4), CA: (4.2, 0.9)}, REG((0.1, -0.9), 0.7), *toca("PIPO"), A("TOTO", "saltitos", 0), A(CA, "decir_si", 0)),
        P(PL, "der", {"PIPO": (-2.0, 1.0), "TOTO": (-3.6, 1.2), "ZUMBI": (-5.0, 1.8)}, R("PIPO"), corre("PIPO", (3.0, 1.0)), corre("TOTO", (1.2, 1.2)), corre("ZUMBI", (-0.4, 1.8), alto=0.7, libre=True), SFX("whoosh", 0)),
        P(PL, "general", {"PIPO": (0.0, -0.5), "TOTO": (-2.0, -0.2), CA: (2.6, 0.9)}, R("PIPO"), A("PIPO", "pensar", 0), A("TOTO", "girar", 0), CARA("TOTO", "sorpresa", 0), A(CA, "saltitos", 0)),
    ],
    "Verse 1": [
        # «Deja huellas al andar,» Camilo pasa por atrás dejando huellas
        P(PL, "general", {CA: (-4.4, 1.4), "PIPO": (1.6, -0.5), "TOTO": (3.2, -0.3)}, *_hue, WALK(CA, (-0.6, 1.4), 0), A("PIPO", "mirar_abajo", 0), A("TOTO", "mirar_abajo", 0)),
        P(PL, "general", {"PIPO": (-3.0, -0.4), "TOTO": (-4.8, 0.0), CA: (0.4, 0.6)}, *_hue, WALK(CA, (3.6, 0.6), 0), WALK("PIPO", (0.2, -0.4), 0), WALK("TOTO", (-1.8, 0.0), 0), SFX("pasos", 0)),
        P(PL, "general", {"TOTO": (0.0, -0.5)}, *_hue, A("TOTO", "saltitos", 0), CARA("TOTO", "risa", 0), sigue="TOTO", zoom=1.7),
        P(PL, "general", {CA: (-1.0, 0.6), "TOTO": (1.2, -0.4), "ZUMBI": (3.0, 0.3)}, *_hue, *baile(CA, "TOTO", "ZUMBI"), SFX("pasos", 0)),
    ],
    "Chorus 2": [
        P(DE, "general", {"LULA": (-1.2, 0.6), "TOTO": (1.0, -0.4), "PIPO": (2.9, -0.2), CA: (-4.2, 1.0)}, R("TOTO"), *baile("TOTO", "PIPO"), A("LULA", "girar", 0), A(CA, "balancearse", 0)),
        P(DE, "general", {"PIPO": (1.4, -0.4), "TOTO": (-1.9, -0.4), "ABU": (-4.0, 0.1), CA: (4.2, 0.9)}, REG((0.0, -0.9), 0.7), *toca("PIPO"), A("TOTO", "saltitos", 0), A("ABU", "balancearse", 0), A(CA, "decir_si", 0)),
        P(DE, "general", {"TOTO": (-4.6, 0.0), "PIPO": (-3.0, -0.3), "ZUMBI": (-5.6, 0.8)}, R("PIPO"), corre("PIPO", (2.6, -0.3)), corre("TOTO", (0.8, 0.0)), corre("ZUMBI", (-0.8, 0.8), alto=0.7, libre=True), SFX("whoosh", 0)),
        P(DE, "general", {"PIPO": (-0.4, -0.5), "TOTO": (-2.2, -0.2), CA: (2.2, 0.8)}, R("PIPO"), A("PIPO", "pensar", 0), A("TOTO", "girar", 0), A(CA, "saltitos", 0)),
    ],
    "Verse 2": [
        # «Tiene ojitos que hacen clin» primer plano de Camilo
        P(DE, "general", {CA: (0.0, -0.4)}, *_pes, A(CA, "mirar_camara", 0), SFX("ding", 0), sigue=CA, zoom=1.9),
        P(DE, "general", {"LULA": (-1.2, 0.0), CA: (1.6, 0.4)}, *_pes, A("LULA", "balancearse", 0), A(CA, "balancearse", 0), dict(mode="heart", who="LULA")),
        # «Si la arena quiere entrar,»
        P(DE, "general", {CA: (1.4, 0.2), "TOTO": (-0.8, -0.4), "PIPO": (-2.6, -0.2)}, dict(mode="tormenta", frm=0, hasta=0, fuerza=0.9), A("TOTO", "taparse", 0), A("PIPO", "taparse", 0), A(CA, "mirar_camara", 0), SFX("viento_golpe", 0)),
        P(DE, "general", {CA: (0.4, 0.0), "TOTO": (-2.0, -0.3), "PIPO": (2.6, -0.3)}, *_pes, A(CA, "decir_no", 0), *saltan("TOTO", "PIPO"), *caras("risa", "TOTO", "PIPO"), SFX("ding", 0), SFX("ding", 0, at="mitad")),
    ],
    "Chorus 3": [
        P(DE, "general", {"ABU": (-1.4, 0.0), "ZUMBI": (0.4, 0.2), "TOTO": (2.0, -0.4), CA: (-4.4, 0.8)}, R("TOTO"), *baile("TOTO", "ZUMBI"), A("ABU", "balancearse", 0), A(CA, "balancearse", 0)),
        P(DE, "general", {"PIPO": (-1.4, -0.4), "TOTO": (1.9, -0.4), CA: (4.4, 0.9)}, REG((0.0, -0.9), 0.7), *toca("PIPO"), A("TOTO", "saltitos", 0), A(CA, "decir_si", 0)),
        P(DE, "general", {"PIPO": (4.4, -0.3), "TOTO": (5.8, 0.0), "LULA": (6.4, 1.4)}, R("PIPO"), corre("PIPO", (-2.4, -0.3)), corre("TOTO", (-0.6, 0.0)), corre("LULA", (1.2, 1.4), alto=0.5, libre=True), SFX("whoosh", 0)),
        P(DE, "general", {"PIPO": (0.2, -0.5), "TOTO": (-1.8, -0.2), "ABU": (-3.6, 0.2), CA: (2.8, 0.8)}, R("PIPO"), A("PIPO", "pensar", 0), A("TOTO", "girar", 0), A("ABU", "mirar_camara", 0), A(CA, "saltitos", 0)),
    ],
    "Verse 3": [
        # «En su espalda, ¡qué emoción!,»
        P(DE, "general", {CA: (0.2, 0.2), "PIPO": (-2.6, -0.3)}, *_jor, GIRO(CA, 0, 0, ang=90), A("PIPO", "senalar", 0, hacia=CA), CARA("PIPO", "sorpresa", 0)),
        P(DE, "general", {CA: (0.2, 0.2), "TOTO": (-2.4, -0.3), "ZUMBI": (2.8, 0.2)}, *_jor, GIRO(CA, 0, 0, ang=90), *saltan("TOTO", "ZUMBI"), SFX("ding", 0), SFX("ding", 0, at="mitad")),
        P(DE, "general", {"TOTO": (-1.4, -0.4), "PIPO": (0.4, -0.5), "ZUMBI": (2.2, 0.0), CA: (4.4, 0.9)}, *saltan("TOTO", "PIPO", "ZUMBI"), A(CA, "saltitos", 0), *[SFX("boing", 0, at=a) for a in ("inicio", "mitad")]),
        P(DE, "general", {"TOTO": (-1.4, -0.4), "PIPO": (0.4, -0.5), "ZUMBI": (2.2, 0.0), CA: (4.4, 0.9)}, A("TOTO", "caer", 0), A("PIPO", "agacharse", 0), A("ZUMBI", "girar", 0), A(CA, "agacharse", 0), SFX("plop", 0), SFX("plop", 0, at="mitad")),
    ],
    "Bridge": [
        # «¿Es un pato? ¡Cua! ¡Que no!» los amigos imitan al animal
        P(DN, "general", {"ABU": (-3.0, 0.0), "TOTO": (-0.4, -0.4), CA: (2.8, 0.6)}, ON("duck", "TOTO", 0, at=(0.0, 0.03), w=0.42, mano=False, detras=False, fijo=True), A("TOTO", "balancearse", 0), A(CA, "decir_no", 0)),
        P(DN, "general", {"PIPO": (-0.4, -0.4), "TOTO": (-2.4, -0.1), CA: (2.6, 0.6)}, A("PIPO", "agacharse", 0), A(CA, "decir_no", 0), A("TOTO", "pensar", 0)),
        P(DN, "general", {"ZUMBI": (-0.4, 0.0), "TOTO": (-2.4, -0.2), CA: (2.6, 0.6)}, A("ZUMBI", "girar", 0), A(CA, "decir_no", 0), A("TOTO", "saltitos", 0)),
        # «¿Quién será? ¡Ya lo sé yo!» todos se dan vuelta a la vez
        P(DN, "general", {"PIPO": (-1.4, -0.5), "TOTO": (-3.2, -0.2), "ABU": (-5.0, 0.2), CA: (2.0, 0.4)}, *[GIRO(w, 0, 0, hacia=CA) for w in ("PIPO", "TOTO", "ABU")], *caras("sorpresa", "PIPO", "TOTO", "ABU"), A(CA, "mirar_camara", 0), SFX("tada", 0, at="mitad")),
    ],
    "Final Chorus": [
        P(DN, "general", {CA: (0.0, 0.3), "PIPO": (-2.2, -0.4), "TOTO": (2.4, -0.4), "ZUMBI": (4.0, 0.3)}, *saltan("PIPO", "TOTO", "ZUMBI"), A(CA, "saltitos", 0), *caras("risa", "PIPO", "TOTO"), SFX("tada", 0)),
        P(DN, "general", {"PIPO": (-1.4, -0.4), CA: (1.8, 0.3), "TOTO": (-3.4, -0.2)}, REG((0.1, -0.9), 0.7), *toca("PIPO"), A("TOTO", "saltitos", 0), A(CA, "balancearse", 0)),
        P(DN, "general", {CA: (-3.4, 0.4), ME: (1.4, 0.2), GA: (3.0, 0.3)}, ON("bolsa39", CA, 0, at=(0.17, 0.25), w=0.46, mano=False, fijo=True), WALK(CA, (-0.8, 0.4), 0), A(ME, "aplaudir", 0), A(GA, "aplaudir", 0)),
        P(DN, "general", {CA: (0.2, 0.3), "PIPO": (-1.9, -0.4), "TOTO": (2.4, -0.4), "LULA": (-3.8, 0.8), "ABU": (4.4, 0.1)}, R("PIPO"), *saltan("TOTO"), A("PIPO", "saltitos", 0), A(CA, "saltitos", 0), A("LULA", "girar", 0), dict(mode="heart", who=CA), SFX("tada", 0)),
    ],
}

_cor = POSE(CC, "Camilo corona", 0)
# Final: la fiesta con Camilo coronado
ESCENAS_DEQUIENES_FIN = dict(ESCENAS_DEQUIENES, **{"Final Chorus": [
    P(DN, "general", {CC: (0.0, 0.3), "PIPO": (-2.0, -0.4), "TOTO": (2.2, -0.4), ME: (-4.0, 0.4), BA: (4.2, 0.4)}, _cor, *saltan("PIPO", "TOTO"), A(CC, "saltitos", 0), A(ME, "aplaudir", 0), A(BA, "aplaudir", 0), dict(sp="star", em="•", mode="rain", n=18), SFX("tada", 0)),
    P(DN, "general", {CC: (0.0, 0.2), "ZUMBI": (-2.0, 0.2), "LULA": (2.2, 0.5), "ABU": (-3.8, 0.1)}, _cor, *baile("ZUMBI", CC), A("LULA", "girar", 0), A("ABU", "balancearse", 0)),
    P(DN, "general", {CC: (0.0, -0.3)}, _cor, A(CC, "girar", 0), SFX("whoosh", 0), sigue=CC, zoom=1.7),
    P(DN, "general", {CC: (0.0, 0.3), "PIPO": (-1.6, -0.4), "TOTO": (1.8, -0.4), "ZUMBI": (3.4, 0.3), "ABU": (-3.4, 0.1), GA: (5.0, 0.6)}, _cor, *saltan("PIPO", "TOTO", "ZUMBI", CC), *caras("risa", "PIPO", "TOTO", "ABU"), dict(mode="heart", who=CC), SFX("tada", 0)),
]})

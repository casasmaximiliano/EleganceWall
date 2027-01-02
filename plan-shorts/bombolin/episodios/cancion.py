"""Video musical de una canción (horizontal 1920x1080 o vertical 1080x1920, 60 fps) con letra tipo karaoke.

La canción se genera aparte (ElevenLabs Music, con plan de composición en JSON: secciones, duración y letra).
Este script arma las escenas siguiendo las secciones, hace bailar a los personajes al ritmo y muestra la letra.

Uso: python3 cancion.py ID SALIDA.mp4 [--vertical] [--desde S --hasta S]   (ID = carpeta en canciones/: plic, correr)
Variables: las mismas del programa (BOMBOLIN_ESTILO=2, BOMBOLIN_SPRITES3D, BOMBOLIN_BG3D, BOMBOLIN_OBJ3D,
BOMBOLIN_VISTAS y BOMBOLIN_RIG para el mundo 3D).

Montaje (1/12): si la canción trae «apertura» en SONGS (lista de secciones), el video arranca con esas secciones
(p. ej. el primer estribillo, con los personajes corriendo) y después va la canción entera desde el principio; con
--vertical y «short», el short es solo esas secciones (p. ej. estribillos y final, menos de 60 s). La letra karaoke
usa los tiempos de cada palabra en las dos partes (montaje()). --orden original lo desactiva.
Escenas en el mundo 3D: dict(mode="mundo", tema="pista") + race3d/pos/cam como en staging.py (ver _escena()).
Pruebas: --res 960x540 --cuadros 0.5,4,10 SALIDA_CARPETA guarda PNG sueltos e imprime la vista de cada frase.
"""
import argparse
import json
import math
import re
import unicodedata
import os
import subprocess
import sys

import numpy as np
from PIL import ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import episode as E  # noqa: E402
import programa as P  # noqa: E402

R = E.R
SR = R.SR
BPM = 112

CANC = os.path.join(os.path.dirname(HERE), "canciones")  # canciones/<id>/plan.json, cancion.mp3 y cancion_align.json

# Escenas de «Plic, plic, ploc» por sección: fondo, personajes y puesta en escena (misma sintaxis que staging.py)
ESCENAS = {
    "Intro": [("meadow", "PIPO LULA:calm", [dict(sp="raincloud", em="🌧️", mode="sky", x=0.5, y=0.16, size=0.24),
                                             dict(mode="rain", n=25)])],
    "Verse 1": [("room", "PIPO LULA:calm", [dict(mode="rain", n=30), dict(sp="umbrella", em="☂️", mode="ground", x=0.1, size=0.22)]),
                ("night", "PIPO LULA:sad ZUMBI", [dict(mode="rain", n=60), dict(mode="flash", lines=[1])])],
    "Chorus": [("meadow", "PIPO TOTO LULA:happy ZUMBI", [dict(mode="rain", n=25),
                                                        dict(mode="puddle", x=0.3, w=0.2, col=(80, 160, 240)),
                                                        dict(mode="puddle", x=0.7, w=0.22, col=(80, 160, 240)),
                                                        dict(em="💦", mode="orbit", who="TOTO", n=3, size=0.06)]),
               ("meadow", "PIPO TOTO LULA:happy ZUMBI", [dict(sp="rainbow", em="🌈", mode="sky", x=0.5, y=0.2, size=0.3),
                                                        dict(mode="puddle", x=0.5, w=0.3, col=(80, 160, 240))])],
    "Verse 2": [("night", "PIPO LULA:sad", [dict(mode="rain", n=60), dict(mode="flash", lines=[0])]),
                ("room", "PIPO LULA:calm TOTO", [dict(mode="dark", alpha=90),
                                                 dict(sp="teddy", em="🧸", mode="on", who="PIPO", at=(0.05, 0.62), w=0.55)])],
    "Bridge": [("meadow", "PIPO LULA:happy ZUMBI", [dict(sp="rainbow", em="🌈", mode="sky", x=0.5, y=0.2, size=0.34),
                                                   dict(mode="sparkle", who="LULA")])],
    "Final Chorus": [("meadow", "PIPO TOTO LULA:happy ZUMBI", [dict(sp="rainbow", em="🌈", mode="sky", x=0.5, y=0.18, size=0.3),
                                                              dict(mode="puddle", x=0.5, w=0.3, col=(80, 160, 240)),
                                                              dict(sp="kite", em="🪁", mode="on", who="PIPO", at=(0.95, -0.55), w=0.75, rot=-12)]),
                     ("meadow", "PIPO TOTO LULA:happy ZUMBI ABU", [dict(sp="rainbow", em="🌈", mode="sky", x=0.5, y=0.18, size=0.3),
                                                                  dict(mode="sparkle", who="PIPO")])],
    "Outro": [("meadow", "PIPO TOTO LULA:happy ZUMBI ABU", [dict(sp="rainbow", em="🌈", mode="sky", x=0.5, y=0.18, size=0.3)])],
}


# «¡A correr!» (la canción de la carrera) en la pista 3D del mundo (tema «pista», race3d): corren de perfil por sus
# carriles y la cámara cambia (largada de 3/4, seguimiento, lateral cerca, la meta de 3/4 y la llegada de frente).
# Un renglón por escena (cortes cada 4-6 s) y sin rotar las opciones: cada renglón tiene su tramo y su cámara.
# carril 0 = el más cercano a la cámara de costado. Si la pista no está renderizada, queda la carrera 2.5D («race»).
_M = dict(mode="mundo", tema="pista")
_VUELO = {"ZUMBI": 0.35}
_CARR = {"PIPO": 0, "ZUMBI": 1, "TOTO": 2, "ABU": 3, "G:Guepardo": 2, "G:Canguro": 2}


def _r3(tramo, quien, **kw):
    return dict(mode="race3d", tramo=tramo, corredores=quien, carril={w: _CARR[w] for w in quien}, vuelo=_VUELO, **kw)


def _cam(vista, frm=0):
    return dict(mode="cam", vista=vista, frm=frm, grupo=(vista == "seguimiento"))


# En vertical: la lateral cercana no deja encuadrar al grupo sin cortar caras (el motor caía en «largada», de
# lejos), así que va el seguimiento con un tramo más largo; Bombolín en el carril del medio (el encuadre del
# grupo deja afuera a los de las puntas) y los corrimientos a la mitad (todos dentro del plano angosto).
_VERT_CAM = {"lateral_cerca": ("seguimiento", (0.45, 0.72))}
_LLEGADA_V = ("PIPO", "TOTO", "ZUMBI")
_SEGUIR_V = ("PIPO", "ZUMBI", "ABU", "G:Guepardo", "G:Canguro")
_CARR_V = {"PIPO": 2, "TOTO": 1, "ZUMBI": 3, "ABU": 4, "G:Guepardo": 1, "G:Canguro": 1}


def para_vertical(segs):
    """Ajusta las escenas del mundo 3D de «¡A correr!» al short vertical (ver _VERT_CAM y _CARR_V)."""
    for sg in segs:
        mu = sg.get("mundo")
        if not mu:
            continue
        mu = sg["mundo"] = dict(mu)
        sg["sin_entrada"] = True  # sin la entrada saltando desde el borde (en el plano angosto quedaba cortado)
        cams, tramo = [], None
        for c in mu.get("cam", []):
            if c["vista"] in _VERT_CAM:
                v, tramo = _VERT_CAM[c["vista"]]
                c = dict(c, vista=v, grupo=True)
            cams.append(c)
        mu["cam"] = cams
        elenco = sg.get("vert_elenco")
        if not elenco and any(c["vista"] == "llegada" for c in cams):
            elenco = _LLEGADA_V
        if not elenco and any(c["vista"] == "seguimiento" for c in cams):
            elenco = _SEGUIR_V  # en el plano angosto, de a cuatro las puntas quedaban cortadas
        if elenco:
            # de frente en la llegada no entran cinco en el plano angosto (el motor se iba a la meta de 3/4, de lejos):
            # quedan Bombolín en el medio, Toto y Zumbi
            fuera = [w for w in sg["chars"] if w not in elenco]
            sg["chars"] = [w for w in sg["chars"] if w in elenco]
            mu["pos"] = [x for x in mu.get("pos", []) if x["who"] not in fuera]
            if mu.get("race3d"):
                mu["race3d"] = dict(mu["race3d"], corredores=[w for w in mu["race3d"]["corredores"] if w not in fuera])
        r3 = mu.get("race3d")
        if r3:
            r3 = dict(r3, carril={w: _CARR_V.get(w, i) for i, w in enumerate(r3["corredores"])},
                      lead={w: [x * 0.5 for x in v] for w, v in r3.get("lead", {}).items()})
            if tramo:
                r3["tramo"] = tramo
            elif any(c["vista"] == "seguimiento" for c in cams) and r3.get("tramo", (0, 1))[0] < 0.25:
                a_, b_ = r3["tramo"]  # lejos de los postes de la largada (en el plano angosto cruzan las caras)
                r3["tramo"] = (0.25, min(0.85, b_ + 0.25 - a_))
            mu["race3d"] = r3
    return segs


_LULA_META = dict(mode="pos", who="LULA", at=(21.0, -4.6), libre=True)  # antes de la meta, fuera de los carriles
_CONF = dict(sp="confetti", em="🎉", mode="sky", x=0.5, y=0.2, size=0.3)
_ESTRIBILLO_CORRER = [
    # «¡A correr, a correr, un pasito y otro más!»: todos corriendo de perfil, la cámara los sigue
    ("meadow", "PIPO TOTO ZUMBI", [_M, _r3((0.14, 0.52), ["PIPO", "TOTO", "ZUMBI"], v0=4.0, v=[4.0],
                                            lead=dict(ZUMBI=[1.6], TOTO=[-1.4])), _cam("seguimiento"),
                                   dict(mode="race", v0=0.4, v=[0.42])]),
    # «¡A correr, a correr, nadie se queda atrás!»: de cerca, pasando por x = 8 (lateral_cerca)
    ("meadow", "PIPO TOTO ZUMBI", [_M, _r3((0.59, 0.65), ["PIPO", "TOTO", "ZUMBI"], v0=3.0, v=[3.0],
                                            lead=dict(ZUMBI=[0.6], TOTO=[-1.0])), _cam("lateral_cerca"),
                                   dict(mode="race", v0=0.4, v=[0.42])]),
    # «Si un amigo se cayó»: la meta de 3/4
    ("meadow", "PIPO TOTO ZUMBI", [_M, _r3((0.765, 0.855), ["PIPO", "TOTO", "ZUMBI"], v0=4.0, v=[4.0]), _cam("der"),
                                   _LULA_META, dict(mode="race", v0=0.35, v=[0.35]),
                                   dict(mode="vertical", elenco=["PIPO", "ZUMBI"])]),
    # «¡lo ayudamos, sí señor!»: llegan de frente y frenan después de la meta
    ("meadow", "PIPO TOTO ZUMBI LULA:happy", [_M, _r3((0.85, 0.95), ["PIPO", "TOTO", "ZUMBI"], v0=4.0, stop_at=3.2),
                                              _cam("llegada"), _LULA_META,
                                              dict(mode="race", v0=0.6, stop_at=1.4)]),
]
ESCENAS_CORRER = {
    # «¡En sus marcas, listos... ya!»: en la largada de 3/4 y arrancan con el «¡ya!». Abu da la largada desde el
    # costado de enfrente, con la bandera clavada en el piso a su lado (no en la mano: así no la atraviesa)
    "Intro": [("meadow", "PIPO ZUMBI TOTO ABU", [
        _M, _r3((0.069, 0.20), ["PIPO", "ZUMBI", "TOTO"], v0=0.0, v=[3.0], arranque=5.35), _cam("izq"),
        dict(mode="pos", who="ABU", at=(-21.5, 5.8), libre=True),
        dict(sp="flag", em="🚩", mode="ground", at=(-20.4, 6.4), alto=1.5, solo3d=True),
        dict(mode="race", v=[0.0]), dict(sp="start_line", em="🏁", mode="ground", x=0.5, size=0.1, solo25d=True)])],
    "Verse 1": [
        # «Zumbi vuela, zum, zum, zum»
        ("meadow", "PIPO ZUMBI TOTO ABU", [_M, _r3((0.20, 0.42), ["PIPO", "ZUMBI", "TOTO", "ABU"], v0=3.0, v=[3.2],
                                                   lead=dict(ZUMBI=[1.6], TOTO=[-1.2], ABU=[-2.8])), _cam("seguimiento"),
                                           dict(mode="race", v0=0.3, v=[0.35], lead=dict(ZUMBI=[0.08], ABU=[-0.05]))]),
        # «Toto rueda, pum, pum, pum»
        ("meadow", "PIPO ZUMBI TOTO ABU", [_M, _r3((0.42, 0.56), ["PIPO", "ZUMBI", "TOTO", "ABU"], v0=3.0, v=[3.0],
                                                   lead=dict(TOTO=[1.5], ZUMBI=[-1.4], ABU=[-3.0])), _cam("general"),
                                           dict(mode="race", v0=0.3, v=[0.3])]),
        # «Bombolín salta sin parar»: de cerca
        ("meadow", "PIPO ZUMBI TOTO", [_M, _r3((0.59, 0.65), ["PIPO", "ZUMBI", "TOTO"], v0=3.0, v=[3.0],
                                               lead=dict(PIPO=[0.6])), _cam("lateral_cerca"),
                                       dict(mode="race", v0=0.3, v=[0.3])]),
        # «¡y Abu Tortu va a llegar!»: la cámara sigue a Abu, que viene atrás tranquila
        ("meadow", "ABU PIPO", [_M, _r3((0.30, 0.40), ["ABU", "PIPO"], v0=2.0, v=[2.0], lead=dict(PIPO=[1.0])),
                                _cam("seguimiento"), dict(mode="race", v0=0.12, v=[0.12])]),
    ],
    "Chorus": _ESTRIBILLO_CORRER,
    "Verse 2": [
        # «Hace calor, ¡qué sed, qué sed!, tomo agüita y sigo después»: descansan pasando la meta, con la botella
        ("meadow", "PIPO ZUMBI TOTO", [_M, dict(mode="pos", who="ZUMBI", at="despues_meta_1"),
                                       dict(mode="pos", who="PIPO", at="despues_meta_2"),
                                       dict(mode="pos", who="TOTO", at="despues_meta_3"),
                                       _cam("llegada"), _cam("der", 1),
                                       dict(sp="water_bottle", em="💧", mode="on", who="PIPO", at=(0.42, 0.45), w=0.28,
                                            rot=-10)]),
        # «Despacito, sin parar, ¡paso a paso vamos a llegar!»: Abu y Bombolín al trote, de cerca
        ("meadow", "PIPO ABU", [_M, _r3((0.595, 0.65), ["PIPO", "ABU"], v0=1.6, v=[1.6], lead=dict(PIPO=[0.4])),
                                _cam("lateral_cerca"), dict(mode="race", v0=0.12, v=[0.12])]),
    ],
    "Bridge": [
        # «Rápido como el guepardo, ¡fiuuum!»
        ("meadow", "PIPO G:Guepardo", [_M, _r3((0.15, 0.60), ["PIPO", "G:Guepardo"], v0=5.0, v=[5.0],
                                               lead={"G:Guepardo": [3.5]}), _cam("seguimiento"),
                                       dict(mode="race", v0=0.55, v=[0.6], lead={"G:Guepardo": [0.05]})]),
        # «Lento como la tortuga, ¡mmm!»
        ("meadow", "PIPO ABU", [_M, _r3((0.60, 0.645), ["PIPO", "ABU"], v0=1.2, v=[1.2], lead=dict(PIPO=[0.3])),
                                _cam("lateral_cerca"), dict(mode="race", v0=0.08, v=[0.08])]),
        # «Salto como el canguro, ¡hop, hop, hop!»
        ("meadow", "PIPO G:Canguro", [_M, _r3((0.30, 0.55), ["PIPO", "G:Canguro"], v0=4.0, v=[4.0],
                                              lead={"G:Canguro": [1.0]}), _cam("seguimiento"),
                                      dict(mode="race", v0=0.32, v=[0.32])]),
    ],
    "Final Chorus": [
        ("meadow", "PIPO TOTO ZUMBI ABU", [_M, _r3((0.16, 0.54), ["PIPO", "TOTO", "ZUMBI", "ABU"], v0=4.0, v=[4.0],
                                                   lead=dict(ZUMBI=[1.6], TOTO=[-1.4], ABU=[-2.8])), _cam("seguimiento"),
                                           dict(mode="race", v0=0.35, v=[0.35])]),
        ("meadow", "PIPO TOTO ZUMBI", [_M, _r3((0.59, 0.65), ["PIPO", "TOTO", "ZUMBI"], v0=3.0, v=[3.0],
                                               lead=dict(ZUMBI=[0.6], TOTO=[-1.0])), _cam("lateral_cerca"),
                                       dict(mode="race", v0=0.35, v=[0.35])]),
        # «Llegamos todos juntos»: la meta de 3/4, todos a la par
        ("meadow", "PIPO TOTO ZUMBI ABU", [_M, _r3((0.765, 0.855), ["PIPO", "TOTO", "ZUMBI", "ABU"], v0=4.0, v=[4.0]),
                                           _cam("der"), _LULA_META, dict(mode="race", v0=0.35, v=[0.35]),
                                           dict(mode="vertical", elenco=["PIPO", "ZUMBI"])]),
        # «¡el mejor premio es la amistad!»: cruzan la meta de frente y frenan; confeti
        ("meadow", "PIPO TOTO ZUMBI ABU LULA:happy", [
            _M, _r3((0.85, 0.95), ["PIPO", "TOTO", "ZUMBI", "ABU"], v0=4.0, stop_at=3.0), _cam("llegada"),
            _LULA_META, _CONF, dict(mode="vertical", elenco=["PIPO"]), dict(mode="race", v0=0.8, stop_at=1.4),
            dict(sp="finish", em="🏁", mode="ground", x=0.5, size=0.42, back=True, world="end", solo25d=True)])],
    # «¡Un, dos, tres, a descubrir otra vez!»: todos pasando la meta, de frente, bailando
    "Outro": [("meadow", "PIPO TOTO LULA:happy ZUMBI ABU", [
        _M, dict(mode="pos", who="LULA", at="despues_meta_1"), dict(mode="pos", who="TOTO", at="despues_meta_2"),
        dict(mode="pos", who="PIPO", at="despues_meta_3"), dict(mode="pos", who="ZUMBI", at="despues_meta_4"),
        dict(mode="pos", who="ABU", at="despues_meta_5"), _cam("llegada"), _CONF,
        dict(mode="vertical", elenco=["PIPO"])])],
}

# «Chiki-chiki-brilla» (la canción del cepillo, día 5)
_TB_P = dict(sp="toothbrush", em="🪥", mode="on", who="PIPO", at=(0.42, 0.45), w=0.35, rot=-20)
_TB_T = dict(sp="toothbrush", em="🪥", mode="on", who="TOTO", at=(0.42, 0.5), w=0.3, rot=-20)
_BUB = dict(sp="bubble", em="🫧", mode="rise", n=10)
ESCENAS_CEPILLO = {
    "Intro": [("bath", "PIPO TOTO", [_BUB])],
    "Verse 1": [("bath", "PIPO TOTO", [dict(sp="tooth", em="🦷", mode="sky", x=0.5, y=0.25, size=0.18)]),
                ("room", "PIPO TOTO", [dict(sp="bed", em="🛏️", mode="ground", x=0.82, size=0.3, back=True),
                                       dict(_TB_T, frm=1)])],
    "Chorus": [("bath", "PIPO TOTO LULA:happy ZUMBI", [_TB_P, _TB_T, _BUB]),
               ("bath", "PIPO TOTO LULA:happy ZUMBI", [_TB_P, _TB_T, dict(mode="sparkle", who="PIPO")])],
    "Verse 2": [("bath", "PIPO TOTO", [_TB_P, dict(sp="tooth", em="🦷", mode="sky", x=0.5, y=0.25, size=0.18)]),
                ("bath", "PIPO TOTO", [_TB_T, _BUB])],
    "Bridge": [("bath", "PIPO TOTO", [dict(sp="drop", em="💧", mode="rise", n=8)]),
               ("bath", "PIPO TOTO LULA:happy", [dict(mode="sparkle", who="TOTO")])],
    "Final Chorus": [("bath", "PIPO TOTO LULA:happy ZUMBI ABU", [_TB_P, _TB_T, _BUB])],
    "Outro": [("room", "PIPO TOTO LULA:happy ZUMBI ABU", [dict(sp="star", em="⭐", mode="sky", x=0.5, y=0.2, size=0.2),
                                                         dict(mode="sparkle", who="PIPO")])],
}

# «¡Abrazo de pingüino!» (día 6, nieve)
ESCENAS_PINGUINO = {
    "Intro": [("snow", "PIPO ZUMBI", [dict(sp="snowflake", em="❄", mode="rise", n=8)])],
    "Verse 1": [("snow", "PIPO ZUMBI TOTO", [dict(sp="snowflake", em="❄", mode="rise", n=8)]),
                ("snow", "PIPO G:Pingüino", [dict(sp="snowman", em="⛄", mode="ground", x=0.85, size=0.4, back=True)])],
    "Chorus": [("snow", "PIPO ZUMBI TOTO G:Pingüino", [dict(sp="heart", em="💛", mode="sky", x=0.5, y=0.2, size=0.14)]),
               ("snow", "PIPO TOTO LULA:happy G:Pingüino", [dict(sp="snowman", em="⛄", mode="ground", x=0.88, size=0.4, back=True)])],
    "Verse 2": [("snow", "PIPO TOTO ZUMBI", [dict(sp="sled", em="🛷", mode="ground", x=0.5, size=0.16)]),
                ("snow", "PIPO TOTO", [dict(sp="sled", em="🛷", mode="ground", x=0.5, size=0.16)])],
    "Bridge": [("snow", "PIPO G:Pingüino", [dict(sp="snowflake", em="❄", mode="rise", n=6)]),
               ("snow", "TOTO G:Pingüino", [])],
    "Final Chorus": [("snow", "PIPO TOTO LULA:happy ZUMBI G:Pingüino", [dict(sp="heart", em="💛", mode="sky", x=0.5, y=0.2, size=0.14)])],
    "Outro": [("snow", "PIPO TOTO LULA:happy ZUMBI ABU", [dict(sp="snowman", em="⛄", mode="ground", x=0.88, size=0.4, back=True)])],
}

# «¡Feliz cumple, Abu Tortu!» (día 7, fiesta sorpresa) en el mundo 3D: la pradera para el secreto («Shhh, que no se
# entere», con Abu lejos junto al árbol) y la habitación decorada para la fiesta. Un renglón por escena; lo que se
# canta se ve: globos, guirnalda y pastel; fresas y plátanos; la piedrita pintada con el corazón; Abu sopla las
# velitas y en el «¡tres!» el pastel encendido pasa a «cake_out» (velitas apagadas con humito; desde_palabra/hasta).
_MU = dict(mode="mundo")


def _pos(**kw):
    return [dict(mode="pos", who=w, at=at) for w, at in kw.items()]


_GUIRN = dict(sp="garland", em="🎊", mode="sky", x=0.5, y=0.1, size=0.16)
_CONFE = dict(sp="confetti", em="🎉", mode="sky", x=0.5, y=0.2, size=0.3)
_CORAZON = dict(sp="heart", em="💛", mode="orbit", who="ABU", n=3, size=0.06)
_GLOBOS = [dict(sp="balloon", em="🎈", mode="ground", at=(-3.6, 3.4), alto=1.4),
           dict(sp="balloon_blue", em="🔵", mode="ground", at=(3.8, 3.4), alto=1.4)]


def _torta(at, alto=0.9, frm=0, palabra=5, mostrar=True):
    """Pastel encendido hasta la palabra «palabra» de la frase «frm» («tres!»), después con las velitas apagadas."""
    return [dict(sp="cake", em="🎂", mode="ground", at=at, alto=alto, mostrar=mostrar, hasta=(frm, palabra)),
            dict(sp="cake_out", em="🎂", mode="ground", at=at, alto=alto * 1.065, frm=frm, desde_palabra=palabra)]


# soplido desde «uno», hacia la izquierda (Abu tiene la cabeza de ese lado y ahí va el pastel)
_SOPLO = dict(sp="wind", em="💨", mode="on", who="ABU", at=(-0.78, 0.4), w=0.42, espejo=True, mano=False,
              desde_palabra=3)


def _coro(final=False, vistas=("general", "general", "general", "general"), espejo=False):
    """Las cuatro escenas del estribillo: feliz cumple, sopla las velitas, abrazo y te queremos. espejo: los lugares
    al revés (izquierda ↔ derecha), menos en «Sopla las velitas» (el pastel va del lado de la cabeza de Abu)."""
    v = vistas
    esc = [
        # «¡Feliz, feliz, feliz cumple, Abu Tortu!»: Abu en el medio, todos bailando, confeti
        ("room", "ABU PIPO TOTO LULA:happy ZUMBI", [_MU, *_pos(ABU=(0.0, 1.4), PIPO=(2.6, 1.6), TOTO=(-2.7, 1.8),
                                                             LULA=(-1.4, 3.6), ZUMBI=(1.5, 3.4)),
                                                    _cam(v[0]), _GUIRN, _CONFE, *_GLOBOS]),
        # «¡Sopla las velitas, uno, dos, tres!»: Abu junto al pastel, sopla y se apagan en el «¡tres!»
        ("room", "ABU PIPO TOTO LULA:happy", [_MU, *_pos(ABU=(0.9, 1.3), PIPO=(2.9, 2.0), TOTO=(-2.9, 2.1),
                                                        LULA=(1.9, 3.8)),
                                              _cam(v[1]), _GUIRN, *_torta((-0.55, 0.9), alto=1.05), _SOPLO,
                                              dict(_CONFE, frm=0, desde_palabra=5)]),
        # «Un abrazo grande y un besito»: todos juntitos alrededor de Abu, con corazones
        ("room", "ABU PIPO TOTO LULA:happy ZUMBI", [_MU, *_pos(ABU=(0.0, 1.6), PIPO=(1.5, 1.4), TOTO=(-1.6, 1.6),
                                                             LULA=(-2.5, 3.4), ZUMBI=(2.4, 3.2)),
                                                    dict(_cam(v[2]), grupo=True), _GUIRN, _CORAZON]),
        # «¡te queremos mucho, ya lo ves!»
        ("room", "ABU PIPO TOTO LULA:happy ZUMBI", [_MU, *_pos(ABU=(0.0, 1.8), PIPO=(2.2, 1.2), TOTO=(-2.3, 1.4),
                                                             LULA=(-1.2, 3.4), ZUMBI=(1.3, 3.3)),
                                                    dict(_cam(v[3]), grupo=True), _GUIRN, _CORAZON, *_GLOBOS] + ([_CONFE] if final else [])),
    ]
    if espejo:
        def fl(it):
            if it.get("mode") in ("pos", "ground") and isinstance(it.get("at"), tuple):
                return dict(it, at=(-it["at"][0], it["at"][1]))
            return it
        esc = [e if i == 1 else (e[0], e[1], [fl(it) for it in e[2]]) for i, e in enumerate(esc)]
    return esc


_PRADERA = ("meadow", "PIPO TOTO ZUMBI ABU", [_MU, *_pos(PIPO=(-1.0, -0.4), TOTO=(1.5, 0.0), ZUMBI=(0.3, 0.9),
                                                         ABU="lejos"),
                                              dict(sp="balloon", em="🎈", mode="on", who="PIPO", at=(0.42, 0.40),
                                                   w=0.35, frm=-1),
                                              dict(sp="gift", em="🎁", mode="on", who="TOTO", at=(0.45, 0.5), w=0.3,
                                                   frm=-1)])
ESCENAS_CUMPLE = {
    "Intro": [_PRADERA],
    "Verse 1": [
        # «Que no se entere»: los amigos de cerca, Abu lejos junto al árbol
        _PRADERA,
        # «preparamos una sorpresa»: en la habitación, el regalo y la guirnalda
        ("room", "PIPO TOTO ZUMBI LULA:happy", [_MU, *_pos(PIPO=(1.6, 1.4), TOTO=(-1.8, 1.6), ZUMBI=(0.0, 3.2),
                                                           LULA=(-3.4, 3.4)),
                                                _GUIRN, dict(sp="gift", em="🎁", mode="ground", at=(0.0, 0.9), alto=0.7,
                                                             mostrar=True)]),
        # «Globos, guirnaldas y un pastel»
        ("room", "PIPO TOTO LULA:happy", [_MU, *_pos(PIPO=(1.9, 1.5), TOTO=(-2.0, 1.7), LULA=(0.0, 3.6)),
                                          _GUIRN,
                                          dict(sp="balloon", em="🎈", mode="ground", at=(4.8, 4.6), alto=1.4),
                                          dict(sp="balloon_blue", em="🔵", mode="ground", at=(4.3, 3.3), alto=1.4),
                                          dict(sp="garland", em="🎊", mode="on", who="TOTO", at=(-0.8, 0.32), w=1.25,
                                               mano=False),
                                          dict(sp="cake", em="🎂", mode="ground", at=(0.0, 1.1), alto=0.85, mostrar=True)]),
        # «¡con fresas y con plátanos!»: el pastel de frutas; Toto con una fresa y Bombolín con un plátano
        ("room", "PIPO TOTO", [_MU, *_pos(PIPO=(1.4, 1.5), TOTO=(-1.4, 1.6)), _GUIRN,
                               dict(sp="fruit_cake", em="🎂", mode="ground", at=(0.0, 0.8), alto=0.7, mostrar=True),
                               dict(sp="strawberry", em="🍓", mode="on", who="TOTO", at=(0.42, 0.45), w=0.22),
                               dict(sp="banana", em="🍌", mode="on", who="PIPO", at=(0.42, 0.45), w=0.3, rot=-20)]),
    ],
    "Chorus": _coro(),
    "Chorus#1": _coro(espejo=True),  # la segunda vez, los lugares al revés (la vista izq dejaba a la mitad afuera)
    "Verse 2": [
        # «No tenemos regalo caro»: lo que sí tienen son pinturas
        ("room", "PIPO ZUMBI TOTO", [_MU, *_pos(PIPO=(1.3, 1.3), ZUMBI=(-1.2, 1.8), TOTO=(-2.8, 2.6)), _GUIRN,
                                     dict(sp="paints", em="🎨", mode="ground", at=(0.0, 0.6), alto=0.5, mostrar=True)]),
        # «pintamos una piedrita»
        ("room", "PIPO ZUMBI", [_MU, *_pos(PIPO=(1.3, 1.3), ZUMBI=(-1.2, 1.6)), _GUIRN,
                                dict(sp="paints", em="🎨", mode="ground", at=(-0.7, 0.5), alto=0.45, mostrar=True),
                                dict(sp="painted_rock", em="🪨", mode="ground", at=(0.5, 0.5), alto=0.6, mostrar=True)]),
        # «Con un corazón muy grande»: Bombolín la muestra de cerca
        ("room", "PIPO", [_MU, *_pos(PIPO=(0.0, 0.6)), dict(_cam("general"), grupo=True), _GUIRN,
                          dict(sp="painted_rock", em="🪨", mode="on", who="PIPO", at=(0.0, 0.74), w=0.66)]),
        # «¡hecha con amor, chiquita!»: Abu la recibe, con un corazón arriba
        ("room", "ABU PIPO", [_MU, *_pos(ABU=(-0.5, 0.8), PIPO=(1.2, 1.0)), dict(_cam("general"), grupo=True),
                              _GUIRN, _CORAZON,
                              dict(sp="painted_rock", em="🪨", mode="on", who="ABU", at=(0.45, 0.45), w=0.45)]),
    ],
    "Bridge": [
        # «¿Cuántos años tienes, Abu?»
        ("room", "ABU PIPO TOTO ZUMBI", [_MU, *_pos(ABU=(0.0, 1.6), PIPO=(2.0, 1.2), TOTO=(-2.2, 1.4), ZUMBI=(1.0, 3.2)),
                                         _cam("der"), _GUIRN, *_GLOBOS]),
        # «¡Muchos, muchos, muchos!»: el pastel con todas las velitas, todos saltando
        ("room", "ABU PIPO TOTO LULA:happy ZUMBI", [_MU, *_pos(ABU=(-1.0, 1.4), PIPO=(2.4, 1.7), TOTO=(-2.9, 2.0),
                                                             LULA=(-0.6, 3.6), ZUMBI=(1.2, 3.3)),
                                                    _cam("general"), _GUIRN, _CONFE,
                                                    dict(sp="cake", em="🎂", mode="ground", at=(0.45, 0.9), alto=0.9,
                                                         mostrar=True)]),
    ],
    "Final Chorus": _coro(final=True),
    # «¡Un, dos, tres!»: todos, con los regalos y el confeti
    "Outro": [("room", "ABU PIPO TOTO LULA:happy ZUMBI", [_MU, *_pos(ABU=(0.0, 1.6), PIPO=(2.3, 1.4), TOTO=(-2.4, 1.6),
                                                                   LULA=(-1.2, 3.5), ZUMBI=(1.3, 3.4)),
                                                          _GUIRN, _CONFE, *_GLOBOS,
                                                          dict(sp="gift", em="🎁", mode="ground", at=(-0.9, 0.4),
                                                               alto=0.8, frm=-1),
                                                          dict(sp="painted_rock", em="🪨", mode="ground", at=(0.9, 0.4),
                                                               alto=0.55, frm=-1)])],
}

# Karaoke del puente y del final: lo que de verdad se canta (transcripción de cancion.mp3, stt1.json y tramos
# sueltos): «¿Cuántos años tienes, Abu?» y cinco «muchos»; «¡Y sigue tan linda como siempre!» no se entiende y no se
# muestra; al final se oye «Un, dos, dos, tres» (no «a descubrir otra vez»); el «Shhh» del principio no se oye.
LETRA_CUMPLE = {
    0: [("Que no se entere,", [(7.52, 7.68), (7.76, 7.90), (7.98, 8.06), (8.10, 9.06)])],
    16: [("¿Cuántos años tienes, Abu?", [(71.04, 73.46), (73.58, 73.92), (74.0, 74.7), (74.82, 75.0)]),
         ("¡Muchos, muchos, muchos, muchos, muchos!", [(76.10, 76.54), (76.60, 77.08), (77.14, 77.40), (77.40, 78.04),
                                                      (78.16, 78.60)])],
    17: [],
    22: [("¡Un, dos, dos, tres!", [(99.42, 99.58), (99.64, 99.80), (99.92, 100.20), (100.40, 100.86)])],
}


# «Respira como un globito» (día 10, Ramito el reno): en la nieve y, al final, en el bosque de noche
_NIEVE = dict(sp="snowflake", em="❄", mode="rise", n=8)
_GLOBITO = dict(sp="balloon", em="🎈", mode="on", who="PIPO", at=(0.42, 0.40), w=0.32)
_ESTRELLA = dict(sp="star", em="⭐", mode="sky", x=0.78, y=0.12, size=0.1)


def _coro_reno(noche=False):
    if noche:
        return [("night", "PIPO LULA:happy TOTO ZUMBI ABU G:Reno", [_MU, *_pos(PIPO="frente", **{"G:Reno": "centro"}, LULA="izquierda",
                                                                         TOTO="derecha", ZUMBI="flores", ABU="hongos"),
                                                                   _cam("general"), _ESTRELLA, _GLOBITO]),
                ("night", "PIPO LULA:happy G:Reno", [_MU, *_pos(PIPO="centro", **{"G:Reno": "frente"}, LULA="izquierda"),
                                                     _cam("izq"), _ESTRELLA, _GLOBITO])]
    return [("snow", "PIPO LULA:happy G:Reno", [_MU, *_pos(PIPO="frente", **{"G:Reno": "centro"}, LULA="izquierda"),
                                                _cam("general"), _GLOBITO, _NIEVE]),
            ("snow", "PIPO LULA:happy TOTO ZUMBI G:Reno", [_MU, *_pos(PIPO="centro", **{"G:Reno": "frente"}, LULA="izquierda",
                                                                      TOTO="derecha", ZUMBI="fila_3"),
                                                          _cam("der"), _GLOBITO, dict(sp="heart", em="💛", mode="orbit", who="G:Reno", n=3, size=0.06)])]


ESCENAS_RENO = {
    "Intro": [("snow", "G:Reno", [_MU, *_pos(**{"G:Reno": "orilla_lago"}), _cam("lago"), _NIEVE])],
    "Verse 1": [("snow", "G:Reno", [_MU, *_pos(**{"G:Reno": "orilla_lago"}), _cam("lago"), _NIEVE]),
                ("snow", "G:Reno LULA:sad", [_MU, *_pos(**{"G:Reno": "centro"}, LULA="frente"), _cam("der"), _NIEVE])],
    "Chorus": _coro_reno(),
    "Verse 2": [("snow", "PIPO ABU G:Reno", [_MU, *_pos(**{"G:Reno": "mitad_loma"}, PIPO="detras_monton", ABU="orilla_lago"),
                                              _cam("detalle"), dict(sp="leaf", em="🌿", mode="ground", at="abajo_loma", alto=0.4, mostrar=True)]),
                ("snow", "LULA:happy ZUMBI TOTO", [_MU, *_pos(LULA="frente", ZUMBI="centro", TOTO="derecha"), _cam("general"),
                                                   dict(sp="wind", em="💨", mode="on", who="LULA", at=(0.55, 0.45), w=0.5)]),
                ("snow", "TOTO PIPO", [_MU, *_pos(TOTO="abajo_loma", PIPO="detras_monton"), _cam("detalle"),
                                       dict(sp="snowflake", em="❄", mode="orbit", who="TOTO", n=4, size=0.06)])],
    "Bridge": [("night", "PIPO TOTO ZUMBI LULA:happy G:Reno", [_MU, *_pos(PIPO="centro", TOTO="derecha", ZUMBI="piedras",
                                                                          LULA="izquierda", **{"G:Reno": "frente"}),
                                                               _cam("general"), _ESTRELLA])],
    "Final Chorus": _coro_reno(noche=True),
    "Outro": [("night", "PIPO LULA:happy TOTO ZUMBI ABU G:Reno", [_MU, *_pos(PIPO="frente", **{"G:Reno": "centro"}, LULA="izquierda",
                                                                         TOTO="derecha", ZUMBI="flores", ABU="hongos"),
                                                                 _cam("general"), _ESTRELLA, _CONFE])],
}

# «¡A dormir, a dormir!» (día 11, Bombolín no tiene sueño): la rutina de la noche, con gestos. Lo que se canta se ve:
# la luna, el bostezo de Koki (el koala), las tres estrellitas que aparecen en «una, dos y tres», la luz que baja en
# el «¡clic!», la bañera, el cepillo, el pijama, las pantuflas, el cuento de Abu y el abrazo al peluche.
_LUNA = dict(sp="moon", em="🌙", mode="sky", x=0.8, y=0.14, size=0.13)
_TRES = [dict(sp="star", em="⭐", mode="sky", x=x, y=0.16, size=0.11, desde_palabra=p)
         for x, p in ((0.3, 0), (0.5, 1), (0.7, 3))]  # «Una (0), dos (1) y tres (3)»
_OSITO = dict(sp="teddy", em="🧸", mode="on", who="PIPO", at=(0.0, 0.55), w=0.5, detras=False)
_CORA = dict(sp="heart", em="💛", mode="orbit", who="PIPO", n=3, size=0.06)


def _coro_sueno(final=False):
    """Las cuatro escenas del estribillo. final: todo en el cuarto con la luz más bajita (estribillo suave)."""
    oscuro = [dict(mode="dark", alpha=70)] if final else []
    luna = ("cuarto_noche", "PIPO TOTO LULA:happy ZUMBI G:Koala",
            [_MU, *_pos(PIPO="centro", TOTO="izquierda", ZUMBI="juguetes", LULA="fondo", **{"G:Koala": "derecha"}),
             _cam("ventana"), *oscuro]) if final else \
        ("night", "PIPO TOTO LULA:happy ZUMBI G:Koala",
         [_MU, *_pos(PIPO="frente", **{"G:Koala": "centro"}, LULA="izquierda", TOTO="derecha", ZUMBI="flores"),
          _cam("general"), _LUNA])
    return [
        # «¡A dormir, a dormir, ya la luna está aquí!»
        luna,
        # «Un bostezo grande, ¡aaah!, y me estiro así»: Bombolín y Koki bostezan de cerca
        ("cuarto_noche" if final else "night", "PIPO G:Koala",
         [_MU, *_pos(PIPO="izquierda", **{"G:Koala": "derecha"}), dict(_cam("general"), grupo=True), *oscuro]
         + ([] if final else [_LUNA])),
        # «Una, dos y tres estrellitas de sueño»: aparecen de a una
        ("cuarto_noche" if final else "night", "PIPO LULA:happy ZUMBI TOTO",
         [_MU, *_pos(PIPO="centro", LULA="izquierda", ZUMBI="derecha", TOTO="frente" if final else "flores"),
          _cam("general"), *_TRES, *oscuro]),
        # «¡clic!, la luz bajita, y a dormir»: en el cuarto, junto a la cama, con el osito; la luz baja
        ("cuarto_noche", "PIPO TOTO LULA:calm", [_MU, *_pos(PIPO="centro", TOTO="izquierda", LULA="fondo"),
                                         dict(_cam("general"), grupo=True), _OSITO,
                                         dict(mode="dark", alpha=130 if final else 105)]),
    ]


ESCENAS_SUENO = {
    "Chorus": _coro_sueno(),
    "Chorus#2": _coro_sueno(),
    "Verse 1": [
        # «Agua tibia en la bañera, chap, chap, chap»
        ("bath", "PIPO TOTO", [_MU, *_pos(PIPO="dentro_banera", TOTO="alfombra"), _cam("general"),
                               dict(sp="bubble", em="🫧", mode="rise", n=10),
                               dict(sp="duck", em="🦆", mode="ground", at="bañera_centro", alto=0.25)]),
        # «cepillito en los dientes, chiki-chiki, ¡ya está!»
        ("bath", "PIPO TOTO", [_MU, *_pos(PIPO="lavabo", TOTO="centro"), dict(_cam("general"), grupo=True), dict(_TB_P, detras=False),
                               _TB_T, dict(mode="sparkle", who="PIPO")]),
        # «Me pongo el pijama: un bracito, otro bracito»
        ("cuarto_noche", "PIPO LULA:happy", [_MU, *_pos(PIPO="centro", LULA="izquierda"), dict(_cam("general"), grupo=True),
                                     dict(sp="pajamas", em="👕", mode="on", who="PIPO", at=(0.0, 0.5), w=0.95, detras=False)]),
        # «¡y los pies en las pantuflas, despacito!»
        ("cuarto_noche", "PIPO ZUMBI", [_MU, *_pos(PIPO="centro", ZUMBI="derecha"), dict(_cam("general"), grupo=True),
                                dict(sp="slippers", em="🩴", mode="on", who="PIPO", at=(0.0, 0.93), w=0.8, mano=False, detras=False)]),
    ],
    "Verse 2": [
        # «Abu Tortu trae un cuento: había una vez…»
        ("cuarto_noche", "ABU PIPO LULA:calm", [_MU, *_pos(ABU="centro", PIPO="izquierda", LULA="fondo"),
                                        dict(_cam("general"), grupo=True),
                                        dict(sp="book", em="📖", mode="on", who="ABU", at=(0.42, 0.5), w=0.5, detras=False)]),
        # «el koala ya bosteza, ¡aaah!, y Toto también»
        ("cuarto_noche", "TOTO G:Koala", [_MU, *_pos(TOTO="centro", **{"G:Koala": "frente"}), dict(_cam("general"), grupo=True),
                                  dict(mode="dark", alpha=40)]),
        # «Un abrazo a mi peluche, fuerte, fuerte, así»
        ("cuarto_noche", "PIPO", [_MU, *_pos(PIPO="centro"), dict(_cam("general"), grupo=True), _OSITO, _CORA]),
        # «y un besito de buenas noches para ti»
        ("cuarto_noche", "ABU PIPO", [_MU, *_pos(ABU="centro", PIPO="derecha"), dict(_cam("general"), grupo=True), _OSITO,
                              dict(sp="heart", em="💛", mode="orbit", who="ABU", n=3, size=0.06)]),
    ],
    "Bridge": [
        # «¡Bostezamos! ¡Aaah!»
        ("cuarto_noche", "PIPO TOTO ZUMBI G:Koala", [_MU, *_pos(PIPO="centro", TOTO="izquierda", ZUMBI="fondo",
                                                        **{"G:Koala": "derecha"}), _cam("general")]),
        # «¡Nos estiramos! ¡Uuuh!»
        ("cuarto_noche", "PIPO TOTO LULA:happy ZUMBI", [_MU, *_pos(PIPO="centro", TOTO="izquierda", ZUMBI="derecha",
                                                           LULA="fondo"), _cam("general"),
                                                dict(mode="sparkle", who="PIPO")]),
        # «¡Abrazamos! ¡Mmmm!»
        ("cuarto_noche", "PIPO TOTO LULA:happy", [_MU, *_pos(PIPO="centro", TOTO="izquierda", LULA="derecha"),
                                          dict(_cam("general"), grupo=True), _OSITO, _CORA]),
        # «¡Y apagamos la luz! ¡Clic!»
        ("cuarto_noche", "PIPO TOTO LULA:calm ZUMBI ABU", [_MU, *_pos(PIPO="centro", TOTO="izquierda", LULA="fondo",
                                                              ZUMBI="fondo", ABU="derecha"),
                                                   _cam("general"), dict(mode="dark", alpha=120)]),
    ],
    "Final Chorus": _coro_sueno(final=True),
    # «Buenas noches… shhh… a dormir»: Bombolín con el osito junto a la cama, luz bajita y la luna
    "Outro": [("cuarto_noche", "PIPO", [_MU, *_pos(PIPO="centro"), dict(_cam("general"), grupo=True), _OSITO,
                                dict(mode="dark", alpha=150), dict(sp="star", em="⭐", mode="rise", n=5)])],
}

# «¡Una estrella de sueño!» (día 11): estribillo corto que suena cada vez que juntan una estrella. Va en el guion
# como ("SONG", "estrella"): todos festejan en el cuarto y una estrella grande brilla arriba.
ESCENAS_ESTRELLA = {
    "Chorus": [
        ("cuarto_noche", "PIPO TOTO LULA:happy ZUMBI ABU", [_MU, *_pos(PIPO="centro", TOTO="izquierda", LULA="fondo",
                                                              ZUMBI="fondo", ABU="derecha"), _cam("general"),
                                                   dict(sp="star", em="⭐", mode="sky", x=0.5, y=0.17, size=0.17),
                                                   dict(mode="sparkle", who="PIPO")]),
        ("cuarto_noche", "PIPO TOTO LULA:happy ZUMBI ABU", [_MU, *_pos(PIPO="centro", TOTO="izquierda", LULA="fondo",
                                                              ZUMBI="fondo", ABU="derecha"), _cam("general"),
                                                   dict(sp="star", em="⭐", mode="sky", x=0.5, y=0.17, size=0.17),
                                                   dict(sp="star", em="✨", mode="rise", n=8)]),
    ],
}

# «¡A guardar, a guardar!» (día 12, «¡Toto no quiere ordenar!»): todo en el cuarto de día; cada renglón muestra lo
# que se canta (el autito y el osito al baúl, la ropa al ropero, los libros a la repisa, el zapato debajo de la cama).
def _gu(sp, who, w=0.34, at=(0.45, 0.55)):
    return dict(sp=sp, em="•", mode="on", who=who, at=at, w=w)


def _coro_guardar(grande=False):
    chispa = [dict(mode="sparkle", who="PIPO")] if grande else []
    return [
        # «¡A guardar, a guardar, cada cosa en su lugar!»
        ("room", "PIPO TOTO LULA:happy ZUMBI", [_MU, *_pos(PIPO="frente", TOTO="derecha", LULA="izquierda",
                                                           ZUMBI="alfombra"), _cam("general"), *chispa]),
        # «El autito y el osito al baúl se van»
        ("room", "PIPO TOTO", [_MU, *_pos(PIPO="baul", TOTO="juguetes"), dict(_cam("izq"), grupo=True),
                               _gu("teddy", "PIPO", 0.4), _gu("car", "TOTO", 0.34)]),
        # «Una cosa, otra cosa, ¡qué rápido va!»
        ("room", "LULA:happy ZUMBI TOTO", [_MU, *_pos(LULA="centro", ZUMBI="izquierda", TOTO="derecha"),
                                           dict(_cam("general"), grupo=True), _gu("dice", "LULA", 0.4),
                                           _gu("guitar", "TOTO", 0.45)]),
        # «¡Ordenar es un juego, y ya está!»
        ("room", "PIPO TOTO LULA:happy ZUMBI", [_MU, *_pos(PIPO="centro", TOTO="derecha", LULA="izquierda",
                                                           ZUMBI="frente"), _cam("general"),
                                                dict(mode="sparkle", who="PIPO")]),
    ]


ESCENAS_GUARDAR = {
    "Chorus": _coro_guardar(),
    "Verse 1": [
        # «Los calcetines al ropero, ¡uno y dos!»
        ("room", "TOTO PIPO", [_MU, *_pos(TOTO="ropero", PIPO="derecha"), dict(_cam("der"), grupo=True),
                               _gu("sock", "TOTO", 0.3)]),
        # «los libritos en la repisa, en fila, ¡qué bien!»
        ("room", "PIPO LULA:happy", [_MU, *_pos(PIPO="repisa", LULA="puf"), dict(_cam("izq"), grupo=True),
                                     _gu("book", "PIPO", 0.32)]),
        # «Los bloques de colores, rojo, azul y amarillo,»
        ("room", "LULA:happy ZUMBI", [_MU, *_pos(LULA="centro", ZUMBI="izquierda"), dict(_cam("general"), grupo=True),
                                      _gu("dice", "LULA", 0.42), _gu("dice", "ZUMBI", 0.5)]),
        # «cada uno en su cajita, ¡es muy sencillo!»
        ("room", "LULA:happy ZUMBI PIPO", [_MU, *_pos(LULA="baul", ZUMBI="juguetes", PIPO="mesita"),
                                           dict(_cam("izq"), grupo=True), _gu("dice", "ZUMBI", 0.5)]),
    ],
    "Verse 2": [
        # «Toto encuentra un zapato debajo de la cama,»
        ("room", "TOTO PIPO", [_MU, *_pos(TOTO="costado_cama", PIPO="centro"), dict(_cam("detalle"), grupo=True),
                               _gu("sneakers", "TOTO", 0.36)]),
        # «Lula sopla el polvito, ¡fuuu!, con muchas ganas,»
        ("room", "LULA:happy TOTO", [_MU, *_pos(LULA="centro", TOTO="derecha"), dict(_cam("general"), grupo=True),
                                     dict(sp="wind", em="•", mode="on", who="LULA", at=(0.75, 0.4), w=0.5)]),
        # «Zumbi vuela con el cohete, ¡zzzí, zzzí!,»
        ("room", "ZUMBI PIPO", [_MU, *_pos(ZUMBI="centro", PIPO="izquierda"), dict(_cam("general"), grupo=True),
                                _gu("rocket", "ZUMBI", 0.55)]),
        # «y Bombolín lo guarda todo, ¡así, así!»
        ("room", "PIPO TOTO", [_MU, *_pos(PIPO="baul", TOTO="puf"), dict(_cam("izq"), grupo=True),
                               _gu("rocket", "PIPO", 0.36), dict(mode="sparkle", who="PIPO")]),
    ],
    "Bridge": [
        # «¡Me agacho! ¡Hop!»
        ("room", "PIPO TOTO LULA:happy ZUMBI", [_MU, *_pos(PIPO="centro", TOTO="derecha", LULA="izquierda",
                                                           ZUMBI="frente"), _cam("general")]),
        # «¡Lo levanto! ¡Arriba!»
        ("room", "PIPO TOTO", [_MU, *_pos(PIPO="izquierda", TOTO="derecha"), dict(_cam("general"), grupo=True),
                               _gu("teddy", "PIPO", 0.4, at=(0.4, 0.2)), _gu("car", "TOTO", 0.34, at=(0.4, 0.2))]),
        # «¡Lo guardo! ¡Pum!»
        ("room", "PIPO TOTO", [_MU, *_pos(PIPO="baul", TOTO="juguetes"), dict(_cam("izq"), grupo=True)]),
        # «¡Y aplaudimos! ¡Plas, plas!»
        ("room", "PIPO TOTO LULA:happy ZUMBI ABU", [_MU, *_pos(PIPO="centro", TOTO="derecha", LULA="izquierda",
                                                               ZUMBI="frente", ABU="fondo"), _cam("general"),
                                                    dict(mode="sparkle", who="PIPO")]),
    ],
    "Final Chorus": _coro_guardar(grande=True),
    # «¡Cuarto ordenado! ¡A jugar!»
    "Outro": [("room", "PIPO TOTO LULA:happy ZUMBI ABU", [_MU, *_pos(PIPO="frente", TOTO="derecha", LULA="izquierda",
                                                                    ZUMBI="alfombra", ABU="centro"), _cam("general"),
                                                         dict(sp="star", em="•", mode="rise", n=6),
                                                         dict(mode="sparkle", who="PIPO")])],
}

# ---- día 13: «¡Espera, espera!» (aprender a esperar; la planta crece por etapas en el mismo lugar) ----
from planta13 import PLANTA_13, ALTO_13, planta13, lug13  # noqa: E402,F401


def _coro_esperar(etapa, grande=False):
    chispa = [dict(mode="sparkle", who="ZUMBI")] if grande else []
    pl = planta13(etapa)
    return [
        # «¡Espera, espera, un poquito más!»
        ("meadow", "ZUMBI PIPO TOTO LULA:happy", [_MU, *_pos(ZUMBI="centro", PIPO="frente", TOTO="derecha",
                                                             LULA="izquierda"), _cam("general"), pl, *chispa]),
        # «La semillita crece, ¡ya lo verás!»
        ("meadow", "ZUMBI PIPO", [_MU, *_pos(ZUMBI="centro", PIPO="hongos"), dict(_cam("izq"), grupo=True), pl]),
        # «Cuento hasta diez y cuento otra vez,»
        ("meadow", "TOTO LULA:happy", [_MU, *_pos(TOTO="centro", LULA="hongos"), dict(_cam("der"), grupo=True), pl]),
        # «¡las cosas lindas tardan, ya lo ves!»
        ("meadow", "PIPO TOTO LULA:happy ZUMBI ABU", [_MU, *_pos(PIPO="frente", TOTO="derecha", LULA="izquierda",
                                                                ZUMBI="centro", ABU="piedras"), _cam("general"), pl,
                                                     dict(mode="sparkle", who="PIPO")]),
    ]


ESCENAS_ESPERAR = {
    "Chorus": _coro_esperar("soil"),
    "Chorus#1": _coro_esperar("sprout"),
    "Chorus#2": _coro_esperar("bud"),
    "Verse 1": [
        # «La plantamos en la tierra, chiquitita y dorada,»
        ("meadow", "ABU ZUMBI", [_MU, *_pos(ABU="centro", ZUMBI="hongos"), dict(_cam("izq"), grupo=True),
                                 _gu("seed", "ABU", 0.18), planta13("soil")]),
        # «le damos agüita fresca, ¡chis, chas, mojada!»
        ("meadow", "PIPO ZUMBI", [_MU, *_pos(PIPO="centro", ZUMBI="hongos"), dict(_cam("izq"), grupo=True),
                                  _gu("watering_can", "PIPO", 0.42), planta13("soil")]),
        # «Zumbi pregunta: "¿Ya creció?"»
        ("meadow", "ZUMBI TOTO", [_MU, *_pos(ZUMBI="centro", TOTO="derecha"), dict(_cam("general"), grupo=True),
                                  planta13("soil")]),
        # «y la tierra le contesta: "¡Todavía no!"»
        ("meadow", "ZUMBI PIPO TOTO", [_MU, *_pos(ZUMBI="centro", PIPO="hongos", TOTO="derecha"),
                                       dict(_cam("general"), grupo=True), planta13("soil")]),
    ],
    "Verse 2": [
        # «Mientras esperamos, jugamos sin parar,»
        ("meadow", "PIPO TOTO LULA:happy ZUMBI", [_MU, *_pos(PIPO="frente", TOTO="derecha", LULA="izquierda",
                                                             ZUMBI="centro"), _cam("general"), planta13("soil")]),
        # «a las estatuas, ¡quietos!, y a cantar.»
        ("meadow", "PIPO TOTO LULA:happy", [_MU, *_pos(PIPO="centro", TOTO="derecha", LULA="hongos"),
                                            dict(_cam("der"), grupo=True), planta13("soil")]),
        # «Toto se tropieza, ¡uy, uy, uy!,»
        ("meadow", "TOTO PIPO", [_MU, *_pos(TOTO="centro", PIPO="derecha"), dict(_cam("der"), grupo=True),
                                 planta13("soil")]),
        # «y un brotecito verde dice: "¡Aquí estoy!"»
        ("meadow", "ZUMBI PIPO TOTO", [_MU, *_pos(ZUMBI="centro", PIPO="hongos", TOTO="derecha"),
                                       dict(_cam("izq"), grupo=True), planta13("sprout"),
                                       dict(mode="sparkle", who="ZUMBI")]),
    ],
    "Bridge": [
        # «¡Uno, dos, tres, cuatro, cinco!»
        ("meadow", "PIPO TOTO LULA:happy ZUMBI", [_MU, *_pos(PIPO="frente", TOTO="derecha", LULA="izquierda",
                                                             ZUMBI="centro"), _cam("general"), planta13("sprout")]),
        # «¡Seis, siete, ocho, nueve y diez!»
        ("meadow", "PIPO TOTO", [_MU, *_pos(PIPO="centro", TOTO="derecha"), dict(_cam("der"), grupo=True),
                                 planta13("sprout")]),
        # «¡Paciencia, Zumbi!»
        ("meadow", "ZUMBI LULA:happy", [_MU, *_pos(ZUMBI="centro", LULA="hongos"), dict(_cam("izq"), grupo=True),
                                        planta13("sprout")]),
        # «¡Ya casi, ya casi está!»
        ("meadow", "ZUMBI PIPO ABU", [_MU, *_pos(ZUMBI="centro", PIPO="frente", ABU="piedras"), _cam("general"),
                                      planta13("bud")]),
    ],
    "Final Chorus": _coro_esperar("bud", grande=True),
    # «¡Se abrió la flor! ¡Valió la pena esperar!»
    "Outro": [("meadow", "PIPO TOTO LULA:happy ZUMBI ABU", [_MU, *_pos(PIPO="frente", TOTO="derecha", LULA="izquierda",
                                                                      ZUMBI="centro", ABU="piedras"), _cam("general"),
                                                           planta13("flower_magic"), dict(mode="sparkle", who="ZUMBI")])],
}
for _sc in ESCENAS_ESPERAR.values():
    for _e in _sc:
        lug13(_e[2])



# ---- día 14: «¡Te toca a ti!» (compartir y esperar el turno), con la pelota roja de lunares ----
def _pel(who):
    return _gu("ball", who, 0.6)


def _bola(x, y):
    return dict(sp="ball", em="•", mode="ground", at=(x, y), alto=0.42)


def _coro_turno(grande=False):
    chispa = [dict(mode="sparkle", who="PIPO")] if grande else []
    return [
        # «¡Uno, dos, tres, te toca a ti!»
        ("meadow", "PIPO TOTO LULA:happy ZUMBI", [_MU, *_pos(PIPO="frente", TOTO="derecha", LULA="izquierda",
                                                             ZUMBI="centro"), _cam("general"), _pel("PIPO"), *chispa]),
        # «La pelota rueda y vuelve a mí,»
        ("meadow", "PIPO TOTO", [_MU, *_pos(PIPO="centro", TOTO="derecha"), dict(_cam("der"), grupo=True),
                                 _bola(1.0, -1.3)]),
        # «compartir es divertido, ¡sí, sí, sí!»
        ("meadow", "LULA:happy ZUMBI", [_MU, *_pos(LULA="centro", ZUMBI="hongos"), dict(_cam("izq"), grupo=True),
                                        _pel("LULA")]),
        # «¡Uno, dos, tres, te toca a ti!»
        ("meadow", "PIPO TOTO LULA:happy ZUMBI ABU", [_MU, *_pos(PIPO="frente", TOTO="derecha", LULA="izquierda",
                                                                ZUMBI="centro", ABU="piedras"), _cam("general"),
                                                     _pel("TOTO"), dict(mode="sparkle", who="TOTO")]),
    ]


ESCENAS_TURNO = {
    "Chorus": _coro_turno(),
    "Chorus#1": _coro_turno(),
    "Chorus#2": _coro_turno(),
    "Verse 1": [
        # «Bombolín tenía una pelota roja,»
        ("meadow", "PIPO", [_MU, *_pos(PIPO="centro"), dict(_cam("izq"), grupo=True), _pel("PIPO")]),
        # «la abrazaba fuerte: "¡Es mía, nadie la toca!"»
        ("meadow", "PIPO TOTO", [_MU, *_pos(PIPO="centro", TOTO="derecha"), dict(_cam("general"), grupo=True),
                                 _pel("PIPO"), dict(mode="accion", who="PIPO", que="abrazar", frm=0, hacia="ball")]),
        # «Pero jugar solito no es divertido,»
        ("meadow", "PIPO", [_MU, *_pos(PIPO="frente"), _cam("general"), _bola(1.4, -2.2),
                            dict(mode="accion", who="PIPO", que="agacharse", frm=0)]),
        # «¡con amigos todo es más lindo!»
        ("meadow", "PIPO TOTO LULA:happy ZUMBI", [_MU, *_pos(PIPO="frente", TOTO="derecha", LULA="izquierda",
                                                             ZUMBI="centro"), _cam("general"), _pel("PIPO")]),
    ],
    "Verse 2": [
        # «Toto la patea, ¡pum, qué patada!»
        ("meadow", "TOTO PIPO", [_MU, *_pos(TOTO="centro", PIPO="derecha"), dict(_cam("der"), grupo=True),
                                 _bola(-0.9, -1.9), dict(mode="accion", who="TOTO", que="saltar_alto", frm=0)]),
        # «Lula la atrapa, toda colorada,»
        ("meadow", "LULA:happy PIPO", [_MU, *_pos(LULA="centro", PIPO="hongos"), dict(_cam("izq"), grupo=True),
                                       _pel("LULA"), dict(mode="sparkle", who="LULA")]),
        # «Zumbi la empuja con su naricita,»
        ("meadow", "ZUMBI", [_MU, *_pos(ZUMBI="centro"), dict(_cam("izq"), grupo=True), _bola(-0.9, -1.9),
                             dict(mode="accion", who="ZUMBI", que="agacharse", frm=0)]),
        # «¡y Abu Tortu la pasa despacito!»
        ("meadow", "ABU", [_MU, *_pos(ABU="centro"), dict(_cam("izq"), grupo=True), _bola(0.2, -2.0)]),
    ],
    "Bridge": [
        # «Si tú quieres jugar, pregunta: "¿Me prestas?"»
        ("meadow", "PIPO TOTO", [_MU, *_pos(PIPO="frente", TOTO="centro"), _cam("general"), _pel("PIPO"),
                                 dict(mode="accion", who="PIPO", que="mirar_camara", frm=0)]),
        # (se repite la estrofa) «Lula la atrapa, toda colorada,»
        ("meadow", "LULA:happy ZUMBI", [_MU, *_pos(LULA="centro", ZUMBI="hongos"), dict(_cam("izq"), grupo=True),
                                        _pel("LULA")]),
        # «Zumbi la empuja con su naricita,»
        ("meadow", "ZUMBI", [_MU, *_pos(ZUMBI="centro"), dict(_cam("izq"), grupo=True), _bola(-0.9, -1.9),
                             dict(mode="accion", who="ZUMBI", que="agacharse", frm=0)]),
        # «¡y Abu Tortu la pasa despacito!»
        ("meadow", "ABU", [_MU, *_pos(ABU="centro"), dict(_cam("izq"), grupo=True), _bola(0.2, -2.0)]),
    ],
    "Final Chorus": _coro_turno(grande=True),
    # «¡Te toca a ti!»
    "Outro": [("meadow", "PIPO TOTO LULA:happy ZUMBI ABU", [_MU, *_pos(PIPO="frente", TOTO="derecha", LULA="izquierda",
                                                                      ZUMBI="centro", ABU="piedras"), _cam("general"),
                                                           _pel("PIPO"), dict(mode="sparkle", who="PIPO")])],
}
for _sc in ESCENAS_TURNO.values():
    for _e in _sc:
        lug13(_e[2])

# ---- día 15: «¡Como la tortuga!» (calmar el enojo): cada renglón es un gesto para imitar ----
def _ac(who, que, **kw):
    return dict(mode="accion", who=who, que=que, frm=0, **kw)


_CUADRO = dict(sp="easel_rainbow", em="•", mode="ground", at=(2.0, 0.4), alto=1.45)
_CUADRO_SUCIO = dict(sp="easel_mud", em="•", mode="ground", at=(2.0, 0.4), alto=1.45)
_RAYO = dict(sp="lightning", em="•", mode="on", who="LULA", at=(0.42, -0.05), w=0.28, mano=False, detras=False)
_TODOS = "PIPO TOTO LULA:happy ZUMBI ABU"
_TPOS = dict(PIPO="frente", TOTO="derecha", LULA="izquierda", ZUMBI="centro", ABU="piedras")


def _coro_tortuga(grande=False):
    chispa = [dict(mode="sparkle", who="LULA")] if grande else []
    return [
        # «¡Me escondo, me escondo, como la tortuga!»
        ("meadow", _TODOS, [_MU, *_pos(**_TPOS), _cam("general"), _ac("ABU", "caparazon"), *[_ac(w, "agacharse") for w in
                                                                     ("PIPO", "TOTO", "LULA", "ZUMBI")]]),
        # «¡Uno, dos, tres, respiro despacito!»
        ("meadow", "PIPO LULA:calm", [_MU, *_pos(PIPO="centro", LULA="izquierda"), dict(_cam("izq"), grupo=True),
                                      _ac("PIPO", "mirar_camara")]),
        # «¡Fuuu! El enojo se va,»
        ("meadow", "LULA:calm ABU", [_MU, *_pos(LULA="centro", ABU="hongos"), dict(_cam("izq"), grupo=True),
                                     _ac("LULA", "estirarse"), _ac("ABU", "estirarse")]),
        # «¡y salgo, salgo, salgo a jugar otra vez!»
        ("meadow", _TODOS, [_MU, *_pos(**_TPOS), _cam("general"), *chispa,
                            *[_ac(w, "saltar_alto") for w in ("PIPO", "TOTO", "LULA", "ZUMBI")]]),
    ]


ESCENAS_TORTUGA = {
    "Chorus": _coro_tortuga(),
    "Chorus#1": _coro_tortuga(),
    "Chorus#2": _coro_tortuga(),
    "Verse 1": [
        # «Lula pintó un arcoíris de colores,»
        ("meadow", "LULA:happy", [_MU, *_pos(LULA="derecha"), dict(_cam("der"), grupo=True), dict(_CUADRO, mostrar=True),
                                  _gu("paints", "LULA"), dict(mode="sparkle", who="LULA")]),
        # «¡pero Toto pasó corriendo y pum, barro!»
        ("meadow", "TOTO LULA:happy", [_MU, *_pos(TOTO="hongos", LULA="derecha"), _cam("general"),
                                       dict(_CUADRO_SUCIO, mostrar=True),
                                       dict(mode="walk", who="TOTO", to=(-0.3, -0.7), frm=0, correr=True)]),
        # «Lula se puso roja, ¡truenos y relámpagos!»
        ("meadow", "LULA:angry", [_MU, *_pos(LULA="centro"), dict(_cam("izq"), grupo=True), _RAYO,
                                  _ac("LULA", "temblar")]),
        # «¿Qué hacemos con el enojo? ¡Escucha a Abu!»
        ("meadow", "ABU PIPO", [_MU, *_pos(ABU=(-1.4, -0.3), PIPO=(2.2, -0.6)), _cam("general"), _ac("ABU", "mirar_camara")]),
    ],
    "Verse 2": [
        # «Aprieto las manos fuerte, fuerte, fuerte,»
        ("meadow", "PIPO", [_MU, *_pos(PIPO="centro"), dict(_cam("izq"), grupo=True), _ac("PIPO", "temblar")]),
        # «y las suelto despacito, ¡ah, qué bien!»
        ("meadow", "PIPO", [_MU, *_pos(PIPO="centro"), dict(_cam("izq"), grupo=True), _ac("PIPO", "estirarse")]),
        # «Digo con palabras: "¡Estoy enojada!",»
        ("meadow", "LULA:angry TOTO", [_MU, *_pos(LULA="centro", TOTO="derecha"), _cam("general"),
                                       _ac("LULA", "mirar_camara")]),
        # «y un abrazo grande lo arregla todo.»
        ("meadow", "LULA:happy TOTO", [_MU, *_pos(LULA="centro", TOTO="derecha"), _cam("general"),
                                       _ac("TOTO", "abrazar", hacia="LULA"), dict(mode="sparkle", who="LULA")]),
    ],
    "Bridge": [
        # «¿Cómo está Lula? ¡Enojada!»
        ("meadow", "LULA:angry PIPO", [_MU, *_pos(LULA="centro", PIPO="frente"), dict(_cam("izq"), grupo=True), _RAYO,
                                       _ac("LULA", "temblar")]),
        # «¿Y ahora cómo está? ¡Contenta!»
        ("meadow", "LULA:happy PIPO", [_MU, *_pos(LULA="centro", PIPO="frente"), dict(_cam("izq"), grupo=True),
                                       dict(mode="sparkle", who="LULA"), _ac("LULA", "saltar_alto")]),
    ],
    "Final Chorus": _coro_tortuga(grande=True),
}
for _sc in ESCENAS_TORTUGA.values():
    for _e in _sc:
        lug13(_e[2])

# ---- día 16: «¡Otra vez, otra vez!» (la figurita que se voló): rojo, amarillo, azul y verde; volver a intentar ----
_HONGO16 = dict(sp="mushroom", em="•", mode="ground", at=(3.3, -1.9), alto=2.0)
_ARBOL16 = dict(sp="tree", em="•", mode="ground", at=(-3.7, 0.3), alto=3.6)
_FIG_PIPO = dict(sp="figurita", em="•", mode="on", who="PIPO", at=(0.6, 0.45), w=0.22)


def _fig_sobre(x, y, alto, sp="figurita", size=0.075):
    p = dict(obj=(x, y, alto))
    return dict(sp=sp, em="•", mode="vuela", pts=[p, p], frm=0, frases=1, size=size, quieta=True)


def _coro_otravez(grande=False):
    chispa = [dict(mode="sparkle", who="PIPO")] if grande else []
    return [
        # «¡Otra vez, otra vez, lo intento otra vez!»
        ("meadow", _TODOS, [_MU, *_pos(**_TPOS), _cam("general"), *[_ac(w, "saltar_alto") for w in
                                                                     ("PIPO", "TOTO", "LULA", "ZUMBI")]]),
        # «¡Si me caigo, me levanto: uno, dos y tres!»
        ("meadow", "PIPO TOTO", [_MU, *_pos(PIPO="centro", TOTO="derecha"), dict(_cam("izq"), grupo=True),
                                 _ac("TOTO", "caer"), _ac("PIPO", "brazos_arriba")]),
        # «Respiro, pido ayuda, ¡y lo vuelvo a hacer!»
        ("meadow", "PIPO ABU", [_MU, *_pos(PIPO="frente", ABU="centro"), dict(_cam("izq"), grupo=True),
                                _ac("PIPO", "estirarse"), _ac("ABU", "abrazar", hacia="PIPO")]),
        # «¡Otra vez, otra vez, lo intento otra vez!»
        ("meadow", _TODOS, [_MU, *_pos(**_TPOS), _cam("general"), *chispa,
                            *[_ac(w, "brazos_arriba") for w in ("PIPO", "TOTO", "LULA", "ZUMBI", "ABU")]]),
    ]


ESCENAS_OTRAVEZ = {
    "Chorus": _coro_otravez(),
    "Chorus#1": _coro_otravez(),
    "Chorus#2": _coro_otravez(),
    "Verse 1": [
        # «Se voló mi figurita, ¡fiuuu, qué viento!»
        ("meadow", "PIPO", [_MU, *_pos(PIPO="frente"), dict(_cam("izq"), grupo=True),
                            dict(sp="figurita", em="•", mode="vuela", frm=0, frases=1, size=0.075, demora=0.4,
                                 pts=[dict(who="PIPO", dx=0.06, dy=0.06), (0.75, 0.3), (1.2, 0.12)]),
                            _ac("PIPO", "senalar", hacia="cielo")]),
        # «Cayó en algo rojo: ¡un hongo rojo!»
        ("meadow", "PIPO TOTO", [_MU, *_pos(PIPO="centro", TOTO=(1.0, -0.4)), dict(_cam("der"), grupo=True),
                                 dict(_HONGO16, mostrar=True), _fig_sobre(3.3, -1.9, 2.0),
                                 _ac("PIPO", "senalar", hacia="mushroom")]),
        # «Salto, salto, salto… ¡ay, no llegué!»
        ("meadow", "PIPO", [_MU, *_pos(PIPO=(2.0, -2.4)), dict(_cam("der"), grupo=True), dict(_HONGO16, mostrar=True),
                            _fig_sobre(3.3, -1.9, 2.0), _ac("PIPO", "saltar_alto")]),
        # «Amarillo, una flor… ¡allá se fue!»
        ("meadow", "ZUMBI PIPO", [_MU, *_pos(ZUMBI="centro", PIPO="frente"), dict(_cam("izq"), grupo=True),
                                  dict(sp="flower_magic", em="•", mode="ground", at=(-2.4, -0.4), alto=2.2,
                                       mostrar=True),
                                  _ac("ZUMBI", "girar"), _ac("PIPO", "senalar", hacia="flower_magic")]),
    ],
    "Verse 2": [
        # «Azul como el globito, sube, sube, ¡fiuuu!»
        ("meadow", "PIPO LULA:happy", [_MU, *_pos(PIPO="frente", LULA="izquierda"), _cam("general"),
                                       dict(sp="balloon_blue", em="•", mode="vuela", frm=0, frases=1, size=0.16,
                                            pts=[(0.7, 0.55), (0.55, 0.3), (0.4, -0.15)]),
                                       _ac("PIPO", "saltar_alto"), _ac("LULA", "senalar", hacia="cielo")]),
        # «Verde como el árbol, ¡allá arriba está!»
        ("meadow", "PIPO ZUMBI", [_MU, *_pos(PIPO="centro", ZUMBI="izquierda"), dict(_cam("izq"), grupo=True),
                                  dict(_ARBOL16, mostrar=True), _fig_sobre(-3.7, 0.3, 3.3),
                                  _ac("ZUMBI", "senalar", hacia="tree"), _ac("PIPO", "senalar", hacia="tree")]),
        # «Toto, Lula, Zumbi, ¡vengan a ayudar!»
        ("meadow", _TODOS, [_MU, *_pos(**_TPOS), _cam("general"), _ac("PIPO", "brazos_arriba"),
                            _ac("TOTO", "saltar_alto"), _ac("LULA", "saltar_alto"), _ac("ZUMBI", "girar")]),
        # «¡Juntos, juntos, la vamos a alcanzar!»
        ("meadow", "PIPO TOTO LULA:happy", [_MU, *_pos(PIPO="centro", TOTO="frente", LULA="hongos"),
                                            dict(_cam("izq"), grupo=True), dict(_ARBOL16, mostrar=True),
                                            _fig_sobre(-3.7, 0.3, 3.3), _ac("LULA", "estirarse"),
                                            _ac("TOTO", "abrazar", hacia="PIPO")]),
    ],
    "Bridge": [
        # «¿Nos rendimos? ¡No!»
        ("meadow", "PIPO TOTO ZUMBI", [_MU, *_pos(PIPO="centro", TOTO="derecha", ZUMBI="izquierda"), _cam("general"),
                                       _ac("PIPO", "mirar_camara"), _ac("TOTO", "temblar")]),
        # «¿Lo intentamos? ¡Sí!»
        ("meadow", "PIPO TOTO ZUMBI", [_MU, *_pos(PIPO="centro", TOTO="derecha", ZUMBI="izquierda"), _cam("general"),
                                       _ac("PIPO", "saltar_alto"), _ac("TOTO", "saltar_alto"),
                                       _ac("ZUMBI", "saltar_alto")]),
    ],
    "Final Chorus": [
        # «¡Otra vez, otra vez, lo intento, pido ayuda y lo vuelvo a hacer!»
        ("meadow", "PIPO TOTO", [_MU, *_pos(PIPO="centro", TOTO="frente"), dict(_cam("izq"), grupo=True),
                                 _FIG_PIPO, dict(mode="sparkle", who="PIPO"), _ac("PIPO", "brazos_arriba")]),
        # «¡Otra vez, otra vez, lo intento otra vez!»
        ("meadow", _TODOS, [_MU, *_pos(**_TPOS), _cam("general"), _FIG_PIPO, dict(mode="sparkle", who="PIPO"),
                            dict(sp="confetti", em="•", mode="sky", x=0.5, y=0.2, size=0.3),
                            *[_ac(w, "saltar_alto") for w in ("PIPO", "TOTO", "LULA", "ZUMBI")]]),
    ],
}
for _sc in ESCENAS_OTRAVEZ.values():
    for _e in _sc:
        lug13(_e[2])

# ---- día 17: «¡Digo la verdad!» y «¡Pedacito a pedacito!» (el jarrón de Abu, en el cuarto) ----
_JAR17 = (-1.7, -0.7)
_TODOS_R = "PIPO TOTO LULA:happy ZUMBI ABU"
_TPOS_R = dict(PIPO="frente", TOTO=(-0.4, -1.0), LULA=(-2.8, -0.4), ZUMBI=(2.0, -0.6), ABU=(-3.1, -1.2))


def _jar17(sp="vase_full"):
    alto = 0.75 if sp == "vase_half" else (0.8 if sp == "vase_broken" else 2.3)
    return dict(sp=sp, em="•", mode="ground", at=_JAR17, alto=alto, mostrar=True)


def _j17(sp):
    """los estribillos se repiten en distintos momentos de la historia: ahí no va el jarrón"""
    return [] if sp is None else [_jar17(sp)]


def _girasoles_toto():
    return dict(sp="sunflowers", em="•", mode="vuela", frm=0, frases=1, size=0.15, quieta=True,
                pts=[dict(who="TOTO", dy=-0.15)] * 2)


def _coro_verdad(grande=False, jarron=None):
    chispa = [dict(mode="sparkle", who="TOTO")] if grande else []
    return [
        # «¡Digo la verdad, la verdad, la verdad!»
        ("room", _TODOS_R, [_MU, *_pos(**_TPOS_R), _cam("general"), *_j17(jarron),
                            *[_ac(w, "saltar_alto") for w in ("PIPO", "TOTO", "LULA", "ZUMBI")]]),
        # «¡Fue sin querer y lo voy a contar!»
        ("room", "TOTO PIPO", [_MU, *_pos(TOTO=(-0.4, -1.4), PIPO=(1.2, -1.0)), dict(_cam("izq"), grupo=True),
                               *_j17(jarron), _ac("TOTO", "mirar_camara"), _ac("PIPO", "brazos_arriba")]),
        # «¡La piedrita de la panza se va, se va, se va!»
        ("room", "TOTO LULA:happy", [_MU, *_pos(TOTO="frente", LULA=(-2.8, -0.4)), dict(_cam("general"), grupo=True),
                                     _ac("TOTO", "girar"), _ac("LULA", "girar")]),
        # «¡Digo la verdad, la verdad, la verdad!»
        ("room", _TODOS_R, [_MU, *_pos(**_TPOS_R), _cam("general"), *_j17(jarron), *chispa,
                            *[_ac(w, "brazos_arriba") for w in ("PIPO", "TOTO", "LULA", "ZUMBI", "ABU")]]),
    ]


ESCENAS_VERDAD = {
    "Chorus": _coro_verdad(),
    "Chorus#1": _coro_verdad(),
    "Chorus#2": _coro_verdad(),
    "Verse 1": [
        # «Uy, uy, uy, la pelota rebotó,»
        ("room", "TOTO", [_MU, *_pos(TOTO=(0.4, -1.6)), dict(_cam("izq"), grupo=True), _jar17("vase_full"),
                          dict(sp="ball", em="•", mode="vuela", frm=0, frases=1, size=0.07,
                               pts=[(1.1, 0.6), (0.85, 0.78), (0.65, 0.55), (0.8, 0.75)]),
                          _ac("TOTO", "temblar")]),
        # «¡Crash! hizo el jarrón, ¡y se rompió!»
        ("room", "TOTO", [_MU, *_pos(TOTO=(0.4, -1.6)), dict(_cam("izq"), grupo=True), _jar17("vase_broken"),
                          _ac("TOTO", "brazos_arriba")]),
        # «Escondo los pedacitos, ¡shhh, que nadie vea!»
        ("room", "TOTO", [_MU, *_pos(TOTO=(0.0, -0.6)), _cam("general"),
                          dict(sp="shard", em="•", mode="on", who="TOTO", at=(0.45, 0.55), w=0.22),
                          _ac("TOTO", "esconderse")]),
        # «Pero la panza me pesa, ¡ay, qué pena!»
        ("room", "TOTO LULA:sad", [_MU, *_pos(TOTO=(-0.4, -1.4), LULA=(-2.8, -0.4)), dict(_cam("izq"), grupo=True),
                                   _ac("TOTO", "agacharse"), _ac("LULA", "agacharse")]),
    ],
    "Verse 2": [
        # «Me tiembla la colita, me tiembla la nariz,»
        ("room", "TOTO PIPO", [_MU, *_pos(TOTO=(-1.7, -0.7), PIPO=(0.6, -1.4)), dict(_cam("izq"), grupo=True),
                               _girasoles_toto(), _ac("TOTO", "temblar")]),
        # «una mentirita no me hace feliz.»
        ("room", "TOTO LULA:sad", [_MU, *_pos(TOTO=(-0.4, -1.4), LULA=(-2.8, -0.4)), dict(_cam("izq"), grupo=True),
                                   _ac("TOTO", "agacharse")]),
        # «Respiro despacito, junto mi valor,»
        ("room", "TOTO PIPO", [_MU, *_pos(TOTO="frente", PIPO=(1.8, -0.8)), dict(_cam("general"), grupo=True),
                               _ac("TOTO", "estirarse"), _ac("PIPO", "estirarse")]),
        # «¡lo digo fuerte y claro, como un campeón!»
        ("room", _TODOS_R, [_MU, *_pos(**_TPOS_R), _cam("general"), _ac("TOTO", "brazos_arriba"),
                            _ac("PIPO", "saltar_alto"), _ac("ZUMBI", "girar")]),
    ],
    "Bridge": [
        # «¿Fuiste tú? ¡Fui yo!»
        ("room", "ABU TOTO", [_MU, *_pos(ABU=(-3.1, -1.2), TOTO=(-1.4, -1.2)), dict(_cam("izq"), grupo=True),
                              _ac("ABU", "senalar", hacia="TOTO"), _ac("TOTO", "brazos_arriba")]),
        # «¿Lo dices? ¡Lo digo!»
        ("room", "ABU TOTO", [_MU, *_pos(ABU=(-3.1, -1.2), TOTO=(-1.4, -1.2)), dict(_cam("general"), grupo=True),
                              _ac("TOTO", "mirar_camara"), _ac("ABU", "abrazar", hacia="TOTO")]),
    ],
    "Final Chorus": _coro_verdad(True),
}


def _coro_pedacito(etapa=None, grande=False):
    chispa = [dict(mode="sparkle", who="ABU")] if grande else []
    return [
        # «¡Pedacito a pedacito, lo vamos a arreglar!»
        ("room", _TODOS_R, [_MU, *_pos(**_TPOS_R), _cam("general"), *_j17(etapa),
                            *[_ac(w, "saltar_alto") for w in ("PIPO", "TOTO", "LULA", "ZUMBI")]]),
        # «¡Pegamento y una mano: clic, clic, clac!»
        ("room", "ABU TOTO", [_MU, *_pos(ABU=(-3.1, -1.2), TOTO=(-0.4, -1.4)), dict(_cam("izq"), grupo=True),
                              *_j17(etapa), dict(sp="glue", em="•", mode="ground", at=(-1.75, -1.6), alto=0.7, frm=0, mostrar=True),
                              _ac("ABU", "balancearse"), _ac("TOTO", "brazos_arriba")]),
        # «¡Digo «lo siento» y doy un abrazo así!»
        ("room", "TOTO ZUMBI LULA:happy", [_MU, *_pos(TOTO=(0.2, -1.4), ZUMBI=(1.6, -1.2), LULA=(-1.4, -1.2)),
                                           dict(_cam("general"), grupo=True), _ac("TOTO", "abrazar", hacia="ZUMBI"),
                                           _ac("LULA", "abrazar", hacia="TOTO")]),
        # «¡Pedacito a pedacito, juntos, sí, sí, sí!»
        ("room", _TODOS_R, [_MU, *_pos(**_TPOS_R), _cam("general"), *_j17(etapa), *chispa,
                            *[_ac(w, "brazos_arriba") for w in ("PIPO", "TOTO", "LULA", "ZUMBI", "ABU")]]),
    ]


ESCENAS_PEDACITO = {
    "Chorus": _coro_pedacito(),
    "Chorus#1": _coro_pedacito(),
    "Chorus#2": _coro_pedacito(),
    "Verse 1": [
        # «Busco, busco, ¿dónde está?»
        ("room", "PIPO ZUMBI", [_MU, *_pos(PIPO="frente", ZUMBI=(2.0, -0.6)), _cam("general"),
                                _ac("PIPO", "girar"), _ac("ZUMBI", "girar")]),
        # «¡Uno debajo de la alfombra, mira acá!»
        ("room", "PIPO TOTO", [_MU, *_pos(PIPO=(0.2, 0.2), TOTO="derecha"), _cam("general"),
                               dict(sp="shard", em="•", mode="ground", at=(1.0, 0.0), alto=0.5, mostrar=True),
                               _ac("PIPO", "senalar", hacia=(0.9, 0.9))]),
        # «Otro en la espalda de Toto, ¡qué pegote!»
        ("room", "TOTO LULA:happy", [_MU, *_pos(TOTO=(-0.4, -1.4), LULA=(-2.8, -0.4)), dict(_cam("izq"), grupo=True),
                                     dict(sp="shard", em="•", mode="vuela", frm=0, frases=1, size=0.06, quieta=True,
                                          pts=[dict(who="TOTO", dx=0.075, dy=0.075)] * 2),
                                     _ac("TOTO", "girar"), _ac("LULA", "saltar_alto")]),
        # «¡Y otro con el osito, en el baúl del rincón!»
        ("room", "ZUMBI PIPO", [_MU, *_pos(ZUMBI=(-2.2, 0.6), PIPO="frente"), dict(_cam("izq"), grupo=True),
                                dict(sp="teddy", em="•", mode="ground", at=(-3.2, 1.2), alto=0.95, mostrar=True),
                                _ac("ZUMBI", "senalar", hacia="teddy")]),
    ],
    "Verse 2": [
        # «Rayitas doradas brillan, brillan, ¡sí!»
        ("room", "ABU PIPO", [_MU, *_pos(ABU=(-3.1, -1.2), PIPO=(-0.2, -1.6)), dict(_cam("izq"), grupo=True),
                              _jar17("vase_half"), dict(mode="sparkle", who="ABU"), _ac("ABU", "brazos_arriba")]),
        # «Un jarrón con rayitas es más lindo así.»
        ("room", "LULA:happy TOTO", [_MU, *_pos(LULA=(-2.8, -0.4), TOTO=(0.9, -0.8)), dict(_cam("izq"), grupo=True),
                                     _jar17("vase_half"), _ac("LULA", "girar"), _ac("TOTO", "senalar",
                                                                                    hacia="vase_half")]),
        # «Cuando algo se rompe, no hay que llorar:»
        ("room", "ABU TOTO", [_MU, *_pos(ABU=(-3.1, -1.2), TOTO=(-1.4, -1.2)), dict(_cam("izq"), grupo=True),
                              _ac("ABU", "abrazar", hacia="TOTO")]),
        # «¡se dice la verdad y se vuelve a pegar!»
        ("room", _TODOS_R, [_MU, *_pos(**_TPOS_R), _cam("general"), _jar17("vase_half"),
                            _ac("TOTO", "brazos_arriba"), _ac("PIPO", "saltar_alto")]),
    ],
    "Bridge": [
        # «¿Cuántos pedacitos? ¡Cinco!»
        ("room", "PIPO TOTO ZUMBI", [_MU, *_pos(PIPO="frente", TOTO=(-0.4, -1.0), ZUMBI=(2.0, -0.6)), _cam("general"),
                                     _ac("PIPO", "mirar_camara"), _ac("ZUMBI", "brazos_arriba")]),
        # «¡Uno, dos, tres, cuatro, cinco!»
        ("room", "PIPO TOTO ZUMBI", [_MU, *_pos(PIPO="frente", TOTO=(-0.4, -1.0), ZUMBI=(2.0, -0.6)), _cam("general"),
                                     *[_ac(w, "saltar_alto") for w in ("PIPO", "TOTO", "ZUMBI")]]),
    ],
    "Final Chorus": _coro_pedacito(grande=True),
}


# ---- día 19: «¡Bola, bola, bolita!» (canciones/muneco): el muñeco se arma en el mismo lugar mientras se canta ----
_SM19 = (2.2, 0.4)  # dónde se arma el muñeco en el mundo de nieve (cerca de la cámara, a la derecha)
_ALTO19 = {1: 0.8, 2: 1.26, 3: 1.64, 4: 1.64, 5: 1.64, 6: 1.9}
_TODOS_N = "PIPO TOTO LULA:happy ZUMBI ABU"
_TPOS_N = dict(PIPO=(-1.7, -1.4), TOTO=(0.3, -0.7), LULA=(3.8, 0.5), ZUMBI=(4.4, -0.2), ABU=(3.6, -0.8))  # a los costados del muñeco


def _mun19(k):
    return dict(sp=f"snow_b{k}", em="•", mode="ground", at=_SM19, alto=_ALTO19[k], mostrar=True)


def _coro_muneco(k, copito=False):
    m = [] if copito else [_mun19(k)]
    todos = _TODOS_N + (" G:Copito" if copito else "")
    pos = dict(_TPOS_N, **({"G:Copito": _SM19} if copito else {}))
    return [
        # «¡Bola, bola, bolita,»
        ("snow", todos, [_MU, *_pos(**pos), _cam("general"), *m,
                         _ac("PIPO", "balancearse"), _ac("TOTO", "balancearse")]),
        # «ruedo la nieve blanquita!»
        ("snow", "PIPO TOTO", [_MU, *_pos(PIPO=(-1.4, -1.2), TOTO=(2.4, -0.6)), dict(_cam("general"), grupo=True, fija=True),
                               dict(mode="walk", who="PIPO", to=(0.0, -1.2), frm=0),
                               dict(sp="snowball19", em="•", mode="vuela", rueda=True, size=0.2, crece=(0.55, 1.05), frm=0,
                                    pts=[dict(obj=(-0.6, -1.35, 0.0)), dict(obj=(1.05, -1.35, 0.0))]),
                               _ac("TOTO", "saltitos")]),
        # «¡Brrr, qué frío, qué frío!»
        ("snow", "TOTO LULA:happy ZUMBI", [_MU, *_pos(TOTO=(-0.6, -1.6), LULA=(-2.6, -0.6), ZUMBI=(1.0, -1.2)),
                                           dict(_cam("general"), grupo=True),
                                           *[_ac(w, "temblar") for w in ("TOTO", "LULA", "ZUMBI")]]),
        # «¡Muñeco de nieve, amigo mío!»
        ("snow", todos, [_MU, *_pos(**pos), _cam("general"), *m, *([dict(mode="sparkle", who="G:Copito")] if copito else []),
                         *[_ac(w, "brazos_arriba") for w in ("PIPO", "TOTO", "LULA", "ZUMBI", "ABU")]]),
    ]


ESCENAS_MUNECO = {
    "Chorus": _coro_muneco(6),
    "Chorus#1": _coro_muneco(2),
    "Chorus#2": _coro_muneco(4),
    "Verse 1": [
        # «Empujo la bola grande,»
        ("snow", "PIPO TOTO", [_MU, *_pos(PIPO=(0.7, 0.4), TOTO=(3.6, -0.8)), dict(_cam("der"), grupo=True), _mun19(1),
                               _ac("PIPO", "balancearse"), _ac("TOTO", "balancearse")]),
        # «¡empuja tú también, dale!»
        ("snow", "PIPO", [_MU, *_pos(PIPO="frente"), _mun19(1), _ac("PIPO", "mirar_camara")]),
        # «Encima va la mediana,»
        ("snow", "TOTO ABU", [_MU, *_pos(TOTO=(0.7, 0.4), ABU=(3.6, -0.8)), dict(_cam("der"), grupo=True), _mun19(2),
                              _ac("TOTO", "brazos_arriba")]),
        # «¡arriba, arriba, con ganas!»
        ("snow", _TODOS_N, [_MU, *_pos(**_TPOS_N), _cam("general"), _mun19(2),
                            *[_ac(w, "saltar_alto") for w in ("PIPO", "TOTO", "ZUMBI")]]),
    ],
    "Verse 2": [
        # «La cabeza, redondita,»
        ("snow", "ZUMBI PIPO", [_MU, *_pos(ZUMBI=(0.7, 0.4), PIPO=(3.6, -0.8)), dict(_cam("der"), grupo=True),
                                _mun19(3), _ac("ZUMBI", "senalar", hacia="snow_b3")]),
        # «¡con dos ojos de piedrita!»
        ("snow", "ABU LULA:happy", [_MU, *_pos(ABU=(0.7, 0.4), LULA=(3.6, -0.8)), dict(_cam("der"), grupo=True),
                                    _mun19(3), dict(sp="coal19", em="•", mode="on", who="ABU", at=(0.45, 0.6), w=0.3)]),
        # «Nariz de zanahoria: ¡pop!»
        ("snow", "TOTO PIPO", [_MU, *_pos(TOTO=(0.7, 0.4), PIPO=(3.6, -0.8)), dict(_cam("der"), grupo=True),
                               _mun19(4), _ac("TOTO", "saltar_alto")]),
        # «¡Tres botones: pom, pom, pom!»
        ("snow", _TODOS_N, [_MU, *_pos(**_TPOS_N), _cam("general"), _mun19(4)]),
    ],
    "Verse 3": [
        # «Tiene frío, pobrecito,»
        ("snow", "LULA:sad TOTO", [_MU, *_pos(LULA=(0.7, 0.4), TOTO=(3.6, -0.8)), dict(_cam("der"), grupo=True),
                                   _mun19(4), _ac("LULA", "temblar")]),
        # «¡te doy mi bufanda, amiguito!»
        ("snow", "TOTO", [_MU, *_pos(TOTO="frente"), _mun19(4),
                          dict(sp="scarf19", em="•", mode="on", who="TOTO", at=(0.45, 0.6), w=0.34),
                          _ac("TOTO", "mirar_camara")]),
        # «Dar es lindo, ¿sabes qué?»
        ("snow", "TOTO PIPO", [_MU, *_pos(TOTO=(0.7, 0.4), PIPO=(3.6, -0.8)), dict(_cam("der"), grupo=True),
                               _mun19(5), _ac("PIPO", "abrazar", hacia="TOTO")]),
        # «¡Da calorcito, ya lo ves!»
        ("snow", _TODOS_N, [_MU, *_pos(**_TPOS_N), _cam("general"), _mun19(5),
                            *[_ac(w, "brazos_arriba") for w in ("PIPO", "TOTO", "LULA", "ZUMBI", "ABU")]]),
    ],
    "Bridge": [
        # «¿Qué le falta? ¡El sombrero!»
        ("snow", "ABU PIPO", [_MU, *_pos(ABU=(0.7, 0.4), PIPO=(3.6, -0.8)), dict(_cam("der"), grupo=True), _mun19(5),
                              dict(sp="woolhat19", em="•", mode="on", who="ABU", at=(0.45, 0.6), w=0.3),
                              _ac("PIPO", "mirar_camara")]),
        # «¿Y qué más? ¡Un abrazo sincero!»
        ("snow", _TODOS_N, [_MU, *_pos(**_TPOS_N), _cam("general"), _mun19(6), dict(mode="sparkle", who="PIPO"),
                            _ac("PIPO", "abrazar", hacia="snow_b6"), _ac("TOTO", "abrazar", hacia="snow_b6")]),
    ],
    "Final Chorus": _coro_muneco(6, copito=True),
}

# ---- día 20: «¡Uno para ti, uno para mí!» (canciones/regalos, cumbia navideña): los regalos van de mano en mano ----
_MU20 = dict(mode="mundo", tema="cuarto_navidad")  # en las canciones el escenario va en el «mundo»
_TODOS_X = "PIPO TOTO LULA:happy ZUMBI ABU"
_TPOS_X = dict(PIPO=(-0.8, -1.2), TOTO=(0.6, -0.6), LULA=(-3.0, 0.2), ZUMBI=(2.6, -0.4), ABU=(3.6, 0.6))


def _reg20(sp, at, alto=0.5):
    return dict(sp=sp, em="•", mode="ground", at=at, alto=alto, mostrar=True)


def _on20(sp, who, w=0.3):
    return dict(sp=sp, em="•", mode="on", who=who, at=(0.45, 0.6), w=w)


def _coro_regalos(grande=False):
    return [
        # «¡Uno para ti, uno para mí,»
        ("room", "PIPO TOTO", [_MU20, *_pos(PIPO=(-1.4, -1.4), TOTO=(0.6, -1.0)), dict(_cam("general"), grupo=True),
                               _on20("gift_blue", "PIPO"), _on20("gift_green", "TOTO"), _ac("PIPO", "senalar", hacia="TOTO")]),
        # «compartir es lindo, ¡sí, sí, sí!»
        ("room", _TODOS_X, [_MU20, *_pos(**_TPOS_X), _cam("general"),
                            *[_ac(w, "saltar_alto") for w in ("PIPO", "TOTO", "ZUMBI")]]),
        # «Tilín, tilín, la campanita,»
        ("room", "LULA:happy ZUMBI", [_MU20, *_pos(LULA=(-1.0, -1.2), ZUMBI=(1.0, -1.4)), dict(_cam("izq"), grupo=True),
                                      _ac("ZUMBI", "girar"), _ac("LULA", "girar")]),
        # «¡la Navidad es más bonita!»
        ("room", _TODOS_X, [_MU20, *_pos(**_TPOS_X), _cam("general"), *([_reg20("gift_pile20", (0.3, 2.2), 1.3)] if grande else []),
                            *[_ac(w, "brazos_arriba") for w in ("PIPO", "TOTO", "LULA", "ZUMBI", "ABU")]]),
    ]


ESCENAS_REGALOS = {
    "Chorus": _coro_regalos(),
    "Chorus 2": _coro_regalos(),
    "Chorus 3": _coro_regalos(),
    "Verse 1": [
        # «Tengo un regalo, ¿qué será?»
        ("room", "TOTO PIPO", [_MU20, *_pos(TOTO=(-0.4, -1.4), PIPO=(1.6, -1.0)), dict(_cam("general"), grupo=True),
                               _on20("gift_yellow", "TOTO"), _ac("TOTO", "mirar_camara")]),
        # «¡Lo sacudo: tra, tra, tra!»
        ("room", "TOTO", [_MU20, *_pos(TOTO="frente"), _on20("gift_yellow", "TOTO"), _ac("TOTO", "temblar")]),
        # «Se lo doy a mi amiguito,»
        ("room", "TOTO ZUMBI", [_MU20, *_pos(TOTO=(-0.6, -1.2), ZUMBI=(1.2, -1.4)), dict(_cam("general"), grupo=True),
                                _on20("gift_yellow", "ZUMBI", 0.26), _ac("TOTO", "senalar", hacia="ZUMBI")]),
        # «¡un abrazo apretadito!»
        ("room", "TOTO ZUMBI", [_MU20, *_pos(TOTO=(-0.4, -1.2), ZUMBI=(0.8, -1.3)), dict(_cam("general"), grupo=True),
                                _ac("ZUMBI", "abrazar", hacia="TOTO")]),
    ],
    "Verse 2": [
        # «Dos regalos, ¡qué emoción!»
        ("room", "LULA:happy PIPO", [_MU20, *_pos(LULA=(-1.2, -1.0), PIPO=(1.0, -1.2)), dict(_cam("der"), grupo=True),
                                     _reg20("gift_blue", (0.0, -0.4)), _reg20("gift_green", (0.5, -0.2), 0.45),
                                     _ac("PIPO", "saltar_alto")]),
        # «¡Pum, pum, pum!, mi corazón.»
        ("room", "PIPO", [_MU20, *_pos(PIPO="frente"), _ac("PIPO", "mirar_camara"), dict(mode="sparkle", who="PIPO")]),
        # «Uno lo guardo, otro lo doy»
        ("room", "PIPO LULA:happy", [_MU20, *_pos(PIPO=(-0.8, -1.2), LULA=(1.2, -1.0)), dict(_cam("general"), grupo=True),
                                     _on20("gift_blue", "PIPO"), _on20("gift_green", "LULA", 0.26),
                                     _ac("PIPO", "senalar", hacia="LULA")]),
        # «¡y bailamos, tú y yo!»
        ("room", _TODOS_X, [_MU20, *_pos(**_TPOS_X), _cam("general"),
                            *[_ac(w, "girar") for w in ("PIPO", "LULA", "TOTO")]]),
    ],
    "Verse 3": [
        # «Tres regalos bajo el árbol,»
        ("room", "PIPO TOTO ABU", [_MU20, *_pos(PIPO=(-2.0, -0.4), TOTO=(1.5, -0.4), ABU=(3.3, 0.0)), _cam("general"),
                                   _ac("PIPO", "senalar", hacia="arbol")]),
        # «tic, tac, tic, tac, ¡no los abras!»
        ("room", "ABU TOTO", [_MU20, *_pos(ABU=(-1.1, -1.0), TOTO=(1.4, -1.1)), dict(_cam("general"), grupo=True),
                              _ac("ABU", "mirar_camara"), _ac("TOTO", "saltitos")]),
        # «Espero, espero, ¡sí, señor!,»
        ("room", "TOTO", [_MU20, *_pos(TOTO="frente"), _ac("TOTO", "brazos_arriba")]),
        # «¡esperar juntos es mejor!»
        ("room", _TODOS_X, [_MU20, *_pos(**_TPOS_X), _cam("general"), _ac("ABU", "abrazar", hacia="TOTO")]),
    ],
    "Bridge": [
        # «¿Para quién? ¡Para ti!»
        ("room", "PIPO ZUMBI", [_MU20, *_pos(PIPO="frente", ZUMBI=(1.6, -1.2)), _cam("general"),
                                _on20("gift_blue", "PIPO"), _ac("PIPO", "mirar_camara")]),
        # «¡Y para mí!»
        ("room", "TOTO", [_MU20, *_pos(TOTO="frente"), _on20("gift_green", "TOTO"), _ac("TOTO", "saltar_alto")]),
        # «¡Para todos!»
        ("room", _TODOS_X, [_MU20, *_pos(**_TPOS_X), _cam("general"), _reg20("gift_pile20", (0.3, 2.2), 1.3),
                            *[_ac(w, "brazos_arriba") for w in ("PIPO", "TOTO", "ZUMBI")]]),
        # «¡Compartir regalos es mejor!»
        ("room", _TODOS_X, [_MU20, *_pos(**_TPOS_X), _cam("general"), dict(mode="sparkle", who="TOTO"),
                            *[_ac(w, "saltar_alto") for w in ("PIPO", "LULA", "ABU")]]),
    ],
    "Final Chorus": _coro_regalos(grande=True),
}

# ---- día 21: «¡Cinco, cuatro, tres… luz!» (canciones/luces, rock infantil, 118 bpm): estrofas a oscuras (cantadas
# bajito, solo alumbra Lula o la linterna) y estribillos con las luces del árbol prendidas ----
_TODOS_L = "PIPO TOTO LULA:happy ZUMBI ABU"
_TPOS_L = dict(PIPO=(-0.8, -1.2), TOTO=(0.6, -0.6), LULA=(-3.0, 0.2), ZUMBI=(2.6, -0.4), ABU=(3.6, 0.6))


def _osc(*luces, alpha=0.88):
    return dict(mode="apagon", frm=0, luces=list(luces), alpha=alpha)


def _coro_luces(final=False):
    return [
        # «¡Cinco, cuatro, tres, dos, uno,»
        ("room", "PIPO", [_MU20, *_pos(PIPO="frente"), _ac("PIPO", "mirar_camara"), _ac("PIPO", "brazos_arriba")]),
        # «no hay miedo ninguno!»
        ("room", "LULA:happy TOTO", [_MU20, *_pos(LULA=(-1.0, -1.0), TOTO=(1.0, -1.2)), dict(_cam("general"), grupo=True),
                                     _ac("LULA", "saltar_alto"), dict(mode="sparkle", who="LULA")]),
        # «Si se apaga, ¡clic, clac, clic!,»
        ("room", "LULA:happy ZUMBI", [_MU20, *_pos(LULA=(-1.0, -1.2), ZUMBI=(1.0, -1.4)), dict(_cam("general"), grupo=True),
                                      _osc("LULA"), _ac("ZUMBI", "temblar")]),
        # «¡prendo la luz, y brilla así!»
        ("room", _TODOS_L, [_MU20, *_pos(**_TPOS_L), _cam("general"), dict(mode="flash", lines=[0]),
                            dict(mode="sparkle", who="PIPO"), *([dict(mode="sparkle", who="TOTO")] if final else []),
                            *[_ac(w, "brazos_arriba") for w in ("PIPO", "TOTO", "LULA", "ZUMBI", "ABU")]]),
    ]


ESCENAS_LUCES = {
    "Chorus": _coro_luces(),
    "Chorus 2": _coro_luces(),
    "Chorus 3": _coro_luces(),
    "Chorus 4": _coro_luces(),
    "Verse 1": [
        # «Bajito, bajito, ¡shhh!, ratón,»
        ("room", "PIPO LULA:happy", [_MU20, *_pos(PIPO=(-0.6, -1.2), LULA=(1.2, -1.0)), dict(_cam("general"), grupo=True),
                                     _osc("LULA"), _ac("PIPO", "agacharse")]),
        # «la noche llegó a mi rincón.»
        ("room", "LULA:happy", [_MU20, *_pos(LULA="frente"), _osc("LULA"), _ac("LULA", "mirar_camara")]),
        # «Mis ojos miran: ¡tic, tic, tac!,»
        ("room", "TOTO", [_MU20, *_pos(TOTO="frente"), _on20("flashlight", "TOTO", 0.4),
                          _osc(dict(who="TOTO", dy=-0.02, r=0.26)), _ac("TOTO", "mirar_camara")]),
        # «¿y mis amigos? ¡Aquí están!»
        ("room", _TODOS_L, [_MU20, *_pos(**_TPOS_L), _cam("general"), _on20("flashlight", "TOTO", 0.4),
                            _osc("LULA", dict(at=[(0.15, 0.55), (0.85, 0.55)], r=0.22, periodo=2.6), alpha=0.8),
                            *[_ac(w, "saltar_alto") for w in ("PIPO", "ZUMBI", "ABU")]]),
    ],
    "Verse 2": [
        # «Una sombra hace ¡buuu, buuu!,»
        ("room", "TOTO", [_MU20, *_pos(TOTO="frente"), _on20("flashlight", "TOTO", 0.4),
                          _osc(dict(who="TOTO", r=0.24)), _ac("TOTO", "temblar")]),
        # «¿será un monstruo? ¡No, eres tú!»
        ("room", "PIPO ZUMBI", [_MU20, *_pos(PIPO=(-0.8, -1.2), ZUMBI=(1.2, -1.4)), dict(_cam("general"), grupo=True),
                                _osc(dict(who="ZUMBI", r=0.24), dict(who="PIPO", r=0.2)),
                                _ac("PIPO", "senalar", hacia="ZUMBI")]),
        # «Con la mano hago un conejo,»
        ("room", "ABU", [_MU20, *_pos(ABU="frente"), _osc(dict(who="ABU", r=0.3)), _ac("ABU", "brazos_arriba")]),
        # «¡salta, salta en el espejo!»
        ("room", _TODOS_L, [_MU20, *_pos(**_TPOS_L), _cam("general"), _osc("LULA", dict(at=(0.5, 0.55), r=0.32), alpha=0.78),
                            *[_ac(w, "saltar_alto") for w in ("PIPO", "TOTO", "ZUMBI", "ABU")]]),
    ],
    "Bridge": [
        # «¿Quién está ahí? ¡Soy yo!»
        ("room", "PIPO", [_MU20, *_pos(PIPO="frente"), _osc(dict(who="PIPO", r=0.28)), _ac("PIPO", "mirar_camara")]),
        # «¿Y quién canta? ¡Yo, yo, yo!»
        ("room", _TODOS_L, [_MU20, *_pos(**_TPOS_L), _cam("general"),
                            *[_ac(w, "saltar_alto") for w in ("PIPO", "TOTO", "ZUMBI")]]),
        # «¿Y si hay miedo? ¡Un abrazo!»
        ("room", "ABU LULA:happy", [_MU20, *_pos(ABU=(-0.6, -1.0), LULA=(1.0, -1.0)), dict(_cam("general"), grupo=True),
                                    _ac("ABU", "abrazar", hacia="LULA"), dict(mode="sparkle", who="LULA")]),
        # «¡Pum, pum, pum!, ¡y paso a paso!»
        ("room", "TOTO", [_MU20, *_pos(TOTO="frente"), _ac("TOTO", "saltar_alto")]),
    ],
    "Final Chorus": _coro_luces(final=True),
}
# ---- día 22: «¡Galletita, galletita!» (canciones/galletas, pop infantil navideño, 112 bpm): en la cocina de Abu;
# acumulativa con gestos (lavar ¡chas!, harina ¡puf!, huevo ¡crac!, batir ¡tac!, rodillo, estrellas) y el estribillo
# amasando (¡plas, plas, plas!). El PRIMER estribillo es el primer cuadro del programa = la miniatura: Toto en primer
# plano con la boca muy abierta junto al bol y los demás amasando detrás.
_MU22 = dict(mode="mundo", tema="cocina_navidad")
_TODOS_G = "PIPO TOTO LULA:happy ZUMBI ABU"
_TPOS_G = dict(PIPO=(-0.9, -1.2), TOTO=(0.7, -0.8), LULA=(-3.2, 0.2), ZUMBI=(2.6, -0.6), ABU=(3.6, 0.4))


def _mesa22(sp, alto, dx=0.0, mostrar=True):
    return dict(sp=sp, em="•", mode="ground", at=(dx, 2.6), alto=alto, sobre="mesa", mostrar=mostrar)


def _on22(sp, who, w=0.3):
    return dict(sp=sp, em="•", mode="on", who=who, at=(0.45, 0.6), w=w)


def _coro_galletas(primero=False, final=False):
    return [
        # «¡Galletita, galletita,»
        ("room", "TOTO PIPO ABU", [_MU22, *_pos(TOTO=(0.2, 0.4), PIPO=(-2.6, 0.9), ABU=(2.6, 1.0)), _cam("detalle"),
                                   _mesa22("bowl22", 0.55), _ac("TOTO", "mirar_camara"),
                                   dict(mode="cara", who="TOTO", emo="sorpresa", frm=0, hasta=0),
                                   _ac("PIPO", "brazos_arriba"), _ac("ABU", "brazos_arriba")]),
        # «redondita y calentita!»
        ("room", _TODOS_G, [_MU22, *_pos(**_TPOS_G), _cam("general"), _mesa22("dough22", 0.3),
                            *[_ac(w, "girar") for w in ("PIPO", "LULA", "ZUMBI")]]),
        # «Mezclo, amaso: ¡plas, plas, plas!,»
        ("room", "PIPO TOTO", [_MU22, *_pos(PIPO=(-1.0, 0.6), TOTO=(1.0, 0.6)), dict(_cam("detalle"), grupo=True),
                               _mesa22("dough22_man", 0.3), _ac("PIPO", "aplaudir"), _ac("TOTO", "saltitos")]),
        # «¡y al horno… a esperar!»
        ("room", _TODOS_G, [_MU22, *_pos(**_TPOS_G), _cam("general"),
                            *([dict(mode="sparkle", who="TOTO")] if final else []),
                            *[_ac(w, "brazos_arriba") for w in ("PIPO", "TOTO", "LULA", "ZUMBI", "ABU")]]),
    ]


def _e24():
    import eps_24_nuevo as X
    return X


def _mesa24(quienes, estrellas):
    X = _e24()
    return [dict(mode="mundo", tema="cocina_navidad"), *X.MESA_DETRAS(*quienes),
            *[X.EST(w, sp, 0) for w, sp in estrellas.items()]]


def _cd():
    """Siempre la mesa vista de cerca (si no, la escena caía en la vista general y la estrella tapaba la cara)."""
    return dict(_cam("detalle"), fija=True)


def _lavado_galletas():
    import eps_26_nuevo as X
    from trabajos import TRABAJO
    q1, q2 = (X.G("lavabo26", (x, -1.7), 0.86, 0, solido=False, mostrar=True) for x in (0.4, -0.5))
    return [
        # «Primero lavo mis manitas,»
        ("room", "PIPO ABU", [_MU22, *_pos(PIPO=(0.4, -0.8), ABU=(-1.9, -0.4)), _cam("general"), q1,
                              *TRABAJO("PIPO", "frotar", q1, 0, 0, fx="espuma"), _ac("ABU", "aplaudir")]),
        # «¡chas, chas, chas!, con burbujitas.»
        ("room", "PIPO TOTO", [_MU22, *_pos(PIPO=(-0.5, -0.9), TOTO=(1.3, -0.6)), _cam("general"), q2,
                               *TRABAJO("PIPO", "frotar", q2, 0, 0, fx="espuma"),
                               dict(sp="bubble", em="•", mode="rise", n=10), _ac("TOTO", "saltar_alto")]),
    ]


ESCENAS_GALLETAS = {
    "Chorus": _coro_galletas(primero=True),
    "Chorus 2": _coro_galletas(),
    "Chorus 3": _coro_galletas(),
    "Chorus 4": _coro_galletas(),
    "Verse 1": [
        *_lavado_galletas(),
        # «Harina blanca: ¡puf, puf, puf!,»
        ("room", "TOTO LULA:happy", [*_mesa24(("TOTO", "LULA"), {}), _cd(), _e24().G("flour22", (0.75, 2.45), 0.75, 0, sobre="mesa"),
                                     _ac("TOTO", "brazos_arriba")]),
        # «¡me hace cosquillas: achú!»
        ("room", "TOTO", [_MU22, *_pos(TOTO="frente"), _ac("TOTO", "temblar"),
                          dict(mode="cara", who="TOTO", emo="sorpresa", frm=0, hasta=0)]),
    ],
    "Verse 2": [
        # «Rompo un huevo: ¡crac, crac, crac!,»
        ("room", "ZUMBI LULA:happy", [*_mesa24(("ZUMBI", "LULA"), {}), _cd(),
                                      _e24().G("bowl22", (-0.3, 2.45), 0.5, 0, sobre="mesa"), _on22("egg22", "ZUMBI", 0.22), _ac("ZUMBI", "saltar_alto")]),
        # «lo bato rápido: ¡tac, tac, tac!»
        ("room", "ZUMBI", [_MU22, *_pos(ZUMBI="frente"), _on22("bowl22", "ZUMBI", 0.3), _ac("ZUMBI", "girar")]),
        # «Con el rodillo, ruedo, ruedo,»
        ("room", "ABU PIPO", [*_mesa24(("ABU", "PIPO"), {}), _cd(),
                              _e24().G("dough22", (-0.2, 2.45), 0.3, 0, sobre="mesa"),
                              _e24().G("rollpin22", (0.75, 2.45), 0.32, 0, sobre="mesa"), _ac("ABU", "senalar", hacia="PIPO")]),
        # «y hago estrellas con mis dedos.»
        ("room", "PIPO", [_MU22, *_pos(PIPO=(0.0, -1.0)), dict(_cam("general"), fija=True), _on22("cutter22", "PIPO", 0.26), _ac("PIPO", "mirar_camara"),
                          dict(mode="sparkle", who="PIPO")]),
    ],
    "Bridge": [
        # «¿El horno quema? ¡Sí, señor!»
        ("room", "ABU TOTO", [_MU22, *_pos(ABU=(2.3, 7.0), TOTO=(3.9, 7.0)), dict(_cam("ventana"), grupo=True, fija=True),
                              _ac("ABU", "senalar", hacia="horno"), _ac("TOTO", "temblar")]),
        # «¿Lo tocamos? ¡No, mejor no!»
        ("room", "TOTO", [_MU22, *_pos(TOTO="frente"), _ac("TOTO", "mirar_camara"),
                          dict(mode="cara", who="TOTO", emo="sorpresa", frm=0, hasta=0)]),
        # «¿Cuánto falta? ¡Un ratito!»
        ("room", "ZUMBI LULA:happy", [_MU22, *_pos(ZUMBI=(-1.0, -1.0), LULA=(1.0, -0.8)), dict(_cam("general"), grupo=True),
                                      _on22("timer22", "ZUMBI", 0.24), _ac("LULA", "senalar", hacia="horno")]),
        # «¿Y qué hacemos? ¡Un bailecito!»
        ("room", _TODOS_G, [_MU22, *_pos(**_TPOS_G), _cam("general"),
                            *[_ac(w, "girar") for w in ("PIPO", "TOTO", "LULA", "ZUMBI", "ABU")]]),
    ],
    "Final Chorus": _coro_galletas(final=True),
}


# ---- día 23: «¡Arriba, a volar!» (Ramito, el reno, se anima a volar): swing navideño, acumulativa con gestos ----
# En la nieve (loma y cielo abierto). Ramito (G:Reno) vuela de verdad: una caminata con «alto» lo sube en el aire.
_RA = "G:Reno"
_TODOS_V = "PIPO TOTO LULA:happy ZUMBI G:Reno"
_TPOS_V = dict(PIPO=(-1.4, -1.6), TOTO=(1.4, -1.4), LULA=(-3.0, -0.4), ZUMBI=(3.0, -0.6), **{_RA: (0.0, -0.8)})
_MUP = dict(mode="mundo", tema="pueblo_navidad")


def _vc(vista, grupo=False):
    return dict(mode="cam", vista=vista, frm=0, grupo=grupo)


def _vuelo(to, alto, **kw):
    return dict(mode="walk", who=_RA, to=to, frm=0, alto=alto, **kw)


def _coro_volar(final=False):
    mu = _MUP if final else _MU
    esc = "xmas" if final else "snow"
    todos = _TODOS_V
    pos = _TPOS_V
    if final:
        pos = dict(PIPO=(-1.6, -1.2), TOTO=(1.6, -1.0), LULA=(-3.0, 0.2), ZUMBI=(3.0, -0.4),
                   **{_RA: (0.0, -0.6)})
    return [
        # «¡Arriba, arriba, a volar!»
        (esc, f"{_RA} PIPO", [mu, *_pos(**{_RA: (0.4, -1.6), "PIPO": (-1.2, -1.8)}), _vc("general", True),
                              _ac(_RA, "mirar_camara"), _ac(_RA, "saltar_alto"), _ac("PIPO", "brazos_arriba")]),
        # «¡Con miedo puedo empezar!»
        (esc, f"{_RA} LULA:happy TOTO", [mu, *_pos(**{_RA: (0.0, -1.2), "LULA": (-1.8, -0.8), "TOTO": (1.8, -1.0)}),
                                         _vc("general", True), _ac(_RA, "temblar"), _ac("LULA", "abrazar", hacia=_RA)]),
        # «Respiro y cuento: ¡uno, dos, tres!»
        (esc, todos, [mu, *_pos(**pos), _vc("general"),
                      *[_ac(w, "brazos_arriba") for w in ("PIPO", "TOTO", "ZUMBI")], _ac(_RA, "agacharse")]),
        # «¡Y despego de una vez!»
        (esc, todos, [mu, *_pos(**pos), _vc("general"), _vuelo((0.6, 0.6), 2.2 if final else 1.5),
                      dict(mode="sparkle", who=_RA), *[_ac(w, "saltar_alto") for w in ("PIPO", "TOTO", "LULA")]]),
    ]


ESCENAS_VOLAR = {
    "Chorus": _coro_volar(),
    "Chorus 2": _coro_volar(),
    "Chorus 3": _coro_volar(),
    "Chorus 4": _coro_volar(),
    "Final Chorus": _coro_volar(final=True),
    "Verse 1": [
        # «Mis patitas hacen ¡tap, tap!,»
        ("snow", f"{_RA} TOTO", [_MU, *_pos(**{_RA: (-0.8, -1.4), "TOTO": (1.2, -1.4)}), _vc("general", True),
                                 _ac(_RA, "saltar_alto"), _ac("TOTO", "saltar_alto")]),
        # «mi colita hace ¡flap, flap!,»
        ("snow", f"{_RA} ZUMBI", [_MU, *_pos(**{_RA: (-0.8, -1.4), "ZUMBI": (1.2, -1.2)}), _vc("general", True),
                                  _ac(_RA, "girar"), _ac("ZUMBI", "girar")]),
        # «las muevo, muevo sin parar,»
        ("snow", _TODOS_V, [_MU, *_pos(**_TPOS_V), _vc("general"),
                            *[_ac(w, "girar") for w in ("PIPO", "TOTO", "LULA", "ZUMBI", _RA)]]),
        # «¡ya casi empiezo a volar!»
        ("snow", f"{_RA} PIPO", [_MU, *_pos(**{_RA: (0.0, -1.4), "PIPO": (-1.8, -1.6)}), _vc("general", True),
                                 _vuelo((0.3, -1.0), 0.5), _ac("PIPO", "senalar", hacia=_RA)]),
    ],
    "Verse 2": [
        # «Mis orejitas: ¡flip, flip, flip!,»
        ("snow", f"{_RA} LULA:happy", [_MU, *_pos(**{_RA: (-0.6, -1.4), "LULA": (1.4, -1.0)}), _vc("general", True),
                                       _ac(_RA, "girar"), _ac("LULA", "girar")]),
        # «mi nariz brilla: ¡blip, blip, blip!»
        ("snow", _RA, [_MU, *_pos(**{_RA: "frente"}), _ac(_RA, "mirar_camara"), dict(mode="sparkle", who=_RA)]),
        # «Y mis patitas: ¡tap, tap, tap!,»
        ("snow", f"{_RA} TOTO PIPO", [_MU, *_pos(**{_RA: (0.0, -1.2), "TOTO": (1.8, -1.2), "PIPO": (-1.8, -1.4)}),
                                      _vc("general", True), *[_ac(w, "saltar_alto") for w in (_RA, "TOTO", "PIPO")]]),
        # «con mi colita: ¡flap, flap, flap!»
        ("snow", _TODOS_V, [_MU, *_pos(**_TPOS_V), _vc("general"),
                            *[_ac(w, "girar") for w in ("PIPO", "TOTO", "LULA", "ZUMBI", _RA)]]),
    ],
    "Bridge": [
        # «¿Quién tiene miedo? ¡Yo también!»
        ("snow", f"LULA:happy TOTO {_RA}", [_MU, *_pos(**{"LULA": (-1.8, -0.8), "TOTO": (1.8, -1.0), _RA: (0.0, -1.2)}),
                                           _vc("general", True), *[_ac(w, "temblar") for w in ("LULA", "TOTO", _RA)]]),
        # «¿Y qué hacemos? ¡Respirar bien!»
        ("snow", f"ABU {_RA}", [_MU, *_pos(**{"ABU": (-1.2, -1.2), _RA: (1.0, -1.2)}), _vc("general", True),
                                _ac("ABU", "brazos_arriba"), _ac(_RA, "brazos_arriba")]),
        # «¿Y si me caigo? ¡Me levanto!»
        ("snow", "TOTO PIPO", [_MU, *_pos(TOTO=(0.6, -1.4), PIPO=(-1.4, -1.6)), _vc("general", True),
                               _ac("TOTO", "caer"), _ac("PIPO", "senalar", hacia="TOTO")]),
        # «¿Y si lo logro? ¡Canto y canto!»
        ("snow", _TODOS_V, [_MU, *_pos(**_TPOS_V), _vc("general"),
                            *[_ac(w, "saltar_alto") for w in ("PIPO", "TOTO", "LULA", "ZUMBI", _RA)]]),
    ],
}


# ---- día 24: «¡Hecho con amor!» (canciones/adorno, reggae navideño suave 100 bpm, acumulativa con gestos de
# manualidades: tris tras, chiqui chí, plaf, fiu). Las estrofas son TRABAJOS que se ven (trabajos.py): la tijera
# recorta, el pincel pinta, el pegamento gotea y la brillantina cae. El PRIMER renglón del primer estribillo es el
# primer cuadro del programa = la miniatura: Toto en primer plano con la boca muy abierta y su estrella chueca.
# El estribillo 3 (pedacito al atardecer) y el final (de noche) van en la plaza del pueblo, bailando bajo el árbol.
def _coro_adorno(primero=False):
    X = _e24()
    mu = dict(mode="mundo", tema="cocina_navidad")
    todos = "PIPO TOTO LULA:happy ZUMBI ABU"
    pos = dict(PIPO=(-0.4, -0.4), TOTO=(1.0, 0.2), LULA=(-3.0, 1.0), ZUMBI=(-2.0, 0.2), ABU=(2.6, 1.2))
    return [
        # «¡Hecho con amor, con amor!»
        ("room", "TOTO PIPO LULA:happy", [*_mesa24(("PIPO", "TOTO", "LULA"),
                                                   dict(TOTO="glue24_r", PIPO="up24_y", LULA="up24_l")),
                                          _cd(), _ac("TOTO", "mirar_camara"),
                                          dict(mode="cara", who="TOTO", emo="sorpresa", frm=0, hasta=0),
                                          _ac("PIPO", "brazos_arriba"), _ac("LULA", "girar")]),
        # «¡No es perfecto, es mejor!»
        ("room", "TOTO", [*_mesa24(("TOTO",), dict(TOTO="glue24_r")), _cd(), _ac("TOTO", "saltar_alto"),
                          dict(mode="sparkle", who="TOTO")]),
        # «¡Mi estrella brilla así»
        ("room", todos, [mu, *_pos(**pos), _cam("general"), *[_ac(w, "girar") for w in ("PIPO", "LULA", "ZUMBI")],
                         _ac("TOTO", "brazos_arriba"), _ac("ABU", "brazos_arriba")]),
        # «porque la hice yo, sí!»
        ("room", todos, [mu, *_pos(**pos), _cam("general"),
                         *[_ac(w, "saltar_alto") for w in ("PIPO", "TOTO", "LULA", "ZUMBI", "ABU")]]),
    ]


def _coro_adorno_plaza(noche=False):
    mu = dict(mode="mundo", tema="pueblo_sinestrella")
    todos = "PIPO TOTO LULA:happy ZUMBI ABU"
    pos = dict(PIPO=(-0.4, 0.0), TOTO=(1.2, 0.6), LULA=(-2.0, 0.8), ZUMBI=(2.6, 0.2), ABU=(-3.2, 1.6))
    return [
        # «¡Hecho con amor, con amor!»
        ("snow", "TOTO PIPO", [mu, *_pos(TOTO=(0.6, -0.8), PIPO=(-1.0, -1.0)), dict(_cam("general"), grupo=True),
                               _ac("TOTO", "mirar_camara"), _ac("PIPO", "brazos_arriba")]),
        # «¡No es perfecto, es mejor!»
        ("snow", todos, [mu, *_pos(**pos), _cam("general"), *[_ac(w, "girar") for w in ("PIPO", "TOTO", "LULA")]]),
        # «¡Mi estrella brilla así»
        ("snow", "TOTO LULA:happy ZUMBI", [mu, *_pos(TOTO=(0.4, -0.6), LULA=(-1.4, -0.2), ZUMBI=(2.0, -0.4)),
                                          dict(_cam("general"), grupo=True), dict(mode="sparkle", who="TOTO"),
                                          _ac("ZUMBI", "saltar_alto")]),
        # «porque la hice yo, sí!»
        ("snow", todos, [mu, *_pos(**pos), _cam("general"),
                         *([dict(mode="sparkle", who="PIPO")] if noche else []),
                         *[_ac(w, "saltar_alto") for w in ("PIPO", "TOTO", "LULA", "ZUMBI", "ABU")]]),
    ]


def _verso1_adorno():
    from trabajos import TRABAJO
    X = _e24()
    y = X.EST("PIPO", "sheet24_y", 0)
    r = X.EST("TOTO", "sheet24_r", 0)
    y2 = X.EST("PIPO", "star24_y", 0)
    y3 = X.EST("PIPO", "star24_y", 0)
    return [
        # «Recorto, recorto: ¡tris, tras!,»
        ("room", "PIPO ABU", [*_mesa24(("PIPO", "ABU"), {}), y, _cd(),
                              *TRABAJO("PIPO", "recortar", y, 0, 0, etapas=["sheet24_y", "cut24_y", "star24_y"],
                                       color=(255, 205, 40)), _ac("ABU", "senalar", hacia="PIPO")]),
        # «¡una puntita y otra más!»
        ("room", "TOTO LULA:happy", [*_mesa24(("TOTO", "LULA"), {}), r, _cd(),
                                     *TRABAJO("TOTO", "morder", r, 0, 0, etapas=["sheet24_r", "bite24_r"],
                                              color=(225, 45, 55)), _ac("LULA", "saltar_alto")]),
        # «Pinto, pinto: ¡chiqui, chí!,»
        ("room", "PIPO ZUMBI", [*_mesa24(("PIPO", "ZUMBI"), {}), y2, _cd(),
                                *TRABAJO("PIPO", "pintar", y2, 0, 0, etapas=["star24_y", "star24_y_paint"],
                                         color=(60, 120, 240)), _ac("ZUMBI", "girar")]),
        # «¡un lunar aquí y allí!»
        ("room", "PIPO", [*_mesa24(("PIPO",), dict(PIPO="star24_y_paint")), _cd(),
                          _ac("PIPO", "senalar", hacia="star24_y_paint"), dict(mode="sparkle", who="PIPO")]),
    ]


def _verso2_adorno():
    from trabajos import TRABAJO
    X = _e24()
    a = X.EST("ABU", "star24_abu", 0)
    t = X.EST("TOTO", "paint24_r", 0)
    return [
        # «Pego, pego: ¡plaf, plaf, plaf!,»
        ("room", "ABU TOTO", [*_mesa24(("ABU", "TOTO"), dict(TOTO="paint24_r")), a, _cd(),
                              *TRABAJO("ABU", "pegar", a, 0, 0), _ac("TOTO", "saltar_alto")]),
        # «¡que no se despegue jamás!»
        ("room", "ABU", [*_mesa24(("ABU",), dict(ABU="star24_abu")), _cd(), _ac("ABU", "mirar_camara"),
                         _ac("ABU", "brazos_arriba")]),
        # «Brillantina: ¡fiu, fiu, fiu!,»
        ("room", "TOTO ZUMBI", [*_mesa24(("TOTO", "ZUMBI"), {}), t, _cd(),
                                *TRABAJO("TOTO", "brillantina", t, 0, 0, etapas=["paint24_r", "glue24_r"]),
                                _ac("ZUMBI", "temblar")]),
        # «¡brilla, brilla como tú!»
        ("room", "TOTO", [*_mesa24(("TOTO",), dict(TOTO="glue24_r")), _cd(), _ac("TOTO", "mirar_camara"),
                          dict(mode="sparkle", who="TOTO")]),
    ]


def _verso3_adorno():
    est = dict(ZUMBI="up24_z", PIPO="up24_y", TOTO="glue24_r", LULA="up24_l", ABU="star24_abu")
    quienes = ("ZUMBI", "PIPO", "TOTO", "LULA", "ABU")
    todos = "ZUMBI PIPO TOTO LULA:happy ABU"
    return [
        # «¡Tris, tras! ¡Chiqui, chí!»
        ("room", todos, [*_mesa24(quienes, est), _cd(), _ac("PIPO", "girar"), _ac("ZUMBI", "girar")]),
        # «¡Plaf, plaf! ¡Fiu, fiu, sí!»
        ("room", todos, [*_mesa24(quienes, est), _cd(), _ac("ABU", "brazos_arriba"),
                         _ac("TOTO", "saltar_alto")]),
        # «¿Quién la hizo? ¡La hice yo!»
        ("room", "TOTO PIPO", [*_mesa24(("TOTO", "PIPO"), dict(TOTO="glue24_r", PIPO="up24_y")), _cd(),
                               _ac("PIPO", "senalar", hacia="TOTO"), _ac("TOTO", "mirar_camara")]),
        # «¿Quién la quiere? ¡Yo, yo, yo!»
        ("room", todos, [*_mesa24(quienes, est), _cd(),
                         *[_ac(w, "brazos_arriba") for w in quienes]]),
    ]


def _puente_adorno():
    return [
        # «¿Está chueca? ¡Sí, señor!»
        ("room", "TOTO LULA:happy", [*_mesa24(("TOTO", "LULA"), dict(TOTO="glue24_r")), _cd(),
                                     _ac("LULA", "senalar", hacia="glue24_r"),
                                     dict(mode="cara", who="TOTO", emo="sorpresa", frm=0, hasta=0)]),
        # «¿Y qué importa? ¡Tiene amor!»
        ("room", "TOTO LULA:happy", [*_mesa24(("TOTO", "LULA"), dict(TOTO="glue24_r")), _cd(),
                                     _ac("LULA", "abrazar", hacia="TOTO")]),
        # «¿Es la tuya? ¡Es mía, sí!»
        ("room", "TOTO PIPO", [*_mesa24(("TOTO", "PIPO"), dict(TOTO="glue24_r")), _cd(),
                               _ac("PIPO", "senalar", hacia="TOTO"), _ac("TOTO", "brazos_arriba")]),
        # «¿Y te gusta? ¡Me encanta así!»
        ("room", "TOTO", [*_mesa24(("TOTO",), dict(TOTO="glue24_r")), _cd(), _ac("TOTO", "saltar_alto"),
                          dict(mode="sparkle", who="TOTO")]),
    ]


ESCENAS_ADORNO = {
    "Chorus": _coro_adorno(primero=True),
    "Chorus 2": _coro_adorno(),
    "Chorus 3": _coro_adorno_plaza(),
    "Final Chorus": _coro_adorno_plaza(noche=True),
    "Verse 1": _verso1_adorno(),
    "Verse 2": _verso2_adorno(),
    "Verse 3": _verso3_adorno(),
    "Bridge": _puente_adorno(),
}


# ---- día 25: «¡Jo, jo, jo! ¿Quién llegó?» (canciones/noel, mariachi navideño 120 bpm, eco con gestos para acercarse
# de a poquito: mirar de lejos, saludar, tap tap, plas plas; fuerte y bajito con la risa). De noche en la plaza, con la
# estrella chueca de Toto en la punta del árbol. El primer estribillo = Lula con miedo mirando a Papá Noel; los demás,
# todos bailando con Papá Noel. (El puente salió mal cantado y se sacó del archivo.)
def _mu25(parado=True):
    import eps_25_nuevo as X
    return [dict(mode="mundo", tema="pueblo_sinestrella"), dict(mode="luz", nivel="bajita", frm=0, at="inicio"),
            X.ESTRELLA, *([X.PARADO] if parado else [])]


_N25 = "G:Papá Noel"


def _coro_noel(miedo=False):
    todos = "PIPO TOTO LULA:happy ZUMBI ABU G:Papá_Noel"
    pos = dict(PIPO=(-0.6, -0.2), TOTO=(0.6, 0.2), LULA=(-1.8, 0.6), ZUMBI=(-2.8, 0.2), ABU=(-3.6, 1.2))
    lula = "LULA:sad" if miedo else "LULA:happy"
    return [
        # «¡Jo, jo, jo! ¿Quién llegó?»
        ("snow", f"{lula} G:Papá_Noel", [*_mu25(), *_pos(LULA=(-0.8, -1.0)), dict(mode="pos", who=_N25, at=(2.0, 1.6)),
                                         _cam("general"), _ac("LULA", "mirar_camara"),
                                         _ac("LULA", "temblar") if miedo else _ac("LULA", "girar"),
                                         _ac(_N25, "brazos_arriba")]),
        # «¡Jo, jo, jo! ¡Ya llegó!»
        ("snow", "G:Papá_Noel TOTO PIPO", [*_mu25(), dict(mode="pos", who=_N25, at=(1.3, 0.9)),
                                          *_pos(TOTO=(-0.9, 0.0), PIPO=(-2.5, -0.2)), _cam("general"),
                                          _ac(_N25, "mirar_camara"), _ac("TOTO", "saltar_alto"),
                                          _ac("PIPO", "brazos_arriba")]),
        # «Si algo nuevo me da miedo,»
        ("snow", f"{lula} ABU", [*_mu25(), *_pos(LULA=(-0.6, -0.4), ABU=(-2.0, 0.4)), _cam("general"),
                                 _ac("LULA", "esconderse") if miedo else _ac("LULA", "temblar"),
                                 _ac("ABU", "abrazar", hacia="LULA")]),
        # «de a poquito yo me acerco.»
        ("snow", todos, [*_mu25(), *_pos(**pos), dict(mode="pos", who=_N25, at=(2.2, 1.6)), _cam("general"),
                         *[_ac(w, "saltar_alto") for w in ("PIPO", "TOTO", "ZUMBI", "ABU")],
                         _ac("LULA", "brazos_arriba"), _ac(_N25, "brazos_arriba")]),
    ]


def _verso1_noel():
    return [
        # «Lo miro desde lejitos,»
        ("snow", "LULA:shy G:Papá_Noel", [*_mu25(), *_pos(LULA=(-3.0, 2.6)), dict(mode="pos", who=_N25, at=(2.2, 1.6)),
                                         _cam("general"), _ac("LULA", "esconderse"), _ac("LULA", "senalar", hacia=_N25)]),
        # «con mis ojos redonditos.»
        ("snow", "LULA:shy", [*_mu25(), *_pos(LULA=(-0.4, -0.6)), _cam("general"), _ac("LULA", "mirar_camara")]),
        # «Saludo con la manito:»
        ("snow", "PIPO LULA:calm", [*_mu25(), *_pos(PIPO=(-0.6, -0.4), LULA=(0.8, -0.2)), _cam("general"),
                                    _ac("PIPO", "brazos_arriba"), _ac("LULA", "brazos_arriba")]),
        # «¡hola, hola, despacito!»
        ("snow", "G:Papá_Noel", [*_mu25(), dict(mode="pos", who=_N25, at=(0.6, 0.0)), _cam("general"),
                                 _ac(_N25, "mirar_camara"), _ac(_N25, "brazos_arriba")]),
    ]


def _verso2_noel():
    return [
        # «Doy un paso: ¡tap, tap, tap!»
        ("snow", "LULA:calm G:Papá_Noel", [*_mu25(), *_pos(LULA=(-2.4, 1.2)), dict(mode="pos", who=_N25, at=(1.6, 1.4)),
                                          _cam("general"), dict(mode="walk", who="LULA", to=(-1.4, 1.2), frm=0)]),
        # «Otro paso: ¡tap, tap, tap!»
        ("snow", "TOTO PIPO", [*_mu25(), *_pos(TOTO=(-0.6, 0.0), PIPO=(0.8, -0.2)), _cam("general"),
                               _ac("TOTO", "saltitos"), _ac("PIPO", "saltitos")]),
        # «¿Me das la mano? ¡Plas, plas!»
        ("snow", "LULA:happy G:Papá_Noel", [*_mu25(), *_pos(LULA=(-0.2, 1.0)), dict(mode="pos", who=_N25, at=(1.2, 1.4)),
                                           _cam("general"), _ac("LULA", "aplaudir"), _ac(_N25, "aplaudir")]),
        # «¡Ya no tengo miedo, ya!»
        ("snow", "LULA:happy ZUMBI", [*_mu25(), *_pos(LULA=(-0.2, -0.4), ZUMBI=(1.2, -0.2)), _cam("general"),
                                     _ac("LULA", "saltar_alto"), dict(mode="sparkle", who="LULA"), _ac("ZUMBI", "girar")]),
    ]


def _verso3_noel():
    return [
        # «Tiene barba de algodón»
        ("snow", "G:Papá_Noel LULA:happy", [*_mu25(), dict(mode="pos", who=_N25, at=(0.8, 0.6)),
                                           *_pos(LULA=(-0.6, 0.2)), _cam("general"), _ac("LULA", "senalar", hacia=_N25),
                                           _ac(_N25, "mirar_camara")]),
        # «y una panza de tambor.»
        ("snow", "G:Papá_Noel TOTO", [*_mu25(), dict(mode="pos", who=_N25, at=(0.8, 0.6)), *_pos(TOTO=(-0.6, 0.0)),
                                     _cam("general"), _ac("TOTO", "senalar", hacia=_N25), _ac(_N25, "balancearse")]),
        # «Se ríe fuerte: ¡JO, JO, JO!»
        ("snow", "PIPO TOTO LULA:happy ZUMBI ABU G:Papá_Noel",
         [*_mu25(), *_pos(PIPO=(-0.6, -0.2), TOTO=(0.6, 0.2), LULA=(-1.8, 0.6), ZUMBI=(-2.8, 0.2), ABU=(-3.6, 1.2)),
          dict(mode="pos", who=_N25, at=(2.2, 1.6)), _cam("general"),
          *[_ac(w, "brazos_arriba") for w in ("PIPO", "TOTO", "LULA", "ZUMBI", "ABU", _N25)]]),
        # «Y bajito: jo, jo, jo.»
        ("snow", "G:Papá_Noel LULA:happy", [*_mu25(), dict(mode="pos", who=_N25, at=(0.8, 0.6)),
                                           *_pos(LULA=(-0.6, 0.2)), _cam("general"), _ac(_N25, "agacharse"),
                                           _ac("LULA", "agacharse")]),
    ]


ESCENAS_NOEL = {
    "Chorus": _coro_noel(miedo=True),
    "Chorus 2": _coro_noel(),
    "Chorus 3": _coro_noel(),
    "Final Chorus": _coro_noel(),
    "Verse 1": _verso1_noel(),
    "Verse 2": _verso2_noel(),
    "Verse 3": _verso3_noel(),
}


# ---- día 26: «¡Achís, achís!» (canciones/achis, ska de 120 bpm, acumulativa con gestos: el codo, lavarse las manos,
# soplar la sopa y dormir bajito). El primer cuadro del programa = la miniatura: Papá Noel estornudando en la plaza.
def _coro_achis(plaza=True, sano=False):
    import eps_26_nuevo as X
    base = [dict(mode="mundo", tema="pueblo_sinestrella"), X.ESTRELLA] if plaza else \
        [dict(mode="mundo", tema="cuarto_navidad")]
    f = "snow" if plaza else "room"
    n_, nc = (X.S, X.SC) if sano else (X.N, X.NC)
    P = lambda **k: [*base, *_pos(**k)]  # noqa: E731
    noel = lambda at: dict(mode="pos", who=n_, at=at)  # noqa: E731
    est = [] if sano else X.ACHIS(X.N, 0, codo=False, lado=-1)
    return [
        # «¡Achís, achís, achís!»
        (f, f"{nc} TOTO", [*P(TOTO=(-1.3, -0.7)), noel((0.5, -1.3)), dict(mode="cam", vista="general", frm=0, solo=True), *est, _ac(n_, "mirar_camara"),
                           _ac("TOTO", "saltar_alto")]),
        # «¡Cosquillitas en la nariz!»
        (f, "TOTO ZUMBI LULA:happy", [*P(TOTO=(0.0, -0.2), ZUMBI=(-1.4, 0.2), LULA=(1.7, 0.4)), _cam("general"),
                                      _ac("TOTO", "temblar"), _ac("TOTO", "mirar_camara"), _ac("ZUMBI", "girar"),
                                      _ac("LULA", "balancearse")]),
        # «Con el codo tapo así:»
        (f, "PIPO", [*P(PIPO=(0.0, -0.4)), _cam("general"), _ac("PIPO", "mirar_camara"),
                     dict(sp="codo", em="•", mode="variant", who="PIPO", name="codo", frm=0)]),
        # «¡achís, achís, achís!»
        (f, f"PIPO {nc} TOTO LULA:happy ZUMBI ABU",
         [*P(PIPO=(-0.7, -0.4), TOTO=(-2.1, 0.0), LULA=(2.6, 0.2), ZUMBI=(-3.4, 0.4), ABU=(4.4, 0.6)), noel((0.9, 0.6)),
          _cam("general"), *([] if sano else [X.POSE(n_, "Papá Noel codo", 0)]),
          dict(sp="codo", em="•", mode="variant", who="PIPO", name="codo", frm=0), _ac("PIPO", "saltitos"),
          *[_ac(w, "saltitos") for w in ("TOTO", "LULA", "ZUMBI", "ABU")], _ac(n_, "saltitos")]),
    ]


def _verso1_achis():
    import eps_26_nuevo as X
    from trabajos import TRABAJO
    k = [dict(mode="mundo", tema="cocina_navidad"), _cam("general")]
    j = lambda x: X.G("lavabo26", (x, -1.7), 0.86, 0, solido=False, mostrar=True)  # noqa: E731
    q1, q2 = j(-0.4), j(0.0)
    b = dict(sp="bubble", em="🫧", mode="rise", n=8, frm=0)
    return [
        ("room", "PIPO ABU", [*k, *_pos(PIPO=(-0.4, -0.8), ABU=(1.9, -0.4)),
                              q1, *TRABAJO("PIPO", "frotar", q1, 0, 0, fx="espuma"), _ac("ABU", "aplaudir")]),
        ("room", "PIPO", [*k, *_pos(PIPO=(0.0, -0.9)), q2, *TRABAJO("PIPO", "frotar", q2, 0, 0, fx="espuma"),
                          _ac("PIPO", "mirar_camara"), b]),
        ("room", "TOTO ZUMBI", [*k, *_pos(TOTO=(-0.6, -0.8), ZUMBI=(0.9, -0.6)), b, _ac("TOTO", "saltitos"),
                                _ac("ZUMBI", "girar")]),
        ("room", "PIPO TOTO LULA:happy", [*k, *_pos(PIPO=(0.0, -0.8), TOTO=(-1.6, -0.4), LULA=(1.8, -0.4)), b,
                                          X._vuela("germ26", 0, [(0.45, 0.35), (0.25, 0.2), (-0.1, 0.1)], 1, 0.12),
                                          _ac("PIPO", "brazos_arriba"), _ac("TOTO", "saltar_alto"),
                                          _ac("LULA", "girar")]),
    ]


def _verso2_achis():
    import eps_26_nuevo as X
    k = [dict(mode="mundo", tema="cocina_navidad"), _cam("general")]
    olla = X.G("pot26_sopa", (0.0, -0.5), 1.0, 0, mostrar=True)
    return [
        ("room", "ABU PIPO", [*k, olla, *_pos(ABU=(-1.8, -0.6), PIPO=(1.5, -0.6)), _ac("PIPO", "brazos_arriba"),
                              _ac("ABU", "balancearse")]),
        ("room", "TOTO", [*k, *_pos(TOTO=(0.0, -0.8)), X.ON("soup26", "TOTO", 0, at=(0.42, 0.52), w=0.55), _ac("TOTO", "mirar_camara"),
                          _ac("TOTO", "balancearse")]),
        ("room", "PIPO", [*k, *_pos(PIPO=(0.0, -0.8)), X.ON("soup26", "PIPO", 0, w=0.6), _ac("PIPO", "mirar_camara"),
                          _ac("PIPO", "estirarse")]),
        ("room", "PIPO TOTO ZUMBI LULA:happy", [*k, *_pos(PIPO=(0.6, -0.8), TOTO=(-0.8, -0.6), ZUMBI=(-2.0, -0.4),
                                                         LULA=(2.4, -0.4)), _ac("PIPO", "senalar", hacia="frente"),
                                                _ac("PIPO", "mirar_camara"), _ac("TOTO", "saltitos"),
                                                _ac("ZUMBI", "girar"), _ac("LULA", "saltitos")]),
    ]


def _verso3_achis():
    import eps_26_nuevo as X
    k = [dict(mode="mundo", tema="cuarto_navidad"), dict(mode="luz", nivel="bajita", frm=0, at="inicio"), _cam("der")]
    cama = [dict(mode="pos", who=X.N, at=X.CAMA), X.COBIJA(0)]
    dor = [X.POSE(X.N, "Papá Noel dormido", 0), _ac(X.N, "dormir")]
    return [
        ("room", f"{X.NC} LULA:calm", [*k, *cama, *_pos(LULA=(7.6, -0.7)), _ac("LULA", "alcanzar"),
                                       _ac(X.N, "balancearse")]),
        ("room", f"{X.NC} PIPO", [*k, *cama, *dor, *_pos(PIPO=(5.0, 0.8)), _ac("PIPO", "balancearse")]),
        ("room", "PIPO TOTO LULA:calm", [*k, *_pos(PIPO=(2.0, 0.0), TOTO=(0.6, 0.2), LULA=(3.9, 0.4)),
                                         _ac("PIPO", "mirar_camara"), _ac("PIPO", "balancearse"),
                                         _ac("TOTO", "balancearse"), _ac("LULA", "balancearse")]),
        ("room", f"{X.NC} TOTO", [*k, *cama, *dor, *_pos(TOTO=(4.8, 0.8)), _ac("TOTO", "dormir")]),
    ]


ESCENAS_ACHIS = {
    "Chorus": _coro_achis(), "Chorus 2": _coro_achis(plaza=False), "Chorus 3": _coro_achis(plaza=False),
    "Final Chorus": _coro_achis(sano=True), "Verse 1": _verso1_achis(), "Verse 2": _verso2_achis(),
    "Verse 3": _verso3_achis(), "Outro": [_coro_achis(sano=True)[3]],
}


# ---- día 27: «¡Grrr, grrr! ¿Quién será?» (canciones/grr, chachachá de 118 bpm; al puente se le cortó un compás con
# sílabas raras). El regalo violeta (gift27) nunca se abre: la sorpresa es del final del capítulo.
def _cu27(vista="general", **kw):
    return [dict(mode="mundo", tema="cuarto_navidad"), dict(_cam(vista), fija=True, **kw)]


def _reg27(x=1.7, y=0.8, alto=1.5, saltos=0):
    """saltos: cuántas veces brinca el regalo durante el renglón (solo cuando gruñe)."""
    return dict(sp="gift27", em="•", mode="ground", at=(x, y), alto=alto, frm=0, mostrar=True,
                **(dict(brinca=[(0, saltos)]) if saltos else {}))


_QUIETOS = dict(mode="quietos")  # sin baile: todos congelados en su pose


def _coro_grr(k=0, final=False):
    w = lambda who, to: dict(mode="walk", who=who, to=to, frm=0)  # noqa: E731
    otro, lado = (("TOTO", -1.4), ("ZUMBI", -1.5), ("LULA", -1.5), ("TOTO", -1.4))[k]
    todos = "PIPO TOTO LULA:happy ZUMBI ABU"
    tpos = dict(PIPO=(-0.7, -0.6), TOTO=(-2.2, -0.2), LULA=(3.7, 0.3), ZUMBI=(-3.7, 0.4), ABU=(4.9, 1.0))
    return [
        # «¡Grrr, grrr, grrr! ¿Quién será?»
        ("room", f"PIPO {otro}", [*_cu27(), _reg27(1.8, 0.4, saltos=3), *_pos(PIPO=(0.0, -0.8), **{otro: (lado - 0.2, -0.4)}),
                                  _ac("PIPO", "mirar_camara"), _ac("PIPO", "brazos_arriba"),
                                  _ac(otro, "saltitos")]),
        # «¿Será grande? ¡Ja, ja, ja!»
        ("room", "TOTO LULA:happy", [*_cu27(), _reg27(0.0, 0.6), *_pos(TOTO=(-1.6, -0.6), LULA=(1.7, -0.4)),
                                     _ac("TOTO", "mirar_camara"), _ac("TOTO", "saltar_alto"), _ac("LULA", "girar")]
         if k % 2 == 0 else
         [*_cu27(), _reg27(0.0, 0.6), *_pos(TOTO=(1.8, -0.6), LULA=(-1.6, -0.4)),
          _ac("TOTO", "mirar_camara"), _ac("TOTO", "girar"), _ac("LULA", "saltar_alto")]),
        # «Un pasito, dos y tres:» (caminan de verdad hacia el regalo)
        ("room", "PIPO TOTO ZUMBI", [*_cu27("izq" if k % 2 else "general"),
                                     *([_reg27(-1.0, 1.8), *_pos(PIPO=(-4.2, 1.0), TOTO=(-5.6, 0.6), ZUMBI=(-6.6, 1.6)),
                                        w("PIPO", (-2.6, 1.0)), w("TOTO", (-4.0, 0.6)), w("ZUMBI", (-5.2, 1.6))]
                                       if k % 2 else
                                       [_reg27(2.4, 0.9), *_pos(PIPO=(-0.9, 0.0), TOTO=(-2.4, -0.2), ZUMBI=(-3.6, 0.4)),
                                        w("PIPO", (0.7, 0.0)), w("TOTO", (-0.8, -0.2)), w("ZUMBI", (-2.1, 0.4))])]),
        # «¡grrr! ¡Lo miro otra vez!»
        ("room", todos, [*_cu27(), _reg27(1.5, 1.4, saltos=2), *_pos(**tpos), _ac("PIPO", "senalar", hacia="gift27"),
                         *[_ac(q, a) for q, a in ((("TOTO", "saltar_alto"), ("LULA", "brazos_arriba"),
                                                   ("ZUMBI", "girar"), ("ABU", "saltitos")) if not final else
                                                  (("TOTO", "saltitos"), ("LULA", "saltar_alto"),
                                                   ("ZUMBI", "saltar_alto"), ("ABU", "brazos_arriba")))],
                         *([dict(mode="sparkle", who="PIPO")] if final else [])]),
    ]


def _golpes27(reg):
    from trabajos import TRABAJO
    return TRABAJO("PIPO", "pegar", reg, 0, 0, fx=None, sin_herramienta=True)


def _verso1_grr():
    return [
        # «Suena, suena: ¡tac, tac, tac!» (la oreja cerca de la caja)
        ("room", "PIPO ZUMBI", [*_cu27(), _reg27(0.8, 0.4), *_pos(PIPO=(-0.7, -0.1), ZUMBI=(2.5, -0.2)),
                                _ac("PIPO", "agacharse"), dict(mode="cara", who="PIPO", emo="sorpresa", frm=0, hasta=0),
                                _ac("ZUMBI", "senalar", hacia="gift27")]),
        # «y mis pies hacen ¡clac, clac!»
        ("room", "TOTO ABU", [*_cu27(), *_pos(TOTO=(-0.7, -0.8), ABU=(1.2, -0.5)), _ac("TOTO", "mirar_camara"),
                              _ac("TOTO", "saltitos"), _ac("ABU", "saltitos")]),
        # «Tomo aire: ¡fuuu, fuuu, fuuu!»
        ("room", "PIPO", [*_cu27("der"), *_pos(PIPO=(3.8, 0.8)), _ac("PIPO", "mirar_camara"), _ac("PIPO", "estirarse"),
                          dict(mode="cara", who="PIPO", emo="sorpresa", frm=0, hasta=0),
                          dict(mode="rafaga", who="PIPO", frm=0, lado=1, chico=False)]),
        # «¡Yo me animo! ¿Y también tú?»
        ("room", "PIPO LULA:happy TOTO", [*_cu27(), *_pos(PIPO=(0.0, -0.8), LULA=(1.6, -0.4), TOTO=(-1.6, -0.4)),
                                          _ac("PIPO", "mirar_camara"), _ac("PIPO", "senalar", hacia="frente", palabra=3),
                                          _ac("LULA", "saltar_alto"), _ac("TOTO", "brazos_arriba")]),
    ]


def _verso2_grr():
    w = lambda who, to: dict(mode="walk", who=who, to=to, frm=0)  # noqa: E731
    est = dict(PIPO=(0.0, -0.8), TOTO=(-1.7, -0.4), LULA=(1.7, -0.3))
    return [
        # «¡Shhh, shhh, shhh! De puntitas,»
        ("room", "PIPO TOTO", [*_cu27(), _reg27(2.6, 1.2), *_pos(PIPO=(-0.9, -0.4), TOTO=(-2.5, -0.2)),
                               w("PIPO", (0.8, -0.4)), w("TOTO", (-0.8, -0.2)), _ac("PIPO", "estirarse"),
                               _ac("TOTO", "agacharse")]),
        # «mis patitas calladitas.»
        ("room", "ABU ZUMBI", [*_cu27(), *_pos(ABU=(-0.9, -2.0), ZUMBI=(-2.4, -1.6)), w("ABU", (0.7, -2.0)),
                               w("ZUMBI", (-1.0, -1.6)), _ac("ABU", "agacharse")]),
        # «¡Quietos, quietos! ¡No me ves!»
        ("room", "PIPO TOTO LULA:shy", [*_cu27(), _QUIETOS, *_pos(**est), _ac("PIPO", "mirar_camara"),
                                        _ac("PIPO", "brazos_arriba"),
                                        dict(mode="cara", who="TOTO", emo="sorpresa", frm=0, hasta=0),
                                        _ac("TOTO", "mirar_camara"), _ac("LULA", "esconderse")]),
        # «¡Y ahora salto con los pies!»
        ("room", "PIPO TOTO LULA:happy", [*_cu27(), *_pos(**est), _ac("PIPO", "mirar_camara"),
                                          *[_ac(q, "saltar_alto", palabra=2) for q in ("PIPO", "TOTO", "LULA")]]),
    ]


def _verso3_grr():
    w = lambda who, to: dict(mode="walk", who=who, to=to, frm=0)  # noqa: E731
    r = _reg27(1.0, 0.4)
    return [
        # «Dame, dame tu manito,»
        ("room", "PIPO ABU", [*_cu27(), *_pos(PIPO=(-0.7, -0.6), ABU=(0.9, -0.6)), _ac("PIPO", "senalar", hacia="ABU"),
                              _ac("ABU", "senalar", hacia="PIPO")]),
        # «vamos juntos, despacito.»
        ("room", "PIPO ABU", [*_cu27("der"), _reg27(5.3, -1.3), *_pos(PIPO=(1.6, -0.5), ABU=(0.0, -0.5)),
                              w("PIPO", (3.4, -0.5)), w("ABU", (1.8, -0.5))]),
        # «Toco, toco: ¡toc, toc, toc!»
        ("room", "PIPO TOTO", [*_cu27(), r, *_pos(PIPO=(-0.5, -0.2), TOTO=(-2.2, -0.4)), *_golpes27(r),
                               _ac("TOTO", "saltitos")]),
        # «¡Y mi miedo ya voló!»
        ("room", "PIPO ZUMBI LULA:happy", [*_cu27(), *_pos(PIPO=(0.0, -0.8), ZUMBI=(-1.6, -0.4), LULA=(1.7, -0.4)),
                                           _ac("PIPO", "mirar_camara"), _ac("PIPO", "brazos_arriba"),
                                           _ac("ZUMBI", "girar"), _ac("LULA", "saltar_alto"),
                                           dict(mode="sparkle", who="PIPO")]),
    ]


def _puente_grr():
    coc = [dict(mode="mundo", tema="cocina_navidad"), _cam("general")]
    return [
        # «¿Quién hace grrr? ¡Un león!» (Bombolín hace de león: garras arriba y boca abierta)
        ("room", "PIPO ZUMBI", [*coc, *_pos(PIPO=(0.0, -0.9), ZUMBI=(1.6, -0.5)), _ac("PIPO", "mirar_camara"),
                                _ac("PIPO", "brazos_arriba"), dict(mode="cara", who="PIPO", emo="sorpresa", frm=0, hasta=0),
                                _ac("ZUMBI", "temblar", palabra=3)]),
        # «¿Y quién más? ¡Mi barrigón!» (Toto no tiene brazos: menea la panza y Bombolín se la señala)
        ("room", "TOTO PIPO", [*coc, *_pos(TOTO=(-0.6, -0.5), PIPO=(1.0, -0.4)), _ac("TOTO", "mirar_camara"),
                               _ac("TOTO", "balancearse"), _ac("PIPO", "senalar", hacia="TOTO")]),
        # «¿Tienes miedo? ¡No, no, no!»
        ("room", "LULA:happy PIPO TOTO", [*_cu27(), *_pos(LULA=(0.0, -0.7), PIPO=(1.7, -0.4), TOTO=(-1.7, -0.4)),
                                          _ac("LULA", "mirar_camara"),
                                          *[_ac(q, "balancearse") for q in ("LULA", "PIPO", "TOTO")]]),
        # «¡Lo miro yo!»
        ("room", "PIPO", [*_cu27(), _reg27(1.2, 0.2), *_pos(PIPO=(-0.6, -0.8)), _ac("PIPO", "mirar_camara"),
                          _ac("PIPO", "saltar_alto")]),
    ]


ESCENAS_GRR = {
    "Chorus": _coro_grr(0), "Chorus 2": _coro_grr(1), "Chorus 3": _coro_grr(2), "Final Chorus": _coro_grr(3, True),
    "Verse 1": _verso1_grr(), "Verse 2": _verso2_grr(), "Verse 3": _verso3_grr(), "Bridge": _puente_grr(),
}


# ---- 26/12: «¡Shhh, shhh, shhh!» (canciones/shhh, espías de puntitas, 112 bpm) en el valle de los dinosaurios: el
# estribillo se susurra en puntitas y termina con un rugido; Rosaura duerme de verdad detrás.
_RSD = "G:Rosaura dormida"
_ROS = (4.2, 2.6)


def _va28(vista="general", tema="valle_dinos"):
    return [dict(mode="mundo", tema=tema), _cam(vista)]


def _w28(**kw):
    return [dict(mode="walk", who=w, to=to, frm=0) for w, to in kw.items()]


def _cara28(*quienes):
    return [dict(mode="cara", who=w, emo="sorpresa", frm=0, hasta=0) for w in quienes]


def _coro_shhh(n=0, final=False):
    duo = [("PIPO", "TOTO"), ("ZUMBI", "PIPO"), ("TOTO", "LULA"), ("PIPO", "TOTO")][n]
    par = " ".join(q + (":happy" if q == "LULA" else "") for q in duo)
    p4 = dict(PIPO=(-0.6, -0.4), TOTO=(-2.4, 0.0), LULA=(-4.4, 0.6), ZUMBI=(0.9, -0.6))
    con = " G:Rosaura_dormida"
    r = {_RSD: _ROS}
    return [
        # «¡Shhh, shhh, shhh! ¡No hagas ruido!»
        ("meadow", par + con, [*_va28(), *_pos(**{duo[0]: (-0.4, -0.6), duo[1]: (-2.3, -0.2), **r}), _ac(duo[0], "mirar_camara"),
                               _ac(duo[0], "balancearse"), _ac(duo[1], "balancearse"),
                               *([_ac("PIPO", "senalar", hacia=_RSD, palabra=3)] if duo[0] == "PIPO" else [])]),
        # «¡que el T-Rex está dormido!»
        ("meadow", "ZUMBI LULA:shy" + con if n % 2 == 0 else "TOTO LULA:shy" + con, [
            *_va28(), *_pos(**{("ZUMBI" if n % 2 == 0 else "TOTO"): (0.2, 0.2), "LULA": (-1.9, 0.6), **r}),
            _ac("LULA", "senalar", hacia=_RSD)]),
        # «Tip, tip, tip, con los dos pies…» (todos en puntitas de perfil)
        ("meadow", "PIPO TOTO ZUMBI", [*_va28(), *_pos(PIPO=(-0.6, -0.6), TOTO=(-2.6, -0.4), ZUMBI=(-4.4, 0.0)),
                                       *_w28(PIPO=(1.6, -0.6), TOTO=(-0.4, -0.4), ZUMBI=(-2.0, 0.0))]),
        # «¡y ahora ruge! ¡Uno, dos, tres!»
        ("meadow", "PIPO TOTO LULA:happy ZUMBI", [dict(mode="mundo", tema="valle_dinos"), dict(mode="cam", vista="general", frm=0, fija=True), *_pos(**p4), _ac("PIPO", "mirar_camara"), *_cara28("PIPO", "TOTO"),
                                                  *[_ac(w, "brazos_arriba") for w in ("PIPO", "TOTO")],
                                                  *[_ac(w, "saltar_alto", palabra=3) for w in p4],
                                                  *([dict(mode="sparkle", who="PIPO")] if final else [])]),
    ]


ESCENAS_SHHH = {
    "Chorus": _coro_shhh(0), "Chorus 2": _coro_shhh(1), "Chorus 3": _coro_shhh(2), "Final Chorus": _coro_shhh(3, True),
    "Verse 1": [
        # «Si hago crac con una ramita,»
        ("meadow", "TOTO PIPO", [*_va28(), *_pos(TOTO=(-1.2, -0.5), PIPO=(-3.0, 0.0)), *_w28(TOTO=(0.2, -0.6)),
                                 dict(sp="twig28", em="•", mode="ground", at=(1.2, -0.9), alto=0.26, solido=False, mostrar=True)]),
        # «¡quieto, quieto como piedrita!»
        ("meadow", "TOTO PIPO", [*_va28(), *_pos(TOTO=(0.6, -0.6), PIPO=(-1.4, -0.4)), *_cara28("TOTO", "PIPO"), _ac("TOTO", "mirar_camara"),
                                 dict(sp="twig28_rota", em="•", mode="ground", at=(1.9, -0.9), alto=0.26, solido=False)]),
        # «No me muevo, no me ves,»
        ("meadow", "PIPO", [*_va28("izq"), *_pos(PIPO=(-2.4, 0.2)), _ac("PIPO", "mirar_camara"), *_cara28("PIPO")]),
        # «¡soy de piedra hasta los pies!»
        ("meadow", "TOTO ZUMBI", [*_va28("izq"), *_pos(TOTO=(-3.2, 0.2), ZUMBI=(-1.2, 0.4)), _ac("TOTO", "agacharse"),
                                  _ac("TOTO", "mirar_camara"), _ac("ZUMBI", "senalar", hacia="TOTO")]),
    ],
    "Verse 2": [
        # «Ronca fuerte: ¡ron, ron, ron!»
        ("meadow", "ZUMBI G:Rosaura_dormida", [*_va28(), *_pos(**{"ZUMBI": (0.4, 1.2), _RSD: _ROS}), _ac("ZUMBI", "senalar", hacia=_RSD)]),
        # «¡tiembla todo mi pantalón!»
        ("meadow", "TOTO PIPO", [*_va28(), *_pos(TOTO=(0.2, -0.6), PIPO=(-1.8, -0.3)), _ac("TOTO", "temblar"), _ac("PIPO", "temblar"),
                                 *_cara28("TOTO")]),
        # «Sopla, sopla: ¡fiu, fiu, fiu!»
        ("meadow", "PIPO LULA:happy", [*_va28("izq"), *_pos(PIPO=(-3.0, 0.2), LULA=(-1.0, 0.4)), _ac("PIPO", "estirarse"), *_cara28("PIPO"),
                                       dict(mode="rafaga", who="PIPO", frm=0, lado=1, chico=False)]),
        # «¡casi vuelo y también tú!»
        ("meadow", "LULA:happy ZUMBI PIPO", [*_va28("izq"), *_pos(LULA=(-1.0, 0.4), ZUMBI=(-4.6, 0.6), PIPO=(-2.8, 0.2)), _ac("LULA", "girar"),
                                              _ac("ZUMBI", "girar"), _ac("PIPO", "mirar_camara"), _ac("PIPO", "saltar_alto")]),
    ],
    "Verse 3": [
        # «Voy bajito como un ratón,»
        ("meadow", "PIPO TOTO", [*_va28("izq"), *_pos(PIPO=(-3.0, 0.2), TOTO=(-5.0, 0.2)), *_w28(PIPO=(-1.2, 0.2), TOTO=(-3.4, 0.2))]),
        # «tic, tic, tic, mi corazón.»
        ("meadow", "LULA:shy", [*_va28(), *_pos(LULA=(-0.6, -0.8)), _ac("LULA", "mirar_camara"), _ac("LULA", "balancearse"),
                                dict(mode="sparkle", who="LULA")]),
        # «Voy gigante: ¡pum, pum, pum!»
        ("meadow", "PIPO TOTO", [*_va28(), *_pos(PIPO=(0.0, -0.6), TOTO=(-2.0, -0.2)), _ac("PIPO", "mirar_camara"),
                                     *[_ac(w, "saltitos") for w in ("PIPO", "TOTO")]]),
        # «¡doy un salto y hago bum!»
        ("meadow", "PIPO TOTO ABU ZUMBI", [*_va28(), *_pos(PIPO=(0.0, -0.6), TOTO=(-2.0, -0.2), ABU=(2.4, -0.2), ZUMBI=(-3.8, 0.4)),
                                           *[_ac(w, "saltar_alto") for w in ("PIPO", "TOTO", "ABU", "ZUMBI")]]),
    ],
    "Bridge": [
        # «¿Cómo duerme el T-Rex? ¡Rooon!»
        ("meadow", "TOTO PIPO", [*_va28(), *_pos(TOTO=(0.2, -0.6), PIPO=(-1.8, -0.2)), _ac("TOTO", "dormir"), _ac("PIPO", "mirar_camara")]),
        # «¿Cómo pisa el T-Rex? ¡Pom, pom!»
        ("meadow", "PIPO ZUMBI", [*_va28(), *_pos(PIPO=(-0.4, -0.8), ZUMBI=(1.4, -0.4)), _ac("PIPO", "mirar_camara"), _ac("PIPO", "saltitos")]),
        # «¿Cómo hablas tú? ¡Bajito, así!»
        ("meadow", "ZUMBI LULA:calm", [*_va28(), *_pos(ZUMBI=(0.6, -0.8), LULA=(-1.6, -0.5)), _ac("ZUMBI", "mirar_camara"),
                                       _ac("LULA", "balancearse")]),
        # «¿Cómo ruges? ¡Roar! ¡Así!»
        ("meadow", "PIPO TOTO", [*_va28(), *_pos(PIPO=(0.4, -0.8), TOTO=(-1.6, -0.4)), _ac("PIPO", "mirar_camara"), *_cara28("PIPO", "TOTO"),
                                 _ac("PIPO", "brazos_arriba"), _ac("TOTO", "saltar_alto", palabra=3)]),
    ],
}


# ---- 28/12: «¡Clic, clic, clic! ¡Linterna, luz!» (canciones/linterna, surf rock infantil, 126 bpm, juego de estatuas) en el
# bosque de noche: cada ruido tiene su dueño (sapo, grillo, búho, la panza de Toto, el viento y Nino).
_RAN, _BUH, _NIN = "G:Rana", "G:Búho", "G:Nino"


def _va29(vista="general", fija=False):
    c = dict(mode="cam", vista=vista, frm=0, **(dict(fija=True, abierto=True) if fija else {}))
    return [dict(mode="mundo", tema="noche_bosque"), c]


def _lin(who="PIPO"):
    return dict(sp="flashlight", em="•", mode="on", who=who, at=(0.45, 0.55), w=0.34, frm=0)


def _obj29(sp, at, alto):
    return dict(sp=sp, em="•", mode="ground", at=at, alto=alto, frm=0, mostrar=True)


def _emo29(emo, *ws):
    return [dict(mode="cara", who=w, emo=emo, frm=0, hasta=0) for w in ws]


def _coro_linterna(n=0, final=False):
    a, b = [("PIPO", "TOTO"), ("PIPO", "ZUMBI"), ("PIPO", "TOTO"), ("PIPO", "ZUMBI")][n]  # la linterna, siempre en la mano de Bombolín
    c = "cerca_izq" if n == 1 else "general"
    v = ["general", "izq", "general", "general"][n]
    dx = -3.0 if v == "izq" else 0.0
    p4 = dict(PIPO=(-0.7 + dx, -0.4), TOTO=(-2.6 + dx, 0.0), LULA=(-4.6 + dx, 0.8), ZUMBI=(1.0 + dx, -0.4))
    todos = "PIPO TOTO LULA:happy ZUMBI"
    if final:
        p4[_NIN] = (2.6, 0.0)
        todos += " " + _NIN
    return [
        # «¡Clic, clic, clic! ¡Linterna, luz!»
        ("meadow", f"{a} {b}", [*_va29(c, n == 1), *_pos(**{a: (-0.4 + dx, -0.6), b: (-2.4 + dx, -0.2)}), _lin(a), _ac(a, "mirar_camara"), _ac(a, "balancearse"), _ac(b, "balancearse")]),
        # «¿Quién hace ruido? ¿Eres tú?»
        ("meadow", f"{b} LULA:happy", [*_va29(c, n == 1), *_pos(**{b: (-0.4 + dx, -0.6), "LULA": (-2.8 + dx, 0.2)}), _ac(b, "mirar_camara"), _ac("LULA", "girar"),
                                       *([_ac("PIPO", "senalar", hacia="LULA")] if b == "PIPO" else [_ac(b, "saltitos")])]),
        # «¡Clic, clic, clac! ¡Oscuridad!»: se apaga la luz
        ("meadow", "PIPO TOTO ZUMBI", [*_va29(v), *_pos(PIPO=(-0.6 + dx, -0.5), TOTO=(-2.6 + dx, -0.1), ZUMBI=(1.2 + dx, 0.0)), _lin(), dict(mode="apagon", frm=0, luces=[], caras=0.26, alpha=0.6),
                                       *_emo29("sorpresa", "PIPO", "TOTO"), _ac("ZUMBI", "temblar")]),
        # «¡Quietos todos en su lugar!»: estatuas
        ("meadow", todos, [*_va29(v, True), *_pos(**p4), _lin(), *[_ac(w, "brazos_arriba") for w in ("PIPO", "TOTO")], *_emo29("sorpresa", "TOTO", "PIPO"),
                           *([dict(mode="sparkle", who="PIPO")] if final else [])]),
    ]


ESCENAS_LINTERNA = {
    "Chorus": _coro_linterna(0), "Chorus 2": _coro_linterna(1), "Chorus 3": _coro_linterna(2), "Final Chorus": _coro_linterna(3),
    "Verse 1": [
        # «¡Croa, croa!, en el charquito,» (junto al arroyo)
        ("meadow", "PIPO " + _RAN, [*_va29("der"), *_pos(**{"PIPO": (2.4, -0.4), _RAN: (4.6, 0.6)}), _lin(), _ac("PIPO", "senalar", hacia=_RAN), _ac(_RAN, "saltitos")]),
        # «¡es un sapo chiquitito!»
        ("meadow", _RAN + " TOTO", [*_va29("der"), *_pos(**{_RAN: (3.6, 0.0), "TOTO": (1.6, 0.2)}), _ac(_RAN, "saltar_alto"), _ac("TOTO", "agacharse"), *_emo29("sorpresa", "TOTO")]),
        # «¡Cri, cri, cri!, suena un violín,»
        ("meadow", "ZUMBI", [*_va29("cerca", True), *_pos(ZUMBI=(-1.8, 0.4)), _obj29("grillo29", (0.1, 0.6), 1.0), _ac("ZUMBI", "senalar", hacia="grillo29"), _ac("ZUMBI", "balancearse")]),
        # «¡es un grillo en el jardín!»
        ("meadow", "PIPO LULA:happy", [*_va29("cerca", True), *_pos(PIPO=(-1.6, 0.4), LULA=(2.2, 0.8)), _obj29("grillo29", (0.1, 0.6), 1.0), _ac("PIPO", "aplaudir"), _ac("LULA", "girar")]),
    ],
    "Verse 2": [
        # «¡Uh, uh, uh!, allá en la rama,»
        ("meadow", "PIPO " + _BUH, [*_va29("izq"), *_pos(**{"PIPO": (-3.4, 0.2), _BUH: (-1.2, 0.6)}), _lin(), _ac("PIPO", "senalar", hacia=_BUH), _ac(_BUH, "balancearse")]),
        # «¡es un búho sin pijama!»
        ("meadow", _BUH + " LULA:happy", [*_va29("izq"), *_pos(**{_BUH: (-2.6, 0.0), "LULA": (-4.8, 0.6)}), _ac(_BUH, "girar"), _ac("LULA", "saltitos")]),
        # «¡Grrr, grrr, grrr!, ¡qué gran león!»
        ("meadow", "ZUMBI TOTO", [*_va29("general"), *_pos(ZUMBI=(-2.2, 0.4), TOTO=(0.4, 0.0)), _ac("ZUMBI", "temblar"), *_emo29("miedo", "ZUMBI"), _ac("TOTO", "saltitos")]),
        # «¡Es mi panza, qué glotón!»
        ("meadow", "TOTO", [*_va29("general"), *_pos(TOTO=(-0.2, -0.8)), _ac("TOTO", "mirar_camara"), *_emo29("risa", "TOTO"), dict(sp="cookie", em="•", mode="on", who="TOTO", at=(0.55, 0.62), w=0.3, frm=0)]),
    ],
    "Verse 3": [
        # «¡Fiu, fiu, fiu!, silba el viento,»
        ("meadow", "LULA:calm PIPO", [*_va29("izq"), *_pos(LULA=(-1.4, 0.4), PIPO=(-3.8, 0.0)), dict(mode="rafaga", who="LULA", frm=0, lado=-1, chico=False), _ac("PIPO", "temblar")]),
        # «baila, baila muy contento.»
        ("meadow", "LULA:happy TOTO ZUMBI", [*_va29("izq"), *_pos(LULA=(-1.0, 0.6), TOTO=(-3.0, 0.0), ZUMBI=(-4.8, 0.4)), _ac("LULA", "girar"), _ac("TOTO", "balancearse"), _ac("ZUMBI", "girar")]),
        # «¡Toc, toc, toc!, ¿quién tocará?»
        ("meadow", "ZUMBI", [*_va29("boca"), *_pos(ZUMBI=(-4.8, 0.2)), dict(sp="roca29", em="•", mode="ground", at=(-6.41, 1.75), alto=0.92, frm=0), _ac("ZUMBI", "senalar", hacia="roca29"), *_emo29("sorpresa", "ZUMBI")]),
        # «¡Un amigo llegará!»
        ("meadow", "PIPO TOTO ZUMBI", [*_va29("general"), *_pos(PIPO=(-0.5, -0.6), TOTO=(-2.5, -0.2), ZUMBI=(1.2, -0.2)), _ac("PIPO", "mirar_camara"), _ac("PIPO", "brazos_arriba"), _ac("TOTO", "saltitos")]),
    ],
    "Bridge": [
        # «¿Cómo canta el grillo? ¡Cri, cri, cri!»
        ("meadow", "PIPO", [*_va29("cerca", True), *_pos(PIPO=(-1.4, 0.4)), _obj29("grillo29", (0.3, 0.6), 1.0), _ac("PIPO", "mirar_camara"), _ac("PIPO", "senalar", hacia="grillo29")]),
        # «¿Y el búho? ¡Uh, uh, por aquí!»
        ("meadow", _BUH + " ZUMBI", [*_va29("izq"), *_pos(**{_BUH: (-2.6, 0.0), "ZUMBI": (-4.6, 0.4)}), _ac(_BUH, "saltitos"), _ac("ZUMBI", "girar")]),
        # «¿Y tu panza? ¡Grrr, grrr, grrr!»
        ("meadow", "TOTO LULA:happy", [*_va29("general"), *_pos(TOTO=(0.0, -0.6), LULA=(-2.4, 0.4)), _ac("TOTO", "mirar_camara"), _ac("TOTO", "saltitos"), _ac("LULA", "balancearse")]),
        # «¿Y el ratón? ¡Shhh, shhh, shhh!»
        ("meadow", "PIPO ZUMBI", [*_va29("cerca", True), *_pos(PIPO=(-1.5, 0.4), ZUMBI=(1.8, 0.7)), _obj29("raton29", (0.2, 0.6), 0.95), _ac("PIPO", "agacharse"), _ac("ZUMBI", "mirar_camara")]),
    ],
}
ESCENAS_LINTERNA_FIN = dict(ESCENAS_LINTERNA, **{"Final Chorus": _coro_linterna(3, True)})


# ---- 29/12: «¡Subo, subo, un, dos, tres!» (canciones/tobogan, calypso infantil, 116 bpm, juego de subir y bajar) en la plaza: en cada
# estribillo alguien trepa, mira abajo y se tira de verdad; las estrofas son el subibaja, el columpio, el caracol y el tren.
_LOL = "G:Lolo"


def _va30(vista="general", fija=True):
    return [dict(mode="mundo", tema="plaza"), dict(mode="cam", vista=vista, frm=0, **(dict(fija=True, abierto=True) if fija else {}))]


def _jg(nombre, who, **k):
    from juegos import JUEGO
    return JUEGO(nombre, who, 0, **k)


def _coro_tobogan(who="PIPO", otro="TOTO", tercero="ZUMBI", lolo=False):
    g = [dict(sp="lolo30", em="•", mode="on", who=who, at=(0.0, 0.0), w=0.36, frm=0)] if lolo else []
    al = "LULA:happy"
    return [
        # «¡Subo, subo, un, dos, tres!»
        ("meadow", f"{who} {tercero}", [*_va30("escalera"), *_pos(**{who: (-8.0, 8.0), tercero: (-8.8, 7.4)}), _jg("tobogan", who, trepa=True), *g, _ac(tercero, "saltitos")]),
        # «¡Miro abajo y veo mis pies!»
        ("meadow", who, [*_va30("arriba"), *_pos(**{who: (-8.0, 8.0)}), _jg("tobogan", who, ya=True, queda=True), *g, *_emo29("sorpresa", who)]),
        # «¡Bajo, bajo, fiu, fiu, fiu!»
        ("meadow", f"{who} {otro} {al}", [*_va30("tobogan"), *_pos(**{who: (-8.0, 8.0), otro: (-1.1, 2.5), "LULA": (-7.4, 2.8)}), _jg("tobogan", who, ya=True, para=0), *g, *_emo29("risa", who), _ac(otro, "brazos_arriba")]),
        # «¡Qué cosquillas tienes tú!»
        ("meadow", f"{who} {otro} {tercero} {al}", [*_va30("general", False), *_pos(**{who: (-0.5, -0.5), otro: (-2.6, 0.0), tercero: (1.7, -0.1), "LULA": (3.9, 0.7)}), *g, _ac(who, "mirar_camara"), _ac(who, "saltitos"), _ac(otro, "carcajada"), *_emo29("risa", who, otro)]),
    ]


ESCENAS_TOBOGAN = {
    "Chorus": _coro_tobogan("PIPO", "ZUMBI", "TOTO"), "Chorus 2": _coro_tobogan("ABU", "PIPO", "ZUMBI"), "Chorus 3": _coro_tobogan("PIPO", "TOTO", "ZUMBI"), "Final Chorus": _coro_tobogan("ABU", "TOTO", "PIPO"),
    "Verse 1": [
        # «¡Sube, sube, sube y baja!»
        ("meadow", "TOTO PIPO", [*_va30("subibaja"), *_pos(TOTO=(4.5, 1.7), PIPO=(8.2, 1.7)), _jg("subibaja_izq", "TOTO", ya=True, queda=True), _jg("subibaja_der", "PIPO", ya=True, queda=True)]),
        # «¡Pum, pum, pum!, mi amigo baja.»
        ("meadow", "TOTO PIPO ZUMBI", [*_va30("subibaja"), *_pos(TOTO=(4.5, 1.7), PIPO=(8.2, 1.7), ZUMBI=(6.3, 4.7)), _jg("subibaja_izq", "TOTO", ya=True, queda=True), _jg("subibaja_der", "PIPO", ya=True, queda=True), *_emo29("risa", "TOTO", "PIPO"), _ac("ZUMBI", "saltitos")]),
        # «Toco el cielo con la nariz,»
        ("meadow", "PIPO LULA:happy", [*_va30("general", False), *_pos(PIPO=(-0.6, -0.5), LULA=(2.2, 0.4)), _ac("PIPO", "saltar_alto"), _ac("LULA", "senalar", hacia="cielo")]),
        # «¡toco el suelo y soy feliz!»
        ("meadow", "TOTO ZUMBI", [*_va30("general", False), *_pos(TOTO=(0.4, -0.5), ZUMBI=(-2.2, 0.3)), _ac("TOTO", "agacharse"), _ac("ZUMBI", "girar"), *_emo29("risa", "TOTO")]),
    ],
    "Verse 2": [
        # «El columpio viene y va,»
        ("meadow", "TOTO PIPO", [*_va30("columpio"), *_pos(TOTO=(-0.9, 2.4), PIPO=(2.9, 2.4)), _jg("columpio_izq", "TOTO", ya=True, queda=True), _jg("columpio_der", "PIPO", ya=True, queda=True, fuerza=0.8)]),
        # «¡vuela, vuela, más allá!»
        ("meadow", "TOTO PIPO LULA:happy", [*_va30("columpio"), *_pos(TOTO=(-0.9, 2.4), PIPO=(2.9, 2.4), LULA=(-3.6, 4.8)), _jg("columpio_izq", "TOTO", ya=True, queda=True), _jg("columpio_der", "PIPO", ya=True, queda=True, fuerza=0.8), *_emo29("risa", "TOTO", "PIPO")]),
        # «¡Zum, zum, zum!, como un avión,»
        ("meadow", "ZUMBI LULA:happy", [*_va30("general", False), *_pos(ZUMBI=(-3.0, 0.2), LULA=(2.4, 0.8)), dict(mode="walk", who="ZUMBI", to=(1.0, -0.4), frm=0, alto=0.9, libre=True), _ac("LULA", "girar")]),
        # «¡te hace zum el corazón!»
        ("meadow", "PIPO TOTO", [*_va30("general", False), *_pos(PIPO=(-0.8, -0.6), TOTO=(1.5, -0.3)), _ac("PIPO", "mirar_camara"), _ac("PIPO", "brazos_arriba"), _ac("TOTO", "saltitos"), dict(mode="sparkle", who="PIPO")]),
    ],
    "Verse 3": [
        # «Despacito, caracol,»
        ("meadow", f"{_LOL} LULA:happy", [dict(mode="mundo", tema="plaza"), dict(mode="cam", vista="tobogan", frm=0, fija=True, abierto=True, sigue=_LOL, zoom=1.7), *_pos(**{_LOL: "borde3", "LULA": (-6.8, 1.6)}),
                                          dict(mode="walk", who=_LOL, to="borde4", frm=0, alto=1.55, libre=True), _ac("LULA", "balancearse")]),
        # «voy subiendo hasta el sol.»
        ("meadow", f"{_LOL} PIPO", [*_va30("tobogan"), *_pos(**{_LOL: "borde5", "PIPO": (-0.7, 2.1)}), dict(mode="walk", who=_LOL, to="borde6", frm=0, alto=2.0, libre=True), _ac("PIPO", "senalar", hacia=_LOL)]),
        # «Rapidito, como un tren,»
        ("meadow", "PIPO TOTO ZUMBI", [*_va30("general"), *_pos(PIPO=(-2.0, 0.0), TOTO=(-4.4, 0.0), ZUMBI=(-6.6, 0.2)), *[dict(mode="walk", who=w, to=q, frm=0, correr=True) for w, q in (("PIPO", (4.4, 0.0)), ("TOTO", (2.0, 0.0)), ("ZUMBI", (-0.4, 0.2)))]]),
        # «¡chucu, chucu, ven, ven, ven!»
        ("meadow", "PIPO TOTO ZUMBI ABU", [*_va30("general"), *_pos(PIPO=(-0.4, -0.7), TOTO=(1.8, -0.7), ZUMBI=(3.9, -0.5), ABU=(-3.0, -0.4)), *[dict(mode="walk", who=w, to=q, frm=0, correr=True) for w, q in (("PIPO", (-3.4, -0.9)), ("TOTO", (-1.2, -0.9)), ("ZUMBI", (0.9, -0.7)))], _ac("ABU", "aplaudir")]),
    ],
    "Bridge": [
        # «¿Quién va arriba? ¡El gorrión!»
        ("meadow", "PIPO G:Pájaro", [*_va30("general", False), *_pos(**{"PIPO": (-1.2, -0.4), "G:Pájaro": (1.2, 0.3)}), dict(mode="walk", who="G:Pájaro", to=(1.4, 0.3), frm=0, alto=1.5, libre=True), _ac("PIPO", "senalar", hacia="G:Pájaro")]),
        # «¿Quién va abajo? ¡El ratón!»
        ("meadow", "TOTO", [*_va30("general", False), *_pos(TOTO=(-1.2, -0.3)), _obj29("raton29", (0.8, -0.5), 0.8), _ac("TOTO", "senalar", hacia="raton29"), *_emo29("sorpresa", "TOTO")]),
        # «¿Tienes miedo? ¡Un poquitito!»
        ("meadow", "TOTO", [*_va30("general", False), *_pos(TOTO=(0.2, -0.9)), _ac("TOTO", "mirar_camara"), _ac("TOTO", "temblar"), *_emo29("miedo", "TOTO")]),
        # «¡Dame un dedo chiquitito!»
        ("meadow", "PIPO TOTO", [*_va30("general", False), *_pos(PIPO=(-1.4, -0.6), TOTO=(0.9, -0.5)), _ac("PIPO", "abrazar", hacia="TOTO"), *_emo29("risa", "TOTO")]),
    ],
}
_TARDE30 = dict(mode="luz", nivel="atardecer", frm=0, at="escena")     # los pedacitos que caen después de que baja el sol
_de_tarde = lambda esc: {k: [(a, b, [*c, _TARDE30]) for a, b, c in v] for k, v in esc.items()}  # noqa: E731
ESCENAS_TOBOGAN_TARDE = _de_tarde(ESCENAS_TOBOGAN)
ESCENAS_TOBOGAN_FIN = _de_tarde(dict(ESCENAS_TOBOGAN, **{"Final Chorus": _coro_tobogan("TOTO", "PIPO", "ZUMBI", True)}))


# ---- 24/12: «¡Navidad, Navidad!» (canciones/navidad, marcha navideña 120 bpm, acumulativa de instrumentos) en la
# plaza del pueblo: Lula toca la campana, Toto el tambor y Bombolín la trompeta; al final, Papá Noel y la banda entera.
_NN = "G:Papá Noel"


def _banda(campana=False, tambor=False, trompeta=False):
    out = []
    if campana:
        out.append(dict(sp="bell25", em="•", mode="on", who="LULA", at=(0.45, 0.6), w=0.34))
    if tambor:
        out.append(dict(sp="drum27", em="•", mode="on", who="TOTO", at=(0.5, 0.8), w=0.5))
    if trompeta:
        out.append(dict(sp="trumpet27", em="•", mode="on", who="PIPO", at=(0.5, 0.6), w=0.95))
    return out


def _coro_navidad(n=0, final=False):
    todos = "PIPO TOTO LULA:happy ZUMBI ABU"
    pos = dict(PIPO=(-0.7, -0.8), TOTO=(1.0, -0.6), LULA=(-2.6, 0.0), ZUMBI=(2.8, -0.2), ABU=(4.2, 0.4))
    b = _banda(n >= 1, n >= 2, n >= 3)
    if final:
        todos += " G:Papá_Noel"
        pos = dict(PIPO=(-1.6, -0.8), TOTO=(1.9, -0.6), LULA=(-3.2, 0.2), ZUMBI=(3.6, -0.2), ABU=(4.8, 0.6))
        pos[_NN] = (0.2, 0.4)
    duo = ("G:Papá_Noel PIPO", {_NN: (0.9, 0.2), "PIPO": (-0.9, -0.6)}) if final or not n else \
        ("TOTO ZUMBI", dict(TOTO=(0.8, -0.8), ZUMBI=(-0.9, -0.8)))
    return [
        # «¡Navidad, Navidad,»
        ("snow", todos, [_MUP, *_pos(**pos), _vc("general"), *b,
                         *[_ac(w, "saltar_alto") for w in pos]]),
        # «hoy es la Navidad!»
        ("snow", duo[0], [_MUP, *_pos(**duo[1]), _vc("general", True), *[_ac(w, "brazos_arriba") for w in duo[1]],
                          *[x for x in b if x["who"] in duo[1]]]),
        # «Con campanas este día»
        ("snow", "LULA:happy ABU", [_MUP, *_pos(LULA=(-0.8, -0.8), ABU=(1.0, -0.6)), _vc("general", True), *_banda(True),
                                    _ac("LULA", "girar"), _ac("ABU", "senalar", hacia="LULA")]),
        # «¡vamos a festejar!»
        ("snow", todos, [_MUP, *_pos(**pos), _vc("general"), *b, dict(mode="sparkle", who="PIPO"),
                         *([dict(mode="sparkle", who=_NN)] if final else []),
                         *[_ac(w, "brazos_arriba") for w in pos]]),
    ]


ESCENAS_NAVIDAD = {
    "Chorus": _coro_navidad(0), "Chorus 2": _coro_navidad(1), "Chorus 3": _coro_navidad(2),
    "Final Chorus": _coro_navidad(3, final=True),
    "Verse 1": [
        # «La campana va a sonar:»
        ("snow", "LULA:happy PIPO", [_MUP, *_pos(LULA=(0.8, -0.8), PIPO=(-1.0, -0.8)), _vc("general", True), *_banda(True),
                                     _ac("PIPO", "senalar", hacia="LULA")]),
        # «¡tilín, tilín, tilán!»
        ("snow", "LULA:happy", [_MUP, *_pos(LULA=(0.2, -1.0)), _vc("general", True), *_banda(True), _ac("LULA", "balancearse"),
                          _ac("LULA", "mirar_camara")]),
        # «Mueve la mano de aquí a allá:»
        ("snow", "PIPO ZUMBI", [_MUP, *_pos(PIPO=(-0.7, -1.0), ZUMBI=(1.1, -0.8)), _vc("general", True),
                                _ac("PIPO", "mirar_camara"), _ac("PIPO", "aplaudir"), _ac("ZUMBI", "balancearse")]),
        # «¡tilín, tilín, tilán!»
        ("snow", "PIPO TOTO LULA:happy ZUMBI", [
            _MUP, *_pos(PIPO=(-0.7, -0.8), TOTO=(1.0, -0.6), LULA=(-2.6, 0.0), ZUMBI=(2.8, -0.2)), _vc("general"),
            *_banda(True), *[_ac(w, "balancearse") for w in ("PIPO", "TOTO", "LULA", "ZUMBI")]]),
    ],
    "Verse 2": [
        # «El tambor ya llegó:»
        ("snow", "TOTO PIPO", [_MUP, *_pos(TOTO=(0.8, -0.8), PIPO=(-1.1, -0.8)), _vc("general", True), *_banda(tambor=True),
                               _ac("PIPO", "senalar", hacia="TOTO")]),
        # «¡pom, pom, pom, pom!»
        ("snow", "TOTO", [_MUP, *_pos(TOTO=(0.2, -1.0)), _vc("general", True), *_banda(tambor=True), _ac("TOTO", "saltitos"),
                          _ac("TOTO", "mirar_camara")]),
        # «La campana lo siguió:»
        ("snow", "LULA:happy TOTO", [_MUP, *_pos(LULA=(-1.0, -0.6), TOTO=(1.0, -0.8)), _vc("general", True),
                                     *_banda(True, True), _ac("LULA", "girar")]),
        # «¡tilín, tilín, pom, pom!»
        ("snow", "LULA:happy TOTO ABU", [_MUP, *_pos(LULA=(-1.8, -0.4), TOTO=(0.2, -0.8), ABU=(2.4, -0.2)), _vc("general"),
                                         *_banda(True, True), _ac("LULA", "balancearse"), _ac("ABU", "saltitos")]),
    ],
    "Verse 3": [
        # «La trompeta va a cantar:»
        ("snow", "PIPO ZUMBI", [_MUP, *_pos(PIPO=(-0.7, -0.8), ZUMBI=(1.3, -0.6)), _vc("general", True),
                                *_banda(trompeta=True), _ac("ZUMBI", "senalar", hacia="PIPO")]),
        # «¡tu-tú, tu-tú, tu-tú!»
        ("snow", "PIPO", [_MUP, *_pos(PIPO=(0.2, -1.0)), _vc("general", True), *_banda(trompeta=True), _ac("PIPO", "saltitos"),
                          _ac("PIPO", "mirar_camara")]),
        # «Todos juntos a la par:»
        ("snow", "PIPO TOTO LULA:happy", [_MUP, *_pos(PIPO=(0.0, -1.0), TOTO=(1.9, -0.6), LULA=(-1.9, -0.4)),
                                          _vc("general", True), *_banda(True, True, True),
                                          *[_ac(w, "balancearse") for w in ("PIPO", "TOTO", "LULA")]]),
        # «¡tilín, pom, pom, tu-tú!»
        ("snow", "PIPO TOTO LULA:happy ZUMBI ABU", [
            _MUP, *_pos(PIPO=(-0.7, -0.8), TOTO=(1.0, -0.6), LULA=(-2.6, 0.0), ZUMBI=(2.8, -0.2), ABU=(4.2, 0.4)),
            _vc("general"), *_banda(True, True, True), *[_ac(w, "saltitos") for w in ("PIPO", "TOTO", "LULA", "ABU")]]),
    ],
}


# ---- 31/12: «¡Diez, nueve, ocho…!» (canciones/anonuevo, disco infantil 120 bpm) en la playa de noche. Los números de la
# cuenta y todo lo que se canta lo escriben o dibujan los fuegos artificiales (pirotecnia.py).
_YO, _YY = "G:Añito orejeras", "G:Añito"


def _fu(tipo, x=0.0, z=12.0, r=5.0, at=0.0, **k):
    return dict(mode="fuegos", tipo=tipo, frm=0, x=x, z=z, r=r, at=at, **k)


def _num(txt, at, x=0.0, r=3.0, z=11.5, vida=0.75, col="dorado"):
    """un número escrito en el cielo, justo cuando se canta"""
    return _fu("letras", x, z, r, at, texto=txt, vida=vida, sube=0.1, vol=0.0, col=col)


def _va31(vista="fiesta", fija=True):
    return [dict(mode="mundo", tema="noche_playa"), dict(mode="cam", vista=vista, frm=0, **(dict(fija=True, abierto=True) if fija else {}))]


_T31 = {"PIPO": (-1.5, -0.4), "TOTO": (2.2, -0.3), "ABU": (4.5, 0.1), "LULA": (-3.8, 0.5), "ZUMBI": (-5.6, 0.6), _YO: (0.4, -0.7)}
_TODOS31 = f"PIPO TOTO ABU LULA:happy ZUMBI {_YO}"


def _coro_31(n=0, final=False):
    a, b, c = (("PIPO", "TOTO", "LULA"), ("ZUMBI", "ABU", "PIPO"), ("TOTO", _YO, "ABU"), ("LULA", "PIPO", "TOTO"))[n]
    sal = ("PIPO", "TOTO", "LULA", "ZUMBI", _YO)
    todo = [_fu("peonia", -6, 12, 5.4, 1.1, col="rojo", col2="dorado", sube=0.7), _fu("peonia", 6, 12.5, 5.4, 1.37, col="celeste", col2="blanco", sube=0.7), _fu("peonia", 0, 14, 6.4, 1.62, col="verde", col2="dorado", sube=0.7)]
    lleno = [_fu("sauce", -7, 13.5, 6.5, 0.3, sube=0.8), _fu("sauce", 7, 13.5, 6.5, 0.6, sube=0.8)] if final else [_fu(("crisantemo", "palmera", "anillo", "sauce")[n], -7.5, 11.5, 4.6, 0.4, col=("dorado", "verde", "violeta", "dorado")[n]), _fu(("cruz", "corazon", "estrella", "sauce")[n], 7.5, 11.5, 4.6, 1.0, col=("celeste", "rosa", "dorado", "dorado")[n])]
    return [
        # «¡Diez, nueve, ocho, siete, seis!»
        ("beach", _TODOS31, [*_va31(), *_pos(**_T31), *[_ac(w, "palmas", bpm=120) for w in ("PIPO", "TOTO", _YO)], _ac("ABU", "meneo", bpm=120)]),
        # «¡Cinco, cuatro, todos lo ven!»
        ("beach", f"{a} {b} {c}".replace("LULA", "LULA:happy"), [*_va31(), *_pos(**{a: (-2.2, -0.4), b: (0.3, -0.6), c: (2.7, -0.2)}), _ac(a, "senalar", hacia="cielo"), _ac(b, "mirar_camara"), _ac(c, "saltitos"), *_emo29("sorpresa", c)]),
        # «¡Tres, dos, uno! ¡Pum, pum, pum!»
        ("beach", _TODOS31, [*_va31(), *_pos(**_T31), *todo, *[_ac(w, "saltar_alto") for w in sal]]),
        # «¡Año Nuevo, ya llegaste tú!»
        ("beach", _TODOS31, [*_va31(), *_pos(**_T31), _fu("letras", 0, 11.6, 6.2, 0.35, texto="2027", vida=3.4, sube=0.5, vol=0.0), *lleno, *[_ac(w, "brazos_arriba") for w in ("PIPO", "TOTO", "LULA", "ABU")], _ac(_YO, "girar"), *_emo29("risa", "PIPO", "TOTO", _YO), dict(mode="sparkle", who=_YO)]),
    ]


ESCENAS_ANONUEVO = {
    "Chorus": _coro_31(0), "Chorus 2": _coro_31(1), "Chorus 3": _coro_31(2), "Final Chorus": _coro_31(3, True),
    "Verse 1": [
        # «Una luz sube: ¡fiu, fiu, fiu!,»
        ("beach", "PIPO ZUMBI", [*_va31(), *_pos(PIPO=(-1.6, -0.5), ZUMBI=(1.6, 0.2)), dict(mode="walk", who="ZUMBI", to=(1.8, 0.2), frm=0, alto=2.0, libre=True), _ac("PIPO", "senalar", hacia="cielo"), _fu("peonia", 0.5, 12, 4.6, 1.45, col="blanco", sube=1.3)]),
        # «¡pinta de rojo el cielo azul!»
        ("beach", f"TOTO LULA:happy {_YO}", [*_va31(), *_pos(**{"TOTO": (2.2, -0.3), "LULA": (-2.6, 0.5), _YO: (0.0, -0.6)}), *_emo29("sorpresa", "TOTO", _YO), _fu("peonia", -4, 12.5, 6.0, 0.4, col="rojo", sube=0.4), _fu("peonia", 4.5, 12, 6.0, 0.75, col="rojo", sube=0.5), _fu("peonia", 0, 14.5, 6.0, 1.1, col="rojo", sube=0.6)]),
        # «Otra luz sube, mira qué bien,»
        ("beach", "ABU PIPO", [*_va31(), *_pos(ABU=(1.3, -0.3), PIPO=(-1.4, -0.5)), _ac("PIPO", "senalar", hacia="cielo"), _ac("ABU", "mirar_camara"), _fu("estrella", 0, 12.5, 5.8, 1.1, col="dorado", sube=1.0)]),
        # «¡llueven estrellas, cuento cien!»
        ("beach", f"LULA:happy ZUMBI TOTO {_YO}", [*_va31(), *_pos(**{"LULA": (-3.4, 0.4), "ZUMBI": (3.6, 0.3), "TOTO": (1.4, -0.4), _YO: (-0.8, -0.6)}), *_emo29("risa", "TOTO", _YO), _ac("LULA", "girar"), _fu("sauce", -4.5, 13.5, 6.6, 0.2, sube=0.4), _fu("sauce", 4.5, 13.5, 6.6, 0.5, sube=0.6), _num("100", 1.35, r=4.4, vida=1.7)]),
    ],
    "Verse 2": [
        # «Chau, año viejo, chau, chau, chau,»
        ("beach", "PIPO ABU", [*_va31("general", False), *_pos(PIPO=(-1.3, -0.5), ABU=(1.2, -0.3)), _ac("PIPO", "ola"), _ac("ABU", "balancearse"), _fu("letras", -5.5, 10.5, 3.6, 0.3, texto="2026", vida=1.9, sube=0.2, vol=0.0, col="celeste")]),
        # «gracias por todo, ¡miau, miau, miau!»
        ("beach", "TOTO ZUMBI", [*_va31("general", False), *_pos(TOTO=(-0.8, -0.5), ZUMBI=(1.5, 0.0)), _ac("TOTO", "saltitos"), _ac("ZUMBI", "girar"), *_emo29("risa", "TOTO")]),
        # «Hola, año nuevo, ven a jugar,»
        ("beach", f"PIPO LULA:happy {_YO}", [*_va31("general", False), *_pos(**{"PIPO": (-1.6, -0.5), "LULA": (2.6, 0.4), _YO: (3.4, -0.6)}), dict(mode="walk", who=_YO, to=(0.5, -0.6), frm=0, correr=True), _ac("PIPO", "brazos_arriba")]),
        # «¡dame un abrazo para empezar!»
        ("beach", f"PIPO TOTO {_YO}", [*_va31("general", False), *_pos(**{"PIPO": (-1.3, -0.5), "TOTO": (2.0, -0.4), _YO: (0.3, -0.6)}), _ac("PIPO", "abrazar", hacia=_YO), _ac("TOTO", "abrazar", hacia=_YO), dict(mode="heart", who=_YO, frm=0), _fu("corazon", 5.5, 11, 4.4, 1.0, col="rosa")]),
    ],
    "Verse 3": [
        # «Salto bajito: ¡pim, pim, pim!,»
        ("beach", f"PIPO {_YO}", [*_va31("general", False), *_pos(**{"PIPO": (-1.3, -0.5), _YO: (0.9, -0.6)}), _ac("PIPO", "saltitos"), _ac(_YO, "saltitos"), _fu("flor", -4.5, 9, 1.9, 0.9, col="rosa", vol=0.15, sube=0.4), _fu("flor", 0, 9, 1.9, 1.15, col="dorado", vol=0.15, sube=0.4), _fu("flor", 4.5, 9, 1.9, 1.4, col="celeste", vol=0.15, sube=0.4)]),
        # «soy un cohete chiquitín.»
        ("beach", "ZUMBI TOTO", [*_va31(), *_pos(ZUMBI=(-1.2, 0.2), TOTO=(1.4, -0.4)), dict(mode="walk", who="ZUMBI", to=(-0.6, 0.2), frm=0, alto=2.3, libre=True), _ac("TOTO", "brazos_arriba"), dict(mode="sparkle", who="ZUMBI")]),
        # «Salto muy alto: ¡pam, pam, pam!,»
        ("beach", "TOTO PIPO LULA:happy", [*_va31(), *_pos(TOTO=(1.8, -0.4), PIPO=(-0.4, -0.5), LULA=(-3.0, 0.4)), *[_ac(w, "saltar_alto") for w in ("TOTO", "PIPO", "LULA")], _fu("peonia", -6, 13, 5.8, 1.0, col="violeta", col2="dorado", sube=0.6), _fu("peonia", 6, 13, 5.8, 1.25, col="naranja", col2="blanco", sube=0.6), _fu("peonia", 0, 14, 6.4, 1.5, col="azul", col2="blanco", sube=0.6)]),
        # «¡soy una estrella, mira, mamá!»
        ("beach", f"G:Rorro G:Rosaura {_YO}", [*_va31("general"), *_pos(**{"G:Rorro": (-1.2, -0.4), "G:Rosaura": (2.6, 6.6), _YO: (0.9, -0.6)}), _ac("G:Rorro", "saltar_alto"), _ac("G:Rosaura", "saltitos"), _fu("estrella", -4.5, 12, 5.4, 0.5, col="dorado", sube=0.6)]),
    ],
}


def _pedacito31(tema, vista, lineas):
    return [(tema, cast, [dict(mode="mundo", tema=tema), dict(mode="cam", vista=vista, frm=0, fija=True, abierto=True), *_pos(**pos), *mas]) for cast, pos, mas in lineas]


# antes de medianoche no hay fuegos ni playa: cada pedacito pasa donde está la historia
ESCENAS_ANONUEVO_CASA = dict(ESCENAS_ANONUEVO, Chorus=_pedacito31("casaabu_luna", "general", [
    ("PIPO TOTO ZUMBI", dict(PIPO=(-1.6, 0.0), TOTO=(1.0, 0.0), ZUMBI=(3.4, 0.6)), [_ac("PIPO", "palmas", bpm=120), _ac("TOTO", "paso", bpm=120), _ac("ZUMBI", "saltitos")]),
    ("PIPO ABU LULA:happy", dict(PIPO=(-2.6, 0.0), ABU=(0.6, 0.0), LULA=(3.6, 0.8)), [_ac("PIPO", "mirar_camara"), _ac("ABU", "meneo", bpm=120), _ac("LULA", "balancearse")]),
    ("PIPO TOTO LULA:happy ZUMBI ABU", dict(PIPO=(-0.8, -0.2), TOTO=(1.6, 0.0), LULA=(-3.4, 0.8), ZUMBI=(-5.2, 0.8), ABU=(4.6, 0.4)), [_ac(w, "saltar_alto") for w in ("PIPO", "TOTO", "LULA", "ZUMBI")]),
    (f"TOTO PIPO {_YY}", {"TOTO": (-3.6, 0.0), "PIPO": (-1.4, 0.0), _YY: (1.4, 0.0)}, [dict(mode="walk", who=_YY, to=(5.4, 0.0), frm=0, correr=True), *_emo29("risa", _YY), dict(mode="walk", who="TOTO", to=(-0.4, -0.2), frm=0, correr=True), dict(mode="walk", who="PIPO", to=(1.8, 0.2), frm=0, correr=True)]),
]))
ESCENAS_ANONUEVO_BOSQUE = dict(ESCENAS_ANONUEVO, **{"Verse 3": _pedacito31("noche_bosque", "general", [
    ("PIPO TOTO", dict(PIPO=(-1.2, -0.3), TOTO=(1.2, -0.2)), [_ac("PIPO", "saltitos"), _ac("TOTO", "saltitos")]),
    ("PIPO TOTO ZUMBI LULA:happy", dict(PIPO=(-1.2, -0.3), TOTO=(1.2, -0.2), ZUMBI=(-3.4, 0.3), LULA=(3.8, 0.6)), [_ac("PIPO", "saltar_alto"), _ac("TOTO", "saltar_alto"), dict(mode="walk", who="ZUMBI", to=(-3.0, 0.3), frm=0, alto=2.0, libre=True), _ac("LULA", "balancearse"), dict(mode="sparkle", who="ZUMBI")]),
    ("TOTO PIPO LULA:happy", dict(TOTO=(1.8, -0.2), PIPO=(-0.4, -0.3), LULA=(-3.0, 0.5)), [_ac(w, "saltar_alto") for w in ("TOTO", "PIPO", "LULA")]),
    ("PIPO TOTO ZUMBI LULA:happy", dict(PIPO=(-1.4, -0.3), TOTO=(1.0, -0.2), ZUMBI=(3.0, 0.4), LULA=(-3.6, 0.6)), [_ac("TOTO", "girar"), _ac("PIPO", "mirar_camara"), dict(mode="sparkle", who="TOTO")]),
])})
ESCENAS_ANONUEVO_VALLE = dict(ESCENAS_ANONUEVO, **{"Verse 2": _pedacito31("valle_noche", "general", [
    ("PIPO LULA:happy", dict(PIPO=(-1.4, -0.3), LULA=(1.8, 0.6)), [_ac("PIPO", "ola"), _ac("LULA", "balancearse")]),
    ("TOTO ZUMBI", dict(TOTO=(-0.8, -0.3), ZUMBI=(1.6, 0.2)), [_ac("TOTO", "saltitos"), _ac("ZUMBI", "girar"), *_emo29("risa", "TOTO")]),
    (f"PIPO TOTO G:Rosaura", {"PIPO": (-1.6, -0.3), "TOTO": (0.8, -0.2), "G:Rosaura": (4.2, 2.6)}, [_ac("PIPO", "brazos_arriba"), _ac("TOTO", "saltitos"), _ac("G:Rosaura", "saltitos")]),
    ("PIPO TOTO LULA:happy", dict(PIPO=(-0.9, -0.3), TOTO=(1.2, -0.3), LULA=(-3.2, 0.6)), [_ac("PIPO", "abrazar", hacia="TOTO"), dict(mode="heart", who="PIPO", frm=0)]),
])})


# ---- 31/12: «¡Tic, tac!» (canciones/tictac, mambo infantil 120 bpm): bailan en la nieve para que Añito entre en calor. El
# puente salió confuso y se cortó (cancion_original.mp3).
def _va31n(vista="general", fija=True):
    return [dict(mode="mundo", tema="noche_nieve"), dict(mode="cam", vista=vista, frm=0, **(dict(fija=True, abierto=True) if fija else {}))]


def _coro_tt(n=0, final=False):
    a, b = (("PIPO", "TOTO"), ("TOTO", "ZUMBI"), ("PIPO", "ZUMBI"), ("PIPO", "TOTO"))[n]
    pos = {"PIPO": (-1.5, -0.4), "TOTO": (2.2, -0.2), "LULA": (-3.8, 0.7), "ZUMBI": (4.2, 0.6), _YY: (0.4, -0.6)}
    todos = f"PIPO TOTO LULA:happy ZUMBI {_YY}"
    if final:
        pos["G:Copito"] = (-0.6, 1.4)
        todos += " G:Copito"
    paso = ("paso", "meneo", "paso", "palmas")[n]
    return [
        # «¡Tic, tac, tic, tac, ¡guau!»
        ("snow", todos, [*_va31n(), *_pos(**pos), *[_ac(w, paso, bpm=120) for w in ("PIPO", "TOTO", _YY)], _ac("LULA", "balancearse"), _ac("ZUMBI", "balancearse"), *_emo29("sorpresa", _YY)]),
        # «¡Muevo, muevo los pies!»
        ("snow", f"{a} {b} {_YY}", [*_va31n("general", False), *_pos(**{a: (-1.7, -0.4), b: (2.1, -0.3), _YY: (0.2, -0.6)}), *[_ac(w, "saltitos") for w in (a, b, _YY)], *_emo29("risa", a, _YY)]),
        # «¡Tic, tac, tic, tac, din, don, dan!»
        ("snow", f"G:Copito LULA:happy {_YY}", [*_va31n("general", False), *_pos(**{"G:Copito": (-1.8, 0.0), "LULA": (2.6, 0.5), _YY: (0.4, -0.5)}), _ac("G:Copito", "balancearse"), _ac("LULA", "balancearse"), _ac(_YY, "saltar_alto")]),
        # «¡La campanita viene y va!»
        ("snow", todos, [*_va31n(), *_pos(**pos), *[_ac(w, "ola", bpm=120, desfase=k) for k, w in enumerate(("LULA", "PIPO", _YY, "TOTO", "ZUMBI"))], dict(mode="sparkle", who=_YY)]),
    ]


ESCENAS_TICTAC = {
    "Chorus": _coro_tt(0), "Chorus 2": _coro_tt(1), "Chorus 3": _coro_tt(2), "Final Chorus": _coro_tt(3, True),
    "Verse 1": [
        # «A la una, un saltito: ¡hop!»
        ("snow", f"PIPO {_YY}", [*_va31n("general", False), *_pos(**{"PIPO": (-1.2, -0.4), _YY: (1.0, -0.5)}), _ac("PIPO", "saltar_alto", palabra=5), _ac(_YY, "saltar_alto", palabra=5)]),
        # «A las dos, me agacho: ¡plop!»
        ("snow", "TOTO ZUMBI", [*_va31n("general", False), *_pos(TOTO=(-0.8, -0.4), ZUMBI=(1.6, 0.2)), _ac("TOTO", "bajito", bpm=120), _ac("ZUMBI", "bajito", bpm=120)]),
        # «A las tres, doy vueltas: ¡fiu!»
        ("snow", "LULA:happy PIPO", [*_va31n("izq"), *_pos(LULA=(-3.2, 0.4), PIPO=(-0.9, -0.2)), _ac("LULA", "girar"), _ac("PIPO", "girar")]),
        # «¡A las cuatro bailas tú!»
        ("snow", f"TOTO {_YY} PIPO", [*_va31n("general", False), *_pos(**{"TOTO": (2.3, -0.2), _YY: (0.3, -0.5), "PIPO": (-1.6, -0.4)}), _ac("PIPO", "mirar_camara"), _ac("TOTO", "paso", bpm=120), _ac(_YY, "paso", bpm=120)]),
    ],
    "Verse 2": [
        # «Es la hora de comer:»
        ("snow", "TOTO G:Copito", [*_va31n("general", False), *_pos(**{"TOTO": (-0.9, -0.4), "G:Copito": (1.6, 0.0)}), dict(sp="cookie", em="•", mode="on", who="TOTO", at=(0.5, 0.42), w=0.36, frm=0), *_emo29("sorpresa", "TOTO"), _ac("G:Copito", "saltitos")]),
        # «¡ñam, ñam, ñam!, ¡qué rico es!»
        ("snow", f"TOTO PIPO {_YY}", [*_va31n("general", False), *_pos(**{"TOTO": (0.4, -0.5), "PIPO": (-1.9, -0.3), _YY: (2.6, -0.4)}), _ac("TOTO", "saltitos"), *_emo29("risa", "TOTO", _YY), _ac("PIPO", "palmas", bpm=120)]),
        # «Es la hora de dormir:»
        ("snow", f"{_YY} LULA:calm", [*_va31n("general", False), *_pos(**{_YY: (-0.4, -0.5), "LULA": (1.9, 0.4)}), _ac(_YY, "bostezar"), _ac("LULA", "balancearse")]),
        # «¡shhh, shhh!, me quedo así.»
        ("snow", "PIPO TOTO ZUMBI", [*_va31n(), *_pos(PIPO=(-1.4, -0.4), TOTO=(1.2, -0.3), ZUMBI=(3.4, 0.5)), *[_ac(w, "dormir") for w in ("PIPO", "TOTO", "ZUMBI")], dict(mode="quietos")]),
    ],
    "Verse 3": [
        # «Lento, lento, caracol,»
        ("snow", "TOTO PIPO", [*_va31n("general", False), *_pos(TOTO=(-1.8, -0.3), PIPO=(1.0, -0.4)), dict(mode="walk", who="TOTO", to=(-0.9, -0.3), frm=0), _ac("PIPO", "balancearse")]),
        # «tic… tac…, camina el sol.»
        ("snow", f"LULA:calm {_YY}", [*_va31n("general", False), *_pos(**{"LULA": (-1.8, 0.5), _YY: (1.0, -0.4)}), _ac("LULA", "senalar", hacia="cielo"), _ac(_YY, "balancearse")]),
        # «¡Rapidito, como un tren!»
        ("snow", f"PIPO TOTO {_YY}", [*_va31n(), *_pos(**{"PIPO": (-2.0, -0.2), "TOTO": (-4.2, 0.0), _YY: (-0.2, -0.4)}), *[dict(mode="walk", who=w, to=q, frm=0, correr=True) for w, q in ((_YY, (5.6, -0.4)), ("PIPO", (3.6, -0.2)), ("TOTO", (1.3, 0.0)))]]),
        # «¡Tiqui, taca, ven, ven, ven!»
        ("snow", f"PIPO TOTO ZUMBI LULA:happy {_YY}", [*_va31n(), *_pos(**{"PIPO": (-1.5, -0.4), "TOTO": (2.2, -0.2), "LULA": (-3.8, 0.7), "ZUMBI": (4.2, 0.6), _YY: (0.4, -0.6)}), *[_ac(w, "saltitos") for w in ("PIPO", "TOTO", _YY)], _ac("ZUMBI", "girar"), _ac("LULA", "girar"), *_emo29("risa", "PIPO", _YY)]),
    ],
}


from cancion_miohelado import ESCENAS_MIOHELADO, ESCENAS_MIOHELADO_CALOR, ESCENAS_MIOHELADO_FIN, ESCENAS_MIOHELADO_VALLE  # noqa: E402,F401  (día 32)
from cancion_curita import ESCENAS_CURITA  # noqa: E402  (canción del sábado 2/1)
from cancion_dequienes import ESCENAS_DEQUIENES, ESCENAS_DEQUIENES_FIN  # noqa: E402,F401  (día 34)
from cancion_camilo import ESCENAS_CAMILO, ESCENAS_CAMILO_FIN  # noqa: E402,F401  (día 35)

SONGS = {
    "camilo": dict(escenas=ESCENAS_CAMILO, bpm=120, titulo="¡UN, DOS, CAMILO!", nombre="¡Un, dos, Camilo!", rotar=False),
    "dequienes": dict(escenas=ESCENAS_DEQUIENES, bpm=116, titulo="¿DE QUIÉN ES?", nombre="¿De quién es?", rotar=False),
    "curita": dict(escenas=ESCENAS_CURITA, bpm=120, titulo="¡AY, ME LASTIMÉ!", nombre="¡Ay, me lastimé!", rotar=False),
    "miohelado": dict(escenas=ESCENAS_MIOHELADO, bpm=132, titulo="¡MÍO, MÍO, ES MI HELADO!", nombre="¡Mío, mío, es mi helado!", rotar=False),
    "plic": dict(escenas=ESCENAS, bpm=112, titulo="¡PLIC, PLIC, PLOC!", nombre="Plic, plic, ploc"),
    # apertura: el video arranca con el primer estribillo y después va la canción entera; el short, solo estribillos
    "correr": dict(escenas=ESCENAS_CORRER, bpm=124, titulo="¡A CORRER!", nombre="¡A correr!", rotar=False,
                   apertura=[("Chorus", 0)], short=[("Chorus", 0), ("Final Chorus", 0), ("Outro", 0)],
                   vertical=para_vertical),
    "cepillo": dict(escenas=ESCENAS_CEPILLO, bpm=116, titulo="¡CHIKI-CHIKI-BRILLA!", nombre="Chiki-chiki-brilla"),
    "pinguino": dict(escenas=ESCENAS_PINGUINO, bpm=108, titulo="¡ABRAZO DE PINGÜINO!", nombre="¡Abrazo de pingüino!"),
    # apertura: el primer estribillo y después la canción entera (como «correr»)
    "cumple": dict(escenas=ESCENAS_CUMPLE, bpm=116, titulo="¡FELIZ CUMPLE!", nombre="¡Feliz cumple, Abu Tortu!",
                   rotar=False, apertura=[("Chorus", 0)], letra=LETRA_CUMPLE),
    "reno": dict(escenas=ESCENAS_RENO, bpm=104, titulo="¡RESPIRA COMO UN GLOBITO!", nombre="Respira como un globito",
                 rotar=False, apertura=[("Chorus", 0)]),
    # sin «apertura»: el archivo ya empieza con el estribillo (así también arranca con él dentro del programa)
    "sueno": dict(escenas=ESCENAS_SUENO, bpm=108, titulo="¡A DORMIR, A DORMIR!", nombre="¡A dormir, a dormir!",
                  rotar=False),
    # día 12: el archivo arranca con el estribillo (el programa lo usa al principio, entero y en pedacitos)
    "guardar": dict(escenas=ESCENAS_GUARDAR, bpm=112, titulo="¡A GUARDAR, A GUARDAR!", nombre="¡A guardar, a guardar!",
                    rotar=False),
    # estribillo corto de la misión (9 s): ("SONG", "estrella") en el guion
    "estrella": dict(escenas=ESCENAS_ESTRELLA, bpm=108, titulo="¡UNA ESTRELLA DE SUEÑO!", nombre="¡Una estrella de sueño!",
                     rotar=False),
    # día 13: el archivo arranca con el estribillo; cada estribillo muestra la planta en otra etapa
    "esperar": dict(escenas=ESCENAS_ESPERAR, bpm=100, titulo="¡ESPERA, ESPERA!", nombre="¡Espera, espera!",
                    rotar=False),
    # día 14: arranca con el estribillo; la pelota pasa de mano en mano
    "turno": dict(escenas=ESCENAS_TURNO, bpm=112, titulo="¡TE TOCA A TI!", nombre="¡Te toca a ti!", rotar=False),
    "tortuga": dict(escenas=ESCENAS_TORTUGA, bpm=110, titulo="¡COMO LA TORTUGA!", nombre="¡Como la tortuga!",
                    rotar=False),
    # día 16: arranca con el estribillo; la figurita cae en algo de cada color
    "otravez": dict(escenas=ESCENAS_OTRAVEZ, bpm=110, titulo="¡OTRA VEZ, OTRA VEZ!", nombre="¡Otra vez, otra vez!",
                    rotar=False),
    # día 17 (dos actos): «verdad» en el acto 1 y «pedacito» en el acto 2; las dos arrancan con el estribillo
    "verdad": dict(escenas=ESCENAS_VERDAD, bpm=108, titulo="¡DIGO LA VERDAD!", nombre="¡Digo la verdad!", rotar=False),
    "pedacito": dict(escenas=ESCENAS_PEDACITO, bpm=112, titulo="¡PEDACITO A PEDACITO!", nombre="¡Pedacito a pedacito!",
                     rotar=False),
    # día 19: el muñeco de nieve (merengue navideño, acumulativa)
    "muneco": dict(escenas=ESCENAS_MUNECO, bpm=124, titulo="¡BOLA, BOLA, BOLITA!", nombre="¡Bola, bola, bolita!",
                   rotar=False),
    # día 20: cumbia navideña acumulativa (uno, dos, tres regalos); arranca con el estribillo
    # día 21: rock infantil; estrofas a oscuras, estribillos con luz (cuenta regresiva, fuerte y bajito)
    "luces": dict(escenas=ESCENAS_LUCES, bpm=118, titulo="¡CINCO, CUATRO, TRES… LUZ!", nombre="¡Cinco, cuatro, tres… luz!",
                  rotar=False),
    # día 22: pop navideño en la cocina, acumulativa con gestos; arranca con el estribillo
    # día 23: swing navideño, acumulativa con gestos (patitas, colita, orejitas, nariz); Ramito vuela en «despego»
    "volar": dict(escenas=ESCENAS_VOLAR, bpm=116, titulo="¡ARRIBA, A VOLAR!", nombre="¡Arriba, a volar!", rotar=False),
    "galletas": dict(escenas=ESCENAS_GALLETAS, bpm=112, titulo="¡GALLETITA, GALLETITA!", nombre="¡Galletita, galletita!",
                     rotar=False),
    # villancico «Navidad, Navidad» (estribillo tradicional, estrofas nuestras), marcha navideña, acumulativa de
    # instrumentos; el villancico de los Reels de baile, con escenas propias desde la recopilación del 24/12
    "navidad": dict(escenas=ESCENAS_NAVIDAD, bpm=120, titulo="¡NAVIDAD, NAVIDAD!", nombre="¡Navidad, Navidad!", rotar=False),
    # día 24: reggae navideño suave, manualidades que se ven (trabajos.py); arranca con el estribillo
    "adorno": dict(escenas=ESCENAS_ADORNO, bpm=100, titulo="¡HECHO CON AMOR!", nombre="¡Hecho con amor!", rotar=False),
    # día 25: mariachi navideño (eco con gestos, fuerte y bajito); el archivo tiene 4 s de intro instrumental
    # día 26: ska navideño; el puente salió sin voz y se cortó (cancion_original.mp3)
    "achis": dict(escenas=ESCENAS_ACHIS, bpm=120, titulo="¡ACHÍS, ACHÍS!", nombre="¡Achís, achís!", rotar=False),
    # día 27: chachachá; adivinanza con gestos; al puente se le cortó un compás (cancion_original.mp3)
    # día 29: surf rock infantil, juego de estatuas; el estribillo 3 salió sin voz y es copia del 2 (cancion_original.mp3)
    "linterna": dict(escenas=ESCENAS_LINTERNA, bpm=126, titulo="¡CLIC, CLIC! ¡LINTERNA, LUZ!", nombre="¡Clic, clic, clic! ¡Linterna, luz!", rotar=False),
    "anonuevo": dict(escenas=ESCENAS_ANONUEVO, bpm=120, titulo="¡DIEZ, NUEVE, OCHO!", nombre="¡Diez, nueve, ocho…!", rotar=False),
    "tictac": dict(escenas=ESCENAS_TICTAC, bpm=120, titulo="¡TIC, TAC!", nombre="¡Tic, tac!", rotar=False),
    "tobogan": dict(escenas=ESCENAS_TOBOGAN, bpm=116, titulo="¡SUBO, SUBO, UN, DOS, TRES!", nombre="¡Subo, subo, un, dos, tres!", rotar=False),
    "shhh": dict(escenas=ESCENAS_SHHH, bpm=112, titulo="¡SHHH, SHHH, SHHH!", nombre="¡Shhh! ¡No hagas ruido!", rotar=False),
    "grr": dict(escenas=ESCENAS_GRR, bpm=118, titulo="¡GRRR, GRRR! ¿QUIÉN SERÁ?", nombre="¡Grrr, grrr! ¿Quién será?",
                rotar=False),
    "noel": dict(escenas=ESCENAS_NOEL, bpm=120, titulo="¡JO, JO, JO! ¿QUIÉN LLEGÓ?", nombre="¡Jo, jo, jo! ¿Quién llegó?",
                 rotar=False),
    "regalos": dict(escenas=ESCENAS_REGALOS, bpm=104, titulo="¡UNO PARA TI, UNO PARA MÍ!", nombre="¡Uno para ti, uno para mí!",
                    rotar=False),
}


def load_song(sid):
    """Plan, audio mono (a la frecuencia del programa) y alineación de una canción de canciones/<sid>."""
    d = os.path.join(CANC, sid)
    plan = json.load(open(os.path.join(d, "plan.json")))
    wav = os.path.join(d, "_mono.wav")
    if not os.path.exists(wav):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(d, "cancion.mp3"), "-ac", "1", "-ar", str(SR), wav],
                       check=True)
    song = R.read_wav(wav)
    al = os.path.join(d, "cancion_align.json")
    return plan, song, (json.load(open(al)) if os.path.exists(al) else None)


def line_times(plan, align):
    """Tiempos reales de cada palabra (alineación de ElevenLabs) repartidos por renglón de la letra."""
    words = [w for w in align["words"] if w["text"].strip()]
    out, k = [], 0
    for sec in plan["composition_plan"]["sections"]:
        for line in sec["lines"]:
            n = len(line.split())
            ws = words[k:k + n]
            k += n
            out.append([(w["start"], w["end"]) for w in ws])
    return out


MUNDO_MODES = ("mundo", "pos", "walk", "cam", "race3d", "juego")

# ---- gestos de la letra (11/12): cada verso con una palabra clave hace su gesto justo en esa palabra, para que el
# niño lo imite. (expresión sobre la palabra sin tildes, gesto). Va el primero que aparezca en el verso.
_G = [
    (r"(salt[oaeé]\w*|brinc\w*|hop|boing)", "saltar_alto"),
    (r"(pum|pom|pop|pateo|zapate\w*|tip|tap|marcha\w*|pisot\w*)", "saltitos"),
    (r"(plas|aplau\w*|palmas|palmita\w*)", "aplaudir"),
    (r"(arriba|levant\w*|hurra|bravo|yupi|festej\w*|wi+)", "brazos_arriba"),
    (r"(escond\w*|casita|agach\w*|abajo)", "agacharse"),
    (r"(respir\w*|fu{2,}|estir\w*|inflo|globito)", "estirarse"),
    (r"(bostez\w*)", "bostezar"),
    (r"(gir[oaeé]\w*|vuelt\w*)", "girar"),
    (r"(br{2,}|tiembl\w*|temblando|tirit\w*|gr{2,}|rug\w*)", "temblar"),
    (r"(abraz\w*)", "abrazar"),
    (r"(mir[aeo]n?|alla|ahi)", "senalar"),
    (r"(despacit\w*|suavecit\w*|arrorro\w*|mece\w*)", "balancearse"),
]
_G = [(re.compile(r"^" + rx + r"$"), q) for rx, q in _G]
_TU = re.compile(r"^(tu|ti|contigo|conmigo|vos)$")


def _sin_tildes(w):
    w = unicodedata.normalize("NFD", w.lower())
    return re.sub(r"[^a-zñ]", "", "".join(c for c in w if unicodedata.category(c) != "Mn"))


def gestos_auto(sg, grupo, bpm, primero=False):
    """Agrega a la escena sg los gestos de los versos del grupo (ver _G). No pisa las acciones que la puesta en
    escena ya pide para ese personaje en ese verso. primero=True: el primer verso del video va en primer plano del
    protagonista mirando a cámara (los primeros segundos deciden si el chico se queda)."""
    cast = [c for c in sg.get("chars", [])] + [f"G:{g}" if not str(g).startswith("G:") else g
                                                for g in sg.get("guests", [])]
    cast = [c if isinstance(c, str) else c[0] for c in cast]
    if not cast:
        return
    lider = "PIPO" if "PIPO" in cast else cast[0]
    ya = {(it.get("who"), it.get("frm", 0)) for it in sg["stage"] if it.get("mode") == "accion"}
    cam = {it.get("frm", 0) for it in sg["stage"] if it.get("mode") == "accion" and it.get("que") == "mirar_camara"}
    for j, r in enumerate(grupo):
        toks = [_sin_tildes(w) for w in r["text"].split()]
        hecho = None
        for i, w in enumerate(toks):
            for rx, q in _G:
                if rx.match(w):
                    hecho = (i, q)
                    break
            if hecho:
                break
        tu = next((i for i, w in enumerate(toks) if _TU.match(w)), None)
        if (primero and j == 0) or tu is not None:
            if j not in cam:  # se combina con el gesto que ya tenga (mirar_camara + agacharse)
                sg["stage"].append(dict(mode="accion", who=lider, que="mirar_camara", frm=j, auto=True,
                                        palabra=0 if (primero and j == 0) else tu))
        if not hecho:
            continue
        i, q = hecho
        for c in cast:
            if (c, j) in ya:
                continue
            it = dict(mode="accion", who=c, que=q, frm=j, palabra=i, bpm=bpm, auto=True)
            if q == "abrazar":
                otros = [o for o in cast if o != c]
                if not otros:
                    continue
                it["hacia"] = otros[0]
            if q == "senalar":
                it["hacia"] = "cielo"
            sg["stage"].append(it)


def _escena(th, cast, stage, bpm):
    """Escena del video musical. Con dict(mode="mundo", tema=...) y las vistas de ese tema renderizadas, va en el
    mundo 3D (lugares, cámaras y, con race3d, la carrera por los carriles de la pista); si no, como siempre (y con
    dict(mode="race"), la pista 2.5D que se mueve). solo3d / solo25d: objetos que van solo en uno de los dos modos."""
    chars, guests, mood = E.parse_cast(cast.replace("Añito orejeras", "Añito_orejeras"))
    sg = dict(kind="scene", theme=th, props=[], chars=chars, guests=guests, mood=mood, idx=0, dance=bpm)
    mu = next((it for it in stage if it["mode"] == "mundo"), None)
    tema = (mu or {}).get("tema", th)
    en_mundo = bool(E.STYLE2 and mu is not None and "general" in E.MW.temas_disponibles(tema))
    vert = next((it for it in stage if it["mode"] == "vertical"), None)
    if vert:  # elenco reducido para el short vertical (lo usa para_vertical)
        sg["vert_elenco"] = list(vert["elenco"])
    if any(it["mode"] == "quietos" for it in stage):  # congelados: nadie baila en esta escena
        sg["dance"] = 0
        stage = [it for it in stage if it["mode"] != "quietos"]
    luz = [it for it in stage if it["mode"] == "sfx" or it["mode"] == "luz" and it.get("at") == "escena"]  # luz de la tarde y efectos de sonido en la escena cantada
    if luz:
        sg["ret"] = luz
        stage = [it for it in stage if it not in luz]
    sg["stage"] = [it for it in stage if it["mode"] not in ("race", "vertical") + MUNDO_MODES
                   and not it.get("solo25d" if en_mundo else "solo3d")]
    if en_mundo:
        sg["theme"] = tema
        sg["mundo"] = {m: [it for it in stage if it["mode"] == m] for m in ("pos", "walk", "cam", "juego")}
        sg["mundo"]["mostrar"] = [it for it in stage if it.get("mostrar") and it.get("at") is not None]
        r3 = next((it for it in stage if it["mode"] == "race3d"), None)
        if r3 is not None:
            sg["mundo"]["race3d"] = r3
    else:
        for it in stage:
            if it["mode"] == "race":  # carrera: pista que se mueve (si está renderizada)
                sg["race"] = it
                if os.path.exists(os.path.join(E.BG3D_DIR or "", "track_near_h.png")):
                    sg["theme"] = "track"
    return sg


def build(plan, song, align=None, escenas=None, bpm=BPM, rotar=True, letra=None, gestos=True):
    """letra: {n.º de renglón: [(texto, [(inicio, fin) de cada palabra]), ...]} reemplaza el karaoke de ese renglón
    por lo que de verdad se oye (lista vacía: ese renglón no se muestra). escenas["Chorus#1"]: escenas propias de la
    segunda vez que aparece esa sección (si no, se repiten las de "Chorus")."""
    escenas = escenas or ESCENAS
    letra = letra or {}
    secs = plan["composition_plan"]["sections"]
    total = len(song) / SR
    lt_all = line_times(plan, align) if align else None
    # renglones con su inicio y fin reales (o repartidos en partes iguales si no hay alineación)
    rows, t, li = [], 0.0, 0
    for si_, sec in enumerate(secs):
        dur = sec["duration_ms"] / 1000
        for j, x in enumerate(sec["lines"]):
            if li in letra:
                for tx, ws in letra[li]:
                    rows.append(dict(sec=si_, text=tx, st=ws[0][0], en=ws[-1][1], words=list(ws)))
                li += 1
                continue
            if lt_all and lt_all[li]:
                st, en, ws = lt_all[li][0][0], lt_all[li][-1][1], lt_all[li]
            else:
                lt = dur / len(sec["lines"])
                st, en, ws = t + j * lt, t + (j + 1) * lt, None
            rows.append(dict(sec=si_, text=x, st=st, en=en, words=ws))
            li += 1
        t += dur
    for r in rows:  # la primera palabra de un verso a veces viene alineada con la música de antes: se pinta cuando se canta
        if r.get("words") and r["words"][0][1] - r["words"][0][0] > 1.2:
            r["words"] = [(r["words"][0][1] - 0.6, r["words"][0][1]), *r["words"][1:]]
    segs, events, seen = [], [], {}
    sec_start = 0.0
    for si_, sec in enumerate(secs):
        name = sec["section_name"]
        k = seen.get(name, 0)
        seen[name] = k + 1
        opts = escenas.get(f"{name}#{k}") or escenas.get(name, escenas["Chorus"])
        mine = [r for r in rows if r["sec"] == si_]
        nxt = [r for r in rows if r["sec"] > si_]
        sec_end = (nxt[0]["st"] - 0.25) if nxt else total
        if not mine:
            groups = [[]]
        else:
            per = max(1, math.ceil(len(mine) / len(opts)))
            groups = [mine[i:i + per] for i in range(0, len(mine), per)]
        for j, g in enumerate(groups):
            th, cast, stage = opts[((j + k) if rotar else j) % len(opts)]
            t0 = sec_start if j == 0 else g[0]["st"] - 0.25
            t1 = (groups[j + 1][0]["st"] - 0.25) if j + 1 < len(groups) else sec_end
            sg = _escena(th, cast, stage, bpm)
            if gestos and g:
                gestos_auto(sg, g, bpm, primero=not segs)
            if not segs or any(c.get("punto") or c.get("sigue") for c in (sg.get("mundo") or {}).get("cam", [])):  # encuadrado desde el primer cuadro (2/1)
                sg["plano_desde_inicio"] = True
            sg.update(lines=[("ALL", r["text"]) for r in g] or [("ALL", "♪")], t0=t0, t1=t1, sec=si_)
            segs.append(sg)
            for r in g:
                a = song[int(r["st"] * SR):int(r["en"] * SR)]
                mudo = (r["words"][0][1][0] if isinstance(r["words"][0][1], (tuple, list)) else r["words"][0][0]) - r["st"] if r["words"] else 0
                if mudo > 0.3:  # la frase entra antes que la voz: bocas quietas hasta la primera palabra (2/1)
                    a = a.copy()
                    a[:int((mudo - 0.08) * SR)] = 0
                events.append(dict(t=r["st"], a=a, sp="ALL", text=r["text"], seg=len(segs) - 1, words=r["words"]))
        sec_start = sec_end
    segs[-1]["t1"] = max(segs[-1]["t1"], total)
    return segs, events, total


def karaoke(P, d, ev, tt):
    """Letra tipo karaoke: cada palabra se pinta de amarillo cuando se canta."""
    W, H = P.W, P.H
    words = ev["text"].split()
    dur = max(0.3, len(ev["a"]) / SR)
    if ev.get("words"):
        k = sum(1 for (ws, we) in ev["words"] if ws <= tt) - 1
    else:
        k = min(len(words) - 1, int((tt - ev["t"]) / dur * len(words) * 1.05))
    sz = int(0.062 * H) if W > H else int(74 * H / 1920)
    f = E.font(E.F700, sz)
    full = " ".join(words)
    while d.textlength(full, font=f) > W - 100 * W / 1080 and sz > 36 * H / 1920:
        sz -= 4
        f = E.font(E.F700, sz)
    y = int(0.91 * H) if W > H else int(1560 * H / 1920)
    x = (W - d.textlength(full, font=f)) / 2
    d.rounded_rectangle([x - 30, y - sz * 0.8, W - x + 30, y + sz * 0.8], 30, fill=(40, 30, 70, 150))
    for j, w in enumerate(words):
        col = (255, 214, 60) if j <= k else (255, 255, 255)
        d.text((x, y), w + " ", font=f, fill=col, anchor="lm", stroke_width=6, stroke_fill=E.INK)
        x += d.textlength(w + " ", font=f)


def clip(sid, a=None, b=None, escenas=None):
    """Pedacito de una canción para el programa: escenas y eventos con tiempos relativos al inicio del pedacito.
    Por defecto, desde un poco antes de la primera estrofa hasta el final del primer estribillo."""
    cfg = SONGS[sid]
    plan, song, align = load_song(sid)
    # escenas: nombre de otras escenas para este pedacito (día 29: Nino solo baila en el final, cuando ya lo conocen)
    segs, events, total = build(plan, song, align, globals()[escenas] if escenas else cfg["escenas"], cfg["bpm"], cfg.get("rotar", True), cfg.get("letra"))
    if a is None or b is None:
        secs = plan["composition_plan"]["sections"]
        names = [s_["section_name"] for s_ in secs]
        ci = names.index("Chorus")
        lt = line_times(plan, align)
        n_before = sum(len(s_["lines"]) for s_ in secs[:ci + 1])
        b = lt[n_before - 1][-1][1] + 1.6  # fin del primer estribillo
        first = next(x for x in lt if x)
        a = max(0.0, first[0][0] - 3.0)
    # nunca una cola muda al final del pedacito (día 30: 2,8 s sin sonido antes de la escena siguiente)
    fuerte = np.nonzero(np.abs(song[int(a * SR):int(b * SR)]) > 0.01)[0]
    if len(fuerte):
        b = float(min(b, a + fuerte[-1] / SR + 0.6))
    out = []
    for si_, sg in enumerate(segs):
        t0, t1 = max(sg["t0"], a), min(sg["t1"], b)
        if t1 - t0 < 0.3:
            continue
        evs = []
        for ev in events:
            if ev["seg"] == si_ and a <= ev["t"] < b:
                evs.append(dict(t=ev["t"] - a, a=ev["a"], text=ev["text"],
                                words=[(x - a, y - a) for (x, y) in ev["words"]] if ev.get("words") else None))
        s2 = {k: v for k, v in sg.items() if k not in ("t0", "t1", "lines")}
        s2.update(clip=dict(t0=t0 - a, t1=t1 - a, events=evs), lines=[])
        out.append(s2)
    bed = song[int(a * SR):int(b * SR)].copy()
    fi, fo = int(0.4 * SR), int(1.4 * SR)
    bed[:fi] *= np.linspace(0, 1, fi)
    bed[-fo:] *= np.linspace(1, 0, fo)
    out[0]["clip"]["bed"] = bed
    out[0]["clip"]["first"] = True
    out[-1]["clip"]["t1"] = b - a
    return out


def seccion(plan, align, nombre, k=0):
    """(inicio, fin) en segundos de la k-ésima sección con ese nombre: desde 0,25 s antes de su primera palabra
    hasta 1 s después de la última (la última sección, hasta el final de la canción)."""
    secs = plan["composition_plan"]["sections"]
    lt = line_times(plan, align)
    li, vistos = 0, 0
    for i, sec in enumerate(secs):
        n = len(sec["lines"])
        if sec["section_name"] == nombre:
            if vistos == k:
                ws = [w for x in lt[li:li + n] for w in x]
                a = max(0.0, ws[0][0] - 0.25)
                return a, (None if i == len(secs) - 1 else ws[-1][1] + 1.0)
            vistos += 1
        li += n
    raise KeyError(f"no hay sección {nombre} n.º {k}")


def partes_de(plan, align, lista):
    """Lista de secciones [(nombre, k), ...] → tramos (a, b) del audio; secciones seguidas se juntan en un tramo."""
    out = []
    for nombre, k in lista:
        a, b = seccion(plan, align, nombre, k)
        if out and out[-1][1] is not None and abs(out[-1][1] - a) < 2.5:
            out[-1] = (out[-1][0], b)  # sigue de corrido (sin cortar el audio entre secciones vecinas)
        else:
            out.append((a, b))
    return out


def montaje(segs, events, song, partes):
    """Arma un video con tramos de la canción en otro orden (p. ej. el estribillo como apertura y después la canción
    entera): escenas, letra (con el tiempo de cada palabra) y audio de cada tramo, uno detrás del otro.
    partes: [(a, b)] en segundos del audio original (b None = hasta el final). Devuelve segs, events, total, audio."""
    total0 = len(song) / SR
    out_s, out_e, audio, o = [], [], [], 0.0
    fo, fi = int(0.25 * SR), int(0.04 * SR)
    for a, b in partes:
        b = total0 if b is None else min(b, total0)
        primero = True
        for si_, sg in enumerate(segs):
            t0, t1 = max(sg["t0"], a), min(sg["t1"], b)
            if t1 - t0 < 0.3:
                continue
            s2 = dict(sg)
            s2["t0"] = o if primero else t0 - a + o
            s2["t1"] = t1 - a + o
            primero = False
            out_s.append(s2)
            for ev in events:
                if ev["seg"] == si_ and a <= ev["t"] < b:
                    out_e.append(dict(ev, t=ev["t"] - a + o, seg=len(out_s) - 1,
                                      words=[(x - a + o, y - a + o) for (x, y) in ev["words"]] if ev.get("words") else None))
        out_s[-1]["t1"] = o + (b - a)
        x = song[int(a * SR):int(b * SR)].copy()
        x[:fi] *= np.linspace(0, 1, fi)
        if b < total0 - 0.05:
            x[-fo:] *= np.linspace(1, 0, fo)
        audio.append(x)
        o += len(x) / SR
    au = np.concatenate(audio)
    return out_s, out_e, len(au) / SR, au


def sung_line(sid, i0, i1):
    """Audio cantado de los renglones i0..i1 de la letra (para que en la historia se cante de verdad)."""
    plan, song, align = load_song(sid)
    lt = line_times(plan, align)
    s0, s1 = lt[i0][0][0] - 0.15, lt[i1][-1][1] + 0.5
    a = song[int(s0 * SR):int(s1 * SR)].copy()
    fo = int(0.4 * SR)
    a[-fo:] *= np.linspace(1, 0, fo)
    return a


class SongPainter(E.Painter):
    def subtitles(self, d, ev, tt):
        return  # la letra la dibuja frame() con los tiempos reales de cada palabra

    def frame(self, fi, hook=None):
        fr = super().frame(fi, hook)
        tt = fi / E.FPS
        if hook and self.H > self.W and tt >= 3.6:  # en el short el título va al empezar aunque no sea el segundo 0
            dh = ImageDraw.Draw(fr, "RGBA")
            self.text(dh, self.W // 2, 330, hook, int(118 * (1 + 0.04 * math.sin(tt * 9))), (255, 214, 60), sw=12,
                      maxw=self.W - 70)
        ev = None
        for e in self.events:
            if e["t"] - 0.15 <= tt < e["t"] + len(e["a"]) / SR + 0.6:
                ev = e
        if ev is not None and ev["text"] != "♪" and tt < ev["t"] + len(ev["a"]) / SR + 0.6:
            karaoke(self, ImageDraw.Draw(fr, "RGBA"), ev, tt)
        return fr


def _wav(path, x):
    import wave
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sid", help="id de la canción en canciones/ (plic, correr)")
    ap.add_argument("out")
    ap.add_argument("--vertical", action="store_true")
    ap.add_argument("--desde", type=float, default=0)
    ap.add_argument("--hasta", type=float, default=0)
    ap.add_argument("--titulo", default=None)
    ap.add_argument("--orden", choices=("auto", "original"), default="auto",
                    help="auto: si la canción tiene «apertura» (o «short», en vertical), ese montaje; original: tal cual")
    ap.add_argument("--res", default=None, help="tamaño de prueba, p. ej. 960x540 (por defecto 1920x1080 / 1080x1920)")
    ap.add_argument("--cuadros", default=None, help="solo guardar PNG de estos segundos (p. ej. 0.5,3,10) en la carpeta OUT")
    a = ap.parse_args()
    E.FPS = 60
    cfg = SONGS[a.sid]
    a.titulo = a.titulo or cfg["titulo"]
    a.song = os.path.join(CANC, a.sid, "cancion.mp3")
    plan, song, align = load_song(a.sid)
    segs, events, total = build(plan, song, align, cfg["escenas"], cfg["bpm"], cfg.get("rotar", True), cfg.get("letra"))
    lista = cfg.get("short") if a.vertical and cfg.get("short") else cfg.get("apertura")
    audio = None
    if a.orden == "auto" and lista:
        partes = partes_de(plan, align, lista)
        if not (a.vertical and cfg.get("short")):
            partes = partes + [(0.0, None)]  # apertura y después la canción entera
        segs, events, total, audio = montaje(segs, events, song, partes)
        print("montaje:", [(round(x, 2), None if y is None else round(y, 2)) for x, y in partes], "→", round(total, 2), "s")
        if a.vertical and total > 59.5:
            print("AVISO: el short pasa de 60 s", flush=True)
    if a.vertical and cfg.get("vertical"):
        segs = cfg["vertical"](segs)
    W, H = (1080, 1920) if a.vertical else (1920, 1080)
    if a.res:
        W, H = map(int, a.res.lower().split("x"))
    ep = dict(E.EPISODES[3])
    f0 = int(a.desde * E.FPS)
    f1 = int((a.hasta or total) * E.FPS)
    nf = int(total * E.FPS) + 1
    Pn = SongPainter(W, H, ep, "es", segs, events, nf, a.vertical)
    if a.cuadros:  # prueba: cuadros sueltos (y qué vista quedó en cada frase, con la que se pidió)
        os.makedirs(a.out, exist_ok=True)
        for si_, esc in sorted(Pn.mundo.items()):
            pedidas = [c["vista"] for c in esc.cam_items]
            print(f"escena {si_} ({segs[si_]['t0']:.1f}-{segs[si_]['t1']:.1f} s) pedida {pedidas} →",
                  [(round(p_["t"], 1), p_["vista"], p_["kind"]) for p_ in getattr(esc, "plan", [])])
        for x in a.cuadros.split(","):
            fi = int(float(x) * E.FPS)
            Pn.frame(fi, a.titulo if fi < 3 * E.FPS else None).convert("RGB").save(
                os.path.join(a.out, f"c_{float(x):07.2f}.png"))
        print("OK cuadros", a.out)
        return
    if audio is not None:  # el audio del montaje va a un wav junto a la salida
        a.song = os.path.splitext(a.out)[0] + "_audio.wav"
        _wav(a.song, audio)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(E.FPS), "-i", "-",
           "-ss", str(a.desde), "-t", str((f1 - f0) / E.FPS), "-i", a.song,
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-g", "120", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", a.out]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fi in range(f0, f1):
        pr.stdin.write(Pn.frame(fi, a.titulo if fi < 3 * E.FPS else None).convert("RGB").tobytes())
    pr.stdin.close()
    pr.wait()
    print("OK", a.out, round((f1 - f0) / E.FPS, 1))


if __name__ == "__main__":
    main()

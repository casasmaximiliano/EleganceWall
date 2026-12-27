"""Los fuegos del short épico de Año Nuevo (114), en bucle de 16 s. Los usan 3d/short_anio.py (la luz sobre los personajes) y redes/short_anio_post.py."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "episodios"))
from fuegos_hd import Fuego  # noqa: E402

T = 16.0
V10 = (0.5, 0.247)           # centro del número gigante en la cámara de referencia
_n = [0]


def f(tipo, t0, x, y, r, col, col2=None, sube=0.8, **k):
    _n[0] += 1
    return Fuego(tipo, t0, x, y, r, col, col2, sube=sube, semilla=_n[0], **k)


FUEGOS = [
    # 10, 9, 8, 7, 6 · 5, 4, ¡todos lo ven!: un estallido por número, detrás
    f("peonia", 0.00, 0.50, 0.25, 0.23, "rojo", "dorado", sube=0.0, fuerza=0.9),
    f("peonia", 0.32, 0.17, 0.17, 0.13, "celeste", "blanco"), f("peonia", 0.62, 0.85, 0.20, 0.14, "violeta", "rosa"), f("peonia", 1.08, 0.18, 0.36, 0.13, "verde", "dorado"),
    f("crisantemo", 1.58, 0.82, 0.33, 0.15, "dorado"), f("anillo", 2.04, 0.22, 0.16, 0.12, "azul", "blanco"), f("peonia", 2.58, 0.80, 0.15, 0.15, "rosa", "dorado"),
    f("cruz", 3.10, 0.18, 0.31, 0.13, "naranja"), f("crepita", 3.45, 0.84, 0.35, 0.12, "blanco", "celeste"),
    # tres, dos, uno: suspenso; las luces suben todas juntas
    f("peonia", 3.98, 0.50, 0.26, 0.15, "azul", "blanco", fuerza=0.8), f("peonia", 4.36, 0.50, 0.26, 0.15, "verde", "blanco", fuerza=0.7),
    # ¡pum, pum, PUM!
    f("peonia", 5.06, 0.23, 0.21, 0.21, "rojo", "dorado", sube=1.0, giro=1, fuerza=1.15), f("peonia", 5.36, 0.78, 0.19, 0.21, "celeste", "blanco", sube=1.15, giro=-1, fuerza=1.15),
    f("crisantemo", 5.62, 0.50, 0.25, 0.36, "dorado", sube=1.35, fuerza=1.35, vida=1.7), f("anillo", 5.80, 0.50, 0.25, 0.25, "violeta", "rosa", sube=0.0),
    # ¡Año Nuevo, ya llegaste tú!: 2027 escrito en el cielo
    f("letras", 6.08, 0.50, 0.185, 0.25, "dorado", sube=0.9, texto="2027", vida=2.5, fuerza=1.7),
    f("cruz", 6.45, 0.12, 0.38, 0.12, "verde"), f("cruz", 6.80, 0.89, 0.37, 0.12, "rosa"), f("peonia", 7.12, 0.20, 0.06, 0.12, "violeta", "dorado"), f("peonia", 7.42, 0.82, 0.06, 0.12, "naranja", "blanco"),
    f("palmera", 7.75, 0.50, 0.38, 0.13, "dorado"),
    # una luz sube: ¡fiu, fiu, fiu!  →  ¡pinta de rojo el cielo azul!
    f("crepita", 9.08, 0.18, 0.34, 0.09, "blanco", sube=1.0, giro=1.6), f("crepita", 9.34, 0.82, 0.33, 0.09, "blanco", sube=1.0, giro=-1.6), f("crepita", 9.58, 0.30, 0.15, 0.08, "celeste", sube=1.0, giro=1.6),
    f("peonia", 10.08, 0.50, 0.24, 0.40, "rojo", "dorado", sube=1.9, giro=1.2, fuerza=1.5), f("anillo", 10.22, 0.50, 0.24, 0.30, "naranja", "rojo", sube=0.0),
    f("peonia", 10.62, 0.15, 0.34, 0.17, "rojo", "blanco"), f("peonia", 10.95, 0.87, 0.32, 0.17, "rosa", "dorado"), f("corazon", 11.44, 0.50, 0.17, 0.16, "rojo", fuerza=1.1), f("cruz", 11.75, 0.16, 0.12, 0.12, "naranja"), f("cruz", 11.95, 0.85, 0.13, 0.12, "dorado"),
    # otra luz sube, mira qué bien  →  ¡llueven estrellas, cuento cien!
    f("estrella", 13.10, 0.17, 0.30, 0.10, "celeste", sube=0.9), f("estrella", 13.45, 0.84, 0.28, 0.10, "rosa", sube=0.9),
    f("sauce", 14.02, 0.50, 0.19, 0.42, "dorado", sube=1.7, giro=1.2, vida=2.5, fuerza=1.5), f("sauce", 14.42, 0.12, 0.25, 0.20, "plata", vida=2.2), f("sauce", 14.72, 0.89, 0.23, 0.20, "dorado", vida=2.2),
    # las chispas se juntan y forman el 10: se cierra el bucle
    f("junta", 14.55, V10[0], V10[1], 0.108, "dorado", texto="10", sube=0.0, vida=1.47, fuerza=1.5),
]

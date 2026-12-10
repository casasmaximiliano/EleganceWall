"""Día 16 (viernes 11/12): «¡La figurita se voló!» — historia larga y 100 % original, del subnicho «emociones y
rutinas»: la frustración («¡me rindo!») y volver a intentarlo (respiro, pido ayuda y lo intento otra vez). Cierra el
primer álbum de figuritas con festejo (el sábado arranca el segundo).

Retención (reglas del 5/12 al 9/12 y lecciones del análisis del 9/12):
- el PRIMER CUADRO es la miniatura: Bombolín grande con su figurita, y el viento se la lleva en la primera frase;
- nada de «todo empezó esta mañana»: la historia siempre va hacia adelante;
- antes de los 30 s, el ESTRIBILLO de la canción nueva («otravez»), y vuelve después de cada giro grande;
- explicación CORTA de cómo ayuda el niño: cuando algo sale mal, gritar «¡Otra vez, Bombolín!» (otro personaje lo
  grita enseguida: nunca hay pausas ni esperas);
- un descubrimiento cada 30–45 s: la figurita cae en algo de un color (hongo ROJO, Zumbi AMARILLA, globo AZUL,
  árbol VERDE y Toto NARANJA) y la pregunta del color se contesta enseguida (tráfico de videos de colores);
- humor físico de Toto (se resbala del hongo, choca con Bombolín, le cae una manzana);
- la promesa del título (¿quién completa el álbum?) se cumple al FINAL: la última figurita y el álbum completo.
"""
from planta13 import lug13

MU = dict(mode="mundo")


def L(sp, es):
    return (sp, es, es)


def A(who, que, frm, **kw):
    return dict(mode="accion", who=who, que=que, frm=frm, **kw)


def SFX(name, frm, at="inicio"):
    return dict(mode="sfx", name=name, frm=frm, at=at)


def CAM(vista, frm=0, **kw):
    return dict(mode="cam", vista=vista, frm=frm, **kw)


def _cast(*pares):
    return [dict(mode="pos", who=w, at=a) for w, a in pares]


def G(sp, at, alto, frm=0, hasta=None, **kw):
    """objeto apoyado en el piso (at = lugar o (x, y) del mundo)"""
    d = dict(sp=sp, em="•", mode="ground", at=at, alto=alto, frm=frm, **kw)
    if hasta is not None:
        d["hasta"] = hasta
    return d


def ON(sp, who, frm, hasta=None, at=(0.45, 0.55), w=0.32, **kw):
    """objeto que el personaje lleva"""
    d = dict(sp=sp, em="•", mode="on", who=who, at=at, w=w, frm=frm, **kw)
    if hasta is not None:
        d["hasta"] = hasta
    return d


# dónde están las cosas en el jardín (cerca de la cámara)
HONGO = (3.3, -1.9)
HONGO_ALTO = 2.0
ARBOL = (-3.7, 0.3)
ARBOL_ALTO = 3.6
FIG = 0.10  # alto de la figurita que vuela (fracción de la pantalla)


def VUELA(pts, frm=0, frases=1, sp="figurita", size=FIG, **kw):
    """la figurita (u otra cosa) cruza la pantalla por pts; dict(obj=(x, y, alto)) = arriba de un objeto del piso;
    dict(who=...) = la cabeza de un personaje"""
    return dict(sp=sp, em="•", mode="vuela", pts=pts, frm=frm, frases=frases, size=size, **kw)


def SOBRE(x, y, alto, **kw):
    return dict(obj=(x, y, alto), **kw)


def EN_HONGO(frm=0, hasta=None):
    d = VUELA([SOBRE(*HONGO, HONGO_ALTO), SOBRE(*HONGO, HONGO_ALTO)], frm, quieta=True)
    if hasta is not None:
        d["hasta"] = hasta
    return d


def EN_ARBOL(frm=0, hasta=None, globo=True):
    """la figurita (y el globo azul) enredados arriba del árbol"""
    out = [VUELA([SOBRE(*ARBOL, ARBOL_ALTO * 0.92, dx=0.03)] * 2, frm, quieta=True)]
    if globo:
        out.insert(0, VUELA([SOBRE(*ARBOL, ARBOL_ALTO * 1.12, dx=0.05)] * 2, frm, sp="balloon_blue", size=0.13,
                            quieta=True))
    if hasta is not None:
        for d in out:
            d["hasta"] = hasta
    return out


def HONGO_G(frm=0, **kw):
    return G("mushroom", HONGO, HONGO_ALTO, frm, **kw)


def ARBOL_G(frm=0, **kw):
    return G("tree", ARBOL, ARBOL_ALTO, frm, **kw)


def ALBUM(who="PIPO", frm=0, hasta=None):
    return ON("book", who, frm, hasta, at=(0.42, 0.62), w=0.5)


S16 = [
    # 0 · GANCHO (= la miniatura): Bombolín con su última figurita… ¡y el viento se la lleva!
    ("meadow", ["🎴", "📖"], "PIPO", [
        L("PIPO", "¡Mi última figurita! ¡Fiuuu! ¡Ay, no! ¡Se vuela!"),
        L("PIPO", "¡Vuelve, figurita! ¡Te necesito para mi álbum!"),
        L("PIPO", "¡Se fue volando! ¿Adónde se fue?")]),
    # 1 · Bombolín le habla al niño: la explicación corta y arranca la canción
    ("meadow", ["📖"], "PIPO TOTO ZUMBI", [
        L("PIPO", "¡Hola! ¡Soy Bombolín! ¡Necesito tu ayuda!"),
        L("PIPO", "Si algo me sale mal, grita: ¡Otra vez, Bombolín!"),
        L("TOTO", "¡Otra vez, Bombolín!"),
        L("ZUMBI", "¡Zzzí! ¡Así! ¡Y canta con nosotros!")]),
    ("SONGCLIP", "otravez", 0.0, 16.2),
    # 3 · ROJO: algo brilla en el hongo gigante
    ("meadow", ["🎴", "🍄"], "PIPO TOTO LULA:happy ZUMBI", [
        L("LULA", "¡Miren! ¡Algo brilla arriba del hongo!"),
        L("PIPO", "¡Es mi figurita! ¿De qué color es el hongo?"),
        L("TOTO", "¡Rojo! ¡Rojo como una manzana!"),
        L("ZUMBI", "¡Zzzí! ¡Rojo con lunares blancos!"),
        L("PIPO", "¡Voy a buscarla! ¡Corro, corro, corro!")]),
    # 4 · Bombolín no llega; Toto se trepa… y se resbala
    ("meadow", ["🎴", "🍄"], "PIPO TOTO LULA:happy ZUMBI", [
        L("PIPO", "¡Salto! ¡Hop! ¡Ay! ¡No llego!"),
        L("LULA", "¡Otra vez, Bombolín!"),
        L("PIPO", "¡Salto más alto! ¡Hop! ¡Ay, casi!"),
        L("TOTO", "¡Yo la bajo! ¡Me trepo al hongo!"),
        L("TOTO", "¡Uy, uy, uy! ¡El hongo resbala!"),
        L("TOTO", "¡Pum! ¡Me caí de cola! ¡Ja, ja, ja!"),
        L("LULA", "¡Ja, ja, ja! ¡Toto, eres un tobogán!")]),
    # 5 · otra vez el viento: ¡la figurita se pega en Zumbi!
    ("meadow", ["🎴", "🍄"], "PIPO ZUMBI TOTO LULA:happy", [
        L("ZUMBI", "¡Zzzí! ¡Cuidado! ¡Viene más viento!"),
        L("PIPO", "¡Fiuuu! ¡Oh, no! ¡Se vuela otra vez!"),
        L("ZUMBI", "¡Ay! ¿Qué tengo en la espalda?"),
        L("LULA", "¡La figurita está en Zumbi! ¿De qué color es Zumbi?"),
        L("TOTO", "¡Amarilla! ¡Amarilla como el sol!"),
        L("PIPO", "¡Zumbi, quédate quieta! ¡No te muevas!")]),
    # 6 · Zumbi no puede quedarse quieta: la persecución
    ("meadow", ["🎴"], "ZUMBI PIPO TOTO", [
        L("ZUMBI", "¡No puedo! ¡Mis alitas vuelan solas! ¡Zzzí!"),
        L("PIPO", "¡Te atrapo! ¡Corro para acá!"),
        L("TOTO", "¡Y yo corro para allá!"),
        L("TOTO", "¡Uy! ¡Pum! ¡Chocamos!"),
        L("PIPO", "¡Ay, mi cabeza! ¡Toto, eres como una almohada!"),
        L("ZUMBI", "¡Me doy vueltas, vueltas! ¡Uy! ¡Se me despegó!")]),
    # 7 · AZUL: la figurita se pega en un globito que pasa volando
    ("meadow", ["🎴", "🎈"], "PIPO TOTO LULA:happy ZUMBI", [
        L("LULA", "¡Miren! ¡Un globito pasa volando!"),
        L("PIPO", "¡Y mi figurita está pegada en el globo!"),
        L("ZUMBI", "¿De qué color es el globo? ¡Azul!"),
        L("TOTO", "¡Azul como el cielo!"),
        L("PIPO", "¡Globito, baja! ¡Salto! ¡Hop! ¡No llego!"),
        L("LULA", "¡Oh, no! ¡El globo sube, sube, sube!"),
        L("ZUMBI", "¡Se lo lleva el viento! ¡Allá, detrás de los hongos!")]),
    # 8 · el pico de la frustración: «¡Me rindo!»
    ("meadow", ["📖"], "PIPO LULA:sad TOTO", [
        L("PIPO", "¡Se fue muy alto! Nunca la voy a alcanzar."),
        L("PIPO", "¡Me rindo! ¡Ya no quiero jugar!"),
        L("LULA", "Bombolín está triste. Yo también me pongo gris."),
        L("TOTO", "Pobre Bombolín. Le salió todo mal."),
        L("PIPO", "Nada me sale bien. ¡Nada, nada, nada!")]),
    # 9 · el niño ayuda: «¡Otra vez, Bombolín!»
    ("meadow", ["📖"], "LULA:calm TOTO ZUMBI PIPO", [
        L("LULA", "¡Ayúdalo! Grita fuerte: ¡Otra vez, Bombolín!"),
        L("TOTO", "¡Otra vez, Bombolín!"),
        L("ZUMBI", "¡Zzzí! ¡Otra vez, Bombolín!"),
        L("PIPO", "¿Otra vez? Pero… ¿y si me sale mal otra vez?")]),
    # 10 · Abu enseña los tres pasos
    ("meadow", ["📖"], "ABU PIPO LULA:calm TOTO ZUMBI", [
        L("ABU", "Bombolín, a mí también me salen cosas mal."),
        L("ABU", "Cuando pasa, hago tres cositas."),
        L("ABU", "Uno: respiro despacito. Fuuuu…"),
        L("ABU", "Dos: les pido ayuda a mis amigos."),
        L("ABU", "Tres: ¡lo intento otra vez!"),
        L("ABU", "Hasta las tortugas se caen… ¡y se levantan!"),
        L("PIPO", "Respiro… fuuuu… ¡Amigos! ¿Me ayudan?"),
        L("TOTO", "¡Sí! ¡Todos juntos!")]),
    ("SONGCLIP", "otravez", 30.9, 46.6),
    # 12 · VERDE: Zumbi vuela alto y la encuentra en el árbol
    ("meadow", ["🎴", "🌳", "🎈"], "ZUMBI PIPO TOTO LULA:happy ABU", [
        L("ZUMBI", "¡Yo vuelo alto y busco! ¡Zzzí!"),
        L("ZUMBI", "¡La veo! ¡El globo se enredó en el árbol!"),
        L("LULA", "¿De qué color es el árbol?"),
        L("TOTO", "¡Verde! ¡Verde como una hoja!"),
        L("PIPO", "¡Y mi figurita está en la rama más alta!"),
        L("ABU", "Muy bien. Ahora, a intentarlo juntos.")]),
    # 13 · primer intento: Toto sacude el árbol… y le cae una manzana
    ("meadow", ["🌳", "🍎"], "TOTO PIPO LULA:happy ZUMBI", [
        L("TOTO", "¡Yo sacudo el árbol! ¡Sacudo, sacudo, sacudo!"),
        L("TOTO", "¡Uy! ¡Pum! ¡Una manzana en mi cabeza!"),
        L("LULA", "¡Ja, ja, ja! ¿De qué color es la manzana?"),
        L("PIPO", "¡Roja! ¡Pero la figurita no bajó!"),
        L("LULA", "¡Otra vez, Toto!"),
        L("TOTO", "¡Sacudo más fuerte! ¡Uy, uy, uy! ¡Me mareo!")]),
    # 14 · segundo intento: Zumbi tira del globo, pero pesa mucho
    ("meadow", ["🌳", "🎈"], "ZUMBI PIPO TOTO ABU", [
        L("ZUMBI", "¡Yo tiro del hilito del globo! ¡Zzzí!"),
        L("ZUMBI", "¡Tiro, tiro, tiro! ¡Pesa mucho para mí!"),
        L("PIPO", "¡Gracias, Zumbi! ¡Lo intentaste!"),
        L("ABU", "¿Ven? No salió… pero estamos más cerca."),
        L("PIPO", "¡Esta vez no me rindo! ¡Lo intento otra vez!")]),
    # 15 · Abu invita a cantar
    ("meadow", ["🌳"], "ABU PIPO LULA:happy TOTO ZUMBI", [
        L("ABU", "¿Cantamos para darnos fuerza? ¡Todos juntos!"),
        L("PIPO", "¡Sí! ¡Canta y salta con nosotros!"),
        L("LULA", "¡Si te caes, te levantas! ¡Uno, dos y tres!")]),
    ("SONG", "otravez"),
    # 17 · la idea de Lula: un vientito suave… y la figurita baja
    ("meadow", ["🎴", "🌳"], "LULA:happy PIPO TOTO ZUMBI ABU", [
        L("LULA", "¡Tengo una idea! ¡Soy una nube! ¡Hago vientito!"),
        L("LULA", "Vuelo hasta arriba del árbol… ¡Fuuuu, despacito!"),
        L("ZUMBI", "¡Miren! ¡La figurita baja, baja, baja!"),
        L("PIPO", "¡Viene hacia mí! ¡Abro las manos!"),
        L("PIPO", "¡Ay! ¡Se me pasó de largo!"),
        L("TOTO", "¡Uy! ¿Qué tengo en la cabeza?")]),
    # 18 · NARANJA: la figurita cae en la cabeza de Toto
    ("meadow", ["🎴"], "TOTO PIPO LULA:happy ZUMBI", [
        L("LULA", "¡La figurita está en Toto! ¿De qué color es Toto?"),
        L("ZUMBI", "¡Naranja! ¡Naranja como una zanahoria!"),
        L("TOTO", "¡No me muevo! ¡Soy una estatua! ¡Agárrala!"),
        L("PIPO", "¡Despacito… despacito…"),
        L("PIPO", "¡LA TENGO! ¡La tengo! ¡Mi última figurita!"),
        L("TOTO", "¡Bravo! ¡Ganamos todos juntos!")]),
    ("SONGCLIP", "otravez", 80.6, 100.0),
    # 20 · lo que aprendió Bombolín
    ("meadow", ["🎴", "📖"], "PIPO ABU LULA:happy TOTO ZUMBI", [
        L("PIPO", "¡Lo logré porque lo intenté otra vez!"),
        L("LULA", "¡Y porque nos pediste ayuda!"),
        L("ABU", "Respiraste, pediste ayuda… ¡y no te rendiste!"),
        L("TOTO", "¡Y yo me caí tres veces! ¡Ja, ja, ja!"),
        L("PIPO", "¡Gracias a ti también por gritar «otra vez»!")]),
    # 21 · ¡el álbum completo!
    ("meadow", ["📖", "🎴", "🎉"], "PIPO TOTO LULA:happy ZUMBI ABU", [
        L("PIPO", "¡Pego la última figurita! ¡Clic!"),
        L("PIPO", "¡El álbum está COMPLETO! ¡Dieciséis figuritas!"),
        L("ZUMBI", "¡Zzzí! ¡Fiesta! ¡Confeti para todos!"),
        L("LULA", "Hoy vimos un hongo rojo, una abejita amarilla…"),
        L("TOTO", "¡…un globo azul, un árbol verde y un Toto naranja!"),
        L("ABU", "¡Y un dinosaurio que no se rindió!")]),
    # 22 · cierre y anticipo del álbum nuevo
    ("meadow", ["📖"], "PIPO TOTO LULA:happy ZUMBI ABU", [
        L("PIPO", "Cuando algo te salga mal, acuérdate:"),
        L("LULA", "Respiro, pido ayuda…"),
        L("TOTO", "¡…y lo intento otra vez!"),
        L("ABU", "¿Y saben qué? ¡Mañana empieza un álbum NUEVO!"),
        L("ZUMBI", "¡Zzzí! ¿Qué figuritas habrá? ¡Sorpresa!"),
        L("PIPO", "¡Un, dos, tres, a descubrir otra vez!")]),
]

STAGE16 = {
    # 0 · gancho en primer plano: la figurita sale de la mano de Bombolín y se va volando
    0: [MU, CAM("izq"),
        *_cast(("PIPO", "frente")),
        ALBUM("PIPO", 0),
        VUELA([dict(who="PIPO", dx=0.05, dy=0.09), (0.72, 0.30), (0.95, 0.22), (1.2, 0.12)], 0, 1, demora=1.1),
        SFX("whoosh", 0), A("PIPO", "mirar_camara", 0, hasta=1), A("PIPO", "senalar", 1, hacia="cielo"), A("PIPO", "saltar_alto", 1),
        A("PIPO", "mirar_camara", 2)],
    # 1 · Bombolín le habla al niño
    1: [MU, CAM("izq"),
        *_cast(("PIPO", "frente"), ("TOTO", "derecha"), ("ZUMBI", "izquierda")),
        ALBUM("PIPO", 0),
        A("PIPO", "mirar_camara", 0), A("PIPO", "mirar_camara", 1), A("TOTO", "brazos_arriba", 2),
        A("ZUMBI", "mirar_camara", 3)],
    # 3 · ROJO: la figurita arriba del hongo
    3: [MU, CAM("der"),
        *_cast(("PIPO", "centro"), ("TOTO", (1.0, -0.4)), ("LULA", "izquierda"), ("ZUMBI", (-2.2, 0.9))),
        HONGO_G(0, mostrar=True), EN_HONGO(0), dict(mode="sparkle", who="LULA", frm=0),
        A("LULA", "senalar", 0, hacia="mushroom"), A("PIPO", "senalar", 1, hacia="mushroom"),
        A("TOTO", "brazos_arriba", 2), A("ZUMBI", "girar", 3),
        dict(mode="walk", who="PIPO", to=(2.0, -2.4), frm=4, correr=True)],
    # 4 · los saltos de Bombolín y Toto que se resbala del hongo
    4: [MU, CAM("der"),
        *_cast(("PIPO", (2.0, -2.4)), ("TOTO", (1.0, -0.4)), ("LULA", "izquierda"), ("ZUMBI", "centro")),
        HONGO_G(0, mostrar=True), EN_HONGO(0),
        A("PIPO", "saltar_alto", 0), A("LULA", "mirar_camara", 1), A("PIPO", "saltar_alto", 2),
        dict(mode="walk", who="TOTO", to=(2.6, -1.0), frm=3, correr=True), A("TOTO", "brazos_arriba", 3),
        A("TOTO", "temblar", 4), A("TOTO", "caer", 5), SFX("plop", 5), A("LULA", "saltar_alto", 6)],
    # 5 · el viento otra vez: la figurita va del hongo a la espalda de Zumbi
    5: [MU, CAM("general"),
        *_cast(("PIPO", (1.8, -2.4)), ("ZUMBI", "centro"), ("TOTO", (2.6, -1.0)), ("LULA", "izquierda")),
        HONGO_G(0, mostrar=True), EN_HONGO(0, 0),
        VUELA([SOBRE(*HONGO, HONGO_ALTO), (0.55, 0.25), dict(who="ZUMBI", dy=-0.02)], 1, 1, quieta=True, hasta=1),
        ON("figurita", "ZUMBI", 2, at=(0.5, 0.15), w=0.36, mano=False, detras=False),
        SFX("whoosh", 1), A("PIPO", "senalar", 1, hacia="cielo"), A("ZUMBI", "girar", 2),
        A("LULA", "senalar", 3, hacia="ZUMBI"), A("TOTO", "brazos_arriba", 4), A("PIPO", "brazos_arriba", 5)],
    # 6 · la persecución: Bombolín y Toto chocan; a Zumbi se le despega
    6: [MU, CAM("general"),
        *_cast(("ZUMBI", "centro"), ("PIPO", "izquierda"), ("TOTO", "derecha")),
        ON("figurita", "ZUMBI", 0, 4, at=(0.5, 0.15), w=0.36, mano=False, detras=False),
        dict(mode="walk", who="ZUMBI", to=(1.6, -2.2), frm=0),
        dict(mode="walk", who="PIPO", to=(0.2, -1.6), frm=1, correr=True),
        dict(mode="walk", who="TOTO", to=(1.4, -1.4), frm=2, correr=True),
        A("PIPO", "caer", 3), A("TOTO", "caer", 3), SFX("plop", 3), A("PIPO", "temblar", 4),
        A("ZUMBI", "girar", 5), SFX("whoosh", 5),
        VUELA([dict(who="ZUMBI"), (0.8, 0.3), (1.15, 0.15)], 5, 1)],
    # 7 · AZUL: el globo pasa volando con la figurita pegada y se va
    7: [MU, CAM("general"),
        *_cast(("PIPO", "frente"), ("TOTO", "derecha"), ("LULA", "izquierda"), ("ZUMBI", "hongos")),
        VUELA([(1.1, 0.45), (0.62, 0.36), (0.55, 0.34)], 0, 1, sp="balloon_blue", size=0.16),
        VUELA([(1.1, 0.52), (0.62, 0.43), (0.55, 0.41)], 0, 1),
        VUELA([(0.55, 0.34), (0.35, 0.18), (0.1, -0.15)], 5, 2, sp="balloon_blue", size=0.16, demora=0.3),
        VUELA([(0.55, 0.41), (0.35, 0.25), (0.1, -0.08)], 5, 2, demora=0.3),
        A("LULA", "senalar", 0, hacia="cielo"), A("PIPO", "brazos_arriba", 1), A("ZUMBI", "mirar_camara", 2),
        A("TOTO", "senalar", 3, hacia="cielo"), A("PIPO", "saltar_alto", 4), A("LULA", "temblar", 5),
        A("ZUMBI", "senalar", 6, hacia="hongos")],
    # 8 · «¡Me rindo!»
    8: [MU, CAM("izq"),
        *_cast(("PIPO", "frente"), ("LULA", "izquierda"), ("TOTO", "derecha")),
        ALBUM("PIPO", 0),
        A("PIPO", "agacharse", 0), A("PIPO", "temblar", 1), A("LULA", "agacharse", 2),
        A("TOTO", "agacharse", 3), A("PIPO", "agacharse", 4)],
    # 9 · el niño ayuda
    9: [MU, CAM("general"),
        *_cast(("LULA", "izquierda"), ("TOTO", "derecha"), ("ZUMBI", "centro"), ("PIPO", "frente")),
        ALBUM("PIPO", 0),
        A("LULA", "mirar_camara", 0), A("TOTO", "brazos_arriba", 1), A("ZUMBI", "saltar_alto", 2),
        A("PIPO", "mirar_camara", 3)],
    # 10 · Abu enseña los tres pasos
    10: [MU, CAM("general"),
         *_cast(("ABU", "centro"), ("PIPO", "frente"), ("LULA", "izquierda"), ("TOTO", "derecha"),
                ("ZUMBI", "piedras")),
         A("ABU", "mirar_camara", 0), A("ABU", "senalar", 1, hacia="PIPO"), A("ABU", "estirarse", 2),
         A("ABU", "abrazar", 3, hacia="PIPO"), A("ABU", "brazos_arriba", 4), A("ABU", "caer", 5),
         A("PIPO", "estirarse", 6), A("TOTO", "saltar_alto", 7), A("ZUMBI", "saltar_alto", 7)],
    # 12 · VERDE: Zumbi la encuentra arriba del árbol
    12: [MU, CAM("izq"),
         *_cast(("ZUMBI", "izquierda"), ("PIPO", "centro"), ("TOTO", "frente"), ("LULA", "hongos"),
                ("ABU", "derecha")),
         ARBOL_G(0, mostrar=True), *EN_ARBOL(1),
         dict(mode="walk", who="ZUMBI", to=(-2.2, -0.6), frm=0), A("ZUMBI", "saltar_alto", 0),
         A("ZUMBI", "senalar", 1, hacia="tree"), A("LULA", "mirar_camara", 2), A("TOTO", "brazos_arriba", 3),
         A("PIPO", "senalar", 4, hacia="tree"), A("ABU", "brazos_arriba", 5)],
    # 13 · Toto sacude el árbol y le cae una manzana
    13: [MU, CAM("izq"),
         *_cast(("TOTO", (-2.6, -0.4)), ("PIPO", "centro"), ("LULA", "izquierda"), ("ZUMBI", (1.6, -1.0))),
         ARBOL_G(0, mostrar=True), *EN_ARBOL(0),
         A("TOTO", "temblar", 0), SFX("boing", 1),
         VUELA([SOBRE(*ARBOL, ARBOL_ALTO * 0.7), dict(who="TOTO", dy=-0.06)], 1, 1, sp="apple", size=0.06,
               quieta=True, hasta=1),
         A("TOTO", "caer", 1), ON("apple", "TOTO", 2, 3, at=(0.5, 0.05), w=0.22, mano=False, detras=False),
         A("LULA", "saltar_alto", 2), A("PIPO", "senalar", 3, hacia="tree"), A("LULA", "mirar_camara", 4),
         A("TOTO", "temblar", 5), A("TOTO", "girar", 5)],
    # 14 · Zumbi tira del hilito del globo
    14: [MU, CAM("izq"),
         *_cast(("ZUMBI", (-2.0, -1.0)), ("PIPO", "centro"), ("TOTO", "frente"), ("ABU", "derecha")),
         ARBOL_G(0, mostrar=True), *EN_ARBOL(0),
         A("ZUMBI", "senalar", 0, hacia="tree"), A("ZUMBI", "temblar", 1), A("PIPO", "abrazar", 2, hacia="ZUMBI"),
         A("ABU", "mirar_camara", 3), A("PIPO", "brazos_arriba", 4)],
    # 15 · invitación a cantar
    15: [MU, CAM("general"),
         *_cast(("ABU", "piedras"), ("PIPO", "frente"), ("LULA", "izquierda"), ("TOTO", "derecha"),
                ("ZUMBI", "hongos")),
         ARBOL_G(0), *EN_ARBOL(0),
         A("ABU", "brazos_arriba", 0), A("PIPO", "saltar_alto", 1), A("LULA", "mirar_camara", 2)],
    # 17 · el vientito de Lula: la figurita baja y le cae a Toto en la cabeza
    17: [MU, CAM("izq"),
         *_cast(("LULA", "hongos"), ("PIPO", "centro"), ("TOTO", "frente"), ("ZUMBI", "izquierda"),
                ("ABU", "derecha")),
         ARBOL_G(0, mostrar=True), EN_ARBOL(0)[0], *EN_ARBOL(0, 1, globo=False),
         dict(mode="walk", who="LULA", to=(-3.0, 0.9), frm=1), A("LULA", "estirarse", 1),
         VUELA([SOBRE(*ARBOL, ARBOL_ALTO * 0.92, dx=0.03), (0.45, 0.35), dict(who="PIPO", dy=-0.1),
                dict(who="TOTO", dy=-0.13)], 2, 3, quieta=True),
         A("ZUMBI", "senalar", 2, hacia="tree"), A("PIPO", "brazos_arriba", 3), A("PIPO", "caer", 4),
         A("TOTO", "mirar_camara", 5), SFX("plop", 5)],
    # 18 · NARANJA: la figurita en la cabeza de Toto; Bombolín la agarra
    18: [MU, CAM("general"),
         *_cast(("TOTO", "frente"), ("PIPO", "centro"), ("LULA", "izquierda"), ("ZUMBI", "derecha")),
         VUELA([dict(who="TOTO", dy=-0.13)] * 2, 0, quieta=True, hasta=3),
         ON("figurita", "PIPO", 4, at=(0.6, 0.45), w=0.22),
         A("LULA", "senalar", 0, hacia="TOTO"), A("ZUMBI", "mirar_camara", 1), A("TOTO", "temblar", 2),
         dict(mode="walk", who="PIPO", to=(-0.1, -2.3), frm=3), A("PIPO", "brazos_arriba", 4), SFX("tada", 4),
         dict(mode="sparkle", who="PIPO", frm=4), A("TOTO", "saltar_alto", 5), A("ZUMBI", "saltar_alto", 5)],
    # 20 · lo que aprendió
    20: [MU, CAM("general"),
         *_cast(("PIPO", "frente"), ("ABU", "derecha"), ("LULA", "izquierda"), ("TOTO", "centro"),
                ("ZUMBI", "piedras")),
         ON("figurita", "PIPO", 0, at=(0.6, 0.45), w=0.22),
         A("PIPO", "brazos_arriba", 0), A("LULA", "abrazar", 1, hacia="PIPO"), A("ABU", "brazos_arriba", 2),
         A("TOTO", "caer", 3), A("PIPO", "mirar_camara", 4)],
    # 21 · el álbum completo, con confeti
    21: [MU, CAM("izq"),
         *_cast(("PIPO", "frente"), ("TOTO", "derecha"), ("LULA", "hongos"), ("ZUMBI", "izquierda"),
                ("ABU", "piedras")),
         ALBUM("PIPO", 0), ON("figurita", "PIPO", 0, 0, at=(0.6, 0.45), w=0.22), SFX("clic", 0, at="fin"),
         SFX("tada", 1), dict(mode="sparkle", who="PIPO", frm=1), A("PIPO", "brazos_arriba", 1),
         dict(sp="confetti", em="•", mode="sky", x=0.5, y=0.2, size=0.3, frm=2), A("ZUMBI", "girar", 2),
         A("LULA", "brazos_arriba", 3), A("TOTO", "saltar_alto", 4), A("ABU", "abrazar", 5, hacia="PIPO")],
    # 22 · cierre
    22: [MU, CAM("general"),
         *_cast(("PIPO", "frente"), ("TOTO", "derecha"), ("LULA", "izquierda"), ("ZUMBI", "centro"),
                ("ABU", "piedras")),
         ALBUM("PIPO", 0),
         A("PIPO", "mirar_camara", 0), A("LULA", "estirarse", 1), A("TOTO", "brazos_arriba", 2),
         A("ABU", "mirar_camara", 3), A("ZUMBI", "saltar_alto", 4), A("PIPO", "brazos_arriba", 5)],
}

# --- dos escenas más (el primer render duró 9:32 y el mínimo es 10 min): se insertan sin estirar las demás ---
_A = ("meadow", ["🎈", "🍃"], "TOTO PIPO LULA:happy ZUMBI", [
    L("TOTO", "¡Yo atrapo el globo! ¡Corro, corro, corro!"),
    L("TOTO", "¡Uy! ¡No miro! ¡Pum! ¡Me caigo en el arbusto!"),
    L("ZUMBI", "¡Zzzí! ¡Toto está lleno de hojas!"),
    L("TOTO", "¡Uy, uy, uy! ¡Tengo hojas en la nariz!"),
    L("LULA", "¡Ja, ja, ja! ¡Pareces un arbolito naranja!"),
    L("PIPO", "¡Pero el globo ya está muy lejos!")])
_A_ST = [MU, CAM("general"),
         *_cast(("TOTO", "centro"), ("PIPO", "frente"), ("LULA", "derecha"), ("ZUMBI", "piedras")),
         dict(mode="walk", who="TOTO", to=(-3.2, -0.6), frm=0, correr=True), A("TOTO", "caer", 1), SFX("plop", 1),
         ON("leaves", "TOTO", 1, at=(0.5, 0.2), w=0.5, mano=False, detras=False),
         A("ZUMBI", "senalar", 2, hacia="TOTO"), A("TOTO", "temblar", 3), A("LULA", "saltar_alto", 4),
         A("PIPO", "senalar", 5, hacia="cielo")]
_B = ("meadow", ["🌳", "🎈"], "PIPO TOTO LULA:happy ABU", [
    L("PIPO", "¡Ya sé! ¡Me estiro como una jirafa!"),
    L("PIPO", "¡Me estiro… me estiro… me estiro!"),
    L("PIPO", "¡Ay! ¡Me caigo de cola! ¡Pum!"),
    L("LULA", "¡Ayúdalo! Grita: ¡Otra vez, Bombolín!"),
    L("TOTO", "¡Otra vez, Bombolín!"),
    L("PIPO", "¡Gracias! Respiro… y lo intento otra vez."),
    L("ABU", "¡Así se hace! Solito no llegas… ¡pero juntos sí!")])
_B_ST = [MU, CAM("general"),
         *_cast(("PIPO", (-2.5, -0.8)), ("TOTO", "frente"), ("LULA", "piedras"), ("ABU", "derecha")),
         ARBOL_G(0, mostrar=True), *EN_ARBOL(0),
         A("PIPO", "estirarse", 0), A("PIPO", "estirarse", 1), A("PIPO", "caer", 2),
         SFX("plop", 2), A("LULA", "mirar_camara", 3), A("TOTO", "brazos_arriba", 4), A("PIPO", "estirarse", 5),
         A("ABU", "abrazar", 6, hacia="PIPO")]
S16.insert(8, _A)    # después del globo que se va
S16.insert(16, _B)   # después de que Zumbi tira del hilito (la 14 original)
STAGE16 = {k + (k >= 8) + (k >= 15): v for k, v in STAGE16.items()}
STAGE16[8], STAGE16[16] = _A_ST, _B_ST

# los lugares cercanos del jardín (planta13.LUG13) en todas las escenas (todo pasa en el jardín)
for _k, _v in STAGE16.items():
    if isinstance(S16[_k], tuple) and S16[_k][0] == "meadow":
        lug13(_v)

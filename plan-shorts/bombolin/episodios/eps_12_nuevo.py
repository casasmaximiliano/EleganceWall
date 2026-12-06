"""Día 12 (lunes 7/12): «¡Toto no quiere ordenar!» — historia larga y 100 % original, del subnicho «emociones y
rutinas»: ordenar el cuarto (y la emoción de sentir que algo es «demasiado» → una cosa a la vez).

Retención (reglas del 5/12 y del 6/12):
- gancho de acción en plano cercano: Toto abre el ropero y le cae una montaña de juguetes encima;
- en los primeros 30 s, el ESTRIBILLO de la canción nueva («guardar») bailado (("SONGCLIP", id, a, b));
- Bombolín le habla al niño en los primeros 10 s, sin pausas: toda pregunta se contesta enseguida;
- misión con contador en pantalla: 3 estrellas de orden (juguetes al baúl, ropa al ropero, libros a la repisa);
  cada estrella se VE en la escena y los personajes invitan a buscarla; después vuelve el estribillo (8 s);
- la promesa del título (¿dónde está la cometa de Toto?) se cumple al FINAL: aparece cuando todo está ordenado;
- un giro cada 60–90 s (avalancha, truco de la cama, ruido debajo de la cama, pijama en la cabeza, el calcetín que
  habla, la torre de libros) y humor físico de Toto cada minuto;
- la canción entera cerca de la mitad; todo lo que se dice se ve (acciones y objetos 3D).
"""

MU = dict(mode="mundo")


def L(sp, es):
    return (sp, es, es)


def A(who, que, frm, **kw):
    return dict(mode="accion", who=who, que=que, frm=frm, **kw)


def SFX(name, frm, at="inicio"):
    return dict(mode="sfx", name=name, frm=frm, at=at)


def STAR_UP(frm):
    return dict(mode="mision", accion="sumar", frm=frm, at="fin")


def CAM(vista, frm=0, **kw):
    return dict(mode="cam", vista=vista, frm=frm, **kw)


def _cast(*pares):
    return [dict(mode="pos", who=w, at=a) for w, a in pares]


def G(sp, at, alto, frm=0, hasta=None, **kw):
    """objeto apoyado en el piso del cuarto (at = lugar o (x, y) del mundo)"""
    d = dict(sp=sp, em="•", mode="ground", at=at, alto=alto, frm=frm, **kw)
    if hasta is not None:
        d["hasta"] = hasta
    return d


def ON(sp, who, frm, hasta=None, at=(0.45, 0.55), w=0.32, **kw):
    """objeto que el personaje lleva en la mano"""
    d = dict(sp=sp, em="•", mode="on", who=who, at=at, w=w, frm=frm, **kw)
    if hasta is not None:
        d["hasta"] = hasta
    return d


# el lío del cuarto: dónde está cada cosa tirada en el piso
JUGUETES = [("car", (-1.9, -0.2), 0.45), ("teddy", (2.3, 0.7), 0.75), ("dice", (-0.9, 3.3), 0.45),
            ("guitar", (3.4, -1.0), 0.95)]
ROPA = [("sock", (2.9, 2.7), 0.35), ("scarf", (-3.1, 2.3), 0.3), ("pajamas", (0.7, 4.1), 0.5)]
LIBROS = [("book", (1.3, -1.2), 0.32), ("book", (-2.6, 1.0), 0.32)]
ZAPATO = ("sneakers", (-2.3, -1.6), 0.42)


def lio(juguetes=True, ropa=True, libros=True, zapato=False, mostrar=False):
    out = []
    for on, grupo in ((juguetes, JUGUETES), (ropa, ROPA), (libros, LIBROS)):
        if on:
            out += [G(sp, at, alto, mostrar=mostrar) for sp, at, alto in grupo]
    if zapato:
        out.append(G(ZAPATO[0], ZAPATO[1], ZAPATO[2]))
    return out


S12 = [
    # 0 · GANCHO: abre el ropero y le cae una montaña de juguetes encima (plano cercano)
    ("room", ["🧸", "🚗"], "TOTO PIPO", [
        L("TOTO", "¡Abro el ropero y… uy, uy, uyyy!"),
        L("TOTO", "¡Pum! ¡Me cayó una montaña de juguetes encima!"),
        L("TOTO", "¿Y mi cometa? ¡No encuentro mi cometa!")]),
    # 1 · Bombolín le habla al niño y arranca la canción (estribillo bailado antes de los 30 s)
    ("room", ["🧸"], "PIPO TOTO", [
        L("PIPO", "¡Hola! ¡Soy Bombolín! ¡Mira el cuarto de Toto!"),
        L("TOTO", "¡Mi cometa se perdió en este lío!"),
        L("PIPO", "¡Vamos a ordenar y a buscarla! ¡Canta conmigo!")]),
    ("SONGCLIP", "guardar", 0.0, 15.4),
    # 2 · Toto no quiere ordenar: salta en la montaña y se resbala con el autito
    ("room", ["🚗"], "PIPO TOTO LULA:calm", [
        L("TOTO", "¿Ordenar? ¡Nooo! ¡Ordenar es aburrido!"),
        L("TOTO", "Yo busco mi cometa a mi manera… ¡saltando!"),
        L("TOTO", "¡Boing, boing! ¡Uy, uy, uy! ¡Me resbalé con el autito!"),
        L("PIPO", "¡Ja, ja! ¿Ves, Toto? ¡Así no se encuentra nada!"),
        L("LULA", "¡Y te puedes lastimar! ¡Me pongo grisecita de la preocupación!")]),
    # 3 · llega Abu Tortu con la misión de las tres estrellas de orden
    ("room", ["⭐"], "PIPO TOTO LULA:calm ABU", [
        L("ABU", "¡Uy! ¿Qué pasó aquí? ¡Parece que pasó un huracán!"),
        L("TOTO", "Abu, perdí mi cometa. ¡Y hay demasiadas cosas!"),
        L("ABU", "Les propongo una misión: juntar tres estrellas de orden."),
        L("ABU", "La primera: los juguetes, al baúl."),
        L("ABU", "La segunda: la ropa, al ropero."),
        L("ABU", "Y la tercera: los libros, a la repisa."),
        L("ABU", "Cada vez que terminen una, aparece una estrella. ¡Hay que encontrarla!"),
        L("ABU", "¡Miren arriba! Ahí vamos a guardar las estrellas."),
        L("ABU", "Y cuando todo esté en su lugar… ¡seguro aparece la cometa!")]),
    # 4 · el truco de Toto: esconder todo debajo de la cama (no vale)
    ("room", ["🛏"], "PIPO TOTO LULA:happy ABU", [
        L("TOTO", "¡Ya sé! ¡Un truco rapidísimo! ¡Todo debajo de la cama!"),
        L("TOTO", "¡Empujo, empujo… y listo! ¡Cuarto ordenado!"),
        L("ABU", "Mmm… Toto, ¿y cómo vas a encontrar las cosas ahí abajo?"),
        L("TOTO", "¡Uy! ¡Es verdad! ¡Ahí abajo también puede estar mi cometa!"),
        L("LULA", "¡Ja, ja! ¡Esconder no es ordenar, Toto!"),
        L("TOTO", "Está bien… ¡lo saco todo otra vez!")]),
    # 5 · ¡es demasiado! una cosa a la vez (la emoción del día)
    ("room", ["🐜"], "PIPO TOTO LULA:sad ZUMBI ABU", [
        L("TOTO", "Pero son muchísimas cosas… ¡No puedo! ¡Es demasiado!"),
        L("LULA", "Yo también me pongo grisecita cuando algo parece muy grande."),
        L("ABU", "Cuando algo es muy grande, se hace de a poquito. Una cosa a la vez."),
        L("ZUMBI", "¡Zzzí! ¡Llegué! ¡Yo ayudo! ¡Soy la abejita más rápida!"),
        L("PIPO", "¡Una cosa a la vez! ¡Agáchate conmigo y levanta una cosa! ¡Así!"),
        L("TOTO", "Una cosa a la vez… ¡eso sí puedo!")]),
    # 6 · ESTRELLA 1: los juguetes al baúl (carrera de guardar)
    ("room", ["🧸", "🚗"], "PIPO TOTO LULA:happy ZUMBI", [
        L("PIPO", "¡Primera estrella: los juguetes al baúl!"),
        L("ZUMBI", "¡Zzzí! ¡Hagamos una carrera! ¿Quién guarda más rápido?"),
        L("TOTO", "¡El autito, al baúl! ¡Brum, brum!"),
        L("PIPO", "¡El osito, al baúl! ¡Adentro, osito!"),
        L("LULA", "¡Los bloques, al baúl!"),
        L("TOTO", "¡Y la guitarra! ¡Tlin, tlin… al baúl!"),
        L("TOTO", "¡Uy, uy, uy! ¡Me metí yo también en el baúl!"),
        L("PIPO", "¡Toto! ¡Tú no eres un juguete! ¡Ja, ja!")]),
    # 7 · aparece la primera estrella (los personajes invitan a buscarla)
    ("room", ["⭐"], "PIPO TOTO LULA:happy ZUMBI", [
        L("LULA", "¡Miren! ¡Algo brilla arriba del baúl!"),
        L("PIPO", "¿Tú la ves? ¡Ahí, sobre el baúl! ¡La primera estrella de orden!")]),
    ("SONGCLIP", "guardar", 0.0, 8.6),
    # 8 · giro: un ruido debajo de la cama
    ("room", ["🛏", "❓"], "PIPO TOTO LULA:sad ZUMBI", [
        L("ZUMBI", "¡Shhh! ¿Escucharon eso? ¡Algo hace ruido debajo de la cama!"),
        L("LULA", "¿Será un monstruo? ¡Estoy temblando!"),
        L("TOTO", "¡Yo soy el único monstruo de este cuarto! ¡Voy a mirar!"),
        L("PIPO", "Contamos juntos para ser valientes. ¡Uno, dos y tres!"),
        L("TOTO", "¡Ja! ¡Era un autito que se prendió solo! ¡Brum, brum!"),
        L("LULA", "¡Uf! ¡Ya no tengo miedo!"),
        L("TOTO", "Y miren… ¡mi zapato perdido! Pero la cometa no está.")]),
    # 9 · rápido: ¿dónde va? (juego de preguntas que se contestan enseguida)
    ("room", ["🧦", "📖"], "PIPO TOTO LULA:happy ZUMBI", [
        L("ZUMBI", "¡Zzzí! ¡Juego rápido! ¿Dónde va el autito?"),
        L("PIPO", "¡Al baúl! ¡Ya está guardado!"),
        L("ZUMBI", "¿Y los calcetines?"),
        L("LULA", "¡Al ropero!"),
        L("ZUMBI", "¿Y los libros?"),
        L("TOTO", "¡A la repisa! ¡Me lo sé, me lo sé!")]),
    # 10 · ESTRELLA 2: la ropa al ropero (Lula sopla fuerte: el pijama en la cabeza de Toto)
    ("room", ["👕", "🧦"], "PIPO TOTO LULA:happy ZUMBI", [
        L("PIPO", "¡Segunda estrella: la ropa al ropero!"),
        L("TOTO", "¡Ropa por todos lados! ¡La bufanda, el pijama, el calcetín!"),
        L("LULA", "¡Yo ayudo! ¡Soplo y la ropa vuela! ¡Fuuuuu!"),
        L("LULA", "¡Uy! ¡Soplé muy fuerte! ¡El pijama cayó en la cabeza de Toto!"),
        L("TOTO", "¿Quién apagó la luz? ¡No veo nada!"),
        L("PIPO", "¡Ja, ja, ja! ¡Toto, tienes el pijama en la cabeza!")]),
    # 11 · doblar la ropa y guardarla
    ("room", ["👕"], "PIPO TOTO LULA:happy ZUMBI", [
        L("PIPO", "Doblamos el pijama así: una mitad… y otra mitad. ¡Dóblalo conmigo!"),
        L("TOTO", "¡La bufanda la enrollo como un caracol!"),
        L("ZUMBI", "¡Zzzí! ¡Y el calcetín busca a su amigo! ¡Van de a dos!"),
        L("TOTO", "¡Todo al ropero! ¡Pum! ¡Cerrado!"),
        L("ZUMBI", "¡Miren! ¡Algo brilla junto al ropero!"),
        L("PIPO", "¿La encontraste? ¡Ahí está! ¡La segunda estrella de orden!")]),
    ("SONGCLIP", "guardar", 0.0, 8.6),
    # 12 · giro: el calcetín que habla (Zumbi se metió adentro)
    ("room", ["🧦"], "PIPO TOTO LULA:calm ZUMBI", [
        L("LULA", "Esperen… ¿y Zumbi? ¿Dónde está Zumbi?"),
        L("ZUMBI", "¡Zzzí! ¡Aquí! ¡Sáquenme de aquí!"),
        L("TOTO", "¡Uy, uy, uy! ¡Un calcetín que habla!"),
        L("PIPO", "¡Ja, ja! ¡Es Zumbi! ¡Se metió en el calcetín que faltaba!"),
        L("ZUMBI", "¡Uf! ¡Ahora sí: el calcetín, con su amigo, al ropero!")]),
    # 13 · Toto quiere dejar todo para mañana: ¡a cantar!
    ("room", ["🎵"], "PIPO TOTO LULA:happy ZUMBI ABU", [
        L("TOTO", "¡Uf! Estoy cansado. ¿Y si dejamos el resto para mañana?"),
        L("TOTO", "Me acuesto en la alfombra… cinco minutitos… Zzzz…"),
        L("ZUMBI", "¡Zzzí! ¡Toto, despierta! ¡Bzzz, bzzz en tu oreja!"),
        L("TOTO", "¡Uy! ¡Estoy despierto, estoy despierto!"),
        L("PIPO", "¡Falta solo una estrella, Toto! ¡Tú puedes!"),
        L("ABU", "Cuando cantamos, ordenar es mucho más divertido."),
        L("PIPO", "¡Todos a cantar la canción de ordenar! ¡Tú también!")]),
    ("SONG", "guardar"),
    # 14 · ESTRELLA 3: los libros a la repisa, con el reloj de arena
    ("room", ["📖", "⏳"], "PIPO TOTO LULA:happy ZUMBI ABU", [
        L("ABU", "Última estrella: los libros a la repisa. ¡Con el reloj de arena!"),
        L("ABU", "Antes de que caiga toda la arena… ¡a guardar!"),
        L("TOTO", "¡Yo llevo todos los libros juntos! ¡Una torre gigante!"),
        L("TOTO", "¡Uy, uy, uyyy! ¡Pum! ¡Se cayó la torre!"),
        L("LULA", "¡De a uno, Toto! ¡Una cosa a la vez, como dijo Abu!"),
        L("TOTO", "¡Es verdad! Un libro… otro libro… ¡qué fácil!")]),
    # 15 · contar los libros y la tercera estrella
    ("room", ["📖", "⭐"], "PIPO TOTO LULA:happy ZUMBI ABU", [
        L("PIPO", "¡Cuenta los libros conmigo! Uno, dos, tres, cuatro… ¡y cinco!"),
        L("ZUMBI", "¡Zzzí! ¡Se acabó la arena y terminamos justo a tiempo!"),
        L("LULA", "¡Miren la repisa! ¡Algo brilla!"),
        L("PIPO", "¿La ves tú también? ¡La tercera estrella de orden!")]),
    ("SONGCLIP", "guardar", 0.0, 8.6),
    # 16 · todo ordenado… pero la cometa no aparece
    ("room", ["🏠"], "PIPO TOTO LULA:sad ZUMBI ABU", [
        L("PIPO", "¡Miren el cuarto! ¡Todo ordenado!"),
        L("TOTO", "Sí… pero mi cometa no apareció."),
        L("LULA", "¡Oh, no! Me pongo grisecita otra vez."),
        L("PIPO", "¡Busquemos juntos! ¿Estará en el baúl? ¡No, ahí no está!"),
        L("TOTO", "¿Y en el ropero? ¡Tampoco!"),
        L("ABU", "Ahora que el piso está libre… miren bien todo el cuarto."),
        L("ZUMBI", "¡Zzzí! ¡Detrás del puf asoma una colita de colores!")]),
    # 17 · ¡la cometa! (la promesa del título, al final)
    ("room", ["🪁"], "PIPO TOTO LULA:happy ZUMBI ABU", [
        L("TOTO", "¡Es la colita de mi cometa! ¡Estaba detrás del puf!"),
        L("TOTO", "¡La encontré! ¡La encontré!"),
        L("PIPO", "¿La viste tú también? ¡Ahí estaba!"),
        L("ABU", "¿Ven? Cuando todo está en su lugar, es fácil encontrar las cosas."),
        L("TOTO", "¡Ordenar no es aburrido! ¡Es un juego!")]),
    # 18 · ¡a volar la cometa! (Lula sopla el viento)
    ("meadow", ["🪁", "🌬"], "PIPO TOTO LULA:happy ZUMBI", [
        L("TOTO", "¡Al jardín! ¡A volar la cometa!"),
        L("LULA", "¡Yo soplo el viento! ¡Fuuuuu!"),
        L("PIPO", "¡Sube, sube, cometa! ¡Mira qué alto!"),
        L("TOTO", "¡Corro con la cometa! ¡Corro, corro…!"),
        L("TOTO", "¡Uy, uy, uy! ¡Pum! ¡Pero la cometa sigue volando!"),
        L("ZUMBI", "¡Zzzí! ¡Vuela más alto que yo!"),
        L("PIPO", "¡Salta conmigo para tocar la cometa! ¡Boing, boing!"),
        L("LULA", "¡Me pongo rosita de la alegría!")]),
    # 19 · cierre: al niño y lo que sigue
    ("meadow", ["⭐"], "PIPO TOTO LULA:happy ABU", [
        L("ABU", "¿Y tú? ¿Ordenas tus juguetes hoy? Una cosa a la vez."),
        L("TOTO", "¡Y cantando es más divertido!"),
        L("PIPO", "¡Cada cosa en su lugar! ¡Y mañana, una aventura nueva!")]),
]


# índices de S12 → puesta en escena (los elementos ("SONG"/"SONGCLIP", ...) también cuentan)
STAGE12 = {
    # 0 · gancho: plano cercano del ropero, los juguetes le caen encima
    0: [MU, CAM("der"),
        *_cast(("TOTO", "ropero"), ("PIPO", "derecha")),
        A("TOTO", "caer", 1), SFX("plop", 1),
        G("teddy", (7.0, -0.6), 0.75, frm=1, mostrar=True), G("car", (7.6, -2.3), 0.45, frm=1, mostrar=True),
        G("dice", (6.4, -1.9), 0.45, frm=1), G("guitar", (8.3, -2.6), 0.95, frm=1),
        A("TOTO", "senalar", 2, hacia="cielo")],
    1: [MU, CAM("general"),
        *_cast(("PIPO", "frente"), ("TOTO", "derecha")),
        *lio(),
        A("PIPO", "mirar_camara", 0), A("TOTO", "temblar", 1), A("PIPO", "brazos_arriba", 2)],
    3: [MU, CAM("general"),
        *_cast(("TOTO", "alfombra"), ("PIPO", "izquierda"), ("LULA", "derecha")),
        *lio(),
        A("TOTO", "saltar_alto", 1), A("TOTO", "saltar_alto", 2), A("TOTO", "caer", 2), SFX("plop", 2, at="mitad"),
        A("PIPO", "senalar", 3, hacia="TOTO"), A("LULA", "temblar", 4)],
    4: [MU, CAM("general"),
        *_cast(("ABU", "puerta"), ("TOTO", "derecha"), ("PIPO", "izquierda"), ("LULA", "fondo")),
        *lio(),
        dict(mode="walk", who="ABU", to="frente", frm=0),
        A("ABU", "senalar", 3, hacia="baul"), A("ABU", "senalar", 4, hacia="ropero"),
        A("ABU", "senalar", 5, hacia="repisa"),
        dict(mode="mision", accion="mostrar", total=3, frm=7), A("ABU", "senalar", 7, hacia="cielo")],
    5: [MU, CAM("detalle"),
        *_cast(("TOTO", "costado_cama"), ("PIPO", "centro"), ("LULA", "alfombra"), ("ABU", "derecha")),
        *lio(),
        ON("teddy", "TOTO", 0, 1), A("TOTO", "agacharse", 1), A("TOTO", "senalar", 3, hacia="cama"),
        A("LULA", "senalar", 4, hacia="TOTO"), A("TOTO", "agacharse", 5)],
    6: [MU, CAM("general"),
        *_cast(("TOTO", "centro"), ("LULA", "izquierda"), ("ABU", "derecha"), ("PIPO", "frente"), ("ZUMBI", "puerta")),
        *lio(),
        A("TOTO", "temblar", 0), A("LULA", "abrazar", 1, hacia="TOTO"),
        dict(mode="walk", who="ZUMBI", to="alfombra", frm=3),
        A("PIPO", "mirar_camara", 4), A("PIPO", "agacharse", 4), A("TOTO", "brazos_arriba", 5)],
    7: [MU, CAM("izq"),
        *_cast(("TOTO", "centro"), ("PIPO", "alfombra"), ("LULA", "mesita"), ("ZUMBI", "izquierda")),
        G("car", (-1.9, -0.2), 0.45, hasta=1), G("teddy", (2.3, 0.7), 0.75, hasta=2),
        G("dice", (-0.9, 3.3), 0.45, hasta=3), G("guitar", (3.4, -1.0), 0.95, hasta=4),
        *[G(sp, at, alto) for sp, at, alto in ROPA + LIBROS],
        ON("car", "TOTO", 2, 2), dict(mode="walk", who="TOTO", to="baul", frm=2, correr=True),
        ON("teddy", "PIPO", 3, 3), dict(mode="walk", who="PIPO", to="juguetes", frm=3),
        ON("dice", "LULA", 4, 4, w=0.4), dict(mode="walk", who="LULA", to="baul", frm=4),
        ON("guitar", "TOTO", 5, 5, w=0.45), A("TOTO", "esconderse", 6, hacia="baul"),
        A("PIPO", "senalar", 7, hacia="TOTO")],
    8: [MU, CAM("izq"),
        *_cast(("PIPO", "puf"), ("TOTO", "alfombra"), ("LULA", "mesita"), ("ZUMBI", "izquierda")),
        *lio(juguetes=False),
        dict(sp="star", em="⭐", mode="ground", at="baul", alto=1.0, frm=0, hasta=1, mostrar=True),
        A("LULA", "senalar", 0, hacia="star"), A("PIPO", "mirar_camara", 1), A("PIPO", "senalar", 1, hacia="star"),
        STAR_UP(1)],
    10: [MU, CAM("detalle"),
         *_cast(("TOTO", "costado_cama"), ("PIPO", "centro"), ("LULA", "alfombra"), ("ZUMBI", "derecha")),
         *lio(juguetes=False),
         SFX("suspenso", 0), A("ZUMBI", "senalar", 0, hacia="cama"), A("LULA", "temblar", 1),
         A("PIPO", "mirar_camara", 3), A("TOTO", "agacharse", 3),
         ON("car", "TOTO", 4, 4), ON("sneakers", "TOTO", 6, 6, w=0.36), A("LULA", "brazos_arriba", 5)],
    11: [MU, CAM("general"),
         *_cast(("ZUMBI", "frente"), ("PIPO", "izquierda"), ("LULA", "centro"), ("TOTO", "derecha")),
         *lio(juguetes=False, zapato=True),
         A("PIPO", "senalar", 1, hacia="baul"), A("LULA", "senalar", 3, hacia="ropero"),
         A("TOTO", "senalar", 5, hacia="repisa"), A("TOTO", "brazos_arriba", 5)],
    12: [MU, CAM("der"),
         *_cast(("PIPO", "derecha"), ("TOTO", "centro"), ("LULA", "alfombra"), ("ZUMBI", "frente")),
         *lio(juguetes=False, zapato=True),
         A("TOTO", "senalar", 1, hacia="scarf"),
         A("LULA", "brazos_arriba", 2), dict(sp="wind", em="🌬", mode="on", who="LULA", at=(0.75, 0.4), w=0.5, frm=2, hasta=3),
         dict(sp="pajamas", em="👕", mode="on", who="TOTO", at=(0.0, 0.05), w=0.7, frm=3, hasta=5, mano=False,
              detras=False),
         A("TOTO", "temblar", 4), A("PIPO", "senalar", 5, hacia="TOTO")],
    13: [MU, CAM("der"),
         *_cast(("PIPO", "derecha"), ("TOTO", "centro"), ("LULA", "alfombra"), ("ZUMBI", "frente")),
         G("pajamas", (0.7, 4.1), 0.5, hasta=0), G("scarf", (-3.1, 2.3), 0.3, hasta=1),
         G("sock", (2.9, 2.7), 0.35, hasta=2),
         *[G(sp, at, alto) for sp, at, alto in LIBROS], G(*ZAPATO),
         ON("pajamas", "PIPO", 0, 0, w=0.45), A("PIPO", "mirar_camara", 0),
         ON("scarf", "TOTO", 1, 3, w=0.4), ON("sock", "ZUMBI", 2, 2, w=0.5),
         dict(mode="walk", who="TOTO", to="ropero", frm=3, correr=True),
         dict(sp="star", em="⭐", mode="ground", at="ropero", alto=1.0, frm=4, hasta=5, mostrar=True),
         A("ZUMBI", "senalar", 4, hacia="star"), A("PIPO", "mirar_camara", 5), STAR_UP(5)],
    15: [MU, CAM("general"),
         *_cast(("PIPO", "izquierda"), ("TOTO", "derecha"), ("LULA", "centro"), ("ZUMBI", "frente")),
         *[G(sp, at, alto) for sp, at, alto in LIBROS], G(*ZAPATO),
         dict(sp="sock", em="🧦", mode="on", who="ZUMBI", at=(0.0, 0.35), w=1.1, frm=0, hasta=3, mano=False, detras=False),
         A("ZUMBI", "temblar", 1, hasta=2), A("TOTO", "saltar_alto", 2), A("PIPO", "senalar", 3, hacia="ZUMBI"),
         ON("sock", "ZUMBI", 4, w=0.5), dict(mode="walk", who="ZUMBI", to="ropero", frm=4)],
    16: [MU, CAM("general"),
         *_cast(("TOTO", "alfombra"), ("PIPO", "frente"), ("ABU", "derecha"), ("LULA", "izquierda"), ("ZUMBI", "mesita")),
         *[G(sp, at, alto) for sp, at, alto in LIBROS], G(*ZAPATO),
         A("TOTO", "estirarse", 0), A("TOTO", "dormir", 1), dict(mode="walk", who="ZUMBI", to="centro", frm=2),
         A("TOTO", "saltar_alto", 3), A("PIPO", "brazos_arriba", 4), A("PIPO", "mirar_camara", 6)],
    18: [MU, CAM("izq"),
         *_cast(("ABU", "alfombra"), ("TOTO", "centro"), ("PIPO", "izquierda"), ("LULA", "mesita"), ("ZUMBI", "frente")),
         G(*ZAPATO),
         dict(sp="hourglass", em="⏳", mode="ground", at=(-1.2, 0.6), alto=0.6, frm=0, mostrar=True),
         ON("book", "TOTO", 2, 3, at=(0.45, 0.3), w=0.4), A("TOTO", "caer", 3), SFX("plop", 3, at="mitad"),
         G("book", (0.6, -0.4), 0.32, frm=3, hasta=5), G("book", (1.4, 0.3), 0.32, frm=3, hasta=5),
         A("LULA", "senalar", 4, hacia="TOTO"),
         ON("book", "TOTO", 5, w=0.3), dict(mode="walk", who="TOTO", to="repisa", frm=5)],
    19: [MU, CAM("izq"),
         *_cast(("PIPO", "puf"), ("TOTO", "repisa"), ("LULA", "mesita"), ("ZUMBI", "alfombra"), ("ABU", "centro")),
         G(*ZAPATO),
         dict(sp="hourglass", em="⏳", mode="ground", at=(-1.2, 0.6), alto=0.6, frm=0, hasta=1),
         A("PIPO", "mirar_camara", 0), ON("book", "PIPO", 0, 0, w=0.3),
         dict(sp="book", em="📖", mode="orbit", who="PIPO", n=5, frm=0, hasta=0, size=0.05),
         A("ZUMBI", "brazos_arriba", 1),
         dict(sp="star", em="⭐", mode="ground", at="repisa", alto=1.2, frm=2, hasta=3, mostrar=True),
         A("LULA", "senalar", 2, hacia="star"), A("PIPO", "senalar", 3, hacia="star"), STAR_UP(3)],
    21: [MU, CAM("general"),
         *_cast(("PIPO", "frente"), ("TOTO", "centro"), ("LULA", "derecha"), ("ZUMBI", "alfombra"), ("ABU", "izquierda")),
         G(*ZAPATO),
         A("PIPO", "brazos_arriba", 0), A("LULA", "temblar", 2),
         dict(mode="walk", who="PIPO", to="baul", frm=3), dict(mode="walk", who="TOTO", to="ropero", frm=4),
         A("ABU", "senalar", 5, hacia="puf"),
         dict(mode="walk", who="ZUMBI", to="puf", frm=6), A("ZUMBI", "senalar", 6, hacia="puf"),
         dict(sp="kite", em="🪁", mode="ground", at="detras_puf", alto=1.2, frm=6, mostrar=True)],
    22: [MU, CAM("izq"),
         *_cast(("TOTO", "puf"), ("PIPO", "alfombra"), ("LULA", "mesita"), ("ZUMBI", "centro"), ("ABU", "frente")),
         G(*ZAPATO),
         dict(sp="kite", em="🪁", mode="ground", at="detras_puf", alto=1.2, frm=0, hasta=0, mostrar=True),
         ON("kite", "TOTO", 1, w=0.6, at=(0.4, 0.35)), A("TOTO", "brazos_arriba", 1), A("TOTO", "girar", 1),
         A("PIPO", "mirar_camara", 2), A("TOTO", "brazos_arriba", 4)],
    23: [MU, CAM("general"),
         *_cast(("TOTO", "centro"), ("LULA", "izquierda"), ("PIPO", "frente"), ("ZUMBI", "derecha")),
         ON("kite", "TOTO", 0, 0, w=0.6, at=(0.4, 0.35)),
         dict(sp="kite", em="🪁", mode="sky", x=0.62, y=0.2, size=0.2, frm=1),
         dict(sp="wind", em="🌬", mode="on", who="LULA", at=(0.75, 0.4), w=0.5, frm=1, hasta=1),
         A("LULA", "brazos_arriba", 1), A("PIPO", "senalar", 2, hacia="cielo"), A("TOTO", "brazos_arriba", 2),
         dict(mode="walk", who="TOTO", to="izquierda", frm=3, correr=True), A("TOTO", "caer", 4),
         A("ZUMBI", "senalar", 5, hacia="cielo"), A("PIPO", "mirar_camara", 6), A("PIPO", "saltar_alto", 6),
         A("LULA", "brazos_arriba", 7)],
    24: [MU, CAM("general"),
         *_cast(("ABU", "centro"), ("TOTO", "derecha"), ("PIPO", "frente"), ("LULA", "izquierda")),
         dict(sp="kite", em="🪁", mode="sky", x=0.7, y=0.18, size=0.18),
         A("ABU", "mirar_camara", 0), A("TOTO", "brazos_arriba", 1), A("PIPO", "mirar_camara", 2),
         A("PIPO", "brazos_arriba", 2)],
}


# ---- correcciones después de la hoja de control (6/12) ----
# Lula dice que se pone grisecita: que se vea gris
S12[3] = (S12[3][0], S12[3][1], "PIPO TOTO LULA:sad", S12[3][3])
# el truco de la cama: plano general, Toto junto a la cama; los juguetes desaparecen debajo y vuelven a salir
_todo = JUGUETES + ROPA + LIBROS
STAGE12[5] = [MU, CAM("general"),
              *_cast(("TOTO", "derecha"), ("PIPO", "centro"), ("LULA", "izquierda"), ("ABU", "frente")),
              *[G(sp, at, alto, hasta=0) for sp, at, alto in _todo],
              *[G(sp, at, alto, frm=5) for sp, at, alto in _todo],
              ON("teddy", "TOTO", 0, 1), A("TOTO", "agacharse", 1), A("TOTO", "senalar", 3, hacia="cama"),
              A("LULA", "senalar", 4, hacia="TOTO"), A("TOTO", "agacharse", 5)]
# el ruido debajo de la cama: plano general, Toto adelante junto a la cama
for _it in STAGE12[10]:
    if _it.get("mode") == "cam":
        _it["vista"] = "general"
    if _it.get("mode") == "pos" and _it["who"] == "TOTO":
        _it["at"] = "derecha"
    if _it.get("mode") == "pos" and _it["who"] == "ZUMBI":
        _it["at"] = "frente"
# la ropa: Zumbi no tapa a Toto
for _k in (12, 13):
    for _it in STAGE12[_k]:
        if _it.get("mode") == "pos" and _it["who"] == "ZUMBI":
            _it["at"] = "izquierda"
# el calcetín que habla: del tamaño de Zumbi, no de Bombolín
for _it in STAGE12[15]:
    if _it.get("sp") == "sock" and _it.get("hasta") == 3:
        _it["w"] = 0.6
# la tercera estrella, más grande y alta
for _it in STAGE12[19]:
    if _it.get("sp") == "star":
        _it["alto"] = 1.6
# la cometa: Abu a un costado para que no tape a Toto
for _it in STAGE12[22]:
    if _it.get("mode") == "pos" and _it["who"] == "ABU":
        _it["at"] = "mesita"
# (segunda vuelta) Abu no tapa el truco de la cama; Zumbi no se pone delante de Bombolín; la tercera estrella, delante
for _it in STAGE12[5]:
    if _it.get("mode") == "pos" and _it["who"] == "ABU":
        _it["at"] = "izquierda"
    if _it.get("mode") == "pos" and _it["who"] == "LULA":
        _it["at"] = "fondo"
for _it in STAGE12[10]:
    if _it.get("mode") == "pos" and _it["who"] == "ZUMBI":
        _it["at"] = "izquierda"
for _it in STAGE12[19]:
    if _it.get("sp") == "star":
        _it["at"] = (-4.4, 3.4)

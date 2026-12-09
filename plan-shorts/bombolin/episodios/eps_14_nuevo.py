"""Día 14 (miércoles 9/12): «¡La pelota es MÍA!» — historia larga y 100 % original, del subnicho «emociones y
rutinas»: aprender a compartir y respetar el turno (es mío → jugar solito aburre → prestar un ratito → el turno
vuelve → jugar todos juntos).

Retención (reglas del 5/12, 6/12 y 7/12):
- gancho de acción en plano cercano: la pelota nueva rebota, Toto se tira a atraparla y Bombolín la abraza: «¡Es MÍA!»;
- antes de los 30 s, el ESTRIBILLO de la canción nueva («turno») bailado;
- explicación CORTA de cómo ayuda el niño: cuando alguien espera, gritar «¡Uno, dos, tres, te toca a ti!» (otro
  personaje lo grita enseguida: nunca hay pausas ni esperas a que conteste);
- la promesa del título (¿Bombolín compartirá su pelota?) se cumple de verdad al FINAL, cuando él solito se la
  presta a Koki y parte su galleta;
- un giro cada 60–90 s (la pelota se va rodando, Toto no la quiere devolver, casi cae a la laguna, sale volando
  hasta las nubes, llega Koki, faltan galletas) y humor físico de Toto;
- la canción entera cerca de la mitad; todo lo que se dice se ve (acciones y objetos 3D).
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
    """objeto apoyado en el piso del jardín (at = lugar o (x, y) del mundo)"""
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


def PEL(who, frm=0, hasta=None, **kw):
    """la pelota en las manos de alguien"""
    return ON("ball", who, frm, hasta, w=0.6, **kw)


def PISO(at, frm=0, hasta=None, **kw):
    """la pelota en el piso"""
    return G("ball", at, 0.42, frm, hasta, **kw)


def AIRE(x, y, frm, hasta=None, size=0.1):
    """la pelota volando (en el cielo de la imagen)"""
    d = dict(sp="ball", em="•", mode="sky", x=x, y=y, size=size, frm=frm)
    if hasta is not None:
        d["hasta"] = hasta
    return d


S14 = [
    # 0 · GANCHO: la pelota nueva rebota, Toto se tira a atraparla, Bombolín la abraza
    ("meadow", ["⚽"], "PIPO TOTO", [
        L("TOTO", "¡Una pelota nueva! ¡Boing, boing! ¡La atrapo!"),
        L("PIPO", "¡Nooo! ¡Es MÍA! ¡Nadie la toca!"),
        L("TOTO", "¡Uy, uy, uyyy! ¡Pum! ¡Me caí de panza!")]),
    # 1 · Bombolín le habla al niño y arranca la canción (estribillo bailado antes de los 30 s)
    ("meadow", ["⚽"], "PIPO TOTO LULA:happy", [
        L("PIPO", "¡Hola! ¡Soy Bombolín! ¡Mira mi pelota nueva!"),
        L("PIPO", "Pero hoy… ¡me cuesta muchísimo compartir!"),
        L("LULA", "¡Aprendamos a jugar todos juntos! ¡Canta con nosotros!")]),
    ("SONGCLIP", "turno", 0.0, 15.6),
    # 2 · el regalo de Abu y «¡es mía, mía, mía!»
    ("meadow", ["🎁", "⚽"], "PIPO TOTO LULA:happy ZUMBI ABU", [
        L("ABU", "Bombolín, esa pelota te la regalé yo."),
        L("ABU", "Es para jugar con todos tus amigos."),
        L("PIPO", "¡Pero es mía, mía, mía! ¡La abrazo fuerte!"),
        L("ZUMBI", "¡Zzzí! ¿Me la prestas un ratito?"),
        L("PIPO", "¡No! ¡Es mía!"),
        L("ZUMBI", "Uy… bueno…"),
        L("LULA", "Bombolín, compartir también es divertido."),
        L("PIPO", "¡No! ¡Mi pelota se queda conmigo!")]),
    # 3 · la explicación corta: cómo ayuda el niño
    ("meadow", ["🔢"], "PIPO TOTO LULA:happy ZUMBI", [
        L("LULA", "¡Necesitamos tu ayuda para jugar por turnos!"),
        L("LULA", "Cuando alguien espera, grita: ¡Uno, dos, tres, te toca a ti!"),
        L("TOTO", "¡Así! ¡Uno, dos, tres, te toca a ti!"),
        L("ZUMBI", "¡Zzzí! ¡Qué fácil! ¡Y qué divertido!")]),
    # 4 · Toto pide la pelota y Bombolín dice que no: Toto y Lula se ponen tristes
    ("meadow", ["⚽", "🌧"], "PIPO TOTO LULA:sad", [
        L("TOTO", "Bombolín, ¿me prestas la pelota, por favor?"),
        L("PIPO", "¡No, no y no! ¡Es solo mía!"),
        L("TOTO", "Ay… yo también quería jugar."),
        L("LULA", "¡Ay! Me puse grisecita. ¡Y me sale lluvia!"),
        L("PIPO", "Yo juego solito. ¡No necesito a nadie!")]),
    # 5 · Bombolín juega solo: la pelota se va rodando y Toto se la trae
    ("meadow", ["⚽"], "PIPO TOTO", [
        L("PIPO", "¡Miren! ¡La tiro bien alto… y la atrapo!"),
        L("PIPO", "¡Uy! ¡Se me escapó! ¡Se va rodando!"),
        L("TOTO", "¡Yo la busco! ¡Corro, corro, corro!"),
        L("TOTO", "¡Aquí está! Te la devuelvo, Bombolín."),
        L("PIPO", "Gracias, Toto… ¡pero sigue siendo mía!"),
        L("TOTO", "Uy, uy, uy… bueno.")]),
    # 6 · jugar solito aburre: los amigos se ríen con los globos
    ("meadow", ["🎈"], "PIPO TOTO LULA:happy ZUMBI", [
        L("PIPO", "Pateo solito. Pum. Pum. Uf… qué aburrido."),
        L("ZUMBI", "¡Juguemos a pasarnos los globos!"),
        L("TOTO", "¡Toma, Lula! ¡Ja, ja, ja!"),
        L("LULA", "¡Atrapé el globo! ¡Me pongo rosita!"),
        L("PIPO", "Ellos se ríen mucho… y yo estoy solito."),
        L("PIPO", "Mi pelota es muy linda… pero no me divierto."),
        L("TOTO", "¡Ven a jugar con nosotros, Bombolín!"),
        L("PIPO", "No… yo me quedo con mi pelota.")]),
    # 7 · Abu habla con Bombolín: cómo se sintió Toto
    ("meadow", ["💭"], "PIPO ABU", [
        L("ABU", "Bombolín, ¿por qué tienes esa carita?"),
        L("PIPO", "Jugar solito no es divertido, Abu."),
        L("ABU", "¿Y cómo se sintió Toto cuando le dijiste que no?"),
        L("PIPO", "Triste… Se le cayeron las orejitas."),
        L("ABU", "Compartir no es regalar. Prestas un ratito…"),
        L("ABU", "…y después la pelota vuelve a ti."),
        L("PIPO", "¿De verdad vuelve? ¡Entonces voy a probar!")]),
    # 8 · Bombolín presta la pelota por primera vez: ¡uno, dos, tres, te toca a ti!
    ("meadow", ["⚽"], "PIPO TOTO LULA:happy ZUMBI", [
        L("PIPO", "¡Toto! ¿Quieres jugar con mi pelota?"),
        L("TOTO", "¿De verdad? ¡Síii! ¡Salto de alegría!"),
        L("PIPO", "¡Grita conmigo! ¡Uno, dos, tres, te toca a ti!"),
        L("TOTO", "¡La pateo fuerte! ¡Pum! ¡Qué patada!"),
        L("ZUMBI", "¡Zzzí! ¡Llegó hasta los hongos!"),
        L("PIPO", "¡Ja, ja! ¡Qué divertido es jugar juntos!")]),
    ("SONGCLIP", "turno", 29.9, 45.6),
    # 9 · el espejo: ahora Toto no la quiere devolver
    ("meadow", ["⚽"], "PIPO TOTO LULA:happy ZUMBI", [
        L("TOTO", "¡Ahora la pelota es mía! ¡Mía, mía, mía!"),
        L("PIPO", "Pero Toto… ¡yo también quiero jugar!"),
        L("PIPO", "Uy… así se sentía Toto cuando yo dije que no."),
        L("LULA", "¡Ayúdanos a gritar! ¡Uno, dos, tres, te toca a ti!"),
        L("TOTO", "¡Uy, uy, uy! ¡Tienen razón! ¡Te toca, Lula!"),
        L("PIPO", "¡Gracias, Toto! ¡Así es más justo!")]),
    # 10 · Lula atrapa la pelota (toda colorada) y se la pasa a Zumbi
    ("meadow", ["⚽"], "PIPO TOTO LULA:happy ZUMBI", [
        L("LULA", "¡La atrapé! ¡Me pongo toda colorada de la emoción!"),
        L("LULA", "¡Uno, dos, tres, te toca a ti, Zumbi!"),
        L("ZUMBI", "¡Zzzí! ¡La empujo con mi naricita!"),
        L("TOTO", "¡Ja, ja! ¡Una abeja jugando a la pelota!")]),
    # 11 · mini peligro: la pelota rueda hacia la laguna y Toto se tira a frenarla
    ("meadow", ["⚽", "💧"], "PIPO TOTO LULA:sad ZUMBI", [
        L("ZUMBI", "¡Uy! ¡La empujé muy fuerte! ¡Se va rodando!"),
        L("LULA", "¡Cuidado! ¡Va directo a la laguna!"),
        L("PIPO", "¡Corramos! ¡Rápido, rápido!"),
        L("TOTO", "¡Me tiro de panza! ¡Pum! ¡La atrapé!"),
        L("ZUMBI", "¡Uf! ¡Gracias, Toto! ¡Eres un gran arquero!"),
        L("TOTO", "¡Y quedé todo lleno de pasto! ¡Ja, ja!"),
        L("PIPO", "¡Bien, Toto! ¡Los amigos se ayudan!")]),
    # 12 · el turno de Abu: la pasa despacito… muy despacito
    ("meadow", ["🐢", "⚽"], "PIPO TOTO ZUMBI ABU", [
        L("ABU", "¿Y yo? ¿Me toca a mí también?"),
        L("PIPO", "¡Claro, Abu! ¡Uno, dos, tres, te toca a ti!"),
        L("ABU", "Allá va… despacito… muy despacito…"),
        L("TOTO", "¡Ya casi llega! ¡Ya casi!"),
        L("ZUMBI", "¡Zzzí! ¡Rueda más lento que un caracol!"),
        L("PIPO", "¡Llegó! ¡Bien, Abu! ¡Qué buen pase!")]),
    # 13 · a cantar la canción de compartir
    ("meadow", ["🎵"], "PIPO TOTO LULA:happy ZUMBI ABU", [
        L("PIPO", "¡Jugar por turnos es divertidísimo!"),
        L("LULA", "¡Cantemos la canción de compartir! ¡Canta tú también!")]),
    ("SONG", "turno"),
    # 14 · pasar la pelota en ronda (el niño hace el gesto)
    ("meadow", ["⚽"], "PIPO TOTO LULA:happy ZUMBI", [
        L("PIPO", "¡Ahora, la pelota en ronda! ¡Pásala con tus manos!"),
        L("PIPO", "¡Así! ¡De mí a Toto!"),
        L("TOTO", "¡De Toto a Lula!"),
        L("LULA", "¡De Lula a Zumbi!"),
        L("ZUMBI", "¡Y de Zumbi a Bombolín! ¡La pelota vuelve!"),
        L("PIPO", "¡Abu tenía razón! ¡La pelota siempre vuelve!"),
        L("TOTO", "¡Otra vuelta! ¡Más rápido! ¡Ja, ja!")]),
    # 15 · giro: Toto patea tan fuerte que la pelota sube hasta las nubes; Lula vuela a buscarla
    ("meadow", ["⚽", "☁"], "PIPO TOTO LULA:happy ZUMBI", [
        L("TOTO", "¡Mi súper patada! ¡Puuum!"),
        L("PIPO", "¡Uy! ¡Se fue volando hasta las nubes!"),
        L("ZUMBI", "¡Zzzí! ¡Es muy alto para mí!"),
        L("LULA", "¡Yo soy una nube! ¡Vuelo a buscarla!"),
        L("LULA", "¡La atrapé entre mis nubecitas!"),
        L("PIPO", "¡Bravo, Lula! ¡Juntos sí podemos!")]),
    # 16 · llega Koki, el koala, que no se anima a pedir
    ("meadow", ["🐨", "⚽"], "PIPO TOTO LULA:happy ZUMBI G:Koala", [
        L("ZUMBI", "¡Miren! ¡Detrás de los hongos! ¡Alguien nos mira!"),
        L("G:Koala", "Hola… soy Koki… Yo… también quiero jugar."),
        L("TOTO", "¡Es Koki, el koala dormilón!"),
        L("G:Koala", "Pero me da vergüenza pedir la pelota…"),
        L("PIPO", "¡Koki! ¿Quieres jugar con mi pelota? ¡Te la presto!"),
        L("G:Koala", "¿De verdad? ¡Qué alegría! ¡Gracias, Bombolín!")]),
    # 17 · Koki aprende a atrapar (humor)
    ("meadow", ["🐨", "⚽"], "PIPO TOTO G:Koala", [
        L("PIPO", "Abre los brazos… ¡y atrápala!"),
        L("G:Koala", "¡Uy! ¡Se me cayó! ¡Pum!"),
        L("TOTO", "¡A mí también se me cae siempre! ¡Mira!"),
        L("TOTO", "¡Uy, uy, uy! ¡Pum! ¡Me cayó en la cabeza!"),
        L("G:Koala", "¡Ja, ja, ja! ¡Otra vez, otra vez!"),
        L("PIPO", "¡Ahora sí! ¡Koki la atrapó!"),
        L("TOTO", "¡Bien, Koki! ¡Eres un campeón!")]),
    # 18 · la merienda: hay cinco galletas y son seis amigos
    ("meadow", ["🍪"], "PIPO TOTO LULA:happy ZUMBI ABU G:Koala", [
        L("ABU", "¡A merendar! Traje galletas para todos."),
        L("TOTO", "Una, dos, tres, cuatro, cinco… ¡Uy! ¡Somos seis!"),
        L("ZUMBI", "¡Falta una galleta! ¿Y ahora?"),
        L("PIPO", "¡Ya sé! Parto la mía por la mitad."),
        L("PIPO", "Media para mí… ¡y media para Koki!"),
        L("G:Koala", "¡Gracias! ¡Compartida sabe más rica!"),
        L("ABU", "Bombolín, ¡qué orgullosa estoy de ti!")]),
    # 19 · el gran partido de todos juntos (la promesa: Bombolín ya comparte solito)
    ("meadow", ["⚽", "🎉"], "PIPO TOTO LULA:happy ZUMBI ABU G:Koala", [
        L("PIPO", "¡Juguemos todos juntos! ¡Mi pelota es de todos!"),
        L("TOTO", "¡Uno, dos, tres, te toca a ti, Koki!"),
        L("G:Koala", "¡La pateo! ¡Pum! ¡Mi primer gol!"),
        L("ZUMBI", "¡Zzzí! ¡Golazo de Koki!"),
        L("LULA", "¡Me pongo de todos los colores de alegría!"),
        L("PIPO", "¡Jugar con amigos es lo más lindo del mundo!"),
        L("ABU", "¡Qué lindo es verlos jugar a todos juntos!")]),
    # 20 · cierre: al niño
    ("meadow", ["⚽"], "PIPO TOTO LULA:happy ZUMBI ABU G:Koala", [
        L("ABU", "¿Y tú? ¿Qué juguete te gusta compartir?"),
        L("TOTO", "¡Yo comparto mis bloques! ¡Y mis abrazos!"),
        L("LULA", "Si quieres algo, pregunta: ¿me lo prestas?"),
        L("ZUMBI", "¡Y esperamos el turno con una sonrisa!"),
        L("PIPO", "¡Uno, dos, tres, te toca a ti! ¡Hasta la próxima aventura!")]),
]


# índices de S14 → puesta en escena (los elementos ("SONG"/"SONGCLIP", ...) también cuentan)
# 0 gancho · 1 hola · 2 SONGCLIP · 3 regalo · 4 explicación · 5 Toto pide · 6 juega solo · 7 globos · 8 Abu ·
# 9 presta · 10 SONGCLIP · 11 espejo · 12 Lula/Zumbi · 13 laguna · 14 Abu despacito · 15 a cantar · 16 SONG ·
# 17 ronda · 18 nubes · 19 Koki · 20 Koki atrapa · 21 galletas · 22 partido · 23 cierre
STAGE14 = {
    # 0 · gancho en plano cercano
    0: [MU, CAM("izq"),
        *_cast(("TOTO", "derecha"), ("PIPO", "hongos")),
        AIRE(0.55, 0.35, 0, 0, size=0.11), SFX("boing", 0),
        dict(mode="walk", who="TOTO", to="centro", frm=0, correr=True), A("TOTO", "saltar_alto", 0),
        dict(mode="walk", who="PIPO", to=(-1.6, -1.9), frm=1, correr=True),
        PEL("PIPO", 1, mostrar=True), A("PIPO", "abrazar", 1, hacia="ball"),
        A("TOTO", "caer", 2), SFX("plop", 2)],
    1: [MU, CAM("general"),
        *_cast(("PIPO", "frente"), ("TOTO", "derecha"), ("LULA", "izquierda")),
        PEL("PIPO", 0),
        A("PIPO", "mirar_camara", 0), A("PIPO", "agacharse", 1), A("LULA", "mirar_camara", 2),
        A("LULA", "brazos_arriba", 2)],
    # 3 · el regalo de Abu
    3: [MU, CAM("general"),
        *_cast(("ABU", "piedras"), ("PIPO", "centro"), ("TOTO", "derecha"), ("LULA", "izquierda"), ("ZUMBI", "hongos")),
        PEL("PIPO", 0, mostrar=True),
        A("ABU", "senalar", 0, hacia="PIPO"), A("PIPO", "abrazar", 2, hacia="ball"),
        A("ZUMBI", "senalar", 3, hacia="ball"), A("PIPO", "girar", 4), A("ZUMBI", "agacharse", 5),
        A("LULA", "senalar", 6, hacia="PIPO"), A("PIPO", "abrazar", 7, hacia="ball")],
    # 4 · la explicación
    4: [MU, CAM("general"),
        *_cast(("LULA", "frente"), ("PIPO", "centro"), ("TOTO", "derecha"), ("ZUMBI", "izquierda")),
        PEL("PIPO", 0),
        A("LULA", "mirar_camara", 0), A("LULA", "mirar_camara", 1), A("TOTO", "brazos_arriba", 2),
        A("ZUMBI", "saltar_alto", 3)],
    # 5 · Toto pide; Lula triste con lluvia
    5: [MU, CAM("izq"),
        *_cast(("TOTO", "centro"), ("PIPO", "hongos"), ("LULA", "frente")),
        PEL("PIPO", 0),
        A("TOTO", "senalar", 0, hacia="ball"), A("PIPO", "girar", 1), A("TOTO", "agacharse", 2),
        dict(mode="rain", n=18, frm=3, hasta=3), A("PIPO", "brazos_arriba", 4)],
    # 6 · juega solo; la pelota se va rodando y Toto la trae
    6: [MU, CAM("general"),
        *_cast(("PIPO", "centro"), ("TOTO", "derecha")),
        PEL("PIPO", 0, 0), AIRE(0.42, 0.18, 0, 0), A("PIPO", "brazos_arriba", 0), A("PIPO", "senalar", 1, hacia="ball"),
        PISO((-3.2, -0.2), 1, 2), A("PIPO", "senalar", 1, hacia=(-3.2, -0.2)),
        dict(mode="walk", who="TOTO", to=(-2.6, -0.6), frm=2, correr=True),
        dict(mode="walk", who="TOTO", to="frente", frm=3), PEL("TOTO", 3, 3), PEL("PIPO", 4),
        A("TOTO", "agacharse", 5)],
    # 7 · aburrido solo; los amigos con los globos
    7: [MU, CAM("general"),
        *_cast(("PIPO", "frente"), ("TOTO", "derecha"), ("LULA", "izquierda"), ("ZUMBI", "piedras")),
        PISO((1.1, -2.2), 0, 0), A("PIPO", "agacharse", 0), SFX("plop", 0, at="mitad"),
        PEL("PIPO", 1),
        ON("balloon", "ZUMBI", 1, 1, w=0.45), ON("balloon", "TOTO", 2, 2, w=0.45), ON("balloon", "LULA", 3, 3, w=0.45),
        A("ZUMBI", "brazos_arriba", 1), A("TOTO", "saltar_alto", 2), A("LULA", "brazos_arriba", 3),
        A("PIPO", "agacharse", 4), A("PIPO", "agacharse", 5), A("TOTO", "senalar", 6, hacia="PIPO"),
        A("PIPO", "girar", 7)],
    # 8 · Abu y Bombolín
    8: [MU, CAM("izq"),
        *_cast(("PIPO", "centro"), ("ABU", "hongos")),
        PEL("PIPO", 0),
        A("PIPO", "agacharse", 1), A("PIPO", "agacharse", 3), A("ABU", "abrazar", 4, hacia="PIPO"),
        A("PIPO", "brazos_arriba", 6)],
    # 9 · Bombolín presta la pelota
    9: [MU, CAM("general"),
        *_cast(("PIPO", "centro"), ("TOTO", "derecha"), ("LULA", "izquierda"), ("ZUMBI", "frente")),
        PEL("PIPO", 0, 0), A("PIPO", "senalar", 0, hacia="TOTO"), A("TOTO", "saltar_alto", 1),
        A("PIPO", "mirar_camara", 2), PEL("TOTO", 2, 2),
        PISO((-3.0, -0.4), 3, 5), A("TOTO", "saltar_alto", 3), SFX("whoosh", 3),
        A("ZUMBI", "senalar", 4, hacia=(-3.0, -0.4)), A("PIPO", "brazos_arriba", 5)],
    # 11 · el espejo: Toto no la quiere devolver
    11: [MU, CAM("izq"),
         *_cast(("TOTO", "centro"), ("PIPO", "hongos"), ("LULA", "frente"), ("ZUMBI", "detras_hongos")),
         PEL("TOTO", 0, 4), A("TOTO", "abrazar", 0, hacia="ball"),
         A("PIPO", "senalar", 1, hacia="ball"), A("PIPO", "agacharse", 2),
         A("LULA", "mirar_camara", 3), A("TOTO", "temblar", 4), PEL("LULA", 4, 5), A("PIPO", "abrazar", 5, hacia="TOTO")],
    # 12 · Lula colorada y Zumbi con la naricita
    12: [MU, CAM("general"),
         *_cast(("LULA", "centro"), ("ZUMBI", "frente"), ("PIPO", "izquierda"), ("TOTO", "derecha")),
         PEL("LULA", 0, 1), A("LULA", "brazos_arriba", 0), dict(mode="sparkle", who="LULA", frm=0),
         PISO((1.0, -2.3), 2, 3), A("ZUMBI", "agacharse", 2), A("TOTO", "senalar", 3, hacia="ZUMBI")],
    # 13 · la pelota rueda hacia la laguna; Toto la frena
    13: [MU, CAM("general"),
         *_cast(("ZUMBI", "centro"), ("LULA", "izquierda"), ("PIPO", "frente"), ("TOTO", "derecha")),
         PISO((-3.2, 0.2), 0, 2), A("ZUMBI", "senalar", 0, hacia=(-3.2, 0.2)), A("LULA", "temblar", 1),
         A("LULA", "senalar", 1, hacia="laguna"),
         dict(mode="walk", who="PIPO", to=(-1.6, -1.2), frm=2, correr=True),
         dict(mode="walk", who="TOTO", to=(-2.4, 0.0), frm=2, correr=True), A("TOTO", "caer", 3), SFX("plop", 3),
         PEL("TOTO", 3), A("ZUMBI", "brazos_arriba", 4), A("TOTO", "saltar_alto", 5), A("PIPO", "abrazar", 6, hacia="TOTO")],
    # 14 · el turno de Abu, despacito
    14: [MU, CAM("general"),
         *_cast(("ABU", "piedras"), ("PIPO", "frente"), ("TOTO", "derecha"), ("ZUMBI", "centro")),
         PEL("TOTO", 0, 0), PEL("ABU", 1, 1, fijo=True),
         A("ABU", "senalar", 0, hacia="PIPO"), A("PIPO", "mirar_camara", 1),
         dict(mode="walk", who="ABU", to=(1.6, -1.0), frm=2), PISO((1.0, -1.6), 2, 4),
         A("TOTO", "temblar", 3), A("ZUMBI", "senalar", 4, hacia="ball"), PEL("PIPO", 5), A("PIPO", "brazos_arriba", 5)],
    15: [MU, CAM("general"),
         *_cast(("PIPO", "frente"), ("TOTO", "derecha"), ("LULA", "izquierda"), ("ZUMBI", "centro"), ("ABU", "piedras")),
         PEL("PIPO", 0),
         A("PIPO", "brazos_arriba", 0), A("LULA", "mirar_camara", 1)],
    # 17 · la ronda
    17: [MU, CAM("general"),
         *_cast(("PIPO", "frente"), ("TOTO", "derecha"), ("LULA", "izquierda"), ("ZUMBI", "centro")),
         PEL("PIPO", 0, 1), A("PIPO", "mirar_camara", 0), A("PIPO", "senalar", 1, hacia="TOTO"),
         PEL("TOTO", 2, 2), PEL("LULA", 3, 3), PEL("ZUMBI", 4, 4), PEL("PIPO", 5, 5), A("PIPO", "brazos_arriba", 5),
         PEL("TOTO", 6), A("TOTO", "saltar_alto", 6)],
    # 18 · la súper patada: la pelota sube a las nubes y Lula la trae
    18: [MU, CAM("general"),
         *_cast(("TOTO", "centro"), ("PIPO", "frente"), ("ZUMBI", "izquierda"), ("LULA", "derecha")),
         PISO((0.0, -1.9), 0, 0), A("TOTO", "saltar_alto", 0), SFX("whoosh", 0, at="mitad"),
         AIRE(0.62, 0.2, 1, 3, size=0.11), A("PIPO", "senalar", 1, hacia="cielo"), A("ZUMBI", "senalar", 2, hacia="cielo"),
         dict(mode="walk", who="LULA", to=(1.8, -0.6), frm=3, correr=True), A("LULA", "brazos_arriba", 3),
         PEL("LULA", 4, 4), SFX("brillito", 4), A("PIPO", "brazos_arriba", 5), PEL("PIPO", 5)],
    # 19 · llega Koki
    19: [MU, CAM("izq"),
         *_cast(("ZUMBI", "centro"), ("G:Koala", "detras_hongos"), ("PIPO", "frente"), ("TOTO", "derecha"),
                ("LULA", "izquierda")),
         PEL("PIPO", 0),
         A("ZUMBI", "senalar", 0, hacia="G:Koala"), dict(mode="walk", who="G:Koala", to="hongos", frm=1),
         A("G:Koala", "agacharse", 1), A("TOTO", "brazos_arriba", 2), A("G:Koala", "esconderse", 3),
         A("PIPO", "senalar", 4, hacia="G:Koala"), PEL("G:Koala", 5), A("G:Koala", "saltar_alto", 5)],
    # 20 · Koki aprende a atrapar
    20: [MU, CAM("general"),
         *_cast(("PIPO", "centro"), ("G:Koala", "frente"), ("TOTO", "derecha")),
         PEL("PIPO", 0, 0), A("PIPO", "brazos_arriba", 0),
         PISO((1.2, -2.6), 1, 1), A("G:Koala", "caer", 1), SFX("plop", 1),
         PEL("TOTO", 2, 2), AIRE(0.72, 0.25, 3, 3, size=0.08), A("TOTO", "caer", 3), SFX("boing", 3, at="mitad"),
         A("G:Koala", "saltar_alto", 4), PEL("G:Koala", 5), A("PIPO", "brazos_arriba", 5), A("TOTO", "brazos_arriba", 6)],
    # 21 · las galletas
    21: [MU, CAM("general"),
         *_cast(("ABU", "piedras"), ("TOTO", "derecha"), ("PIPO", "centro"), ("ZUMBI", "izquierda"), ("LULA", "hongos"),
                ("G:Koala", "frente")),
         ON("plate", "ABU", 0, 1, w=0.5, fijo=True),
         G("cookie", (1.4, -0.8), 0.32, frm=1, hasta=2, mostrar=True), A("TOTO", "senalar", 1, hacia="cookie"),
         A("ZUMBI", "temblar", 2), ON("cookie", "PIPO", 3, 4, w=0.28), A("PIPO", "senalar", 4, hacia="G:Koala"),
         ON("cookie", "G:Koala", 4, w=0.22), A("G:Koala", "saltar_alto", 5), A("ABU", "abrazar", 6, hacia="PIPO")],
    # 22 · el partido de todos
    22: [MU, CAM("general"),
         *_cast(("PIPO", "centro"), ("TOTO", "derecha"), ("G:Koala", "frente"), ("ZUMBI", "izquierda"), ("LULA", "hongos"),
                ("ABU", "piedras")),
         PEL("PIPO", 0, 0), A("PIPO", "brazos_arriba", 0),
         PEL("TOTO", 1, 1), A("TOTO", "senalar", 1, hacia="G:Koala"),
         PISO((-2.6, -0.6), 2), A("G:Koala", "saltar_alto", 2), SFX("whoosh", 2),
         A("ZUMBI", "brazos_arriba", 3), dict(mode="sparkle", who="LULA", frm=4), A("PIPO", "abrazar", 5, hacia="TOTO"),
         A("ABU", "brazos_arriba", 6)],
    # 23 · cierre
    23: [MU, CAM("general"),
         *_cast(("ABU", "piedras"), ("PIPO", "frente"), ("TOTO", "derecha"), ("LULA", "izquierda"), ("ZUMBI", "centro"),
                ("G:Koala", "hongos")),
         PISO((1.2, -2.2), 0),
         A("ABU", "mirar_camara", 0), A("TOTO", "abrazar", 1, hacia="LULA"), A("LULA", "mirar_camara", 2),
         A("ZUMBI", "brazos_arriba", 3), A("PIPO", "mirar_camara", 4), A("PIPO", "brazos_arriba", 4)],
}

for _v in STAGE14.values():
    lug13(_v)

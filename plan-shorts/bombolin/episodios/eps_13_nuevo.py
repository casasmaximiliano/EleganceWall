"""Día 13 (martes 8/12): «¡Zumbi no puede esperar!» — historia larga y 100 % original, del subnicho «emociones y
rutinas»: aprender a esperar (la impaciencia → hacer algo divertido mientras tanto → la recompensa llega).

Retención (reglas del 5/12, 6/12 y 7/12):
- gancho de acción: Zumbi vuela a toda velocidad con la semilla mágica y choca con Toto;
- antes de los 30 s, el ESTRIBILLO de la canción nueva («esperar») bailado (("SONGCLIP", id, a, b));
- una explicación CORTA de cómo ayuda el niño: cuando Zumbi se apure, gritar «¡Paciencia, Zumbi!» (y otro
  personaje lo grita enseguida: nunca hay pausas ni esperas a que conteste);
- sin misión de estrellas: el progreso se VE en la planta, que crece en el mismo lugar (tierra → brote → capullo →
  flor); después de cada etapa vuelve un pedacito del estribillo con la planta en esa etapa;
- la promesa del título (¿se abre la flor?, ¿Zumbi prueba el néctar?) se cumple al FINAL;
- un giro cada 60–90 s (choque, Zumbi desentierra la semilla, se cuela en el turno, quiere estirar el brote, el
  sombrero que vuela, la siesta con ronquidos, Toto casi pisa el capullo) y humor físico de Toto;
- la canción entera cerca de la mitad; todo lo que se dice se ve (acciones y objetos 3D).
"""
from planta13 import planta13, PLANTA_13, lug13

MU = dict(mode="mundo")
PLANTA = PLANTA_13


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


def P(etapa, frm=0, hasta=None):
    """la planta en el lugar de siempre"""
    return planta13(etapa, frm=frm, hasta=hasta)


def SOMBRERO(frm, hasta=None):
    """el sombrero de Toto, puesto en la cabeza"""
    return ON("sunhat", "TOTO", frm, hasta, at=(0.0, 0.02), w=0.5, mano=False, detras=False)


LUZ = dict(mode="luz", nivel="atardecer", frm=0, at="inicio")


S13 = [
    # 0 · GANCHO: Zumbi vuela a toda velocidad con la semilla mágica y choca con Toto
    ("meadow", ["🌰"], "ZUMBI TOTO", [
        L("ZUMBI", "¡Zzzí! ¡Tengo una semilla mágica! ¡Zuuum!"),
        L("TOTO", "¡Uy, uy, uyyy! ¡Pum! ¡Me chocaste!"),
        L("ZUMBI", "¡Perdón, Toto! ¡Es que estoy apuradísima!")]),
    # 1 · Bombolín le habla al niño y arranca la canción (estribillo bailado antes de los 30 s)
    ("meadow", ["🌰"], "PIPO ZUMBI TOTO", [
        L("PIPO", "¡Hola! ¡Soy Bombolín! ¡Zumbi tiene una semilla mágica!"),
        L("ZUMBI", "¡Hoy se abre una flor gigante! ¡Pero yo no puedo esperar!"),
        L("PIPO", "¡Aprendamos a esperar juntos! ¡Canta conmigo!")]),
    ("SONGCLIP", "esperar", 0.0, 15.6),
    # 2 · Abu Tortu explica la semilla y la plantan
    ("meadow", ["🌰"], "PIPO TOTO ZUMBI ABU", [
        L("ABU", "Esta semilla es mágica. Si la cuidan, al atardecer se abre una flor gigante."),
        L("ZUMBI", "¿Al atardecer? ¡Eso es muchísimo! ¡Yo la quiero ya!"),
        L("ABU", "Las cosas lindas tardan. Primero, hay que plantarla."),
        L("PIPO", "¡Hago un hoyito en la tierra! ¡Agáchate y cava conmigo! ¡Así!"),
        L("ZUMBI", "¡La semilla, adentro! ¡Y la tapo con tierrita!"),
        L("TOTO", "¡Yo la aplasto con mi pata! ¡Pum, pum!"),
        L("ABU", "¡Despacito, Toto! ¡Suavecito, como una caricia!")]),
    # 3 · la explicación corta: cómo ayuda el niño
    ("meadow", ["🌱"], "PIPO TOTO LULA:happy ZUMBI", [
        L("PIPO", "¡Necesitamos tu ayuda! Zumbi se apura muchísimo."),
        L("LULA", "Cuando Zumbi se apure, grítale fuerte: ¡Paciencia, Zumbi!"),
        L("TOTO", "¡Así! ¡Paciencia, Zumbi!"),
        L("ZUMBI", "¡Zzzí! ¡Está bien, está bien! ¡Voy a intentarlo!")]),
    # 4 · regar por turnos: Zumbi se cuela
    ("meadow", ["💧"], "PIPO TOTO LULA:happy ZUMBI", [
        L("PIPO", "Ahora le damos agüita. Primero Lula, después Toto."),
        L("ZUMBI", "¡Yo primero! ¡Yo primero! ¡Zuuum!"),
        L("TOTO", "¡Paciencia, Zumbi! ¡Hay que esperar el turno!"),
        L("LULA", "¡Yo soy una nube! ¡Hago llover un poquito sobre la tierra!"),
        L("TOTO", "¡Me toca la regadera! ¡Chis, chas!"),
        L("TOTO", "¡Uy, uy, uy! ¡Me mojé las patas!"),
        L("ZUMBI", "¡Ahora sí, mi turno! ¡Gracias por esperarme!")]),
    # 5 · giro: Zumbi desentierra la semilla para ver si creció
    ("meadow", ["🌰"], "PIPO TOTO LULA:sad ZUMBI", [
        L("ZUMBI", "¿Ya creció? ¡Voy a mirar debajo de la tierra!"),
        L("PIPO", "¡No, Zumbi! Si la sacas, no puede crecer."),
        L("LULA", "¡Paciencia, Zumbi!"),
        L("ZUMBI", "¡Uy! Perdón, semillita. ¡Te tapo otra vez!"),
        L("TOTO", "¡Y a mí me cayó tierra en la nariz! ¡Achís!")]),
    # 6 · el juego de contar
    ("meadow", ["🔢"], "PIPO TOTO LULA:happy ZUMBI ABU", [
        L("ABU", "Esperar es más fácil si hacemos algo divertido."),
        L("ABU", "Contemos hasta diez, despacito. ¡Cuenta con nosotros!"),
        L("PIPO", "¡Uno, dos, tres, cuatro, cinco!"),
        L("TOTO", "¡Seis, siete, ocho, nueve… y diez!"),
        L("ZUMBI", "¿Y? ¡Todavía no salió nada!"),
        L("ABU", "Las semillas crecen despacito, igual que tú.")]),
    # 7 · las estatuas (Toto en una patita)
    ("meadow", ["🗿"], "PIPO TOTO LULA:happy ZUMBI", [
        L("LULA", "¡Juguemos a las estatuas! Cuando digo ¡quietos!, nadie se mueve."),
        L("LULA", "¡Bailen, bailen… y quietos!"),
        L("PIPO", "¡Quédate quieto tú también, como una estatua!"),
        L("ZUMBI", "¡Mírenme! ¡Soy una estatua voladora!"),
        L("TOTO", "Yo me quedo quieto en una patita… uy… uy… uy…"),
        L("TOTO", "¡Pum! ¡Me caí!"),
        L("PIPO", "¡Ja, ja! ¡Toto se movió!")]),
    # 8 · ¡el brote!
    ("meadow", ["🌱"], "PIPO TOTO LULA:happy ZUMBI ABU", [
        L("ZUMBI", "¡Miren! ¡Algo verde salió de la tierra!"),
        L("PIPO", "¿Tú lo ves? ¡Ahí, junto a los hongos! ¡Un brotecito!"),
        L("ZUMBI", "¡Creció porque esperamos!"),
        L("ABU", "¡Muy bien! Cada cosa a su tiempo.")]),
    ("SONGCLIP", "esperar", 29.9, 37.6),
    # 9 · giro: Zumbi quiere estirar el brote
    ("meadow", ["🌱"], "PIPO TOTO LULA:sad ZUMBI", [
        L("ZUMBI", "Es muy chiquito. ¡Lo voy a estirar para que crezca rápido!"),
        L("TOTO", "¡Paciencia, Zumbi! ¡Las plantas no se estiran!"),
        L("LULA", "¡Si lo tiras, se rompe! ¡Me pongo grisecita!"),
        L("ZUMBI", "Tienen razón. Mejor lo cuido y espero."),
        L("PIPO", "¡Bien, Zumbi! ¡Te doy un abrazo de ánimo!"),
        L("ABU", "Las plantas crecen con agua, sol y tiempo. Ellas no se apuran.")]),
    # 10 · el sombrero de Toto se vuela con el viento de las alas de Zumbi
    ("meadow", ["👒", "🌬"], "PIPO TOTO ZUMBI", [
        L("TOTO", "¡Uf, qué calor! Me pongo mi sombrero."),
        L("ZUMBI", "¡Yo le hago viento al brote con mis alas! ¡Bzzz, bzzz!"),
        L("TOTO", "¡Uy, uy, uy! ¡Mi sombrero se voló!"),
        L("PIPO", "¡Corre, Toto! ¡Atrápalo!"),
        L("TOTO", "¡Lo atrapé! Y le hago sombrita al brotecito."),
        L("ZUMBI", "¡Perdón, Toto! ¡Mis alas soplan muy fuerte!")]),
    # 11 · giro: la siesta para que el tiempo pase rápido (y los ronquidos de Toto)
    ("meadow", ["😴"], "PIPO TOTO LULA:happy ZUMBI", [
        L("ZUMBI", "¡Ya sé! Si me duermo, el tiempo pasa rapidísimo."),
        L("ZUMBI", "Cierro los ojitos… Zzzz…"),
        L("TOTO", "¡Yo también duermo! ¡Ronc, ronc, ronc!"),
        L("PIPO", "¡Ja, ja! ¡Toto ronca más fuerte que un tren!"),
        L("ZUMBI", "¡Uy! ¡No puedo dormir con ese ruido! ¿Ya creció?"),
        L("LULA", "¡Paciencia, Zumbi! ¡Solo pasó un ratito!")]),
    # 12 · veo veo (el tiempo pasa volando)
    ("meadow", ["🍄", "🪨"], "PIPO TOTO LULA:happy ZUMBI ABU", [
        L("ZUMBI", "¡Ufff! ¿Cuánto falta? ¡Me aburro!"),
        L("PIPO", "Juguemos al veo veo. Veo, veo… algo rojo con puntitos."),
        L("LULA", "¡Los hongos! ¡Ahí están!"),
        L("TOTO", "Veo, veo… algo gris y redondo."),
        L("ZUMBI", "¡Las piedras! ¡Y veo algo azul… la laguna!"),
        L("ABU", "¿Ven? Jugando, el tiempo pasa volando.")]),
    # 13 · el sol baja: ¡a cantar!
    ("meadow", ["🎵"], "PIPO TOTO LULA:happy ZUMBI ABU", [
        L("ABU", "Miren el sol. Ya está bajando."),
        L("PIPO", "¡Cantemos la canción de esperar! ¡Canta tú también!")]),
    ("SONG", "esperar"),
    # 14 · ¡el capullo! (más alto que Toto)
    ("meadow", ["🌷"], "PIPO TOTO LULA:happy ZUMBI ABU", [
        L("ZUMBI", "¡Zzzí! ¡Miren! ¡El brote creció muchísimo!"),
        L("TOTO", "¡Me estiro, me estiro… y es más alto que yo!"),
        L("ABU", "Es un capullo. Adentro está la flor, guardadita."),
        L("PIPO", "¿Lo ves? ¡Arriba asoma una puntita naranja!"),
        L("LULA", "Abu, ¿cuándo se abre?"),
        L("ABU", "Cuando el sol se esconda detrás de las montañas.")]),
    ("SONGCLIP", "esperar", 73.9, 81.4),
    # 15 · la merienda y el secreto de Zumbi: el néctar
    ("meadow", ["🍎", "🍪"], "PIPO TOTO LULA:happy ZUMBI ABU", [
        L("ABU", "Mientras esperamos, ¡a merendar! Galletas y manzanas."),
        L("TOTO", "¡Ñam, ñam! ¡Qué rica la manzana!"),
        L("PIPO", "Zumbi, ¿por qué quieres tanto que se abra la flor?"),
        L("ZUMBI", "Porque las flores mágicas tienen el néctar más dulce del mundo."),
        L("ZUMBI", "¡Y yo nunca lo probé! ¡Por eso no puedo esperar!"),
        L("LULA", "¡Ay, Zumbi! Ya falta poquito."),
        L("TOTO", "¿Quieres una galleta, Zumbi?"),
        L("ZUMBI", "¡No, gracias! ¡Guardo lugar para el néctar!")]),
    # 16 · el atardecer: respirar para esperar
    ("meadow", ["🌅"], "PIPO TOTO LULA:calm ZUMBI ABU", [
        L("ABU", "Miren el cielo: se puso naranja. ¡Es el atardecer!"),
        L("ZUMBI", "¡Ya es la hora! ¡Ábrete, flor! ¡Ábrete!"),
        L("PIPO", "Esperemos juntos. Respira despacito conmigo."),
        L("PIPO", "Inflamos la pancita… y soltamos el aire. ¡Fuuu!"),
        L("ZUMBI", "Inflo la pancita… y suelto el aire. ¡Fuuu! Ya estoy más tranquila."),
        L("LULA", "¡Yo también! ¡Me pongo celestita y tranquila!")]),
    # 17 · mini peligro: Toto corre y casi pisa el capullo; Zumbi lo protege
    ("meadow", ["🌷"], "PIPO TOTO LULA:sad ZUMBI", [
        L("TOTO", "¡Ya se abre! ¡Corro a verla! ¡Corro, corro!"),
        L("LULA", "¡Cuidado, Toto! ¡Vas a pisar el capullo!"),
        L("ZUMBI", "¡Nooo! ¡Yo lo protejo!"),
        L("TOTO", "¡Uy, uy, uy! ¡Frené justo a tiempo! ¡Pum!"),
        L("ZUMBI", "¡Uf! ¡El capullo está bien!"),
        L("PIPO", "¡Zumbi, cuidaste la flor! ¡Qué valiente!")]),
    # 18 · ¡se abre la flor mágica! (la promesa del título, al final)
    ("meadow", ["🌻"], "PIPO TOTO LULA:happy ZUMBI ABU", [
        L("ABU", "Escuchen… creo que está pasando algo."),
        L("ZUMBI", "¡El capullo se mueve! ¡Se está abriendo!"),
        L("PIPO", "¡Mira! ¡La flor mágica! ¡Es gigante!"),
        L("TOTO", "¡Es la flor más grande del jardín!"),
        L("LULA", "¡Me pongo rosita de la alegría!"),
        L("ZUMBI", "¡Es más alta que Toto, que Abu y que todos!")]),
    # 19 · el néctar: valió la pena esperar
    ("meadow", ["🍯"], "PIPO TOTO LULA:happy ZUMBI ABU", [
        L("ABU", "Zumbi, tú esperaste. Ahora, ¡a probar el néctar!"),
        L("ZUMBI", "¡Mmm! ¡Zzzí! ¡Es el néctar más dulce del mundo!"),
        L("ZUMBI", "¡Valió la pena esperar!"),
        L("TOTO", "¿Me das un poquito? ¡Espero mi turno, eh!"),
        L("ZUMBI", "¡Ja, ja! ¡Claro, Toto! ¡Gracias por esperar!")]),
    # 20 · cierre: al niño
    ("meadow", ["🌻"], "PIPO TOTO LULA:happy ZUMBI ABU", [
        L("ABU", "¿Y tú? ¿Qué cosa linda estás esperando?"),
        L("PIPO", "¡Yo espero mi cumpleaños! Y mientras, ¡juego!"),
        L("LULA", "Cuando esperar cuesta, contamos hasta diez."),
        L("ZUMBI", "¡Y decimos: paciencia, Zumbi! ¡Ja, ja!"),
        L("PIPO", "¡Las cosas lindas tardan! ¡Y mañana, una aventura nueva!")]),
]


# índices de S13 → puesta en escena (los elementos ("SONG"/"SONGCLIP", ...) también cuentan)
STAGE13 = {
    # 0 · gancho en plano cercano: Zumbi entra volando con la semilla y choca con Toto
    0: [MU, CAM("izq"),
        *_cast(("ZUMBI", "hongos"), ("TOTO", "centro")),
        ON("seed", "ZUMBI", 0, 2, w=0.35, mostrar=True),
        dict(mode="walk", who="ZUMBI", to="centro", frm=0, correr=True),
        A("TOTO", "caer", 1), SFX("plop", 1), A("ZUMBI", "temblar", 2)],
    1: [MU, CAM("general"),
        *_cast(("PIPO", "frente"), ("ZUMBI", "centro"), ("TOTO", "derecha")),
        ON("seed", "ZUMBI", 0, w=0.35),
        A("PIPO", "mirar_camara", 0), A("ZUMBI", "brazos_arriba", 1), A("PIPO", "brazos_arriba", 2)],
    # 3 · plantar
    3: [MU, CAM("izq"),
        *_cast(("ABU", "piedras"), ("ZUMBI", "centro"), ("PIPO", "hongos"), ("TOTO", "derecha")),
        ON("seed", "ABU", 0, 1, w=0.3, mostrar=True),
        A("ZUMBI", "temblar", 1),
        A("PIPO", "mirar_camara", 3), A("PIPO", "agacharse", 3),
        ON("seed", "ZUMBI", 4, 4, w=0.35), A("ZUMBI", "agacharse", 4),
        P("soil", frm=4),
        A("TOTO", "saltar_alto", 5), SFX("plop", 5, at="mitad"), A("ABU", "senalar", 6, hacia="TOTO")],
    4: [MU, CAM("general"),
        *_cast(("PIPO", "frente"), ("LULA", "izquierda"), ("TOTO", "derecha"), ("ZUMBI", "centro")),
        P("soil"),
        A("PIPO", "mirar_camara", 0), A("LULA", "senalar", 1, hacia="ZUMBI"), A("TOTO", "brazos_arriba", 2),
        A("ZUMBI", "brazos_arriba", 3)],
    # 5 · regar por turnos
    5: [MU, CAM("izq"),
        *_cast(("PIPO", "hongos"), ("LULA", "detras_hongos"), ("TOTO", "derecha"), ("ZUMBI", "frente")),
        P("soil"),
        A("PIPO", "senalar", 0, hacia="LULA"),
        dict(mode="walk", who="ZUMBI", to="centro", frm=1, correr=True),
        A("TOTO", "senalar", 2, hacia="ZUMBI"),
        dict(mode="rain", n=18, frm=3, hasta=3),
        ON("watering_can", "TOTO", 4, 5, w=0.45),
        G("splash", (3.6, 0.2), 0.5, frm=5, hasta=5), A("TOTO", "saltar_alto", 5),
        ON("watering_can", "ZUMBI", 6, w=0.6)],
    # 6 · Zumbi desentierra la semilla
    6: [MU, CAM("izq"),
        *_cast(("ZUMBI", "centro"), ("PIPO", "hongos"), ("LULA", "detras_hongos"), ("TOTO", "derecha")),
        P("soil"),
        A("ZUMBI", "agacharse", 0), ON("seed", "ZUMBI", 0, 2, w=0.35, mostrar=True),
        A("PIPO", "senalar", 1, hacia="ZUMBI"), A("LULA", "brazos_arriba", 2), A("ZUMBI", "agacharse", 3),
        ON("mudball", "TOTO", 4, 4, at=(0.1, 0.25), w=0.2, mano=False, detras=False), A("TOTO", "temblar", 4)],
    # 7 · contar hasta diez
    7: [MU, CAM("general"),
        *_cast(("ABU", "piedras"), ("PIPO", "frente"), ("TOTO", "derecha"), ("LULA", "izquierda"), ("ZUMBI", "centro")),
        P("soil"),
        A("ABU", "mirar_camara", 1), A("PIPO", "mirar_camara", 2), A("TOTO", "brazos_arriba", 3),
        A("ZUMBI", "senalar", 4, hacia="soil")],
    # 8 · las estatuas
    8: [MU, CAM("general"),
        *_cast(("LULA", "izquierda"), ("PIPO", "frente"), ("TOTO", "derecha"), ("ZUMBI", "centro")),
        P("soil"),
        A("PIPO", "saltar_alto", 1), A("TOTO", "saltar_alto", 1),
        A("PIPO", "mirar_camara", 2), A("ZUMBI", "brazos_arriba", 3),
        A("TOTO", "temblar", 4), A("TOTO", "caer", 5), SFX("plop", 5), A("PIPO", "senalar", 6, hacia="TOTO")],
    # 9 · el brote
    9: [MU, CAM("izq"),
        *_cast(("ZUMBI", "centro"), ("PIPO", "hongos"), ("LULA", "detras_hongos"), ("TOTO", "derecha"),
               ("ABU", "piedras")),
        P("sprout", frm=0),
        A("ZUMBI", "senalar", 0, hacia="sprout"), A("PIPO", "mirar_camara", 1), A("PIPO", "senalar", 1, hacia="sprout"),
        A("ZUMBI", "brazos_arriba", 2), SFX("brillito", 0)],
    # 11 · Zumbi quiere estirar el brote
    11: [MU, CAM("izq"),
         *_cast(("ZUMBI", "centro"), ("PIPO", "hongos"), ("LULA", "detras_hongos"), ("TOTO", "derecha")),
         P("sprout"),
         A("ZUMBI", "agacharse", 0), A("TOTO", "senalar", 1, hacia="ZUMBI"), A("LULA", "temblar", 2),
         A("PIPO", "abrazar", 4, hacia="ZUMBI")],
    # 12 · el sombrero que vuela
    12: [MU, CAM("general"),
         *_cast(("TOTO", "centro"), ("ZUMBI", "hongos"), ("PIPO", "frente")),
         P("sprout"),
         SOMBRERO(0, 1),
         A("ZUMBI", "brazos_arriba", 1), dict(sp="wind", em="🌬", mode="on", who="ZUMBI", at=(0.75, 0.4), w=0.5,
                                              frm=1, hasta=2),
         dict(sp="sunhat", em="👒", mode="sky", x=0.78, y=0.22, size=0.12, frm=2, hasta=3),
         A("TOTO", "senalar", 2, hacia="cielo"), A("PIPO", "senalar", 3, hacia="cielo"),
         dict(mode="walk", who="TOTO", to="derecha", frm=3, correr=True),
         ON("sunhat", "TOTO", 4, w=0.45, at=(0.45, 0.35))],
    # 13 · la siesta y los ronquidos
    13: [MU, CAM("general"),
         *_cast(("ZUMBI", "centro"), ("TOTO", "derecha"), ("PIPO", "frente"), ("LULA", "izquierda")),
         P("sprout"),
         A("ZUMBI", "dormir", 1, hasta=3), A("TOTO", "dormir", 2, hasta=4),
         A("PIPO", "senalar", 3, hacia="TOTO"), A("ZUMBI", "saltar_alto", 4), A("LULA", "senalar", 5, hacia="ZUMBI")],
    # 14 · veo veo
    14: [MU, CAM("general"),
         *_cast(("ZUMBI", "centro"), ("PIPO", "frente"), ("LULA", "izquierda"), ("TOTO", "derecha"), ("ABU", "piedras")),
         P("sprout"),
         A("ZUMBI", "temblar", 0), A("PIPO", "senalar", 1, hacia="hongos"), A("LULA", "senalar", 2, hacia="hongos"),
         A("TOTO", "senalar", 3, hacia="piedras"), A("ZUMBI", "senalar", 4, hacia="laguna"),
         A("ABU", "mirar_camara", 5)],
    15: [MU, CAM("general"),
         *_cast(("ABU", "piedras"), ("PIPO", "frente"), ("TOTO", "derecha"), ("LULA", "izquierda"), ("ZUMBI", "centro")),
         P("sprout"),
         A("ABU", "senalar", 0, hacia="cielo"), A("PIPO", "mirar_camara", 1), A("PIPO", "brazos_arriba", 1)],
    # 17 · el capullo, más alto que Toto
    17: [MU, CAM("izq"),
         *_cast(("ZUMBI", "centro"), ("TOTO", "detras_hongos"), ("PIPO", "hongos"), ("LULA", "frente"), ("ABU", "piedras")),
         P("bud", frm=0),
         A("ZUMBI", "senalar", 0, hacia="bud"), SFX("brillito", 0), A("TOTO", "estirarse", 1),
         A("ABU", "senalar", 2, hacia="bud"), A("PIPO", "mirar_camara", 3), A("PIPO", "senalar", 3, hacia="bud"),
         A("ABU", "senalar", 5, hacia="cielo")],
    # 19 · la merienda
    19: [MU, CAM("general"),
         *_cast(("ABU", "piedras"), ("TOTO", "derecha"), ("PIPO", "frente"), ("ZUMBI", "centro"), ("LULA", "izquierda")),
         P("bud"),
         G("cookie", (1.6, -0.6), 0.35, frm=0, mostrar=True), G("apple", (2.2, -0.9), 0.35, frm=0, hasta=0),
         ON("apple", "TOTO", 1, w=0.3),
         A("ZUMBI", "senalar", 3, hacia="bud"), A("ZUMBI", "brazos_arriba", 4), A("LULA", "abrazar", 5, hacia="ZUMBI"),
         ON("cookie", "TOTO", 6, 6, w=0.28)],
    # 20 · el atardecer (luz bajita) y la respiración
    20: [MU, CAM("general"), LUZ,
         *_cast(("ABU", "piedras"), ("ZUMBI", "centro"), ("PIPO", "frente"), ("TOTO", "derecha"), ("LULA", "izquierda")),
         P("bud"),
         A("ABU", "senalar", 0, hacia="cielo"), A("ZUMBI", "brazos_arriba", 1),
         A("PIPO", "mirar_camara", 2), A("PIPO", "estirarse", 3), A("ZUMBI", "estirarse", 4)],
    # 21 · Toto corre y casi pisa el capullo; Zumbi se pone delante
    21: [MU, CAM("izq"),
         *_cast(("TOTO", "derecha"), ("LULA", "frente"), ("ZUMBI", "hongos"), ("PIPO", "detras_hongos")),
         P("bud"),
         dict(mode="walk", who="TOTO", to="centro", frm=0, correr=True),
         A("LULA", "temblar", 1), dict(mode="walk", who="ZUMBI", to=(-0.6, 1.9), frm=2, correr=True),
         A("ZUMBI", "brazos_arriba", 2), A("TOTO", "caer", 3), SFX("plop", 3, at="mitad"),
         A("PIPO", "senalar", 5, hacia="ZUMBI")],
    # 22 · ¡se abre la flor!
    22: [MU, CAM("general"),
         *_cast(("ABU", "piedras"), ("ZUMBI", "centro"), ("PIPO", "frente"), ("TOTO", "derecha"), ("LULA", "izquierda")),
         P("bud", hasta=1), P("flower_magic", frm=2),
         A("ZUMBI", "temblar", 1), SFX("brillito", 2), dict(mode="sparkle", who="ZUMBI", frm=2),
         A("PIPO", "mirar_camara", 2), A("PIPO", "senalar", 2, hacia="flower_magic"), A("TOTO", "brazos_arriba", 3),
         A("LULA", "brazos_arriba", 4)],
    # 23 · el néctar
    23: [MU, CAM("izq"),
         *_cast(("ZUMBI", "centro"), ("ABU", "piedras"), ("TOTO", "derecha"), ("PIPO", "hongos"), ("LULA", "frente")),
         P("flower_magic"),
         ON("honey", "ZUMBI", 1, w=0.5), A("ZUMBI", "brazos_arriba", 2), A("TOTO", "senalar", 3, hacia="honey"),
         A("ZUMBI", "abrazar", 4, hacia="TOTO")],
    # 24 · cierre
    24: [MU, CAM("general"),
         *_cast(("ABU", "piedras"), ("PIPO", "frente"), ("LULA", "izquierda"), ("ZUMBI", "centro"), ("TOTO", "derecha")),
         P("flower_magic"),
         A("ABU", "mirar_camara", 0), A("PIPO", "mirar_camara", 1), A("PIPO", "brazos_arriba", 1),
         A("ZUMBI", "brazos_arriba", 3), A("PIPO", "mirar_camara", 4)],
}


# ---- correcciones después de la hoja de control (7/12) ----
# todos cerca de la cámara y de la planta (antes Zumbi y Lula quedaban chiquitas y lejos)
for _v in STAGE13.values():
    lug13(_v)
# gancho: Zumbi entra volando desde la izquierda y choca con Toto, los dos cerca de la cámara
for _it in STAGE13[0]:
    if _it.get("mode") == "pos" and _it["who"] == "ZUMBI":
        _it["at"] = (-2.6, -2.2)
    if _it.get("mode") == "pos" and _it["who"] == "TOTO":
        _it["at"] = (1.4, -1.6)
    if _it.get("mode") == "walk" and _it["who"] == "ZUMBI":
        _it["to"] = (0.4, -1.9)
# el casi-pisotón: plano general; Toto corre hasta el capullo y Zumbi se pone delante, todo cerca de la cámara
STAGE13[21] = [MU, CAM("general"),
               *_cast(("TOTO", (2.8, -1.6)), ("LULA", (-2.8, -2.4)), ("ZUMBI", (-3.0, -0.9)), ("PIPO", (0.9, -2.7))),
               P("bud"),
               dict(mode="walk", who="TOTO", to=(-0.3, -1.2), frm=0, correr=True),
               A("LULA", "temblar", 1), dict(mode="walk", who="ZUMBI", to=(-1.1, -1.0), frm=2, correr=True),
               A("ZUMBI", "brazos_arriba", 2), A("TOTO", "caer", 3), SFX("plop", 3, at="mitad"),
               A("PIPO", "senalar", 5, hacia="ZUMBI")]

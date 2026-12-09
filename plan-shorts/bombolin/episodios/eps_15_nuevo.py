"""Día 15 (jueves 10/12): «¡Lula está MUY enojada!» — historia larga y 100 % original, del subnicho «emociones y
rutinas»: qué hacer con el enojo («la técnica de la tortuga» de Abu Tortu: me escondo en mi caparazón, cuento hasta
tres, respiro, salgo y digo con palabras lo que me pasa).

Retención (reglas del 5/12, 6/12, 7/12 y 9/12):
- gancho de acción en plano cercano: Toto pasa corriendo, ¡pum, barro! en el cuadro de Lula, y Lula se pone roja;
- antes de los 30 s, el ESTRIBILLO de la canción nueva («tortuga»), con gestos para imitar;
- explicación CORTA de cómo ayuda el niño: cuando alguien se enoja, gritar «¡Como la tortuga!» (otro personaje lo
  grita enseguida: nunca hay pausas ni esperas a que conteste);
- la promesa del título (¿cómo se calma el enojo?) se cumple al FINAL: Lula, solita, hace la tortuga y se calma;
- un giro cada 60–90 s (el barro, la tormenta, Zumbi la apura, Toto pisa la colita de Bombolín, Toto se resbala,
  se cae la pintura en la casa de Abu) y humor físico de Toto;
- más variedad de planos y lugares: jardín (vistas general, izquierda y derecha) y la casa de Abu (cuarto);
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


CUADRO_J = (3.5, -0.5)    # dónde está el atril en el jardín
CUADRO_C = (2.2, 2.4)     # y en la casa de Abu


def LIMPIO(frm=0, hasta=None, at=CUADRO_J, **kw):
    return G("easel_rainbow", at, 1.45, frm, hasta, **kw)


def SUCIO(frm=0, hasta=None, at=CUADRO_J, **kw):
    return G("easel_mud", at, 1.45, frm, hasta, **kw)


def RAYO(frm, hasta=None):
    """el rayito amarillo arriba de Lula enojada"""
    return ON("lightning", "LULA", frm, hasta, at=(0.42, -0.05), w=0.28, mano=False, detras=False)


def BARRO_TOTO(frm, hasta=None):
    return ON("mudball", "TOTO", frm, hasta, at=(0.15, 0.7), w=0.22, mano=False, detras=False)


S15 = [
    # 0 · GANCHO: Toto pasa corriendo, ¡pum, barro! y Lula se pone roja
    ("meadow", ["🎨"], "TOTO LULA:angry", [
        L("TOTO", "¡Corro, corro, corro! ¡Uy! ¡Un charco de barro!"),
        L("TOTO", "¡Pum! ¡Splash! ¡Uy, uy, uy!"),
        L("LULA", "¡GRRR! ¡Mi dibujo! ¡Estoy MUY enojada!")]),
    # 1 · Bombolín le habla al niño y arranca la canción
    ("meadow", ["🎨"], "PIPO LULA:angry TOTO", [
        L("PIPO", "¡Hola! ¡Soy Bombolín! ¡Uy! ¡Lula está roja!"),
        L("PIPO", "¡Cuando Lula se enoja, hace truenos!"),
        L("PIPO", "¿Qué hacemos con el enojo? ¡Canta con nosotros!")]),
    ("SONGCLIP", "tortuga", 0.0, 15.1),
    # 3 · esta mañana: Lula pinta su arcoíris
    ("meadow", ["🎨"], "LULA:happy ZUMBI PIPO", [
        L("ABU", "Todo empezó esta mañana, en el jardín."),
        L("LULA", "¡Pinto un arcoíris! Rojo, naranja, amarillo…"),
        L("LULA", "…verde, azul y violeta. ¡Me quedó precioso!"),
        L("ZUMBI", "¡Zzzí! ¡Qué lindo, Lula! ¡Brilla como el sol!"),
        L("PIPO", "¡Es el arcoíris más lindo del mundo!"),
        L("LULA", "Lo hice para regalárselo a Abu Tortu."),
        L("PIPO", "¡A Abu le va a encantar! ¡Le gustan los colores!")]),
    # 4 · Toto juega a la mancha y no mira por dónde corre
    ("meadow", ["🎨"], "TOTO PIPO LULA:happy", [
        L("TOTO", "¡Bombolín, juguemos a la mancha! ¡Te atrapo!"),
        L("PIPO", "¡No me atrapas! ¡Corro rapidísimo!"),
        L("TOTO", "¡Allá voy! ¡No miro, no miro!"),
        L("LULA", "¡Toto, cuidado! ¡Ahí está mi dibujo!"),
        L("TOTO", "¡Uy! ¡Me resbalo en el charco!"),
        L("TOTO", "¡Pum! ¡Splash! ¡Barro por todos lados!")]),
    # 5 · el cuadro manchado: Lula se pone roja y truena
    ("meadow", ["🎨"], "LULA:angry TOTO PIPO ZUMBI", [
        L("LULA", "¡Mi arcoíris! ¡Está todo lleno de barro!"),
        L("LULA", "¡GRRR! ¡Me pongo roja, roja, roja!"),
        L("ZUMBI", "¡Zzzí! ¡Lula hace truenos! ¡Bruuum!"),
        L("PIPO", "¡Ay! ¡Me escondo detrás de Toto!"),
        L("TOTO", "Uy… estoy todo embarrado. Y Lula está furiosa."),
        L("LULA", "¡Toto! ¡Rompiste mi dibujo! ¡GRRR!")]),
    # 6 · la explicación corta: cómo ayuda el niño
    ("meadow", ["🖼"], "ABU PIPO ZUMBI", [
        L("ABU", "¡Necesitamos tu ayuda para calmar a Lula!"),
        L("ABU", "Cuando alguien se enoja, grita: ¡Como la tortuga!"),
        L("PIPO", "¡Así! ¡Como la tortuga!"),
        L("ZUMBI", "¡Zzzí! ¡Qué fácil! ¡Grítalo fuerte!")]),
    # 7 · la tormenta crece: Toto pide perdón y Lula no quiere escuchar
    ("meadow", ["🖼"], "LULA:angry TOTO", [
        L("TOTO", "Lula, perdón… no fue a propósito."),
        L("LULA", "¡No quiero tu perdón! ¡GRRR! ¡Bruuum!"),
        L("TOTO", "¡Uy! ¡Me cae lluvia en la cabeza!"),
        L("TOTO", "¡Tiemblo como una gelatina! ¡Brrr!"),
        L("LULA", "¡Estoy enojada, enojada, enojadísima!"),
        L("TOTO", "Lula está tan enojada… que no me escucha."),
        L("PIPO", "¡Abu! ¡Ayúdanos! ¡Lula no para de tronar!")]),
    # 8 · Abu enseña la tortuga
    ("meadow", ["🖼"], "ABU LULA:angry PIPO ZUMBI TOTO", [
        L("ABU", "Lula, yo también me enojo a veces."),
        L("ABU", "¿Sabes qué hago? ¡Hago como la tortuga!"),
        L("ABU", "Primero, me meto en mi caparazón. ¡Así!"),
        L("ABU", "Cuento hasta tres: uno, dos, tres."),
        L("ABU", "Respiro despacito: fuuuu…"),
        L("ABU", "Salgo y digo con palabras qué me pasa."),
        L("PIPO", "¡Hazlo con nosotros! ¡Escóndete como la tortuga!")]),
    # 9 · primer intento: Zumbi la apura y vuelve el trueno
    ("meadow", ["🖼"], "LULA:angry ZUMBI PIPO", [
        L("LULA", "Bueno… lo intento. Me hago chiquita… uno…"),
        L("ZUMBI", "¡Zzzí! ¿Ya estás bien? ¿Ya? ¿Ya, ya, ya?"),
        L("LULA", "¡Zumbi! ¡Así no puedo! ¡GRRR! ¡Bruuum!"),
        L("ZUMBI", "¡Ay! ¡El trueno me despeinó las antenas!"),
        L("PIPO", "Zumbi, hay que esperar calladitos."),
        L("ZUMBI", "Perdón, Lula. Me quedo quietita. Shhh…")]),
    # 10 · segundo intento con el niño: se calma
    ("meadow", ["🖼"], "LULA:calm PIPO ZUMBI TOTO ABU", [
        L("PIPO", "¡Ayúdala tú también! ¡Como la tortuga!"),
        L("TOTO", "¡Como la tortuga!"),
        L("LULA", "Me hago chiquita… Uno… dos… tres…"),
        L("LULA", "Respiro despacito… fuuuu… fuuuu…"),
        L("ZUMBI", "¡Miren! ¡Lula ya no está roja!"),
        L("LULA", "¡Salgo! Ya estoy más tranquila. Celestita otra vez.")]),
    ("SONGCLIP", "tortuga", 29.9, 44.7),
    # 12 · Lula lo dice con palabras; Toto pide perdón y lo arregla
    ("meadow", ["🧽", "🎨"], "LULA:calm TOTO PIPO", [
        L("LULA", "Toto, estoy enojada porque ensuciaste mi dibujo."),
        L("TOTO", "Perdón, Lula. No miré por dónde corría."),
        L("LULA", "Gracias por decir perdón, Toto."),
        L("TOTO", "¿Y si lo limpio? ¡Traigo mi esponja!"),
        L("TOTO", "Froto, froto, froto… ¡Uy, qué difícil!"),
        L("PIPO", "¡Te ayudo, Toto! ¡Juntos es más fácil!"),
        L("ZUMBI", "¡Yo también! ¡Soplo con mis alitas para secarlo! ¡Zzzí!"),
        L("LULA", "¡Gracias, amigos! Ya no estoy enojada.")]),
    # 13 · Toto pisa la colita de Bombolín: ahora el que se enoja es Bombolín
    ("meadow", ["🎨"], "PIPO TOTO LULA:calm ZUMBI", [
        L("TOTO", "¡Uy! Perdón, Bombolín. Te pisé la colita."),
        L("PIPO", "¡Ay, mi colita! ¡GRRR! ¡Ahora yo estoy enojado!"),
        L("LULA", "¡Bombolín, como la tortuga! ¡Grítalo tú también!"),
        L("PIPO", "Me hago chiquito… uno, dos, tres… fuuuu…"),
        L("PIPO", "Toto, me dolió la colita. Pisa con cuidado."),
        L("TOTO", "¡Perdón! Te doy un abrazo de oso."),
        L("PIPO", "¡Abrazo aceptado! ¡Ya se me pasó!")]),
    # 14 · el cuadro casi limpio… y Toto se resbala otra vez
    ("meadow", ["🎨"], "TOTO LULA:happy PIPO ZUMBI", [
        L("ZUMBI", "¡Miren! ¡El arcoíris ya casi está limpio!"),
        L("TOTO", "¡Lo logramos! ¡Hago el baile de la victoria!"),
        L("TOTO", "¡Uy, uy, uy! ¡Me resbalo otra vez!"),
        L("TOTO", "¡Pum! ¡Barro en la panza! ¡Ja, ja, ja!"),
        L("LULA", "¡Ja, ja, ja! ¡Toto, eres un monstruito de barro!"),
        L("LULA", "Ahora me río. ¡Y me pongo de colores!")]),
    # 15 · Abu invita a cantar
    ("meadow", ["🖼"], "ABU LULA:happy PIPO TOTO ZUMBI", [
        L("ABU", "¡Qué bien lo hicieron! ¿Cantamos la canción de la tortuga?"),
        L("PIPO", "¡Sí! ¡Y hacemos los gestos!"),
        L("LULA", "¡Escóndete, cuenta, respira y sal! ¡Hazlo conmigo!")]),
    ("SONG", "tortuga"),
    # 17 · a la casa de Abu: pintar uno nuevo, todos juntos
    ("room", ["🎨"], "ABU PIPO LULA:happy TOTO ZUMBI", [
        L("ABU", "Vengan a mi casa. ¡Tengo pinturas para todos!"),
        L("LULA", "¡Pintemos un cuadro nuevo, todos juntos!"),
        L("TOTO", "¡Yo pinto un sol naranja, como yo!"),
        L("ZUMBI", "¡Yo pinto flores! ¡Muchas flores! ¡Zzzí!"),
        L("PIPO", "¡Y yo pinto un huevito con lunares azules!"),
        L("LULA", "¡Y yo, el arcoíris más grande de todos!"),
        L("ABU", "¡Y yo, una tortuguita dentro de su caparazón!"),
        L("TOTO", "¡Pinto, pinto, pinto! ¡Uy! ¡Me pinté la nariz!")]),
    # 18 · se cae la pintura sobre Lula: esta vez ella sola hace la tortuga
    ("room", ["🎨"], "LULA:angry ZUMBI PIPO TOTO", [
        L("ZUMBI", "¡Uy! ¡Choqué el pincel! ¡Te manché, Lula!"),
        L("LULA", "¡Ay! ¡Pintura en mi nube! ¡GRRR!"),
        L("PIPO", "¡Oh, no! ¡Lula se pone roja otra vez!"),
        L("LULA", "Espera… ¡Esta vez lo hago solita!"),
        L("LULA", "Me hago chiquita… uno, dos, tres… fuuuu…"),
        L("LULA", "Zumbi, no me gustó. Ten más cuidado, ¿sí?"),
        L("ZUMBI", "¡Sí, Lula! Perdón. ¡Qué bien te calmaste!")]),
    # 19 · el cuadro terminado y el regalo para Abu
    ("room", ["🎨"], "LULA:happy ABU PIPO TOTO ZUMBI", [
        L("LULA", "¡Terminamos! ¡Abu, este cuadro es para ti!"),
        L("ABU", "¡Qué hermoso! Lo hicieron entre todos."),
        L("TOTO", "¡Y sin barro! ¡Bueno… casi sin barro!"),
        L("LULA", "Hoy aprendí que enojarse está bien…"),
        L("LULA", "…pero lo dejo salir como la tortuga."),
        L("ABU", "¡Un abrazo de tortuga para todos!"),
        L("ZUMBI", "¡Lo colgamos en la pared! ¡Zzzí! ¡Queda precioso!")]),
    # 20 · cierre: el chico también puede hacer la tortuga
    ("room", ["🖼"], "PIPO LULA:happy TOTO ZUMBI ABU", [
        L("ABU", "Todos nos enojamos a veces. ¡Hasta las tortugas!"),
        L("PIPO", "Cuando te enojes, ¡acuérdate de la tortuga!"),
        L("LULA", "¡Escóndete, cuenta hasta tres, respira y sal!"),
        L("ZUMBI", "¡Y di con palabras lo que te pasa! ¡Zzzí!"),
        L("TOTO", "¡Y mira por dónde corres! ¡Ja, ja, ja!"),
        L("LULA", "¡Gracias por ayudarme a calmarme! ¡Eres genial!"),
        L("PIPO", "¡Un, dos, tres, a descubrir otra vez!")]),
]

STAGE15 = {
    # 0 · gancho en plano cercano
    0: [MU, CAM("der"),
        *_cast(("TOTO", "centro"), ("LULA", "derecha")),
        LIMPIO(0, 0, mostrar=True), SUCIO(1, mostrar=True),
        dict(mode="walk", who="TOTO", to=(2.5, -0.7), frm=0, correr=True),
        A("TOTO", "caer", 1), SFX("barro", 1), BARRO_TOTO(1),
        RAYO(2), SFX("trueno", 2), A("LULA", "temblar", 2)],
    1: [MU, CAM("general"),
        *_cast(("PIPO", "frente"), ("LULA", "derecha"), ("TOTO", "centro")),
        SUCIO(0), RAYO(0), BARRO_TOTO(0),
        A("PIPO", "mirar_camara", 0), A("PIPO", "senalar", 0, hacia="LULA"), SFX("trueno", 1),
        A("LULA", "temblar", 1), A("PIPO", "mirar_camara", 2)],
    # 3 · esta mañana: Lula pinta
    3: [MU, CAM("der"),
        *_cast(("LULA", "derecha"), ("ZUMBI", "centro"), ("PIPO", "frente")),
        LIMPIO(0, mostrar=True), ON("paints", "LULA", 1, 2),
        A("LULA", "brazos_arriba", 2), dict(mode="sparkle", who="LULA", frm=2),
        A("ZUMBI", "senalar", 3, hacia="easel_rainbow"), A("PIPO", "brazos_arriba", 4), A("LULA", "mirar_camara", 5)],
    # 4 · la mancha: Toto corre sin mirar y se resbala en el charco
    4: [MU, CAM("general"),
        *_cast(("TOTO", "hongos"), ("PIPO", "centro"), ("LULA", "derecha")),
        LIMPIO(0, 4, mostrar=True), SUCIO(5, mostrar=True),
        dict(mode="walk", who="PIPO", to="frente", frm=1, correr=True),
        dict(mode="walk", who="TOTO", to=(2.5, -0.7), frm=2, correr=True),
        A("LULA", "senalar", 3, hacia="easel_rainbow"), A("TOTO", "caer", 4),
        SFX("barro", 5), BARRO_TOTO(5), A("LULA", "temblar", 5)],
    # 5 · el cuadro manchado: Lula roja y truenos
    5: [MU, CAM("der"),
        *_cast(("LULA", "derecha"), ("TOTO", "centro"), ("ZUMBI", "izquierda"), ("PIPO", "hongos")),
        SUCIO(0, mostrar=True), BARRO_TOTO(0), RAYO(1),
        A("LULA", "senalar", 0, hacia="easel_mud"), A("LULA", "temblar", 1), SFX("trueno", 2),
        A("ZUMBI", "temblar", 2), dict(mode="walk", who="PIPO", to=(-0.6, -0.7), frm=3),
        A("PIPO", "esconderse", 3, hacia="TOTO"), A("TOTO", "agacharse", 4), SFX("trueno", 5),
        A("LULA", "senalar", 5, hacia="TOTO")],
    # 6 · la explicación
    6: [MU, CAM("izq"),
        *_cast(("ABU", "centro"), ("PIPO", "frente"), ("ZUMBI", "izquierda")),
        A("ABU", "mirar_camara", 0), A("ABU", "agacharse", 1), A("PIPO", "brazos_arriba", 2),
        A("PIPO", "agacharse", 2), A("ZUMBI", "mirar_camara", 3)],
    # 7 · la tormenta
    7: [MU, CAM("der"),
        *_cast(("TOTO", "centro"), ("LULA", "derecha")),
        SUCIO(0), BARRO_TOTO(0), RAYO(1),
        A("TOTO", "agacharse", 0), SFX("trueno", 1), A("LULA", "temblar", 1),
        A("TOTO", "temblar", 2, hasta=3), A("LULA", "brazos_arriba", 4), A("TOTO", "mirar_camara", 5)],
    # 8 · Abu enseña la tortuga
    8: [MU, CAM("general"),
        *_cast(("ABU", "frente"), ("LULA", "derecha"), ("PIPO", "centro"), ("ZUMBI", "izquierda"), ("TOTO", "hongos")),
        RAYO(0, 1), BARRO_TOTO(0),
        A("ABU", "mirar_camara", 1), A("ABU", "agacharse", 2), A("ABU", "agacharse", 3),
        A("ABU", "estirarse", 4), A("ABU", "brazos_arriba", 5),
        A("PIPO", "mirar_camara", 6), A("PIPO", "agacharse", 6), A("ZUMBI", "agacharse", 6)],
    # 9 · primer intento falla
    9: [MU, CAM("izq"),
        *_cast(("LULA", "centro"), ("ZUMBI", "frente"), ("PIPO", "izquierda")),
        A("LULA", "agacharse", 0), dict(mode="walk", who="ZUMBI", to=(-0.6, -2.0), frm=1),
        A("ZUMBI", "saltar_alto", 1), RAYO(2, 2), SFX("trueno", 2), A("LULA", "temblar", 2),
        A("ZUMBI", "caer", 3), A("PIPO", "senalar", 4, hacia="ZUMBI"), A("ZUMBI", "agacharse", 5)],
    # 10 · segundo intento: se calma
    10: [MU, CAM("general"),
         *_cast(("LULA", "frente"), ("PIPO", "izquierda"), ("ZUMBI", "derecha"), ("TOTO", "hongos"), ("ABU", "piedras")),
         BARRO_TOTO(0),
         A("PIPO", "mirar_camara", 0), A("TOTO", "brazos_arriba", 1), A("LULA", "agacharse", 2),
         A("LULA", "estirarse", 3), A("ZUMBI", "senalar", 4, hacia="LULA"), dict(mode="sparkle", who="LULA", frm=5),
         A("LULA", "brazos_arriba", 5)],
    # 12 · con palabras; Toto limpia con la esponja
    12: [MU, CAM("der"),
         *_cast(("LULA", "frente"), ("TOTO", (1.4, -1.2)), ("PIPO", "centro")),
         SUCIO(0), BARRO_TOTO(0, 2),
         A("LULA", "senalar", 0, hacia="easel_mud"), A("TOTO", "agacharse", 1), A("LULA", "abrazar", 2, hacia="TOTO"),
         ON("sponge", "TOTO", 3), A("TOTO", "saltar_alto", 3),
         dict(mode="walk", who="TOTO", to=(2.9, -0.7), frm=4), dict(mode="walk", who="LULA", to=(-0.8, -2.2), frm=4), A("TOTO", "temblar", 4),
         dict(mode="walk", who="PIPO", to=(2.3, -1.2), frm=5), A("PIPO", "brazos_arriba", 5)],
    # 13 · la colita de Bombolín
    13: [MU, CAM("general"),
         *_cast(("PIPO", "centro"), ("TOTO", "derecha"), ("LULA", "hongos"), ("ZUMBI", "izquierda")),
         SUCIO(0),
         A("TOTO", "agacharse", 0), A("PIPO", "saltar_alto", 1), A("PIPO", "temblar", 1),
         A("LULA", "mirar_camara", 2), A("PIPO", "agacharse", 3), A("PIPO", "senalar", 4, hacia="TOTO"),
         A("TOTO", "abrazar", 5, hacia="PIPO"), A("PIPO", "abrazar", 6, hacia="TOTO")],
    # 14 · casi limpio… y Toto se resbala otra vez
    14: [MU, CAM("der"),
         *_cast(("TOTO", "centro"), ("LULA", "derecha"), ("PIPO", "frente"), ("ZUMBI", "hongos")),
         LIMPIO(0, mostrar=True), dict(mode="sparkle", who="ZUMBI", frm=0),
         A("ZUMBI", "senalar", 0, hacia="easel_rainbow"), A("TOTO", "girar", 1), A("TOTO", "saltar_alto", 1),
         A("TOTO", "caer", 2), SFX("barro", 3), BARRO_TOTO(3), A("LULA", "saltar_alto", 4),
         dict(mode="sparkle", who="LULA", frm=5), A("LULA", "brazos_arriba", 5)],
    # 15 · invitación a cantar
    15: [MU, CAM("general"),
         *_cast(("ABU", "piedras"), ("LULA", "centro"), ("PIPO", "frente"), ("TOTO", "derecha"), ("ZUMBI", "izquierda")),
         LIMPIO(0), BARRO_TOTO(0),
         A("ABU", "brazos_arriba", 0), A("PIPO", "saltar_alto", 1), A("LULA", "mirar_camara", 2), A("LULA", "agacharse", 2)],
    # 17 · en la casa de Abu
    17: [MU, CAM("general"),
         *_cast(("ABU", "izquierda"), ("PIPO", "frente"), ("LULA", "centro"), ("TOTO", "derecha"), ("ZUMBI", "alfombra")),
         G("easel_rainbow", CUADRO_C, 1.45, 1, mostrar=True), ON("paints", "LULA", 1),
         A("ABU", "brazos_arriba", 0), A("LULA", "brazos_arriba", 1), A("TOTO", "saltar_alto", 2),
         A("ZUMBI", "girar", 3), A("PIPO", "senalar", 4, hacia="easel_rainbow"), dict(mode="sparkle", who="LULA", frm=5)],
    # 18 · la pintura sobre Lula
    18: [MU, CAM("general"),
         *_cast(("LULA", "frente"), ("ZUMBI", "izquierda"), ("PIPO", "centro"), ("TOTO", "derecha")),
         G("easel_rainbow", CUADRO_C, 1.45, mostrar=True),
         A("ZUMBI", "caer", 0), SFX("plop", 0), RAYO(1, 2), SFX("trueno", 1), A("LULA", "temblar", 1),
         A("PIPO", "senalar", 2, hacia="LULA"), A("LULA", "mirar_camara", 3), A("LULA", "agacharse", 4),
         A("LULA", "estirarse", 5), A("ZUMBI", "abrazar", 6, hacia="LULA")],
    # 19 · el cuadro para Abu
    19: [MU, CAM("general"),
         *_cast(("LULA", "centro"), ("ABU", "izquierda"), ("PIPO", "frente"), ("TOTO", "derecha"), ("ZUMBI", "alfombra")),
         G("easel_rainbow", CUADRO_C, 1.45, mostrar=True), dict(mode="sparkle", who="LULA", frm=0),
         A("LULA", "senalar", 0, hacia="ABU"), A("ABU", "brazos_arriba", 1), A("TOTO", "saltar_alto", 2),
         A("LULA", "mirar_camara", 3), A("LULA", "agacharse", 4), A("ABU", "abrazar", 5, hacia="LULA")],
    # 20 · cierre
    20: [MU, CAM("general"),
         *_cast(("ABU", "izquierda"), ("PIPO", "frente"), ("LULA", "centro"), ("TOTO", "derecha"), ("ZUMBI", "alfombra")),
         G("easel_rainbow", CUADRO_C, 1.45),
         A("ABU", "mirar_camara", 0), A("PIPO", "mirar_camara", 1), A("LULA", "agacharse", 2),
         A("ZUMBI", "mirar_camara", 3), A("TOTO", "saltar_alto", 4), A("PIPO", "brazos_arriba", 5)],
}

# los lugares cercanos del jardín (planta13.LUG13) solo en las escenas del jardín (en el cuarto valen sus nombres)
for _k, _v in STAGE15.items():
    if isinstance(S15[_k], tuple) and S15[_k][0] == "meadow":
        lug13(_v)

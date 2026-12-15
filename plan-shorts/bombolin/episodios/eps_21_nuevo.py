"""Día 21 (jueves 17/12): «¡Se apagaron las luces del árbol!» — historia navideña 100 % original en el cuarto de la
Navidad, de noche. Subnicho «miedo a la oscuridad»: se apagan las luces del árbol, Lula tiene miedo, siguen la tira de
luces con la linterna de Abu, la sombra «monstruo» es un conejito hecho con la mano, la linterna se queda sin pilas…
y Lula descubre que cuando se anima, BRILLA: ella es la luz que los lleva hasta el ropero. Encuentran la lucecita
nueva, la cambian y prenden el árbol con la cuenta regresiva de la canción.

Retención (reglas del 5/12 al 13/12):
- el PRIMER CUADRO es la miniatura: Toto grande, con la boca muy abierta, alumbrado por la linterna en el cuarto oscuro;
- la historia siempre va hacia adelante (sin «todo empezó esta mañana»);
- antes de los 30 s, el ESTRIBILLO de la canción nueva («luces», «¡Cinco, cuatro, tres… luz!»);
- explicación CORTA de cómo ayuda el niño: cuando Lula tiene miedo, contar «¡cinco, cuatro, tres, dos, uno!» y gritar
  «¡no hay miedo ninguno!» (otro personaje lo hace enseguida: nunca hay pausas). También hace un conejito con la mano
  y respira con Lula;
- humor físico de Toto cada minuto (se asusta con el bastón de Abu, se le cae el ropero encima, patina con la tira);
- la promesa del título (¿se prenden las luces?) se cumple al FINAL, con la cuenta regresiva.
Objetos 3D nuevos en 3d/objetos21.py: bulb21_off, bulb21_on, lights21, ornbox21.
Motor: dict(mode="apagon", ...) en episode.py (oscuridad con luces: Lula, la linterna, la luna, sombras chinescas).
"""
from vivos import OBJ

MU = dict(mode="mundo")
CN = dict(mode="theme", name="cuarto_navidad")

ARBOL = (0.3, 3.5)
TIRA = (-1.6, 1.0)       # la tira de luces suelta en el piso (de ahí sale el cable)
ROPERO = (5.8, 0.2)     # delante del ropero
CAJA = (6.9, 0.4)        # la caja de los adornos, al pie del ropero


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
    d = dict(sp=sp, em="•", mode="ground", at=at, alto=alto, frm=frm, **kw)
    if hasta is not None:
        d["hasta"] = hasta
    return d


def ON(sp, who, frm=0, hasta=None, at=(0.45, 0.55), w=0.4, **kw):
    d = dict(sp=sp, em="•", mode="on", who=who, at=at, w=w, frm=frm, **kw)
    if hasta is not None:
        d["hasta"] = hasta
    return d


def OSC(*luces, caras=0.13, alpha=0.86, frm=0, hasta=None, **kw):
    """El cuarto a oscuras: solo alumbran las luces que se nombran (y las caras se ven apenas)."""
    d = dict(mode="apagon", frm=frm, luces=list(luces), caras=caras, alpha=alpha, **kw)
    if hasta is not None:
        d["hasta"] = hasta
    return d


LINT_ABU = dict(who="ABU", dx=0.09, dy=0.04, r=0.22)      # la linterna de Abu alumbra delante de ella
LINT_TOTO = dict(who="TOTO", dx=0.0, dy=-0.02, r=0.26)
LUNA = dict(at=(0.62, 0.18), r=0.16)                        # la luz de la luna por la ventana
LULA_BRILLA = dict(who="LULA", r=0.34, calida=True)


S21 = [
    # 0 · GANCHO (= la miniatura): Toto con la boca abierta, alumbrado por la linterna en el cuarto oscuro
    ("room", ["🎄"], "TOTO LULA:sad PIPO", [
        L("TOTO", "¡Uy, uy, uy! ¡Se apagaron las luces del árbol!"),
        L("LULA", "¡Ay! ¡Está todo oscuro! ¡Tengo miedo!"),
        L("PIPO", "¡Tranquila, Lula! ¡Estamos aquí contigo!")]),
    # 1 · Bombolín le habla al niño: la explicación corta
    ("room", ["🔦"], "PIPO ABU ZUMBI LULA:sad TOTO", [
        L("PIPO", "¡Hola! ¡Soy Bombolín! ¡Esta noche se apagó el árbol de Navidad!"),
        L("ABU", "¡Aquí traigo mi linterna! ¡Clic!"),
        L("PIPO", "Si Lula tiene miedo, cuenta conmigo: ¡cinco, cuatro, tres, dos, uno!"),
        L("ZUMBI", "¡Zzzí! ¡Y gritamos fuerte: no hay miedo ninguno!"),
        L("LULA", "¿Me ayudan? ¡Gracias, amigos!"),
        L("TOTO", "¡A cantar, que cantando se va el miedo!")]),
    ("SONGCLIP", "luces", 0.0, 12.6),
    # 3 · ¿por qué se apagó?
    ("room", ["🎄"], "ABU TOTO PIPO ZUMBI", [
        L("ABU", "¿Por qué se apagó el árbol? ¡Vamos a averiguarlo!"),
        L("TOTO", "¡Yo sé! ¡Se cansó de brillar y se fue a dormir!"),
        L("PIPO", "¡Ja, ja, ja! ¡Los árboles no duermen, Toto!"),
        L("ZUMBI", "¡Zzzí! ¡Miren! ¡Hay un cable de lucecitas en el piso!"),
        L("ABU", "Sigamos el cable con la linterna, despacito.")]),
    # 4 · Toto va primero… y se asusta con el bastón de Abu
    ("room", ["😱"], "TOTO ABU LULA:sad PIPO", [
        L("TOTO", "¡Yo voy primero! ¡Soy muy valiente!"),
        L("TOTO", "Paso, paso, paso… ¡Uy! ¡Algo me tocó!"),
        L("LULA", "¡Ay! ¿Es un monstruo?"),
        L("ABU", "¡No, Toto! ¡Era mi bastón! ¡Perdón!"),
        L("PIPO", "¡Ja, ja, ja! ¡Toto saltó hasta el techo!")]),
    # 5 · el juego de las voces en la oscuridad
    ("room", ["🗣"], "PIPO ZUMBI TOTO LULA:sad", [
        L("PIPO", "¡Juguemos a encontrarnos con la voz! ¿Dónde está Zumbi?"),
        L("ZUMBI", "¡Bzzz, bzzz! ¡Aquí, junto al árbol!"),
        L("PIPO", "¿Y dónde está Toto?"),
        L("TOTO", "¡Uy, uy, uy! ¡Aquí, junto a la mesita!"),
        L("PIPO", "¡Haz el sonido de una abejita con nosotros! ¡Bzzz!"),
        L("LULA", "¡Bzzz! ¡Ja, ja! ¡Así me siento menos solita!")]),
    # 6 · la sombra gigante en la pared
    ("room", ["👻"], "ZUMBI LULA:sad PIPO TOTO", [
        L("ZUMBI", "¡Zzzí! ¡Miren la pared! ¡Una sombra gigante!"),
        L("LULA", "¡Ay, ay, ay! ¡Tiene orejas larguísimas!"),
        L("PIPO", "¡Es mi mano! ¡Hago un conejito con la linterna!"),
        L("PIPO", "¡Haz tú también un conejito con tu mano!"),
        L("TOTO", "¡Salta, conejito, salta!"),
        L("LULA", "¡Ja, ja! ¡Las sombras no muerden!")]),
    # 7 · Lula cuenta su miedo y respiran juntos
    ("room", ["💙"], "LULA:sad ABU PIPO", [
        L("LULA", "Es que en la oscuridad no veo nada… y me imagino cosas."),
        L("ABU", "Es normal tener miedo, Lula. A todos nos pasa."),
        L("ABU", "Yo de chiquita me escondía en mi caparazón."),
        L("PIPO", "¡Respira con Lula! ¡Inflamos la pancita… y soltamos! ¡Fuuu!"),
        L("LULA", "¡Fuuu! Ya estoy un poquito mejor.")]),
    # 8 · la tira de luces llega al árbol: ¡una lucecita está quemada!
    ("room", ["💡"], "ZUMBI ABU TOTO PIPO", [
        L("ZUMBI", "¡Zzzí! ¡El cable de lucecitas llega hasta el árbol!"),
        L("ABU", "Miren de cerca las lucecitas, una por una."),
        L("TOTO", "Roja, amarilla, azul… ¡y esta está negra!"),
        L("ABU", "Esa lucecita se quemó. Por eso se apagaron todas."),
        L("PIPO", "¡Hay que cambiarla por una nueva!")]),
    # 9 · ¿dónde hay una lucecita nueva? En el ropero oscuro
    ("room", ["🚪"], "ABU TOTO LULA:sad PIPO", [
        L("ABU", "Hay lucecitas nuevas en la caja de los adornos."),
        L("ABU", "Está guardada en el ropero."),
        L("TOTO", "¿En el ropero? ¡Pero el ropero está oscurísimo!"),
        L("LULA", "Uy… ahí no quiero ir."),
        L("PIPO", "¡Vamos todos juntos! ¡Juntos es más fácil!")]),
    # 10 · ¡la linterna se queda sin pilas!
    ("room", ["🔦"], "ABU TOTO ZUMBI PIPO", [
        L("ABU", "¡Oh, no! ¡La linterna se está apagando!"),
        L("TOTO", "¡Uy, uy, uy! ¡Ahora sí está todo negro!"),
        L("ZUMBI", "¡Zzzí! ¡No veo ni mis alitas!"),
        L("PIPO", "¡No se suelten! ¡Tómense de la mano!")]),
    # 11 · ¡Lula brilla!
    ("room", ["✨"], "LULA:happy PIPO ABU TOTO", [
        L("LULA", "Esperen… ¡veo una lucecita amarilla!"),
        L("PIPO", "¡Lula! ¡Eres tú! ¡Estás brillando!"),
        L("LULA", "¿Yo? ¡Cuando me siento valiente, brillo!"),
        L("ABU", "Tu valentía es una luz, Lula."),
        L("TOTO", "¡Lula es nuestra linterna! ¡Bravo!")]),
    # 12 · Lula invita a cantar
    ("room", ["🎵"], "LULA:happy ZUMBI", [
        L("LULA", "¡Y si canto, brillo más! ¡Canta conmigo!"),
        L("ZUMBI", "¡Zzzí! ¡Bajito en lo oscuro, y fuerte con la luz!")]),
    ("SONG", "luces"),
    # 14 · Lula alumbra el camino hasta el ropero
    ("room", ["🚪"], "LULA:happy ZUMBI TOTO PIPO", [
        L("LULA", "¡Síganme! ¡Yo los alumbro!"),
        L("ZUMBI", "¡Zzzí! ¡Qué lindo se ve todo con tu luz!"),
        L("TOTO", "¡Ahí está el ropero!"),
        L("PIPO", "¡Ábrelo tú, Toto! ¡Eres valiente!"),
        L("TOTO", "¡Uno, dos, tres… ñiiiic!")]),
    # 15 · ¡todo se le cae encima a Toto!
    ("room", ["🧣"], "TOTO LULA:happy ZUMBI", [
        L("TOTO", "¡Uy! ¡Cuántas cosas! ¿Dónde está la caja?"),
        L("TOTO", "¡Esta tiene bufandas! ¡Esta, gorritos!"),
        L("TOTO", "¡Uy, uy, uy! ¡Se me cayó todo encima! ¡Pum!"),
        L("LULA", "¡Ja, ja, ja! ¡Toto parece un muñeco de nieve!"),
        L("ZUMBI", "¡Zzzí! ¡Y miren! ¡Ahí está la caja de los adornos!")]),
    # 16 · la caja de los adornos: ¡la lucecita nueva!
    ("room", ["📦"], "ABU PIPO LULA:happy ZUMBI", [
        L("ABU", "A ver… bolitas, estrellas, guirnaldas…"),
        L("ABU", "¡Y aquí está! ¡Una lucecita nueva!"),
        L("PIPO", "¡La encontramos! ¡Bravo, Lula, por alumbrarnos!"),
        L("LULA", "¡Brillo más cuando estoy contenta!"),
        L("ZUMBI", "¡Zzzí! ¡Llevémosla al árbol, rapidito!")]),
    # 17 · toc, toc, toc en la ventana (y la respuesta enseguida)
    ("room", ["🌙"], "TOTO LULA:happy PIPO ABU", [
        L("TOTO", "¡Shhh! ¿Escucharon? ¡Toc, toc, toc!"),
        L("LULA", "¿Quién está ahí?"),
        L("PIPO", "¡Es la rama del pino de afuera! ¡La mueve el viento!"),
        L("ABU", "Y miren qué luna tan grande. La noche también tiene luces."),
        L("LULA", "¡Qué linda! ¡La luna nos cuida!")]),
    # 18 · cambian la lucecita
    ("room", ["💡"], "ABU TOTO PIPO ZUMBI LULA:happy", [
        L("ABU", "Primero, quito la lucecita quemada…"),
        L("ABU", "…la dejo aquí… y pongo la nueva. ¡Clic!"),
        L("TOTO", "¿Se prende? ¿Se prende? ¿Se prende?"),
        L("ZUMBI", "¡Zzzí! ¡Todavía no! ¡Falta la cuenta!"),
        L("PIPO", "¡Cuenta con nosotros, bien fuerte!")]),
    # 19 · ¡la cuenta regresiva y se prenden las luces! (la promesa del título)
    ("room", ["🎄"], "ZUMBI TOTO LULA:happy PIPO ABU", [
        L("ZUMBI", "¡Cinco! ¡Cuatro!"),
        L("TOTO", "¡Tres! ¡Dos!"),
        L("LULA", "¡Uno!"),
        L("PIPO", "¡LUZ!"),
        L("TOTO", "¡Uy, uy, uy! ¡Se prendieron las luces del árbol!"),
        L("LULA", "¡Qué lindo brilla! ¡Y yo también!")]),
    ("SONGCLIP", "luces", 82.6, 95.9),
    # 21 · lo que aprendieron
    ("room", ["💛"], "LULA:happy ABU PIPO TOTO", [
        L("LULA", "Ya no le tengo tanto miedo a la oscuridad."),
        L("ABU", "Porque descubriste que tienes tu propia luz."),
        L("PIPO", "¡Y que con amigos, todo es más fácil!"),
        L("TOTO", "¡Y que las sombras son conejitos! ¡Ja, ja, ja!")]),
    # 22 · cierre
    ("room", ["🎄"], "PIPO LULA:happy ZUMBI ABU TOTO", [
        L("PIPO", "¿Y tú? ¿Qué haces cuando tienes miedo a la oscuridad?"),
        L("LULA", "¡Respiras, buscas a un amigo… y cuentas hasta cinco!"),
        L("ZUMBI", "¡Zzzí! ¡Y prendes una lucecita!"),
        L("PIPO", "¡Un, dos, tres, a descubrir otra vez!")]),
]

STAGE21 = {
    # 0 · gancho en primer plano: Toto con la boca abierta y la linterna
    0: [MU, CN, CAM("general"), OSC(LINT_TOTO, LUNA),
        *_cast(("TOTO", (0.4, 0.4)), ("LULA", (-2.2, 1.2)), ("PIPO", (2.2, 0.6))),
        ON("flashlight", "TOTO", 0, w=0.4, mano=False, detras=False),
        A("TOTO", "mirar_camara", 0), dict(mode="cara", who="TOTO", que="sorpresa", frm=0, hasta=0),
        A("LULA", "temblar", 1), A("PIPO", "abrazar", 2, hacia="LULA")],
    # 1 · explicación (Abu prende la linterna)
    1: [MU, CN, CAM("general"), OSC(LINT_ABU, LUNA, dict(who="PIPO", r=0.2), caras=0.16),
        *_cast(("PIPO", "frente"), ("ABU", (2.6, 0.6)), ("ZUMBI", (-2.2, -0.4)), ("LULA", (-3.6, 0.8)),
               ("TOTO", (1.4, -0.6))),
        ON("flashlight", "ABU", 0, w=0.4), SFX("ding", 1),
        A("PIPO", "mirar_camara", 0), A("ABU", "brazos_arriba", 1), A("PIPO", "mirar_camara", 2),
        A("PIPO", "brazos_arriba", 2), A("ZUMBI", "saltar_alto", 3), A("LULA", "girar", 4), A("TOTO", "brazos_arriba", 5)],
    # 3 · ¿por qué se apagó? (la tira de luces en el piso)
    3: [MU, CN, CAM("general"), OSC(LINT_ABU, dict(at=(0.42, 0.72), r=0.17)),
        *_cast(("ABU", (1.8, 0.6)), ("TOTO", (-0.4, -0.4)), ("PIPO", (2.6, -0.8)), ("ZUMBI", (-2.6, 0.2))),
        ON("flashlight", "ABU", 0, w=0.4), G("lights21", TIRA, 0.45, 0),
        A("ABU", "senalar", 0, hacia="arbol"), A("TOTO", "dormir", 1), A("PIPO", "senalar", 2, hacia="TOTO"),
        A("ZUMBI", "senalar", 3, hacia="lights21"), A("ABU", "agacharse", 4)],
    # 4 · Toto va primero y se asusta con el bastón
    4: [MU, CN, CAM("izq"), OSC(LINT_ABU, dict(who="TOTO", r=0.18)),
        *_cast(("TOTO", (-1.2, 1.4)), ("ABU", (0.4, 0.8)), ("LULA", (-3.4, 2.2)), ("PIPO", (1.8, 0.2))),
        ON("flashlight", "ABU", 0, w=0.4), G("lights21", TIRA, 0.45, 0),
        A("TOTO", "mirar_camara", 0), dict(mode="walk", who="TOTO", to=(-2.4, 2.2), frm=1),
        A("TOTO", "saltar_alto", 1), dict(mode="cara", who="TOTO", que="sorpresa", frm=1, hasta=2), SFX("boing", 1, at="fin"),
        A("LULA", "temblar", 2), A("ABU", "agacharse", 3), A("PIPO", "senalar", 4, hacia="TOTO"),
        A("TOTO", "saltar_alto", 4)],
    # 5 · encontrarse con la voz
    5: [MU, CN, CAM("general"), OSC(dict(who="ZUMBI", r=0.2), LUNA, caras=0.15),
        *_cast(("PIPO", "frente"), ("ZUMBI", "junto_arbol_izq"), ("TOTO", "detras_mesita"), ("LULA", (2.4, 0.4))),
        A("PIPO", "mirar_camara", 0), A("ZUMBI", "girar", 1), A("TOTO", "brazos_arriba", 3),
        A("PIPO", "mirar_camara", 4), A("LULA", "saltar_alto", 5)],
    # 6 · la sombra gigante (un «monstruo» con orejas): era el conejito de la mano de Bombolín
    6: [MU, CN, CAM("general"),
        OSC(dict(at=(0.3, 0.32), r=0.2, sombra="gigante"), frm=0, hasta=1),
        OSC(dict(at=(0.3, 0.32), r=0.2, sombra="conejo"), dict(who="PIPO", r=0.18), frm=2),
        *_cast(("ZUMBI", (1.0, 0.2)), ("LULA", (2.6, 0.8)), ("PIPO", (-1.2, -0.4)), ("TOTO", (0.4, -0.8))),
        ON("flashlight", "PIPO", 2, w=0.4, magia=True),
        A("ZUMBI", "senalar", 0, hacia="cuadro"), A("LULA", "temblar", 1), A("PIPO", "brazos_arriba", 2),
        A("PIPO", "mirar_camara", 3), A("TOTO", "saltar_alto", 4), A("LULA", "saltar_alto", 5)],
    # 7 · el miedo de Lula y la respiración
    7: [MU, CN, CAM("der"), OSC(LINT_ABU, dict(who="LULA", r=0.2), LUNA, caras=0.16),
        *_cast(("LULA", (0.6, 1.0)), ("ABU", (2.6, 1.4)), ("PIPO", (-1.0, 0.2))),
        ON("flashlight", "ABU", 0, w=0.4),
        A("LULA", "agacharse", 0), A("ABU", "abrazar", 1, hacia="LULA"), A("ABU", "esconderse", 2),
        A("PIPO", "mirar_camara", 3), A("PIPO", "estirarse", 3), A("LULA", "estirarse", 4)],
    # 8 · la lucecita quemada en el árbol
    8: [MU, CN, CAM("general"), OSC(LINT_ABU, dict(at=(0.5, 0.42), r=0.2)),
        *_cast(("ZUMBI", "junto_arbol_izq"), ("ABU", (1.6, 2.4)), ("TOTO", (-0.6, 2.0)), ("PIPO", (2.6, 1.2))),
        ON("flashlight", "ABU", 0, w=0.4), G("lights21", TIRA, 0.45, 0),
        A("ZUMBI", "senalar", 0, hacia="arbol"), A("ABU", "senalar", 1, hacia="arbol"),
        G("bulb21_off", (-0.4, 1.0), 0.75, 2, mostrar=True, magia=True), A("TOTO", "senalar", 2, hacia="bulb21_off"),
        dict(mode="cara", who="TOTO", que="sorpresa", frm=2, hasta=2), A("ABU", "mirar_camara", 3),
        A("PIPO", "brazos_arriba", 4)],
    # 9 · el ropero oscuro
    9: [MU, CN, CAM("der"), OSC(LINT_ABU, dict(who="PIPO", r=0.18), caras=0.15),
        *_cast(("ABU", (3.4, 1.0)), ("TOTO", (1.6, 0.0)), ("LULA", (-0.2, 1.2)), ("PIPO", (0.6, -0.8))),
        ON("flashlight", "ABU", 0, w=0.4),
        A("ABU", "mirar_camara", 0), A("ABU", "senalar", 1, hacia="ropero"), A("TOTO", "temblar", 2),
        dict(mode="cara", who="TOTO", que="sorpresa", frm=2, hasta=2), A("LULA", "esconderse", 3),
        A("PIPO", "brazos_arriba", 4)],
    # 10 · la linterna se apaga
    10: [MU, CN, CAM("general"),
         OSC(LINT_ABU, frm=0, hasta=0, alpha=0.88, caras=0.12),
         OSC(frm=1, alpha=0.95, caras=0.1),
         *_cast(("ABU", (1.8, 0.4)), ("TOTO", (0.2, -0.4)), ("ZUMBI", (-1.8, 0.0)), ("PIPO", (-0.6, -1.0))),
         ON("flashlight", "ABU", 0, w=0.4), A("ABU", "temblar", 0),
         A("TOTO", "temblar", 1), dict(mode="cara", who="TOTO", que="sorpresa", frm=1, hasta=1),
         A("ZUMBI", "girar", 2), A("PIPO", "brazos_arriba", 3)],
    # 11 · ¡Lula brilla!
    11: [MU, CN, CAM("general"),
         OSC(dict(who="LULA", r=0.12, calida=True), frm=0, hasta=0, alpha=0.95, caras=0.1),
         OSC(LULA_BRILLA, frm=1, alpha=0.9, caras=0.12),
         *_cast(("LULA", (0.0, 0.6)), ("PIPO", (-1.8, -0.4)), ("ABU", (2.2, 0.8)), ("TOTO", (1.2, -0.8))),
         A("LULA", "mirar_camara", 0), A("PIPO", "senalar", 1, hacia="LULA"), dict(mode="sparkle", who="LULA"),
         A("LULA", "saltar_alto", 2), A("ABU", "abrazar", 3, hacia="LULA"), A("TOTO", "brazos_arriba", 4)],
    # 12 · Lula invita a cantar
    12: [MU, CN, CAM("general"), OSC(LULA_BRILLA, alpha=0.88, caras=0.12),
         *_cast(("LULA", "frente"), ("ZUMBI", (1.6, -0.6))),
         A("LULA", "mirar_camara", 0), dict(mode="sparkle", who="LULA"), A("ZUMBI", "girar", 1)],
    # 14 · Lula alumbra hasta el ropero
    14: [MU, CN, CAM("der"), OSC(LULA_BRILLA, alpha=0.86, caras=0.14),
         *_cast(("LULA", (3.6, 0.8)), ("ZUMBI", (2.0, 1.6)), ("TOTO", (1.8, -0.2)), ("PIPO", (0.4, 0.4))),
         dict(mode="walk", who="LULA", to=(5.4, 0.8), frm=0), dict(mode="sparkle", who="LULA"),
         A("ZUMBI", "girar", 1), dict(mode="walk", who="TOTO", to=ROPERO, frm=2), A("PIPO", "senalar", 3, hacia="TOTO"),
         A("TOTO", "brazos_arriba", 4), SFX("whoosh", 4, at="fin")],
    # 15 · se le cae todo encima a Toto
    15: [MU, CN, CAM("der"), OSC(LULA_BRILLA, alpha=0.84, caras=0.15),
         *_cast(("TOTO", ROPERO), ("LULA", (4.8, 1.2)), ("ZUMBI", (4.4, 0.6))),
         A("TOTO", "senalar", 0, hacia="ropero"),
         ON("scarf19", "TOTO", 1, 1, at=(0.5, 0.6), w=0.34, mano=False, detras=False, magia=True),
         ON("woolhat19", "TOTO", 1, 1, at=(0.55, 0.62), w=0.3, mano=False, detras=False, magia=True),
         A("TOTO", "caer", 2), SFX("plop", 2), dict(mode="cara", who="TOTO", que="sorpresa", frm=2, hasta=3),
         ON("woolhat19", "TOTO", 2, at=(0.5, -0.25), w=0.55, mano=False, detras=False, magia=True),
         ON("scarf19", "TOTO", 2, at=(0.5, 0.55), w=0.6, mano=False, detras=False, magia=True),
         A("LULA", "saltar_alto", 3), dict(mode="sparkle", who="LULA"),
         G("ornbox21", CAJA, 0.95, 4, mostrar=True, magia=True), A("ZUMBI", "senalar", 4, hacia="ornbox21")],
    # 16 · la caja: la lucecita nueva
    16: [MU, CN, CAM("der"), OSC(LULA_BRILLA, alpha=0.84, caras=0.15),
         *_cast(("ABU", (5.6, 1.4)), ("PIPO", (4.2, 0.2)), ("LULA", (4.4, 2.0)), ("ZUMBI", (3.0, 1.0))),
         G("ornbox21", CAJA, 0.95, 0, mostrar=True),
         A("ABU", "agacharse", 0),
         OBJ("nueva", "bulb21_on", en=CAJA, alto=0.7, frm=1, pasa=[("agarra", "ABU", 1, dict(va=False))]),
         A("ABU", "brazos_arriba", 1), A("PIPO", "brazos_arriba", 2), dict(mode="sparkle", who="LULA"),
         A("LULA", "girar", 3), A("ZUMBI", "senalar", 4, hacia="arbol")],
    # 17 · toc, toc, toc: la rama y la luna por la ventana
    17: [MU, CN, CAM("general"), OSC(LULA_BRILLA, LUNA, alpha=0.84, caras=0.15),
         *_cast(("TOTO", (1.4, 0.6)), ("LULA", (-0.6, 1.4)), ("PIPO", (2.8, 2.2)), ("ABU", (-2.2, 1.0))),
         SFX("ding", 0), A("TOTO", "temblar", 0), A("LULA", "mirar_camara", 1),
         A("PIPO", "senalar", 2, hacia="ventana"), A("ABU", "senalar", 3, hacia="ventana"),
         A("LULA", "brazos_arriba", 4), dict(mode="sparkle", who="LULA")],
    # 18 · cambian la lucecita
    18: [MU, CN, CAM("general"), OSC(LULA_BRILLA, dict(at=(0.5, 0.45), r=0.15), alpha=0.84, caras=0.15),
         *_cast(("ABU", (0.6, 2.2)), ("TOTO", (-1.2, 1.4)), ("PIPO", (2.2, 0.6)), ("ZUMBI", (-2.2, 2.6)),
                ("LULA", (2.6, 2.4))),
         OBJ("quemada", "bulb21_off", en=(-0.2, 1.4), alto=0.75, mostrar=True,
             pasa=[("agarra", "ABU", 0), ("suelta", (1.9, 0.9), 1)]),
         OBJ("nueva", "bulb21_on", en=(0.9, 1.9), alto=0.7, pasa=[("agarra", "ABU", 1), ("suelta", (-0.2, 1.4), 2)]),
         A("ABU", "agacharse", 0), SFX("ding", 1, at="fin"),
         A("TOTO", "saltar_alto", 2), A("ZUMBI", "girar", 3), A("PIPO", "mirar_camara", 4)],
    # 19 · la cuenta regresiva: ¡LUZ! (se prende al terminar «¡LUZ!»)
    19: [MU, CN, CAM("general"),
         OSC(LULA_BRILLA, alpha=0.84, caras=0.15, frm=0, hasta=3),
         dict(mode="flash", lines=[4]), SFX("ding", 3, at="fin"),
         dict(mode="luz", nivel="bajita", frm=3, at="fin"),
         *_cast(("ZUMBI", (-2.2, 0.6)), ("TOTO", (-0.6, 0.0)), ("LULA", (1.0, 0.8)), ("PIPO", (2.2, -0.4)),
                ("ABU", (3.4, 1.2))),
         A("ZUMBI", "mirar_camara", 0), A("TOTO", "mirar_camara", 1), A("LULA", "mirar_camara", 2),
         A("PIPO", "brazos_arriba", 3), A("PIPO", "mirar_camara", 3),
         dict(mode="cara", who="TOTO", que="sorpresa", frm=4, hasta=4), A("TOTO", "brazos_arriba", 4),
         *[dict(mode="sparkle", who=w) for w in ("TOTO", "LULA")], A("LULA", "saltar_alto", 5)],
    # 21 · lo aprendido (con el árbol prendido)
    21: [MU, CN, CAM("general"),
         *_cast(("LULA", (-0.8, 0.6)), ("ABU", (-2.6, 1.4)), ("PIPO", (1.0, -0.4)), ("TOTO", (2.4, 0.6))),
         A("LULA", "mirar_camara", 0), dict(mode="sparkle", who="LULA"), A("ABU", "abrazar", 1, hacia="LULA"),
         A("PIPO", "brazos_arriba", 2), A("TOTO", "saltar_alto", 3)],
    # 22 · cierre
    22: [MU, CN, CAM("general"),
         *_cast(("PIPO", "frente"), ("LULA", (-2.2, 0.6)), ("ZUMBI", (2.2, -0.2)), ("ABU", (3.6, 1.2)),
                ("TOTO", (-3.4, 1.4))),
         A("PIPO", "mirar_camara", 0), A("LULA", "saltar_alto", 1), A("ZUMBI", "girar", 2), A("PIPO", "brazos_arriba", 3)],
}


# --- seis escenas más (el primer armado duró 8:38 y el mínimo es 10 min): acción nueva, sin estirar las demás ---
_EXTRA = {
    # después de 5 (las voces): Zumbi choca con la lámpara
    5: (("room", ["💥"], "ZUMBI PIPO TOTO LULA:sad", [
        L("ZUMBI", "¡Zzzí! ¡Voy volando hacia ustedes!"),
        L("ZUMBI", "¡Pum! ¡Me choqué con la lámpara!"),
        L("PIPO", "¿Estás bien, Zumbi?"),
        L("ZUMBI", "¡Sí! ¡Solo veo estrellitas! ¡Ja, ja!"),
        L("TOTO", "¡En lo oscuro hay que ir despacito, como tortuga!"),
        L("LULA", "¡Despacito, despacito!")]),
        [MU, CN, CAM("der"), OSC(LUNA, dict(who="ZUMBI", r=0.2), caras=0.15),
         *_cast(("ZUMBI", (2.6, 2.6)), ("PIPO", (1.0, 0.2)), ("TOTO", (-0.4, 0.8)), ("LULA", (-1.8, 1.6))),
         dict(mode="walk", who="ZUMBI", to="lampara", frm=0), A("ZUMBI", "caer", 1), SFX("plop", 1),
         dict(mode="cara", who="ZUMBI", que="sorpresa", frm=1, hasta=1), A("PIPO", "senalar", 2, hacia="ZUMBI"),
         A("ZUMBI", "girar", 3), dict(mode="sparkle", who="ZUMBI"), A("TOTO", "agacharse", 4), A("LULA", "agacharse", 5)]),
    # después de 7 (respirar): la pose de valiente
    7: (("room", ["💪"], "PIPO LULA:sad TOTO ABU", [
        L("PIPO", "¡Y ahora, la pose de valiente! ¡Hazla conmigo!"),
        L("PIPO", "¡Brazos arriba, pecho afuera… y una sonrisa grande!"),
        L("LULA", "¡Brazos arriba! ¡Así!"),
        L("TOTO", "¡Uy! ¡Yo no tengo brazos! ¡Hago la pose con los cuernitos!"),
        L("ABU", "¡Ja, ja, ja! ¡Qué valientes son todos!")]),
        [MU, CN, CAM("general", solo=True), OSC(LINT_ABU, LUNA, caras=0.18),
         *_cast(("PIPO", "frente"), ("LULA", (1.6, 0.4)), ("TOTO", (-1.6, -0.2)), ("ABU", (2.4, 1.2))),
         ON("flashlight", "ABU", 0, w=0.4),
         A("PIPO", "mirar_camara", 0), A("PIPO", "brazos_arriba", 1), A("LULA", "brazos_arriba", 2),
         A("TOTO", "saltar_alto", 3), A("ABU", "brazos_arriba", 4)]),
    # después de 10 (la linterna se apaga): Toto se enreda en la tira de luces
    10: (("room", ["🌀"], "TOTO PIPO ZUMBI ABU", [
        L("TOTO", "¡Yo busco la salida! ¡Paso, paso…!"),
        L("TOTO", "¡Uy, uy, uy! ¡Me enredé en el cable de las lucecitas!"),
        L("PIPO", "¡Toto, quédate quieto! ¡Te ayudamos!"),
        L("ZUMBI", "¡Zzzí! ¡Doy vueltas y te desenredo!"),
        L("ABU", "En la oscuridad, mejor quedarse juntitos.")]),
        [MU, CN, CAM("general"), OSC(alpha=0.93, caras=0.13),
         *_cast(("TOTO", (-1.4, 1.0)), ("PIPO", (0.6, 0.0)), ("ZUMBI", (-0.2, 1.8)), ("ABU", (2.0, 0.8))),
         G("lights21", TIRA, 0.45, 0, hasta=0, magia=True),
         dict(mode="walk", who="TOTO", to=TIRA, frm=0),
         ON("lights21", "TOTO", 1, 3, at=(0.5, 0.55), w=0.75, mano=False, detras=False, magia=True),
         A("TOTO", "caer", 1), SFX("plop", 1), dict(mode="cara", who="TOTO", que="sorpresa", frm=1, hasta=2),
         A("PIPO", "senalar", 2, hacia="TOTO"), A("ZUMBI", "girar", 3), SFX("whoosh", 3),
         G("lights21", (-0.6, 1.6), 0.45, 4, magia=True), A("ABU", "abrazar", 4, hacia="TOTO")]),
    # después de 11 (Lula brilla): los colores de Lula
    11: (("room", ["🌈"], "LULA:happy PIPO ZUMBI", [
        L("LULA", "¿Saben? ¡Cambio de color con lo que siento!"),
        L("PIPO", "¿De qué color te pones cuando estás contenta?"),
        L("LULA", "¡Amarilla y brillante, como el sol!"),
        L("ZUMBI", "¡Zzzí! ¿Y cuando tienes miedo?"),
        L("LULA", "¡Gris, gris, como una nube de lluvia!"),
        L("PIPO", "¡Pero ahora brillas un montón!")]),
        [MU, CN, CAM("general"), OSC(LULA_BRILLA, alpha=0.88, caras=0.13),
         *_cast(("LULA", (0.0, 0.4)), ("PIPO", (-1.8, -0.6)), ("ZUMBI", (1.8, -0.4))),
         A("LULA", "mirar_camara", 0), A("PIPO", "mirar_camara", 1), dict(mode="sparkle", who="LULA"),
         A("LULA", "brazos_arriba", 2), A("ZUMBI", "senalar", 3, hacia="LULA"),
         A("LULA", "temblar", 4), A("PIPO", "brazos_arriba", 5)]),
    # después de la canción: caminar como gigantes hasta el ropero
    13: (("room", ["👣"], "LULA:happy PIPO TOTO ABU", [
        L("LULA", "¡Para llegar al ropero, pasos de gigante!"),
        L("PIPO", "¡Camina como gigante con nosotros! ¡Pum, pum, pum!"),
        L("TOTO", "¡Pum, pum! ¡Soy un gigante naranja!"),
        L("ABU", "¡Y yo, una tortuga gigante! ¡Pum… pum…!"),
        L("LULA", "¡Ja, ja, ja! ¡Ya casi llegamos!")]),
        [MU, CN, CAM("general"), OSC(LULA_BRILLA, alpha=0.86, caras=0.14),
         *_cast(("LULA", (1.0, 0.8)), ("PIPO", (-0.4, -0.4)), ("TOTO", (-1.8, 0.2)), ("ABU", (-3.2, 1.0))),
         A("LULA", "mirar_camara", 0), dict(mode="sparkle", who="LULA"),
         dict(mode="walk", who="PIPO", to=(2.0, -0.4), frm=1), A("PIPO", "saltar_alto", 1),
         dict(mode="walk", who="TOTO", to=(0.8, -0.2), frm=2), A("TOTO", "saltar_alto", 2),
         dict(mode="walk", who="ABU", to=(-1.0, 1.0), frm=3), dict(mode="walk", who="LULA", to=(3.6, 0.8), frm=4)]),
    # después de 19 (¡LUZ!): falta la estrella de la punta
    19: (("room", ["⭐"], "PIPO ZUMBI TOTO LULA:happy ABU", [
        L("PIPO", "¡Esperen! ¡Falta algo arriba del árbol!"),
        L("TOTO", "¡La estrella! ¡Está en el piso, junto al árbol!"),
        L("ZUMBI", "¡Zzzí! ¡Yo vuelo y la pongo en la punta!"),
        L("LULA", "¡Vamos, Zumbi! ¡Arriba, arriba!"),
        L("ABU", "¡Ahora sí! ¡El árbol más lindo del mundo!")]),
        [MU, CN, CAM("general"),
         *_cast(("PIPO", (1.6, 0.2)), ("ZUMBI", (-1.4, 1.2)), ("TOTO", (-0.4, -0.2)), ("LULA", (2.8, 1.0)),
                ("ABU", (3.6, 1.8))),
         A("PIPO", "senalar", 0, hacia="arbol"),
         G("star", (-1.0, 0.6), 0.45, 1, hasta=1, mostrar=True), A("TOTO", "senalar", 1, hacia="star"),
         dict(sp="star", em="•", mode="vuela", frm=2, frases=2, size=0.07,
                                pts=[dict(obj=(-1.0, 0.6, 0.3)), dict(who="ZUMBI", dy=-0.05),
                                     dict(obj=(ARBOL[0], ARBOL[1], 3.1))], quieta=True),
         A("ZUMBI", "saltar_alto", 2), A("LULA", "brazos_arriba", 3), SFX("ding", 3, at="fin"),
         dict(mode="sparkle", who="ZUMBI"), A("ABU", "brazos_arriba", 4)]),
}
for _k in sorted(_EXTRA, reverse=True):  # se insertan desde el final para que los índices de antes no cambien
    S21.insert(_k + 1, _EXTRA[_k][0])
    STAGE21 = {k + (k > _k): v for k, v in STAGE21.items()}
    STAGE21[_k + 1] = _EXTRA[_k][1]

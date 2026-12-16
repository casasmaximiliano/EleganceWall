"""Día 22 (viernes 18/12): «¡Las galletas de Abu Tortu!» — historia navideña 100 % original en la COCINA de Abu Tortu.
Subnicho «ayudar en la cocina»: manos limpias, seguir los pasos, el horno quema (lo toca un adulto) y las cosas ricas se
esperan. Hacen galletas de Navidad para dejarle a Papá Noel; Toto quiere apurar el horno y la primera tanda se QUEMA
(el giro de la mitad); dice la verdad, hacen otra tanda sin apurarse, Copito golpea la ventana (y se derrite un
poquito con el calor del horno) y al final las galletas salen doradas y las decoran.

Retención (reglas del 5/12 al 16/12):
- el PRIMER CUADRO es la miniatura: Toto enorme con la boca muy abierta delante del bol de masa;
- la historia siempre va hacia adelante (sin «todo empezó esta mañana»);
- antes de los 30 s, el ESTRIBILLO de la canción nueva («galletas», «¡Galletita, galletita!»);
- explicación CORTA de cómo ayuda el niño: cuando alguien quiere tocar el horno, gritar «¡QUEMA, QUEMA!» (otro
  personaje lo grita enseguida: nunca hay pausas). También amasa con las manos (¡plas, plas!) y sopla «¡fuuu!»;
- humor físico de Toto cada minuto (sopla la harina, la masa vuela, rueda en el rodillo, se pinta la cara);
- la promesa del título (¿salen ricas las galletas?) se cumple al FINAL, con la segunda tanda dorada.

ANTES DE RENDERIZAR (nada de esto está hecho; el usuario pidió preparar sin renderizar, 16/12):
- tema nuevo del mundo 3D `cocina_navidad` (3d/vistas.py): cocina con horno (puerta con vidrio y luz naranja),
  mesada con fregadero, mesa del medio (obstáculo con alto ≈ 0,8 para `sobre="mesa"`), ventana con nieve, guirnaldas.
  Lugares usados abajo: horno, mesa, fregadero, ventana, puerta, frente, centro. Vistas general, izq, der, detalle.
  También `$BOMBOLIN_BG3D/cocina_navidad_h.png` (fondo de respaldo) y pasar por el revisor;
- objetos 3D nuevos `3d/objetos22.py` (lista en OBJ22) y sumarlos a MODULOS en 3d/en_escena.py y a props3d;
- canción `canciones/galletas` (_req.json listo, revisar_letra 100/100) → musica, stt, alinear, ESCENAS_GALLETAS;
- verbo para «meter en el horno»: hoy el horno no es un contenedor; usar `suelta` en HORNO o hacer el horno
  CAJA con puerta (`guarda`). Humo del horno quemado (escena 14): falta un modo de humo;
- registrar el día: eps_10_13.py (EPS_C), staging.py, programa.py (ORIGINAL) y retencion.py (MUSICA 22).
"""
from vivos import OBJ

MU = dict(mode="mundo")
CO = dict(mode="theme", name="cocina_navidad")

# lugares de la cocina (coordenadas del mundo 3D; ajustar cuando exista el tema)
MESA = (0.0, 2.4)        # la mesa del medio, donde se cocina (alto ≈ 0,8)
HORNO = (5.6, 6.2)       # delante del horno
FREGADERO = (-5.0, 6.2)  # delante de la pileta de lavar
VENTANA = (2.0, 7.4)
PUERTA = (-9.4, 1.2)

# objetos 3D que hay que modelar (3d/objetos22.py)
OBJ22 = ["flour22", "egg22", "bowl22", "dough22", "rollpin22", "cutter22", "tray22_raw", "tray22_burnt",
         "tray22_gold", "mitt22", "timer22", "icing22", "plate22", "milk22", "recipe22"]


def L(sp, es):
    return (sp, es, es)


def A(who, que, frm, **kw):
    return dict(mode="accion", who=who, que=que, frm=frm, **kw)


def SFX(name, frm, at="inicio"):
    return dict(mode="sfx", name=name, frm=frm, at=at)


def CAM(vista, frm=0, **kw):
    return dict(mode="cam", vista=vista, frm=frm, **kw)


def CARA(who, que, frm, hasta=None):
    return dict(mode="cara", who=who, que=que, frm=frm, hasta=frm if hasta is None else hasta)


def _cast(*pares):
    return [dict(mode="pos", who=w, at=a) for w, a in pares]


def G(sp, at, alto, frm=0, hasta=None, **kw):
    d = dict(sp=sp, em="•", mode="ground", at=at, alto=alto, frm=frm, **kw)
    if hasta is not None:
        d["hasta"] = hasta
    return d


def M(sp, alto, frm=0, hasta=None, dx=0.0, **kw):
    """Un objeto apoyado sobre la mesa."""
    return G(sp, (MESA[0] + dx, MESA[1]), alto, frm, hasta, sobre="mesa", **kw)


def ON(sp, who, frm=0, hasta=None, at=(0.45, 0.55), w=0.4, **kw):
    d = dict(sp=sp, em="•", mode="on", who=who, at=at, w=w, frm=frm, **kw)
    if hasta is not None:
        d["hasta"] = hasta
    return d


S22 = [
    # 0 · GANCHO (= la miniatura): Toto enorme con la boca abierta, por morder la masa cruda
    ("room", ["🍪"], "TOTO ABU PIPO", [
        L("TOTO", "¡Uy, uy, uy! ¡Qué rica masa! ¡Ñam!"),
        L("ABU", "¡Toto, no! ¡La masa cruda no se come!"),
        L("PIPO", "¡Ja, ja! ¡Primero hay que hornearla!")]),
    # 1 · Bombolín le habla al niño: la explicación corta
    ("room", ["👵"], "PIPO ABU ZUMBI LULA TOTO", [
        L("PIPO", "¡Hola! ¡Soy Bombolín! ¡Hoy hacemos galletas con Abu Tortu!"),
        L("ABU", "Galletas de Navidad, para dejarle a Papá Noel."),
        L("PIPO", "Y una regla: el horno quema. Lo toca Abu."),
        L("PIPO", "Si alguien quiere tocarlo, grita conmigo: ¡QUEMA, QUEMA!"),
        L("ZUMBI", "¡Zzzí! ¡Quema, quema! ¡Así!"),
        L("LULA", "¡A cantar mientras cocinamos!")]),
    ("SONGCLIP", "galletas", 0.0, 12.0),
    # 3 · paso 1: las manos limpias (Toto salpica a Zumbi)
    ("room", ["🧼"], "ABU TOTO ZUMBI PIPO", [
        L("ABU", "Paso número uno: ¡lavarse las manos!"),
        L("PIPO", "¡Lávate las manos con nosotros! ¡Chas, chas, chas!"),
        L("TOTO", "¡Uy! ¡Yo no tengo manos! ¡Me lavo los cuernitos!"),
        L("TOTO", "¡Splash! ¡Uy, uy, uy! ¡Te mojé, Zumbi!"),
        L("ZUMBI", "¡Zzzí! ¡Ahora soy una abejita mojada! ¡Ja, ja!")]),
    # 4 · la receta y la harina (¡achú!)
    ("room", ["📖"], "ABU TOTO LULA PIPO", [
        L("ABU", "Aquí está mi receta. Harina, huevo, mantequilla y azúcar."),
        L("TOTO", "¡Yo pongo la harina! ¡Fuuu!"),
        L("LULA", "¡Toto, no se sopla! ¡Ay, ay, ay!"),
        L("PIPO", "¡Achú! ¡Estamos todos blancos!"),
        L("LULA", "¡Toto parece un muñeco de nieve! ¡Ja, ja, ja!")]),
    # 5 · el huevo: primero se cae, después sale bien
    ("room", ["🥚"], "ZUMBI LULA ABU TOTO", [
        L("ZUMBI", "¡Zzzí! ¡Yo rompo el huevo! ¡Rapidito!"),
        L("ZUMBI", "¡Uy! ¡Crac! ¡Se me cayó al piso!"),
        L("LULA", "¡No pasa nada, Zumbi! ¡Prueba otra vez!"),
        L("ABU", "Despacito, en el borde del bol. Toc, toc…"),
        L("ZUMBI", "¡Crac! ¡Ahora sí! ¡Adentro del bol!"),
        L("TOTO", "¡Bravo, Zumbi!")]),
    # 6 · mezclar: Toto mezcla tan rápido que la masa vuela
    ("room", ["🥣"], "TOTO ABU PIPO ZUMBI", [
        L("TOTO", "¡Yo mezclo! ¡Rápido, rápido, rápido!"),
        L("ABU", "¡Más despacio, Toto!"),
        L("TOTO", "¡Uy, uy, uy! ¡La masa voló!"),
        L("PIPO", "¡Toto tiene masa en la cabeza! ¡Ja, ja, ja!"),
        L("ZUMBI", "¡Zzzí! ¡Un gorrito de masa!")]),
    # 7 · amasar con las manos (el niño amasa)
    ("room", ["👐"], "PIPO ABU LULA TOTO", [
        L("ABU", "Ahora se amasa. ¡Aprieto, doblo, aprieto!"),
        L("PIPO", "¡Amasa con nosotros! ¡Plas, plas, plas!"),
        L("LULA", "¡Plas, plas! ¡Qué suavecita!"),
        L("TOTO", "¡Yo amaso con la panza! ¡Plof, plof!"),
        L("ABU", "¡Ja, ja! ¡Así también se puede!")]),
    # 8 · el rodillo: Toto se sube y rueda
    ("room", ["🪵"], "PIPO TOTO ABU ZUMBI", [
        L("PIPO", "¡Ahora el rodillo! Ruedo, ruedo… ¡qué plana!"),
        L("TOTO", "¡Yo también ruedo! ¡Me subo al rodillo!"),
        L("TOTO", "¡Uy, uy, uy! ¡Wiiii! ¡Pum!"),
        L("ZUMBI", "¡Zzzí! ¡Toto rodó hasta el piso!"),
        L("ABU", "¿Estás bien, Toto? El rodillo es para la masa.")]),
    # 9 · los moldes: adivina la forma (y la respuesta enseguida)
    ("room", ["⭐"], "ABU LULA PIPO ZUMBI", [
        L("ABU", "¡Llegaron los moldes! ¿Qué forma es esta?"),
        L("LULA", "¡Una estrella! ¡Como la del árbol!"),
        L("ABU", "¿Y esta, con forma de triángulo?"),
        L("PIPO", "¡Un árbol de Navidad!"),
        L("ZUMBI", "¡Zzzí! ¡Y esta redonda es una campana!"),
        L("LULA", "¡Galletas de todas las formas!")]),
    # 10 · al horno: Toto quiere tocar → ¡QUEMA, QUEMA!
    ("room", ["🔥"], "ABU TOTO PIPO LULA", [
        L("ABU", "Las galletas en la bandeja… ¡y al horno!"),
        L("TOTO", "¡Yo abro la puerta del horno!"),
        L("PIPO", "¡Quema, quema, Toto!"),
        L("LULA", "¡Grita con nosotros! ¡QUEMA, QUEMA!"),
        L("ABU", "Gracias, chicos. Yo uso mi guante. ¡Adentro!"),
        L("TOTO", "¡Uy! ¡Perdón! ¡El horno lo toca Abu!")]),
    # 11 · esperar diez minutos (el reloj de cocina)
    ("room", ["⏰"], "ABU ZUMBI TOTO PIPO", [
        L("ABU", "Ahora, a esperar. Diez minutos en el reloj."),
        L("ZUMBI", "¡Zzzí! ¿Ya están? ¿Ya están? ¿Ya están?"),
        L("PIPO", "¡Todavía no, Zumbi! ¡Recién empezamos!"),
        L("TOTO", "¡Diez minutos es un montón!"),
        L("ABU", "Cuando esperamos, el tiempo pasa rápido si cantamos.")]),
    ("SONG", "galletas"),
    # 13 · Toto sube el horno para que vaya más rápido (el giro)
    ("room", ["🌀"], "TOTO ZUMBI", [
        L("TOTO", "Uy… sigo esperando. ¡Ya sé!"),
        L("TOTO", "Si giro la perilla, el horno va más rápido. ¡Clic!"),
        L("ZUMBI", "¡Zzzí! ¡Toto, no! ¡Eso hay que preguntarle a Abu!")]),
    # 14 · ¡humo! las galletas se quemaron
    ("room", ["💨"], "LULA ABU TOTO PIPO ZUMBI", [
        L("LULA", "¿Qué es ese olor? ¡Sale humo del horno!"),
        L("ABU", "¡Ay, mis galletas! ¡Las saco con el guante!"),
        L("PIPO", "¡Están negras! ¡Se quemaron!"),
        L("LULA", "Ay… las galletas de Papá Noel…"),
        L("ZUMBI", "¡Zzzí! ¿Por qué se quemaron tan rápido?")]),
    # 15 · Toto dice la verdad
    ("room", ["💛"], "TOTO ABU PIPO", [
        L("TOTO", "Fui yo. Giré la perilla para que fuera más rápido."),
        L("TOTO", "Perdón, Abu. No quería esperar."),
        L("ABU", "Gracias por decir la verdad, Toto."),
        L("ABU", "Si apuramos el horno, las galletas se queman."),
        L("PIPO", "¿Y ahora? ¡Hacemos otra tanda!"),
        L("TOTO", "¡Sí! ¡Y esta vez espero!")]),
    # 16 · la segunda tanda, rapidito y todos juntos (el niño repite los gestos)
    ("room", ["🥣"], "ABU PIPO TOTO LULA ZUMBI", [
        L("ABU", "¡Otra vez desde el principio! ¿Lista la harina?"),
        L("PIPO", "¡Harina! ¡Puf, puf!"),
        L("ZUMBI", "¡Huevo! ¡Crac! ¡Esta vez despacito!"),
        L("TOTO", "¡Mezclo despacio, despacio!"),
        L("LULA", "¡Amasa con nosotros! ¡Plas, plas, plas!"),
        L("ABU", "¡Estrellas, árboles y campanas! ¡Al horno!")]),
    # 17 · al horno, sin tocar la perilla (¡QUEMA, QUEMA! otra vez)
    ("room", ["🔥"], "ABU TOTO PIPO", [
        L("ABU", "Yo pongo la bandeja con mi guante."),
        L("TOTO", "Y yo… ¡no toco la perilla!"),
        L("PIPO", "¿El horno quema? ¡Grita fuerte!"),
        L("TOTO", "¡QUEMA, QUEMA! ¡Ja, ja!"),
        L("ABU", "Diez minutos otra vez. ¡Esta vez esperamos juntos!")]),
    # 18 · toc, toc en la ventana: ¡Copito!
    ("room", ["⛄"], "G:Copito LULA ZUMBI TOTO", [
        L("LULA", "¡Toc, toc! ¿Quién golpea la ventana?"),
        L("G:Copito", "¡Hola, amigos! ¡Soy Copito! ¡Qué olorcito rico!"),
        L("ZUMBI", "¡Zzzí! ¡Pasa, Copito!"),
        L("G:Copito", "¡Uy! ¡Qué calorcito hay aquí! ¡Me derrito un poquito!"),
        L("TOTO", "¡Copito, aléjate del horno! ¡Ven junto a la ventana!"),
        L("G:Copito", "¡Ah, aquí está fresquito! ¡Gracias, Toto!")]),
    # 19 · esperar jugando: veo, veo (la respuesta enseguida)
    ("room", ["👀"], "PIPO G:Copito LULA ZUMBI", [
        L("PIPO", "¡Juguemos mientras esperamos! ¡Veo, veo… algo rojo!"),
        L("LULA", "¡El guante de Abu!"),
        L("G:Copito", "¡Veo, veo… algo blanco y frío!"),
        L("ZUMBI", "¡Zzzí! ¡Eres tú, Copito! ¡Ja, ja, ja!"),
        L("PIPO", "¡El tiempo pasa volando cuando jugamos!")]),
    # 20 · ¡el baile del ratito! (el niño baila)
    ("room", ["💃"], "LULA TOTO ABU PIPO", [
        L("LULA", "¿Cuánto falta? ¡Un ratito!"),
        L("TOTO", "¿Y qué hacemos? ¡Un bailecito!"),
        L("PIPO", "¡Baila con nosotros! ¡Para un lado, para el otro!"),
        L("ABU", "¡Y una vuelta de tortuga, despacito!")]),
    ("SONGCLIP", "galletas", 60.0, 71.0),
    # 22 · ¡ding! las galletas doradas (la promesa del título)
    ("room", ["🍪"], "ABU TOTO PIPO LULA ZUMBI G:Copito", [
        L("ABU", "¡Ding! ¡Ya pasaron los diez minutos!"),
        L("ABU", "Con mi guante… ¡las saco!"),
        L("PIPO", "¡Están doradas! ¡Huelen riquísimo!"),
        L("TOTO", "¡Uy, uy, uy! ¡Quiero una ya!"),
        L("LULA", "¡Quema, quema, Toto! ¡Están calientes!"),
        L("ABU", "Soplamos y esperamos un poquito. ¡Fuuu!"),
        L("PIPO", "¡Sopla con nosotros! ¡Fuuu, fuuu!")]),
    # 23 · decorar: colores y chispitas (Toto se pinta la cara)
    ("room", ["🎨"], "LULA ZUMBI TOTO ABU", [
        L("ABU", "¡Ahora, a decorarlas!"),
        L("LULA", "¡Yo pinto la estrella de amarillo, como el sol!"),
        L("ZUMBI", "¡Zzzí! ¡Yo le pongo chispitas de colores al árbol!"),
        L("TOTO", "¡Yo pinto la campana de rojo! ¡Uy! ¡Y mi cara!"),
        L("LULA", "¡Ja, ja, ja! ¡Toto tiene bigotes rojos!")]),
    # 24 · la primera galleta: para Copito y para Papá Noel
    ("room", ["🥛"], "ABU G:Copito PIPO TOTO", [
        L("ABU", "La primera galleta es para nuestro invitado."),
        L("G:Copito", "¿Para mí? ¡Ñam! ¡Fresquita por fuera, rica por dentro!"),
        L("PIPO", "¡Y un plato con galletas y leche para Papá Noel!"),
        L("TOTO", "¡Y una para mí! ¡Ahora sí! ¡Ñam, ñam!"),
        L("ABU", "¡Las cosas ricas se esperan!")]),
    ("SONGCLIP", "galletas", 82.0, 96.0),
    # 26 · lo que aprendieron
    ("room", ["💛"], "ABU TOTO LULA ZUMBI", [
        L("ABU", "Hoy aprendimos tres cosas de la cocina."),
        L("LULA", "¡Primero, las manos limpias!"),
        L("ZUMBI", "¡Zzzí! ¡El horno quema y lo toca un adulto!"),
        L("TOTO", "¡Y si apuras el horno, las galletas se queman!")]),
    # 27 · cierre
    ("room", ["🍪"], "PIPO LULA ZUMBI ABU TOTO G:Copito", [
        L("PIPO", "¿Y tú? ¿Qué forma de galleta te gusta más?"),
        L("LULA", "¡A mí la estrella!"),
        L("TOTO", "¡A mí todas! ¡Ja, ja, ja!"),
        L("PIPO", "¡Un, dos, tres, a descubrir otra vez!")]),
]

STAGE22 = {
    # 0 · gancho = miniatura: Toto enorme con la boca abierta delante del bol
    0: [MU, CO, CAM("general"),
        *_cast(("TOTO", (0.2, 0.6)), ("ABU", (2.4, 1.2)), ("PIPO", (-2.2, 0.8))),
        M("bowl22", 0.55, 0, mostrar=True),
        A("TOTO", "mirar_camara", 0), CARA("TOTO", "sorpresa", 0),
        A("ABU", "brazos_arriba", 1), A("PIPO", "senalar", 2, hacia="TOTO")],
    # 1 · explicación
    1: [MU, CO, CAM("general"),
        *_cast(("PIPO", "frente"), ("ABU", (2.6, 1.4)), ("ZUMBI", (-2.0, 0.0)), ("LULA", (-3.4, 1.4)),
               ("TOTO", (1.2, -0.4))),
        A("PIPO", "mirar_camara", 0), A("ABU", "senalar", 1, hacia="horno"), A("PIPO", "senalar", 2, hacia="horno"),
        A("PIPO", "mirar_camara", 3), A("PIPO", "brazos_arriba", 3), A("ZUMBI", "saltar_alto", 4),
        A("LULA", "girar", 5)],
    # 3 · lavarse las manos
    3: [MU, CO, CAM("izq"),
        *_cast(("ABU", (-3.4, 4.6)), ("TOTO", (-5.0, 5.0)), ("ZUMBI", (-6.2, 4.2)), ("PIPO", (-2.0, 3.4))),
        A("ABU", "senalar", 0, hacia="fregadero"), A("PIPO", "mirar_camara", 1), A("PIPO", "brazos_arriba", 1),
        SFX("whoosh", 1), A("TOTO", "agacharse", 2), SFX("plop", 3), A("TOTO", "saltar_alto", 3),
        CARA("ZUMBI", "sorpresa", 3), A("ZUMBI", "temblar", 4)],
    # 4 · la receta y la harina
    4: [MU, CO, CAM("general"),
        *_cast(("ABU", (2.0, 1.6)), ("TOTO", (-0.6, 1.0)), ("LULA", (-2.6, 1.6)), ("PIPO", (1.0, -0.6))),
        ON("recipe22", "ABU", 0, 0, w=0.36), M("flour22", 0.6, 0, dx=-0.6, mostrar=True),
        A("TOTO", "brazos_arriba", 1), SFX("whoosh", 1, at="fin"), A("LULA", "temblar", 2),
        A("PIPO", "temblar", 3), dict(mode="sparkle", who="TOTO"), A("LULA", "senalar", 4, hacia="TOTO")],
    # 5 · el huevo
    5: [MU, CO, CAM("general"),
        *_cast(("ZUMBI", (0.4, 1.4)), ("LULA", (-2.0, 1.6)), ("ABU", (2.2, 1.6)), ("TOTO", (-0.8, -0.4))),
        M("bowl22", 0.55, 0), ON("egg22", "ZUMBI", 0, 0, w=0.25),
        A("ZUMBI", "girar", 0), A("ZUMBI", "caer", 1), SFX("crash", 1), CARA("ZUMBI", "sorpresa", 1),
        G("egg22", (0.6, 0.6), 0.25, 1, hasta=1, magia=True),
        A("LULA", "abrazar", 2, hacia="ZUMBI"), ON("egg22", "ZUMBI", 3, 3, w=0.25, magia=True),
        A("ABU", "senalar", 3, hacia="bowl22"), SFX("plop", 4), A("ZUMBI", "saltar_alto", 4),
        A("TOTO", "brazos_arriba", 5)],
    # 6 · mezclar (la masa vuela a la cabeza de Toto)
    6: [MU, CO, CAM("general"),
        *_cast(("TOTO", (0.0, 1.0)), ("ABU", (2.2, 1.8)), ("PIPO", (-2.0, 0.6)), ("ZUMBI", (-1.2, 2.6))),
        M("bowl22", 0.55, 0, mostrar=True), A("TOTO", "temblar", 0), A("ABU", "brazos_arriba", 1),
        dict(sp="dough22", em="•", mode="vuela", frm=2, frases=1, size=0.06,
             pts=[dict(obj=(MESA[0], MESA[1], 1.2)), (0.5, 0.12), dict(who="TOTO", dy=-0.02)]),
        CARA("TOTO", "sorpresa", 2), SFX("whoosh", 2),
        ON("dough22", "TOTO", 3, at=(0.5, 0.04), w=0.34, mano=False, detras=False, magia=True),
        A("PIPO", "senalar", 3, hacia="TOTO"), A("ZUMBI", "girar", 4)],
    # 7 · amasar
    7: [MU, CO, CAM("general", solo=True),
        *_cast(("PIPO", "frente"), ("ABU", (2.0, 1.6)), ("LULA", (-1.8, 1.0)), ("TOTO", (-3.0, 0.4))),
        M("dough22", 0.3, 0, mostrar=True), A("ABU", "agacharse", 0), A("PIPO", "mirar_camara", 1),
        A("PIPO", "brazos_arriba", 1), SFX("plop", 1, at="fin"), A("LULA", "saltar_alto", 2),
        A("TOTO", "caer", 3), SFX("plop", 3), A("ABU", "brazos_arriba", 4)],
    # 8 · el rodillo: Toto rueda hasta el piso
    8: [MU, CO, CAM("general"),
        *_cast(("PIPO", (0.6, 1.2)), ("TOTO", (-1.0, 1.0)), ("ABU", (2.4, 1.8)), ("ZUMBI", (-2.4, 2.4))),
        M("dough22", 0.3, 0), ON("rollpin22", "PIPO", 0, 0, w=0.4),
        A("TOTO", "saltar_alto", 1), A("TOTO", "girar", 2), SFX("whoosh", 2),
        dict(mode="walk", who="TOTO", to=(-2.6, -0.6), frm=2), A("TOTO", "caer", 2), SFX("plop", 2, at="fin"),
        CARA("TOTO", "sorpresa", 2, 3), A("ZUMBI", "senalar", 3, hacia="TOTO"), A("ABU", "abrazar", 4, hacia="TOTO")],
    # 9 · los moldes
    9: [MU, CO, CAM("general"),
        *_cast(("ABU", (1.8, 1.6)), ("LULA", (-1.6, 1.8)), ("PIPO", (0.2, -0.4)), ("ZUMBI", (-2.8, 0.6))),
        ON("cutter22", "ABU", 0, w=0.3), A("ABU", "mirar_camara", 0), A("LULA", "brazos_arriba", 1),
        A("ABU", "mirar_camara", 2), A("PIPO", "saltar_alto", 3), A("ZUMBI", "girar", 4),
        M("tray22_raw", 0.25, 5, mostrar=True, magia=True), dict(mode="sparkle", who="LULA")],
    # 10 · al horno: ¡QUEMA, QUEMA!
    10: [MU, CO, CAM("der"),
         *_cast(("ABU", (4.2, 4.6)), ("TOTO", (5.2, 3.8)), ("PIPO", (2.6, 3.0)), ("LULA", (3.4, 2.0))),
         OBJ("bandeja", "tray22_raw", en=(3.4, 4.4), alto=0.25, mostrar=True,
             pasa=[("agarra", "ABU", 0), ("suelta", HORNO, 4)]),
         dict(mode="walk", who="TOTO", to=HORNO, frm=1), A("TOTO", "senalar", 1, hacia="horno"),
         A("PIPO", "brazos_arriba", 2), A("LULA", "mirar_camara", 3), A("LULA", "brazos_arriba", 3),
         ON("mitt22", "ABU", 4, w=0.3), SFX("ding", 4, at="fin"), A("TOTO", "agacharse", 5)],
    # 11 · esperar diez minutos
    11: [MU, CO, CAM("general"),
         *_cast(("ABU", (2.4, 1.8)), ("ZUMBI", (0.0, 1.0)), ("PIPO", (-1.6, 0.4)), ("TOTO", (1.4, -0.4))),
         M("timer22", 0.45, 0, mostrar=True), A("ABU", "senalar", 0, hacia="timer22"),
         A("ZUMBI", "temblar", 1), A("PIPO", "senalar", 2, hacia="ZUMBI"), A("TOTO", "agacharse", 3),
         A("ABU", "brazos_arriba", 4)],
    # 13 · Toto gira la perilla (el giro)
    13: [MU, CO, CAM("der"),
         *_cast(("TOTO", (5.0, 4.2)), ("ZUMBI", (3.2, 3.0))),
         A("TOTO", "mirar_camara", 0), dict(mode="walk", who="TOTO", to=HORNO, frm=1), SFX("ding", 1, at="fin"),
         CARA("ZUMBI", "sorpresa", 2), A("ZUMBI", "brazos_arriba", 2)],
    # 14 · ¡humo! (la bandeja quemada)
    14: [MU, CO, CAM("der"),
         *_cast(("LULA", (2.6, 2.4)), ("ABU", (4.4, 4.4)), ("TOTO", (5.4, 3.0)), ("PIPO", (3.0, 0.8)),
                ("ZUMBI", (1.6, 3.4))),
         SFX("whoosh", 0),  # PENDIENTE: humo saliendo del horno (modo nuevo o partículas)
         A("LULA", "temblar", 0), ON("mitt22", "ABU", 1, w=0.3),
         OBJ("quemada", "tray22_burnt", en=HORNO, alto=0.25, frm=1, mostrar=True,
             pasa=[("agarra", "ABU", 1), ("suelta", (3.8, 3.4), 2)]),
         CARA("PIPO", "sorpresa", 2), A("LULA", "agacharse", 3), A("ZUMBI", "girar", 4)],
    # 15 · Toto dice la verdad
    15: [MU, CO, CAM("general"),
         *_cast(("TOTO", (0.2, 0.6)), ("ABU", (2.0, 1.4)), ("PIPO", (-1.8, 0.8))),
         A("TOTO", "agacharse", 0), CARA("TOTO", "triste", 0, 1), A("ABU", "abrazar", 2, hacia="TOTO"),
         A("PIPO", "brazos_arriba", 4), A("TOTO", "saltar_alto", 5)],
    # 16 · la segunda tanda, rapidito
    16: [MU, CO, CAM("general"),
         *_cast(("ABU", (2.2, 1.8)), ("PIPO", (0.8, 0.0)), ("TOTO", (-0.6, 1.0)), ("LULA", (-2.2, 1.6)),
                ("ZUMBI", (-0.4, 2.8))),
         M("bowl22", 0.55, 0), M("flour22", 0.6, 1, hasta=1, dx=-0.6),
         A("PIPO", "brazos_arriba", 1), SFX("whoosh", 1), A("ZUMBI", "girar", 2), SFX("plop", 2, at="fin"),
         A("TOTO", "temblar", 3), A("LULA", "mirar_camara", 4), A("LULA", "brazos_arriba", 4),
         M("tray22_raw", 0.25, 5, mostrar=True, magia=True), A("ABU", "brazos_arriba", 5)],
    # 17 · al horno sin tocar la perilla
    17: [MU, CO, CAM("der"),
         *_cast(("ABU", (4.2, 4.6)), ("TOTO", (2.4, 2.6)), ("PIPO", (3.4, 1.4))),
         ON("mitt22", "ABU", 0, w=0.3),
         OBJ("bandeja2", "tray22_raw", en=(3.4, 4.4), alto=0.25, pasa=[("agarra", "ABU", 0), ("suelta", HORNO, 0)]),
         A("TOTO", "agacharse", 1), A("PIPO", "mirar_camara", 2), A("TOTO", "saltar_alto", 3),
         M("timer22", 0.45, 4, mostrar=True), A("ABU", "senalar", 4, hacia="timer22")],
    # 18 · Copito en la ventana (se derrite un poquito)
    18: [MU, CO, CAM("general"),
         *_cast(("G:Copito", "ventana"), ("LULA", (0.0, 3.4)), ("ZUMBI", (-1.6, 2.6)), ("TOTO", (1.8, 1.8))),
         SFX("ding", 0), A("LULA", "senalar", 0, hacia="ventana"), A("ZUMBI", "girar", 2),
         dict(mode="walk", who="G:Copito", to=(4.2, 5.0), frm=3), A("G:Copito", "temblar", 3),
         CARA("TOTO", "sorpresa", 4), dict(mode="walk", who="G:Copito", to="ventana", frm=4),
         A("G:Copito", "brazos_arriba", 5)],
    # 19 · veo, veo
    19: [MU, CO, CAM("general"),
         *_cast(("PIPO", "frente"), ("G:Copito", "ventana"), ("LULA", (-1.8, 1.4)), ("ZUMBI", (1.6, 0.6))),
         ON("mitt22", "PIPO", 1, 1, w=0.28, magia=True),
         A("PIPO", "mirar_camara", 0), A("LULA", "senalar", 1, hacia="PIPO"), A("G:Copito", "mirar_camara", 2),
         A("ZUMBI", "senalar", 3, hacia="G:Copito"), A("PIPO", "brazos_arriba", 4)],
    # 20 · el baile del ratito
    20: [MU, CO, CAM("general", solo=True),
         *_cast(("LULA", (-1.6, 0.6)), ("TOTO", (1.4, 0.2)), ("ABU", (3.0, 1.4)), ("PIPO", "frente")),
         A("LULA", "mirar_camara", 0), A("TOTO", "saltar_alto", 1), A("PIPO", "mirar_camara", 2),
         A("PIPO", "girar", 2), A("TOTO", "girar", 2), A("ABU", "girar", 3)],
    # 22 · ¡ding! las galletas doradas
    22: [MU, CO, CAM("der"),
         *_cast(("ABU", (4.4, 4.4)), ("TOTO", (2.8, 2.6)), ("PIPO", (1.8, 1.4)), ("LULA", (3.8, 1.6)),
                ("ZUMBI", (1.0, 3.2)), ("G:Copito", "ventana")),
         SFX("ding", 0), ON("mitt22", "ABU", 1, w=0.3),
         OBJ("doradas", "tray22_gold", en=HORNO, alto=0.25, frm=1, mostrar=True,
             pasa=[("agarra", "ABU", 1), ("suelta", (3.4, 3.0), 2)]),
         dict(mode="sparkle", who="ABU"), A("PIPO", "brazos_arriba", 2), A("TOTO", "saltar_alto", 3),
         A("LULA", "brazos_arriba", 4), A("ABU", "estirarse", 5), A("PIPO", "mirar_camara", 6)],
    # 23 · decorar
    23: [MU, CO, CAM("general"),
         *_cast(("ABU", (2.2, 1.8)), ("LULA", (-1.4, 1.6)), ("ZUMBI", (0.0, 2.8)), ("TOTO", (0.6, 0.4))),
         M("tray22_gold", 0.25, 0, mostrar=True), M("icing22", 0.4, 0, dx=0.8),
         A("ABU", "brazos_arriba", 0), dict(mode="sparkle", who="LULA"), A("ZUMBI", "girar", 2),
         A("TOTO", "agacharse", 3), CARA("TOTO", "sorpresa", 3), A("LULA", "senalar", 4, hacia="TOTO")],
    # 24 · la primera galleta para Copito; el plato para Papá Noel
    24: [MU, CO, CAM("general"),
         *_cast(("ABU", (1.6, 1.8)), ("G:Copito", (3.6, 3.4)), ("PIPO", (-0.8, 0.6)), ("TOTO", (-2.2, 1.4))),
         M("tray22_gold", 0.25, 0), A("ABU", "senalar", 0, hacia="G:Copito"), A("G:Copito", "saltar_alto", 1),
         M("plate22", 0.3, 2, dx=-0.7, mostrar=True, magia=True), M("milk22", 0.4, 2, dx=-1.2, magia=True),
         A("PIPO", "senalar", 2, hacia="plate22"), A("TOTO", "saltar_alto", 3), A("ABU", "mirar_camara", 4)],
    # 26 · lo aprendido
    26: [MU, CO, CAM("general"),
         *_cast(("ABU", (0.0, 1.2)), ("LULA", (-2.0, 1.6)), ("ZUMBI", (2.0, 1.0)), ("TOTO", (1.4, -0.4))),
         A("ABU", "mirar_camara", 0), A("LULA", "brazos_arriba", 1), A("ZUMBI", "senalar", 2, hacia="horno"),
         A("TOTO", "mirar_camara", 3)],
    # 27 · cierre
    27: [MU, CO, CAM("general"),
         *_cast(("PIPO", "frente"), ("LULA", (-2.2, 0.6)), ("ZUMBI", (2.2, -0.2)), ("ABU", (3.4, 1.4)),
                ("TOTO", (-3.4, 1.2)), ("G:Copito", "ventana")),
         M("plate22", 0.3, 0),
         A("PIPO", "mirar_camara", 0), A("LULA", "saltar_alto", 1), A("TOTO", "girar", 2), A("PIPO", "brazos_arriba", 3)],
}

"""Día 20 (martes 15/12): «¡Toto quiere TODOS los regalos!» — historia navideña 100 % original en el cuarto de la
Navidad, el pueblo de la Navidad y el lago. Subnicho «compartir y esperar»: Toto quiere todos los regalos del
intercambio, escribe una carta larguísima que no entra en el buzón, el viento se la lleva hasta un pingüino que no
tiene ni papel ni lápiz… y Toto descubre que dar «da calorcito en el corazón». Mientras esperan la campana, juegan a
las estatuas (esperar jugando es más fácil).

Retención (reglas del 5/12 al 13/12):
- el PRIMER CUADRO es la miniatura: Toto grande, con la boca muy abierta, delante de la torre de regalos;
- nada de «todo empezó esta mañana»: la historia siempre va hacia adelante;
- antes de los 30 s, el ESTRIBILLO de la canción nueva («regalos», «¡Uno para ti, uno para mí!»), y vuelve en los giros;
- explicación CORTA de cómo ayuda el niño: cuando Toto dice «¡todo para mí!», gritar «¡A COMPARTIR!» (otro personaje lo
  grita enseguida: nunca hay pausas ni esperas). También sacude el regalo («¡tra, tra, tra!») y juega a las estatuas;
- humor físico de Toto cada minuto (se enreda en la carta, la torre de regalos se le cae, la carta no entra, estornuda
  en las estatuas, patina en la nieve);
- la promesa del título (¿se queda con TODOS?) se cumple al FINAL: «¡Ahora sí tengo TODOS los regalos… porque tengo a
  TODOS mis amigos!».
Objetos 3D nuevos en 3d/objetos20.py: letter20, letter20_long, mailbox20, gift_blue, gift_green, gift_yellow, gift_pile20.
"""
from vivos import OBJ

MU = dict(mode="mundo")
CN = dict(mode="theme", name="cuarto_navidad")
PN = dict(mode="theme", name="pueblo_navidad")
SN = dict(mode="theme", name="snow")
TARDE = dict(mode="luz", nivel="atardecer", frm=0, at="inicio")
NOCHE = dict(mode="luz", nivel="bajita", frm=0, at="inicio")

PILA = (-1.0, 1.6)      # la torre de regalos, delante del árbol del cuarto
MESA = (-2.6, 3.0)     # la mesita donde escriben las cartas
BUZON = (2.6, 2.2)     # el buzón de Papá Noel en la plaza del pueblo
H_BUZON = 1.35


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


def ON(sp, who, frm, hasta=None, at=(0.45, 0.55), w=0.32, **kw):
    d = dict(sp=sp, em="•", mode="on", who=who, at=at, w=w, frm=frm, **kw)
    if hasta is not None:
        d["hasta"] = hasta
    return d


def VUELA(pts, frm=0, frases=1, sp="letter20", size=0.08, **kw):
    return dict(sp=sp, em="•", mode="vuela", pts=pts, frm=frm, frases=frases, size=size, **kw)


def SOBRE(x, y, alto, **kw):
    return dict(obj=(x, y, alto), **kw)


S20 = [
    # 0 · GANCHO (= la miniatura): Toto con la boca abierta delante de la torre de regalos
    ("room", ["🎁"], "TOTO PIPO", [
        L("TOTO", "¡Uy, uy, uy! ¡Miren cuántos regalos!"),
        L("TOTO", "¡Los quiero TODOS! ¡Todo para mí!"),
        L("PIPO", "¡Toto, espera! ¡No son solo tuyos!")]),
    # 1 · Bombolín le habla al niño: la explicación corta
    ("room", ["🎄"], "PIPO TOTO ZUMBI LULA:happy ABU", [
        L("PIPO", "¡Hola! ¡Soy Bombolín! ¡Hoy es el intercambio de regalos!"),
        L("ZUMBI", "¡Zzzí! ¡Esta noche, en la plaza del pueblo!"),
        L("PIPO", "Si Toto dice «¡todo para mí!», tú grita: ¡A COMPARTIR!"),
        L("LULA", "¡A COMPARTIR!"),
        L("TOTO", "¡Uy! ¡Qué fuerte gritan! ¡Ja, ja, ja!"),
        L("ABU", "¡Y ahora, a cantar, niños!")]),
    ("SONGCLIP", "regalos", 0.0, 17.1),
    # 3 · las cartas a Papá Noel en la mesita
    ("room", ["✉"], "ABU PIPO LULA:happy ZUMBI TOTO", [
        L("ABU", "Antes del intercambio, escribimos la carta a Papá Noel."),
        L("PIPO", "¡Yo pido un trineo para pasear con mis amigos!"),
        L("LULA", "¡Yo pido pinturas para hacerles un dibujo a todos!"),
        L("ZUMBI", "¡Zzzí! ¡Yo pido una cometa que vuele altísimo!"),
        L("TOTO", "¡Yo pido… TODOS los juguetes del mundo!"),
        L("LULA", "¡A COMPARTIR!")]),
    # 4 · la carta larguísima de Toto
    ("room", ["📜"], "TOTO ZUMBI PIPO", [
        L("TOTO", "Escribo, escribo, escribo… ¡no termina nunca!"),
        L("ZUMBI", "¡Zzzí! ¡Tu carta es más larga que el árbol!"),
        L("TOTO", "¡Una pelota, un tambor, un tren, un robot…!"),
        L("TOTO", "¡Uy! ¡Me enredé en la carta! ¡Pum!"),
        L("PIPO", "¡Ja, ja, ja! ¡Toto parece un regalo envuelto!")]),
    # 5 · la torre de regalos en la cabeza
    ("room", ["🎁"], "TOTO ABU LULA:happy", [
        L("TOTO", "Mientras tanto, ¡me llevo estos regalos!"),
        L("TOTO", "¡Uno, dos, tres, cuatro, cinco! ¡Todos en mi cabeza!"),
        L("ABU", "¡Cuidado, Toto! ¡Se tambalean!"),
        L("TOTO", "¡Uy, uy, uy! ¡Se caen, se caen…!"),
        L("TOTO", "¡Pum! ¡Una lluvia de regalos!"),
        L("LULA", "¿Estás bien, Toto? ¡Te ayudo a juntarlos!")]),
    # 6 · Abu explica el intercambio (y que hay que esperar)
    ("room", ["🔔"], "ABU TOTO ZUMBI", [
        L("ABU", "Toto, estos regalos son para el intercambio."),
        L("ABU", "Cada uno trae uno, y cada uno se lleva uno."),
        L("TOTO", "¿Solo uno? ¡Pero yo quiero todos!"),
        L("ZUMBI", "¡A COMPARTIR!"),
        L("ABU", "Y hay que esperar a que suene la campana de la plaza."),
        L("TOTO", "¿Esperar? ¡Uf! ¡Es lo más difícil del mundo!")]),
    # 7 · sacudir el regalo (el niño participa)
    ("room", ["🎁"], "TOTO PIPO LULA:happy", [
        L("TOTO", "¿Qué tendrá adentro? ¡Lo sacudo! ¡Tra, tra, tra!"),
        L("PIPO", "¡Sacúdelo con nosotros! ¡Tra, tra, tra!"),
        L("TOTO", "Suena a… ¡a pelota! ¡No, a tambor!"),
        L("LULA", "¡Shhh, Toto! ¡Es una sorpresa!"),
        L("TOTO", "Lo miro por un agujerito… ¡No se ve nada!")]),
    # 8 · salen hacia el pueblo
    ("room", ["❄"], "PIPO ABU TOTO ZUMBI", [
        L("PIPO", "¡Vamos al pueblo a dejar las cartas en el buzón!"),
        L("ABU", "¡Abríguense bien! ¡Afuera hay nieve!"),
        L("TOTO", "¡Yo llevo mi carta! ¡Pesa muchísimo!"),
        L("ZUMBI", "¡Zzzí! ¡Vamos al pueblo de la Navidad!")]),
    # 9 · el buzón de Papá Noel: la carta de Toto no entra
    ("xmas", ["📮"], "LULA:happy PIPO ZUMBI TOTO ABU", [
        L("LULA", "¡Miren! ¡El buzón de Papá Noel!"),
        L("PIPO", "¡Mi carta entra justito! ¡Plin!"),
        L("ZUMBI", "¡La mía también! ¡Plin!"),
        L("TOTO", "Ahora la mía… ¡empujo, empujo!"),
        L("TOTO", "¡Uy, uy, uy! ¡No entra! ¡Es demasiado grande!"),
        L("ABU", "Quizás tu carta pide demasiadas cosas, Toto.")]),
    # 10 · ¡el viento se lleva la carta!
    ("xmas", ["💨"], "ZUMBI TOTO PIPO LULA:happy", [
        L("ZUMBI", "¡Zzzí! ¡Cuidado! ¡Viene un viento fuerte!"),
        L("TOTO", "¡Mi carta! ¡Se la lleva el viento!"),
        L("PIPO", "¡Corramos tras ella! ¡Corre con nosotros!"),
        L("LULA", "¡Fiuuu! ¡Vuela por encima de las casas!"),
        L("TOTO", "¡Se fue para el lago! ¡Vamos!")]),
    ("SONGCLIP", "regalos", 27.0, 44.9),
    # 12 · la carta le cayó encima a un pingüino
    ("snow", ["🐧"], "G:Pingüino TOTO LULA:sad PIPO", [
        L("G:Pingüino", "¿Esta carta es de alguien? ¡Me cayó encima!"),
        L("TOTO", "¡Es mía! ¡Gracias, pingüino!"),
        L("G:Pingüino", "Aquí dice: «Todos los regalos, para Toto»."),
        L("G:Pingüino", "¿Todos? Entonces… ¿para mí no queda ninguno?"),
        L("LULA", "Pobre pingüino… él no escribió su carta."),
        L("G:Pingüino", "Es que no tengo papel… ni colores.")]),
    # 13 · Toto siente algo en el corazón
    ("snow", ["💛"], "TOTO ABU PIPO ZUMBI G:Pingüino", [
        L("TOTO", "Uy… yo pido muchísimo, y él no tiene nada."),
        L("TOTO", "Me duele aquí, en la panza… no, en el corazón."),
        L("ABU", "Es tu corazón, que quiere compartir, Toto."),
        L("PIPO", "¿Qué hacemos? ¡Piensa con nosotros!"),
        L("ZUMBI", "¡Zzzí! ¡Ya sé! ¡Que venga al intercambio!"),
        L("G:Pingüino", "¿Yo? ¿Puedo ir? ¡Qué alegría!")]),
    # 14 · Toto escribe la carta otra vez
    ("snow", ["✉"], "TOTO LULA:happy G:Pingüino ABU", [
        L("TOTO", "¡Voy a escribir mi carta otra vez!"),
        L("TOTO", "Tacho «todos los regalos para Toto»… ¡zas!"),
        L("TOTO", "Y escribo: «Un regalo para cada amigo»."),
        L("LULA", "¡Qué linda carta, Toto!"),
        L("G:Pingüino", "¡Ja, ja! ¡Ahora es chiquitita!"),
        L("ABU", "Chiquitita por fuera… y grande por dentro.")]),
    # 15 · de vuelta al buzón: ¡ahora sí entra!
    ("xmas", ["📮"], "TOTO PIPO G:Pingüino ZUMBI", [
        L("TOTO", "¡Ahora sí! ¡Al buzón! ¡Plin!"),
        L("PIPO", "¡Entró! ¡Bravo, Toto!"),
        L("G:Pingüino", "¡Qué buen amigo eres!"),
        L("ZUMBI", "¡Zzzí! ¡A cantar! ¡Canta y baila con nosotros!")]),
    ("SONG", "regalos"),
    # 17 · en casa, esperando la campana
    ("room", ["🔔"], "ABU TOTO LULA:happy PIPO ZUMBI", [
        L("ABU", "Ahora sí, a esperar la campana."),
        L("TOTO", "¿Ya sonó? ¿Ya sonó? ¿Ya sonó?"),
        L("LULA", "¡Todavía no, Toto!"),
        L("PIPO", "¡Para esperar, jugamos! ¿Jugamos a las estatuas?"),
        L("ZUMBI", "¡Zzzí! ¡Cuando digo «¡quietos!», nadie se mueve!")]),
    # 18 · las estatuas (el niño juega)
    ("room", ["🕺"], "ZUMBI TOTO LULA:happy PIPO ABU", [
        L("ZUMBI", "¡A bailar! ¡Baila tú también!"),
        L("ZUMBI", "¡Quietos! ¡Quieto tú también!"),
        L("TOTO", "¡Uy! ¡Me pica la nariz! ¡Achís!"),
        L("LULA", "¡Ja, ja, ja! ¡Toto se movió!"),
        L("TOTO", "¡Esperar jugando es más divertido!"),
        L("ABU", "¿Ven? El tiempo pasa volando.")]),
    # 19 · el regalo de Toto para el pingüino
    ("room", ["🎨"], "TOTO PIPO LULA:happy", [
        L("TOTO", "¡Ya sé qué le regalo al pingüino!"),
        L("TOTO", "¡Papel y colores! ¡Así escribe su propia carta!"),
        L("PIPO", "¡Qué buena idea, Toto!"),
        L("TOTO", "Lo envuelvo… ¡papel, cinta y un moño gigante!"),
        L("LULA", "¡Te quedó hermoso!")]),
    # 20 · ¡suena la campana!
    ("room", ["🔔"], "ZUMBI PIPO TOTO ABU", [
        L("ZUMBI", "¡Shhh! ¿Escuchan? ¡Tilín, tilín!"),
        L("PIPO", "¡La campana! ¡Es la hora del intercambio!"),
        L("TOTO", "¡Por fin! ¡Vamos, vamos, vamos!"),
        L("ABU", "¡Despacito, que la nieve resbala!"),
        L("TOTO", "¡Uy! ¡Patino, patino… y llego primero!")]),
    # 21 · el intercambio en la plaza: Toto da su regalo
    ("xmas", ["🎁"], "G:Pingüino ABU TOTO", [
        L("G:Pingüino", "¡Hola, amigos! ¡Vine al intercambio!"),
        L("ABU", "Cada uno da un regalo. ¿Quién empieza?"),
        L("TOTO", "¡Yo! ¡Este es para ti, pingüino!"),
        L("G:Pingüino", "¿Para mí? ¡Papel y colores! ¡Ahora puedo escribir mi carta!"),
        L("G:Pingüino", "¡Gracias, Toto! ¡Eres un gran amigo!"),
        L("TOTO", "¡Qué calorcito en el corazón!")]),
    # 22 · la promesa del título: ¿Toto tiene TODOS los regalos?
    ("xmas", ["🎁"], "PIPO LULA:happy ZUMBI ABU TOTO", [
        L("PIPO", "¡Ahora te toca recibir, Toto!"),
        L("LULA", "Este es de Lula… ¡un dibujo de todos juntos!"),
        L("ZUMBI", "¡Y este es de Zumbi! ¡Con un abrazo de abeja!"),
        L("ABU", "Y este es de Abu: ¡un gorrito tejido!"),
        L("TOTO", "¡Uy, uy, uy! ¡Ahora sí tengo TODOS los regalos!"),
        L("TOTO", "¡Porque tengo a TODOS mis amigos!")]),
    ("SONGCLIP", "regalos", 92.4, 106.6),
    # 24 · cierre
    ("xmas", ["🎄"], "PIPO ABU TOTO LULA:happy G:Pingüino", [
        L("PIPO", "¡Hoy aprendimos que compartir da alegría!"),
        L("ABU", "Y que esperar jugando es más fácil."),
        L("TOTO", "¡Y que la carta tiene que entrar en el buzón! ¡Ja, ja, ja!"),
        L("PIPO", "¿Y tú? ¿Con quién vas a compartir hoy?"),
        L("LULA", "¡Con tu hermanito, con tu mamá o con tu amigo!"),
        L("PIPO", "¡Un, dos, tres, a descubrir otra vez!")]),
]

STAGE20 = {
    # 0 · gancho en primer plano: Toto con la boca abierta delante de la torre de regalos
    0: [MU, CN, CAM("general"),
        *_cast(("TOTO", (0.6, 0.8)), ("PIPO", (2.4, 0.2))),
        G("gift_pile20", (-0.7, 1.0), 2.0, 0, mostrar=True),
        A("TOTO", "mirar_camara", 0), dict(mode="cara", who="TOTO", que="sorpresa", frm=0, hasta=1),
        A("TOTO", "brazos_arriba", 1), A("PIPO", "senalar", 2, hacia="TOTO"), A("PIPO", "mirar_camara", 2)],
    # 1 · explicación
    1: [MU, CN, CAM("general"),
        *_cast(("PIPO", "frente"), ("TOTO", (2.0, -0.4)), ("ZUMBI", (-2.2, -0.6)), ("LULA", (-3.6, 0.8)),
               ("ABU", (3.6, 0.8))),
        G("gift_pile20", PILA, 1.4, 0),
        A("PIPO", "mirar_camara", 0), A("ZUMBI", "girar", 1), A("PIPO", "mirar_camara", 2),
        A("LULA", "saltar_alto", 3), A("TOTO", "temblar", 4), A("ABU", "brazos_arriba", 5)],
    # 3 · cartas en la mesita
    3: [MU, CN, CAM("izq"),
        *_cast(("ABU", (-1.0, 3.0)), ("PIPO", (-3.6, 2.0)), ("LULA", (-4.6, 3.4)), ("ZUMBI", (0.6, 2.6)),
               ("TOTO", (-0.8, 1.4))),
        G("letter20", MESA, 0.3, 0, mostrar=True, sobre="mesita"),
        A("ABU", "senalar", 0, hacia="mesita"), A("PIPO", "brazos_arriba", 1), A("LULA", "girar", 2),
        A("ZUMBI", "senalar", 3, hacia="cielo"), A("TOTO", "brazos_arriba", 4), A("TOTO", "mirar_camara", 4),
        dict(mode="cara", who="TOTO", que="sorpresa", frm=4, hasta=4), A("LULA", "saltar_alto", 5)],
    # 4 · la carta larguísima
    4: [MU, CN, CAM("izq"),
        *_cast(("TOTO", (-1.2, 1.2)), ("ZUMBI", (-3.4, 1.6)), ("PIPO", (0.6, 0.6))),
        G("letter20_long", (-2.2, 1.0), 0.9, 0, hasta=0, mostrar=True, magia=True),
        G("letter20_long", (-2.2, 1.0), 1.8, 1, mostrar=True, magia=True),
        A("ZUMBI", "senalar", 1, hacia="letter20_long"), A("TOTO", "mirar_camara", 2),
        A("TOTO", "girar", 3), A("TOTO", "caer", 3), SFX("plop", 3),
        ON("letter20_long", "TOTO", 3, at=(0.5, 0.6), w=0.5, mano=False, detras=False, magia=True),
        A("PIPO", "senalar", 4, hacia="TOTO")],
    # 5 · la torre de regalos en la cabeza: se le cae
    5: [MU, CN, CAM("general"),
        *_cast(("TOTO", (0.6, 1.0)), ("ABU", (-2.6, 0.4)), ("LULA", (3.0, 0.6))),
        G("gift_pile20", PILA, 1.4, 0, hasta=0, magia=True),
        ON("gift_pile20", "TOTO", 1, 3, magia=True, at=(0.5, -0.45), w=0.9, mano=False, detras=False),
        A("TOTO", "mirar_camara", 1), A("ABU", "senalar", 2, hacia="TOTO"), A("TOTO", "temblar", 3),
        dict(mode="cara", who="TOTO", que="sorpresa", frm=3, hasta=4),
        A("TOTO", "caer", 4), SFX("plop", 4),
        VUELA([dict(who="TOTO", dy=-0.2), (0.30, 0.80)], 4, 1, sp="gift_blue", size=0.07),
        VUELA([dict(who="TOTO", dy=-0.25), (0.62, 0.82)], 4, 1, sp="gift_green", size=0.07, demora=0.15),
        VUELA([dict(who="TOTO", dy=-0.3), (0.45, 0.86)], 4, 1, sp="gift_yellow", size=0.07, demora=0.3),
        OBJ("azul", "gift_blue", en=(-0.6, 0.2), alto=0.45, frm=5,
            pasa=[("agarra", "LULA", 5), ("suelta", PILA, 5)]),
        G("gift_green", (1.8, 0.0), 0.45, 5, magia=True), G("gift_yellow", (0.8, -0.4), 0.45, 5, magia=True)],
    # 6 · Abu explica el intercambio
    6: [MU, CN, CAM("der"),
        *_cast(("ABU", (1.6, 2.0)), ("TOTO", (0.0, 0.8)), ("ZUMBI", (3.0, 0.6))),
        G("gift_pile20", PILA, 1.4, 0, mostrar=True),
        A("ABU", "senalar", 0, hacia="gift_pile20"), A("TOTO", "brazos_arriba", 2), A("ZUMBI", "saltar_alto", 3),
        A("ABU", "mirar_camara", 4), A("TOTO", "agacharse", 5), dict(mode="cara", who="TOTO", que="triste", frm=5, hasta=5)],
    # 7 · sacudir el regalo
    7: [MU, CN, CAM("general"),
        *_cast(("TOTO", "frente"), ("PIPO", (-2.0, -0.4)), ("LULA", (2.2, -0.2))),
        G("gift_pile20", PILA, 1.4, 0),
        ON("gift_yellow", "TOTO", 0, at=(0.5, 0.62), w=0.34, mano=False, detras=False),
        A("TOTO", "temblar", 0), A("PIPO", "mirar_camara", 1), A("PIPO", "temblar", 1),
        A("TOTO", "mirar_camara", 2), A("LULA", "senalar", 3, hacia="TOTO"), A("TOTO", "agacharse", 4)],
    # 8 · salen hacia el pueblo (caminan hasta la puerta)
    8: [MU, CN, CAM("general"),
        *_cast(("PIPO", (-1.0, 0.4)), ("ABU", (1.4, 1.0)), ("TOTO", (0.6, -0.6)), ("ZUMBI", (-2.6, -0.2))),
        G("gift_pile20", PILA, 1.4, 0),
        A("PIPO", "senalar", 0, hacia="puerta"), A("ABU", "temblar", 1),
        ON("letter20_long", "TOTO", 0, at=(0.5, 0.6), w=0.45, mano=False, detras=False),
        A("TOTO", "agacharse", 2),
        dict(mode="walk", who="ZUMBI", to="puerta", frm=3), dict(mode="walk", who="PIPO", to="puerta", frm=3)],
    # 9 · el buzón
    9: [MU, PN, CAM("general"),
        *_cast(("LULA", (-1.0, 3.0)), ("PIPO", (1.4, 1.2)), ("ZUMBI", (4.6, 2.4)), ("TOTO", (-0.6, 0.6)),
               ("ABU", (-2.2, 1.4))),
        G("mailbox20", BUZON, H_BUZON, 0, mostrar=True),
        A("LULA", "senalar", 0, hacia="mailbox20"),
        VUELA([dict(who="PIPO", dy=0.1), SOBRE(*BUZON, H_BUZON * 0.78)], 1, 1, size=0.045, demora=0.4),
        SFX("ding", 1, at="fin"),
        VUELA([dict(who="ZUMBI", dy=0.1), SOBRE(*BUZON, H_BUZON * 0.78)], 2, 1, size=0.045, demora=0.3),
        SFX("ding", 2, at="fin"),
        dict(mode="walk", who="TOTO", to=(1.9, 1.5), frm=3),
        ON("letter20_long", "TOTO", 0, at=(0.5, 0.6), w=0.5, mano=False, detras=False),
        A("TOTO", "temblar", 4), dict(mode="cara", who="TOTO", que="sorpresa", frm=4, hasta=4),
        A("ABU", "mirar_camara", 5)],
    # 10 · el viento se lleva la carta
    10: [MU, PN, CAM("izq"),
         *_cast(("ZUMBI", (3.0, 2.6)), ("TOTO", (0.0, 0.4)), ("PIPO", (-1.8, 0.4)), ("LULA", (-3.4, 2.6))),
         A("ZUMBI", "temblar", 0), SFX("whoosh", 0, at="fin"),
         VUELA([dict(who="TOTO", dy=0.0), (0.55, 0.35), (0.85, 0.15), (1.15, 0.05)], 1, 2, sp="letter20_long",
               size=0.16, demora=0.2),
         dict(mode="cara", who="TOTO", que="sorpresa", frm=1, hasta=1), A("TOTO", "senalar", 1, hacia="cielo"),
         A("PIPO", "mirar_camara", 2), dict(mode="walk", who="PIPO", to=(1.4, 2.6), frm=2, correr=True),
         A("LULA", "senalar", 3, hacia="cielo"),
         dict(mode="walk", who="TOTO", to="camino", frm=4, correr=True)],
    # 12 · el pingüino con la carta
    12: [MU, SN, CAM("lago"),
         *_cast(("G:Pingüino", (6.0, 11.2)), ("TOTO", (5.0, 10.0)), ("LULA", (3.4, 9.0)), ("PIPO", (4.2, 8.6))),
         OBJ("carta", "letter20_long", en=(5.6, 10.6), alto=0.9, pasa=[("agarra", "G:Pingüino", 0, dict(va=False)), ("da", "TOTO", 1)]),
         A("G:Pingüino", "temblar", 0), A("TOTO", "brazos_arriba", 1), A("G:Pingüino", "agacharse", 3),
         dict(mode="cara", who="G:Pingüino", que="triste", frm=3, hasta=5), A("LULA", "agacharse", 4)],
    # 13 · el corazón de Toto
    13: [MU, SN, CAM("lago"),
         *_cast(("TOTO", (5.0, 10.0)), ("ABU", (3.6, 9.4)), ("PIPO", (4.2, 8.6)), ("ZUMBI", (3.4, 10.6)),
                ("G:Pingüino", (6.0, 11.2))),
         A("TOTO", "agacharse", 0), dict(mode="cara", who="TOTO", que="triste", frm=0, hasta=1),
         A("TOTO", "mirar_camara", 1), A("ABU", "abrazar", 2, hacia="TOTO"), A("PIPO", "mirar_camara", 3),
         A("ZUMBI", "saltar_alto", 4), A("G:Pingüino", "saltar_alto", 5)],
    # 14 · la carta otra vez
    14: [MU, SN, CAM("lago"),
         *_cast(("TOTO", (5.0, 10.0)), ("LULA", (3.4, 9.0)), ("G:Pingüino", (6.0, 11.2)), ("ABU", (4.2, 8.6))),
         ON("letter20_long", "TOTO", 0, 1, at=(0.5, 0.6), w=0.5, mano=False, detras=False, magia=True),
         A("TOTO", "temblar", 1), SFX("whoosh", 1),
         ON("letter20", "TOTO", 2, at=(0.5, 0.6), w=0.24, mano=False, detras=False, magia=True),
         A("TOTO", "mirar_camara", 2), A("LULA", "saltar_alto", 3), A("G:Pingüino", "senalar", 4, hacia="TOTO"),
         A("ABU", "mirar_camara", 5)],
    # 15 · ahora sí entra
    15: [MU, PN, CAM("general", solo=True),
         *_cast(("TOTO", (1.6, 1.4)), ("PIPO", (-0.2, 0.6)), ("G:Pingüino", (3.8, 0.8)), ("ZUMBI", (-0.8, 2.4))),
         G("mailbox20", BUZON, H_BUZON, 0, mostrar=True),
         VUELA([dict(who="TOTO", dy=0.1), SOBRE(*BUZON, H_BUZON * 0.78)], 0, 1, size=0.045, demora=0.6),
         SFX("ding", 0, at="fin"), A("PIPO", "brazos_arriba", 1), A("G:Pingüino", "saltar_alto", 2),
         A("ZUMBI", "mirar_camara", 3), A("ZUMBI", "girar", 3)],
    # 17 · esperando la campana (la tarde)
    17: [MU, CN, TARDE, CAM("general"),
         *_cast(("ABU", (-2.4, 1.2)), ("TOTO", (0.4, 0.4)), ("LULA", (2.6, 0.8)), ("PIPO", (-0.8, -0.6)),
                ("ZUMBI", (1.8, -0.6))),
         G("gift_pile20", PILA, 1.4, 0),
         A("TOTO", "saltar_alto", 1), A("TOTO", "mirar_camara", 1), A("LULA", "senalar", 2, hacia="TOTO"),
         A("PIPO", "mirar_camara", 3), A("ZUMBI", "brazos_arriba", 4)],
    # 18 · las estatuas
    18: [MU, CN, TARDE, CAM("general"),
         *_cast(("ZUMBI", (-2.6, 0.2)), ("TOTO", (0.4, -0.2)), ("LULA", (2.6, 0.8)), ("PIPO", (-1.0, -0.8)),
                ("ABU", (3.4, -0.4))),
         *[A(w, "girar", 0) for w in ("TOTO", "PIPO", "LULA")], A("ZUMBI", "mirar_camara", 0),
         A("ZUMBI", "mirar_camara", 1), A("TOTO", "temblar", 2), A("TOTO", "caer", 2), SFX("plop", 2, at="fin"),
         A("LULA", "senalar", 3, hacia="TOTO"), A("TOTO", "brazos_arriba", 4), A("ABU", "mirar_camara", 5)],
    # 19 · el regalo para el pingüino
    19: [MU, CN, TARDE, CAM("izq"),
         *_cast(("TOTO", (-1.2, 1.4)), ("PIPO", (0.8, 0.6)), ("LULA", (-3.4, 1.8))),
         G("paints", MESA, 0.35, 1, hasta=2, mostrar=True, sobre="mesita", magia=True),
         A("TOTO", "mirar_camara", 0), A("TOTO", "senalar", 1, hacia="paints"), A("PIPO", "brazos_arriba", 2),
         A("TOTO", "girar", 3), SFX("whoosh", 3),
         G("gift_yellow", MESA, 0.45, 3, mostrar=True, sobre="mesita", magia=True), A("LULA", "saltar_alto", 4)],
    # 20 · ¡suena la campana! (de noche)
    20: [MU, CN, NOCHE, CAM("general"),
         *_cast(("ZUMBI", (-1.6, 0.2)), ("PIPO", (0.0, -0.6)), ("TOTO", (1.4, 0.4)), ("ABU", (3.0, 1.0))),
         SFX("ding", 0), A("ZUMBI", "senalar", 0, hacia="ventana"), A("PIPO", "brazos_arriba", 1),
         OBJ("amarillo", "gift_yellow", en=MESA, alto=0.45, sobre="mesita", pasa=[("agarra", "TOTO", 2)]),
         A("TOTO", "saltar_alto", 2), dict(mode="walk", who="TOTO", to="puerta", frm=4, correr=True),
         A("ABU", "senalar", 3, hacia="TOTO")],
    # 21 · el intercambio: Toto da su regalo
    21: [MU, PN, NOCHE, CAM("izq"),
         *_cast(("G:Pingüino", (2.6, 0.8)), ("ABU", (-2.6, 1.8)), ("TOTO", (-0.2, 0.0))),
         OBJ("amarillo", "gift_yellow", en=(-1.2, 0.0), alto=0.45,
             pasa=[("agarra", "TOTO", 2, dict(va=False)), ("da", "G:Pingüino", 2, dict(en=1.0))]),
         A("G:Pingüino", "saltar_alto", 0), A("ABU", "senalar", 1, hacia="arbol"),
         A("G:Pingüino", "brazos_arriba", 3), A("G:Pingüino", "abrazar", 4, hacia="TOTO"),
         A("TOTO", "mirar_camara", 5), dict(mode="sparkle", who="TOTO")],
    # 22 · los regalos para Toto
    22: [MU, PN, NOCHE, CAM("general", solo=True),
         *_cast(("PIPO", (-1.4, 0.8)), ("LULA", (-3.0, 1.8)), ("ZUMBI", (1.4, 2.4)), ("ABU", (2.4, 3.2)),
                ("TOTO", (0.4, 0.2))),
         A("PIPO", "senalar", 0, hacia="TOTO"),
         OBJ("azul", "gift_blue", en=(-2.4, 1.2), alto=0.45, pasa=[("agarra", "LULA", 1, dict(va=False)), ("da", "TOTO", 1, dict(en=1.2))]),
         OBJ("verde", "gift_green", en=(1.2, 1.9), alto=0.45, pasa=[("agarra", "ZUMBI", 2, dict(va=False)), ("da", "TOTO", 2, dict(en=1.2))]),
         OBJ("gorro", "woolhat19", en=(2.0, 2.8), alto=0.35, pasa=[("agarra", "ABU", 3, dict(va=False)), ("da", "TOTO", 3, dict(en=1.2))]),
         A("ZUMBI", "abrazar", 4, hacia="TOTO"),
         A("TOTO", "mirar_camara", 4), dict(mode="cara", who="TOTO", que="sorpresa", frm=4, hasta=4),
         A("TOTO", "brazos_arriba", 5), dict(mode="sparkle", who="TOTO")],
    # 24 · cierre junto al árbol del pueblo
    24: [MU, PN, NOCHE, CAM("izq"),
         *_cast(("PIPO", "centro"), ("ABU", "izquierda"), ("TOTO", (2.0, 1.0)), ("LULA", (3.4, 2.8)),
                ("G:Pingüino", "junto_baston")),
         A("PIPO", "mirar_camara", 0), A("ABU", "abrazar", 1, hacia="TOTO"), A("TOTO", "brazos_arriba", 2),
         A("PIPO", "mirar_camara", 3), A("LULA", "saltar_alto", 4), A("PIPO", "brazos_arriba", 5)],
}


# --- dos escenas más (el primer armado duró 9:57 y el mínimo es 10 min): se insertan sin estirar las demás ---
_PERS = ("xmas", ["💨"], "ZUMBI TOTO PIPO LULA:happy", [
    L("ZUMBI", "¡Zzzí! ¡Miren! ¡La carta se enganchó en el bastón de caramelo!"),
    L("TOTO", "¡Yo la alcanzo! ¡Salto, salto…!"),
    L("TOTO", "¡Uy! ¡No llego! ¡Pum, de cola en la nieve!"),
    L("PIPO", "¡Zumbi, tú vuelas! ¡Ayúdalo!"),
    L("ZUMBI", "¡Voy! ¡Zzzí… ya casi la tengo!"),
    L("LULA", "¡Oh, no! ¡Otra vez el viento! ¡Se va hacia el lago!")])
_PERS_ST = [MU, PN, CAM("general"),
            *_cast(("TOTO", (-0.6, 2.2)), ("ZUMBI", (0.8, 3.2)), ("PIPO", (1.6, 1.2)), ("LULA", (3.0, 2.6))),
            VUELA([SOBRE(-1.8, 3.4, 1.7), SOBRE(-1.8, 3.4, 1.7)], 0, 5, sp="letter20_long", size=0.1),
            A("ZUMBI", "senalar", 0, hacia="junto_baston"), A("TOTO", "saltar_alto", 1), A("TOTO", "caer", 2), SFX("plop", 2),
            dict(mode="cara", who="TOTO", que="sorpresa", frm=2, hasta=2), A("PIPO", "senalar", 3, hacia="ZUMBI"),
            dict(mode="walk", who="ZUMBI", to=(-1.0, 3.0), frm=4), SFX("whoosh", 5),
            VUELA([SOBRE(-1.8, 3.4, 1.7), (0.9, 0.2), (1.15, 0.1)], 5, 1, sp="letter20_long", size=0.14),
            A("LULA", "temblar", 5)]
_INT = ("snow", ["🎁"], "G:Pingüino PIPO ZUMBI TOTO", [
    L("G:Pingüino", "¿Qué es un intercambio de regalos?"),
    L("PIPO", "¡Cada amigo trae un regalo, y todos se mezclan!"),
    L("ZUMBI", "¡Zzzí! ¡Y después cada uno se lleva uno!"),
    L("G:Pingüino", "¿Y si yo no traigo nada?"),
    L("TOTO", "¡No importa! ¡Para eso están los amigos!"),
    L("PIPO", "¡Cuenta con nosotros a los amigos! ¡Uno, dos, tres, cuatro, cinco!")])
_INT_ST = [MU, SN, CAM("lago"),
           *_cast(("G:Pingüino", (6.0, 11.2)), ("PIPO", (4.2, 8.6)), ("ZUMBI", (3.0, 9.8)), ("TOTO", (5.0, 10.0))),
           A("G:Pingüino", "senalar", 0, hacia="PIPO"), A("PIPO", "brazos_arriba", 1), A("ZUMBI", "girar", 2),
           A("G:Pingüino", "agacharse", 3), A("TOTO", "abrazar", 4, hacia="G:Pingüino"),
           A("PIPO", "mirar_camara", 5), *[A(w, "saltar_alto", 5) for w in ("ZUMBI", "TOTO")]]
S20.insert(11, _PERS)   # después de que el viento se lleva la carta (la 10)
S20.insert(15, _INT)    # después del corazón de Toto (la 13 original, ahora 14)
STAGE20 = {k + (k >= 11) + (k >= 14): v for k, v in STAGE20.items()}
STAGE20[11], STAGE20[15] = _PERS_ST, _INT_ST

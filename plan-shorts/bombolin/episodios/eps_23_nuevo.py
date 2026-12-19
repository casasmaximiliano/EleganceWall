"""Día 23 (sábado 19/12, 18:00): «¡Ramito tiene miedo de volar!» — historia navideña 100 % original en la nieve y en
el pueblo de la Navidad. Vuelve Ramito, el reno del día 10 (el reencuentro con su mamá).
Título: «¡Ramito tiene miedo de volar! 🦌 ¿Llegará al trineo de Papá Noel? | Bombolín y sus amigos».
Subnicho «miedo a probar algo nuevo»: tener miedo está bien; respiro como un globito, miro a mis amigos, empiezo con
algo chiquito y lo intento igual («valiente no es no tener miedo, es intentarlo igual»).

Retención (análisis del 19/12: lo que retiene es la música seguida; la mitad se va en los primeros 13 s):
- arranca con el ESTRIBILLO cantado (`volar`, swing navideño) y la primera escena = la miniatura (Ramito y Bombolín);
- el gag del gancho (Ramito intenta despegar y cae rodando sobre Toto) enseguida, y la promesa antes de los 30 s;
- el estribillo vuelve antes del minuto y medio; nunca más de ~45 s sin canción en los primeros 2 min;
- el juego del niño, dicho cuando se usa: contar «¡uno, dos, tres… A VOLAR!» cada vez que Ramito despega;
- vuelos que se ven (motor: `walk` con `alto` = sube en el aire); un intento cada ~minuto, cada vez más alto;
- humor físico de Toto (aletea las orejas y cae, trineo por la loma, se tira de panza con el pingüino);
- la promesa del título (¿llegará al trineo?) se cumple al FINAL, en el pueblo, de noche.
"""
MU = dict(mode="mundo")
SN = dict(mode="theme", name="snow")
PN = dict(mode="theme", name="pueblo_navidad")
TARDE = dict(mode="luz", nivel="atardecer", frm=0, at="inicio")
NOCHE = dict(mode="luz", nivel="bajita", frm=0, at="inicio")

R = "G:Reno"          # Ramito
M = "G:Mamá Reno"  # en el reparto va «G:Mamá_Reno» (el espacio separa personajes)
P = "G:Pingüino"
B = "G:Búho"
PINO = (3.6, 1.6)     # el «pino» hasta donde vuela la primera vez (en el aire, a la derecha)
TRINEO = (2.8, 2.6)   # el trineo de Papá Noel en la plaza del pueblo


def L(sp, es):
    return (sp, es, es)


def A(who, que, frm, **kw):
    return dict(mode="accion", who=who, que=que, frm=frm, **kw)


def SFX(name, frm, at="inicio"):
    return dict(mode="sfx", name=name, frm=frm, at=at)


def CAM(vista, frm=0, **kw):
    return dict(mode="cam", vista=vista, frm=frm, **kw)


def CARA(who, emo, frm, hasta=None):
    return dict(mode="cara", who=who, emo=emo, frm=frm, hasta=frm if hasta is None else hasta)


def _cast(*pares):
    return [dict(mode="pos", who=w, at=a) for w, a in pares]


def G(sp, at, alto, frm=0, hasta=None, **kw):
    d = dict(sp=sp, em="•", mode="ground", at=at, alto=alto, frm=frm, **kw)
    if hasta is not None:
        d["hasta"] = hasta
    return d


def WALK(who, to, frm, **kw):
    return dict(mode="walk", who=who, to=to, frm=frm, **kw)


def VUELA(to, alto, frm, **kw):
    """Ramito vuela: va hasta «to» subiendo (o bajando) hasta la altura «alto» (en unidades del mundo)."""
    return dict(mode="walk", who=R, to=to, frm=frm, alto=alto, libre=True, **kw)


S23 = [
    # 0 · ESTRIBILLO de entrada (la primera escena = la miniatura: Ramito y Bombolín de cerca)
    ("SONGCLIP", "volar", 0.0, 11.6),
    # 1 · GANCHO: Ramito intenta despegar desde la loma… y cae rodando sobre Toto
    ("snow", ["🦌"], "G:Reno TOTO PIPO", [
        L(R, "¡Uno, dos, tres… despego!"),
        L(R, "¡Aaay! ¡No vuelo! ¡Me resbalooo!"),
        L("TOTO", "¡Uy, uy, uy! ¡Un reno viene rodando!"),
        L("TOTO", "¡Pum! ¡Me aplastó un reno! ¡Ja, ja!"),
        L("PIPO", "¡Ramito! ¡Es nuestro amigo, el renito!")]),
    # 2 · la promesa (antes de los 30 s) y el juego del niño
    ("snow", ["🦌"], "G:Mamá_Reno G:Reno PIPO ZUMBI LULA:happy", [
        L(M, "¡Ramito! Esta noche es Nochebuena."),
        L(M, "Papá Noel necesita a todos los renos para volar."),
        L(R, "Pero yo nunca volé… ¡y me da mucho miedo!"),
        L("PIPO", "¡Te ayudamos! ¡Antes de la noche vas a volar!"),
        L("ZUMBI", "¡Zzzí! ¡Y tú cuenta con nosotros cuando despegue!"),
        L("LULA", "¡Uno, dos, tres… a volar!")]),
    # 3 · lección 1 de Zumbi: las alas (Toto aletea las orejas y cae)
    ("snow", ["🐝"], "ZUMBI G:Reno TOTO", [
        L("ZUMBI", "¡Primera lección! ¡Mueve las alas rápido! ¡Zzzz!"),
        L(R, "¡Pero yo no tengo alas!"),
        L("TOTO", "¡Yo tampoco! ¡Muevo las orejas! ¡Flip, flip!"),
        L("TOTO", "¡Salto y vuelo! ¡Hop! ¡Uy! ¡Pum! ¡Al suelo!"),
        L(R, "¡Ja, ja, ja! ¡Toto, eres muy gracioso!")]),
    ("SONGCLIP", "volar", 11.6, 24.0),
    # 5 · Abu: la magia de la Navidad (y la nube que tapa)
    ("snow", ["✨"], "ABU G:Reno LULA:happy", [
        L("ABU", "Los renos vuelan con la magia de la Navidad."),
        L(R, "¿Y dónde está esa magia? ¿La busco?"),
        L("ABU", "Ya está dentro de ti, Ramito."),
        L("ABU", "Pero el miedo la tapa, como una nube."),
        L("LULA", "¡Ey! ¡Yo soy una nube y no tapo nada!"),
        L("ABU", "¡Ja, ja! Tú no, Lula. Tú eres una nube buena.")]),
    # 6 · lección 2 de Lula: pensar en cosas livianas → sube un poquito… mira abajo… ¡plop!
    ("snow", ["☁"], "LULA:happy G:Reno PIPO", [
        L("LULA", "Yo floto porque pienso en cosas livianas."),
        L("LULA", "Una pluma, una burbuja, un copito…"),
        L(R, "Pluma, burbuja, copito… ¡Ey! ¡Estoy subiendo!"),
        L(R, "¡Ay! ¡Miré para abajo! ¡Qué alto!"),
        L(R, "¡Plop! ¡Me caí en la nieve!"),
        L("PIPO", "¡Pero subiste un poquito! ¡Eso ya es volar!")]),
    # 7 · el miedo: respirar como un globito (el niño respira)
    ("snow", ["🎈"], "G:Reno ABU PIPO TOTO", [
        L(R, "Tengo miedo de caerme otra vez."),
        L("ABU", "Tener miedo está bien. Los valientes también lo tienen."),
        L("ABU", "Cuando el miedo llega, respiramos como un globito."),
        L("PIPO", "¡Respira con nosotros! ¡Inflo la panza… y fuuu!"),
        L("TOTO", "¡Fuuu! ¡Uy! ¡Soplé tan fuerte que me caí!"),
        L(R, "Fuuu… ¡Ey! Ya tiemblo menos.")]),
    ("SONGCLIP", "volar", 24.0, 37.0),
    # 9 · Toto «vuela» en trineo por la loma
    ("snow", ["🛷"], "TOTO ZUMBI G:Reno LULA:happy", [
        L("TOTO", "¡Yo sé volar! ¡Con el trineo, desde la loma!"),
        L("ZUMBI", "¡Zzzí! ¡Toto, cuidado! ¡Esa loma es muy alta!"),
        L("TOTO", "¡Wiii! ¡Vuelo, vuelo, vuelo!"),
        L("TOTO", "¡Pum! ¡Aterricé en un montón de nieve!"),
        L(R, "¡Ja, ja! ¡Me reí tanto que se me fue el miedo!"),
        L("LULA", "¡Reírse también ayuda!")]),
    # 10 · lección 3 de Bombolín: empezar con algo chiquito → ¡vuela hasta el pino!
    ("snow", ["🌲"], "PIPO G:Reno LULA:happy TOTO", [
        L("PIPO", "Ramito, empieza con un vuelito chiquito."),
        L(R, "¿Chiquito? Bueno… hasta ese pino."),
        L("LULA", "¡Cuenta con nosotros! ¡Uno, dos, tres… a volar!"),
        L(R, "¡Volé! ¡Volé hasta el pino!"),
        L("TOTO", "¡Bravo, Ramito! ¡Grita bravo con nosotros!"),
        L("PIPO", "¡Bravo! ¡Ahora, a cantar y a volar!")]),
    ("SONG", "volar"),
    # 12 · el pingüino: no todos vuelan igual (el niño se desliza de panza)
    ("snow", ["🐧"], "G:Pingüino G:Reno TOTO ZUMBI", [
        L(P, "¿Volar? Yo no vuelo. ¡Yo me deslizo de panza!"),
        L(P, "¡Así! ¡Wiii! ¡Muy rápido por el hielo!"),
        L("TOTO", "¡Yo también! ¡Me tiro de panza! ¡Wiii!"),
        L("TOTO", "¡Uy! ¡Me pasé! ¡Pum, contra la nieve!"),
        L("ZUMBI", "¡Zzzí! ¡Desliza tus manitos como un pingüino!"),
        L(P, "Cada uno tiene su forma, Ramito. ¡Tú vas a volar!")]),
    # 13 · carrera de despegue (el niño corre en su lugar)
    ("snow", ["🏃"], "TOTO G:Reno PIPO ZUMBI", [
        L("TOTO", "¡Los aviones corren antes de volar! ¡Corre, Ramito!"),
        L("PIPO", "¡Corre en tu lugar con Ramito! ¡Rápido, rápido!"),
        L(R, "¡Corro, corro, corro… y salto!"),
        L(R, "¡Uy! ¡Casi! ¡Floté un segundito!"),
        L("ZUMBI", "¡Zzzí! ¡Cada vez vuelas un poquito más!"),
        L("TOTO", "¡Yo corrí tan rápido que me mareé! ¡Uy, uy, uy!")]),
    # 14 · la tarde: las campanas del trineo
    ("snow", ["🔔"], "ZUMBI G:Mamá_Reno G:Reno PIPO", [
        L("ZUMBI", "¡Zzzí! ¡Miren el cielo! Se está haciendo de noche."),
        L(M, "¡Escuchen! ¡Las campanas del trineo!"),
        L(M, "¡Ramito, ya es la hora! ¡Vamos al pueblo!"),
        L(R, "¿Ya? ¡Pero yo solo volé hasta un pino!"),
        L("PIPO", "¡Vamos todos contigo! ¡No estás solo!")]),
    # 14 · mini-peligro: practica más alto… y no sabe bajar
    ("snow", ["🦌"], "G:Reno ZUMBI ABU PIPO", [
        L(R, "Practico una vez más. ¡Más alto!"),
        L(R, "¡Ay! ¡Muy alto! ¡No sé bajar!"),
        L("ZUMBI", "¡Zzzí! ¡No mires abajo! ¡Mírame a mí!"),
        L("ABU", "Respira, Ramito. Baja despacito, como una pluma."),
        L(R, "Fuuu… bajo… bajo… ¡llegué!"),
        L(R, "¡Mirar a mis amigos me ayudó!")]),
    # 15 · Don Búho, el que vuela de noche: mirar la estrella
    ("snow", ["🦉"], "G:Búho G:Reno LULA:happy", [
        L(B, "¡Uuu, uuu! ¿Un renito que va a volar de noche?"),
        L(R, "Sí, Don Búho. Pero de noche está oscuro."),
        L(B, "Yo vuelo de noche mirando la estrella más grande."),
        L(B, "Si la miras a ella, nunca te pierdes."),
        L("LULA", "¡Busca la estrella con nosotros! ¿La ves? ¡Ahí arriba!"),
        L(R, "¡La veo! ¡Brilla un montón!")]),
    ("SONGCLIP", "volar", 37.0, 51.0),
    # 17 · el pueblo de noche: el trineo de Papá Noel
    ("xmas", ["🛷"], "LULA:happy G:Mamá_Reno TOTO G:Reno PIPO ZUMBI", [
        L("LULA", "¡Qué lindo está el pueblo de noche!"),
        L(M, "Ahí está el trineo de Papá Noel. ¡Ya casi sale!"),
        L("TOTO", "¡Uy, uy, uy! ¡Está lleno de regalos!"),
        L(R, "Ay… el miedo volvió. Me tiemblan las patitas."),
        L("PIPO", "¿Te acuerdas? Respiras, miras a tus amigos…"),
        L("ZUMBI", "¡…y contamos todos juntos!")]),
    # 18 · Copito los despide; el miedo y la respiración (el niño respira otra vez)
    ("xmas", ["⛄"], "G:Copito G:Reno ABU TOTO", [
        L("G:Copito", "¡Ramito! ¡Vine a verte volar!"),
        L(R, "¿Y si me caigo delante de todos?"),
        L("ABU", "Si te caes, te levantas. Nosotros te ayudamos."),
        L("TOTO", "¡Yo me caí diez veces hoy! ¡Y mírame, feliz!"),
        L(R, "¡Ja, ja! Es verdad. Respiro como un globito… fuuu.")]),
    # 19 · ¡EL GRAN DESPEGUE! El niño cuenta con todos
    ("xmas", ["🦌"], "PIPO LULA:happy TOTO ZUMBI G:Reno", [
        L("PIPO", "¡Todos juntos! ¡Y tú también, bien fuerte!"),
        L("LULA", "¡Uno!"),
        L("TOTO", "¡Dos!"),
        L("ZUMBI", "¡Tres!"),
        L("PIPO", "¡A VOLAR!"),
        L(R, "¡Estoy volando! ¡Mamá, mírame! ¡Estoy volando!")]),
    ("SONGCLIP", "volar", 82.0, 95.9),
    # 21 · orgullo y la lección
    ("xmas", ["⭐"], "G:Mamá_Reno G:Reno ABU PIPO", [
        L(M, "¡Ramito, estoy muy orgullosa de ti!"),
        L(R, "Todavía tengo un poquito de miedo…"),
        L(R, "¡Pero lo hice igual!"),
        L("ABU", "Valiente no es no tener miedo. Es intentarlo igual."),
        L("PIPO", "¡Ramito es el reno más valiente!")]),
    # 22 · Ramito se va con el trineo
    ("xmas", ["🎁"], "G:Reno G:Mamá_Reno TOTO LULA:happy ZUMBI", [
        L(R, "¡Gracias, amigos! ¡Me voy con Papá Noel!"),
        L(M, "¡Feliz Navidad a todos!"),
        L("TOTO", "¡Adiós, Ramito! ¡Lleva muchos regalos!"),
        L("LULA", "¡Miren! ¡Allá arriba! ¡Una lucecita roja!"),
        L("ZUMBI", "¡Zzzí! ¡Es la nariz de Ramito!")]),
    # 23 · cierre
    ("xmas", ["🦌"], "PIPO TOTO ABU LULA:happy", [
        L("PIPO", "¿Y tú? ¿Qué cosa nueva te da miedo probar?"),
        L("TOTO", "¡A mí, comer brócoli! ¡Uy, uy, uy!"),
        L("ABU", "Respira, empieza chiquito, y lo intentas igual."),
        L("LULA", "¡Feliz Nochebuena, amigos!"),
        L("PIPO", "¡Un, dos, tres, a descubrir otra vez!")]),
]

# --- puesta en escena ---------------------------------------------------------------------------------------------
# nieve: el frente (a los costados y adelante, de cara a la cámara general) y la loma (detalle)
FR, IZ, DE = (0.0, -1.8), (-2.0, -1.0), (2.0, -1.2)
IZ2, DE2 = (-3.2, 0.0), (3.4, 0.2)
CL = (0.6, -0.6)   # centro cercano

STAGE23 = {
    # 1 · gancho en primer plano: Ramito cae rodando de la loma sobre Toto
    1: [MU, SN, CAM("detalle"),
        *_cast((R, "mitad_loma"), ("TOTO", "abajo_loma"), ("PIPO", (4.0, 2.4))),
        A(R, "mirar_camara", 0), A(R, "agacharse", 0), VUELA("mitad_loma", 0.5, 0, dur=1.0),
        A(R, "girar", 1), VUELA((5.0, 3.0), 0.0, 1, correr=True), SFX("whoosh", 1),
        A("TOTO", "temblar", 2), CARA("TOTO", "sorpresa", 2), A("TOTO", "caer", 3), SFX("plop", 3),
        A("PIPO", "senalar", 4, hacia=R)],
    # 2 · la promesa
    2: [MU, SN, CAM("general"),
        *_cast((M, DE2), (R, CL), ("PIPO", IZ), ("ZUMBI", DE), ("LULA", IZ2)),
        A(M, "senalar", 0, hacia="cielo"), A(R, "temblar", 2), A("PIPO", "brazos_arriba", 3),
        A("ZUMBI", "mirar_camara", 4), A("LULA", "saltar_alto", 5)],
    # 3 · las alas
    3: [MU, SN, CAM("general"),
        *_cast(("ZUMBI", DE), (R, CL), ("TOTO", IZ)),
        A("ZUMBI", "girar", 0), A(R, "brazos_arriba", 1), A("TOTO", "girar", 2), A("TOTO", "saltar_alto", 3),
        A("TOTO", "caer", 3), SFX("plop", 3, at="fin"), A(R, "saltar_alto", 4)],
    # 5 · la magia
    5: [MU, SN, CAM("der"),
        *_cast(("ABU", IZ), (R, CL), ("LULA", DE)),
        A("ABU", "senalar", 0, hacia="cielo"), A(R, "girar", 1), A("ABU", "senalar", 2, hacia=R),
        A("LULA", "brazos_arriba", 4), A("ABU", "abrazar", 5, hacia="LULA")],
    # 6 · sube un poquito, mira abajo, ¡plop!
    6: [MU, SN, CAM("general"),
        *_cast(("LULA", IZ), (R, CL), ("PIPO", DE)),
        A("LULA", "brazos_arriba", 0), A("LULA", "girar", 1),
        VUELA((0.8, -0.4), 0.8, 2), dict(mode="sparkle", who=R, frm=2), SFX("brillito", 2),
        A(R, "temblar", 3), CARA("PIPO", "sorpresa", 3),
        VUELA((0.9, -0.5), 0.0, 4, dur=0.6), SFX("plop", 4), A(R, "caer", 4), A("PIPO", "brazos_arriba", 5)],
    # 7 · respirar como un globito
    7: [MU, SN, CAM("der"),
        *_cast((R, CL), ("ABU", IZ), ("PIPO", FR), ("TOTO", DE)),
        A(R, "agacharse", 0), A("ABU", "abrazar", 1, hacia=R), A("PIPO", "mirar_camara", 3),
        A("PIPO", "brazos_arriba", 3), A("TOTO", "brazos_arriba", 4), A("TOTO", "caer", 4), SFX("plop", 4, at="fin"),
        A(R, "brazos_arriba", 5)],
    # 9 · Toto en trineo por la loma
    9: [MU, SN, CAM("detalle"),
        *_cast(("TOTO", "mitad_loma"), ("ZUMBI", (5.0, 4.8)), (R, (4.4, 3.4)), ("LULA", (6.6, 4.4))),
        G("sled", "mitad_loma", 0.55, 0, 1, mostrar=True),
        A("TOTO", "brazos_arriba", 0), A("ZUMBI", "temblar", 1),
        WALK("TOTO", (5.0, 3.0), 2, correr=True), G("sled", (5.0, 3.2), 0.55, 2, 3), SFX("whoosh", 2),
        A("TOTO", "caer", 3), SFX("plop", 3), A(R, "saltar_alto", 4), A("LULA", "saltar_alto", 5)],
    # 10 · el primer vuelo de verdad: hasta el pino
    10: [MU, SN, CAM("general"),
         *_cast(("PIPO", IZ), (R, CL), ("LULA", IZ2), ("TOTO", DE)),
         A("PIPO", "senalar", 0, hacia=R), A(R, "senalar", 1, hacia="derecha"), A("LULA", "mirar_camara", 2),
         VUELA(PINO, 1.1, 3), dict(mode="sparkle", who=R, frm=3), SFX("tada", 3),
         A("TOTO", "brazos_arriba", 4), A("TOTO", "mirar_camara", 4), A("PIPO", "saltar_alto", 5)],
    # 12 · el pingüino
    12: [MU, SN, CAM("lago"),
         *_cast((P, (6.0, 11.2)), (R, (4.6, 9.4)), ("TOTO", (5.2, 10.2)), ("ZUMBI", (3.4, 9.0))),
         A(P, "agacharse", 0), WALK(P, "hielo", 1, correr=True), SFX("whoosh", 1),
         A("TOTO", "agacharse", 2), WALK("TOTO", (6.8, 11.4), 2, correr=True),
         A("TOTO", "caer", 3), SFX("plop", 3), A("ZUMBI", "mirar_camara", 4), A(P, "senalar", 5, hacia=R)],
    # 13 · carrera de despegue
    13: [MU, SN, CAM("general"),
         *_cast(("TOTO", DE), (R, IZ), ("PIPO", FR), ("ZUMBI", DE2)),
         A("TOTO", "senalar", 0, hacia=R), A("PIPO", "mirar_camara", 1),
         WALK(R, (1.6, -0.8), 2, correr=True), SFX("pasos", 2),
         VUELA((2.6, -0.4), 0.6, 3, dur=1.2), VUELA((3.0, -0.4), 0.0, 4, dur=0.8), SFX("plop", 4),
         A("ZUMBI", "brazos_arriba", 4), A("TOTO", "girar", 5), A("TOTO", "caer", 5)],
    # 14 · la tarde y las campanas
    14: [MU, SN, TARDE, CAM("general"),
         *_cast(("ZUMBI", DE), (M, DE2), (R, CL), ("PIPO", IZ)),
         A("ZUMBI", "senalar", 0, hacia="cielo"), SFX("ding", 1), A(M, "girar", 1), A(M, "senalar", 2, hacia=R),
         A(R, "temblar", 3), A("PIPO", "abrazar", 4, hacia=R)],
    # 15 · más alto… y no sabe bajar
    15: [MU, SN, TARDE, CAM("general"),
         *_cast((R, CL), ("ZUMBI", DE), ("ABU", IZ), ("PIPO", FR)),
         VUELA((0.8, 0.4), 1.9, 0), SFX("whoosh", 0), A(R, "temblar", 1), CARA("PIPO", "sorpresa", 1),
         A("ZUMBI", "brazos_arriba", 2), A("ABU", "senalar", 3, hacia=R),
         VUELA((0.6, -0.4), 0.0, 4, dur=2.6), A(R, "brazos_arriba", 5), dict(mode="sparkle", who=R, frm=5)],
    # 16 · Don Búho y la estrella
    16: [MU, SN, NOCHE, CAM("general"),
         *_cast((B, DE), (R, CL), ("LULA", IZ)),
         dict(sp="star", em="•", mode="sky", x=0.72, y=0.12, size=0.07, frm=2),
         A(B, "girar", 0), A(R, "temblar", 1), A(B, "senalar", 2, hacia="cielo"), A(B, "mirar_camara", 3),
         A("LULA", "senalar", 4, hacia="cielo"), A("LULA", "mirar_camara", 4), A(R, "saltar_alto", 5)],
    # 18 · el pueblo de noche y el trineo
    18: [MU, PN, NOCHE, CAM("general"),
         *_cast(("LULA", (-3.4, 1.8)), (M, (3.6, 1.8)), ("TOTO", (1.6, 0.4)), (R, (0.2, 0.8)), ("PIPO", (-1.6, 0.4)),
                ("ZUMBI", (-0.6, 2.2))),
         G("sled", TRINEO, 0.8, 0, mostrar=True),
         A("LULA", "brazos_arriba", 0), A(M, "senalar", 1, hacia="sled"), A("TOTO", "saltar_alto", 2),
         A(R, "temblar", 3), CARA("TOTO", "sorpresa", 2), A("PIPO", "abrazar", 4, hacia=R), A("ZUMBI", "brazos_arriba", 5)],
    # 19 · Copito; respirar otra vez
    19: [MU, PN, NOCHE, CAM("izq"),
         *_cast(("G:Copito", "plaza"), (R, "centro"), ("ABU", "izquierda"), ("TOTO", "derecha")),
         G("sled", TRINEO, 0.8, 0),
         A("G:Copito", "brazos_arriba", 0), A(R, "agacharse", 1), A("ABU", "abrazar", 2, hacia=R),
         A("TOTO", "caer", 3), SFX("plop", 3, at="fin"), A(R, "brazos_arriba", 4)],
    # 20 · ¡EL GRAN DESPEGUE!
    20: [MU, PN, NOCHE, CAM("general"),
         *_cast(("PIPO", (-1.6, 0.6)), ("LULA", (-3.0, 1.4)), ("TOTO", (1.6, 0.8)), ("ZUMBI", (3.0, 1.2)),
                (R, (0.0, 1.6))),
         G("sled", TRINEO, 0.8, 0),
         A("PIPO", "mirar_camara", 0), A("LULA", "brazos_arriba", 1), A("TOTO", "brazos_arriba", 2),
         A("ZUMBI", "brazos_arriba", 3), A(R, "agacharse", 3), A("PIPO", "saltar_alto", 4), SFX("whoosh", 4),
         VUELA((0.4, 3.0), 2.3, 4, dur=2.6), dict(mode="sparkle", who=R, frm=4),
         VUELA((-1.4, 3.6), 2.6, 5), SFX("tada", 5)],
    # 22 · orgullo
    22: [MU, PN, NOCHE, CAM("general"),
         *_cast((M, (2.6, 1.4)), (R, (1.0, 0.6)), ("ABU", (-1.0, 0.8)), ("PIPO", (-2.6, 0.4))),
         G("sled", TRINEO, 0.8, 0),
         A(M, "abrazar", 0, hacia=R), A(R, "agacharse", 1), A(R, "saltar_alto", 2), A("ABU", "mirar_camara", 3),
         A("PIPO", "brazos_arriba", 4)],
    # 23 · se va volando con el trineo: la lucecita roja en el cielo
    23: [MU, PN, NOCHE, CAM("general"),
         *_cast((R, (0.6, 1.6)), (M, (2.4, 1.8)), ("TOTO", (-1.2, 0.6)), ("LULA", (-2.8, 1.2)), ("ZUMBI", (3.4, 0.8))),
         G("sled", TRINEO, 0.8, 0, 1),
         A(R, "brazos_arriba", 0), A(M, "brazos_arriba", 1),
         VUELA((0.0, 7.6), 3.4, 1, dur=3.2), VUELA((2.4, 7.6), 3.4, 1, dur=3.2) | dict(who=M),
         A("TOTO", "brazos_arriba", 2),
         dict(sp="star", em="•", mode="sky", x=0.55, y=0.14, size=0.04, frm=3),
         A("LULA", "senalar", 3, hacia="cielo"), A("ZUMBI", "senalar", 4, hacia="cielo")],
    # 24 · cierre junto al árbol
    24: [MU, PN, NOCHE, CAM("general"),
         *_cast(("PIPO", (-0.4, 0.2)), ("TOTO", (1.6, 0.6)), ("ABU", (-2.4, 0.8)), ("LULA", (3.4, 1.4))),
         A("PIPO", "mirar_camara", 0), A("TOTO", "temblar", 1), A("ABU", "abrazar", 2, hacia="TOTO"),
         A("LULA", "saltar_alto", 3), A("PIPO", "brazos_arriba", 4)],
}

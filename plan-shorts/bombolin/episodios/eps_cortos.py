"""Shorts planificados desde cero (tanda 3, 28/12 al 3/1). Estudio y fórmula: analisis/estudio_shorts_26-12.md.
Números 101 a 107 y 111 (no son días). Los arma redes/corto.py en vertical, con el motor de los capítulos.
Cada short: lo raro en el primer segundo, tres intentos, solución que el niño ya sabía y final que enlaza con el principio.
TEXTO[n] = palabra gigante en pantalla: (frase contada en todo el short, texto, color)."""
from eps_26_nuevo import A, CAM, CARA, G, L, MU, ON, SFX, WALK, _cast, _vuela

F = lambda v, *f, **k: [CAM(v, i, fija=True, abierto=True, **k) for i in f]  # noqa: E731
Z = lambda v, w, *f, z=1.3: [CAM(v, i, fija=True, abierto=True, sigue=w, zoom=z) for i in f]  # noqa: E731
C = lambda w, a, f, **k: WALK(w, a, f, correr=True, **k)  # noqa: E731
TH = lambda n: [MU, dict(mode="theme", name=n)]  # noqa: E731
FG = lambda tipo, col, f, **k: dict(mode="fuegos", tipo=tipo, col=col, frm=f, **k)  # noqa: E731
PARA = lambda f, h=None: ON("paraguas34", "TOTO", f, h, at=(0.08, 0.1), w=1.75, mano=False)  # noqa: E731
GOTAS = lambda f, h=None, n=30, sube=0.3: dict(sp="lluvia", em="•", mode="rain", who="TOTO", n=n, frm=f, sube=sube, **({} if h is None else dict(hasta=h)))  # noqa: E731
PD, PN, PY, BA, CA, CU, JA = (TH(x) for x in ("plaza", "noche_plaza", "noche_playa", "bath", "casaabu", "cuarto_noche", "meadow"))

CORTOS = {
    101: dict(id="falta_el_7", titulo="¡Se perdió el 7! 🎆 Cuenta regresiva de Año Nuevo", s=[
        ("night", ["🎆"], "TOTO PIPO", [
            L("TOTO", "¡Diez, nueve, ocho… SEIS!"),
            L("PIPO", "¡Toto! ¡Falta el SIETE!")]),
        ("night", ["👟"], "TOTO PIPO ZUMBI", [
            L("TOTO", "¿Es este?"),
            L("PIPO", "¡Nooo! ¡Es un zapato!"),
            L("ZUMBI", "¡Zzzí! ¿Soy yo?"),
            L("PIPO", "¡Nooo! ¡Eres una abeja!")]),
        ("night", ["7️⃣"], "TOTO PIPO", [
            L("PIPO", "¡Toto! ¡Está detrás de ti!"),
            L("TOTO", "¡Se quedó dormido! ¡Arriba, siete!")]),
        ("night", ["🎆"], "TOTO PIPO", [
            L("ALL", "¡Siete, seis, cinco, cuatro, tres, dos, uno!"),
            L("ALL", "¡Feliz Año Nuevo!"),
            L("TOTO", "¡Oh, no! ¡Se durmió otra vez!")])],
        st={0: [*PN, *F("general", 0, 1, todo=True), *_cast(("TOTO", (0.0, -0.8)), ("PIPO", (1.7, -0.4))), A("TOTO", "saltitos", 0), CARA("TOTO", "risa", 0, 0), SFX("silbido", 0, at="fin"), CARA("PIPO", "sorpresa", 1), CARA("TOTO", "sorpresa", 1)],
            1: [*PN, *F("general", 0, 1, 2, 3, todo=True), *_cast(("TOTO", (-0.1, -0.6)), ("PIPO", (1.7, -0.3)), ("ZUMBI", (0.9, 1.0))), WALK("ZUMBI", (0.85, 0.9), 2, alto=0.95, libre=True), G("zapato34", (0.75, -2.0), 0.52, 0, hasta=1), SFX("plop", 0), CARA("PIPO", "risa", 1), CARA("PIPO", "risa", 3), A("PIPO", "carcajada", 3), CARA("TOTO", "verguenza", 3)],
            2: [*PN, *F("general", 0, 1, todo=True), *_cast(("TOTO", (-0.2, -1.0)), ("PIPO", (1.75, -0.6))), G("siete34_z", (0.45, 1.2), 3.1, 0), SFX("ronquido", 0), CARA("TOTO", "sorpresa", 0, 1), A("TOTO", "saltar_alto", 1, delay=0.6)],
            3: [*PN, *F("general", 0, 1, 2, todo=True), *_cast(("TOTO", (-0.4, -1.0)), ("PIPO", (1.75, -0.7))), G("siete34", (0.6, 1.2), 3.1, 0, hasta=1), G("siete34_z", (0.6, 1.2), 3.1, 2), SFX("ronquido", 2), *[A(w, "saltitos", 0) for w in ("TOTO", "PIPO")],
                dict(mode="fuegos", show="gran", frm=1), A("PIPO", "brazos_arriba", 1), A("TOTO", "saltar_alto", 1), SFX("tada", 1), CARA("TOTO", "risa", 1, 1), CARA("PIPO", "risa", 1, 1), CARA("TOTO", "sorpresa", 2), CARA("PIPO", "sorpresa", 2)]},
        texto=[(0, "¿Y EL 7?", "oro"), (3, "¡NO!", "rojo"), (5, "¡NO!", "rojo"), (6, "¡AHÍ!", "verde"), (8, "7 6 5 4 3 2 1", "cuenta"), (9, "¡FELIZ 2027!", "oro")]),

    102: dict(id="truco_fuegos", titulo="El truco para que no le asusten los fuegos artificiales 🎇", s=[
        ("night", ["💥"], "LULA:shy ABU", [
            L("LULA", "¡AY! ¡Qué ruido tan fuerte!"),
            L("ABU", "Ven, mi cielo. Tengo un truco.")]),
        ("night", ["🙉"], "ABU LULA:shy PIPO", [
            L("ABU", "Uno: nos tapamos las orejas."),
            L("ABU", "Dos: un abrazo bien fuerte."),
            L("ABU", "Tres: gritamos PUM nosotros.")]),
        ("night", ["🎇"], "LULA:happy ABU PIPO", [
            L("ALL", "¡Uno, dos, tres… PUM!"),
            L("LULA", "¡Lo hice yo! ¡Yo hice PUM!")]),
        ("night", ["🎇"], "TOTO PIPO", [
            L("TOTO", "¡Ahora yo! ¡PUUUM!")])],
        st={0: [*PN, *F("general", 0, 1, todo=True), *_cast(("LULA", (0.0, 0.4)), ("ABU", (1.35, -0.7))), FG("peonia", "rojo", 0, x=0.5, z=10, r=5.0, sube=0.15), SFX("pum", 0), CARA("LULA", "miedo", 0, 1), A("LULA", "temblar", 0, hasta=1), A("LULA", "saltar_alto", 0), A("ABU", "mirar_camara", 1)],
            1: [*PN, *F("general", 0, 1, 2, todo=True), *_cast(("PIPO", (-0.2, -0.9)), ("ABU", (1.95, -0.5)), ("LULA", (0.45, 0.9))), WALK("LULA", (0.6, 0.9), 0, alto=0.55, libre=True), A("PIPO", "taparse", 0), CARA("LULA", "miedo", 0, 0), A("PIPO", "abrazar", 1, hacia="ABU"), CARA("LULA", "risa", 1, 2), A("PIPO", "brazos_arriba", 2)],
            2: [*PN, *F("general", 0, 1, todo=True), *_cast(("PIPO", (-0.2, -0.9)), ("ABU", (1.95, -0.5)), ("LULA", (0.4, 0.9))), WALK("LULA", (0.6, 0.88), 0, alto=0.55, libre=True), FG("peonia", "dorado", 0, x=0.5, z=10, r=6.0, sube=0.8, at="fin"), *[A(w, "saltar_alto", 0, at="fin") for w in ("LULA", "PIPO")], SFX("pum", 0, at="fin"), CARA("PIPO", "risa", 0, 1), CARA("LULA", "risa", 1), A("LULA", "saltitos", 1)],
            3: [*PN, *F("general", 0, todo=True), *_cast(("TOTO", (-0.2, -0.9)), ("PIPO", (1.7, -0.5))), dict(mode="fuegos", show="gran", frm=0), A("TOTO", "saltar_alto", 0), A("TOTO", "caer", 0, at="fin"), CARA("PIPO", "risa", 0), A("PIPO", "aplaudir", 0)]},
        texto=[(0, "¡PUM!", "rojo"), (1, "EL TRUCO DE ABU", "verde"), (2, "1. OREJAS TAPADAS", "oro"), (3, "2. ABRAZO FUERTE", "oro"), (4, "3. GRITAMOS ¡PUM!", "oro"), (5, "¡PUM!", "rojo"), (7, "¡PUUUM!", "rojo")]),

    103: dict(id="baila_dino", titulo="Baila como un dino… ¡y QUIETO! 🦖 Juego para niños", cancion=dict(id="quieto", desde=3.70, pausas=[(11.96, 1.0), (19.96, 1.0)]), s=[
        ("meadow", ["🦖"], "PIPO TOTO", [L("ALL", "¡Camina, camina, pasito de dino!")]),
        ("meadow", ["🦖"], "TOTO PIPO ZUMBI", [L("ALL", "¡Salta, salta, salta conmigo!")]),
        ("meadow", ["🦖"], "PIPO TOTO", [L("ALL", "¡Gira, gira, como un remolino!")]),
        ("meadow", ["🦖"], "TOTO PIPO ZUMBI", [L("ALL", "¡Uno, dos, tres… quieto!")]),
        ("meadow", ["🦖"], "PIPO TOTO", [L("ALL", "¡Mueve, mueve, mueve la cola!")]),
        ("meadow", ["🦖"], "TOTO PIPO", [L("ALL", "¡Rueda, rueda, como una bola!")]),
        ("meadow", ["🦖"], "PIPO TOTO ZUMBI", [L("ALL", "¡Salta, salta, hasta las olas!")]),
        ("meadow", ["🦖"], "ZUMBI TOTO PIPO", [L("ALL", "¡Uno, dos, tres… quieto!"), L("TOTO", "¡Te vi, Zumbi! ¡Te moviste!")])],
        st={0: [*PD, *F("general", 0, todo=True), *_cast(("PIPO", (-1.2, -0.8)), ("TOTO", (-3.2, -0.5))), WALK("PIPO", (1.6, -0.6), 0), WALK("TOTO", (-0.3, -0.9), 0)],
            1: [*PD, *F("general", 0, todo=True), *_cast(("TOTO", (-0.2, -0.9)), ("PIPO", (1.7, -0.6)), ("ZUMBI", (0.8, 0.9))), *[A(w, "saltar_alto", 0, palabra=k) for w in ("TOTO", "PIPO", "ZUMBI") for k in (0, 2)]],
            2: [*PD, *F("general", 0, todo=True), *_cast(("PIPO", (-0.1, -0.9)), ("TOTO", (1.7, -0.6))), *[A(w, "girar", 0, palabra=k) for w in ("PIPO", "TOTO") for k in (0, 3)]],
            3: [*PD, *F("general", 0, todo=True), *_cast(("TOTO", (-0.2, -0.9)), ("PIPO", (1.7, -0.6)), ("ZUMBI", (0.8, 0.9))), A("PIPO", "brazos_arriba", 0), A("ZUMBI", "saltitos", 0), A("TOTO", "saltar_alto", 0, palabra=3), CARA("TOTO", "sorpresa", 0)],
            4: [*PD, *F("general", 0, todo=True), *_cast(("PIPO", (-0.2, -1.0)), ("TOTO", (1.7, -0.5))), *[A(w, "balancearse", 0) for w in ("PIPO", "TOTO")], A("PIPO", "girar", 0, palabra=4)],
            5: [*PD, *F("general", 0, todo=True), *_cast(("TOTO", (-1.6, -1.2)), ("PIPO", (1.7, -0.1))), A("TOTO", "rodar", 0), WALK("TOTO", (0.3, -1.2), 0), CARA("PIPO", "risa", 0), A("PIPO", "aplaudir", 0)],
            6: [*PD, *F("general", 0, todo=True), *_cast(("PIPO", (-0.2, -0.9)), ("TOTO", (1.7, -0.7)), ("ZUMBI", (0.75, 0.9))), *[A(w, "saltar_alto", 0, palabra=k) for w in ("PIPO", "TOTO", "ZUMBI") for k in (0, 3)]],
            7: [*PD, *F("general", 0, 1, todo=True), *_cast(("TOTO", (-0.2, -0.9)), ("PIPO", (1.7, -0.6)), ("ZUMBI", (0.8, 0.9))), A("PIPO", "brazos_arriba", 0), A("TOTO", "saltitos", 0), A("ZUMBI", "girar", 1), CARA("TOTO", "risa", 1), CARA("PIPO", "risa", 1), SFX("boing", 1)]},
        texto=[(0, "¡CAMINA!", "verde"), (1, "¡SALTA!", "oro"), (2, "¡GIRA!", "celeste"), (3, "¡QUIETO!", "rojo"), (4, "¡MUEVE!", "rosa"), (5, "¡RUEDA!", "verde"), (6, "¡SALTA!", "oro"), (7, "¡QUIETO!", "rojo")]),

    104: dict(id="adivina_fuego", y=0.065, titulo="¿Qué forma tiene? 🎆 Adivina el fuego artificial", s=[
        ("night", ["🎆"], "TOTO PIPO", [
            L("PIPO", "¡Sube! ¿Qué forma tiene?"),
            L("TOTO", "¡Una pizza!"),
            L("PIPO", "¡Nooo! ¡Es un corazón!")]),
        ("night", ["⭐"], "TOTO PIPO ZUMBI", [
            L("ZUMBI", "¡Zzzí! ¡Ahí va otro!"),
            L("TOTO", "¡Una pizza!"),
            L("PIPO", "¡Nooo! ¡Es una estrella!")]),
        ("night", ["🍕"], "TOTO PIPO ZUMBI", [
            L("PIPO", "¡El último! ¿Qué es?"),
            L("TOTO", "Mmm… ¿una flor?"),
            L("ZUMBI", "¡Nooo! ¡Es una PIZZA!"),
            L("TOTO", "¡Yo quería pizza!")])],
        st={0: [*PY, *F("general", 0, 1, 2, todo=True), *_cast(("TOTO", (-0.2, -0.7)), ("PIPO", (1.7, -0.4))), FG("corazon", "rosa", 0, x=0.7, z=7.6, r=4.0, sube=0.9), FG("corazon", "rosa", 1, x=0.7, z=7.6, r=4.0, sube=0.05, at="fin"), A("PIPO", "senalar", 0, hacia="cielo"), A("TOTO", "saltitos", 1), CARA("PIPO", "risa", 2)],
            1: [*PY, *F("general", 0, 1, 2, todo=True), *_cast(("TOTO", (-0.2, -0.7)), ("PIPO", (1.7, -0.4)), ("ZUMBI", (0.8, 1.0))), FG("estrella", "dorado", 0, x=0.7, z=7.6, r=4.0, sube=0.9), FG("estrella", "dorado", 1, x=0.7, z=7.6, r=4.0, sube=0.05, at="fin"), A("ZUMBI", "senalar", 0, hacia="cielo"), A("TOTO", "saltitos", 1), CARA("PIPO", "risa", 2), A("PIPO", "carcajada", 2)],
            2: [*PY, *F("general", 0, 1, 2, 3, todo=True), *_cast(("TOTO", (-0.2, -0.7)), ("PIPO", (1.7, -0.4)), ("ZUMBI", (0.8, 1.0))), FG("pizza", "naranja", 0, x=0.7, z=7.6, r=4.0, sube=0.9), FG("pizza", "naranja", 1, x=0.7, z=7.6, r=4.0, sube=0.05, at="fin"), FG("pizza", "naranja", 2, x=0.7, z=7.6, r=4.0, sube=0.05, at="fin"), A("PIPO", "senalar", 0, hacia="cielo"), A("ZUMBI", "girar", 2), CARA("TOTO", "sorpresa", 3), A("TOTO", "saltar_alto", 3), SFX("barriga", 3)]},
        texto=[(0, "¿QUÉ ES?", "oro"), (1, "¿PIZZA?", "rojo"), (2, "¡CORAZÓN!", "verde"), (3, "¿QUÉ ES?", "oro"), (4, "¿PIZZA?", "rojo"), (5, "¡ESTRELLA!", "verde"), (6, "¿QUÉ ES?", "oro"), (8, "¡PIZZA!", "verde")]),

    105: dict(id="toto_no_se_bana", titulo="¡Toto NO se quiere bañar! 🛁", s=[
        ("room", ["🛁"], "TOTO PIPO", [
            L("TOTO", "¡NO, NO y NO! ¡No me baño!"),
            L("PIPO", "¡Toto! ¡Hueles a queso!")]),
        ("room", ["🙈"], "PIPO TOTO ZUMBI", [
            L("PIPO", "¿Dónde está Toto?"),
            L("ZUMBI", "¡Zzzí! ¡Las huellas! ¡Míralas!"),
            L("TOTO", "¡Aquí no hay nadie!")]),
        ("room", ["🫧"], "PIPO TOTO", [
            L("PIPO", "¡Entonces las burbujas son mías!"),
            L("TOTO", "¿Burbujas? ¿Dijiste burbujas?")]),
        ("room", ["🛁"], "TOTO PIPO", [
            L("TOTO", "¡Yujuuu! ¡Al agua!"),
            L("PIPO", "¡Listo, Toto! ¡Ya puedes salir!"),
            L("TOTO", "¡NO, NO y NO! ¡No salgo!")])],
        st={0: [*BA, *F("general", 0, 1, todo=True), *_cast(("TOTO", (-0.2, 0.0)), ("PIPO", (1.7, 0.3))), dict(sp="sucio", em="•", mode="variant", who="TOTO", name="sucio", frm=0, hasta=1), CARA("TOTO", "enojo", 0), A("TOTO", "saltitos", 0), SFX("barro", 0), CARA("PIPO", "sorpresa", 1)],
            1: [*BA, *F("general", 0, 1, 2, todo=True), *_cast(("PIPO", (1.6, 0.0)), ("ZUMBI", (0.7, 1.4)), ("TOTO", (-0.3, 0.9))), dict(sp="sucio", em="•", mode="variant", who="TOTO", name="sucio", frm=0, hasta=2), G("footprints", (0.4, -0.5), 0.35, 0), A("TOTO", "esconderse", 0, hasta=1), A("PIPO", "girar", 0), A("ZUMBI", "senalar", 1, hacia="izquierda"), A("TOTO", "temblar", 2), SFX("pedito", 2, at="fin")],
            2: [*BA, *F("general", 0, 1, todo=True), *_cast(("PIPO", (1.7, 0.3)), ("TOTO", (-0.2, 0.0))), dict(sp="sucio", em="•", mode="variant", who="TOTO", name="sucio", frm=0, hasta=1), ON("bubble", "PIPO", 0, at=(0.5, 0.8), w=0.5), A("PIPO", "saltitos", 0), CARA("TOTO", "sorpresa", 1), A("TOTO", "saltar_alto", 1)],
            3: [*BA, *F("banera", 0, 2, todo=True), *F("general", 1, todo=True), *_cast(("TOTO", "dentro_banera"), ("PIPO", (1.2, 0.2))), SFX("plop", 0), CARA("TOTO", "risa", 0), A("TOTO", "saltitos", 0), A("PIPO", "mirar_camara", 1), CARA("TOTO", "enojo", 2), SFX("boing", 2)]},
        texto=[(0, "¡NO!", "rojo"), (2, "¿DÓNDE ESTÁ?", "oro"), (3, "¡HUELLAS!", "verde"), (5, "¡BURBUJAS!", "celeste"), (7, "¡PLAF!", "celeste"), (9, "¡NO!", "rojo")]),

    106: dict(id="zapato_gigante", titulo="¡El zapato de Toto es GIGANTE! 👞 Reyes Magos", s=[
        ("night", ["👞"], "TOTO PIPO", [
            L("PIPO", "¡Toto! ¿Y ese zapato?"),
            L("TOTO", "¡Para que entren MÁS regalos!")]),
        ("night", ["👞"], "TOTO ZUMBI PIPO", [
            L("ZUMBI", "¡Zzzí! ¿Es de un gigante?"),
            L("TOTO", "¡Uy! ¡No pasa por la puerta!"),
            L("PIPO", "¡Empuja, Toto! ¡Empuja!")]),
        ("night", ["⭐"], "ABU TOTO", [
            L("ABU", "Los Reyes miran tu corazón, Toto."),
            L("TOTO", "¿Y mi zapatito chiquito alcanza?"),
            L("ABU", "¡Alcanza y sobra!")]),
        ("night", ["🐪"], "TOTO PIPO", [
            L("PIPO", "¡Shhh! ¿Oíste eso?"),
            L("TOTO", "¡Pasos! ¡Son…!")])],
        st={0: [*CU, *F("general", 0, 1, todo=True), *_cast(("TOTO", (-0.15, -0.7)), ("PIPO", (1.65, -0.6))), G("zapato34", (0.75, 1.5), 2.25, 0), SFX("crash", 0), CARA("PIPO", "sorpresa", 0), A("TOTO", "brazos_arriba", 1), CARA("TOTO", "risa", 1)],
            1: [*CU, *F("general", 0, 1, 2, todo=True), *_cast(("TOTO", (-0.15, -0.7)), ("ZUMBI", (0.6, 0.9)), ("PIPO", (1.65, -0.6))), WALK("ZUMBI", (0.7, 0.9), 0, alto=1.3, libre=True), G("zapato34", (0.75, 1.5), 2.25, 0), A("ZUMBI", "girar", 0), A("TOTO", "empujar", 1, hasta=2, hacia="derecha"), SFX("grunido", 1), A("TOTO", "caer", 2, at="fin")],
            2: [*CU, *F("general", 0, 1, 2, todo=True), *_cast(("ABU", (1.5, -0.3)), ("TOTO", (-0.5, -0.6))), CARA("TOTO", "verguenza", 0), G("zapatito34", (0.5, -1.9), 0.45, 1), SFX("brillito", 1), A("TOTO", "saltitos", 2), CARA("TOTO", "risa", 2)],
            3: [*CU, *F("general", 0, 1, todo=True), *_cast(("TOTO", (-0.2, -0.6)), ("PIPO", (1.7, -0.4))), G("zapatito34", (0.75, -1.9), 0.45, 0), SFX("pasos", 0), CARA("PIPO", "sorpresa", 0), A("TOTO", "saltitos", 1), CARA("TOTO", "sorpresa", 1), SFX("suspenso", 1)]},
        texto=[(0, "¡PLOM!", "rojo"), (1, "¡MÁS REGALOS!", "oro"), (3, "¡NO PASA!", "rojo"), (6, "CHIQUITO", "celeste"), (8, "¡SHHH!", "celeste")]),

    107: dict(id="donde_esta_lula", titulo="¿Dónde está LULA? ☁ Encuéntrala", s=[
        ("meadow", ["☁"], "PIPO TOTO", [
            L("PIPO", "¡Lula! ¿Dónde estás?"),
            L("TOTO", "¡Esta nube es Lula!")]),
        ("meadow", ["🐑"], "PIPO TOTO G:Oveja", [
            L("G:Oveja", "¡Beee!"),
            L("PIPO", "¡Nooo! ¡Es una oveja!"),
            L("TOTO", "¡Uy, uy, uy! ¡Perdón, oveja!")]),
        ("meadow", ["☁"], "PIPO TOTO LULA:shy", [
            L("PIPO", "¡Mira! ¡Una nube rosada!"),
            L("LULA", "¡Ji, ji, ji! ¡Me encontraron!"),
            L("TOTO", "¡Ahora me escondo yo!")]),
        ("meadow", ["🌳"], "TOTO PIPO", [
            L("TOTO", "¡Nadie me ve!"),
            L("PIPO", "¡Toto! ¡Se te ve TODO!")])],
        st={0: [*JA, *F("general", 0, 1, todo=True), *_cast(("PIPO", (1.65, -0.7)), ("TOTO", (-0.2, -0.9))), G("nube34", (0.8, 0.9), 0.95, 0), G("nube34", (-0.9, 2.8), 1.2, 0), G("nube34", (2.6, 2.8), 1.2, 0), A("PIPO", "girar", 0), A("TOTO", "senalar", 1, hacia="izquierda")],
            1: [*JA, *F("general", 0, 1, 2, todo=True), *_cast(("G:Oveja", (0.75, 0.6)), ("PIPO", (1.65, -0.7)), ("TOTO", (-0.2, -0.9))), A("G:Oveja", "saltitos", 0), CARA("TOTO", "sorpresa", 0), A("PIPO", "carcajada", 1), CARA("PIPO", "risa", 1), CARA("TOTO", "verguenza", 2), SFX("boing", 0)],
            2: [*JA, *F("general", 0, 1, 2, todo=True), *_cast(("LULA", (0.7, 1.0)), ("PIPO", (1.65, -0.7)), ("TOTO", (-0.2, -0.9))), WALK("LULA", (0.72, 1.0), 0, alto=0.5, libre=True), G("nube34", (-0.9, 2.8), 1.2, 0), G("nube34", (2.6, 2.8), 1.2, 0), A("PIPO", "senalar", 0, hacia="LULA"), A("LULA", "girar", 1), CARA("LULA", "risa", 1), A("TOTO", "saltitos", 2), SFX("brillito", 1)],
            3: [*JA, *F("general", 0, 1, todo=True), *_cast(("TOTO", (-0.3, 0.0)), ("PIPO", (1.75, -0.6))), G("nube34", (-0.3, -1.0), 0.45, 0), A("TOTO", "agacharse", 0), CARA("PIPO", "risa", 1), A("PIPO", "carcajada", 1), SFX("pedito", 0, at="fin")]},
        texto=[(0, "¿DÓNDE ESTÁ LULA?", "oro"), (1, "¿ESTA?", "celeste"), (2, "¡BEEE!", "rojo"), (5, "¡ROSADA!", "rosa"), (6, "¡AQUÍ!", "verde"), (8, "¿Y TOTO?", "oro")]),

    111: dict(id="paraguas", titulo="¡El paraguas de Toto llueve POR DENTRO! ☔", cancion=dict(id="paraguas", desde=0.0, corte=(1.66, 6.15), fin=22.75, mapa=[
        [(0, 0, 3), None, None], [(2, 0, 2), (2, 2, 5)], [(3, 0, 2), (3, 2, 5)], [(4, 0, 2), (4, 2, 4)], [(5, 0, 5)], [(6, 0, 5)], [(7, 0, 4)]]), s=[
        ("meadow", ["☔"], "TOTO PIPO", [L("ALL", "¡Plic, plic, plic!"), L("TOTO", "¡Uy! ¡Llueve aquí adentro!"), L("PIPO", "¡Cambia el paraguas, Toto!")]),
        ("meadow", ["🍃"], "TOTO PIPO", [L("ALL", "¡Una hoja!"), L("ALL", "¡Se dobla, crac!")]),
        ("meadow", ["👒"], "TOTO PIPO", [L("ALL", "¡Un sombrero!"), L("ALL", "¡Se vuela, fiu!")]),
        ("meadow", ["☁"], "TOTO LULA:happy PIPO", [L("ALL", "¡Una nube!"), L("ALL", "¡Llueve más!")]),
        ("meadow", ["🌞"], "TOTO PIPO", [L("ALL", "¡Sale el sol, sol, sol!")]),
        ("meadow", ["🌞"], "TOTO PIPO", [L("ALL", "¡Todo seco, sí, sí, sí!")]),
        ("meadow", ["☔"], "TOTO PIPO", [L("ALL", "¡Oh, no! ¿Otra vez?")])],
        st={0: [*JA, *Z("general", "TOTO", 0, 1, 2, z=1.1), *_cast(("TOTO", (-0.5, -0.4)), ("PIPO", (1.8, 0.2))), PARA(0), GOTAS(0), CARA("TOTO", "sorpresa", 0), A("TOTO", "temblar", 1), CARA("PIPO", "sorpresa", 0), A("PIPO", "senalar", 2, hacia="TOTO")],
            1: [*JA, *F("general", 0, 1), *_cast(("TOTO", (-0.5, -0.4)), ("PIPO", (1.8, 0.2))), ON("hoja34", "TOTO", 0, 0, at=(0.0, -0.06), w=1.3, mano=False), ON("hoja34_d", "TOTO", 1, 1, at=(0.0, 0.02), w=1.15, mano=False), GOTAS(1, n=16), SFX("crac", 1, at="fin"), CARA("TOTO", "risa", 0, 0), CARA("TOTO", "triste", 1), CARA("PIPO", "sorpresa", 1)],
            2: [*JA, *F("general", 0, 1), *_cast(("TOTO", (-0.5, -0.4)), ("PIPO", (1.8, 0.2))), ON("sombrero34", "TOTO", 0, 0, at=(0.0, 0.02), w=0.95, mano=False), _vuela("sombrero34", 1, [dict(obj=(-0.5, -0.4, 1.75)), dict(obj=(0.8, 0.2, 3.0)), dict(obj=(4.5, 0.8, 4.2))], 1, 0.12), A("TOTO", "saltar_alto", 1), CARA("TOTO", "sorpresa", 1), SFX("silbido", 1)],
            3: [*JA, *F("general", 0, 1, todo=True), *_cast(("TOTO", (-0.5, -0.4)), ("LULA", (0.5, 1.2)), ("PIPO", (1.8, 0.2))), WALK("LULA", (-0.45, -0.1), 0, alto=1.15, libre=True), GOTAS(1, n=60, sube=0.5), CARA("TOTO", "risa", 0, 0), CARA("TOTO", "sorpresa", 1), CARA("LULA", "verguenza", 1), A("TOTO", "temblar", 1), A("PIPO", "carcajada", 1), CARA("PIPO", "risa", 1)],
            4: [*JA, *F("general", 0), *_cast(("TOTO", (-0.5, -0.4)), ("PIPO", (1.3, 0.0))), _vuela("sol34", 0, [dict(obj=(0.6, 3.0, 3.5)), dict(obj=(0.4, 3.0, 4.3))], 1, 0.2), A("TOTO", "saltar_alto", 0), A("PIPO", "brazos_arriba", 0), SFX("brillito", 0)],
            5: [*JA, *F("general", 0), *_cast(("TOTO", (-0.3, -0.5)), ("PIPO", (1.2, -0.2))), *[A(w, "girar", 0) for w in ("TOTO",)], A("PIPO", "aplaudir", 0), CARA("TOTO", "risa", 0), CARA("PIPO", "risa", 0)],
            6: [*JA, *Z("general", "TOTO", 0, z=1.1), *_cast(("TOTO", (-0.5, -0.4)), ("PIPO", (1.8, 0.2))), PARA(0), GOTAS(0), CARA("TOTO", "sorpresa", 0), CARA("PIPO", "risa", 0), A("TOTO", "saltitos", 0)]},
        texto=[(0, "¡PLIC, PLIC!", "celeste"), (2, "¿OTRO PARAGUAS?", "oro"), (3, "¿UNA HOJA?", "verde"), (4, "¡CRAC!", "rojo"), (5, "¿UN SOMBRERO?", "oro"), (6, "¡FIUUU!", "rojo"), (7, "¿UNA NUBE?", "celeste"), (8, "¡LLUEVE MÁS!", "rojo"), (9, "¡SOL!", "oro"), (10, "¡TODO SECO!", "verde"), (11, "¿OTRA VEZ?", "rojo")]),
}

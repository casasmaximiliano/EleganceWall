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
GOTAS = lambda f, h=None, n=30, sube=0.3, **k: dict(sp="lluvia", em="•", mode="rain", who="TOTO", n=n, frm=f, sube=sube, **k, **({} if h is None else dict(hasta=h)))  # noqa: E731
PD, PN, PY, BA, CA, CU, JA = (TH(x) for x in ("plaza", "noche_plaza", "noche_playa", "bath", "casaabu", "cuarto_noche", "meadow"))
PL, BO = TH("playa"), TH("bosque")
HEL = lambda w, f, h=None: ON("helado34", w, f, h, at=(0.0, -0.18), w=0.36, mano=False)  # noqa: E731
CEP = lambda f, h=None: ON("toothbrush", "TOTO", f, h, at=(0.12, 0.74), w=0.45, mano=False, detras=False, espejo=True, rot=4)  # noqa: E731
DIEN = lambda *f: [*BA, *F("general", *f, todo=True), *_cast(("TOTO", (-0.4, -0.1)), ("ABU", (1.6, 0.0)))]  # noqa: E731
RONCA = lambda *d: [*CU, *F("general", 0, 1, todo=True), *_cast(("TOTO", (-0.2, -0.7)), ("PIPO", (1.7, -0.5)), ("ZUMBI", (0.8, 0.9))), WALK("ZUMBI", (0.8, 0.9), 0, alto=1.0, libre=True, ya=True), *([A("ZUMBI", "dormir", d[0], hasta=d[1])] if d else [])]  # noqa: E731

# plano corto (corte seco) de la cara de uno durante una parte (a..b) de la frase; PP: de un objeto, punto=(x, y, alto)
_CARA = dict(PIPO=0.72, TOTO=0.56, ABU=0.78, ZUMBI=0.5, LULA=0.45)
PC = lambda w, f, a=0.0, b=1.0, z=1.75, v="general": CAM(v, f, sigue=w, corte=True, zoom=z, desde=a, fin=b, cara=_CARA.get(w, 0.65))  # noqa: E731
PP = lambda x, f, a=0.0, b=1.0, z=1.9, v="general": CAM(v, f, punto=x, corte=True, zoom=z, desde=a, fin=b)  # noqa: E731
BL = lambda q, *ws, f=0, bpm=120, d=0, **k: [A(w, q, f, bpm=bpm, desfase=d * i, **k) for i, w in enumerate(ws)]  # noqa: E731  pasos de baile
MANCHA = lambda w, f, h=None: ON("mancha34", w, f, h, at=(-0.14, 0.63) if w == "TOTO" else (-0.06, 0.45), w=0.42 if w == "TOTO" else 0.36, mano=False, fijo=True)  # noqa: E731
OREJAS = lambda f, h: [ON("brazo34", "PIPO", f, h, at=(-0.5, 0.42), w=0.3, mano=False), ON("brazo34", "PIPO", f, h, at=(0.5, 0.42), w=0.3, mano=False, espejo=True)]  # noqa: E731  manos en las orejas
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
        ("night", ["💥"], "LULA:calm ABU", [
            L("LULA", "¡AY! ¡Qué ruido tan fuerte!"),
            L("ABU", "Ven, mi cielo. Tengo un truco.")]),
        ("night", ["🙉"], "ABU LULA:calm PIPO", [
            L("ABU", "Uno: nos tapamos las orejas."),
            L("ABU", "Dos: un abrazo bien fuerte."),
            L("ABU", "Tres: gritamos PUM nosotros.")]),
        ("night", ["🎇"], "LULA:happy ABU PIPO", [
            L("ALL", "¡Uno, dos, tres… PUM!"),
            L("LULA", "¡Lo hice yo! ¡Yo hice PUM!")]),
        ("night", ["🎇"], "TOTO PIPO", [
            L("TOTO", "¡Ahora yo! ¡PUUUM!")])],
        st={0: [PC("LULA", 0, 0.45, z=2.2), PC("ABU", 1, 0.45), *PN, *F("general", 0, 1, todo=True), *_cast(("LULA", (0.0, 0.4)), ("ABU", (1.35, -0.7))), FG("peonia", "rojo", 0, x=0.5, z=10, r=5.0, sube=0.15), SFX("pum", 0), CARA("LULA", "miedo", 0, 1), A("LULA", "temblar", 0, hasta=1), A("LULA", "saltar_alto", 0), A("ABU", "mirar_camara", 1)],
            1: [PC("PIPO", 0, 0.35, z=2.3), PP((1.35, -0.6, 1.25), 1, 0.25, 0.75, z=1.3), *OREJAS(0, 0), PC("LULA", 2, 0.5), *PN, *F("general", 0, 1, 2, todo=True), *_cast(("PIPO", (-0.2, -0.9)), ("ABU", (1.95, -0.5)), ("LULA", (0.45, 0.9))), WALK("LULA", (1.2, 0.9), 0, alto=0.75, libre=True, ya=True), A("PIPO", "taparse", 0, hasta=0), CARA("LULA", "miedo", 0, 0), A("PIPO", "abrazar", 1, hacia="ABU"), CARA("LULA", "risa", 1, 2), A("PIPO", "brazos_arriba", 2)],
            2: [PC("LULA", 1, 0.0, 0.6), *PN, *F("general", 0, 1, todo=True), *_cast(("PIPO", (-0.2, -0.9)), ("ABU", (1.95, -0.5)), ("LULA", (0.4, 0.9))), WALK("LULA", (0.6, 0.88), 0, alto=0.55, libre=True, ya=True), FG("peonia", "dorado", 0, x=0.5, z=10, r=6.0, sube=0.8, at="fin"), *[A(w, "saltar_alto", 0, at="fin") for w in ("LULA", "PIPO")], SFX("pum", 0, at="fin"), CARA("PIPO", "risa", 0, 1), CARA("LULA", "risa", 1), A("LULA", "saltitos", 1)],
            3: [PC("TOTO", 0, 0.0, 0.5), CARA("TOTO", "grito", 0), *PN, *F("general", 0, todo=True), *_cast(("TOTO", (-0.2, -0.9)), ("PIPO", (1.7, -0.5))), FG("peonia", "dorado", 0, x=0.3, z=10, r=6.0, sube=1.05), FG("peonia", "rojo", 0, x=1.6, z=9, r=5.0, sube=1.5), FG("estrella", "dorado", 0, x=0.6, z=8, r=4.0, sube=1.9), SFX("pum", 0, at="fin"), A("TOTO", "caer", 0, delay=1.0), CARA("PIPO", "risa", 0), A("PIPO", "aplaudir", 0)]},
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
        st={0: [*PD, *F("general", 0, todo=True), *_cast(("PIPO", (1.5, 1.5)), ("TOTO", (0.1, 1.5))), WALK("PIPO", (1.7, -0.6), 0), WALK("TOTO", (-0.2, -0.9), 0)],
            1: [*PD, *F("general", 0, todo=True), *_cast(("TOTO", (-0.2, -0.9)), ("PIPO", (1.7, -0.6)), ("ZUMBI", (0.8, 0.9))), *[A(w, "saltar_alto", 0, palabra=k) for w in ("TOTO", "PIPO", "ZUMBI") for k in (0, 2)]],
            2: [PC("PIPO", 0, 0.5, z=1.5), *PD, *F("general", 0, todo=True), *_cast(("PIPO", (-0.1, -0.9)), ("TOTO", (1.7, -0.6))), *[A(w, "girar", 0, palabra=k) for w in ("PIPO", "TOTO") for k in (0, 3)]],
            3: [*PD, *F("general", 0, todo=True), *_cast(("TOTO", (-0.2, -0.9)), ("PIPO", (1.7, -0.6)), ("ZUMBI", (0.8, 0.9))), *BL("bajito", "PIPO", "TOTO"), CARA("TOTO", "sorpresa", 0)],
            4: [*PD, *F("general", 0, todo=True), *_cast(("PIPO", (-0.2, -1.0)), ("TOTO", (1.7, -0.5))), *BL("meneo", "PIPO", "TOTO"), CARA("PIPO", "risa", 0), CARA("TOTO", "risa", 0)],
            5: [PC("PIPO", 0, 0.0, 0.35, z=1.6), *PD, *F("general", 0, todo=True), *_cast(("TOTO", (-1.6, -1.2)), ("PIPO", (1.7, -0.1))), A("TOTO", "rodar", 0), WALK("TOTO", (0.3, -1.2), 0), CARA("PIPO", "risa", 0), A("PIPO", "aplaudir", 0)],
            6: [*PD, *F("general", 0, todo=True), *_cast(("PIPO", (-0.2, -0.9)), ("TOTO", (1.7, -0.7)), ("ZUMBI", (0.75, 0.9))), *BL("ola", "PIPO", "ZUMBI", "TOTO", d=0.5)],
            7: [PC("ZUMBI", 1, 0.0, 0.55, z=2.4), *PD, *F("general", 0, 1, todo=True), *_cast(("TOTO", (-0.2, -0.9)), ("PIPO", (1.7, -0.6)), ("ZUMBI", (0.8, 0.9))), *BL("meneo", "PIPO"), *BL("bajito", "TOTO"), A("ZUMBI", "girar", 1), CARA("TOTO", "risa", 1), CARA("PIPO", "risa", 1), SFX("boing", 1)]},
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
        st={0: [PC("TOTO", 1, 0.0, 0.75), *PY, *F("general", 0, 1, 2, todo=True), *_cast(("TOTO", (-0.2, -0.7)), ("PIPO", (1.7, -0.4))), FG("corazon", "rosa", 0, x=0.7, z=7.6, r=4.0, sube=0.9), FG("corazon", "rosa", 1, x=0.7, z=7.6, r=4.0, sube=0.05, at="fin"), A("PIPO", "senalar", 0, hacia="cielo"), A("TOTO", "saltitos", 1), CARA("PIPO", "risa", 2)],
            1: [PC("ZUMBI", 0, 0.0, 0.45), PC("TOTO", 1, 0.0, 0.75), CARA("TOTO", "grito", 1), A("TOTO", "mirar_camara", 1), *PY, *F("general", 0, 1, 2, todo=True), *_cast(("TOTO", (-0.2, -0.7)), ("PIPO", (1.7, -0.4)), ("ZUMBI", (0.8, 1.0))), WALK("ZUMBI", (0.8, 1.0), 0, alto=0.35, libre=True, ya=True), FG("estrella", "dorado", 0, x=0.7, z=7.6, r=4.0, sube=0.9), FG("estrella", "dorado", 1, x=0.7, z=7.6, r=4.0, sube=0.05, at="fin"), A("ZUMBI", "senalar", 0, hacia="cielo"), A("TOTO", "saltitos", 1), CARA("PIPO", "risa", 2), A("PIPO", "carcajada", 2)],
            2: [PC("TOTO", 1, 0.0, 0.8), PC("TOTO", 3), *PY, *F("general", 0, 1, 2, 3, todo=True), *_cast(("TOTO", (-0.2, -0.7)), ("PIPO", (1.7, -0.4)), ("ZUMBI", (0.8, 1.0))), WALK("ZUMBI", (0.8, 1.0), 0, alto=0.35, libre=True, ya=True), FG("pizza", "naranja", 0, x=0.7, z=7.6, r=4.0, sube=0.9), FG("pizza", "naranja", 1, x=0.7, z=7.6, r=4.0, sube=0.05, at="fin"), FG("pizza", "naranja", 2, x=0.7, z=7.6, r=4.0, sube=0.05, at="fin"), A("PIPO", "senalar", 0, hacia="cielo"), A("ZUMBI", "girar", 2), CARA("TOTO", "sorpresa", 3), A("TOTO", "saltar_alto", 3), SFX("barriga", 3)]},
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
        st={0: [PC("TOTO", 0, 0.4), PC("PIPO", 1, 0.4), *BA, *F("general", 0, 1, todo=True), *_cast(("TOTO", (-0.2, 0.0)), ("PIPO", (1.7, 0.3))), dict(sp="sucio", em="•", mode="variant", who="TOTO", name="sucioenojo", frm=0, hasta=0), dict(sp="sucio", em="•", mode="variant", who="TOTO", name="sucio", frm=1, hasta=1), CARA("TOTO", "enojo", 0), A("TOTO", "saltitos", 0), SFX("barro", 0), CARA("PIPO", "sorpresa", 1)],
            1: [PP((0.75, -1.3, 0.05), 1, 0.45, z=2.7), PC("TOTO", 2, 0.4), *BA, *F("general", 0, 1, 2, todo=True), *_cast(("PIPO", (1.6, 0.0)), ("ZUMBI", (0.7, 1.4)), ("TOTO", (-0.3, 0.9))), dict(sp="sucio", em="•", mode="variant", who="TOTO", name="sucio", frm=0, hasta=2), G("footprints", (0.75, -1.3), 0.6, 0), WALK("ZUMBI", (0.65, 1.4), 0, alto=0.55, libre=True, ya=True), A("TOTO", "esconderse", 0, hasta=1), A("PIPO", "girar", 0), A("ZUMBI", "senalar", 1, hacia="izquierda"), A("TOTO", "temblar", 2), SFX("pedito", 2, at="fin")],
            2: [PC("TOTO", 1, 0.0, 0.6), *BA, *F("general", 0, 1, todo=True), *_cast(("PIPO", (1.7, 0.3)), ("TOTO", (-0.2, 0.0))), dict(sp="sucio", em="•", mode="variant", who="TOTO", name="sucio", frm=0, hasta=0), dict(sp="sucio", em="•", mode="variant", who="TOTO", name="suciosorpresa", frm=1, hasta=1), ON("bubble", "PIPO", 0, at=(0.5, 0.8), w=0.5), A("PIPO", "saltitos", 0), CARA("TOTO", "sorpresa", 1), A("TOTO", "saltar_alto", 1)],
            3: [PC("TOTO", 2, 0.4, v="banera"), *BA, *F("banera", 0, 2, todo=True), *F("general", 1, todo=True), *_cast(("TOTO", "dentro_banera"), ("PIPO", (1.2, 0.2))), SFX("plop", 0), CARA("TOTO", "risa", 0), A("TOTO", "saltitos", 0), A("PIPO", "mirar_camara", 1), CARA("TOTO", "enojo", 2), SFX("boing", 2)]},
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
        st={0: [PC("PIPO", 0, 0.5), *CU, *F("general", 0, 1, todo=True), *_cast(("TOTO", (-0.15, -0.7)), ("PIPO", (1.65, -0.6))), G("zapato34", (0.75, 1.5), 2.25, 0), SFX("crash", 0), CARA("PIPO", "sorpresa", 0), A("TOTO", "brazos_arriba", 1), CARA("TOTO", "risa", 1)],
            1: [PC("ZUMBI", 0, 0.5), PC("TOTO", 1, 0.0, 0.5), *CU, *F("general", 0, 1, 2, todo=True), *_cast(("TOTO", (-0.15, -0.7)), ("ZUMBI", (0.6, 0.9)), ("PIPO", (1.65, -0.6))), WALK("ZUMBI", (0.7, 0.9), 0, alto=1.3, libre=True, ya=True), G("zapato34", (0.75, 1.5), 2.25, 0), A("ZUMBI", "saltitos", 0), A("TOTO", "empujar", 1, hasta=2, hacia="derecha"), SFX("grunido", 1), A("TOTO", "caer", 2, at="fin")],
            2: [PC("ABU", 0, 0.4), PP((0.15, -1.2, 0.55), 1, 0.4, z=1.35), *CU, *F("general", 0, 1, 2, todo=True), *_cast(("ABU", (1.5, -0.3)), ("TOTO", (-0.5, -0.6))), CARA("TOTO", "verguenza", 0), G("zapatito34", (0.5, -1.9), 0.45, 1), SFX("brillito", 1), A("TOTO", "saltitos", 2), CARA("TOTO", "risa", 2)],
            3: [PC("PIPO", 0, 0.4), PC("TOTO", 1, 0.3), *CU, *F("general", 0, 1, todo=True), *_cast(("TOTO", (-0.2, -0.6)), ("PIPO", (1.7, -0.4))), G("zapatito34", (0.75, -1.9), 0.45, 0), SFX("pasos", 0), CARA("PIPO", "sorpresa", 0), A("TOTO", "saltitos", 1), CARA("TOTO", "sorpresa", 1), SFX("suspenso", 1)]},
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
        st={0: [PC("PIPO", 0, 0.0, 0.5), *JA, *F("general", 0, 1, todo=True), *_cast(("PIPO", (1.65, -0.7)), ("TOTO", (-0.2, -0.9))), G("nube34", (0.8, 0.9), 0.95, 0), G("nube34", (-0.9, 2.8), 1.2, 0), G("nube34", (2.6, 2.8), 1.2, 0), A("PIPO", "girar", 0, delay=0.9), A("TOTO", "senalar", 1, hacia="izquierda")],
            1: [PP((1.55, 2.0, 0.75), 0, z=2.2), PP((2.1, -0.6, 0.72), 1, z=1.75), PC("TOTO", 2), *JA, *F("general", 0, 1, 2, todo=True), *_cast(("G:Oveja", (0.8, 2.0)), ("PIPO", (1.7, -0.6)), ("TOTO", (-0.2, -0.9))), A("G:Oveja", "saltitos", 0), CARA("TOTO", "sorpresa", 0), A("PIPO", "carcajada", 1), CARA("PIPO", "risa", 1), CARA("TOTO", "verguenza", 2), SFX("boing", 0)],
            2: [PC("LULA", 1, 0.0, 0.7, z=2.3), CARA("LULA", "verguenza", 1), *JA, *F("general", 0, 1, 2, todo=True), *_cast(("LULA", (0.7, 1.0)), ("PIPO", (1.65, -0.7)), ("TOTO", (-0.2, -0.9))), WALK("LULA", (0.72, 1.0), 0, alto=0.5, libre=True, ya=True), G("nube34", (-0.9, 2.8), 1.2, 0), G("nube34", (2.6, 2.8), 1.2, 0), A("PIPO", "senalar", 0, hacia="LULA"), A("TOTO", "saltitos", 2), SFX("brillito", 1)],
            3: [PC("PIPO", 1, 0.0, 0.4), *JA, *F("general", 0, 1, todo=True), *_cast(("TOTO", (-0.3, 0.0)), ("PIPO", (1.75, -0.6))), G("nube34", (-0.3, -1.0), 0.45, 0), A("TOTO", "agacharse", 0), CARA("PIPO", "risa", 1), A("PIPO", "carcajada", 1), SFX("pedito", 0, at="fin")]},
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
            3: [*JA, *F("general", 0, 1, todo=True), *_cast(("TOTO", (-0.5, -0.4)), ("LULA", (0.5, 1.2)), ("PIPO", (1.8, 0.2))), WALK("LULA", (-0.45, -0.1), 0, alto=1.15, libre=True, ya=True), GOTAS(1, n=60, sube=0.5), CARA("TOTO", "risa", 0, 0), CARA("TOTO", "sorpresa", 1), CARA("LULA", "verguenza", 1), A("TOTO", "temblar", 1), A("PIPO", "carcajada", 1), CARA("PIPO", "risa", 1)],
            4: [*JA, *F("general", 0), *_cast(("TOTO", (-0.5, -0.4)), ("PIPO", (1.3, 0.0))), _vuela("sol34", 0, [dict(obj=(0.6, 3.0, 3.5)), dict(obj=(0.4, 3.0, 4.3))], 1, 0.2), A("TOTO", "saltar_alto", 0), A("PIPO", "brazos_arriba", 0), SFX("brillito", 0)],
            5: [*JA, *F("general", 0), *_cast(("TOTO", (-0.3, -0.5)), ("PIPO", (1.2, -0.2))), *[A(w, "girar", 0) for w in ("TOTO",)], A("PIPO", "aplaudir", 0), CARA("TOTO", "risa", 0), CARA("PIPO", "risa", 0)],
            6: [*JA, *Z("general", "TOTO", 0, z=1.1), *_cast(("TOTO", (-0.5, -0.4)), ("PIPO", (1.8, 0.2))), PARA(0), GOTAS(0), CARA("TOTO", "sorpresa", 0), CARA("PIPO", "risa", 0), A("TOTO", "saltitos", 0)]},
        texto=[(0, "¡PLIC, PLIC!", "celeste"), (2, "¿OTRO PARAGUAS?", "oro"), (3, "¿UNA HOJA?", "verde"), (4, "¡CRAC!", "rojo"), (5, "¿UN SOMBRERO?", "oro"), (6, "¡FIUUU!", "rojo"), (7, "¿UNA NUBE?", "celeste"), (8, "¡LLUEVE MÁS!", "rojo"), (9, "¡SOL!", "oro"), (10, "¡TODO SECO!", "verde"), (11, "¿OTRA VEZ?", "rojo")]),

    112: dict(id="helado", titulo="¡El helado de Toto se DERRITE! 🍦 ¡Rápido!", cancion=dict(id="helado", desde=0.05, corte=(21.35, 21.35), aire=0.0, fin=21.4, mapa=[
        [(0, 0, 3), (0, 3, 7)], [(1, 0, 5)], [(2, 0, 2), (2, 2, 4)], [(3, 0, 2), (3, 2, 5)], [(4, 0, 4), (4, 4, 7)], [(5, 0, 3), (5, 3, 5)], [(6, 0, 2), (6, 2, 5)]]), s=[
        ("beach", ["🍦"], "TOTO PIPO", [L("ALL", "¡Plop, plop, plop!"), L("ALL", "¡Se derrite el helado!")]),
        ("beach", ["🍦"], "TOTO PIPO", [L("ALL", "¡Rápido, Toto, por este lado!")]),
        ("beach", ["🍦"], "TOTO PIPO", [L("ALL", "¡Sopla, sopla!"), L("ALL", "¡Gotea más!")]),
        ("beach", ["🍦"], "TOTO PIPO ZUMBI", [L("ALL", "¡Zumbi aletea!"), L("ALL", "¡Se va a volar!")]),
        ("beach", ["🍦"], "TOTO PIPO ZUMBI", [L("ALL", "¡Cae en el gorro!"), L("ALL", "¡Plaf, qué risa!")]),
        ("beach", ["🍦"], "TOTO PIPO", [L("ALL", "¡Ñam, ñam, ñam!"), L("ALL", "¡Cómelo deprisa!")]),
        ("beach", ["🍦"], "TOTO PIPO", [L("ALL", "¡Otro helado!"), L("ALL", "¡Uy, uy, uy!")])],
        st={0: [PP((-0.2, -0.7, 1.75), 0, 0.3, z=1.6), *PL, *F("general", 0, 1, todo=True), *_cast(("TOTO", (-0.2, -0.7)), ("PIPO", (1.7, -0.4))), HEL("TOTO", 0), GOTAS(0, col=(255, 150, 185), n=14, sube=0.2), SFX("plop", 0), CARA("TOTO", "sorpresa", 0, 1), CARA("PIPO", "sorpresa", 1), A("PIPO", "senalar", 1, hacia="TOTO")],
            1: [*PL, *F("general", 0, todo=True), *_cast(("TOTO", (1.4, -0.9)), ("PIPO", (1.9, 0.5))), WALK("TOTO", (-0.3, -0.9), 0), HEL("TOTO", 0), GOTAS(0, col=(255, 150, 185), n=14, sube=0.2), CARA("TOTO", "miedo", 0)],
            2: [PC("PIPO", 0, 0.4), PC("TOTO", 1, 0.3, z=1.35), *PL, *F("general", 0, 1, todo=True), *_cast(("TOTO", (-0.2, -0.7)), ("PIPO", (1.6, -0.4))), HEL("TOTO", 0), GOTAS(1, col=(255, 150, 185), n=40, sube=0.2), A("PIPO", "alcanzar", 0), SFX("silbido", 0), CARA("TOTO", "miedo", 1), A("TOTO", "temblar", 1), CARA("PIPO", "sorpresa", 1)],
            3: [*PL, *F("general", 0, 1, todo=True), *_cast(("TOTO", (-0.2, -0.7)), ("PIPO", (1.7, -0.4)), ("ZUMBI", (0.9, 0.9))), WALK("ZUMBI", (0.95, 0.9), 0, alto=0.8, libre=True, ya=True), HEL("TOTO", 0, 0), _vuela("helado34", 1, [dict(obj=(-0.2, -0.7, 1.75)), dict(obj=(0.3, -0.6, 2.9)), dict(obj=(0.8, -0.5, 3.3))], 1, 0.13), A("ZUMBI", "saltitos", 0), CARA("TOTO", "grito", 1), SFX("silbido", 1)],
            4: [PC("PIPO", 1, 0.0, 0.6), *PL, *F("general", 0, 1, todo=True), *_cast(("TOTO", (-0.2, -0.7)), ("PIPO", (1.7, -0.4)), ("ZUMBI", (0.95, 0.9))), WALK("ZUMBI", (0.3, 0.9), 0, alto=0.95, libre=True, ya=True), _vuela("helado34", 0, [dict(obj=(0.8, -0.5, 3.3)), dict(obj=(1.3, -0.4, 3.0)), dict(obj=(1.7, -0.4, 1.9))], 1, 0.13), HEL("PIPO", 1), SFX("plaf", 1), CARA("PIPO", "sorpresa", 0, 1), A("TOTO", "carcajada", 1), CARA("TOTO", "risa", 1), CARA("ZUMBI", "risa", 1)],
            5: [PC("TOTO", 0, 0.35), *PL, *F("general", 0, 1, todo=True), *_cast(("TOTO", (-0.1, -0.8)), ("PIPO", (1.6, -0.6))), ON("helado34", "TOTO", 0, (0, 1), at=(0.26, 0.8), w=0.3, mano=False, detras=False), ON("helado34_1", "TOTO", 0, (0, 2), at=(0.26, 0.8), w=0.3, mano=False, detras=False, desde_palabra=1), ON("helado34_2", "TOTO", 0, 1, at=(0.26, 0.82), w=0.3, mano=False, detras=False, desde_palabra=2), MANCHA("TOTO", 0, 1), MANCHA("PIPO", 0, 1), CARA("TOTO", "grito", 0, 0), SFX("nam", 0), CARA("TOTO", "risa", 1, 1), CARA("PIPO", "risa", 0, 1), A("TOTO", "mirar_camara", 0, hasta=1), A("PIPO", "saltitos", 1)],
            6: [PC("TOTO", 1, 0.0, 0.6, z=1.35), *PL, *F("general", 0, 1, todo=True), *_cast(("TOTO", (-0.2, -0.7)), ("PIPO", (1.7, -0.4))), HEL("TOTO", 0), A("TOTO", "saltar_alto", 0), GOTAS(1, col=(255, 150, 185), n=16, sube=0.2), CARA("TOTO", "risa", 0, 0), CARA("TOTO", "sorpresa", 1), CARA("PIPO", "risa", 1), A("PIPO", "carcajada", 1)]},
        texto=[(0, "¡PLOP, PLOP!", "rosa"), (1, "¡SE DERRITE!", "rojo"), (2, "¡RÁPIDO!", "oro"), (3, "¿SOPLAR?", "celeste"), (4, "¡NO!", "rojo"), (5, "¿CON LAS ALAS?", "oro"), (6, "¡NO!", "rojo"), (8, "¡PLAF!", "rosa"), (9, "¡ÑAM, ÑAM!", "verde"), (11, "¡OTRO!", "oro"), (12, "¡UY, UY, UY!", "rojo")]),

    113: dict(id="quien_ronca", titulo="¿Quién RONCA tan fuerte? 😴 Encuéntralo", s=[
        ("room", ["😴"], "TOTO PIPO ZUMBI", [L("TOTO", "¡Uy, uy, uy! ¿Quién ronca?"), L("PIPO", "¡Shhh! ¡Vamos a buscar!")]),
        ("room", ["🧸"], "TOTO PIPO ZUMBI", [L("TOTO", "¿Es el osito?"), L("PIPO", "¡Nooo! ¡Es de peluche!")]),
        ("room", ["👟"], "TOTO PIPO ZUMBI", [L("TOTO", "¿Es mi zapato?"), L("PIPO", "¡Nooo! ¡Los zapatos no roncan!")]),
        ("room", ["🐝"], "TOTO PIPO ZUMBI", [L("PIPO", "¡Toto! ¡Mira arriba!"), L("TOTO", "¡Es Zumbi! ¡Tan chiquita!")]),
        ("room", ["😴"], "TOTO PIPO ZUMBI", [L("ZUMBI", "¿Zzzí? ¿Quién hace tanto ruido?"), L("PIPO", "¡Oh, no! ¡Ahora ronca Toto!")])],
        st={0: [PC("TOTO", 0, 0.45), PC("PIPO", 1, 0.0, 0.5), *RONCA(0, 1), SFX("ronquido", 0), CARA("TOTO", "sorpresa", 0), A("TOTO", "saltar_alto", 0), A("PIPO", "mirar_camara", 1)],
            1: [PP((0.75, -1.9, 0.3), 0, 0.35, z=3.2), PC("PIPO", 1, 0.0, 0.5, z=2.2), *RONCA(0, 1), G("teddy", (0.75, -1.9), 0.75, 0), SFX("ronquido", 0), SFX("boing", 1), CARA("PIPO", "risa", 1), CARA("TOTO", "verguenza", 1)],
            2: [PP((0.75, -1.9, 0.0), 0, 0.35, z=3.2), PC("TOTO", 1, 0.6), *RONCA(0, 1), G("zapatito34", (0.75, -1.9), 0.4, 0), SFX("ronquido", 0), SFX("boing", 1), A("PIPO", "carcajada", 1), CARA("PIPO", "risa", 1), CARA("TOTO", "verguenza", 1)],
            3: [PC("ZUMBI", 1, 0.3), *RONCA(0, 1), SFX("ronquido", 0), A("PIPO", "senalar", 0, hacia="ZUMBI"), CARA("TOTO", "sorpresa", 1), A("TOTO", "saltar_alto", 1)],
            4: [PC("ZUMBI", 0, 0.0, 0.6), PC("TOTO", 1, 0.35), *RONCA(), CARA("ZUMBI", "sorpresa", 0), CARA("PIPO", "risa", 0, 0), CARA("TOTO", "risa", 0, 0), A("TOTO", "dormir", 1), SFX("ronquido", 1), CARA("PIPO", "sorpresa", 1), CARA("ZUMBI", "sorpresa", 1)]},
        texto=[(0, "¿QUIÉN RONCA?", "oro"), (2, "¿EL OSITO?", "celeste"), (3, "¡NO!", "rojo"), (4, "¿EL ZAPATO?", "celeste"), (5, "¡NO!", "rojo"), (6, "¡ARRIBA!", "verde"), (7, "¡ZUMBI!", "oro"), (9, "¡TOTO!", "rojo")]),

    114: dict(id="cuenta_canta", titulo="¡10, 9, 8… Feliz AÑO NUEVO! 🎆 Canción para niños", cancion=dict(id="anonuevo", desde=0.0, corte=(8.25, 12.3), aire=0.0, fin=20.12, mapa=[
        [(i, 0, 99)] for i in range(8)]), s=[
        ("night", ["🎆"], "TOTO PIPO", [L("ALL", "¡Diez, nueve, ocho, siete, seis!")]),
        ("night", ["🎆"], "PIPO TOTO ZUMBI", [L("ALL", "¡Cinco, cuatro, todos lo ven!")]),
        ("night", ["🎆"], "TOTO PIPO", [L("ALL", "¡Tres, dos, uno! ¡Pum, pum, pum!")]),
        ("night", ["🎆"], "TOTO PIPO ZUMBI", [L("ALL", "¡Año Nuevo, ya llegaste tú!")]),
        ("night", ["🎆"], "LULA:happy TOTO PIPO", [L("ALL", "Una luz sube: ¡fiu, fiu, fiu!,")]),
        ("night", ["🎆"], "LULA:happy TOTO PIPO", [L("ALL", "¡pinta de rojo el cielo azul!")]),
        ("night", ["🎆"], "PIPO TOTO ZUMBI", [L("ALL", "Otra luz sube, mira qué bien,")]),
        ("night", ["🎆"], "TOTO PIPO ZUMBI", [L("ALL", "¡llueven estrellas, cuento cien!")])],
        st={0: [*PN, *F("general", 0, todo=True), *_cast(("TOTO", (-0.2, -0.9)), ("PIPO", (1.7, -0.6))), *[A(w, "saltar_alto", 0, palabra=k) for w, k in (("TOTO", 0), ("PIPO", 1), ("TOTO", 2), ("PIPO", 3), ("TOTO", 4))]],
            1: [*PN, *F("general", 0, todo=True), *_cast(("PIPO", (-0.2, -0.9)), ("TOTO", (1.7, -0.6)), ("ZUMBI", (0.75, 0.9))), WALK("ZUMBI", (0.75, 0.9), 0, alto=0.85, libre=True, ya=True), *BL("paso", "PIPO", "TOTO", "ZUMBI", amplitud=0.8)],
            2: [*PN, *F("general", 0, todo=True), *_cast(("TOTO", (-0.2, -0.9)), ("PIPO", (1.7, -0.6))), *BL("bajito", "TOTO", "PIPO"), *[A(w, "saltar_alto", 0, palabra=3) for w in ("TOTO", "PIPO")], FG("peonia", "dorado", 0, x=0.7, z=9.5, r=5.0, sube=1.0), SFX("pum", 0, at="fin")],
            3: [PC("TOTO", 0, 0.0, 0.4, z=2.1), *PN, *F("general", 0, todo=True), *_cast(("TOTO", (-0.2, -0.9)), ("PIPO", (1.7, -0.6)), ("ZUMBI", (0.8, 0.9))), WALK("ZUMBI", (0.75, 0.9), 0, alto=0.85, libre=True, ya=True), dict(mode="fuegos", show="gran", frm=0), A("TOTO", "saltitos", 0), A("PIPO", "brazos_arriba", 0), A("ZUMBI", "girar", 0, palabra=2), CARA("TOTO", "risa", 0), CARA("PIPO", "risa", 0)],
            4: [*PN, *F("general", 0, todo=True), *_cast(("LULA", (0.7, 0.9)), ("TOTO", (-0.2, -0.9)), ("PIPO", (1.7, -0.6))), WALK("LULA", (0.72, 0.9), 0, alto=0.85, libre=True, ya=True), FG("peonia", "rojo", 0, x=0.7, z=9.5, r=5.0, sube=1.4), *BL("ola", "TOTO", "LULA", "PIPO", d=0.5), SFX("silbido", 0)],
            5: [PC("LULA", 0, 0.5, z=2.3), *PN, *F("general", 0, todo=True), *_cast(("LULA", (0.7, 0.9)), ("TOTO", (-0.2, -0.9)), ("PIPO", (1.7, -0.6))), WALK("LULA", (0.72, 0.9), 0, alto=0.85, libre=True, ya=True), FG("peonia", "rojo", 0, x=0.0, z=9.5, r=5.0, sube=0.05), FG("peonia", "rojo", 0, x=1.6, z=8.5, r=4.0, sube=0.7), CARA("LULA", "risa", 0), A("TOTO", "saltitos", 0), A("PIPO", "aplaudir", 0)],
            6: [*PN, *F("general", 0, todo=True), *_cast(("PIPO", (-0.2, -0.9)), ("TOTO", (1.7, -0.6)), ("ZUMBI", (0.75, 0.9))), WALK("ZUMBI", (0.75, 0.9), 0, alto=0.85, libre=True, ya=True), FG("estrella", "dorado", 0, x=0.7, z=9.0, r=4.0, sube=1.0), *BL("meneo", "PIPO", "TOTO", "ZUMBI")],
            7: [PC("PIPO", 0, 0.0, 0.4, z=2.1), *PN, *F("general", 0, todo=True), *_cast(("TOTO", (-0.2, -0.9)), ("PIPO", (1.7, -0.6)), ("ZUMBI", (0.8, 0.9))), WALK("ZUMBI", (0.75, 0.9), 0, alto=0.85, libre=True, ya=True), dict(mode="fuegos", show="gran", frm=0), *BL("palmas", "TOTO", "PIPO", "ZUMBI"), CARA("TOTO", "risa", 0), CARA("PIPO", "risa", 0)]},
        texto=[(0, "10 9 8 7 6", "cuenta"), (1, "5 4…", "verde"), (2, "3 2 1 ¡PUM! ¡PUM! ¡PUM!", "cuenta"), (3, "¡AÑO NUEVO!", "oro"), (4, "¡FIU, FIU!", "celeste"), (5, "¡ROJO!", "rojo"), (6, "¡OTRA!", "verde"), (7, "¡CIEN ESTRELLAS!", "oro")]),

    115: dict(id="truco_dientes", titulo="El truco para lavarse los dientes SIN pelear 🪥", s=[
        ("bath", ["🪥"], "TOTO ABU", [L("TOTO", "¡NO me lavo los dientes!"), L("ABU", "¿Y si jugamos, mi cielo?")]),
        ("bath", ["🦁"], "TOTO ABU", [L("ABU", "Uno: ¡boca de león!"), L("TOTO", "¡AAAAAH!")]),
        ("bath", ["🐊"], "TOTO ABU", [L("ABU", "Dos: ¡boca de cocodrilo!"), L("TOTO", "¡IIIIIH!")]),
        ("bath", ["💧"], "TOTO ABU", [L("ABU", "Tres: ¡agua y a escupir!"), L("TOTO", "¡Glu, glu, glu!")]),
        ("bath", ["🦷"], "TOTO PIPO", [L("TOTO", "¡Listo! ¡Limpios todos mis dientes!"), L("PIPO", "¡Toto! ¡Tienes uno solo!"), L("TOTO", "¡Otra vez! ¡AAAAAH!")])],
        st={0: [PC("TOTO", 0, 0.4), PC("ABU", 1, 0.4), *DIEN(0, 1), CARA("TOTO", "enojo", 0, 0), A("TOTO", "saltitos", 0), CARA("TOTO", "sorpresa", 1), G("toothbrush", (0.6, -1.9), 0.6, 0)],
            1: [PC("TOTO", 1, 0.0, 0.8, z=1.9), CARA("TOTO", "grito", 1), *DIEN(0, 1), CEP(1), A("TOTO", "estirarse", 1), SFX("rugido", 1), CARA("ABU", "risa", 1)],
            2: [PC("TOTO", 1, 0.0, 0.8, z=1.9), CARA("TOTO", "iih", 1), *DIEN(0, 1), CEP(1), A("TOTO", "balancearse", 1), SFX("brillito", 1)],
            3: [PC("TOTO", 1), *DIEN(0, 1), ON("vaso34", "TOTO", 1, at=(0.14, 0.8), w=0.34, mano=False, detras=False), A("TOTO", "temblar", 1), SFX("burbujas", 1)],
            4: [PC("TOTO", 0, 0.4), PC("PIPO", 1, 0.4), CARA("TOTO", "grito", 2), A("TOTO", "mirar_camara", 2), PC("TOTO", 2, 0.3, z=1.9), *BA, *F("general", 0, 1, 2, todo=True), *_cast(("TOTO", (-0.2, 0.0)), ("PIPO", (1.7, 0.3))), SFX("brillito", 0), CARA("TOTO", "risa", 0, 0), A("TOTO", "saltar_alto", 0), A("PIPO", "carcajada", 1), CARA("PIPO", "risa", 1), CARA("TOTO", "verguenza", 1), CEP(2)]},
        texto=[(0, "¡NO!", "rojo"), (1, "EL TRUCO DE ABU", "verde"), (2, "1. LEÓN", "oro"), (3, "¡AAAAH!", "oro"), (4, "2. COCODRILO", "verde"), (5, "¡IIIIH!", "verde"), (6, "3. ¡AGUA!", "celeste"), (7, "¡GLU, GLU!", "celeste"), (9, "¿UNO SOLO?", "rosa"), (10, "¡AAAAH!", "oro")]),

    116: dict(id="arriba_abajo", titulo="¡Arriba, abajo, rápido y LENTO! 🕺 Juego para bailar", cancion=dict(id="arriba", desde=0.80, corte=(8.12, 9.62), aire=0.0, fin=21.6, mapa=[
        [(0, 0, 99)], [(1, 0, 99)], [None], [(3, 0, 99)], [(4, 0, 99)], [(5, 0, 99)], [(6, 0, 99)], [(7, 0, 99)]]), s=[
        ("forest", ["☀️"], "PIPO TOTO", [L("ALL", "¡Arriba, arriba, a tocar el sol!")]),
        ("forest", ["🐌"], "TOTO PIPO", [L("ALL", "¡Abajo, abajo, como un caracol!")]),
        ("forest", ["✈️"], "TOTO PIPO ZUMBI", [L("ZUMBI", "¡Rápido, rápido, como un avión!")]),
        ("forest", ["🐢"], "ABU TOTO", [L("ALL", "¡Lento, lento, como un tortugón!")]),
        ("forest", ["🚀"], "PIPO TOTO ZUMBI", [L("ALL", "¡Arriba, arriba, como un cohete!")]),
        ("forest", ["🪀"], "TOTO PIPO", [L("ALL", "¡Abajo, abajo, como un juguete!")]),
        ("forest", ["💨"], "TOTO PIPO", [L("ALL", "¡Rápido, rápido, corre así!")]),
        ("forest", ["😴"], "TOTO PIPO", [L("ALL", "¡Lento, lento, ya me dormí!")])],
        st={0: [*BO, *F("general", 0, todo=True), *_cast(("PIPO", (-0.1, -0.9)), ("TOTO", (1.7, -0.6))), A("PIPO", "estirarse", 0), *BL("palmas", "TOTO", bpm=122)],
            1: [*BO, *F("general", 0, todo=True), *_cast(("TOTO", (-0.2, -0.9)), ("PIPO", (1.7, -0.6))), *BL("bajito", "TOTO", "PIPO", bpm=122)],
            2: [PC("ZUMBI", 0, 0.0, 0.45, z=2.2), *BO, *F("general", 0, todo=True), *_cast(("TOTO", (-0.2, -0.9)), ("PIPO", (1.7, -0.6)), ("ZUMBI", (0.4, 0.9))), WALK("ZUMBI", (0.9, 0.9), 0, alto=1.15, libre=True, ya=True), A("TOTO", "girar", 0), A("PIPO", "girar", 0, delay=0.4), SFX("silbido", 0)],
            3: [PC("ABU", 0, 0.5, z=1.5), *BO, *F("general", 0, todo=True), *_cast(("ABU", (1.9, -0.6)), ("TOTO", (-0.2, -0.9))), *BL("meneo", "TOTO", "ABU", bpm=61)],
            4: [*BO, *F("general", 0, todo=True), *_cast(("PIPO", (-0.1, -0.9)), ("TOTO", (1.7, -0.6)), ("ZUMBI", (0.85, 1.6))), WALK("ZUMBI", (0.85, 1.5), 0, alto=1.2, libre=True, ya=True), *[A(w, "saltar_alto", 0, palabra=k) for w in ("PIPO", "TOTO") for k in (0, 1, 4)]],
            5: [*BO, *F("general", 0, todo=True), *_cast(("TOTO", (-0.2, -0.9)), ("PIPO", (1.7, -0.6))), *BL("bajito", "TOTO", "PIPO", bpm=122, d=1)],
            6: [*BO, *F("general", 0, todo=True), *_cast(("TOTO", (-0.5, -1.0)), ("PIPO", (1.8, -0.3))), A("TOTO", "rodar", 0), WALK("TOTO", (0.6, -1.0), 0), A("PIPO", "saltitos", 0), CARA("PIPO", "risa", 0)],
            7: [PC("TOTO", 0, 0.5), *BO, *F("general", 0, todo=True), *_cast(("TOTO", (-0.2, -0.9)), ("PIPO", (1.7, -0.6))), A("TOTO", "dormir", 0, palabra=2), A("PIPO", "bostezar", 0), SFX("ronquido", 0, at="fin")]},
        texto=[(0, "¡ARRIBA!", "oro"), (1, "¡ABAJO!", "verde"), (2, "¡RÁPIDO!", "rojo"), (3, "¡LENTO!", "celeste"), (4, "¡ARRIBA!", "oro"), (5, "¡ABAJO!", "verde"), (6, "¡RÁPIDO!", "rojo"), (7, "¡LENTO!", "celeste")]),

    117: dict(id="carta_larga", titulo="¡La carta de Toto es LARGUÍSIMA! 📜 Reyes Magos", s=[
        ("casaabu", ["📜"], "TOTO PIPO", [L("TOTO", "¡Queridos Reyes! ¡Quiero una pelota!"), L("TOTO", "¡Y otra! ¡Y otra! ¡Y otra!"), L("PIPO", "¡Toto! ¡Esa carta no termina!")]),
        ("casaabu", ["💛"], "TOTO ABU", [L("ABU", "¿Y para tus amigos, mi cielo?"), L("TOTO", "Mmm… ¡Un abrazo!"), L("ABU", "¡Ese es el mejor regalo!")]),
        ("casaabu", ["✉️"], "TOTO PIPO", [L("PIPO", "¡Qué linda! ¡Y qué cortita!"), L("TOTO", "¡Y mil pizzas, por favor!"), L("PIPO", "¡Toooto! ¡Otra vez!")])],
        st={0: [PC("TOTO", 0, 0.4), PC("PIPO", 2, 0.35), *CA, *F("general", 0, 1, 2, todo=True), *_cast(("TOTO", (-0.3, -0.7)), ("PIPO", (1.7, -0.5))), G("letter20", (0.75, -1.9), 0.55, 0, hasta=0), G("letter20_long", (0.75, 0.9), 2.6, 1), G("ball", (0.75, -1.9), 0.5, 1), SFX("plop", 1), A("TOTO", "saltitos", 1), CARA("TOTO", "risa", 0, 1), CARA("PIPO", "sorpresa", 1, 2)],
            1: [PC("ABU", 0, 0.4), PC("TOTO", 1, 0.0, 0.5), *CA, *F("general", 0, 1, 2, todo=True), *_cast(("TOTO", (-0.4, -0.7)), ("ABU", (1.7, -0.4))), CARA("TOTO", "verguenza", 0, 0), A("TOTO", "abrazar", 1, hasta=2, hacia="ABU"), CARA("ABU", "risa", 2)],
            2: [PC("PIPO", 0, 0.45), PC("TOTO", 1, 0.0, 0.6), PC("PIPO", 2, 0.4), *CA, *F("general", 0, 1, 2, todo=True), *_cast(("TOTO", (-0.3, -0.7)), ("PIPO", (1.7, -0.5))), G("letter20", (0.75, -1.9), 0.55, 0, hasta=0), G("letter20_long", (0.75, 0.9), 2.6, 1), SFX("plop", 1), CARA("TOTO", "risa", 1), A("TOTO", "saltar_alto", 1), CARA("PIPO", "sorpresa", 1, 1), CARA("PIPO", "risa", 2), A("PIPO", "carcajada", 2)]},
        texto=[(0, "¡UNA PELOTA!", "oro"), (1, "¡Y OTRA Y OTRA!", "rojo"), (3, "¿Y TUS AMIGOS?", "celeste"), (4, "¡UN ABRAZO!", "rosa"), (6, "¡CORTITA!", "verde"), (7, "¡MIL PIZZAS!", "rojo")]),
}

from eps_cortos4 import CORTOS4  # noqa: E402  tanda 4 (4 al 10/1)
CORTOS.update(CORTOS4)

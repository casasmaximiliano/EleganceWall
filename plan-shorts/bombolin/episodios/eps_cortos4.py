"""Shorts del 4 al 10/1/2027 (tanda 4): adivinanzas con dinosaurios. Una sombra, un ruido o un huevo; tres pistas y la respuesta al final.
Dato: «¿De quién es esta sombra?» se vio el 108 % (29/12). Las sombras salen de herramientas/siluetas.py."""
from eps_26_nuevo import GIRO, ON, _vuela
from eps_cortos import A, BL, BO, CAM, CARA, F, G, GOTAS, JA, L, PC, PP, SFX, TH, WALK, _cast
from juegos import JUEGO

VA, DE, CS, PZ = TH("valle_dinos"), TH("desierto"), TH("room"), TH("plaza")
_LU = WALK("LULA", (0.75, 0.6), 0, alto=1.1, libre=True, ya=True)
_ARB = G("bush28", (0.75, 1.0), 1.7, 0, brinca=[(0, 2), (1, 2)])
_ROSA = ON("curita37_rosa", "PIPO", 0, at=(0.0, 0.70), w=0.36, rot=14, mano=False, detras=False, fijo=True, piel=True)
_AMA = ON("curita37_amarilla", "TOTO", 0, at=(0.0, 0.78), w=0.34, rot=-14, mano=False, detras=False, fijo=True, piel=True)
TP = _cast(("TOTO", (-0.2, -0.8)), ("PIPO", (1.72, -0.6)))
SOM = lambda n, alto, f, h=None, x=0.75, y=1.5: G("sil_" + n, (x, y), alto, f, hasta=h)  # noqa: E731
SALE = lambda n, f, x=0.75, y=1.2, **k: WALK("G:" + n, (x, y), f, ya=True, libre=True, **k)  # noqa: E731
CH = -0.95          # los chiquitos salen adelante, entre Toto y Bombolín
Q = lambda *f: F("general", *f, todo=True)  # noqa: E731

CORTOS4 = {
    121: dict(id="sombra_gigante", titulo="¿De quién es esta SOMBRA? 🦕 Adivina el dinosaurio", s=[
        ("valle_dinos", ["🦕"], "TOTO PIPO", [L("TOTO", "¡Uy, uy, uy! ¡Una sombra!"), L("PIPO", "¡Tiene el cuello muy largo!")]),
        ("valle_dinos", ["🦕"], "TOTO PIPO G:Braquiosaurio", [L("PIPO", "¡Es un cuello largo!")]),
        ("valle_dinos", ["🦕"], "TOTO PIPO", [L("PIPO", "¡Otra! ¡Tiene bolitas en la cabeza!"), L("TOTO", "¿Un pastel con cerezas?")]),
        ("valle_dinos", ["🦕"], "TOTO PIPO G:Tricerátops", [L("PIPO", "¡Nooo! ¡Es un tricerátops!")]),
        ("valle_dinos", ["🦖"], "TOTO PIPO", [L("TOTO", "¡Aaay! ¡Esta es la más GRANDE!"), L("PIPO", "¿Quién será? ¡Qué miedo!")]),
        ("valle_dinos", ["🦖"], "TOTO PIPO G:Rorro", [L("G:Rorro", "¡Hola! ¡Soy yo!"), L("TOTO", "¡El más chiquito de todos!")])],
        st={0: [*VA, *Q(0, 1), *TP, SOM("Braquiosaurio", 3.3, 0), SFX("suspenso", 0), A("TOTO", "saltar_alto", 0), CARA("TOTO", "sorpresa", 0), CARA("PIPO", "sorpresa", 0, 0), A("PIPO", "estirarse", 1)],
            1: [*VA, *Q(0), *TP, SALE("Braquiosaurio", 0, y=3.4), SFX("tada", 0), CARA("TOTO", "risa", 0), A("PIPO", "saltitos", 0)],
            2: [PC("TOTO", 1, 0.3, z=1.4), *VA, *Q(0, 1), *TP, SOM("Tricerátops", 2.9, 0), SFX("whoosh", 0), SFX("barriga", 1), A("PIPO", "saltitos", 0), A("TOTO", "saltitos", 1), CARA("TOTO", "risa", 1)],
            3: [*VA, *Q(0), *TP, SALE("Tricerátops", 0), SFX("tada", 0), CARA("TOTO", "sorpresa", 0), A("PIPO", "carcajada", 0), CARA("PIPO", "risa", 0)],
            4: [*VA, *Q(0, 1), *TP, SOM("Rorro", 4.2, 0), SFX("paso_gigante", 0), SFX("suspenso", 1), A("TOTO", "temblar", 0), CARA("TOTO", "miedo", 0), CARA("PIPO", "miedo", 0), A("PIPO", "temblar", 1)],
            5: [PC("G:Rorro", 0, 0.0, 0.6), *VA, *Q(0, 1), *TP, SALE("Rorro", 0, y=CH), SFX("plop", 0), A("G:Rorro", "saltitos", 0), CARA("TOTO", "sorpresa", 0), CARA("PIPO", "risa", 1), A("PIPO", "carcajada", 1), A("TOTO", "saltar_alto", 1)]},
        texto=[(0, "¿QUIÉN ES?", "oro"), (2, "¡CUELLO LARGO!", "celeste"), (3, "¿Y ESTE?", "oro"), (5, "¡TRICERÁTOPS!", "rosa"), (6, "¡ENORME!", "rojo"), (7, "¿QUIÉN ES?", "oro"), (8, "¡RORRO!", "verde")]),

    122: dict(id="ruido_grrr", titulo="¿Quién hace ese RUIDO? 🦁 Adivina", s=[
        ("forest", ["🦁"], "TOTO PIPO ZUMBI", [L("PIPO", "¿Oyeron? ¡Un rugido!"), L("TOTO", "¡Aaay! ¿Es un león?")]),
        ("forest", ["🌳"], "TOTO PIPO ZUMBI", [L("PIPO", "¡Está detrás del arbusto!"), L("ZUMBI", "¡Zzznada! ¡Aquí no hay nadie!")]),
        ("forest", ["🦖"], "TOTO PIPO ZUMBI", [L("TOTO", "¿Es un dinosaurio gigante?"), L("PIPO", "¡Shhh! ¡Suena muy cerca!")]),
        ("forest", ["🍕"], "TOTO PIPO ZUMBI", [L("ZUMBI", "¡Zzzaquí! ¡Es la panza de Toto!"), L("TOTO", "¡Perdón! ¡Tengo hambre!"), L("PIPO", "¡Uy! ¡La mía también!")])],
        st={0: [PC("PIPO", 0, 0.0, 0.55), PC("TOTO", 1, 0.3), *BO, *Q(0, 1), *TP, SFX("rugido", 0), A("PIPO", "saltar_alto", 0), CARA("PIPO", "sorpresa", 0), A("TOTO", "temblar", 1), CARA("TOTO", "miedo", 0, 1)],
            1: [PC("ZUMBI", 1, 0.35), *BO, *Q(0, 1), *TP, G("bush28", (0.75, 1.0), 1.3, 0), SFX("hojas", 0), WALK("ZUMBI", (0.75, 1.0), 0, alto=1.35, libre=True), A("PIPO", "senalar", 0), CARA("TOTO", "miedo", 0, 0), A("ZUMBI", "girar", 1)],
            2: [PC("TOTO", 0, 0.0, 0.6), *BO, *Q(0, 1), *TP, SFX("rugido", 0), SFX("rugido", 1, at="fin"), A("TOTO", "temblar", 0), CARA("TOTO", "miedo", 0, 1), A("PIPO", "mirar_camara", 1)],
            3: [PC("TOTO", 1, 0.0, 0.7), PC("PIPO", 2, 0.25), *BO, *Q(0, 1, 2), *TP, WALK("ZUMBI", (0.4, 0.4), 0, alto=1.0, libre=True, ya=True), SFX("barriga", 0), SFX("rugido", 1), SFX("rugido", 2), A("ZUMBI", "senalar", 0, hacia="TOTO"), CARA("TOTO", "verguenza", 0, 1), A("TOTO", "saltitos", 1), CARA("PIPO", "risa", 0, 1), CARA("PIPO", "sorpresa", 2), A("PIPO", "saltar_alto", 2), CARA("TOTO", "risa", 2), A("TOTO", "carcajada", 2)]},
        texto=[(0, "¡GRRRRR!", "rojo"), (1, "¿UN LEÓN?", "oro"), (3, "¡NADIE!", "celeste"), (4, "¿UN DINO?", "oro"), (5, "¡GRRRRR!", "rojo"), (6, "¡SU PANZA!", "verde"), (8, "¡GRRRRR!", "rojo")]),

    123: dict(id="sombra_camello", titulo="¿De quién es esta SOMBRA? 🐫 Reyes Magos", s=[
        ("desierto", ["🐫"], "TOTO PIPO", [L("PIPO", "¡Miren! ¡Dos montañas con patas!"), L("TOTO", "¡Son dos pizzas dobladas!")]),
        ("desierto", ["🐫"], "TOTO PIPO ZUMBI", [L("ZUMBI", "¡Zzzí! ¡Tiene orejas!"), L("TOTO", "¡Una pizza con orejas!"), L("PIPO", "¡Las pizzas no tienen orejas!")]),
        ("desierto", ["🐫"], "TOTO PIPO", [L("PIPO", "¡Trabaja con los Reyes Magos!")]),
        ("desierto", ["🐫"], "TOTO PIPO G:Camilo", [L("G:Camilo", "¡Hola! ¡Soy un camello!"), L("TOTO", "¿Y me traes una pizza?")])],
        st={0: [PC("TOTO", 1, 0.35, z=1.35), *DE, *Q(0, 1), *TP, SOM("Camilo", 2.9, 0), SFX("suspenso", 0), SFX("barriga", 1), A("PIPO", "saltar_alto", 0), CARA("PIPO", "sorpresa", 0), A("TOTO", "saltitos", 1), CARA("TOTO", "risa", 1)],
            1: [PC("PIPO", 2, 0.35), *DE, *Q(0, 1, 2), *TP, SOM("Camilo", 2.9, 0), WALK("ZUMBI", (1.5, 0.9), 0, alto=1.75, libre=True, ya=True), SFX("whoosh", 0), SFX("boing", 1), A("ZUMBI", "saltitos", 0), A("TOTO", "saltar_alto", 1), CARA("TOTO", "risa", 1, 1), A("PIPO", "carcajada", 2), CARA("PIPO", "risa", 2), CARA("TOTO", "verguenza", 2)],
            2: [*DE, *Q(0), *TP, SOM("Camilo", 2.9, 0), SFX("cascabeles", 0), A("PIPO", "saltitos", 0), A("TOTO", "ladear", 0)],
            3: [PC("TOTO", 1, 0.4), *DE, *Q(0, 1), *TP, SALE("Camilo", 0), SFX("tada", 0), SFX("camello", 1, at="fin"), A("G:Camilo", "saltitos", 0), CARA("G:Camilo", "risa", 0), CARA("TOTO", "sorpresa", 0), A("PIPO", "saltitos", 0), CARA("TOTO", "risa", 1), A("TOTO", "mirar_camara", 1)]},
        texto=[(0, "¿QUIÉN ES?", "oro"), (1, "¿PIZZAS?", "rojo"), (2, "¡OREJAS!", "celeste"), (4, "¡NOOO!", "rojo"), (5, "¿QUIÉN ES?", "oro"), (6, "¡CAMELLO!", "verde"), (7, "¿Y MI PIZZA?", "rojo")]),

    124: dict(id="que_hay_huevo", titulo="¿Qué hay en este HUEVO? 🥚 Adivina el dinosaurio", s=[
        ("valle_dinos", ["🥚"], "TOTO PIPO", [L("TOTO", "¡Ese huevo se mueve!"), L("PIPO", "¿Quién está adentro?")]),
        ("valle_dinos", ["🐣"], "TOTO PIPO", [L("TOTO", "¡Un pollito!"), L("PIPO", "¡Es muy grande para un pollito!")]),
        ("valle_dinos", ["🐣"], "TOTO PIPO", [L("PIPO", "¡Crac! ¡Se está rompiendo!"), L("TOTO", "¡Un pollito GIGANTE!")]),
        ("valle_dinos", ["🦖"], "TOTO PIPO G:Rorro", [L("G:Rorro", "¡Sorpresa!"), L("PIPO", "¡Un bebé T-REX!"), L("G:Rorro", "¡Me gusta jugar adentro!"), L("TOTO", "¿Hay lugar para mí?")])],
        st={0: [PP((0.75, 0.5, 0.9), 0, 0.5, z=1.05), *VA, *Q(0, 1), *TP, G("egg28", (0.75, 1.3), 2.1, 0), SFX("temblor", 0), A("TOTO", "saltar_alto", 0), CARA("TOTO", "sorpresa", 0), A("PIPO", "ladear", 1)],
            1: [PC("TOTO", 0, 0.0, 0.8), PC("PIPO", 1, 0.5), *VA, *Q(0, 1), *TP, G("egg28", (0.75, 1.3), 2.1, 0), SFX("boing", 0), A("TOTO", "saltitos", 0), CARA("TOTO", "risa", 0), A("PIPO", "estirarse", 1)],
            2: [PP((0.75, 0.5, 0.9), 0, 0.0, 0.6, z=1.05), PC("TOTO", 1, 0.2, z=1.4), *VA, *Q(0, 1), *TP, G("egg28_crack", (0.75, 1.3), 2.1, 0), SFX("crac", 0), SFX("suspenso", 1), CARA("PIPO", "sorpresa", 0), A("TOTO", "temblar", 1), CARA("TOTO", "sorpresa", 0)],
            3: [PC("G:Rorro", 0, 0.0), PC("TOTO", 3, 0.2), *VA, *Q(0, 1, 2, 3), *TP, SALE("Rorro", 0, y=CH), SFX("crac", 0), SFX("tada", 1), A("G:Rorro", "saltar_alto", 0), A("PIPO", "saltitos", 1), CARA("PIPO", "risa", 1), CARA("TOTO", "sorpresa", 0, 1), A("G:Rorro", "saltitos", 2), CARA("TOTO", "risa", 3), A("TOTO", "saltitos", 3)]},
        texto=[(0, "¡SE MUEVE!", "oro"), (1, "¿QUIÉN ES?", "celeste"), (2, "¿UN POLLITO?", "oro"), (4, "¡CRAC!", "rojo"), (6, "¡SORPRESA!", "verde"), (7, "¡BEBÉ T-REX!", "rojo")]),

    125: dict(id="quien_estornudo", titulo="¿Quién ESTORNUDÓ tan fuerte? 🤧 Adivina", s=[
        ("valle_dinos", ["🤧"], "TOTO PIPO ZUMBI", [L("PIPO", "¡Uaaa! ¿Quién estornudó?"), L("TOTO", "¡Yo no fui!")]),
        ("valle_dinos", ["🐝"], "TOTO PIPO ZUMBI", [L("TOTO", "¿Fue Zumbi?"), L("ZUMBI", "¡Zzzno! Yo estornudo así: ¡chis!")]),
        ("valle_dinos", ["🌋"], "TOTO PIPO ZUMBI", [L("TOTO", "¿Fue el volcán?"), L("PIPO", "¡Los volcanes no estornudan!")]),
        ("valle_dinos", ["🦖"], "TOTO PIPO G:Rosaura", [L("G:Rosaura", "Perdón… ¡Fui yo!"), L("TOTO", "¡Rosaura! ¡Salud!"), L("G:Rosaura", "A… a… ¡ACHÍÍÍS!"), L("ALL", "¡Oh, no! ¡Otra vez!")])],
        st={0: [PC("TOTO", 1, 0.3, z=1.5), *VA, *Q(0, 1), *TP, WALK("ZUMBI", (0.75, 0.6), 0, alto=1.2, libre=True, ya=True), SFX("estornudo", 0), SFX("whoosh", 0), A("PIPO", "girar", 0), A("TOTO", "girar", 0), A("ZUMBI", "girar", 0), CARA("PIPO", "sorpresa", 0), CARA("TOTO", "verguenza", 1)],
            1: [PC("ZUMBI", 1, 0.1), *VA, *Q(0, 1), *TP, WALK("ZUMBI", (0.75, 0.3), 0, alto=1.0, libre=True, ya=True), SFX("plop", 1, at="fin"), A("TOTO", "senalar", 0, hacia="ZUMBI"), A("ZUMBI", "saltar_alto", 1, palabra=4), CARA("PIPO", "risa", 1)],
            2: [PC("PIPO", 1, 0.4), *VA, *Q(0, 1), *TP, WALK("ZUMBI", (0.75, 0.6), 0, alto=1.2, libre=True, ya=True), SFX("temblor", 0), A("TOTO", "saltitos", 0), A("PIPO", "carcajada", 1), CARA("PIPO", "risa", 1), CARA("TOTO", "verguenza", 1)],
            3: [PC("TOTO", 1, 0.0, 0.6, z=1.5), PC("TOTO", 2, 0.0, 0.3, z=1.5), PP((0.75, 1.2, 1.9), 2, 0.35, 1.0, z=1.0), PC("PIPO", 3, 0.3, 1.0, z=1.4), *VA, *Q(0, 1, 2, 3), *_cast(("TOTO", (-0.2, -1.0)), ("PIPO", (1.72, -0.9)), ("G:Rosaura", (0.8, 2.4))), SFX("paso_gigante", 0), CARA("TOTO", "sorpresa", 0), A("TOTO", "saltitos", 1), CARA("PIPO", "risa", 1), CARA("TOTO", "miedo", 2), CARA("PIPO", "miedo", 2), A("TOTO", "temblar", 3), A("PIPO", "saltar_alto", 3)]},
        texto=[(0, "¡ACHÍÍÍS!", "celeste"), (1, "¿QUIÉN FUE?", "oro"), (3, "¡CHIS!", "oro"), (4, "¿EL VOLCÁN?", "rojo"), (6, "¡ROSAURA!", "rosa"), (8, "¡ACHÍÍÍS!", "celeste"), (9, "¡OTRA VEZ!", "rojo")]),

    126: dict(id="dino_o_no", titulo="¿Dinosaurio o NO? 🦖 Adivina por la sombra", s=[
        ("valle_dinos", ["🦖"], "TOTO PIPO", [L("PIPO", "¿Dinosaurio… o NO?"), L("TOTO", "¡Tiene cresta! ¡Sí!")]),
        ("valle_dinos", ["🦖"], "TOTO PIPO G:Rugi", [L("PIPO", "¡Muy bien! ¡Es Rugi!")]),
        ("valle_dinos", ["🦕"], "TOTO PIPO", [L("TOTO", "¡Cuello largo! ¡Dinosaurio!")]),
        ("valle_dinos", ["🦒"], "TOTO PIPO G:Jirafa", [L("PIPO", "¡Nooo! ¡Es una jirafa!")]),
        ("valle_dinos", ["🐔"], "TOTO PIPO", [L("PIPO", "¡La última! ¡Tiene cresta y cola!"), L("TOTO", "¡Un dinosaurio! ¡Seguro, seguro!")]),
        ("valle_dinos", ["🐔"], "TOTO PIPO G:Gallina", [L("TOTO", "¡Una GALLINA!"), L("PIPO", "¡Y parecía un dinosaurio!")])],
        st={0: [PC("TOTO", 1, 0.4, z=1.35), *VA, *Q(0, 1), *TP, SOM("Rugi", 2.9, 0), SFX("suspenso", 0), A("PIPO", "saltitos", 0), A("TOTO", "saltitos", 1), CARA("TOTO", "sorpresa", 0)],
            1: [*VA, *Q(0), *TP, SALE("Rugi", 0), SFX("tada", 0), A("PIPO", "saltitos", 0), CARA("TOTO", "risa", 0), A("TOTO", "saltar_alto", 0)],
            2: [*VA, *Q(0), *TP, SOM("Jirafa", 3.6, 0), SFX("whoosh", 0), A("TOTO", "estirarse", 0), CARA("TOTO", "risa", 0)],
            3: [*VA, *Q(0), *TP, SALE("Jirafa", 0, x=0.7, y=3.0), SFX("boing", 0), A("PIPO", "carcajada", 0), CARA("PIPO", "risa", 0), CARA("TOTO", "verguenza", 0)],
            4: [PC("TOTO", 1, 0.3, z=1.35), *VA, *Q(0, 1), *TP, SOM("Gallina", 3.0, 0), SFX("suspenso", 0), A("TOTO", "saltar_alto", 1), A("PIPO", "ladear", 1)],
            5: [*VA, *Q(0, 1), *TP, SALE("Gallina", 0, y=CH), SFX("gallina", 0), SFX("gallina", 1, at="fin"), CARA("TOTO", "sorpresa", 0), A("TOTO", "saltar_alto", 0), A("G:Gallina", "saltitos", 0), A("PIPO", "carcajada", 1), CARA("PIPO", "risa", 1), CARA("TOTO", "risa", 1)]},
        texto=[(0, "¿DINO O NO?", "oro"), (2, "¡SÍ!", "verde"), (3, "¿DINO O NO?", "oro"), (4, "¡JIRAFA!", "rojo"), (5, "¿DINO O NO?", "oro"), (7, "¡GALLINA!", "verde")]),

    127: dict(id="sombra_animales", titulo="¿Qué ANIMAL es? 🐘 Adivina la sombra", s=[
        ("meadow", ["🐘"], "TOTO PIPO", [L("TOTO", "¡Uy! ¡Orejas gigantes!"), L("PIPO", "¿Qué animal es?")]),
        ("meadow", ["🐘"], "TOTO PIPO G:Elefante", [L("PIPO", "¡Un elefante!")]),
        ("meadow", ["🐧"], "TOTO PIPO", [L("TOTO", "¡Una pera con patas!"), L("PIPO", "¡Las peras no caminan!")]),
        ("meadow", ["🐧"], "TOTO PIPO G:Pingüino", [L("PIPO", "¡Es un pingüino!")]),
        ("meadow", ["🐌"], "TOTO PIPO", [L("TOTO", "¡Este es un monstruo!"), L("PIPO", "¡Tiene antenas!")]),
        ("meadow", ["🐌"], "TOTO PIPO G:Caracol", [L("TOTO", "¡Un caracolito!"), L("PIPO", "¡Qué monstruo tan lento!")])],
        st={0: [*JA, *Q(0, 1), *TP, SOM("Elefante", 2.9, 0), SFX("paso_gigante", 0), A("TOTO", "saltar_alto", 0), CARA("TOTO", "sorpresa", 0), A("PIPO", "ladear", 1)],
            1: [*JA, *Q(0), *TP, SALE("Elefante", 0), SFX("tada", 0), A("PIPO", "saltitos", 0), CARA("TOTO", "risa", 0)],
            2: [*JA, *Q(0, 1), *TP, SOM("Pingüino", 2.7, 0), SFX("whoosh", 0), A("TOTO", "saltitos", 0), CARA("TOTO", "risa", 0), A("PIPO", "carcajada", 1), CARA("PIPO", "risa", 1), CARA("TOTO", "verguenza", 1)],
            3: [*JA, *Q(0), *TP, SALE("Pingüino", 0), SFX("tada", 0), A("PIPO", "saltitos", 0), CARA("TOTO", "sorpresa", 0)],
            4: [*JA, *Q(0, 1), *TP, SOM("Caracol", 3.6, 0), SFX("suspenso", 0), A("TOTO", "temblar", 0), CARA("TOTO", "miedo", 0), A("PIPO", "estirarse", 1)],
            5: [*JA, *Q(0, 1), *TP, SALE("Caracol", 0, y=CH), SFX("plop", 0), SFX("boing", 1), CARA("TOTO", "sorpresa", 0), A("PIPO", "carcajada", 1), CARA("PIPO", "risa", 1), CARA("TOTO", "risa", 1)]},
        texto=[(0, "¿QUIÉN ES?", "oro"), (2, "¡ELEFANTE!", "celeste"), (3, "¿UNA PERA?", "oro"), (5, "¡PINGÜINO!", "verde"), (6, "¿UN MONSTRUO?", "rojo"), (8, "¡CARACOL!", "verde")]),

    128: dict(id="regalo_salta", titulo="¿Qué hay en este REGALO? 🎁 ¡Se mueve!", s=[
        ("room", ["🎁"], "TOTO PIPO", [L("TOTO", "¡El regalo saltó!"), L("PIPO", "¿Qué hay adentro?")]),
        ("room", ["🎁"], "TOTO PIPO", [L("TOTO", "¡Una pelota!"), L("PIPO", "¡Las pelotas no hacen ruido!")]),
        ("room", ["👀"], "TOTO PIPO", [L("TOTO", "¡Aaay! ¡Tiene OJOS!"), L("PIPO", "¡Y manitos azules!")]),
        ("room", ["🦖"], "TOTO PIPO G:Rugi", [L("PIPO", "¡Es Rugi, el dinosaurio!"), L("TOTO", "¿Y mi regalo?"), L("PIPO", "¡Él es el regalo!")])],
        st={0: [*CS, *Q(0, 1), *TP, G("gift27", (0.95, -2.9), 1.15, 0, brinca=[(0, 3), (1, 1)]), SFX("choque", 0), A("TOTO", "saltar_alto", 0), CARA("TOTO", "sorpresa", 0), A("PIPO", "ladear", 1)],
            1: [*CS, *Q(0, 1), *TP, G("gift27", (0.95, -2.9), 1.15, 0, brinca=[(1, 3)]), SFX("boing", 0), SFX("cascabeles", 1), A("TOTO", "saltitos", 0), CARA("TOTO", "risa", 0, 0), CARA("TOTO", "sorpresa", 1), A("PIPO", "mirar_camara", 1)],
            2: [PP((0.75, -0.6, 0.9), 0, 0.0, 0.55, z=1.05), *CS, *Q(0, 1), *TP, G("gift27_ojos", (0.95, -2.9), 1.45, 0), SFX("crac", 0), SFX("suspenso", 1), A("TOTO", "temblar", 0), CARA("TOTO", "miedo", 0), CARA("PIPO", "sorpresa", 0), A("PIPO", "senalar", 1)],
            3: [PP((0.75, 0.6, 1.0), 0, 0.0, 0.5, z=1.0), PC("PIPO", 0, 0.5, 1.0, z=1.3), PC("TOTO", 1, 0.0, 1.0, z=1.4), PC("PIPO", 2, 0.0, 1.0, z=1.15), *CS, *Q(0, 1, 2), *_cast(("TOTO", (-0.2, -0.8)), ("PIPO", (1.56, -0.5))), SALE("Rugi", 0, x=0.75, y=-1.5), G("gift27_open", (0.75, 0.9), 1.9, 0, solido=False), SFX("tada", 0), SFX("error", 1), A("G:Rugi", "saltitos", 0), A("PIPO", "saltitos", 0), CARA("TOTO", "sorpresa", 0, 0), CARA("TOTO", "triste", 1, 1), A("G:Rugi", "brazos_arriba", 2), CARA("TOTO", "risa", 2), A("PIPO", "carcajada", 2), CARA("PIPO", "risa", 2)]},
        texto=[(0, "¡SALTÓ!", "rojo"), (1, "¿QUÉ HAY?", "oro"), (2, "¿UNA PELOTA?", "celeste"), (4, "¡OJOS!", "rojo"), (6, "¡RUGI!", "verde"), (7, "¿Y MI REGALO?", "oro")]),

    129: dict(id="color_lula", titulo="¿Qué siente LULA? ☁ Adivina por el color", s=[
        ("meadow", ["⛈"], "TOTO LULA:angry PIPO", [L("TOTO", "¡Uy! ¡Lula cambió de color!"), L("LULA", "¡Grrr! ¡Estoy muy… GRRR!")]),
        ("meadow", ["😠"], "TOTO LULA:angry PIPO", [L("PIPO", "¡Está ENOJADA!"), L("TOTO", "¡Sopla, Lula! ¡Fuuu!")]),
        ("meadow", ["🌧"], "TOTO LULA:sad PIPO", [L("LULA", "¡Buaaa! ¡Plic, ploc!"), L("PIPO", "¡Ahora está TRISTE!")]),
        ("meadow", ["🤗"], "TOTO LULA:sad PIPO", [L("TOTO", "¡Yo sé qué hacer!")]),
        ("meadow", ["🌈"], "TOTO LULA:happy PIPO", [L("LULA", "¡Un abrazo! ¡Qué rico!"), L("PIPO", "¡Está FELIZ!"), L("TOTO", "¡Y yo… estoy mojado!")])],
        st={0: [PP((0.75, 0.6, 1.0), 0, 0.0, 1.0, z=1.0), PC("LULA", 1, 0.25, 1.0, z=1.5), *JA, *Q(0, 1), *TP, *_cast(("LULA", (0.75, 0.6))), _LU, SFX("temblor", 0), A("TOTO", "saltar_alto", 0), CARA("TOTO", "sorpresa", 0, 1), CARA("PIPO", "sorpresa", 0, 1), A("LULA", "temblar", 1), CARA("LULA", "enojo", 0, 1)],
            1: [PC("LULA", 0, 0.45, 1.0, z=1.5), *JA, *Q(0, 1), *TP, *_cast(("LULA", (0.75, 0.6))), _LU, CARA("LULA", "enojo", 0, 1), CARA("TOTO", "sorpresa", 0, 0), CARA("PIPO", "triste", 1), SFX("grunido", 0), SFX("soplido", 1), A("PIPO", "senalar", 0, hacia="LULA"), A("TOTO", "soplar", 1), CARA("TOTO", "sorpresa", 1)],
            2: [PC("LULA", 0, 0.5, 1.0, z=1.5), PP((1.2, -1.6, 0.6), 1, 0.45, 1.0, z=1.15), *JA, *Q(0, 1), *TP, *_cast(("LULA", (0.75, 0.6))), _LU, GOTAS(0, n=40, sube=0.5), SFX("llanto", 0), CARA("TOTO", "sorpresa", 0), CARA("PIPO", "triste", 0, 0), A("PIPO", "ladear", 1)],
            3: [*JA, *Q(0), *TP, *_cast(("LULA", (0.75, 0.6))), _LU, GOTAS(0, n=40, sube=0.5), SFX("idea", 0), A("TOTO", "saltar_alto", 0), CARA("TOTO", "risa", 0)],
            4: [PP((1.2, -1.6, 0.6), 1, 0.1, 0.9, z=1.15), *JA, *Q(0, 1, 2), *TP, WALK("LULA", (0.55, -0.5), 0, alto=0.75, libre=True, ya=True), SFX("abrazo", 0), SFX("brillito", 1), dict(mode="sparkle", who="LULA", frm=0), A("LULA", "balancearse", 0), CARA("TOTO", "risa", 0), A("PIPO", "saltitos", 1), SFX("splash", 2), A("PIPO", "carcajada", 2), CARA("PIPO", "risa", 2)]},
        texto=[(0, "¿QUÉ SIENTE?", "oro"), (2, "¡ENOJO!", "rojo"), (4, "¿Y AHORA?", "oro"), (5, "¡TRISTEZA!", "celeste"), (7, "¡UN ABRAZO!", "rosa"), (8, "¡FELIZ!", "verde")]),

    130: dict(id="quien_comio_pizza", titulo="¿Quién se comió la PIZZA? 🍕 Encuéntralo", s=[
        ("plaza", ["🍕"], "TOTO PIPO ZUMBI", [L("TOTO", "¡Mi pizza! ¡Mírenla!"), L("PIPO", "¡Qué rico huele!")]),
        ("plaza", ["❓"], "TOTO PIPO ZUMBI", [L("TOTO", "¡Aaay! ¡Desapareció!"), L("PIPO", "¿Quién se la comió?")]),
        ("plaza", ["🐝"], "TOTO PIPO ZUMBI", [L("TOTO", "¿Fuiste tú, Zumbi?"), L("ZUMBI", "¡Zzzno! ¡Yo como miel!")]),
        ("plaza", ["🌳"], "TOTO PIPO ZUMBI", [L("PIPO", "¡El arbusto hace ñam, ñam!")]),
        ("plaza", ["🦖"], "TOTO PIPO G:Rorro", [L("G:Rorro", "¡Perdón! ¡Estaba riquísima!"), L("TOTO", "¡Rorro! ¿Toda, toda?"), L("PIPO", "¡Guardó un pedacito para ti!")])],
        st={0: [PP((0.72, -1.0, 0.8), 0, 0.5, z=1.08), *PZ, *Q(0, 1), *TP, *_cast(("ZUMBI", (1.0, 0.9))), G("pizza39", (0.95, -2.9), 1.05, 0), WALK("ZUMBI", (1.0, 0.9), 0, alto=1.7, libre=True, ya=True), GIRO("ZUMBI", 0, 1, ang=0), SFX("tada", 0), SFX("olfateo", 1), A("TOTO", "saltitos", 0), CARA("TOTO", "risa", 0), A("PIPO", "saltitos", 1)],
            1: [*PZ, *Q(0, 1), *TP, *_cast(("ZUMBI", (1.0, 0.9))), WALK("ZUMBI", (1.0, 0.9), 0, alto=1.7, libre=True, ya=True), GIRO("ZUMBI", 0, 1, ang=0), SFX("plop", 0), SFX("duda", 1), A("TOTO", "saltar_alto", 0), CARA("TOTO", "grito", 0, 0), CARA("TOTO", "triste", 1), CARA("PIPO", "sorpresa", 0)],
            2: [*PZ, *Q(0, 1), *TP, *_cast(("ZUMBI", (0.75, 0.5))), WALK("ZUMBI", (0.75, 0.5), 0, alto=1.2, libre=True, ya=True), GIRO("ZUMBI", 0, 0, ang=0), SFX("whoosh", 0), A("TOTO", "senalar", 0, hacia="ZUMBI"), A("ZUMBI", "girar", 1)],
            3: [*PZ, *Q(0), *TP, *_cast(("ZUMBI", (1.0, 0.9))), G("bush28", (0.95, -2.9), 0.9, 0, brinca=[(0, 3)]), WALK("ZUMBI", (1.0, 0.9), 0, alto=1.7, libre=True, ya=True), GIRO("ZUMBI", 0, 0, ang=0), SFX("nam", 0), SFX("hojas", 0, at="fin"), A("PIPO", "senalar", 0), CARA("TOTO", "sorpresa", 0)],
            4: [PC("TOTO", 1, 0.3, 1.0, z=1.5), *PZ, *Q(0, 1, 2), *TP, SALE("Rorro", 0, y=CH), SFX("plop", 0), SFX("barriga", 1), A("G:Rorro", "saltitos", 0), CARA("TOTO", "sorpresa", 0, 1), A("TOTO", "saltar_alto", 1), CARA("TOTO", "risa", 2), A("PIPO", "carcajada", 2), CARA("PIPO", "risa", 2), SFX("nam2", 2, at="fin")]},
        texto=[(0, "¡PIZZA!", "oro"), (2, "¿Y LA PIZZA?", "rojo"), (4, "¿ZUMBI?", "oro"), (6, "¡ÑAM, ÑAM!", "verde"), (7, "¡RORRO!", "rojo"), (8, "¿TODA?", "oro")]),

    131: dict(id="cuenta_dinos", titulo="¿Cuántos DINOSAURIOS hay? 🦖 ¡Cuenta rápido!", s=[
        ("valle_dinos", ["🦖"], "TOTO PIPO", [L("TOTO", "¡Cuenta los dinosaurios!")]),
        ("valle_dinos", ["1"], "TOTO PIPO G:Rorro", [L("TOTO", "¡Uno! ¡Rorro!")]),
        ("valle_dinos", ["2"], "TOTO G:Rorro G:Rugi", [L("TOTO", "¡Dos! ¡Rugi!")]),
        ("valle_dinos", ["3"], "TOTO G:Rorro G:Rugi G:Braquiosaurio", [L("TOTO", "¡Tres! ¡Uno larguísimo!"), L("TOTO", "¡Hay TRES dinosaurios!")]),
        ("valle_dinos", ["4"], "TOTO PIPO", [L("PIPO", "¡Nooo! ¡Falta uno!"), L("TOTO", "¿Dónde? ¡No lo veo!")]),
        ("valle_dinos", ["4"], "TOTO PIPO", [L("PIPO", "¡Yo también soy dinosaurio!"), L("TOTO", "¡CUATRO! ¡Uy, uy, uy!")])],
        st={0: [*VA, *Q(0), *TP, SFX("paso_gigante", 0), A("TOTO", "saltar_alto", 0), A("PIPO", "saltitos", 0)],
            1: [*VA, *Q(0), *TP, SALE("Rorro", 0, x=0.75, y=-3.0), SFX("plop", 0), SFX("ding", 0, at="fin"), A("TOTO", "saltitos", 0), A("G:Rorro", "saltitos", 0)],
            2: [*VA, *Q(0), *_cast(("TOTO", (-0.2, -0.8))), SALE("Rorro", 0, x=0.75, y=-3.0), SALE("Rugi", 0, x=1.28, y=-1.0), SFX("plop2", 0), SFX("ding", 0, at="fin"), A("TOTO", "saltitos", 0), A("G:Rugi", "saltar_alto", 0)],
            3: [PC("TOTO", 1, 0.0, 1.0, z=1.5), *VA, *Q(0, 1), *_cast(("TOTO", (-0.2, -0.8))), SALE("Rorro", 0, x=0.75, y=-3.0), SALE("Rugi", 0, x=1.28, y=-1.0), SALE("Braquiosaurio", 0, x=0.75, y=5.0), SFX("paso_gigante", 0), SFX("tada", 1), CARA("TOTO", "sorpresa", 0, 0), A("TOTO", "saltar_alto", 1), CARA("TOTO", "risa", 1)],
            4: [*VA, *Q(0, 1), *TP, SFX("error", 0), SFX("duda", 1), A("PIPO", "saltar_alto", 0), A("TOTO", "girar", 1), CARA("TOTO", "sorpresa", 0)],
            5: [*VA, *Q(0, 1), *TP, SFX("tada", 0), SFX("boing", 1), A("PIPO", "brazos_arriba", 0), dict(mode="sparkle", who="PIPO", frm=0), CARA("PIPO", "risa", 0), CARA("TOTO", "sorpresa", 0), A("TOTO", "saltar_alto", 1), A("PIPO", "saltitos", 1)]},
        texto=[(0, "¡CUENTA!", "oro"), (1, "1", "celeste"), (2, "2", "verde"), (3, "3", "rosa"), (4, "¿TRES?", "oro"), (5, "¡FALTA UNO!", "rojo"), (7, "¡BOMBOLÍN!", "verde"), (8, "¡4!", "oro")]),

    132: dict(id="sonido_animal", titulo="¿Qué animal hace ese SONIDO? 🔊 Adivina", s=[
        ("meadow", ["🐔"], "TOTO PIPO", [L("TOTO", "¿Oyeron? ¡Hay alguien ahí!"), L("PIPO", "¡Escucha otra vez!")]),
        ("meadow", ["🐔"], "TOTO PIPO G:Gallina", [L("PIPO", "¡Es una gallina!")]),
        ("meadow", ["🐫"], "TOTO PIPO", [L("TOTO", "¡Ese es un tractor!"), L("PIPO", "¡Los tractores no tienen pelo!")]),
        ("meadow", ["🐫"], "TOTO PIPO G:Camilo", [L("PIPO", "¡Es un camello!")]),
        ("meadow", ["😴"], "TOTO PIPO ZUMBI", [L("TOTO", "¡Este es un OSO!"), L("PIPO", "¡Shhh! ¡Mira bien!")]),
        ("meadow", ["🐝"], "TOTO PIPO ZUMBI", [L("TOTO", "¡Es Zumbi, que ronca!"), L("ZUMBI", "¿Zzz…? ¡Zzzyo no ronco!")])],
        st={0: [*JA, *Q(0, 1), *TP, _ARB, SFX("gallina", 0), SFX("gallina", 1, at="fin"), A("TOTO", "saltar_alto", 0), CARA("TOTO", "sorpresa", 0), A("PIPO", "ladear", 1)],
            1: [*JA, *Q(0), *TP, SALE("Gallina", 0, y=CH), SFX("tada", 0), A("PIPO", "saltitos", 0), A("G:Gallina", "saltitos", 0), CARA("TOTO", "risa", 0)],
            2: [*JA, *Q(0, 1), *TP, _ARB, SFX("camello", 0), SFX("camello2", 1, at="fin"), A("TOTO", "saltitos", 0), A("PIPO", "carcajada", 1), CARA("PIPO", "risa", 1), CARA("TOTO", "verguenza", 1)],
            3: [*JA, *Q(0), *TP, SALE("Camilo", 0, y=3.0), SFX("tada", 0), A("PIPO", "saltitos", 0), CARA("TOTO", "sorpresa", 0)],
            4: [*JA, *Q(0, 1), *TP, *_cast(("ZUMBI", (0.75, 3.0))), _ARB, WALK("ZUMBI", (0.75, 3.0), 0, alto=0.1, libre=True, ya=True), SFX("ronquido", 0), SFX("ronquido", 1, at="fin"), A("TOTO", "temblar", 0), CARA("TOTO", "miedo", 0), A("PIPO", "estirarse", 1)],
            5: [PP((0.6, -0.4, 0.9), 0, 0.4, 1.0, z=1.15), *JA, *Q(0, 1), *TP, *_cast(("ZUMBI", (0.75, -0.2))), WALK("ZUMBI", (0.75, -0.2), 0, alto=0.9, libre=True, ya=True), A("ZUMBI", "dormir", 0, hasta=0), SFX("ronquido", 0), SFX("boing", 1), A("ZUMBI", "girar", 1), CARA("TOTO", "risa", 0), A("PIPO", "carcajada", 1), CARA("PIPO", "risa", 1)]},
        texto=[(0, "¿QUÉ SUENA?", "oro"), (2, "¡GALLINA!", "verde"), (3, "¿UN TRACTOR?", "rojo"), (5, "¡CAMELLO!", "verde"), (6, "¿UN OSO?", "rojo"), (8, "¡ZUMBI!", "oro")]),

    133: dict(id="curita", titulo="¡Ay, me LASTIMÉ! 🩹 Canción de la curita para niños", cancion=dict(id="curita", desde=0.9, corte=(23.3, 23.3), aire=0.0, fin=34.5, mapa=[
        [(0, 0, 3), (0, 3, 5)], [(1, 0, 4)], [(2, 0, 2), (2, 2, 5)], [(3, 0, 3), (3, 3, 5)], [(4, 0, 3), (4, 3, 5)], [(5, 0, 6)], [(6, 0, 4)], [(7, 0, 2), (7, 2, 4)], [(8, 0, 5)], [(9, 0, 4)], [(10, 0, 5)], [(11, 0, 3), (11, 3, 5)]]), s=[
        ("plaza", ["🩹"], "TOTO PIPO", [L("ALL", "¡Ay, ay, ay!"), L("ALL", "¡Me lastimé!")]),
        ("plaza", ["🩹"], "TOTO PIPO", [L("ALL", "¡Mi curita me pondré!")]),
        ("plaza", ["💨"], "TOTO PIPO", [L("ALL", "¡Sopla, sopla!"), L("ALL", "¡Fu, fu, fu!")]),
        ("plaza", ["👍"], "TOTO PIPO", [L("ALL", "¡Ya no duele!"), L("ALL", "¡Sopla tú!")]),
        ("plaza", ["🛝"], "TOTO PIPO", [L("ALL", "¡Fiu, fiu, fiu!"), L("ALL", "¡Qué tobogán!")]),
        ("plaza", ["💥"], "TOTO PIPO", [L("ALL", "¡Pum!, la panza fue a parar.")]),
        ("plaza", ["🩹"], "TOTO PIPO", [L("ALL", "La curita es amarilla:")]),
        ("plaza", ["✨"], "TOTO PIPO", [L("ALL", "¡Pega, pega!"), L("ALL", "¡Cómo brilla!")]),
        ("plaza", ["🩹"], "TOTO PIPO", [L("ALL", "¡Ay, ay, ay, me lastimé!")]),
        ("plaza", ["🩹"], "TOTO PIPO", [L("ALL", "¡Mi curita me pondré!")]),
        ("plaza", ["💨"], "TOTO PIPO", [L("ALL", "¡Sopla, sopla: fu, fu, fu!")]),
        ("plaza", ["🎉"], "TOTO PIPO", [L("ALL", "¡Ya no duele!"), L("ALL", "¡Sopla tú!")])],
        st={0: [*PZ, *Q(0, 1), *TP, _vuela("ball", 0, [dict(obj=(-1.2, -0.4, 3.4)), dict(obj=(0.6, -0.4, 2.8)), dict(who="PIPO", dy=0.17), dict(obj=(0.5, -1.2, 0.5))], 1, 0.13, gira=540), SFX("boing", 0), A("PIPO", "caer", 1), CARA("PIPO", "miedo", 0), CARA("TOTO", "sorpresa", 0)],
            1: [PC("PIPO", 0, 0.5, z=1.5), *PZ, *Q(0), *TP, _vuela("curita37_rosa", 0, [dict(obj=(0.75, -0.9, 3.0)), dict(obj=(0.75, -0.9, 1.1)), dict(who="PIPO", dy=0.21)], 1, 0.08, gira=360), CARA("PIPO", "triste", 0), SFX("whoosh", 0), SFX("plop", 0, at="fin"), A("TOTO", "saltitos", 0)],
            2: [*PZ, *Q(0, 1), *TP, _ROSA, *[A("TOTO", "soplar", 1, palabra=n) for n in (0, 1, 2)], *[dict(mode="rafaga", who="TOTO", frm=1, lado=1, chico=True, palabra=n) for n in (0, 1, 2)], CARA("TOTO", "sorpresa", 0), CARA("PIPO", "risa", 0), A("PIPO", "balancearse", 0), SFX("soplido", 1)],
            3: [PC("PIPO", 0, 0.0, z=1.5), *PZ, *Q(1), *TP, _ROSA, A("PIPO", "saltar_alto", 0), *BL("palmas", "TOTO", "PIPO", f=1), CARA("TOTO", "risa", 0), CARA("PIPO", "risa", 0)],
            4: [*PZ, CAM("tobogan", 0, fija=True, todo=True), CAM("tobogan", 1, fija=True, todo=True), *_cast(("TOTO", (-8.0, 8.0)), ("PIPO", (-3.4, 3.4))), _ROSA, JUEGO("tobogan", "TOTO", 0, ya=True, para=1), SFX("deslizar", 0), CARA("TOTO", "risa", 0), A("PIPO", "brazos_arriba", 0)],
            5: [*PZ, *Q(0), *TP, _ROSA, A("TOTO", "caer", 0), CARA("TOTO", "miedo", 0), CARA("PIPO", "sorpresa", 0), SFX("choque", 0)],
            6: [PC("TOTO", 0, 0.5, z=1.35), *PZ, *Q(0), *TP, _ROSA, _vuela("curita37_amarilla", 0, [dict(obj=(0.75, -0.9, 3.0)), dict(obj=(0.8, -0.9, 1.1)), dict(who="TOTO", dy=0.13)], 1, 0.08, gira=360), CARA("TOTO", "sorpresa", 0), SFX("whoosh", 0), SFX("plop", 0, at="fin"), A("PIPO", "senalar", 0, hacia="TOTO")],
            7: [PC("TOTO", 1, 0.0, z=1.35), *PZ, *Q(0), *TP, _ROSA, _AMA, CARA("TOTO", "risa", 0), A("TOTO", "saltitos", 0), dict(mode="sparkle", who="TOTO", frm=1), SFX("brillito", 1), A("PIPO", "aplaudir", 0)],
            8: [*PZ, *Q(0), *TP, _ROSA, _AMA, *BL("meneo", "TOTO", "PIPO"), CARA("TOTO", "risa", 0), CARA("PIPO", "risa", 0)],
            9: [PC("TOTO", 0, 0.5, z=1.35), *PZ, *Q(0), *TP, _ROSA, _AMA, *BL("paso", "TOTO", "PIPO"), CARA("TOTO", "risa", 0), CARA("PIPO", "risa", 0), SFX("brillito", 0)],
            10: [*PZ, *Q(0), *TP, _ROSA, _AMA, *[x for w, l in (("TOTO", 1), ("PIPO", -1)) for n in (2, 3, 4) for x in (A(w, "soplar", 0, palabra=n), dict(mode="rafaga", who=w, frm=0, lado=l, chico=True, palabra=n))], CARA("TOTO", "sorpresa", 0), CARA("PIPO", "sorpresa", 0), SFX("soplido", 0)],
            11: [*PZ, *Q(0, 1), *TP, _ROSA, _AMA, *BL("ola", "PIPO", "TOTO", d=0.5), A("TOTO", "saltar_alto", 1), A("PIPO", "saltar_alto", 1), CARA("TOTO", "risa", 0), CARA("PIPO", "risa", 0), SFX("tada", 1)]},
        texto=[(0, "¡AY, AY, AY!", "rojo"), (2, "¡MI CURITA!", "rosa"), (4, "¡FU, FU, FU!", "celeste"), (5, "¡YA NO DUELE!", "verde"), (7, "¡FIUUU!", "oro"), (9, "¡PUM!", "rojo"), (10, "¡AMARILLA!", "oro"), (12, "¡BRILLA!", "oro"), (13, "¡AY, AY, AY!", "rojo"), (14, "¡MI CURITA!", "rosa"), (15, "¡FU, FU, FU!", "celeste"), (17, "¡SOPLA TÚ!", "verde")]),

    134: dict(id="corona_reyes", titulo="¿De quién es esta CORONA? 👑 Reyes Magos", s=[
        ("desierto", ["👑"], "TOTO PIPO ZUMBI", [L("TOTO", "¡Uy! ¡Una corona gigante!"), L("PIPO", "¿De quién será?")]),
        ("desierto", ["👑"], "TOTO PIPO ZUMBI", [L("TOTO", "¡Es mía! ¡Soy el rey!"), L("ZUMBI", "¡Zzzno! ¡No te entra!")]),
        ("desierto", ["🐫"], "TOTO PIPO", [L("PIPO", "¡Alguien viene a buscarla!"), L("TOTO", "¡Tiene capa y barba!")]),
        ("desierto", ["👑"], "TOTO PIPO G:Melchor", [L("PIPO", "¡Es un Rey Mago!"), L("TOTO", "¿Me trajo un regalo?"), L("PIPO", "¡Solo si duermes, Toto!")])],
        st={0: [PP((0.72, -1.0, 0.8), 0, 0.5, z=1.08), *DE, *Q(0, 1), *TP, *_cast(("ZUMBI", (1.0, 0.9))), G("corona39", (0.95, -2.9), 0.75, 0), WALK("ZUMBI", (1.0, 0.9), 0, alto=1.7, libre=True, ya=True), GIRO("ZUMBI", 0, 0, ang=0), SFX("brillito", 0), SFX("suspenso", 1), A("TOTO", "saltar_alto", 0), CARA("TOTO", "sorpresa", 0), A("PIPO", "ladear", 1)],
            1: [*DE, *Q(0, 1), *TP, *_cast(("ZUMBI", (1.0, 0.9))), ON("corona39", "TOTO", 0, at=(0.0, 0.02), w=0.55, mano=False), WALK("ZUMBI", (1.0, 0.9), 0, alto=1.7, libre=True, ya=True), GIRO("ZUMBI", 0, 0, ang=0), SFX("tada", 0), SFX("error", 1), A("TOTO", "saltitos", 0), CARA("TOTO", "risa", 0, 0), CARA("TOTO", "verguenza", 1), A("ZUMBI", "girar", 1), A("PIPO", "carcajada", 1), CARA("PIPO", "risa", 1)],
            2: [PP((0.75, 0.6, 1.0), 0, 0.0, 1.0, z=1.0), PP((0.75, 0.6, 1.0), 1, 0.0, 1.0, z=1.0), *DE, *Q(0, 1), *TP, SOM("Melchor", 3.6, 0), SFX("cascabeles", 0), SFX("suspenso", 1), A("PIPO", "senalar", 0), CARA("PIPO", "sorpresa", 0), A("TOTO", "estirarse", 1), CARA("TOTO", "sorpresa", 0)],
            3: [PC("TOTO", 1, 0.0, 1.0, z=1.5), *DE, *Q(0, 1, 2), *TP, SALE("Melchor", 0), SFX("tada", 0), SFX("duda", 1), A("PIPO", "saltitos", 0), CARA("TOTO", "sorpresa", 0, 0), A("TOTO", "saltitos", 1), CARA("TOTO", "risa", 1), A("TOTO", "dormir", 2), SFX("ronquido", 2, at="fin"), CARA("PIPO", "risa", 2)]},
        texto=[(0, "¿DE QUIÉN ES?", "oro"), (2, "¡SOY EL REY!", "rojo"), (3, "¡NOOO!", "rojo"), (5, "¿QUIÉN ES?", "oro"), (6, "¡UN REY MAGO!", "verde"), (7, "¿MI REGALO?", "oro"), (8, "¡A DORMIR!", "celeste")]),
}


_JUNTOS = ("sombra_gigante", "dino_o_no", "sombra_animales", "sonido_animal")


def _planos(c):
    """Encuadre vertical (2/1): cada frase empieza con el plano que muestra a todos enteros (centro 0,75) y pasa a la cara del que habla;
    lo que el guion ya pide con PC o PP se respeta y se completa lo que falta. Así nadie queda cortado ni hay planos largos."""
    for si, (_, _, elenco, frases) in enumerate(c["s"]):
        st = c["st"][si]
        # el que aparece (SALE o volando) ya está en su lugar en el primer cuadro: si «llega», empuja a los demás fuera del cuadro
        st += _cast(*[(x["who"], tuple(x["to"])) for x in st if x.get("mode") == "walk" and x.get("ya") and x["frm"] == 0])
        inv = "G:" in elenco   # con un invitado en el medio nadie entra entero de cerca: plano abierto
        if inv and c["id"] in _JUNTOS:  # el invitado ocupa el medio: Toto y Bombolín, un paso atrás y más juntos, así entran los dos
            st[:] = [x for x in st if x not in TP] + _cast(("TOTO", (-0.1, 0.2)), ("PIPO", (1.56, 0.3)))
        for i, fr in enumerate(frases):
            quien, texto = fr[0], fr[1]
            ya = sorted((x["desde"], x["fin"]) for x in st if x.get("mode") == "cam" and x.get("corte") and x["frm"] == i)
            if not ya and len(texto.split()) >= 4 and quien in ("TOTO", "PIPO", "ZUMBI"):
                st.insert(0, PC(quien, i, 0.5, 1.0, z=1.6))
                ya = [(0.5, 1.0)]
            if inv and not any(x.get("mode") == "cam" and x.get("corte") and x["frm"] == i for x in st[1:]) and quien in ("TOTO", "PIPO"):
                st[:] = [x for x in st if not (x.get("mode") == "cam" and x.get("corte") and x["frm"] == i)]
                st.insert(0, PP((0.75, 0.6, 1.0), i, 0.0, 1.0, z=1.0))
                continue
            a = 0.0
            for d, h in ya + [(1.0, 1.0)]:
                if d - a > 0.08:
                    st.insert(0, PP((0.75, 0.6, 1.0), i, a, d, z=1.0))
                a = max(a, h)


for _c in CORTOS4.values():
    if _c["id"] not in ("ruido_grrr", "curita"):  # ese ya estaba bien encuadrado
        _planos(_c)

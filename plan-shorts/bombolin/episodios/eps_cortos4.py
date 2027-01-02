"""Shorts del 4 al 10/1/2027 (tanda 4): adivinanzas con dinosaurios. Una sombra, un ruido o un huevo; tres pistas y la respuesta al final.
Dato: «¿De quién es esta sombra?» se vio el 108 % (29/12). Las sombras salen de herramientas/siluetas.py."""
from eps_cortos import A, BL, BO, CARA, F, G, L, PC, PP, SFX, TH, WALK, _cast

VA, DE = TH("valle_dinos"), TH("desierto")
TP = _cast(("TOTO", (-0.2, -0.8)), ("PIPO", (1.72, -0.6)))
SOM = lambda n, alto, f, h=None, x=0.75, y=1.5: G("sil_" + n, (x, y), alto, f, hasta=h)  # noqa: E731
SALE = lambda n, f, x=0.75, y=1.2: WALK("G:" + n, (x, y), f, ya=True, libre=True)  # noqa: E731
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
            1: [*VA, *Q(0), *TP, SALE("Braquiosaurio", 0), SFX("tada", 0), CARA("TOTO", "risa", 0), A("PIPO", "saltitos", 0)],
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
        st={0: [PP((0.75, 0.9, 0.9), 0, 0.5, z=1.6), *VA, *Q(0, 1), *TP, G("egg28", (0.75, 1.3), 2.1, 0), SFX("temblor", 0), A("TOTO", "saltar_alto", 0), CARA("TOTO", "sorpresa", 0), A("PIPO", "ladear", 1)],
            1: [PC("TOTO", 0, 0.0, 0.8), PC("PIPO", 1, 0.5), *VA, *Q(0, 1), *TP, G("egg28", (0.75, 1.3), 2.1, 0), SFX("boing", 0), A("TOTO", "saltitos", 0), CARA("TOTO", "risa", 0), A("PIPO", "estirarse", 1)],
            2: [PP((0.75, 0.9, 0.9), 0, 0.0, 0.6, z=1.6), PC("TOTO", 1, 0.2), *VA, *Q(0, 1), *TP, G("egg28_crack", (0.75, 1.3), 2.1, 0), SFX("crac", 0), SFX("suspenso", 1), CARA("PIPO", "sorpresa", 0), A("TOTO", "temblar", 1), CARA("TOTO", "sorpresa", 0)],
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
            3: [PC("TOTO", 1, 0.0, 0.6), *VA, *Q(0, 1, 2, 3), *_cast(("TOTO", (-0.2, -1.0)), ("PIPO", (1.72, -0.9)), ("G:Rosaura", (0.8, 2.4))), SFX("paso_gigante", 0), CARA("TOTO", "sorpresa", 0), A("TOTO", "saltitos", 1), CARA("PIPO", "risa", 1), CARA("TOTO", "miedo", 2), CARA("PIPO", "miedo", 2), A("TOTO", "temblar", 3), A("PIPO", "saltar_alto", 3)]},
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
            3: [*VA, *Q(0), *TP, SALE("Jirafa", 0), SFX("boing", 0), A("PIPO", "carcajada", 0), CARA("PIPO", "risa", 0), CARA("TOTO", "verguenza", 0)],
            4: [PC("TOTO", 1, 0.3, z=1.35), *VA, *Q(0, 1), *TP, SOM("Gallina", 3.0, 0), SFX("suspenso", 0), A("TOTO", "saltar_alto", 1), A("PIPO", "ladear", 1)],
            5: [*VA, *Q(0, 1), *TP, SALE("Gallina", 0, y=CH), SFX("gallina", 0), SFX("gallina", 1, at="fin"), CARA("TOTO", "sorpresa", 0), A("TOTO", "saltar_alto", 0), A("G:Gallina", "saltitos", 0), A("PIPO", "carcajada", 1), CARA("PIPO", "risa", 1), CARA("TOTO", "risa", 1)]},
        texto=[(0, "¿DINO O NO?", "oro"), (2, "¡SÍ!", "verde"), (3, "¿DINO O NO?", "oro"), (4, "¡JIRAFA!", "rojo"), (5, "¿DINO O NO?", "oro"), (7, "¡GALLINA!", "verde")]),
}


def _planos(c):
    """Encuadre vertical (2/1): cada frase empieza con el plano que muestra a todos enteros (centro 0,75) y pasa a la cara del que habla;
    lo que el guion ya pide con PC o PP se respeta y se completa lo que falta. Así nadie queda cortado ni hay planos largos."""
    for si, (_, _, _, frases) in enumerate(c["s"]):
        st = c["st"][si]
        for i, fr in enumerate(frases):
            quien, texto = fr[0], fr[1]
            ya = sorted((x["desde"], x["fin"]) for x in st if x.get("mode") == "cam" and x.get("corte") and x["frm"] == i)
            if not ya and len(texto.split()) >= 4 and quien in ("TOTO", "PIPO", "ZUMBI"):
                st.insert(0, PC(quien, i, 0.5, 1.0, z=1.6))
                ya = [(0.5, 1.0)]
            a = 0.0
            for d, h in ya + [(1.0, 1.0)]:
                if d - a > 0.08:
                    st.insert(0, PP((0.75, 0.6, 1.0), i, a, d, z=1.0))
                a = max(a, h)


for _c in CORTOS4.values():
    if _c["id"] != "ruido_grrr":  # ese ya estaba bien encuadrado
        _planos(_c)

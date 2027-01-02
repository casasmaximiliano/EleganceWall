"""Día 32 (viernes 1/1, 17:00): «El bebé T-REX no comparte su HELADO» — historia 100 % original, cantada encima de la acción.
Título: «El bebé T-REX no comparte su HELADO 🍦 | Dinosaurios para niños | Bombolín y sus amigos».

Subnicho: compartir y pedir ayuda. Rorro, el bebé T-Rex, tiene el último helado de la playa: cinco sabores. ¡Es MÍO!, dice.
Pero sus bracitos son tan cortitos que no le llegan a la boca, y no deja que nadie se lo sostenga (tiene miedo de que se lo
coman). En cada intento se le cae un sabor… y cae en la cabeza de un amigo. Cuenta regresiva: 5, 4, 3, 2, 1. Los amigos le
DEVUELVEN el helado tres veces (Zumbi del mar, Lula del aire, Bombolín de la cabeza): por eso, al final, confía y pide ayuda.
PRUEBA (REGLAS, 28/12): la canción cuenta la historia mientras pasa la acción; no hay número musical aparte.
Escenarios: playa (puesto de helados, orilla, castillo), plaza (subibaja, tobogán) y valle (volcán, nido). Objetos: 3d/objetos36.py.
Canción: canciones/miohelado (twist infantil, 132 bpm); escenas cantadas en cancion_miohelado.py.
"""
from eps_26_nuevo import A, CAM, CARA, G, GIRO, L, MU, ON, POSE, SFX, WALK, _cast, _vuela  # noqa: F401
from juegos import JUEGO, tob_pt  # noqa: F401
from vivos import OBJ

RR, RS = "G:Rorro", "G:Rosaura"
C = "miohelado"
_Y = [MU, dict(mode="theme", name="playa")]
_P = [MU, dict(mode="theme", name="plaza")]
_V = [MU, dict(mode="theme", name="valle_dinos")]
_T = [MU, dict(mode="theme", name="valle_tarde"), dict(mode="luz", nivel="atardecer", frm=0, at="escena")]
AB = lambda v, *f, **k: [CAM(v, i, fija=True, abierto=True, **k) for i in f]  # noqa: E731
CER = lambda v, w, *f, z=1.5: [CAM(v, i, fija=True, abierto=True, sigue=w, zoom=z) for i in f]  # noqa: E731
CORRE = lambda w, a, f, **k: WALK(w, a, f, correr=True, **k)  # noqa: E731
VUELA = lambda w, a, f, z=1.2, **k: WALK(w, a, f, alto=z, libre=True, **k)  # noqa: E731
TODOS = lambda que, f, *ws, **k: [A(w, que, f, **k) for w in ws]  # noqa: E731
CARAS = lambda emo, a, b, *ws: [CARA(w, emo, a, b) for w in ws]  # noqa: E731


def HEL(n, frm=0, hasta=None, who=RR, at=(0.52, 0.72), w=0.52, **k):
    """El helado de n sabores en las manitos de Rorro: del lado hacia el que mira, y se tambalea."""
    return ON(f"helado36_{n}", who, frm, hasta, at=at, w=w * (0.82 if n == 0 else 1), **{"anchor": "bottom", "mano": False, "detras": False, "fijo": True, "adelante": True, "tambalea": 3.0, "magia": True, **k})


def GORRO(who, col, frm=0, hasta=None):
    at, w = dict(TOTO=((0.0, 0.10), 0.50), ZUMBI=((0.0, 0.10), 0.50), PIPO=((0.0, 0.05), 0.60), LULA=((0.0, 0.10), 0.34), ABU=((0.05, 0.12), 0.34)).get(who, ((0.0, 0.03), 0.62))
    return ON(f"gorro36_{col}", who, frm, hasta, at=at, w=w, mano=False, detras=False, fijo=True, magia=True)


CHARCOS = lambda f: [G(f"charco36_{c}", at, h, f, solido=False, magia=True) for c, at, h in (("rosa", (-2.0, -1.7), 0.32), ("azul", (1.9, -1.9), 0.30), ("amarilla", (3.9, -0.9), 0.34), ("verde", (-3.9, -0.9), 0.32))]  # noqa: E731
CHUP = lambda f, **k: SFX("nam", f, **k)  # noqa: E731

S32 = [
    # 0 · GANCHO cantado: ¡Mío, mío! No le llegan los bracitos, salta y… ¡plof! en la cabeza de Toto
    ("SONGCLIP", C, 3.35, 22.7, "ESCENAS_MIOHELADO"),
    ("meadow", ["🍓"], f"TOTO ZUMBI PIPO {RR}", [
        L("TOTO", "¡Uy, uy, uy! ¡Se me congela la cabeza!"),
        L("ZUMBI", "¡Zzzí! ¡Tienes un gorro de fresa!"),
        L("TOTO", "¿Fresa? ¡Quiero probar! ¡Mmm… no llego!"),
        L("PIPO", "¡Ja, ja! ¡Estira la lengua, Toto!"),
        L(RR, "¡Ese gorro era MÍO!")]),
    # 2 · el último helado de la playa
    ("meadow", ["🍦"], f"PIPO ABU TOTO LULA:happy {RR}", [
        L("PIPO", "¡Abu! ¡Cuatro helados, por favor!"),
        L("ABU", "¡Ay, mi cielo! ¡No queda ninguno!"),
        L("TOTO", "¿NINGUNO? ¡Uy, uy, uy!"),
        L("ABU", "El de Rorro es el ÚLTIMO."),
        L("ALL", "¿El ÚLTIMO?"),
        L(RR, "¡Mío, mío, mío!")]),
    # 3 · ¿me das un poquito?
    ("meadow", ["🙅"], f"{RR} PIPO ZUMBI LULA:happy", [
        L("PIPO", "Rorro… ¿me das un poquito?"),
        L(RR, "¡NO! ¡Es mío!"),
        L("ZUMBI", "¡Zzzí! ¿Una lamidita chiquitita?"),
        L(RR, "¡Ni una! ¡Cuatro sabores para mí!"),
        L("LULA", "¿Y por qué no lo comes?"),
        L(RR, "¡Ya voy! ¡Miren! ¡Aaaaah…!"),
        L(RR, "¡Casi! ¡Casi! ¡Casi, casi!")]),
    # 4 · la ola (Zumbi se lo devuelve)
    ("meadow", ["🌊"], f"{RR} TOTO ZUMBI PIPO", [
        L(RR, "¡Lo planto aquí, como una palmera!"),
        L(RR, "¡Y ahora abro la boca graaande!"),
        L("TOTO", "¡Cuidado! ¡Viene una ola!"),
        L("ALL", "¡SPLAAASH!"),
        L("PIPO", "¡El mar se lleva el helado!"),
        L(RR, "¡Nooo! ¡Vuelve, helado!"),
        L("ZUMBI", "¡Zzzum! ¡Lo pesqué! ¡Toma, es tuyo!"),
        L(RR, "¡MÍO!")]),
    ("SONGCLIP", C, 23.3, 44.6, "ESCENAS_MIOHELADO"),
    # 6 · Zumbi de carreras
    ("meadow", ["🏎"], "ZUMBI PIPO TOTO LULA:happy", [
        L("ZUMBI", "¡Zzzay! ¡Qué frío! ¿Qué me cayó?"),
        L("PIPO", "¡Tienes un casco de menta!"),
        L("ZUMBI", "¡Soy Zumbi de carreras! ¡Zzzuuum!"),
        L("TOTO", "¡Cuidado con el poste!"),
        L("ZUMBI", "¡Zzzuy! ¡El casco sí que funciona!"),
        L("LULA", "¡Ja, ja! ¿Y dónde está Rorro?")]),
    # 7 · el arbusto con helado
    ("meadow", ["🌳"], f"{RR} PIPO TOTO ZUMBI", [
        L("PIPO", "¡Rorro! ¿Dónde te escondiste?"),
        L("TOTO", "¡Yo solo veo un arbusto… con helado!"),
        L("PIPO", "¿Tú lo ves? ¡Señala con el dedo!"),
        L(RR, "¡Aquí no hay nadie! ¡Soy un arbolito!"),
        L("ZUMBI", "¡Zzzí! ¡Un arbolito de tres sabores!"),
        L("ALL", "¡Te encontramos!"),
        L(RR, "¡Ay! ¡A correr!")]),
    # 8 · el inspector de helados
    ("meadow", ["🎩"], f"TOTO {RR} PIPO LULA:happy", [
        L("TOTO", "¡Ejem! ¡Soy el inspector de helados!"),
        L(RR, "¿El inspector de helados?"),
        L("TOTO", "¡Sí! ¡Tengo que probar tres sabores!"),
        L(RR, "¡Un momento! ¡El inspector tiene cuernitos!"),
        L("TOTO", "¡Uy! ¡Son… mis antenas!"),
        L(RR, "¡Y se le cayó el sombrero!"),
        L("TOTO", "¡Uy, uy, uy! ¡Hola, soy Toto!"),
        L(RR, "¡Ja, ja! ¡No! ¡Es mío!")]),
    # 9 · la catapulta (Lula se lo devuelve)
    ("meadow", ["🚀"], f"{RR} TOTO LULA:happy PIPO", [
        L(RR, "¡Tengo una idea! ¡El subibaja!"),
        L(RR, "¡Pongo el helado de aquel lado!"),
        L("LULA", "¿Y así sube hasta tu boca?"),
        L("TOTO", "¡Yo te ayudo! ¡Me siento aquí!"),
        L("ALL", "¡NOOO, TOTO!"),
        L("PIPO", "¡Voló! ¡Más alto que las casitas!"),
        L(RR, "¡Mi helado! ¡Que alguien lo atrape!"),
        L("LULA", "¡Lo tengo! ¡Toma, Rorro, es tuyo!"),
        L(RR, "¡Mío, mío, mío!")]),
    ("SONGCLIP", C, 47.0, 66.1, "ESCENAS_MIOHELADO"),
    # 11 · llueve helado de cielo
    ("meadow", ["🌧"], "LULA:calm PIPO TOTO ZUMBI", [
        L("LULA", "¡Ay! ¡Qué frío en mi pancita!"),
        L("PIPO", "¡Lula se comió el sabor azul!"),
        L("LULA", "Creo que… voy a… ¡llover!"),
        L("TOTO", "¡Llueve helado! ¡Abran la boca!"),
        L("ZUMBI", "¡Una gotita para mí! ¡Zzzñam!"),
        L("PIPO", "¡Y una gotita para ti!"),
        L("ALL", "¡Mmmmm! ¡Qué rico!")]),
    # 12 · uno tú, uno yo
    ("meadow", ["😋"], f"TOTO ZUMBI PIPO {RR}", [
        L(RR, "¿Rico? ¿A qué sabe?"),
        L("TOTO", "¡A nube! ¡Ven a probar!"),
        L(RR, "¡No! ¡Yo tengo dos sabores!"),
        L("ZUMBI", "¡Prueba mi casco, Toto! ¡Zzzí!"),
        L("TOTO", "¡Slurp! ¡Menta! ¡Ahora prueba mi gorro!"),
        L("PIPO", "¡Uno tú, uno yo! ¡Qué divertido!"),
        L(RR, "¡Bah! ¡Me voy con mi mamá!")]),
    ("SONGCLIP", C, 3.35, 11.1, "ESCENAS_MIOHELADO_VALLE"),
    # 14 · qué calor
    ("meadow", ["🌋"], f"TOTO PIPO ZUMBI LULA:happy {RR}", [
        L("TOTO", "¡Uf! ¡Qué calor hace aquí!"),
        L("PIPO", "¡Es el volcán! ¡Echa humo!"),
        L("ZUMBI", "Plic, plic… ¡Zzzí! ¿Qué gotea?"),
        L("LULA", "¡Es el helado de Rorro!"),
        L(RR, "¡Ay, no! ¡Se hace agüita!"),
        L("PIPO", "¡Rápido, amigos! ¡Hay que enfriarlo!")]),
    # 15 · todos soplan
    ("meadow", ["💨"], f"{RR} LULA:happy ZUMBI TOTO PIPO", [
        L("LULA", "¡Yo le hago sombra!"),
        L("ZUMBI", "¡Yo, vientito! ¡Zzzuuum!"),
        L("PIPO", "¡Sopla tú también! ¡Fuuu, fuuu!"),
        L(RR, "¿Me… me están ayudando?"),
        L("TOTO", "¡Y yo soplo más fuerte! ¡FUUUUU!"),
        L(RR, "¡Se cae! ¡Se cae! ¡Se caeee!")]),
    ("SONGCLIP", C, 66.8, 77.1, "ESCENAS_MIOHELADO_CALOR"),
    # 17 · techo de mango
    ("meadow", ["🥭"], f"ABU TOTO {RR} PIPO", [
        L("ABU", "¡Uf! ¡Por fin los alcancé!"),
        L("TOTO", "¡Abu! ¡Tienes un techo de mango!"),
        L("ABU", "¡Mmm! ¡Qué rico está mi techo!"),
        L("ABU", "¿Y a ti, Rorro? ¿Cuál te gustó?"),
        L(RR, "Ninguno. ¡No probé NINGUNO!"),
        L("ALL", "¿NINGUNO?"),
        L(RR, "¡Mis bracitos no me llegan!")]),
    # 18 · adivina el sabor
    ("meadow", ["🍓"], f"ABU PIPO TOTO ZUMBI {RR}", [
        L("ABU", "¡Adivina, adivina! ¿Qué sabor es?"),
        L("ABU", "Es rojita y tiene pequitas…"),
        L("ALL", "¡FRESA!"),
        L("ABU", "¡Muy bien! Y es verde y fresquita…"),
        L("ALL", "¡MENTA!"),
        L("ZUMBI", "¡Zzzí! ¿Y el que le queda a Rorro?"),
        L("ALL", "¡CHOCOLATE!")]),
    # 19 · «te lo vas a comer»
    ("meadow", ["😟"], f"{RR} PIPO TOTO LULA:calm", [
        L("PIPO", "¡Yo te lo sostengo! ¡Es fácil!"),
        L(RR, "¡No! ¡Te lo vas a comer!"),
        L("PIPO", "¿Yo? ¡Claro que no!"),
        L(RR, "Es el último que me queda."),
        L(RR, "¡Yo puedo solito! ¡Ya verán!")]),
    # 20 · intento uno: la cola
    ("meadow", ["🌀"], f"{RR} TOTO ZUMBI PIPO", [
        L(RR, "¡Lo sostengo con la cola!"),
        L(RR, "¡Y ahora… lo alcanzo! ¡Ñam!"),
        L("ZUMBI", "¡Zzzí! ¡Persigue su propia cola!"),
        L(RR, "¡Casi! ¡Casi! ¡Más rápido!"),
        L("TOTO", "¡Me mareo de solo mirarlo!"),
        L(RR, "¡Uuuy! ¡Todo da vueltas!")]),
    # 21 · intento dos: el unicornio (Bombolín se lo devuelve)
    ("meadow", ["🦄"], f"{RR} PIPO TOTO ZUMBI", [
        L(RR, "¡Lo tiro alto y abro la boca!"),
        L("ALL", "¡Uno… dos… y… TRES!"),
        L(RR, "¡Allá va! ¡Aaaaah…!"),
        L("ZUMBI", "¡PLOF! ¡Zzzuy! ¡En la cabeza!"),
        L("TOTO", "¡Ja, ja! ¡Un T-REX unicornio!"),
        L(RR, "¿Dónde está? ¡No lo veo!"),
        L("PIPO", "¡Quieto, Rorro! ¡Yo te lo saco!")]),
    # 22 · se lo devolvieron tres veces
    ("meadow", ["💛"], f"PIPO {RR} ZUMBI LULA:calm TOTO", [
        L("PIPO", "¡Listo! Toma. Es tuyo."),
        L(RR, "¿No… no te lo comiste?"),
        L("PIPO", "No, Rorro. Es tuyo."),
        L(RR, "Zumbi lo sacó del mar…"),
        L(RR, "Lula lo atrapó en el aire…"),
        L(RR, "¿Por qué me ayudan siempre?"),
        L("LULA", "¡Porque somos tus amigos!")]),
    # 23 · mamá tampoco llega
    ("meadow", ["🦖"], f"{RS} {RR} TOTO PIPO", [
        L(RS, "¡ROOOAAAR! ¡Hola, mi chiquito!"),
        L("TOTO", "¡AAAH! Ah… ¡hola, señora!"),
        L(RR, "Mamá, mis bracitos no llegan."),
        L(RS, "¡Los míos tampoco! ¡Mira!"),
        L("PIPO", "¡Ja, ja! ¡Qué chiquititos!"),
        L(RR, "¿Y cómo comes helado, mamá?"),
        L(RS, "¡Con amigos, mi amor!")]),
    ("SONGCLIP", C, 83.5, 91.8, "ESCENAS_MIOHELADO"),
    # 25 · cómo cuesta pedir ayuda
    ("meadow", ["🫣"], f"{RR} TOTO PIPO ZUMBI", [
        L(RR, "Ejem… Toto… yo… este…"),
        L("TOTO", "¿Te duele la panza?"),
        L(RR, "¡No! Quiero… ayu… ayu…"),
        L("ZUMBI", "¡Zzzí! ¿Un achís? ¡Salud!"),
        L(RR, "¡No! Quiero… ayu…"),
        L("PIPO", "¡Respira, Rorro! ¡Tú puedes!"),
        L(RR, "¡AYUDA! ¿Me ayudan, por favor?"),
        L("ALL", "¡SÍÍÍ!")]),
    # 26 · ¡el primer bocado!
    ("meadow", ["🍫"], f"{RR} PIPO TOTO ZUMBI LULA:happy", [
        L("PIPO", "¡Yo lo sostengo! ¡Tú abre la boca!"),
        L(RR, "¿Así? ¡Aaaaah!"),
        L("ZUMBI", "¡Un poquito más arriba! ¡Zzzí!"),
        L("ALL", "¡Uno… dos… y… TRES!"),
        L(RR, "¡MMMMM! ¡CHOCOLATE!"),
        L(RR, "¡Es lo más rico del mundo!")]),
    # 27 · ¡es NUESTRO!
    ("meadow", ["🤝"], f"{RR} TOTO PIPO ZUMBI", [
        L("TOTO", "¡Bravo, Rorro! ¡Por fin lo probaste!"),
        L(RR, "¿Y tú, Toto? ¿No quieres?"),
        L("TOTO", "Sí… pero es tuyo."),
        L(RR, "Mmm… ¡No! ¡No es mío!"),
        L("PIPO", "¿No?"),
        L(RR, "¡Es NUESTRO! ¡Te toca, Toto!"),
        L("TOTO", "¡ÑAAAM! ¡Chocolatísimo!")]),
    ("SONGCLIP", C, 92.5, 111.6, "ESCENAS_MIOHELADO"),
    # 29 · se acabó… y no pasa nada
    ("meadow", ["😄"], f"{RR} ZUMBI LULA:happy TOTO PIPO", [
        L("ZUMBI", "¡Zzzuy! ¡Se acabó el helado!"),
        L("LULA", "¿Estás triste, Rorro?"),
        L(RR, "¡No! ¡Tengo la panza de chocolate!"),
        L("TOTO", "¿Y alguien me saca el gorro?"),
        L("ALL", "¡ÑAM, ÑAM, ÑAM!"),
        L("TOTO", "¡Ja, ja, ja! ¡Cosquillas! ¡Cosquillas!")]),
    # 30 · la sorpresa gigante
    ("meadow", ["🍨"], f"ABU PIPO {RR} {RS}", [
        L("ABU", "¡Sorpresa! ¡Hice uno GIGANTE!"),
        L("PIPO", "¡Es más alto que Abu!"),
        L(RS, "¡Qué rico! ¡Pero yo no llego!"),
        L(RR, "¡Te ayudamos, mamá! ¡Todos juntos!"),
        L("PIPO", "¡Ayúdanos tú! ¡Brazos arriba!"),
        L("ALL", "¡Uno… dos… y… TRES!"),
        L(RS, "¡SLUUURP!")]),
    # 31 · un sabor para cada uno
    ("meadow", ["🌈"], f"{RS} TOTO PIPO ZUMBI LULA:happy ABU {RR}", [
        L(RS, "¡Mmmmm! ¡ROOOAAAR!"),
        L("TOTO", "¡Cuidado! ¡Llueven sabores!"),
        L("ALL", "¡PLOF, PLOF, PLOF!"),
        L("PIPO", "¡Todos tenemos gorro!"),
        L(RR, "¡Y este es MÍO!"),
        L("TOTO", "¡Uy, uy, uy! ¿Otra vez?"),
        L(RR, "¡Mío… y TUYO! ¡Prueba!")]),
    ("SONGCLIP", C, 103.3, 111.6, "ESCENAS_MIOHELADO_FIN"),
    # 33 · hasta la próxima
    ("meadow", ["🌇"], f"{RR} TOTO PIPO ABU LULA:calm ZUMBI", [
        L("LULA", "El sol ya se va a dormir."),
        L(RR, "¡Juntos, mis bracitos son larguitos!"),
        L("PIPO", "¡Dilo con nosotros! ¡Un, dos, tres…"),
        L("ALL", "¡A descubrir otra vez!"),
        L("ABU", "¿Y quién limpia todo esto?"),
        L("TOTO", "¡Nosotros! ¡A lengüetazos!"),
        L("PIPO", "¡Suscríbanse para otra aventura!")]),
]

BUS, BUSR = (1.2, 1.6), (1.2, 2.5)              # el arbusto donde se esconde Rorro (y él, detrás)
IZQS, DERS = (4.55, 1.95), (8.05, 1.95)         # puntas del subibaja
PUE = (-7.5, 3.9)                               # delante del puesto de helados

STAGE32 = {
    1: [*_Y, *AB("castillo", 0, 3), *CER("castillo", "TOTO", 1, 2, z=1.5), *CER("general", RR, 4, z=1.5), GORRO("TOTO", "rosa"), HEL(4),
        *_cast(("TOTO", (4.4, 0.9)), ("ZUMBI", (6.0, 1.3)), ("PIPO", (3.0, 1.4)), (RR, (1.6, -0.6))),
        A("TOTO", "temblar", 0, hz=9, amp=0.6), CARA("TOTO", "sorpresa", 0), A("ZUMBI", "girar", 1), A("TOTO", "saltar_alto", 2), SFX("boing", 2), CARA("PIPO", "risa", 3), A("PIPO", "saltitos", 3),
        A(RR, "saltar_alto", 4), CARA(RR, "sorpresa", 4), CORRE(RR, (-3.0, -0.6), 4, delay=0.8)],
    2: [*_Y, *AB("helados", 0, 1, 2, 3, 4), *CER("general", RR, 5, z=1.9), GORRO("TOTO", "rosa"), HEL(4),
        *_cast(("ABU", (-8.0, 4.6)), ("PIPO", (-7.2, 3.0)), ("TOTO", (-6.2, 3.4)), ("LULA", (-5.6, 5.2)), (RR, (-2.0, 1.2))),
        A("PIPO", "brazos_arriba", 0), A("ABU", "brazos_arriba", 1), CARA("TOTO", "miedo", 2), A("TOTO", "saltar_alto", 2), A("ABU", "senalar", 3, hacia=RR),
        *CARAS("sorpresa", 4, 4, "PIPO", "TOTO"), *TODOS("saltar_alto", 4, "PIPO", "TOTO"), SFX("suspenso", 4), *[GIRO(w, 4, 5, hacia=RR) for w in ("PIPO", "TOTO", "ABU")], A(RR, "saltitos", 5)],
    3: [*_Y, *AB("general", 0, 2, 4), *CER("general", RR, 1, 3, 5, 6, z=1.6), HEL(4), *_cast((RR, (0.2, -0.2)), ("PIPO", (-2.0, 0.0)), ("ZUMBI", (2.4, 0.4)), ("LULA", (3.6, 1.6))),
        WALK("PIPO", (-1.3, -0.1), 0), CORRE(RR, (1.0, -0.6), 1), CARA(RR, "miedo", 1), VUELA("ZUMBI", (2.3, -0.2), 2, 0.9), CORRE(RR, (-0.4, -0.4), 3), A("LULA", "senalar", 4, hacia=RR),
        A(RR, "mirar_camara", 5), A(RR, "estirarse", 5), A(RR, "saltitos", 6), SFX("boing", 6), SFX("boing", 6, at="mitad"), CARA("PIPO", "sorpresa", 6)],
    4: [*_Y, *AB("orilla", 0, 2, 3, 4, 5, 6), *CER("orilla", RR, 1, 7, z=1.35), HEL(4, 0, 0), GORRO("TOTO", "rosa"), G("helado36_4", (2.2, 6.0), 1.5, 1, 3, magia=True, solido=False),
        *_cast((RR, (0.35, 6.2)), ("TOTO", (-1.5, 6.4)), ("ZUMBI", (3.2, 6.6)), ("PIPO", (-1.4, 8.4))),
        A(RR, "agacharse", 0, delay=0.8), A(RR, "mirar_camara", 1), A(RR, "estirarse", 1), A("TOTO", "senalar", 2, hacia="derecha"), CARA("TOTO", "miedo", 2), SFX("suspenso", 2),
        *[dict(mode="chapuzon", at=(x, y), frm=3, dt=d, de="agua", fuerza=f) for x, y, d, f in ((2.2, 6.4, 0.1, 3.0), (0.9, 7.2, 0.0, 2.4), (-0.4, 7.6, 0.08, 2.2), (3.2, 7.4, 0.05, 2.4))], SFX("splash", 3), *TODOS("saltar_alto", 3, RR, "TOTO", "PIPO"), *CARAS("sorpresa", 3, 3, "TOTO", "PIPO"), *CARAS("triste", 4, 5, "TOTO", "PIPO"), CARA(RR, "miedo", 3, 5),
        *[dict(mode="cuerpo", who=w, como="mojado", frm=3, dt=0.5, hasta=5) for w in (RR,)],
        _vuela("helado36_4", 4, [dict(obj=(2.3, 6.4, 0.4)), dict(obj=(3.0, 8.8, 0.3)), dict(obj=(3.6, 10.4, 0.3))], 2, 0.16),
        A("PIPO", "senalar", 4, hacia="derecha"), A(RR, "saltar_alto", 5), VUELA("ZUMBI", (3.5, 9.8), 5, 0.6), HEL(4, 6, 6, who="ZUMBI", at=(0.0, 1.95), w=0.36, tambalea=6.0), VUELA("ZUMBI", (1.6, 6.6), 6, 1.0), SFX("tada", 6),
        HEL(4, 7), A(RR, "saltitos", 7), CARA(RR, "risa", 7)],
    6: [*_P, *CER("general", "ZUMBI", 0, 1, z=1.7), *AB("columpio", 2, 3, 4), *CER("general", "LULA", 5, z=1.4), GORRO("ZUMBI", "verde"), GORRO("TOTO", "rosa"),
        *_cast(("ZUMBI", (0.4, 0.4)), ("PIPO", (-1.2, 1.2)), ("TOTO", (1.3, 1.4)), ("LULA", (5.0, 3.4))),
        A("ZUMBI", "temblar", 0), CARA("ZUMBI", "sorpresa", 0), A("PIPO", "senalar", 1, hacia="ZUMBI"), CORRE("ZUMBI", (3.2, 3.4), 2, alto=1.2, libre=True), SFX("whoosh", 2), CARA("ZUMBI", "risa", 2),
        A("TOTO", "saltar_alto", 3), CARA("TOTO", "miedo", 3), SFX("crash", 3, at="fin"), A("ZUMBI", "girar", 4), SFX("boing", 4), CARA("LULA", "risa", 5), A("LULA", "girar", 5)],
    7: [*_P, *AB("general", 0, 1, 5, 6), *CER("general", RR, 2, 3, z=1.5), *CER("general", "ZUMBI", 4, z=1.35), G("bush28", BUS, 0.95, 0, solido=False, mostrar=True), HEL(3), GORRO("ZUMBI", "verde"), GORRO("TOTO", "rosa"),
        *_cast((RR, BUSR), ("PIPO", (-2.6, 0.4)), ("TOTO", (-0.9, 0.2)), ("ZUMBI", (3.4, 0.8))),
        A("PIPO", "girar", 0), A("TOTO", "senalar", 1, hacia="bush28"), A("PIPO", "mirar_camara", 2), A("PIPO", "senalar", 2, hacia="bush28"), A(RR, "balancearse", 3), SFX("hojas", 3), A("ZUMBI", "girar", 4),
        *TODOS("saltar_alto", 5, "PIPO", "TOTO", "ZUMBI"), SFX("tada", 5), A(RR, "saltar_alto", 5), CARA(RR, "sorpresa", 5), CORRE(RR, (5.4, 1.6), 6), SFX("whoosh", 6)],
    8: [*_P, *AB("general", 0, 5, 7), *CER("general", "TOTO", 1, 2, 4, 6, z=1.5), *CER("general", RR, 3, z=1.5), HEL(3), ON("sombrero34", "TOTO", 0, 4, at=(0.0, 0.02), w=0.95, mano=False, magia=True),
        _vuela("sombrero34", 5, [dict(who="TOTO", dy=-0.05), dict(who="TOTO", dx=0.05, dy=-0.16), dict(who="TOTO", dx=0.10, dy=0.12)], 1, 0.085, gira=200), GORRO("TOTO", "rosa", 5),
        *_cast(("TOTO", (-2.0, -0.2)), (RR, (1.6, -0.2)), ("PIPO", (-5.4, 0.4)), ("LULA", (4.0, 1.0))),
        WALK("TOTO", (-1.1, -0.3), 0), A(RR, "balancearse", 1), A("TOTO", "saltitos", 2), A(RR, "senalar", 3, hacia="TOTO"), CARA("PIPO", "risa", 3), CARA("TOTO", "verguenza", 4, 6), A("TOTO", "temblar", 4),
        SFX("plop", 5), A("TOTO", "saltar_alto", 6), CARA(RR, "risa", 7), CORRE(RR, (3.4, -0.4), 7)],
    9: [*_P, *AB("subibaja", 0, 2, 3, 4), *CER("subibaja", RR, 1, 8, z=1.35), *AB("general", 5, 6), *AB("subibaja", 7), HEL(3, 0, 0), _vuela("helado36_3", 1, [dict(obj=(4.6, 1.9, 1.05)), dict(obj=(4.6, 1.9, 1.05))], 3, 0.24, gira=0), GORRO("TOTO", "rosa"),
        *_cast((RR, (4.6, 0.9)), ("TOTO", (9.6, 1.0)), ("LULA", (6.2, 3.8)), ("PIPO", (2.4, 0.9))), JUEGO("subibaja_der", "TOTO", 4, hasta=9),
        A(RR, "saltitos", 0), WALK(RR, (3.5, 1.1), 1), A("LULA", "senalar", 2, hacia="derecha"), *CARAS("miedo", 4, 6, RR), *TODOS("saltar_alto", 4, RR, "PIPO"), SFX("boing", 4), SFX("whoosh", 4, at="mitad"),
        _vuela("helado36_3", 4, [dict(obj=(4.6, 1.9, 0.6)), dict(obj=(5.0, 1.9, 3.2)), dict(obj=(5.4, 2.1, 6.0))], 1, 0.17, gira=90, demora=0.7),
        _vuela("helado36_3", 5, [(0.72, 0.16), (0.62, 0.05), (0.52, 0.10), (0.46, 0.2)], 2, 0.13, gira=300), A("PIPO", "senalar", 5, hacia="cielo"), CORRE(RR, (5.2, 0.6), 6),
        HEL(3, 7, 7, who="LULA", at=(0.0, 0.10), w=0.24, tambalea=5.0), VUELA("LULA", (6.6, 1.6), 7, -0.5), SFX("tada", 7), HEL(3, 8), A(RR, "saltitos", 8), CARA(RR, "risa", 8)],
    11: [*_P, *AB("general", 0, 3, 6), *CER("general", "LULA", 1, 2, z=1.4), *CER("general", "ZUMBI", 4, z=1.6), *CER("general", "PIPO", 5, z=1.6), GORRO("ZUMBI", "verde"), GORRO("TOTO", "rosa"),
         *_cast(("LULA", (0.0, 1.4)), ("PIPO", (-1.6, 0.0)), ("TOTO", (0.2, -0.4)), ("ZUMBI", (2.0, 0.0))), VUELA("LULA", (0.2, 1.4), 0, 1.6), A("LULA", "temblar", 0), A("PIPO", "senalar", 1, hacia="LULA"),
         A("LULA", "estirarse", 2), SFX("suspenso", 2), CARA("LULA", "verguenza", 0, 2), dict(sp="bola36_azul", em="•", mode="rain", sabores=True, n=26, frm=3, hasta=6), *CARAS("sorpresa", 3, 5, "PIPO", "TOTO", "ZUMBI"), SFX("plop", 3), A("TOTO", "saltar_alto", 3), CHUP(4), A("ZUMBI", "girar", 4), A("PIPO", "mirar_camara", 5),
         *TODOS("saltar_alto", 6, "PIPO", "TOTO", "ZUMBI"), *CARAS("risa", 6, 6, "PIPO", "TOTO", "ZUMBI"), CHUP(6)],
    12: [*_P, *AB("general", 0, 3, 5, 6), *CER("general", "TOTO", 1, 4, z=1.5), *CER("general", RR, 2, z=1.6), HEL(2), GORRO("ZUMBI", "verde"), GORRO("TOTO", "rosa"),
         *_cast((RR, (4.4, 0.6)), ("TOTO", (-0.6, -0.2)), ("ZUMBI", (2.6, 0.2)), ("PIPO", (-3.5, 0.2))),
         WALK(RR, (3.4, 0.2), 0), A("TOTO", "saltitos", 1), WALK(RR, (4.2, 0.4), 2), VUELA("ZUMBI", (1.7, -0.1), 3, 0.3), A("TOTO", "saltitos", 4), CHUP(4), CARA("TOTO", "risa", 4), A("PIPO", "aplaudir", 5), CARA("ZUMBI", "risa", 5), CHUP(5),
         CARA(RR, "triste", 5), CORRE(RR, (6.4, 1.4), 6), SFX("whoosh", 6)],
    14: [*_V, *AB("general", 0, 1, 5), *CER("general", "LULA", 3, z=1.35), *CER("general", RR, 2, 4, z=1.7), HEL(2, 0, 5), GORRO("ZUMBI", "verde"), GORRO("TOTO", "rosa"), dict(sp="drop", em="•", mode="drip", who=RR, frm=2),
         *_cast(("TOTO", (-2.6, -0.2)), ("PIPO", (-1.0, 0.2)), ("ZUMBI", (3.0, 0.4)), ("LULA", (4.4, 1.4)), (RR, (1.2, -0.4))),
         A("TOTO", "agacharse", 0), A("PIPO", "senalar", 1, hacia="cielo"), SFX("trueno", 1), A("ZUMBI", "senalar", 2, hacia=RR), SFX("plop", 2), SFX("plop", 2, at="mitad"), A("LULA", "senalar", 3, hacia=RR), CARA(RR, "miedo", 4), A(RR, "temblar", 4), SFX("plop", 4),
         A("PIPO", "brazos_arriba", 5), CORRE("PIPO", (-0.2, -0.2), 5)],
    15: [*_V, *AB("general", 0, 2, 4), *CER("general", "ZUMBI", 1, z=1.35), *CER("general", RR, 3, 5, z=1.6), HEL(2, 0, 4), HEL(2, 5, 5, tambalea=11.0), GORRO("ZUMBI", "verde"), GORRO("TOTO", "rosa"),
         *_cast((RR, (0.6, -0.4)), ("LULA", (2.4, 1.0)), ("ZUMBI", (2.6, -0.2)), ("TOTO", (-3.4, 0.0)), ("PIPO", (-1.4, 0.0))), VUELA("LULA", (0.8, 0.8), 0, 1.9), VUELA("ZUMBI", (2.1, -0.4), 1, 0.7), A("ZUMBI", "saltitos", 1), SFX("whoosh", 1),
         A("PIPO", "mirar_camara", 2), A("PIPO", "estirarse", 2), dict(mode="rafaga", who="PIPO", frm=2, lado=1, chico=True), CARA(RR, "sorpresa", 3), WALK("TOTO", (-2.4, -0.4), 3), A("TOTO", "estirarse", 4), dict(mode="rafaga", who="TOTO", frm=4, lado=1, chico=False), SFX("whoosh", 4),
         CARA(RR, "miedo", 5), CORRE(RR, (1.4, -0.6), 5), A(RR, "caer", 5, delay=1.4), SFX("suspenso", 5)],
    17: [*_V, *AB("general", 0, 1, 3, 5), *CER("general", "ABU", 2, z=1.4), *CER("general", RR, 4, 6, z=1.6), HEL(1), GORRO("ABU", "amarilla"), GORRO("TOTO", "rosa"), *_cast(("ABU", (-5.6, 0.2)), ("TOTO", (-0.6, 0.4)), (RR, (1.6, -0.2)), ("PIPO", (3.4, 0.2))),
         WALK("ABU", (-2.4, -0.2), 0), A("TOTO", "senalar", 1, hacia="ABU"), CHUP(2), CARA("ABU", "risa", 2), A("ABU", "balancearse", 2), WALK("ABU", (-1.9, -0.3), 3), A(RR, "agacharse", 4), CARA(RR, "triste", 4), *CARAS("sorpresa", 5, 5, "TOTO", "PIPO", "ABU"),
         *TODOS("saltar_alto", 5, "TOTO", "PIPO"), A(RR, "mirar_camara", 6), A(RR, "estirarse", 6)],
    18: [*_V, *AB("general", 0, 1, 2, 3, 4, 6), *CER("general", RR, 5, z=1.6), HEL(1), GORRO("ABU", "amarilla"), GORRO("TOTO", "rosa"), GORRO("ZUMBI", "verde"),
         *_cast(("ABU", (-3.2, 0.0)), ("PIPO", (-1.0, 0.0)), ("TOTO", (0.8, 0.2)), ("ZUMBI", (2.6, 0.2)), (RR, (4.2, 0.2))), A("ABU", "mirar_camara", 0), A("ABU", "mirar_camara", 1),
         G("strawberry", (-1.9, -1.4), 0.7, 2, 2, magia=True, solido=False, mostrar=True), G("bola36_rosa", (-0.6, -1.6), 0.6, 2, 2, magia=True, solido=False, mostrar=True), G("hoja34", (-1.9, -1.4), 0.7, 4, 4, magia=True, solido=False, mostrar=True),
         G("bola36_verde", (-0.6, -1.6), 0.6, 4, 4, magia=True, solido=False, mostrar=True), G("bola36_choco", (-1.0, -1.6), 0.9, 6, 6, magia=True, solido=False, mostrar=True), SFX("ding", 2), A("PIPO", "saltar_alto", 2), A("TOTO", "saltar_alto", 2), A("ABU", "mirar_camara", 3), A("ZUMBI", "saltar_alto", 4), A("PIPO", "saltar_alto", 4), SFX("ding", 4),
         A("ZUMBI", "senalar", 5, hacia=RR), SFX("tada", 6), *TODOS("saltar_alto", 6, "PIPO", "TOTO", "ZUMBI")],
    19: [*_V, *AB("general", 0, 2), *CER("general", RR, 1, 3, z=1.6), *AB("general", 4), HEL(1), GORRO("TOTO", "rosa"), *_cast((RR, (0.6, -0.2)), ("PIPO", (-1.8, 0.0)), ("TOTO", (-3.8, 0.4)), ("LULA", (3.0, 1.0))),
         WALK("PIPO", (-1.0, -0.2), 0), A("PIPO", "alcanzar", 0), WALK(RR, (1.6, -0.3), 1), CARA(RR, "miedo", 1), A("PIPO", "saltar_alto", 2), CARA("PIPO", "sorpresa", 2), CARA(RR, "triste", 3), A(RR, "agacharse", 3), A(RR, "saltar_alto", 4), CORRE(RR, (4.0, 0.0), 4)],
    20: [*_V, *AB("general", 0, 2, 4), *CER("general", RR, 1, 3, 5, z=1.7), HEL(1, 0, 0), ON("helado36_1", RR, 1, 5, at=(0.62, 0.80), w=0.5, anchor="bottom", magia=True, mano=False, cola=True, fijo=True, tambalea=5.0), GORRO("TOTO", "rosa"), GORRO("ZUMBI", "verde"),
         *_cast((RR, (0.6, -0.4)), ("TOTO", (-1.9, -0.1)), ("ZUMBI", (3.0, 0.2)), ("PIPO", (-4.0, 0.3))), GIRO(RR, 0, 5, hacia="TOTO"), A(RR, "girar", 1, delay=1.2), SFX("whoosh", 1), A(RR, "girar", 2), A("ZUMBI", "girar", 2), A(RR, "girar", 3), A(RR, "girar", 3, delay=1.1), SFX("whoosh", 3), SFX("whoosh", 3, at="mitad"), CARA(RR, "risa", 3),
         A("TOTO", "balancearse", 4), CARA("TOTO", "miedo", 4), A(RR, "girar", 4), A(RR, "balancearse", 5), CARA(RR, "sorpresa", 5), SFX("boing", 5)],
    21: [*_V, *AB("general", 0, 1, 2, 5, 6), *CER("general", RR, 3, 4, z=1.5), HEL(1, 0, 1), GORRO("TOTO", "rosa"), GORRO("ZUMBI", "verde"), *_cast((RR, (0.4, -0.4)), ("PIPO", (-1.8, 0.0)), ("TOTO", (2.4, 0.2)), ("ZUMBI", (4.0, 0.4))),
         A(RR, "mirar_camara", 0), *TODOS("saltitos", 1, "PIPO", "TOTO"), A(RR, "saltitos", 1), _vuela("helado36_1", 2, [dict(who=RR, dx=0.05, dy=0.02), dict(who=RR, dx=0.03, dy=-0.34), dict(who=RR, dx=0.0, dy=-0.16)], 1, 0.12, gira=180),
         SFX("whoosh", 2), A(RR, "mirar_camara", 2), CARA(RR, "sorpresa", 2), ON("helado36_1i", RR, 3, 6, at=(0.0, 0.12), w=0.5, anchor="bottom", mano=False, detras=False, fijo=True, magia=True), SFX("pegote", 3), CARA("ZUMBI", "sorpresa", 3), CARA(RR, "miedo", 3),
         CARA("TOTO", "risa", 4), A("TOTO", "carcajada", 4), WALK(RR, (1.0, -0.6), 5), A(RR, "girar", 5), WALK("PIPO", (-0.1, -0.5), 6), A("PIPO", "alcanzar", 6)],
    22: [*_V, *AB("general", 0, 3, 4, 6), *CER("general", RR, 1, 2, 5, z=1.6), HEL(1, 0, 0, who="PIPO", at=(0.5, 0.75), w=0.42, tambalea=1.0, adelante=False), HEL(1, 1), GORRO("TOTO", "rosa"), GORRO("ZUMBI", "verde"),
         *_cast(("PIPO", (-1.0, -0.4)), (RR, (0.8, -0.4)), ("ZUMBI", (2.8, 0.2)), ("LULA", (-3.4, 0.6)), ("TOTO", (4.4, 0.6))), GIRO("PIPO", 0, 0, hacia=RR), CARA(RR, "sorpresa", 1), A("PIPO", "saltitos", 2), GIRO(RR, 3, 3, hacia="ZUMBI"), A("ZUMBI", "saltitos", 3),
         GIRO(RR, 4, 4, hacia="LULA"), A("LULA", "saltitos", 4), CARA(RR, "verguenza", 5), A(RR, "mirar_camara", 5), WALK("LULA", (-2.2, 0.2), 6), dict(mode="heart", who="LULA", frm=6)],
    23: [*_V, *AB("general", *range(7)), HEL(1), *_cast((RS, (3.6, 2.4)), (RR, (0.6, 0.0)), ("TOTO", (-2.8, 0.2)), ("PIPO", (-1.2, -0.2))), GORRO("TOTO", "rosa"), POSE(RS, "Rosaura rugido", 0), SFX("rugido", 0), dict(mode="rafaga", who=RS, frm=0, lado=-1),
         A("TOTO", "saltar_alto", 0), CARA("TOTO", "miedo", 1), A("TOTO", "temblar", 1), A(RR, "mirar_camara", 2), A(RR, "estirarse", 2), CARA(RR, "triste", 2), A(RS, "saltitos", 3), CARA("PIPO", "risa", 4), A("PIPO", "saltitos", 4), GIRO(RR, 5, 5, hacia=RS), POSE(RS, "Rosaura mimo", 6), dict(mode="sparkle", who=RR, frm=6)],
    25: [*_T, *AB("general", 0, 7), *CER("general", RR, 2, 4, 6, z=1.6), *AB("general", 1, 3, 5), ON("derretido36_1", RR, 0, at=(0.52, 0.72), w=0.52, anchor="bottom", mano=False, detras=False, fijo=True, adelante=True, tambalea=2.0), GORRO("TOTO", "rosa"), GORRO("ZUMBI", "verde"),
         *_cast((RR, (0.4, -0.4)), ("TOTO", (-1.8, -0.1)), ("PIPO", (-3.6, 0.2)), ("ZUMBI", (2.6, 0.2))), CARA(RR, "verguenza", 0, 4), A(RR, "balancearse", 0), WALK("TOTO", (-1.4, -0.2), 1), A(RR, "saltitos", 2), A("ZUMBI", "girar", 3), A(RR, "agacharse", 4),
         A("PIPO", "estirarse", 5), A(RR, "saltar_alto", 6), CARA(RR, "sorpresa", 6), SFX("tada", 7), *TODOS("saltar_alto", 7, "TOTO", "PIPO", "ZUMBI")],
    26: [*_T, *AB("general", 0, 2, 3), *CER("general", RR, 1, 4, 5, z=1.6), ON("derretido36_1", "PIPO", 0, 3, at=(0.62, 0.72), w=0.42, anchor="bottom", mano=False, detras=False, fijo=True, tambalea=1.0, magia=True), ON("derretido36_1", RR, 4, 9, at=(0.34, 0.62), w=0.5, adelante=True, anchor="bottom", mano=False, detras=False, fijo=True, tambalea=1.0, magia=True), GORRO("TOTO", "rosa"), GORRO("ZUMBI", "verde"),
         *_cast((RR, (0.9, -0.4)), ("PIPO", (-0.7, -0.5)), ("TOTO", (-2.8, 0.0)), ("ZUMBI", (3.0, 0.2)), ("LULA", (4.6, 1.2))), GIRO("PIPO", 0, 5, hacia=RR), GIRO(RR, 1, 3, hacia="PIPO"), CARA(RR, "sorpresa", 1, 3), A("ZUMBI", "senalar", 2, hacia="PIPO"), A("PIPO", "estirarse", 3),
         *TODOS("saltitos", 3, "TOTO", "ZUMBI"), CHUP(4), A(RR, "saltar_alto", 4), CARA(RR, "risa", 4, 5), dict(mode="sparkle", who=RR, frm=4), SFX("tada", 4, at="mitad"), A(RR, "girar", 5), dict(mode="heart", who=RR, frm=5)],
    27: [*_T, *AB("general", 0, 2, 4, 6), *CER("general", RR, 1, 3, 5, z=1.6), HEL(1, 0, 6, who=RR), GORRO("TOTO", "rosa"), GORRO("ZUMBI", "verde"), *_cast((RR, (0.8, -0.4)), ("TOTO", (-1.2, -0.3)), ("PIPO", (2.6, 0.0)), ("ZUMBI", (4.2, 0.4))),
         A("TOTO", "saltar_alto", 0), GIRO(RR, 1, 1, hacia="TOTO"), CARA("TOTO", "verguenza", 2), A("TOTO", "agacharse", 2), CARA(RR, "verguenza", 3), A(RR, "balancearse", 3), CARA("PIPO", "sorpresa", 4), A("PIPO", "saltar_alto", 4), GIRO(RR, 5, 6, hacia="TOTO"), CARA(RR, "risa", 5, 6), WALK(RR, (0.2, -0.4), 5),
         dict(mode="heart", who=RR, frm=5), CHUP(6), CARA("TOTO", "risa", 6), A("TOTO", "saltar_alto", 6, delay=0.8)],
    29: [*_T, *AB("general", 0, 3, 4), *CER("general", "LULA", 1, z=1.3), *CER("general", RR, 2, z=1.5), *CER("general", "TOTO", 5, z=1.3), HEL(0, 0, 2), GORRO("TOTO", "rosa", 0, 4), GORRO("ZUMBI", "verde", 0, 3), *_cast((RR, (0.8, -0.3)), ("ZUMBI", (2.8, 0.2)), ("LULA", (-4.2, 1.0)), ("TOTO", (-1.0, -0.2)), ("PIPO", (-2.8, 0.0))),
         A("ZUMBI", "senalar", 0, hacia=RR), CARA("LULA", "triste", 1), A(RR, "saltar_alto", 2), CARA(RR, "risa", 2), A("TOTO", "mirar_camara", 3), A("TOTO", "saltitos", 3), WALK("PIPO", (-2.0, -0.4), 4), WALK(RR, (0.1, -0.5), 4), CHUP(4), CHUP(4, at="mitad"), *TODOS("morder", 4, "PIPO", RR), *CARAS("risa", 4, 5, "PIPO", RR, "TOTO"),
         A("TOTO", "carcajada", 5), A("TOTO", "balancearse", 5)],
    30: [*_T, *AB("general", *range(7)), G("helado36_5", (-0.6, 0.6), 3.0, 0, 5, mostrar=True, solido=False, magia=True), G("helado36_0", (-0.6, 0.6), 1.1, 6, 6, mostrar=True, solido=False, magia=True), *_cast(("ABU", (-2.8, 0.0)), ("PIPO", (-4.2, 0.6)), (RR, (1.2, -0.2)), (RS, (3.8, 2.6))),
         A("ABU", "saltitos", 0), SFX("tada", 0), A("PIPO", "senalar", 1, hacia="cielo"), CARA("PIPO", "sorpresa", 1), A(RS, "estirarse", 2), A(RR, "saltar_alto", 3), WALK(RR, (0.6, -0.3), 3), A("PIPO", "mirar_camara", 4), A("PIPO", "brazos_arriba", 4), *TODOS("brazos_arriba", 5, "PIPO"), *TODOS("saltitos", 5, "ABU", RR), WALK(RS, (2.0, 2.0), 6), POSE(RS, "Rosaura rugido", 6), SFX("nam", 6), SFX("pegote", 6, at="mitad")],
    31: [*_T, *AB("general", *range(7)), G("helado36_0", (-0.9, 1.8), 1.0, 0, 6, mostrar=True, solido=False, magia=True), *CHARCOS(2), *_cast((RS, (4.4, 3.0)), ("TOTO", (-1.6, -0.3)), ("PIPO", (-3.6, -0.1)), ("ZUMBI", (-0.4, 2.0)), ("LULA", (-5.4, 1.2)), ("ABU", (2.7, -0.2)), (RR, (0.6, -0.5))), VUELA("ZUMBI", (-0.4, 1.9), 0, 1.9),
         POSE(RS, "Rosaura rugido", 0), SFX("rugido", 0), dict(mode="rafaga", who=RS, frm=0, lado=-1), *[_vuela(f"bola36_{c}", 1, [(0.72, 0.30), (0.5 + d, 0.06), dict(who=w, dy=-0.05)], 1, 0.07, gira=200) for c, w, d in (("rosa", "PIPO", -0.2), ("verde", "ZUMBI", 0.2), ("azul", "TOTO", 0.0), ("amarilla", "ABU", 0.1), ("choco", RR, 0.05))],
         CARA("TOTO", "miedo", 1), A("TOTO", "saltar_alto", 1), GORRO("PIPO", "rosa", 2), GORRO("ZUMBI", "verde", 2), GORRO("TOTO", "azul", 2), GORRO("ABU", "amarilla", 2), GORRO(RR, "choco", 2), SFX("plop", 2), SFX("plop", 2, at="mitad"), SFX("pegote", 2), *CARAS("sorpresa", 2, 2, "PIPO", "TOTO", "ZUMBI", "ABU"),
         CARA("PIPO", "risa", 3), A("PIPO", "saltar_alto", 3), A(RR, "saltar_alto", 4), CARA("TOTO", "sorpresa", 5), CARA(RR, "risa", 6), A(RR, "saltitos", 6), CHUP(6, at="fin")],
    33: [*_T, *AB("general", 0, 3, 4, 5), *CER("general", RR, 1, z=1.6), *CER("general", "PIPO", 2, 6, z=1.6), GORRO("PIPO", "rosa"), GORRO("ZUMBI", "verde"), GORRO("TOTO", "azul"), GORRO("ABU", "amarilla"), GORRO(RR, "choco"),
         *_cast((RR, (0.8, -0.4)), ("TOTO", (-0.9, -0.3)), ("PIPO", (-2.7, -0.2)), ("ABU", (2.9, 0.0)), ("LULA", (-4.6, 1.0)), ("ZUMBI", (4.6, 0.6))), A("LULA", "senalar", 0, hacia="cielo"), CARA(RR, "risa", 1), A(RR, "saltar_alto", 1), A("PIPO", "mirar_camara", 2), *TODOS("saltar_alto", 3, "PIPO", "TOTO", "ZUMBI", RR),
         *CHARCOS(0), A("ABU", "girar", 4), CARA("TOTO", "risa", 5), A("TOTO", "agacharse", 5), CHUP(5), CHUP(5, at="fin"), A("PIPO", "mirar_camara", 6), A("PIPO", "brazos_arriba", 6), CARA("PIPO", "risa", 6)],
}


def _inserta(despues, escena, st):
    """Agrega una escena después de la número «despues» (numeración original) y corre las demás."""
    k = despues + 1
    S32.insert(k, escena)
    for i in sorted([j for j in STAGE32 if j >= k], reverse=True):
        STAGE32[i + 1] = STAGE32.pop(i)
    STAGE32[k] = st


# De la última a la primera, así los números de arriba siguen valiendo.
# después de 23 · a mamá le pica la nariz (los amigos la ayudan: Rorro lo ve con sus propios ojos)
_inserta(23, ("meadow", ["👃"], f"{RS} ZUMBI TOTO PIPO {RR}", [
    L(RS, "¡Ay! ¡Me pica la nariz!"),
    L(RS, "¡Y no llego a rascarme!"),
    L("ZUMBI", "¡Yo te rasco! ¡Zzzí! ¡Rasca, rasca!"),
    L(RS, "¡Ahí! ¡Ahí! ¡Ji, ji, ji!"),
    L(RS, "A… a… ¡ACHÍÍÍS!"),
    L("TOTO", "¡Uy, uy, uy! ¡Volamos!"),
    L(RS, "¿Ves, Rorro? ¡Así ayudan los amigos!")]),
    [*_V, *AB("general", *range(7)), HEL(1), GORRO("TOTO", "rosa"), GORRO("ZUMBI", "verde"), *_cast((RS, (3.6, 2.4)), (RR, (0.8, -0.6)), ("TOTO", (-2.4, 0.2)), ("PIPO", (-0.9, -0.2)), ("ZUMBI", (-3.8, 0.8))),
     A(RS, "saltitos", 0), A(RS, "estirarse", 1), CARA("PIPO", "sorpresa", 1), VUELA("ZUMBI", (1.5, 2.2), 2, 2.0), A("ZUMBI", "saltitos", 3), POSE(RS, "Rosaura mimo", 3), POSE(RS, "Rosaura rugido", 4), SFX("trueno", 4, at="mitad"), dict(mode="rafaga", who=RS, frm=4, lado=-1),
     VUELA("ZUMBI", (-2.6, 1.2), 4, 1.4), CORRE("TOTO", (-4.2, 0.6), 5), A("TOTO", "caer", 5, delay=0.8), CORRE("PIPO", (-2.6, 0.2), 5), CARA("TOTO", "sorpresa", 5), CARA("PIPO", "risa", 5, 6), GIRO(RR, 6, 6, hacia=RS), CARA(RR, "sorpresa", 6)])
# después de 19 · la roca
_inserta(19, ("meadow", ["🪨"], f"{RR} ZUMBI TOTO PIPO", [
    L(RR, "¡Lo apoyo en esta roca!"),
    L(RR, "¡Y ahora, un súper salto!"),
    L("ZUMBI", "¡Zzzuy! ¡Pasó de largo!"),
    L(RR, "¡Otra vez! ¡Con más ganas!"),
    L("TOTO", "¡Uy! ¡Cayó sentado!"),
    L(RR, "¡Auch! ¡Mi pompis!")]),
    [*_V, *AB("general", 0, 2, 3, 4), *CER("general", RR, 1, 5, z=1.4), HEL(1, 0, 0), G("rock36", (0.4, 0.2), 0.75, 0), OBJ("h1", "helado36_1", en=(0.4, 0.15, 0.5), alto=0.75, frm=1, mostrar=False), GORRO("TOTO", "rosa"), GORRO("ZUMBI", "verde"),
     *_cast((RR, (-1.2, 0.0)), ("TOTO", (-5.0, 0.3)), ("ZUMBI", (4.4, 0.8)), ("PIPO", (-3.4, 0.2))), A(RR, "agacharse", 0), WALK(RR, (-1.7, -0.8), 1), A(RR, "saltar_alto", 1, delay=1.2), VUELA(RR, (2.6, -0.8), 2, 2.2), SFX("whoosh", 2), CARA("ZUMBI", "sorpresa", 2), A("PIPO", "saltar_alto", 2),
     WALK(RR, (2.6, -0.8), 3, alto=0), A(RR, "saltitos", 3), CORRE(RR, (2.1, -0.9), 4), A(RR, "caer", 4, delay=0.7), SFX("plop", 4, at="fin"), CARA("TOTO", "miedo", 4), CARA(RR, "triste", 5), A(RR, "balancearse", 5)])
# después de 19 (queda antes de la roca) · el helado duerme en el nido
_inserta(19, ("meadow", ["😴"], f"{RR} TOTO PIPO LULA:happy", [
    L(RR, "¡Shhh! Mi heladito tiene sueño."),
    L("TOTO", "¿Tu helado duerme en un nido?"),
    L(RR, "Duérmete, heladito, duérmete ya…"),
    L("LULA", "¡Miren! ¡Se hizo pipí!"),
    L("ALL", "¡Ja, ja, ja!"),
    L("PIPO", "¡No es pipí! ¡Se está derritiendo!"),
    L(RR, "¡Ay, no! ¡Arriba, heladito! ¡Arriba!")]),
    [*_V, *AB("nido", 0, 2, 3, 4, 5, 6), *CER("nido", RR, 1, z=1.3), HEL(1, 0, 0), OBJ("hn", "helado36_1", en=(9.5, 2.7, 0.45), alto=0.8, frm=1, mostrar=False), G("charco36_choco", (9.0, 1.3), 0.3, 3, 6, magia=True, solido=False), GORRO("TOTO", "rosa"),
     *_cast((RR, (7.9, 1.6)), ("TOTO", (5.0, 2.0)), ("PIPO", (6.8, 4.4)), ("LULA", (11.6, 3.4))), A(RR, "mirar_camara", 0), WALK("TOTO", (5.4, 1.9), 1), A(RR, "balancearse", 2), CARA(RR, "risa", 2), A("LULA", "senalar", 3, hacia="izquierda"), SFX("plop", 3), SFX("plop", 3, at="mitad"),
     *CARAS("risa", 4, 4, "TOTO", "PIPO"), A("TOTO", "carcajada", 4), A("PIPO", "saltitos", 4), A("PIPO", "senalar", 5, hacia=RR), CARA(RR, "miedo", 6), A(RR, "saltitos", 6)])
# después de 8 · te cambio mi pelota
_inserta(8, ("meadow", ["⚽"], f"TOTO {RR} PIPO ZUMBI", [
    L("TOTO", "¡Te cambio mi pelota por un poquito!"),
    L(RR, "¡Sí! ¡Dame la pelota!"),
    L("PIPO", "¡Tiene helado y pelota!"),
    L(RR, "¡La pelota es mía! ¡El helado también!"),
    L("ZUMBI", "¡Zzzuy! ¡No le alcanzan los bracitos!"),
    L(RR, "¡Se me cae! ¡Uy! ¡Se me cae!"),
    L("TOTO", "¡Ja, ja! ¡La pelota volvió conmigo!")]),
    [*_P, *AB("general", 0, 2, 4, 5, 6), *CER("general", RR, 1, 3, z=1.5), HEL(3, 0, 2), HEL(3, 3, 6, tambalea=9.0), GORRO("ZUMBI", "verde"), GORRO("TOTO", "rosa"),
     G("ball", (-0.5, -0.9), 0.55, 0, 0, magia=True, mostrar=True, solido=False), _vuela("ball", 1, [dict(obj=(-0.5, -0.9, 0.3)), dict(obj=(0.4, -0.7, 1.6)), dict(who=RR, dy=-0.05)], 1, 0.09, gira=300), ON("ball", RR, 2, 4, at=(0.0, 0.0), w=0.6, mano=False, detras=False, fijo=True, magia=True, tambalea=5.0, anchor="bottom"),
     _vuela("ball", 5, [dict(who=RR, dy=-0.05), dict(obj=(0.2, -0.8, 1.4)), dict(obj=(-0.7, -1.0, 0.25))], 1, 0.09, gira=-400), G("ball", (-0.7, -1.0), 0.55, 6, 6, magia=True, solido=False),
     *_cast(("TOTO", (-1.4, -0.2)), (RR, (1.2, -0.2)), ("PIPO", (-3.6, 0.4)), ("ZUMBI", (3.4, 0.4))), A("TOTO", "patear", 1), A(RR, "saltitos", 1), CARA("PIPO", "sorpresa", 2), CARA(RR, "risa", 3), A(RR, "balancearse", 3), A("ZUMBI", "girar", 4), CARA(RR, "miedo", 5), A(RR, "temblar", 5), SFX("boing", 5),
     CARA("TOTO", "risa", 6), A("TOTO", "saltitos", 6)])

from cancion_miohelado import cerca  # noqa: E402
for _k, _st in STAGE32.items():
    if {x["vista"] for x in _st if x.get("mode") == "cam"} == {"general"}:
        STAGE32[_k] = cerca(_st)

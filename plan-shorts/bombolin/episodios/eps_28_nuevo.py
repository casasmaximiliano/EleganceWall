"""Día 28 (sábado 26/12, 17:00): «¡SHHH! No despiertes al T-REX» — historia 100 % original.
Título: «¡SHHH! No despiertes al T-REX 🦖 Capítulo completo | Bombolín y sus amigos».

Subnicho: hablar bajito y cuidar a los demás (a veces una vocecita suave llega más lejos que un grito).
Rosaura, una mamá T-Rex enorme, duerme junto a la pelota de los amigos. Toto, disfrazado de arbusto, se lleva por error
el HUEVO (rojo con lunares, como la pelota): el chico que mira lo ve antes que ellos. Nace Rorro, cree que Toto es su
mamá… y ahora hay que DESPERTAR a la T-Rex, que con gritos no despierta. El problema del título se resuelve al final.
Escenario: valle_dinos (3d/valle.py). Personajes: 3d/rosaura.py. Objetos: 3d/objetos28.py. Canción: canciones/shhh.
"""
from eps_26_nuevo import A, CAM, CARA, G, GIRO, L, MU, ON, POSE, SFX, WALK, _cast, _vuela
from vivos import OBJ

D, DC = "G:Rosaura dormida", "G:Rosaura_dormida"
RS = "G:Rosaura"
RR = "G:Rorro"
VA = dict(mode="theme", name="valle_dinos")
_V = [MU, VA]
_VT = [MU, dict(mode="theme", name="valle_tarde")]
_VN = [MU, dict(mode="theme", name="valle_noche")]
ROS = (4.2, 2.6)      # donde duerme (la cabeza queda a la izquierda, en x ≈ 2)
BOLA = (0.9, 3.7)     # la pelota, al lado de la nariz
HUE = (2.3, 0.0)      # el huevo, delante de la panza
TARDE = dict(mode="luz", nivel="atardecer", frm=0, at="inicio")
NOCHE = dict(mode="luz", nivel="bajita", frm=0, at="inicio")
CORRE = lambda w, a, f, **k: WALK(w, a, f, correr=True, **k)  # noqa: E731
GF = CAM("general")
ZZ = "¡Rooon… psss…!"


def PELOTA(at=BOLA, **kw):
    return G("ball", at, 0.62, 0, mostrar=False, **kw)


def HUEVO(at=HUE, **kw):
    return G("egg28", at, 0.98, 0, mostrar=False, **kw)


DUERME = [PELOTA(), HUEVO()]

S28 = [
    # 0 · GANCHO: el primer cuadro es la miniatura
    ("meadow", ["🦖"], f"{DC} TOTO PIPO LULA:shy", [
        L(D, ZZ),
        L("PIPO", "¡Shhh! ¡No despierten al T-REX!"),
        L("TOTO", "¿Un T-REX? ¡AAAAH!"),
        L("LULA", "¡Toto! ¡Abrió un ojo!"),
        L("PIPO", "¡Quietos! ¡Como piedras!"),
        L("TOTO", "Soy una piedra. Una piedra muy linda.")]),
    ("SONGCLIP", "shhh", 0, 12.2),
    # 2 · la pelota
    ("meadow", ["⚽"], f"PIPO ZUMBI TOTO LULA:calm {DC}", [
        L(D, ZZ),
        L("PIPO", "¡Uf! Cerró el ojito otra vez."),
        L("ZUMBI", "¡Zzzí! ¿Y nuestra pelota?"),
        L("LULA", "¡Ahí está! ¡Junto a su nariz!"),
        L("TOTO", "¡Uy, uy, uy! ¡Voló muy lejos! ¡Fui yo!"),
        L("PIPO", "¡Vamos a rescatarla, pero en silencio!"),
        L("PIPO", "¿Nos ayudas? ¡Habla bajito, así! ¡Shhh!")]),
    # 3 · en puntitas: la ramita
    ("meadow", ["👣"], f"PIPO TOTO ZUMBI {DC}", [
        L("PIPO", "Primer intento. En puntitas. Tip, tip, tip."),
        L("TOTO", "Tip, tip, tip. ¡Soy una pluma!"),
        L("ZUMBI", "¡Toto, cuidado con la ramita!"),
        L("TOTO", "¿Qué ramita?"),
        L("TOTO", "¡Uy! ¡Esa ramita!"),
        L("PIPO", "¡Quietos! ¡Que nadie se mueva!"),
        L(D, "Mmm… rooon… psss…"),
        L("PIPO", "¡Uf! Sigue soñando.")]),
    # 4 · las hojas secas
    ("meadow", ["🍂"], f"TOTO PIPO LULA:calm ZUMBI {DC}", [
        L("LULA", "¡Miren! ¡Hojas secas! ¡Hacen mucho ruido!"),
        L("PIPO", "Las pisamos despacito. Crich, crich, crich."),
        L("TOTO", "¡Qué divertido! ¡Crach, crach, crach!"),
        L("PIPO", "¡Toto! ¡Shhhh!"),
        L("TOTO", "¡Perdón! ¡Es que suenan a papitas!"),
        L("ZUMBI", "¡Yo vuelo! ¡Yo no piso nada!"),
        L("ZUMBI", "¡Voy derechito a la pelota! ¡Zzzí!")]),
    # 5 · Zumbi y la nariz aspiradora
    ("meadow", ["🐝"], f"ZUMBI PIPO TOTO {DC}", [
        L("ZUMBI", "¡Ya casi llego! ¡Ya casi…!"),
        L(D, "¡Rooooooon…!"),
        L("ZUMBI", "¡Zzzay! ¡Me chupa su nariz!"),
        L(D, "¡Pssssssss!"),
        L("ZUMBI", "¡Y ahora me sopla! ¡Uiiiii!"),
        L("PIPO", "¡Su nariz es una aspiradora!"),
        L(D, "¡Rooooooon…!"),
        L("ZUMBI", "¡Otra vez no! ¡Otra vez no!"),
        L(D, "¡Pssssssss!"),
        L("ZUMBI", "¡Uiiii! ¡Quiero ir otra vez!")]),
    # 6 · detrás del arbusto: el plan de Lula
    ("meadow", ["🌧"], "PIPO LULA:calm TOTO ZUMBI", [
        L("PIPO", "¡Todos junto al arbusto! ¿Quién tiene un plan?"),
        L("LULA", "¡Yo! Las nubes no hacemos ruido."),
        L("ZUMBI", "¡Zzzí! ¡Lula puede ir flotando!"),
        L("TOTO", "¿Y si te pones nerviosa?"),
        L("LULA", "¿Nerviosa yo? ¡Nunca me pongo nerviosa!"),
        L("PIPO", "Lula… ya estás goteando."),
        L("LULA", "¡No es lluvia! ¡Es sudor de nube!")]),
    # 7 · la gotita y el estornudo
    ("meadow", ["💧"], f"LULA:shy PIPO TOTO ZUMBI {DC}", [
        L("LULA", "Flotando… flotando… ya estoy cerquita…"),
        L("PIPO", "¡Muy bien, Lula! ¡Despacito!"),
        L("LULA", "¡Ay! ¡Qué dientes tan grandes tiene!"),
        L("ZUMBI", "¡Zzzí! ¡Se está poniendo nerviosa!"),
        L("LULA", "¡Ups! ¡Una gotita! ¡Justo en la nariz!"),
        L(D, "Aaa… aaa…"),
        L("PIPO", "¡No, no, no! ¡Agárrense todos!"),
        L(D, "¡AAACHÍÍÍS!")]),
    # 8 · volaron todos
    ("meadow", ["💨"], "TOTO PIPO ZUMBI LULA:sad", [
        L("TOTO", "¡Ay! ¡Aterricé de pompis!"),
        L("PIPO", "¡Volamos hasta las palmeras!"),
        L("ZUMBI", "¡Zzzí! ¡Yo volé dando vueltas y vueltas!"),
        L("LULA", "¡Perdón! ¡Era una gotita chiquitita!"),
        L("TOTO", "¡Eso fue un huracán con mocos!"),
        L("PIPO", "Shhh… ¿se habrá despertado?"),
        L(D, "¡Rooon… psss…!"),
        L("PIPO", "¡No! ¡Ja, ja! ¡Es una montaña con sueño!")]),
    ("SONGCLIP", "shhh", 24.05, 36.2),
    # 10 · el disfraz
    ("meadow", ["🌿"], "PIPO TOTO ZUMBI LULA:happy", [
        L("TOTO", "¡Tengo un plan buenísimo!"),
        L("PIPO", "¿Toto? ¡Pareces un arbusto!"),
        L("TOTO", "¡Exacto! ¡Soy un arbusto normal!"),
        L("ZUMBI", "¡Zzzí! ¡Un arbusto con pies peludos!"),
        L("TOTO", "¡Shhh! Los arbustos no hablan."),
        L("LULA", "¿Y puedes ver algo ahí abajo?"),
        L("TOTO", "¡Nada de nada! ¡Allá voy!")]),
    # 11 · ¡ensalada!
    ("meadow", ["🥗"], f"TOTO PIPO ZUMBI {DC}", [
        L("TOTO", "Un pasito de arbusto… otro pasito…"),
        L(D, "Snif, snif… mmm… ¡ensalada!"),
        L("TOTO", "¿Ensalada? ¿Dónde hay ensalada?"),
        L("PIPO", "¡Toto! ¡La ensalada eres tú!"),
        L(D, "¡Slurp! Mmm… ¡qué rica!"),
        L("TOTO", "¡Iuuu! ¡Me lamió todo el arbusto!"),
        L("ZUMBI", "¡Ja, ja! ¡Estás todo baboso!"),
        L("PIPO", "¡Shhh! ¡Sigue, Toto! ¡La pelota!")]),
    # 12 · se lleva «la pelota»
    ("meadow", ["🥚"], f"TOTO PIPO LULA:calm ZUMBI {DC}", [
        L("TOTO", "A ver… algo rojo con lunares…"),
        L("TOTO", "¡Aquí está! ¡La agarré!"),
        L("LULA", "¡Toto, no! ¡Esa no es…!"),
        L("TOTO", "¡A correr, que ya la tengo!"),
        L("PIPO", "¡Espera, Toto! ¡Mira bien!"),
        L(D, "Mmm… mi… bebé…"),
        L("ZUMBI", "¡Zzzí! ¡Habla dormida! ¡Vámonos!")]),
    # 13 · festejo en silencio
    ("meadow", ["🎉"], "TOTO PIPO LULA:calm ZUMBI", [
        L("TOTO", "¡Rescaté la pelota! ¡Soy un héroe!"),
        L("PIPO", "¡Shhh! ¡Festejo en silencio! Yupi…"),
        L("ZUMBI", "Yupi, yupi… ¡zzzí, bajito!"),
        L("LULA", "Toto… la pelota está tibia."),
        L("TOTO", "¡Claro! ¡Es que soy muy rápido!"),
        L("PIPO", "¡Esperen! ¡Hizo toc, toc!"),
        L("TOTO", "¿Las pelotas hacen toc, toc?")]),
    # 14 · ¡es un huevo!
    ("meadow", ["🥚"], "ZUMBI TOTO LULA:shy PIPO ABU", [
        L("ZUMBI", "¡Zzzí! ¡Las pelotas son redondas!"),
        L("LULA", "¡Y esta es más finita arriba!"),
        L("PIPO", "¡No es la pelota! ¡Es un HUEVO!"),
        L("TOTO", "¿Un HUEVO? ¿De quién?"),
        L("PIPO", "¡Del T-REX! ¡Es su bebé!"),
        L("TOTO", "¡Uy, uy, uy! ¡Perdón, huevito!"),
        L("ABU", "¿Un huevo? A ver, mis cielos…")]),
    # 15 · Abu explica cortito
    ("meadow", ["🐢"], "ABU TOTO PIPO LULA:calm ZUMBI", [
        L("ABU", "Está tibiecito. ¡Falta poquito para que nazca!"),
        L("LULA", "¿Y qué necesita, Abu?"),
        L("ABU", "Calorcito, cuidado… ¡y a su mamá!"),
        L("TOTO", "¿Hay que volver? ¿Con esos dientes?"),
        L("PIPO", "Sí. Nos equivocamos y lo vamos a arreglar."),
        L("ABU", "¡Así se habla! Despacito, que es frágil."),
        L("TOTO", "¡Soy el niñero Toto! Arrorró, huevito…")]),
    ("SONG", "shhh"),
    # 17 · de vuelta con el huevo
    ("meadow", ["🥚"], "PIPO TOTO ZUMBI LULA:calm", [
        L("PIPO", "¡Vamos, Toto! ¡Con mucho cuidado!"),
        L("TOTO", "Pasito de algodón… pasito de pluma…"),
        L("ZUMBI", "¡Izquierda! ¡Derecha! ¡No, la otra derecha!"),
        L("TOTO", "¿Cuál otra derecha? ¡Me mareo!"),
        L("LULA", "¡Toto! ¡Cuidado, el huevito!"),
        L("TOTO", "¡Uy! ¡Se me escapó!"),
        L("PIPO", "¡EL HUEVOOO!")]),
    # 18 · ¡el huevo rueda!
    ("meadow", ["💨"], "TOTO ZUMBI PIPO LULA:shy", [
        L("TOTO", "¡Vuelve, huevito! ¡Vuelve!"),
        L("ZUMBI", "¡Zzzí! ¡Rueda y rueda y no para!"),
        L("PIPO", "¡Yo lo atrapo! ¡Uy! ¡Casi!"),
        L("LULA", "¡Va directo a la roca!"),
        L("PIPO", "¡Soplen fuerte! ¡Sopla tú también!"),
        L("ALL", "¡Fuuuuuu!"),
        L("PIPO", "¡Frenó! ¡Frenó justito! ¡Uf!")]),
    # 19 · toc, toc… crac
    ("meadow", ["🐣"], "TOTO PIPO LULA:happy ZUMBI", [
        L("TOTO", "¿Estás bien, huevito? ¡Toc, toc!"),
        L("PIPO", "¡Toc, toc! ¡Contestó!"),
        L("LULA", "¡Miren! ¡Tiene una rayita!"),
        L("ZUMBI", "¡Zzzí! ¡Crac, crac! ¡Se abre solito!"),
        L("TOTO", "¡Yo no fui! ¡Yo no fui!"),
        L("LULA", "¡Miren! ¡Dos ojitos!"),
        L("PIPO", "¡Va a nacer! ¿Contamos juntos?"),
        L("ALL", "¡Uno… dos… y TRES!")]),
    # 20 · nace Rorro
    ("meadow", ["🦖"], f"TOTO {RR} PIPO ZUMBI LULA:happy", [
        L(RR, "¡Hola!"),
        L("LULA", "¡Aaay! ¡Es chiquitito!"),
        L("ZUMBI", "¡Zzzí! ¡Un bebé T-REX!"),
        L("PIPO", "¡Hola, bebé! ¿Cómo te llamas?"),
        L(RR, "¡Rorro! ¡Mamá!"),
        L("TOTO", "¿Mamá? ¿Dónde está tu mamá?"),
        L("PIPO", "¡Toto, te lo dice a ti!"),
        L("TOTO", "¿YO SOY MAMÁ?")]),
    # 21 · dos Totos
    ("meadow", ["👣"], f"TOTO {RR} ZUMBI PIPO", [
        L("TOTO", "A ver… mamá Toto da un pasito."),
        L(RR, "¡Pasito!"),
        L("TOTO", "¡Mamá Toto da un saltito!"),
        L(RR, "¡Saltito!"),
        L("TOTO", "Y mamá Toto dice: ¡uy, uy, uy!"),
        L(RR, "¡Uy, uy, uy!"),
        L("ZUMBI", "¡Zzzí! ¡Es igualito a su mamá!"),
        L("PIPO", "¡Ja, ja! ¡Hay dos Totos!")]),
    # 22 · llora Rorro
    ("meadow", ["😢"], f"{RR} TOTO PIPO ZUMBI LULA:happy", [
        L(RR, "¡Buaaa! ¡Buaaa!"),
        L("PIPO", "¡Ay, no! ¡Va a despertar al T-REX!"),
        L("ZUMBI", "¡Mira, bebé! ¡Vuelo de cabeza!"),
        L(RR, "¡No! ¡Buaaa!"),
        L("LULA", "¿Y si te canto bajito? La, la, la…"),
        L(RR, "¡No! ¡Buaaa!"),
        L("TOTO", "¿Y un bailecito de pompis?"),
        L(RR, "¡Ja, ja, ja! ¡Otra vez! ¡Otra vez!")]),
    ("SONGCLIP", "shhh", 48.1, 60.3),
    # 24 · el giro
    ("meadow", ["💭"], f"{RR} TOTO PIPO ZUMBI", [
        L(RR, "Toto… quiero a mi mamá."),
        L("TOTO", "¡Tu mamá es mucho más grandota!"),
        L("PIPO", "¡Es la que duerme allá! ¡La T-REX!"),
        L(RR, "¡Quiero un beso de mamá!"),
        L("PIPO", "Entonces… ¡hay que despertarla!"),
        L("TOTO", "¿DESPERTAR al T-REX?"),
        L("ZUMBI", "¡Pero si todo el día hicimos shhh!"),
        L("PIPO", "¡Ahora es al revés! ¡Grita con nosotros!")]),
    # 25 · a gritar
    ("meadow", ["📣"], f"PIPO TOTO {RR} ZUMBI {DC}", [
        L("ALL", "¡DESPIERTA, T-REX!"),
        L(D, ZZ),
        L("TOTO", "¡Nada! ¡Ni un pelito!"),
        L("PIPO", "¡Más fuerte! ¡Tú también! ¡Despierta!"),
        L("ALL", "¡DESPIERTAAAAA!"),
        L(D, "Mmm… cinco minutitos más…"),
        L("ZUMBI", "¡Zzzí! ¡Lo mismo digo yo en la mañana!")]),
    # 26 · la banda
    ("meadow", ["🥁"], f"TOTO PIPO LULA:happy {RR} {DC}", [
        L("TOTO", "¡Tengo mi tambor! ¡Pom, pom, pom!"),
        L("PIPO", "¡Y yo, la trompeta! ¡Tururú!"),
        L(D, "¡Rooon, rooon! ¡Psss, psss!"),
        L("LULA", "¡Sopla con ritmo!"),
        L("TOTO", "¡Pom, pom, rooon! ¡Qué buena banda!"),
        L("PIPO", "¡Pero no abre ni un ojito!")]),
    # 27 · cosquillas
    ("meadow", ["🪶"], f"ZUMBI TOTO PIPO LULA:calm {DC}", [
        L("ZUMBI", "¡Zzzí! ¡Cosquillas con una pluma!"),
        L(D, "Ji… ji, ji… ¡ji, ji, ji!"),
        L("ZUMBI", "¡Se ríe! ¡Se ríe! ¡Funciona!"),
        L(D, "Mmm… ¡ups!"),
        L("TOTO", "¡Uy! ¡Eso no salió de su boca!"),
        L("LULA", "¡Fuchi! ¡Qué olor!"),
        L("PIPO", "¡Ja, ja, ja! ¡Un pedito gigante!")]),
    # 28 · atardece
    ("meadow", ["🌅"], f"{RR} TOTO PIPO ABU LULA:sad", [
        L("LULA", "Ya se hace tarde…"),
        L(RR, "Mamá no despierta."),
        L("TOTO", "Ven, Rorro. Yo te cuido."),
        L("PIPO", "¡Probamos gritos, música y cosquillas!"),
        L("ABU", "¿Y probaron con una voz suavecita?"),
        L("TOTO", "¿Suavecita? ¡Si con gritos no oye!"),
        L("ABU", "Una mamá siempre oye a su bebé."),
        L("PIPO", "¡Rorro! ¡Háblale tú, bajito!")]),
    # 29 · el susurro
    ("meadow", ["💛"], f"{RR} PIPO TOTO LULA:calm {DC}", [
        L("PIPO", "¡Shhh! Todos calladitos…"),
        L(RR, "Mamá… soy yo…"),
        L("LULA", "¡Abrió un ojo!"),
        L(D, "¿Mi bebé? ¿Eres tú?"),
        L(RR, "¡Mamá! ¡Mamá!"),
        L("TOTO", "¡Funcionó! ¡Y se está levantando!")]),
    # 30 · de pie
    ("meadow", ["🦖"], f"{RS} {RR} TOTO PIPO LULA:shy", [
        L(RS, "¡ROOOAAAAR!"),
        L("ALL", "¡Aaaah!"),
        L(RS, "¡Perdón! ¡Es que estoy feliz!"),
        L("PIPO", "¡Era un rugido de alegría!"),
        L(RS, "¡Mi Rorro! ¡Qué hermoso eres!"),
        L(RR, "¡Te quiero, mamá!"),
        L(RS, "¡Y yo a ti, mi chiquito!")]),
    # 31 · gracias
    ("meadow", ["💋"], f"{RS} TOTO PIPO {RR}", [
        L(RS, "¿Y quién cuidó a mi huevito?"),
        L("PIPO", "Nosotros. Lo confundimos con la pelota."),
        L("TOTO", "¡Perdón, señora T-REX!"),
        L(RS, "¡Gracias por traerlo! ¡Qué valientes!"),
        L(RS, "Mmm… ¿y tú no eras la ensalada?"),
        L("TOTO", "¡No! ¡Soy Toto! ¡Toto!"),
        L(RS, "¡Slurp! ¡Un beso para Toto!"),
        L("TOTO", "¡Iuuu! ¡Baboso otra vez!")]),
    # 32 · la pelota
    ("meadow", ["⚽"], f"PIPO TOTO {RR} ZUMBI {RS}", [
        L("PIPO", "¡Y aquí está nuestra pelota!"),
        L(RR, "¡Pelota! ¡Pelota!"),
        L("TOTO", "¡Ahí va! ¡La pateo suavecito!"),
        L("ZUMBI", "¡Zzzí! ¡Golazo de Toto!"),
        L(RS, "¡Qué lindo es jugar con amigos!"),
        L(RR, "¡Otra vez! ¡Otra vez!")]),
    # 33 · se duermen… y el shhh final
    ("meadow", ["🌙"], f"{RS} TOTO {RR} PIPO LULA:calm", [
        L("LULA", "Ya es de noche. ¡Qué aventura!"),
        L(RR, "Aaauh… tengo sueño."),
        L("TOTO", "Rooon… psss… rooon… psss…"),
        L("PIPO", "¡Toto se durmió!"),
        L("LULA", "¿Lo llamamos fuerte?"),
        L(RS, "¡SHHH! ¡No despierten a Toto!")]),
    ("SONGCLIP", "shhh", 83.7, 95.6),
]

_DP = (D, ROS)
_pasos = lambda *f: [SFX("pasos", k) for k in f]  # noqa: E731
ARB = lambda frm=0: ON("bush28", "TOTO", frm, at=(0.0, 0.2), w=1.25, anchor="center", magia=True, fijo=True)  # noqa: E731

STAGE28 = {
    0: [*_V, GF, CAM("general", 3, fija=True, abierto=True), CAM("general", 5), *DUERME, *_cast(_DP, ("TOTO", (-0.9, 0.3)), ("PIPO", (-2.7, 0.0)), ("LULA", (-4.4, 0.8))),
        A("PIPO", "mirar_camara", 1), CARA("TOTO", "sorpresa", 0, 3), A("TOTO", "saltar_alto", 2),
        POSE(D, "Rosaura ojo", 3, 5), SFX("suspenso", 3), A("LULA", "senalar", 3, hacia=D), CARA("PIPO", "sorpresa", 3, 4),
        A("PIPO", "temblar", 4), A("TOTO", "agacharse", 5), A("TOTO", "mirar_camara", 5)],
    2: [*_V, GF, *DUERME, *_cast(("PIPO", (-0.9, 0.0)), ("ZUMBI", (0.9, 0.4)), ("TOTO", (-2.7, 0.2)), ("LULA", (-4.4, 1.0)), _DP),
        A("PIPO", "saltitos", 1), A("ZUMBI", "girar", 2), A("LULA", "senalar", 3, hacia="ball"), SFX("brillito", 3),
        A("TOTO", "mirar_camara", 4), A("TOTO", "saltitos", 4), A("PIPO", "senalar", 5, hacia="ball"), A("PIPO", "mirar_camara", 6)],
    3: [*_V, GF, *DUERME, *_cast(("PIPO", (-2.4, 0.4)), ("TOTO", (-4.4, 0.2)), ("ZUMBI", (0.0, -0.7)), _DP),
        G("twig28", (-1.0, -0.4), 0.26, 0, 3, solido=False, magia=True), G("twig28_rota", (-1.0, -0.4), 0.26, 4, solido=False, magia=True),
        WALK("PIPO", (-0.7, 0.9), 0), WALK("TOTO", (-2.8, 0.0), 1), *_pasos(0, 1), A("ZUMBI", "senalar", 2, hacia="twig28"),
        A("TOTO", "mirar_camara", 3), WALK("TOTO", (-1.3, -0.1), 3, delay=0.6), SFX("crac", 4), CARA("TOTO", "sorpresa", 4), A("TOTO", "saltar_alto", 4),
        A("PIPO", "temblar", 5), CARA("PIPO", "sorpresa", 5, 6), A("PIPO", "saltitos", 7)],
    4: [*_V, GF, *DUERME, *_cast(("TOTO", (-4.0, 0.0)), ("PIPO", (-2.4, 0.2)), ("LULA", (-4.6, 1.6)), ("ZUMBI", (1.3, 0.6)), _DP),
        G("leaves28", (-0.9, 0.0), 0.42, 0, solido=False), G("leaves28", (-2.0, 1.6), 0.36, 0, solido=False),
        A("LULA", "senalar", 0, hacia="leaves28"), WALK("PIPO", (-0.9, 0.35), 1), SFX("hojas", 1), WALK("PIPO", (0.0, 1.2), 2),
        CORRE("TOTO", (-1.1, 0.2), 2), A("TOTO", "saltitos", 2), SFX("hojas", 2), SFX("hojas", 2, at="mitad"),
        GIRO("PIPO", 3, 3, hacia="TOTO"), A("TOTO", "mirar_camara", 4), A("ZUMBI", "girar", 5), WALK("ZUMBI", (1.1, 1.0), 6)],
    5: [*_V, GF, CAM("general", 0, fija=True), *[CAM("detalle", k) for k in (1, 5, 6, 7)], CAM("general", 9, fija=True), *DUERME, *_cast(("ZUMBI", (-0.6, 1.4)), ("PIPO", (-2.8, 0.2)), ("TOTO", (-4.6, 0.2)), _DP),
        WALK("ZUMBI", (0.2, 1.8), 0, libre=True), CORRE("ZUMBI", (1.15, 2.0), 1, libre=True), A("ZUMBI", "temblar", 2),
        CORRE("ZUMBI", (-1.6, 1.2), 3, libre=True), SFX("whoosh", 3), A("ZUMBI", "girar", 4), A("PIPO", "senalar", 5, hacia=D),
        CORRE("ZUMBI", (1.15, 2.0), 6, libre=True), A("ZUMBI", "temblar", 7), CORRE("ZUMBI", (-1.4, 0.6), 8, libre=True), SFX("whoosh", 8),
        A("ZUMBI", "girar", 9), dict(mode="rafaga", who=D, frm=3, lado=-1), dict(mode="rafaga", who=D, frm=8, lado=-1),
        CARA("TOTO", "sorpresa", 1, 4), CARA("PIPO", "sorpresa", 1, 4)],
    6: [*_V, CAM("izq"), *_cast(("PIPO", (-3.9, 0.6)), ("LULA", (-2.2, 0.6)), ("TOTO", (-5.8, 0.6)), ("ZUMBI", (-0.8, 0.8))),
        A("PIPO", "senalar", 0, hacia="arbusto"), A("LULA", "brazos_arriba", 1), A("ZUMBI", "senalar", 2, hacia="LULA"),
        A("TOTO", "saltitos", 3), A("LULA", "girar", 4), dict(sp="lluvia", em="•", mode="rain", n=24, frm=5, hasta=6),
        A("PIPO", "senalar", 5, hacia="LULA"), A("LULA", "mirar_camara", 6), A("LULA", "temblar", 6)],
    7: [*_V, GF, *[CAM("general", k, fija=True) for k in (0, 1, 3, 5)], CAM("abajo", 6), CAM("detalle", 7), *DUERME, *_cast(("LULA", (-1.6, 1.2)), ("PIPO", (-2.9, 0.1)), ("TOTO", (-4.7, 0.2)), ("ZUMBI", (-0.9, -0.6)), _DP),
        WALK("LULA", (0.6, 1.9), 0, libre=True), A("PIPO", "brazos_arriba", 1), A("LULA", "temblar", 2), A("ZUMBI", "senalar", 3, hacia="LULA"),
        dict(sp="lluvia", em="•", mode="rain", n=10, frm=4, hasta=4), SFX("plop", 4), WALK("LULA", (-0.6, 1.4), 5),
        CARA("PIPO", "sorpresa", 5, 7), CARA("TOTO", "sorpresa", 5, 7), SFX("suspenso", 5), A("PIPO", "temblar", 6), A("TOTO", "temblar", 6),
        dict(mode="rafaga", who=D, frm=7, lado=-1), SFX("trueno", 7), SFX("whoosh", 7), *[A(w, "girar", 7) for w in ("PIPO", "TOTO", "ZUMBI", "LULA")],
        CORRE("PIPO", (-4.6, 0.3), 7), CORRE("TOTO", (-6.4, 0.2), 7), CORRE("ZUMBI", (-3.4, -0.4), 7), CORRE("LULA", (-3.2, 1.4), 7)],
    8: [*_V, CAM("izq"), *_cast(("TOTO", (-3.6, 0.4)), ("PIPO", (-1.8, 0.4)), ("ZUMBI", (-0.2, 0.6)), ("LULA", (-5.6, 0.8))),
        A("TOTO", "caer", 0), A("PIPO", "caer", 1), WALK("ZUMBI", (0.5, 0.2), 2), A("ZUMBI", "girar", 2), CARA("LULA", "triste", 3),
        A("LULA", "agacharse", 3), A("TOTO", "saltitos", 4), A("TOTO", "mirar_camara", 4), A("PIPO", "senalar", 5, hacia="derecha"),
        A("PIPO", "saltitos", 7)],
    10: [*_V, CAM("izq"), *_cast(("TOTO", (-3.0, 0.4)), ("PIPO", (-1.0, 0.4)), ("ZUMBI", (0.6, 0.6)), ("LULA", (-5.2, 0.8))), ARB(),
         A("TOTO", "saltar_alto", 0), CARA("PIPO", "sorpresa", 1), A("PIPO", "senalar", 1, hacia="TOTO"), A("TOTO", "mirar_camara", 2),
         A("ZUMBI", "girar", 3), A("TOTO", "balancearse", 4), A("LULA", "mirar_camara", 5), WALK("TOTO", (-1.4, -1.0), 6), SFX("hojas", 6)],
    11: [*_V, GF, *DUERME, *_cast(("TOTO", (-1.6, 0.6)), ("PIPO", (-3.4, 0.2)), ("ZUMBI", (-4.8, 0.6)), _DP), ARB(),
         CAM("general", 4, fija=True, abierto=True), CAM("general", 5), WALK("TOTO", (0.7, 2.3), 0), SFX("hojas", 0), POSE(D, "Rosaura lengua", 4, 4), SFX("nam", 1), A("TOTO", "mirar_camara", 2),
         A("PIPO", "senalar", 3, hacia="TOTO"), SFX("pegote", 4), A("TOTO", "temblar", 5), CARA("TOTO", "sorpresa", 4, 5), A("ZUMBI", "girar", 6),
         A("PIPO", "senalar", 7, hacia="ball")],
    12: [*_V, GF, PELOTA(), *_cast(("TOTO", (0.4, 0.2)), ("PIPO", (-2.8, 0.2)), ("LULA", (-4.6, 0.8)), ("ZUMBI", (-1.4, 1.2)), _DP), ARB(),
         OBJ("huevo", "egg28", en=HUE, alto=0.98, pasa=[("agarra", "TOTO", 1)]),
         A("TOTO", "balancearse", 0), A("LULA", "senalar", 2, hacia="TOTO"), CORRE("TOTO", (-1.4, -0.6), 3), CORRE("TOTO", (-3.8, -1.0), 4),
         A("PIPO", "brazos_arriba", 4), CARA("PIPO", "sorpresa", 4), A("ZUMBI", "girar", 6)],
    13: [*_V, CAM("izq"), *_cast(("TOTO", (-3.0, 0.4)), ("PIPO", (-1.0, 0.4)), ("LULA", (-5.0, 0.8)), ("ZUMBI", (0.6, 0.6))),
         OBJ("huevo", "egg28", en=("mano", "TOTO"), alto=0.98), A("TOTO", "saltitos", 0), A("PIPO", "brazos_arriba", 1), A("PIPO", "saltitos", 1),
         A("ZUMBI", "girar", 2), A("LULA", "senalar", 3, hacia="TOTO"), A("TOTO", "mirar_camara", 4), SFX("caja", 5), CARA("PIPO", "sorpresa", 5),
         A("PIPO", "senalar", 5, hacia="TOTO"), CARA("TOTO", "sorpresa", 6), SFX("caja", 6)],
    14: [*_V, CAM("izq"), *_cast(("ZUMBI", (0.2, 0.6)), ("TOTO", (-3.9, 0.5)), ("LULA", (-6.0, 0.8)), ("PIPO", (-1.0, 0.4)), ("ABU", (2.0, 0.6))),
         OBJ("huevo", "egg28", en=("mano", "TOTO"), alto=0.98, pasa=[("suelta", (-2.0, -0.6), 0)]),
         A("ZUMBI", "senalar", 0, hacia="huevo"), A("LULA", "senalar", 1, hacia="huevo"), A("PIPO", "saltar_alto", 2), SFX("tada", 2), CARA("PIPO", "sorpresa", 2),
         CARA("TOTO", "sorpresa", 3, 4), A("PIPO", "brazos_arriba", 4), SFX("suspenso", 4), A("TOTO", "agacharse", 5), WALK("ABU", (0.6, 0.0), 6)],
    15: [*_V, CAM("izq"), *_cast(("ABU", (0.0, 0.2)), ("TOTO", (-3.9, 0.4)), ("PIPO", (2.0, 0.4)), ("LULA", (-6.6, 0.8)), ("ZUMBI", (3.4, 0.8))),
         OBJ("huevo", "egg28", en=(-2.0, -0.6), alto=0.98, pasa=[("agarra", "TOTO", 6)]),
         A("ABU", "agacharse", 0), A("LULA", "mirar_camara", 1), GIRO("ABU", 2, 2, hacia="TOTO"), CARA("TOTO", "sorpresa", 3), A("TOTO", "temblar", 3),
         A("PIPO", "mirar_camara", 4), A("ABU", "brazos_arriba", 5)],
    17: [*_V, GF, *_cast(("PIPO", (-1.6, 0.4)), ("TOTO", (-3.8, 0.2)), ("ZUMBI", (0.6, 0.6)), ("LULA", (-5.4, 0.8))),
         OBJ("huevo", "egg28", en=("mano", "TOTO"), alto=0.98, pasa=[("tira", (0.2, -1.4), 5, dict(arco=0.45))]),
         WALK("PIPO", (-0.2, 0.6), 0), WALK("TOTO", (-2.4, 0.0), 1), *_pasos(1), A("ZUMBI", "senalar", 2, hacia="TOTO"), A("TOTO", "girar", 3),
         A("LULA", "brazos_arriba", 4), CARA("TOTO", "sorpresa", 5, 6), A("PIPO", "saltar_alto", 6), CARA("PIPO", "sorpresa", 5, 6)],
    18: [*_V, GF, *_cast(("TOTO", (-4.6, 0.2)), ("ZUMBI", (-2.6, 1.6)), ("PIPO", (-1.4, 0.4)), ("LULA", (4.4, 1.6))),
         _vuela("egg28", 0, [dict(obj=(-3.0, -0.8, 0.0)), dict(obj=(-1.0, -1.2, 0.0)), dict(obj=(1.0, -0.8, 0.0)), dict(obj=(2.6, 0.6, 0.0)),
                              dict(obj=(3.2, 1.0, 0.0)), dict(obj=(2.8, 0.4, 0.0))], 7, 0.15, rueda=True),
         CORRE("TOTO", (-2.6, 0.2), 0), CORRE("ZUMBI", (-0.4, 1.8), 1), CORRE("TOTO", (-1.2, 1.6), 1), CORRE("PIPO", (0.6, 0.6), 2), SFX("boing", 2),
         A("LULA", "senalar", 3, hacia="derecha"), CARA("PIPO", "sorpresa", 3), A("PIPO", "mirar_camara", 4), *[A(w, "estirarse", 5) for w in ("PIPO", "TOTO", "LULA")],
         SFX("whoosh", 5), A("PIPO", "saltitos", 6)],
    19: [*_V, GF, *_cast(("TOTO", (-1.7, 0.2)), ("PIPO", (1.7, 0.2)), ("LULA", (-3.6, 0.8)), ("ZUMBI", (3.1, 1.4))),
         G("egg28", (0, -0.4), 0.98, 0, 1, brinca=[(1, 2)], magia=True, mostrar=True), G("egg28_crack", (0, -0.4), 0.98, 2, 4, brinca=[(2, 1), (3, 3), (4, 2)], magia=True, mostrar=True),
         G("egg28_eyes", (0, -0.4), 0.98, 5, brinca=[(5, 1), (7, 4)], magia=True, mostrar=True),
         A("TOTO", "alcanzar", 0), SFX("clic", 0, at="mitad"), SFX("caja", 1), A("LULA", "senalar", 2, hacia="egg28_crack"), SFX("crac", 2), SFX("crac", 3),
         SFX("crac", 3, at="mitad"), A("ZUMBI", "girar", 3), A("TOTO", "saltar_alto", 4), CARA("TOTO", "sorpresa", 4, 5), SFX("crac", 5), A("LULA", "senalar", 5, hacia="egg28_eyes"),
         CARA("PIPO", "sorpresa", 5), A("PIPO", "mirar_camara", 6), *[A(w, "brazos_arriba", 7) for w in ("PIPO", "TOTO")]],
    20: [*_V, GF, *_cast(("TOTO", (-1.9, 0.2)), (RR, (0, -0.4)), ("PIPO", (1.9, 0.2)), ("ZUMBI", (3.4, 0.8)), ("LULA", (-3.8, 0.8))),
         _vuela("shell28", 0, [dict(obj=(0, -0.4, 1.0)), (0.42, 0.12), (0.30, 0.05), (0.18, -0.2)], 1, 0.16, gira=260),
         dict(sp="confetti", em="•", mode="rain", confeti=True, n=60, frm=0), SFX("tada", 0), SFX("crac", 0), A(RR, "saltar_alto", 0), CARA("TOTO", "sorpresa", 0, 2),
         A("LULA", "saltitos", 1), A("ZUMBI", "girar", 2), GIRO("PIPO", 3, 3, hacia=RR), GIRO(RR, 4, 4, hacia="TOTO"), A("TOTO", "saltitos", 5),
         A("PIPO", "senalar", 6, hacia="TOTO"), A("TOTO", "saltar_alto", 7), CARA("TOTO", "sorpresa", 7), SFX("suspenso", 7), WALK(RR, (-0.6, -0.5), 5)],
    21: [*_V, GF, CAM("general", 5, fija=True, abierto=True), CAM("general", 7, fija=True, abierto=True), *_cast(("TOTO", (-1.6, -0.2)), (RR, (-3.0, -0.2)), ("ZUMBI", (2.3, 1.6)), ("PIPO", (3.5, 0.8))),
         WALK("TOTO", (0.2, -0.2), 0), WALK(RR, (-1.2, -0.2), 1), *_pasos(0, 1), A("TOTO", "saltar_alto", 2), A(RR, "saltar_alto", 3), A("TOTO", "balancearse", 4),
         A("TOTO", "mirar_camara", 4), A(RR, "balancearse", 5), A("ZUMBI", "girar", 6), A("PIPO", "saltitos", 7)],
    22: [*_V, GF, *_cast((RR, (0.0, -0.6)), ("TOTO", (-1.9, 0.0)), ("PIPO", (1.9, 0.0)), ("ZUMBI", (0.4, 1.8)), ("LULA", (-4.0, 0.6))),
         POSE(RR, "Rorro llora", 0, 5), A("PIPO", "temblar", 1), CARA("PIPO", "sorpresa", 1), A("ZUMBI", "cabeza_abajo", 2), A("LULA", "balancearse", 4),
         A("TOTO", "girar", 6), A("TOTO", "balancearse", 6), A(RR, "saltar_alto", 7), A("TOTO", "saltitos", 7)],
    24: [*_V, GF, *_cast((RR, (-0.4, -0.6)), ("TOTO", (-2.3, 0.0)), ("PIPO", (1.4, 0.0)), ("ZUMBI", (3.8, 0.0))),
         GIRO(RR, 0, 0, hacia="TOTO"), A("TOTO", "estirarse", 1), A("PIPO", "senalar", 2, hacia="derecha"), A(RR, "mirar_camara", 3), A("PIPO", "mirar_camara", 4),
         A("TOTO", "saltar_alto", 5), CARA("TOTO", "sorpresa", 5), SFX("suspenso", 5), A("ZUMBI", "girar", 6), A("PIPO", "mirar_camara", 7), A("PIPO", "brazos_arriba", 7)],
    25: [*_V, GF, CAM("general", 1, fija=True, abierto=True), CAM("general", 2), PELOTA(), *_cast(("PIPO", (-1.6, 0.2)), ("TOTO", (-3.6, 0.2)), (RR, (0.1, 0.0)), ("ZUMBI", (-5.2, 0.8)), _DP),
         *[A(w, "brazos_arriba", 0) for w in ("PIPO", "TOTO")], A("TOTO", "mirar_camara", 2), A("PIPO", "mirar_camara", 3),
         *[A(w, "saltar_alto", 4) for w in ("PIPO", "TOTO", "ZUMBI", RR)], A("ZUMBI", "girar", 6)],
    26: [*_V, GF, PELOTA(), *_cast(("TOTO", (-1.4, 0.0)), ("PIPO", (-3.4, 0.2)), ("LULA", (-5.2, 0.8)), (RR, (0.4, -0.2)), _DP),
         ON("drum27", "TOTO", 0, at=(0.5, 0.8), w=0.5), ON("trumpet27", "PIPO", 0, at=(0.46, 0.475), w=0.95, mano=False, agarra=100, fijo=True), A("TOTO", "saltitos", 0),
         *[SFX("tambor", 0, at=a) for a in ("mitad",)], A("PIPO", "balancearse", 1), SFX("trompeta", 1, at="mitad"), SFX("tambor", 2), A("LULA", "brazos_arriba", 3), A(RR, "saltitos", 2),
         A("TOTO", "saltitos", 4), SFX("tambor", 4), A(RR, "saltitos", 4), A("PIPO", "senalar", 5, hacia=D)],
    27: [*_V, GF, CAM("general", 0, fija=True), CAM("abajo", 1), CAM("detalle", 2), CAM("detalle", 3), CAM("abajo", 4), CAM("izq", 5), CAM("izq", 6), PELOTA(), *_cast(("ZUMBI", (-0.6, 1.4)), ("TOTO", (-2.6, 0.2)), ("PIPO", (-4.4, 0.3)), ("LULA", (-5.6, 1.4)), _DP),
         ON("feather", "ZUMBI", 0, at=(0.85, 1.0), w=0.8, rot=200, fijo=True, mano=False), WALK("ZUMBI", (3.0, 3.6), 0, libre=True), A("ZUMBI", "saltitos", 1), A("ZUMBI", "saltitos", 2),
         SFX("pedito", 3), CARA("TOTO", "sorpresa", 3, 4), CARA("PIPO", "sorpresa", 3, 4), A("TOTO", "saltar_alto", 4), A("LULA", "temblar", 5), WALK("ZUMBI", (-1.2, 1.0), 5),
         A("PIPO", "saltitos", 6)],
    28: [*_VT, CAM("izq"), CAM("izq", 2, fija=True), CAM("izq", 4, fija=True), CAM("izq", 6, fija=True), TARDE, *_cast((RR, (-1.6, 0.0)), ("TOTO", (-3.2, 0.3)), ("PIPO", (0.2, 0.4)), ("ABU", (2.2, 0.2)), ("LULA", (-5.4, 0.8))),
         A("LULA", "agacharse", 0), POSE(RR, "Rorro llora", 1, 1), A(RR, "agacharse", 1), A("TOTO", "abrazar", 2, hacia=RR), A("PIPO", "mirar_camara", 3),
         CARA("TOTO", "sorpresa", 5), A("TOTO", "saltitos", 5), A("PIPO", "senalar", 7, hacia=RR)],
    29: [*_VT, GF, CAM("general", 1, fija=True), CAM("general", 2, fija=True, abierto=True), CAM("general", 3, fija=True, abierto=True), CAM("general", 4, fija=True, abierto=True), CAM("general", 5, fija=True, abierto=True), TARDE, PELOTA(), *_cast((RR, (-0.8, 0.8)), ("PIPO", (-2.6, 0.2)), ("TOTO", (-4.4, 0.2)), ("LULA", (-3.5, 2.4)), _DP),
         A("PIPO", "mirar_camara", 0), WALK(RR, (0.2, 2.2), 0), POSE(D, "Rosaura ojo", 2, 2), SFX("brillito", 2), A("LULA", "senalar", 2, hacia=D),
         POSE(D, "Rosaura acostada", 3, 5), CARA("PIPO", "sorpresa", 2, 3), CARA("TOTO", "sorpresa", 2, 5), A(RR, "saltar_alto", 4), A("TOTO", "saltitos", 5)],
    30: [*_VT, GF, CAM("general", 5, fija=True, abierto=True), TARDE, PELOTA(), *_cast((RS, ROS), (RR, (0.8, 0.4)), ("TOTO", (-2.8, 0.2)), ("PIPO", (-1.0, 0.0)), ("LULA", (-3.9, 2.2))),
         POSE(RS, "Rosaura rugido", 0), SFX("rugido", 0), SFX("trueno", 0), dict(mode="rafaga", who=RS, frm=0, lado=-1), *[A(w, "temblar", 0) for w in ("TOTO", "PIPO")],
         *[A(w, "saltar_alto", 1) for w in ("PIPO", "TOTO", "LULA")], CARA("TOTO", "sorpresa", 0, 2), CARA("PIPO", "sorpresa", 0, 2),
         A("PIPO", "saltitos", 3), WALK(RR, (1.2, 1.0), 4), POSE(RS, "Rosaura mimo", 4), A(RR, "saltar_alto", 5), POSE(RS, "Rosaura mimo", 6),
         dict(mode="sparkle", who=RR, frm=5)],
    31: [*_VT, GF, TARDE, PELOTA(), *_cast((RS, ROS), ("TOTO", (0.4, 0.4)), ("PIPO", (-1.6, 0.2)), (RR, (1.6, -0.6))),
         A("PIPO", "saltitos", 1), A("TOTO", "agacharse", 2), A("PIPO", "brazos_arriba", 3), GIRO("TOTO", 5, 5, ang=0), A("TOTO", "saltar_alto", 5),
         POSE(RS, "Rosaura mimo", 6, 6), dict(mode="sparkle", who="TOTO", frm=6), SFX("pegote", 6), CARA("TOTO", "sorpresa", 6, 7), A("TOTO", "temblar", 7), A(RR, "saltitos", 7)],
    32: [*_VT, GF, TARDE, *_cast(("PIPO", (0.6, 0.4)), ("TOTO", (-3.2, 0.0)), (RR, (-1.2, 1.4)), ("ZUMBI", (-4.8, 1.2)), (RS, ROS)),
         OBJ("pelota", "ball", en=(-0.6, -0.3), alto=0.62, pasa=[("patea", "TOTO", 2, dict(hacia=(2.4, -2.0), fuerza=4.2, alto=0.3))]),
         A("PIPO", "senalar", 0, hacia="pelota"), A(RR, "saltar_alto", 1), A("ZUMBI", "girar", 3), SFX("tada", 3), A(RR, "saltitos", 5), A("PIPO", "saltitos", 5)],
    33: [*_VN, GF, CAM("general", 5, fija=True, abierto=True), NOCHE, *_cast((RS, ROS), ("TOTO", (-1.0, 0.0)), (RR, (1.0, 0.2)), ("PIPO", (-3.0, 0.2)), ("LULA", (-4.8, 0.8))),
         A("LULA", "senalar", 0, hacia="cielo"), A(RR, "bostezar", 1), A("TOTO", "dormir", 2, hasta=5), A("PIPO", "senalar", 3, hacia="TOTO"), A("LULA", "mirar_camara", 4),
         POSE(RS, "Rosaura mimo", 1, 2)],
}


def _cerca(st, dy=-1.1):
    """Los amigos, más cerca de la cámara (se ven más grandes); lo que está junto a la nariz de Rosaura no se mueve."""
    def p(v):
        return (v[0], round(v[1] + dy, 2)) if isinstance(v, tuple) and len(v) == 2 and not isinstance(v[0], str) \
            and not (v[0] > 0.45 and v[1] > 0.9) and v not in (ROS, BOLA, HUE) else v
    for it in st:
        for k in ("at", "to", "en"):
            if k in it and it.get("mode") in ("pos", "ground", "walk", "vivo"):
                it[k] = p(it[k])
        if it.get("mode") == "vivo":
            it["pasa"] = [(e[0], p(e[1]) if e[0] in ("tira", "suelta") else e[1], *e[2:]) for e in it["pasa"]]
    return st


for _k in (0, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 17, 19, 20, 21, 22, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33):
    STAGE28[_k] = _cerca([dict(x) for x in STAGE28[_k]], -1.3 if _k in (6, 8, 10, 13, 14, 15, 19, 20, 21, 22, 24, 28) else -1.0)

"""Día 24 (lunes 21/12, 18:00): «¡La estrella de Toto quedó chueca!» — historia navideña 100 % original: en la mesa
de Abu cada amigo hace una estrella para la punta del árbol del pueblo; la de Toto queda chueca, mordida y llena de
brillantina, y Toto la quiere esconder.
Título: «¡La estrella de Toto quedó chueca! ⭐ ¿Irá en la punta del árbol? | Bombolín y sus amigos».
Subnicho «compararse / no tiene que ser perfecto»: lo que hago con cariño es único; no hace falta que sea igual al de
los demás («¡No es perfecto, es mejor!»). La promesa del título (¿irá en la punta?) se cumple al FINAL, de noche.

PRIMER EPISODIO CON LOS TRABAJOS CON LAS MANOS (trabajos.py, pedido del usuario el 19/12: «decían amasar, estirar,
la forma del hombrecito… y no se veía»): todo lo que se dice se VE:
- recortar: la tijera abre y cierra avanzando por el borde y la cartulina pasa por etapas (dibujada → a medio
  recortar → estrella) con recortes que caen; Toto recorta MORDIENDO (la boca abre y cierra, ñam, ñam);
- pintar: el pincel hace trazos y aparecen los lunares; Lula pinta con su lluvia de colores (gotas de todos los
  colores que caen sobre su estrella); Zumbi con el pincel colgando;
- pegar: el frasco de pegamento se inclina y caen gotitas; brillantina: el salero se sacude y caen brillitos;
- colgar: se estira hacia arriba y la estrella vuela hasta su rama del árbol;
- el control `revisar_acciones.py 24` tiene que dar 0 (ahora conoce amaso, recorto, pinto, pego, cuelgo…).

Retención (análisis del 19/12: lo que retiene es la música seguida):
- arranca con el ESTRIBILLO cantado (`adorno`, reggae navideño suave) y la primera escena = la miniatura (Toto con la
  boca muy abierta y su estrella chueca);
- la promesa antes de los 30 s; el estribillo vuelve antes del minuto y medio; la canción entera cuando esperan que
  se seque el pegamento;
- un gag de Toto cada minuto (muerde la cartulina, pinta la mesa, TODA la brillantina, la estrella pegada en la
  panza, el caminito de brillantina que lo delata);
- el juego del niño, dicho cuando se usa: tijerita con los dedos «¡tris, tras!», votar levantando la mano, contar
  «¡tres, dos, uno… ESTRELLA!» (las preguntas se contestan enseguida: nunca pausas en silencio).
"""
from trabajos import TRABAJO

MU = dict(mode="mundo")
CO = dict(mode="theme", name="cocina_navidad")
PS = dict(mode="theme", name="pueblo_sinestrella")   # la plaza con el árbol grande SIN estrella en la punta
TARDE = dict(mode="luz", nivel="atardecer", frm=0, at="inicio")
NOCHE = dict(mode="luz", nivel="bajita", frm=0, at="inicio")

# la mesa de Abu (cocina_navidad): rect x −2,05..2,05, y 1,45..3,75, alto 0,94. Trabajan DETRÁS de la mesa, de frente
# a la cámara (vista «detalle»), cada uno con su estrella delante.
DET = {"ZUMBI": (-2.9, 4.35), "PIPO": (-1.45, 4.5), "TOTO": (0.0, 4.35), "LULA": (1.45, 4.5), "ABU": (2.9, 4.35)}
OBJX = {"ZUMBI": -1.75, "PIPO": -0.95, "TOTO": 0.0, "LULA": 0.95, "ABU": 1.75}
FY = 3.05            # fila de las estrellas sobre la mesa
ARBOL = (-5.6, 6.0)  # el árbol grande del pueblo (punta a 5,15 de alto)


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


def EST(who, sp, frm=0, hasta=None, alto=0.36, **kw):
    """La estrella de who sobre la mesa, delante de su lugar."""
    return G(sp, (OBJX[who], FY), alto, frm, hasta, sobre="mesa", **kw)


def WALK(who, to, frm, **kw):
    return dict(mode="walk", who=who, to=to, frm=frm, **kw)


def ON(sp, who, frm=0, hasta=None, at=(0.45, 0.55), w=0.4, **kw):
    d = dict(sp=sp, em="•", mode="on", who=who, at=at, w=w, frm=frm, **kw)
    if hasta is not None:
        d["hasta"] = hasta
    return d


def COLGADA(sp, punto, frm, desde=None, frases=1, size=0.07):
    """Una estrella que vuela desde la cabeza de alguien hasta su lugar en el árbol (x, y, alto) y queda ahí."""
    pts = ([dict(who=desde, dy=-0.02)] if desde else []) + [dict(obj=punto)]
    return dict(sp=sp, em="•", mode="vuela", frm=frm, frases=frases, size=size, quieta=True, pts=pts)


def MESA_DETRAS(*quienes):
    return _cast(*[(w, DET[w]) for w in quienes])


S24 = [
    # 0 · ESTRIBILLO de entrada (primera escena = la miniatura: Toto con la boca muy abierta y su estrella chueca)
    ("SONGCLIP", "adorno", 0.0, 12.0),
    # 1 · la promesa (antes de los 30 s)
    ("room", ["⭐"], "ABU PIPO TOTO ZUMBI LULA:happy", [
        L("ABU", "¡Esta noche es Nochebuena! Y al árbol del pueblo le falta algo."),
        L("PIPO", "¡Le falta la estrella de la punta!"),
        L("ABU", "Cada uno hace una estrella. ¡La más especial va arriba!"),
        L("TOTO", "¡La mía! ¡La mía va a ser la más especial!"),
        L("ZUMBI", "¡Zzzí! ¡A la mesa, a hacer estrellas!")]),
    # 2 · Bombolín recorta (la tijera abre y cierra; la cartulina pasa a estrella) — el niño hace tijerita
    ("room", ["✂️"], "PIPO ABU TOTO LULA:happy", [
        L("PIPO", "Mi cartulina amarilla… ¡y la tijera de puntas redondas!"),
        L("PIPO", "¡Recorto con cuidado! ¡Tris, tras, tris, tras!"),
        L("PIPO", "¡Haz tijerita con los dedos! ¡Tris, tras!"),
        L("ABU", "¡Muy bien! Las tijeras, despacito y con un grande cerca."),
        L("PIPO", "¡Listo! ¡Una estrella amarilla!")]),
    # 3 · Toto recorta MORDIENDO (gag) → queda chueca
    ("room", ["😋"], "TOTO LULA:happy ZUMBI PIPO", [
        L("TOTO", "¡Yo no tengo manos… pero tengo dientes!"),
        L("TOTO", "¡Ñam, ñam, ñam! ¡Recorto mordiendo!"),
        L("LULA", "¡Ja, ja! ¡Toto, la cartulina no se come!"),
        L("TOTO", "¡Ta-dá! ¡Mi estrella roja!"),
        L("ZUMBI", "Zzzí… ¡tiene una punta más larga que otra!"),
        L("TOTO", "¿Chueca? ¡Uy, uy, uy! No importa… ¡a pintar!")]),
    # 4 · el estribillo vuelve (antes del minuto y medio)
    ("SONGCLIP", "adorno", 24.2, 36.2),
    # 5 · pintar: Lula con su lluvia de colores, Zumbi con el pincel, Bombolín lunares
    ("room", ["🎨"], "LULA:happy ZUMBI PIPO ABU", [
        L("LULA", "¡Yo pinto con mi lluvia de colores! ¡Plic, plic, plic!"),
        L("LULA", "¡Miren! ¡Un arcoíris en mi estrella!"),
        L("ZUMBI", "¡Yo pinto rayitas, como las mías! ¡Zzzí!"),
        L("PIPO", "¡Y yo pinto lunares azules! ¡Chiqui, chiqui!"),
        L("PIPO", "¿Qué color te gusta a ti? ¡A mí, el azul!"),
        L("ABU", "¡Qué estrellas tan alegres!")]),
    # 5b · gag: la lluvia de colores de Lula moja a todos
    ("room", ["🌧️"], "LULA:happy ZUMBI PIPO ABU", [
        L("LULA", "¡Más lluvia de colores! ¡Plic, plic, plic, plic!"),
        L("ZUMBI", "¡Zzzí! ¡Lula, me mojas las alas!"),
        L("PIPO", "¡Y a mí también! ¡Ja, ja! ¡Estoy de colores!"),
        L("LULA", "¡Uy, perdón! ¡Ya paro la lluvia!"),
        L("ABU", "¡Qué estrellas tan mojaditas… y tan alegres!")]),
    # 6 · Toto pinta… con la panza (gag): la pintura se sale de la estrella
    ("room", ["🟢"], "TOTO LULA:happy ABU PIPO", [
        L("TOTO", "¡Yo también pinto! ¡De verde! ¡Plaf, plaf!"),
        L("TOTO", "¡Uy! ¡La pintura se salió de la estrella!"),
        L("LULA", "¡Ja, ja! ¡Pintaste la mesa también!"),
        L("ABU", "No pasa nada, Toto. ¡La mesa se limpia!"),
        L("TOTO", "¡Uy, uy, uy! ¡Mi estrella tiene manchas!")]),
    # 7 · pegar y brillantina: Abu pega perlitas; Toto echa TODA la brillantina (gag)
    ("room", ["✨"], "ABU TOTO ZUMBI PIPO", [
        L("ABU", "Ahora pegamos las perlitas. Una gotita… ¡y listo!"),
        L("TOTO", "¡Yo echo brillantina! ¡Fiu, fiu, fiu!"),
        L("TOTO", "Un poquito más… y otro poquito… ¡y TODA!"),
        L("ZUMBI", "¡Zzzí! ¡Hay brillantina hasta en mis alas!"),
        L("PIPO", "¡Ja, ja! ¡Toto, tu estrella es una montaña de brillos!"),
        L("ABU", "Ahora esperamos que se seque el pegamento… ¡cantando!")]),
    # 8 · la canción entera mientras se seca el pegamento
    ("SONG", "adorno"),
    # 9 · ya secas, paradas con su cintita: se comparan → Toto se pone triste
    ("room", ["⭐"], "LULA:happy TOTO PIPO ZUMBI ABU", [
        L("LULA", "¡Ya están secas! ¡Miren todas juntas!"),
        L("TOTO", "La de Bombolín es derechita… la de Lula es un arcoíris…"),
        L("TOTO", "Y la mía… está chueca y pegajosa."),
        L("TOTO", "¡Es la más fea de todas!"),
        L("PIPO", "¡No, Toto! ¡Es tu estrella! ¡La hiciste tú!"),
        L("TOTO", "¡No quiero que la vea nadie! ¡La escondo!")]),
    # 10 · la estrella se le pega en la panza (gag) y se va triste
    ("room", ["😢"], "TOTO LULA:sad ZUMBI ABU", [
        L("TOTO", "¡Uy! ¡Mi estrella quedó en mi panza! ¡Pegajosa!"),
        L("LULA", "Toto… ¿estás triste?"),
        L("TOTO", "¡Sí! ¡Nunca me sale nada bien!"),
        L("ABU", "Toto, ven, dame la patita…"),
        L("TOTO", "¡No! ¡Me voy a esconder con mi estrella fea!"),
        L("ZUMBI", "¡Zzzí! ¡Toto, espera!")]),
    # 10b · cuentan las estrellas de la mesa con el niño: ¡falta la de Toto!
    ("room", ["⭐"], "ABU PIPO LULA:sad ZUMBI", [
        L("ABU", "Toto se fue… y se llevó su estrella."),
        L("PIPO", "¡Contemos las estrellas de la mesa! ¡Cuenta conmigo!"),
        L("PIPO", "Una, dos, tres, cuatro…"),
        L("LULA", "¡Falta una! ¡Falta la estrella de Toto!"),
        L("ZUMBI", "¡Zzzí! ¡Vamos a buscarlo! ¡Rápido!")]),
    # 10c · Toto solo en la plaza, al atardecer: quiere esconder la estrella y no se le despega
    ("snow", ["🙈"], "TOTO", [
        L("TOTO", "Aquí nadie me ve. ¡Escondo mi estrella en la nieve!"),
        L("TOTO", "¡Uy! ¡No sale! ¡Sigue pegada en mi panza!"),
        L("TOTO", "¡Me escondo debajo del árbol grande!"),
        L("TOTO", "Mi estrella chueca… nadie la quiere."),
        L("TOTO", "¡Uy, uy, uy! Hace frío… ¡Brrr!")]),
    # 10d · los amigos buscan a Toto en la plaza (Zumbi mira desde arriba)
    ("snow", ["🔎"], "PIPO LULA:sad ZUMBI ABU", [
        L("PIPO", "¡Toto! ¡Totooo! ¿Dónde estás?"),
        L("ZUMBI", "¡Zzzí! ¡Yo miro desde arriba, volando!"),
        L("LULA", "¿Detrás de la casita? ¡No, no está!"),
        L("ABU", "Toto no contesta… debe estar muy triste."),
        L("ZUMBI", "¡Desde aquí arriba veo algo que brilla!")]),
    # 11 · el caminito de brillantina (al atardecer, en la plaza del pueblo)
    ("snow", ["✨"], "PIPO LULA:sad ZUMBI ABU", [
        L("ZUMBI", "¡Zzzí! ¡Ya bajé! ¿Qué será eso?"),
        L("LULA", "¡Miren el piso! ¡Brillitos en la nieve!"),
        L("PIPO", "¡Es la brillantina de Toto! ¡Sigamos el caminito!"),
        L("PIPO", "¿Tú lo ves? ¡Ahí! ¡Debajo del árbol grande!"),
        L("ABU", "Vamos despacito. Toto está triste.")]),
    # 12 · el estribillo (suave, mientras se acercan)
    ("SONGCLIP", "adorno", 48.4, 60.4),
    # 13 · debajo del árbol: la primera estrella de Abu
    ("snow", ["🐢"], "TOTO ABU PIPO LULA:sad", [
        L("TOTO", "Mi estrella es fea. No va en ningún árbol."),
        L("ABU", "Toto, ¿sabes qué traje? Mi primera estrella."),
        L("ABU", "La hice cuando era una tortuguita, así de chiquita."),
        L("TOTO", "¡Está chueca! ¡Y gastada! ¡Como la mía!"),
        L("ABU", "Sí. Y es mi favorita. Cada Navidad va primero en el árbol."),
        L("ABU", "Lo que se hace con cariño no tiene que ser perfecto."),
        L("PIPO", "¡Tu estrella es única! ¡Nadie tiene una igual!")]),
    # 14 · Toto se anima; la votación (el niño levanta la mano y se contesta enseguida)
    ("snow", ["🙋"], "TOTO:happy LULA:happy ZUMBI PIPO ABU", [
        L("TOTO", "¿Entonces… mi estrella puede ir en el árbol?"),
        L("LULA", "¡Yo voto por la estrella de Toto para la punta!"),
        L("ZUMBI", "¡Zzzí! ¡Yo también! ¡Bien arriba!"),
        L("PIPO", "¡Levanta la mano si votas por Toto! ¡Así!"),
        L("PIPO", "¡Ganó Toto! ¡Su estrella va en la punta!"),
        L("TOTO", "¡Uy, uy, uy! ¡Mi estrella chueca en la punta!")]),
    # 14b · despegar la estrella de la panza: todos tiran (gag y cuenta con el niño)
    ("snow", ["⭐"], "TOTO:happy PIPO LULA:happy ZUMBI ABU", [
        L("ABU", "Pero primero… ¡hay que despegar la estrella de tu panza!"),
        L("PIPO", "¡Yo tiro! ¡Fuerza, fuerza!"),
        L("TOTO", "¡Ja, ja! ¡No sale! ¡Me hace cosquillas!"),
        L("PIPO", "¡Tiremos todos juntos! ¡Uno, dos, tres!"),
        L("ALL", "¡PLOP!"),
        L("TOTO", "¡Salió! ¡Gracias, amigos!")]),
    # 14c · Abu le limpia la nieve a la estrella frotando: vuelve a brillar
    ("snow", ["✨"], "TOTO:happy ABU PIPO LULA:happy", [
        L("TOTO", "¡Ay! ¡Mi estrella está llena de nieve!"),
        L("ABU", "Yo te ayudo. Le froto la nieve… ¡suavecito!"),
        L("PIPO", "¡Mira! ¡Brilla otra vez!"),
        L("TOTO", "¡Gracias, Abu Tortu! ¡Mi estrella chueca brilla!")]),
    # 15 · se hace de noche: cada uno cuelga su estrella en el árbol
    ("snow", ["⭐"], "PIPO LULA:happy ABU ZUMBI TOTO:happy", [
        L("ABU", "Ya es de noche. ¡A colgar las estrellas!"),
        L("PIPO", "¡Yo la cuelgo aquí abajo! ¡Clic!"),
        L("LULA", "¡Y yo la cuelgo al ladito! ¡Arcoíris!"),
        L("ABU", "Y mi estrella vieja, en el medio, como siempre."),
        L("ZUMBI", "¡Zzzí! ¡La mía la cuelgo bien alto, volando!")]),
    # 15b · la estrella de Toto pesa por la brillantina: Lula ayuda con su viento (mini-peligro antes del final)
    ("snow", ["🐝"], "ZUMBI PIPO TOTO:happy LULA:happy", [
        L("ZUMBI", "¡Zzzí! ¡Yo la subo! ¡Arriba!"),
        L("ZUMBI", "¡Uf! ¡Pesa mucho! ¡Es la brillantina!"),
        L("LULA", "¡Te ayudo con mi viento! ¡Fuuuu!"),
        L("ZUMBI", "¡Zzzí! ¡Ahora sí puedo volar!"),
        L("TOTO", "¡Vuela, Zumbi! ¡Vuela con mi estrella!")]),
    # 16 · ¡LA ESTRELLA DE LA PUNTA! (cuenta con los chicos)
    ("snow", ["🌟"], "ZUMBI PIPO TOTO:happy LULA:happy ABU", [
        L("ZUMBI", "¡Ya llego! ¡La pongo en la punta!"),
        L("PIPO", "¡Cuenta con nosotros! ¡Tres, dos, uno…!"),
        L("ALL", "¡ESTRELLA!"),
        L("TOTO", "¡Brilla! ¡Mi estrella chueca brilla!"),
        L("ABU", "¡Es la estrella más especial del pueblo!"),
        L("LULA", "¡No es perfecta… es mejor! ¡Es de Toto!")]),
    # 17 · el estribillo final, bailando bajo el árbol
    ("SONGCLIP", "adorno", 81.35, 94.9),
    # 18 · cierre
    ("snow", ["⭐"], "PIPO TOTO:happy LULA:happy ZUMBI ABU", [
        L("PIPO", "¿Y tú? ¿Qué hiciste tú con cariño?"),
        L("TOTO", "¡Yo, una estrella chueca! ¡Ja, ja, ja!"),
        L("LULA", "¡La más linda de todas!"),
        L("PIPO", "¡Un, dos, tres, a descubrir otra vez!")]),
]

# ------------------------------------------------------------------ puesta en escena
# objetos de la mesa (los mismos dicts se usan en la escena y en su TRABAJO)
_y2 = EST("PIPO", "sheet24_y", 0)
_r3 = EST("TOTO", "sheet24_r", 0)
_l5 = EST("LULA", "blank24_l", 0)
_z5 = EST("ZUMBI", "blank24_z", 0)
_y5 = EST("PIPO", "star24_y", 0)
_r6 = EST("TOTO", "bite24_r", 0)
_a7 = EST("ABU", "star24_abu", 0)
_r7 = EST("TOTO", "paint24_r", 0)

# puntos del árbol donde cuelga cada estrella (x, y, alto) — el frente del árbol mira a la cámara
EN_ARBOL = {"PIPO": (-4.9, 4.2, 1.3), "LULA": (-6.3, 4.3, 1.5), "ABU": (-5.6, 4.6, 2.4), "ZUMBI": (-5.0, 5.0, 3.3),
            "TOTO": (ARBOL[0], ARBOL[1] - 0.15, 5.0)}
COLGADAS = {"PIPO": "up24_y", "LULA": "up24_l", "ABU": "old24_abu", "ZUMBI": "up24_z", "TOTO": "top24_toto"}
# caminito de brillantina en la nieve (de la entrada de la plaza hasta debajo del árbol)
CAMINITO = [(2.6, -1.8), (1.4, -0.9), (0.2, 0.0), (-1.0, 0.9), (-2.2, 1.7)]

_STAGE24_VIEJO = {
    # 1 · la promesa (cocina, plano general; Abu con la estrella de muestra)
    1: [MU, CO, CAM("general"),
        *_cast(("ABU", (2.4, 1.4)), ("PIPO", (-0.4, -0.4)), ("TOTO", (1.0, 0.2)), ("ZUMBI", (-2.0, 0.4)),
               ("LULA", (-3.2, 1.2))),
        ON("star24_abu", "ABU", 2, 2, w=0.35),
        A("ABU", "mirar_camara", 0), A("PIPO", "senalar", 1, hacia="cielo"), A("ABU", "senalar", 2, hacia="PIPO"),
        CARA("TOTO", "sorpresa", 3), A("TOTO", "saltar_alto", 3), SFX("boing", 3), A("ZUMBI", "girar", 4)],
    # 2 · Bombolín recorta (vista detalle: detrás de la mesa, de frente)
    2: [MU, CO, CAM("detalle"), *MESA_DETRAS("PIPO", "ABU", "TOTO", "LULA"),
        _y2, EST("TOTO", "sheet24_r", 0), EST("LULA", "blank24_l", 0),
        A("PIPO", "senalar", 0, hacia="sheet24_y"),
        *TRABAJO("PIPO", "recortar", _y2, 1, 2, etapas=["sheet24_y", "cut24_y", "star24_y"], color=(255, 205, 40)),
        A("PIPO", "mirar_camara", 2), SFX("tijera", 1), A("ABU", "senalar", 3, hacia="PIPO"),
        A("PIPO", "brazos_arriba", 4), dict(mode="sparkle", who="PIPO", frm=4)],
    # 3 · Toto recorta mordiendo
    3: [MU, CO, CAM("detalle"), *MESA_DETRAS("TOTO", "LULA", "ZUMBI", "PIPO"),
        _r3, EST("PIPO", "star24_y", 0), EST("LULA", "blank24_l", 0),
        A("TOTO", "mirar_camara", 0),
        *TRABAJO("TOTO", "morder", _r3, 1, 1, etapas=["sheet24_r", "bite24_r"], color=(225, 45, 55)),
        SFX("nam", 1), A("LULA", "saltar_alto", 2), A("TOTO", "brazos_arriba", 3), dict(mode="sparkle", who="TOTO", frm=3),
        A("ZUMBI", "senalar", 4, hacia="sheet24_r"), CARA("TOTO", "sorpresa", 5), A("TOTO", "temblar", 5)],
    # 5 · pintar: Lula llueve colores, Zumbi rayitas con el pincel, Bombolín lunares
    5: [MU, CO, CAM("detalle"), *MESA_DETRAS("ZUMBI", "PIPO", "LULA", "ABU"),
        _l5, _z5, _y5, EST("TOTO", "bite24_r", 0), EST("ABU", "star24_abu", 0), G("paints24", (0.0, 2.3), 0.22, 0, sobre="mesa"),
        *TRABAJO("LULA", "pintar", _l5, 0, 1, etapas=["blank24_l", "star24_l"], herramienta=None, fx="arcoiris",
                 desde=2.2),
        dict(mode="rain", n=14, frm=0, hasta=0),
        *TRABAJO("ZUMBI", "pintar", _z5, 2, 2, etapas=["blank24_z", "star24_z"], color=(40, 35, 45)),
        *TRABAJO("PIPO", "pintar", _y5, 3, 3, etapas=["star24_y", "star24_y_paint"], color=(60, 120, 240)),
        A("PIPO", "mirar_camara", 4), A("ABU", "brazos_arriba", 5)],
    # 6 · Toto pinta de verde (sin pincel: con la panza) y se sale de la estrella
    6: [MU, CO, CAM("detalle"), *MESA_DETRAS("TOTO", "LULA", "ABU", "PIPO"),
        _r6, EST("PIPO", "star24_y_paint", 0), EST("LULA", "star24_l", 0), EST("ABU", "star24_abu", 0),
        G("paints24", (0.0, 2.3), 0.22, 0, sobre="mesa"),
        *TRABAJO("TOTO", "pintar", _r6, 0, 1, etapas=["bite24_r", "paint24_r"], herramienta=None, fx="pintura",
                 color=(70, 190, 90)),
        SFX("plop", 0), CARA("TOTO", "sorpresa", 1), A("LULA", "saltar_alto", 2), A("ABU", "senalar", 3, hacia="bite24_r"),
        A("TOTO", "agacharse", 4)],
    # 7 · Abu pega perlitas; Toto echa TODA la brillantina
    7: [MU, CO, CAM("detalle"), *MESA_DETRAS("ZUMBI", "PIPO", "TOTO", "ABU"),
        _a7, _r7, EST("PIPO", "star24_y_paint", 0), EST("ZUMBI", "star24_z", 0),
        *TRABAJO("ABU", "pegar", _a7, 0, 0),
        *TRABAJO("TOTO", "brillantina", _r7, 1, 2, etapas=["paint24_r", "glue24_r"]),
        SFX("brillito", 2), A("ZUMBI", "temblar", 3), dict(mode="sparkle", who="ZUMBI", frm=3),
        A("PIPO", "senalar", 4, hacia="paint24_r"), A("ABU", "mirar_camara", 5)],
    # 9 · las cinco estrellas paradas, secas, con su cintita: Toto se compara
    9: [MU, CO, CAM("detalle"), *MESA_DETRAS("ZUMBI", "PIPO", "TOTO", "LULA", "ABU"),
        EST("ZUMBI", "up24_z", 0, alto=0.42), EST("PIPO", "up24_y", 0, alto=0.42), EST("LULA", "up24_l", 0, alto=0.42),
        EST("ABU", "star24_abu", 0), EST("TOTO", "top24_toto", 0, 5, alto=0.45, mostrar=True),
        A("LULA", "brazos_arriba", 0), A("TOTO", "senalar", 1, hacia="up24_y"), CARA("TOTO", "triste", 2, 3),
        A("TOTO", "agacharse", 3), A("PIPO", "abrazar", 4, hacia="TOTO"), A("TOTO", "temblar", 5)],
    # 10 · la estrella pegada en la panza; se va (cocina, plano general)
    10: [MU, CO, CAM("general"),
         *_cast(("TOTO", (0.6, 0.0)), ("LULA", (-1.4, 0.6)), ("ZUMBI", (-2.6, 0.0)), ("ABU", (2.6, 1.2))),
         ON("top24_toto", "TOTO", 0, 4, at=(0.0, 0.62), w=0.42, mano=False, detras=False),
         CARA("TOTO", "sorpresa", 0), A("TOTO", "temblar", 0), SFX("pegote", 0), CARA("TOTO", "triste", 1, 2),
         A("LULA", "senalar", 1, hacia="TOTO"), A("TOTO", "agacharse", 2),
         A("ABU", "senalar", 3, hacia="TOTO"), WALK("TOTO", "izquierda", 4, correr=True), SFX("whoosh", 4),
         A("ZUMBI", "brazos_arriba", 5)],
    # 11 · el caminito de brillantina, al atardecer en la plaza
    11: [MU, PS, TARDE, CAM("general"),
         *_cast(("PIPO", (3.4, -1.4)), ("LULA", (4.6, -0.4)), ("ZUMBI", (2.0, -2.0)), ("ABU", (5.4, -1.6))),
         *[G("glitterpile24", p, 0.14, 0, mostrar=(k == 1)) for k, p in enumerate(CAMINITO)],
         A("ZUMBI", "girar", 0), A("LULA", "senalar", 1, hacia="glitterpile24"), dict(mode="sparkle", who="LULA", frm=1),
         WALK("PIPO", (1.0, -0.8), 2), A("PIPO", "senalar", 3, hacia="arbol"), WALK("LULA", (2.2, 0.0), 3),
         WALK("ZUMBI", (0.4, -1.4), 3), A("ABU", "senalar", 4, hacia="PIPO")],
    # 13 · debajo del árbol: la primera estrella de Abu
    13: [MU, PS, TARDE, CAM("izq"),
         *_cast(("TOTO", (-3.0, 2.6)), ("ABU", (-1.4, 1.6)), ("PIPO", (-0.4, 0.4)), ("LULA", (0.6, 1.6))),
         ON("top24_toto", "TOTO", 0, at=(0.0, 0.62), w=0.42, mano=False, detras=False),
         ON("old24_abu", "ABU", 1, w=0.36),
         CARA("TOTO", "triste", 0), A("TOTO", "agacharse", 0), A("ABU", "senalar", 1, hacia="TOTO"),
         CARA("TOTO", "sorpresa", 3), A("ABU", "abrazar", 4, hacia="TOTO"), A("ABU", "mirar_camara", 5),
         A("PIPO", "brazos_arriba", 6)],
    # 14 · la votación (el niño levanta la mano)
    14: [MU, PS, TARDE, CAM("general"),
         *_cast(("TOTO", (-1.0, 1.0)), ("LULA", (-2.6, 1.8)), ("ZUMBI", (1.6, 0.4)), ("PIPO", (0.4, -0.6)),
                ("ABU", (2.8, 1.4))),
         ON("top24_toto", "TOTO", 0, 5, at=(0.45, 0.55), w=0.42),
         A("LULA", "brazos_arriba", 1), A("ZUMBI", "brazos_arriba", 2), A("PIPO", "mirar_camara", 3),
         A("PIPO", "brazos_arriba", 3), A("ABU", "brazos_arriba", 3), A("PIPO", "saltar_alto", 4), SFX("tada", 4),
         A("TOTO", "saltar_alto", 5), CARA("TOTO", "sorpresa", 5)],
    # 15 · de noche: colgar las estrellas (se estiran y la estrella vuela hasta su rama)
    15: [MU, PS, NOCHE, CAM("izq"),
         *_cast(("PIPO", (-3.6, 3.2)), ("LULA", (-6.6, 3.4)), ("ABU", (-2.2, 2.2)), ("ZUMBI", (-4.4, 2.6)),
                ("TOTO", (-0.8, 1.6))),
         ON("top24_toto", "TOTO", 0, at=(0.45, 0.55), w=0.42),
         A("ABU", "senalar", 0, hacia="arbol"),
         A("PIPO", "colgar", 1, hacia="arbol"), COLGADA("up24_y", EN_ARBOL["PIPO"], 1, desde="PIPO"), SFX("clic", 1, at="fin"),
         A("LULA", "colgar", 2, hacia="arbol"), COLGADA("up24_l", EN_ARBOL["LULA"], 2, desde="LULA"),
         A("ABU", "colgar", 3, hacia="arbol"), COLGADA("old24_abu", EN_ARBOL["ABU"], 3, desde="ABU"),
         A("ZUMBI", "colgar", 4, hacia="arbol"), COLGADA("up24_z", EN_ARBOL["ZUMBI"], 4, desde="ZUMBI"), WALK("ZUMBI", (-4.6, 3.4), 4, alto=1.6, libre=True)],
    # 16 · la estrella de la punta: Zumbi la sube volando, cuenta regresiva y ¡brilla!
    16: [MU, PS, NOCHE, CAM("izq"),
         *_cast(("ZUMBI", (-3.0, 2.4)), ("PIPO", (-1.6, 1.2)), ("TOTO", (-0.4, 0.8)), ("LULA", (0.8, 1.6)),
                ("ABU", (-2.6, 0.6))),
         *[COLGADA(COLGADAS[w], EN_ARBOL[w], 0) for w in ("PIPO", "LULA", "ABU", "ZUMBI")],
         ON("top24_toto", "ZUMBI", 0, 0, at=(0.45, 0.85), w=0.6),
         WALK("ZUMBI", (-5.0, 4.6), 0, alto=4.2, libre=True, dur=2.6), A("ZUMBI", "colgar", 1, hacia="arbol"),
         COLGADA("top24_toto", EN_ARBOL["TOTO"], 1, frases=1, size=0.11),
         A("PIPO", "mirar_camara", 1), A("PIPO", "brazos_arriba", 2), A("LULA", "brazos_arriba", 2),
         dict(mode="sparkle", who="TOTO", frm=2), SFX("tada", 2), A("TOTO", "saltar_alto", 3), CARA("TOTO", "sorpresa", 3),
         A("ABU", "mirar_camara", 4), A("LULA", "girar", 5)],
    # 18 · cierre bajo el árbol con todas las estrellas
    18: [MU, PS, NOCHE, CAM("general"),
         *_cast(("PIPO", (-0.4, 0.0)), ("TOTO", (1.2, 0.6)), ("LULA", (-2.0, 0.8)), ("ZUMBI", (2.6, 0.2)),
                ("ABU", (-3.2, 1.6))),
         *[COLGADA(COLGADAS[w], EN_ARBOL[w], 0, size=(0.11 if w == "TOTO" else 0.07)) for w in COLGADAS],
         A("PIPO", "mirar_camara", 0), A("TOTO", "saltar_alto", 1), A("LULA", "abrazar", 2, hacia="TOTO"),
         A("PIPO", "brazos_arriba", 3)],
}

# índices nuevos (20/12: se sumaron 5 escenas para llegar a los 10 min sin estirar las que había)
_NUEVO = {i: (i if i <= 5 else i + 1 if i <= 10 else i + 3 if i <= 14 else i + 4 if i == 15 else i + 5) for i in range(19)}
STAGE24 = {_NUEVO[k]: v for k, v in _STAGE24_VIEJO.items()}

_l5b = EST("LULA", "star24_l", 0)
_EN_PANZA = dict(at=(0.0, 0.62), w=0.42, mano=False, detras=False)
STAGE24.update({
    # 5b · la lluvia de colores moja a Zumbi y a Bombolín
    6: [MU, CO, CAM("detalle"), *MESA_DETRAS("ZUMBI", "PIPO", "LULA", "ABU"),
        _l5b, EST("ZUMBI", "star24_z", 0), EST("PIPO", "star24_y_paint", 0), EST("ABU", "star24_abu", 0),
        *TRABAJO("LULA", "pintar", _l5b, 0, 2, herramienta=None, fx="arcoiris", desde=2.2),
        dict(mode="rain", n=18, frm=0, hasta=2),
        A("ZUMBI", "temblar", 1), A("PIPO", "girar", 2), A("LULA", "girar", 3), A("ABU", "brazos_arriba", 4)],
    # 10b · cuentan las estrellas de la mesa (falta la de Toto: su lugar está vacío)
    12: [MU, CO, CAM("detalle"), *MESA_DETRAS("ZUMBI", "PIPO", "LULA", "ABU"),
         EST("ZUMBI", "up24_z", 0, alto=0.42), EST("PIPO", "up24_y", 0, alto=0.42), EST("LULA", "up24_l", 0, alto=0.42),
         EST("ABU", "star24_abu", 0),
         A("ABU", "mirar_camara", 0), A("PIPO", "senalar", 1, hacia="up24_z"), A("PIPO", "senalar", 2, hacia="up24_l"),
         SFX("clic", 2), A("LULA", "temblar", 3), A("ZUMBI", "saltar_alto", 4), SFX("whoosh", 4)],
    # 10c · Toto solo en la plaza (atardecer): la estrella sigue pegada en la panza; se esconde debajo del árbol
    13: [MU, PS, TARDE, CAM("general"), *_cast(("TOTO", (1.6, -0.6))),
         ON("top24_toto", "TOTO", 0, 4, **_EN_PANZA),
         A("TOTO", "agacharse", 0), CARA("TOTO", "sorpresa", 1), A("TOTO", "temblar", 1), SFX("pegote", 1),
         WALK("TOTO", (-2.6, 2.4), 2), A("TOTO", "esconderse", 2), CARA("TOTO", "triste", 3),
         A("TOTO", "agacharse", 3), A("TOTO", "temblar", 4)],
    # 14b · todos tiran de la estrella hasta que sale: ¡PLOP!
    18: [MU, PS, TARDE, CAM("general"),
         *_cast(("TOTO", (-0.6, 0.8)), ("PIPO", (0.8, 0.2)), ("LULA", (-2.2, 1.4)), ("ZUMBI", (2.0, -0.2)),
                ("ABU", (-3.0, 0.4))),
         ON("top24_toto", "TOTO", 0, 3, **_EN_PANZA), ON("top24_toto", "PIPO", 4, 5, w=0.38),
         A("ABU", "senalar", 0, hacia="TOTO"), A("PIPO", "estirarse", 1, hacia="TOTO"), A("TOTO", "temblar", 2),
         A("PIPO", "estirarse", 3, hacia="TOTO"), A("ZUMBI", "estirarse", 3, hacia="TOTO"),
         A("PIPO", "caer", 4), SFX("plop", 4), A("LULA", "saltar_alto", 4), A("TOTO", "saltar_alto", 5),
         dict(mode="sparkle", who="TOTO", frm=5)],
    # 15b · la estrella pesa: Zumbi sube, baja, y con el viento de Lula vuela
    20: [MU, PS, NOCHE, CAM("izq"),
         *_cast(("ZUMBI", (-3.0, 2.4)), ("PIPO", (-1.6, 1.2)), ("TOTO", (-0.4, 0.8)), ("LULA", (0.8, 1.6))),
         ON("top24_toto", "ZUMBI", 0, 4, at=(0.45, 0.85), w=0.6),
         WALK("ZUMBI", (-3.2, 2.6), 0, alto=1.3, libre=True), WALK("ZUMBI", (-3.0, 2.4), 1, alto=0.3, libre=True),
         A("ZUMBI", "temblar", 1), CARA("ZUMBI", "sorpresa", 1), A("LULA", "estirarse", 2, hacia="ZUMBI"),
         dict(mode="sparkle", who="LULA", frm=2), SFX("whoosh", 2),
         WALK("ZUMBI", (-3.4, 2.8), 3, alto=2.0, libre=True), A("TOTO", "saltar_alto", 4)],
})

# 20/12 (2): otras 2 escenas (la búsqueda en la plaza y Abu frotando la estrella): corren los índices otra vez
STAGE24 = {(k if k <= 13 else k + 1 if k <= 18 else k + 2): v for k, v in STAGE24.items()}
_top20 = G("top24_toto", (-0.4, 0.2), 0.45, 0)
STAGE24.update({
    # 10d · buscan a Toto: Zumbi sube a mirar desde arriba y ve el brillo; Lula mira detrás de una casita
    14: [MU, PS, TARDE, CAM("general"),
         *_cast(("PIPO", (3.4, -1.4)), ("LULA", (4.6, -0.4)), ("ZUMBI", (2.0, -2.0)), ("ABU", (5.4, -1.6))),
         A("PIPO", "mirar_camara", 0), WALK("ZUMBI", (2.0, -1.6), 1, alto=2.0, libre=True),
         WALK("LULA", (5.0, 1.6), 2), A("LULA", "senalar", 2, hacia="cielo"), A("ABU", "agacharse", 3),
         A("ZUMBI", "senalar", 4, hacia="arbol"), dict(mode="sparkle", who="ZUMBI", frm=4)],
    # 14c · Abu frota la estrella para sacarle la nieve (brillitos), Toto salta contento
    20: [MU, PS, TARDE, CAM("general"),
         *_cast(("ABU", (-1.6, 0.8)), ("TOTO", (0.8, 0.6)), ("PIPO", (1.8, 0.0)), ("LULA", (-3.0, 1.4))),
         _top20, A("TOTO", "temblar", 0), CARA("TOTO", "sorpresa", 0),
         *TRABAJO("ABU", "frotar", _top20, 1, 1, fx="brillo"),
         A("PIPO", "senalar", 2, hacia="top24_toto"), dict(mode="sparkle", who="TOTO", frm=3), A("TOTO", "saltar_alto", 3)],
})

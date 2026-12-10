"""Día 17 (sábado 12/12): «¡Toto rompió el jarrón!» — el primer episodio LARGO (16–18 min), en dos actos, del
subnicho «emociones y rutinas»: decir la verdad cuando rompemos algo sin querer, pedir perdón y arreglarlo juntos.
Abre el segundo álbum de figuritas (tapa azul): la primera figurita es el jarrón con rayitas doradas.

Acto 1 (esconder y mentir): Toto rompe el jarrón de Abu con la pelota, esconde los pedacitos y dice mentiras cada vez
más graciosas (caramelos de uva, se lo llevó el viento, «yo soy el jarrón»), mientras Abu se acerca despacito como
buena tortuga. Le pesa la panza («una piedrita»), cantan «¡Digo la verdad!» y Toto confiesa. Canción del acto 1:
«verdad».
Acto 2 (arreglarlo juntos): hay que encontrar los cinco pedacitos (dos en la alfombra, uno pegado con miel en la
espalda de Toto, uno en el baúl con el osito y el último pegado a la pelota debajo de la cama) y pegarlos. El jarrón
se va armando en el mismo lugar (vase_half → vase_hole → vase_fixed). Canción del acto 2: «pedacito».

Retención (reglas del 5/12 al 9/12):
- el PRIMER CUADRO es la miniatura: Toto grande, sorprendido, al lado del jarrón; en la segunda frase, ¡CRASH!;
- el estribillo de «verdad» antes de los 30 s, y vuelve después de cada giro grande;
- explicación CORTA de cómo ayuda el niño: cuando Toto dice una mentira, gritar «¡Di la verdad, Toto!» (otro
  personaje lo grita enseguida: nunca hay pausas); en el acto 2, encontrar y contar los pedacitos (la pregunta se
  contesta enseguida);
- humor físico de Toto (pegote de miel, disfraz de jarrón que estornuda, trompo, se cae de cola);
- la promesa del título (¿podrán arreglarlo?) se cumple al FINAL: el último pedacito y el jarrón arreglado.
"""
MU = dict(mode="mundo")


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
    """objeto apoyado en el piso del cuarto (at = lugar o (x, y) del mundo)"""
    d = dict(sp=sp, em="•", mode="ground", at=at, alto=alto, frm=frm, **kw)
    if hasta is not None:
        d["hasta"] = hasta
    return d


def ON(sp, who, frm, hasta=None, at=(0.45, 0.55), w=0.32, **kw):
    """objeto que el personaje lleva"""
    d = dict(sp=sp, em="•", mode="on", who=who, at=at, w=w, frm=frm, **kw)
    if hasta is not None:
        d["hasta"] = hasta
    return d


def VUELA(pts, frm=0, frases=1, sp="ball", size=0.07, **kw):
    return dict(sp=sp, em="•", mode="vuela", pts=pts, frm=frm, frases=frases, size=size, **kw)


def SOBRE(x, y, alto, **kw):
    return dict(obj=(x, y, alto), **kw)


# dónde están las cosas en el cuarto
JARRON = (-1.7, -0.7)
JARRON_ALTO = 2.3          # el jarrón entero con los girasoles (más alto que Bombolín)
PED_ALFOMBRA = [(1.0, 0.0), (-0.1, 0.5)]
BAUL_OSITO = (-3.2, 1.2)
CAMA_PELOTA = (4.6, 2.5)


def JARRON_G(sp="vase_full", frm=0, hasta=None, **kw):
    alto = dict(vase_full=JARRON_ALTO, vase_fixed=JARRON_ALTO, vase_hole=JARRON_ALTO, vase_half=0.75,
                vase_broken=0.8)[sp]
    at = JARRON if sp != "vase_broken" else (JARRON[0] + 0.2, JARRON[1] - 0.3)
    return G(sp, at, alto, frm, hasta, mostrar=True, **kw)


def ALFOMBRA(frm=0, hasta=None, cuantos=2, **kw):
    return [G("shard", p, 0.5, frm, hasta, **kw) for p in PED_ALFOMBRA[:cuantos]]


def PELOTA_TOTO(frm=0, hasta=None):
    return ON("ball", "TOTO", frm, hasta, at=(0.5, 0.6), w=0.4)


def ESPALDA(frm=0, hasta=None):
    """el pedacito pegado con miel en la espalda de Toto (se asoma por el costado)"""
    d = VUELA([dict(who="TOTO", dx=0.075, dy=0.075)] * 2, frm, sp="shard", size=0.06, quieta=True)
    if hasta is not None:
        d["hasta"] = hasta
    return d


def GIRASOLES(frm=0, hasta=None):
    """el disfraz de jarrón: los girasoles arriba de la cabeza de Toto"""
    d = VUELA([dict(who="TOTO", dy=-0.15)] * 2, frm, sp="sunflowers", size=0.15, quieta=True)
    if hasta is not None:
        d["hasta"] = hasta
    return d


S17 = [
    # ───────────── ACTO 1: esconder y mentir ─────────────
    # 0 · GANCHO (= la miniatura): Toto, la pelota que rebota… ¡CRASH!
    ("room", ["⚽", "🏺"], "TOTO", [
        L("TOTO", "¡Uy, uy, uy! ¡La pelota rebota sola!"),
        L("TOTO", "¡Cuidado, jarrón!"),  # el ¡CRASH! lo hace el ruido, con la nube y los pedacitos
        L("TOTO", "¡Se rompió el jarrón de Abu! ¡Ay, no, no, no!"),
        L("TOTO", "¿Qué hago? ¡Abu lo quiere muchísimo!")]),
    # 1 · Bombolín le habla al niño: la explicación corta
    ("room", ["🏺"], "PIPO TOTO ZUMBI", [
        L("PIPO", "¡Hola! ¡Soy Bombolín! ¿Escuchaste ese ruido?"),
        L("PIPO", "¡Toto! ¿Qué pasó con el jarrón de Abu?"),
        L("TOTO", "¿Qué jarrón? ¡Yo no vi ningún jarrón!"),
        L("PIPO", "Si Toto no dice la verdad, grita fuerte:"),
        L("ZUMBI", "¡Di la verdad, Toto! ¡Zzzí!"),
        L("PIPO", "¡Así! ¡Y canta con nosotros!")]),
    ("SONGCLIP", "verdad", 0.0, 15.8),
    # 3 · Toto esconde los pedacitos
    ("room", ["🏺"], "TOTO PIPO", [
        L("TOTO", "¡Rápido! ¡Escondo los pedacitos!"),
        L("TOTO", "¡Dos en la alfombra! ¡Shhh!"),
        L("TOTO", "¡Uno en el baúl, con el osito!"),
        L("TOTO", "¡Y la pelota, debajo de la cama! ¡Fiuuu!"),
        L("PIPO", "Toto, esconder no arregla el jarrón…"),
        L("TOTO", "¡Shhh! ¡Nadie va a saber nada!")]),
    # 4 · Lula ve los pedacitos: «¡son caramelos de uva!»
    ("room", ["🏺"], "LULA:calm TOTO PIPO ZUMBI", [
        L("LULA", "¡Hola, amigos! ¿Qué hacen?"),
        L("LULA", "¿Y esos pedacitos morados en la alfombra?"),
        L("TOTO", "¡Son… caramelos de uva! ¡Ñam, ñam!"),
        L("ZUMBI", "¡Di la verdad, Toto! ¡Zzzí!"),
        L("LULA", "Los caramelos no tienen lunares amarillos…"),
        L("TOTO", "¡Uy, uy, uy! ¡Son caramelos de uva con lunares!"),
        L("PIPO", "¡Ja, ja, ja! ¡Esa no te la cree nadie!")]),
    # 5 · Abu se acerca (se oye, no se ve): despacito, como buena tortuga
    ("room", ["🏺"], "TOTO PIPO LULA:calm ZUMBI", [
        L("ABU", "¡Hola, chiquitos! ¡Ya voy a regar mis girasoles!"),
        L("TOTO", "¡Es Abu! ¡Uy, uy, uy! ¿Qué hacemos?"),
        L("ZUMBI", "¡Tranquilo! ¡Abu es lenta, lenta, lenta!"),
        L("LULA", "¡Es una tortuga! ¡Tenemos un ratito!"),
        L("ZUMBI", "¡Yo vuelo a ver dónde está! ¡Zzzí!"),
        L("ZUMBI", "¡Está en el jardín, oliendo una flor!")]),
    # 6 · el plan de la miel: el pedacito se le pega en la espalda
    ("room", ["🍯", "🏺"], "TOTO PIPO LULA:happy", [
        L("TOTO", "¡Ya sé! ¡Pego el jarrón con miel!"),
        L("PIPO", "¿Con miel? ¡La miel es para comer!"),
        L("TOTO", "¡Es pegajosa! ¡Pego, pego, pego!"),
        L("TOTO", "¡Uy! ¡El pedacito se me pegó en la espalda!"),
        L("LULA", "¡Ja, ja, ja! ¡Toto, eres un jarrón con patas!"),
        L("TOTO", "¡Y estoy todo pegajoso! ¡Pegote, pegote!")]),
    # 7 · Abu ya está en la puerta: «¡yo seré el jarrón!»
    ("room", ["🌻"], "ZUMBI PIPO TOTO LULA:calm", [
        L("ZUMBI", "¡Zzzí! ¡Abu ya está en la puerta del jardín!"),
        L("PIPO", "Toto, mejor le decimos la verdad a Abu."),
        L("TOTO", "¡No! ¡Abu se va a poner triste!"),
        L("TOTO", "¡Tengo otra idea! ¡Yo seré el jarrón!"),
        L("LULA", "¿Tú? ¿Un jarrón?"),
        L("TOTO", "¡Me pongo los girasoles en la cabeza! ¡Ta-dá!")]),
    # 8 · el jarrón NARANJA (pregunta de colores, contestada enseguida)
    ("room", ["🌻"], "TOTO PIPO ZUMBI LULA:happy", [
        L("PIPO", "¿De qué color es este jarrón?"),
        L("ZUMBI", "¡Naranja! ¡Naranja como una zanahoria!"),
        L("LULA", "¡Pero el jarrón de Abu era morado!"),
        L("TOTO", "¡Shhh! ¡Los jarrones no hablan!"),
        L("PIPO", "¡Ja, ja, ja! ¡Pero este sí habla!"),
        L("ZUMBI", "¡Ahí viene Abu! ¡Todos quietos!")]),
    ("SONGCLIP", "verdad", 29.6, 46.6),
    # 10 · llega Abu: el jarrón naranja estornuda
    ("room", ["🌻"], "ABU TOTO PIPO LULA:calm ZUMBI", [
        L("ABU", "¡Ya llegué! ¡Qué despacito camino!"),
        L("ABU", "Hola, mis girasoles… ¿Eh? ¿Mi jarrón es naranja?"),
        L("TOTO", "Ah… ah… ¡ACHÍS!"),
        L("ABU", "¡Y estornuda! ¿Toto? ¿Eres tú?"),
        L("TOTO", "¡No! ¡Soy un jarrón! ¡Un jarrón resfriado!"),
        L("LULA", "¡Di la verdad, Toto!")]),
    # 11 · «¡se lo llevó el viento!»: Abu se va a buscarlo, triste
    ("room", ["🌻"], "ABU TOTO PIPO LULA:sad", [
        L("ABU", "Toto, ¿dónde está mi jarrón morado?"),
        L("TOTO", "Eh… ¡se lo llevó el viento! ¡Fiuuu!"),
        L("ABU", "¿El viento? ¿Un jarrón tan grande?"),
        L("PIPO", "¡Di la verdad, Toto!"),
        L("ABU", "Bueno… voy a buscarlo afuera."),
        L("ABU", "Era mi jarrón favorito. Me lo regaló mi mamá.")]),
    # 12 · la piedrita en la panza
    ("room", ["🌻"], "TOTO LULA:sad PIPO ZUMBI", [
        L("TOTO", "Uy… me siento raro. Me pesa la panza."),
        L("TOTO", "Como si tuviera una piedrita adentro."),
        L("LULA", "Yo me puse gris. Estoy triste por Abu."),
        L("PIPO", "Eso pasa cuando no decimos la verdad, Toto."),
        L("ZUMBI", "¡Zzzí! ¡La verdad saca la piedrita!"),
        L("TOTO", "Pero… ¿y si Abu se enoja conmigo?")]),
    # 13 · invitación a cantar
    ("room", [], "PIPO LULA:calm TOTO ZUMBI", [
        L("PIPO", "¿Cantamos? ¡Cantar da valor!"),
        L("LULA", "¡Canta y baila con nosotros!"),
        L("TOTO", "¡Uno, dos, tres! ¡Digo la verdad!")]),
    ("SONG", "verdad"),
    # 15 · Toto junta valor; Abu vuelve sin el jarrón
    ("room", [], "TOTO PIPO LULA:calm ZUMBI ABU", [
        L("TOTO", "¡Ya no tengo miedo! ¡Bueno… un poquito!"),
        L("PIPO", "¡Vamos contigo! ¡Todos juntos!"),
        L("ABU", "No lo encontré… Busqué en el jardín y en el techo."),
        L("TOTO", "Abu… tengo que decirte algo."),
        L("TOTO", "Respiro… fuuu…")]),
    # 16 · la verdad
    ("room", ["❤️"], "TOTO ABU PIPO LULA:happy ZUMBI", [
        L("TOTO", "¡Fui yo! Jugaba con la pelota y rompí tu jarrón."),
        L("TOTO", "Fue sin querer. ¡Lo siento mucho, Abu!"),
        L("TOTO", "Y no fue el viento. ¡Ni soy un jarrón!"),
        L("ABU", "Ay, Toto… Gracias por decirme la verdad."),
        L("ABU", "Eso fue muy valiente. Ven, un abrazo."),
        L("TOTO", "¡Uy! ¡La piedrita de la panza se fue!"),
        L("LULA", "¡Y yo ya no estoy gris! ¡Mírenme!")]),
    ("SONGCLIP", "verdad", 83.8, 99.5),
    # ───────────── ACTO 2: arreglarlo juntos ─────────────
    # 18 · el giro: hay pegamento… pero faltan pedacitos
    ("room", ["🏺"], "ABU TOTO PIPO LULA:happy ZUMBI", [
        L("ABU", "Y ahora… ¿lo arreglamos juntos?"),
        L("PIPO", "¡Sí! ¡Pedacito a pedacito!"),
        L("ABU", "Tengo pegamento. ¡Pero necesitamos cinco pedacitos!"),
        L("TOTO", "¡Yo sé! ¡Dos están en la alfombra!"),
        L("PIPO", "¡Uno… dos! ¡Cuéntalos conmigo!"),
        L("LULA", "¡Faltan tres! ¿Dónde están?")]),
    ("SONGCLIP", "pedacito", 0.0, 15.4),
    # 20 · el pedacito en la espalda de Toto: el trompo
    ("room", ["🏺"], "ZUMBI TOTO PIPO LULA:happy", [
        L("ZUMBI", "¡Miren! ¡Algo morado brilla! ¿Tú lo ves?"),
        L("ZUMBI", "¡Ahí! ¡En la espalda de Toto!"),
        L("TOTO", "¿En mi espalda? ¡Me doy vuelta para ver!"),
        L("TOTO", "¡Uy! ¡Doy vueltas y vueltas! ¡No lo veo!"),
        L("LULA", "¡Ja, ja, ja! ¡Toto, eres un trompo!"),
        L("PIPO", "¡Quieto, Toto! ¡Te lo despego! ¡Pegote!"),
        L("PIPO", "¡Tres pedacitos! ¡Faltan dos!")]),
    # 21 · el baúl y el osito
    ("room", ["🧸", "🏺"], "TOTO ZUMBI PIPO LULA:happy", [
        L("TOTO", "¡Uno lo escondí en el baúl!"),
        L("ZUMBI", "¡Yo vuelo y lo busco! ¡Zzzí!"),
        L("ZUMBI", "¡Ay! ¡El baúl está lleno de juguetes!"),
        L("ZUMBI", "¡Un osito! ¿Y abajo del osito? ¡El pedacito!"),
        L("LULA", "¡El osito lo estaba cuidando!"),
        L("PIPO", "¡Cuatro pedacitos! ¡Falta uno!")]),
    # 22 · el pegamento: Toto aprieta fuerte y Zumbi queda pegada
    ("room", ["🏺"], "ABU TOTO ZUMBI LULA:happy PIPO", [
        L("ABU", "Ahora, el pegamento. Un poquito nada más."),
        L("TOTO", "¡Yo aprieto! ¡Aprieto fuerte! ¡Uy!"),
        L("ZUMBI", "¡Ay! ¡Me cayó pegamento en las alitas!"),
        L("ZUMBI", "¡No puedo volar! ¡Mis alitas no se mueven!"),
        L("TOTO", "¡Perdón, Zumbi! Fue sin querer… ¡y te lo digo!"),
        L("LULA", "¡Yo te ayudo! ¡Soy una nube! ¡Llueve un poquito!"),
        L("ZUMBI", "¡Se lavaron mis alitas! ¡Ya vuelo! ¡Zzzí!")]),
    # 23 · se empieza a armar: la mitad de abajo, con rayitas doradas
    ("room", ["🏺"], "ABU PIPO TOTO LULA:happy ZUMBI", [
        L("ABU", "Pegamos con cuidado. Pedacito a pedacito."),
        L("PIPO", "¡Uno y dos, en la base! ¡Clic!"),
        L("TOTO", "¡Se está armando! ¡Miren!"),
        L("ABU", "Le pongo pegamento dorado en las rayitas."),
        L("LULA", "¡Brillan como el sol! ¡Qué lindo!"),
        L("ABU", "¿Cantamos mientras pegamos?")]),
    ("SONG", "pedacito"),
    # 25 · casi entero… ¡pero tiene un agujero!
    ("room", ["🏺"], "PIPO TOTO ABU LULA:calm ZUMBI", [
        L("PIPO", "¡Tres y cuatro! ¡Clic, clic!"),
        L("TOTO", "¡Ya casi! Pero… ¡tiene un agujero!"),
        L("ABU", "Falta el último pedacito."),
        L("LULA", "¿Dónde estará? ¡Piensa, Toto!"),
        L("TOTO", "Mmm… ¿dónde escondí la pelota?"),
        L("PIPO", "¡Debajo de la cama! ¡Vamos!")]),
    # 26 · debajo de la cama, con linterna
    ("room", ["🔦", "⚽"], "TOTO PIPO LULA:calm ZUMBI", [
        L("TOTO", "¡Uy! ¡Debajo de la cama está oscuro!"),
        L("TOTO", "¡Me da un poquito de miedo!"),
        L("PIPO", "¡Traje la linterna! ¡Clic! ¡Luz!"),
        L("LULA", "¡Veo algo rojo! ¿Tú lo ves?"),
        L("ZUMBI", "¡Es la pelota! ¡Roja con lunares!"),
        L("PIPO", "¡Y tiene algo morado pegado! ¡El pedacito!")]),
    # 27 · Toto saca la pelota… y se cae de cola
    ("room", ["⚽"], "TOTO PIPO ZUMBI", [
        L("TOTO", "¡Yo la saco! ¡Tiro, tiro, tiro!"),
        L("TOTO", "¡Pum! ¡Me caí de cola! ¡Ja, ja!"),
        L("TOTO", "¡Pero la tengo! ¡El último pedacito!"),
        L("PIPO", "¡Cinco pedacitos! ¡Cuéntalos conmigo!"),
        L("ZUMBI", "¡Uno, dos, tres, cuatro, cinco! ¡Zzzí!")]),
    # 28 · el último pedacito: ¡el jarrón arreglado!
    ("room", ["🏺"], "ABU TOTO PIPO LULA:happy ZUMBI", [
        L("ABU", "Toto, ¿quieres poner el último?"),
        L("TOTO", "¡Sí! Despacito… despacito… ¡clic!"),
        L("ABU", "¡Mi jarrón está arreglado!"),
        L("LULA", "¡Con rayitas doradas! ¡Más lindo que antes!"),
        L("ABU", "Las rayitas cuentan que lo arreglamos juntos."),
        L("TOTO", "¡Y los girasoles vuelven a su casa!")]),
    ("SONGCLIP", "pedacito", 86.6, 100.0),
    # 30 · lo que aprendió Toto
    ("room", ["🏺"], "TOTO PIPO LULA:happy ZUMBI ABU", [
        L("PIPO", "Hoy Toto aprendió algo muy importante."),
        L("TOTO", "Si rompo algo sin querer, digo la verdad."),
        L("LULA", "Digo «lo siento»…"),
        L("ZUMBI", "¡…y lo arreglamos juntos! ¡Zzzí!"),
        L("ABU", "Una verdad vale más que mil jarrones."),
        L("TOTO", "¡Gracias a ti también por gritar «la verdad»!")]),
    # 31 · el álbum nuevo y cierre
    ("room", ["📖", "🏺"], "PIPO ABU TOTO LULA:happy ZUMBI", [
        L("ABU", "¡Y hoy empieza el álbum nuevo!"),
        L("PIPO", "¡Tapa azul! ¡Página número uno!"),
        L("PIPO", "¡La primera figurita es… el jarrón dorado!"),
        L("ZUMBI", "¡Zzzí! ¡Faltan quince! ¡Qué aventura!"),
        L("TOTO", "¡La próxima vez, juego a la pelota afuera!"),
        L("PIPO", "¡Un, dos, tres, a descubrir otra vez!")]),
]

STAGE17 = {
    # 0 · gancho en primer plano: Toto al lado del jarrón; la pelota rebota y lo rompe
    0: [MU, CAM("izq"),
        *_cast(("TOTO", (-0.6, -1.6))),
        # la pelota rebota y llega al jarrón al final de «¡Cuidado, jarrón!»; ahí, ¡CRASH!: la nube de polvo tapa
        # el cambio de jarrón entero a roto, los pedacitos salen volando y Toto tiembla con cara de sorpresa
        JARRON_G("vase_full", 0, 1), JARRON_G("vase_broken", 2),
        VUELA([(1.15, 0.62), (0.85, 0.78), (0.62, 0.6), SOBRE(*JARRON, JARRON_ALTO * 0.45),
               SOBRE(*JARRON, JARRON_ALTO * 0.45), SOBRE(*JARRON, JARRON_ALTO * 0.45)], 0, 2, demora=0.9, hasta=1,
              quieta=True),
        dict(mode="rompe", obj=(JARRON[0], JARRON[1], JARRON_ALTO), frm=1, at="fin", dur=1.1, sp="shard", n=7),
        SFX("boing", 0), SFX("crash", 1, at="fin"), A("TOTO", "mirar_camara", 0, hasta=1),
        A("TOTO", "brazos_arriba", 1), A("TOTO", "temblar", 2), A("TOTO", "mirar_camara", 3),
        dict(mode="cara", who="TOTO", emo="sorpresa", frm=1, hasta=2), dict(mode="cara", who="TOTO", emo="triste", frm=3)],
    # 1 · Bombolín le habla al niño
    1: [MU, CAM("general"),
        *_cast(("PIPO", "frente"), ("TOTO", (-0.4, -0.9)), ("ZUMBI", (2.0, -0.6))),
        JARRON_G("vase_broken", 0),
        A("PIPO", "mirar_camara", 0), A("PIPO", "senalar", 1, hacia="TOTO"), A("TOTO", "esconderse", 2),
        A("PIPO", "mirar_camara", 3), A("ZUMBI", "mirar_camara", 4), A("PIPO", "brazos_arriba", 5)],
    # 3 · Toto esconde los pedacitos
    3: [MU, CAM("general"),
        *_cast(("TOTO", (-0.6, -1.2)), ("PIPO", (1.8, -0.8))),
        JARRON_G("vase_broken", 0, 0), *ALFOMBRA(1),
        A("TOTO", "agacharse", 0), dict(mode="walk", who="TOTO", to=(0.3, 0.6), frm=1, correr=True),
        ON("shard", "TOTO", 2, 2, w=0.22), dict(mode="walk", who="TOTO", to=(-3.6, 3.0), frm=2, correr=True),
        PELOTA_TOTO(3, 3), dict(mode="walk", who="TOTO", to=(3.6, 1.8), frm=3, correr=True), SFX("whoosh", 3),
        A("PIPO", "senalar", 4, hacia="TOTO"), A("TOTO", "mirar_camara", 5)],
    # 4 · Lula y los «caramelos de uva»
    4: [MU, CAM("general"),
        *_cast(("LULA", (-2.8, -0.4)), ("TOTO", (1.6, 0.2)), ("PIPO", "frente"), ("ZUMBI", (2.0, -0.6))),
        *ALFOMBRA(0, mostrar=True),
        A("LULA", "brazos_arriba", 0), A("LULA", "senalar", 1, hacia=PED_ALFOMBRA[0]), A("TOTO", "saltar_alto", 2),
        A("ZUMBI", "mirar_camara", 3), A("LULA", "agacharse", 4), A("TOTO", "temblar", 5), A("PIPO", "saltar_alto", 6)],
    # 5 · Abu se acerca (fuera de cuadro): Zumbi va a espiar a la ventana
    5: [MU, CAM("general"),
        *_cast(("TOTO", "centro"), ("PIPO", "frente"), ("LULA", (-2.8, -0.4)), ("ZUMBI", (2.0, -0.6))),
        *ALFOMBRA(0),
        A("TOTO", "temblar", 1), A("ZUMBI", "mirar_camara", 2), A("LULA", "mirar_camara", 3),
        dict(mode="walk", who="ZUMBI", to="ventana", frm=4), A("ZUMBI", "senalar", 5, hacia="ventana")],
    # 6 · la miel: el pedacito se le pega en la espalda
    6: [MU, CAM("izq"),
        *_cast(("TOTO", (-0.4, -1.4)), ("PIPO", (1.4, -0.6)), ("LULA", (-2.8, -0.4))),
        *ALFOMBRA(0), ON("honey", "TOTO", 0, 2, w=0.3),
        A("TOTO", "brazos_arriba", 0), A("PIPO", "senalar", 1, hacia="TOTO"), A("TOTO", "agacharse", 2),
        SFX("pegote", 2, at="fin"), ESPALDA(3), A("TOTO", "girar", 3), A("LULA", "saltar_alto", 4),
        A("TOTO", "temblar", 5), SFX("pegote", 5)],
    # 7 · «¡yo seré el jarrón!»
    7: [MU, CAM("general"),
        *_cast(("ZUMBI", (2.0, -0.6)), ("PIPO", "frente"), ("TOTO", (-1.7, -0.7)), ("LULA", (-2.8, -0.4))),
        *ALFOMBRA(0), ESPALDA(0),
        A("ZUMBI", "senalar", 0, hacia="puerta"), A("PIPO", "abrazar", 1, hacia="TOTO"), A("TOTO", "temblar", 2),
        A("TOTO", "brazos_arriba", 3), A("LULA", "girar", 4), GIRASOLES(5), SFX("tada", 5), A("TOTO", "mirar_camara", 5)],
    # 8 · el jarrón naranja
    8: [MU, CAM("izq"),
        *_cast(("TOTO", (-1.7, -0.7)), ("PIPO", (0.6, -1.4)), ("ZUMBI", (1.8, -0.2)), ("LULA", (-2.8, -0.4))),
        GIRASOLES(0), ESPALDA(0),
        A("PIPO", "senalar", 0, hacia="TOTO"), A("ZUMBI", "mirar_camara", 1), A("LULA", "senalar", 2, hacia="TOTO"),
        A("TOTO", "mirar_camara", 3), A("PIPO", "saltar_alto", 4), A("ZUMBI", "senalar", 5, hacia="puerta")],
    # 10 · llega Abu; el jarrón estornuda
    10: [MU, CAM("general"),
         *_cast(("ABU", "puerta"), ("TOTO", (-1.7, -0.7)), ("PIPO", "frente"), ("LULA", (2.2, -0.4)),
                ("ZUMBI", (1.6, 0.0))),
         GIRASOLES(0), ESPALDA(0),
         dict(mode="walk", who="ABU", to=(-4.2, -0.4), frm=0), A("ABU", "senalar", 1, hacia="TOTO"),
         A("TOTO", "temblar", 2), SFX("boing", 2, at="fin"), A("ABU", "saltar_alto", 3), A("TOTO", "brazos_arriba", 4),
         A("LULA", "mirar_camara", 5)],
    # 11 · «¡se lo llevó el viento!»; Abu sale triste
    11: [MU, CAM("general"),
         *_cast(("ABU", (-4.2, -0.4)), ("TOTO", (-1.7, -0.7)), ("PIPO", "frente"), ("LULA", (2.2, -0.4))),
         GIRASOLES(0, 1), ON("sunflowers", "TOTO", 2, at=(0.45, 0.55), w=0.5), ESPALDA(0),
         A("ABU", "senalar", 0, hacia="TOTO"), A("TOTO", "brazos_arriba", 1), SFX("whoosh", 1),
         A("ABU", "girar", 2), A("PIPO", "mirar_camara", 3), A("ABU", "agacharse", 4),
         dict(mode="walk", who="ABU", to="puerta", frm=5)],
    # 12 · la piedrita en la panza
    12: [MU, CAM("izq"),
         *_cast(("TOTO", (-0.5, -1.5)), ("LULA", (-2.8, -0.4)), ("PIPO", (1.4, -0.8)), ("ZUMBI", (2.0, -0.6))),
         ESPALDA(0), ON("sunflowers", "TOTO", 0, at=(0.45, 0.55), w=0.5),
         A("TOTO", "agacharse", 0), A("TOTO", "agacharse", 1), A("LULA", "agacharse", 2),
         A("PIPO", "abrazar", 3, hacia="TOTO"), A("ZUMBI", "saltar_alto", 4), A("TOTO", "temblar", 5)],
    # 13 · invitación a cantar
    13: [MU, CAM("general"),
         *_cast(("PIPO", "frente"), ("LULA", (-2.8, -0.4)), ("TOTO", "centro"), ("ZUMBI", (2.0, -0.6))),
         ESPALDA(0),
         A("PIPO", "mirar_camara", 0), A("LULA", "brazos_arriba", 1), A("TOTO", "saltar_alto", 2)],
    # 15 · Toto junta valor; Abu vuelve
    15: [MU, CAM("general"),
         *_cast(("TOTO", "centro"), ("PIPO", "frente"), ("LULA", (-2.8, -0.4)), ("ZUMBI", (2.6, 0.6)),
                ("ABU", "puerta")),
         ESPALDA(0),
         A("TOTO", "brazos_arriba", 0), A("PIPO", "abrazar", 1, hacia="TOTO"),
         dict(mode="walk", who="ABU", to=(-2.4, -1.0), frm=2), A("ABU", "agacharse", 2),
         dict(mode="walk", who="TOTO", to=(-0.4, -1.5), frm=3), A("TOTO", "estirarse", 4)],
    # 16 · la verdad y el abrazo
    16: [MU, CAM("izq"),
         *_cast(("TOTO", (-1.4, -1.2)), ("ABU", (-3.4, -0.6)), ("PIPO", (1.2, -1.0)), ("LULA", (2.2, -0.4)),
                ("ZUMBI", (0.6, 1.4))),
         ESPALDA(0),
         A("TOTO", "mirar_camara", 0), A("TOTO", "agacharse", 1), A("TOTO", "temblar", 2),
         A("ABU", "brazos_arriba", 3), A("ABU", "abrazar", 4, hacia="TOTO"), A("TOTO", "saltar_alto", 5),
         dict(mode="sparkle", who="LULA", frm=6), A("LULA", "girar", 6)],
    # 18 · el giro: faltan pedacitos
    18: [MU, CAM("general"),
         *_cast(("ABU", (-2.9, -1.3)), ("TOTO", (-0.2, -0.4)), ("PIPO", (0.6, -1.9)), ("LULA", (2.2, -0.4)),
                ("ZUMBI", (1.6, 0.0))),
         JARRON_G("vase_broken", 0, 1), *ALFOMBRA(0, mostrar=True), ESPALDA(0), ON("glue", "ABU", 2, w=0.3),
         A("ABU", "mirar_camara", 0), A("PIPO", "brazos_arriba", 1), A("ABU", "senalar", 2, hacia="vase_broken"),
         A("TOTO", "senalar", 3, hacia=PED_ALFOMBRA[0]), A("PIPO", "mirar_camara", 4), A("LULA", "mirar_camara", 5)],
    # 20 · el pedacito en la espalda: Toto trompo
    20: [MU, CAM("izq"),
         *_cast(("ZUMBI", (1.6, -0.6)), ("TOTO", (-0.4, -1.4)), ("PIPO", (1.0, -2.0)), ("LULA", (-2.8, -0.4))),
         ESPALDA(0, 5), ON("shard", "PIPO", 6, w=0.2), dict(mode="sparkle", who="TOTO", frm=0),
         A("ZUMBI", "mirar_camara", 0), A("ZUMBI", "senalar", 1, hacia="TOTO"), A("TOTO", "girar", 2),
         A("TOTO", "girar", 3), A("LULA", "saltar_alto", 4), SFX("pegote", 5), A("PIPO", "brazos_arriba", 6)],
    # 21 · el baúl y el osito
    21: [MU, CAM("izq"),
         *_cast(("TOTO", (0.4, -0.6)), ("ZUMBI", (-0.8, -0.8)), ("PIPO", (1.2, -1.6)), ("LULA", (2.2, -0.4))),
         G("teddy", BAUL_OSITO, 0.95, mostrar=True), G("shard", (BAUL_OSITO[0] + 0.7, BAUL_OSITO[1] - 0.4), 0.45, 0, 3),
         A("TOTO", "senalar", 0, hacia="baul"), dict(mode="walk", who="ZUMBI", to=(-2.2, 0.6), frm=1),
         A("ZUMBI", "temblar", 2), A("ZUMBI", "senalar", 3, hacia="teddy"),
         ON("shard", "ZUMBI", 4, w=0.3, mano=False), A("LULA", "brazos_arriba", 4), A("PIPO", "brazos_arriba", 5)],
    # 22 · el pegamento: Zumbi queda pegada; Lula llueve
    22: [MU, CAM("general"),
         *_cast(("ABU", (-2.9, -1.3)), ("TOTO", (-0.6, -1.2)), ("ZUMBI", (0.9, -1.7)), ("LULA", (2.2, -0.4)),
                ("PIPO", (1.9, -0.4))),
         ON("glue", "ABU", 0, 0, w=0.3), ON("glue", "TOTO", 1, 2, w=0.3),
         A("ABU", "senalar", 0, hacia="TOTO"), A("TOTO", "temblar", 1), SFX("pegote", 1, at="fin"),
         A("ZUMBI", "caer", 2), A("ZUMBI", "temblar", 3), A("TOTO", "abrazar", 4, hacia="ZUMBI"),
         dict(mode="walk", who="LULA", to=(1.3, -1.2), frm=5), SFX("barro", 5, at="fin"),
         *[VUELA([dict(who="LULA", dx=dx, dy=0.08), dict(who="ZUMBI", dx=dx * 0.6, dy=-0.06)], 5, 1, sp="drop",
                 size=0.035, demora=0.4 + k * 0.25, hasta=5) for k, dx in enumerate((-0.04, 0.0, 0.04, -0.02))],
         A("ZUMBI", "saltar_alto", 6), A("ZUMBI", "girar", 6)],
    # 23 · la mitad pegada
    23: [MU, CAM("izq"),
         *_cast(("ABU", (-3.1, -1.2)), ("PIPO", (0.4, -1.8)), ("TOTO", (1.5, -1.0)), ("LULA", (-2.8, -0.4)),
                ("ZUMBI", (2.0, -0.6))),
         JARRON_G("vase_half", 1), ON("glue", "ABU", 0, w=0.3),
         A("ABU", "agacharse", 0), A("PIPO", "agacharse", 1), SFX("clic", 1, at="fin"), A("TOTO", "senalar", 2,
                                                                                         hacia="vase_half"),
         dict(mode="sparkle", who="ABU", frm=3), A("LULA", "brazos_arriba", 4), A("ABU", "mirar_camara", 5)],
    # 25 · casi entero… con un agujero
    25: [MU, CAM("izq"),
         *_cast(("PIPO", (0.4, -1.8)), ("TOTO", (1.5, -1.0)), ("ABU", (-3.1, -1.2)), ("LULA", (-2.8, -0.4)),
                ("ZUMBI", (2.0, -0.6))),
         JARRON_G("vase_half", 0, 0), JARRON_G("vase_hole", 1),
         A("PIPO", "agacharse", 0), SFX("clic", 0, at="fin"), A("TOTO", "senalar", 1, hacia="vase_hole"),
         A("ABU", "agacharse", 2), A("LULA", "mirar_camara", 3), A("TOTO", "temblar", 4),
         A("PIPO", "senalar", 5, hacia="cama")],
    # 26 · debajo de la cama, con linterna
    26: [MU, CAM("der"),
         *_cast(("TOTO", (4.2, 1.6)), ("PIPO", (3.0, 0.6)), ("LULA", (3.0, -2.3)), ("ZUMBI", (2.0, 2.4))),
         G("ball", CAMA_PELOTA, 0.7, mostrar=True), G("shard", (CAMA_PELOTA[0] - 0.5, CAMA_PELOTA[1] - 0.3), 0.4),
         A("TOTO", "agacharse", 0), A("TOTO", "temblar", 1), ON("flashlight", "PIPO", 2, w=0.3), SFX("clic", 2),
         A("LULA", "senalar", 3, hacia="ball"), A("ZUMBI", "mirar_camara", 4), A("PIPO", "senalar", 5, hacia="ball")],
    # 27 · Toto la saca y se cae de cola
    27: [MU, CAM("der"),
         *_cast(("TOTO", (4.2, 1.6)), ("PIPO", (3.0, 0.6)), ("ZUMBI", (2.0, 2.4))),  # sin Lula: le tapaba la cara a Toto o quedaba cortada
         G("ball", CAMA_PELOTA, 0.7, 0, 0), G("shard", (CAMA_PELOTA[0] - 0.5, CAMA_PELOTA[1] - 0.3), 0.4, 0, 0),
         A("TOTO", "temblar", 0), A("TOTO", "caer", 1), SFX("plop", 1), PELOTA_TOTO(1),
         ON("shard", "TOTO", 2, at=(0.62, 0.4), w=0.18), A("TOTO", "brazos_arriba", 2), SFX("tada", 2),
         A("PIPO", "mirar_camara", 3), A("ZUMBI", "saltar_alto", 4)],
    # 28 · el último pedacito: ¡arreglado!
    28: [MU, CAM("izq"),
         *_cast(("ABU", (-3.1, -1.2)), ("TOTO", (-0.4, -1.4)), ("PIPO", (1.0, -1.0)), ("LULA", (-2.8, -0.4)),
                ("ZUMBI", (2.0, -0.6))),
         JARRON_G("vase_hole", 0, 1), JARRON_G("vase_fixed", 2), ON("shard", "TOTO", 0, 1, w=0.18),
         A("ABU", "senalar", 0, hacia="TOTO"), A("TOTO", "agacharse", 1), SFX("clic", 1, at="fin"),
         SFX("tada", 2), dict(mode="sparkle", who="ABU", frm=2), A("ABU", "brazos_arriba", 2),
         A("LULA", "girar", 3), A("ABU", "abrazar", 4, hacia="TOTO"), A("TOTO", "saltar_alto", 5)],
    # 30 · lo que aprendió Toto
    30: [MU, CAM("general"),
         *_cast(("TOTO", "frente"), ("PIPO", (1.8, -0.8)), ("LULA", (-2.8, -0.4)), ("ZUMBI", (2.0, -0.6)),
                ("ABU", (-3.1, -1.2))),
         JARRON_G("vase_fixed", 0),
         A("PIPO", "senalar", 0, hacia="TOTO"), A("TOTO", "mirar_camara", 1), A("LULA", "abrazar", 2, hacia="TOTO"),
         A("ZUMBI", "saltar_alto", 3), A("ABU", "mirar_camara", 4), A("TOTO", "mirar_camara", 5)],
    # 31 · el álbum nuevo
    31: [MU, CAM("izq"),
         *_cast(("PIPO", (0.4, -1.8)), ("ABU", (-3.1, -1.2)), ("TOTO", (1.5, -0.9)), ("LULA", (-2.8, -0.4)),
                ("ZUMBI", (2.0, -0.6))),
         JARRON_G("vase_fixed", 0), ON("book", "PIPO", 0, at=(0.42, 0.62), w=0.5),
         A("ABU", "brazos_arriba", 0), A("PIPO", "mirar_camara", 1), SFX("tada", 2),
         dict(mode="sparkle", who="PIPO", frm=2), A("ZUMBI", "girar", 3), A("TOTO", "saltar_alto", 4),
         A("PIPO", "mirar_camara", 5)],
}

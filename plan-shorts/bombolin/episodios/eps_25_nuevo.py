"""Día 25 (martes 22/12, 17:00): «¡Lula le tiene miedo a Papá Noel!» — historia navideña 100 % original.
Título: «¡Lula le tiene miedo a Papá Noel! 🎅 ¿Quién guiará el trineo? | Bombolín y sus amigos».

Subnicho «miedo a lo nuevo / a alguien grande» (muchos chicos lloran en la falda de Papá Noel): lo nuevo puede dar
miedo, y se conoce DE A POQUITO: lo miro de lejos, saludo con la mano, doy un pasito, le doy la mano. La promesa del
título (¿quién guiará el trineo?) se cumple al FINAL: Lula, que brilla cuando está contenta, guía el trineo en la
oscuridad y le pide a la nube grande que se corra.

Continuidad: Ramito (el reno del día 10, que aprendió a volar el día 23) tira del trineo; Papá Noel bajó porque vio
brillar la estrella chueca de Toto en la punta del árbol (día 24). Lula es la protagonista (rotar personaje: las
últimas miniaturas eran todas de Toto) y «¡QUÉ MIEDO!» con Lula fue el video más visto del canal.

Mejoras de retención (análisis del 21/12: el 31 % se iba en los primeros 6 s):
- los primeros 6 s = acción y sonido fuerte: el trineo cruza el cielo y se estrella (¡PUUUM!) y la risa enorme
  «¡JO, JO, JO!»; Lula en primer plano con miedo (= la miniatura) y enseguida el estribillo bailado;
- el estribillo vuelve antes del minuto y medio y la canción entera (que ES la técnica de Lula) en la mitad;
- nunca más de 40 s solo de diálogo; un gag cada minuto (Toto empuja y queda en la nieve, la lluvia de Lula le cae
  a Toto, Toto se choca en la oscuridad, bigote de chocolate);
- el juego del niño, dicho cuando se usa: reírse bajito «jo, jo, jo», saludar con la mano, «¡arriba! ¡abajo!»
  inclinándose, contar los regalos.
Canción: `canciones/noel` («¡Jo, jo, jo! ¿Quién llegó?», mariachi navideño 120 bpm, eco con gestos y fuerte/bajito;
el puente salió mal cantado y se sacó: estribillos en 3,9–12,3 / 27,9–36,3 / 51,9–60,3 / 71,9–83,96).
Invitados nuevos: G:Papá_Noel (3d/invitados.py papa_noel, voz PAPANOEL). Objetos: 3d/objetos25.py.
"""
import eps_24_nuevo as E24
from vivos import OBJ

MU = dict(mode="mundo")
PS = dict(mode="theme", name="pueblo_sinestrella")   # la plaza; la estrella de Toto va en la punta (COLGADA)
NOCHE = dict(mode="luz", nivel="bajita", frm=0, at="inicio")
N = "G:Papá Noel"       # en pos, acciones y caminatas
NC = "G:Papá_Noel"      # en el reparto y en quién habla
R_ = "G:Reno"
TRINEO = (2.6, 2.8)     # donde cae el trineo (al lado de la plaza)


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


def ON(sp, who, frm=0, hasta=None, at=(0.45, 0.55), w=0.4, **kw):
    d = dict(sp=sp, em="•", mode="on", who=who, at=at, w=w, frm=frm, **kw)
    if hasta is not None:
        d["hasta"] = hasta
    return d


ESTRELLA = E24.COLGADA("top24_toto", E24.EN_ARBOL["TOTO"], 0, size=0.11)   # la estrella chueca de Toto en la punta
CHOCADO = G("sleigh25_crash", TRINEO, 1.3, 0)
PARADO = G("sleigh25", TRINEO, 1.15, 0)


def OSCURO(frm=0, hasta=None, extra=(), **kw):
    """La nube gigante tapó la luna: todo a oscuras menos la luz de Lula (y las caras, apenas)."""
    d = dict(mode="apagon", frm=frm, luces=["LULA", *extra], caras=0.08, alpha=0.86, **kw)
    if hasta is not None:
        d["hasta"] = hasta
    return d


def VUELO(frm, pts, frases=1, size=0.22, hasta="auto", **kw):
    """El trineo volando; desaparece al terminar su tramo (hasta=None: se queda)."""
    d = dict(sp="sleigh25_vuelo", em="•", mode="vuela", frm=frm, frases=frases, size=size, pts=pts, **kw)
    if hasta is not None:
        d["hasta"] = frm + frases - 1 if hasta == "auto" else hasta
    return d


S25 = [
    # 0 · GANCHO (primeros 6 s): Lula en primer plano con miedo (= miniatura), el trineo cae del cielo: ¡PUUUM!
    ("snow", ["🛷"], "LULA:sad PIPO TOTO ZUMBI", [
        L("LULA", "¡Ay! ¡Algo cae del cielo!"),
        L("ALL", "¡PUUUM!"),
        L(NC, "¡JO, JO, JOOO! ¡Qué oscuro está! ¡No veo el camino!"),
        L("LULA", "¡Qué voz tan grande! ¡Qué miedo!")]),
    # 1 · el estribillo cantado y bailado
    ("SONGCLIP", "noel", 3.9, 12.3),
    # 2 · ¿quién es? Papá Noel sale de atrás del trineo; Lula se esconde detrás del árbol
    ("snow", ["🎅"], "PIPO TOTO ZUMBI LULA:sad G:Papá_Noel", [
        L("TOTO", "¡Uy, uy, uy! ¡Un trineo clavado en la nieve!"),
        L("PIPO", "¡Y regalos por todos lados!"),
        L(NC, "¡Jo, jo, jo! ¡Hola, amiguitos!"),
        L("PIPO", "¡Es Papá Noel! ¡Papá Noel de verdad!"),
        L("TOTO", "¡Hola, Papá Noel! ¡Yo soy Toto!"),
        L("LULA", "¡Ay, no! ¡Es enorme! ¡Me escondo detrás del árbol!")]),
    # 3 · Ramito (que ya sabe volar) y el problema: la nube gigante tapó la luna
    ("snow", ["🦌"], "G:Reno PIPO TOTO ZUMBI G:Papá_Noel", [
        L(R_, "¡Bombolín! ¡Amigos! ¡Soy yo, Ramito!"),
        L("PIPO", "¡Ramito! ¡Ya sabes volar!"),
        L(R_, "¡Sí! Pero una nube gigante tapó la luna y las estrellas."),
        L(NC, "Y sin luz no vemos las casitas. ¡Y PUM, nos estrellamos!"),
        L(NC, "Solo vimos brillar una estrella chueca… ¡y bajamos a verla!"),
        L("TOTO", "¡Es mi estrella! ¡La de la punta del árbol!")]),
    # 4 · la promesa: ¿quién guiará el trineo? Lula brilla… pero tiene miedo
    ("snow", ["✨"], "G:Papá_Noel ZUMBI PIPO LULA:sad ABU", [
        L(NC, "Necesito una lucecita que vuele adelante y me guíe."),
        L("ZUMBI", "¡Zzzí! ¿Una lucecita que vuele? ¡Lula brilla!"),
        L("PIPO", "¡Sí! Cuando Lula está contenta, brilla de colores."),
        L("LULA", "¡No, no, no! ¡Papá Noel me da miedo!"),
        L("ABU", "Lula, tener miedo de algo nuevo está bien."),
        L("ABU", "Vamos a conocerlo de a poquito. ¿Sí?")]),
    # 5 · las ideas que no funcionan (gags): Toto quiere bajar su estrella, Zumbi quiere brillar
    ("snow", ["💡"], "TOTO ZUMBI ABU G:Papá_Noel", [
        L("TOTO", "¡Yo tengo una idea! ¡Bajo mi estrella del árbol!"),
        L("ABU", "No, Toto. Tu estrella alumbra la plaza. Ahí se queda."),
        L("ZUMBI", "¡Zzzí! ¡Yo brillo! ¡Miren mis alitas! ¡Brilla, brilla!"),
        L("TOTO", "Zumbi… no brillas nada. ¡Ja, ja!"),
        L("ZUMBI", "¡Zzzí! ¡Uf! Solo me mareé de tanto girar."),
        L(NC, "¡Jo, jo, jo! ¡Qué amigos tan graciosos!")]),
    # 6 · sacar el trineo de la nieve: el niño empuja; ¡ARRIBA! y Toto queda en la nieve
    ("snow", ["🛷"], "TOTO PIPO G:Reno G:Papá_Noel ZUMBI", [
        L(NC, "Primero hay que sacar el trineo de la nieve."),
        L("TOTO", "¡Yo empujo! ¡Empuja tú también! ¡Empuja, empuja!"),
        L("TOTO", "¡Uf! ¡Uf! ¡No se mueve!"),
        L(R_, "¡Todos juntos! ¡Uno, dos, tres!"),
        L("ALL", "¡ARRIBA!"),
        L("TOTO", "¡Salió el trineo! ¡Y yo quedé en la nieve! ¡Ja, ja!")]),
    # 6b · juntar los regalos desparramados: el niño cuenta y Toto hace una torre en la cabeza (gag)
    ("snow", ["🎁"], "PIPO TOTO ZUMBI G:Papá_Noel", [
        L("PIPO", "¡Juntemos los regalos! ¿Cuántos ves tú? ¡Uno, dos, tres!"),
        L("TOTO", "¡Yo los llevo! ¡En mi cabeza! ¡Uno, dos, tres!"),
        L("ZUMBI", "¡Zzzí! ¡Toto, se mueve la torre!"),
        L("TOTO", "¡Uy, uy, uy! ¡Se me resbalan! ¡Allá van!"),
        L(NC, "¡Jo, jo, jo! ¡Yo los atrapo! ¡A la bolsa!"),
        L("TOTO", "¡Uf! ¡Gracias, Papá Noel!")]),
    # 7 · la risa fuerte asusta a Lula y le llueve a Toto; Papá Noel se ríe BAJITO (el niño también)
    ("snow", ["🌧️"], "G:Papá_Noel LULA:sad TOTO PIPO", [
        L(NC, "¡Muchas gracias! ¡JO, JO, JOOO!"),
        L("LULA", "¡Ay! ¡Qué fuerte! ¡Snif, snif!"),
        L("TOTO", "¡Uy, uy, uy! ¡Me llueve en la cabeza!"),
        L(NC, "¡Oh! ¿Mi risa te asusta, nubecita? ¡Perdón!"),
        L(NC, "Puedo reírme bajito. Escucha: jo, jo, jo."),
        L("PIPO", "¡Ríete bajito tú también! Jo, jo, jo.")]),
    # 8 · paso 1 y 2: mirarlo de lejos y saludarlo con la mano (el niño saluda)
    ("snow", ["👋"], "LULA:shy ABU G:Papá_Noel PIPO", [
        L("ABU", "Lula, primero lo miras desde lejitos."),
        L("LULA", "Lo miro desde lejitos… tiene la barba blanca."),
        L("ABU", "Ahora lo saludas con la mano. ¡Salúdalo tú también!"),
        L("LULA", "Hola… Papá Noel…"),
        L(NC, "¡Hola, Lula! ¡Qué lindos colores tienes!"),
        L("LULA", "¿Colores? ¡Ay! ¡Ya no estoy tan gris!"),
        L("PIPO", "¡Cantemos para darle valor a Lula!")]),
    # 9 · la canción entera (la técnica de Lula, en la plaza)
    ("SONG", "noel"),
    # 10 · paso 3 y 4: un pasito, otro pasito, la mano… ¡y la barba es una nube!
    ("snow", ["🤝"], "LULA:calm G:Papá_Noel PIPO ZUMBI", [
        L("PIPO", "¡Ahora un pasito, Lula! ¡Tap!"),
        L("LULA", "Un pasito… ¡tap! Y otro pasito… ¡tap!"),
        L(NC, "¿Me das la mano, Lula?"),
        L("LULA", "¡Plas! ¡Tu mano es calentita!"),
        L("LULA", "¡Y tu barba es suave! ¡Como una nube! ¡Como yo!"),
        L(NC, "Jo, jo, jo. ¡Somos dos nubecitas!"),
        L("LULA", "¡Ja, ja, ja! ¡Ya no tengo miedo!"),
        L("ZUMBI", "¡Zzzí! ¡Miren! ¡Lula brilla de colores!")]),
    # 11 · el estribillo vuelve, bailando con Papá Noel
    ("SONGCLIP", "noel", 27.9, 36.3),
    # 12 · ACTO 2 — el giro: la nube gigante tapa todo; Toto se choca; solo se ve la luz de Lula
    ("snow", ["🌑"], "ABU TOTO LULA:happy G:Reno G:Papá_Noel", [
        L("ABU", "¡Ay! ¡La nube gigante tapó todo! ¡Qué oscuro!"),
        L("TOTO", "¡No veo nada! ¡Uy! ¡Me choqué con un bastón!"),
        L("LULA", "¡No pasa nada! ¡Yo brillo! ¡Síganme!"),
        L(R_, "¡Con la luz de Lula veo el camino!"),
        L(NC, "Lula… ¿quieres guiar mi trineo?"),
        L("LULA", "¿Yo? ¡Sí! ¡Yo guío el trineo de Papá Noel!")]),
    # 13 · quién va y quién se queda (a oscuras, con la luz de Lula)
    ("snow", ["🛷"], "G:Papá_Noel ZUMBI ABU TOTO PIPO LULA:happy G:Reno", [
        L("ZUMBI", "¡Zzzí! ¡Yo vuelo al lado de Lula!"),
        L("ABU", "Nosotros los esperamos aquí, con chocolate caliente."),
        L("TOTO", "¡Yo cuido el chocolate! ¡Muy bien cuidado!"),
        L("PIPO", "¡Y yo te ayudo desde aquí abajo, Lula!"),
        L(R_, "¡Agárrense fuerte! ¡A volar!"),
        L(NC, "¡Jo, jo, jo! ¡Arriba, Ramito!")]),
    # 14 · el vuelo sobre las casitas: el niño se inclina «¡arriba! ¡abajo!»
    ("snow", ["🌟"], "LULA:happy ZUMBI", [
        L("LULA", "¡Por aquí! ¡Síganme! ¡Sigan mi luz!"),
        L(NC, "¡Jo, jo, jo! ¡Qué buena luz, Lula!"),
        L("LULA", "¡Cuidado! ¡Una chimenea! ¡Arriba!"),
        L("ZUMBI", "¡Inclínate conmigo! ¡Arriba! ¡Arribaaa!"),
        L("LULA", "¡Y ahora abajo! ¡Despacito, abajo!"),
        L("ZUMBI", "¡Zzzí! ¡Lo hicimos! ¡No chocamos!")]),
    # 14b · el bastón de caramelo gigante: el niño se inclina a la izquierda y a la derecha
    ("snow", ["🍭"], "LULA:happy ZUMBI", [
        L("ZUMBI", "¡Zzzí! ¡Cuidado! ¡Un bastón de caramelo gigante!"),
        L("LULA", "¡A la izquierda! ¡Inclínate a la izquierda!"),
        L(NC, "¡Jo, jo, jo! ¡Uy, casi lo tocamos!"),
        L("LULA", "¡Y ahora a la derecha! ¡Inclínate a la derecha!"),
        L("ZUMBI", "¡Zzzí! ¡Pasamos! ¡Qué bien guías, Lula!")]),
    # 15 · abajo en la plaza: el gag del chocolate (Toto se lo tomó todo)
    ("snow", ["☕"], "ABU TOTO PIPO", [
        L("ABU", "¿Cómo les irá allá arriba, con tanta oscuridad?"),
        L("TOTO", "¡Seguro bien! Mientras, pruebo el chocolate… ¡sorbo!"),
        L("TOTO", "¡Uy, uy, uy! ¡No quedó nada de chocolate!"),
        L("PIPO", "¡Ja, ja! ¡Toto, tienes bigote de chocolate! ¡Como Papá Noel!"),
        L("ABU", "No pasa nada, Toto. ¡Hago más!"),
        L("PIPO", "¡Miren el cielo! ¡Una lucecita de colores!")]),
    # 15b · desde la plaza, todos alientan a Lula (el niño grita con ellos)
    ("snow", ["📣"], "PIPO TOTO ABU", [
        L("PIPO", "¡Es Lula! ¡Grita conmigo: ¡Vamos, Lula!"),
        L("ALL", "¡VAMOS, LULA!"),
        L("TOTO", "¡Más fuerte! ¡Que nos escuche allá arriba!"),
        L("ALL", "¡VAMOS, LULAAA!")]),
    # 16 · los regalos en las chimeneas: el niño cuenta
    ("snow", ["🎁"], "LULA:happy ZUMBI", [
        L(NC, "¡Un regalo para esta casita!"),
        L("ZUMBI", "¡Cuenta los regalos conmigo! ¡Uno… dos…!"),
        L("LULA", "¡Tres! ¡Cuatro!"),
        L(NC, "¡Y el último, para la casita amarilla! ¡Cinco!"),
        L(NC, "¡Todos los regalos entregados! ¡JO, JO, JO!"),
        L("LULA", "¡JO, JO, JO! ¡Ahora me río fuerte yo también!")]),
    # 17 · Lula le pide a la nube gigante que se corra: vuelven la luna y las estrellas
    ("snow", ["☁️"], "LULA:happy ZUMBI", [
        L("LULA", "Ahora le hablo a la nube gigante. ¡Soy una nube también!"),
        L("LULA", "¡Nube grande! ¿Te mueves un poquito, por favor?"),
        L("ZUMBI", "¡Zzzí! ¡Se mueve! ¡Se está moviendo!"),
        L(NC, "¡Volvió la luna! ¡Y las estrellas!"),
        L("LULA", "¡Gracias, nube grande! ¡Feliz Navidad!")]),
    # 18 · el estribillo vuelve: el trineo baja a la plaza con todos bailando
    ("SONGCLIP", "noel", 51.9, 60.3),
    # 19 · el regalo de Papá Noel para Lula: la campanita
    ("snow", ["🔔"], "G:Papá_Noel LULA:happy PIPO TOTO ABU ZUMBI G:Reno", [
        L(NC, "¡Gracias, Lula! ¡Fuiste la mejor lucecita del mundo!"),
        L(NC, "Tengo un regalo para ti: ¡una campanita!"),
        L("LULA", "¡Tilín, tilín! ¡Gracias, Papá Noel!"),
        L(NC, "Cuando algo nuevo te dé miedo, tócala y acuérdate: ¡de a poquito!"),
        L("LULA", "¡Un abrazo de nubecita para ti!"),
        L("TOTO", "¡Yo también quiero abrazo! ¡Con bigote de chocolate!"),
        L(NC, "¡Jo, jo, jo! ¡Feliz Navidad, amiguitos!")]),
    # 20 · el trineo se va volando por el cielo con estrellas
    ("snow", ["🛷"], "PIPO LULA:happy TOTO ZUMBI ABU", [
        L("ALL", "¡Adiós, Papá Noel! ¡Adiós, Ramito!"),
        L("LULA", "¡Tilín, tilín! ¡Buen viaje!"),
        L("PIPO", "¡Miren! ¡Se va por las estrellas!")]),
    # 21 · el estribillo final, bailando bajo el árbol
    ("SONGCLIP", "noel", 71.9, 83.96),
    # 22 · cierre
    ("snow", ["⭐"], "PIPO LULA:happy TOTO ZUMBI ABU", [
        L("PIPO", "¿Y a ti? ¿Qué cosa nueva te daba miedo?"),
        L("LULA", "¡De a poquito se puede! ¡Tilín, tilín!"),
        L("TOTO", "¡Y ya casi es Navidad! ¡Uy, uy, uy!"),
        L("PIPO", "¡Un, dos, tres, a descubrir otra vez!")]),
]

# ------------------------------------------------------------------ puesta en escena (vista general de la plaza;
# lugares: frente (0,−2,6), centro (0,1,5), izquierda (−3,6,0,6), derecha (3,8,0,6), arbol (−3,4,2,4), plaza (1,2,3,8))
BASE = [MU, PS, NOCHE, ESTRELLA]
_RAMITO_LLEGA = [dict(obj=(4.0, 1.0, 4.0)), dict(obj=(3.4, 0.8, 0.0))]

_STAGE25_VIEJO = {
    # 0 · gancho: Lula mira a cámara con miedo; el trineo cruza el cielo y se estrella al lado de la plaza
    0: [*BASE, CAM("general"),
        *_cast(("LULA", (-0.6, -1.4)), ("PIPO", (-1.8, -0.4)), ("TOTO", (0.6, -0.2)), ("ZUMBI", (-2.8, -0.8))),
        A("LULA", "mirar_camara", 0), CARA("PIPO", "sorpresa", 0, 1), A("LULA", "temblar", 0), SFX("whoosh", 0),
        VUELO(0, [(1.15, 0.05), (0.85, 0.18), dict(obj=(TRINEO[0], TRINEO[1], 0.8))], size=0.2),
        G("sleigh25_crash", TRINEO, 1.3, 1, mostrar=True, magia=True),
        dict(mode="rompe", obj=(TRINEO[0], TRINEO[1], 1.3), frm=1, at="inicio", dur=1.0, sp="gift", n=5),
        SFX("crash", 1), A("TOTO", "caer", 1), A("ZUMBI", "temblar", 1), CARA("TOTO", "sorpresa", 1, 2),
        A("PIPO", "saltar_alto", 2), A("LULA", "temblar", 2), A("LULA", "mirar_camara", 3),
        A("LULA", "esconderse", 3), CARA("PIPO", "sorpresa", 3)],
    # 2 · Papá Noel sale de atrás del trineo saludando; Lula vuela a esconderse detrás del árbol
    2: [*BASE, CAM("general"), CHOCADO, *[G(g, p, 0.35, 0) for g, p in
                                           (("gift", (1.4, 1.6)), ("gift_blue", (3.8, 1.4)), ("gift_green", (2.0, 0.6)))],
        *_cast(("TOTO", (0.2, 0.6)), ("PIPO", (-0.8, -0.2)), ("ZUMBI", (-1.6, 0.8)), ("LULA", (-1.0, -1.2)),
               (N, (3.6, 3.6))),
        A("TOTO", "senalar", 0, hacia="sleigh25_crash"), A("PIPO", "senalar", 1, hacia="gift_blue"),
        WALK(N, (2.0, 1.8), 2), A(N, "brazos_arriba", 2), SFX("boing", 2),
        CARA("PIPO", "sorpresa", 3), A("PIPO", "saltar_alto", 3), A("TOTO", "brazos_arriba", 4),
        CARA("LULA", "sorpresa", 5), WALK("LULA", (-3.0, 3.2), 5), A("LULA", "esconderse", 5)],
    # 3 · Ramito llega volando y aterriza; Toto señala su estrella
    3: [*BASE, CAM("general"), CHOCADO,
        *_cast(("PIPO", (-0.6, 0.0)), ("TOTO", (0.6, 0.4)), ("ZUMBI", (-1.8, 0.6)), (N, (2.0, 1.8)),
               (R_, (4.2, 0.4))),
        WALK(R_, (3.2, 0.6), 0, alto=0.0), SFX("whoosh", 0), A("PIPO", "saltar_alto", 1),
        A(R_, "senalar", 2, hacia="cielo"), A(N, "senalar", 3, hacia="sleigh25_crash"),
        A(N, "senalar", 4, hacia="arbol"), A("TOTO", "senalar", 5, hacia="arbol"), A("TOTO", "saltar_alto", 5),
        dict(mode="sparkle", who="TOTO", frm=5)],
    # 4 · la promesa (Lula asoma detrás del árbol; Abu llega caminando)
    4: [*BASE, CAM("general"), CHOCADO,
        *_cast((N, (1.8, 1.6)), ("ZUMBI", (0.4, 0.2)), ("PIPO", (-0.6, -0.4)), ("LULA", (-3.0, 3.0)),
               ("ABU", (-4.6, -0.6))),
        A(N, "mirar_camara", 0), A("ZUMBI", "senalar", 1, hacia="LULA"), A("PIPO", "senalar", 2, hacia="LULA"),
        A("LULA", "temblar", 3), A("LULA", "esconderse", 3), WALK("ABU", (-2.4, 1.2), 3),
        A("ABU", "abrazar", 4, hacia="LULA"), A("ABU", "mirar_camara", 5)],
    # 5 · gags: Toto se estira hacia su estrella; Zumbi gira y se marea
    5: [*BASE, CAM("general"),
        *_cast(("TOTO", (-1.6, 1.4)), ("ZUMBI", (0.2, 0.0)), ("ABU", (-2.8, 0.4)), (N, (1.8, 1.6))),
        A("TOTO", "estirarse", 0, hacia="arbol"), A("ABU", "senalar", 1, hacia="arbol"),
        A("ZUMBI", "girar", 2), dict(mode="sparkle", who="ZUMBI", frm=2), A("TOTO", "senalar", 3, hacia="ZUMBI"),
        A("ZUMBI", "temblar", 4), A("ZUMBI", "caer", 4), SFX("plop", 4), A(N, "brazos_arriba", 5)],
    # 6 · todos empujan el trineo: ¡ARRIBA! (nube de nieve que tapa el cambio) y Toto cae en la nieve
    6: [*BASE, CAM("general", solo=True), G("sleigh25_crash", TRINEO, 1.3, 0, 4, mostrar=True, magia=True),
        G("sleigh25", TRINEO, 1.15, 5, magia=True),
        dict(mode="rompe", obj=(TRINEO[0], TRINEO[1], 1.3), frm=4, at="fin", dur=1.1, sp="snowball19", n=6),
        *_cast((N, (4.4, 2.2)), ("TOTO", (1.3, 2.6)), ("PIPO", (0.6, 1.6)), (R_, (3.9, 3.4)), ("ZUMBI", (2.0, 1.4))),
        A(N, "senalar", 0, hacia="sleigh25_crash"), A("TOTO", "estirarse", 1, hacia="sleigh25_crash"),
        A("TOTO", "mirar_camara", 1), A("TOTO", "temblar", 2), A("PIPO", "estirarse", 3, hacia="sleigh25_crash"),
        A(R_, "estirarse", 3, hacia="sleigh25_crash"), A("ZUMBI", "estirarse", 3, hacia="sleigh25_crash"),
        A("TOTO", "caer", 4), SFX("plop", 4, at="fin"), A("PIPO", "brazos_arriba", 5), A("TOTO", "saltar_alto", 5)],
    # 7 · la risa fuerte: Lula llueve sobre Toto; Papá Noel se tapa la boca y ríe bajito
    7: [*BASE, CAM("general"), PARADO,
        *_cast((N, (2.0, 1.6)), ("LULA", (-0.6, 0.6)), ("TOTO", (-0.6, 0.2)), ("PIPO", (-2.0, 0.0))),
        A(N, "brazos_arriba", 0), SFX("boing", 0), A("LULA", "temblar", 1), dict(mode="rain", n=16, frm=1, hasta=2),
        A("TOTO", "temblar", 2), CARA("TOTO", "sorpresa", 2), CARA(N, "sorpresa", 3), A(N, "agacharse", 3),
        A(N, "mirar_camara", 4), A("PIPO", "mirar_camara", 5)],
    # 8 · mirar de lejos y saludar: Lula asoma, saluda; Papá Noel bajito
    8: [*BASE, CAM("general"), PARADO,
        *_cast(("LULA", (-3.0, 2.8)), ("ABU", (-2.2, 1.2)), (N, (2.2, 1.6)), ("PIPO", (0.2, 0.0))),
        A("ABU", "senalar", 0, hacia=N), A("LULA", "senalar", 1, hacia=N), A("ABU", "mirar_camara", 2),
        A("LULA", "brazos_arriba", 3), A(N, "brazos_arriba", 4), dict(mode="sparkle", who="LULA", frm=5),
        A("LULA", "girar", 5), A("PIPO", "brazos_arriba", 6)],
    # 10 · un pasito, otro pasito, la mano, la barba de nube: Lula brilla
    10: [*BASE, CAM("general"), PARADO,
         *_cast(("LULA", (-2.4, 2.2)), (N, (1.2, 1.4)), ("PIPO", (-3.2, 0.6)), ("ZUMBI", (2.6, 0.4))),
         A("PIPO", "mirar_camara", 0), WALK("LULA", (-1.2, 1.8), 1), WALK("LULA", (0.0, 1.5), 2),
         A(N, "estirarse", 2, hacia="LULA"), A("LULA", "estirarse", 3, hacia=N), SFX("clic", 3),
         A("LULA", "estirarse", 4, hacia=N), A(N, "abrazar", 5, hacia="LULA"),
         A("LULA", "saltar_alto", 6), dict(mode="sparkle", who="LULA", frm=6), SFX("tada", 6),
         A("ZUMBI", "senalar", 7, hacia="LULA"), dict(mode="sparkle", who="LULA", frm=7)],
    # 12 · la nube gigante: apagón; Toto se choca; solo brilla Lula
    12: [*BASE, CAM("general"), PARADO, OSCURO(0),
         *_cast(("ABU", (-2.0, 0.4)), ("TOTO", (-0.2, 1.2)), ("LULA", (0.8, 0.0)), (R_, (3.4, 0.6)), (N, (2.2, 1.8))),
         SFX("whoosh", 0), A("ABU", "temblar", 0), WALK("TOTO", (-1.4, 3.0), 1), A("TOTO", "caer", 1),
         SFX("plop", 1, at="fin"), A("LULA", "brazos_arriba", 2), dict(mode="sparkle", who="LULA", frm=2),
         A(R_, "saltar_alto", 3), A(N, "senalar", 4, hacia="LULA"), A("LULA", "saltar_alto", 5)],
    # 13 · quién va y quién se queda (a oscuras); Papá Noel sube al trineo
    13: [*BASE, CAM("general"), PARADO, OSCURO(0, extra=[dict(who="ABU", r=0.16, calida=True)]),
         *_cast(("ZUMBI", (0.4, 0.4)), ("ABU", (-2.4, 0.2)), ("TOTO", (-1.2, -0.4)), ("PIPO", (-0.2, -0.8)),
                ("LULA", (1.4, 0.4)), (R_, (3.6, 0.6)), (N, (2.4, 1.6))),
         A("ZUMBI", "girar", 0), OBJ("taza", "mug", en=(-1.9, -0.1), alto=0.32, pasa=[("agarra", "ABU", 1, dict(va=False))]),
         A("TOTO", "brazos_arriba", 2), A("PIPO", "mirar_camara", 3), A(R_, "saltar_alto", 4),
         WALK(N, (2.6, 2.6), 4), A(N, "brazos_arriba", 5)],
    # 14 · el vuelo sobre las casitas (vista «aldea»): Lula adelante, Zumbi al lado, el trineo atrás
    14: [MU, PS, NOCHE, CAM("aldea", solo=True), OSCURO(0, extra=[dict(at=[(0.15, 0.3), (0.85, 0.3)], r=0.18,
                                                                       periodo=9.0)]),
         *_cast(("LULA", (0.2, 4.0)), ("ZUMBI", (-1.0, 4.4))),
         WALK("LULA", (0.2, 4.0), 0, alto=1.6, libre=True), WALK("ZUMBI", (-1.0, 4.4), 0, alto=1.4, libre=True),
         VUELO(0, [(-0.15, 0.25), (0.3, 0.22)], frases=2, size=0.24),
         A("LULA", "mirar_camara", 0), A("LULA", "brazos_arriba", 2), SFX("whoosh", 2),
         WALK("LULA", (0.6, 4.0), 2, alto=2.4, libre=True), VUELO(2, [(0.3, 0.22), (0.55, 0.1)], frases=2, size=0.24),
         A("ZUMBI", "mirar_camara", 3), A("ZUMBI", "brazos_arriba", 3),
         WALK("LULA", (0.8, 4.0), 4, alto=1.4, libre=True), VUELO(4, [(0.55, 0.1), (0.8, 0.3)], frases=1, size=0.24, hasta=None),
         A("ZUMBI", "saltar_alto", 5), dict(mode="sparkle", who="ZUMBI", frm=5)],
    # 15 · el chocolate de Toto (en la plaza, a oscuras con el farol de Abu)
    15: [*BASE, CAM("general"), OSCURO(0, extra=[dict(who="ABU", r=0.2, calida=True), dict(who="TOTO", r=0.14)]),
         *_cast(("ABU", (-1.4, 0.4)), ("TOTO", (0.0, 0.0)), ("PIPO", (1.4, 0.2))),
         OBJ("taza", "mug", en=(-0.5, -0.2), alto=0.32, pasa=[("agarra", "TOTO", 1, dict(va=False))]), A("ABU", "senalar", 0, hacia="cielo"), SFX("nam", 1), A("TOTO", "temblar", 2),
         CARA("TOTO", "sorpresa", 2), A("PIPO", "senalar", 3, hacia="TOTO"), A("PIPO", "saltar_alto", 3),
         A("ABU", "abrazar", 4, hacia="TOTO"), A("PIPO", "senalar", 5, hacia="cielo"),
         dict(sp="sleigh25_vuelo", em="•", mode="vuela", frm=5, frases=1, size=0.08, pts=[(0.9, 0.12), (0.7, 0.08)])],
    # 16 · los regalos caen por las chimeneas (vista «aldea»)
    16: [MU, PS, NOCHE, CAM("aldea", solo=True), OSCURO(0),
         *_cast(("LULA", (0.4, 4.0)), ("ZUMBI", (-0.8, 4.4))),
         WALK("LULA", (0.4, 4.0), 0, alto=2.2, libre=True), WALK("ZUMBI", (-0.8, 4.4), 0, alto=2.0, libre=True),
         VUELO(0, [(0.15, 0.12), (0.7, 0.1)], frases=5, size=0.22, quieta=True, hasta=None),
         *[dict(sp=g, em="•", mode="vuela", frm=k, frases=1, size=0.07, quieta=True,
                pts=[(x0, 0.16), (x1, 0.42)]) for k, (g, x0, x1) in
           enumerate((("gift", 0.2, 0.28), ("gift_blue", 0.3, 0.36), ("gift_green", 0.4, 0.5),
                      ("gift_yellow", 0.5, 0.62), ("gift", 0.62, 0.71)))],
         SFX("plop", 0, at="fin"), A("ZUMBI", "mirar_camara", 1), SFX("plop", 1, at="fin"), SFX("plop", 2, at="fin"),
         SFX("plop", 3, at="fin"), A("LULA", "brazos_arriba", 4), A("LULA", "mirar_camara", 5),
         dict(mode="sparkle", who="LULA", frm=5)],
    # 17 · Lula le habla a la nube gigante: se corre (se termina el apagón) y vuelven la luna y las estrellas
    17: [MU, PS, NOCHE, CAM("aldea", solo=True), OSCURO(0, hasta=1, at="fin"),
         *_cast(("LULA", (0.2, 4.0)), ("ZUMBI", (-1.0, 4.4))),
         WALK("LULA", (0.2, 4.0), 0, alto=2.4, libre=True), WALK("ZUMBI", (-1.0, 4.4), 0, alto=1.8, libre=True),
         VUELO(0, [(0.75, 0.12), (0.78, 0.14)], frases=5, size=0.22, quieta=True, hasta=None),
         A("LULA", "mirar_camara", 0), A("LULA", "estirarse", 1, hacia="cielo"), SFX("whoosh", 1, at="fin"),
         A("ZUMBI", "saltar_alto", 2), dict(mode="sparkle", who="ZUMBI", frm=2), dict(mode="sparkle", who="LULA", frm=3),
         A("LULA", "girar", 4), SFX("tada", 3)],
    # 19 · la campanita: Papá Noel se la da a Lula; abrazo; Toto con bigote de chocolate
    19: [*BASE, CAM("general"), PARADO,
         *_cast((N, (1.6, 1.4)), ("LULA", (0.2, 0.6)), ("PIPO", (-1.0, -0.2)), ("TOTO", (-2.2, 0.4)),
                ("ABU", (-3.4, 1.0)), ("ZUMBI", (-0.6, 1.8)), (R_, (3.6, 0.6))),
         A(N, "mirar_camara", 0),
         OBJ("campana", "bell25", en=(1.2, 1.0), alto=0.32, pasa=[("agarra", N, 1, dict(va=False)), ("da", "LULA", 2)]),
         SFX("ding", 2), dict(mode="sparkle", who="LULA", frm=2), A("LULA", "saltar_alto", 2),
         A(N, "senalar", 3, hacia="LULA"), A("LULA", "abrazar", 4, hacia=N), A("TOTO", "saltar_alto", 5),
         WALK("TOTO", (0.8, 0.8), 5), A("TOTO", "abrazar", 5, hacia=N), A(N, "brazos_arriba", 6)],
    # 20 · el trineo se va volando entre las estrellas
    20: [*BASE, CAM("general"),
         *_cast(("PIPO", (-0.6, -0.4)), ("LULA", (0.6, 0.0)), ("TOTO", (1.6, 0.4)), ("ZUMBI", (-1.8, 0.4)),
                ("ABU", (-3.0, 1.0))),
         ON("bell25", "LULA", 0, w=0.3),
         VUELO(0, [dict(obj=(TRINEO[0], TRINEO[1], 0.8)), (0.75, 0.2), (1.2, 0.02)], frases=3, size=0.2, hasta=None),
         SFX("whoosh", 0), *[A(w, "brazos_arriba", 0) for w in ("PIPO", "TOTO", "ZUMBI", "ABU")],
         SFX("ding", 1), A("LULA", "saltar_alto", 1), A("PIPO", "senalar", 2, hacia="cielo"),
         dict(mode="sparkle", who="LULA", frm=2)],
    # 22 · cierre bajo el árbol
    22: [*BASE, CAM("general"),
         *_cast(("PIPO", (-0.4, 0.0)), ("LULA", (0.8, 0.4)), ("TOTO", (1.8, 0.6)), ("ZUMBI", (-1.6, 0.6)),
                ("ABU", (-2.8, 1.2))),
         ON("bell25", "LULA", 0, w=0.3),
         A("PIPO", "mirar_camara", 0), A("LULA", "saltar_alto", 1), SFX("ding", 1), A("TOTO", "saltar_alto", 2),
         A("PIPO", "brazos_arriba", 3), dict(mode="sparkle", who="LULA", frm=1)],
}


_NUEVO = {k: (k if k <= 6 else k + 1 if k <= 14 else 17 if k == 15 else k + 3) for k in range(23)}
STAGE25 = {_NUEVO[k]: v for k, v in _STAGE25_VIEJO.items()}
_GIFTS = (("gift", (1.2, 0.6)), ("gift_blue", (0.0, 0.8)), ("gift_green", (0.8, 1.4)))
STAGE25.update({
    # 6b · los regalos: Pipo cuenta; Toto los apila en la cabeza; se tambalean; Papá Noel los atrapa
    7: [*BASE, CAM("general"), PARADO, G("sack25", (3.6, 2.0), 0.8, 0),
        *[OBJ(f"r{k}", g, en=p, alto=0.35, pasa=[("agarra", "TOTO", k // 2, dict(en=1.2 * (k % 2))),
                                                ("tira", (0.4 + 0.9 * k, 1.6), 3), ("agarra", N, 4, dict(en=0.6 * k))])
          for k, (g, p) in enumerate(_GIFTS)],
        *_cast(("PIPO", (-0.4, -0.6)), ("TOTO", (0.6, 0.0)), ("ZUMBI", (-1.8, 0.0)), (N, (2.6, 1.4))),
        A("PIPO", "mirar_camara", 0), A("PIPO", "senalar", 0, hacia="gift_green"), A("TOTO", "balancearse", 2),
        A("TOTO", "caer", 3), CARA("TOTO", "sorpresa", 3), A(N, "estirarse", 4, hacia="TOTO"),
        SFX("plop", 3, at="fin"), A("TOTO", "saltar_alto", 5)],
    # 14b · el bastón gigante (vista «aldea»: los bastones de los costados); el trineo esquiva
    16: [MU, PS, NOCHE, CAM("aldea", solo=True), OSCURO(0),
         *_cast(("LULA", (0.4, 4.0)), ("ZUMBI", (-0.8, 4.4))),
         WALK("LULA", (0.4, 4.0), 0, alto=1.8, libre=True), WALK("ZUMBI", (-0.8, 4.4), 0, alto=1.6, libre=True),
         VUELO(0, [(0.85, 0.08), (0.62, 0.2)], frases=1, size=0.22),
         A("ZUMBI", "senalar", 0, hacia="cielo"), CARA("ZUMBI", "sorpresa", 0), A("LULA", "mirar_camara", 1),
         WALK("LULA", (-0.6, 4.0), 1, alto=1.8, libre=True), VUELO(1, [(0.62, 0.2), (0.3, 0.28)], frases=2, size=0.22),
         SFX("whoosh", 2), A("LULA", "mirar_camara", 3), WALK("LULA", (0.8, 4.0), 3, alto=2.2, libre=True),
         VUELO(3, [(0.3, 0.28), (0.6, 0.12)], frases=2, size=0.22, hasta=None), A("ZUMBI", "saltar_alto", 4),
         dict(mode="sparkle", who="LULA", frm=4)],
    # 15b · la plaza alienta a Lula (a oscuras, con la luz cálida de Abu); la lucecita cruza el cielo
    18: [*BASE, CAM("general"), OSCURO(0, extra=[dict(who="ABU", r=0.2, calida=True), dict(who="PIPO", r=0.14),
                                                  dict(who="TOTO", r=0.14)]),
         *_cast(("PIPO", (-0.6, -0.4)), ("TOTO", (0.6, 0.0)), ("ABU", (-1.8, 0.4))),
         A("PIPO", "mirar_camara", 0), *[A(w, "brazos_arriba", 1) for w in ("PIPO", "TOTO", "ABU")],
         A("TOTO", "saltar_alto", 2), *[A(w, "saltar_alto", 3) for w in ("PIPO", "TOTO", "ABU")],
         dict(sp="sleigh25_vuelo", em="•", mode="vuela", frm=0, frases=4, size=0.08,
              pts=[(0.15, 0.1), (0.5, 0.06), (0.85, 0.12)])],
})

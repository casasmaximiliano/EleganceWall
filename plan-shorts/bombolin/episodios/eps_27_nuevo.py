"""Día 27 (viernes 25/12, 17:00): «Hay un MONSTRUO en el regalo» — historia 100 % original.
Título: «Hay un MONSTRUO en el regalo 🎁 Capítulo completo | Bombolín y sus amigos».

Emoción: miedo a lo que no conozco (respiro, doy un pasito y lo miro con alguien). Queda un regalo gigante sin abrir que
salta y hace «¡GRRR!». La caja no deja oír bien: «¡GRRR… asos!» («¡pasos!»), «¡…azos!» («¡zarpazos!»). Recién al final
se abre y se oye entero: «¡GRRR… andes abrazos!»: es Rugi, un dinosaurio de juguete a cuerda.
Empieza con acción (primer cuadro = la miniatura). Canción: canciones/grr (chachachá). Objetos: 3d/objetos27.py.
Rugi habla «desde la caja» con el invitado «Rugi caja» (la misma voz, apagada), que nunca está en el reparto.
Regalo que salta: brinca=[(frase, saltos)] y desliza=[(frase, (x, y))] en los objetos del piso (episode.py).
"""
from eps_26_nuevo import A, CAM, CARA, CO, CU, DIA, G, GIRO, L, MU, ON, SFX, WALK, _cast, _vuela
from trabajos import TRABAJO  # noqa: F401
from vivos import OBJ

C = "G:Rugi caja"      # se oye desde adentro de la caja (no se ve)
R, RC = "G:Rugi", "G:Rugi"
RG = (2.6, 0.7)        # donde está el regalo al principio
RG2 = (1.3, -0.4)      # después de caminar
RG3 = (4.9, 1.6)       # al lado de la cama
ALTO = 1.95
ALTOS = {"gift27": 1.0, "gift27_ojos": 1.175, "gift27_open": 0.759}  # misma caja en los tres


def REG(at=RG, sp="gift27", brinca=(), frm=0, hasta=None, **kw):
    kw.setdefault("magia", True)
    kw.setdefault("mostrar", True)
    return G(sp, at, ALTO * ALTOS[sp], frm, hasta, brinca=list(brinca), **kw)


def GRR(frm, **kw):
    return [SFX("grunido", frm, **kw), SFX("caja", frm, **kw)]


S27 = [
    # 0 · GANCHO (acción): el regalo gruñe
    ("room", ["🎁"], "PIPO TOTO", [
        L(C, "¡Grrrrr!"),
        L("PIPO", "¡Ay! ¡El regalo gruñó!"),
        L(C, "¡GRRRRR!"),
        L("TOTO", "¡Uy, uy, uy! ¡Hay un monstruo ahí adentro!"),
        L("PIPO", "¡Rápido, Toto! ¡A escondernos!")]),
    # 1 · se mueve solo
    ("room", ["🎁"], "ZUMBI TOTO PIPO LULA:calm", [
        L("ZUMBI", "¡Zzzí! ¡El regalo se mueve solo!"),
        L("ZUMBI", "¡Un salto! ¡Dos saltos! ¡Tres saltos!"),
        L("TOTO", "¡Sálvese quien pueda!"),
        L("PIPO", "¡Toto! ¡Tienes un papel en la cabeza!"),
        L("TOTO", "¡No es un papel! ¡Es mi casco!"),
        L("LULA", "¿Y quién está ahí adentro?"),
        L("PIPO", "¡Hoy lo vamos a descubrir!")]),
    ("SONGCLIP", "grr", 0, 12.2),
    # 3 · un regalo sin nombre
    ("room", ["🎁"], "ABU PIPO ZUMBI LULA:happy TOTO", [
        L("ABU", "¡Cuántos papeles! ¿Ya abrieron todos los regalos?"),
        L("PIPO", "Todos menos uno, Abu. ¡Ese!"),
        L("ABU", "¡Qué grandote! ¿Y para quién es?"),
        L("ZUMBI", "¡Zzzí! ¡No tiene nombre por ningún lado!"),
        L("LULA", "¡Qué emoción! ¿Lo abrimos?"),
        L(C, "¡Grrrrr!"),
        L("LULA", "¡Ay! ¡Mejor no!"),
        L("PIPO", "Abu, ¿tú sabes qué hay adentro?"),
        L("ABU", "No, mi cielo. Pero podemos averiguarlo juntos.")]),
    # 4 · primer intento, en puntitas
    ("room", ["👣"], "PIPO TOTO ZUMBI LULA:calm", [
        L("PIPO", "Primer intento. Vamos en puntitas de pie."),
        L("PIPO", "¿Vienes con nosotros? ¡Shhh! Tip, tip, tip."),
        L("ZUMBI", "¡Zzzí! ¡Yo voy adelante!"),
        L("TOTO", "¡Achís! ¡Uy! ¡Perdón!"),
        L("PIPO", "¡Shhh, Toto! Otro pasito… y otro pasito…"),
        L("LULA", "Ya casi, ya casi…"),
        L(C, "¡GRRRRRRR!"),
        L("ALL", "¡Aaaah!")]),
    # 5 · todos sentados
    ("room", ["💥"], "TOTO PIPO LULA:sad ZUMBI", [
        L("TOTO", "¡Ay, mi colita!"),
        L("PIPO", "¡Nos caímos todos!"),
        L("ZUMBI", "¡Zzzí! ¡Yo me caí para arriba!"),
        L("LULA", "Tengo miedo. ¡Suena como un león!"),
        L("TOTO", "¡O como un tractor con hambre!"),
        L("PIPO", "Necesitamos un plan. ¡Un plan muy bueno!")]),
    # 6 · el estetoscopio
    ("room", ["🩺"], "PIPO ZUMBI TOTO LULA:calm", [
        L("PIPO", "¡Ya sé! Lo voy a escuchar con esto."),
        L("ZUMBI", "¡El estetoscopio! ¡Qué buena idea!"),
        L("PIPO", "Me acerco despacito… y escucho."),
        L("PIPO", "¡Tac, tac, tac! ¡Tac, tac, tac!"),
        L("LULA", "¿Tac, tac, tac? ¡Tiene corazón!"),
        L("TOTO", "¡O está comiendo galletas!"),
        L("PIPO", "¡Shhh! Ahora se quedó calladito…"),
        L(C, "¡GRRR!"),
        L("PIPO", "¡Ay, mi orejita!")]),
    # 7 · el escudo
    ("room", ["🛡"], "TOTO PIPO ZUMBI", [
        L("TOTO", "¡Tengo un plan! ¡Un escudo!"),
        L("PIPO", "¿La bandeja de la abuela?"),
        L("TOTO", "¡Sí! Con un escudo nadie tiene miedo."),
        L("ZUMBI", "¡Zzzí! ¡Brilla como un espejo!"),
        L("TOTO", "¿A ver? ¡AAAH! ¡Otro monstruo!"),
        L("PIPO", "¡Toto, ese eres tú!"),
        L("TOTO", "¿Yo? ¡Qué monstruo tan guapo!"),
        L("ZUMBI", "¡Ja, ja, ja! ¡Se asustó de su cara!")]),
    # 8 · segundo intento: «asos»
    ("room", ["🛡"], "PIPO TOTO LULA:calm ZUMBI", [
        L("PIPO", "Segundo intento. ¡Todos detrás del escudo!"),
        L("TOTO", "Yo voy último. ¡Digo, yo cuido atrás!"),
        L("PIPO", "¡Hola! ¿Quién está ahí?"),
        L(C, "¡Grrr… asos!"),
        L("LULA", "¡Habló! ¿Qué dijo?"),
        L("TOTO", "¡Dijo PASOS! ¡Viene caminando!"),
        L("ZUMBI", "¡Zzzí! ¡Miren! ¡Es verdad!")]),
    # 9 · los persigue alrededor de la alfombra
    ("room", ["🏃"], "TOTO ZUMBI PIPO LULA:sad", [
        L("TOTO", "¡Uy, uy, uy! ¡Nos persigue un regalo!"),
        L("PIPO", "¡Corran! ¡Por aquí!"),
        L("ZUMBI", "¡Más rápido! ¡Más rápido!"),
        L("LULA", "¡Que no me moje el moño! ¡Digo, el pelo!"),
        L("TOTO", "¡Me tropecé con el papel!"),
        L("PIPO", "¡Arriba, Toto! ¡A la cocina!")]),
    ("SONGCLIP", "grr", 24.2, 36.6),
    # 11 · la cocina: otro gruñido
    ("room", ["🍪"], "PIPO TOTO LULA:sad ZUMBI", [
        L("PIPO", "¡Uf! Aquí estamos a salvo."),
        L("LULA", "¿Seguro? Shhh… escuchen."),
        L("ZUMBI", "¡Zzzí! ¿Qué fue ese ruido?"),
        L("LULA", "¡El monstruo está en la cocina!"),
        L("PIPO", "¡Otra vez! ¡Y suena muy cerquita!"),
        L("ZUMBI", "¡Zzzí! ¡Viene de… Toto!"),
        L("TOTO", "¿De mí? ¡Uy! Es mi barriga."),
        L("TOTO", "¡Es que tengo mucha hambre!"),
        L("PIPO", "¡Ja, ja, ja! ¡Qué susto nos dio tu barriga!")]),
    # 12 · la galleta
    ("room", ["🍪"], "ABU TOTO PIPO LULA:calm", [
        L("ABU", "¿Quién gruñe tanto por aquí?"),
        L("TOTO", "¡Mi barriga, Abu Tortu!"),
        L("ABU", "Eso se arregla con una galletita."),
        L("TOTO", "¡Ñam, ñam, ñam! ¡Qué rica!"),
        L("PIPO", "¿Oyeron? ¡Su barriga ya no gruñe!"),
        L("LULA", "Entonces, no todos los gruñidos son de monstruos."),
        L("ABU", "¡Claro! Un ruido da miedo cuando no sabes qué es.")]),
    # 13 · respiro, pasito y con alguien
    ("room", ["🌬"], "ABU PIPO LULA:calm ZUMBI TOTO", [
        L("PIPO", "Abu, ¿y cómo se va el miedo?"),
        L("ABU", "Primero, respiramos. Así: ¡fuuuu!"),
        L("PIPO", "¡Sopla conmigo! ¡Fuuuu!"),
        L("ZUMBI", "¡Fuuu! ¡Uy! ¡Me fui para atrás!"),
        L("ABU", "Después, un pasito. Chiquitito."),
        L("TOTO", "¡Un pasito! ¡Mira, Abu, lo hago yo!"),
        L("ABU", "Y siempre, siempre… ¡con un amigo al lado!"),
        L("LULA", "¡Yo quiero ir al lado de Bombolín!"),
        L("PIPO", "¡Respiro, un pasito y con un amigo! ¡Vamos!")]),
    ("SONG", "grr"),
    # 15 · el regalo no está
    ("room", ["❓"], "PIPO TOTO ZUMBI LULA:calm", [
        L("PIPO", "¡Ya volvimos, regalo! ¿Regalo?"),
        L("TOTO", "¡No está! ¡Desapareció!"),
        L("ZUMBI", "¡Zzzí! ¡Un regalo gigante no desaparece!"),
        L("LULA", "¡Miren el piso! ¡Hay brillitos!"),
        L("PIPO", "¡Son sus huellas! ¡Un camino de brillitos!"),
        L("TOTO", "¡Soy el detective Toto! ¡Snif, snif, snif!"),
        L("ZUMBI", "¿Y a qué huele, detective?"),
        L("TOTO", "¡A regalo! ¡Y un poquito a mis pies!")]),
    # 16 · siguen el rastro
    ("room", ["✨"], "PIPO TOTO ZUMBI LULA:happy", [
        L("PIPO", "¡Sigamos los brillitos! ¿Tú los ves?"),
        L("LULA", "¡Ahí hay uno! ¡Y ahí hay otro!"),
        L("ZUMBI", "¡Zzzí! ¡Van para la ventana!"),
        L("TOTO", "¿Está detrás de la lámpara? ¡No!"),
        L("TOTO", "¿Está adentro de mi casco? ¡Tampoco!"),
        L("PIPO", "¡El camino sigue hasta la cama!"),
        L("LULA", "¡Ay! ¡Lo veo! ¡Lo veo!")]),
    # 17 · al lado de la cama; Lula llueve
    ("room", ["🌧"], "LULA:sad TOTO PIPO ZUMBI", [
        L("LULA", "¡Está ahí, al lado de la cama!"),
        L(C, "¡Grrrrr!"),
        L("LULA", "¡Buaaa! ¡Me asusté y me puse a llover!"),
        L("TOTO", "¡Glu, glu! ¡Me estás bañando a mí!"),
        L("PIPO", "Lula, ¿te acuerdas? Respiramos."),
        L("LULA", "¡Fuuuu! Un poquito mejor…"),
        L("ZUMBI", "¡Zzzí! ¡Y yo estoy a tu lado!"),
        L("TOTO", "¡Yo también! ¡Todo mojado, pero al lado!")]),
    # 18 · Toto también es un monstruito
    ("room", ["🧡"], "ZUMBI TOTO LULA:calm PIPO", [
        L("ZUMBI", "¿Y si es un monstruo muy, muy malo?"),
        L("LULA", "¡Los monstruos dan mucho miedo!"),
        L("TOTO", "¡Un momento! ¡Yo soy un monstruito!"),
        L("PIPO", "¡Es verdad! ¡Toto es un monstruito!"),
        L("TOTO", "¿Y yo doy miedo?"),
        L("LULA", "¡No, Toto! ¡Tú das risa! Perdóname."),
        L("TOTO", "Te perdono. ¡Miren cómo somos los monstruitos!"),
        L("TOTO", "¡Bailamos! ¡Pum, pum, pum!"),
        L("TOTO", "¡Damos vueltas! ¡Y nos caemos! ¡Uy!")]),
    # 19 · disfrazado de regalo
    ("room", ["🎀"], "TOTO ZUMBI PIPO", [
        L("TOTO", "¡Ya sé! ¡Voy a hablar con él!"),
        L("PIPO", "¿Con un moño en la cabeza?"),
        L("TOTO", "¡Claro! Así cree que soy otro regalo."),
        L("ZUMBI", "¡Zzzí! ¡Qué regalo tan peludo!"),
        L("TOTO", "¡Shhh! Los regalos no se ríen. ¡Ji, ji!"),
        L("TOTO", "Buenas tardes, señor regalo."),
        L(C, "¡Grrr!"),
        L("TOTO", "¡Me saludó! ¡Creo que le gusta mi moño!")]),
    # 20 · conversan
    ("room", ["💬"], "TOTO PIPO LULA:calm ZUMBI", [
        L("TOTO", "Ahora le hablo en idioma monstruo. ¡Grrr!"),
        L(C, "¡Grrr!"),
        L("TOTO", "¡Grrr, grrr!"),
        L(C, "¡Grrr, grrr!"),
        L("LULA", "¡Están conversando! ¿Qué te dijo?"),
        L("TOTO", "Dijo: «¿Me pasas la mayonesa?»."),
        L("PIPO", "¡Ja, ja, ja! ¡Toto, eso no es!"),
        L("PIPO", "Probemos juntos. ¡Grrr!"),
        L(C, "¡Grrr… azos!")]),
    # 21 · ¿zarpazos?
    ("room", ["🙀"], "ZUMBI PIPO TOTO LULA:sad", [
        L("ZUMBI", "¡Dijo ZARPAZOS! ¡Zzzí! ¡Zarpazos!"),
        L("TOTO", "¡Uy, uy, uy! ¿Zarpazos con garras?"),
        L("LULA", "¡Yo me quiero ir a mi nube!"),
        L("ZUMBI", "Lula… ¡tú eres la nube!"),
        L("PIPO", "Esperen. ¿Y si escuchamos mal?"),
        L("PIPO", "La caja está cerrada. ¡No se oye bien!"),
        L("TOTO", "Entonces… ¡hay que abrirla!"),
        L("LULA", "¿Y quién se anima?")]),
    ("SONGCLIP", "grr", 48.3, 61.3),
    # 23 · Bombolín se anima
    ("room", ["🐾"], "PIPO TOTO LULA:calm ZUMBI ABU", [
        L("PIPO", "Yo me animo. Pero tengo un poquito de miedo."),
        L("ABU", "Ser valiente es animarse con un poquito de miedo."),
        L("PIPO", "Respiro. ¡Fuuuu! ¿Soplas conmigo?"),
        L("PIPO", "¡Un pasito!"),
        L("TOTO", "¡Dos pasitos! ¡Yo voy a tu lado!"),
        L("LULA", "¡Tres pasitos! ¡Y yo también!"),
        L("ZUMBI", "¡Zzzí! ¡Todos juntos!"),
        L("PIPO", "¡Llegué! ¡Lo estoy tocando!")]),
    # 24 · la cinta y los ojos
    ("room", ["🎀"], "PIPO TOTO ZUMBI LULA:calm", [
        L("PIPO", "Voy a jalar la cinta. ¿Cuentas conmigo?"),
        L("ALL", "¡Uno, dos y tres!"),
        L("TOTO", "¡La tapa se está abriendo sola!"),
        L("LULA", "¡Miren! ¡Hay dos ojos!"),
        L("ZUMBI", "¡Dos ojos enormes! ¡Zzzí!"),
        L("PIPO", "No me escapo. Respiro… y digo: ¡hola!"),
        L(C, "¡GRRRRRRR…!")]),
    # 25 · ¡RUGI! (se resuelve el título)
    ("room", ["🦖"], f"{RC} PIPO TOTO LULA:happy ZUMBI", [
        L(R, "¡GRRR… andes ABRAZOS!"),
        L("PIPO", "¡Un dinosaurio de juguete!"),
        L(R, "¡Hola! ¡Soy Rugi! ¡Quiero grandes abrazos!"),
        L("TOTO", "¡Decía ABRAZOS! ¡No decía zarpazos!"),
        L("ZUMBI", "¡Zzzí! ¡Ni pasos!"),
        L("LULA", "¡Ni mayonesa! ¡Ja, ja, ja!"),
        L("PIPO", "¿Y por qué gruñías tanto, Rugi?"),
        L(R, "¡Es que así hablan los dinosaurios! ¡Grrr!"),
        L("PIPO", "¡Yo también soy un dinosaurio! ¡Grrr!"),
        L("TOTO", "¡Ven, Rugi! ¡Un abrazo de monstruito!")]),
    # 26 · la etiqueta
    ("room", ["💌"], f"ABU PIPO TOTO {RC} LULA:happy", [
        L("ABU", "Miren, la etiqueta estaba escondida abajo."),
        L("PIPO", "¿Y qué dice, Abu?"),
        L("ABU", "Dice: «Para todos. Con cariño, Papá Noel»."),
        L("TOTO", "¿Para todos? ¡Entonces es mi hermanito!"),
        L(R, "Tenía miedo de estar solito en la caja."),
        L("LULA", "¿Tú también tenías miedo?"),
        L(R, "Sí. ¡Pero ustedes se animaron a abrir!"),
        L("PIPO", "¡Ya nunca más vas a estar solito!")]),
    # 27 · abrazo de todos
    ("room", ["🤗"], f"PIPO {RC} TOTO LULA:happy ZUMBI ABU", [
        L("PIPO", "¡Abrazo gigante! ¡Tú también! ¡Abraza fuerte!"),
        L("ALL", "¡GRRRANDES ABRAZOS!"),
        L("TOTO", "¡Uy! ¡Escucho otro gruñido!"),
        L("ZUMBI", "¿Otro monstruo?"),
        L("TOTO", "¡No! ¡Es mi barriga otra vez!"),
        L("ALL", "¡Ja, ja, ja!")]),
    ("SONGCLIP", "grr", 81.65, 92.65),
]

_C = [MU, CU]
_K = [MU, CO]
CASCO = lambda frm=0: ON("hat27", "TOTO", frm, at=(0.0, 0.13), w=0.42, anchor="bottom", magia=True)  # noqa: E731
MONO = ON("bow27", "TOTO", 0, at=(0.0, 0.14), w=0.55, anchor="bottom")
GF = dict(mode="cam", vista="general", frm=0, fija=True)  # el regalo siempre a la vista
PAPEL = [G("paper27", (-3.6, -0.8), 0.36, 0, solido=False), G("paper27", (4.2, -1.0), 0.3, 0, solido=False),
         G("ribbon27", (-1.0, 2.6), 0.24, 0, solido=False)]
ESTETO = ON("steto26", "PIPO", 0, at=(0.0, 0.62), w=0.62)
ESCUDO = ON("shield27", "PIPO", 0, at=(0.55, 0.42), w=0.62)
CORRE = lambda w, a, f, **k: WALK(w, a, f, correr=True, **k)  # noqa: E731

STAGE27 = {
    0: [*_C, GF, *PAPEL, REG(brinca=[(0, 2), (1, 1), (2, 4), (3, 1)]),
        *_cast(("PIPO", (0.3, -0.3)), ("TOTO", (-1.9, 0.0))),
        CARA("PIPO", "sorpresa", 0, 2), A("PIPO", "temblar", 0), *GRR(0), A("PIPO", "saltar_alto", 1), *GRR(2),
        A("TOTO", "temblar", 2), CARA("TOTO", "sorpresa", 2, 3), A("TOTO", "senalar", 3, hacia="gift27"),
        CORRE("PIPO", (-3.0, 0.3), 4), CORRE("TOTO", (-4.6, 0.6), 4), A("PIPO", "esconderse", 4, delay=1.0)],
    1: [*_C, GF, *PAPEL, REG(brinca=[(0, 2), (1, 3), (2, 1)]),
        *_cast(("ZUMBI", (0.4, 0.2)), ("TOTO", (-1.4, -0.4)), ("PIPO", (-3.2, 0.4)), ("LULA", (-4.8, 1.0))),
        A("ZUMBI", "senalar", 0, hacia="gift27"), SFX("caja", 0), SFX("caja", 1), SFX("caja", 1, at="mitad"),
        A("ZUMBI", "girar", 1), CORRE("TOTO", (-1.9, 2.4), 2), A("TOTO", "caer", 2, delay=0.9), SFX("plop", 2, at="fin"),
        CORRE("TOTO", (-1.5, -0.4), 3), CASCO(3), A("PIPO", "senalar", 3, hacia="TOTO"), A("TOTO", "mirar_camara", 4),
        A("TOTO", "saltitos", 4), A("LULA", "senalar", 5, hacia="gift27"), A("PIPO", "mirar_camara", 6),
        A("PIPO", "brazos_arriba", 6)],
    3: [*_C, GF, CAM("izq", 7), *PAPEL, REG(brinca=[(5, 3)]), CASCO(),
        *_cast(("ABU", (-3.7, -0.2)), ("PIPO", (-0.9, 0.0)), ("ZUMBI", (0.4, 1.4)), ("LULA", (4.6, 1.6)),
               ("TOTO", (-5.6, 0.8))),
        GIRO("ABU", 0, 0, hacia="PIPO"), A("PIPO", "senalar", 1, hacia="gift27"), WALK("ABU", (-3.3, 0.3), 2),
        A("ZUMBI", "girar", 3), A("LULA", "brazos_arriba", 4), *GRR(5), CARA("ABU", "sorpresa", 5),
        CARA("PIPO", "sorpresa", 5), A("PIPO", "temblar", 5), A("LULA", "temblar", 6), WALK("LULA", (-0.2, 1.6), 6),
        GIRO("PIPO", 7, 7, hacia="ABU"), GIRO("ABU", 8, 8, hacia="PIPO")],
    4: [*_C, GF, *PAPEL, REG(brinca=[(6, 4), (7, 2)]), CASCO(),
        *_cast(("PIPO", (-2.6, -0.2)), ("TOTO", (-4.4, 0.0)), ("ZUMBI", (-1.0, 0.6)), ("LULA", (-3.6, 1.8))),
        A("PIPO", "mirar_camara", 0), WALK("PIPO", (-1.9, -0.2), 1), WALK("TOTO", (-3.6, -0.1), 1), SFX("pasos", 1),
        WALK("ZUMBI", (0.4, 0.5), 2), A("TOTO", "estornudar", 3), dict(mode="rafaga", who="TOTO", frm=3, lado=1, chico=True),
        WALK("PIPO", (-0.8, -0.2), 4), WALK("TOTO", (-2.7, -0.1), 4), SFX("pasos", 4), WALK("LULA", (-1.7, 1.6), 5), *GRR(6),
        CARA("PIPO", "sorpresa", 6, 7), CARA("TOTO", "sorpresa", 6, 7), A("ZUMBI", "temblar", 6),
        *[A(w, "saltar_alto", 7) for w in ("PIPO", "TOTO", "ZUMBI", "LULA")]],
    5: [*_C, CAM("izq"), *PAPEL, CASCO(),
        *_cast(("TOTO", (-3.4, 0.2)), ("PIPO", (-1.4, 0.0)), ("LULA", (-5.3, 0.6)), ("ZUMBI", (0.2, 0.6))),
        A("TOTO", "caer", 0), SFX("plop", 0), A("PIPO", "caer", 1), SFX("plop", 1), A("ZUMBI", "caer", 2),
        A("ZUMBI", "girar", 2), CARA("LULA", "triste", 3), A("LULA", "temblar", 3), A("TOTO", "mirar_camara", 4),
        A("PIPO", "brazos_arriba", 5), A("PIPO", "mirar_camara", 5)],
    6: [*_C, GF, CAM("izq", 5), CAM("general", 6, fija=True), *PAPEL, REG(brinca=[(7, 3)]), CASCO(), ESTETO,
        *_cast(("PIPO", (-1.4, -0.2)), ("ZUMBI", (-3.0, 0.8)), ("TOTO", (-4.8, 0.2)), ("LULA", (4.8, 1.4))),
        A("PIPO", "mirar_camara", 0), SFX("ding", 0), A("ZUMBI", "girar", 1), WALK("PIPO", (0.7, 0.2), 2), SFX("pasos", 2),
        A("PIPO", "alcanzar", 3), GIRO("PIPO", 2, 6, ang=65), SFX("clic", 3), SFX("clic", 3, at="mitad"),
        A("LULA", "brazos_arriba", 4), A("TOTO", "saltitos", 5), A("PIPO", "alcanzar", 6), *GRR(7),
        CARA("PIPO", "sorpresa", 7, 8), A("PIPO", "saltar_alto", 7), WALK("PIPO", (-1.0, -0.3), 8), A("PIPO", "temblar", 8)],
    7: [*_C, CAM("izq"), CASCO(), G("paper27", (-5.4, 1.0), 0.36, 0, solido=False),
        *_cast(("TOTO", (-1.2, -0.2)), ("PIPO", (-3.8, 0.0)), ("ZUMBI", (0.8, 0.5))),
        ON("shield27", "PIPO", 0, at=(0.55, 0.42), w=0.62),
        A("TOTO", "saltar_alto", 0), A("PIPO", "mirar_camara", 1), A("TOTO", "mirar_camara", 2), A("ZUMBI", "girar", 3),
        WALK("TOTO", (-1.9, -0.1), 4), CARA("TOTO", "sorpresa", 4), A("TOTO", "temblar", 4), SFX("boing", 4), A("PIPO", "senalar", 5, hacia="TOTO"),
        A("TOTO", "mirar_camara", 6), A("TOTO", "girar", 6), A("ZUMBI", "saltitos", 7)],
    8: [*_C, GF, CAM("izq", 1), CAM("general", 2, fija=True), *PAPEL, REG(brinca=[(3, 2), (5, 2), (6, 4)], desliza=[(6, RG2)], solido=False), CASCO(), ESCUDO,
        *_cast(("PIPO", (-1.6, -0.2)), ("TOTO", (-5.0, 0.0)), ("LULA", (-3.3, 1.4)), ("ZUMBI", (-0.4, 1.6))),
        WALK("PIPO", (-0.9, -0.2), 0), A("TOTO", "mirar_camara", 1), A("PIPO", "saltitos", 2), *GRR(3), CARA("PIPO", "sorpresa", 3),
        A("LULA", "temblar", 4), CARA("TOTO", "sorpresa", 5), A("TOTO", "senalar", 5, hacia="gift27"),
        A("ZUMBI", "senalar", 6, hacia="gift27"), *[SFX("caja", 6, at=a) for a in ("inicio", "mitad", "fin")],
        WALK("PIPO", (-2.0, -0.2), 6)],
    9: [*_C, GF, *PAPEL[1:], CASCO(),
        REG((3.4, 1.8), brinca=[(k, 4) for k in range(6)], solido=False,
            desliza=[(0, (2.6, -0.6)), (1, (1.2, -0.6)), (2, (0.6, 1.4)), (3, (2.4, 1.6)), (4, (2.0, 0.0)), (5, (1.2, 0.2))]),
        *_cast(("TOTO", (0.6, -0.6)), ("ZUMBI", (-0.8, 2.2)), ("PIPO", (-1.8, -0.4)), ("LULA", (-3.4, 1.6))),
        CORRE("TOTO", (-1.4, 1.6), 0), CORRE("PIPO", (-4.2, 0.2), 1), CORRE("TOTO", (-3.6, 2.4), 1), CORRE("PIPO", (-2.6, 2.2), 2),
        CORRE("ZUMBI", (-0.4, 3.0), 2), CORRE("TOTO", (-5.2, 1.0), 2), CORRE("LULA", (-1.4, 2.8), 3), CORRE("PIPO", (-1.2, -0.2), 3), CORRE("TOTO", (-3.4, -0.6), 3),
        *[SFX("caja", k) for k in range(5)], A("TOTO", "caer", 4), SFX("plop", 4), CARA("PIPO", "sorpresa", 4),
        CORRE("PIPO", (-4.0, 0.8), 5), CORRE("TOTO", (-5.4, 0.8), 5), A("PIPO", "senalar", 5, hacia="puerta")],
    11: [*_K, CAM("general"),
         *_cast(("PIPO", (-0.6, -0.6)), ("TOTO", (1.4, -0.6)), ("LULA", (-2.4, -0.4)), ("ZUMBI", (3.2, 0.0))),
         A("PIPO", "mirar_camara", 0), A("LULA", "temblar", 1), SFX("barriga", 1, at="fin"), A("ZUMBI", "girar", 2),
         CARA("LULA", "triste", 3), A("LULA", "temblar", 3), SFX("barriga", 4), CARA("PIPO", "sorpresa", 4),
         A("ZUMBI", "senalar", 5, hacia="TOTO"), A("TOTO", "mirar_camara", 6), SFX("barriga", 6, at="mitad"),
         A("TOTO", "saltitos", 7), A("PIPO", "saltitos", 8)],
    12: [*_K, CAM("general"),
         *_cast(("ABU", (-2.6, -0.6)), ("TOTO", (0.8, -0.8)), ("PIPO", (2.8, -0.4)), ("LULA", (-0.9, 0.0))),
         GIRO("ABU", 0, 0, hacia="TOTO"), A("TOTO", "saltar_alto", 1),
         OBJ("gal", "cookie", en=("mano", "ABU"), alto=0.42, pasa=[("da", "TOTO", 2, dict(en=1.0)), ("come", "TOTO", 3)]) | dict(boca=-0.15),
         A("TOTO", "morder", 3), SFX("nam", 3), A("PIPO", "senalar", 4, hacia="TOTO"), A("LULA", "mirar_camara", 5),
         GIRO("ABU", 6, 6, hacia="TOTO")],
    13: [*_K, CAM("general"),
         *_cast(("ABU", (-1.6, -0.6)), ("PIPO", (0.4, -0.7)), ("LULA", (-3.4, -0.4)), ("ZUMBI", (3.8, 0.0)), ("TOTO", (2.2, -0.6))),
         GIRO("PIPO", 0, 0, hacia="ABU"), A("ABU", "estirarse", 1), A("PIPO", "estirarse", 2), A("PIPO", "mirar_camara", 2),
         SFX("whoosh", 2), SFX("whoosh", 3), A("ZUMBI", "girar", 3), GIRO("ABU", 4, 4, hacia="PIPO"), WALK("TOTO", (2.7, -1.0), 5), SFX("pasos", 5),
         A("ABU", "brazos_arriba", 6), WALK("LULA", (-0.5, 0.5), 7), A("PIPO", "saltar_alto", 8), A("PIPO", "brazos_arriba", 8)],
    15: [*_C, CAM("general"), *PAPEL, CASCO(), G("glitter27", (0.9, 1.0), 0.42, 0, solido=False, plano=True, mostrar=True),
         G("glitter27", (2.8, 1.6), 0.42, 0, solido=False, plano=True),
         *_cast(("PIPO", (-1.0, -0.2)), ("TOTO", (-3.0, 0.0)), ("ZUMBI", (-4.6, 0.8)), ("LULA", (3.4, 0.0))),
         A("PIPO", "saltitos", 0), CARA("TOTO", "sorpresa", 1), A("TOTO", "girar", 1), A("ZUMBI", "girar", 2),
         A("LULA", "senalar", 3, hacia="glitter27"), SFX("brillito", 3), A("PIPO", "senalar", 4, hacia="glitter27"),
         WALK("TOTO", (-1.0, -1.2), 5), WALK("PIPO", (-2.8, 0.4), 5), A("TOTO", "agacharse", 6), A("ZUMBI", "mirar_camara", 6), A("TOTO", "mirar_camara", 7)],
    16: [*_C, CAM("der"), CASCO(), G("glitter27", (0.6, 0.4), 0.42, 0, solido=False, plano=True), G("glitter27", (2.4, 1.2), 0.42, 0, solido=False, plano=True, mostrar=True),
         G("glitter27", (4.0, 1.4), 0.42, 0, solido=False, plano=True), REG(RG3, brinca=[(6, 1)], mostrar=False),
         *_cast(("PIPO", (0.0, -0.6)), ("TOTO", (-1.8, 0.0)), ("ZUMBI", (1.6, 2.0)), ("LULA", (3.2, -0.6))),
         A("PIPO", "mirar_camara", 0), WALK("PIPO", (1.2, -0.6), 1), A("LULA", "senalar", 1, hacia="glitter27"), SFX("brillito", 1),
         WALK("ZUMBI", (3.0, 2.8), 2), WALK("TOTO", (3.9, 5.2), 3), A("TOTO", "girar", 4),
         A("PIPO", "senalar", 5, hacia="cama"), A("LULA", "senalar", 6, hacia="gift27"), A("LULA", "temblar", 6), SFX("caja", 6)],
    17: [*_C, GF, REG(RG3, brinca=[(1, 3)]), CASCO(),
         *_cast(("LULA", (0.9, 0.0)), ("TOTO", (2.4, -0.8)), ("PIPO", (-0.9, -0.2)), ("ZUMBI", (-1.4, 1.8))),
         A("LULA", "senalar", 0, hacia="gift27"), *GRR(1), CARA("TOTO", "sorpresa", 1), A("LULA", "temblar", 1),
         WALK("TOTO", (0.95, -0.9), 2), dict(sp="lluvia", em="•", mode="rain", n=50, frm=2, hasta=3), CARA("LULA", "triste", 2, 3), A("TOTO", "temblar", 3),
         A("TOTO", "mirar_camara", 3), GIRO("PIPO", 4, 4, hacia="LULA"), A("LULA", "estirarse", 5), SFX("whoosh", 5),
         WALK("ZUMBI", (0.1, 1.6), 6), A("TOTO", "saltitos", 7)],
    18: [*_C, CAM("izq"), CASCO(),
         *_cast(("ZUMBI", (0.4, 0.8)), ("TOTO", (-2.2, -0.4)), ("LULA", (-3.6, 0.3)), ("PIPO", (-5.4, 0.2))),
         A("ZUMBI", "temblar", 0), A("LULA", "temblar", 1), A("TOTO", "saltar_alto", 2), A("PIPO", "senalar", 3, hacia="TOTO"),
         A("TOTO", "mirar_camara", 4), CARA("TOTO", "triste", 4), WALK("LULA", (-3.2, 0.1), 5), A("LULA", "abrazar", 5, hacia="TOTO"),
         A("TOTO", "brazos_arriba", 6), A("TOTO", "saltitos", 7), A("TOTO", "girar", 8), A("TOTO", "caer", 8, delay=1.3), SFX("plop", 8, at="fin")],
    19: [*_C, GF, REG(RG3, brinca=[(6, 2)]), MONO,
         *_cast(("TOTO", (1.6, -0.2)), ("ZUMBI", (-0.2, 1.2)), ("PIPO", (-1.2, -0.4))),
         A("TOTO", "saltar_alto", 0), A("PIPO", "senalar", 1, hacia="TOTO"), A("TOTO", "mirar_camara", 2), A("ZUMBI", "girar", 3),
         A("TOTO", "mirar_camara", 4), A("TOTO", "balancearse", 4), WALK("TOTO", (2.9, 0.4), 5), GIRO("TOTO", 5, 6, ang=65), *GRR(6), CARA("TOTO", "sorpresa", 6),
         A("TOTO", "brazos_arriba", 7), A("TOTO", "mirar_camara", 7)],
    20: [*_C, GF, REG(RG3, brinca=[(1, 1), (3, 2), (8, 3)]), MONO,
         *_cast(("TOTO", (2.8, 0.2)), ("PIPO", (-0.6, -0.4)), ("LULA", (-2.6, 0.8)), ("ZUMBI", (1.6, 2.2))),
         GIRO("TOTO", 0, 3, ang=60), A("TOTO", "saltitos", 0), *GRR(1), A("TOTO", "saltar_alto", 2), *GRR(3), A("LULA", "brazos_arriba", 4),
         A("TOTO", "mirar_camara", 5), A("PIPO", "saltitos", 6), A("PIPO", "brazos_arriba", 7), *GRR(8), CARA("PIPO", "sorpresa", 8)],
    21: [*_C, GF, CAM("izq", 7), REG(RG3, brinca=[(0, 1)]), MONO,
         *_cast(("ZUMBI", (2.8, 1.6)), ("PIPO", (1.4, -0.2)), ("TOTO", (-0.5, 0.0)), ("LULA", (-2.2, 0.8))),
         A("ZUMBI", "girar", 0), A("TOTO", "temblar", 1), CARA("TOTO", "sorpresa", 1), CARA("LULA", "triste", 2), A("LULA", "temblar", 2),
         A("ZUMBI", "senalar", 3, hacia="LULA"), A("PIPO", "mirar_camara", 4), A("PIPO", "senalar", 5, hacia="gift27"),
         A("TOTO", "saltar_alto", 6), A("LULA", "mirar_camara", 7)],
    23: [*_C, GF, REG(RG3, brinca=[(7, 1)]), MONO,
         *_cast(("PIPO", (-0.6, -0.4)), ("TOTO", (-2.6, 0.0)), ("LULA", (-3.4, 2.2)), ("ZUMBI", (0.6, 2.2)), ("ABU", (-5.0, -0.5))),
         A("PIPO", "temblar", 0), A("PIPO", "mirar_camara", 0), GIRO("ABU", 1, 1, hacia="PIPO"), A("PIPO", "estirarse", 2), A("PIPO", "mirar_camara", 2), SFX("whoosh", 2),
         WALK("PIPO", (0.9, -0.3), 3), WALK("TOTO", (-0.8, -0.3), 4), WALK("PIPO", (1.9, 0.0), 4), WALK("LULA", (0.2, 1.4), 5), WALK("PIPO", (3.0, 0.3), 5),
         WALK("ZUMBI", (2.2, 2.4), 6), WALK("TOTO", (1.0, -0.2), 6), SFX("pasos", 3), SFX("pasos", 4), SFX("pasos", 5), A("PIPO", "alcanzar", 7), GIRO("PIPO", 7, 7, ang=60)],
    24: [*_C, GF, REG(RG3, brinca=[(1, 3)], hasta=1), REG(RG3, "gift27_ojos", brinca=[(2, 1), (6, 4)], frm=2), MONO,
         *_cast(("PIPO", (2.8, 0.0)), ("TOTO", (0.7, -0.2)), ("ZUMBI", (1.7, 2.3)), ("LULA", (-0.8, 1.0))),
         A("PIPO", "mirar_camara", 0), A("PIPO", "alcanzar", 1), SFX("whoosh", 1, at="fin"), SFX("suspenso", 2), A("PIPO", "saltar_alto", 1, delay=1.0),
         A("TOTO", "senalar", 2, hacia="gift27_ojos"), CARA("PIPO", "sorpresa", 2, 4), A("LULA", "senalar", 3, hacia="gift27_ojos"),
         A("ZUMBI", "girar", 4), A("PIPO", "estirarse", 5), GIRO("PIPO", 5, 6, ang=40), *GRR(6), A("PIPO", "temblar", 6), A("TOTO", "temblar", 6)],
    25: [*_C, GF, CAM("general", 2, fija=True, solo=True), CAM("izq", 3), CAM("general", 4, fija=True), CAM("general", 7, fija=True, solo=True), CAM("general", 8, fija=True), REG(RG3, "gift27_open"), MONO,
         *_cast((R, (3.1, -0.3)), ("PIPO", (0.5, -0.3)), ("TOTO", (-1.6, -0.2)), ("LULA", (-2.4, 0.8)), ("ZUMBI", (1.8, 2.3))),
         _vuela("lid27", 0, [dict(obj=(*RG3, 1.6)), (0.62, 0.16), (0.4, 0.1), (0.2, -0.2)], 1, 0.2, gira=200),
         dict(sp="confetti", em="•", mode="rain", confeti=True, n=70, frm=0), SFX("tada", 0), A(R, "saltar_alto", 0), A(R, "brazos_arriba", 0),
         CARA("PIPO", "sorpresa", 0, 1), A("PIPO", "senalar", 1, hacia=R), WALK(R, (2.3, -0.5), 1), A(R, "mirar_camara", 2), A(R, "brazos_arriba", 2), A("TOTO", "saltar_alto", 3),
         A("ZUMBI", "girar", 4), A("LULA", "saltitos", 5), GIRO("PIPO", 6, 6, hacia=R), A(R, "saltitos", 7), A("PIPO", "saltitos", 8),
         WALK("PIPO", (-1.4, 1.2), 9), WALK("TOTO", (0.9, -0.5), 9), A("TOTO", "abrazar", 9, hacia=R, delay=1.0), A(R, "abrazar", 9, hacia="TOTO", delay=0.8)],
    26: [*_C, GF, CAM("izq", 4), MONO,
         *_cast(("ABU", (-3.0, -0.2)), ("PIPO", (-1.0, -0.2)), ("TOTO", (2.9, 0.0)), (R, (1.0, -0.2)), ("LULA", (-4.6, 0.8))),
         ON("tag27", "ABU", 0, at=(0.40, 0.66), w=0.36), GIRO("ABU", 0, 0, hacia="PIPO"), GIRO("PIPO", 1, 1, hacia="ABU"), GIRO("ABU", 2, 2, hacia="PIPO"), SFX("brillito", 2),
         A("TOTO", "saltar_alto", 3), A(R, "agacharse", 4), A(R, "mirar_camara", 4), A("LULA", "mirar_camara", 5), A(R, "brazos_arriba", 6),
         A("PIPO", "abrazar", 7, hacia=R)],
    27: [*_C, GF, MONO,
         *_cast(("PIPO", (-0.9, -0.4)), (R, (0.7, -0.4)), ("TOTO", (2.8, -0.3)), ("LULA", (-4.2, 0.4)), ("ZUMBI", (4.6, 1.0)), ("ABU", (-2.6, -0.1))),
         A("PIPO", "abrazar", 0, hasta=1, hacia=R), A("PIPO", "mirar_camara", 0), A(R, "abrazar", 1, hacia="PIPO"), A("TOTO", "saltar_alto", 1),
         dict(sp="confetti", em="•", mode="rain", confeti=True, n=70, frm=1), SFX("tada", 1), SFX("barriga", 2), CARA("TOTO", "sorpresa", 2), A("TOTO", "mirar_camara", 4), A("ZUMBI", "girar", 3),
         SFX("barriga", 4, at="mitad"), *[A(w, "saltar_alto", 5) for w in ("PIPO", "TOTO", "LULA", "ZUMBI", "ABU", R)]],
}


def _inserta(i, escena, puesta):
    """Mete una escena en la posición i y corre la puesta en escena de las que siguen."""
    S27.insert(i, escena)
    for k in sorted((k for k in STAGE27 if k >= i), reverse=True):
        STAGE27[k + 1] = STAGE27.pop(k)
    STAGE27[i] = puesta


# la canción de cuna (entre «somos los monstruitos» y el disfraz)
_inserta(19, ("room", ["🌙"], "LULA:calm TOTO ZUMBI PIPO", [
    L("LULA", "¿Y si gruñe porque tiene sueño?"),
    L("PIPO", "¡Buena idea, Lula! ¡Cántale una canción!"),
    L("LULA", "Arrorró, regalito, arrorró, chiquitito…"),
    L("TOTO", "Rooon… psss… rooon… psss…"),
    L("ZUMBI", "¡Zzzí! ¡Funcionó! ¡Está roncando!"),
    L("PIPO", "¡No, Zumbi! ¡El que ronca es Toto!"),
    L(C, "¡GRRRR!"),
    L("TOTO", "¡Uy! ¿Qué pasó? ¿Ya es de día?")]),
    [*_C, GF, REG(RG3, brinca=[(6, 3)]), CASCO(),
     *_cast(("LULA", (2.6, 0.2)), ("TOTO", (0.6, -0.4)), ("PIPO", (-1.3, 0.0)), ("ZUMBI", (1.4, 2.2))),
     A("LULA", "mirar_camara", 0), A("PIPO", "senalar", 1, hacia="LULA"), A("LULA", "balancearse", 2), A("TOTO", "bostezar", 2),
     A("TOTO", "dormir", 3, hasta=6), A("ZUMBI", "girar", 4), A("PIPO", "senalar", 5, hacia="TOTO"), *GRR(6), CARA("PIPO", "sorpresa", 6),
     A("TOTO", "saltar_alto", 7), CARA("TOTO", "sorpresa", 7)])
# Zumbi espía desde arriba (antes del primer intento)
_inserta(4, ("room", ["🐝"], "ZUMBI PIPO TOTO LULA:calm", [
    L("ZUMBI", "¡Zzzí! ¡Yo vuelo y miro desde arriba!"),
    L("PIPO", "¡Ten cuidado, Zumbi!"),
    L("ZUMBI", "Veo, veo… ¡un moño amarillo!"),
    L("TOTO", "¿Y al monstruo? ¿Lo ves?"),
    L("ZUMBI", "¡No! La caja está bien cerradita."),
    L(C, "¡Grrrrr!"),
    L("ZUMBI", "¡Zzzay! ¡Me hizo volar más alto!"),
    L("LULA", "¡Baja, Zumbi! ¡Aquí estamos juntos!")]),
    [*_C, GF, *PAPEL, REG(brinca=[(5, 3)], solido=False), CASCO(),
     *_cast(("ZUMBI", (0.2, 0.4)), ("PIPO", (-1.3, -0.2)), ("TOTO", (-3.2, 0.0)), ("LULA", (-4.8, 1.0))),
     WALK("ZUMBI", (2.0, 0.9), 0, alto=1.0, libre=True), A("PIPO", "mirar_camara", 1), A("ZUMBI", "senalar", 2, hacia="gift27"),
     A("TOTO", "saltitos", 3), A("ZUMBI", "mirar_camara", 4), *GRR(5), CARA("TOTO", "sorpresa", 5),
     WALK("ZUMBI", (0.2, 0.6), 6, alto=1.5, correr=True, libre=True), A("ZUMBI", "girar", 6), WALK("ZUMBI", (-0.1, 0.2), 7, alto=0.0),
     A("LULA", "brazos_arriba", 7)])

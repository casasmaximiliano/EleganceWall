"""Día 11 (domingo 6/12): «Bombolín no tiene sueño» — historia larga y 100 % original, del subnicho «emociones y
rutinas»: la rutina de la noche (baño tibio, dientes brillantes, cuento con abrazo y luz bajita).

Retención (reglas del 5/12):
- gancho de acción en plano cercano (Bombolín salta en la cama y Toto se cae);
- Bombolín le habla al niño en los primeros 10 s («mirar_camara»), sin pausas: toda pregunta se contesta enseguida;
- misión con contador en pantalla: 3 estrellas de sueño; la promesa del título (que se duerma) se cumple al FINAL;
- un giro cada 60–90 s (escapada por la ventana, ronquido misterioso, el koala, la luna que se tapa, la bomba de
  Toto en la bañera, el peluche que desaparece);
- humor físico de Toto cada minuto; frases cortas; estribillo de la estrella cada vez que suman una;
- canción nueva «sueno» cerca de la mitad;
- todo lo que se dice se ve (acciones con dict(mode="accion", ...)).

S11: escenas (tema, emojis, reparto, frases). ("SONG", id) mete una canción entera en ese lugar.
STAGE11: puesta en escena por número de elemento de S11.
"""

MU = dict(mode="mundo")
NOCHE = dict(mode="theme", name="cuarto_noche")   # el cuarto de noche (lámparas encendidas, luna en la ventana)
BANO = dict(mode="theme", name="bath")


def L(sp, es):
    return (sp, es, es)


def A(who, que, frm, **kw):
    return dict(mode="accion", who=who, que=que, frm=frm, **kw)


def SFX(name, frm, at="inicio"):
    return dict(mode="sfx", name=name, frm=frm, at=at)


def STAR_UP(frm):
    """suma una estrella de sueño al contador al final de la frase frm"""
    return dict(mode="mision", accion="sumar", frm=frm, at="fin")


S11 = [
    # 0 · GANCHO: salta en la cama, Toto también… y se cae (acción desde el segundo 0, plano cercano)
    ("room", ["🛏", "🌙"], "PIPO TOTO", [
        L("PIPO", "¡Boing, boing, boing! ¡No tengo sueñooo!"),
        L("TOTO", "¡Yo tampoco! ¡Boing, boing… uy, uy, uyyy!"),
        L("TOTO", "¡Pum! … Estoy bien. ¡La alfombra es suavecita!")]),
    # 1 · Bombolín le habla al niño (sin pausa) y el bostezo traicionero
    ("room", ["🌙"], "PIPO TOTO", [
        L("PIPO", "¡Hola! ¡Soy Bombolín! ¿Tú tienes sueño?"),
        L("TOTO", "¡Nooo! ¡Nadie tiene sueño!"),
        L("PIPO", "¡Yo quiero jugar toda la noche! Aaaaah…"),
        L("TOTO", "¡Uy! ¡Eso fue un bostezo!"),
        L("PIPO", "¡No! ¡Eso no fue un bostezo! Fue… ¡un rugido de dinosaurio!")]),
    # 2 · llega Abu Tortu con la misión (contador en pantalla)
    ("room", ["⭐", "🌙"], "PIPO TOTO ABU LULA:calm", [
        L("ABU", "¿Quién está rugiendo a esta hora? Ya es de noche, chiquitos."),
        L("PIPO", "¡Abu! ¡Es que no tengo sueño!"),
        L("ABU", "Entonces tienes una misión: juntar tres estrellas de sueño."),
        L("ABU", "La primera, un baño tibio. La segunda, dientes brillantes."),
        L("ABU", "Y la tercera, un cuento con abrazo."),
        L("ABU", "Cada vez que terminen una, aparece una estrella en algún lugar. ¡Hay que encontrarla!"),
        L("ABU", "¡Miren arriba! Ahí vamos a guardar las estrellas que encuentren."),
        L("ABU", "Si las juntas antes de que se esconda la luna, ¡tendrás un sueño mágico!"),
        L("LULA", "¡Un sueño mágico! ¡Me pongo rosita de la emoción!"),
        L("PIPO", "Mmm… pero primero… ¡un ratito de juego!")]),
    # 3 · la idea traviesa: escaparse por la ventana a ver luciérnagas
    ("room", ["🪟", "✨"], "PIPO TOTO LULA:happy", [
        L("PIPO", "¡Miren por la ventana! ¡Luciérnagas!"),
        L("TOTO", "¡Lucecitas que vuelan! ¡Vamos a jugar con ellas!"),
        L("LULA", "Pero Abu dijo… ¡la misión de las estrellas!"),
        L("PIPO", "¡Un ratito nomás! ¡Vamos, Lula!")]),
    # 4 · el bosque de noche: luciérnagas, Toto choca con el árbol, un ronquido misterioso
    ("night", ["✨", "🌳"], "PIPO TOTO LULA:calm", [
        L("PIPO", "¡Wiii! ¡Atrapen las lucecitas!"),
        L("PIPO", "¡Cuenta las lucecitas conmigo! Una, dos, tres, cuatro… ¡cinco!"),
        L("TOTO", "¡Yo atrapo una! ¡Ahí va, ahí va…!"),
        L("TOTO", "¡Pum! ¡Uy, uy, uy! ¡Choqué con el árbol!"),
        L("PIPO", "¡Ja, ja! ¡Toto, el árbol no se mueve!"),
        L("G:Koala", "Zzzzz… Zzzzz…"),
        L("LULA", "¿Qué fue eso? ¡Estoy temblando!"),
        L("TOTO", "¡Algo ronca allá, junto al árbol!")]),
    # 5 · Koki el koala, campeón de dormir
    ("night", ["🐨", "🌳"], "PIPO TOTO LULA:calm G:Koala", [
        L("PIPO", "¡Miren! ¡Junto al árbol! ¡Es un koala!"),
        L("G:Koala", "Zzz… ¿eh? Hola… Soy Koki… Aaaaah…"),
        L("LULA", "¡Uf! ¡Era un koala dormilón! Ya no tengo miedo."),
        L("G:Koala", "Shhh… Estaba durmiendo mi siesta número cinco."),
        L("TOTO", "¿Número cinco? ¿Cuánto duermes tú?"),
        L("G:Koala", "Los koalas dormimos casi veinte horas por día."),
        L("PIPO", "¡Veinte horas! ¡Qué aburrido!")]),
    # 6 · Koki explica el superpoder de dormir (y se duerme a mitad de frase)
    ("night", ["🐨", "💪"], "PIPO TOTO LULA:happy G:Koala", [
        L("G:Koala", "¿Aburrido? ¡Dormir es un superpoder!"),
        L("G:Koala", "Mientras duermes, tu cuerpo crece y se llena de energía."),
        L("G:Koala", "Y tu cabecita guarda todo lo que aprendiste hoy… Zzzz…"),
        L("TOTO", "¡Se durmió hablando! ¡Ja, ja, ja!"),
        L("G:Koala", "¿Eh? ¡Estoy despierto! … Más o menos.")]),
    # 7 · llega Zumbi y el bostezo contagioso (el niño bosteza con ellos, sin esperar)
    ("night", ["🐝", "😮"], "PIPO TOTO LULA:happy ZUMBI G:Koala", [
        L("ZUMBI", "¡Zzzí! ¡Los busqué por todos lados! ¿Qué hacen afuera?"),
        L("G:Koala", "Les cuento un secreto: los bostezos se contagian. Miren… Aaaah…"),
        L("ZUMBI", "Aaaah… ¡Uy! ¡Bostecé!"),
        L("TOTO", "Aaaah… ¡Yo también!"),
        L("PIPO", "¡Todos juntos, y tú también desde tu casa! ¡Un bostezo gigante! Aaaaaah…"),
        L("LULA", "¡Ja, ja! ¡Bostezamos todos a la vez!")]),
    # 8 · cómo duermen otros animales: el flamenco en una pata (Toto lo imita y se cae) y el delfín
    ("night", ["🦩", "🐬"], "PIPO TOTO LULA:happy ZUMBI G:Koala G:Flamenco", [
        L("G:Koala", "¿Saben cómo duermen otros animales? ¡Miren la laguna!"),
        L("PIPO", "¡Un flamenco! ¡Duerme parado en una sola pata!"),
        L("ZUMBI", "¡Zzzí! ¿Y no se cae?"),
        L("G:Koala", "No. Los flamencos duermen así, tranquilos, en una patita."),
        L("TOTO", "¡Yo también puedo! Una pata… y… ¡uy, uy, uyyy!"),
        L("TOTO", "¡Pum! ¡Los monstruitos dormimos acostados!"),
        L("PIPO", "¡Párate en un pie como flamenco, tú también! ¡Uno, dos, tres… muy bien!"),
        L("G:Koala", "Y los delfines duermen con un ojito abierto, para cuidar a su familia."),
        L("LULA", "¡Qué increíble! Cada animal duerme a su manera.")]),
    # 9 · giro: la luna se empieza a tapar → hay que volver corriendo
    ("night", ["🌙", "☁"], "PIPO TOTO LULA:sad ZUMBI G:Koala", [
        L("ZUMBI", "¡Zzzí! ¡Miren el cielo! ¡Una nube está tapando la luna!"),
        L("PIPO", "¡Oh, no! ¡Si se esconde la luna, no hay sueño mágico!"),
        L("LULA", "¡Y todavía no juntamos ninguna estrella de sueño!"),
        L("G:Koala", "Corran a casa, amigos. Y… buenas noches… Zzzz…"),
        L("PIPO", "¡Gracias, Koki! ¡A casa, rápido!")]),
    # 9 · carrera de vuelta; Toto se resbala
    ("night", ["🏃", "🌙"], "PIPO TOTO LULA:calm ZUMBI", [
        L("TOTO", "¡Corran, corran, corran!"),
        L("TOTO", "¡Uy, uy, uy! ¡Me resbalé con una hoja!"),
        L("ZUMBI", "¡Arriba, Toto! ¡Ya casi llegamos!")]),
    # 10 · ESTRELLA 1: el baño tibio (Toto se tira de bomba)
    ("bath", ["🛁", "🫧"], "PIPO TOTO LULA:happy ZUMBI", [
        L("PIPO", "¡Primera estrella: el baño tibio! ¡A la bañera!"),
        L("TOTO", "¡Yo me tiro de bombaaa!"),
        L("ZUMBI", "¡Splash! ¡Me mojaste las alitas, Toto!"),
        L("PIPO", "¡Cuántas burbujas! ¡Revienta burbujas conmigo! ¡Pop, pop, pop!"),
        L("LULA", "¡Pop! ¡Pop! ¡Ja, ja!"),
        L("PIPO", "El agua tibia me hace sentir… calentito y tranquilo."),
        L("LULA", "¡Miren! ¡Algo brilla entre las burbujas!"),
        L("PIPO", "¿Tú la ves? ¡Ahí, junto al patito! ¡La primera estrella de sueño!")]),
    ("SONG", "estrella"),
    # 12 · ESTRELLA 2: dientes brillantes (Toto se cepilla el pelo)
    ("bath", ["🪥", "🦷"], "PIPO TOTO LULA:happy ZUMBI", [
        L("PIPO", "¡Segunda estrella: dientes brillantes!"),
        L("TOTO", "¡Yo ya empecé! Chiki, chiki, chiki…"),
        L("LULA", "¡Toto! ¡Te estás cepillando el pelo!"),
        L("TOTO", "¡Uy, uy, uy! ¡Con razón no sentía nada en los dientes!"),
        L("PIPO", "¡Cepíllate conmigo! Arriba y abajo… y circulitos… ¡y la lengua!"),
        L("ZUMBI", "¡Zzzí! ¡Ahora sonrían! ¡Qué dientes tan brillantes!"),
        L("TOTO", "¡Uy! ¡Algo brilla en el espejo!"),
        L("PIPO", "¿La ves tú también? ¡La segunda estrella de sueño!")]),
    ("SONG", "estrella"),
    # 14 · otro giro: la luna se tapa más; Lula habla con sus primas nubes
    ("room", ["🌙", "☁"], "PIPO TOTO LULA:sad ZUMBI", [
        L("ZUMBI", "¡Miren por la ventana! ¡La luna está casi tapada!"),
        L("PIPO", "¡Falta una estrella! ¡No llegamos!"),
        L("LULA", "¡Esperen! ¡Yo hablo con mis primas nubes!"),
        L("LULA", "¡Primas nubes! ¡Esperen un ratito, por favor!"),
        L("LULA", "¡Me hicieron caso! ¡La luna se asoma otra vez!"),
        L("PIPO", "¡Gracias, Lula! ¡Vamos a cantar mientras nos preparamos!")]),
    # 16 · calcetines calentitos (Toto se los pone en los cuernitos)
    ("room", ["🧦"], "PIPO TOTO LULA:happy ZUMBI", [
        L("PIPO", "¡Y ahora, calcetines calentitos para dormir!"),
        L("TOTO", "¡Yo también! Uno… y otro… ¡listo!"),
        L("ZUMBI", "¡Toto! ¡Te los pusiste en los cuernitos!"),
        L("TOTO", "¡Uy, uy, uy! ¡Con razón tenía los pies fríos!"),
        L("LULA", "¡Ja, ja, ja! ¡Toto, eres el más gracioso!")]),
    ("SONG", "sueno"),
    # 16 · ESTRELLA 3, primera parte: el peluche desapareció (juego de búsqueda, sin pausa)
    ("room", ["🧸", "❓"], "PIPO LULA:calm ZUMBI ABU", [
        L("ABU", "¡Llegó la hora del cuento con abrazo!"),
        L("PIPO", "¡Pero falta mi osito! ¡No está en la cama!"),
        L("LULA", "¿Dónde está el osito? ¿Lo ves tú?"),
        L("ZUMBI", "¡En el baúl no está! ¡Zzzí!"),
        L("PIPO", "¡Detrás de la lámpara tampoco!"),
        L("ABU", "¿Y dónde está Toto? ¿Alguien vio a Toto?")]),
    # 17 · ¡Toto se durmió abrazado al osito! (risa)
    ("room", ["🧸", "💤"], "PIPO TOTO LULA:happy ZUMBI ABU", [
        L("TOTO", "Zzzz… Zzzz…"),
        L("LULA", "¡Ahí! ¡Detrás del puf!"),
        L("PIPO", "¡Toto se durmió abrazado a mi osito! ¡Ja, ja!"),
        L("TOTO", "¿Eh? ¡No estaba dormido! Estaba… cuidando al osito."),
        L("TOTO", "Toma, Bombolín. Él quiere dormir contigo.")]),
    # 18 · el cuento de Abu (cortito y original) y la luz bajita
    ("room", ["📖", "⭐"], "PIPO TOTO LULA:calm ZUMBI ABU", [
        L("ABU", "Había una vez una estrellita que no quería dormir."),
        L("ABU", "Brillaba y saltaba de nube en nube toda la noche."),
        L("ABU", "Pero a la mañana estaba tan cansada que no podía brillar."),
        L("ABU", "Desde entonces, cada noche descansa… ¡y es la que más brilla!"),
        L("PIPO", "Como yo… Aaaaah… ¡Uy! Ese sí fue un bostezo."),
        L("ABU", "Apagamos la luz grande… y dejamos la lucecita bajita. ¡Clic!")]),
    # 19 · ESTRELLA 3: el abrazo de todos
    ("room", ["🤗", "⭐"], "PIPO TOTO LULA:happy ZUMBI ABU", [
        L("ABU", "Y ahora, el abrazo de las buenas noches."),
        L("TOTO", "¡Abrazo de oso! ¡Bueno… de monstruito!"),
        L("LULA", "¡Un abrazo me pone rosita!"),
        L("ZUMBI", "¡Zzzí! ¡Abrazo de abejita!"),
        L("LULA", "¡Miren arriba de la cama! ¡Algo brilla!"),
        L("PIPO", "¡La tercera estrella de sueño! ¡Las encontramos todas!")]),
    ("SONG", "estrella"),
    # 21 · ¡las tres estrellas! La luna sale entera y Bombolín, por fin, se duerme
    ("room", ["🌙", "⭐"], "PIPO TOTO LULA:calm ZUMBI ABU", [
        L("LULA", "¡Las tres estrellas! ¡Y la luna salió entera!"),
        L("PIPO", "Pero yo… no tengo… sueño… Aaaah…"),
        L("ABU", "Shhh… Bombolín ya se durmió."),
        L("TOTO", "¡Uy! ¡Ronca bajito como Koki! ¡Ji, ji!"),
        L("ABU", "Buenas noches, dinosaurito. Que tengas un sueño mágico.")]),
    # 22 · el sueño mágico: Bombolín sueña que vuela entre estrellas con Koki
    ("night", ["⭐", "🌙"], "PIPO G:Koala", [
        L("PIPO", "¡Wiii! ¡En mi sueño salto hasta las estrellas!"),
        L("G:Koala", "¡Bienvenido a los sueños mágicos, Bombolín!"),
        L("PIPO", "¡Dormir sí es un superpoder!")]),
    # 23 · cierre: la rutina, al niño, y lo que sigue
    ("room", ["⭐", "🌙"], "PIPO ABU LULA:happy", [
        L("ABU", "¿Y tú? ¿Juntas tus estrellas de sueño esta noche?"),
        L("LULA", "Baño tibio, dientes brillantes… ¡y cuento con abrazo!"),
        L("PIPO", "¡Buenas noches! ¡Y mañana, una aventura nueva!")]),
]


def _cast(*pares):
    return [dict(mode="pos", who=w, at=a) for w, a in pares]


STAGE11 = {
    # 0 · gancho: plano cercano de la cama
    0: [MU, NOCHE, dict(mode="cam", vista="detalle", frm=0),
        *_cast(("PIPO", "cama"), ("TOTO", "costado_cama")),
        A("PIPO", "saltar_alto", 0), A("TOTO", "saltar_alto", 1), A("TOTO", "caer", 1),
        dict(sp="bed", em="🛏", mode="ground", at="cama", alto=0.0, frm=0, mostrar=False)],
    1: [MU, NOCHE, dict(mode="cam", vista="general", frm=0),
        *_cast(("PIPO", "frente"), ("TOTO", "alfombra")),
        A("PIPO", "mirar_camara", 0), A("PIPO", "bostezar", 2), A("TOTO", "senalar", 3, hacia="PIPO")],
    2: [MU, NOCHE, dict(mode="cam", vista="general", frm=0),
        *_cast(("ABU", "puerta"), ("PIPO", "frente"), ("TOTO", "alfombra"), ("LULA", "izquierda")),
        dict(mode="walk", who="ABU", to="centro", frm=0),
        dict(mode="mision", accion="mostrar", total=3, frm=2),
        dict(sp="star", em="⭐", mode="orbit", who="ABU", n=3, frm=2, size=0.06),
        dict(sp="bathtub", em="🛁", mode="on", who="ABU", at=(0.5, 0.25), w=0.35, frm=3, hasta=3),
        dict(sp="book", em="📖", mode="on", who="ABU", at=(0.42, 0.5), w=0.3, frm=4),
        A("ABU", "senalar", 6, hacia="cielo"), A("LULA", "brazos_arriba", 8)],
    3: [MU, NOCHE, dict(mode="cam", vista="ventana", frm=0),
        *_cast(("PIPO", "ventana"), ("TOTO", "lampara"), ("LULA", "fondo")),
        A("PIPO", "senalar", 0, hacia="ventana"),
        dict(sp="star", em="✨", mode="rise", n=6, frm=0)],
    4: [MU, dict(mode="cam", vista="general", frm=0),
        *_cast(("PIPO", "centro"), ("TOTO", "camino"), ("LULA", "flores"), ("G:Koala", "junto_arbol")),
        A("G:Koala", "dormir", 0, hasta=7),
        dict(sp="star", em="✨", mode="rise", n=8, frm=0),
        dict(mode="walk", who="TOTO", to="junto_arbol", frm=2, correr=True),
        A("TOTO", "caer", 3), SFX("plop", 3),
        A("LULA", "temblar", 6), A("TOTO", "senalar", 7, hacia="arbol")],
    5: [MU, dict(mode="cam", vista="general", frm=0),
        *_cast(("G:Koala", "junto_arbol"), ("PIPO", "centro"), ("TOTO", "camino"), ("LULA", "flores")),
        A("G:Koala", "dormir", 0, hasta=1),
        A("PIPO", "senalar", 0, hacia="G:Koala"), A("G:Koala", "bostezar", 1)],
    6: [MU, dict(mode="cam", vista="der", frm=0),
        *_cast(("G:Koala", "junto_arbol"), ("PIPO", "centro"), ("TOTO", "frente"), ("LULA", "flores")),
        A("G:Koala", "brazos_arriba", 0), A("G:Koala", "dormir", 2, hasta=3),
        A("TOTO", "senalar", 3, hacia="G:Koala")],
    7: [MU, dict(mode="cam", vista="general", frm=0),
        *_cast(("G:Koala", "junto_arbol"), ("PIPO", "frente"), ("TOTO", "centro"), ("LULA", "flores"), ("ZUMBI", "lejos")),
        dict(mode="walk", who="ZUMBI", to="camino", frm=0),
        A("G:Koala", "bostezar", 1), A("ZUMBI", "bostezar", 2), A("TOTO", "bostezar", 3),
        A("PIPO", "mirar_camara", 4), A("PIPO", "bostezar", 4), A("LULA", "bostezar", 5)],
    9: [MU, dict(mode="cam", vista="izq", frm=0),
        *_cast(("G:Koala", "junto_arbol"), ("PIPO", "centro"), ("TOTO", "derecha"), ("LULA", "frente"), ("ZUMBI", "flores")),
        dict(sp="moon", em="🌙", mode="sky", x=0.78, y=0.16, size=0.12),
        dict(sp="cloud", em="☁", mode="sky", x=0.74, y=0.17, size=0.12, frm=0),
        A("ZUMBI", "senalar", 0, hacia="cielo"), A("G:Koala", "dormir", 3)],
    10: [MU, dict(mode="cam", vista="general", frm=0),
        *_cast(("PIPO", "lejos"), ("TOTO", "camino"), ("LULA", "arbusto_der"), ("ZUMBI", "hongos")),
        dict(mode="walk", who="PIPO", to="frente", frm=0, correr=True),
        dict(mode="walk", who="TOTO", to="centro", frm=0, correr=True),
        dict(mode="walk", who="LULA", to="derecha", frm=0, correr=True),
        dict(mode="walk", who="ZUMBI", to="izquierda", frm=0, correr=True),
        A("TOTO", "caer", 1), SFX("plop", 1),
        dict(sp="leaf", em="🍃", mode="ground", at="centro", alto=0.15, frm=1)],
    11: [MU, BANO, dict(mode="cam", vista="general", frm=0),
         *_cast(("PIPO", "dentro_banera"), ("TOTO", "taburete"), ("LULA", "izquierda"), ("ZUMBI", "frente")),
         dict(mode="walk", who="TOTO", to="banera", frm=1, correr=True), A("TOTO", "saltar_alto", 1),
         dict(sp="splash", em="💦", mode="on", who="ZUMBI", at=(0.5, 0.3), w=0.5, frm=2, hasta=2),
         dict(sp="bubble", em="🫧", mode="rise", n=10, frm=3),
         dict(sp="duck", em="🦆", mode="ground", at="bañera_centro", alto=0.25, frm=0),
         A("PIPO", "mirar_camara", 3),
         dict(sp="star", em="⭐", mode="ground", at="bañera_centro", alto=0.55, frm=6, hasta=7, mostrar=True),
         A("LULA", "senalar", 6, hacia="star"), A("PIPO", "senalar", 7, hacia="star"), STAR_UP(7)],
    13: [MU, BANO, dict(mode="cam", vista="izq", frm=0),
         *_cast(("PIPO", "lavabo"), ("TOTO", "espejo"), ("LULA", "izquierda"), ("ZUMBI", "frente")),
         dict(sp="toothbrush", em="🪥", mode="on", who="TOTO", at=(0.5, 0.12), w=0.32, frm=1, hasta=3),
         A("LULA", "senalar", 2, hacia="TOTO"),
         dict(sp="toothbrush", em="🪥", mode="on", who="PIPO", at=(0.55, 0.42), w=0.3, frm=4),
         A("PIPO", "mirar_camara", 4),
         dict(sp="tooth", em="🦷", mode="orbit", who="PIPO", n=3, frm=5, hasta=5, size=0.06),
         dict(sp="star", em="⭐", mode="ground", at="espejo", alto=0.55, frm=6, hasta=7, mostrar=True),
         A("TOTO", "senalar", 6, hacia="star"), A("PIPO", "senalar", 7, hacia="star"), STAR_UP(7)],
    15: [MU, NOCHE, dict(mode="cam", vista="ventana", frm=0),
         *_cast(("LULA", "ventana"), ("PIPO", "lampara"), ("TOTO", "fondo"), ("ZUMBI", "cabecera")),
         A("ZUMBI", "senalar", 0, hacia="ventana"),
         dict(sp="moon", em="🌙", mode="sky", x=0.45, y=0.2, size=0.14),
         dict(sp="cloud", em="☁", mode="sky", x=0.47, y=0.21, size=0.16, frm=0, hasta=3),
         A("LULA", "brazos_arriba", 3), A("LULA", "brazos_arriba", 4)],
    18: [MU, NOCHE, dict(mode="cam", vista="general", frm=0),
         *_cast(("ABU", "costado_cama"), ("PIPO", "cama"), ("LULA", "frente"), ("ZUMBI", "baul")),
         dict(sp="book", em="📖", mode="on", who="ABU", at=(0.42, 0.5), w=0.3, frm=0),
         A("PIPO", "mirar_camara", 2),
         dict(mode="walk", who="ZUMBI", to="baul", frm=3), dict(mode="walk", who="PIPO", to="lampara", frm=4)],
    19: [MU, NOCHE, dict(mode="cam", vista="izq", frm=0),
         *_cast(("TOTO", "puf"), ("PIPO", "izquierda"), ("LULA", "frente"), ("ZUMBI", "mesita"), ("ABU", "alfombra")),
         A("TOTO", "dormir", 0, hasta=2), A("TOTO", "abrazar", 0, hasta=3, hacia="teddy"),
         dict(sp="teddy", em="🧸", mode="on", who="TOTO", at=(0.45, 0.55), w=0.38, frm=0, hasta=3),
         A("LULA", "senalar", 1, hacia="TOTO"),
         dict(mode="walk", who="TOTO", to="centro", frm=4),
         dict(sp="teddy", em="🧸", mode="on", who="PIPO", at=(0.45, 0.55), w=0.38, frm=4)],
    20: [MU, NOCHE, dict(mode="cam", vista="der", frm=0),
         *_cast(("PIPO", "cama"), ("ABU", "costado_cama"), ("TOTO", "derecha"), ("LULA", "centro"), ("ZUMBI", "alfombra")),
         dict(sp="book", em="📖", mode="on", who="ABU", at=(0.42, 0.5), w=0.3, frm=0),
         dict(sp="teddy", em="🧸", mode="on", who="PIPO", at=(0.45, 0.55), w=0.34, frm=0),
         dict(sp="star", em="⭐", mode="sky", x=0.25, y=0.2, size=0.08, frm=0, hasta=3),
         A("PIPO", "bostezar", 4), SFX("clic", 5, at="fin"), dict(mode="luz", nivel="bajita", frm=5, at="fin")],
    21: [MU, NOCHE, dict(mode="cam", vista="general", frm=0),
         *_cast(("PIPO", "centro"), ("ABU", "alfombra"), ("TOTO", "izquierda"), ("LULA", "derecha"), ("ZUMBI", "frente")),
         A("TOTO", "abrazar", 1, hacia="PIPO"), A("LULA", "abrazar", 2, hacia="PIPO"),
         A("ZUMBI", "abrazar", 3, hacia="PIPO"), A("ABU", "abrazar", 3, hacia="PIPO"),
         dict(sp="heart", em="❤", mode="orbit", who="PIPO", n=4, frm=1, hasta=3, size=0.06),
         dict(sp="star", em="⭐", mode="ground", at="cabecera", alto=0.55, frm=4, hasta=5, mostrar=True),
         A("LULA", "senalar", 4, hacia="star"), A("PIPO", "brazos_arriba", 5), STAR_UP(5)],
    23: [MU, NOCHE, dict(mode="cam", vista="detalle", frm=0),
         *_cast(("PIPO", "cama"), ("ABU", "costado_cama"), ("TOTO", "cabecera"), ("LULA", "lampara")),
         dict(sp="teddy", em="🧸", mode="on", who="PIPO", at=(0.45, 0.55), w=0.34, frm=0),
         A("PIPO", "bostezar", 1), A("PIPO", "dormir", 2, hasta=4), SFX("ronquido", 3)],
    24: [MU, dict(mode="cam", vista="general", frm=0),
         *_cast(("PIPO", "centro"), ("G:Koala", "frente")),
         A("PIPO", "girar", 0), A("PIPO", "brazos_arriba", 2),
         dict(sp="star", em="⭐", mode="orbit", who="PIPO", n=6, frm=0, size=0.07),
         dict(sp="moon", em="🌙", mode="sky", x=0.8, y=0.15, size=0.14)],
    25: [MU, NOCHE, dict(mode="cam", vista="general", frm=0),
         *_cast(("ABU", "centro"), ("LULA", "izquierda"), ("PIPO", "frente")),
         A("ABU", "mirar_camara", 0), A("PIPO", "mirar_camara", 2), A("PIPO", "brazos_arriba", 2),
         dict(sp="star", em="⭐", mode="orbit", who="LULA", n=3, frm=1, size=0.06)],

    8: [MU, dict(mode="cam", vista="der", frm=0),
        *_cast(("G:Flamenco", "laguna"), ("G:Koala", "junto_arbol"), ("PIPO", "orilla"), ("TOTO", "centro"),
               ("LULA", "flores"), ("ZUMBI", "frente")),
        A("PIPO", "senalar", 1, hacia="G:Flamenco"), A("G:Flamenco", "dormir", 1, hasta=8),
        A("TOTO", "caer", 5), SFX("plop", 5), A("PIPO", "mirar_camara", 6),
        dict(sp="dolphin", em="🐬", mode="ground", at="laguna", alto=0.5, frm=7, mostrar=True)],
    16: [MU, NOCHE, dict(mode="cam", vista="general", frm=0),
         *_cast(("PIPO", "frente"), ("TOTO", "alfombra"), ("LULA", "izquierda"), ("ZUMBI", "derecha")),
         dict(sp="sock", em="🧦", mode="on", who="PIPO", at=(0.42, 0.95), w=0.25, frm=0),
         dict(sp="sock", em="🧦", mode="on", who="TOTO", at=(0.25, 0.02), w=0.22, frm=1),
         dict(sp="sock", em="🧦", mode="on", who="TOTO", at=(0.75, 0.02), w=0.22, frm=1),
         A("ZUMBI", "senalar", 2, hacia="TOTO")],
}


# ---- correcciones después de la hoja de control (5/12, 14:30) ----
# luciérnagas: sin estrellas (para no confundir con las estrellas de sueño); el bosque ya tiene luciérnagas propias
STAGE11[3] = [MU, NOCHE, dict(mode="cam", vista="ventana", frm=0),
              *_cast(("PIPO", "ventana"), ("TOTO", "lampara"), ("LULA", "fondo")),
              A("PIPO", "senalar", 0, hacia="ventana")]
STAGE11[4] = [it for it in STAGE11[4] if it.get("sp") != "star"]
# gancho: Bombolín arriba de la cama (sin la camita de juguete)
STAGE11[0] = [MU, NOCHE, dict(mode="cam", vista="detalle", frm=0),
              *_cast(("PIPO", "en_cama"), ("TOTO", "costado_cama")),
              A("PIPO", "saltar_alto", 0), A("TOTO", "saltar_alto", 1), A("TOTO", "caer", 1)]
# la misión: Abu adelante y bien visible
STAGE11[2] = [MU, NOCHE, dict(mode="cam", vista="general", frm=0),
              *_cast(("ABU", "puerta"), ("PIPO", "izquierda"), ("TOTO", "derecha"), ("LULA", "fondo")),
              dict(mode="walk", who="ABU", to="frente", frm=0),
              dict(mode="mision", accion="mostrar", total=3, frm=2),
              A("ABU", "senalar", 6, hacia="cielo"), A("LULA", "brazos_arriba", 8)]
# el koala, cerca de la cámara cuando se lo descubre
STAGE11[5] = [MU, dict(mode="cam", vista="general", frm=0),
              *_cast(("G:Koala", "junto_arbol"), ("PIPO", "izquierda"), ("TOTO", "derecha"), ("LULA", "flores")),
              A("G:Koala", "dormir", 0, hasta=1), A("PIPO", "senalar", 0, hacia="G:Koala"), A("G:Koala", "bostezar", 1),
              dict(mode="walk", who="G:Koala", to="frente", frm=2)]
STAGE11[6] = [MU, dict(mode="cam", vista="general", frm=0),
              *_cast(("G:Koala", "frente"), ("PIPO", "izquierda"), ("TOTO", "derecha"), ("LULA", "flores")),
              A("G:Koala", "brazos_arriba", 0), A("G:Koala", "dormir", 2, hasta=3),
              A("TOTO", "senalar", 3, hacia="G:Koala")]
STAGE11[7] = [MU, dict(mode="cam", vista="general", frm=0),
              *_cast(("G:Koala", "frente"), ("PIPO", "izquierda"), ("TOTO", "derecha"), ("LULA", "flores"),
                     ("ZUMBI", "lejos")),
              dict(mode="walk", who="ZUMBI", to="camino", frm=0),
              A("G:Koala", "bostezar", 1), A("ZUMBI", "bostezar", 2), A("TOTO", "bostezar", 3),
              A("PIPO", "mirar_camara", 4), A("PIPO", "bostezar", 4), A("LULA", "bostezar", 5)]
# el flamenco cerca, en la orilla
STAGE11[8] = [MU, dict(mode="cam", vista="der", frm=0),
              *_cast(("G:Flamenco", "orilla"), ("G:Koala", "hongos"), ("PIPO", "centro"), ("TOTO", "derecha"),
                     ("LULA", "flores"), ("ZUMBI", "frente")),
              A("PIPO", "senalar", 1, hacia="G:Flamenco"), A("G:Flamenco", "dormir", 1, hasta=8),
              A("TOTO", "caer", 5), SFX("plop", 5), A("PIPO", "mirar_camara", 6),
              dict(sp="dolphin", em="🐬", mode="ground", at="laguna", alto=0.7, frm=7, mostrar=True)]
# estrella del baño más grande
for it in STAGE11[11]:
    if it.get("sp") == "star":
        it["alto"] = 1.0
for it in STAGE11[13]:
    if it.get("sp") == "star":
        it["alto"] = 0.9
# calcetines en los cuernitos (más abajo)
for it in STAGE11[16]:
    if it.get("sp") == "sock" and it.get("who") == "TOTO":
        it["at"] = (it["at"][0], 0.1)
# (6/12) cada calcetín SOBRE su cuernito: los cuernitos están a -0,19 y +0,18 del centro de Toto, arriba de todo
_cs = [it for it in STAGE11[16] if it.get("sp") == "sock" and it.get("who") == "TOTO"]
for it, (x, r) in zip(_cs, ((-0.19, 12), (0.18, -12))):
    it.update(at=(x, 0.05), rot=r, w=0.2, mano=False, detras=False)
# Toto dormido con el osito: que nadie lo tape
STAGE11[19] = [MU, NOCHE, dict(mode="cam", vista="izq", frm=0),
               *_cast(("TOTO", "puf"), ("PIPO", "izquierda"), ("LULA", "baul"), ("ZUMBI", "juguetes"),
                      ("ABU", "alfombra")),
               A("TOTO", "dormir", 0, hasta=2), A("TOTO", "abrazar", 0, hasta=3, hacia="teddy"),
               dict(sp="teddy", em="🧸", mode="on", who="TOTO", at=(0.45, 0.55), w=0.38, frm=0, hasta=3),
               A("LULA", "senalar", 1, hacia="TOTO"),
               dict(mode="walk", who="TOTO", to="centro", frm=4),
               dict(sp="teddy", em="🧸", mode="on", who="PIPO", at=(0.45, 0.55), w=0.38, frm=4)]
# el cuento: plano de la cama, Bombolín acostado y Abu al lado
STAGE11[20] = [MU, NOCHE, dict(mode="cam", vista="detalle", frm=0),
               *_cast(("PIPO", "en_cama"), ("ABU", "costado_cama"), ("TOTO", "lampara"), ("LULA", "fondo"),
                      ("ZUMBI", "alfombra")),
               dict(sp="book", em="📖", mode="on", who="ABU", at=(0.42, 0.5), w=0.3, frm=0),
               dict(sp="teddy", em="🧸", mode="on", who="PIPO", at=(0.45, 0.55), w=0.34, frm=0),
               A("PIPO", "bostezar", 4), SFX("clic", 5, at="fin"), dict(mode="luz", nivel="bajita", frm=5, at="fin")]
# se duerme en la cama
STAGE11[23] = [MU, NOCHE, dict(mode="cam", vista="detalle", frm=0),
               *_cast(("PIPO", "en_cama"), ("ABU", "costado_cama"), ("TOTO", "lampara"), ("LULA", "cabecera")),
               dict(sp="teddy", em="🧸", mode="on", who="PIPO", at=(0.45, 0.55), w=0.34, frm=0),
               A("PIPO", "bostezar", 1), A("PIPO", "dormir", 2, hasta=4), SFX("ronquido", 3)]
# el sueño: salta entre estrellas, Koki al costado
STAGE11[24] = [MU, dict(mode="cam", vista="general", frm=0),
               *_cast(("PIPO", "centro"), ("G:Koala", "izquierda")),
               A("PIPO", "saltar_alto", 0), A("PIPO", "girar", 1), A("PIPO", "brazos_arriba", 2),
               dict(sp="star", em="⭐", mode="orbit", who="PIPO", n=6, frm=0, size=0.07),
               dict(sp="moon", em="🌙", mode="sky", x=0.8, y=0.15, size=0.14)]
# baño: Lula cerca de la bañera, y la estrella sobre la bañera para que entre con Bombolín
for it in STAGE11[11]:
    if it.get("mode") == "pos" and it["who"] == "LULA":
        it["at"] = "toallero"
    if it.get("sp") == "star":
        it["at"] = "banera"

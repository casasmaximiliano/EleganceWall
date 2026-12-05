"""Día 10 (5/12): «Ramito, el reno perdido» — historia larga y 100 % original (sin bloques de la biblioteca ni la
historia de ayer), del subnicho «emociones y rutinas»: qué hacer si te pierdes (quedarse quieto, respirar como un
globito y pedir ayuda a alguien de confianza). Incluye la canción nueva «reno» (canciones/reno), entera.

S10: escenas (tema, emojis, reparto, frases). Un elemento ("SONG", "reno") mete la canción entera en ese lugar.
STAGE10: puesta en escena en el mundo 3D (nieve y bosque de noche) de cada escena, por su número en S10.
"""

MU, SN = dict(mode="mundo"), dict(mode="theme", name="snow")


def L(sp, es):
    return (sp, es, es)


S10 = [
    # 0 · GANCHO: el reno patina sin control sobre el lago congelado (acción desde el segundo 0, plano cercano)
    ("xmas", ["🦌", "❄"], "PIPO LULA:calm G:Reno", [
        L("G:Reno", "¡Aaay! ¡Me resbalo! ¡Me resbalooo!"),
        L("PIPO", "¡Cuidado, renito! ¡Ya vamos!")]),
    # 1 · lo rescatan en la orilla
    ("xmas", ["🦌"], "PIPO LULA:calm G:Reno", [
        L("LULA", "¡Agárrate fuerte! ¡Ya casi llegas a la orilla!"),
        L("G:Reno", "¡Uf! ¡Gracias! Casi me caigo en el hielo."),
        L("PIPO", "¡Hola! Yo soy Bombolín. Y ella es Lula, mi amiga nubecita."),
        L("G:Reno", "Yo soy Ramito… snif… y estoy perdido.")]),
    # 2 · el problema: se perdió de su mamá
    ("xmas", ["🦌", "❄"], "PIPO LULA:sad G:Reno", [
        L("LULA", "¿Perdido? ¡Ay, no! Me estoy poniendo azul de tristeza."),
        L("G:Reno", "Estaba con mi mamá y mi manada. Me quedé buscando plantitas…"),
        L("G:Reno", "…y cuando levanté la cabeza, ¡ya no estaban!"),
        L("G:Reno", "Empezó a nevar mucho y la nieve tapó sus huellas."),
        L("PIPO", "¿Y adónde iban?"),
        L("G:Reno", "Al bosque grande. Esta noche es Nochebuena y la pasamos todos juntos.")]),
    # 3 · el miedo y el truco del globito (el niño respira con ellos)
    ("xmas", ["🦌"], "PIPO LULA:calm G:Reno", [
        L("G:Reno", "Tengo mucho miedo… mi corazón hace pum, pum, pum."),
        L("PIPO", "Cuando yo tengo miedo, Abu Tortu me enseñó un truco: ¡respirar como un globito!"),
        L("PIPO", "¿Lo hacemos juntos? ¡Tú también, desde tu casa!"),
        L("LULA", "Tomamos aire por la nariz… y se infla la pancita, como un globo."),
        L("PIPO", "Y ahora soltamos el aire despacito… fffffff."),
        L("G:Reno", "Otra vez… aire… y fffffff."),
        L("G:Reno", "¡Oh! Mi corazón ya va más despacito."),
        L("PIPO", "¡Muy bien, Ramito! ¡Y tú también lo hiciste muy bien!")]),
    # 4 · la regla: quedarse quieto y pedir ayuda
    ("xmas", ["🦌"], "PIPO LULA:happy G:Reno", [
        L("LULA", "Cuando alguien se pierde, lo mejor es quedarse quieto y pedir ayuda a alguien de confianza."),
        L("G:Reno", "¿Y ustedes me ayudan?"),
        L("PIPO", "¡Claro que sí! ¡Y vamos a buscar a nuestros amigos! ¡Entre todos es más fácil!")]),
    # 5 · Toto llega en trineo, sin frenos, y choca con el muñeco de nieve
    ("xmas", ["🛷", "⛄"], "PIPO LULA:happy TOTO G:Reno", [
        L("TOTO", "¡Uy, uy, uy! ¡Abran paso, que voy en trineo!"),
        L("TOTO", "¡No puedo frenaaar!"),
        L("PIPO", "¡Toto! ¡Cuidado con el muñeco de nieve!"),
        L("TOTO", "¡Pum! … Estoy bien. ¡Ahora soy un Toto de nieve!"),
        L("G:Reno", "¡Ja, ja, ja! ¡Qué gracioso eres!"),
        L("LULA", "¡Ramito se rió! ¡Ya me estoy poniendo rosita!")]),
    # 6 · Zumbi se suma y quiere ver desde arriba
    ("xmas", ["🦌"], "PIPO LULA:happy TOTO ZUMBI G:Reno", [
        L("ZUMBI", "¡Zzzí! ¿Qué pasa? ¿Quién es este amigo con ramitas en la cabeza?"),
        L("G:Reno", "No son ramitas… ¡son mis astas! Soy Ramito, un reno."),
        L("PIPO", "Ramito se perdió. Tiene que llegar al bosque grande antes de que sea de noche."),
        L("TOTO", "¡Uy! ¿Y dónde queda el bosque grande?"),
        L("ZUMBI", "¡Yo vuelo bien alto y miro! ¡Zzzí!")]),
    # 7 · el viento se lleva a Zumbi; Lula sopla para el otro lado
    ("xmas", ["💨", "❄"], "PIPO LULA:calm TOTO ZUMBI G:Reno", [
        L("ZUMBI", "¡Subo, subo, subooo! ¡Uy! ¡Cuánto viento!"),
        L("ZUMBI", "¡Me lleva el vientooo! ¡Socorro!"),
        L("PIPO", "¡Zumbi! ¡Aguanta!"),
        L("LULA", "¡Yo te ayudo! Soy una nube… ¡y las nubes sabemos mucho de viento!"),
        L("LULA", "¡Fuuuuuu! Soplo para el otro lado…"),
        L("ZUMBI", "¡Uf! ¡Gracias, Lula! ¡Ya bajé!"),
        L("ZUMBI", "¡Y vi algo! Detrás del lago y de la loma, ¡muchos árboles juntitos!"),
        L("G:Reno", "¡El bosque grande! ¡Vamos!")]),
    # 8 · el pingüino enseña a cruzar el lago congelado (el niño camina como pingüino)
    ("xmas", ["🐧", "❄"], "PIPO LULA:happy TOTO ZUMBI G:Reno G:Pingüino", [
        L("G:Pingüino", "¡Hola, Bombolín! ¡Hola, amigos!"),
        L("PIPO", "¡Pingüino! ¡Qué alegría! Él es Ramito. Vamos al bosque grande."),
        L("G:Pingüino", "Para llegar rápido hay que cruzar el lago congelado. ¡Pero el hielo resbala mucho!"),
        L("G:Reno", "¡Ay, no! Ahí me resbalé hoy…"),
        L("G:Pingüino", "¡Les enseño a caminar como pingüino! Pasitos cortitos y los bracitos abiertos."),
        L("G:Pingüino", "¿Lo hacemos todos? ¡Tú también, en tu casa! Tip, tap, tip, tap."),
        L("TOTO", "Tip, tap, tip, tap… ¡Uy! ¡No me caí!"),
        L("G:Reno", "¡Tip, tap, tip, tap! ¡Crucé el hielo sin resbalarme!"),
        L("G:Pingüino", "¡Muy bien! ¡Suerte, Ramito!")]),
    # 9 · en la loma: el reno tiene hambre
    ("xmas", ["🦌", "🌿"], "PIPO LULA:calm TOTO ZUMBI G:Reno", [
        L("G:Reno", "Amigos… ¿podemos parar un ratito? Tengo hambre."),
        L("TOTO", "¡Yo también! Mi pancita hace grrr."),
        L("G:Reno", "Los renos comemos unas plantitas que se esconden debajo de la nieve."),
        L("LULA", "Pero todo está blanco… ¿cómo las vas a encontrar?")]),
    # 10 · llega Abu Tortu, despacito, con el dato de los ojos de los renos
    ("xmas", ["🦌", "🌿"], "PIPO LULA:calm TOTO ZUMBI ABU G:Reno", [
        L("ABU", "¡Ya llegué! Despacito… pero llegué."),
        L("PIPO", "¡Abu Tortu! ¿Cómo encuentra Ramito las plantitas en la nieve?"),
        L("ABU", "Los renos tienen ojos muy especiales. Pueden ver una luz que nosotros no vemos: la luz ultravioleta."),
        L("ABU", "Con esa luz, la nieve brilla y las plantitas se ven oscuritas… ¡como manchitas!"),
        L("ZUMBI", "¡Zzzí! ¡Ojos mágicos!")]),
    # 11 · juego: buscar la manchita oscura (el niño busca)
    ("xmas", ["🌿", "👣"], "PIPO LULA:happy TOTO ZUMBI ABU G:Reno", [
        L("G:Reno", "¿Me ayudan a buscar? ¿Dónde hay una manchita oscura?"),
        L("PIPO", "¿Tú la ves? ¡Búscala en la nieve!"),
        L("TOTO", "¿Ahí? … No, esa es mi huella. ¡Uy, uy, uy!"),
        L("G:Reno", "¡Ahí! ¡Abajo de la loma! ¡Plantitas!"),
        L("G:Reno", "¡Ñam, ñam! ¡Qué ricas!"),
        L("ZUMBI", "¡Bien, Ramito! ¡Encontraste tu comida!")]),
    # 12 · Toto se resbala por la loma (risa)
    ("xmas", ["❄"], "PIPO LULA:happy TOTO ZUMBI ABU G:Reno", [
        L("TOTO", "¡Yo también quiero buscar! ¡Uy… uy… uyyy!"),
        L("TOTO", "¡Me resbalooo por la loma!"),
        L("PIPO", "¡Ja, ja! ¡Toto se resbaló otra vez!"),
        L("TOTO", "¡Wiii! ¡Esto es más divertido que el tobogán!")]),
    # 13 · se hace de noche: el miedo vuelve y lo acompañan
    ("xmas", ["🌙", "🦌"], "PIPO LULA:sad TOTO ZUMBI ABU G:Reno", [
        L("G:Reno", "Ya se está haciendo de noche… ¿Y si mi mamá ya no me busca?"),
        L("LULA", "Ramito, tu mamá te quiere muchísimo. ¡Seguro que te está buscando!"),
        L("ABU", "Las mamás nunca dejan de buscar a sus hijitos."),
        L("PIPO", "¡Y tú no estás solito! ¡Estamos todos contigo!"),
        L("PIPO", "¿Saben qué? ¡Cantemos la canción del globito para darnos valor!")]),
    ("SONG", "reno"),
    # 15 · entran al bosque de noche: el farolito y la mano del amigo
    ("night", ["🌙"], "PIPO LULA:calm TOTO ZUMBI ABU G:Reno", [
        L("TOTO", "¡Uy! Qué oscurito está el bosque…"),
        L("ZUMBI", "¡Miren! ¡Un farolito! ¡Zzzí, qué lindo brilla!"),
        L("PIPO", "Caminemos todos juntitos."),
        L("G:Reno", "Con amigos, el bosque no da tanto miedo.")]),
    # 16 · juego: contar las estrellas (el niño cuenta)
    ("night", ["⭐", "🌙"], "PIPO LULA:happy TOTO ZUMBI ABU G:Reno", [
        L("LULA", "¿Contamos las estrellas? Así se nos pasa el miedo. ¡Cuenta con nosotros!"),
        L("ALL", "¡Una, dos, tres, cuatro, cinco!"),
        L("G:Reno", "¡Cinco estrellas! Y una brilla más que todas."),
        L("ABU", "Esa es la estrella del bosque. Siempre está arriba de los árboles más grandes.")]),
    # 17 · algo se mueve en el arbusto… ¡es Don Búho!
    ("night", ["🦉"], "PIPO LULA:shy TOTO ZUMBI ABU G:Reno G:Búho", [
        L("TOTO", "¿Escucharon eso? ¡Algo se mueve en el arbusto!"),
        L("LULA", "Ay… me escondo un poquito."),
        L("G:Búho", "¡Uhu, uhu! No tengan miedo, pequeños. Soy Don Búho, el guardián del bosque."),
        L("PIPO", "¡Hola, Don Búho! Ayudamos a Ramito a encontrar a su mamá."),
        L("G:Búho", "¡Uhu! Vi pasar a una mamá reno por el camino. Iba llamando: ¡Ramito, Ramito!"),
        L("G:Reno", "¡Es mi mamá! ¡Me está buscando!"),
        L("G:Búho", "Sigan el camino hasta la laguna. ¡Y llámenla bien fuerte!")]),
    # 18 · todos la llaman (el niño grita con ellos)
    ("night", ["🦌"], "PIPO LULA:happy TOTO ZUMBI ABU G:Reno", [
        L("PIPO", "¡Vamos a llamarla todos juntos! ¡Tú también, desde tu casa! ¡Uno, dos, tres!"),
        L("ALL", "¡Mamá de Ramitooo!"),
        L("TOTO", "Nada… ¡Más fuerte!"),
        L("ALL", "¡¡Mamá de Ramitooo!!"),
        L("G:Mamá_Reno", "¿Ramito? ¡Ramito! ¿Eres tú?")]),
    # 19 · el reencuentro
    ("night", ["❤"], "PIPO LULA:happy TOTO ZUMBI ABU G:Reno G:Mamá_Reno", [
        L("G:Reno", "¡Mamá! ¡Mamaaá!"),
        L("G:Mamá_Reno", "¡Mi Ramito! ¡Te busqué por todo el bosque!"),
        L("G:Reno", "Me perdí, mamá. Tuve mucho miedo… pero respiré como un globito y pedí ayuda."),
        L("G:Mamá_Reno", "¡Hiciste muy bien, mi amor! Eso es justo lo que hay que hacer."),
        L("LULA", "¡Me puse de todos los colores! ¡Estoy feliz, feliz!")]),
    # 20 · el secreto de la estrella
    ("night", ["⭐"], "PIPO LULA:happy TOTO ZUMBI ABU G:Reno G:Mamá_Reno", [
        L("G:Mamá_Reno", "Gracias, amiguitos. Les voy a contar un secreto de los renos."),
        L("G:Mamá_Reno", "¿Ven la estrella que más brilla? Si algún día se pierden, mírenla: siempre está sobre el bosque grande."),
        L("ZUMBI", "¡Zzzí! ¡Una estrella que es como un mapa!")]),
    # 21 · cena de Nochebuena: compartir
    ("night", ["🍪", "🥛"], "PIPO LULA:happy TOTO ZUMBI ABU G:Reno G:Mamá_Reno", [
        L("G:Reno", "¿Se quedan a cenar con nosotros? ¡Es Nochebuena!"),
        L("ABU", "¡Yo traje galletitas y lechita para compartir!"),
        L("TOTO", "Y yo traje… ¡uy! ¡Se me cayeron en la nieve! ¡Uy, uy, uy!"),
        L("ZUMBI", "¡No importa, Toto! ¡Hay para todos!"),
        L("G:Reno", "¡Y nosotros compartimos plantitas! ¡Ñam!"),
        L("TOTO", "Mmm… ¡mejor una galletita!")]),
    # 22 · lo que aprendimos y el saludo de Nochebuena
    ("night", ["⭐", "🎄"], "PIPO LULA:happy TOTO ZUMBI ABU G:Reno G:Mamá_Reno", [
        L("ABU", "Esta Nochebuena aprendimos algo muy importante."),
        L("PIPO", "Si te pierdes, te quedas quieto y respiras como un globito…"),
        L("LULA", "…¡y pides ayuda a alguien de confianza!"),
        L("ALL", "¡Feliz Nochebuena!")]),
    # 23 · despedida: Ramito se va con su mamá
    ("night", ["⭐", "🦌"], "PIPO LULA:happy G:Reno G:Mamá_Reno", [
        L("G:Reno", "¡Gracias, amigos! ¡Nunca voy a olvidar esta noche!"),
        L("PIPO", "¡Adiós, Ramito! ¡Mira la estrella y vuelve a visitarnos!")]),
]

STAR = dict(sp="star", em="⭐", mode="sky", x=0.78, y=0.12, size=0.09)

STAGE10 = {
    0: [MU, SN, dict(mode="cam", vista="lago", frm=0), dict(mode="pos", who="G:Reno", at="lago"),
        dict(mode="pos", who="PIPO", at="tobogan"), dict(mode="pos", who="LULA", at="hielo"),
        dict(mode="walk", who="G:Reno", to="pinguinos", frm=0, correr=True),
        dict(mode="walk", who="PIPO", to="orilla_lago", frm=1, correr=True)],
    1: [MU, SN, dict(mode="cam", vista="lago", frm=0), dict(mode="pos", who="G:Reno", at="lago"),
        dict(mode="pos", who="PIPO", at="orilla_lago"), dict(mode="pos", who="LULA", at="pinguinos"),
        dict(mode="walk", who="G:Reno", to="orilla_lago", frm=0)],
    2: [MU, SN, dict(mode="cam", vista="der", frm=0), dict(mode="pos", who="G:Reno", at="centro"),
        dict(mode="pos", who="PIPO", at="izquierda"), dict(mode="pos", who="LULA", at="frente"),
        dict(sp="snowflake", em="❄", mode="rise", n=8, frm=3)],
    3: [MU, SN, dict(mode="pos", who="G:Reno", at="centro"), dict(mode="pos", who="PIPO", at="frente"),
        dict(mode="pos", who="LULA", at="izquierda"),
        dict(sp="balloon", em="🎈", mode="on", who="PIPO", at=(0.42, 0.40), w=0.32, frm=1)],
    4: [MU, SN, dict(mode="cam", vista="izq", frm=0), dict(mode="pos", who="G:Reno", at="centro"),
        dict(mode="pos", who="PIPO", at="frente"), dict(mode="pos", who="LULA", at="izquierda"),
        dict(mode="walk", who="PIPO", to="trineo", frm=2)],
    5: [MU, SN, dict(mode="cam", vista="der", frm=0), dict(mode="pos", who="TOTO", at="arriba_loma"),
        dict(mode="pos", who="PIPO", at="centro"), dict(mode="pos", who="LULA", at="fila_3"),
        dict(mode="pos", who="G:Reno", at="ronda"),
        dict(mode="walk", who="TOTO", to="fila_1", frm=0, correr=True),
        dict(sp="sled", em="🛷", mode="ground", at="abajo_loma", alto=0.5, frm=3),
        dict(sp="snowflake", em="❄", mode="orbit", who="TOTO", n=5, frm=3, size=0.06)],
    6: [MU, SN, dict(mode="cam", vista="general", frm=0), dict(mode="pos", who="ZUMBI", at="frente"),
        dict(mode="pos", who="G:Reno", at="centro"), dict(mode="pos", who="TOTO", at="derecha"),
        dict(mode="pos", who="PIPO", at="izquierda"), dict(mode="pos", who="LULA", at="fila_3")],
    7: [MU, SN, dict(mode="cam", vista="general", frm=0), dict(mode="pos", who="ZUMBI", at="frente"),
        dict(mode="pos", who="LULA", at="centro"), dict(mode="pos", who="PIPO", at="izquierda"),
        dict(mode="pos", who="TOTO", at="derecha"), dict(mode="pos", who="G:Reno", at="fila_3"),
        dict(mode="walk", who="ZUMBI", to="fondo", frm=0), dict(sp="wind", em="💨", mode="orbit", who="ZUMBI", n=3, frm=1, size=0.06),
        dict(mode="walk", who="LULA", to="frente", frm=3),
        dict(sp="wind", em="💨", mode="on", who="LULA", at=(0.55, 0.45), w=0.5, frm=4),
        dict(mode="walk", who="ZUMBI", to="frente", frm=5)],
    8: [MU, SN, dict(mode="cam", vista="lago", frm=0), dict(mode="pos", who="G:Pingüino", at="pinguinos"),
        dict(mode="pos", who="PIPO", at="orilla_lago"), dict(mode="pos", who="G:Reno", at="tobogan"),
        dict(mode="pos", who="TOTO", at="lago"), dict(mode="pos", who="LULA", at="hielo"),
        dict(mode="walk", who="TOTO", to="hielo", frm=6), dict(mode="walk", who="G:Reno", to="lago", frm=7)],
    9: [MU, SN, dict(mode="cam", vista="detalle", frm=0), dict(mode="pos", who="G:Reno", at="abajo_loma"),
        dict(mode="pos", who="TOTO", at="detras_monton"), dict(mode="pos", who="PIPO", at="muneco"),
        dict(mode="pos", who="LULA", at="mitad_loma"), dict(mode="pos", who="ZUMBI", at="orilla_lago")],
    10: [MU, SN, dict(mode="cam", vista="der", frm=0), dict(mode="pos", who="ABU", at="izquierda"),
         dict(mode="walk", who="ABU", to="centro", frm=0), dict(mode="pos", who="G:Reno", at="derecha"),
         dict(mode="pos", who="PIPO", at="frente"), dict(mode="pos", who="TOTO", at="fila_1"),
         dict(mode="pos", who="ZUMBI", at="fila_2"), dict(mode="pos", who="LULA", at="fila_3"),
         dict(sp="star", em="✨", mode="orbit", who="G:Reno", n=3, frm=2, size=0.06)],
    11: [MU, SN, dict(mode="cam", vista="detalle", frm=0), dict(mode="pos", who="G:Reno", at="mitad_loma"),
         dict(mode="pos", who="TOTO", at="detras_monton"), dict(mode="pos", who="PIPO", at="muneco"),
         dict(mode="pos", who="ZUMBI", at="orilla_lago"), dict(mode="pos", who="LULA", at="lago"),
         dict(mode="pos", who="ABU", at="pinguinos"),
         dict(sp="footprints", em="👣", mode="ground", at="detras_monton", alto=0.15, frm=2),
         dict(sp="leaf", em="🌿", mode="ground", at="abajo_loma", alto=0.4, frm=3),
         dict(mode="walk", who="G:Reno", to="abajo_loma", frm=3, correr=True)],
    12: [MU, SN, dict(mode="cam", vista="der", frm=0), dict(mode="pos", who="TOTO", at="arriba_loma"),
         dict(mode="pos", who="G:Reno", at="fila_2"), dict(mode="pos", who="PIPO", at="centro"),
         dict(mode="pos", who="LULA", at="fondo"), dict(mode="pos", who="ABU", at="fila_3"),
         dict(mode="pos", who="ZUMBI", at="ronda"),
         dict(mode="walk", who="TOTO", to="fila_1", frm=1, correr=True),
         dict(sp="snowflake", em="❄", mode="orbit", who="TOTO", n=4, frm=1, size=0.06)],
    13: [MU, SN, dict(mode="cam", vista="izq", frm=0), dict(mode="pos", who="G:Reno", at="centro"),
         dict(mode="pos", who="LULA", at="frente"), dict(mode="pos", who="ABU", at="izquierda"),
         dict(mode="pos", who="PIPO", at="fila_3"), dict(mode="pos", who="TOTO", at="ronda"),
         dict(mode="pos", who="ZUMBI", at="fila_2"), dict(sp="moon", em="🌙", mode="sky", x=0.82, y=0.16, size=0.12)],
    15: [MU, dict(mode="cam", vista="general", frm=0), dict(mode="pos", who="PIPO", at="lejos"),
         dict(mode="pos", who="G:Reno", at="camino"), dict(mode="pos", who="TOTO", at="arbusto_der"),
         dict(mode="pos", who="ZUMBI", at="piedras"), dict(mode="pos", who="LULA", at="hongos"),
         dict(mode="pos", who="ABU", at="izquierda"),
         dict(mode="walk", who="PIPO", to="centro", frm=0), dict(mode="walk", who="G:Reno", to="frente", frm=0),
         dict(mode="walk", who="ZUMBI", to="derecha", frm=1)],
    16: [MU, dict(mode="cam", vista="izq", frm=0), dict(mode="pos", who="LULA", at="frente"),
         dict(mode="pos", who="G:Reno", at="centro"), dict(mode="pos", who="PIPO", at="flores"),
         dict(mode="pos", who="ABU", at="izquierda"), dict(mode="pos", who="TOTO", at="camino"),
         dict(mode="pos", who="ZUMBI", at="hongos"),
         dict(sp="star", em="⭐", mode="sky", x=0.2, y=0.12, size=0.06, frm=1),
         dict(sp="star", em="⭐", mode="sky", x=0.36, y=0.2, size=0.06, frm=1),
         dict(sp="star", em="⭐", mode="sky", x=0.52, y=0.1, size=0.06, frm=1),
         dict(sp="star", em="⭐", mode="sky", x=0.66, y=0.22, size=0.06, frm=1),
         dict(STAR, frm=1)],
    17: [MU, dict(mode="cam", vista="general", frm=0), dict(mode="pos", who="G:Búho", at="arbusto_der"),
         dict(mode="pos", who="TOTO", at="izquierda"), dict(mode="pos", who="LULA", at="flores"),
         dict(mode="pos", who="PIPO", at="centro"), dict(mode="pos", who="G:Reno", at="derecha"),
         dict(mode="pos", who="ZUMBI", at="hongos"), dict(mode="pos", who="ABU", at="arbusto_izq"),
         dict(mode="walk", who="G:Búho", to="piedras", frm=2)],
    18: [MU, dict(mode="cam", vista="der", frm=0), dict(mode="pos", who="PIPO", at="frente"),
         dict(mode="pos", who="G:Reno", at="centro"), dict(mode="pos", who="TOTO", at="derecha"),
         dict(mode="pos", who="LULA", at="camino"), dict(mode="pos", who="ZUMBI", at="piedras"),
         dict(mode="pos", who="ABU", at="hongos")],
    19: [MU, dict(mode="cam", vista="general", frm=0), dict(mode="cam", vista="izq", frm=3), dict(mode="pos", who="G:Mamá_Reno", at="lejos"),
         dict(mode="pos", who="G:Reno", at="frente"), dict(mode="pos", who="PIPO", at="flores"),
         dict(mode="pos", who="LULA", at="izquierda"), dict(mode="pos", who="TOTO", at="piedras"),
         dict(mode="pos", who="ZUMBI", at="hongos"), dict(mode="pos", who="ABU", at="arbusto_izq"),
         dict(mode="walk", who="G:Reno", to="camino", frm=0, correr=True),
         dict(mode="walk", who="G:Mamá_Reno", to="camino", frm=0),
         dict(sp="heart", em="❤", mode="orbit", who="G:Reno", n=3, frm=1, size=0.06)],
    20: [MU, dict(mode="cam", vista="izq", frm=0), dict(mode="pos", who="G:Mamá_Reno", at="centro"),
         dict(mode="pos", who="G:Reno", at="izquierda"), dict(mode="pos", who="ZUMBI", at="frente"),
         dict(mode="pos", who="PIPO", at="hongos"), dict(mode="pos", who="LULA", at="flores"),
         dict(mode="pos", who="TOTO", at="camino"), dict(mode="pos", who="ABU", at="arbusto_izq"),
         dict(STAR, frm=1, size=0.13)],
    21: [MU, dict(mode="cam", vista="general", frm=0), dict(mode="pos", who="ABU", at="centro"),
         dict(mode="pos", who="G:Reno", at="piedras"), dict(mode="pos", who="G:Mamá_Reno", at="lejos"),
         dict(mode="pos", who="TOTO", at="izquierda"), dict(mode="pos", who="ZUMBI", at="hongos"),
         dict(mode="pos", who="PIPO", at="camino"), dict(mode="pos", who="LULA", at="detras_hongos"),
         dict(sp="plate", em="🍽", mode="ground", at="frente", alto=0.35, frm=1, mostrar=True),
         dict(sp="milk", em="🥛", mode="on", who="ABU", at=(0.42, 0.5), w=0.22, frm=1),
         dict(sp="cookie", em="🍪", mode="on", who="TOTO", at=(0.42, 0.45), w=0.25, frm=5),
         dict(sp="leaf", em="🌿", mode="ground", at="piedras", alto=0.3, frm=4)],
    22: [MU, dict(mode="cam", vista="general", frm=0), dict(mode="pos", who="ABU", at="centro"),
         dict(mode="pos", who="PIPO", at="frente"), dict(mode="pos", who="LULA", at="izquierda"),
         dict(mode="pos", who="G:Reno", at="derecha"), dict(mode="pos", who="G:Mamá_Reno", at="piedras"),
         dict(mode="pos", who="TOTO", at="hongos"), dict(mode="pos", who="ZUMBI", at="flores"),
         dict(sp="xmas_tree", em="🎄", mode="ground", at="junto_arbol", alto=3.0),
         dict(sp="confetti", em="🎉", mode="sky", x=0.5, y=0.2, size=0.3, frm=3), STAR],
    23: [MU, dict(mode="cam", vista="der", frm=0), dict(mode="pos", who="G:Reno", at="centro"),
         dict(mode="pos", who="G:Mamá_Reno", at="camino"), dict(mode="pos", who="PIPO", at="frente"),
         dict(mode="pos", who="LULA", at="derecha"),
         dict(mode="walk", who="G:Mamá_Reno", to="lejos", frm=1), dict(mode="walk", who="G:Reno", to="lejos", frm=1),
         STAR],
}

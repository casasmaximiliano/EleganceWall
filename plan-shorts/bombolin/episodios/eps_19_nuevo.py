"""Día 19 (lunes 14/12): «¡El muñeco de nieve se movió!» — historia larga y 100 % original, navideña, en el mundo de
nieve y, al final, en el pueblo de la Navidad. Subnicho «emociones»: dar con cariño (Toto duda en regalar su bufanda
nueva y al final se la da al muñeco: «da calorcito en el corazón») y la curiosidad ante lo raro (¿está vivo?).

Retención (reglas del 5/12 al 9/12):
- el PRIMER CUADRO es la miniatura: Toto grande y sorprendido, y la bola de nieve que baja rodando de la loma;
- nada de «todo empezó esta mañana»: la historia siempre va hacia adelante;
- antes de los 30 s, el ESTRIBILLO de la canción nueva («muneco», «¡Bola, bola, bolita!»), y vuelve en los giros;
- explicación CORTA de cómo ayuda el niño: si algo se mueve solo, gritar «¡SE MOVIÓ!» (otro personaje lo grita
  enseguida: nunca hay pausas ni esperas). También tiembla con ellos («¡Brrr!») y anima a Toto («¡Dale, Toto!»);
- el muñeco se ARMA en el mismo lugar, etapa por etapa (snow_b1..b6 de 3d/objetos19.py), y cada etapa se ve;
- humor físico de Toto (la bola lo tira, patina en el hielo, salta y no llega, guerra de bolas de nieve);
- la promesa del título (¿está vivo?) se cumple al FINAL: el muñeco cobra vida (Copito, invitado G:Copito).
"""
MU = dict(mode="mundo")
SN = dict(mode="theme", name="snow")
PN = dict(mode="theme", name="pueblo_navidad")
LUZ = dict(mode="luz", nivel="atardecer", frm=0, at="inicio")

SM = (2.2, 0.4)  # dónde se arma el muñeco: centro de la vista «der» (el mismo lugar que en cancion.py)
SM2 = (2.7, 0.9)  # adonde «se movió» la primera vez
SM3 = (3.0, 1.2)  # adonde «se movió» la segunda vez (y donde cobra vida)
ALTO = {1: 0.8, 2: 1.26, 3: 1.64, 4: 1.64, 5: 1.64, 6: 1.9}
BOLA = 0.46  # alto de la bola suelta (la cabeza)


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
    d = dict(sp=sp, em="•", mode="ground", at=at, alto=alto, frm=frm, **kw)
    if hasta is not None:
        d["hasta"] = hasta
    return d


def ON(sp, who, frm, hasta=None, at=(0.45, 0.55), w=0.32, **kw):
    d = dict(sp=sp, em="•", mode="on", who=who, at=at, w=w, frm=frm, **kw)
    if hasta is not None:
        d["hasta"] = hasta
    return d


def VUELA(pts, frm=0, frases=1, sp="snowball19", size=0.12, **kw):
    return dict(sp=sp, em="•", mode="vuela", pts=pts, frm=frm, frases=frases, size=size, **kw)


def SOBRE(x, y, alto, **kw):
    return dict(obj=(x, y, alto), **kw)


def MUN(k, frm=0, hasta=None, at=SM, mostrar=True):
    """el muñeco en la etapa k (1 = bola grande … 6 = completo), siempre en el mismo lugar"""
    return G(f"snow_b{k}", at, ALTO[k], frm, hasta, mostrar=mostrar)


BUF_TOTO = dict(at=(0.5, 0.6), w=0.34, mano=False, detras=False)  # la bufanda que Toto lleva puesta

S19 = [
    # 0 · GANCHO (= la miniatura): Toto sorprendido y la bola que baja rodando de la loma
    ("snow", ["❄"], "TOTO PIPO", [
        L("TOTO", "¡Uy, uy, uy! ¡Una bola de nieve viene rodando!"),
        L("PIPO", "¡Cuidado, Toto! ¡Viene directo hacia ti!"),
        L("TOTO", "¡Pum! ¡Me tiró de cola! ¡Ja, ja, ja!")]),
    # 1 · Bombolín le habla al niño: la explicación corta
    ("snow", ["❄"], "PIPO TOTO ZUMBI LULA:happy", [
        L("PIPO", "¡Hola! ¡Soy Bombolín! ¡Hoy armamos un muñeco de nieve!"),
        L("ZUMBI", "¡Zzzí! ¡Pero ojo! ¡Aquí pasan cosas raras!"),
        L("PIPO", "Si ves algo que se mueve solo, grita: ¡SE MOVIÓ!"),
        L("TOTO", "¡SE MOVIÓ!"),
        L("LULA", "¡Así! ¡Y ahora, a cantar y a rodar nieve!")]),
    ("SONGCLIP", "muneco", 0.0, 9.7),
    # 3 · la bola grande
    ("snow", ["❄"], "TOTO PIPO LULA:happy ZUMBI ABU", [
        L("PIPO", "¡Empezamos con la bola más grande!"),
        L("TOTO", "¡Yo la empujo! ¡Ruedo, ruedo, ruedo!"),
        L("LULA", "¡Crece y crece! ¡Como una pelota gigante!"),
        L("ZUMBI", "¡Zzzí! ¡Déjala aquí, cerquita de nosotros!"),
        L("ABU", "¡Qué bola tan redonda, niños! ¡Muy bien!")]),
    # 4 · la bola mediana: pesa mucho
    ("snow", ["❄"], "PIPO TOTO ABU ZUMBI", [
        L("ZUMBI", "¡Ahora la bola mediana!"),
        L("PIPO", "¿Quién me ayuda a subirla arriba?"),
        L("TOTO", "¡Yo! ¡Uno, dos, tres… arriba!"),
        L("TOTO", "¡Uy, uy, uy! ¡Pesa muchísimo!"),
        L("ABU", "Entre todos, pesa menos. ¡Vamos juntos!"),
        L("PIPO", "¡Todos juntos! ¡Arriba! ¡Lo logramos!")]),
    # 5 · ¿y la cabeza? ¡La bola rueda sola! (primer «¡SE MOVIÓ!»)
    ("snow", ["❄"], "LULA:happy PIPO TOTO ZUMBI", [
        L("LULA", "¿Y la cabeza? ¡Le falta la cabeza!"),
        L("PIPO", "¡La bola de la loma! ¡Esa será la cabeza!"),
        L("TOTO", "¡Aquí está! ¡Me la llevo con cuidado!"),
        L("ZUMBI", "¡Zzzí! ¡Miren! ¡La bola rueda sola!"),
        L("TOTO", "¡SE MOVIÓ!"),
        L("PIPO", "¡Grita con nosotros! ¡Se movió! ¡Vamos tras ella!")]),
    # 6 · la persecución hasta el lago: Toto patina
    ("snow", ["❄"], "TOTO LULA:happy ZUMBI PIPO", [
        L("TOTO", "¡Corro, corro, corro! ¡Uy! ¡El hielo resbala!"),
        L("TOTO", "¡Patino, patino… y pum! ¡Me caí!"),
        L("LULA", "¡Ja, ja, ja! ¡Toto patina como un pingüino!"),
        L("ZUMBI", "¡Miren allá! ¡Hay un pingüino de verdad!"),
        L("PIPO", "¡Y tiene nuestra bola de nieve!")]),
    # 7 · el pingüino cree que es un huevo
    ("snow", ["🐧"], "G:Pingüino PIPO LULA:happy TOTO", [
        L("G:Pingüino", "¡Shhh! ¡Es mi huevo gigante! ¡Lo estoy cuidando!"),
        L("PIPO", "¿Un huevo? ¡Es la cabeza de nuestro muñeco!"),
        L("G:Pingüino", "¿Una cabeza? ¿Y por qué es tan redonda?"),
        L("LULA", "Porque es de nieve. ¡Tócala, está fría!"),
        L("G:Pingüino", "¡Brrr! ¡Es verdad! ¡Los huevos no son tan fríos!"),
        L("TOTO", "¡Brrr! ¡Tiembla con nosotros! ¡Brrr, brrr!")]),
    # 8 · caminar como pingüino (el niño participa)
    ("snow", ["🐧"], "G:Pingüino TOTO PIPO ZUMBI", [
        L("G:Pingüino", "¿Saben caminar como pingüino? ¡Así: tic, tac, tic, tac!"),
        L("TOTO", "¡Tic, tac, tic, tac! ¡Camina con nosotros!"),
        L("PIPO", "¡Bracitos pegados y pasitos cortitos!"),
        L("ZUMBI", "¡Zzzí! ¡Toto parece un pingüino naranja!"),
        L("TOTO", "¡Uy! ¡Me enredé las patas! ¡Pum!"),
        L("G:Pingüino", "¡Ja, ja, ja! ¡Eres un pingüino muy gracioso!")]),
    # 9 · de vuelta: la cabeza arriba
    ("snow", ["❄"], "ABU PIPO TOTO LULA:happy G:Pingüino", [
        L("PIPO", "¡Claro! ¡Cuantos más amigos, mejor!"),
        L("ABU", "¡Aquí está la cabeza! ¿La subimos?"),
        L("TOTO", "¡Uno… dos… tres… arriba!"),
        L("LULA", "¡Ya tiene cabeza! ¡Qué redondita!"),
        L("G:Pingüino", "Pero… no tiene cara."),
        L("TOTO", "¡Un muñeco sin cara! ¡No puede ver nada!")]),
    # 10 · la cara: Abu trae piedritas; la zanahoria, los botones y los brazos
    ("snow", ["🥕"], "ABU ZUMBI PIPO TOTO", [
        L("ABU", "¡Yo traje cositas en mi bolsita! ¡Miren!"),
        L("ABU", "Dos piedritas negras para los ojos."),
        L("ZUMBI", "¡Y una zanahoria para la nariz! ¡Pop!"),
        L("TOTO", "¡Y tres botones! ¡Uno, dos, tres!"),
        L("PIPO", "¡Y dos ramitas para los bracitos!"),
        L("TOTO", "¡Ahora sí! ¡Ya nos puede ver!")]),
    ("SONGCLIP", "muneco", 36.5, 48.6),
    # 12 · segundo «¡SE MOVIÓ!»: el muñeco ya no está donde estaba
    ("snow", ["❄"], "LULA:happy PIPO ZUMBI TOTO ABU", [
        L("LULA", "¡Qué lindo quedó nuestro muñeco!"),
        L("PIPO", "¡Hola, muñeco! ¿Te gusta tu carita?"),
        L("ZUMBI", "¡Ay! ¿Vieron? ¡Me guiñó un ojo!"),
        L("TOTO", "¡SE MOVIÓ! ¡Antes estaba más cerca de mí!"),
        L("ABU", "Los muñecos de nieve no se mueven, Toto."),
        L("TOTO", "Uy, uy, uy… ¿y si sí se mueven?")]),
    # 13 · el muñeco tiene frío; la bufanda nueva de Toto
    ("snow", ["🧣"], "LULA:sad PIPO ZUMBI TOTO", [
        L("LULA", "Pobre muñeco… parece que tiene frío."),
        L("PIPO", "¡Brrr! ¡Necesita algo calentito!"),
        L("ZUMBI", "¡Zzzí! ¡Toto tiene una bufanda nueva!"),
        L("TOTO", "¿Mi bufanda? Es nueva… es mi favorita."),
        L("TOTO", "Si se la doy, yo me quedo sin bufanda.")]),
    # 14 · Toto duda; el niño lo anima
    ("snow", ["🧣"], "ABU TOTO PIPO ZUMBI", [
        L("ABU", "Toto, ¿qué sientes ahora?"),
        L("TOTO", "Siento cosquillas en la panza. No sé qué hacer."),
        L("ABU", "Cuando damos algo con cariño, el corazón se pone calentito."),
        L("PIPO", "¡Ayuda a Toto! ¡Grita fuerte: dale, Toto!"),
        L("ZUMBI", "¡Dale, Toto!"),
        L("TOTO", "¡Bueno! ¡Te doy mi bufanda, amiguito!")]),
    # 15 · después de dar: calorcito
    ("snow", ["🧣"], "LULA:happy TOTO ABU G:Pingüino", [
        L("LULA", "¡Mírenlo! ¡Ya no tiene frío!"),
        L("TOTO", "¡Y yo siento calorcito en el corazón! ¡Qué raro!"),
        L("ABU", "No es raro, Toto. Eso pasa cuando compartimos."),
        L("G:Pingüino", "¡Yo también quiero darle algo!"),
        L("G:Pingüino", "¡Le doy un abrazo de pingüino! ¡Abrazo!")]),
    # 16 · el gorro: nadie llega… ¡Lula vuela!
    ("snow", ["❄"], "ABU TOTO LULA:happy PIPO", [
        L("ABU", "Le falta una cosa: ¡un gorro! Aquí tengo uno."),
        L("ABU", "Pero el muñeco es muy alto… ¡no llego!"),
        L("TOTO", "¡Yo salto! ¡Hop! ¡Hop! ¡No llego!"),
        L("LULA", "¡Yo vuelo! ¡Soy una nube! ¡Dámelo!"),
        L("LULA", "Subo, subo… ¡y se lo pongo!"),
        L("PIPO", "¡Quedó perfecto! ¡Canten y bailen con nosotros!")]),
    ("SONG", "muneco"),
    # 18 · atardecer: tercer «¡SE MOVIÓ!»
    ("snow", ["❄"], "ZUMBI ABU PIPO TOTO LULA:happy", [
        L("ZUMBI", "¡Zzzí! Miren el cielo. Se está haciendo de tarde."),
        L("ABU", "Hora de volver a casa. Adiós, muñeco."),
        L("PIPO", "Adiós, muñeco. Mañana volvemos a verte."),
        L("TOTO", "¡Esperen! ¡El muñeco movió el bracito!"),
        L("LULA", "¡SE MOVIÓ! ¡Esta vez yo también lo vi!"),
        L("PIPO", "¡Grita fuerte con nosotros! ¡SE MOVIÓ!")]),
    # 19 · ¡está vivo! (se cumple la promesa del título)
    ("snow", ["✨"], "G:Copito PIPO TOTO ZUMBI", [
        L("PIPO", "¿Muñeco? ¿Tú… estás vivo?"),
        L("G:Copito", "¡Ji, ji, ji! ¡Sí! ¡Me descubrieron!"),
        L("TOTO", "¡Uy, uy, uy! ¡El muñeco habla!"),
        L("G:Copito", "¡Hola, amigos! ¡Me llamo Copito!"),
        L("G:Copito", "¡Fui yo! ¡Yo rodé la bola por la loma! Quería jugar."),
        L("ZUMBI", "¡Zzzí! ¡Por eso la bola rodaba solita!")]),
    # 20 · Copito agradece la bufanda
    ("snow", ["🧣"], "G:Copito TOTO LULA:happy ABU", [
        L("G:Copito", "Y gracias por tu bufanda, Toto. ¡Qué calentita!"),
        L("TOTO", "¡De nada! ¡A ti te queda mejor que a mí!"),
        L("LULA", "¡Me pongo de colores de tanta felicidad!"),
        L("G:Copito", "Los muñecos cobramos vida cuando nos hacen con cariño."),
        L("ABU", "¡Y ustedes lo hicieron con muchísimo cariño!")]),
    # 21 · guerra de bolas de nieve (lo que Copito quería jugar)
    ("snow", ["❄"], "G:Copito TOTO PIPO ZUMBI", [
        L("G:Copito", "¿Jugamos a las bolas de nieve? ¡Ahí va una!"),
        L("TOTO", "¡Uy! ¡Pum! ¡Justo en mi panza! ¡Ja, ja, ja!"),
        L("PIPO", "¡Ahora te tiro yo, Copito! ¡Ahí va!"),
        L("G:Copito", "¡Ja, ja! ¡No me pegaste! ¡Soy rapidito!"),
        L("ZUMBI", "¡Zzzí! ¡Yo hago bolitas chiquititas!"),
        L("TOTO", "¡Me rindo! ¡Estoy lleno de nieve!")]),
    # 22 · Copito los lleva al pueblo de la Navidad
    ("xmas", ["🎄"], "G:Copito ZUMBI LULA:happy PIPO G:Pingüino", [
        L("G:Copito", "¡Vengan! ¡Les muestro un lugar mágico!"),
        L("G:Copito", "¡Este es el pueblo de la Navidad!"),
        L("ZUMBI", "¡Zzzí! ¡Cuántas lucecitas de colores!"),
        L("LULA", "¡Y un árbol gigante con una estrella!"),
        L("PIPO", "¡Qué lindo! ¡Parece un sueño!"),
        L("G:Pingüino", "¡Miren los regalos debajo del árbol!")]),
    ("SONGCLIP", "muneco", 85.4, 100.2),
    # 24 · cierre: lo que aprendimos y el anticipo
    ("xmas", ["⛄", "🎄"], "PIPO TOTO ABU G:Copito LULA:happy", [
        L("PIPO", "Hoy armamos un muñeco con tres bolas de nieve."),
        L("TOTO", "¡Y yo le regalé mi bufanda favorita!"),
        L("ABU", "Y aprendimos que dar con cariño da calorcito."),
        L("G:Copito", "¡Gracias por gritar «se movió»! ¡Me encantó jugar contigo!"),
        L("LULA", "¡Mañana, más aventuras de Navidad!"),
        L("PIPO", "¡Un, dos, tres, a descubrir otra vez!")]),
]

# lugares del mundo de nieve alrededor del muñeco: a los COSTADOS en la vista «der» (nadie entre la cámara y él)
L1, L2, L3 = (0.7, 0.4), (-0.3, -0.5), (-1.2, -1.5)   # izquierda: junto al muñeco, medio, adelante
R1, R2, R3 = (3.8, 0.5), (3.6, -0.8), (4.4, -0.2)     # derecha
LL = (-2.2, -2.4)                                     # bien a la izquierda, adelante
FR, IZ, CE, JM = L3, L2, R2, L1

STAGE19 = {
    # 0 · gancho en primer plano: la bola baja de la loma y tira a Toto
    0: [MU, SN, CAM("detalle"),
        *_cast(("TOTO", "abajo_loma"), ("PIPO", (4.2, 4.3))),
        VUELA([(0.78, 0.38), (0.62, 0.58), dict(who="TOTO", dy=0.25)], 0, 2, demora=0.6),
        A("TOTO", "mirar_camara", 0), dict(mode="cara", who="TOTO", que="sorpresa", frm=0, hasta=1),
        A("PIPO", "senalar", 1, hacia="TOTO"), A("TOTO", "caer", 2), SFX("plop", 2),
        G("snowball19", (4.6, 2.7), BOLA, 2), A("TOTO", "temblar", 2)],
    # 1 · explicación
    1: [MU, SN, CAM("izq"),
        *_cast(("PIPO", "frente"), ("TOTO", "derecha"), ("ZUMBI", "izquierda"), ("LULA", "centro")),
        A("PIPO", "mirar_camara", 0), A("ZUMBI", "senalar", 1, hacia="cielo"), A("PIPO", "mirar_camara", 2),
        A("TOTO", "brazos_arriba", 3), A("LULA", "saltar_alto", 4)],
    # 3 · la bola grande (aparece en SM al final)
    3: [MU, SN, CAM("der"),
        *_cast(("TOTO", R2), ("PIPO", FR), ("LULA", IZ), ("ZUMBI", R1), ("ABU", LL)),
        dict(mode="walk", who="TOTO", to=JM, frm=1),
        G("snowball19", (1.6, -0.1), 0.45, 1, 1), G("snowball19", (1.6, -0.1), 0.7, 2, 2),  # la bola crece al rodar
        MUN(1, 3), A("TOTO", "agacharse", 1), A("LULA", "brazos_arriba", 2), A("ZUMBI", "senalar", 3, hacia="snow_b1"),
        A("ABU", "brazos_arriba", 4), SFX("plop", 3)],
    # 4 · la mediana
    4: [MU, SN, CAM("der"),
        *_cast(("ZUMBI", R1), ("PIPO", FR), ("TOTO", JM), ("ABU", IZ)),
        MUN(1, 0, 4), MUN(2, 5),
        A("ZUMBI", "senalar", 0, hacia="snow_b1"), A("PIPO", "mirar_camara", 1), A("TOTO", "agacharse", 2),
        A("TOTO", "temblar", 3), A("ABU", "abrazar", 4, hacia="TOTO"), A("PIPO", "brazos_arriba", 5),
        A("TOTO", "brazos_arriba", 5), SFX("boing", 5)],
    # 5 · la cabeza se escapa rodando
    5: [MU, SN, CAM("general"),
        *_cast(("LULA", IZ), ("PIPO", FR), ("TOTO", (3.4, 2.6)), ("ZUMBI", CE)),
        MUN(2), G("snowball19", (4.4, 2.6), BOLA, 0, 2),
        VUELA([SOBRE(4.4, 2.6, BOLA), (0.85, 0.62), (1.15, 0.55)], 3, 1, size=0.07, demora=0.2),
        A("LULA", "senalar", 0, hacia="snow_b2"), A("PIPO", "senalar", 1, hacia="loma"), A("TOTO", "agacharse", 2),
        A("ZUMBI", "senalar", 3, hacia="derecha"), SFX("whoosh", 3), A("TOTO", "saltar_alto", 4),
        dict(mode="cara", who="TOTO", que="sorpresa", frm=4), A("PIPO", "mirar_camara", 5)],
    # 6 · la persecución en el lago
    6: [MU, SN, CAM("lago"),
        *_cast(("TOTO", "orilla_lago"), ("LULA", (4.2, 8.6)), ("ZUMBI", (3.0, 9.4)), ("PIPO", (4.6, 8.0))),
        G("snowball19", (5.4, 10.6), BOLA, 0, mostrar=True),
        dict(mode="walk", who="TOTO", to="hielo", frm=0, correr=True), A("TOTO", "temblar", 0),
        A("TOTO", "girar", 1), A("TOTO", "caer", 1), SFX("plop", 1), A("LULA", "saltar_alto", 2),
        A("ZUMBI", "senalar", 3, hacia="snowball19"), A("PIPO", "senalar", 4, hacia="snowball19")],
    # 7 · el pingüino y su «huevo»
    7: [MU, SN, CAM("lago"),
        *_cast(("G:Pingüino", (6.0, 11.2)), ("PIPO", (4.6, 9.4)), ("LULA", (3.4, 9.0)), ("TOTO", (5.2, 10.2))),
        G("snowball19", (5.4, 10.6), BOLA, 0, mostrar=True),
        A("G:Pingüino", "abrazar", 0, hacia="snowball19"), A("PIPO", "senalar", 1, hacia="snowball19"),
        A("LULA", "senalar", 3, hacia="snowball19"), A("G:Pingüino", "temblar", 4), A("TOTO", "temblar", 5),
        A("TOTO", "mirar_camara", 5)],
    # 8 · caminar como pingüino
    8: [MU, SN, CAM("lago"),
        *_cast(("G:Pingüino", (6.0, 11.2)), ("TOTO", (4.6, 10.0)), ("PIPO", (3.6, 9.2)), ("ZUMBI", (2.8, 9.8))),
        G("snowball19", (5.4, 10.6), BOLA, 0),
        A("G:Pingüino", "balancearse", 0), dict(mode="walk", who="TOTO", to=(5.4, 10.6), frm=1),
        A("TOTO", "balancearse", 1), A("TOTO", "mirar_camara", 1), A("PIPO", "balancearse", 2),
        A("ZUMBI", "senalar", 3, hacia="TOTO"), A("TOTO", "caer", 4), SFX("plop", 4),
        A("G:Pingüino", "saltar_alto", 5)],
    # 9 · la cabeza arriba: etapa 3
    9: [MU, SN, CAM("der"),
        *_cast(("PIPO", FR), ("ABU", R1), ("TOTO", JM), ("LULA", IZ), ("G:Pingüino", R3)),
        MUN(2, 0, 2), MUN(3, 3), G("snowball19", (-0.2, -1.4), BOLA, 0, 2),
        A("PIPO", "brazos_arriba", 0), A("ABU", "senalar", 1, hacia="snowball19"), A("TOTO", "agacharse", 2),
        SFX("boing", 3), A("LULA", "saltar_alto", 3), A("G:Pingüino", "senalar", 4, hacia="snow_b3"),
        A("TOTO", "temblar", 5)],
    # 10 · la cara: etapa 4
    10: [MU, SN, CAM("der"),
         *_cast(("ABU", JM), ("ZUMBI", R1), ("PIPO", FR), ("TOTO", R2)),
         MUN(3, 0, 4), MUN(4, 5),
         ON("coal19", "ABU", 0, 1, at=(0.45, 0.6), w=0.3),
         ON("carrot", "ZUMBI", 2, 2, at=(0.5, 0.6), w=0.3, mano=False, detras=False),
         A("ABU", "mirar_camara", 0), A("ABU", "senalar", 1, hacia="snow_b3"), SFX("plop", 2, at="fin"),
         A("TOTO", "saltar_alto", 3), A("PIPO", "senalar", 4, hacia="snow_b3"), SFX("tada", 5),
         dict(mode="sparkle", who="ABU", frm=5), A("TOTO", "brazos_arriba", 5)],
    # 12 · el muñeco cambió de lugar (de JM… a un poquito más allá)
    12: [MU, SN, CAM("der"),
         *_cast(("LULA", IZ), ("PIPO", FR), ("ZUMBI", R1), ("TOTO", R2), ("ABU", JM)),
         MUN(4, 0, 2), MUN(4, 3, at=SM2), SFX("boing", 3),
         A("LULA", "brazos_arriba", 0), A("PIPO", "senalar", 1, hacia="snow_b4"), A("ZUMBI", "temblar", 2),
         A("TOTO", "saltar_alto", 3), dict(mode="cara", who="TOTO", que="sorpresa", frm=3),
         A("ABU", "mirar_camara", 4), A("TOTO", "temblar", 5)],
    # 13 · el frío y la bufanda de Toto
    13: [MU, SN, CAM("der"),
         *_cast(("LULA", L1), ("PIPO", FR), ("ZUMBI", R1), ("TOTO", R2)),
         MUN(4, at=SM2), ON("scarf19", "TOTO", 0, **BUF_TOTO),
         A("LULA", "temblar", 0), A("PIPO", "temblar", 1), A("ZUMBI", "senalar", 2, hacia="TOTO"),
         A("TOTO", "abrazar", 3, hacia="PIPO"), A("TOTO", "agacharse", 4)],
    # 14 · Toto duda; el niño lo anima; da la bufanda (etapa 5)
    14: [MU, SN, CAM("der"),
         *_cast(("ABU", IZ), ("TOTO", L1), ("PIPO", FR), ("ZUMBI", R1)),
         MUN(4, 0, 5, at=SM2), MUN(5, 5, at=SM2), ON("scarf19", "TOTO", 0, 4, **BUF_TOTO),
         A("ABU", "senalar", 0, hacia="TOTO"), A("TOTO", "agacharse", 1), A("ABU", "abrazar", 2, hacia="TOTO"),
         A("PIPO", "mirar_camara", 3), A("ZUMBI", "brazos_arriba", 4), A("TOTO", "brazos_arriba", 5),
         SFX("tada", 5), dict(mode="sparkle", who="TOTO", frm=5)],
    # 15 · calorcito; el abrazo de pingüino
    15: [MU, SN, CAM("der"),
         *_cast(("LULA", L1), ("TOTO", R2), ("ABU", IZ), ("G:Pingüino", R1)),
         MUN(5, at=SM2),
         A("LULA", "saltar_alto", 0), A("TOTO", "abrazar", 1, hacia="LULA"), A("ABU", "brazos_arriba", 2),
         A("G:Pingüino", "saltar_alto", 3), A("G:Pingüino", "abrazar", 4, hacia="snow_b5")],
    # 16 · el gorro: Lula lo sube volando (etapa 6)
    16: [MU, SN, CAM("der"),
         *_cast(("ABU", L1), ("TOTO", R2), ("LULA", IZ), ("PIPO", FR)),
         MUN(5, 0, 4, at=SM2), MUN(6, 5, at=SM2),
         ON("woolhat19", "ABU", 0, 2, at=(0.45, 0.6), w=0.3),
         VUELA([dict(who="ABU", dy=0.1), dict(who="LULA", dy=0.05)], 3, 1, sp="woolhat19", size=0.08, quieta=True,
               hasta=3),
         dict(mode="walk", who="LULA", to=(1.6, 1.2), frm=4),
         VUELA([dict(who="LULA", dy=0.05), SOBRE(*SM2, 1.75)], 4, 1, sp="woolhat19", size=0.08, quieta=True,
               hasta=4),
         A("ABU", "brazos_arriba", 1), A("TOTO", "saltar_alto", 2), A("LULA", "brazos_arriba", 3),
         SFX("tada", 5), dict(mode="sparkle", who="LULA", frm=5), A("PIPO", "mirar_camara", 5)],
    # 18 · atardecer: el bracito se movió
    18: [MU, SN, LUZ, CAM("der"),
         *_cast(("ZUMBI", R1), ("ABU", IZ), ("PIPO", FR), ("TOTO", R2), ("LULA", R3)),
         MUN(6, 0, 2, at=SM2), MUN(6, 3, at=SM3), SFX("boing", 3),
         A("ZUMBI", "senalar", 0, hacia="cielo"), A("ABU", "brazos_arriba", 1), A("PIPO", "brazos_arriba", 2),
         A("TOTO", "saltar_alto", 3), dict(mode="cara", who="TOTO", que="sorpresa", frm=3),
         A("LULA", "temblar", 4), A("PIPO", "mirar_camara", 5)],
    # 19 · ¡está vivo! El muñeco (b6) se convierte en Copito con brillitos
    19: [MU, SN, LUZ, CAM("der"),
         *_cast(("G:Copito", SM3), ("PIPO", FR), ("TOTO", R2), ("ZUMBI", R1)),
         dict(mode="sparkle", who="G:Copito", frm=1), SFX("brillito", 1),
         A("PIPO", "senalar", 0, hacia="G:Copito"), A("G:Copito", "saltar_alto", 1), A("TOTO", "temblar", 2),
         dict(mode="cara", who="TOTO", que="sorpresa", frm=2), A("G:Copito", "brazos_arriba", 3),
         A("G:Copito", "mirar_camara", 4), A("ZUMBI", "girar", 5)],
    # 20 · gracias por la bufanda
    20: [MU, SN, LUZ, CAM("der"),
         *_cast(("G:Copito", SM3), ("TOTO", L1), ("LULA", IZ), ("ABU", FR)),
         A("G:Copito", "abrazar", 0, hacia="TOTO"), A("TOTO", "brazos_arriba", 1), A("LULA", "girar", 2),
         A("G:Copito", "mirar_camara", 3), A("ABU", "brazos_arriba", 4)],
    # 21 · guerra de bolas de nieve
    21: [MU, SN, LUZ, CAM("general"),
         *_cast(("G:Copito", (2.6, 1.4)), ("TOTO", (-0.4, -1.0)), ("PIPO", (-1.8, -1.6)), ("ZUMBI", (0.8, -1.8))),
         VUELA([dict(who="G:Copito", dx=-0.04), dict(who="TOTO", dy=0.35)], 0, 1, size=0.05, demora=1.0),
         A("TOTO", "caer", 1), SFX("plop", 1), dict(mode="cara", who="TOTO", que="sorpresa", frm=1, hasta=1),
         VUELA([dict(who="PIPO", dx=0.04), dict(who="G:Copito", dx=0.12, dy=0.2), (1.1, 0.2)], 2, 1, size=0.05,
               demora=1.0),
         A("G:Copito", "agacharse", 3), A("G:Copito", "girar", 3), A("ZUMBI", "girar", 4),
         ON("snowball19", "ZUMBI", 4, 4, at=(0.5, 0.7), w=0.2, mano=False, detras=False),
         A("TOTO", "temblar", 5)],
    # 22 · el pueblo de la Navidad
    22: [MU, PN, CAM("general"),
         *_cast(("G:Copito", "plaza"), ("ZUMBI", "derecha"), ("LULA", "izquierda"), ("PIPO", "frente"),
                ("G:Pingüino", "junto_baston")),
         A("G:Copito", "brazos_arriba", 0), A("G:Copito", "senalar", 1, hacia="arbol"),
         A("ZUMBI", "girar", 2), A("LULA", "senalar", 3, hacia="arbol"), A("PIPO", "brazos_arriba", 4),
         A("G:Pingüino", "senalar", 5, hacia="regalos")],
    # 24 · cierre junto al árbol gigante
    24: [MU, PN, CAM("izq"),
         *_cast(("PIPO", "centro"), ("TOTO", "plaza"), ("ABU", "izquierda"), ("G:Copito", "junto_baston"),
                ("LULA", "camino")),
         A("PIPO", "mirar_camara", 0), A("TOTO", "brazos_arriba", 1), A("ABU", "abrazar", 2, hacia="TOTO"),
         A("G:Copito", "mirar_camara", 3), A("LULA", "saltar_alto", 4), A("PIPO", "brazos_arriba", 5)],
}


# --- tres escenas más (el primer armado duró 9:58 y el mínimo es 10 min): se insertan sin estirar las demás ---
_TOB = ("snow", ["🐧"], "G:Pingüino TOTO LULA:happy PIPO", [
    L("G:Pingüino", "¡Antes de irnos! ¿Se tiran por mi tobogán de hielo?"),
    L("TOTO", "¡Yo primero! ¡Wiii! ¡Qué rápido!"),
    L("TOTO", "¡Uy, uy, uy! ¡No puedo frenar!"),
    L("TOTO", "¡Pum! ¡Me metí de cabeza en la nieve!"),
    L("LULA", "¡Ja, ja, ja! ¡Solo se ven sus patitas!"),
    L("PIPO", "¡Toto, pareces un muñeco de nieve naranja!"),
    L("G:Pingüino", "¡Ja, ja, ja! ¿Los ayudo a llevar la cabeza?")])
_TOB_ST = [MU, SN, CAM("lago"),
           *_cast(("G:Pingüino", (6.0, 11.2)), ("TOTO", "tobogan"), ("LULA", (3.4, 9.0)), ("PIPO", (4.6, 9.4))),
           G("snowball19", (5.4, 10.6), BOLA, 0),
           A("G:Pingüino", "senalar", 0, hacia="tobogan"), dict(mode="walk", who="TOTO", to=(5.6, 10.0), frm=1,
                                                                correr=True),
           A("TOTO", "brazos_arriba", 1), SFX("whoosh", 1), A("TOTO", "temblar", 2), A("TOTO", "cabeza_abajo", 3, hasta=4),
           SFX("plop", 3), A("LULA", "saltar_alto", 4), A("PIPO", "senalar", 5, hacia="TOTO"),
           A("G:Pingüino", "abrazar", 6, hacia="snowball19")]
_ESC = ("snow", ["❄"], "PIPO TOTO ZUMBI LULA:happy", [
    L("PIPO", "¡Shhh! ¡Nos escondemos y espiamos al muñeco!"),
    L("TOTO", "¡Escóndete con nosotros! ¡Agáchate así!"),
    L("ZUMBI", "Shhh… muy bajito… muy bajito…"),
    L("LULA", "Me pongo gris para que no me vea."),
    L("TOTO", "¡Uy! ¿Escucharon? ¡Hizo crunch, crunch!"),
    L("PIPO", "¡Miren bien! ¡Algo va a pasar!")])
_ESC_ST = [MU, SN, LUZ, CAM("der"),
           *_cast(("PIPO", L3), ("TOTO", L2), ("ZUMBI", R2), ("LULA", R3)),
           MUN(6, 0, at=SM3), SFX("suspenso", 0),
           A("PIPO", "esconderse", 0, hasta=5), A("TOTO", "esconderse", 1, hasta=5), A("TOTO", "mirar_camara", 1),
           A("ZUMBI", "agacharse", 2, hasta=5), A("LULA", "agacharse", 3, hasta=5),
           A("TOTO", "temblar", 4), dict(mode="cara", who="TOTO", que="sorpresa", frm=4),
           A("PIPO", "senalar", 5, hacia="snow_b6")]
_REG = ("xmas", ["🎁", "🎄"], "G:Copito TOTO ZUMBI ABU", [
    L("G:Copito", "¡Toto! ¡Este regalo de debajo del árbol es para ti!"),
    L("TOTO", "¿Para mí? ¡Uy, uy, uy! ¡Lo abro!"),
    L("TOTO", "¡Una estrella brillante! ¡Para mi arbolito!"),
    L("ZUMBI", "¡Zzzí! ¡Brilla de muchos colores!"),
    L("ABU", "Tú diste con cariño… y hoy también te dieron con cariño."),
    L("TOTO", "¡Gracias, Copito! ¡Tengo el corazón calentito otra vez!")])
_REG_ST = [MU, PN, CAM("izq"),
           *_cast(("G:Copito", "junto_baston"), ("TOTO", "centro"), ("ZUMBI", "plaza"), ("ABU", "izquierda")),
           ON("gift", "G:Copito", 0, 0, at=(0.5, 0.65), w=0.3), ON("gift", "TOTO", 1, 1, at=(0.5, 0.65), w=0.3,
                                                                   mano=False, detras=False),
           ON("star", "TOTO", 2, at=(0.5, 0.6), w=0.26, mano=False, detras=False),
           A("G:Copito", "senalar", 0, hacia="TOTO"), A("TOTO", "saltar_alto", 1), SFX("tada", 2),
           dict(mode="sparkle", who="TOTO", frm=2), A("TOTO", "brazos_arriba", 2), A("ZUMBI", "girar", 3),
           A("ABU", "abrazar", 4, hacia="TOTO"), A("TOTO", "abrazar", 5, hacia="G:Copito")]

S19.insert(9, _TOB)    # después de caminar como pingüino (la 8)
S19.insert(20, _ESC)   # después del bracito que se movió (la 18 original, ahora 19): antes de que cobre vida
S19.insert(25, _REG)   # después del pueblo de la Navidad (la 22 original, ahora 24): antes del estribillo final
STAGE19 = {k + (k >= 9) + (k >= 19) + (k >= 23): v for k, v in STAGE19.items()}
STAGE19[9], STAGE19[20], STAGE19[25] = _TOB_ST, _ESC_ST, _REG_ST

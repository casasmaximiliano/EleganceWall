"""Día 34 (lunes 4/1, 17:00): «Los Reyes Magos perdieron un REGALO» — historia 100 % original.
Subnicho: Reyes Magos, generosidad. Un remolino travieso le vuela la bolsa a los Reyes y falta un regalo: el celeste, el de la estrella.
La etiqueta se rompió en tres pedacitos con un dibujo cada uno: pies de dos dedos, pestañas largas, dos montañitas. ¿De quién es?
El niño lo sabe antes que todos: es de CAMILO, el camello, que está siempre detrás, y que lleva regalos toda la vida sin recibir ninguno.
Cada pista la «gana» otro por error (Toto: pies grandes; Lula: pestañas; Abu: su caparazón). Camilo no habla: resopla, y nadie le entiende.
Al final le dan su regalo (una corona) y dice su primera palabra: «¡Gracias!». Gancho del martes: «los reyes no caminan».
Canción: canciones/dequienes (cumbia con aire del desierto, 116 bpm), la adivinanza en tres pistas.
Escenarios: desierto (día y noche), plaza. Objetos: 3d/reyes.py (regalo39, etiquetas, bolsa39, corona39). Remolino: dict(mode="remolino").
"""
from eps_26_nuevo import A, CAM, CARA, G, GIRO, L, MU, ON, POSE, SFX, WALK, _cast, _vuela  # noqa: F401

ME, GA, BA, CA = "G:Melchor", "G:Gaspar", "G:Baltasar", "G:Camilo"
CC = "G:Camilo corona"
RS = "G:Rosaura"
C = "dequienes"

S34 = [
    # 0 · GANCHO: el remolino abre la bolsa de los Reyes
    ("desierto", ["🌪"], f"{ME} {GA} {BA} {CA}", [
        L(BA, "¡Cuidado! ¡Un REMOLINO!"),
        L("ALL", "¡AAAAAH!"),
        L(GA, "¡Los regalos! ¡Se vuelan los regalos!"),
        L(ME, "¡Atrápenlos! ¡Uno! ¡Dos! ¡Tres!"),
        L(CA, "¡Brrrum!"),
        L(GA, "¡Ja! ¡Camilo atrapó cuatro!"),
        L(ME, "¡Ay, no! ¡Falta UNO!")]),
    # 1 · cae en la cabeza de Toto (broma en tres tiempos: no lo encuentra)
    ("plaza", ["🎁"], "TOTO PIPO ZUMBI", [
        L("TOTO", "¡Uy! ¿Quién me tocó la cabeza?"),
        L("PIPO", "¡Toto! ¡Tienes un regalo!"),
        L("TOTO", "¿Dónde? ¿Aquí? ¡No!"),
        L("TOTO", "¿Aquí atrás? ¡Tampoco!"),
        L("ZUMBI", "¡Zzzarriba, Toto! ¡Arriba!"),
        L("TOTO", "¡Ayyy! ¡Lo encontré!")]),
    # 2 · llegan los Reyes
    ("plaza", ["👑"], f"TOTO PIPO LULA:happy {ME} {CA}", [
        L("TOTO", "¡Un regalo! ¡Es para MÍ!"),
        L(ME, "¡Alto! ¡Ese regalo se nos cayó!"),
        L("PIPO", "¡Los REYES MAGOS!"),
        L("LULA", "¡Y un camello de verdad!"),
        L(CA, "¡Brrrum!"),
        L("TOTO", "¿Y para quién es?"),
        L(ME, "¡Ay! ¡Se rompió la etiqueta!"),
        L("PIPO", "¡Aquí hay un pedacito!")]),
    # 3 · primera pista: los pies (el camello está ahí, a la vista)
    ("plaza", ["🐾"], f"PIPO TOTO ZUMBI {ME} {CA}", [
        L("PIPO", "¡Son dos pies! ¡Pies gigantes!"),
        L("TOTO", "¡Yo! ¡Mis pies son gigantes!"),
        L("ZUMBI", "Zzzno. Estos tienen dos dedos."),
        L("TOTO", "Uno… ¡Uy! ¡Yo no tengo dedos!"),
        L(CA, "¡Brrrum, brrrum!"),
        L("PIPO", "¿Tú sabes de quién es?")]),
    ("SONGCLIP", C, 1.95, 21.2, "ESCENAS_DEQUIENES"),
    # 5 · el remolino vuelve y el regalo baja por el tobogán
    ("plaza", ["🌪"], f"PIPO TOTO ZUMBI {GA}", [
        L(GA, "¡Yo lo cuido! ¡Aquí está seguro!"),
        L("ZUMBI", "¡Zzzay! ¡El remolino otra vez!"),
        L("PIPO", "¡Se subió al tobogán!"),
        L("PIPO", "¡Voy por él! ¡Yujuuu!"),
        L("TOTO", "¡Lo tengo! ¡No! ¡Sí! ¡NO!"),
        L(GA, "¡Se va volando al desierto!"),
        L("PIPO", "¡Vamos, amigos! ¡Hay que alcanzarlo!")]),
    # el zapato de la T-Rex (camino al desierto)
    ("valle_dinos", ["🦖"], f"{RS} {ME} {GA} PIPO TOTO", [
        L(ME, "¿Y este camino es seguro?"),
        L("TOTO", "¡Segurísimo! ¡Aquí vive mi amiga!"),
        L(RS, "¡ROOOAAAR!"),
        L(GA, "¡AAAH! ¡Un T-REX!"),
        L("PIPO", "¡Es Rosaura! ¡Es muy buena!"),
        L(RS, "¡Reyes! ¡Yo también dejé mi zapato!"),
        L(ME, "¡Madre mía! ¡Es más grande que yo!"),
        L(GA, "¡Ahí entran CIEN regalos!"),
        L(RS, "¡Ji, ji! ¡Con uno me alcanza!")]),
    # 6 · el desierto quema
    ("desierto", ["🥵"], f"TOTO PIPO LULA:happy ZUMBI {CA}", [
        L("TOTO", "¡Uf! ¡Ay! ¡Uf! ¡Quema, quema!"),
        L("PIPO", "¡La arena está calentita!"),
        L("LULA", "¡Yo les hago sombra!"),
        L("TOTO", "¡Sombra! ¡Espérame, sombra!"),
        L("ZUMBI", "¡Zzzja! ¡Lula se mueve!"),
        L("TOTO", "¡Uf! Me siento en esta piedra…"),
        L(CA, "¡BRRRUM!"),
        L("TOTO", "¡AAAH! ¡La piedra habla!")]),
    # 7 · las huellas que dan vueltas (broma en tres tiempos)
    ("desierto", ["👣"], f"PIPO TOTO ABU {BA} {CA}", [
        L("PIPO", "¡Miren! ¡Huellas de dos dedos!"),
        L("ABU", "¡Igualitas a las del dibujo!"),
        L(BA, "¡Síganme! ¡Detrás de las huellas!"),
        L("TOTO", "Esa palmera yo ya la vi…"),
        L(BA, "¡Más rápido! ¡Son huellas frescas!"),
        L("TOTO", "¡Otra vez la palmera!"),
        L("PIPO", "¡Estamos dando vueltas!"),
        L("ABU", "¡Son las huellas de… Camilo!"),
        L("TOTO", "¡Ja, ja! ¡Qué casualidad!")]),
    # 8 · espejismo
    ("desierto", ["🍕"], f"TOTO ZUMBI PIPO {GA}", [
        L("TOTO", "¡Una PIZZA gigante!"),
        L("PIPO", "¿Una pizza en el desierto?"),
        L("TOTO", "¡Es mía! ¡Allá voooy!"),
        L("ALL", "¡TOTO, NO!"),
        L("TOTO", "¡Ptú, ptú! ¡Sabe a arena!"),
        L(GA, "¡Ja, ja! ¡Era un espejismo!"),
        L("ZUMBI", "¿Y eso celeste? ¿También?"),
        L("PIPO", "¡No! ¡Es el REGALO!")]),
    # el regalo que camina (Toto en la bolsa)
    ("desierto", ["🎒"], f"PIPO {BA} ZUMBI TOTO ABU", [
        L("PIPO", "¡Corramos! Un momento… ¿y Toto?"),
        L("ZUMBI", "¡Zzzuy! ¡La bolsa se mueve!"),
        L(BA, "¿Un regalo con pies naranjas?"),
        L("TOTO", "¡Shhh! ¡Soy un regalo!"),
        L("ABU", "¿Y para quién es este regalo?"),
        L("TOTO", "¡Para mí! ¡Soy un regalo para mí!"),
        L(BA, "¡Afuera, regalo redondo!"),
        L("TOTO", "¡Yujuuu! ¡Plop!")]),
    # 9 · el regalo en medio del agua
    ("desierto", ["💧"], f"PIPO TOTO ZUMBI LULA:calm {CA}", [
        L("PIPO", "¡Está en el medio del agua!"),
        L("ZUMBI", "¡Yo lo levanto! ¡Zzz… zzzay!"),
        L("ZUMBI", "¡Pesa mucho! ¡Zzzplash!"),
        L("TOTO", "¡Yo soplo! ¡FUUUUU!"),
        L("PIPO", "¡Toto! ¡Se va más lejos!"),
        L("LULA", "¿Y si alguien se toma el agua?"),
        L("TOTO", "¿TODA? ¡Ja, ja! ¿Quién puede?"),
        L(CA, "¡SLUUUUUURP!")]),
    # 10 · se la tomó toda: segunda pista
    ("desierto", ["😮"], f"{CA} PIPO TOTO LULA:happy", [
        L("ALL", "¡SE LA TOMÓ TODA!"),
        L("TOTO", "¡Parece un globo con patas!"),
        L(CA, "¡Brrrup!"),
        L("TOTO", "¡Uy, uy, uy! ¡Me bañó!"),
        L("PIPO", "¡Aquí está el regalo!"),
        L("LULA", "¡Y otro pedacito de etiqueta!"),
        L("PIPO", "¡Un ojo con pestañas largas!")]),
    # 11 · ¿pestañas largas? ¡soy yo!
    ("desierto", ["👁"], f"LULA:happy ABU PIPO TOTO {CA}", [
        L("LULA", "¡Pestañas largas! ¡Soy YO!"),
        L("TOTO", "¡Oh! ¡El regalo es de Lula!"),
        L("PIPO", "¿Y tus pies gigantes, Lula?"),
        L("LULA", "¿Pies? ¡Uy! ¡No tengo pies!"),
        L("ABU", "Pies grandes… y pestañas largas…"),
        L(CA, "¡Brrrum! ¡Brrrum!"),
        L("TOTO", "¡Ahora no, Camilo! ¡Estamos pensando!")]),
    # ¡está detrás!
    ("desierto", ["👀"], f"PIPO TOTO ZUMBI {CA}", [
        L("PIPO", "¿Dónde estará ese amigo misterioso?"),
        L("TOTO", "¿Lo ves tú? ¡Grita dónde!"),
        L("TOTO", "¿Detrás? ¡A ver!"),
        L("TOTO", "Aquí no hay nadie."),
        L("ZUMBI", "¿Detrás otra vez? ¡Zzza ver!"),
        L("ZUMBI", "¡Zzznada! Solo está Camilo."),
        L("PIPO", "¡Qué misterio tan difícil!"),
        L(CA, "Brrrum…")]),
    ("SONGCLIP", C, 22.6, 41.35, "ESCENAS_DEQUIENES"),
    # 13 · tormenta de arena: solo Camilo ve
    ("desierto", ["💨"], f"{ME} PIPO TOTO ZUMBI {CA}", [
        L(ME, "¡Viene mucha arena! ¡Cierren los ojos!"),
        L("TOTO", "¡No veo nada! ¿Quién me toca?"),
        L("ZUMBI", "¡Zzzyo! ¡Yo tampoco veo!"),
        L("PIPO", "¡Camilo sí puede ver!"),
        L("PIPO", "¡Su pestaña larga tapa la arena!"),
        L(ME, "¡En fila! ¡Sigan a Camilo!"),
        L("ALL", "¡Plaf, plaf! ¡Plaf, plaf!"),
        L("TOTO", "¡Uf! ¡Gracias, Camilo!")]),
    # la serpiente que era una soga
    ("desierto", ["🐍"], f"TOTO ZUMBI {GA} PIPO {CA}", [
        L("TOTO", "¡Quietos! ¡Una SERPIENTE!"),
        L(GA, "¡AAAH! ¡Súbanme a algo!"),
        L("ZUMBI", "¡Zzzay! ¡Se está moviendo!"),
        L("PIPO", "Yo no tengo miedo. ¡Voy!"),
        L("PIPO", "¡La tengo! ¡Jalo, jalo, jalo!"),
        L(CA, "¡BRRRUM!"),
        L("PIPO", "¡Ja, ja! ¡Es la soga de Camilo!"),
        L(GA, "Yo… yo ya lo sabía.")]),
    # 14 · la duna resbalosa: tres intentos
    ("desierto", ["⛰"], f"PIPO TOTO ABU ZUMBI {BA}", [
        L("ZUMBI", "¡Zzzallá arriba! ¡El regalo!"),
        L(BA, "¡Yo subo! ¡Soy muy fuerte!"),
        L(BA, "¡Uooooh! ¡Resbala, resbala!"),
        L("PIPO", "¡Ahora yo! ¡Corriendo!"),
        L("PIPO", "¡Aaaah! ¡Yujuuu!"),
        L("TOTO", "¡Yo tengo una idea redonda!"),
        L("ABU", "¿Rodar para ARRIBA, Toto?"),
        L("TOTO", "¡Uy, uy, uyuyuyuy!"),
        L("ALL", "¡CUIDADOOO!")]),
    # 15 · los tira a todos como bolos y el regalo baja solo
    ("desierto", ["🎳"], f"TOTO PIPO ABU {BA} {ME}", [
        L("ALL", "¡PUUUUM!"),
        L(ME, "¡Nos tiró como a bolos!"),
        L("TOTO", "¡Perdón! ¡Soy muy redondo!"),
        L("PIPO", "¡Miren! ¡El regalo baja solito!"),
        L("ABU", "¡Lo tengo! ¡Y el último pedacito!"),
        L("PIPO", "¡Dos montañitas juntas!"),
        L("TOTO", "¿Montañitas? ¡A buscarlas!")]),
    # 16 · las dos montañitas se mueven
    ("desierto", ["🐫"], f"PIPO TOTO ZUMBI ABU {CA}", [
        L("ABU", "¿Mi caparazón? No. ¡Es UNA sola!"),
        L("TOTO", "¡Allá! ¡Dos montañitas!"),
        L("ZUMBI", "¡Zzzí! ¡Qué peluditas!"),
        L("TOTO", "¡Llegué a la cima!"),
        L("PIPO", "Toto… la montaña se mueve."),
        L("TOTO", "¡Uy, uy, uy! ¡TERREMOTO!"),
        L(CA, "¡Brrruuum!"),
        L("TOTO", "¡Otra vez tú, Camilo!")]),
    ("SONGCLIP", C, 53.75, 64.2, "ESCENAS_DEQUIENES"),
    # el frío de la noche: la manta con patas
    ("desierto_noche", ["🥶"], f"TOTO PIPO ZUMBI ABU {CA}", [
        L("TOTO", "¡Brrr! ¡Ahora hace frío!"),
        L("PIPO", "¡Se fue el sol! ¡Tiemblo!"),
        L("ZUMBI", "¡Zzz… zzz… zzzhelada!"),
        L(CA, "¡Brrrum!"),
        L("ABU", "¡Miren! ¡Camilo nos da calorcito!"),
        L("TOTO", "¡Una manta con cuatro patas!"),
        L("PIPO", "¡Qué bueno eres, Camilo!")]),
    # 18 · cae la noche: Camilo está triste
    ("desierto_noche", ["🌟"], f"{ME} {GA} {BA} PIPO {CA}", [
        L(ME, "¡Salió la estrella! ¡Hay que repartir!"),
        L(GA, "¡Este es para Sofi!"),
        L(BA, "¡Y este es para Mateo!"),
        L(GA, "¡Carga, Camilo! ¡Más! ¡Uno más!"),
        L(CA, "Brrrum…"),
        L("PIPO", "¿Camilo? ¿Estás llorando?")]),
    # 19 · ¿y quién le lleva un regalo a él?
    ("desierto_noche", ["💧"], f"PIPO LULA:calm {ME} {GA} {BA} {CA}", [
        L("PIPO", "¿Qué le pasa a Camilo?"),
        L(ME, "No sé. Siempre lleva los regalos."),
        L("LULA", "¿Y a él quién le lleva uno?"),
        L(GA, "Pues… ehhh…"),
        L(BA, "Nadie. ¡NADIE!"),
        L(ME, "¡Ay, Camilo! ¡Nunca lo pensamos!")]),
    # tres intentos de alegrarlo
    ("desierto_noche", ["🤡"], f"TOTO ZUMBI {BA} PIPO {CA}", [
        L("TOTO", "¡Yo lo hago reír! ¡Mira, Camilo!"),
        L("TOTO", "¡Blublublublú!"),
        L(CA, "Brrrum…"),
        L("ZUMBI", "¡Cosquillas! ¡Zzzqui, qui, qui!"),
        L(CA, "¡Ah… ah… ACHÍÍÍS!"),
        L("ZUMBI", "¡Zzzuuuy! ¡Volé!"),
        L(BA, "¡Pasto! ¡Pasto fresquito!"),
        L(CA, "Brrrum…"),
        L("PIPO", "No quiere pasto. ¡Quiere un regalo!")]),
    # 20 · se juntan las tres pistas
    ("desierto_noche", ["🧩"], f"PIPO TOTO ZUMBI ABU {CA}", [
        L("PIPO", "¡Esperen! ¡Junten los pedacitos!"),
        L("ZUMBI", "¡Zzzuno! ¡Pies de dos dedos!"),
        L("ABU", "¡Dos! ¡Pestañas bien largas!"),
        L("TOTO", "¡Tres! ¡Dos montañitas!"),
        L("PIPO", "¿Tú ya sabes quién es?"),
        L("PIPO", "¡Grítalo fuerte!")]),
    ("SONGCLIP", C, 68.2, 84.75, "ESCENAS_DEQUIENES"),
    # 22 · ¡el remolino, por última vez!
    ("desierto_noche", ["🌪"], f"PIPO TOTO ZUMBI LULA:angry {CA}", [
        L("TOTO", "¡El regalo es de CAMILO!"),
        L("PIPO", "¡Toma, Camilo! ¡Es para…"),
        L("ALL", "¡EL REMOLINO!"),
        L("ZUMBI", "¡Zzzno! ¡Lo dejó en la palmera!"),
        L("LULA", "¡Basta, remolino! ¡A dormir!"),
        L("LULA", "¡Lluvia, lluvia, lluvia!"),
        L("PIPO", "¡Bravo, Lula! ¡Se apagó!")]),
    # 23 · ahora lo ayudan a él: la torre
    ("desierto_noche", ["🤝"], f"{BA} TOTO PIPO ZUMBI {GA} {CA}", [
        L("PIPO", "¡Camilo siempre nos ayudó!"),
        L("PIPO", "¡Ahora lo ayudamos a él!"),
        L(BA, "¡Yo sacudo la palmera!"),
        L("TOTO", "¡Auch! ¡Un coco! ¡Auch! ¡Otro!"),
        L(GA, "¡Más fuerte! ¡Ya casi!"),
        L("ALL", "¡Uno… dos… y… TRES!"),
        L("ZUMBI", "¡Zzzlo tengo! ¡Lo tengo!")]),
    # 24 · para TI
    ("desierto_noche", ["🎁"], f"PIPO {ME} {CA} TOTO LULA:happy", [
        L("PIPO", "Camilo… esto es tuyo."),
        L(CA, "¿Brrrum?"),
        L("PIPO", "No es para llevar. ¡Es para TI!"),
        L("TOTO", "¡Ábrelo! ¡Ábrelo! ¡Ábrelo!")]),
    # cajas adentro de cajas
    ("desierto_noche", ["📦"], f"{CA} PIPO TOTO {ME} ZUMBI", [
        L("ALL", "¡OOOOH!"),
        L("TOTO", "¿Otra caja?"),
        L("PIPO", "¡Una caja adentro de la caja!"),
        L("ZUMBI", "¡Zzzábrela! ¡Zzzrápido!"),
        L("TOTO", "¿OTRA caja? ¡Más chiquita!"),
        L(CA, "¡Brrrum, brrrum!"),
        L("PIPO", "¡Abran con nosotros! ¡Uno… dos… TRES!"),
        L("ALL", "¡GUAAAU!"),
        L(ME, "¡Una corona de rey!")]),
    # 25 · la primera palabra
    ("desierto_noche", ["👑"], f"{CC} PIPO {ME} {GA} {BA} TOTO", [
        L(ME, "¡Camilo, el cuarto Rey Mago!"),
        L(CC, "Gra… gra… gra…"),
        L("TOTO", "¿Se atragantó con el agua?"),
        L(CC, "¡GRACIAS!"),
        L("ALL", "¡CAMILO HABLA!"),
        L("PIPO", "¡Un abrazo para Camilo!")]),
    ("SONGCLIP", C, 76.45, 87.6, "ESCENAS_DEQUIENES_FIN"),
    # 27 · hoy la bolsa la llevan los Reyes
    ("desierto_noche", ["😅"], f"{CC} {ME} {BA} PIPO TOTO ABU", [
        L(BA, "¡Uf! ¡Cómo pesa esta bolsa!"),
        L(ME, "¡Hoy la llevamos nosotros!"),
        L("PIPO", "¡Dilo con nosotros! ¡Un, dos, tres…"),
        L("ALL", "¡A descubrir otra vez!"),
        L(ME, "¡Vamos, Camilo! ¡A caminar!"),
        L(CC, "¡No! ¡Los reyes no caminan!"),
        L("ALL", "¿QUÉÉÉ?"),
        L("PIPO", "¡Suscríbanse para otra aventura!")]),
]

STAGE34 = {}

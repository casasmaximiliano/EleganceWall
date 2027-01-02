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
CC = CA  # con la corona puesta: POSE(CC, "Camilo corona", …)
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
    # el paseo en camello (Toto al revés)
    ("desierto", ["🐫"], f"{CA} TOTO PIPO ZUMBI {GA}", [
        L(GA, "¡Súbanse a Camilo! ¡Es más rápido!"),
        L("TOTO", "¡Yo primero! ¡Hoooop!"),
        L("PIPO", "¡Te caíste del otro lado!"),
        L("TOTO", "¡Otra vez! ¡Hoooop!"),
        L("TOTO", "¡Listo! ¿Y dónde está la cabeza?"),
        L("PIPO", "¡Estás sentado al revés, Toto!"),
        L("ZUMBI", "¡Zzzagárrate! ¡Arranca!"),
        L(CA, "¡Brrruuum!"),
        L("TOTO", "¡UUUY! ¡Voy para atraaaás!")]),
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
    ("noche_desierto", ["🥶"], f"TOTO PIPO ZUMBI ABU {CA}", [
        L("TOTO", "¡Brrr! ¡Ahora hace frío!"),
        L("PIPO", "¡Se fue el sol! ¡Tiemblo!"),
        L("ZUMBI", "¡Zzz… zzz… zzzhelada!"),
        L(CA, "¡Brrrum!"),
        L("ABU", "¡Miren! ¡Camilo nos da calorcito!"),
        L("TOTO", "¡Una manta con cuatro patas!"),
        L("PIPO", "¡Qué bueno eres, Camilo!")]),
    # a contar regalos
    ("noche_desierto", ["🔢"], f"{BA} PIPO TOTO {GA} ZUMBI", [
        L(BA, "¡A contar los regalos! ¡Ayúdanos!"),
        L("ALL", "¡Uno! ¡Dos! ¡Tres! ¡Cuatro!"),
        L("TOTO", "¡Y cinco!"),
        L(GA, "¿Cinco? ¡Ese tiene pies naranjas!"),
        L("PIPO", "¡Toto! ¡Tú no eres un regalo!"),
        L("TOTO", "¡Uy! ¿Ni un poquito?"),
        L(BA, "¡Ja, ja! ¡Un poquito, sí!")]),
    # 18 · cae la noche: Camilo está triste
    ("noche_desierto", ["🌟"], f"{ME} {GA} {BA} PIPO {CA}", [
        L(ME, "¡Salió la estrella! ¡Hay que repartir!"),
        L(GA, "¡Este es para Sofi!"),
        L(BA, "¡Y este es para Mateo!"),
        L(GA, "¡Carga, Camilo! ¡Más! ¡Uno más!"),
        L(CA, "Brrrum…"),
        L("PIPO", "¿Camilo? ¿Estás llorando?")]),
    # 19 · ¿y quién le lleva un regalo a él?
    ("noche_desierto", ["💧"], f"PIPO LULA:calm {ME} {GA} {BA} {CA}", [
        L("PIPO", "¿Qué le pasa a Camilo?"),
        L(ME, "No sé. Siempre lleva los regalos."),
        L("LULA", "¿Y a él quién le lleva uno?"),
        L(GA, "Pues… ehhh…"),
        L(BA, "Nadie. ¡NADIE!"),
        L(ME, "¡Ay, Camilo! ¡Nunca lo pensamos!")]),
    # tres intentos de alegrarlo
    ("noche_desierto", ["🤡"], f"TOTO ZUMBI {BA} PIPO {CA}", [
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
    ("noche_desierto", ["🧩"], f"PIPO TOTO ZUMBI ABU {CA}", [
        L("PIPO", "¡Esperen! ¡Junten los pedacitos!"),
        L("ZUMBI", "¡Zzzuno! ¡Pies de dos dedos!"),
        L("ABU", "¡Dos! ¡Pestañas bien largas!"),
        L("TOTO", "¡Tres! ¡Dos montañitas!"),
        L("PIPO", "¿Tú ya sabes quién es?"),
        L("PIPO", "¡Grítalo fuerte!")]),
    ("SONGCLIP", C, 68.2, 84.75, "ESCENAS_DEQUIENES"),
    # 22 · ¡el remolino, por última vez!
    ("noche_desierto", ["🌪"], f"PIPO TOTO ZUMBI LULA:angry {CA}", [
        L("TOTO", "¡El regalo es de CAMILO!"),
        L("PIPO", "¡Toma, Camilo! ¡Es para…"),
        L("ALL", "¡EL REMOLINO!"),
        L("ZUMBI", "¡Zzzno! ¡Lo dejó en la palmera!"),
        L("LULA", "¡Basta, remolino! ¡A dormir!"),
        L("LULA", "¡Lluvia, lluvia, lluvia!"),
        L("PIPO", "¡Bravo, Lula! ¡Se apagó!")]),
    # 23 · ahora lo ayudan a él: la torre
    ("noche_desierto", ["🤝"], f"{BA} TOTO PIPO ZUMBI {GA} {CA}", [
        L("PIPO", "¡Camilo siempre nos ayudó!"),
        L("PIPO", "¡Ahora lo ayudamos a él!"),
        L(BA, "¡Yo sacudo la palmera!"),
        L("TOTO", "¡Auch! ¡Un coco! ¡Auch! ¡Otro!"),
        L(GA, "¡Más fuerte! ¡Ya casi!"),
        L("ALL", "¡Uno… dos… y… TRES!"),
        L("ZUMBI", "¡Zzzlo tengo! ¡Lo tengo!")]),
    # 24 · para TI
    ("noche_desierto", ["🎁"], f"PIPO {ME} {CA} TOTO LULA:happy", [
        L("PIPO", "Camilo… esto es tuyo."),
        L(CA, "¿Brrrum?"),
        L("PIPO", "No es para llevar. ¡Es para TI!"),
        L("TOTO", "¡Ábrelo! ¡Ábrelo! ¡Ábrelo!")]),
    # cajas adentro de cajas
    ("noche_desierto", ["📦"], f"{CA} PIPO TOTO {ME} ZUMBI", [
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
    ("noche_desierto", ["👑"], f"{CC} PIPO {ME} {GA} {BA} TOTO", [
        L(ME, "¡Camilo, el cuarto Rey Mago!"),
        L(CC, "Gra… gra… gra…"),
        L("TOTO", "¿Se atragantó con el agua?"),
        L(CC, "¡GRACIAS!"),
        L("ALL", "¡CAMILO HABLA!"),
        L("PIPO", "¡Un abrazo para Camilo!")]),
    ("SONGCLIP", C, 76.45, 87.6, "ESCENAS_DEQUIENES_FIN"),
    # 27 · hoy la bolsa la llevan los Reyes
    ("noche_desierto", ["😅"], f"{CC} {ME} {BA} PIPO TOTO ABU", [
        L(BA, "¡Uf! ¡Cómo pesa esta bolsa!"),
        L(ME, "¡Hoy la llevamos nosotros!"),
        L("PIPO", "¡Dilo con nosotros! ¡Un, dos, tres…"),
        L("ALL", "¡A descubrir otra vez!"),
        L(ME, "¡Vamos, Camilo! ¡A caminar!"),
        L(CC, "¡No! ¡Los reyes no caminan!"),
        L("ALL", "¿QUÉÉÉ?"),
        L("PIPO", "¡Suscríbanse para otra aventura!")]),
]

# --- puesta en escena -------------------------------------------------------------------------------------------------
from juegos import tob_perfil, tob_pt  # noqa: E402

_T = lambda t: [MU, dict(mode="theme", name=t)]  # noqa: E731
_P, _D, _N, _V = _T("plaza"), _T("desierto"), _T("noche_desierto"), _T("valle_dinos")
AB = lambda v, *f, **k: [CAM(v, i, fija=True, abierto=True, **k) for i in f]  # noqa: E731
CER = lambda w, *f, z=1.6, v="general": [CAM(v, i, fija=True, abierto=True, sigue=w, zoom=z) for i in f]  # noqa: E731
GR = lambda x, z, *f, v="general": [CAM(v, i, fija=True, abierto=True, punto=(x, -1.4, 1.0), zoom=z) for i in f]  # noqa: E731  (al grupo)
CORRE = lambda w, a, f, **k: WALK(w, a, f, correr=True, **k)  # noqa: E731
VUELA = lambda w, a, f, z=1.2, **k: WALK(w, a, f, alto=z, libre=True, **k)  # noqa: E731
TODOS = lambda que, f, *ws, **k: [A(w, que, f, **k) for w in ws]  # noqa: E731
CARAS = lambda emo, a, b, *ws: [CARA(w, emo, a, b) for w in ws]  # noqa: E731
REM = lambda pts, a, b=None, **k: dict(mode="remolino", pts=pts, frm=a, hasta=a if b is None else b, **k)  # noqa: E731
ARENA = lambda a, b, fuerza=1.0: dict(mode="tormenta", frm=a, hasta=b, fuerza=fuerza)  # noqa: E731
REG = lambda at, a, b=None, alto=0.9, **k: G("regalo39", at, alto, a, b, solido=False, mostrar=True, **k)  # noqa: E731
FICHA = lambda que, a, b=None, x=0.905, y=0.17, size=0.25, **k: dict(sp=f"etiqueta39_{que}", em="•", mode="ficha", x=x, y=y, size=size, frm=a, hasta=a if b is None else b, **k)  # noqa: E731  (fija en la pantalla)
RASTRO = lambda pts, a=0, b=99, alto=1.0: dict(mode="rastro", pts=pts, frm=a, hasta=b, alto=alto)  # noqa: E731


def LLEVA(who, a, b=None, sp="regalo39", **k):
    """Alguien tiene el regalo: en los brazos o arriba de la cabeza."""
    at, w = dict(PIPO=((0.0, 0.66), 0.46), TOTO=((0.0, 0.05), 0.40), ZUMBI=((0.0, 1.02), 0.5), ABU=((0.0, 0.05), 0.3), LULA=((0.0, 0.08), 0.3)).get(who, ((0.0, 0.66), 0.34))
    return ON(sp, who, a, a if b is None else b, **{"at": at, "w": w, "mano": False, "detras": False, "fijo": True, "adelante": who not in ("TOTO", "ZUMBI", "ABU", "LULA"), **k})


def AIRE(sp, a, pts, n=1, size=0.10, **k):
    return _vuela(sp, a, [dict(obj=p) for p in pts], n, size, **k)


BOLSA = lambda who, a, b: ON("bolsa39", who, a, b, at=(0.17, 0.25), w=0.46, mano=False, fijo=True)  # noqa: E731  (en el lomo de Camilo)
_cajas = ("gift_blue", "gift_green", "gift_yellow", "gift")

STAGE34 = {
    # ¡el remolino!
    1: [*_D, *GR(0, 1.1, 0, 1), *AB("general", 2), *GR(0.2, 1.3, 3), *CER(CA, 4, z=1.5), *GR(0.5, 1.3, 5), *CER(ME, 6, z=1.9),
        *_cast((ME, (-3.6, 0.0)), (GA, (-1.6, -0.3)), (BA, (3.4, -0.2)), (CA, (1.0, 0.7))),
        G("bolsa39", (-0.2, -1.2), 1.5, 0, 1, solido=False, mostrar=True), G("bolsa39_vacia", (-0.2, -1.2), 0.7, 2, 6, solido=False, mostrar=True),
        REM([(8.5, 3.0), (3.0, 2.6)], 0, sale=0), REM([(3.0, 2.6), (-0.2, 0.9)], 1, sale=0), REM([(-0.2, 0.9), (-2.0, 3.0), (-7.0, 6.0)], 2, 3, sale=0), SFX("viento_golpe", 0), SFX("whoosh3", 1),
        *CARAS("sorpresa", 0, 2, ME, GA, BA), A(BA, "senalar", 0, hacia="derecha"), *TODOS("saltar_alto", 1, ME, GA, BA), A(CA, "temblar", 1), A(CA, "girar", 2),
        *[AIRE(g, 2, [(-0.2, -1.2, 0.8), (-2.4 + 1.9 * i, 1.0, 3.0), (-4.0 + 2.8 * i, 1.4, 3.6 + 0.5 * (i % 2))], 1, 0.075, gira=260) for i, g in enumerate(_cajas)],
        AIRE("regalo39", 2, [(-0.2, -1.2, 0.8), (1.0, 2.0, 3.6), (4.0, 6.0, 6.5)], 1, 0.085, gira=300), A(GA, "brazos_arriba", 2), A(GA, "saltitos", 2),
        CORRE(ME, (-3.4, -0.3), 3), *TODOS("brazos_arriba", 3, ME, GA, BA), *TODOS("saltar_alto", 3, ME, GA, BA), *CARAS("sorpresa", 3, 3, ME, GA, BA),
        # uno, dos, tres: cada regalo rebota en una corona y cae sobre Camilo (nadie atrapa nada)
        *[AIRE(g, 3, [de, (x, -0.2, 2.1), ((x + 1.0) / 2, 0.3, 3.7), (1.0, 0.7, 2.7 + 0.2 * i)], 1, 0.075, gira=260) for i, (g, de, x) in enumerate((("gift_blue", (-4.0, 1.4, 3.6), -3.4), ("gift_green", (-1.2, 1.4, 4.1), -1.6), ("gift", (4.4, 1.4, 4.1), 3.4)))],
        AIRE("gift_yellow", 3, [(1.6, 1.4, 3.6), (1.3, 1.0, 4.2), (1.0, 0.7, 3.0)], 1, 0.075, gira=260), SFX("plop", 3), SFX("plop2", 3, at="mitad"), SFX("plop3", 3, at="fin"),
        *[ON(g, CA, 4, 5, at=(0.0, y), w=0.26, mano=False, detras=False, fijo=True, tambalea=3.0) for g, y in (("gift_blue", 0.08), ("gift_green", -0.10), ("gift_yellow", -0.28), ("gift", -0.46))],
        SFX("camello", 4), A(CA, "saltar_alto", 4), A(GA, "carcajada", 5), CARA(GA, "risa", 5), A(ME, "pensar", 6), CARA(ME, "miedo", 6), *CARAS("sorpresa", 6, 6, GA, BA, CA), A(GA, "girar", 6), SFX("suspenso", 6)],
    # ¿dónde? ¿dónde?
    2: [*_P, *GR(0, 1.25, 0), *CER("TOTO", 1, 3, z=1.5), *GR(-1.0, 1.25, 2), *GR(0.6, 1.4, 4), *CER("TOTO", 5, z=1.7), *_cast(("TOTO", (-0.2, -0.3)), ("PIPO", (-2.6, 0.0)), ("ZUMBI", (2.2, 0.2))),
        A("TOTO", "saltitos", 0), LLEVA("TOTO", 0, 5), SFX("pum", 0), CARA("TOTO", "sorpresa", 0), A("PIPO", "senalar", 1, hacia="TOTO"), CARA("PIPO", "sorpresa", 1),
        A("TOTO", "girar", 2), SFX("duda", 2), A("TOTO", "mirar_abajo", 3), A("TOTO", "girar", 3, delay=0.7), SFX("whoosh", 3), A("ZUMBI", "girar", 4), A("TOTO", "mirar_arriba", 4), VUELA("ZUMBI", (1.5, 0.0), 4, 1.2),
        A("TOTO", "saltar_alto", 5), CARA("TOTO", "risa", 5), SFX("tada", 5)],
    # ¡los Reyes Magos!
    3: [*_P, *CER("TOTO", 0, z=1.5), *GR(1.6, 1.2, 1), *CER("PIPO", 2, z=1.7), *CER(CA, 3, 4, z=1.4), *CER("TOTO", 5, z=1.6), *CER(ME, 6, z=1.6), *GR(-1.5, 1.35, 7),
        *_cast(("TOTO", (-1.2, -0.4)), ("PIPO", (-3.0, 0.0)), ("LULA", (-4.6, 1.2)), (ME, (5.0, 0.2)), (CA, (7.2, 1.0))), LLEVA("TOTO", 0, 6), A("TOTO", "saltitos", 0), CARA("TOTO", "risa", 0),
        CORRE(ME, (2.3, -0.1), 1), WALK(CA, (5.0, 0.9), 1), A(ME, "alcanzar", 1), SFX("trompeta", 2), A("PIPO", "saltar_alto", 2), CARA("PIPO", "sorpresa", 2), A("LULA", "senalar", 3, hacia=CA), SFX("camello", 4), A(CA, "decir_si", 4), A(CA, "saltitos", 4),
        A("TOTO", "pensar", 5), FICHA("pies", 6, 7), SFX("papel", 6), A(ME, "pensar", 6), CARA(ME, "triste", 6), LLEVA(ME, 7), A("PIPO", "senalar", 7, hacia="cielo"), A("PIPO", "saltitos", 7), SFX("ding", 7)],
    # dos pies gigantes
    4: [*_P, *GR(-1.0, 1.4, 0), *CER("TOTO", 1, 3, z=1.6), *GR(0.6, 1.35, 2), *CER(CA, 4, z=1.35), *GR(1.6, 1.3, 5), FICHA("pies", 0, 5), *_cast(("PIPO", (-2.4, -0.2)), ("TOTO", (-0.4, -0.4)), ("ZUMBI", (1.4, 0.2)), (ME, (-5.0, 0.4)), (CA, (3.8, 0.6))),
        A("PIPO", "senalar", 0, hacia="cielo"), A("TOTO", "saltar_alto", 1), SFX("paso_gigante", 1), SFX("paso_gigante", 1, at="mitad"), CARA("TOTO", "risa", 1), A("ZUMBI", "decir_no", 2), A("TOTO", "mirar_abajo", 3), CARA("TOTO", "sorpresa", 3), SFX("error", 3),
        SFX("camello2", 4), A(CA, "saltitos", 4), A(CA, "mirar_abajo", 4), A("PIPO", "mirar_camara", 5), A(CA, "decir_si", 5)],
    # el remolino se lleva el regalo por el tobogán
    6: [*_P, *CER(GA, 0, z=1.5), *GR(0.5, 1.15, 1), *AB("tobogan", 2, 3), *GR(0, 1.25, 4), *GR(1, 1.1, 5), *GR(-0.6, 1.3, 6), *_cast((GA, (0.2, -0.3)), ("PIPO", (-2.4, 0.0)), ("TOTO", (2.4, -0.1)), ("ZUMBI", (4.0, 0.4))),
        LLEVA(GA, 0, 0), A(GA, "abrazar", 0), REM([(7.0, 2.4), (1.6, 1.2)], 1, sale=0), SFX("viento_golpe", 1), CARA(GA, "sorpresa", 1, 2), A("ZUMBI", "senalar", 1, hacia="derecha"), AIRE("regalo39", 1, [(0.2, -0.6, 1.2), (0.8, 0.6, 2.4), (1.6, 1.2, 2.2)], 1, 0.09, gira=200, demora=0.3),
        A("PIPO", "senalar", 2, hacia="izquierda"), CORRE("PIPO", (-3.6, 1.2), 3), A("PIPO", "brazos_arriba", 3), SFX("deslizar", 3), CARA("PIPO", "risa", 3), AIRE("regalo39", 2, [(*tob_pt(-0.6), tob_perfil(0) + 0.4), (*tob_pt(0.6), tob_perfil(0.6) + 0.4)], 1, 0.07, gira=40),
        AIRE("regalo39", 4, [(1.0, -0.4, 2.6), (1.6, -0.4, 1.9), (2.1, -0.4, 2.7), (2.7, -0.4, 1.9), (3.1, -0.3, 2.9), (4.4, 0.6, 3.8)], 1, 0.09, gira=40), A("TOTO", "saltar_alto", 4), A("TOTO", "saltitos", 4, delay=0.8), SFX("boing", 4), SFX("boing2", 4, at="mitad"), SFX("boing3", 4, at="fin"), CARA("TOTO", "miedo", 4),
        REM([(3.6, 1.6), (9.0, 6.0)], 5, sale=0), AIRE("regalo39", 5, [(3.6, 1.6, 2.6), (6.0, 4.0, 3.4), (9.0, 6.0, 4.4)], 1, 0.085, gira=300), A(GA, "senalar", 5, hacia="derecha"), *TODOS("saltar_alto", 6, "TOTO", "ZUMBI"), CORRE("PIPO", (-1.5, -0.3), 6), SFX("whoosh", 6)],
    # el zapato de Rosaura
    7: [*_V, *GR(-1.2, 1.3, 0), *CER("TOTO", 1, z=1.6), *AB("general", 2, 5, 8), *CER(GA, 3, 7, z=1.6), *CER("PIPO", 4, z=1.6), *GR(-0.5, 1.2, 6), *_cast((RS, (4.6, 2.4)), (ME, (-3.4, 0.0)), (GA, (-1.6, -0.2)), ("PIPO", (1.4, -0.4)), ("TOTO", (-5.2, 0.2))),
        WALK(ME, (-2.9, -0.1), 0), A("TOTO", "decir_si", 1), POSE(RS, "Rosaura rugido", 2), SFX("rugido", 2), dict(mode="rafaga", who=RS, frm=2, lado=-1), *TODOS("saltar_alto", 3, GA, ME), *CARAS("miedo", 3, 3, GA, ME), A(GA, "temblar", 3), A("PIPO", "decir_no", 4), CARA("PIPO", "risa", 4),
        G("zapato39", (0.2, -0.4), 2.1, 5, 8, mostrar=True, solido=False, magia=True), SFX("pum", 5), WALK(ME, (-1.6, -0.2), 6), A(ME, "mirar_arriba", 6), CARA(ME, "sorpresa", 6), A(GA, "brazos_arriba", 7), A(RS, "saltitos", 8), SFX("paso_gigante", 8), *CARAS("risa", 8, 8, "PIPO", "TOTO")],
    # la arena quema
    8: [*_D, *CER("TOTO", 0, 5, z=1.6), *GR(-0.8, 1.3, 1), *GR(0, 1.25, 2, 3), *CER("ZUMBI", 4, z=1.5), *CER(CA, 6, z=1.4), *GR(1.6, 1.3, 7), *_cast(("TOTO", (-1.0, -0.4)), ("PIPO", (-3.0, 0.0)), ("LULA", (0.6, 1.0)), ("ZUMBI", (-4.6, 0.6)), (CA, (3.4, 0.4))), POSE(CA, "Camilo echado", 0, 6),
        A("TOTO", "saltitos", 0), A("TOTO", "saltar_alto", 0, delay=1.0), CARA("TOTO", "miedo", 0), SFX("boing", 0), SFX("boing2", 0, at="mitad"), A("PIPO", "saltitos", 1), VUELA("LULA", (-1.0, 0.3), 2, 2.0), CARA("TOTO", "risa", 2), VUELA("LULA", (1.2, 0.3), 3, 2.0), CORRE("TOTO", (1.0, -0.4), 3),
        A("ZUMBI", "girar", 4), CARA("ZUMBI", "risa", 4), WALK("TOTO", (2.0, -0.3), 5), A("TOTO", "cansado", 5), CARA("TOTO", "verguenza", 5), SFX("camello2", 6), A("TOTO", "saltar_alto", 6), CARA("TOTO", "sorpresa", 6, 7), CORRE("TOTO", (-0.4, -0.6), 7), A(CA, "saltitos", 7), SFX("boing3", 7)],
    # las huellas en redondo: la palmera vuelve tres veces
    9: [*_D, *GR(-1, 1.4, 0), *CER("ABU", 1, z=1.6), *AB("general", 2, 4, 6), *CER("TOTO", 3, 5, 8, z=1.5), *GR(1.4, 1.3, 7), FICHA("pies", 0, 1, x=0.11), RASTRO([(-5.0, -2.0), (-0.4, -1.5), (3.0, -1.5), (5.4, -0.4)], alto=1.45), RASTRO([(-4.6, 2.9), (4.6, 2.7)], 2, 99, alto=1.3), *_cast(("PIPO", (-1.0, -0.4)), ("TOTO", (-2.8, -0.2)), ("ABU", (0.9, 0.0)), (BA, (2.8, -0.2)), (CA, (5.0, 0.6))),
        A("PIPO", "senalar", 0, hacia="derecha"), A("PIPO", "mirar_abajo", 0), A("ABU", "mirar_abajo", 1), SFX("ding", 1), A(BA, "brazos_arriba", 2),
        CORRE(BA, (-3.4, 2.4), 2), CORRE("PIPO", (-1.8, 2.2), 2), CORRE("TOTO", (-4.6, 1.8), 2), WALK(CA, (0.6, 2.4), 2), A("TOTO", "mirar_arriba", 3), CARA("TOTO", "sorpresa", 3),
        CORRE(BA, (3.4, -0.4), 4), CORRE("PIPO", (1.8, -0.4), 4), CORRE("TOTO", (-4.9, 1.6), 4), WALK(CA, (5.0, 0.6), 4), A("TOTO", "saltar_alto", 5), SFX("boing", 5), CORRE("TOTO", (0.0, -0.4), 6), A("PIPO", "girar", 6), A(BA, "girar", 6), SFX("whoosh", 6),
        *[GIRO(w, 7, 7, hacia=CA) for w in ("PIPO", "ABU", "TOTO", BA)], *CARAS("sorpresa", 7, 7, "PIPO", BA), A(CA, "decir_si", 7), SFX("camello", 7), A("TOTO", "carcajada", 8), CARA("TOTO", "risa", 8), A(CA, "decir_no", 8)],
    # el espejismo
    10: [*_D, *GR(0.6, 1.1, 0), *CER("PIPO", 1, z=1.6), *GR(0, 1.15, 2, 3), *CER("TOTO", 4, z=1.7), *CER(GA, 5, z=1.6), *GR(0.4, 1.3, 6), *AB("oasis", 7), *_cast(("TOTO", (-2.6, -0.3)), ("PIPO", (-4.4, 0.0)), ("ZUMBI", (-0.6, 0.8)), (GA, (-6.0, 0.4))),
         G("pizza39", (3.6, 0.8), 2.2, 0, 2, solido=False, mostrar=True), SFX("magia", 0), CARA("TOTO", "sorpresa", 0), A("TOTO", "saltitos", 0), A("PIPO", "pensar", 1), CORRE("TOTO", (2.4, -0.2), 2), SFX("whoosh", 2), *TODOS("alcanzar", 3, "PIPO", GA), A("TOTO", "caer", 3), SFX("pegote", 3),
         A("TOTO", "soplar", 4), A("TOTO", "decir_no", 4, delay=0.8), CARA("TOTO", "enojo", 4), A(GA, "carcajada", 5), CARA(GA, "risa", 5), A("ZUMBI", "senalar", 6, hacia="derecha"), REG((9.0, 8.0), 7, alto=0.9), CORRE("PIPO", (6.4, 4.8), 7), A("PIPO", "senalar", 7, hacia="derecha"), SFX("tada", 7)],
    # el regalo con pies naranjas
    11: [*_D, *CER("PIPO", 0, z=1.5), *GR(0.8, 1.5, 1, 2), *CER("TOTO", 3, 5, z=1.5), *CER("ABU", 4, z=1.5), *GR(0.6, 1.35, 6), *GR(-0.4, 1.2, 7), *_cast(("PIPO", (-2.4, -0.3)), (BA, (3.0, -0.1)), ("ZUMBI", (-0.6, 0.4)), ("TOTO", (1.0, -0.2)), ("ABU", (-4.2, 0.1))),
         ON("bolsa39", "TOTO", 0, 2, at=(0.0, 0.94), w=1.25, mano=False, detras=False, fijo=True, adelante=True, anchor="bottom"), ON("gift_yellow", "TOTO", 3, 6, at=(0.0, 0.04), w=0.34, mano=False, detras=False, fijo=True),
         A("PIPO", "girar", 0), A("TOTO", "temblar", 1), SFX("papel", 1), CARA("ZUMBI", "sorpresa", 1), A(BA, "mirar_abajo", 2), SFX("duda", 2), A("TOTO", "mirar_camara", 3), CARA("TOTO", "verguenza", 3), SFX("plop", 3), A("ABU", "pensar", 4), A("TOTO", "saltitos", 5), CARA("TOTO", "risa", 5), A(BA, "empujar", 6),
         A("TOTO", "rodar", 7), CORRE("TOTO", (-2.0, -0.6), 7), SFX("rodar", 7)],
    # el regalo en el agua: tres intentos
    12: [*_D, *AB("oasis", 0, 1, 2, 4), *CER("TOTO", 3, 6, z=1.35, v="oasis"), *CER("LULA", 5, z=1.35, v="oasis"), *CER(CA, 7, z=1.3, v="oasis"), *_cast(("PIPO", (6.4, 5.0)), ("TOTO", (10.4, 4.5)), ("ZUMBI", (11.7, 5.4)), ("LULA", (5.0, 6.4)), (CA, (12.2, 6.8))), REG((8.5, 7.5), 0, 7, desliza=[(3, (8.7, 8.9))]),
         A("PIPO", "senalar", 0, hacia="regalo39"), VUELA("ZUMBI", (8.7, 7.2), 1, 1.2), A("ZUMBI", "jalar", 1), SFX("zumbido", 1), A("ZUMBI", "caer", 2), dict(mode="chapuzon", at=(8.7, 7.2), frm=2, dt=0.5, de="agua", fuerza=1.6), SFX("splash", 2), dict(mode="cuerpo", who="ZUMBI", como="mojado", frm=2, dt=0.5, hasta=5), CARA("ZUMBI", "sorpresa", 2),
         A("TOTO", "soplar", 3), dict(mode="rafaga", who="TOTO", frm=3, lado=1, chico=False), SFX("soplido", 3), VUELA("ZUMBI", (11.9, 5.2), 3, 0.8), A("PIPO", "decir_no", 4), CARA("TOTO", "verguenza", 4), A("LULA", "pensar", 5), A("TOTO", "carcajada", 6), CARA("TOTO", "risa", 6),
         GIRO(CA, 7, 7, ang=-90), A(CA, "mirar_abajo", 7), A(CA, "agacharse", 7), SFX("sorbo", 7), SFX("sorbo", 7, at="mitad"), *CARAS("sorpresa", 7, 7, "PIPO", "TOTO", "ZUMBI")],
    # se la tomó toda
    13: [*_T("desierto_seco"), *AB("oasis", 0, 3, 4), *CER(CA, 1, 2, z=1.35, v="oasis"), *CER("LULA", 5, z=1.35, v="oasis"), *CER("PIPO", 6, z=1.5, v="oasis"), *_cast((CA, (12.0, 6.4)), ("PIPO", (6.4, 5.0)), ("TOTO", (10.3, 4.7)), ("LULA", (5.0, 6.4))), POSE(CA, "Camilo panza", 0, 2), REG((8.5, 7.5), 0, 3),
         *TODOS("saltar_alto", 0, "PIPO", "TOTO"), *CARAS("sorpresa", 0, 1, "PIPO", "TOTO", "LULA"), SFX("globo", 0), A(CA, "balancearse", 1), SFX("barriga", 1), A(CA, "estornudar", 2), dict(mode="rafaga", who=CA, frm=2, lado=-1, chico=False), SFX("camello3", 2),
         dict(mode="chapuzon", who="TOTO", at=(10.3, 4.7), frm=2, dt=0.3, de="agua", fuerza=2.2), SFX("splash", 2, at="fin"), dict(mode="cuerpo", who="TOTO", como="mojado", frm=2, dt=0.4, hasta=6), A("TOTO", "girar", 3), CARA("TOTO", "enojo", 3), CORRE("PIPO", (7.9, 6.2), 4), LLEVA("PIPO", 4, 6), SFX("tada", 4), A("PIPO", "saltitos", 4),
         FICHA("pestanas", 5, 6), A("LULA", "senalar", 5, hacia="PIPO"), SFX("papel", 5), SFX("ding", 6), A("PIPO", "mirar_arriba", 6)],
    # ¡pestañas largas, soy yo!
    14: [*_D, *CER("LULA", 0, 3, z=1.6), *CER("TOTO", 1, z=1.6), *GR(-0.4, 1.35, 2), *CER("ABU", 4, z=1.6), *CER(CA, 5, z=1.45), *GR(1.0, 1.25, 6), FICHA("pestanas", 0, 2), *_cast(("LULA", (-4.0, 0.3)), ("ABU", (2.2, 0.0)), ("PIPO", (-1.6, -0.3)), ("TOTO", (0.5, -0.5)), (CA, (4.4, 0.6))),
         A("LULA", "girar", 0), A("LULA", "mirar_camara", 0), SFX("brillito", 0), LLEVA("PIPO", 0, 6), A("TOTO", "saltitos", 1), CARA("TOTO", "sorpresa", 1), A("PIPO", "senalar", 2, hacia="LULA"), A("LULA", "mirar_abajo", 3), CARA("LULA", "verguenza", 3), SFX("error", 3), FICHA("pies", 4, 4, x=0.14), FICHA("pestanas", 4, 4),
         A("ABU", "pensar", 4), SFX("camello", 5), A(CA, "saltitos", 5), A(CA, "decir_si", 5, delay=0.9), A("TOTO", "decir_no", 6), A(CA, "agacharse", 6), CARA(CA, "triste", 6)],
    # ¡está detrás!
    15: [*_D, *GR(-0.6, 1.3, 0, 2, 4), *CER("TOTO", 1, 3, z=1.5), *CER("ZUMBI", 5, z=1.5), *CER("PIPO", 6, z=1.5), *CER(CA, 7, z=1.6), *_cast(("PIPO", (-2.6, -0.4)), ("TOTO", (-0.4, -0.4)), ("ZUMBI", (1.8, 0.0)), (CA, (-0.2, 2.2))),
         A("PIPO", "mirar_camara", 0), A("PIPO", "pensar", 0), A(CA, "saltitos", 0), A("TOTO", "mirar_camara", 1), CARA("TOTO", "sorpresa", 1), GIRO("TOTO", 2, 2, ang=180), WALK(CA, (-3.4, 2.0), 2), SFX("whoosh", 2), A("TOTO", "decir_no", 3), GIRO("ZUMBI", 4, 4, ang=180), WALK(CA, (1.6, 1.8), 4), SFX("whoosh2", 4),
         A("ZUMBI", "decir_no", 5), A("PIPO", "pensar", 6), A(CA, "cansado", 7), CARA(CA, "triste", 7), SFX("camello2", 7)],
    # la tormenta: Camilo guía
    17: [*_D, *GR(-0.4, 1.2, 0, 3), *CER("TOTO", 1, 7, z=1.5), *CER("ZUMBI", 2, z=1.5), *CER(CA, 4, z=1.8), *GR(0, 1.1, 5, 6), ARENA(0, 6), SFX("viento_golpe", 0), SFX("viento_golpe", 2), SFX("viento_golpe", 4), *_cast((ME, (-3.8, 0.0)), ("PIPO", (-2.0, -0.3)), ("TOTO", (0.0, -0.4)), ("ZUMBI", (1.4, 0.0)), (CA, (3.8, 0.4))),
         A(ME, "taparse", 0), *TODOS("taparse", 0, "PIPO"), A("TOTO", "taparse", 1), A("ZUMBI", "taparse", 2), A("ZUMBI", "temblar", 2), A("PIPO", "senalar", 3, hacia=CA), A(CA, "mirar_camara", 4), SFX("ding", 4), A(ME, "senalar", 5, hacia=CA),
         WALK(CA, (5.4, 0.2), 5), WALK("PIPO", (1.2, -0.3), 5), WALK("TOTO", (-0.6, -0.4), 5), WALK(CA, (6.8, 0.2), 6), WALK("PIPO", (2.8, -0.3), 6), WALK("TOTO", (1.0, -0.4), 6), WALK("ZUMBI", (4.4, 0.2), 6), WALK(ME, (-0.8, 0.0), 6), SFX("paso_arena", 6), A("TOTO", "cansado", 7), dict(mode="heart", who="TOTO", frm=7)],
    # la serpiente que era una soga
    18: [*_D, *GR(-1, 1.25, 0), *CER(GA, 1, 7, z=1.6), *CER("ZUMBI", 2, z=1.5), *GR(0.6, 1.35, 3, 4), *CER(CA, 5, z=1.45), *GR(1.4, 1.3, 6), *_cast(("TOTO", (-2.8, -0.3)), ("ZUMBI", (-1.2, 0.4)), (GA, (-4.6, 0.1)), ("PIPO", (-0.2, -0.4)), (CA, (4.0, 0.8))),
         G("soga39", (1.8, -1.0), 0.5, 0, 3, solido=False, mostrar=True), SFX("cascabeles", 0), *CARAS("miedo", 0, 2, "TOTO", "ZUMBI", GA), A("TOTO", "temblar", 0), A(GA, "saltar_alto", 1), A(GA, "saltitos", 1, delay=0.9), A("ZUMBI", "temblar", 2), SFX("suspenso", 2), WALK("PIPO", (0.9, -0.6), 3),
         ON("soga39", "PIPO", 4, 6, at=(0.62, 0.72), w=0.95, mano=False, detras=False, fijo=True), A("PIPO", "jalar", 4), SFX("soga", 4), A(CA, "saltar_alto", 5), CARA(CA, "sorpresa", 5), SFX("camello3", 5), A("PIPO", "carcajada", 6), *CARAS("risa", 6, 6, "PIPO", "TOTO", "ZUMBI"), A(GA, "decir_si", 7), CARA(GA, "verguenza", 7)],
    # la duna resbalosa: tres intentos
    20: [*_D, *AB("duna", 0, 2, 4, 7, 8), *CER(BA, 1, z=1.4, v="duna"), *CER("PIPO", 3, z=1.4, v="duna"), *CER("TOTO", 5, z=1.5, v="duna"), *CER("ABU", 6, z=1.5, v="duna"), REG((-9.0, 13.2), 0, 7), *_cast(("PIPO", (-7.0, 6.4)), ("TOTO", (-5.6, 5.8)), ("ABU", (-11.6, 6.2)), ("ZUMBI", (-4.8, 7.4)), (BA, (-9.2, 6.8))),
         A("ZUMBI", "senalar", 0, hacia="izquierda"), A(BA, "brazos_arriba", 1), CORRE(BA, (-9.0, 10.2), 1), CORRE(BA, (-10.4, 6.4), 2), A(BA, "caer", 2, delay=0.9), CARA(BA, "sorpresa", 2), SFX("deslizar", 2), SFX("plaf", 2, at="fin"), CORRE("PIPO", (-9.0, 11.0), 3), CORRE("PIPO", (-7.6, 6.2), 4), A("PIPO", "brazos_arriba", 4), CARA("PIPO", "risa", 4), SFX("deslizar2", 4),
         A("TOTO", "saltitos", 5), SFX("idea", 5), A("ABU", "pensar", 6), CORRE("TOTO", (-9.0, 11.4), 7), A("TOTO", "rodar", 7), SFX("rodar", 7), CORRE("TOTO", (-9.0, 7.4), 8), A("TOTO", "rodar", 8), *CARAS("miedo", 8, 8, "PIPO", "ABU", BA), *TODOS("saltar_alto", 8, "PIPO", BA), SFX("deslizar3", 8)],
    # como a bolos
    21: [*_D, *GR(0, 1.2, 0), *CER(ME, 1, z=1.6), *CER("TOTO", 2, z=1.6), *GR(0.4, 1.25, 3), *CER("ABU", 4, z=1.6), *CER("PIPO", 5, z=1.6), *GR(-0.4, 1.3, 6), *_cast(("TOTO", (-6.2, 0.0)), ("PIPO", (1.7, -0.3)), ("ABU", (3.8, 0.0)), (BA, (0.1, 0.1)), (ME, (-3.3, -0.1))),
         CORRE("TOTO", (-1.6, -0.5), 0), A("TOTO", "rodar", 0), *TODOS("caer", 0, ME, BA, "PIPO", delay=0.5), SFX("pum", 0), *TODOS("sentarse", 1, ME), SFX("pelota", 1), CARA("TOTO", "verguenza", 2), A("TOTO", "agacharse", 2), A("PIPO", "senalar", 3, hacia="izquierda"),
         AIRE("regalo39", 3, [(-3.0, 3.0, 2.6), (-0.6, 1.4, 1.2), (1.2, 0.6, 1.7), (3.2, -0.2, 1.9)], 1, 0.085, gira=240), SFX("rodar", 3), LLEVA("ABU", 4, 6), A("ABU", "saltitos", 4), SFX("tada", 4), FICHA("jorobas", 4, 6), A("PIPO", "senalar", 5, hacia="cielo"), SFX("ding", 5), A("TOTO", "pensar", 6), A("TOTO", "saltar_alto", 6, delay=1.0)],
    # las montañitas eran Camilo
    22: [*_D, *CER("ABU", 0, z=1.6), *GR(0.8, 1.2, 1), *CER("ZUMBI", 2, z=1.5), *GR(2.4, 1.4, 3, 4), *CER("TOTO", 5, z=1.35), *GR(2.0, 1.2, 6), *CER("TOTO", 7, z=1.5), FICHA("jorobas", 0, 2), *_cast(("PIPO", (-1.0, -0.3)), ("TOTO", (-2.8, -0.2)), ("ZUMBI", (0.6, 0.5)), ("ABU", (-4.6, 0.1)), (CA, (3.4, 0.9))), POSE(CA, "Camilo echado", 0, 5),
         GIRO("ABU", 0, 0, ang=90), A("ABU", "decir_no", 0), A("TOTO", "senalar", 1, hacia="derecha"), A("TOTO", "saltitos", 1), VUELA("ZUMBI", (2.0, 0.6), 2, 1.3), A("ZUMBI", "balancearse", 2), *[WALK(CA, (3.4, 0.9 + 0.005 * (i % 2)), i, junto="camello") for i in (3, 4, 5)], VUELA("TOTO", (4.0, 1.0), 3, 0.98, junto="camello"), SFX("trepar", 3), A("TOTO", "brazos_arriba", 3), CARA("TOTO", "risa", 3),
         A("PIPO", "senalar", 4, hacia=CA), CARA("PIPO", "sorpresa", 4), A(CA, "temblar", 4), SFX("temblor", 4), VUELA("TOTO", (4.0, 1.01), 4, 0.98, junto="camello"), VUELA("TOTO", (4.0, 1.0), 5, 0.98, junto="camello"), A("TOTO", "temblar", 5), CARA("TOTO", "miedo", 5), SFX("temblor", 5), CORRE("TOTO", (0.8, -0.5), 6), A("TOTO", "caer", 6, delay=0.8), SFX("camello", 6), A(CA, "saltitos", 6), A("TOTO", "decir_no", 7), GIRO("TOTO", 7, 7, hacia=CA), CARA("TOTO", "enojo", 7)],
    # la manta con cuatro patas
    24: [*_N, *CER("TOTO", 0, 5, z=1.5), *CER("PIPO", 1, z=1.6), *CER("ZUMBI", 2, z=1.6), *GR(0, 1.25, 3, 4), *GR(0.6, 1.4, 6), *_cast(("TOTO", (-1.4, -0.4)), ("PIPO", (-3.0, -0.2)), ("ZUMBI", (1.0, 0.0)), ("ABU", (-4.8, 0.2)), (CA, (4.4, 0.7))), *TODOS("temblar", 0, "TOTO", "PIPO", "ZUMBI"), SFX("viento_golpe", 0),
         *TODOS("temblar", 1, "TOTO", "PIPO", "ZUMBI"), *TODOS("temblar", 2, "ZUMBI", "TOTO"), WALK(CA, (0.2, 1.0), 3), SFX("camello2", 3), A("ABU", "senalar", 4, hacia=CA), CORRE("PIPO", (-1.9, 0.1), 4), *CARAS("risa", 4, 6, "TOTO", "PIPO", "ZUMBI"), A("TOTO", "balancearse", 5), A("PIPO", "abrazar", 6, hacia=CA), dict(mode="heart", who=CA, frm=6), A(CA, "decir_si", 6)],
    # la bolsa pesa y Camilo llora
    26: [*_N, *AB("cielo", 0), *CER(GA, 1, z=1.5), *CER(BA, 2, z=1.5), *GR(1.0, 1.25, 3), *CER(CA, 4, z=1.6), *GR(1.4, 1.35, 5), *_cast((ME, (-3.4, 0.0)), (GA, (-1.2, -0.3)), (BA, (1.0, 0.0)), ("PIPO", (-5.4, 0.2)), (CA, (3.8, 0.3))), SFX("estrella", 0), ON("gift_green", GA, 1, 1, at=(0.0, 0.66), w=0.4, mano=False, detras=False, fijo=True, adelante=True),
         ON("gift_yellow", BA, 2, 2, at=(0.0, 0.66), w=0.4, mano=False, detras=False, fijo=True, adelante=True), A(GA, "saltitos", 1), A(BA, "saltitos", 2), BOLSA(CA, 2, 5), *[ON(g, CA, 3, 5, at=(0.17, y), w=0.26, mano=False, detras=False, fijo=True, tambalea=3.0) for g, y in (("gift_blue", 0.08), ("gift", -0.10))],
         A(GA, "brazos_arriba", 3), SFX("pum", 3), SFX("plop", 3, at="fin"), A(CA, "agacharse", 3), A(CA, "llorar", 4), CARA(CA, "triste", 4, 5), SFX("camello2", 4), SFX("snif", 4, at="fin"), WALK("PIPO", (2.2, -0.4), 5), A(CA, "llorar", 5)],
    # ¿y a él quién le lleva uno?
    27: [*_N, *GR(0, 1.25, 0), *CER(ME, 1, z=1.6), *CER("LULA", 2, z=1.5), *CER(GA, 3, z=1.7), *CER(BA, 4, z=1.6), *GR(0.6, 1.3, 5), *_cast(("PIPO", (0.8, -0.4)), ("LULA", (-0.8, 0.9)), (ME, (-2.6, 0.0)), (GA, (-4.4, 0.1)), (BA, (4.6, 0.2)), (CA, (2.6, 0.5))), CARA(CA, "triste", 0, 5), *CARAS("triste", 1, 5, "PIPO"), *CARAS("triste", 1, 5, "LULA"), A(CA, "llorar", 0), A("PIPO", "abrazar", 0, hacia=CA), BOLSA(CA, 0, 5),
         A(ME, "pensar", 1), A("LULA", "senalar", 2, hacia=CA), A(GA, "mirar_abajo", 3), CARA(GA, "verguenza", 3), SFX("duda", 3), A(BA, "decir_no", 4), CARA(BA, "triste", 4), SFX("snif", 4), WALK(ME, (1.2, 0.0), 5), CARA(ME, "triste", 5)],
    # alegrarlo: tres intentos
    28: [*_N, *CER("TOTO", 0, z=1.5), *GR(0.4, 1.4, 1, 3), *CER(CA, 2, 4, 7, z=1.5), *CER("ZUMBI", 5, z=1.3), *CER(BA, 6, z=1.5), *GR(0.4, 1.35, 8), *_cast(("TOTO", (-0.8, -0.5)), ("ZUMBI", (3.6, 0.4)), (BA, (-4.6, 0.2)), ("PIPO", (-2.6, -0.2)), (CA, (1.4, 0.6))), CARA(CA, "triste", 0, 3), A("TOTO", "saltitos", 0),
         A("TOTO", "cabeza_abajo", 1), A("TOTO", "temblar", 1), CARA("TOTO", "risa", 1), SFX("boing4", 1), A(CA, "cansado", 2), SFX("camello2", 2), VUELA("ZUMBI", (2.4, 0.3), 3, 1.2), A("ZUMBI", "saltitos", 3), A(CA, "temblar", 3), A(CA, "estornudar", 4), dict(mode="rafaga", who=CA, frm=4, lado=1, chico=False), SFX("camello3", 4),
         VUELA("ZUMBI", (6.0, 2.0), 5, 3.0), A("ZUMBI", "girar", 5), SFX("whoosh3", 5), WALK(BA, (-0.4, 0.4), 6), G("pasto39", (0.5, -0.9), 0.6, 6, 8, solido=False, mostrar=True), A(CA, "decir_no", 7), CARA(CA, "triste", 7, 8), SFX("camello2", 7), A("PIPO", "pensar", 8), SFX("idea", 8)],
    # las tres pistas juntas
    29: [*_N, *CER("PIPO", 0, 4, 5, z=1.5), *CER("ZUMBI", 1, z=1.5), *CER("ABU", 2, z=1.5), *CER("TOTO", 3, z=1.5), *_cast(("PIPO", (0.0, -0.5)), ("TOTO", (2.0, -0.3)), ("ZUMBI", (-2.0, 0.2)), ("ABU", (-4.0, 0.1)), (CA, (4.2, 0.8))), A("PIPO", "brazos_arriba", 0), FICHA("pies", 1, 5, x=0.14), FICHA("pestanas", 2, 5, x=0.5, y=0.16), FICHA("jorobas", 3, 5),
         A("ZUMBI", "girar", 1), SFX("ding", 1), A("ABU", "decir_si", 2), SFX("ding", 2), A("TOTO", "saltar_alto", 3), SFX("ding", 3), A("PIPO", "mirar_camara", 4), A("PIPO", "escuchar", 5), A(CA, "saltitos", 5)],
    # el remolino, por última vez
    31: [*_N, *CER("TOTO", 0, z=1.5), *GR(0.8, 1.35, 1), *GR(0, 1.1, 2), *AB("general", 3), *CER("LULA", 4, z=1.5), *GR(0, 1.15, 5), *GR(0.4, 1.3, 6), *_cast(("PIPO", (0.2, -0.4)), ("TOTO", (-1.8, -0.3)), ("ZUMBI", (-3.6, 0.4)), ("LULA", (4.6, 1.2)), (CA, (2.4, 0.5))), A("TOTO", "saltar_alto", 0), CARA("TOTO", "risa", 0),
         LLEVA("PIPO", 0, 1), A("PIPO", "alcanzar", 1), REM([(7.0, 2.6), (1.2, 1.4)], 2, sale=0), SFX("viento_golpe", 2), *CARAS("sorpresa", 2, 3, "PIPO", "TOTO", "ZUMBI", CA), *TODOS("saltar_alto", 2, "PIPO", "TOTO"), AIRE("regalo39", 2, [(1.1, -0.5, 1.0), (1.3, 1.0, 2.8), (0.0, 2.0, 3.6)], 1, 0.09, gira=300, demora=0.5),
         REM([(1.2, 1.4), (-3.0, 3.4), (-4.4, 2.6)], 3, sale=0), AIRE("regalo39", 3, [(0.0, 2.0, 3.6), (-3.0, 3.6, 4.4), (-6.5, 4.4, 4.3)], 1, 0.08, gira=200), A("ZUMBI", "senalar", 3, hacia="izquierda"), REM([(-4.4, 2.6), (-1.0, 2.0)], 4, sale=0), VUELA("LULA", (1.4, 1.2), 4, 1.6), SFX("trueno", 4),
         REM([(-1.0, 2.0), (0.2, 1.8)], 5, sale=0, apaga=True), VUELA("LULA", (0.2, 1.5), 5, 2.9), dict(sp="drop", em="•", mode="rain", n=40, frm=5, hasta=5), SFX("agua", 5), A("PIPO", "aplaudir", 6), A("TOTO", "saltitos", 6), CARA("LULA", "risa", 6), A("LULA", "girar", 6)],
    # todos ayudan: la palmera
    32: [*_N, *CER("PIPO", 0, z=1.6), *GR(-2.0, 1.2, 1), *GR(-4.6, 1.3, 2, 3, 4), *AB("general", 5), *GR(-3.0, 1.2, 6), *_cast((BA, (-4.9, 3.6)), ("TOTO", (-2.3, 1.2)), ("PIPO", (-0.6, -0.1)), ("ZUMBI", (-0.2, 2.6)), (GA, (1.2, 0.5)), (CA, (3.2, 0.6))), AIRE("regalo39", 0, [(-6.3, 4.2, 4.3), (-6.3, 4.2, 4.3)], 6, 0.075, gira=0),
         A("PIPO", "mirar_camara", 0), A("PIPO", "brazos_arriba", 1), A("TOTO", "saltitos", 1), A(BA, "empujar", 2), SFX("hojas", 2), AIRE("coco39", 3, [(-5.2, 3.6, 4.0), (-2.3, 1.2, 1.7), (-1.3, 0.6, 0.2)], 1, 0.05, gira=200), SFX("toctoc", 3), SFX("toctoc", 3, at="mitad"), A("TOTO", "saltitos", 3), CARA("TOTO", "sorpresa", 3), A("TOTO", "girar", 3, delay=1.2),
         A(GA, "brazos_arriba", 4), CORRE(GA, (-3.5, 3.3), 4), *TODOS("empujar", 5, BA, GA), SFX("hojas", 5), A("TOTO", "saltar_alto", 5), VUELA("ZUMBI", (-3.2, 2.0), 6, 2.0), LLEVA("ZUMBI", 6), A("ZUMBI", "saltitos", 6), SFX("tada", 6), *CARAS("risa", 6, 6, "ZUMBI", "TOTO", "PIPO", BA)],
    # es para ti
    33: [*_N, *GR(0.6, 1.5, 0), *CER(CA, 1, z=1.7), *CER("PIPO", 2, z=1.7), *GR(0.4, 1.3, 3), *_cast(("PIPO", (-0.4, -0.4)), (ME, (-3.8, 0.2)), (CA, (1.8, 0.4)), ("TOTO", (-2.2, -0.2)), ("LULA", (4.4, 1.0))), LLEVA("PIPO", 0, 2), A("PIPO", "alcanzar", 0), SFX("magia", 0), A(CA, "mirar_abajo", 1), CARA(CA, "sorpresa", 1), SFX("camello", 1),
         A("PIPO", "decir_no", 2), A("PIPO", "senalar", 2, hacia=CA, delay=1.2), dict(mode="heart", who="PIPO", frm=2), REG((0.6, -1.5), 3, alto=1.0), *TODOS("saltitos", 3, "TOTO", "PIPO"), A(CA, "saltitos", 3), CARA(CA, "risa", 3)],
    # cajas adentro de cajas
    34: [*_N, *GR(0.4, 1.4, 0, 2, 4, 6), *CER("TOTO", 1, z=1.6), *CER("ZUMBI", 3, z=1.5), *CER(CA, 5, z=1.5), *GR(0.6, 1.5, 7), *CER(ME, 8, z=1.6), *_cast((CA, (2.0, 0.5)), ("PIPO", (-0.8, -0.4)), ("TOTO", (-2.6, -0.2)), (ME, (-4.6, 0.2)), ("ZUMBI", (4.2, 0.4))), G("regalo39_abierto", (0.6, -1.5), 1.1, 0, 1, solido=False, mostrar=True, magia=True), SFX("papel", 0),
         *TODOS("saltar_alto", 0, "TOTO", "PIPO"), G("gift_yellow", (0.6, -1.5), 0.85, 2, 3, solido=False, mostrar=True, magia=True), SFX("plop", 2), A("TOTO", "pensar", 1), CARA("TOTO", "sorpresa", 1, 2), A("PIPO", "senalar", 2, hacia="gift_yellow"), A("ZUMBI", "girar", 3), G("regalo39_chico", (0.6, -1.5), 0.55, 4, 6, solido=False, mostrar=True, magia=True), SFX("plop3", 4), A("TOTO", "mirar_abajo", 4),
         A(CA, "saltitos", 5), SFX("camello3", 5), A("PIPO", "brazos_arriba", 6), G("corona39", (0.6, -1.5), 0.85, 7, 8, solido=False, mostrar=True, magia=True), SFX("tada", 7), *TODOS("saltar_alto", 7, "TOTO", "PIPO", "ZUMBI"), *CARAS("sorpresa", 7, 7, "TOTO", "PIPO", CA), A(ME, "senalar", 8, hacia="corona39"), CARA(ME, "risa", 8)],
    # ¡gracias!
    35: [*_N, *GR(0, 1.2, 0), *CER(CC, 1, z=1.8), *CER("TOTO", 2, z=1.6), *GR(0, 1.15, 3, 4), *GR(0, 1.35, 5), POSE(CC, "Camilo corona", 0, 5), *_cast((CC, (0.0, 0.4)), ("PIPO", (-1.9, -0.3)), (ME, (-3.8, 0.2)), (GA, (3.8, 0.2)), (BA, (5.4, 0.5)), ("TOTO", (2.1, -0.3))), SFX("trompeta", 0), A(ME, "senalar", 0, hacia=CC), A(CC, "girar", 0), A(CC, "temblar", 1), A("TOTO", "pensar", 2), SFX("duda", 2),
         A(CC, "saltar_alto", 3), CARA(CC, "risa", 3), SFX("tada", 3), *TODOS("saltar_alto", 4, "PIPO", "TOTO", ME, GA, BA), *CARAS("sorpresa", 4, 4, "PIPO", "TOTO", ME, GA, BA), WALK("PIPO", (-1.2, -0.1), 5), A("PIPO", "abrazar", 5, hacia=CC), dict(mode="heart", who=CC, frm=5), *CARAS("risa", 5, 5, "PIPO", "TOTO", ME, GA)],
    # los reyes no caminan
    37: [*_N, *CER(BA, 0, z=1.5), *CER(ME, 1, z=1.5), *GR(0.6, 1.3, 2, 3), *GR(0.6, 1.2, 4), *CER(CC, 5, z=1.5), *GR(0.6, 1.2, 6), *CER("PIPO", 7, z=1.6), POSE(CC, "Camilo corona", 0, 7), *_cast((CC, (2.6, 0.5)), (ME, (-3.6, 0.1)), (BA, (-5.4, 0.2)), ("PIPO", (-0.2, -0.4)), ("TOTO", (-1.8, -0.2)), ("ABU", (4.8, 0.2))), ON("bolsa39", BA, 0, 6, at=(0.0, -0.13), w=0.75, mano=False, fijo=True), WALK(BA, (-4.9, 0.1), 0),
         A(BA, "cansado", 0), CARA(BA, "verguenza", 0), A(ME, "jalar", 1), SFX("soga", 1), A("PIPO", "mirar_camara", 2), A("PIPO", "brazos_arriba", 3), *TODOS("saltar_alto", 3, "TOTO", "PIPO"), A(ME, "senalar", 4, hacia="derecha"), A(CC, "decir_no", 5), A(CC, "sentarse", 5, delay=1.0), SFX("plop", 5, at="fin"), *TODOS("saltar_alto", 6, "PIPO", "TOTO", ME, BA), *CARAS("sorpresa", 6, 6, "PIPO", "TOTO", ME, BA, "ABU"), SFX("frenar", 6), A("PIPO", "saludar", 7)],
    # el paseo en camello
    19: [*_D, *GR(-1.3, 1.1, 0), *GR(0.6, 1.25, 2), *GR(1.0, 1.25, 1, 3), *CER("TOTO", 4, z=1.35), *CER("PIPO", 5, z=1.5), *CER("ZUMBI", 6, z=1.4), *AB("general", 7, 8), *_cast((CA, (1.4, 0.8)), ("TOTO", (-1.0, -0.2)), ("PIPO", (-2.8, -0.3)), ("ZUMBI", (4.4, 0.6)), (GA, (-4.6, 0.1))), GIRO(CA, 0, 7, ang=90),
         A(GA, "senalar", 0, hacia=CA), *[WALK(CA, (1.4, 0.8 + 0.005 * (i % 2)), i, junto="camello") for i in range(1, 8)], VUELA("TOTO", (3.6, -0.3), 1, 2.3, junto="camello"), SFX("boing", 1), SFX("plaf", 1, at="fin"), A("TOTO", "caer", 2), A("PIPO", "senalar", 2, hacia="TOTO"), CARA("PIPO", "risa", 2), VUELA("TOTO", (1.98, 0.9), 3, 1.2, junto="camello"), SFX("boing2", 3), *[VUELA("TOTO", (1.98, 0.9 + 0.01 * (i % 2)), i, 1.2, junto="camello") for i in (4, 5, 6)],
         GIRO("TOTO", 4, 7, ang=90), GIRO("TOTO", 8, 8, ang=-90), SFX("duda", 4), A("PIPO", "carcajada", 5), A("ZUMBI", "girar", 6), SFX("camello3", 7), A(CA, "saltitos", 7), VUELA("TOTO", (1.98, 0.9), 7, 1.2, junto="camello"), CORRE(CA, (8.6, 1.4), 8, junto="camello", libre=True, dur=2.6), CORRE("TOTO", (8.35, 1.5), 8, alto=1.2, libre=True, junto="camello", dur=2.6), CARA("TOTO", "miedo", 8), SFX("whoosh3", 8), *CARAS("risa", 8, 8, "PIPO", "ZUMBI")],
    # a contar regalos
    25: [*_N, *CER(BA, 0, z=1.4), *GR(0.2, 1.04, 1, 3), *CER("TOTO", 2, 5, z=1.5), *CER("PIPO", 4, z=1.5), *_cast((BA, (-4.2, 0.2)), ("PIPO", (-2.7, 0.0)), ("TOTO", (3.0, -0.6)), (GA, (4.8, 0.2)), ("ZUMBI", (0.4, 1.4))), A(BA, "aplaudir", 0),
         *[G(g, (-1.3 + 1.05 * i, -1.0), 0.8, 1, 5, solido=False, mostrar=True, magia=True) for i, g in enumerate(_cajas)], *[SFX("plop", 1, at=a) for a in ("inicio", "mitad", "fin")], A("ZUMBI", "girar", 1), A("TOTO", "saltitos", 2),
         CARA("TOTO", "risa", 2), SFX("tada", 2), A(GA, "mirar_abajo", 3), A(GA, "pensar", 3, delay=1.0), A("PIPO", "decir_no", 4), CARA("PIPO", "risa", 4), CARA("TOTO", "verguenza", 5), A("TOTO", "mirar_camara", 5), *GR(0.2, 1.04, 6), A(BA, "carcajada", 6), CARA(BA, "risa", 6), A("TOTO", "saltitos", 6), CARA("TOTO", "risa", 6)],
}

# escritas contando desde 1; el motor cuenta desde 0
STAGE34 = {k - 1: v for k, v in STAGE34.items()}

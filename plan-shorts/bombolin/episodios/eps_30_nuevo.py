"""Día 30 (martes 29/12, 17:00): «Toto no se anima al TOBOGÁN gigante» — historia 100 % original.
Título: «Toto no se anima al TOBOGÁN gigante 🛝 | Capítulo completo | Bombolín y sus amigos».

Subnicho: animarse a algo nuevo (primero lo chiquito, después lo mediano y al final lo gigante; se puede tener miedo y hacerlo igual).
Toto presume de ser el más valiente y, arriba del tobogán, se congela. Lo intenta contando dos y medio, con un globo y con los
ojos cerrados. Mientras tanto Lolo, un caracol que se cree rapidísimo, sube centímetro a centímetro por el borde… y cuando
llega arriba se asusta igual. Solo quiere bajar con alguien que también tenga miedo: Toto. El problema se resuelve al final.
Escenario: plaza (3d/plaza.py; vistas nuevas arriba, cima y escalera). Lolo: 3d/caracol30.py. Canción: canciones/tobogan.
"""
from eps_26_nuevo import A, CAM, CARA, G, L, MU, ON, POSE, SFX, WALK, _cast
from juegos import JUEGO, tob_pt

O = "G:Lolo"
_P = [MU, dict(mode="theme", name="plaza")]
_T = [*_P, dict(mode="luz", nivel="atardecer", frm=0, at="escena")]
AB = lambda v, *f, **k: [CAM(v, i, fija=True, abierto=True, **k) for i in f]  # noqa: E731
CER = lambda w, *f, z=1.35, v="tobogan": [CAM(v, i, fija=True, abierto=True, sigue=w, zoom=z) for i in f]  # noqa: E731
CORRE = lambda w, a, f, **k: WALK(w, a, f, correr=True, **k)  # noqa: E731
TEMB = lambda f, *ws: [A(w, "temblar", f) for w in ws]  # noqa: E731
TOB = lambda w, f, **k: JUEGO("tobogan", w, f, **k)  # noqa: E731
MONTE = (-2.3, -0.7)     # la montañita de arena, a la derecha del arenero
ARR = dict(ya=True, queda=True)
AIRE_D, AIRE_I = tob_pt(0.7, 1.95), tob_pt(0.5, -2.0)          # al lado de la torre, volando
VUELA = lambda w, a, f, z=1.5: WALK(w, a, f, alto=z, libre=True)  # noqa: E731
FIU = lambda f: [SFX("whoosh", f)]  # noqa: E731

S30 = [
    # 0 · GANCHO: el primer cuadro es la miniatura
    ("meadow", ["🛝"], "TOTO PIPO ZUMBI LULA:shy", [
        L("TOTO", "¡AAAAH! ¡Está altísimo!"),
        L("PIPO", "¡Tírate, Toto! ¡Yo te espero!"),
        L("TOTO", "¡No puedo! ¡Me tiemblan las patitas!"),
        L("ZUMBI", "¡Zzzí! ¡Cuenta hasta tres!"),
        L("TOTO", "¡Uno… dos… dos y medio…!"),
        L("LULA", "¡Ay, Toto! ¡No mires abajo!"),
        L("TOTO", "¡Miré abajo! ¡AAAAH!")]),
    ("SONGCLIP", "tobogan", 0, 11.8),
    # 2 · esa mañana… Toto presume
    ("meadow", ["🎉"], "TOTO PIPO ZUMBI LULA:happy ABU", [
        L("ZUMBI", "¡Zzzí! ¡Abrieron la plaza nueva!"),
        L("LULA", "¡Miren! ¡Un tobogán GIGANTE!"),
        L("PIPO", "¡Es más alto que mi casa!"),
        L("TOTO", "¡Bah! ¡Yo soy el más valiente!"),
        L("ABU", "¿Seguro, mi cielo? Es muy alto."),
        L("TOTO", "¡Facilísimo! ¡Mírenme todos!"),
        L(O, "¡Permiso! ¡Paso rápido! ¡Rapidísimo!")]),
    # 3 · Lolo, el caracol más veloz
    ("meadow", ["🐌"], f"{O} PIPO TOTO ZUMBI", [
        L("PIPO", "¿Quién habló? ¡Aquí! ¡Un caracol!"),
        L(O, "¡Soy Lolo! ¡Voy hasta arriba de todo!"),
        L("ZUMBI", "¡Zzzí! ¿Por el borde del tobogán?"),
        L(O, "¡Claro! ¡Soy muy pegajoso!"),
        L("TOTO", "¡Uf! ¡Así llegas mañana!"),
        L(O, "¡Miren qué velocidad! ¡Fiuuum!"),
        L("PIPO", "¡Ja, ja! ¿Se movió?")]),
    # 4 · Bombolín se tira primero
    ("meadow", ["🛝"], f"PIPO ZUMBI LULA:happy TOTO {O}", [
        L("PIPO", "¡Voy yo primero! ¡A subir!"),
        L("ZUMBI", "¡Zzzí! ¡Escalón, escalón y escalón!"),
        L("PIPO", "¡Llegué! ¡Desde aquí se ve todo!"),
        L("PIPO", "¡A la una, a las dos… fiuuu!"),
        L("LULA", "¡Uy, qué rápido baja!"),
        L("PIPO", "¡Qué cosquillas en la panza!")]),
    # 5 · la abuela cohete
    ("meadow", ["🚀"], f"ABU TOTO PIPO ZUMBI {O}", [
        L("ABU", "¡Abran paso a la abuela!"),
        L("TOTO", "¿Abu? ¿Tú también te tiras?"),
        L("ABU", "¡Desde que era una tortuguita!"),
        L("ABU", "¡Yujuuuuu!"),
        L("ZUMBI", "¡Zzzí! ¡Abu es un cohete!"),
        L("TOTO", "Glup… ¿Y ahora quién sigue?"),
        L("ALL", "¡TOTO!")]),
    # 6 · primer intento
    ("meadow", ["😨"], f"TOTO {O} ZUMBI LULA:calm PIPO", [
        L("TOTO", "¡Ja! ¡Un escaloncito… dos escaloncitos…!"),
        L("TOTO", "¡Uf! ¿Cuántos escalones faltan?"),
        L("PIPO", "¡Muy bien, Toto! ¡Ya casi!"),
        L("TOTO", "¡Uy, uy, uy! ¿Quién lo hizo crecer?")]),
    # 7 · lo que ve Toto
    ("meadow", ["🐜"], "TOTO PIPO ABU ZUMBI LULA:happy", [
        L("TOTO", "¡Todos se ven chiquititos!"),
        L("TOTO", "¡Abu parece una hormiguita!"),
        L("PIPO", "¡Aquí abajo, Toto! ¡Tírate!"),
        L("TOTO", "¡Glup! ¡El piso está lejísimos!")]),
    # 8 · se olvidó de algo
    ("meadow", ["🪜"], f"TOTO ZUMBI {O} PIPO", [
        L("ZUMBI", "¡Zzzí! ¡Uno, dos y… tres!"),
        L("TOTO", "¡Esperen! ¡Me… me olvidé de algo!"),
        L("TOTO", "¡Permiso! ¡Bajo por la escalera!"),
        L("ZUMBI", "¿Por la escalera? ¡Zzzí, qué raro!"),
        L(O, "¿Ya bajas? ¡Yo sigo subiendo! ¡Fiuuum!")]),
    # 9 · las excusas
    ("meadow", ["🌱"], "TOTO PIPO ZUMBI LULA:calm ABU", [
        L("PIPO", "¿Qué te olvidaste, Toto?"),
        L("TOTO", "¡De contar el pasto! ¡Uno, dos, tres…!"),
        L("ZUMBI", "¡Zzzí! ¡Hay un millón de pastitos!"),
        L("TOTO", "¡Y además me duele un cuernito!"),
        L("LULA", "¿Cuál cuernito te duele?"),
        L("TOTO", "¡Este! ¡No, este! ¡Los dos!"),
        L("ABU", "Mmm… yo creo que es otra cosa.")]),
    ("SONGCLIP", "tobogan", 23.66, 36.3),
    # 11 · el plan del globo
    ("meadow", ["🎈"], "TOTO PIPO ZUMBI LULA:happy", [
        L("TOTO", "¡Tengo un plan! ¡Un globo!"),
        L("TOTO", "¡Con un globo bajo flotando, suavecito!"),
        L("LULA", "¡Qué lindo! ¡Como yo!"),
        L("PIPO", "¡Toto, cuidado con tus cuernitos!"),
        L("TOTO", "¿Mis cuernitos? ¿Qué tienen?"),
        L("ZUMBI", "¡PUM! ¡Zzzay! ¡Explotó!"),
        L("TOTO", "¡Uy, uy, uy! ¡Se desinfló mi plan!")]),
    # 12 · la idea de Abu
    ("meadow", ["💡"], "ABU TOTO PIPO LULA:calm ZUMBI", [
        L("ABU", "Toto, ¿probamos algo más chiquito?"),
        L("TOTO", "¿Chiquito? ¡Yo no tengo miedo!"),
        L("ABU", "Primero lo chiquito. Después lo mediano."),
        L("PIPO", "¡Y al final, lo GIGANTE!"),
        L("TOTO", "¿Chiquito como… el subibaja?"),
        L("PIPO", "¡Te gano una carrera! ¡Vamos!")]),
    # 13 · lo más chiquito de todo: la arena
    ("meadow", ["🏖"], "TOTO PIPO ZUMBI LULA:happy", [
        L("PIPO", "¡Primero, la montañita de arena!"),
        L("TOTO", "¡Esta sí! ¡Es de mi tamaño!"),
        L("TOTO", "¡Me hago bolita y… ruedo, ruedo, ruedo!"),
        L("LULA", "¡Ay, qué lindo! ¡Una pelota peluda!"),
        L("TOTO", "¡Ptff! ¡Tengo arena en los cuernitos!"),
        L("ZUMBI", "¡Zzzí! ¡Pero bajaste! ¡Uno chiquito, listo!")]),
    # 14 · chiquito: el subibaja
    ("meadow", ["⚖"], "TOTO PIPO ZUMBI", [
        L("TOTO", "¡Ya me senté! ¡Arriba, subibaja!"),
        L("TOTO", "¡Arriba, dije! ¿Por qué no sube?"),
        L("ZUMBI", "¡Zzzí! ¡Porque falta un amigo!"),
        L("PIPO", "¡Voy yo! ¡Me siento aquí!"),
        L("TOTO", "¡Uy! ¡Subo! ¡Subo de verdad!"),
        L("PIPO", "¡Arriba tú! ¡Abajo yo!"),
        L("TOTO", "¡Mi panza hace cosquillas! ¡Ja, ja!"),
        L("ZUMBI", "¡Zzzí! ¡Arriba, abajo, arriba, abajo!")]),
    # 15 · Lolo va por la mitad
    ("meadow", ["💨"], f"{O} LULA:happy PIPO ZUMBI", [
        L(O, "¡Uf! ¡Qué velocidad! ¡Me despeino!"),
        L("LULA", "Lolo, si no tienes pelo."),
        L(O, "¡Se me voló de tan rápido!"),
        L("PIPO", "¿Y cuánto te falta?"),
        L(O, "¡Poquito! ¡Solo casi todo!"),
        L("ZUMBI", "¡Yo doy mil vueltas mientras! ¡Zzzí!")]),
    # 16 · mediano: el columpio
    ("meadow", ["🎠"], "TOTO PIPO LULA:happy ZUMBI", [
        L("TOTO", "¡Ahora lo mediano! ¡El columpio!"),
        L("PIPO", "¡Yo en este! ¡Tú en aquel!"),
        L("TOTO", "¡Despacito, despacito! ¡Uuuy!"),
        L("PIPO", "¡Estira las patas! ¡Y dobla las patas!"),
        L("TOTO", "¡Vuelo! ¡Soy un pájaro peludo!"),
        L("LULA", "¡Muy alto, Toto! ¡Casi me alcanzas!"),
        L("TOTO", "¡Veo las casitas! ¡Y veo los globos!"),
        L("PIPO", "¡Bravo! ¡Eso ya no es chiquito!")]),
    # 17 · las mismas cosquillas
    ("meadow", ["🦋"], "ABU TOTO PIPO ZUMBI LULA:happy", [
        L("TOTO", "¿Vieron? ¡Subí alto y me reí!"),
        L("ABU", "¿Y qué hizo tu panza?"),
        L("TOTO", "¡Cosquillas de susto! ¡Y después, de risa!"),
        L("ABU", "¡Son las mismas cosquillas, mi cielo!"),
        L("PIPO", "¡Prueba tú! ¡Salta y siente tu panza!"),
        L("ALL", "¡Boing, boing, boing!"),
        L("TOTO", "¡Listo! ¡Ahora sí, voy al GIGANTE!")]),
    ("SONG", "tobogan"),
    # 19 · tercer intento: con los ojos cerrados
    ("meadow", ["🙈"], f"TOTO PIPO ZUMBI {O} LULA:calm", [
        L("TOTO", "¡Ahora tengo un truco buenísimo!"),
        L("PIPO", "¿Qué truco, Toto?"),
        L("TOTO", "¡Cierro los ojos! ¡Así no está alto!"),
        L("TOTO", "¿Ya llegué abajo?"),
        L("ZUMBI", "¡No, Toto! ¡Zzzí! ¡Sigues arriba!"),
        L("TOTO", "¿Arriba? ¡AAAAH! ¡Sigue altísimo!"),
        L("TOTO", "¡Permiso, permiso! ¡Otra vez la escalera!")]),
    # 20 · la verdad
    ("meadow", ["💙"], "TOTO PIPO LULA:calm ABU ZUMBI", [
        L("TOTO", "Dije que era el más valiente…"),
        L("TOTO", "…pero me da mucho miedo."),
        L("PIPO", "¡A mí también me dio miedo!"),
        L("TOTO", "¿A ti? ¡Pero te tiraste!"),
        L("PIPO", "¡Con miedo y todo! ¡Fiuuu!"),
        L("LULA", "¿Quieres un abrazo de nube?"),
        L("TOTO", "Sí. Uno grandote, por favor.")]),
    # 21 · cada uno tiene su miedo
    ("meadow", ["🫣"], "LULA:shy ZUMBI PIPO ABU TOTO", [
        L("LULA", "¿Sabes? ¡A mí me asustan los truenos!"),
        L("ZUMBI", "¡Zzzí! ¡Y a mí, los ruidos raros!"),
        L("PIPO", "¡A mí, el agua en los ojos!"),
        L("TOTO", "¿Y tú, Abu? ¿Tienes miedo?"),
        L("ABU", "¡Sí! ¡A las cosquillas en las patas!"),
        L("TOTO", "¿A las cosquillas? ¡Ji, ji! ¡Cosquillitas!"),
        L("ABU", "¡Ja, ja, ja! ¡Nooo! ¡Me rindo!")]),
    # 22 · Lolo llegó… y mira abajo
    ("meadow", ["🏁"], f"{O} ZUMBI LULA:happy PIPO TOTO", [
        L("ZUMBI", "¡Miren! ¡Zzzí! ¡Lolo ya llegó!"),
        L(O, "¡Gané! ¡Soy el más rápido del mundo!"),
        L("PIPO", "¡Bravo, Lolo! ¡Ahora tírate!"),
        L(O, "¡Allá voy! ¡A la una, a las…!"),
        L(O, "¡Ay, caracoles! ¡Está altísimo!"),
        L("LULA", "¡Ay, no! ¡Se asustó!")]),
    # 23 · cerrado por susto
    ("meadow", ["🐚"], f"{O} ZUMBI PIPO LULA:calm TOTO", [
        L(O, "¡Aquí no hay nadie! ¡Está cerrado!"),
        L("ZUMBI", "¡Yo lo bajo! ¡Zzzí! ¡Vuelo, vuelo!"),
        L("ZUMBI", "¡Uf! ¡Está pegado como un chicle!"),
        L("LULA", "¿Te soplo un vientito? ¡Fiuuu!"),
        L(O, "¡Nooo! ¡Vientito no!"),
        L("PIPO", "¡Lolo! ¡Tírate! ¡No pasa nada!"),
        L(O, "¡Eso dices tú, que no tienes miedo!")]),
    ("SONGCLIP", "tobogan", 47.2, 60.2, "ESCENAS_TOBOGAN_TARDE"),
    # 25 · uno que sí sabe
    ("meadow", ["🧡"], f"TOTO PIPO ABU LULA:calm ZUMBI {O}", [
        L("ABU", "Pronto se va el sol. ¿Qué hacemos?"),
        L("TOTO", "Yo sé qué siente Lolo."),
        L("TOTO", "¡Lolo! ¡Yo también tengo miedo!"),
        L(O, "¿Tú? ¿Con esos cuernos tan fuertes?"),
        L("TOTO", "¡Sí! ¡Un miedo grandote y peludo!"),
        L(O, "Entonces… ¿vienes conmigo?"),
        L("TOTO", "¡Voy! ¡Con miedo y todo!")]),
    # 26 · los escalones
    ("meadow", ["🪜"], "TOTO PIPO LULA:happy ZUMBI ABU", [
        L("PIPO", "¡Ayúdanos! ¡Cuenta los escalones con Toto!"),
        L("TOTO", "¡Uno! ¡Chiquito, como el subibaja!"),
        L("TOTO", "¡Dos! ¡Mediano, como el columpio!"),
        L("ALL", "¡Tres! ¡Cuatro! ¡Cinco! ¡Y SEIS!")]),
    # 27 · dos miedosos arriba
    ("meadow", ["🤝"], f"TOTO {O} ZUMBI", [
        L("TOTO", "Hola, Lolo. Aquí estoy."),
        L(O, "¿Te tiemblan las patitas?"),
        L("TOTO", "¡Las dos! ¿Y a ti?"),
        L(O, "¡A mí me tiembla mi única patita!"),
        L("TOTO", "¡Ja, ja! ¿Miramos juntos? ¡Un ojito!")]),
    # 28 · lo que se ve desde arriba
    ("meadow", ["🌅"], f"PIPO ABU LULA:happy ZUMBI TOTO {O}", [
        L(O, "¡Ooooh! ¡Se ve toda la plaza!"),
        L("TOTO", "¡Y nuestros amigos! ¡Nos saludan!"),
        L("PIPO", "¡Aquí estamos! ¡Los esperamos!"),
        L("LULA", "¡Sin apuro! ¡Cuando ustedes quieran!")]),
    # 29 · ¡uno, dos y TRES!
    ("meadow", ["🎢"], f"TOTO ZUMBI PIPO LULA:happy ABU", [
        L("TOTO", "¡Sube a mi cabeza! ¡Agárrate fuerte!"),
        L("PIPO", "¡Cuenta con Toto! ¡Bien fuerte!"),
        L("ALL", "¡Uno… dos… y TRES!"),
        L("TOTO", "¡FIUUUUU!"),
        L("ZUMBI", "¡Zzzí! ¡Lo hizo! ¡Lo hizo!")]),
    # 30 · ¡otra vez!
    ("meadow", ["🥳"], f"TOTO {O} PIPO ABU LULA:happy ZUMBI", [
        L("PIPO", "¡Toto! ¡Te tiraste!"),
        L("TOTO", "¡Me tiré! ¡Me tiré yo!"),
        L("ABU", "¿Y el miedo, mi cielo?"),
        L("TOTO", "¡Vino conmigo! ¡Y se rio también!"),
        L(O, "¡Otra vez! ¡Yo subo rapidísimo!"),
        L("TOTO", "¡Ja, ja! ¡Mejor te llevo yo!")]),
    # 31 · el tren de amigos
    ("meadow", ["🚂"], f"PIPO ABU TOTO ZUMBI LULA:happy", [
        L("ZUMBI", "¡Zzzí! ¡Un tren de amigos!"),
        L("PIPO", "¡Primero yo! ¡Fiuuu!"),
        L("ABU", "¡Ahora la abuela! ¡Yujuuu!"),
        L("LULA", "¡Y faltan los más valientes!"),
        L("TOTO", "¡Allá vamos, Lolo! ¡Fiuuuuu!"),
        L("ALL", "¡Otra vez! ¡Otra vez!")]),
    ("SONGCLIP", "tobogan", 84.0, 96.9, "ESCENAS_TOBOGAN_FIN"),
    # 33 · se va el sol
    ("meadow", ["🌇"], f"TOTO PIPO ABU LULA:calm ZUMBI {O}", [
        L("LULA", "El sol ya se va a dormir."),
        L("TOTO", "Tuve miedo… y me tiré igual."),
        L("ABU", "¡Eso es ser valiente, mi cielo!"),
        L("PIPO", "¡Dilo con nosotros! ¡Un, dos, tres…"),
        L("ALL", "¡A descubrir otra vez!"),
        L("ZUMBI", "¡Zzzí! ¿Y Lolo? ¿Ya se fue?"),
        L(O, "¡Ya casi salgo de la plaza! ¡Fiuuum!"),
        L("TOTO", "¡Ja, ja, ja! ¡Hasta mañana, Lolo!")]),
]

# lugares cómodos en la vista «tobogan» (el tobogán baja en diagonal: su final queda en (−3,4; 2,8))
P1, P5, PA = (-0.9, 2.35), (-2.0, 3.4), (-6.8, 2.1)     # a la derecha del tobogán (sin taparlo), al lado, y a la izquierda, detrás del arenero
LI, LD, ZE = (-7.4, 2.8), (-2.2, 4.8), tob_pt(-2.1, -2.0)     # Lula a la izquierda o a la derecha, y Zumbi al lado de la escalera
EN = lambda k: f"borde{k}"  # noqa: E731
SUBE_LOLO = lambda a, f: WALK(O, EN(a), f, alto=0, libre=True)  # noqa: E731

STAGE30 = {
    0: [*_P, *AB("arriba", 0), *AB("tobogan", 1), *AB("arriba", 2, 3, 4, 5, 6), *_cast(("PIPO", P1), ("LULA", (-0.7, 3.4)), ("ZUMBI", AIRE_D)), TOB("TOTO", 0, **ARR),
        CARA("TOTO", "miedo", 0, 6), *TEMB(0, "TOTO"), A("PIPO", "saltitos", 1), *TEMB(2, "TOTO"), VUELA("ZUMBI", AIRE_D, 0), VUELA("LULA", AIRE_I, 1, 1.4), A("ZUMBI", "saltitos", 3),
        A("TOTO", "mirar_camara", 4), *TEMB(6, "TOTO"), SFX("suspenso", 0), SFX("boing", 6)],
    2: [*_P, *AB("general", 0, 1), *AB("tobogan", 2, 5, 6), CAM("general", 3), CAM("general", 4), *_cast(("TOTO", (-2.7, 1.8)), ("PIPO", (-0.7, 1.9)), ("ZUMBI", (1.6, 1.2)), ("LULA", (3.4, 1.4)), ("ABU", (0.9, -0.9)), (O, tob_pt(4.6, -1.3))),
        A("ZUMBI", "girar", 0), A("LULA", "senalar", 1, hacia="izquierda"), A("PIPO", "senalar", 2, hacia="izquierda"), A("PIPO", "saltitos", 0), A("TOTO", "saltar_alto", 3), A("TOTO", "mirar_camara", 3), A("TOTO", "saltitos", 5), CARA("TOTO", "sorpresa", 6)],
    3: [*_P, *AB("tobogan", 0, 4, 6), *CER(O, 1, 3, 5, z=1.9), *CER(O, 2, z=1.5), *_cast((O, EN(0)), ("PIPO", P1), ("TOTO", P5), ("ZUMBI", (-5.9, 1.4))),
        CARA("PIPO", "sorpresa", 0), A("PIPO", "senalar", 0, hacia=O), A(O, "saltitos", 1), A("TOTO", "mirar_camara", 4), WALK(O, EN(1), 5, alto=0.72, libre=True), SFX("whoosh", 5), CARA("PIPO", "risa", 6), A("PIPO", "carcajada", 6)],
    4: [*_P, *AB("tobogan", 4, 5), *AB("escalera", 0, 1), *AB("arriba", 2, 3), *_cast(("PIPO", tob_pt(-2.9, -0.8)), ("TOTO", P5), ("LULA", (-0.4, 2.2)), ("ZUMBI", (-6.8, 2.0)), (O, EN(1))),
        TOB("PIPO", 0, para=4), VUELA("ZUMBI", ZE, 0, 1.3), A("PIPO", "mirar_camara", 2), *FIU(4), CARA("LULA", "sorpresa", 4), CARA("PIPO", "risa", 5), A("PIPO", "saltitos", 5)],
    5: [*_P, *AB("escalera", 0), *AB("tobogan", 1, 3, 4, 5, 6), *AB("arriba", 2), *_cast(("ABU", tob_pt(-2.9, -0.8)), ("TOTO", (-0.9, 3.8)), ("PIPO", (-5.3, 2.6)), ("ZUMBI", (-6.9, 2.0)), (O, EN(1))),
        TOB("ABU", 0, para=3), CARA("TOTO", "sorpresa", 1), *FIU(3), A("ZUMBI", "girar", 4), CARA("TOTO", "miedo", 5), A("TOTO", "temblar", 5), A("PIPO", "senalar", 6, hacia="TOTO"), A("ZUMBI", "senalar", 6, hacia="TOTO"), CARA("TOTO", "miedo", 6)],
    6: [*_P, *AB("escalera", 0, 1), *AB("tobogan", 2), *AB("arriba", 3), *_cast(("TOTO", tob_pt(-2.7, -0.9)), ("PIPO", P1), ("LULA", LI), ("ZUMBI", (-5.6, 2.4)), (O, EN(2))),
        TOB("TOTO", 0, sube=8.5, queda=True), CARA("TOTO", "sorpresa", 1), A("PIPO", "aplaudir", 2), CARA("TOTO", "miedo", 3), *TEMB(3, "TOTO"), SFX("suspenso", 3)],
    7: [*_P, *AB("cima", 0, 1, 2), *AB("arriba", 3), *_cast(("PIPO", (-2.0, 0.6)), ("ABU", (-3.9, -0.4)), ("ZUMBI", (-0.8, 1.9)), ("LULA", (-5.6, 0.4))), TOB("TOTO", 0, **ARR),
        A("PIPO", "brazos_arriba", 0), A("ZUMBI", "saltitos", 0), A("ABU", "mirar_camara", 1), A("PIPO", "saltitos", 2), CARA("TOTO", "miedo", 3), *TEMB(3, "TOTO"), SFX("suspenso", 1)],
    8: [*_P, *AB("arriba", 0, 1), *AB("escalera", 2, 3), *CER(O, 4, z=1.7), *_cast(("ZUMBI", AIRE_D), ("PIPO", P1), (O, EN(2))), TOB("TOTO", 0, ya=True, para=2, vuelve=True), VUELA("ZUMBI", AIRE_D, 0),
        A("ZUMBI", "saltitos", 0), CARA("TOTO", "verguenza", 1), VUELA("ZUMBI", ZE, 2, 1.3), WALK(O, EN(3), 4, alto=1.2, libre=True), SFX("whoosh", 4)],
    9: [*_P, *AB("general", 0, 1, 4), *[CAM("general", k) for k in (2, 3, 5, 6)], *_cast(("TOTO", (-1.4, -0.4)), ("PIPO", (0.5, 0.2)), ("ZUMBI", (-3.2, 0.5)), ("LULA", (2.6, 0.6)), ("ABU", (4.5, -0.2))),
        A("TOTO", "agacharse", 1), A("ZUMBI", "girar", 2), CARA("TOTO", "verguenza", 3), A("TOTO", "senalar", 5, hacia="cielo"), A("TOTO", "saltitos", 5), A("ABU", "mirar_camara", 6)],
    11: [*_P, *AB("general", 0, 1, 2, 5), *[CAM("general", k) for k in (3, 4, 6)], *_cast(("TOTO", (-0.9, -0.2)), ("PIPO", (3.1, 0.2)), ("ZUMBI", (-3.0, 0.6)), ("LULA", (5.2, 0.9))),
         ON("globo30", "TOTO", 0, 4, at=(0.24, -0.42), w=0.6, magia=True), ON("pop30", "TOTO", 5, 5, at=(0.24, -0.42), w=0.95, magia=True), A("TOTO", "saltitos", 1), A("LULA", "girar", 2), CARA("PIPO", "miedo", 3), A("PIPO", "senalar", 3, hacia="TOTO"), A("TOTO", "saltar_alto", 4),
         SFX("crash", 5), CARA("ZUMBI", "sorpresa", 5), CARA("TOTO", "sorpresa", 5), CARA("TOTO", "verguenza", 6)],
    12: [*_P, *AB("general", 0, 5), *[CAM("general", k) for k in (1, 2, 3, 4)], *_cast(("ABU", (1.4, -0.6)), ("TOTO", (-0.9, 0.0)), ("PIPO", (3.4, 0.4)), ("LULA", (-3.4, 0.6)), ("ZUMBI", (5.0, 0.8))),
         CARA("TOTO", "sorpresa", 1), A("TOTO", "mirar_camara", 1), A("ABU", "agacharse", 2), A("PIPO", "brazos_arriba", 3), A("TOTO", "senalar", 4, hacia="derecha"), CORRE("PIPO", (6.4, 1.2), 5), CORRE("TOTO", (4.2, 1.0), 5)],
    13: [*_P, *AB("arenero", 0, 1, 2, 3, 4, 5), *_cast(("TOTO", (-4.6, -2.0)), ("PIPO", (-6.9, -1.3)), ("ZUMBI", (-4.0, 1.8)), ("LULA", (-7.6, 0.4))),
         A("PIPO", "senalar", 0, hacia="derecha"), A("TOTO", "saltitos", 1), G("monte30", MONTE, 0.8, 0, solido=False), WALK("TOTO", (MONTE[0], MONTE[1] - 0.03), 1, alto=0.5, libre=True), A("TOTO", "rodar", 2), WALK("TOTO", (-4.6, -2.1), 2), CARA("LULA", "risa", 3), A("LULA", "saltitos", 3), CARA("TOTO", "sorpresa", 4), A("TOTO", "temblar", 4),
         A("ZUMBI", "girar", 5), CARA("TOTO", "risa", 5)],
    14: [*_P, *AB("subibaja", 0, 1, 2, 3, 4, 5, 6, 7), *_cast(("TOTO", (4.5, 1.7)), ("PIPO", (8.9, 1.2)), ("ZUMBI", (6.3, 4.6))), JUEGO("subibaja_izq", "TOTO", 0, **ARR), JUEGO("subibaja_der", "PIPO", 3, hasta=9),
         CARA("TOTO", "sorpresa", 1), A("ZUMBI", "senalar", 2, hacia="PIPO"), CARA("TOTO", "sorpresa", 4), CARA("TOTO", "risa", 6), VUELA("ZUMBI", (6.3, 4.6), 2, 1.7), A("ZUMBI", "saltitos", 7)],
    15: [*_P, *CER(O, 0, 2, z=1.8), *AB("tobogan", 1, 3, 5), *CER(O, 4, z=1.8), *_cast((O, EN(4)), ("LULA", (-6.6, 1.8)), ("PIPO", P1), ("ZUMBI", P5)), VUELA("LULA", (-7.4, 2.6), 0, 1.5),
         A(O, "saltitos", 0), WALK(O, EN(5), 2, alto=1.75, libre=True), SFX("whoosh", 2), CARA("PIPO", "risa", 4), A("ZUMBI", "girar", 5)],
    16: [*_P, *AB("columpio", 0, 1, 2, 3, 4, 5, 6, 7), *_cast(("TOTO", (-0.9, 2.4)), ("PIPO", (2.9, 2.4)), ("LULA", (-3.3, 4.8)), ("ZUMBI", (4.7, 4.4))), JUEGO("columpio_izq", "TOTO", 0, hasta=9), JUEGO("columpio_der", "PIPO", 1, hasta=9, fuerza=0.8),
         CARA("TOTO", "miedo", 2), CARA("TOTO", "risa", 4), VUELA("LULA", (-3.4, 5.4), 3, 1.9), A("LULA", "saltitos", 5), CARA("LULA", "sorpresa", 5), A("ZUMBI", "saltitos", 6)],
    17: [*_P, *AB("general", 0, 4, 5, 6), *[CAM("general", k) for k in (1, 2, 3)], *_cast(("ABU", (1.7, -0.7)), ("TOTO", (-0.6, -0.2)), ("PIPO", (-2.7, 0.2)), ("ZUMBI", (3.9, 0.5)), ("LULA", (-4.9, 0.7))),
         A("TOTO", "saltar_alto", 0), CARA("TOTO", "risa", 2), A("PIPO", "mirar_camara", 4), *[A(w, "saltar_alto", 5) for w in ("TOTO", "PIPO", "ZUMBI", "LULA")], SFX("boing", 5), CORRE("TOTO", (-3.4, 1.4), 6)],
    19: [*_P, *AB("arriba", 0, 2, 3, 5), *AB("tobogan", 1), *CER("TOTO", 4, z=1.3), *AB("escalera", 6), *_cast(("PIPO", P1), ("LULA", LI), ("ZUMBI", AIRE_D), (O, EN(6))), TOB("TOTO", 0, ya=True, para=6, vuelve=True), VUELA("ZUMBI", AIRE_D, 0),
         A("PIPO", "mirar_camara", 1), A("TOTO", "dormir", 2, hasta=4, zetas=False), CARA("TOTO", "miedo", 5), *TEMB(5, "TOTO"), SFX("boing", 5)],
    20: [*_P, *AB("general", 0, 5), *[CAM("general", k) for k in (1, 2, 3, 4, 6)], *_cast(("TOTO", (-0.4, -0.4)), ("PIPO", (1.7, 0.0)), ("LULA", (-3.0, 0.4)), ("ABU", (4.2, -0.3)), ("ZUMBI", (6.0, 0.8))),
         CARA("TOTO", "verguenza", 0, 1), CARA("TOTO", "sorpresa", 3), A("PIPO", "brazos_arriba", 4), WALK("LULA", (-1.9, -0.1), 5), A("LULA", "abrazar", 6, hacia="TOTO")],
    21: [*_P, *AB("general", 0, 3, 5, 6), *[CAM("general", k) for k in (1, 2, 4)], *_cast(("TOTO", (-0.5, -0.4)), ("PIPO", (-2.7, 0.1)), ("LULA", (-4.9, 0.6)), ("ABU", (1.8, -0.6)), ("ZUMBI", (4.4, 0.5))),
         A("LULA", "temblar", 0), SFX("trueno", 0, at="fin"), A("ZUMBI", "temblar", 1), A("PIPO", "agacharse", 2), A("TOTO", "senalar", 3, hacia="ABU"), CARA("ABU", "verguenza", 4), CARA("TOTO", "risa", 5), A("TOTO", "balancearse", 5),
         WALK("TOTO", (0.3, -0.6), 5), CARA("LULA", "risa", 6), CARA("ABU", "risa", 6), A("ABU", "carcajada", 6), CARA("TOTO", "risa", 6)],
    22: [*_T, *AB("tobogan", 0, 2), *AB("arriba", 1, 3, 4, 5), *_cast((O, EN(8)), ("PIPO", P1), ("TOTO", P5), ("ZUMBI", (-6.4, 1.6)), ("LULA", (-7.2, 3.0))), A("ZUMBI", "senalar", 0, hacia="cielo"), VUELA("ZUMBI", AIRE_D, 0),
         WALK(O, EN(9), 0, alto=2.38, libre=True), A(O, "saltitos", 1), SFX("tada", 1), A("PIPO", "aplaudir", 2), *TEMB(4, O), SFX("suspenso", 4), VUELA("LULA", AIRE_I, 3, 1.4), CARA("LULA", "sorpresa", 5)],
    23: [*_T, POSE(O, "Lolo escondido", 0, 6), *AB("arriba", 0, 1, 2, 3, 4), *AB("tobogan", 5), *AB("arriba", 6), *_cast((O, EN(9)), ("ZUMBI", AIRE_D), ("LULA", AIRE_I), ("PIPO", P1), ("TOTO", P5)), VUELA("ZUMBI", AIRE_D, 0), VUELA("LULA", AIRE_I, 0, 1.4),
         SFX("plop", 0), *TEMB(0, O), VUELA("ZUMBI", tob_pt(0.3, 0.1), 1, 2.1), A("ZUMBI", "temblar", 2), VUELA("ZUMBI", AIRE_D, 3), A("LULA", "estirarse", 3), SFX("whoosh", 3), *TEMB(4, O), A("PIPO", "saltitos", 5)],
    25: [*_T, POSE(O, "Lolo escondido", 0, 5), *AB("tobogan", 0, 1, 2, 4, 6), *AB("arriba", 3, 5), *_cast(("TOTO", (-2.0, 1.5)), ("PIPO", P1), ("ABU", PA), ("LULA", LD), ("ZUMBI", (-6.5, 3.8)), (O, EN(9))),
         A("TOTO", "mirar_camara", 1), A("TOTO", "senalar", 2, hacia="cielo"), A("TOTO", "brazos_arriba", 4), CORRE("TOTO", tob_pt(-0.9, -2.2), 6)],
    26: [*_T, *AB("escalera", 0, 1, 2, 3), *_cast(("TOTO", tob_pt(-2.7, -0.9)), ("PIPO", tob_pt(-2.6, -2.4)), ("ZUMBI", ZE), ("LULA", LI), ("ABU", tob_pt(-0.4, -3.6))), TOB("TOTO", 1, trepa=False, sube=13.5, queda=True), VUELA("ZUMBI", tob_pt(-1.2, -1.9), 0, 1.7),
         A("PIPO", "mirar_camara", 0), A("PIPO", "aplaudir", 3)],
    27: [*_T, *AB("arriba", 0, 1, 2, 3, 4), *_cast((O, EN(9)), ("ZUMBI", AIRE_D)), TOB("TOTO", 0, **ARR), VUELA("ZUMBI", AIRE_D, 0), *TEMB(1, O), *TEMB(2, "TOTO"), *TEMB(3, O), CARA("TOTO", "risa", 4)],
    28: [*_T, *AB("cima", 0, 1, 2, 3), *_cast(("PIPO", (-2.0, 0.6)), ("ABU", (-3.9, -0.4)), ("ZUMBI", (-0.8, 1.9)), ("LULA", (-5.6, 0.4)), (O, EN(9))), TOB("TOTO", 0, **ARR), A("PIPO", "brazos_arriba", 1), A("ABU", "saltitos", 1), A("ZUMBI", "girar", 1), A("PIPO", "saltitos", 2), A("LULA", "saltitos", 3)],
    29: [*_T, *AB("arriba", 0, 2), *AB("tobogan", 1, 3, 4), *_cast(("PIPO", P1), ("LULA", LD), ("ABU", PA), ("ZUMBI", (-6.5, 3.8))), TOB("TOTO", 0, ya=True, para=3),
         ON("lolo30", "TOTO", 0, at=(0.0, 0.0), w=0.36, magia=True), A("PIPO", "mirar_camara", 1), *FIU(3), CARA("TOTO", "risa", 4), *[A(w, "saltar_alto", 4) for w in ("ZUMBI", "PIPO", "LULA")], SFX("tada", 4)],
    30: [*_T, *AB("tobogan", 0, 1, 4), *AB("tobogan", 2, 3, 5), *_cast(("TOTO", (-2.7, 1.6)), (O, (-3.9, 0.7)), ("PIPO", P1), ("ABU", PA), ("LULA", LD), ("ZUMBI", (-6.5, 3.8))),
         A("PIPO", "brazos_arriba", 0), A("TOTO", "saltar_alto", 1), CARA("TOTO", "risa", 3), A(O, "saltitos", 4), CARA("TOTO", "risa", 5), WALK(O, (-3.7, 0.95), 4)],
    31: [*_T, *AB("tobogan", 0, 1, 2, 4, 5), *AB("arriba", 3), *_cast(("PIPO", tob_pt(-2.7, -0.6)), ("ABU", tob_pt(-3.3, -1.2)), ("ZUMBI", (-6.4, 1.4)), ("LULA", LI), ("TOTO", tob_pt(-3.9, -0.3))), TOB("PIPO", 0, ya=True, para=1), TOB("ABU", 0, para=2), TOB("TOTO", 1, para=4),
         *FIU(1), *FIU(2), *FIU(4), WALK("PIPO", P1, 2), WALK("ABU", (-1.9, 3.6), 3), VUELA("LULA", AIRE_I, 1, 1.4), ON("lolo30", "TOTO", 0, at=(0.0, 0.0), w=0.36), *[A(w, "saltar_alto", 5) for w in ("PIPO", "ZUMBI")]],
    33: [*_T, *AB("general", 0, 4, 5, 6), *[CAM("general", k) for k in (1, 2, 3, 7)], *_cast(("TOTO", (-0.6, -0.3)), ("PIPO", (-2.6, 0.2)), ("ABU", (1.5, -0.7)), ("LULA", (-4.7, 0.7)), ("ZUMBI", (3.4, 0.4)), (O, (4.6, -2.0))),
         A("LULA", "bostezar", 0), A("TOTO", "mirar_camara", 1), A("PIPO", "mirar_camara", 3), *[A(w, "saltar_alto", 4) for w in ("TOTO", "PIPO", "ZUMBI")], A("ZUMBI", "girar", 5), WALK(O, (4.95, -2.05), 6), SFX("whoosh", 6), CARA("TOTO", "risa", 7), A("TOTO", "saltitos", 7)],
}

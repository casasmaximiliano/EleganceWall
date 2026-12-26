"""Día 29 (lunes 28/12, 17:00): «Zumbi oyó un RUIDO en la oscuridad» — historia 100 % original.
Título: «Zumbi oyó un RUIDO en la oscuridad 🔦 Capítulo completo | Bombolín y sus amigos».

Subnicho: miedo a la oscuridad y a los ruidos (cuando miro qué es, el miedo se achica).
Los amigos duermen en la casa del árbol y algo hace «toc, toc… ¡uuuh!». Buscan al monstruo y encuentran, uno por uno, sus
PROPIOS ruidos: la panza de Toto, los ronquidos de Abu y los soplidos de Lula. Pero el «uuuh» sigue. Es Nino, un mapache
bebé: Toto, jugando, tapó con una piedra la puerta de su tronco (el chico lo vio en la escena 2 y ellos no). El tronco agranda
su voz… y él también tenía miedo: los monstruos que oía eran ellos. El problema del título se resuelve al final.
Escenarios: noche_bosque y bosque (3d/bosque.py). Nino: 3d/mapache.py. Objetos: 3d/objetos29.py. Canción: canciones/linterna.
"""
from eps_26_nuevo import A, CAM, CARA, G, GIRO, L, MU, ON, POSE, SFX, WALK, _cast, _vuela
from juegos import JUEGO
from vivos import OBJ

N, NE = "G:Nino", "G:Nino eco"     # NE = su voz adentro del tronco (grave y con eco): se oye y no se ve
UH = "¡Uuuuh… uuuuh…!"
_N = [MU, dict(mode="theme", name="noche_bosque")]
_D = [MU, dict(mode="theme", name="bosque")]
GF, BO, CA, IZ, DE = CAM("general"), CAM("boca"), CAM("casa"), CAM("izq"), CAM("der")
AB = lambda v, *f: [CAM(v, k, fija=True, abierto=True) for k in f]  # noqa: E731
CORRE = lambda w, a, f, **k: WALK(w, a, f, correr=True, **k)  # noqa: E731
BOCA = (-6.41, 1.75)               # delante de la puerta del tronco


def B(f, r):
    """Un lugar en la vista «boca»: f = lejos de la cámara, r = a la derecha (− izquierda). El tronco está en f = 6,5."""
    return (round(-0.9 - 0.909 * f + 0.417 * r, 2), round(-1.0 + 0.417 * f + 0.909 * r, 2))


LADO = B(4.7, 1.7)                 # la piedra corrida, al costado
LINT = lambda w="PIPO", f=0, h=None: ON("flashlight", w, f, h, w=0.34)  # noqa: E731


def ROCA(at=BOCA, frm=0, hasta=None, **kw):
    return G("roca29", at, 0.92, frm, hasta, mostrar=False, **kw)


def OSC(*luces, caras=0.2, alpha=0.62, frm=0, hasta=None):
    d = dict(mode="apagon", frm=frm, luces=list(luces), caras=caras, alpha=alpha)
    if hasta is not None:
        d["hasta"] = hasta
    return d


LUZ = lambda w="PIPO", r=0.34: dict(who=w, dx=0.05, dy=0.05, r=r, calida=True)  # noqa: E731

S29 = [
    # 0 · GANCHO: el primer cuadro es la miniatura
    ("night", ["🔦"], "ZUMBI TOTO PIPO LULA:shy", [
        L(NE, UH),
        L("ZUMBI", "¡Zzzí! ¿Oyeron eso?"),
        L("TOTO", "¡Yo no fui! ¡Fue la oscuridad!"),
        L("PIPO", "¡Rápido, la linterna! ¡Clic!"),
        L("LULA", "¡Ay! ¡Hay dos ojos brillantes!"),
        L("TOTO", "¡AAAAH! ¡Un monstruo!")]),
    ("SONGCLIP", "linterna", 0, 11.9),
    # 2 · unas horas antes… la piedra (el chico ve lo que ellos no)
    ("night", ["🪨"], "TOTO PIPO ZUMBI", [
        L("PIPO", "¡Hoy dormimos en el bosque! ¡Yupi!"),
        L("TOTO", "¡Miren qué fuerte soy! ¡Empujo una piedra!"),
        L("ZUMBI", "¡Zzzí! ¡Rueda, rueda, rueda!"),
        L("TOTO", "¡Listo! ¡Quedó junto al tronco!"),
        L("PIPO", "¡Vamos, Toto! ¡La casa del árbol!"),
        L("TOTO", "¡Voy, voy, voy!")]),
    # 3 · buenas noches, Abu
    ("night", ["🏮"], "ABU PIPO TOTO ZUMBI LULA:happy", [
        L("ABU", "Yo duermo aquí, junto al farol."),
        L("ABU", "¡Adentro de mi caparazón, calentita!"),
        L("LULA", "¡Buenas noches, Abu! ¡Yo floto arriba!"),
        L("TOTO", "¡Yo traje mi osito! ¡Y mucha hambre!"),
        L("ZUMBI", "¿Y si en la noche oigo algo?"),
        L("PIPO", "¡Lo buscamos juntos, con la linterna!"),
        L("PIPO", "¿Nos ayudas? ¡Haz clic con el dedo!")]),
    # 4 · a trepar
    ("night", ["🪜"], "TOTO PIPO ZUMBI LULA:happy", [
        L("PIPO", "¡Arriba, Toto! ¡Un escalón, dos escalones!"),
        L("TOTO", "¡Trepo, trepo! ¡Soy un mono!"),
        L("ZUMBI", "¡Zzzí! ¡Yo llego primero volando!"),
        L("TOTO", "¡Llegué! ¡Uy, qué alto!"),
        L("LULA", "¡Desde aquí se ve la luna!"),
        L("TOTO", "¡Buenas noches, luna! ¡Buenas noches, bosque!")]),
    # 5 · el primer ruido
    ("night", ["😴"], "ZUMBI TOTO PIPO", [
        L("PIPO", "Aaauh… a dormir. Shhh…"),
        L("TOTO", "Buenas noches, osito…"),
        L("ZUMBI", "Yo no puedo dormir. Está muy oscuro…"),
        L(NE, "¡Toc, toc, toc! ¡Uuuuh!"),
        L("ZUMBI", "¡Zzzay! ¡Un RUIDO! ¡Despierten!"),
        L("PIPO", "¿Qué pasa, Zumbi? ¿Qué oíste?"),
        L("ZUMBI", "¡Un monstruo! ¡Hace toc, toc, uuuh!"),
        L("TOTO", "¿Un monstruo? ¿Con cuántos dientes?")]),
    # 6 · la panza de Toto
    ("night", ["🍪"], "TOTO ZUMBI PIPO", [
        L("PIPO", "¡Shhh! Escuchemos todos…"),
        L("ZUMBI", "¡Otro ruido! ¡Hizo GRRR!"),
        L("PIPO", "¡Está muy cerca! ¡Clic!"),
        L("ZUMBI", "¡Zzzí! ¡Sale de… sale de… TOTO!"),
        L("TOTO", "¿De mí? ¿Yo soy el monstruo?"),
        L("PIPO", "¡Ja, ja! ¡Es tu panza, Toto!"),
        L("TOTO", "¡Uy! ¡Mi panza quiere una galleta!"),
        L("TOTO", "¡Ñam, ñam! ¡Monstruo contento!")]),
    ("SONGCLIP", "linterna", 23.86, 35.8),
    # 8 · sigue el uuuh: hay que bajar
    ("night", ["👂"], "ZUMBI PIPO TOTO", [
        L("ZUMBI", "Entonces… ¿ya no hay ruidos?"),
        L(NE, UH),
        L("TOTO", "¡Esa no fue mi panza! ¡Lo juro!"),
        L("PIPO", "¡Viene de allá abajo!"),
        L("ZUMBI", "¿Y hay que bajar? ¿A lo oscuro?"),
        L("PIPO", "¡Juntitos! Y con la linterna.")]),
    # 9 · la montañita que ronca
    ("night", ["🐢"], "PIPO ZUMBI TOTO ABU", [
        L("PIPO", "Despacito. Un pasito… y otro pasito."),
        L("ABU", "¡Rooon… psss! ¡Rooon… psss!"),
        L("ZUMBI", "¡Zzzay! ¡La montañita verde hace ruido!"),
        L("TOTO", "¡Es una roca con sueño!"),
        L("PIPO", "¡Clic! A ver… ¿quién eres?"),
        L("ABU", "¡Buuu! ¡Soy yo! ¡Ja, ja, ja!"),
        L("TOTO", "¡AAAH! ¡Abu, qué susto me diste!"),
        L("PIPO", "¡Ja, ja! ¡Era Abu en su caparazón!")]),
    # 10 · Abu da la clave
    ("night", ["🏮"], "ABU ZUMBI PIPO TOTO", [
        L("ZUMBI", "Abu, tengo miedo de los ruidos."),
        L("ABU", "¿Sabes qué hago yo, mi cielo?"),
        L("ABU", "¡Oigo, busco y alumbro!"),
        L("PIPO", "¡Oigo! ¡Busco! ¡Y alumbro!"),
        L("ZUMBI", "¡Zzzí! ¡Orejas, ojos y clic!"),
        L("TOTO", "¿Y si tiene cien dientes?"),
        L("ABU", "¡Entonces le presto mi cepillo!")]),
    # 11 · fiuuu: el viento que no es viento
    ("night", ["🍃"], "ZUMBI TOTO PIPO LULA:calm", [
        L("LULA", "Fiuuu… fiuuu…"),
        L("ZUMBI", "¡Otro ruido! ¡Hizo fiuuu!"),
        L("TOTO", "¡Uy! ¡Algo me sopla el pompis!"),
        L("PIPO", "¡Oigo, busco… y alumbro! ¡Clic!"),
        L("ZUMBI", "¡Zzzí! ¡Es Lula, dormida!"),
        L("LULA", "Fiuuu… sopa de estrellas… fiuuu…"),
        L("TOTO", "¡Ja, ja! ¡Sueña con sopa!"),
        L("PIPO", "¡Lula! ¡Despierta, soplas muy fuerte!"),
        L("LULA", "¡Ay! ¿Yo hice ese huracán?")]),
    # 12 · la cuenta de los ruidos
    ("night", ["✌"], "PIPO ZUMBI TOTO LULA:happy", [
        L("PIPO", "¡Ya encontramos tres ruidos!"),
        L("ZUMBI", "¡Grrr era la panza de Toto!"),
        L("TOTO", "¡Rooon era Abu Tortu!"),
        L("LULA", "¡Y fiuuu era yo!"),
        L("ZUMBI", "¡No hay ningún monstruo! ¡Zzzí!"),
        L(NE, "¡TOC, TOC, TOC! ¡Uuuuh!"),
        L("ALL", "¡AAAAH!")]),
    ("SONG", "linterna"),
    # 14 · la sombra gigante
    ("night", ["👤"], "TOTO PIPO ZUMBI LULA:shy", [
        L("PIPO", "¡Vamos juntos! ¡Seguimos el ruido!"),
        L("TOTO", "Yo voy último… ¡no, primero! ¡No, último!"),
        L("LULA", "¡Miren! ¡Una sombra GIGANTE!"),
        L("TOTO", "¡Tiene alas! ¡Y antenas enormes!"),
        L("PIPO", "¡Zumbi, mueve un ala!"),
        L("ZUMBI", "¿Así? ¡Zzzí! ¡La sombra también!"),
        L("PIPO", "¡Es TU sombra! ¡Con la linterna crece!"),
        L("ZUMBI", "¡Soy enorme! ¡GRRR! ¡Ja, ja, ja!")]),
    # 15 · se apaga la linterna
    ("night", ["🌑"], "PIPO ZUMBI TOTO LULA:shy", [
        L("PIPO", "Sigamos. ¡Uy! ¡La linterna parpadea!"),
        L("TOTO", "¡No, no, no! ¡No te apagues!"),
        L("PIPO", "Clic, clic… ¡No prende más!"),
        L("LULA", "¡No veo ni mi nariz!"),
        L("TOTO", "¡Si no tienes nariz, Lula!"),
        L("ZUMBI", "¡Esperen! ¡Yo tengo unas amigas!")]),
    # 16 · las luciérnagas
    ("night", ["✨"], "ZUMBI PIPO TOTO LULA:happy", [
        L("ZUMBI", "¡Luciérnagas! ¡Zzzí! ¡Vengan, por favor!"),
        L("LULA", "¡Aaah! ¡Parecen estrellitas que vuelan!"),
        L("TOTO", "¡Una se paró en mi cuernito!"),
        L("PIPO", "¡Bravo, Zumbi! ¡Tenemos mil linternas!"),
        L("ZUMBI", "¡Zzzí! ¡Lo oscuro también tiene luces!"),
        L("PIPO", "¡Dilo con nosotros! ¡Un, dos, tres…"),
        L("ALL", "¡A descubrir otra vez!")]),
    # 17 · el tronco: dos ojos
    ("night", ["👀"], "PIPO ZUMBI TOTO LULA:shy", [
        L(NE, "¡Toc, toc! ¡Uuuuh!"),
        L("PIPO", "¡Viene del tronco hueco!"),
        L("LULA", "¡Ay! ¡Hay dos ojos brillantes!"),
        L("TOTO", "¡AAAAH! ¡Es el monstruo!"),
        L("PIPO", "¡Corran! ¡Al arbusto!"),
        L("ZUMBI", "¡Zzzay! ¡Espérenme!")]),
    # 18 · escondidos
    ("night", ["🌿"], "TOTO PIPO ZUMBI LULA:shy", [
        L("PIPO", "¿Están todos? ¡Toto! ¿Dónde estás?"),
        L("TOTO", "¡Aquí no hay ningún Toto!"),
        L("LULA", "Toto, se te ven los cuernitos."),
        L("TOTO", "¡Son dos flores! ¡Dos flores valientes!"),
        L(NE, "Uuuuh… snif… uuuuh…"),
        L("ZUMBI", "Esperen. ¿Oyeron? Hizo snif."),
        L("PIPO", "¿Los monstruos hacen snif?"),
        L("ZUMBI", "¡No! ¡Ese ruido está triste!")]),
    ("SONGCLIP", "linterna", 46.72, 58.6),
    # 20 · Zumbi se anima
    ("night", ["💪"], "ZUMBI PIPO TOTO LULA:calm", [
        L("ZUMBI", "Tengo miedo… pero quiero saber quién es."),
        L("PIPO", "¡Vamos contigo, Zumbi! ¡Un pasito!"),
        L("ZUMBI", "Oigo… busco… y alumbro."),
        L("TOTO", "¡Yo cuido por atrás! ¡Muy atrás!"),
        L("ZUMBI", "¿Ho… hola? ¿Hay alguien?"),
        L(NE, "¡Hooolaaa! ¡Hay alguieeen!"),
        L("TOTO", "¡Habla! ¡Y es grandotote!")]),
    # 21 · la conversación
    ("night", ["🪵"], "ZUMBI PIPO TOTO LULA:shy", [
        L("ZUMBI", "¡Yo soy Zumbi! ¿Tú eres un monstruo?"),
        L(NE, "¡Nooo! ¿Tú eres un monstruo?"),
        L("ZUMBI", "¡No! ¡Yo soy una abejita!"),
        L(NE, "¡Ayudaaa! ¡No puedo saliiir!"),
        L("PIPO", "¡Está encerrado! ¡Miren la piedra!"),
        L("LULA", "¡La piedra tapa la puerta!"),
        L("PIPO", "¿Quién puso una piedra ahí?"),
        L("TOTO", "¡Uy, uy, uy! ¡Fui yo!")]),
    # 22 · Toto empuja solo
    ("night", ["🪨"], "TOTO PIPO ZUMBI LULA:calm", [
        L("TOTO", "¡Perdón! ¡Yo la empujo! ¡Mmmmf!"),
        L("ZUMBI", "¡Zzzí! ¡Fuerza, Toto, fuerza!"),
        L("TOTO", "¡No se mueve ni un poquito!"),
        L("PIPO", "¡Te ayudo! ¡Empujamos los dos!"),
        L("TOTO", "¡Uf! ¡Se movió un pelito!"),
        L("PIPO", "¡Falta fuerza! ¡Empuja tú también!"),
        L("ZUMBI", "¡Aguanta, amigo! ¡Ya vamos!")]),
    # 23 · todos juntos
    ("night", ["💪"], "PIPO TOTO ZUMBI LULA:happy", [
        L("ZUMBI", "¡Yo también empujo! ¡Zzzí, qué fuerza!"),
        L("PIPO", "¡Todos juntos! ¡Manos a la piedra!"),
        L("ALL", "¡Uno… dos… y TRES!"),
        L("TOTO", "¡Se mueve! ¡Se mueve!"),
        L("ZUMBI", "¡Zzzí! ¡La puerta está abierta!"),
        L("LULA", "¡Shhh! ¡Algo sale del tronco!")]),
    # 24 · Nino
    ("night", ["🦝"], f"{N} ZUMBI PIPO TOTO LULA:happy", [
        L(N, "¿Hola?"),
        L("LULA", "¡Aaay! ¡Es chiquitito!"),
        L("TOTO", "¿Tú? ¿Y dónde está el monstruo grandote?"),
        L(N, "Soy Nino. ¡Ese tronco es mi casa!"),
        L("ZUMBI", "¿Tú hacías UUUH?"),
        L(N, "¡Sí! ¡Llamaba para que me abrieran!"),
        L("PIPO", "¿Y por qué sonaba tan enorme?"),
        L(N, "¡Porque el tronco agranda la voz!")]),
    # 25 · probar el tronco
    ("night", ["📢"], f"TOTO {N} PIPO ZUMBI", [
        L(N, "¡Prueba tú! ¡Habla en la puerta!"),
        L("TOTO", "¿A ver? ¡HOLAAA!"),
        L(NE, "¡Holaaa!"),
        L("TOTO", "¡Guau! ¡Soy un gigante!"),
        L("PIPO", "¡Grita con Toto! ¡Uuuuh!"),
        L("ALL", "¡Uuuuuuuh!"),
        L("ZUMBI", "¡Ja, ja, ja! ¡Qué cosquillas en las alas!")]),
    # 26 · los monstruos de Nino
    ("night", ["😨"], f"{N} PIPO TOTO ABU LULA:calm", [
        L(N, "Pero tengan cuidado… ¡aquí hay monstruos!"),
        L("PIPO", "¿Monstruos? ¿Tú también los oíste?"),
        L(N, "¡Sí! ¡Uno hace GRRR, GRRR!"),
        L("TOTO", "¿Grrr? ¡Ay! ¡Esa es mi panza!"),
        L(N, "¡Otro hace ROOON, muy fuerte!"),
        L("ABU", "¡Ja, ja! ¡Esa soy yo, chiquito!"),
        L(N, "¡Y otro hace fiuuu, fiuuu!"),
        L("LULA", "¡Fui yo! ¡Soñaba con sopa!")]),
    # 27 · la gran risa
    ("night", ["😂"], f"{N} ZUMBI PIPO TOTO", [
        L(N, "¿Ustedes eran mis monstruos?"),
        L("ZUMBI", "¡Zzzí! ¡Y tú eras el nuestro!"),
        L("TOTO", "¡Todos teníamos miedo de todos!"),
        L("PIPO", "¡Ja, ja, ja! ¡Qué lío de ruidos!"),
        L(N, "¡Ja, ja! ¡No son monstruos! ¡Son amigos!"),
        L("TOTO", "Perdón por la piedra, Nino. ¿Una galleta?"),
        L(N, "¡Mmm! ¡Ñam, ñam! ¡Qué rica!")]),
    # 28 · la orquesta de la noche
    ("night", ["🎵"], f"ABU TOTO {N} LULA:happy ZUMBI PIPO", [
        L("PIPO", "¡Tengo una idea! ¡Una orquesta de ruidos!"),
        L("TOTO", "¡Grrr, grrr, hace mi panza!"),
        L("ABU", "¡Rooon, rooon, hago yo!"),
        L("LULA", "¡Fiuuu, fiuuu!"),
        L(N, "¡Uuuh, uuuh!"),
        L("ZUMBI", "¡Zzzí, zzzí, zzzí!"),
        L("ALL", "¡Grrr, rooon, fiuuu, uuuh!"),
        L("PIPO", "¡La noche tiene música!")]),
    ("SONGCLIP", "linterna", 83.9, 95.6, "ESCENAS_LINTERNA_FIN"),
    # 30 · a dormir, sin miedo
    ("night", ["🌙"], f"ZUMBI {N} TOTO PIPO LULA:calm", [
        L("ZUMBI", "¡Aaauh! Ahora sí tengo sueño."),
        L("PIPO", "¿Y si oyes un ruido, Zumbi?"),
        L("ZUMBI", "¡Oigo, busco y alumbro!"),
        L("LULA", "¡Y el miedo se hace chiquitito!"),
        L("TOTO", "Buenas noches, osito. Buenas noches, Nino."),
        L(N, "Buenas noches… amigos…")]),
    # 31 · de mañana
    ("meadow", ["🌞"], f"PIPO TOTO ZUMBI {N} ABU LULA:happy", [
        L("PIPO", "¡Buenos días, bosque! ¡Salió el sol!"),
        L("TOTO", "¡Dormí como una piedra!"),
        L("ZUMBI", "¡Shhh! ¡Oigo otro ruido!"),
        L(N, "Zzz… psss… zzz… psss…"),
        L("ABU", "Los mapaches duermen de día, mis cielos."),
        L("TOTO", "¿Duerme de día? ¡Yo quiero ser mapache!"),
        L("PIPO", "¡Shhh! ¡Buenos días… y buenas noches, Nino!")]),
]

_pasos = lambda *f: [SFX("pasos", k) for k in f]  # noqa: E731
TEMB = lambda f, *ws: [A(w, "temblar", f) for w in ws]  # noqa: E731
SUST = lambda f, h, *ws: [CARA(w, "miedo", f, h) for w in ws]  # noqa: E731
OJOS = lambda f, h=None: _vuela("ojos29", f, [dict(obj=(-6.9, 1.86, 0.92)), dict(obj=(-6.9, 1.86, 0.94))], 1, 0.046, hasta=h)  # noqa: E731
ARRIBA = _cast(("TOTO", "escalera_arriba"), ("PIPO", "balcon"), ("ZUMBI", "aire_casa"))
TOC = lambda f: [SFX("caja", f), SFX("suspenso", f)]  # noqa: E731

STAGE29 = {
    0: [*_N, BO, *AB("boca", 0, 1, 2, 3, 4, 5), ROCA(), *_cast(("ZUMBI", B(5.0, 1.2)), ("TOTO", B(5.5, -2.7)), ("PIPO", B(4.9, -1.35)), ("LULA", B(6.5, 3.1))), *SUST(0, 5, "LULA"),
        OSC(LUZ(), dict(at=(0.5, 0.5), r=0.5), alpha=0.45), LINT(f=0), *TOC(0), *SUST(0, 5, "TOTO"), *TEMB(0, "ZUMBI", "TOTO"), A("ZUMBI", "senalar", 1, hacia="roca29"), A("TOTO", "mirar_camara", 2),
        A("PIPO", "mirar_camara", 3), SFX("clic", 3), OJOS(4), A("LULA", "senalar", 4, hacia="roca29"), SFX("suspenso", 4), A("TOTO", "saltar_alto", 5), CARA("PIPO", "miedo", 4, 5), *TEMB(5, "PIPO", "LULA")],
    2: [*_N, BO, *AB("boca", 0, 1, 2, 3, 4, 5), *_cast(("TOTO", B(4.75, 2.0)), ("PIPO", (-7.9, -0.4)), ("ZUMBI", B(5.4, -2.7))),
        OBJ("piedra", "roca29", en=B(4.9, 1.05), alto=0.92, mostrar=False, pasa=[("empuja", "TOTO", 1, dict(hacia=BOCA, dur=2.8, rueda=True))]),
        A("PIPO", "saltitos", 0), A("PIPO", "aplaudir", 2), A("ZUMBI", "girar", 2), WALK("TOTO", B(4.5, 1.55), 3), SFX("plop", 3), A("PIPO", "senalar", 4, hacia="derecha"),
        CORRE("PIPO", B(3.6, 0.2), 5), CORRE("TOTO", B(3.8, 1.9), 5)],
    3: [*_N, GF, CAM("general", 3), *_cast(("ABU", (2.5, 0.9)), ("PIPO", (-1.1, 0.4)), ("TOTO", (-3.1, 0.3)), ("ZUMBI", (-2.0, 1.7)), ("LULA", (-5.2, 1.0))),
        A("ABU", "senalar", 0, hacia="derecha"), A("ABU", "caparazon", 1, asoma=True, hasta=6), WALK("LULA", (-4.8, 1.4), 2), A("LULA", "saltitos", 2),
        ON("teddy", "TOTO", 0, w=0.42), A("TOTO", "mirar_camara", 3), SFX("barriga", 3), CARA("ZUMBI", "miedo", 4), A("ZUMBI", "temblar", 4),
        ON("flashlight", "PIPO", 5, w=0.34, magia=True), SFX("clic", 5, at="fin"), A("PIPO", "mirar_camara", 6), SFX("clic", 6, at="fin")],
    4: [*_N, *AB("general", 0, 1, 2), *AB("casa", 3, 4, 5), *_cast(("TOTO", (-2.4, 2.6)), ("PIPO", (0.2, 1.6)), ("ZUMBI", (1.8, 1.8)), ("LULA", (-5.6, 1.6))),
        JUEGO("casa_arbol", "TOTO", 0, hasta=9), A("PIPO", "brazos_arriba", 0), WALK("ZUMBI", (-1.6, 5.2), 2, alto=2.3, libre=True),
        CARA("TOTO", "sorpresa", 3), WALK("LULA", (-5.6, 5.0), 3, alto=2.2, libre=True), A("LULA", "senalar", 4, hacia="cielo"), A("TOTO", "mirar_camara", 5), A("TOTO", "saltitos", 5)],
    5: [*_N, CA, *AB("casa", 0, 3, 4), *ARRIBA, OSC(dict(at=(0.74, 0.3), r=0.4), dict(at=(0.32, 0.42), r=0.32), alpha=0.42),
        ON("teddy", "TOTO", 0, at=(-0.24, 0.86), w=0.32), A("PIPO", "bostezar", 0), A("TOTO", "dormir", 1, hasta=3), A("PIPO", "dormir", 1, hasta=3), CARA("ZUMBI", "miedo", 2, 6), A("ZUMBI", "mirar_camara", 2),
        *TOC(3), A("ZUMBI", "temblar", 3), A("ZUMBI", "saltar_alto", 4), CARA("TOTO", "sorpresa", 7), A("ZUMBI", "girar", 6), A("TOTO", "temblar", 7)],
    6: [*_N, CA, *ARRIBA, LINT(f=0), SFX("barriga", 1), SFX("grunido", 1, at="mitad"), *SUST(1, 2, "ZUMBI", "PIPO"), SFX("clic", 2, at="fin"),
        A("ZUMBI", "senalar", 3, hacia="TOTO"), CARA("TOTO", "sorpresa", 4), CARA("PIPO", "risa", 5), A("PIPO", "carcajada", 5), SFX("barriga", 6), A("TOTO", "mirar_camara", 6),
        ON("cookie", "TOTO", 6, 7, at=(-0.3, 0.74), w=0.3, magia=True), SFX("nam", 7), A("TOTO", "morder", 7), CARA("TOTO", "risa", 7)],
    8: [*_N, CA, *ARRIBA, LINT(), A("ZUMBI", "mirar_camara", 0), *TOC(1), *SUST(1, 1, "ZUMBI", "PIPO", "TOTO"),
        A("TOTO", "saltar_alto", 2), A("PIPO", "senalar", 3, hacia="izquierda"), CARA("ZUMBI", "miedo", 4), A("ZUMBI", "temblar", 4), A("PIPO", "abrazar", 5, hacia="ZUMBI")],
    9: [*_N, GF, *AB("general", 0, 2, 5, 6), *_cast(("PIPO", (-1.4, 0.8)), ("ZUMBI", (-0.4, 2.4)), ("TOTO", (-3.4, 0.6)), ("ABU", (2.2, 0.8))), OSC(LUZ(), dict(at=(0.69, 0.55), r=0.45, calida=True), alpha=0.36),
        LINT(), A("ABU", "caparazon", 0, hasta=4), WALK("PIPO", (-0.4, 0.5), 0), WALK("TOTO", (-2.4, 0.4), 0), *_pasos(0), SFX("ronquido", 1),
        *SUST(1, 3, "ZUMBI", "TOTO"), A("ZUMBI", "senalar", 2, hacia="ABU"), A("TOTO", "temblar", 3), SFX("clic", 4), A("PIPO", "senalar", 4, hacia="ABU"), SFX("boing", 5),
        A("ABU", "carcajada", 5), A("TOTO", "saltar_alto", 6), CARA("TOTO", "miedo", 6), A("PIPO", "carcajada", 7), CARA("PIPO", "risa", 7)],
    10: [*_N, GF, *_cast(("ABU", (1.1, 0.6)), ("ZUMBI", (-1.0, 0.2)), ("PIPO", (3.3, 0.6)), ("TOTO", (-3.7, 0.4))), LINT(),
         CARA("ZUMBI", "miedo", 0), A("ZUMBI", "temblar", 0), GIRO("ABU", 1, 1, hacia="ZUMBI"), A("ABU", "mirar_camara", 2), A("PIPO", "brazos_arriba", 3), SFX("clic", 3, at="fin"),
         A("ZUMBI", "girar", 4), SFX("clic", 4, at="fin"), CARA("TOTO", "miedo", 5), A("TOTO", "temblar", 5), A("ABU", "carcajada", 6)],
    11: [*_N, DE, *AB("der", 0, 2, 5, 8), *_cast(("ZUMBI", (1.0, 0.0)), ("TOTO", (2.2, -1.2)), ("PIPO", (3.6, -0.8)), ("LULA", (5.4, 0.6))), LINT(),
         A("LULA", "dormir", 0, hasta=7), dict(mode="rafaga", who="LULA", frm=0, lado=-1, chico=True), SFX("whoosh", 0), CARA("ZUMBI", "miedo", 1), A("ZUMBI", "saltar_alto", 1),
         dict(mode="rafaga", who="LULA", frm=2, lado=-1, chico=True), SFX("whoosh", 2), A("TOTO", "saltar_alto", 2), CARA("TOTO", "sorpresa", 2), SFX("clic", 3, at="fin"), A("PIPO", "senalar", 3, hacia="LULA"),
         A("ZUMBI", "senalar", 4, hacia="LULA"), dict(mode="rafaga", who="LULA", frm=5, lado=-1, chico=True), SFX("whoosh", 5), A("TOTO", "carcajada", 6), CARA("TOTO", "risa", 6),
         A("PIPO", "brazos_arriba", 7), A("LULA", "saltar_alto", 8)],
    12: [*_N, GF, *AB("general", 5, 6), *_cast(("PIPO", (0.4, 0.2)), ("ZUMBI", (-1.6, 0.4)), ("TOTO", (2.4, 0.4)), ("LULA", (-3.8, 1.0))), LINT(),
         A("PIPO", "mirar_camara", 0), A("ZUMBI", "senalar", 1, hacia="TOTO"), SFX("barriga", 1), A("TOTO", "mirar_camara", 2), A("LULA", "saltitos", 3), A("ZUMBI", "girar", 4),
         *TOC(5), *SUST(5, 6, "PIPO", "ZUMBI", "TOTO"), *[A(w, "saltar_alto", 6) for w in ("PIPO", "TOTO", "ZUMBI", "LULA")]],
    14: [*_N, GF, *AB("general", 2, 3, 4, 5, 6, 7), *_cast(("TOTO", (-3.6, 0.4)), ("PIPO", (-1.8, -0.2)), ("ZUMBI", (0.6, 0.2)), ("LULA", (-4.6, 1.6))), OSC(LUZ(), dict(at=(0.64, 0.45), r=0.55, calida=True), alpha=0.42), LINT(),
         G("sombra29", (2.0, 9.6), 4.3, 2, aletea=[5, 7], solido=False, magia=True, mostrar=False), WALK("PIPO", (-1.2, 0.0), 0), WALK("TOTO", (-3.0, 0.4), 0), *_pasos(0), A("TOTO", "girar", 1),
         A("LULA", "senalar", 2, hacia="derecha"), SFX("suspenso", 2), *SUST(2, 3, "PIPO", "TOTO", "LULA"), A("TOTO", "temblar", 3), A("PIPO", "senalar", 4, hacia="ZUMBI"), A("ZUMBI", "saltitos", 5),
         A("PIPO", "saltitos", 6), A("ZUMBI", "carcajada", 7), CARA("ZUMBI", "risa", 7), SFX("grunido", 7)],
    15: [*_N, IZ, *AB("izq", 3, 4), *_cast(("PIPO", (-2.8, 0.8)), ("ZUMBI", (-0.6, 0.9)), ("TOTO", (-5.1, 0.5)), ("LULA", (-7.2, 1.2))), LINT(),
         OSC(LUZ(), alpha=0.4, frm=0, hasta=1), OSC(alpha=0.72, caras=0.24, frm=2), dict(mode="flash", lines=[0]), SFX("clic", 0), CARA("PIPO", "sorpresa", 0), A("TOTO", "temblar", 1),
         SFX("clic", 2), SFX("clic", 2, at="mitad"), *SUST(1, 3, "LULA", "TOTO"), A("LULA", "temblar", 3), A("TOTO", "senalar", 4, hacia="LULA"), A("ZUMBI", "saltar_alto", 5), A("ZUMBI", "mirar_camara", 5)],
    16: [*_N, IZ, *AB("izq", 0, 1, 6), *_cast(("ZUMBI", (-2.0, 0.6)), ("PIPO", (-3.8, 0.4)), ("TOTO", (-5.6, 0.8)), ("LULA", (-0.2, 1.4))), OSC(dict(who="ZUMBI", r=0.42, calida=True), dict(at=(0.5, 0.4), r=0.6, calida=True), alpha=0.34),
         dict(mode="sparkle", who="ZUMBI", frm=0), dict(mode="sparkle", who="TOTO", frm=2), A("ZUMBI", "brazos_arriba", 0), SFX("brillito", 0), A("LULA", "girar", 1), CARA("TOTO", "sorpresa", 2), A("TOTO", "mirar_camara", 2), SFX("ding", 2),
         A("PIPO", "aplaudir", 3), A("ZUMBI", "girar", 4), A("PIPO", "mirar_camara", 5), *[A(w, "saltar_alto", 6) for w in ("PIPO", "TOTO", "ZUMBI")]],
    17: [*_N, BO, *AB("boca", 0, 1, 2, 3, 4, 5), ROCA(), *_cast(("PIPO", B(4.9, -1.35)), ("ZUMBI", B(5.0, 1.2)), ("TOTO", B(5.5, -2.7)), ("LULA", B(6.5, 3.1))), *SUST(2, 5, "LULA"), OSC(LUZ("ZUMBI", 0.45), dict(at=(0.5, 0.5), r=0.6), alpha=0.36),
         *TOC(0), *SUST(0, 5, "ZUMBI", "TOTO"), A("PIPO", "senalar", 1, hacia="roca29"), OJOS(2, 5), A("LULA", "senalar", 2, hacia="roca29"), SFX("suspenso", 2), A("TOTO", "saltar_alto", 3), CARA("PIPO", "miedo", 3, 5),
         CORRE("TOTO", B(3.6, -1.7), 4), CORRE("PIPO", B(3.4, -0.4), 4), SFX("whoosh", 4), CORRE("ZUMBI", B(3.8, 1.2), 5)],
    18: [*_N, IZ, *AB("izq", 0), dict(mode="pos", who="TOTO", at=(-5.3, 1.75), escondido=True), *_cast(("PIPO", (-1.7, 0.2)), ("ZUMBI", (-0.2, 0.6)), ("LULA", (-6.6, 1.0))), G("bush28", (-4.7, 0.9), 1.15, 0, mostrar=False),
         A("PIPO", "brazos_arriba", 0), A("TOTO", "asomarse", 1, hasta=1), A("TOTO", "temblar", 1), A("LULA", "senalar", 2, hacia="TOTO"), A("TOTO", "asomarse", 3, hasta=3), SFX("hojas", 3),
         SFX("suspenso", 4), CARA("ZUMBI", "sorpresa", 5), A("ZUMBI", "mirar_camara", 5), A("PIPO", "mirar_camara", 6), A("ZUMBI", "saltitos", 7)],
    20: [*_N, BO, *AB("boca", 0, 1, 2, 3, 4, 5, 6), ROCA(), *_cast(("ZUMBI", B(4.4, 0.9)), ("PIPO", B(4.9, -1.35)), ("LULA", B(6.5, 3.1)), ("TOTO", B(5.7, -2.8))), OSC(LUZ("ZUMBI", 0.45), dict(at=(0.5, 0.5), r=0.6), alpha=0.32),
         CARA("ZUMBI", "miedo", 0), A("ZUMBI", "mirar_camara", 0), A("PIPO", "saltitos", 1), WALK("ZUMBI", B(5.0, 1.2), 2), CARA("TOTO", "miedo", 3), A("TOTO", "temblar", 3), A("ZUMBI", "senalar", 4, hacia="roca29"),
         OJOS(4), SFX("caja", 5), CARA("ZUMBI", "sorpresa", 5), A("TOTO", "saltar_alto", 6)],
    21: [*_N, BO, *AB("boca", 0, 1, 2, 3, 4, 5, 6, 7), ROCA(), OJOS(0), *_cast(("ZUMBI", B(5.0, 1.2)), ("PIPO", B(4.9, -1.35)), ("LULA", B(6.5, 3.1)), ("TOTO", B(5.5, -2.7))), OSC(LUZ("ZUMBI", 0.45), dict(at=(0.5, 0.5), r=0.6), alpha=0.28),
         A("ZUMBI", "saltitos", 0), A("ZUMBI", "girar", 2), SFX("caja", 3), CARA("PIPO", "sorpresa", 4), A("PIPO", "senalar", 4, hacia="roca29"), A("LULA", "senalar", 5, hacia="roca29"), A("PIPO", "mirar_camara", 6),
         CARA("TOTO", "verguenza", 7), A("TOTO", "agacharse", 7)],
    22: [*_N, BO, *AB("boca", 0, 1, 2, 3, 4, 5, 6), ROCA(), OJOS(0), *_cast(("TOTO", B(5.8, -0.95)), ("PIPO", B(5.2, -2.4)), ("ZUMBI", B(5.0, 1.2)), ("LULA", B(6.5, 3.1))), OSC(dict(at=(0.5, 0.5), r=0.75, calida=True), alpha=0.26),
         GIRO("TOTO", 0, 1, ang=90), GIRO("TOTO", 3, 4, ang=90), A("TOTO", "empujar", 0, hasta=1), CARA("TOTO", "enojo", 0, 1), A("ZUMBI", "saltitos", 1), A("TOTO", "caer", 2), SFX("boing", 2), WALK("PIPO", B(5.5, -2.2), 3), GIRO("PIPO", 4, 4, ang=90),
         A("PIPO", "empujar", 4), A("TOTO", "empujar", 4), A("PIPO", "mirar_camara", 5), A("ZUMBI", "girar", 6)],
    23: [*_N, BO, *AB("boca", 0, 1, 2, 3, 4, 5), *_cast(("TOTO", B(5.8, -0.95)), ("PIPO", B(5.4, -2.5)), ("ZUMBI", B(6.7, -1.6)), ("LULA", B(6.6, 3.0))), OSC(dict(at=(0.5, 0.5), r=0.8, calida=True), alpha=0.22),
         OBJ("piedra", "roca29", en=BOCA, alto=0.92, mostrar=False, pasa=[("empuja", "TOTO", 2, dict(hacia=LADO, dur=2.6, rueda=True))]), GIRO("PIPO", 2, 2, ang=90), A("PIPO", "empujar", 2),
         WALK("ZUMBI", B(6.7, -1.65), 0, alto=0.65, libre=True), A("ZUMBI", "empujar", 2), A("PIPO", "brazos_arriba", 1), A("PIPO", "aplaudir", 3), A("ZUMBI", "girar", 4), SFX("tada", 4), SFX("suspenso", 5), OJOS(5), A("LULA", "senalar", 5, hacia="izquierda")],
    24: [*_N, BO, *AB("boca", 0, 1, 2, 3, 4, 5, 6, 7), ROCA(LADO), *_cast((N, B(6.0, 0.05)), ("ZUMBI", B(5.8, 1.5)), ("PIPO", B(4.9, -1.35)), ("TOTO", B(5.5, -2.7)), ("LULA", B(6.5, 3.1))),
         WALK(N, B(5.0, 0.1), 0), SFX("brillito", 0), CARA("TOTO", "sorpresa", 0, 2), A("LULA", "saltitos", 1), A("TOTO", "girar", 2), A(N, "senalar", 3, hacia="izquierda"), A("ZUMBI", "saltitos", 4), A(N, "saltitos", 5),
         A("PIPO", "mirar_camara", 6), A(N, "brazos_arriba", 7)],
    25: [*_N, BO, *AB("boca", 0, 1, 2, 4, 5, 6), ROCA(LADO), *_cast((N, B(4.7, 0.6)), ("TOTO", B(5.6, -0.9)), ("PIPO", B(4.9, -2.2)), ("ZUMBI", B(5.8, 2.6))),
         A(N, "senalar", 0, hacia="izquierda"), GIRO("TOTO", 1, 2, ang=150), SFX("whoosh", 1), A("TOTO", "saltar_alto", 3), CARA("TOTO", "sorpresa", 3), A("PIPO", "mirar_camara", 4), A("PIPO", "brazos_arriba", 4),
         *[A(w, "brazos_arriba", 5) for w in ("PIPO", "TOTO", N)], A("ZUMBI", "carcajada", 6), CARA("ZUMBI", "risa", 6)],
    26: [*_N, IZ, *_cast((N, (-3.2, 0.2)), ("PIPO", (-1.4, 0.6)), ("TOTO", (-5.6, 0.3)), ("ABU", (1.9, 0.6)), ("LULA", (-7.6, 1.0))),
         A(N, "temblar", 0), CARA("PIPO", "sorpresa", 1), A(N, "brazos_arriba", 2), SFX("grunido", 2), SFX("barriga", 3), A("TOTO", "mirar_camara", 3), CARA("TOTO", "verguenza", 3), A(N, "temblar", 4), SFX("ronquido", 4),
         A("ABU", "carcajada", 5), SFX("whoosh", 6), A(N, "girar", 6), A("LULA", "saltitos", 7)],
    27: [*_N, IZ, *AB("izq", 3), *_cast((N, (-3.2, 0.2)), ("ZUMBI", (0.9, 0.8)), ("PIPO", (-1.1, 0.5)), ("TOTO", (-5.5, 0.3))), OBJ("galleta", "cookie", en=("mano", "TOTO"), alto=0.34, frm=5, pasa=[("da", N, 5), ("come", N, 6)]),
         CARA("PIPO", "sorpresa", 0), A("ZUMBI", "girar", 1), A("TOTO", "mirar_camara", 2), *[A(w, "carcajada", 3) for w in ("PIPO", "TOTO", "ZUMBI")], *[CARA(w, "risa", 3, 4) for w in ("PIPO", "TOTO", "ZUMBI")],
         A(N, "saltitos", 4), A(N, "morder", 6), SFX("nam", 6)],
    28: [*_N, GF, *AB("general", 0, 6, 7), *_cast(("ABU", (-0.9, -0.3)), ("TOTO", (-3.4, -0.4)), (N, (1.0, -0.6)), ("LULA", (-5.2, 0.9)), ("ZUMBI", (2.2, -0.4)), ("PIPO", (4.0, 0.0))),
         A("PIPO", "saltar_alto", 0), A("TOTO", "saltitos", 1), SFX("barriga", 1), A("ABU", "balancearse", 2), SFX("ronquido", 2), A("LULA", "girar", 3), SFX("whoosh", 3), A(N, "brazos_arriba", 4), A("ZUMBI", "girar", 5),
         *[A(w, "saltitos", 6) for w in ("PIPO", "TOTO", "ZUMBI", N)], A("LULA", "balancearse", 6), SFX("tambor", 6), A("PIPO", "mirar_camara", 7), SFX("tada", 7)],
    30: [*_N, GF, *AB("general", 0, 4, 5), *_cast(("ZUMBI", (2.2, -0.4)), (N, (0.6, -0.4)), ("TOTO", (-3.0, -0.2)), ("PIPO", (-1.1, -0.4)), ("LULA", (4.2, 0.4))), ON("teddy", "TOTO", 0, w=0.42),
         A("ZUMBI", "bostezar", 0), A("ZUMBI", "mirar_camara", 2), SFX("clic", 2, at="fin"), A("LULA", "balancearse", 3), A("TOTO", "dormir", 5), A("PIPO", "dormir", 5), A(N, "bostezar", 4), POSE(N, "Nino dormido", 5, 5)],
    31: [*_D, GF, *AB("general", 0, 3, 6), *_cast(("PIPO", (4.2, 0.0)), ("TOTO", (-3.4, -0.2)), ("ZUMBI", (2.5, -0.2)), (N, (1.0, -0.6)), ("ABU", (-0.9, -0.3)), ("LULA", (-5.2, 0.9))), POSE(N, "Nino dormido", 0, 6), A(N, "dormir", 0, hasta=6),
         A("PIPO", "estirarse", 0), A("TOTO", "saltitos", 1), CARA("ZUMBI", "sorpresa", 2), A("ZUMBI", "senalar", 3, hacia=N), A("ABU", "mirar_camara", 4), A("TOTO", "saltar_alto", 5), A("PIPO", "mirar_camara", 6)],
}


def _planos_cerca():
    """Las cámaras «cerca» y «cerca_izq»: dos de cada tres frases, si quien habla está en su encuadre (sin tocar los planos
    abiertos que muestran una acción grande)."""
    for i in (3, 10, 12, 15, 16, 18, 26, 27, 28, 30, 31):
        st, lineas = STAGE29[i], S29[i][3]
        lugar = {d["who"]: d["at"] for d in st if d["mode"] == "pos"}
        fijas = {d["frm"] for d in st if d["mode"] == "cam" and d.get("fija")}
        for k, ln in enumerate(lineas):
            quien = ln[0] if not isinstance(ln, dict) else ln["sp"]
            if k in fijas or k % 3 == 0 or quien not in lugar or not isinstance(lugar[quien], tuple):
                continue
            x, y = lugar[quien]
            if y < 1.3 and not (quien == "ABU" and not -1.3 <= x <= 1.1):
                v = "cerca" if -2.0 <= x <= 2.4 else "cerca_izq" if -5.8 <= x < -2.0 else None
                if v:
                    st.append(CAM(v, k))


_planos_cerca()

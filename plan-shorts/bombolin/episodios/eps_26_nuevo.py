"""Día 26 (miércoles 23/12, 17:00): «¡Papá Noel se enfermó!» — historia navideña 100 % original.
Título: «¡Papá Noel se enfermó! 🤧 ¿Quién salvará la Navidad? | Bombolín y sus amigos».

Subnicho «cuando me enfermo»: el doctor ayuda, me tapo con el codo al estornudar, me lavo las manos, tomo sopita y
DESCANSO (sin remedios ni consejos médicos: la adulta, Abu, dice qué hacer). La promesa del título (¿quién salvará la
Navidad?) se resuelve recién al final: el trineo quedó atorado en la nieve, nadie lo puede mover… y lo suelta el
último estornudo gigante de Papá Noel, bien tapado con el codo.

- Primeros segundos: estribillo cantado (¡Achís!) y enseguida el trineo que baja chueco, el estornudo y ¡PUM!
- Nunca más de 40 s solo de diálogo; un gag por minuto (Toto sale volando por el estornudo, el termómetro más grande
  que él, el calcetín en la sopa, la pimienta, el tropezón con la sopa, los ronquidos, la lengua congelada).
- Juegos del niño, dichos cuando se usan: ¡al codo!, contar hasta cinco al lavarse, caminar en puntitas.
- Personajes en 360: el doctor Bombolín escucha la espalda de Papá Noel, y todos se miran al hablar.
Canción: canciones/achis (ska navideño de 120 bpm, acumulativa con gestos; 88 s; estribillos en 0–12, 24–36, 48–60,
72–88). Objetos: 3d/objetos26.py. Poses: 3d/poses26.py (PIPO-codo) y «Papá Noel codo / dormido» (invitados.py).
"""
import eps_24_nuevo as E24
from trabajos import TRABAJO
from vivos import CAJA, OBJ

MU = dict(mode="mundo")
PS = dict(mode="theme", name="pueblo_sinestrella")
CU = dict(mode="theme", name="cuarto_navidad")
CO = dict(mode="theme", name="cocina_navidad")
DIA = dict(mode="luz", nivel="normal", frm=0, at="inicio")
NOCHE = dict(mode="luz", nivel="bajita", frm=0, at="inicio")
N, NC = "G:Papá Noel resfriado", "G:Papá_Noel_resfriado"   # con la nariz roja y la mantita
S, SC = "G:Papá Noel", "G:Papá_Noel"                       # ya sano
R_ = "G:Reno"
TRINEO = (2.6, 2.8)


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


def GIRO(who, frm, hasta=None, **kw):
    """Lado que muestra: ang=0 de frente, 90 de costado (derecha), 180 de espaldas; o hacia=personaje."""
    return dict(mode="giro", who=who, frm=frm, hasta=frm if hasta is None else hasta, **kw)


def POSE(who, name, frm, hasta=None):
    return dict(mode="pose", who=who, name=name, frm=frm, hasta=frm if hasta is None else hasta)


def ACHIS(who, frm, codo=True, lado=-1, caen=()):
    """El estornudo: el cuerpo se sacude, sale el viento y tiemblan (o caen) los que están cerca."""
    out = [A(who, "estornudar", frm), dict(mode="rafaga", who=who, frm=frm, lado=lado, chico=codo),
           SFX("whoosh", frm), SFX("boing", frm)]
    if who == N and not codo:
        out.append(POSE(N, "Papá Noel achis", frm))
    if codo:
        out.append(POSE(who, "Papá Noel codo", frm) if who == N else
                   dict(sp="codo", em="•", mode="variant", who=who, name="codo", frm=frm, hasta=frm))
    for w in caen:
        out.append(A(w, "caer", frm, lado=lado, delay=0.25))
    return out


ESTRELLA = E24.COLGADA("top24_toto", E24.EN_ARBOL["TOTO"], 0, size=0.11)
CHOCADO = G("sleigh25_crash", TRINEO, 1.3, 0)
ESTETO = ON("steto26", "PIPO", 0, at=(0.0, 0.62), w=0.62)

S26 = [
    # 0 · estribillo cantado y bailado (primer cuadro = la miniatura: Papá Noel estornudando)
    ("SONGCLIP", "achis", 0, 12.0),
    # 1 · GANCHO: el trineo baja chueco, el estornudo y ¡PUM! en la nieve
    ("snow", ["🛷"], "PIPO TOTO LULA:happy ZUMBI", [
        L("PIPO", "¡Miren! ¡Papá Noel viene volando chueco!"),
        L(NC, "¡Aaa… aaa… ACHÍÍÍS!"),
        L("ZUMBI", "¡Zzzí! ¡Cuidado! ¡Se va a estrellar!"),
        L("ALL", "¡PUUUM!")]),
    # 2 · está enfermo
    ("snow", ["🎅"], f"{NC} PIPO LULA:sad ZUMBI TOTO", [
        L(NC, "¡Ay, ay, ay! Mi nariz está roja como un tomate."),
        L("PIPO", "¡Papá Noel! ¿Estás bien?"),
        L(NC, "No, amiguito. Me duele la cabeza y tengo mucho frío. ¡Brrr!"),
        L("LULA", "¡Ay, no! ¡Papá Noel se enfermó!"),
        L("ZUMBI", "¡Pero mañana es Nochebuena! ¿Quién va a repartir los regalos?"),
        L("PIPO", "Primero hay que cuidarlo. ¡Vamos a casa!")]),
    # 3 · el estornudo que hace volar a Toto
    ("snow", ["🌬"], f"{NC} TOTO PIPO ZUMBI LULA:calm", [
        L("TOTO", "Yo te ayudo, Papá Noel. Camina despacito."),
        L(NC, "Gracias, Toto. ¡Uy! Aaa… aaa…"),
        L("ZUMBI", "¡Oh, no! ¡Ahí viene otro!"),
        L(NC, "¡AAACHÍÍÍS!"),
        L("TOTO", "¡Uuuy! ¡Salí volando!"),
        L("PIPO", "¡Toto cayó en la nieve!"),
        L("TOTO", "¡Brrr! ¡Se me congeló la colita!")]),
    # 4 · Abu, el doctor y el enfermero
    ("room", ["🩺"], f"ABU {NC} PIPO TOTO LULA:calm", [
        L("ABU", "A ver, a ver… ¿Quién estornuda tan fuerte?"),
        L(NC, "Soy yo, Abu Tortu. Perdón por el ruido."),
        L("ABU", "No pidas perdón. Todos nos enfermamos alguna vez."),
        L("PIPO", "¡Yo voy a ser el doctor Bombolín!"),
        L("TOTO", "¡Y yo, el enfermero Toto!"),
        L(NC, "¡Ay! ¿Y el doctor da miedo?"),
        L("ABU", "¡No! El doctor te ayuda a sentirte mejor.")]),
    # 5 · el estetoscopio: escucha la espalda (vista de espaldas de verdad)
    ("room", ["🩺"], f"PIPO {NC} TOTO ZUMBI", [
        L("PIPO", "Este es mi estetoscopio. Sirve para escuchar."),
        L("ZUMBI", "¡Zzzí! ¿Este-qué-copio?"),
        L("PIPO", "Date la vuelta, Papá Noel. Voy a escuchar tu espalda."),
        L(NC, "¿Así está bien?"),
        L("PIPO", "¡Perfecto! Respira hondo… y sopla: ¡fuuu!"),
        L("PIPO", "¡Suena como un trencito! ¡Chucu, chucu, chu!"),
        L("TOTO", "¡Uy, uy, uy! ¿Se tragó un tren?"),
        L("PIPO", "¡No, Toto! Son mocos. ¡Ja, ja, ja!")]),
    # 6 · el estribillo vuelve antes de los dos minutos y medio
    ("SONGCLIP", "achis", 24.0, 36.0),
    # 7 · el termómetro gigante
    ("room", ["🌡"], f"TOTO ZUMBI PIPO {NC} LULA:calm ABU", [
        L("TOTO", "¡Enfermero Toto al rescate! ¡Traje el termómetro!"),
        L("ZUMBI", "¡Zzzí! ¡Es más grande que tú!"),
        L("PIPO", "Miren la rayita roja: ¡sube, sube, sube!"),
        L("LULA", "¡Llegó hasta arriba! ¡Está calentito como el sol!"),
        L("ABU", "Tiene fiebre. Su cuerpo está peleando con los bichitos."),
        L("TOTO", "¿Bichitos? ¿Dónde? ¡Yo no veo ninguno!"),
        L("ABU", "Son tan chiquititos que no se ven. Se llaman gérmenes.")]),
    # 8 · los gérmenes salen volando (los vemos con la lupa de la imaginación) y la regla del codo
    ("room", ["🦠"], f"{NC} PIPO ZUMBI LULA:calm ABU TOTO", [
        L(NC, "¡Ay! Me pica la nariz… aaa…"),
        L(NC, "¡AAACHÍS!"),
        L("LULA", "¡Miren! ¡Los bichitos salieron volando!"),
        L("ZUMBI", "¡Fuera, bichitos! ¡A mí no me tocan!"),
        L("ABU", "Por eso, cuando estornudamos, nos tapamos con el codo."),
        L("PIPO", "¡Yo les muestro! Aaa… ¡achís!"),
        L("PIPO", "¡Al codo! ¿Lo haces conmigo? ¡Achís, al codo!"),
        L("TOTO", "Yo no tengo codos. ¿Y ahora?"),
        L("ABU", "Tú usas un pañuelo, Toto. ¡Y después, a la basura!"),
        L("TOTO", "¡Allá va! ¡Uno, dos y… adentro!")]),
    # 9 · la canción entera
    ("SONG", "achis"),
    # 10 · Papá Noel se quiere levantar: el cuerpo pide descansar
    ("room", ["🛏"], f"ABU {NC} ZUMBI PIPO LULA:calm", [
        L("ABU", "Y ahora, Papá Noel, ¡a la cama!"),
        L(NC, "¿A la cama? ¡Pero si tengo mucho trabajo!"),
        L("ZUMBI", "¡Zzzí! ¡Faltan muchísimos regalos!"),
        L(NC, "Ya estoy bien. Miren cómo salto: ¡jo, jo…!"),
        L(NC, "¡Uy! Todo me da vueltas…"),
        L("PIPO", "¡Cuidado! Cuando te enfermas, el cuerpo te pide descansar."),
        L(NC, "Tienes razón, doctor Bombolín. A la cama voy."),
        L("LULA", "Yo te tapo con esta cobija."),
        L(NC, "Mmm… ¡qué calentita!")]),
    # 11 · ¿qué necesita?
    ("room", ["🍲"], f"TOTO LULA:calm ABU PIPO {NC}", [
        L("TOTO", "¡Yo lo curo con un baile! ¡Pum, pum, pum!"),
        L("LULA", "¡Shhh! ¡Toto, necesita silencio!"),
        L("ABU", "Lo que necesita es una sopa calentita."),
        L("PIPO", "¡A la cocina, equipo!")]),
    # 12 · lavarse las manos (contar hasta cinco)
    ("room", ["🧼"], "ABU TOTO PIPO ZUMBI LULA:happy", [
        L("ABU", "¡Alto ahí! ¿Qué hacemos antes de cocinar?"),
        L("TOTO", "¡Comer!"),
        L("PIPO", "¡No, Toto! ¡Lavarnos las manos!"),
        L("PIPO", "Agua, jabón y a frotar. ¡Chiqui, chiqui, chiqui!"),
        L("ZUMBI", "¡Zzzí! ¡Ya está! ¡Yo terminé!"),
        L("ABU", "Tan rápido, no. Se frota y se cuenta hasta cinco."),
        L("PIPO", "¿Cuentas conmigo? ¡Uno, dos, tres, cuatro, cinco!"),
        L("LULA", "¡Cuántas burbujas! ¡Qué limpias quedaron!")]),
    # 13 · la sopa
    ("room", ["🍲"], "ABU PIPO TOTO ZUMBI", [
        L("ABU", "Primero, una papa."),
        L("PIPO", "¡Yo la pongo! ¡Plop!"),
        L("ABU", "Ahora, una zanahoria."),
        L("TOTO", "¡Adentro! ¿Y si le pongo un calcetín?"),
        L("PIPO", "¡Toto! ¡El calcetín no!"),
        L("TOTO", "¡Es que era un calcetín de sabor!"),
        L("ZUMBI", "¡Zzzí! ¡Yo revuelvo! ¡Zum, zum, zum!")]),
    # 14 · la pimienta
    ("room", ["🌶"], "TOTO PIPO ZUMBI LULA:calm ABU", [
        L("TOTO", "¿Y este frasquito? Dice… ¡pimienta!"),
        L("PIPO", "¡Con cuidado, Toto! ¡Solo un poquito!"),
        L("TOTO", "¡Ups! ¡La volqué toda!"),
        L("TOTO", "¡Aaa… aaa… ACHÍS!"),
        L("ZUMBI", "¡Zzzí… aaa… achís!"),
        L("LULA", "¡Ay, no! ¿Ellos también se enfermaron?"),
        L("ABU", "¡No, mi cielo! Es la pimienta, que hace cosquillas en la nariz."),
        L("TOTO", "¡Uf! ¡Qué susto!")]),
    # 15 · el tropezón con la sopa
    ("room", ["🍜"], f"PIPO TOTO LULA:calm ZUMBI", [
        L("PIPO", "Despacito… que no se caiga ni una gota."),
        L("TOTO", "¡Yo abro camino! ¡Permiso, permiso!"),
        L("TOTO", "¡Uy, uy, uy! ¡Me tropecé!"),
        L("PIPO", "¡La sopaaa!"),
        L("LULA", "¡La tengo! ¡Ni una gotita afuera!"),
        L("ZUMBI", "¡Zzzí! ¡Bravo, Lula!")]),
    # 16 · la sopa y a dormir
    ("room", ["🍜"], f"{NC} LULA:calm PIPO ABU", [
        L(NC, "Mmm… ¡sopa de estrellitas! Soplo, soplo: ¡fuuu!"),
        L("LULA", "¿Está rica, Papá Noel?"),
        L(NC, "¡Riquísima! Me calienta toda la panza."),
        L(NC, "¿Y los regalos? ¿Y el trineo?"),
        L("PIPO", "Tú descansa. ¡Nosotros te ayudamos!"),
        L("ABU", "Cierra los ojitos. Shhh…")]),
    # 17 · los ronquidos y las puntitas de pie
    ("room", ["😴"], f"{NC} TOTO LULA:calm PIPO", [
        L(NC, "Rooon… psss… rooon… psss…"),
        L("TOTO", "¡Uy! ¡Ronca más fuerte que un tractor!"),
        L("LULA", "¡Shhh! ¡Lo vas a despertar!"),
        L("PIPO", "Vamos en puntitas de pie. ¿Vienes? Tip, tip, tip.")]),
    # 18 · los regalos a la bolsa… y el trineo atorado
    ("snow", ["🎁"], f"ZUMBI TOTO PIPO LULA:calm {R_}", [
        L("ZUMBI", "¡Zzzí! ¡A trabajar! ¡Los regalos, a la caja!"),
        L("TOTO", "¡Un regalo adentro!"),
        L("PIPO", "¡Y dos! ¡Ya están todos!"),
        L("LULA", "Pero miren… ¡el trineo está atorado en la nieve!"),
        L(R_, "Yo jalo de adelante. ¡Mmmf! ¡No puedo!"),
        L("PIPO", "¡Empujamos todos juntos! ¡Uno, dos, tres!"),
        L("TOTO", "¡Uf! ¡No se mueve ni un poquito!")]),
    # 19 · la lengua congelada y descansar también es ayudar
    ("snow", ["❄"], f"TOTO ZUMBI PIPO LULA:sad", [
        L("TOTO", "¡Yo me como la nieve! ¡Ñam, ñam, ñam!"),
        L("TOTO", "¡Brrr! ¡Ce me congueló la dengua!"),
        L("LULA", "Sin trineo no hay regalos. ¿Quién salvará la Navidad?"),
        L("PIPO", "Estamos cansados. Descansemos un ratito, como Papá Noel."),
        L("ZUMBI", "¿Descansar? Bueno… ¡un ratito! Zzz… zzz…")]),
    # 20 · a la mañana: la fiebre bajó
    ("room", ["🌡"], f"PIPO {NC} TOTO ABU ZUMBI", [
        L("PIPO", "¡Buenos días, Papá Noel! ¿Cómo te sientes?"),
        L(NC, "¡Aaah! ¡Dormí como un osito!"),
        L("TOTO", "¡El termómetro! ¡La rayita roja bajó, bajó, bajó!"),
        L("ABU", "¡Se fue la fiebre!"),
        L(NC, "¡Jo, jo, jo! ¡Descansar me puso fuerte!"),
        L("ZUMBI", "¡Pero el trineo sigue atorado! ¡Corramos!")]),
    # 21 · EL ÚLTIMO ESTORNUDO (se resuelve la promesa)
    ("snow", ["🛷"], f"PIPO TOTO {NC} ZUMBI LULA:calm", [
        L("PIPO", "¡Otra vez, todos juntos! ¡Uno, dos, tres!"),
        L("TOTO", "¡Nada! ¡No se mueve!"),
        L(NC, "Esperen… me pica la nariz… aaa… aaa…"),
        L("ZUMBI", "¡Oh, no! ¡El estornudo más grande del mundo!"),
        L("PIPO", "¡Al codo, Papá Noel! ¡Al codo!"),
        L(NC, "¡AAAAACHÍÍÍÍÍS!"),
        L("LULA", "¡El trineo salió volando!"),
        L("TOTO", "¡Uy, uy, uy! ¡El estornudo salvó la Navidad!")]),
    # 22 · sano, medalla y despedida
    ("snow", ["🏅"], f"PIPO {SC} {R_} TOTO LULA:happy ABU", [
        L(SC, "¡Jo, jo, jo! ¡Se fue el último bichito!"),
        L("PIPO", "¡Y te tapaste con el codo!"),
        L(SC, "Me lo enseñó el mejor doctor del mundo. ¡Esta medalla es para ti!"),
        L("PIPO", "¿Para mí? ¡Gracias, Papá Noel!"),
        L(R_, "¡El trineo está listo! ¡A volar!"),
        L(SC, "¡Esta noche es Nochebuena! ¡Feliz Navidad, amiguitos!")]),
    # 23 · el vuelo
    ("snow", ["🛷"], "PIPO TOTO LULA:happy ZUMBI ABU", [
        L("LULA", "¡Allá van! ¡Adiós, Papá Noel!"),
        L("ABU", "¡Lo cuidaron muy bien, mis doctores!"),
        L("TOTO", "Aaa… aaa…"),
        L("ZUMBI", "¿Otra vez la pimienta?"),
        L("TOTO", "¡ACHÍS! ¡Ja, ja! ¡Perdón!"),
        L("ALL", "¡Salud!")]),
    # 24 · fiesta final
    ("SONGCLIP", "achis", 72.0, 88.0),
]

_P = [MU, PS, ESTRELLA]          # la plaza de día
_C = [MU, CU]                    # el cuarto navideño
_K = [MU, CO]                    # la cocina
CAMA = "en_cama"
COBIJA = lambda frm=0: dict(sp="cobija26", em="•", mode="front", who=N, w=1.55, frm=frm)  # noqa: E731
_lavabo = G("lavabo26", (0.2, -1.5), 0.86, 0, solido=False, mostrar=True)
_olla = G("pot26", (0.1, -0.3), 1.15, 0, mostrar=True)
_nieve = G("snowball19", (0.1, -0.5), 0.4, 0, solido=False)


def _vuela(sp, frm, pts, frases=1, size=0.2, hasta=None, **kw):
    d = dict(sp=sp, em="•", mode="vuela", frm=frm, frases=frases, size=size, pts=pts, **kw)
    d["hasta"] = frm + frases - 1 if hasta is None else hasta
    return d


STAGE26 = {
    1: [*_P, CAM("general"),
        *_cast(("PIPO", (-0.4, -1.0)), ("TOTO", (-1.9, -0.4)), ("LULA", (1.4, -0.4)), ("ZUMBI", (-3.0, 0.0))),
        _vuela("sleigh25_vuelo", 0, [(0.1, 0.27), (0.3, 0.34), (0.5, 0.27), (0.72, 0.33)], 2, 0.24, rumbo=(0, 40, -25, 20)),
        _vuela("sleigh25_vuelo", 2, [(0.72, 0.33), (0.5, 0.3), (0.62, 0.36), dict(obj=(*TRINEO, 0.9))], 1, 0.24, rumbo=(20, -40, 30)),
        A("PIPO", "senalar", 0, hacia="cielo"), SFX("whoosh", 1), A("TOTO", "temblar", 1),
        CARA("PIPO", "sorpresa", 1, 2), A("ZUMBI", "girar", 2), SFX("whoosh", 2), SFX("crash", 3),
        dict(mode="rompe", obj=(*TRINEO, 1.3), frm=3, at="inicio", dur=1.2, sp="snowflake", n=8),
        G("sleigh25_crash", TRINEO, 1.3, 3, magia=True), *[A(w, "saltar_alto", 3) for w in ("PIPO", "TOTO", "LULA")]],
    2: [*_P, CAM("general", solo=True), CHOCADO,
        *_cast((N, (0.6, 0.6)), ("PIPO", (-1.4, 0.0)), ("LULA", (-4.4, 0.8)), ("ZUMBI", (-3.1, -1.4)),
               ("TOTO", (3.4, -0.4))),
        A(N, "mirar_camara", 0), WALK("PIPO", (-1.0, 0.2), 1), A(N, "temblar", 2), CARA("LULA", "triste", 3),
        A("LULA", "mirar_camara", 3), A("ZUMBI", "mirar_camara", 4), CARA("TOTO", "sorpresa", 4),
        A("PIPO", "senalar", 5, hacia=N)],
    3: [*_P, CAM("general"), CHOCADO,
        *_cast((N, (1.2, 0.2)), ("TOTO", (-0.6, 0.0)), ("PIPO", (-3.4, 0.6)), ("ZUMBI", (-4.9, 0.2)),
               ("LULA", (3.6, 0.6))),
        WALK(N, (0.6, -0.4), 0), WALK("TOTO", (-1.1, -0.2), 0), A(N, "mirar_camara", 1), A("ZUMBI", "temblar", 2),
        CARA("TOTO", "sorpresa", 2, 3), *ACHIS(N, 3, codo=False, lado=-1), A("PIPO", "temblar", 3),
        WALK("TOTO", (-2.0, 1.8), 4, alto=1.5, correr=True, libre=True), A("TOTO", "brazos_arriba", 4),
        WALK("TOTO", (-1.4, 0.4), 5, alto=0.0, correr=True), A("TOTO", "caer", 5, delay=0.5), SFX("plop", 5),
        A("PIPO", "senalar", 5, hacia="TOTO"), A("TOTO", "temblar", 6), A("TOTO", "mirar_camara", 6)],
    4: [*_C, CAM("general"),
        *_cast(("ABU", (-3.9, 0.4)), (N, (0.9, 1.0)), ("PIPO", (-1.0, -0.4)), ("TOTO", (3.4, 0.0)),
               ("LULA", (-4.6, 1.3))),
        WALK("ABU", (-3.0, 0.7), 0), A(N, "agacharse", 1), A("ABU", "mirar_camara", 2),
        A("PIPO", "saltar_alto", 3), A("PIPO", "mirar_camara", 3), dict(ESTETO, frm=3, magia=True), A("TOTO", "saltar_alto", 4),
        A(N, "temblar", 5), A("ABU", "mirar_camara", 6), SFX("ding", 3)],
    5: [*_C, CAM("general"), ESTETO,
        *_cast(("PIPO", (-1.3, -0.1)), (N, (1.0, 0.4)), ("TOTO", (3.7, 0.2)), ("ZUMBI", (-2.8, 0.0))),
        A("PIPO", "mirar_camara", 0), A("ZUMBI", "girar", 1), A("PIPO", "senalar", 2, hacia=N),
        GIRO(N, 2, 5, ang=170), WALK("PIPO", (-0.9, 0.2), 3), GIRO("PIPO", 4, 5, hacia=N),
        SFX("pasos", 5, at="mitad"), A(N, "temblar", 5), CARA("TOTO", "sorpresa", 6), A("TOTO", "saltar_alto", 6),
        A("PIPO", "mirar_camara", 7), A("PIPO", "saltitos", 7)],
    7: [*_C, CAM("general"), ESTETO,
        *_cast(("TOTO", (-3.6, 0.0)), ("ZUMBI", (-2.2, -1.0)), ("PIPO", (3.2, -0.2)), (N, (0.9, 0.9)),
               ("LULA", (-3.6, 2.0)), ("ABU", (5.0, 0.8))),
        OBJ("termo", "thermo26", en=("mano", "TOTO"), alto=1.75, pasa=[("suelta", (-0.6, -0.2), 0, dict(en=1.8))]),
        WALK("TOTO", (-1.7, -0.3), 0, correr=True), A("ZUMBI", "senalar", 1, hacia="thermo26"),
        A("PIPO", "senalar", 2, hacia="thermo26"), SFX("suspenso", 2), WALK("LULA", (-3.0, 0.8), 2),
        A("LULA", "brazos_arriba", 3), SFX("ding", 3), A("ABU", "mirar_camara", 4), A("TOTO", "girar", 5),
        CARA("TOTO", "sorpresa", 5), A("ABU", "senalar", 6, hacia=N)],
    8: [*_C, CAM("general"), CAM("izq", 9, fija=True), ESTETO,
        *_cast((N, (2.1, 0.8)), ("PIPO", (0.5, -0.4)), ("ZUMBI", (-1.6, 1.6)), ("LULA", (3.9, 0.4)),
               ("ABU", (-2.9, -1.0)), ("TOTO", (-4.7, 0.9))),
        G("trash26", (-4.4, -0.8), 0.6, 0, mostrar=True), G("tissuebox26", (-3.4, -1.4), 0.32, 0),
        A(N, "mirar_camara", 0), *ACHIS(N, 1, codo=False, lado=-1), A("PIPO", "temblar", 1),
        _vuela("germ26", 1, [dict(who=N, dx=-0.03), (0.42, 0.2), (0.2, 0.3)], 2, 0.13, 3, demora=0.35),
        _vuela("germ26b", 1, [dict(who=N, dx=-0.03), (0.55, 0.12), (0.35, 0.12), (0.12, 0.18)], 2, 0.11, 3, demora=0.45),
        _vuela("germ26", 1, [dict(who=N, dx=-0.03), (0.5, 0.35), (0.3, 0.42), (0.1, 0.4)], 2, 0.09, 3, demora=0.55),
        A("LULA", "senalar", 2, hacia="cielo"), A("ZUMBI", "girar", 3), CARA("ZUMBI", "sorpresa", 3),
        A("ABU", "mirar_camara", 4), *ACHIS("PIPO", 5, codo=True, lado=1), A("PIPO", "mirar_camara", 5, hasta=6),
        dict(sp="codo", em="•", mode="variant", who="PIPO", name="codo", frm=6, hasta=6),
        A("TOTO", "agacharse", 7), A("ABU", "senalar", 8, hacia="tissuebox26"),
        OBJ("pan", "tissue26", en=(-3.1, -1.6), alto=0.24, frm=0,
            pasa=[("agarra", "TOTO", 8, dict(va=False)), ("tira", (-4.4, -0.9), 9, dict(en=0.9))]),
        A("TOTO", "saltar_alto", 9, delay=1.6), SFX("tada", 9, at="fin")],
    10: [*_C, CAM("der"), ESTETO,
         *_cast(("ABU", (-0.4, 0.6)), (N, (3.4, 0.8)), ("ZUMBI", (-1.7, 1.4)), ("PIPO", (1.9, -0.8)),
                ("LULA", (5.2, -0.8))),
         A("ABU", "senalar", 0, hacia="cama"), CARA(N, "sorpresa", 1), A("ZUMBI", "girar", 2), A(N, "saltar_alto", 3),
         A(N, "girar", 4), A(N, "balancearse", 4), A("PIPO", "senalar", 5, hacia=N), CARA("PIPO", "sorpresa", 4),
         WALK(N, CAMA, 6, escalon=True), COBIJA(7), WALK("LULA", (7.6, -0.7), 7), A("LULA", "alcanzar", 7),
         A(N, "mirar_camara", 8), dict(mode="sparkle", who=N, frm=8)],
    11: [*_C, CAM("der"), ESTETO, COBIJA(0),
         *_cast((N, CAMA), ("TOTO", (3.6, 0.2)), ("LULA", (7.6, -0.7)), ("ABU", (0.0, 0.9)), ("PIPO", (1.6, -0.9))),
         A("TOTO", "saltitos", 0), A("LULA", "mirar_camara", 1), A("ABU", "mirar_camara", 2),
         A("PIPO", "senalar", 3, hacia="puerta"), WALK("PIPO", (-0.6, -1.0), 3, correr=True)],
    12: [*_K, CAM("general"),
         *_cast(("ABU", (-3.6, -0.2)), ("TOTO", (2.0, -0.4)), ("PIPO", (0.2, -0.6)), ("ZUMBI", (3.4, 0.2)),
                ("LULA", (-1.9, -0.8))),
         A("ABU", "mirar_camara", 0), A("TOTO", "saltar_alto", 1), A("PIPO", "brazos_arriba", 2),
         _lavabo, *TRABAJO("PIPO", "frotar", _lavabo, 3, 6, fx="espuma"),
         A("ZUMBI", "girar", 4), A("ABU", "senalar", 5, hacia="ZUMBI"),
         dict(sp="bubble", em="🫧", mode="rise", n=10, frm=6),
         A("LULA", "brazos_arriba", 7), A("PIPO", "mirar_camara", 6)],
    13: [*_K, CAM("general"),
         *_cast(("ABU", (-3.0, -0.2)), ("PIPO", (1.9, -0.4)), ("TOTO", (-1.7, -0.8)), ("ZUMBI", (3.6, -0.2))),
         _olla,
         OBJ("papa", "potato26", en=("mano", "PIPO"), alto=0.5, pasa=[("echa", (0.1, -0.3, 0.75), 1, dict(en=1.0))]),
         OBJ("zana", "carrot", en=(-0.9, -1.2), alto=0.62,
             pasa=[("agarra", "TOTO", 2, dict(va=False)), ("echa", (0.1, -0.3, 0.75), 3)]),
         OBJ("calce", "sock", en=(-2.6, -1.4), alto=0.62, pasa=[("agarra", "TOTO", 3, dict(va=False, en=1.6))]),
         SFX("plop", 1, at="mitad"), SFX("plop", 3),
         A("ABU", "senalar", 0, hacia="potato26"), A("ABU", "senalar", 2, hacia="TOTO"), A("PIPO", "brazos_arriba", 4),
         A("TOTO", "mirar_camara", 5), WALK("ZUMBI", (1.4, 0.3), 6), *TRABAJO("ZUMBI", "mezclar", _olla, 6, etapas=["pot26", "pot26_sopa"])],
    14: [*_K, CAM("general"),
         *_cast(("TOTO", (1.7, -0.4)), ("PIPO", (-2.0, -0.6)), ("ZUMBI", (3.1, 0.0)), ("LULA", (-0.4, 1.5)),
                ("ABU", (4.9, -0.4))),
         G("pot26_sopa", (-0.2, 0.0), 1.1, 0, mostrar=True), OBJ("pim", "pepper26", en=("mano", "TOTO"), alto=0.6, pasa=[("tira", (0.55, -0.9), 2)]),
         A("TOTO", "mirar_camara", 0), A("PIPO", "senalar", 1, hacia="TOTO"), CARA("PIPO", "sorpresa", 2),
         G("pepperpile26", (0.35, -1.2), 0.26, 2, solido=False, magia=True, delay=0.7), SFX("plop", 2), CARA("TOTO", "sorpresa", 2),
         *ACHIS("TOTO", 3, codo=False, lado=1), SFX("boing", 4), A("ZUMBI", "estornudar", 4),
         dict(mode="rafaga", who="ZUMBI", frm=4, lado=1, chico=True),
         CARA("LULA", "triste", 5), A("LULA", "temblar", 5), A("ABU", "mirar_camara", 6), A("TOTO", "saltitos", 7)],
    15: [*_C, CAM("general"),
         *_cast(("PIPO", (-3.4, -0.2)), ("TOTO", (-1.7, -0.6)), ("LULA", (2.8, 0.6)), ("ZUMBI", (0.6, 0.8))),
         OBJ("sopa", "soup26", en=("mano", "PIPO"), alto=0.42, pasa=[("da", "LULA", 3, dict(dur=1.5, arco=1.3))]), WALK("PIPO", (-2.4, -0.2), 0), WALK("TOTO", (-0.4, -0.6), 1, correr=True),
         A("TOTO", "caer", 2), CARA("PIPO", "sorpresa", 2, 3),
         SFX("whoosh", 3), WALK("LULA", (1.8, 0.2), 3, correr=True),
         A("LULA", "mirar_camara", 4), SFX("ding", 4), A("ZUMBI", "girar", 5)],
    16: [*_C, CAM("der"), COBIJA(0), ESTETO,
         *_cast((N, CAMA), ("LULA", (7.6, -0.7)), ("PIPO", (2.5, 0.0)), ("ABU", (0.4, 0.8))),
         OBJ("sopa", "soup26", en=("mano", N), alto=0.42, pasa=[("da", "LULA", 3)]), A(N, "balancearse", 2),
         CARA(N, "sorpresa", 3), A("PIPO", "brazos_arriba", 4), A("ABU", "mirar_camara", 5),
         POSE(N, "Papá Noel dormido", 5), dict(mode="luz", nivel="bajita", frm=5, at="inicio")],
    17: [*_C, CAM("der"), NOCHE, COBIJA(0), ESTETO,
         *_cast((N, CAMA), ("TOTO", (3.0, 0.2)), ("LULA", (7.6, -0.7)), ("PIPO", (1.0, -0.4))),
         A(N, "dormir", 0, hasta=3), POSE(N, "Papá Noel dormido", 0, 3), SFX("ronquido", 1), A("TOTO", "temblar", 1),
         A("LULA", "mirar_camara", 2), WALK("PIPO", (-1.4, -0.8), 3), WALK("TOTO", (2.0, -0.6), 3), SFX("pasos", 3)],
    18: [*_P, NOCHE, CAM("general"), dict(CHOCADO, mostrar=True, frm_mostrar=5), CAJA("caja", "toybox", en=(-2.7, 0.4), alto=0.9),
         OBJ("g1", "gift", en=(-0.5, -1.0), alto=0.55, pasa=[("agarra", "TOTO", 0, dict(en=0.8)), ("guarda", "caja", 1)]),
         OBJ("g2", "gift_blue", en=(1.4, -1.1), alto=0.55, pasa=[("agarra", "PIPO", 1), ("guarda", "caja", 2)]),
         *_cast(("ZUMBI", (1.4, 1.2)), ("TOTO", (0.4, -0.6)), ("PIPO", (2.4, -0.7)), ("LULA", (-4.9, 1.2)),
                (R_, (4.9, 1.8))),
         A("ZUMBI", "girar", 0), A("LULA", "senalar", 3, hacia="sleigh25_crash"), A(R_, "agacharse", 4),
         A(R_, "temblar", 4), WALK("PIPO", (0.3, 1.8), 5), WALK("TOTO", (0.7, 3.4), 5), WALK("ZUMBI", (2.6, 0.4), 4), A("PIPO", "alcanzar", 5),
         GIRO("PIPO", 5, 6, ang=75), GIRO("TOTO", 5, 5, ang=75), A("TOTO", "caer", 6)],
    19: [*_P, NOCHE, CAM("general"), CHOCADO,
         *_cast(("TOTO", (0.6, 0.4)), ("ZUMBI", (-2.8, 0.0)), ("PIPO", (-1.2, -0.4)), ("LULA", (-3.6, 1.2))),
         _nieve, *TRABAJO("TOTO", "morder", _nieve, 0), SFX("nam", 0), A("TOTO", "temblar", 1), A("TOTO", "mirar_camara", 1),
         A("LULA", "mirar_camara", 2), CARA("LULA", "triste", 2), A("PIPO", "bostezar", 3), A("ZUMBI", "dormir", 4),
         A("TOTO", "bostezar", 4)],
    20: [*_C, DIA, CAM("der"), ESTETO,
         *_cast((N, CAMA), ("PIPO", (4.6, 0.6)), ("TOTO", (1.4, 0.2)), ("ABU", (-0.4, 0.8)), ("ZUMBI", (8.4, -1.0))),
         COBIJA(0), G("thermo26_ok", (6.7, -0.6), 1.7, 0, mostrar=True), A("PIPO", "saltar_alto", 0),
         A(N, "estirarse", 1), A("TOTO", "senalar", 2, hacia="thermo26_ok"), SFX("ding", 2),
         A("ABU", "brazos_arriba", 3), A(N, "brazos_arriba", 4), A("ZUMBI", "girar", 5)],
    21: [*_P, DIA, CAM("general", solo=True), G("sleigh25_crash", TRINEO, 1.3, 0, 5, magia=True, mostrar=True, frm_mostrar=4),
         *_cast(("PIPO", (0.9, 3.2)), ("TOTO", (0.3, 2.0)), (N, (-1.2, 0.2)), ("ZUMBI", (4.9, 0.8)),
                ("LULA", (-4.9, 1.2))),
         A("PIPO", "alcanzar", 0), GIRO("PIPO", 0, 1, ang=75), GIRO("TOTO", 0, 0, ang=75), A("TOTO", "caer", 1), WALK("PIPO", (-2.9, 0.3), 2), WALK("TOTO", (-4.4, 0.6), 2),
         A(N, "mirar_camara", 2), A("ZUMBI", "temblar", 3), CARA("PIPO", "sorpresa", 3), A("PIPO", "brazos_arriba", 4),
         *ACHIS(N, 5, codo=True, lado=1), dict(mode="rafaga", who=N, frm=5, lado=1, chico=False),
         A("LULA", "temblar", 5), dict(mode="rompe", obj=(*TRINEO, 1.3), frm=5, at="fin", dur=1.3, sp="snowflake", n=12),
         SFX("crash", 5, at="fin"), _vuela("sleigh25", 6, [dict(obj=(*TRINEO, 0.9)), (0.85, 0.42), (0.6, 0.4), (0.8, 0.44)], 2, 0.24, gira=260),
         SFX("whoosh", 6), A("LULA", "senalar", 6, hacia="cielo"), A("TOTO", "saltar_alto", 7), A("PIPO", "brazos_arriba", 7),
         SFX("tada", 7)],
    22: [*_P, CAM("general", solo=True), CAM("general", 4, fija=True), G("sleigh25", (3.6, 2.4), 1.15, 0, mostrar=True, frm_mostrar=4, solido=False),
         *_cast(("PIPO", (-0.8, -0.2)), (S, (1.0, 0.4)), (R_, (4.2, 1.5)), ("TOTO", (-2.3, 0.0)),
                ("LULA", (-3.8, 0.8)), ("ABU", (-5.3, -0.1))),
         A(S, "saltar_alto", 0), dict(mode="sparkle", who=S, frm=0), A("PIPO", "brazos_arriba", 1),
         OBJ("meda", "medal", en=("mano", S), alto=0.42, pasa=[("da", "PIPO", 2, dict(en=2.6, dur=0.9))]), SFX("brillito", 3),
         A("PIPO", "saltar_alto", 3), A("PIPO", "mirar_camara", 3), A(R_, "saltar_alto", 4), A(S, "mirar_camara", 5),
         A(S, "brazos_arriba", 5)],
    23: [*_P, CAM("general"),
         *_cast(("PIPO", (-0.4, -0.6)), ("TOTO", (1.0, -0.4)), ("LULA", (-2.0, 0.2)), ("ZUMBI", (2.4, 0.0)),
                ("ABU", (-3.8, 0.4))),
         ON("medal", "PIPO", 0, at=(0.0, 0.76), w=0.3),
         _vuela("sleigh25_vuelo", 0, [(0.92, 0.34), (0.65, 0.3), (0.38, 0.3), (0.1, 0.34)], 2, 0.2, rumbo=(0, -20, -60)),
         A("LULA", "senalar", 0, hacia="cielo"), A("PIPO", "brazos_arriba", 0), A("ABU", "mirar_camara", 1),
         A("TOTO", "mirar_camara", 2), A("ZUMBI", "temblar", 3), *ACHIS("TOTO", 4, codo=False, lado=1),
         *[A(w, "saltar_alto", 5) for w in ("PIPO", "LULA", "ABU", "ZUMBI")]],
}


def _adelante(st, dy):
    """La misma escena, más cerca de la cámara (dy < 0): los personajes y los objetos se ven más grandes."""
    vistos = set()

    def p(v):
        return (v[0], v[1] + dy, *v[2:]) if isinstance(v, tuple) and len(v) >= 2 and all(
            isinstance(x, (int, float)) for x in v[:2]) else v
    for it in st:
        for q in (it, it.get("_obj") or {}):
            if id(q) in vistos:
                continue
            vistos.add(id(q))
            if q.get("mode") in ("pos", "ground", "walk", "vivo", "caja"):
                for k in ("at", "en", "to"):
                    if k in q and not isinstance(q[k], str) and not (isinstance(q[k], tuple) and q[k][0] == "mano"):
                        q[k] = p(q[k])
            if q.get("mode") == "vivo":
                q["pasa"] = [(e[0], p(e[1]) if e[0] in ("echa", "tira", "suelta") else e[1], *e[2:]) for e in q["pasa"]]
    return st


for _k in (13, 14):
    _adelante(STAGE26[_k], -1.7)

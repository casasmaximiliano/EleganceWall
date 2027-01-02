"""ESPECIAL DE AÑO NUEVO (jueves 31/12, 17:00): «¡Se ESCAPÓ el Año Nuevo!» — historia 100 % original.
Título: «Se ESCAPÓ el Año Nuevo 🎆 | Especial completo | Bombolín y sus amigos».

Subnicho: miedo al ruido de los fuegos artificiales (me tapo las orejas, estoy con los que quiero, y el PUM se hace amigo).
Añito, el Año Nuevo bebé, es un relojito que vive en el reloj grande de Abu y a las doce tiene que sonar. Toto abre la puertita
antes de tiempo y Añito se escapa. Lo persiguen por el jardín, el bosque, la plaza, el valle y la nieve. Su punto débil: si oye
«¡TIC!» no puede evitar contestar «¡TAC!» (el chico que mira juega a eso todo el capítulo). El chico descubre antes que los
personajes por qué se escapa: cada vez que alguien dice «PUM», tiembla. A las doce menos cinco el reloj grande está lejos… y los
amigos hacen de reloj con sus propias voces. Gran final: cuenta regresiva y fuegos artificiales sobre el mar (fuegos.py).
Vuelven Nino, Lolo, Rosaura, Rorro, Copito y Ramito. Añito: 3d/anito.py. Canción: canciones/anonuevo.
"""
from eps_26_nuevo import A, CAM, CARA, G, L, MU, ON, POSE, SFX, WALK, _cast
from juegos import JUEGO, tob_pt
from vivos import OBJ

Y, YE, YO = "G:Añito", "G:Añito eco", "G:Añito orejeras"   # YE: adentro del tronco (se oye y no se ve); YO: con las orejeras de nube
BU, PI = "G:Búho", "G:Pingüino"
N, O, RS, RR, CO, RA = "G:Nino", "G:Lolo", "G:Rosaura", "G:Rorro", "G:Copito", "G:Reno"

S31 = [
    # ---------------------------------------------------------------- ACTO 1 · la casa de Abu
    # 0 · GANCHO: el primer cuadro es la miniatura
    ("room", ["⏰"], f"{Y} TOTO ABU ZUMBI PIPO", [
        L(Y, "¡TIC! ¡Soy el Año Nuevo!"),
        L("TOTO", "¡AAAH! ¡El reloj tuvo un bebé!"),
        L(Y, "¡Quiero jugar! ¡Atrápenme! ¡Ja, ja!"),
        L("ABU", "¡Toto! ¿Abriste la puertita?"),
        L("TOTO", "¡Uy, uy, uy! ¡Solo un poquitito!"),
        L("ZUMBI", "¡Zzzí! ¡Se ESCAPÓ el Año Nuevo!")]),
    ("SONGCLIP", "anonuevo", 0, 12.0, "ESCENAS_ANONUEVO_CASA"),
    # 2 · el problema, haciéndolo: Toto hace de relojito y le queda la campana de sombrero
    ("room", ["🕛"], "TOTO ABU PIPO LULA:shy ZUMBI", [
        L("TOTO", "¡Yo hago de relojito! ¡TIC! ¡TAC!"),
        L("ABU", "¡Cuidado, Toto! ¡La campana!"),
        L("TOTO", "¡Uy, uy, uy! ¿Quién apagó la luz?"),
        L("ABU", "¡Sin Añito no hay Año Nuevo!"),
        L("LULA", "¿Ni fuegos artificiales? ¡Ay, no!"),
        L("PIPO", "¡Hay que atraparlo antes de las doce!")]),
    # 3 · el secreto se descubre jugando: la manta cae sobre quien no era, y Añito contesta
    ("room", ["🤫"], f"ZUMBI TOTO PIPO ABU {Y}", [
        L("ZUMBI", "¡Zzzí! ¡Algo se mueve en el sillón!"),
        L("TOTO", "¡Lo tapo con la manta! ¡Te tengo!"),
        L("ZUMBI", "¡Zzzay! ¡Toto! ¡Soy yo!"),
        L("ABU", "¡Miren este truco! ¡TIC!"),
        L(Y, "¡TAC! ¡Ay! ¡Se me escapó!"),
        L("PIPO", "¡Contesta siempre! ¡Dilo tú también! ¡TIC!"),
        L("ALL", "¡TAC!"),
        L(Y, "¡TAC! ¡Ja, ja! ¡Adiós, adiós!")]),
    # 4 · persecución en el jardín
    ("night", ["🏃"], f"{Y} TOTO PIPO ZUMBI LULA:happy", [
        L("ZUMBI", "¡Zzzí! ¡Corre como un rayo!"),
        L("TOTO", "¡Lo tengo! ¡Lo tengo! ¡No lo tengo!"),
        L(Y, "¡Más rápido! ¡Más rápido! ¡Qué divertido!"),
        L("LULA", "¡Es chiquitito y corre muchísimo!"),
        L(Y, "¡Boing, boing, boing!"),
        L("PIPO", "¡Tiene patitas de resorte!"),
        L("TOTO", "¡Uf! ¡Y yo tengo patitas de fideo!"),
        L("PIPO", "¡Vamos! ¡Se fue a la huerta!")]),
    # ---------------------------------------------------------------- ACTO 2 · el bosque
    # 5 · Nino lo vio pasar
    ("night", ["🦝"], f"{N} PIPO ZUMBI TOTO LULA:calm", [
        L("PIPO", "¡Nino! ¿Viste un reloj con patitas?"),
        L(N, "¿Uno que se ríe? ¡Sí! ¡Pasó!"),
        L("ZUMBI", "¡Zzzí! ¿Y dónde está ahora?"),
        L(N, "¡Me hizo cosquillas y se escondió!"),
        L("PIPO", "¡Todos juntos! ¡Uno, dos y… TIC!"),
        L(YE, "¡TAC!"),
        L("TOTO", "¡Sonó en el tronco! ¡Yo voy!")]),
    # 6 · el reloj gigante
    ("night", ["📢"], f"TOTO {N} PIPO ZUMBI {Y}", [
        L("TOTO", "¿Añito? ¡TIC!"),
        L(YE, "¡TAAAC! ¡TAAAC! ¡TAAAC!"),
        L("TOTO", "¡AAAH! ¡Se volvió gigante!"),
        L(N, "¡Ja, ja! ¡Es el eco de mi tronco!"),
        L(Y, "¡Buuu! ¡Soy un relojito chiquitito!"),
        L("TOTO", "¡Te atrapé! ¡Ahora sí te tengo!"),
        L(Y, "¡RIIING! ¡RIIIIING!"),
        L("TOTO", "¡Ay, qué susto! ¡Se me escapó!")]),
    # 7 · invitación
    ("night", ["🐾"], f"{N} PIPO LULA:happy ZUMBI TOTO", [
        L("PIPO", "¡Nino! ¡Hoy hay fiesta en la playa!"),
        L(N, "¿Con galletas? ¡Allá nos vemos!"),
        L("TOTO", "¿Alguien dijo galletas?"),
        L("ZUMBI", "¡Zzzí! ¡Toto! ¡Primero, Añito!"),
        L("LULA", "¡Miren! ¡Sus huellitas van a la plaza!")]),
    ("SONGCLIP", "anonuevo", 59.9, 72.0, "ESCENAS_ANONUEVO_BOSQUE"),
    # ---------------------------------------------------------------- ACTO 3 · la plaza de noche
    # 9 · el tobogán
    ("night", ["🛝"], f"{Y} PIPO TOTO ZUMBI", [
        L(Y, "¡Wiiii! ¡Un tobogán! ¡Wiiiii!"),
        L("ZUMBI", "¡Zzzí! ¡Ahí está! ¡Arriba!"),
        L("TOTO", "¡Yo subo! ¡Ya no me da miedo!"),
        L("PIPO", "¡Yo lo espero aquí abajo!"),
        L(Y, "¡Uno, dos, tres! ¡Fiuuuu!"),
        L("PIPO", "¡Lo tengo! ¡Uy! ¡Pasó entre mis patas!"),
        L("TOTO", "¡Espérenme! ¡Fiuuuu!")]),
    # 10 · Lolo ya salió
    ("night", ["🐌"], f"{O} PIPO TOTO LULA:happy", [
        L(O, "¡Permiso! ¡Paso rápido! ¡Voy a la fiesta!"),
        L("PIPO", "¡Lolo! ¿Vas a la playa?"),
        L(O, "¡Sí! ¡Salí temprano! ¡Salí ayer!"),
        L("LULA", "¿Quieres que te llevemos?"),
        L(O, "¡No, gracias! ¡Voy a llegar primero!"),
        L("TOTO", "¡Ja, ja! ¡Suerte, campeón!")]),
    # 11 · el columpio y el primer PUM
    ("night", ["🎠"], f"{Y} PIPO TOTO ZUMBI LULA:calm", [
        L("PIPO", "¡Todos juntos! ¡TIC!"),
        L(Y, "¡TAC! ¡Ay! ¡Otra vez!"),
        L("ZUMBI", "¡Zzzí! ¡Está en el columpio!"),
        L("PIPO", "Añito, ¡ven a la fiesta! ¡Hay música!"),
        L(Y, "¿Música? ¡Me gusta la música!"),
        L("TOTO", "¡Y fuegos artificiales! ¡PUM, PUM, PUM!"),
        L(Y, "¿P… pum? ¡No, no, no! ¡Adiós!"),
        L("LULA", "¡Qué raro! ¿Vieron cómo temblaba?")]),
    # ---------------------------------------------------------------- ACTO 4 · el valle de los dinosaurios
    # 12 · un huevo con patitas
    ("night", ["🥚"], f"{RR} {RS} {Y}", [
        L(RR, "¡Mami, mami! ¡Un huevo con patitas!"),
        L(RS, "Eso no es un huevo, mi vida."),
        L(Y, "¡Soy un año! ¡Un añito!"),
        L(RR, "¡Hola, Añito! ¿Juegas conmigo?"),
        L(Y, "¡Sí, sí, sí! ¡A las escondidas!"),
        L(RR, "¡Yo cuento! ¡Uno, dos, tres… veinte!")]),
    # 13 · escondidas
    ("night", ["🙈"], f"PIPO {RR} TOTO LULA:calm ZUMBI {Y}", [
        L("PIPO", "¡Hola, Rorro! ¡Buscamos un relojito!"),
        L(RR, "¡Yo también! ¡Está escondido!"),
        L("TOTO", "¡Yo también me escondo! ¡No me ven!"),
        L("LULA", "Toto… esa hojita no te tapa."),
        L("PIPO", "¡Rorro, dilo muy fuerte! ¡TIC!"),
        L(RR, "¡TIIIIIC!"),
        L(Y, "¡TAC! ¡Ay, siempre me pasa!"),
        L("ZUMBI", "¡Zzzí! ¡Está en el nido!")]),
    # 14 · quiero, pero no quiero
    ("night", ["💭"], f"{RS} {Y} PIPO TOTO {RR}", [
        L(RS, "Ven aquí, chiquitito. ¿Dónde vives?"),
        L(Y, "En el reloj. ¡Pero no quiero ir!"),
        L("PIPO", "¿No quieres que empiece el año?"),
        L(Y, "Quiero… pero no quiero."),
        L(RR, "¡Yo quiero los fuegos! ¡PUM, PUM!"),
        L(Y, "¡Ay! ¡Otra vez el PUM! ¡Me voy!"),
        L("PIPO", "¡Se asustó! ¿Será por el PUM?")]),
    # 15 · la montaña rusa de Rosaura
    ("night", ["🦖"], f"{RS} PIPO TOTO ZUMBI LULA:happy", [
        L("ZUMBI", "¡Zzzí! ¡Subió a la montaña nevada!"),
        L("TOTO", "¡Uf! ¡Mis patitas ya no caminan!"),
        L(RS, "¡Yo camino por ustedes! ¡Pasos GIGANTES!"),
        L("PIPO", "¡Gracias, Rosaura! ¡PUM, PUM, PUM!"),
        L("LULA", "¡Shhh! ¡Sin decir PUM! ¡Se asusta!"),
        L("TOTO", "¿Y cómo digo PUM sin decir PUM?"),
        L("PIPO", "¡Di… PIM! ¡Bajito! ¡Pim, pim, pim!")]),
    ("SONGCLIP", "anonuevo", 35.8, 48.0, "ESCENAS_ANONUEVO_VALLE"),
    # ---------------------------------------------------------------- ACTO 5 · la nieve
    # 17 · Copito y el patinaje
    ("snow", ["⛄"], f"{CO} PIPO TOTO ZUMBI {Y}", [
        L(CO, "¡Hola, amigos! ¡Bienvenidos a la nieve!"),
        L("ZUMBI", "¡Zzzay! ¡Se me congelan las alitas!"),
        L("PIPO", "¡Copito! ¿Pasó un relojito corriendo?"),
        L(CO, "¡Pasó patinando! ¡Fiuuu! ¡Por allá!"),
        L("TOTO", "¡Yo patino muy bien! ¡Miren!"),
        L("TOTO", "¡Uy, uy, uy! ¡No tan bien!"),
        L(Y, "¡Ja, ja, ja! ¡Otra vez, otra vez!")]),
    # 18 · el tac congelado
    ("snow", ["🥶"], f"{Y} PIPO TOTO LULA:sad ZUMBI", [
        L("PIPO", "¡Vamos, todos! ¡TIC!"),
        L(Y, "T… t… taaac… ¡Brrr!"),
        L("LULA", "¡Ay! ¡Tiene muchísimo frío!"),
        L("PIPO", "¡Pobrecito! ¡Necesita calorcito!"),
        L("TOTO", "¡Yo soy muy peludo! ¡Ven aquí!"),
        L(Y, "Mmm… qué calentito… tic, tac, tic…"),
        L("ZUMBI", "¡Zzzí! ¡Lo atrapamos con un abrazo!")]),
    # 19 · la verdad de Añito
    ("snow", ["💛"], f"{Y} PIPO TOTO LULA:calm ZUMBI", [
        L("PIPO", "Añito, ¿por qué te escapas?"),
        L(Y, "Es que… a las doce… hacen… ¡PUM!"),
        L("LULA", "¿Los fuegos artificiales?"),
        L(Y, "¡Sí! ¡Son muy fuertes! ¡Me asustan!"),
        L("TOTO", "¡A mí también me asusta el PUM!"),
        L(Y, "¿A ti? ¡Pero si eres grandote!"),
        L("TOTO", "¡Los grandotes también se asustan!"),
        L("PIPO", "¡No estás solo! ¡Te vamos a ayudar!")]),
    # 20 · Ramito conoce el atajo
    ("snow", ["🦌"], f"{RA} ZUMBI PIPO {Y} TOTO", [
        L("ZUMBI", "¡Zzzay! ¡Ya son las once!"),
        L("PIPO", "¡Falta una hora! ¡Hay que correr!"),
        L(RA, "¡Yo sé un atajo! ¡Síganme!"),
        L("TOTO", "¡Ramito! ¡Qué suerte verte!"),
        L(Y, "¿Me das la patita, Toto?"),
        L("TOTO", "¡Claro! ¡Las dos! ¡Vamos!")]),
    # ---------------------------------------------------------------- ACTO 6 · la playa
    # 21 · el truco de Abu
    ("beach", ["🏖"], f"ABU PIPO {Y} TOTO LULA:happy", [
        L("ABU", "¡Llegaron! ¡Y con Añito!"),
        L("PIPO", "Abu, a Añito le asusta el PUM."),
        L("ABU", "¿Sí? ¡Tengo un truco de abuela!"),
        L("ABU", "¡Nos tapamos las orejas! ¡Así!"),
        L("PIPO", "¡Prueba tú! ¡Manos en las orejas!"),
        L("TOTO", "¡Yo no encuentro mis orejas!"),
        L(Y, "¡Y yo tengo campanitas!"),
        L("LULA", "¡Tengo una idea! ¡Orejeras de nube!")]),
    # 22 · orejeras de nube
    ("beach", ["☁"], f"{Y} LULA:happy PIPO ABU TOTO", [
        L("LULA", "¡Un pedacito aquí… y otro aquí!"),
        L(Y, "¡Oh! ¡Qué suavecitas! ¡Todo suena bajito!"),
        L("ABU", "Ahora, un fuego muy chiquitito."),
        L("PIPO", "¡Pim! ¡Miren! ¡Una flor de luz!"),
        L(Y, "¡Oooh! ¿Eso es un fuego artificial?"),
        L("ABU", "¡Sí! ¡Flores que duran un ratito!"),
        L("TOTO", "¡Otra flor! ¡Otra, otra!"),
        L(Y, "¡Pim! ¡Ja, ja! ¡Pim me gusta!")]),
    # 23 · llegan los invitados
    ("beach", ["🎊"], f"{N} {CO} {RR} TOTO PIPO", [
        L(N, "¡Llegué! ¡Con mis orejas tapadas!"),
        L(CO, "¡Yo traje mi propio hielo!"),
        L("PIPO", "¡Copito! ¡Te estás derritiendo un poquito!"),
        L(CO, "¡Un poquito nada más! ¡Es una fiesta!"),
        L(RR, "¡Mi mami trajo mil galletas!"),
        L("TOTO", "¡Feliz Año Galleta!"),
        L("PIPO", "¡Ja, ja! ¡Feliz Año Nuevo, Toto!")]),
    # 24 · falta el reloj grande
    ("beach", ["😱"], f"ZUMBI ABU PIPO TOTO {YO}", [
        L("ZUMBI", "¡Zzzí! ¡Faltan cinco minutos!"),
        L("ABU", "¡Ay, mis cielos! ¡El reloj grande!"),
        L("PIPO", "¡Quedó en tu casa! ¡Está lejísimos!"),
        L("TOTO", "¡Uy, uy, uy! ¿Y ahora qué?"),
        L(YO, "¿Sin reloj… no hay Año Nuevo?"),
        L("ZUMBI", "¡Zzzí! ¡No llegamos volando!")]),
    # 25 · el reloj de amigos
    ("beach", ["🕰"], f"TOTO LULA:happy {RS} PIPO {YO}", [
        L("TOTO", "¡Yo soy el TIC!"),
        L("LULA", "¡Yo soy el TAC!"),
        L(RS, "¡Y yo soy la campana! ¡TAAAAN!"),
        L("TOTO", "¡Guau! ¡Qué campanota!"),
        L("PIPO", "¡Tú también! ¡Yo digo TIC! ¡Tú…!"),
        L("ALL", "¡TAC! ¡Tic, tac! ¡Tic, tac!"),
        L(YO, "¡Siento cosquillas! ¡Ya casi es hora!")]),
    # 26 · gracias, año viejo
    ("beach", ["🙏"], f"ABU PIPO TOTO LULA:calm ZUMBI {YO}", [
        L("ABU", "Antes, decimos gracias al año viejo."),
        L("PIPO", "¡Gracias por los amigos nuevos!"),
        L("TOTO", "¡Gracias por el tobogán gigante!"),
        L("LULA", "¡Gracias por tantos abrazos!"),
        L("ZUMBI", "¡Zzzí! ¡Gracias por los ruidos raros!"),
        L(YO, "¡Gracias por venir a buscarme!"),
        L("PIPO", "¿Y tú? ¿Gracias por qué?")]),
    # 27 · la cuenta regresiva
    ("beach", ["🔟"], f"{YO} PIPO TOTO ABU LULA:happy ZUMBI", [
        L("ABU", "¡Es la hora! ¿Estás listo, Añito?"),
        L(YO, "¡Tengo miedo… y tengo amigos!"),
        L("PIPO", "¡Cuenta con nosotros! ¡Bien fuerte!"),
        L("ALL", "¡DIEZ! ¡NUEVE! ¡OCHO!"),
        L("ALL", "¡SIETE! ¡SEIS! ¡CINCO!"),
        L("ALL", "¡CUATRO! ¡TRES! ¡DOS! ¡UNO!"),
        L(YO, "¡TAN! ¡TAAAN! ¡FELIZ AÑO NUEVO!")]),
    ("SONG", "anonuevo"),
    # 29 · qué forma tiene
    ("beach", ["🎆"], f"LULA:happy TOTO ZUMBI {RR} {YO} PIPO", [
        L("LULA", "¡Un corazón! ¡Un corazón GIGANTE!"),
        L("TOTO", "¡Una palmera de luz!"),
        L("ZUMBI", "¡Zzzí! ¡Una flor! ¡Es mía!"),
        L(RR, "¡Una estrella! ¡Mira, mami!"),
        L("PIPO", "¡Está lloviendo oro!"),
        L(YO, "Me tapo menos… solo un poquito menos."),
        L(YO, "¡PUM! ¡Ja, ja! ¡Hace cosquillas!"),
        L("TOTO", "¡El PUM ya es nuestro amigo!")]),
    # 30 · deseos
    ("beach", ["🥰"], f"PIPO TOTO ABU LULA:happy ZUMBI {YO}", [
        L("PIPO", "¡Feliz año, amigos! ¡Un abrazo!"),
        L("ABU", "¿Qué desean para el año nuevo?"),
        L("TOTO", "¡Cien galletas! ¡No, mil!"),
        L("LULA", "¡Un arcoíris cada día!"),
        L("ZUMBI", "¡Zzzí! ¡Volar hasta la luna!"),
        L("PIPO", "¡Descubrir algo nuevo contigo!"),
        L(YO, "¡Yo quiero crecer un poquito!"),
        L("ABU", "¡Vas a crecer todos los días!")]),
    # 31 · Lolo llega
    ("beach", ["🐌"], f"{O} TOTO PIPO {YO}", [
        L(O, "¡LLEGUÉ! ¡Llegué primero! ¿Ya empieza?"),
        L("TOTO", "¡Ja, ja! ¡Lolo! ¡Ya empezó el año!"),
        L(O, "¿Ya? ¡Qué año tan rápido!"),
        L(YO, "¡TIC!"),
        L(O, "¡TAC! ¡Uy! ¡Yo también!"),
        L("PIPO", "¡Ja, ja! ¡Y tú, dilo fuerte! ¡TIC!"),
        L("ALL", "¡TAC!")]),
    # 32 · buenas noches, Añito
    ("beach", ["🌙"], f"PIPO TOTO {YO} LULA:calm ZUMBI ABU", [
        L("PIPO", "¡Dilo con nosotros! ¡Un, dos, tres…"),
        L("ALL", "¡A descubrir otra vez!"),
        L("TOTO", "¡Shhh! Añito se durmió."),
        L(YO, "Tic… zzz… tac… zzz…"),
        L("PIPO", "Feliz año, amiguito. ¡Hasta mañana!")]),
    ("SONGCLIP", "anonuevo", 71.9, 84.9),
]


# ================================================================ puesta en escena
_T = lambda n: [MU, dict(mode="theme", name=n)]  # noqa: E731
CASA = [*_T("casaabu_luna"), dict(mode="luz", nivel="atardecer", frm=0, at="inicio")]
JAR, BOS, PLA, VAL, NIE, MAR = _T("night"), _T("noche_bosque"), _T("noche_plaza"), _T("valle_noche"), _T("noche_nieve"), _T("noche_playa")
AB = lambda v, *f, **k: [CAM(v, i, fija=True, abierto=True, **k) for i in f]  # noqa: E731
CO_ = lambda v, *f: [CAM(v, i) for i in f]  # noqa: E731
CORRE = lambda w, a, f, **k: WALK(w, a, f, correr=True, **k)  # noqa: E731
VUELA = lambda w, a, f, z=2.0: WALK(w, a, f, alto=z, libre=True)  # noqa: E731
TEMB = lambda f, *ws: [A(w, "temblar", f) for w in ws]  # noqa: E731
RISA = lambda f, *ws: [CARA(w, "risa", f) for w in ws]  # noqa: E731
SORP = lambda f, *ws: [CARA(w, "sorpresa", f) for w in ws]  # noqa: E731
TODOS = lambda que, f, *ws: [A(w, que, f) for w in ws]  # noqa: E731
FUEGO = lambda tipo, f, **k: dict(mode="fuegos", tipo=tipo, frm=f, **k)  # noqa: E731
FONDO, GRAN = dict(mode="fuegos", show="fondo"), dict(mode="fuegos", show="gran")
TOB = lambda w, f, **k: JUEGO("tobogan", w, f, **k)  # noqa: E731
ROS = (4.2, 2.6)
DENTRO = (-7.35, 1.98)      # adentro del tronco hueco de Nino
BOCA = (-5.9, 1.3)


def _al_carro(w, dx, z):
    """Sube de un salto al carrito que arrastra Rosaura (frase 1) y viaja adentro, a la misma velocidad que ella (frase 3 en adelante)."""
    return [WALK(w, (ROS[0] - 3.0 + dx, ROS[1]), 2, alto=z, libre=True, dur=1.1, junto="carro"), WALK(w, (ROS[0] - 7.7 + dx, ROS[1]), 3, alto=z, libre=True, dur=16.5, junto="carro")]


STAGE31 = {
    0: [*CASA, *AB("reloj", 0, 1, 2, 4), *AB("general", 3, 5), *_cast((Y, (7.5, 5.2)), ("TOTO", (5.7, 4.7)), ("ABU", (-1.2, 1.4)), ("ZUMBI", (1.2, 1.8)), ("PIPO", (3.0, 1.6))),
        G("puerta33", (8.5, 7.35), 1.0, 0, mostrar=False), CARA("TOTO", "miedo", 0, 1), *TEMB(0, "TOTO"), SFX("riing", 0), A(Y, "saltar_alto", 0), A("TOTO", "saltar_alto", 1), *RISA(2, Y), CORRE(Y, (-6.8, 0.6), 2),
        CARA("ABU", "sorpresa", 3), WALK("TOTO", (5.2, 4.3), 3), CARA("TOTO", "verguenza", 4), CORRE(Y, (8.2, -0.3), 5), A("ZUMBI", "girar", 5), *SORP(5, "PIPO"), SFX("tada", 0)],
    2: [*CASA, *AB("reloj", 0, 1, 2), *CO_("general", 3, 4), *AB("general", 5), *_cast(("TOTO", (7.2, 5.0)), ("ABU", (0.0, -0.2)), ("PIPO", (-2.2, 0.2)), ("LULA", (-4.6, 0.6)), ("ZUMBI", (2.3, 0.6))),
        A("TOTO", "balancearse", 0), SFX("tictac", 0), SFX("campanada", 1), ON("bell25", "TOTO", 1, 1, at=(0.0, -0.42), w=0.8, magia=True), ON("bell25", "TOTO", 2, 4, at=(0.0, 0.13), w=1.0, magia=True), A("TOTO", "saltar_alto", 1), A("TOTO", "girar", 2), CARA("TOTO", "miedo", 2), WALK("TOTO", (4.4, 0.4), 2),
        A("ABU", "mirar_camara", 3), CARA("LULA", "miedo", 4), A("LULA", "temblar", 4), A("PIPO", "brazos_arriba", 5), CORRE("PIPO", (-3.4, 0.8), 5), CORRE("TOTO", (1.8, 0.0), 5)],
    3: [*CASA, *AB("sillon", 0, 1, 2), *CO_("general", 3, 4, 5), *AB("general", 6, 7), *_cast((Y, (4.4, 5.6)), ("ZUMBI", (-2.4, 4.6)), ("TOTO", (-6.2, 2.6)), ("PIPO", (-0.6, 2.2)), ("ABU", (1.2, 2.4))),
        A("ZUMBI", "senalar", 0, hacia="sillon"), ON("cobija26", "TOTO", 0, 0, at=(0.0, -0.12), w=1.0, magia=True), ON("cobija26", "ZUMBI", 1, 2, at=(0.0, 0.1), w=1.35, magia=True), A("TOTO", "saltar_alto", 1), SFX("whoosh", 1), CARA("ZUMBI", "enojo", 2), *TEMB(2, "ZUMBI"),
        A("ABU", "agacharse", 3), SFX("tictac", 3, at="fin"), *SORP(4, Y, "TOTO"), A(Y, "saltar_alto", 4), A("PIPO", "mirar_camara", 5), A("PIPO", "saltitos", 5), *TODOS("saltar_alto", 6, "PIPO", "TOTO", "ZUMBI"),
        CORRE(Y, (2.9, 2.0), 4), CORRE(Y, (3.4, 3.8), 5), CORRE(Y, (6.0, 1.4), 7), SFX("boing", 7)],
    4: [*JAR, *AB("general", 0, 1, 2, 4, 6, 7), *CO_("general", 3, 5), *_cast((Y, (-3.4, 2.6)), ("ZUMBI", (-5.6, 0.4)), ("TOTO", (-7.0, -0.4)), ("PIPO", (-2.2, -0.6)), ("LULA", (4.2, 0.6))),
        CORRE(Y, (0.6, 2.8), 0), VUELA("ZUMBI", (-1.6, 1.6), 0, 1.5), CORRE("TOTO", (-0.4, 0.8), 1), CORRE(Y, (2.9, 0.2), 1), A("TOTO", "caer", 1, at="fin"), *RISA(2, Y), CORRE(Y, (-1.0, 2.0), 2), A("LULA", "girar", 3),
        A(Y, "saltitos", 4), CORRE(Y, (1.6, 1.6), 4), SFX("boing", 4), *RISA(5, "PIPO"), A("PIPO", "senalar", 5, hacia=Y), CARA("TOTO", "verguenza", 6), A("TOTO", "agacharse", 6), CORRE(Y, (9.5, 1.2), 6),
        CORRE("PIPO", (4.0, -0.4), 7), CORRE("TOTO", (2.4, -0.6), 7)],
    5: [*BOS, *AB("cerca_izq", 0, 1, 2, 3), *AB("izq", 4), *AB("boca", 5, 6), *_cast((N, (-3.2, -0.2)), ("PIPO", (-1.3, -0.4)), ("ZUMBI", (-0.4, 0.9)), ("TOTO", (-5.0, 0.4)), ("LULA", (0.6, 1.7)), (Y, DENTRO)),
        A("PIPO", "agacharse", 0), A(N, "saltitos", 1), *RISA(1, N), A("ZUMBI", "girar", 2), A(N, "senalar", 3, hacia="izquierda"), *RISA(3, N), A("PIPO", "brazos_arriba", 4),
        SFX("tictac", 5), *SORP(5, "PIPO"), WALK("PIPO", (-2.5, 3.2), 4, delay=1.2), WALK("TOTO", (-4.5, 0.7), 6)],
    6: [*BOS, *AB("boca", 0, 1, 2, 3, 4, 5, 6, 7), *_cast(("TOTO", (-4.7, 1.1)), (Y, DENTRO), (N, (-4.3, 3.6)), ("PIPO", (-3.1, 2.2)), ("ZUMBI", (-5.6, 3.3))),
        CARA("TOTO", "miedo", 1, 2), SFX("campanada", 1), *TEMB(1, "TOTO"), A("TOTO", "saltar_alto", 2), *RISA(3, N), A(N, "saltitos", 3), WALK(Y, (-5.75, 1.75), 4, libre=True), *RISA(4, Y), WALK("TOTO", (-5.0, 1.0), 5),
        A("TOTO", "abrazar", 5, hacia=Y), SFX("riing", 6), A(Y, "temblar", 6), A("TOTO", "saltar_alto", 7), CORRE(Y, (-1.9, 4.2), 7)],
    7: [*BOS, *AB("general", 0, 3, 4), *CO_("general", 1, 2), *_cast((N, (-1.0, -0.3)), ("PIPO", (1.0, -0.2)), ("LULA", (3.2, 0.7)), ("ZUMBI", (-5.2, 0.6)), ("TOTO", (-3.2, 0.1))),
        A("PIPO", "saltitos", 0), *RISA(1, N), A(N, "saltitos", 1), *SORP(2, "TOTO"), A("TOTO", "saltar_alto", 2), SFX("barriga", 2), CARA("ZUMBI", "enojo", 3), A("ZUMBI", "girar", 3), A("LULA", "senalar", 4, hacia="derecha"), *[G("footprints", (x, y), 0.62, 0, plano=True) for x, y in ((1.5, -1.3), (3.0, -1.5), (4.5, -1.3))], CORRE("PIPO", (2.4, -0.3), 4)],
    9: [*PLA, *AB("tobogan", 0, 1, 2, 3, 4, 5, 6), *_cast(("PIPO", tob_pt(5.2, -0.9)), ("TOTO", (-1.6, 1.2)), ("ZUMBI", (-0.4, 2.6))),
        TOB(Y, 0, ya=True, para=4), *RISA(0, Y), A("ZUMBI", "senalar", 1, hacia="cielo"), A("TOTO", "saltar_alto", 2), A("PIPO", "brazos_arriba", 3), SFX("whoosh", 4), TOB("TOTO", 5, ya=True, para=6), WALK("PIPO", tob_pt(5.4, 2.2), 5, delay=1.9), CORRE(Y, (-1.8, -2.4), 5), *SORP(5, "PIPO"), SFX("boing", 5), SFX("whoosh", 6)],
    10: [*PLA, *AB("general", 0, 5), *CO_("general", 1, 2, 3, 4), *_cast((O, (0.4, -1.9)), ("PIPO", (-1.6, -0.6)), ("TOTO", (-3.8, -0.1)), ("LULA", (2.8, 0.4))),
         WALK(O, (0.75, -1.95), 0), A("PIPO", "agacharse", 1), A(O, "saltitos", 2), A("LULA", "balancearse", 3), WALK(O, (1.1, -2.0), 4), SFX("whoosh", 4), *RISA(5, "TOTO", "PIPO"), A("TOTO", "saltitos", 5)],
    11: [*PLA, *AB("columpio", 0, 1, 2, 3, 4, 5, 6, 7), *_cast((Y, (-0.9, 2.4)), ("PIPO", (1.9, 2.4)), ("TOTO", (4.1, 2.6)), ("ZUMBI", (-2.2, 4.4)), ("LULA", (5.4, 4.4))),
         JUEGO("columpio_izq", Y, 0, ya=True, hasta=5), A("PIPO", "brazos_arriba", 0), A("PIPO", "mirar_camara", 0), SFX("tictac", 1), A("ZUMBI", "senalar", 2, hacia=Y), WALK("PIPO", (1.4, 2.5), 3), *RISA(4, Y),
         A("TOTO", "saltar_alto", 5), SFX("pum", 5, at="mitad"), CARA(Y, "miedo", 5, 6), *TEMB(5, Y), CORRE(Y, (-6.0, -2.6), 6, delay=1.6), *SORP(7, "LULA"), A("LULA", "mirar_camara", 7)],
    12: [*VAL, *AB("general", 0, 1, 2, 3, 4), *AB("nido", 5), *_cast((RS, ROS), (RR, (-0.4, 0.2)), (Y, (-2.6, 0.2))),
         *SORP(0, RR), A(RR, "saltar_alto", 0), A(Y, "saltitos", 2), WALK(RR, (-1.3, 0.1), 3), A(RR, "saltitos", 3), *RISA(4, Y), A(Y, "saltar_alto", 4), CORRE(Y, "en_nido", 4), CORRE(RR, (6.4, -0.3), 4), A(RR, "agacharse", 5)],
    13: [*VAL, *AB("izq", 0, 1, 2, 3), *CO_("izq", 4), *AB("nido", 5, 6, 7), *_cast(("PIPO", (-1.4, 0.2)), (RR, (0.4, 0.6)), ("TOTO", (-5.6, 4.7)), ("LULA", (-3.6, 1.0)), ("ZUMBI", (-2.6, 3.4)), (Y, "en_nido")),
         A("PIPO", "saltitos", 0), A(RR, "saltitos", 1), *RISA(2, "TOTO"), ON("leaf", "TOTO", 2, 4, at=(0.0, 0.62), w=0.42, magia=True), A("LULA", "senalar", 3, hacia="TOTO"), A("PIPO", "senalar", 4, hacia=RR), CORRE(RR, (6.5, -0.2), 4), VUELA("ZUMBI", (9.6, 4.6), 4, 1.7), A(RR, "saltar_alto", 5),
         A(Y, "saltar_alto", 6), *SORP(6, Y), SFX("riing", 6), A("ZUMBI", "senalar", 7, hacia=Y)],
    14: [*VAL, *AB("general", 0, 3, 4, 6), *CO_("general", 1, 2), *AB("general", 5), *_cast((RS, ROS), (Y, (0.6, -0.3)), ("PIPO", (-1.4, -0.2)), ("TOTO", (-3.4, 0.1)), (RR, (2.6, -0.9))),
         A(Y, "mirar_camara", 1), A("PIPO", "agacharse", 2), CARA(Y, "verguenza", 3), A(Y, "balancearse", 3), A(RR, "saltar_alto", 4), SFX("pum", 4, at="mitad"), CARA(Y, "miedo", 4, 5), *TEMB(4, Y), CORRE(Y, (-9.6, 0.4), 5), *SORP(6, "PIPO"), A("PIPO", "mirar_camara", 6)],
    15: [*VAL, *AB("general", 0, 1, 3, 4, 5, 6), *CO_("general", 2), *_cast((RS, (ROS[0] - 3.0, ROS[1])), ("PIPO", (4.6, 0.2)), ("TOTO", (2.4, 0.2)), ("ZUMBI", (-1.4, 0.8)), ("LULA", (-4.3, 0.6))),
         dict(G("carrito31", (4.3, 2.3), 1.24, 0, con=(RS, 3.22, -0.55), mostrar=False), solido=False),
         A("ZUMBI", "senalar", 0, hacia="izquierda"), CARA("TOTO", "verguenza", 1), A("TOTO", "agacharse", 1),
         *_al_carro("TOTO", 3.22, 0.52), *_al_carro("PIPO", 4.37, 0.36), VUELA("ZUMBI", (-4.0, 1.0), 2, 1.3), WALK("ZUMBI", (1.6, 3.6), 4, alto=3.4, libre=True, dur=2.0), WALK(RS, (ROS[0] - 3.01, ROS[1]), 0, dur=0.3, libre=True, junto="carro"), WALK(RS, (ROS[0] - 7.7, ROS[1]), 3, dur=16.5, libre=True, junto="carro"), *[SFX("pum", 3, at=0.4 + 1.0 * k) for k in range(4)],
         *RISA(3, "PIPO"), WALK("LULA", (6.4, 3.4), 2, alto=1.5, libre=True, dur=2.2), WALK("LULA", (4.4, 3.4), 3, alto=1.5, libre=True, dur=16.5), CARA("LULA", "miedo", 4), A("TOTO", "mirar_camara", 5), *RISA(6, "TOTO")],
    17: [*NIE, *AB("general", 0, 3, 5, 6), *CO_("general", 1, 2), *AB("lago", 4), *_cast((CO, (0.4, 0.8)), ("PIPO", (-1.6, -0.2)), ("ZUMBI", (2.6, 0.2)), ("TOTO", (5.6, 10.2)), (Y, (3.6, 3.6))),
         A(CO, "brazos_arriba", 0), A("ZUMBI", "temblar", 1), WALK("PIPO", (-1.0, -0.4), 2), A(CO, "senalar", 3, hacia="derecha"), SFX("whoosh", 3), WALK("TOTO", (8.0, 11.9), 4), A("TOTO", "girar", 4), WALK("TOTO", (4.0, -0.2), 5, correr=True),
         A("TOTO", "caer", 5, at="fin"), *RISA(6, Y, "PIPO"), CORRE(Y, (2.2, 1.8), 6), A(Y, "saltitos", 6)],
    18: [*NIE, *AB("general", 0, 5, 6), *CO_("general", 1, 2, 3, 4), *_cast((Y, (0.4, 0.2)), ("PIPO", (-1.6, -0.3)), ("TOTO", (2.9, 0.0)), ("LULA", (-4.0, 0.7)), ("ZUMBI", (5.0, 0.5))),
         A("PIPO", "mirar_camara", 0), A("PIPO", "brazos_arriba", 0), *TEMB(1, Y), SFX("tictac", 1), *TEMB(2, Y), *TEMB(3, Y), CARA(Y, "miedo", 2, 3), CARA("LULA", "miedo", 2), A("PIPO", "senalar", 3, hacia=Y), WALK("TOTO", (1.5, -0.1), 4), A("TOTO", "abrazar", 5, hacia=Y), *RISA(5, Y),
         A("ZUMBI", "girar", 6), dict(mode="heart", who="TOTO", frm=5)],
    19: [*NIE, *CO_("general", 0, 1, 2, 3, 4, 5, 6), *AB("general", 7), *_cast((Y, (0.4, -0.2)), ("PIPO", (-1.5, -0.4)), ("TOTO", (2.0, -0.1)), ("LULA", (-3.9, 0.5)), ("ZUMBI", (4.2, 0.5))),
         A("PIPO", "agacharse", 0), CARA(Y, "miedo", 1), *TEMB(1, Y), *SORP(2, "LULA"), CARA(Y, "miedo", 3), *TEMB(3, Y), CARA("TOTO", "miedo", 4), A("TOTO", "agacharse", 4), *SORP(5, Y), A("TOTO", "mirar_camara", 6), A("PIPO", "abrazar", 7, hacia=Y), WALK("PIPO", (-0.7, -0.4), 7), *RISA(7, Y)],
    20: [*NIE, *AB("general", 0, 1, 2, 5), *CO_("general", 3, 4), *_cast((RA, (3.4, 1.6)), ("ZUMBI", (-3.6, 0.5)), ("PIPO", (-1.8, -0.2)), (Y, (0.0, -0.3)), ("TOTO", (1.6, -0.2))),
         *SORP(0, "ZUMBI"), A("ZUMBI", "girar", 0), SFX("campanada", 0), A("PIPO", "saltitos", 1), A(RA, "saltitos", 2), *RISA(3, "TOTO"), WALK(Y, (0.2, -0.5), 4), A("TOTO", "saltitos", 5), CORRE(Y, (4.6, -0.6), 5, delay=1.3), CORRE("TOTO", (6.0, -0.5), 5, delay=1.3), CORRE("PIPO", (3.0, -0.7), 5, delay=1.3)],
    21: [*MAR, *AB("general", 0, 3, 7), *CO_("general", 1, 2, 4, 5, 6), *_cast(("ABU", (0.6, -0.2)), ("PIPO", (-1.6, -0.3)), (Y, (2.5, -0.4)), ("TOTO", (4.4, 0.0)), ("LULA", (-4.0, 0.6))),
         A("ABU", "brazos_arriba", 0), CARA(Y, "verguenza", 1), A("ABU", "mirar_camara", 2), A("PIPO", "taparse", 3), A("PIPO", "mirar_camara", 4), A("PIPO", "taparse", 4), A("TOTO", "girar", 5), *SORP(5, "TOTO"), A(Y, "saltitos", 6), *RISA(6, Y), WALK("LULA", (0.9, 1.3), 7), A("LULA", "saltitos", 7)],
    22: [*MAR, *CO_("general", 0, 1, 2, 7), *AB("fiesta", 3, 4, 5, 6), *_cast((Y, (0.5, -0.4)), ("LULA", (-0.6, 1.4)), ("PIPO", (-1.7, -0.4)), ("ABU", (2.8, 0.0)), ("TOTO", (4.9, 0.2))),
         ON("orejeras33", Y, 0, 0, at=(0.5, 0.86), w=0.9, magia=True), SFX("brillito", 0), POSE(Y, "Añito orejeras", 1, 7), *RISA(1, Y), A(Y, "balancearse", 1), A("ABU", "saltitos", 2), CARA("ABU", "risa", 2),
         FUEGO("flor", 3, col="rosa", col2="dorado", x=0.5, z=8.6, r=2.6, vol=0.25), *SORP(4, Y), FUEGO("flor", 5, col="celeste", col2="blanco", x=-3.0, z=8.8, r=2.8, vol=0.25), FUEGO("flor", 6, col="violeta", col2="dorado", x=3.2, z=9.0, r=2.8, vol=0.25),
         A("PIPO", "senalar", 3, hacia="cielo"), A("TOTO", "saltar_alto", 6), *RISA(7, Y), A(Y, "saltitos", 7)],
    23: [*MAR, *CO_("general", 0, 1, 2, 3, 4), *AB("general", 5, 6), *_cast((N, (-3.6, -0.2)), (CO, (-0.6, 0.6)), (RR, (3.5, -0.2)), ("TOTO", (6.5, 0.1)), ("PIPO", (2.1, -0.6))),
         A(N, "saltitos", 0), *RISA(1, CO), *SORP(2, "PIPO"), A("PIPO", "senalar", 2, hacia=CO), A(CO, "saltitos", 3), A(RR, "saltar_alto", 4), ON("orejeras33", N, 0, None, at=(0.0, 0.2), w=1.05), G("hielo31", (0.75, 0.3), 0.62, 0), G("charco31", (-0.6, 0.15), 0.32, 2, plano=True, magia=True), G("galletas31", (4.75, 0.5), 1.25, 4, mostrar=True, magia=True), A("TOTO", "saltar_alto", 5), *RISA(6, "PIPO", "TOTO")],
    24: [*MAR, *CO_("general", 0, 1, 2, 3, 4, 5), *_cast(("ZUMBI", (-3.8, 0.4)), ("ABU", (2.6, 0.0)), ("PIPO", (-1.7, -0.4)), ("TOTO", (4.9, 0.2)), (YO, (0.4, -0.5))),
         A("ZUMBI", "girar", 0), *SORP(1, "ABU"), A("PIPO", "senalar", 2, hacia="izquierda"), CARA("TOTO", "miedo", 3), CARA(YO, "verguenza", 4), A("ZUMBI", "girar", 5)],
    25: [*MAR, *AB("general", 2, 5), *CO_("general", 0, 1, 3, 4, 6), *_cast(("TOTO", (-3.4, -0.2)), ("LULA", (-5.6, 0.5)), (RS, (2.4, 6.6)), ("PIPO", (-1.4, -0.4)), (YO, (0.8, -0.5))),
         A("TOTO", "saltitos", 0), A("LULA", "saltitos", 1), SFX("campanada", 2, at="mitad"), A(RS, "saltitos", 2), *SORP(3, "TOTO"), A("PIPO", "mirar_camara", 4), *TODOS("balancearse", 5, "PIPO", "TOTO", "LULA", YO), SFX("tictac", 5), *RISA(6, YO), A(YO, "temblar", 6)],
    26: [*MAR, *AB("general", 0), *CO_("general", 1, 2, 3, 4, 5, 6), *_cast(("ABU", (0.2, 0.3)), ("PIPO", (-1.8, -0.4)), ("TOTO", (3.8, 0.0)), ("LULA", (-4.0, 0.5)), ("ZUMBI", (5.8, 0.6)), (YO, (2.0, -0.7))),
         A("ABU", "mirar_camara", 0), A("PIPO", "brazos_arriba", 1), A("TOTO", "saltitos", 2), A("LULA", "abrazar", 3, hacia="PIPO"), A("ZUMBI", "girar", 4), *RISA(5, YO), A("PIPO", "mirar_camara", 6), dict(mode="heart", who="ABU", frm=0)],
    27: [*MAR, *CO_("general", 0, 1, 2), *AB("general", 3, 4), *AB("fiesta", 5, 6), *_cast((YO, (0.4, -0.7)), ("PIPO", (-1.5, -0.4)), ("TOTO", (2.2, -0.3)), ("ABU", (4.3, 0.1)), ("LULA", (-3.8, 0.5)), ("ZUMBI", (-5.6, 0.6))),
         CARA(YO, "miedo", 1), *TEMB(1, YO), WALK("PIPO", (-1.05, -0.45), 1), WALK("TOTO", (1.75, -0.35), 1), A("PIPO", "mirar_camara", 2), *TODOS("saltitos", 3, "PIPO", "TOTO"), SFX("tambor", 3), *TODOS("saltitos", 4, "LULA", "ABU"), *TODOS("saltitos", 5, "PIPO", "TOTO", "ZUMBI"), SFX("campanada", 6), A(YO, "saltar_alto", 6), *RISA(6, YO, "PIPO", "TOTO"),
         FUEGO("peonia", 6, col="dorado", x=0, z=12, r=6.0, vol=0.5, at="mitad"), FUEGO("corazon", 6, col="rosa", x=-6, z=11.5, r=4.6, at="fin", sube=0.7)],
    29: [*MAR, *AB("fiesta", 0, 1, 2, 3, 4), *CO_("general", 5, 6), *AB("fiesta", 7), *_cast(("LULA", (-4.2, 0.5)), ("TOTO", (-2.2, -0.2)), ("ZUMBI", (4.0, 0.4)), (RR, (2.2, -0.3)), (YO, (0.6, -0.7)), ("PIPO", (-0.7, -0.5))),
         FUEGO("corazon", 0, col="rosa", x=0, z=12, r=6.2), FUEGO("palmera", 1, col="verde", x=-2, z=12.5, r=6.0), FUEGO("flor", 2, col="celeste", col2="blanco", x=3, z=12, r=5.6), FUEGO("estrella", 3, col="dorado", x=2, z=12, r=5.8),
         FUEGO("lluvia", 4, x=-4, z=13, r=6.5), FUEGO("lluvia", 4, x=4, z=13.5, r=6.5, at="mitad"), FUEGO("peonia", 6, col="naranja", x=0, z=11, r=5.0), FUEGO("doble", 7, col="celeste", col2="rosa", x=-3, z=12, r=5.6), FUEGO("peonia", 7, col="verde", x=4, z=13, r=5.6, at="mitad"),
         A("LULA", "senalar", 0, hacia="cielo"), A("TOTO", "saltar_alto", 1), A("ZUMBI", "girar", 2), A(RR, "saltitos", 3), A("PIPO", "brazos_arriba", 4), A(YO, "mirar_camara", 5), *RISA(6, YO), A(YO, "saltar_alto", 6), A("TOTO", "saltitos", 7)],
    30: [*MAR, FONDO, *CO_("general", 0, 1, 2, 3, 4, 5, 6), *AB("fiesta", 7), *_cast(("PIPO", (-1.3, -0.5)), ("TOTO", (2.4, -0.2)), ("ABU", (4.6, 0.1)), ("LULA", (-3.6, 0.4)), ("ZUMBI", (-5.5, 0.6)), (YO, (0.6, -0.7))),
         A("PIPO", "abrazar", 0, hacia=YO), A("ABU", "mirar_camara", 1), A("TOTO", "saltar_alto", 2), A("LULA", "girar", 3), VUELA("ZUMBI", (-5.2, 0.8), 4, 1.9), A("PIPO", "mirar_camara", 5), A(YO, "estirarse", 6), dict(mode="heart", who="PIPO", frm=0),
         ON("galletas31", "TOTO", 2, 2, at=(0.0, -0.45), w=0.95, magia=True), ON("rainbow", "LULA", 3, 3, at=(0.0, -0.42), w=1.35, magia=True), ON("moon", "ZUMBI", 4, 4, at=(0.0, -0.6), w=0.9, magia=True)],
    31: [*MAR, FONDO, *AB("general", 0, 6), *CO_("general", 1, 2), CAM("general", 3, trans="corte"), *CO_("general", 4, 5), *_cast((O, (0.2, -1.0)), ("TOTO", (2.6, -0.2)), ("PIPO", (-1.9, -0.3)), (YO, (-3.8, -0.2))),
         WALK(O, (0.5, -1.0), 0), SFX("whoosh", 0), *RISA(1, "TOTO"), *SORP(2, O), A(YO, "saltitos", 3), SFX("tictac", 3), *SORP(4, O), A(O, "saltitos", 4), *RISA(5, "PIPO"), A("PIPO", "mirar_camara", 5), *TODOS("saltar_alto", 6, "PIPO", "TOTO", YO)],
    32: [*MAR, FONDO, *AB("fiesta", 1), *CO_("general", 0, 2, 3), *AB("fiesta", 4), *_cast(("PIPO", (-1.4, -0.4)), ("TOTO", (2.3, -0.3)), (YO, (0.6, -0.7)), ("LULA", (-3.6, 0.4)), ("ZUMBI", (-5.6, 0.6)), ("ABU", (4.6, 0.1))),
         A("PIPO", "mirar_camara", 0), *TODOS("saltar_alto", 1, "PIPO", "TOTO", "ZUMBI"), A(YO, "bostezar", 1), A(YO, "dormir", 2, hasta=4), A("PIPO", "abrazar", 4, hacia=YO), dict(mode="heart", who="PIPO", frm=4)],
}


# ------------------------------------------------------------------ 28/12: lo que se dice se ve (avisos de revisar.py 31 --solo-guion)
def _cambiar(esc, who, frm, viejo, nuevo):
    for q in STAGE31[esc]:
        if q.get("mode") == "accion" and q.get("who") == who and q.get("frm") == frm and q.get("que") == viejo:
            q["que"] = nuevo
            q.pop("hacia", None)
            return
    raise ValueError(f"escena {esc}: no está {who} {viejo} en la frase {frm}")


_cambiar(4, "G:Añito", 4, "saltitos", "saltar_alto")
_cambiar(5, "G:Nino", 3, "senalar", "esconderse")
_cambiar(12, "G:Añito", 4, "saltar_alto", "esconderse")
_cambiar(13, "G:Rorro", 1, "saltitos", "esconderse")
STAGE31[13].append(dict(mode="accion", who="TOTO", que="esconderse", frm=2))


# ------------------------------------------------------------------ 28/12: escenas nuevas de pura acción (de 14 a más de 20 minutos)
# NUEVAS = [(después de qué escena, escena, puesta en escena)]; al final se insertan y todo se numera de nuevo.
NUEVAS = [
    # la huerta: la zanahoria, la regadera que se ríe y la lluvia que moja a quien no era
    (4, ("night", ["🥕"], f"ZUMBI TOTO PIPO {Y} LULA:happy", [
        L("ZUMBI", "¡Zzzí! ¡Está entre las verduras!"),
        L("TOTO", "¡Veo una colita naranja! ¡La agarro!"),
        L("TOTO", "¡Uf! ¡Era una zanahoria!"),
        L("PIPO", "¡Esa planta se ríe! ¡TIC!"),
        L(Y, "¡TAC! ¡Ay, siempre me pasa!"),
        L("LULA", "¡Yo lo mojo! ¡Lluvia, lluvia!"),
        L("TOTO", "¡Lula! ¡Ese soy yo! ¡Brrr!"),
        L("PIPO", "¡Se fue al bosque! ¡Corran!")]),
     [*JAR, *AB("huerta", 0, 1, 2, 3, 4, 5, 6, 7), *_cast(("ZUMBI", (10.9, 2.3)), ("TOTO", (8.7, 2.2)), ("PIPO", (5.6, 2.2)), ("LULA", (7.8, 6.8)), (Y, (10.6, 6.4))),
      A("ZUMBI", "senalar", 0, hacia="derecha"), OBJ("zana", "carrot", en=(9.5, 2.5), alto=0.85, pasa=[("agarra", "TOTO", 1), ("tira", (9.9, 1.5), 2)]), A("TOTO", "caer", 2), SFX("plop", 1, at="fin"), SFX("crash", 2),
      A("PIPO", "senalar", 3, hacia=Y), *TEMB(3, Y), *RISA(3, Y), A(Y, "saltar_alto", 4), SFX("riing", 4), CORRE(Y, (13.2, 6.8), 5), WALK("TOTO", (8.0, 2.2), 3), VUELA("LULA", (7.4, 4.6), 3, 0.01), VUELA("LULA", (7.9, 4.6), 5, 0.55), dict(mode="rain", who="TOTO", frm=5, hasta=6), A("LULA", "saltitos", 5), *TEMB(6, "TOTO"), CARA("TOTO", "enojo", 6),
      *RISA(6, "PIPO"), dict(CORRE("PIPO", (4.4, 1.6), 7), delay=1.7), dict(CORRE("TOTO", (6.2, 1.4), 7), delay=1.9)]),
    # sube uno, baja el otro: la casa del árbol
    (5, ("night", ["🌳"], f"{Y} TOTO PIPO ZUMBI", [
        L(Y, "¡Desde aquí arriba veo todo! ¡Yuju!"),
        L("TOTO", "¡Yo subo! ¡Ahora sí te tengo!"),
        L(Y, "¡Y yo bajo! ¡Adiós!"),
        L("TOTO", "¡Llegué! ¿Eh? ¿Dónde está?"),
        L("PIPO", "¡Abajo, Toto! ¡Está abajo!"),
        L("TOTO", "¡No te muevas! ¡Ya bajo!"),
        L("ZUMBI", "¡Zzzay! ¡Así no terminamos nunca!")]),
     [*BOS, *AB("izq", 0, 1, 2, 3, 4, 5, 6), *_cast((Y, (-5.0, 6.55)), ("TOTO", (-2.6, 2.6)), ("PIPO", (-0.6, 1.0)), ("ZUMBI", (0.8, 1.8))),
      WALK(Y, (-5.0, 6.5), 0, alto=2.05, libre=True, ya=True), *RISA(0, Y), A(Y, "saltitos", 0), JUEGO("casa_arbol", "TOTO", 1, hasta=4, lugar="escalera"), WALK(Y, (-6.4, 2.0), 2, libre=True), SFX("boing", 2), *SORP(3, "TOTO"),
      A("PIPO", "senalar", 4, hacia=Y), A("PIPO", "saltitos", 4), *RISA(4, Y), CORRE(Y, (-8.4, 0.2), 5), A("ZUMBI", "girar", 6), CARA("ZUMBI", "enojo", 6)]),
    # el búho contesta en lugar de Añito
    (6, ("night", ["🦉"], f"PIPO TOTO {BU} ZUMBI {Y}", [
        L("PIPO", "¡Todos juntos! ¡Fuerte! ¡TIC!"),
        L(BU, "¡UUUH!"),
        L("TOTO", "¿Uuuh? ¡Ese reloj está roto!"),
        L("PIPO", "¡Otra vez! ¡TIC!"),
        L(BU, "¡UUUH! ¿Quién me despertó?"),
        L("ZUMBI", "¡Zzzay! ¡Es un búho! ¡Perdón!"),
        L(Y, "¡TAC! ¡Yo también lo desperté!"),
        L(BU, "¡Vuelvan de día, por favor! ¡Uuuh!")]),
     [*BOS, *AB("general", 0, 3, 6), *CO_("general", 1, 2, 4, 5, 7), *_cast(("PIPO", (-1.4, -0.4)), ("TOTO", (-3.4, 0.0)), (BU, (1.4, 0.3)), ("ZUMBI", (3.4, 0.5)), (Y, (5.4, 1.2))),
      A("PIPO", "brazos_arriba", 0), A(BU, "saltar_alto", 1), *SORP(2, "TOTO"), WALK("TOTO", (-0.2, 0.9), 2), A("PIPO", "saltitos", 3), A(BU, "girar", 4), A("TOTO", "saltar_alto", 4), A("ZUMBI", "girar", 5), CARA("ZUMBI", "verguenza", 5),
      A(Y, "saltar_alto", 6), *RISA(6, Y), CORRE(Y, (7.4, 1.0), 7), A(BU, "bostezar", 7)]),
    # el puente que baila
    (8, ("night", ["🌉"], f"{Y} ZUMBI TOTO LULA:happy PIPO", [
        L(Y, "¡Boing, boing! ¡El puente baila!"),
        L("ZUMBI", "¡Zzzí! ¡Está en el puente!"),
        L("TOTO", "Yo cruzo despacito… despaciiito…"),
        L(Y, "¡BOING!"),
        L("TOTO", "¡AAAH! ¡Un baño de noche!"),
        L("LULA", "¡Yo te seco! ¡Fuuuu!"),
        L("TOTO", "¡Ja, ja! ¡Quedé esponjoso!"),
        L("PIPO", "¡Rápido! ¡Llegó a la plaza!")]),
     [*BOS, *AB("puente", 0, 2, 3, 4), *AB("der", 1, 5, 6, 7), *_cast((Y, "puente"), ("TOTO", (1.0, 3.4)), ("ZUMBI", (1.4, 0.8)), ("LULA", (-0.4, 0.8)), ("PIPO", (-0.1, -0.6))),
      dict(mode="puente", golpes=[(0, 0.22), (2, 0.12), (3, 0.40)]), A(Y, "saltar_alto", 0), SFX("boing", 0), A("ZUMBI", "senalar", 1, hacia="derecha"), WALK("TOTO", "puente_izq", 2), CARA("TOTO", "miedo", 2, 3), WALK(Y, "puente_der", 2), A(Y, "saltar_alto", 3), SFX("boing", 3), SFX("boing", 2),
      WALK("TOTO", "agua", 4, cae=True, dur=0.95, sube=1.1), *SORP(4, "TOTO"), dict(mode="chapuzon", who="TOTO", frm=4, dt=0.9, fuerza=1.25), dict(mode="cuerpo", who="TOTO", como="mojado", frm=4, dt=0.92, hasta=5, dt_fin=1.5), SFX("splash", 4, at=0.88),
      VUELA("ZUMBI", (6.6, 2.6), 4, 0.6), WALK("TOTO", (3.4, 0.8), 5), dict(mode="rafaga", who="LULA", frm=5, lado=1), A("LULA", "saltitos", 5), dict(mode="cuerpo", who="TOTO", como="esponjoso", frm=5, dt=1.5), *RISA(6, "TOTO"), A("TOTO", "girar", 6), CORRE("PIPO", (4.6, -0.6), 7)]),
    # la trampa de la galleta
    (10, ("night", ["🍪"], f"PIPO TOTO ZUMBI {Y}", [
        L("PIPO", "¡Una trampa! ¡Con esta galleta!"),
        L("PIPO", "¡Todos a esconderse! ¡Shhh!"),
        L("TOTO", "Mmm… ¿quién dejó esta galleta?"),
        L("ZUMBI", "¡Zzzay! ¡Toto! ¡Era la trampa!"),
        L("TOTO", "¡Uy! ¡Qué rica estaba la trampa!"),
        L("PIPO", "¡Pongo otra! ¡Tú no la mires!"),
        L("TOTO", "No la miro… no la miro… ¡Ñam!"),
        L(Y, "¡Ja, ja, ja! ¡Otra vez, otra vez!")]),
     [*PLA, *AB("general", 0, 1, 2, 4, 6, 7), *CO_("general", 3, 5), *_cast(("PIPO", (0.6, -0.4)), ("TOTO", (-3.6, 0.0)), ("ZUMBI", (3.4, 0.6)), (Y, (-1.6, 3.4))),
      OBJ("g1", "cookie", en=("mano", "PIPO"), alto=0.42, pasa=[("suelta", (-1.0, -0.8), 0), ("agarra", "TOTO", 2), ("come", "TOTO", 2)]), OBJ("mata", "bush28", en=(2.9, 0.5), alto=0.95), CORRE("PIPO", (2.4, 1.3), 1), A("PIPO", "esconderse", 1), WALK("ZUMBI", (3.5, 1.4), 1), A("ZUMBI", "esconderse", 1),
      CARA("ZUMBI", "enojo", 3), A("ZUMBI", "girar", 3), *RISA(4, "TOTO"), A("TOTO", "saltitos", 4),
      OBJ("g2", "cookie", en=("mano", "PIPO"), alto=0.42, frm=5, pasa=[("suelta", (-1.3, -1.0), 5), ("agarra", "TOTO", 6), ("come", "TOTO", 6)]), WALK("PIPO", (1.5, -0.6), 5), A("TOTO", "taparse", 5), SFX("nam", 2, at="fin"), SFX("nam", 6, at="fin"),
      *RISA(7, Y), A(Y, "saltar_alto", 7), *SORP(7, "PIPO")]),
    # el subibaja que lo manda a volar (y cae en el columpio)
    (10, ("night", ["⚖"], f"{Y} TOTO PIPO ZUMBI", [
        L(Y, "¡Un subibaja! ¡Sube y baja!"),
        L("TOTO", "¡Ahora sí! ¡Me siento de este lado!"),
        L(Y, "¡AAAH! ¡Estoy volandooo!"),
        L("PIPO", "¡Toto! ¡Lo mandaste a las nubes!"),
        L("TOTO", "¡Uy! ¡Creo que comí mucha galleta!"),
        L("ZUMBI", "¡Zzzí! ¡Cae! ¡Cae en el columpio!")]),
     [*PLA, *AB("subibaja", 0, 1, 2, 3, 4, 5), *_cast((Y, (8.05, 2.6)), ("TOTO", (4.3, 1.6)), ("PIPO", (3.0, 2.4)), ("ZUMBI", (6.3, 4.6))),
      VUELA("ZUMBI", (6.3, 4.6), 0, 1.7), A(Y, "saltitos", 0), JUEGO("subibaja_izq", "TOTO", 1, hasta=5), VUELA(Y, (7.6, 3.4), 2, 3.4), SFX("boing", 2), SFX("silbido", 2, at="mitad"), *SORP(3, "PIPO"), A("PIPO", "senalar", 3, hacia="cielo"),
      CARA("TOTO", "verguenza", 4), VUELA(Y, (4.6, 5.4), 4, 2.6), A("ZUMBI", "senalar", 5, hacia="izquierda")]),
    # ¿qué huevo hace tac?
    (13, ("night", ["🥚"], f"{RR} PIPO TOTO {Y} {RS} ZUMBI", [
        L(RR, "¡Hay muchos huevos! ¿Cuál hace TAC?"),
        L("TOTO", "¡Este! ¡Lo escucho! ¡Hace… nada!"),
        L("PIPO", "¡Probemos juntos! ¡TIC!"),
        L(Y, "¡TAC, tac, tac! ¡Huevo a la fuga!"),
        L("TOTO", "¡AAAH! ¡El huevo tiene patitas!"),
        L("ZUMBI", "¡Zzzí! ¡Dobló a la izquierda!"),
        L(RS, "¡Con cuidado! ¡Es hora de dormir!"),
        L("PIPO", "¡Perdón, Rosaura! ¡Vamos en puntitas!")]),
     [*VAL, *AB("nido", 0, 1, 2, 3), *AB("general", 4, 5, 6), *CO_("general", 7), *_cast((RR, (6.2, 0.7)), ("TOTO", (8.8, 0.4)), ("PIPO", (4.8, 0.2)), (Y, "en_nido"), (RS, ROS), ("ZUMBI", (-2.0, 1.0))),
      dict(OBJ("huevo_a", "egg28", en=(9.05, 3.25, 0.24), alto=0.85), solido=False), dict(OBJ("huevo_b", "egg28", en=(10.15, 3.25, 0.24), alto=0.85), solido=False), dict(mode="cuerpo", who=Y, como="huevo", frm=0, ojos=3, hasta=6, dt_fin=0.3), dict(mode="chapuzon", who=Y, frm=6, dt=0.3, de="cascara", fuerza=0.6),
      A(RR, "saltitos", 0), A("TOTO", "agacharse", 1), *SORP(1, "TOTO"), A("PIPO", "brazos_arriba", 2), A(Y, "saltar_alto", 3), SFX("riing", 3), CORRE(Y, (2.0, -0.6), 4), A("TOTO", "saltar_alto", 4), CORRE("TOTO", (3.4, -0.2), 4), CORRE("PIPO", (0.2, 0.0), 4), CORRE(Y, (-5.0, -0.4), 5),
      A("ZUMBI", "girar", 5), CARA("PIPO", "verguenza", 7), WALK("PIPO", (-1.2, -0.3), 7)]),
    # la bola de nieve gigante
    (17, ("snow", ["☃"], f"TOTO PIPO {CO} ZUMBI {Y}", [
        L("TOTO", "¡Yo lo freno! ¡Con esta bola!"),
        L("PIPO", "¡Toto! ¡Cada vez es más grande!"),
        L("TOTO", "¡Uy, uy, uy! ¡No puedo pararla!"),
        L(CO, "¡Cuidado! ¡Bola gigante!"),
        L("ZUMBI", "¡Zzzay! ¡Abran paso!"),
        L("TOTO", "¡Achís! ¡Tengo nieve en la nariz!"),
        L(CO, "¡Hola, primo! ¡Qué guapo estás!"),
        L(Y, "¡Ja, ja! ¡Toto es un muñeco!")]),
     [*NIE, *AB("general", 0, 1, 2, 3, 4, 7), *CO_("general", 5, 6), *_cast(("TOTO", (-5.6, -0.2)), ("PIPO", (-2.8, 1.6)), (CO, (1.6, 1.8)), ("ZUMBI", (3.6, 1.6)), (Y, (5.4, 1.4))),
      dict(OBJ("bola", "snowball19", en=(-4.4, -0.3), alto=0.7, pasa=[("empuja", "TOTO", 0, dict(hacia=(-2.4, -0.4), dur=2.0, rueda=True, crece=(0.7, 1.0))), ("empuja", "TOTO", 1, dict(hacia=(-0.4, -0.5), dur=1.9, rueda=True, crece=(1.0, 1.4))), ("empuja", "TOTO", 2, dict(hacia=(1.8, -0.6), dur=1.8, rueda=True, crece=(1.4, 1.8))), ("empuja", "TOTO", 3, dict(hacia=(4.0, -0.8), dur=1.6, rueda=True, crece=(1.8, 2.2)))]), fuera=(4, 0.4)),
      CORRE("TOTO", (3.6, -0.8), 4, dentro=True), dict(mode="chapuzon", at=(3.9, -0.8), frm=4, dt=0.4, de="nieve", fuerza=1.5), dict(mode="cuerpo", who="TOTO", como="nevado", frm=4, dt=0.5),
      *SORP(1, "PIPO"), CARA("TOTO", "miedo", 2), A(CO, "brazos_arriba", 3), CORRE("ZUMBI", (4.6, 2.2), 4), SFX("whoosh", 2), SFX("plaf", 4, at=0.38), *SORP(4, "TOTO"), A("TOTO", "estornudar", 5), WALK(CO, (0.4, 0.4), 6), A(CO, "saltitos", 6),
      A("TOTO", "mirar_camara", 7), *RISA(7, Y), A(Y, "saltitos", 7), *RISA(7, "PIPO")]),
    # camina como pingüino, o te resbalas
    (17, ("snow", ["🐧"], f"{PI} TOTO PIPO ZUMBI {Y}", [
        L(PI, "¡Alto! ¡En el hielo se camina así!"),
        L("PIPO", "¡Como pingüinos! ¡Pasito, pasito!"),
        L("TOTO", "¡Yo voy corriendo! ¡Es más rápido!"),
        L("TOTO", "¡Uy, uy, uyyyyy!"),
        L("ZUMBI", "¡Zzzí! ¡Yo voy volando! ¡Ja, ja!"),
        L(PI, "¡Pasito, pasito! ¡Muy bien, naranjita!"),
        L("TOTO", "Pasito… pasito… ¡soy un pingüino!"),
        L(Y, "¡Y yo una bolita! ¡Fiuuuu!")]),
     [*NIE, *CO_("general", 0, 5), *AB("general", 1, 2, 3, 4, 6, 7), *_cast((PI, (0.6, 0.2)), ("PIPO", (-1.4, -0.2)), ("TOTO", (-3.6, 0.0)), ("ZUMBI", (2.8, 0.6)), (Y, (4.8, 1.4))),
      A(PI, "balancearse", 0, hasta=1), WALK(PI, (1.3, -0.1), 0), A("PIPO", "balancearse", 1), WALK("PIPO", (-0.8, -0.5), 1), CORRE("TOTO", (3.0, -0.8), 2), SFX("whoosh", 2), A("TOTO", "caer", 3), SFX("crash", 3), *RISA(4, "ZUMBI"), VUELA("ZUMBI", (3.4, 1.0), 4, 1.7),
      A(PI, "saltitos", 5), WALK("TOTO", (1.8, -0.8), 6), A("TOTO", "balancearse", 6), A(Y, "girar", 7), CORRE(Y, (-2.6, 1.4), 7), SFX("silbido", 7)]),
    # la canción del tic, tac: bailan para que Añito entre en calor
    (18, ("SONG", "tictac"), None),
    # el atajo de Ramito: de panza por la loma
    (20, ("snow", ["🛷"], f"{RA} {Y} TOTO LULA:happy ZUMBI PIPO", [
        L(RA, "¡El atajo es… de panza! ¡Fiuuu!"),
        L(Y, "¡Wiiiii! ¡Mejor que el tobogán!"),
        L("TOTO", "¡Yo voy en trineo! ¿Cómo frena?"),
        L(RA, "¡No frena!"),
        L("TOTO", "¡AAAAAAH!"),
        L("LULA", "¡Nube suavecita! ¡Aquí te atajo!"),
        L("TOTO", "¡Uf! ¡Caí en una almohada!"),
        L("ZUMBI", "¡Zzzí! ¡Ya se ve la playa!")]),
     [*NIE, *AB("der", 0, 1, 2, 3, 4, 5, 6, 7), *_cast((RA, "arriba_loma"), (Y, (7.2, 7.4)), ("TOTO", (8.6, 5.8)), ("LULA", (5.9, 1.6)), ("ZUMBI", (1.0, 2.4)), ("PIPO", (0.8, 0.4))),
      CORRE(RA, (5.0, 0.6), 0), A(RA, "agacharse", 0), SFX("whoosh", 0), CORRE(Y, (2.0, 0.4), 1), SFX("silbido", 1), *RISA(1, Y), ON("sled", "TOTO", 2, 4, at=(0.0, 0.92), w=1.15, magia=True), *SORP(3, "TOTO"), CARA("TOTO", "miedo", 4), CORRE("TOTO", (5.4, 3.4), 4),
      SFX("whoosh", 4), WALK("LULA", (3.02, 1.7), 4, dur=0.7, libre=True, junto="nube"), WALK("TOTO", (3.4, 2.0), 5, alto=1.8, libre=True, dur=0.8, junto="nube"), SFX("boing", 5), A("LULA", "balancearse", 6), *RISA(6, "TOTO"), A("TOTO", "balancearse", 6), A("ZUMBI", "girar", 7), *TODOS("saltitos", 7, "PIPO")]),
    # de a poquito: pim, pam… y el PUM queda para después
    (22, ("beach", ["🎇"], f"PIPO {YO} TOTO ABU LULA:happy", [
        L("PIPO", "¡Ahora uno mediano! ¡Digan… PAM!"),
        L("ALL", "¡PAM!"),
        L(YO, "¡Ay! ¡Uy! ¡Ay! … ¡Qué bonito!"),
        L("TOTO", "¡Yo también tiemblo! ¡Ven conmigo!"),
        L("ABU", "Respiramos juntos: ¡fuuuu!"),
        L("ALL", "¡Fuuuuu!"),
        L("PIPO", "¿Listo para un PUM de verdad?"),
        L(YO, "Todavía no… ¡un ratito más!")]),
     [*MAR, *AB("fiesta", 0, 1, 2), *CO_("general", 3, 4, 6, 7), *AB("general", 5), *_cast(("PIPO", (-1.7, -0.4)), (YO, (0.5, -0.5)), ("TOTO", (3.4, 0.0)), ("ABU", (5.4, 0.3)), ("LULA", (-4.0, 0.6))),
      A("PIPO", "brazos_arriba", 0), FUEGO("palmera", 1, col="verde", x=-1.0, z=10.5, r=4.4, vol=0.4), FUEGO("doble", 1, col="rosa", col2="dorado", x=4.0, z=11.0, r=4.2, vol=0.35, at="mitad"), *TODOS("saltar_alto", 1, "PIPO", "TOTO"),
      *TEMB(2, YO), CARA(YO, "miedo", 2), WALK("TOTO", (1.9, -0.3), 3), *TEMB(3, "TOTO"), A("TOTO", "abrazar", 4, hacia=YO), A("ABU", "estirarse", 4), *TODOS("bajito", 5, "PIPO", "TOTO", "ABU"), A("PIPO", "agacharse", 6), A(YO, "balancearse", 7)]),
    # el globo que hace pum: Añito se asusta, pero esta vez vuelve
    (23, ("beach", ["🎈"], f"{RR} TOTO {YO} PIPO ABU", [
        L(RR, "¡Traje un globo para Toto!"),
        L("TOTO", "¡Qué lindo! ¡Es mío, mío, mío!"),
        L("PIPO", "¡Toto! ¡Cuidado con tus cuernitos!"),
        L("TOTO", "¡Uy! ¡Perdón! ¡Fue sin querer!"),
        L(YO, "¡AAAH! ¡El PUM! ¡Me escondo!"),
        L("ABU", "¡Ya pasó! ¡Orejas y fuuuu!"),
        L(YO, "Fuuuu… ¡Ya pasó! ¡Volví solito!"),
        L("PIPO", "¡Qué valiente! ¡Choca la patita!")]),
     [*MAR, *AB("general", 0, 1, 3, 4), *CO_("general", 2, 5, 6, 7), *_cast((RR, (4.2, -0.2)), ("TOTO", (2.0, -0.3)), (YO, (0.0, -0.6)), ("PIPO", (-1.9, -0.4)), ("ABU", (-4.2, 0.2))),
      ON("globo30", RR, 0, 0, at=(0.3, -0.42), w=0.6, magia=True), ON("globo30", "TOTO", 1, 2, at=(0.24, -0.42), w=0.6, magia=True), ON("pop30", "TOTO", 3, 3, at=(0.24, -0.42), w=0.95, magia=True), A(RR, "saltitos", 0), A("TOTO", "saltitos", 1), A("PIPO", "senalar", 2, hacia="TOTO"),
      SFX("pum", 3), CARA("TOTO", "verguenza", 3), A("TOTO", "saltar_alto", 3), CARA(YO, "miedo", 4), CORRE(YO, (-3.0, 1.6), 4), A(YO, "esconderse", 4), A("ABU", "taparse", 5), CORRE(YO, (0.0, -0.7), 6), *RISA(6, YO), A("PIPO", "aplaudir", 7), A(YO, "saltar_alto", 7)]),
    # Toto va a buscar el reloj grande… y vuelve con otra cosa
    (24, ("beach", ["🏃"], f"TOTO ZUMBI PIPO ABU {YO}", [
        L("TOTO", "¡Yo traigo el reloj! ¡Soy rapidísimo!"),
        L("ZUMBI", "¡Zzzí! ¡Corre, Toto, corre!"),
        L("PIPO", "¡Ahí vuelve! ¡Trae algo grande!"),
        L("TOTO", "¡Uf! ¡Aquí está! ¡Pesa muchísimo!"),
        L("ABU", "¡Toto! ¡Eso es una sandía!"),
        L("TOTO", "¡Ah! ¡Por eso no hacía tictac!"),
        L(YO, "¡Ja, ja, ja! ¡Pero está rica!"),
        L("PIPO", "¡Tengo una idea! ¡NOSOTROS somos el reloj!")]),
     [*MAR, *AB("general", 0, 1, 2, 3, 7), *CO_("general", 4, 5, 6), *_cast(("TOTO", (1.6, -0.3)), ("ZUMBI", (-3.8, 0.6)), ("PIPO", (-1.8, -0.4)), ("ABU", (3.8, 0.0)), (YO, (0.0, -0.6))),
      CORRE("TOTO", (9.4, -0.4), 0, delay=1.4), SFX("whoosh", 0), A("ZUMBI", "saltitos", 1), A("PIPO", "senalar", 2, hacia="derecha"), CORRE("TOTO", (1.8, -0.5), 2), ON("sandia33", "TOTO", 2, 7, at=(0.0, -0.40), w=0.95, magia=True), *SORP(4, "ABU"), CARA("TOTO", "verguenza", 5),
      *RISA(6, YO, "PIPO"), A("PIPO", "saltar_alto", 7), SFX("tada", 7), *TODOS("saltitos", 7, "ZUMBI", YO)]),
    # doce saltos, uno por mes
    (26, ("beach", ["🗓"], f"ZUMBI PIPO TOTO LULA:happy ABU {YO}", [
        L("ZUMBI", "¡Zzzí! ¡Un salto por cada mes!"),
        L("ALL", "¡Enero! ¡Febrero! ¡Marzo! ¡Abril!"),
        L("ALL", "¡Mayo! ¡Junio! ¡Julio! ¡Agosto!"),
        L("TOTO", "¡Uf! ¿Cuántos meses hay?"),
        L("ALL", "¡Septiembre! ¡Octubre! ¡Noviembre! ¡DICIEMBRE!"),
        L("TOTO", "¡Yo salté trece! ¡Me sobró uno!"),
        L(YO, "¡Ja, ja! ¡Ese es para mí!")]),
     [*MAR, *AB("general", 0, 1, 2, 4), *CO_("general", 3, 5, 6), *_cast(("ZUMBI", (-5.6, 0.6)), ("PIPO", (-1.6, -0.4)), ("TOTO", (2.4, -0.2)), ("LULA", (-3.7, 0.5)), ("ABU", (4.6, 0.1)), (YO, (0.5, -0.7))),
      A("ZUMBI", "saltar_alto", 0), *TODOS("saltitos", 1, "PIPO", "TOTO", "ZUMBI", YO), SFX("boing", 1), *TODOS("saltitos", 2, "PIPO", "LULA", "TOTO", "ABU"), SFX("boing", 2), A("TOTO", "agacharse", 3), CARA("TOTO", "verguenza", 3),
      *TODOS("saltar_alto", 4, "PIPO", "TOTO", "ZUMBI", "LULA", YO), SFX("boing", 4), *SORP(5, "TOTO"), A("TOTO", "saltar_alto", 5), *RISA(6, YO), A(YO, "saltar_alto", 6)]),
    # cada uno con su fuego
    (29, ("beach", ["🎆"], f"PIPO TOTO ZUMBI {RR} LULA:happy {YO}", [
        L("PIPO", "¡Ahora cada uno elige su fuego!"),
        L("TOTO", "¡Yo quiero una rosquilla GIGANTE!"),
        L("ZUMBI", "¡Zzzí! ¡Dos flores! ¡Una por ala!"),
        L(RR, "¡Mi nombre en el cielo! ¡RORRO!"),
        L("LULA", "¡Uno que cambie de color!"),
        L(YO, "¡Y ahora mi nombre! ¡AÑITO!"),
        L("TOTO", "¡Guau! ¡El cielo sabe letras!")]),
     [*MAR, *CO_("general", 0), *AB("fiesta", 1, 2, 3, 4, 5, 6), *_cast(("PIPO", (-0.9, -0.5)), ("TOTO", (-2.6, -0.2)), ("ZUMBI", (4.2, 0.4)), (RR, (2.4, -0.3)), ("LULA", (-4.6, 0.5)), (YO, (0.7, -0.7))),
      A("PIPO", "brazos_arriba", 0), FUEGO("rosquilla", 1, col="rosa", col2="dorado", x=0, z=12.2, r=6.4, sube=0.7), FUEGO("flor", 2, col="violeta", col2="dorado", x=-4.5, z=12.4, r=4.8), FUEGO("flor", 2, col="celeste", col2="blanco", x=4.5, z=12.4, r=4.8),
      FUEGO("letras", 3, texto="RORRO", x=0, z=12.0, r=10.5, vida=2.6, sube=0.5), FUEGO("arcoiris", 4, x=0, z=12.4, r=6.2, sube=0.5, vida=2.5), FUEGO("letras", 5, texto="AÑITO", x=0, z=12.0, r=10.5, vida=9, sube=0.5),
      A("TOTO", "saltitos", 1), A("ZUMBI", "girar", 2), A(RR, "saltar_alto", 3), A("LULA", "balancearse", 4), A(YO, "saltar_alto", 5), *RISA(5, YO), *SORP(6, "TOTO")]),
]


def _insertar():
    """Mete las escenas nuevas en su lugar y numera todo de nuevo (S31 y STAGE31 quedan parejos)."""
    esc, puesta = [], {}
    for i, e in enumerate(S31):
        for q, st in [(e, STAGE31.get(i))] + [(n[1], n[2]) for n in NUEVAS if n[0] == i]:
            if st is not None:
                puesta[len(esc)] = st
            esc.append(q)
    S31[:] = esc
    STAGE31.clear()
    STAGE31.update(puesta)


_insertar()

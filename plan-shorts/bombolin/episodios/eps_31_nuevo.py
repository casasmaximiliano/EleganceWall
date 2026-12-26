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
from eps_26_nuevo import L

Y, YE = "G:Añito", "G:Añito eco"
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
    ("SONGCLIP", "anonuevo", 0, 8.2),
    # 2 · el problema
    ("room", ["🕛"], "ABU PIPO LULA:shy ZUMBI TOTO", [
        L("ABU", "Es Añito, el Año Nuevo bebé."),
        L("ABU", "A las doce él hace… ¡TIC, TAC, TAN!"),
        L("PIPO", "¿Y si no está a las doce?"),
        L("ABU", "¡Entonces el año no puede empezar!"),
        L("LULA", "¡Ay! ¿Y los fuegos artificiales?"),
        L("ABU", "¡Tampoco! ¡Sin Añito no hay fiesta!"),
        L("PIPO", "¡Hay que encontrarlo antes de las doce!")]),
    # 3 · el secreto de los relojes
    ("room", ["🤫"], f"ABU PIPO ZUMBI TOTO {Y}", [
        L("ABU", "Les cuento un secreto de relojes."),
        L("ABU", "Si alguien dice ¡TIC!, él contesta…"),
        L(Y, "¡TAC!"),
        L("PIPO", "¡Funciona! ¡Está detrás del sillón!"),
        L("ZUMBI", "¡Zzzí! ¡Te veo la campanita!"),
        L(Y, "¡Ay! ¡No lo puedo evitar! ¡Adiós!"),
        L("TOTO", "¡Se va! ¡Se va por la puerta!"),
        L("PIPO", "¡Ayúdanos! ¡Yo digo TIC! ¡Tú dices…!"),
        L("ALL", "¡TAC!")]),
    # 4 · persecución en el jardín
    ("night", ["🏃"], f"{Y} TOTO PIPO ZUMBI LULA:happy", [
        L("ZUMBI", "¡Zzzí! ¡Va por la huerta!"),
        L("TOTO", "¡Lo tengo! ¡Lo tengo! ¡No lo tengo!"),
        L(Y, "¡Más rápido! ¡Más rápido! ¡Qué divertido!"),
        L("LULA", "¡Es chiquitito y corre muchísimo!"),
        L(Y, "¡Boing, boing, boing!"),
        L("PIPO", "¡Tiene patitas de resorte!"),
        L("TOTO", "¡Uf! ¡Y yo tengo patitas de fideo!"),
        L("PIPO", "¡Vamos! ¡Se fue al bosque!")]),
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
    ("SONGCLIP", "anonuevo", 12.1, 24.1),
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
    ("night", ["🙈"], f"PIPO {RR} TOTO LULA:calm ZUMBI", [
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
    ("SONGCLIP", "anonuevo", 35.8, 44.3),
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
        L("TOTO", "¡Te doy las dos! ¡Vamos!")]),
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
    ("beach", ["😱"], f"ZUMBI ABU PIPO TOTO {Y}", [
        L("ZUMBI", "¡Zzzí! ¡Faltan cinco minutos!"),
        L("ABU", "¡Ay, mis cielos! ¡El reloj grande!"),
        L("PIPO", "¡Quedó en tu casa! ¡Está lejísimos!"),
        L("TOTO", "¡Uy, uy, uy! ¿Y ahora qué?"),
        L(Y, "¿Sin reloj… no hay Año Nuevo?"),
        L("PIPO", "¡Esperen! ¿Qué hace un reloj grande?"),
        L("ZUMBI", "¡Zzzí! ¡Hace TIC y hace TAC!"),
        L("PIPO", "¡Eso! ¡NOSOTROS somos el reloj!")]),
    # 25 · el reloj de amigos
    ("beach", ["🕰"], f"TOTO LULA:happy {RS} PIPO {Y}", [
        L("TOTO", "¡Yo soy el TIC!"),
        L("LULA", "¡Yo soy el TAC!"),
        L(RS, "¡Y yo soy la campana! ¡TAAAAN!"),
        L("TOTO", "¡Guau! ¡Qué campanota!"),
        L("PIPO", "¡Tú también! ¡Yo digo TIC! ¡Tú…!"),
        L("ALL", "¡TAC! ¡Tic, tac! ¡Tic, tac!"),
        L(Y, "¡Siento cosquillas! ¡Ya casi es hora!")]),
    # 26 · gracias, año viejo
    ("beach", ["🙏"], f"ABU PIPO TOTO LULA:calm ZUMBI {Y}", [
        L("ABU", "Antes, decimos gracias al año viejo."),
        L("PIPO", "¡Gracias por los amigos nuevos!"),
        L("TOTO", "¡Gracias por el tobogán gigante!"),
        L("LULA", "¡Gracias por tantos abrazos!"),
        L("ZUMBI", "¡Zzzí! ¡Gracias por los ruidos raros!"),
        L(Y, "¡Gracias por venir a buscarme!"),
        L("PIPO", "¿Y tú? ¿Gracias por qué?")]),
    # 27 · la cuenta regresiva
    ("beach", ["🔟"], f"{Y} PIPO TOTO ABU LULA:happy ZUMBI", [
        L("ABU", "¡Es la hora! ¿Estás listo, Añito?"),
        L(Y, "¡Tengo miedo… y tengo amigos!"),
        L("PIPO", "¡Cuenta con nosotros! ¡Bien fuerte!"),
        L("ALL", "¡DIEZ! ¡NUEVE! ¡OCHO!"),
        L("ALL", "¡SIETE! ¡SEIS! ¡CINCO!"),
        L("ALL", "¡CUATRO! ¡TRES! ¡DOS! ¡UNO!"),
        L(Y, "¡TAN! ¡TAAAN! ¡FELIZ AÑO NUEVO!")]),
    ("SONG", "anonuevo"),
    # 29 · qué forma tiene
    ("beach", ["🎆"], f"LULA:happy TOTO ZUMBI {RR} {Y} PIPO", [
        L("LULA", "¡Un corazón! ¡Un corazón GIGANTE!"),
        L("TOTO", "¡Una palmera de luz!"),
        L("ZUMBI", "¡Zzzí! ¡Una flor! ¡Es mía!"),
        L(RR, "¡Una estrella! ¡Mira, mami!"),
        L("PIPO", "¡Está lloviendo oro!"),
        L(Y, "Me saco una orejera… solo una."),
        L(Y, "¡PUM! ¡Ja, ja! ¡Hace cosquillas!"),
        L("TOTO", "¡El PUM ya es nuestro amigo!")]),
    # 30 · deseos
    ("beach", ["🥰"], f"PIPO TOTO ABU LULA:happy ZUMBI {Y}", [
        L("PIPO", "¡Feliz año, amigos! ¡Un abrazo!"),
        L("ABU", "¿Qué desean para el año nuevo?"),
        L("TOTO", "¡Cien galletas! ¡No, mil!"),
        L("LULA", "¡Un arcoíris cada día!"),
        L("ZUMBI", "¡Zzzí! ¡Volar hasta la luna!"),
        L("PIPO", "¡Descubrir algo nuevo contigo!"),
        L(Y, "¡Yo quiero crecer un poquito!"),
        L("ABU", "¡Vas a crecer todos los días!")]),
    # 31 · Lolo llega
    ("beach", ["🐌"], f"{O} TOTO PIPO {Y}", [
        L(O, "¡LLEGUÉ! ¡Llegué primero! ¿Ya empieza?"),
        L("TOTO", "¡Ja, ja! ¡Lolo! ¡Ya empezó el año!"),
        L(O, "¿Ya? ¡Qué año tan rápido!"),
        L(Y, "¡TIC!"),
        L(O, "¡TAC! ¡Uy! ¡Se me pegó!"),
        L("PIPO", "¡Ja, ja! ¡Y tú, dilo fuerte! ¡TIC!"),
        L("ALL", "¡TAC!")]),
    # 32 · buenas noches, Añito
    ("beach", ["🌙"], f"PIPO TOTO {Y} LULA:calm ZUMBI ABU", [
        L("PIPO", "¡Dilo con nosotros! ¡Un, dos, tres…"),
        L("ALL", "¡A descubrir otra vez!"),
        L("TOTO", "¡Shhh! Añito se durmió."),
        L(Y, "Tic… zzz… tac… zzz…"),
        L("PIPO", "Feliz año, amiguito. ¡Hasta mañana!")]),
    ("SONGCLIP", "anonuevo", 71.9, 84.9),
]

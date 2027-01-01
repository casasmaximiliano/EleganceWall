"""Día 35 (martes 5/1, 17:00): «El camello de los Reyes NO quiere caminar» — historia 100 % original.
Subnicho: Reyes Magos, empatía (preguntar «¿qué te pasa?» antes de enojarse). Camilo, con su corona, se sienta y no camina: y esta noche
hay que repartir los regalos. Lo empujan, lo jalan, lo suben a un carrito… todo termina en risa y nada funciona.
La pista la ve el niño: cada vez que apoya una patita dice «¡Ay!» y la levanta. Nadie se lo pregunta hasta el final:
tenía una espinita de cactus. Una curita y ¡a galopar! Llegan justo, antes de que salga el sol.
Canción: canciones/camilo (marcha de circo, 120 bpm). Escenarios: desierto, valle_dinos, plaza y de noche la plaza y el jardín.
"""
from eps_26_nuevo import A, CAM, CARA, G, GIRO, L, MU, ON, POSE, SFX, WALK, _cast, _vuela  # noqa: F401

ME, GA, BA, CA, RS = "G:Melchor", "G:Gaspar", "G:Baltasar", "G:Camilo", "G:Rosaura"
C = "camilo"

S35 = [
    # 0 · GANCHO: todos empujan y ¡PUUUM!
    ("desierto", ["🐫"], f"{CA} {ME} {GA} {BA}", [
        L("ALL", "¡Uno… dos… y… EMPUJEN!"),
        L(GA, "¡Uuuuf! ¡No se mueve!"),
        L(CA, "¡No! ¡Los reyes no caminan!"),
        L(ME, "¡Más fuerte! ¡Uuuuy!"),
        L("ALL", "¡AAAAH!"),
        L(BA, "¡Arena! ¡Ptú! ¡Arena en la barba!")]),
    # 1 · el problema: ¡es esta noche!
    ("desierto", ["🎁"], f"{ME} {CA} PIPO TOTO", [
        L(ME, "¡Los regalos son para ESTA noche!"),
        L("PIPO", "¡Los niños están esperando!"),
        L("TOTO", "¡Yo lo arreglo! ¡Camilo, mira!"),
        L("TOTO", "¡Se camina así! ¡Un, dos! ¡Un…"),
        L("TOTO", "¡Uy! ¡Así no era!"),
        L(CA, "¡No, no y no!")]),
    # 2 · segundo empujón, con Zumbi
    ("desierto", ["💪"], f"TOTO PIPO ZUMBI {CA}", [
        L("PIPO", "¡Todos atrás! ¡Ayúdanos a empujar!"),
        L("ZUMBI", "¡Zzzuno! ¡Zzzdos! ¡Zzztres!"),
        L(CA, "¡Ay!"),
        L("TOTO", "¡Se movió! ¡Se movió un poquito!"),
        L("PIPO", "No, Toto. ¡Nos movimos NOSOTROS!"),
        L("ALL", "¡Uy, uy, uy! ¡PLAF!")]),
    ("SONGCLIP", C, 2.0, 21.2, "ESCENAS_CAMILO"),
    # 4 · el pasto: Toto se lo come
    ("desierto", ["🌿"], f"TOTO PIPO ABU {CA}", [
        L("ABU", "¡Con hambre nadie camina! ¡Pasto fresco!"),
        L(CA, "¡Mmm! ¡Ñam!"),
        L("PIPO", "¡Yo lo llevo más lejos! ¡Ven!"),
        L(CA, "¡Mmm… ay!"),
        L("PIPO", "¡Dio un pasito! ¡Dio un pasito!"),
        L("PIPO", "¿Y se volvió a sentar?"),
        L("TOTO", "¿Y esto verde se come? ¡Ñam!"),
        L("TOTO", "¡Puaj! ¡Sabe a zapato!")]),
    # el rey pide cosas
    ("desierto", ["👑"], f"{CA} TOTO ZUMBI LULA:happy PIPO", [
        L(CA, "¡Un rey necesita… AGUA!"),
        L("TOTO", "¡Aquí está! ¡Uy! ¡Uy! ¡Uyyy!"),
        L("TOTO", "¡Glup! Me la tiré encima."),
        L(CA, "¡Un rey necesita… SOMBRA!"),
        L("LULA", "¡Yo! ¡Yo soy la sombra!"),
        L(CA, "¡Un rey necesita… MÚSICA!"),
        L("ZUMBI", "¡Zzztararí! ¡Zzztarará!"),
        L("PIPO", "¿Y ahora sí caminas, Camilo?"),
        L(CA, "¡No!"),
        L("ALL", "¡AAAAY!")]),
    # 5 · la soga
    ("desierto", ["🪢"], f"{BA} {GA} TOTO ZUMBI {CA}", [
        L(BA, "¡Con una soga! ¡Yo soy fuerte!"),
        L(GA, "¡Yo jalo más fuerte que tú!"),
        L("TOTO", "¡Y yo soy el más redondo!"),
        L("ALL", "¡Jalen! ¡Jalen! ¡JALEN!"),
        L("ZUMBI", "¡Zzzuy! ¡La soga hace ñiiii!"),
        L(CA, "¿Mmm? ¿Me rasco?"),
        L("ALL", "¡AAAAAH! ¡BOING!")]),
    # 6 · Toto voló hasta la palmera
    ("desierto", ["🌴"], f"PIPO ZUMBI TOTO {GA}", [
        L("PIPO", "¿Dónde está Toto?"),
        L("ZUMBI", "¡Zzzallá arriba! ¡En la palmera!"),
        L("TOTO", "¡Hola! ¡Desde aquí se ve todo!"),
        L("TOTO", "¡Uy! ¡Se mueve! ¡Se mueve!"),
        L(GA, "¡Salta! ¡Yo te atrapo!"),
        L("TOTO", "¡Ahí voooy!"),
        L(GA, "¡Uf! ¡Lo atrapé… con la panza!")]),
    ("SONGCLIP", C, 34.2, 42.6, "ESCENAS_CAMILO"),
    # el león que se asusta solo
    ("desierto", ["🦁"], f"TOTO PIPO {CA} {ME}", [
        L("TOTO", "¡Si ve un LEÓN, va a correr!"),
        L("PIPO", "Toto, aquí no hay leones."),
        L("TOTO", "¡Ahora sí! ¡GRRR! ¡Soy un león!"),
        L(CA, "¡Qué lindo peinado, Toto!"),
        L("TOTO", "¿No te doy miedo? ¡GRRRRR!"),
        L("TOTO", "¡Uy! ¿Quién gruñó detrás mío?"),
        L("PIPO", "¡Fue tu panza, Toto!"),
        L("TOTO", "¡AAAH! ¡Mi panza es un león!")]),
    # 8 · el carrito: ¡ruedas!
    ("desierto", ["🛞"], f"PIPO ZUMBI TOTO {ME} {CA}", [
        L("PIPO", "¡Tengo una idea con RUEDAS!"),
        L("ZUMBI", "¡Zzzun carrito! ¡Zzzqué rápido!"),
        L(ME, "¡Sube, rey Camilo! ¡Es tu carroza!"),
        L(CA, "¿Carroza? ¡SÍ!"),
        L("TOTO", "¡Yo manejo! ¿Dónde se frena?"),
        L("PIPO", "¿Frenar? ¡Uy! ¡No tiene frenos!"),
        L("ALL", "¡AAAAAAH!")]),
    ("SONGCLIP", C, 58.3, 64.6, "ESCENAS_CAMILO"),
    # 10 · el carrito llega al valle: Rosaura
    ("valle_dinos", ["🦖"], f"{RS} TOTO {CA} PIPO", [
        L("TOTO", "¡Cuidado! ¡Cuidado! ¡CUIDADOOO!"),
        L(RS, "¿Eh? ¡ROOOAAAR!"),
        L("TOTO", "¡FRENAAA!"),
        L(RS, "¡Te tengo! ¡Ji, ji! ¡Hola!"),
        L("PIPO", "¡Bravo, Rosaura! ¡Lo frenaste!"),
        L(CA, "¡Otra vez! ¡Otra vez!"),
        L("PIPO", "¡Mira! ¡El carrito perdió una rueda!")]),
    # 11 · Rosaura también empuja
    ("valle_dinos", ["💨"], f"{RS} PIPO TOTO {CA} ABU", [
        L(RS, "¡Yo soy GIGANTE! ¡Yo lo empujo!"),
        L("TOTO", "¡Ahora sí! ¡Agárrense!"),
        L(RS, "¡Uuuuf! ¡Qué pesado!"),
        L(CA, "¡Ay! ¡Ay!"),
        L("PIPO", "¿Escuchaste? Camilo dijo «ay»."),
        L("TOTO", "Dijo «hay». ¡Hay que empujar más!"),
        L("ABU", "Mmm… yo escuché otra cosa.")]),
    # 12 · ¡la bolsa!: Toto hace de camello
    ("valle_dinos", ["🎒"], f"TOTO {BA} PIPO ZUMBI", [
        L("TOTO", "¡Yo soy el camello ahora!"),
        L(BA, "¿Tú? ¿Con estas patitas?"),
        L("TOTO", "¡Brrrum! ¡Carguen la bolsa!"),
        L("ALL", "¡Uno… dos… y… YA!"),
        L("TOTO", "¡Uuuuy! ¡Me aplasta! ¡Me aplasta!"),
        L("PIPO", "¿Toto? ¿Dónde estás?"),
        L("TOTO", "¡Aquí abajo! ¡Soy una tortilla!")]),
    # Camilo en brazos
    ("valle_dinos", ["🏋"], f"{ME} {GA} {CA} ABU TOTO", [
        L(ME, "¡Hoy los Reyes llevan al camello!"),
        L(GA, "¡Tú adelante y yo atrás!"),
        L("ALL", "¡Arriba! ¡ARRIBAAA!"),
        L(CA, "¡Qué cómodo! ¡Más rápido!"),
        L(GA, "¡No veo nada! ¿Hay una piedra?"),
        L("ABU", "¡Cuidado con la…"),
        L("ALL", "¡PUUUM!"),
        L("ABU", "…piedra.")]),
    # 13 · la pista que el niño ve: la patita
    ("plaza", ["👀"], f"{CA} PIPO TOTO ZUMBI", [
        L("PIPO", "¡Llegamos a la plaza! ¿Y ahora?"),
        L("TOTO", "¡Una carrera! ¡A que no me ganas!"),
        L(CA, "¿Carrera? ¡Yo corro rapidísimo!"),
        L("ZUMBI", "¡Zzzen sus marcas! ¡Zzzlistos! ¡YA!"),
        L(CA, "¡Brrrum! ¡AY!"),
        L("TOTO", "¡Gané! ¡Gané! ¿Camilo?"),
        L("PIPO", "¡Se sentó OTRA vez!")]),
    # 14 · ¡mira la patita!
    ("plaza", ["🦶"], f"{CA} TOTO ZUMBI PIPO", [
        L("TOTO", "¿Por qué levanta una patita?"),
        L("ZUMBI", "¡Zzzes un baile! ¡Yo sé!"),
        L("TOTO", "¡El baile de la patita arriba!"),
        L("ALL", "¡Arriba! ¡Arriba! ¡Hop, hop!"),
        L(CA, "¡No! ¡No es un baile!"),
        L("TOTO", "¿Entonces es una estatua?"),
        L("ALL", "¡Quietos! ¡ESTATUA!"),
        L("TOTO", "¡Ay, me pica la nariz! ¡ACHÍS!")]),
    ("SONGCLIP", C, 22.2, 30.6, "ESCENAS_CAMILO"),
    # 16 · el tobogán
    ("plaza", ["🛝"], f"{GA} TOTO PIPO {CA}", [
        L(GA, "¡Ya sé! ¡Lo bajamos resbalando!"),
        L("PIPO", "¿Un camello en el TOBOGÁN?"),
        L("TOTO", "¡Yo le muestro! ¡Fiuuuu!"),
        L("TOTO", "¡Ahora tú, Camilo! ¡Es fácil!"),
        L(CA, "¿Con cuatro patas? ¡Ni hablar!"),
        L(GA, "¡Yo sí! ¡Mírenme! ¡Fiuuu… AY!"),
        L("PIPO", "¡Se le trabó la corona!")]),
    # los globos
    ("plaza", ["🎈"], f"PIPO {CA} ZUMBI TOTO", [
        L("PIPO", "¡Con globos! ¡Que vaya VOLANDO!"),
        L("TOTO", "¡Uno! ¡Dos! ¡Tres! ¡Otro más!"),
        L(CA, "¡Oh! ¡Mis patitas! ¡Estoy flotando!"),
        L("ALL", "¡VUELA! ¡VUELA!"),
        L("PIPO", "¡Camilo! ¡No tan alto!"),
        L("ZUMBI", "¡Zzzyo te alcanzo! ¡Uy! ¡Mi aguijón!"),
        L("ALL", "¡PUM! ¡PUM! ¡PUM!"),
        L(CA, "¡Aaaah! ¡Qué blandito! ¿Toto?"),
        L("TOTO", "Sí… soy yo.")]),
    # 17 · se va el sol: se enojan
    ("plaza", ["😠"], f"{ME} {GA} {BA} {CA} PIPO", [
        L(ME, "¡Se está yendo el sol!"),
        L(GA, "¡Por tu culpa no llegamos!"),
        L(BA, "¡Eres un camello CAPRICHOSO!"),
        L(CA, "¡No soy caprichoso!"),
        L(BA, "¡Sí!"),
        L(CA, "¡No!"),
        L("ALL", "¡SÍ! ¡NO! ¡SÍ! ¡NO!"),
        L(CA, "Nadie… me… pregunta… nada.")]),
    # una siesta
    ("plaza", ["😴"], f"ABU TOTO PIPO ZUMBI {CA}", [
        L("ABU", "¡Basta! Quizás solo tiene sueño."),
        L("PIPO", "¡Cantémosle bajito! ¡Shhh!"),
        L("ALL", "¡Rorro, rorro, camellito!"),
        L("ZUMBI", "¡Zzz… zzz… zzz…!"),
        L("TOTO", "¡Uaaah! Yo no tengo… sueñooo…"),
        L(CA, "¿Hola? ¿Se durmieron TODOS?"),
        L(CA, "Yo no tengo sueño. Tengo…"),
        L("TOTO", "¡Ggggrrr! ¡Fiuuu!"),
        L(CA, "¡Ay! Nadie me escucha.")]),
    # 18 · noche: Camilo solito
    ("noche_plaza", ["🌙"], f"{CA} LULA:calm", [
        L("LULA", "¡Ay! ¿Quién llora tan bajito?"),
        L(CA, "Snif… snif… snif…"),
        L("LULA", "Si tú lloras, ¡yo lluevo!"),
        L(CA, "¡Glup! ¡Me mojas la corona!"),
        L("LULA", "¡Perdón! ¡Es que soy nube!"),
        L(CA, "¡Ja, ja… ay!")]),
    # 19 · los zapatitos ya están listos
    ("noche_plaza", ["👟"], f"PIPO TOTO ZUMBI {ME}", [
        L("PIPO", "¡Miren! ¡Los zapatos en la puerta!"),
        L("ZUMBI", "¡Zzzuno! ¡Zzzdos! ¡Zzztres! ¡Están VACÍOS!"),
        L("TOTO", "Este huele… ¡a queso! ¡Uf!"),
        L(ME, "¡Los niños ya se durmieron!"),
        L("PIPO", "¡Hay que llegar antes del sol!"),
        L("TOTO", "¡Yo empujo! ¡Yo jalo! ¡Yo soplo!"),
        L("PIPO", "¡Espera, Toto! ¡Falta algo!")]),
    # 20 · «¿qué te pasa?»
    ("noche_plaza", ["💛"], f"PIPO {CA} TOTO ABU", [
        L("ABU", "¿Alguien le preguntó qué le pasa?"),
        L("TOTO", "Ehhh… yo no."),
        L("PIPO", "Yo… tampoco."),
        L("ABU", "¿Y tú? ¿Ya lo descubriste?"),
        L("PIPO", "¡Vamos a preguntarle! ¡Despacito!"),
        L("PIPO", "Camilo… ¿qué te pasa?"),
        L(CA, "Me duele… la patita.")]),
    ("SONGCLIP", C, 70.1, 76.4, "ESCENAS_CAMILO"),
    # 22 · la espinita
    ("noche_plaza", ["🌵"], f"{CA} ABU PIPO TOTO", [
        L("PIPO", "¡A ver! ¡Muéstrame la patita!"),
        L("TOTO", "¡Uy, uy, uy! ¡Una ESPINA!"),
        L("ABU", "¡Es una espinita de cactus!"),
        L(CA, "¡Por eso no podía caminar!"),
        L("PIPO", "¿Y por qué no lo dijiste?"),
        L(CA, "Pensé que un rey no llora."),
        L("ABU", "¡Todos lloramos! ¡Y pedimos ayuda!")]),
    # 23 · a sacarla: tres intentos
    ("noche_plaza", ["🤏"], f"{CA} TOTO ZUMBI PIPO ABU", [
        L("TOTO", "¡Yo la saco! ¡Con los dientes!"),
        L(CA, "¡NOOO!"),
        L("ZUMBI", "¡Zzzyo! ¡Con mucho cuidado!"),
        L("ZUMBI", "¡Zzz… zzz… zzzresbala!"),
        L("ABU", "Primero, todos respiramos. Aaaah…"),
        L("ALL", "¡Uno… dos… y… TRES!"),
        L("PIPO", "¡PLOP! ¡Salió! ¡Salió!")]),
    # 24 · la curita
    ("noche_plaza", ["🩹"], f"{CA} PIPO TOTO ZUMBI ABU", [
        L("PIPO", "¡Y ahora, una curita GIGANTE!"),
        L(CA, "¡Ja, ja! ¡Me hace cosquillas!"),
        L("TOTO", "¡Un besito y ya está! ¡Muac!"),
        L("PIPO", "¿Probamos? ¡Un pasito!"),
        L("ALL", "¡Un, dos! ¡Un, dos! ¡UN, DOS!"),
        L(CA, "¡CAMINO! ¡CAMINO! ¡CAMINO!")]),
    # 25 · perdón
    ("noche_plaza", ["🫂"], f"{ME} {GA} {BA} {CA} PIPO", [
        L(BA, "Perdón, Camilo. No te pregunté."),
        L(GA, "Yo te grité. Fue feo."),
        L(CA, "Yo tampoco dije nada."),
        L(ME, "¡La próxima vez, preguntamos!"),
        L(CA, "¡Y yo cuento la verdad!"),
        L("ALL", "¡ABRAZO!"),
        L(CA, "¿Y los regalos? ¡SUBAN TODOS!")]),
    ("SONGCLIP", C, 76.3, 86.4, "ESCENAS_CAMILO"),
    # 27 · a repartir: la plaza
    ("noche_plaza", ["🎁"], f"{CA} {GA} PIPO ZUMBI", [
        L(CA, "¡BRRRUM! ¡Primera casa!"),
        L(GA, "¡Este es para Sofi!"),
        L("ZUMBI", "¡Zzz… zzzuno en cada zapato!"),
        L("PIPO", "¡Plop! ¡Plop! ¡Plop!"),
        L(CA, "¡Más rápido! ¡Segunda casa!")]),
    # cada regalo en su zapato
    ("noche_plaza", ["👟"], f"TOTO PIPO {ME} ZUMBI", [
        L("TOTO", "¡Uy! ¡Se mezclaron los regalos!"),
        L("PIPO", "¡Ayúdanos! ¡Cada color con su zapato!"),
        L("PIPO", "¡Regalo VERDE! ¿Dónde va?"),
        L("ZUMBI", "¡Zzzcon el zapato verde! ¡Zzzí!"),
        L("PIPO", "¡Regalo ROJO! ¿Dónde va?"),
        L("TOTO", "¡Aquí! ¡En mi boca!"),
        L(ME, "¡Toto! ¡En el zapato rojo!"),
        L("ALL", "¡BRAVO!")]),
    # 28 · el valle: el zapato de Rosaura
    ("valle_noche", ["🦖"], f"{RS} {CA} TOTO {ME}", [
        L("TOTO", "¡Shhh! ¡Rosaura duerme!"),
        L(ME, "¡Aquí está su zapato!"),
        L("TOTO", "¡Yo lo dejo bien adentro!"),
        L("TOTO", "¡Uaaah! ¡Me caí en el zapato!"),
        L(RS, "¡Grrr… zzz… grrr!"),
        L(ME, "¡Sal de ahí, calcetín naranja!")]),
    # 29 · el jardín: falta una casa
    ("night", ["🏠"], f"{CA} PIPO TOTO {BA}", [
        L(BA, "¡Falta una! ¡La casa de Bombolín!"),
        L("PIPO", "¿MI casa? ¡Ay! ¡No puse zapato!"),
        L("TOTO", "¡Usa tu gorrito!"),
        L("PIPO", "¡Es de cascarón! ¡Entra justo!"),
        L(CA, "¡El último! ¡Lo logramos!"),
        L("ALL", "¡LLEGAMOS!")]),
    # 30 · sale el sol
    ("meadow", ["🌅"], f"PIPO TOTO ZUMBI {CA} {ME}", [
        L("ZUMBI", "¡Zzzel sol! ¡Zzzjusto a tiempo!"),
        L("TOTO", "¡Regalos! ¡Regalos! ¡Regalos!"),
        L("PIPO", "¡Una pelota! ¡Gracias, Reyes!"),
        L("TOTO", "¡Y a mí un… ¿calcetín?!"),
        L(ME, "¡Por si te caes en otro zapato!"),
        L("ALL", "¡Ja, ja, ja!")]),
    ("SONGCLIP", C, 76.3, 86.4, "ESCENAS_CAMILO_FIN"),
    # 32 · adiós
    ("meadow", ["👋"], f"{CA} {ME} PIPO TOTO ABU", [
        L(ME, "¡Hasta el año que viene!"),
        L(CA, "¡Gracias por preguntarme!"),
        L("PIPO", "¡Dilo con nosotros! ¡Un, dos, tres…"),
        L("ALL", "¡A descubrir otra vez!"),
        L("TOTO", "¿Y eso? ¡Un HUEVO que se mueve!"),
        L("ALL", "¿QUÉÉÉ?"),
        L("PIPO", "¡Suscríbanse para otra aventura!")]),
]

STAGE35 = {}

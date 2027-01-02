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

from eps_34_nuevo import AB, AIRE, CARAS, CER, CORRE, GR, LLEVA, TODOS, VUELA, _T, _D, _N, _P, _V  # noqa: E402,F401
from juegos import JUEGO  # noqa: E402,F401

_NP, _VN, _J, _M = _T("noche_plaza"), _T("valle_noche"), _T("night"), _T("meadow")
_A = [*_P, dict(mode="luz", nivel="atardecer", frm=0, at="escena")]  # la plaza con el sol bajando
COR = lambda n: POSE(CA, "Camilo corona", 0, n)  # noqa: E731
ECHA = lambda a, b=None: POSE(CA, "Camilo corona echado", a, a if b is None else b)  # noqa: E731  (echado: no camina)
PATITA = lambda a, b=None: POSE(CA, "Camilo corona patita", a, a if b is None else b)  # noqa: E731  (levanta la que duele)
SIENTA = lambda f, **k: [A(CA, "sentarse", f, **k), SFX("plop", f)]  # noqa: E731
PATA = lambda *f: [x for i in f for x in (A(CA, "saltitos", i), PATITA(i))] + [SFX("camello2", i) for i in f]  # noqa: E731  (da un saltito con la patita que duele)
BOLSA = lambda who, a, b, **k: ON("bolsa39", who, a, b, **{"at": (0.17, 0.25), "w": 0.46, "mano": False, "fijo": True, **k})  # noqa: E731
CARRO = lambda a, b: ON("carrito31", CA, a, b, at=(0.0, 0.98), w=0.95, mano=False, detras=False, fijo=True, anchor="bottom")  # noqa: E731
TOP = lambda sp, who, a, b, w=0.4, y=0.04, **k: ON(sp, who, a, b, at=(0.0, y), w=w, mano=False, detras=False, fijo=True, **k)  # noqa: E731
OBJ = lambda sp, at, alto, a, b=None, **k: G(sp, at, alto, a, b, **{"solido": False, "mostrar": True, **k})  # noqa: E731
LUZ = lambda f: SFX("brillito", f)  # noqa: E731

STAGE35 = {
    # ¡empujen!
    0: [*_D, *GR(0, 1.25, 0, 3), CAM("general", 0, sigue=CA, corte=True, zoom=1.5, desde=0.42, fin=0.72), *CER(GA, 1, z=1.5), *CER(CA, 2, z=1.5), *GR(-0.6, 1.15, 4), *CER(BA, 5, z=1.6), COR(5), ECHA(0, 5), *_cast((CA, (1.8, 0.3)), (ME, (-0.2, 0.0)), (GA, (-2.0, -0.2)), (BA, (-3.8, 0.0))), *TODOS("empujar", 0, ME, GA, BA), SFX("trompeta", 0),
        *TODOS("empujar", 1, ME, GA), A(GA, "temblar", 1), SFX("jadeo", 1), A(CA, "decir_no", 2), SFX("camello", 2), *TODOS("empujar", 3, ME, GA, BA), *TODOS("caer", 4, ME, GA, BA), SFX("pum", 4), *[dict(mode="chapuzon", at=(x, -0.5), frm=4, dt=0.45 + 0.1 * i, de="arena", fuerza=1.3) for i, x in enumerate((-0.2, -2.0, -3.8))], CARA(CA, "risa", 4, 5), CARA(BA, "sorpresa", 5), A(BA, "temblar", 5), *[dict(mode="chapuzon", at=(-3.8, -0.5), frm=5, dt=d, de="arena", fuerza=0.7) for d in (0.1, 1.2)], A(GA, "saltar_alto", 5), A(ME, "caer", 5, delay=0.8), A(BA, "soplar", 5), A(BA, "decir_no", 5, delay=0.9), SFX("paso_arena", 5)],
    # ¡es esta noche!
    1: [*_D, *GR(-3.0, 1.35, 0), *GR(-0.2, 1.2, 1), *GR(0.6, 1.4, 2), *CER("TOTO", 3, z=1.45), *GR(0.3, 1.2, 4), *CER(CA, 5, z=1.5), COR(5), ECHA(0, 5), *_cast((ME, (-3.6, 0.0)), (CA, (2.8, 0.5)), ("PIPO", (-1.6, -0.3)), ("TOTO", (6.6, -0.9))), OBJ("bolsa39", (-5.0, -0.6), 1.5, 0, 5, brinca=[(0, 3)]),
        # el regalo se escapa de la bolsa, Bombolín lo atrapa y se lo muestra a todos; Toto llega corriendo
        CARA(ME, "miedo", 0), CARA(ME, "triste", 1, 2), A(ME, "saltitos", 0), _vuela("gift_blue", 0, [dict(obj=(-5.0, -0.6, 1.4)), dict(obj=(-3.9, -0.6, 3.4)), dict(obj=(-2.4, -0.4, 2.6)), dict(who="PIPO", dy=0.45)], 1, 0.10, gira=240), SFX("resorte", 0), SFX("plop", 0, at="fin"),
        A("PIPO", "brazos_arriba", 0), CARA("PIPO", "sorpresa", 0), ON("gift_blue", "PIPO", 1, 1, at=(0.0, 0.66), w=0.46, mano=False, detras=False, fijo=True, adelante=True), A("PIPO", "saltar_alto", 1), CARA("PIPO", "miedo", 1), CORRE("TOTO", (0.2, -0.4), 1), SFX("whoosh", 1), CARA(CA, "sorpresa", 1),
        A("TOTO", "saltitos", 2), A("TOTO", "paso", 3, bpm=150), SFX("tambor", 3), A("TOTO", "caer", 4), SFX("plaf", 4), CARA("TOTO", "verguenza", 4), A(CA, "decir_no", 5), SFX("camello3", 5)],
    # segundo empujón
    2: [*_D, *GR(0, 1.25, 0, 3), *CER("ZUMBI", 1, z=1.4), *CER(CA, 2, z=1.7), *CER("PIPO", 4, z=1.6), *GR(0, 1.25, 5), COR(5), ECHA(0, 1), ECHA(3, 5), *_cast(("TOTO", (-2.0, -0.3)), ("PIPO", (-0.2, -0.2)), ("ZUMBI", (-3.8, 0.4)), (CA, (1.9, 0.4))), *TODOS("empujar", 0, "TOTO", "PIPO"), A("ZUMBI", "saltitos", 1), *TODOS("empujar", 1, "TOTO", "PIPO"), *PATA(2), CARA(CA, "triste", 2), A(CA, "mirar_abajo", 2),
        A("TOTO", "saltar_alto", 3), CARA("TOTO", "risa", 3), A("PIPO", "decir_no", 4), *TODOS("caer", 5, "TOTO", "PIPO"), SFX("plaf", 5)],
    # el pasto
    4: [*_D, *CER("ABU", 0, z=1.5), *CER(CA, 1, 3, z=1.5), *GR(0.4, 1.3, 2, 4, 5), *GR(-2.8, 1.25, 6), *CER("TOTO", 7, z=1.6), COR(7), ECHA(0, 2), ECHA(5, 7), *_cast(("TOTO", (-3.6, -0.4)), ("PIPO", (-0.4, -0.4)), ("ABU", (-5.9, 0.5)), (CA, (2.6, 0.5))), OBJ("pasto39", (1.2, -0.8), 0.6, 0, 1), OBJ("pasto39", (-0.9, -1.2), 0.6, 2, 5), A("ABU", "senalar", 0, hacia="derecha"), A(CA, "mirar_abajo", 1), SFX("nam", 1),
        WALK("PIPO", (-1.7, -0.4), 2, libre=True), A("PIPO", "alcanzar", 2), WALK(CA, (1.9, 0.4), 3), *PATA(3), CARA(CA, "triste", 3), A("PIPO", "saltar_alto", 4), SFX("tada", 4), SFX("plop2", 5), CARA("PIPO", "sorpresa", 5), OBJ("pasto39_poco", (-3.0, -1.4), 0.4, 6, 7), A("TOTO", "mirar_abajo", 6), SFX("nam2", 6), A("TOTO", "decir_no", 7), CARA("TOTO", "enojo", 7), SFX("error", 7)],
    # el rey pide cosas
    5: [*_D, *CER(CA, 0, 3, 5, 8, z=1.5), *GR(-2.4, 1.2, 1), *CER("TOTO", 2, z=1.45), *GR(0.6, 1.2, 4), *CER("ZUMBI", 6, z=1.4), *CER("PIPO", 7, z=1.6), *GR(0, 1.15, 9), COR(9), ECHA(0, 9), *_cast((CA, (1.6, 0.4)), ("TOTO", (-3.6, -0.3)), ("ZUMBI", (3.8, 0.4)), ("LULA", (5.4, 1.4)), ("PIPO", (-1.0, -0.4))), A(CA, "mirar_arriba", 0), TOP("balde39", "TOTO", 1, 1, 0.5), WALK("TOTO", (-2.4, -0.3), 1), A("TOTO", "balancearse", 1),
        TOP("balde39_vacio", "TOTO", 2, 3, 0.6, 0.10), dict(mode="chapuzon", who="TOTO", at=(-2.4, -0.3), frm=2, dt=0.0, de="agua", fuerza=2.0), SFX("splash", 2), dict(mode="cuerpo", who="TOTO", como="mojado", frm=2, dt=0.1, hasta=6), A(CA, "mirar_arriba", 3), SFX("trompeta", 3), VUELA("LULA", (1.6, 0.9), 4, 2.4), A(CA, "mirar_arriba", 5),
        A("ZUMBI", "girar", 6), SFX("trompeta", 6), dict(sp="music_notes", em="•", mode="rise", who="ZUMBI", frm=6), *TODOS("saltitos", 6, "PIPO", "TOTO"), A("PIPO", "pensar", 7), A(CA, "decir_no", 8), *TODOS("caer", 9, "PIPO", "TOTO"), SFX("pum", 9)],
    # la soga
    6: [*_D, *CER(BA, 0, z=1.5), *CER(GA, 1, z=1.5), *CER("TOTO", 2, z=1.5), *GR(0, 1.1, 3), *CER("ZUMBI", 4, z=1.4), *CER(CA, 5, z=1.5), *GR(-1, 1.1, 6), COR(6), ECHA(0, 6), *_cast((BA, (0.0, 0.0)), (GA, (-1.7, -0.1)), ("TOTO", (-3.4, -0.3)), ("ZUMBI", (1.6, 1.6)), (CA, (3.2, 0.3))), ON("soga39_larga", BA, 0, 5, at=(0.34, 0.66), une=(CA, (-0.12, 0.60)), mano=False, detras=False, fijo=True),
        A(BA, "jalar", 0), A(GA, "jalar", 1), A("TOTO", "saltitos", 2), CARA("TOTO", "risa", 2), *TODOS("jalar", 3, BA, GA, "TOTO"), SFX("soga", 3), *TODOS("jalar", 4, BA, GA, "TOTO"), A("ZUMBI", "temblar", 4), SFX("soga", 4), A(CA, "balancearse", 5), SFX("duda", 5), *TODOS("caer", 6, BA, GA), VUELA("TOTO", (-7.6, 3.0), 6, 3.6), CARA("TOTO", "miedo", 6), SFX("resorte", 6), SFX("whoosh3", 6, at="mitad")],
    # Toto en la palmera
    7: [*_D, *CER("PIPO", 0, z=1.5), *AB("general", 1, 3, 5), *CER("TOTO", 2, z=1.5), *CER(GA, 4, z=1.5), *GR(-3.6, 1.25, 6), *_cast(("PIPO", (-1.0, -0.3)), ("ZUMBI", (0.8, 0.5)), ("TOTO", (-6.4, 4.0)), (GA, (-3.6, 1.2))), *[VUELA("TOTO", (-6.4, 4.0 + 0.01 * (i % 2)), i, 3.9) for i in range(5)], A("PIPO", "girar", 0), A("ZUMBI", "senalar", 1, hacia="izquierda"), A("TOTO", "saludar", 2), CARA("TOTO", "risa", 2),
        A("TOTO", "balancearse", 3), CARA("TOTO", "miedo", 3), SFX("hojas", 3), A(GA, "brazos_arriba", 4), VUELA("TOTO", (-3.7, 1.0), 5, 2.2), SFX("silbido", 5), CARA("TOTO", "sorpresa", 5), VUELA("TOTO", (-3.6, 0.5), 6, 1.2), A(GA, "sentarse", 6), SFX("barriga", 6), CARA(GA, "sorpresa", 6)],
    # el león
    9: [*_D, *CER("TOTO", 0, 2, 4, z=1.5), *CER("PIPO", 1, 6, z=1.6), *CER(CA, 3, z=1.5), *GR(0.4, 1.35, 5), *GR(0.8, 1.15, 7), COR(7), ECHA(0, 7), *_cast(("TOTO", (-0.6, -0.5)), ("PIPO", (-2.8, -0.2)), (CA, (2.4, 0.5)), (ME, (-5.0, 0.2))), A("TOTO", "saltitos", 0), SFX("idea", 0), A("PIPO", "decir_no", 1), ON("melena39", "TOTO", 2, 7, at=(-0.07, 0.44), w=1.62, mano=False, detras=False, fijo=True, adelante=True),
        A("TOTO", "saltar_alto", 2), CARA("TOTO", "enojo", 2), GIRO("TOTO", 2, 4, ang=0), GIRO("TOTO", 6, 6, ang=0), SFX("rugido", 2), A(CA, "decir_si", 3), CARA(CA, "risa", 3), A("TOTO", "temblar", 4), CARA("TOTO", "enojo", 4), SFX("grunido", 4), GIRO("TOTO", 5, 5, ang=180), CARA("TOTO", "miedo", 5), SFX("barriga", 5), A("PIPO", "senalar", 6, hacia="TOTO"), A("PIPO", "carcajada", 6, delay=1.0), CORRE("TOTO", (3.9, -1.7), 7, dur=2.4), GIRO("TOTO", 7, 7, ang=25), SFX("whoosh", 7), CARA(CA, "risa", 7)],
    # el carrito
    10: [*_D, *CER("PIPO", 0, z=1.6), *GR(-0.6, 1.25, 1, 3, 5), *CER(ME, 2, z=1.5), *CER("TOTO", 4, z=1.4), *AB("general", 6), COR(6), ECHA(0, 6), *_cast(("PIPO", (-1.4, -0.4)), ("ZUMBI", (-3.2, 0.3)), ("TOTO", (3.2, -0.2)), (ME, (-5.0, 0.1)), (CA, (1.2, 0.4))), OBJ("carrito31", (-0.1, -1.0), 0.9, 1, 2), A("PIPO", "saltar_alto", 0), SFX("idea", 0), A("ZUMBI", "girar", 1), SFX("rodar", 1), A(ME, "senalar", 2, hacia="carrito31"), CARRO(3, 6), A(CA, "decir_si", 3), SFX("tada", 3),
         *[WALK(CA, (1.2, 0.4 + 0.005 * (i % 2)), i, junto="carro", libre=True) for i in (4, 5)], *[VUELA("TOTO", (1.62, 0.5 + 0.005 * (i % 2)), i, 0.70, junto="carro") for i in (4, 5)], CARA("TOTO", "risa", 4), CARA("PIPO", "sorpresa", 5), A("PIPO", "mirar_abajo", 5), CORRE(CA, (8.0, 0.0), 6, junto="carro", dur=2.0, libre=True), CORRE("TOTO", (8.42, 0.1), 6, alto=0.70, libre=True, junto="carro", dur=2.0), *CARAS("miedo", 6, 6, "TOTO", CA), SFX("whoosh3", 6), SFX("rodar", 6)],
    # Rosaura lo frena
    12: [*_V, *AB("general", 0, 2, 6), *CER(RS, 1, 3, z=1.3), *CER("PIPO", 4, z=1.6), *CER(CA, 5, z=1.5), COR(6), ECHA(0, 5), CARRO(0, 5), *_cast((RS, (5.0, 2.2)), ("TOTO", (-5.58, 0.7)), (CA, (-6.0, 0.6)), ("PIPO", (-7.4, 0.0))), CORRE(CA, (-1.6, 0.6), 0, junto="carro", libre=True, dur=2.4), CORRE("TOTO", (-1.18, 0.7), 0, ya=True, alto=0.70, libre=True, junto="carro", dur=2.4), WALK(CA, (-1.6, 0.605), 1, junto="carro", libre=True), VUELA("TOTO", (-1.18, 0.705), 1, 0.70, junto="carro"), SFX("rodar", 0), *CARAS("miedo", 0, 2, "TOTO", CA), POSE(RS, "Rosaura rugido", 1), SFX("rugido", 1),
         CORRE(CA, (1.9, 0.9), 2, junto="carro", libre=True, dur=1.3), CORRE("TOTO", (2.32, 1.0), 2, alto=0.70, libre=True, junto="carro", dur=1.3), *[WALK(CA, (1.9, 0.9 + 0.005 * (i % 2)), i, junto="carro", libre=True) for i in (3, 4, 5)], *[VUELA("TOTO", (2.32, 1.0 + 0.005 * (i % 2)), i, 0.70, junto="carro") for i in (3, 4, 5)], SFX("frenar", 2), A(RS, "saltitos", 3), CARA("TOTO", "risa", 3, 5), CORRE("PIPO", (-0.4, -0.3), 4), A("PIPO", "aplaudir", 4), A(CA, "decir_si", 5), CARA(CA, "risa", 5), VUELA("TOTO", (-1.9, -0.3), 6, 0.0), OBJ("carrito31", (1.0, -1.2), 0.9, 6, 6, rot=12), OBJ("rueda39", (-0.2, -1.9), 0.55, 6, 6, desliza=[(6, (-2.6, -1.7))]), SFX("crac", 6), A("PIPO", "senalar", 6, hacia="carrito31")],
    # Rosaura empuja: ¡ay!
    13: [*_V, *AB("general", 0, 2), *CER("TOTO", 1, 5, z=1.5), *CER(CA, 3, z=1.7), *CER("PIPO", 4, z=1.6), *CER("ABU", 6, z=1.5), COR(6), ECHA(0, 2), *_cast((RS, (4.6, 2.0)), ("PIPO", (-1.4, -0.4)), ("TOTO", (-3.2, -0.2)), (CA, (1.0, 0.5)), ("ABU", (-5.2, 0.1))), A(RS, "saltitos", 0), SFX("paso_gigante", 0), A("TOTO", "saltitos", 1), A(RS, "empujar", 2), SFX("jadeo", 2), WALK(CA, (0.4, 0.5), 3), *PATA(3), CARA(CA, "triste", 3), A(CA, "mirar_abajo", 3),
         A("PIPO", "escuchar", 4), A("TOTO", "decir_si", 5), A("TOTO", "empujar", 5, delay=1.0), A("ABU", "pensar", 6)],
    # Toto camello
    14: [*_V, *CER("TOTO", 0, 2, z=1.5), *CER(BA, 1, z=1.5), *GR(0, 1.25, 3, 4), *CER("PIPO", 5, z=1.5), *CER("TOTO", 6, z=1.5), *_cast(("TOTO", (0.0, -0.4)), (BA, (2.4, 0.0)), ("PIPO", (-2.2, -0.2)), ("ZUMBI", (-4.0, 0.4))), TOP("gorro36_choco", "TOTO", 0, 3, 0.4), A("TOTO", "saltar_alto", 0), A(BA, "mirar_abajo", 1), A(BA, "pensar", 1, delay=0.8), A("TOTO", "saltitos", 2), SFX("camello", 2), A(BA, "brazos_arriba", 3),
         TOP("bolsa39", "TOTO", 3, 3, 0.95, 0.06, anchor="bottom", tambalea=4.0), A("TOTO", "temblar", 3), OBJ("bolsa39", (0.0, -0.7), 2.1, 4, 6), A("TOTO", "agacharse", 4), CARA("TOTO", "miedo", 4), SFX("plaf", 4), A("PIPO", "girar", 5), A("ZUMBI", "girar", 5), A("TOTO", "asomarse", 6), CARA("TOTO", "verguenza", 6), SFX("pedito", 6)],
    # el camello en brazos
    15: [*_V, *CER(ME, 0, z=1.5), *CER(GA, 1, z=1.5), *GR(0, 1.25, 2, 3), *CER(GA, 4, z=1.5), *CER("ABU", 5, z=1.2), *CER("ABU", 7, z=1.5), *GR(0, 1.2, 6), COR(7), ECHA(0, 7), *_cast((ME, (2.1, 0.0)), (GA, (-1.9, 0.0)), (CA, (0.1, 0.3)), ("ABU", (4.9, 0.2)), ("TOTO", (-4.6, 0.0))), OBJ("roca29", (3.4, -0.8), 0.7, 0, 7), A(ME, "brazos_arriba", 0), A(GA, "senalar", 1, hacia=ME), *[VUELA(CA, (0.1 + 0.25 * (i - 2), 0.08), i, 1.14, junto="alza") for i in (2, 3, 4, 5)], *[WALK(ME, (0.85 + 0.25 * (i - 2), 0.0), i, junto="alza", libre=True) for i in (2, 3, 4, 5)], *[WALK(GA, (-0.65 + 0.25 * (i - 2), 0.0), i, junto="alza", libre=True) for i in (2, 3, 4, 5)], *TODOS("brazos_arriba", 2, ME, GA), SFX("jadeo", 2),
         *TODOS("brazos_arriba", 3, ME, GA), CARA(CA, "risa", 3), *TODOS("brazos_arriba", 4, ME, GA), A("ABU", "senalar", 5, hacia="roca29"), *TODOS("caer", 6, ME, GA), VUELA(CA, (0.5, 0.9), 6, 0.0), WALK(GA, (-1.3, 0.0), 6), WALK(ME, (2.0, 0.0), 6), SFX("pum", 6), A("ABU", "decir_si", 7)],
    # la carrera
    16: [*_P, *GR(0.8, 1.25, 0), *CER("TOTO", 1, z=1.5), *CER(CA, 2, 4, z=1.5), *GR(0, 1.15, 3), *GR(1.6, 1.15, 5), *CER("PIPO", 6, z=1.6), COR(6), ECHA(5, 6), *_cast((CA, (-2.0, 0.6)), ("PIPO", (2.0, 0.7)), ("TOTO", (-0.1, -0.5)), ("ZUMBI", (3.8, 0.6))), A("PIPO", "girar", 0), A("TOTO", "saltitos", 1), A(CA, "saltitos", 2), CARA(CA, "risa", 2), A("ZUMBI", "saltar_alto", 3), SFX("silbido", 3), CORRE(CA, (-0.6, 0.6), 4), *PATA(4), CARA(CA, "triste", 4, 6),
         CORRE("TOTO", (5.0, -0.5), 4), A("TOTO", "saltar_alto", 5), SFX("aplauso", 5), SFX("plop", 5), A("PIPO", "senalar", 6, hacia=CA)],
    # la patita arriba
    17: [*_P, *CER(CA, 0, 4, z=1.6), *CER("ZUMBI", 1, z=1.4), *GR(0.5, 1.25, 2, 3, 6), *CER("TOTO", 5, 7, z=1.5), COR(7), PATITA(0, 7), *_cast((CA, (3.0, 0.4)), ("TOTO", (0.8, -0.4)), ("ZUMBI", (-0.9, 0.4)), ("PIPO", (-2.3, -0.3))), *PATA(0), A("TOTO", "senalar", 0, hacia=CA), A("ZUMBI", "girar", 1), *TODOS("saltitos", 2, "TOTO", "ZUMBI"), *TODOS("saltitos", 3, "TOTO", "ZUMBI", "PIPO"), *[SFX("boing", 3, at=a) for a in ("inicio", "mitad", "fin")],
         A(CA, "decir_no", 4), CARA(CA, "enojo", 4), A("TOTO", "pensar", 5), SFX("duda", 5), *CARAS("sorpresa", 6, 6, "TOTO", "PIPO", "ZUMBI"), SFX("ding", 6), A("TOTO", "estornudar", 7), dict(mode="rafaga", who="TOTO", frm=7, lado=1, chico=False), SFX("whoosh", 7)],
    # el tobogán
    19: [*_P, *CER(GA, 0, z=1.5), *CER("PIPO", 1, z=1.6), *AB("tobogan", 2, 3, 5), *CER(CA, 4, z=1.4), *AB("arriba", 6), COR(6), ECHA(0, 6), *_cast((GA, (3.2, 0.1)), ("TOTO", (-2.6, 0.4)), ("PIPO", (-0.8, 0.0)), (CA, (1.0, 0.6))), A(GA, "senalar", 0, hacia="izquierda"), SFX("idea", 0), CARA("PIPO", "sorpresa", 1), JUEGO("tobogan", "TOTO", 0, para=2, trepa=True), SFX("deslizar", 2), A("TOTO", "saltitos", 3), CARA("TOTO", "risa", 3), A(CA, "decir_no", 4),
         JUEGO("tobogan", GA, 3, trepa=True, queda=True), SFX("crac", 5, at="fin"), CARA(GA, "sorpresa", 6), A("PIPO", "senalar", 6, hacia=GA), CARA("PIPO", "risa", 6)],
    # los globos
    20: [*_P, *CER("PIPO", 0, z=1.6), *CER("TOTO", 1, 8, z=1.5), *GR(1.2, 1.2, 2), *AB("general", 3, 4, 5, 6), *GR(1.6, 1.35, 7), COR(8), ECHA(6, 8), *_cast(("PIPO", (-1.4, -0.3)), (CA, (2.6, 0.5)), ("ZUMBI", (5.0, 0.6)), ("TOTO", (0.6, -0.5))), *[ON(g, CA, 1, 5, at=(x, y), w=0.34, mano=False, detras=True, fijo=True, tambalea=5.0) for g, x, y in (("balloon", -0.2, -0.16), ("balloon_blue", 0.12, -0.26), ("balloon", 0.34, -0.12), ("balloon_blue", -0.44, -0.06))],
         A("PIPO", "brazos_arriba", 0), SFX("idea", 0), A("TOTO", "saltitos", 1), SFX("globo", 1), VUELA(CA, (2.6, 0.5), 2, 0.9), CARA(CA, "sorpresa", 2), VUELA(CA, (2.7, 0.6), 3, 2.0), *TODOS("saltar_alto", 3, "PIPO", "TOTO"), CARA(CA, "risa", 3), VUELA(CA, (2.8, 0.7), 4, 3.1), A("PIPO", "brazos_arriba", 4), CARA("PIPO", "miedo", 4), VUELA("ZUMBI", (4.0, 0.6), 5, 3.4), VUELA(CA, (2.8, 0.71), 5, 3.1), SFX("zumbido", 5),
         WALK("TOTO", (2.7, 0.2), 5, libre=True), *[WALK("TOTO", (2.7, 0.2 + 0.005 * (i % 2)), i, junto="globo", libre=True) for i in (6, 7, 8)], VUELA(CA, (2.75, 0.28), 6, 0.95, junto="globo"), CARA(CA, "miedo", 6), *[SFX("pop", 6, at=a) for a in ("inicio", "mitad", "fin")], VUELA("ZUMBI", (5.0, 0.8), 6, 1.0), VUELA(CA, (2.75, 0.285), 7, 0.72, junto="globo"), A("TOTO", "agacharse", 7), SFX("plop", 7), VUELA(CA, (2.75, 0.28), 8, 0.72, junto="globo"), A("TOTO", "agacharse", 8), CARA("TOTO", "verguenza", 8)],
    # se enojan
    21: [*_A, *CER(ME, 0, z=1.5), *CER(GA, 1, z=1.6), *CER(BA, 2, 4, z=1.6), *CER(CA, 3, 5, z=1.5), *GR(1.4, 1.2, 6), *CER(CA, 7, z=1.7), COR(7), ECHA(0, 7), *_cast((ME, (-2.1, 0.0)), (GA, (-0.4, -0.2)), (BA, (1.3, 0.0)), (CA, (3.7, 0.4)), ("PIPO", (5.7, 0.2))), A(ME, "senalar", 0, hacia="cielo"), *CARAS("enojo", 1, 6, GA, BA), A(GA, "senalar", 1, hacia=CA), SFX("grunido", 1), A(BA, "senalar", 2, hacia=CA), A(CA, "decir_no", 3), CARA(CA, "enojo", 3, 6), A(BA, "decir_si", 4), A(CA, "decir_no", 5),
         *TODOS("temblar", 6, GA, BA, CA), CARA("PIPO", "triste", 6), A(CA, "llorar", 7), CARA(CA, "triste", 7), SFX("snif", 7)],
    # la siesta
    22: [*_A, *GR(0.3, 1.35, 0), *GR(0.9, 1.35, 1), *GR(1.0, 1.2, 2), *CER("ZUMBI", 3, z=1.4), *CER("TOTO", 4, 7, z=1.5), *GR(1.8, 1.2, 5), *CER(CA, 6, 8, z=1.6), COR(8), ECHA(0, 8), *_cast(("ABU", (-2.0, -0.2)), ("TOTO", (2.3, -0.4)), ("PIPO", (0.0, -0.3)), ("ZUMBI", (6.0, 0.4)), (CA, (4.0, 0.5))), A("ABU", "decir_no", 0), A("PIPO", "pensar", 1), *TODOS("balancearse", 2, "PIPO", "TOTO", "ABU"), A("ZUMBI", "dormir", 3, hasta=8), SFX("ronquido", 3),
         A("TOTO", "bostezar", 4), *[A(w, "dormir", 5, hasta=8) for w in ("TOTO", "PIPO", "ABU")], CARA(CA, "sorpresa", 5), SFX("duda", 5), A(CA, "mirar_abajo", 6), SFX("ronquido", 7), A(CA, "cansado", 8), CARA(CA, "triste", 8)],
    # Camilo solito y Lula
    23: [*_NP, *CER("LULA", 0, 4, z=1.5), *CER(CA, 1, z=1.6), *GR(0.3, 1.3, 2, 3, 5), COR(5), ECHA(0, 4), *_cast((CA, (1.0, 0.3)), ("LULA", (-3.0, 0.8))), A("LULA", "escuchar", 0), A(CA, "llorar", 0), A(CA, "llorar", 1), CARA(CA, "triste", 0, 2), SFX("llanto", 1), VUELA("LULA", (-0.4, 0.6), 2, 1.25), A("LULA", "llorar", 2), dict(sp="drop", em="•", mode="drip", who="LULA", frm=2, hasta=3), SFX("agua", 2), A(CA, "temblar", 3), CARA(CA, "sorpresa", 3),
         VUELA("LULA", (-1.6, 0.5), 4, 1.0), CARA("LULA", "verguenza", 4), CARA(CA, "risa", 5), *PATA(5)],
    # los zapatos vacíos
    24: [*_NP, *CER("PIPO", 0, 4, 6, z=1.55), *GR(-0.4, 1.35, 1), *CER("TOTO", 2, 5, z=1.5), *CER(ME, 3, z=1.5), *_cast(("PIPO", (-2.8, -0.2)), ("TOTO", (1.4, -0.4)), ("ZUMBI", (-1.0, 0.8)), (ME, (3.8, 0.1))), OBJ("zapatos39", (-0.6, -1.3), 0.5, 0, 6), A("PIPO", "senalar", 0, hacia="zapatos39"), A("ZUMBI", "saltitos", 1), *[SFX("ding", 1, at=a) for a in ("inicio", "mitad")], A("TOTO", "oler", 2), SFX("olfateo", 2), A("TOTO", "decir_no", 2, delay=1.4), CARA("TOTO", "enojo", 2),
         A(ME, "bostezar", 3), A("PIPO", "senalar", 4, hacia="cielo"), A("TOTO", "empujar", 5), A("TOTO", "soplar", 5, delay=1.6), A("PIPO", "decir_no", 6), A("PIPO", "pensar", 6, delay=1.0)],
    # «¿qué te pasa?»
    25: [*_NP, *CER("ABU", 0, 3, z=1.5), *CER("TOTO", 1, z=1.6), *CER("PIPO", 2, 4, z=1.6), *GR(2.8, 1.5, 5), *CER(CA, 6, z=1.8), COR(6), ECHA(0, 5), *_cast(("PIPO", (1.8, -0.3)), (CA, (4.6, 0.4)), ("TOTO", (-0.1, -0.3)), ("ABU", (-2.3, -0.2))), A("ABU", "pensar", 0), A("TOTO", "mirar_abajo", 1), CARA("TOTO", "verguenza", 1), A("PIPO", "mirar_abajo", 2), CARA("PIPO", "verguenza", 2), A("ABU", "mirar_camara", 3), WALK("PIPO", (2.7, -0.1), 4), GIRO("PIPO", 5, 5, hacia=CA), A("PIPO", "escuchar", 5), LUZ(5),
         CARA(CA, "triste", 3, 6), *PATA(6), A(CA, "llorar", 6), A(CA, "mirar_abajo", 6)],
    # la espinita
    27: [*_NP, *GR(2.2, 1.45, 0), *CER("TOTO", 1, z=1.6), *GR(-0.4, 1.35, 2), *GR(0.2, 1.3, 6), *CER(CA, 3, 5, z=1.6), *CER("PIPO", 4, z=1.6), COR(6), PATITA(0, 6), *_cast((CA, (3.4, 0.4)), ("ABU", (-2.8, -0.1)), ("PIPO", (1.7, -0.3)), ("TOTO", (-0.6, -0.3))), A("PIPO", "mirar_abajo", 0), A(CA, "mirar_abajo", 0), ON("espina39", CA, 0, 6, at=(-0.17, 0.83), w=0.11, mano=False, detras=False, fijo=True, adelante=True), dict(sp="espina39", em="•", mode="sky", x=0.84, y=0.24, size=0.13, frm=1, hasta=2), A("TOTO", "saltar_alto", 1), CARA("TOTO", "sorpresa", 1), SFX("suspenso", 1),
         A("ABU", "decir_si", 2), A(CA, "decir_si", 3), SFX("camello", 3), A("PIPO", "pensar", 4), CARA(CA, "verguenza", 5), A(CA, "llorar", 5), A("ABU", "abrazar", 6, hacia="TOTO"), dict(mode="heart", who="ABU", frm=6)],
    # a sacarla
    28: [*_NP, *CER("TOTO", 0, z=1.5), *CER(CA, 1, z=1.7), *CER("ZUMBI", 2, 3, z=1.4), *GR(0.2, 1.25, 4), *GR(1.8, 1.3, 5), *GR(1.4, 1.35, 6), COR(6), PATITA(0, 5), *_cast((CA, (3.4, 0.4)), ("TOTO", (1.6, -0.4)), ("ZUMBI", (5.4, 0.3)), ("PIPO", (-0.7, -0.2)), ("ABU", (-2.6, 0.0))), ON("espina39", CA, 0, 5, at=(-0.17, 0.83), w=0.11, mano=False, detras=False, fijo=True, adelante=True), A("TOTO", "saltitos", 0), SFX("mordisco", 0), A(CA, "saltar_alto", 1), CARA(CA, "miedo", 1), VUELA("ZUMBI", (4.4, -0.1), 2, 0.3),
         A("ZUMBI", "jalar", 3), SFX("trepar", 3), A("ZUMBI", "girar", 3, delay=1.4), A("ABU", "estirarse", 4), *TODOS("estirarse", 4, "PIPO", "TOTO", CA), WALK("TOTO", (-0.9, -0.5), 4, libre=True), WALK("PIPO", (2.0, -0.2), 5, libre=True), A("PIPO", "jalar", 5), SFX("tambor", 5), LLEVA("PIPO", 6, sp="espina39", w=0.30, at=(-0.34, 0.50)), A("PIPO", "saltar_alto", 6), SFX("plop", 6), SFX("tada", 6, at="mitad"), *CARAS("risa", 6, 6, "PIPO", CA, "TOTO")],
    # la curita
    29: [*_NP, *CER("PIPO", 0, 3, z=1.5), *GR(2.2, 1.45, 1), *GR(2.0, 1.45, 2), *GR(1.8, 1.2, 4, 5), COR(5), PATITA(0, 2), *_cast((CA, (3.4, 0.4)), ("PIPO", (1.7, -0.3)), ("TOTO", (-0.6, -0.3)), ("ZUMBI", (5.8, 0.6)), ("ABU", (-2.8, -0.1))), LLEVA("PIPO", 0, 0, sp="curita37_gigante"), SFX("papel", 0), ON("curita37_rosa", CA, 1, 5, at=(-0.17, 0.84), w=0.15, rot=-14, mano=False, detras=False, fijo=True, adelante=True), CARA(CA, "risa", 1, 5), A(CA, "temblar", 1), SFX("magia", 1),
         WALK("PIPO", (-0.1, 0.0), 2, libre=True), WALK("TOTO", (2.1, -0.4), 2, libre=True), A("TOTO", "beso", 2), SFX("beso", 2), A("PIPO", "alcanzar", 3), WALK(CA, (4.2, 0.4), 3), WALK(CA, (5.2, 0.4), 4), *TODOS("paso", 4, "PIPO", "TOTO", "ZUMBI", bpm=120), SFX("tambor", 4), CORRE(CA, (1.4, 1.3), 5), A(CA, "saltitos", 5), SFX("tada", 5), *TODOS("saltar_alto", 5, "PIPO", "TOTO", "ZUMBI")],
    # perdón
    30: [*_NP, *CER(BA, 0, z=1.6), *CER(GA, 1, z=1.6), *CER(CA, 2, 4, z=1.6), *CER(ME, 3, z=1.6), *GR(1.6, 1.25, 5), *GR(1.6, 1.2, 6), COR(6), *_cast((ME, (-2.1, 0.0)), (GA, (-0.4, -0.1)), (BA, (1.3, 0.0)), (CA, (3.6, 0.4)), ("PIPO", (5.8, 0.0))), A(BA, "mirar_abajo", 0), CARA(BA, "verguenza", 0), A(GA, "mirar_abajo", 1), CARA(GA, "verguenza", 1), A(CA, "decir_no", 2), A(ME, "decir_si", 3), A(CA, "decir_si", 4), CARA(CA, "risa", 4, 6), WALK(BA, (2.0, 0.1), 5, libre=True), WALK(GA, (0.5, -0.1), 5, libre=True), WALK(ME, (-0.9, 0.0), 5, libre=True), WALK("PIPO", (5.2, 0.0), 5, libre=True), *TODOS("brazos_arriba", 5, BA, GA, ME), A("PIPO", "abrazar", 5, hacia=CA), dict(mode="heart", who=CA, frm=5),
         SFX("abrazo", 5), BOLSA(CA, 6, 6), A(CA, "saltitos", 6), SFX("camello", 6), *TODOS("brazos_arriba", 6, ME, GA, BA)],
    # a repartir
    32: [*_NP, *GR(2.0, 1.15, 0), *GR(0, 1.15, 4), *CER(GA, 1, z=1.5), *CER("ZUMBI", 2, z=1.4), *CER("PIPO", 3, z=1.5), COR(4), *_cast((CA, (7.4, 1.0)), (GA, (-0.6, 0.0)), ("PIPO", (1.6, -0.3)), ("ZUMBI", (3.0, 0.9))), OBJ("zapatos39", (1.2, -1.4), 0.5, 0, 4), BOLSA(CA, 0, 4), CORRE(CA, (5.2, 0.7), 0), SFX("whoosh", 0), TOP("gift_green", GA, 1, 1, 0.4, 0.66, adelante=True), A(GA, "alcanzar", 1), VUELA("ZUMBI", (2.6, 0.0), 2, 1.0), LLEVA("ZUMBI", 2, 2, sp="gift_yellow"), A("PIPO", "recoger", 3), *[SFX(q, 3, at=a) for q, a in (("plop", "inicio"), ("plop2", "mitad"), ("plop3", "fin"))],
         OBJ("gift_yellow", (0.5, -1.2), 0.5, 3, 4), OBJ("gift_blue", (1.9, -1.2), 0.5, 3, 4), CORRE(CA, (8.6, 1.0), 4), SFX("whoosh3", 4)],
    # cada color en su zapato
    33: [*_NP, *CER("TOTO", 0, 5, z=1.5), *GR(0, 1.3, 1, 3, 7), *CER("PIPO", 2, 4, z=1.5), *CER(ME, 6, z=1.5), *_cast(("TOTO", (3.2, -0.3)), ("PIPO", (-2.6, -0.2)), (ME, (5.0, 0.2)), ("ZUMBI", (0.2, 0.9))), OBJ("zapatos39", (0.2, -1.3), 0.6, 0, 7), OBJ("gift", (1.9, -1.7), 0.5, 0, 1, rot=-14), OBJ("gift_yellow", (3.3, -1.7), 0.5, 0, 2, rot=10), OBJ("gift_green", (2.6, -2.0), 0.5, 0, 1, rot=16), OBJ("gift_yellow", (0.2, -1.15), 0.45, 3, 7), A("TOTO", "girar", 0), SFX("duda", 0), A("PIPO", "mirar_camara", 1), LLEVA("PIPO", 2, 2, sp="gift_green"), SFX("ding", 2), A("ZUMBI", "senalar", 3, hacia="zapatos39"), OBJ("gift_green", (-0.5, -1.15), 0.45, 3, 7, magia=True), SFX("plop", 3),
         LLEVA("PIPO", 4, 4, sp="gift"), SFX("ding", 4), A("TOTO", "mirar_camara", 5), TOP("gift", "TOTO", 5, 5, 0.3, 0.62, adelante=True), CARA("TOTO", "risa", 5), SFX("nam", 5), A(ME, "decir_no", 6), OBJ("gift", (0.9, -1.15), 0.45, 7, 7, magia=True), SFX("tada", 7), *TODOS("saltar_alto", 7, "PIPO", "TOTO", "ZUMBI")],
    # el zapato de Rosaura
    34: [*_VN, *CER("TOTO", 0, 2, z=1.5), *CER(ME, 1, z=1.5), *GR(0.6, 1.25, 3), *AB("general", 4, 5), COR(5), BOLSA(CA, 0, 5), *_cast((RS, (5.4, 2.8)), (CA, (-3.6, 0.5)), ("TOTO", (-0.8, -0.4)), (ME, (-5.6, 0.2))), POSE(RS, "Rosaura dormida", 0, 5), OBJ("zapato39", (1.4, -0.6), 2.0, 0, 5), A("TOTO", "pensar", 0), A(ME, "senalar", 1, hacia="zapato39"), LLEVA("TOTO", 2, 2, sp="gift_yellow"), WALK("TOTO", (0.2, -0.3), 2), VUELA("TOTO", (2.85, -0.40), 3, 1.15), CARA("TOTO", "sorpresa", 3), SFX("plop", 3, at="fin"),
         *[VUELA("TOTO", (2.85, -0.40 + 0.01 * (i % 2)), i, 1.05) for i in (4, 5)], SFX("ronquido", 4), A(ME, "alcanzar", 5), CARA("TOTO", "verguenza", 5)],
    # el gorrito de Bombolín
    35: [*_J, *CER(BA, 0, z=1.5), *CER("PIPO", 1, 3, z=1.6), *CER("TOTO", 2, z=1.5), *CER(CA, 4, z=1.5), *GR(0, 1.2, 5), COR(5), BOLSA(CA, 0, 3), *_cast((CA, (2.4, 0.5)), ("PIPO", (-0.6, -0.4)), ("TOTO", (-2.6, -0.2)), (BA, (4.8, 0.2))), A(BA, "senalar", 0, hacia="PIPO"), A("PIPO", "saltar_alto", 1), CARA("PIPO", "sorpresa", 1), A("TOTO", "senalar", 2, hacia="PIPO"), A("PIPO", "saltitos", 3), OBJ("gift_blue", (0.6, -1.2), 0.6, 4, 5, magia=True), SFX("plop", 4), A(CA, "saltitos", 4), CARA(CA, "risa", 4, 5), SFX("tada", 5), *TODOS("saltar_alto", 5, "PIPO", "TOTO")],
    # sale el sol
    36: [*_M, *CER("ZUMBI", 0, z=1.4), *CER("TOTO", 1, 3, z=1.5), *CER("PIPO", 2, z=1.6), *CER(ME, 4, z=1.5), *GR(0, 1.2, 5), COR(5), *_cast(("PIPO", (-2.2, -0.3)), ("TOTO", (0.0, -0.4)), ("ZUMBI", (-4.0, 0.4)), (CA, (4.4, 0.5)), (ME, (2.2, 0.1))), A("ZUMBI", "senalar", 0, hacia="cielo"), OBJ("gift_pile20", (1.2, -1.4), 0.9, 1, 1), A("TOTO", "saltitos", 1), SFX("papel", 1), LLEVA("PIPO", 2, 5, sp="ball"), A("PIPO", "saltar_alto", 2), SFX("pelota", 2), TOP("sock", "TOTO", 3, 5, 0.3, -0.13, rot=176), CARA("TOTO", "sorpresa", 3), SFX("error", 3),
         A(ME, "carcajada", 4), CARA(ME, "risa", 4), *TODOS("carcajada", 5, "TOTO", "PIPO", ME), *CARAS("risa", 5, 5, "TOTO", "PIPO", "ZUMBI", CA)],
    # adiós
    38: [*_M, *CER(ME, 0, z=1.5), *CER(CA, 1, z=1.5), *CER("PIPO", 2, 6, z=1.6), *GR(0, 1.25, 3), *GR(-0.8, 1.45, 4), *GR(-0.4, 1.3, 5), COR(6), *_cast((CA, (3.2, 0.5)), (ME, (5.2, 0.1)), ("PIPO", (0.6, -0.4)), ("TOTO", (-1.4, -0.3)), ("ABU", (-4.8, 0.2))), A(ME, "saludar", 0), A(CA, "decir_si", 1), dict(mode="heart", who=CA, frm=1), A("PIPO", "mirar_camara", 2), *TODOS("saltar_alto", 3, "PIPO", "TOTO"), OBJ("egg28", (-2.9, -1.0), 1.0, 4, 6), A("TOTO", "senalar", 4, hacia="egg28"), CARA("TOTO", "sorpresa", 4, 5), SFX("cascara", 4),
         *TODOS("saltar_alto", 5, "PIPO", "TOTO"), CARA("PIPO", "sorpresa", 5), SFX("suspenso", 5), A("PIPO", "saludar", 6)],
}

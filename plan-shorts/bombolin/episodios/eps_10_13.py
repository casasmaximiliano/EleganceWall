# Temporada 1: episodios 10 a 13 (mismo formato que eps_1_5.py)

from eps_10_nuevo import S10

EPS_C = [
dict(n=10, slug="ramito-el-reno-perdido",
 tes="Ramito, el reno perdido", ten="Bombolín's Christmas",
 sticker="⭐", ces="¿Qué ven los renos?", cen="What can reindeer see?",
 les="si te pierdes, te quedas quieto, respiras como un globito y pides ayuda a alguien de confianza", len="sharing makes everyone happy",
 dato_es="Los renos pueden ver la luz ultravioleta, que los ojos de las personas no ven. Eso los ayuda a encontrar comida en la nieve.",
 dato_en="Reindeer can see ultraviolet light, which human eyes can't see. It helps them find food in the snow.",
 fuente="Hogg y otros (2011), Journal of Experimental Biology, «Arctic reindeer extend their visual range into the ultraviolet».",
 sum_es="Es Nochebuena y Ramito, un renito, se perdió en la nieve. Con Bombolín y sus amigos aprende a respirar como un globito, a pedir ayuda… ¡y a encontrar a su mamá!",
 sum_en="It's Christmas Eve and it's snowing in the valley. Bombolín meets a reindeer who got lost in the snow… and together they share the most beautiful night of the year.",
 thumb=dict(em="🦌", t1_es="¡UN RENO PERDIDO!", t1_en="CHRISTMAS!", t2_es="¡UN RENO!", t2_en="A REINDEER!", chars=["PIPO", "LULA"]),
 shorts=[(1, 2, "¡UN RENO PERDIDO!", "A LOST REINDEER!"), (3, 4, "¿QUÉ VEN LOS RENOS?", "WHAT DO REINDEER SEE?")],
 s=S10),
dict(n=11, slug="no-tengo-sueno",
 tes="Bombolín no tiene sueño", ten="Bombolín Isn't Sleepy",
 sticker="🌙", ces="¿Cuánto duermen los koalas?", cen="How long do koalas sleep?",
 les="dormir bien nos ayuda a crecer", len="good sleep helps us grow",
 dato_es="Los koalas duermen o descansan entre 18 y 22 horas por día. Los niños de 3 a 5 años necesitan dormir de 10 a 13 horas.",
 dato_en="Koalas sleep or rest 18 to 22 hours a day. Kids ages 3 to 5 need 10 to 13 hours of sleep.",
 fuente="Australian Koala Foundation; American Academy of Sleep Medicine (2016).",
 sum_es="Es de noche y Bombolín no quiere dormir: ¡quiere seguir jugando! Un koala dormilón y Abu Tortu le muestran por qué dormir es un superpoder.",
 sum_en="It's nighttime and Bombolín doesn't want to sleep: he wants to keep playing! A sleepy koala and Grandma Tortu show him why sleep is a superpower.",
 thumb=dict(em="🌙", t1_es="¡NO TENGO SUEÑO!", t1_en="NOT SLEEPY!", t2_es="¡A DORMIR!", t2_en="BEDTIME!", chars=["PIPO", "ABU"]),
 shorts=[(0, 1, "¡NO TENGO SUEÑO!", "I'M NOT SLEEPY!"), (2, 3, "¡DUERME 20 HORAS!", "SLEEPS 20 HOURS!")],
 s=[
  ("night", ["🌙", "🧸"], "PIPO", [
   ("PIPO", "¡No tengo sueñooo! ¡Quiero jugar un ratito más!", "I'm not sleepyyy! I want to play a little longer!"),
   ("PIPO", "Ahh… ¡No! ¡Eso no fue un bostezo!", "Yawn… No! That wasn't a yawn!")]),
  ("night", ["🌙", "⭐"], "PIPO ABU", [
   ("ABU", "Bombolín, ya es hora de dormir.", "Bombolín, it's bedtime."),
   ("PIPO", "Pero Abu, dormir es aburrido…", "But Grandma, sleeping is boring…"),
   ("ABU", "¿Aburrido? Ven, te presento a alguien que es campeón de dormir.", "Boring? Come, let me introduce you to a sleeping champion.")]),
  ("night", ["🐨", "🌳"], "PIPO ABU G:Koala", [
   ("G:Koala", "Zzz… ¿Eh? Hola… yo duermo casi todo el día…", "Zzz… Huh? Hi… I sleep almost all day…"),
   ("ABU", "Los koalas duermen o descansan hasta veintidós horas por día.", "Koalas sleep or rest up to twenty-two hours a day."),
   ("PIPO", "¡Veintidós horas! ¡Es casi todo el día!", "Twenty-two hours! That's almost all day!")]),
  ("board", ["🧒", "⏰"], "PIPO ABU", [
   ("ABU", "Los niños de tu edad necesitan dormir entre diez y trece horas.", "Kids your age need between ten and thirteen hours of sleep."),
   ("ABU", "Mientras duermes, tu cuerpo crece, y tu cabeza guarda todo lo que aprendiste hoy.", "While you sleep, your body grows, and your brain saves everything you learned today.")]),
  ("night", ["🐬", "🌊"], "PIPO ABU", [
   ("PIPO", "¿Y todos los animales duermen igual?", "Do all animals sleep the same way?"),
   ("ABU", "¡No! Los delfines duermen con la mitad del cerebro, para no olvidarse de subir a respirar.", "No! Dolphins sleep with half their brain, so they don't forget to come up for air.")]),
  ("night", ["🛏", "🧸"], "PIPO ABU", [
   ("PIPO", "Bueno… me pongo el pijama, me lavo los dientes…", "Okay… I put on my pajamas, I brush my teeth…"),
   ("ABU", "Y elegimos un cuento.", "And we pick a story."),
   ("PIPO", "Y abrazo a mi peluche…", "And I hug my teddy…")]),
  ("night", ["⭐", "🌙"], "PIPO ABU", [
   ("ABU", "Duerme, duerme, dinosaurito, que la luna te cuida un ratito.", "Sleep, sleep, little dino, the moon will keep you safe tonight."),
   ("PIPO", "Buenas noches, Abu… Zzz…", "Good night, Grandma… Zzz…")]),
 ]),

dict(n=12, slug="brocoli-no",
 tes="¡Toto no quiere probar el brócoli!", ten="Toto Won't Try Broccoli!",
 sticker="🥦", ces="¿Cuántas semillas tiene una fresa?", cen="How many seeds does a strawberry have?",
 les="probar cosas nuevas es de valientes", len="trying new things is brave",
 dato_es="A veces hay que probar un alimento nuevo entre 8 y 15 veces para que nos guste. Y una fresa tiene unas 200 semillitas por fuera.",
 dato_en="Sometimes we need to try a new food 8 to 15 times before we like it. And a strawberry has about 200 tiny seeds on the outside.",
 fuente="Birch y Marlin (1982), revista Appetite; California Strawberry Commission.",
 sum_es="En el picnic, Toto dice «¡puaj!» al brócoli sin probarlo. Bombolín le propone un juego de colores… y una aventura muy rica.",
 sum_en="At the picnic, Toto says 'yuck!' to broccoli without even trying it. Bombolín suggests a color game… and a yummy adventure.",
 thumb=dict(em="🥦", t1_es="¡PUAJ!", t1_en="YUCK!", t2_es="¿LO PRUEBA?", t2_en="WILL HE TRY IT?", chars=["TOTO", "PIPO"]),
 shorts=[(0, 1, "¡PUAJ! ¡UN ÁRBOL!", "YUCK! A TREE!"), (4, 5, "¡200 SEMILLAS!", "200 SEEDS!")],
 s=[
  ("meadow", ["🧺", "🥦"], "PIPO TOTO", [
   ("PIPO", "¡Picnic! Traje frutas y verduras de colores.", "Picnic time! I brought colorful fruits and veggies."),
   ("TOTO", "¡Puaj! ¡Hay un árbol en mi plato!", "Yuck! There's a tree on my plate!")]),
  ("meadow", ["🥦", "🍓"], "PIPO TOTO", [
   ("PIPO", "No es un árbol, es brócoli. ¿Lo probaste alguna vez?", "It's not a tree, it's broccoli. Have you ever tried it?"),
   ("TOTO", "No… ¡pero seguro que no me gusta!", "No… but I'm sure I don't like it!")]),
  ("board", ["🥦", "🔢"], "PIPO ABU", [
   ("ABU", "¿Sabían que a veces hay que probar un alimento muchas veces para que nos guste?", "Did you know that sometimes we need to try a food many times before we like it?"),
   ("ABU", "¡A veces diez veces, o más! El paladar también aprende.", "Sometimes ten times, or more! Our taste buds learn too.")]),
  ("meadow", ["🌈", "🍽"], "PIPO TOTO LULA:happy", [
   ("LULA", "¡Juguemos al plato arcoíris! Un bocado de cada color.", "Let's play rainbow plate! One bite of each color."),
   ("TOTO", "Rojo… ¡tomate! Naranja… ¡zanahoria! Mmm…", "Red… tomato! Orange… carrot! Mmm…")]),
  ("meadow", ["🍓", "🔍"], "PIPO TOTO ABU", [
   ("TOTO", "¿Por qué la fresa tiene puntitos?", "Why does the strawberry have dots?"),
   ("ABU", "¡Son sus semillas! Una fresa tiene unas doscientas semillitas por fuera.", "Those are its seeds! A strawberry has about two hundred tiny seeds on the outside."),
   ("TOTO", "¡Uy, uy, uy! ¡Doscientas!", "Uh-oh! Two hundred!")]),
  ("meadow", ["🥦", "🤞"], "PIPO TOTO LULA:happy", [
   ("PIPO", "Y verde… ¡brócoli! ¿Un mordisquito chiquito?", "And green… broccoli! Just a teeny-tiny bite?"),
   ("TOTO", "Bueno… uno chiquito… ñam… Mmm… ¡no está tan mal!", "Okay… a tiny one… nom… Mmm… it's not that bad!")]),
  ("meadow", ["🌈", "🧺"], "PIPO TOTO LULA:happy ZUMBI", [
   ("ALL", "¡Rojo, naranja, amarillo y verde, comer de colores nunca se pierde!", "Red and orange, yellow and green, the yummiest rainbow you've ever seen!"),
   ("TOTO", "¡Mañana pruebo otra vez!", "I'll try it again tomorrow!")]),
 ]),

dict(n=13, slug="feliz-ano-nuevo",
 tes="¡Feliz año nuevo, Bombolín!", ten="Happy New Year, Bombolín!",
 sticker="🎆", ces="¿Cuánto tarda la Tierra en dar la vuelta al Sol?", cen="How long does Earth take to go around the Sun?",
 les="cada día es una aventura para descubrir", len="every day is an adventure to discover",
 dato_es="La Tierra tarda unos 365 días en dar una vuelta completa alrededor del Sol: eso es un año.",
 dato_en="Earth takes about 365 days to go all the way around the Sun: that's one year.",
 fuente="NASA Space Place, «How long is a year on other planets?».",
 sum_es="¡Termina el año! Bombolín mira su Libro de Descubrimientos con todas las figuritas de sus aventuras… y espera el año nuevo con sus amigos.",
 sum_en="The year is ending! Bombolín looks through his Discovery Book full of stickers from all his adventures… and waits for the new year with his friends.",
 thumb=dict(em="🎆", t1_es="¡AÑO NUEVO!", t1_en="NEW YEAR!", t2_es="¡3, 2, 1!", t2_en="3, 2, 1!", chars=["PIPO", "ZUMBI"]),
 shorts=[(1, 2, "¿QUÉ ES UN AÑO?", "WHAT IS A YEAR?"), (5, 6, "¡3, 2, 1… FELIZ AÑO!", "3, 2, 1… HAPPY NEW YEAR!")],
 s=[
  ("night", ["📖", "⭐"], "PIPO TOTO LULA:happy ZUMBI ABU", [
   ("PIPO", "¡Miren mi Libro de Descubrimientos! ¡Tiene una figurita de cada aventura!", "Look at my Discovery Book! It has a sticker from every adventure!"),
   ("TOTO", "¡El huevo gigante! ¡La cueva de los ecos! ¡Uy, cuántas cosas!", "The giant egg! The echo cave! Wow, so many things!")]),
  ("night", ["🌍", "☀"], "PIPO ABU", [
   ("PIPO", "Abu, ¿por qué el año se termina?", "Grandma, why does the year end?"),
   ("ABU", "Porque la Tierra, nuestro planeta, viaja alrededor del Sol. ¡Y tarda unos trescientos sesenta y cinco días en dar la vuelta!", "Because Earth, our planet, travels around the Sun. And it takes about three hundred sixty-five days to go all the way around!")]),
  ("board", ["🌍", "📅"], "PIPO ABU", [
   ("ABU", "Cada vuelta completa es un año. ¡Y hoy terminamos una vuelta!", "Each full trip around is one year. And today we finish one trip!"),
   ("PIPO", "¡Wiii! ¡Viajamos alrededor del Sol sin darnos cuenta!", "Wheee! We travel around the Sun without even noticing!")]),
  ("night", ["📖", "💭"], "PIPO TOTO LULA:happy ZUMBI", [
   ("LULA", "¿Qué fue lo que más les gustó del año?", "What did you like most about this year?"),
   ("ZUMBI", "¡La carrera donde llegamos todos juntos!", "The race where we all finished together!"),
   ("TOTO", "¡Mi baño con burbujas! ¡Uy, no puedo creer que lo dije!", "My bubble bath! Uh-oh, I can't believe I said that!")]),
  ("night", ["🎆", "✨"], "PIPO TOTO LULA:happy ZUMBI ABU", [
   ("ABU", "¿Y qué quieren descubrir el año que viene?", "And what do you want to discover next year?"),
   ("PIPO", "¡Todo! ¡El mar, la selva, las estrellas!", "Everything! The sea, the jungle, the stars!")]),
  ("night", ["🎆", "🎉"], "PIPO TOTO LULA:happy ZUMBI ABU", [
   ("ALL", "¡Diez, nueve, ocho, siete, seis, cinco, cuatro, tres, dos, uno!", "Ten, nine, eight, seven, six, five, four, three, two, one!"),
   ("ALL", "¡Feliz año nuevo!", "Happy New Year!")]),
  ("night", ["🎆", "💛"], "PIPO TOTO LULA:happy ZUMBI ABU", [
   ("PIPO", "¡Gracias por acompañarnos en todas nuestras aventuras!", "Thank you for joining us on all our adventures!"),
   ("ABU", "Nos vemos el año que viene, mis amores.", "See you next year, my little loves.")]),
 ]),
]

# Día 11 rehecho el 5/12: «Bombolín no tiene sueño», historia larga y original (eps_11_nuevo.py)
from eps_11_nuevo import S11  # noqa: E402
for _e in EPS_C:
    if _e["n"] == 11:
        _e.update(
            s=S11, slug="bombolin-no-tiene-sueno", tes="Bombolín no tiene sueño",
            sticker="🌙", ces="¿Cómo duermen los animales?",
            les="para dormir bien juntamos tres estrellas de sueño: baño tibio, dientes brillantes y cuento con abrazo",
            dato_es="Los koalas duermen o descansan unas 20 horas por día, los flamencos duermen parados en una pata y los delfines duermen con un ojo abierto.",
            fuente="Australian Koala Foundation; San Diego Zoo Wildlife Alliance (flamencos); Rattenborg y otros (2000), sueño unihemisférico en mamíferos marinos.",
            sum_es="Es de noche y Bombolín NO tiene sueño. Se escapa a jugar con las luciérnagas, conoce a Koki, un koala dormilón, y antes de que la luna se esconda tiene que juntar tres estrellas de sueño: baño tibio, dientes brillantes y cuento con abrazo.",
            thumb=dict(em="🌙", t1_es="¡NO TENGO SUEÑO!", t1_en="NOT SLEEPY!", t2_es="¡A DORMIR!", t2_en="BEDTIME!", chars=["PIPO", "TOTO"]),
            shorts=[(0, 1, "¡NO TENGO SUEÑO!", "I'M NOT SLEEPY!"), (5, 6, "¡UN KOALA DORMILÓN!", "A SLEEPY KOALA!")])


# Día 12 rehecho el 6/12: «¡Toto no quiere ordenar!», historia larga y original (eps_12_nuevo.py)
from eps_12_nuevo import S12  # noqa: E402
for _e in EPS_C:
    if _e["n"] == 12:
        _e.update(
            s=S12, slug="toto-no-quiere-ordenar", tes="¡Toto no quiere ordenar!", ten="Toto Doesn't Want to Tidy Up!",
            sticker="🧸", ces="¿Cómo se ordena un cuarto?",
            les="cuando algo parece demasiado grande, se hace de a poquito: una cosa a la vez",
            dato_es="Cuando algo parece demasiado grande, ayuda dividirlo en pasos chiquitos: una cosa a la vez.",
            fuente="",
            sum_es="El cuarto de Toto es un desastre y su cometa se perdió. Con Bombolín, Lula, Zumbi y Abu Tortu juntan tres estrellas de orden: los juguetes al baúl, la ropa al ropero y los libros a la repisa. ¿Aparecerá la cometa?",
            thumb=dict(em="🧸", t1_es="¡QUÉ LÍO!", t1_en="WHAT A MESS!", t2_es="¡A GUARDAR!", t2_en="TIDY UP!", chars=["TOTO", "PIPO"]),
            shorts=[])


# Día 13 rehecho el 7/12: «¡Zumbi no puede esperar!», historia larga y original (eps_13_nuevo.py)
from eps_13_nuevo import S13  # noqa: E402
for _e in EPS_C:
    if _e["n"] == 13:
        _e.update(
            s=S13, slug="zumbi-no-puede-esperar", tes="¡Zumbi no puede esperar!", ten="Zumbi Can't Wait!",
            sticker="🌻", ces="¿Cómo se espera algo que queremos mucho?",
            les="las cosas lindas tardan: mientras esperamos, jugamos, contamos y respiramos",
            dato_es="Esperar cuesta menos si mientras tanto hacemos algo divertido: contar, jugar o respirar despacito.",
            fuente="",
            sum_es="Abu Tortu le regala a Zumbi una semilla mágica que al atardecer se convierte en una flor gigante. Pero Zumbi no puede esperar: la desentierra, se cuela en el turno y quiere estirar el brote. ¿Se abrirá la flor? ¿Probará Zumbi el néctar más dulce del mundo?",
            thumb=dict(em="🌻", t1_es="¡ZUUUM!", t1_en="ZOOM!", t2_es="¡ESPERA!", t2_en="WAIT!", chars=["ZUMBI", "PIPO"]),
            shorts=[])


# Día 14 (9/12): «¡La pelota es MÍA!», historia larga y original (eps_14_nuevo.py)
from eps_14_nuevo import S14  # noqa: E402
EPS_C.append(dict(
    n=14, slug="la-pelota-es-mia", tes="¡La pelota es MÍA!", ten="The Ball Is MINE!",
    sticker="⚽", ces="¿Cómo se comparte un juguete?", cen="How do we share a toy?",
    les="compartir no es regalar: prestas un ratito, esperas tu turno y la pelota vuelve", len="sharing is taking turns",
    dato_es="Compartir y esperar el turno se aprende jugando: al principio cuesta, y con práctica se vuelve más fácil.",
    dato_en="Sharing and taking turns are learned through play: hard at first, easier with practice.",
    fuente="",
    sum_es="Abu Tortu le regala a Bombolín una pelota roja nueva, pero él no quiere prestársela a nadie: «¡Es MÍA!». Jugar solito resulta aburrido… ¿Aprenderá Bombolín a compartir y a jugar por turnos con sus amigos?",
    sum_en="Bombolín gets a new red ball but won't share it… Will he learn to take turns?",
    thumb=dict(em="⚽", t1_es="¡ES MÍA!", t1_en="IT'S MINE!", t2_es="¡TE TOCA!", t2_en="YOUR TURN!", chars=["PIPO", "TOTO"]),
    shorts=[], s=S14))


# Día 15 (10/12): «¡Lula está MUY enojada!», historia larga y original (eps_15_nuevo.py)
from eps_15_nuevo import S15  # noqa: E402
EPS_C.append(dict(
    n=15, slug="lula-esta-muy-enojada", tes="¡Lula está MUY enojada!", ten="Lula Is SO Angry!",
    sticker="🖼", ces="¿Cómo se calma el enojo?", cen="How do we calm down when we're angry?",
    les="enojarse está bien, y el enojo se calma como la tortuga: me escondo, cuento hasta tres, respiro y lo digo con palabras",
    len="it's ok to be angry: hide like a turtle, count to three, breathe and say it with words",
    dato_es="La «técnica de la tortuga» ayuda a los chicos a frenar antes de explotar: esconderse, respirar y después hablar.",
    dato_en="The «turtle technique» helps kids stop before exploding: hide, breathe, then talk.",
    fuente="",
    sum_es="Lula pintó un arcoíris precioso, pero Toto pasó corriendo y ¡pum, barro! Lula se pone roja y hace truenos. Abu Tortu les enseña a todos a hacer como la tortuga… ¿Lula logrará calmar su enojo?",
    sum_en="Toto splashes mud on Lula's rainbow painting and she gets SO angry… Can she calm down like a turtle?",
    thumb=dict(em="🖼", t1_es="¡GRRR!", t1_en="GRRR!", t2_es="¡ENOJADA!", t2_en="ANGRY!", chars=["LULA", "TOTO"]),
    shorts=[], s=S15))


# Día 16 (11/12): «¡La figurita se voló!», historia larga y original (eps_16_nuevo.py); cierra el primer álbum
from eps_16_nuevo import S16  # noqa: E402
EPS_C.append(dict(
    n=16, slug="la-figurita-se-volo", tes="¡La figurita se voló!", ten="The Sticker Flew Away!",
    sticker="🎴", ces="¿Quién completa el álbum?", cen="Who will finish the album?",
    les="cuando algo sale mal, respiro, pido ayuda y lo intento otra vez",
    len="when something goes wrong, breathe, ask for help and try again",
    dato_es="Probar otra vez después de equivocarse es como el cerebro aprende: cada intento lo hace más fuerte.",
    dato_en="Trying again after a mistake is how the brain learns: every try makes it stronger.",
    fuente="",
    sum_es="¡El viento se lleva la última figurita del álbum de Bombolín! Cae en un hongo rojo, en Zumbi, en un globo azul y en un árbol verde… Bombolín quiere rendirse, pero con Abu Tortu aprende a respirar, pedir ayuda e intentarlo otra vez.",
    sum_en="The wind blows away Bombolin's last sticker! Can he try again and finish the album?",
    thumb=dict(em="🎴", t1_es="¡SE VOLÓ!", t1_en="IT FLEW!", t2_es="¡OTRA VEZ!", t2_en="AGAIN!", chars=["PIPO", "TOTO"]),
    shorts=[], s=S16))


# Día 17 (12/12): «¡Toto rompió el jarrón!», el primer episodio largo (dos actos); abre el segundo álbum
from eps_17_nuevo import S17  # noqa: E402
EPS_C.append(dict(
    n=17, slug="toto-rompio-el-jarron", tes="¡Toto rompió el jarrón!", ten="Toto Broke the Vase!",
    sticker="🏺", ces="¿Podrán arreglarlo?", cen="Can they fix it?",
    les="si rompo algo sin querer, digo la verdad, pido perdón y lo arreglamos juntos",
    len="if I break something by accident, I tell the truth, say sorry and we fix it together",
    dato_es="Decir la verdad cuesta un poquito, pero después el cuerpo se siente más liviano.",
    dato_en="Telling the truth is a little hard, but afterwards your body feels lighter.",
    fuente="",
    sum_es="¡La pelota de Toto rompe el jarrón favorito de Abu Tortu! Toto esconde los pedacitos y dice que fue el viento… y hasta se disfraza de jarrón. ¿Dirá la verdad? ¿Podrán encontrar los cinco pedacitos y arreglarlo juntos?",
    sum_en="Toto's ball breaks Grandma Tortu's favorite vase! Will he tell the truth and fix it with his friends?",
    thumb=dict(em="🏺", t1_es="¡CRASH!", t1_en="CRASH!", t2_es="¡UY, UY, UY!", t2_en="OOPS!", chars=["TOTO", "ABU"]),
    shorts=[], s=S17))


# Día 19 (lunes 14/12): «¡El muñeco de nieve se movió!» (navideño, en la nieve y el pueblo de la Navidad)
from eps_19_nuevo import S19  # noqa: E402
EPS_C.append(dict(
    n=19, slug="el-muneco-de-nieve-se-movio", tes="¡El muñeco de nieve se movió!", ten="The Snowman Moved!",
    sticker="⛄", ces="¿Está vivo?", cen="Is it alive?",
    les="cuando doy algo con cariño, el corazón se pone calentito",
    len="when I give something with love, my heart feels warm",
    dato_es="Para armar un muñeco de nieve se usa nieve húmeda: se pega mejor y la bola crece al rodar.",
    dato_en="Wet snow is best for snowmen: it sticks together and the ball grows as it rolls.",
    fuente="",
    sum_es="¡Bombolín y sus amigos arman un muñeco de nieve bola por bola! Pero la cabeza rueda sola hasta el lago, el muñeco cambia de lugar y mueve el bracito… Toto le regala su bufanda favorita. ¿El muñeco está vivo?",
    sum_en="Bombolin and friends build a snowman, but strange things happen… Is it alive?",
    thumb=dict(em="⛄", t1_es="¡SE MOVIÓ!", t1_en="IT MOVED!", t2_es="¿ESTÁ VIVO?", t2_en="ALIVE?", chars=["TOTO", "PIPO"]),
    shorts=[], s=S19))

from eps_20_nuevo import S20  # noqa: E402

EPS_C.append(dict(
    n=20, slug="toto-quiere-todos-los-regalos", tes="¡Toto quiere TODOS los regalos!", ten="Toto Wants ALL the Presents!",
    sticker="🎁", ces="¿Qué es un intercambio de regalos?", cen="What is a gift exchange?",
    les="compartir da alegría y esperar jugando es más fácil",
    len="sharing brings joy, and waiting is easier when you play",
    dato_es="En muchos lugares, en Navidad se hace un intercambio: cada uno trae un regalo y cada uno se lleva otro.",
    dato_en="In many places people do a gift exchange at Christmas: everyone brings one present and takes another.",
    fuente="",
    sum_es="¡Toto quiere TODOS los regalos del intercambio! Escribe una carta larguísima a Papá Noel que no entra en el buzón, el viento se la lleva hasta un pingüino que no tiene ni papel ni colores… ¿Toto se quedará con todos los regalos?",
    sum_en="Toto wants ALL the presents! But his giant letter to Santa flies away to a penguin who has none…",
    thumb=dict(em="🎁", t1_es="¡TODOS!", t1_en="ALL!", t2_es="¡PARA MÍ!", t2_en="FOR ME!", chars=["TOTO", "PIPO"]),
    shorts=[], s=S20))

from eps_21_nuevo import S21  # noqa: E402

EPS_C.append(dict(
    n=21, slug="se-apagaron-las-luces-del-arbol", tes="¡Se apagaron las luces del árbol!", ten="The Tree Lights Went Out!",
    sticker="💡", ces="¿Por qué se apagan todas las luces?", cen="Why do all the lights go out?",
    les="todos tenemos miedo a veces, y con amigos y respirando el miedo se achica",
    len="everyone gets scared sometimes; with friends and a deep breath, fear gets smaller",
    dato_es="En algunas tiras de luces viejas, si una lucecita se quema, se apagan todas: la corriente pasa por cada una.",
    dato_en="In some old light strings, if one bulb burns out they all go dark: the current passes through each bulb.",
    fuente="",
    sum_es="¡Se apagaron las luces del árbol de Navidad y el cuarto quedó a oscuras! Lula tiene miedo, aparece una sombra gigante con orejas, la linterna se queda sin pilas… ¿Podrán prender el árbol otra vez?",
    sum_en="The Christmas tree lights went out! Lula is scared of the dark… Can they turn the tree back on?",
    thumb=dict(em="💡", t1_es="¡SIN LUZ!", t1_en="NO LIGHTS!", t2_es="¿Y AHORA?", t2_en="NOW WHAT?", chars=["TOTO", "LULA"]),
    shorts=[], s=S21))

from eps_22_nuevo import S22  # noqa: E402

EPS_C.append(dict(
    n=22, slug="la-galleta-se-escapo", tes="¡La galleta se escapó!", ten="The Cookie Ran Away!",
    sticker="🍪", ces="¿Por qué corre la galleta?", cen="Why does the cookie run?",
    les="en la cocina ayudamos con las manos limpias, el horno lo toca un adulto, y si alguien tiene miedo, le hablamos despacito",
    len="in the kitchen we help with clean hands, grown-ups touch the oven, and if someone is scared we talk gently",
    dato_es="Las galletas de jengibre se hacen desde hace cientos de años, y en Navidad muchas familias las decoran con glaseado blanco.",
    dato_en="Gingerbread cookies have been baked for hundreds of years, and at Christmas many families decorate them with white icing.",
    fuente="",
    sum_es="¡Bombolín y sus amigos hacen galletas de Navidad con Abu Tortu! Pero la magia de Navidad despierta a Jengibrito, la galleta de jengibre, ¡y se escapa por toda la cocina! ¿Podrán alcanzarlo?",
    sum_en="Christmas cookies with Grandma Tortu! But Christmas magic wakes up Jengibrito the gingerbread cookie… and he runs away!",
    thumb=dict(em="🍪", t1_es="¡SE ESCAPÓ!", t1_en="RUN AWAY!", t2_es="¡ATRÁPALO!", t2_en="CATCH HIM!", chars=["TOTO", "PIPO"]),
    shorts=[], s=S22))

from eps_23_nuevo import S23  # noqa: E402

EPS_C.append(dict(
    n=23, slug="ramito-tiene-miedo-de-volar", tes="¡Ramito tiene miedo de volar!", ten="Ramito Is Scared to Fly!",
    sticker="🦌", ces="¿Por qué le da miedo volar?", cen="Why is he scared to fly?",
    les="tener miedo está bien: respiro como un globito, miro a mis amigos, empiezo con algo chiquito y lo intento igual",
    len="it is okay to be scared: breathe like a balloon, look at your friends, start small and try anyway",
    dato_es="Los renos de verdad no vuelan, pero caminan muchísimo: en invierno recorren miles de kilómetros por la nieve buscando comida.",
    dato_en="Real reindeer can't fly, but they walk a lot: in winter they travel thousands of kilometers through the snow looking for food.",
    fuente="",
    sum_es="¡Es Nochebuena y Papá Noel necesita a todos sus renos! Pero Ramito nunca voló y tiene mucho miedo. Bombolín y sus amigos lo ayudan a practicar. ¿Llegará al trineo a tiempo?",
    sum_en="It's Christmas Eve and Santa needs all his reindeer! But Ramito has never flown and he is scared. Can his friends help him in time?",
    thumb=dict(em="🦌", t1_es="¡A VOLAR!", t1_en="LET'S FLY!", t2_es="¿PODRÁ?", t2_en="CAN HE?", chars=["PIPO", "TOTO"]),
    shorts=[], s=S23))

from eps_24_nuevo import S24  # noqa: E402

EPS_C.append(dict(
    n=24, slug="la-estrella-de-toto-quedo-chueca", tes="¡La estrella de Toto quedó chueca!",
    ten="Toto's Star Is Crooked!",
    sticker="⭐", ces="¿Irá en la punta del árbol?", cen="Will it go on top of the tree?",
    les="lo que hago con cariño es único: no tiene que ser perfecto ni igual al de los demás",
    len="what I make with love is unique: it doesn't have to be perfect or the same as everyone else's",
    dato_es="La costumbre de poner una estrella en la punta del árbol recuerda a la estrella que, según la historia de la Navidad, guio a los Reyes Magos.",
    dato_en="The star on top of the Christmas tree recalls the star that, in the Christmas story, guided the Three Wise Men.",
    fuente="",
    sum_es="¡Es Nochebuena! Cada amigo hace una estrella para la punta del árbol del pueblo. Pero la de Toto queda chueca, mordida y llena de brillantina… ¿Irá en la punta del árbol?",
    sum_en="It's Christmas Eve! Each friend makes a star for the town tree. But Toto's star is crooked, bitten and full of glitter… Will it go on top?",
    thumb=dict(em="⭐", t1_es="¡CHUECA!", t1_en="CROOKED!", t2_es="¿IRÁ ARRIBA?", t2_en="ON TOP?", chars=["TOTO", "PIPO"]),
    shorts=[], s=S24))

from eps_25_nuevo import S25  # noqa: E402

EPS_C.append(dict(
    n=25, slug="lula-le-tiene-miedo-a-papa-noel", tes="¡Lula le tiene miedo a Papá Noel!",
    ten="Lula Is Scared of Santa!",
    sticker="🎅", ces="¿Quién guiará el trineo?", cen="Who will guide the sleigh?",
    les="lo nuevo puede dar miedo, y se conoce de a poquito: lo miro de lejos, saludo, doy un pasito y le doy la mano",
    len="new things can be scary, and we get to know them little by little: look from afar, wave, take a small step and hold hands",
    dato_es="En cada país Papá Noel tiene otro nombre: Santa Claus, San Nicolás o Viejito Pascuero, ¡y en todos trae regalos en Navidad!",
    dato_en="Santa has many names around the world: Santa Claus, Saint Nicholas or Father Christmas, and everywhere he brings presents!",
    fuente="",
    sum_es="¡Un trineo cae del cielo en la plaza! Es Papá Noel, y está todo tan oscuro que no puede volar. Lula brilla… pero Papá Noel le da mucho miedo. ¿Quién guiará el trineo?",
    sum_en="A sleigh falls from the sky! It's Santa, and it's too dark to fly. Lula can glow… but she is scared of Santa. Who will guide the sleigh?",
    thumb=dict(em="🎅", t1_es="¡QUÉ MIEDO!", t1_en="SO SCARY!", t2_es="¿QUIÉN GUÍA?", t2_en="WHO GUIDES?", chars=["LULA", "PIPO"]),
    shorts=[], s=S25))

from eps_26_nuevo import S26  # noqa: E402

EPS_C.append(dict(
    n=26, slug="papa-noel-se-enfermo", tes="¡Papá Noel se enfermó!",
    ten="Santa Is Sick!",
    sticker="🩺", ces="¿Quién salvará la Navidad?", cen="Who will save Christmas?",
    les="cuando me enfermo, me dejo cuidar: estornudo en el codo, me lavo las manos, tomo sopita y descanso",
    len="when I'm sick I let others take care of me: sneeze into my elbow, wash my hands, have soup and rest",
    dato_es="Un estornudo sale tan rápido como un auto en la ciudad. ¡Por eso nos tapamos con el codo!",
    dato_en="A sneeze comes out as fast as a car in the city. That's why we cover it with our elbow!",
    fuente="",
    sum_es="¡Achís! Papá Noel se enfermó justo antes de Nochebuena y el trineo quedó atorado en la nieve. El doctor Bombolín y el enfermero Toto lo cuidan… pero ¿quién salvará la Navidad?",
    sum_en="Achoo! Santa is sick right before Christmas Eve and the sleigh is stuck in the snow. Who will save Christmas?",
    thumb=dict(em="🤧", t1_es="¡ACHÍS!", t1_en="ACHOO!", t2_es="¿QUIÉN AYUDA?", t2_en="WHO HELPS?", chars=["PIPO", "TOTO"]),
    shorts=[], s=S26))

from eps_27_nuevo import S27  # noqa: E402

EPS_C.append(dict(
    n=27, slug="monstruo-en-el-regalo", tes="¡Hay un monstruo en el regalo!",
    ten="There's a Monster in the Gift!",
    sticker="🐲", ces="¿Quién hace grrr?", cen="Who says grrr?",
    les="si algo me asusta, respiro, doy un pasito y lo miro con un amigo",
    len="when something scares me, I breathe, take one little step and look at it with a friend",
    dato_es="Muchos dinosaurios tenían plumas, como los pájaros. ¡Qué cosquillas!",
    dato_en="Many dinosaurs had feathers, just like birds. How ticklish!",
    fuente="",
    sum_es="Queda un regalo gigante sin abrir. ¡Se mueve solo y hace grrr! ¿Hay un monstruo adentro? Bombolín, Toto, Lula y Zumbi respiran, dan un pasito… y descubren la sorpresa.",
    sum_en="One giant gift is still unopened. It moves and goes grrr! Is there a monster inside?",
    thumb=dict(em="🎁", t1_es="¡GRRR!", t1_en="GRRR!", t2_es="¿QUIÉN ES?", t2_en="WHO IS IT?", chars=["PIPO", "TOTO"]),
    shorts=[], s=S27))

from eps_28_nuevo import S28  # noqa: E402

EPS_C.append(dict(
    n=28, slug="no-despiertes-al-t-rex", tes="¡No despiertes al T-REX!",
    ten="Don't Wake the T-REX!",
    sticker="🦖", ces="¿Quién duerme tanto?", cen="Who sleeps so much?",
    les="a veces una vocecita suave llega más lejos que un grito",
    len="sometimes a soft little voice goes further than a shout",
    dato_es="Los dinosaurios cuidaban sus huevos en nidos, como los pájaros.",
    dato_en="Dinosaurs took care of their eggs in nests, just like birds.",
    fuente="",
    sum_es="¡Shhh! Una T-Rex gigante duerme justo al lado de la pelota. Bombolín, Toto, Lula y Zumbi van en puntitas… pero Toto se lleva otra cosa roja con lunares. ¡Y ahora hay que despertar a la T-Rex!",
    sum_en="Shhh! A giant T-Rex is sleeping right next to the ball.",
    thumb=dict(em="🦖", t1_es="¡SHHH!", t1_en="SHHH!", t2_es="¡NO GRITES!", t2_en="DON'T SHOUT!", chars=["PIPO", "TOTO"]),
    shorts=[], s=S28))

from eps_29_nuevo import S29  # noqa: E402

EPS_C.append(dict(
    n=29, slug="un-ruido-en-la-oscuridad", tes="¡Un ruido en la oscuridad!",
    ten="A Noise in the Dark!",
    sticker="🔦", ces="¿Quién hace ruido?", cen="Who is making that noise?",
    les="cuando miro qué es, el miedo se achica",
    len="when I look at what it is, fear gets smaller",
    dato_es="Los mapaches duermen de día y salen a pasear de noche.",
    dato_en="Raccoons sleep during the day and go out at night.",
    fuente="",
    sum_es="¡Toc, toc, uuuh! Algo suena en el bosque de noche. Zumbi, Bombolín, Toto y Lula buscan con la linterna… y encuentran ruidos muy graciosos. ¿Quién está adentro del tronco?",
    sum_en="Knock, knock, whooo! Something is making noise in the forest at night.",
    thumb=dict(em="🔦", t1_es="¡UUUH!", t1_en="WHOOO!", t2_es="¿QUIÉN ES?", t2_en="WHO IS IT?", chars=["ZUMBI", "TOTO"]),
    shorts=[], s=S29))

from eps_30_nuevo import S30  # noqa: E402

EPS_C.append(dict(
    n=30, slug="toto-y-el-tobogan-gigante", tes="¡El tobogán gigante!",
    ten="The Giant Slide!",
    sticker="🛝", ces="¿Me animo?", cen="Will I dare?",
    les="puedo tener miedo y animarme igual",
    manana="¡Mañana, una aventura nueva!",        # el 30 no va el capítulo 31 (es el especial del jueves)
    len="I can be scared and still try",
    dato_es="Los caracoles se pegan tan fuerte que pueden caminar por la pared.",
    dato_en="Snails stick so well that they can walk on walls.",
    fuente="",
    sum_es="¡Abrió la plaza nueva y tiene un tobogán GIGANTE! Toto dice que es el más valiente… hasta que mira para abajo. ¡Uy, uy, uy! Mientras tanto, Lolo el caracol sube «rapidísimo».",
    sum_en="The new playground has a GIANT slide!",
    thumb=dict(em="🛝", t1_es="¡QUÉ ALTO!", t1_en="SO HIGH!", t2_es="¿SE TIRA?", t2_en="WILL HE?", chars=["TOTO", "PIPO"]),
    shorts=[], s=S30))

from eps_31_nuevo import S31  # noqa: E402

EPS_C.append(dict(
    n=31, slug="se-escapo-el-ano-nuevo", tes="¡Se escapó el Año Nuevo!",
    ten="The New Year Ran Away!",
    sticker="🎆", ces="¿Me asusta el pum?", cen="Is it too loud?",
    les="si algo suena muy fuerte, me tapo las orejas y busco un abrazo",
    len="when it is too loud I cover my ears and get a hug",
    dato_es="Los colores de los fuegos artificiales salen de polvos de metales distintos.",
    dato_en="Firework colors come from different metals.",
    fuente="",
    sum_es="¡Añito, el Año Nuevo bebé, se escapó del reloj de Abu! Si no vuelve antes de las doce, el año no puede empezar. ¡Corre, ayúdanos a encontrarlo!",
    sum_en="Baby New Year ran away!",
    thumb=dict(em="🎆", t1_es="¡SE ESCAPÓ!", t1_en="IT RAN AWAY!", t2_es="¡ATRÁPALO!", t2_en="CATCH IT!", chars=["TOTO", "PIPO"]),
    shorts=[], s=S31))

from eps_32_nuevo import S32  # noqa: E402

EPS_C.append(dict(
    n=32, slug="el-bebe-t-rex-y-su-helado", tes="¡Es MI helado!",
    ten="It's MY Ice Cream!",
    sticker="🍦", ces="¿Lo comparte?", cen="Will he share?",
    les="cuando pido ayuda y comparto, todo sabe más rico",
    manana="¡Mañana, una canción nueva!",
    len="when I ask for help and share, everything tastes better",
    dato_es="El T-Rex tenía bracitos cortos, pero muy fuertes.",
    dato_en="T-Rex had short but very strong arms.",
    fuente="",
    sum_es="Rorro, el bebé T-Rex, tiene el último helado de la playa… ¡y es SUYO! Pero sus bracitos son tan cortitos que no le llegan a la boca. ¿Dejará que sus amigos lo ayuden antes de que se derrita?",
    sum_en="Baby T-Rex has the last ice cream on the beach!",
    thumb=dict(em="🍦", t1_es="¡ES MÍO!", t1_en="MINE!", t2_es="¿COMPARTE?", t2_en="SHARE?", chars=["PIPO", "TOTO"]),
    shorts=[], s=S32))

from eps_33_nuevo import S33  # noqa: E402

EPS_C.append(dict(
    n=33, sin_album=True, slug="cancion-de-la-curita", tes="¡Ay, me lastimé!",
    ten="Boo Boo Song",
    sticker="🩹", ces="¿Duele mucho?", cen="Does it hurt?",
    les="si me lastimo, pido ayuda, y un abrazo también cura",
    len="if I get hurt I ask for help, and a hug heals too",
    dato_es="La piel se arregla sola, de a poquito.",
    dato_en="Skin repairs itself.",
    fuente="",
    sum_es="Canción de la curita.",
    sum_en="Boo boo song.",
    thumb=dict(em="🩹", t1_es="¡AY!", t1_en="OUCH!", t2_es="¡CURITA!", t2_en="BAND-AID!", chars=["PIPO", "TOTO"]),
    shorts=[], s=S33))

from eps_34_nuevo import S34  # noqa: E402

EPS_C.append(dict(
    n=34, slug="los-reyes-magos-perdieron-un-regalo", tes="¡Falta un REGALO!",
    ten="A Gift Is Missing!",
    sticker="🎁", ces="¿De quién es?", cen="Whose is it?",
    les="el que siempre ayuda también merece un regalo",
    manana="¡Mañana, el camello no quiere caminar!",
    len="those who always help deserve a gift too",
    dato_es="Los camellos tienen pestañas largas que tapan la arena.",
    dato_en="Camels have long eyelashes that keep sand out.",
    fuente="",
    sum_es="¡Un remolino abrió la bolsa de los Reyes Magos y falta un regalo! La etiqueta se rompió en tres pedacitos. ¿Nos ayudas a descubrir de quién es?",
    sum_en="The Three Kings lost a gift!",
    thumb=dict(em="🎁", t1_es="¡FALTA UNO!", t1_en="ONE IS MISSING!", t2_es="¿DE QUIÉN?", t2_en="WHOSE?", chars=["PIPO", "TOTO"]),
    shorts=[], s=S34))

from eps_35_nuevo import S35  # noqa: E402

EPS_C.append(dict(
    n=35, slug="el-camello-no-quiere-caminar", tes="¡El camello NO camina!",
    ten="The Camel Won't Walk!",
    sticker="🐫", ces="¿Qué le pasa?", cen="What's wrong?",
    les="antes de enojarme, pregunto: ¿qué te pasa?",
    manana="¡Mañana, muchas canciones!",
    len="before getting angry, I ask: what's wrong?",
    dato_es="Las patas de los camellos son anchas para no hundirse en la arena.",
    dato_en="Camels have wide feet so they don't sink in sand.",
    fuente="",
    sum_es="¡Esta noche hay que repartir los regalos y Camilo, el camello de los Reyes Magos, se sentó y no quiere caminar! Lo empujan, lo jalan, lo suben a un carrito… ¿Alguien le preguntará qué le pasa?",
    sum_en="The Kings' camel won't walk!",
    thumb=dict(em="🐫", t1_es="¡NO CAMINA!", t1_en="WON'T WALK!", t2_es="¿POR QUÉ?", t2_en="WHY?", chars=["PIPO", "TOTO"]),
    shorts=[], s=S35))

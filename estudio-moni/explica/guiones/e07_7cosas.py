# Serie de historias · Episodio piloto · "7 cosas que ya no vale la pena comprar en 2027"
# Formato MANUAL v2: escena con flash-forward, promesa, 7 capítulos (mini-escena + pizarra de Moni con un número + chiste + adelanto),
# "cuándo sí conviene" y cierre que resuelve la escena inicial. Cifras verificadas con Python el 9/12/2026 (ver FUENTES).
from historia import *  # noqa: F401,F403

META = dict(
    n=107, slug="e07_7cosas", fecha="2026-12-11", hora="18:00", color=["#F5B82E", "#FFD873"],
    titulo="7 cosas que ya no vale la pena comprar en 2027",
    titulo_alt="7 cosas que ya no vale la pena comprar en 2027, explicado con monedas",
    miniatura=dict(v2=True, top="NO COMPRES", big="7 COSAS", sub="en 2027", icon="🛒"),
    tags="cosas que no vale la pena comprar, que no comprar, ahorrar dinero, garantia extendida, gimnasio, suscripciones, capsulas de cafe, agua embotellada, celular nuevo, tinta de impresora, finanzas personales, moni finanzas",
    descripcion_intro="Peso cobró el aguinaldo y se lo gastó en una tarde de ofertas. Moni hizo la cuenta: siete cosas que en 2027 ya no vale la pena comprar, cuánto te sacan por año y cuándo sí conviene.",
    playlist="Historias de Villa Moneda",
    comentario="¿Cuál de las 7 seguís comprando? Contame y te hago la cuenta del año 👇",
)
FUENTES = [
    "Garantía extendida: Consumers' Checkbook (organización de consumidores sin fines de lucro, EE.UU.): las tiendas suelen quedarse con 50 a 70 % de lo que cobran por la garantía extendida.",
    "Gimnasio: DellaVigna, S. y Malmendier, U. (2006), \"Paying Not to Go to the Gym\", American Economic Review 96(3): socios con cuota mensual de más de USD 70 fueron en promedio 4,3 veces por mes y pagaron USD 17,27 por visita, cuando existía un pase de USD 10 por visita. Cálculo propio: (17,27 − 10) × 4,3 = USD 31,26 por mes; × 12 = USD 375 por año.",
    "Suscripciones: C+R Research, encuesta a 1.000 consumidores de EE.UU. (2022), citada por CNBC: estimaban gastar USD 86 por mes y gastaban USD 219 (USD 133 más); el 42 % se olvidó de una suscripción que seguía pagando. Cálculo propio: 133 × 12 = USD 1.596 por año.",
    "Cápsulas de café: cálculo de The New York Times (2012, citado por Consumerist): el café en cápsulas sale entre USD 31 y más de USD 51 la libra; café molido de marca conocida, cerca de USD 12 la libra (TIME). Cálculo propio: 51 / 12 = 4,25 veces. Datos de 2012: los precios cambiaron, la proporción se mantiene en análisis posteriores.",
    "Agua: American Water Works Association, citada por Business Insider (2013): el agua de red cuesta cerca de USD 0,004 el galón; el agua en botellitas individuales, cerca de USD 7,50 el galón (1.875 veces más). Cálculo propio: media botellita de medio litro por día = 0,5 × 365 litros; en botellitas 7,50 / 3,785 × 182,5 = USD 362 por año; de la canilla, USD 0,19.",
    "Celular: SellCell (comparador de reventa de celulares, EE.UU.): el iPhone 15 perdió 48,2 % de su valor en los primeros 12 meses; la línea Galaxy S22, 66,7 %. Ejemplo ilustrativo: celular de USD 1.000 → pierde USD 482 en un año.",
    "Tinta: Which? (asociación de consumidores del Reino Unido, 2021): una tinta original costaba £1,78 por mililitro, más de siete veces que el champán Dom Pérignon (£0,24 por mililitro); la tinta original puede costar hasta 286 % más que la alternativa compatible.",
    "Cálculo propio del cierre: gimnasio 375 + suscripciones 1.596 + agua 362 = USD 2.333 por año (ejemplo ilustrativo; no suma todos los ítems).",
]

# ── Escena 0: flash-forward ──────────────────────────────────────────────
cap("Peso y el aguinaldo")
esc("noche", [("peso", "worried"), ("moni", "think")], rotulo="Esa misma noche", flash=True)
d("peso", "worried", "[sighs] Moni... cobré el aguinaldo hoy a la mañana. Y ya no me queda nada.", sfx="desinfla")
d("moni", "think", "¿Nada, nada? ¿Y qué compraste?")
d("peso", "shock", "¡Cosas! Siete cosas. Todas en oferta. ¡Ahorré un montón!", sticker="¡AHORRÉ!")
d("moni", "sly", "[sarcastic] Ajá. Peso, en 2027 ninguna de esas siete vale la pena. Y una te va a seguir cobrando todos los meses.", sfx="alerta")
d("peso", "shock", "[gulps] ¿Todos los meses?", sacudon=True)

esc("tienda", [("peso", "happy"), ("tag", "sly")], rotulo="Esa mañana")
d("tag", "sly", "[mischievously] Bienvenido a las Mega Ofertas, caballero. ¡Todo tiene descuento! Bueno... casi todo.")
d("peso", "happy", "[excited] ¡Vengo con el aguinaldo entero!", prop=["💵", 1500, 200], sfx="kaching")
d("tag", "happy", "[evil laugh] Qué hermosa frase.")

p("moni", "Este es Ofertín. Y hoy vamos a ver las siete cosas que te vende, cuánto te cuesta cada una por año, y cuándo sí conviene comprarlas. Porque algunas, a veces, sí.",
  tipo="lista", titulo="7 cosas que ya no vale la pena comprar", items=["Garantía extendida", "Gimnasio que no usás", "Suscripciones zombis", "Café en cápsulas", "Agua en botellita", "Celular nuevo cada año", "Tinta original"], pose="sly")
esc("tienda", [("peso", "happy"), ("tag", "sly")])
d("tag", "sly", "[whispers] Y al final, la cuenta total de todo lo que se llevó. Spoiler: duele.", sticker="SPOILER: DUELE")

# ── 1. Garantía extendida ────────────────────────────────────────────────
cap("1. La garantía extendida")
esc("tienda", [("peso", "happy"), ("tag", "sly")])
d("peso", "happy", "Me llevo este televisor.", prop=["📺", 1520, 190])
d("tag", "sly", "Excelente elección. ¿Y no le agregamos la garantía extendida? Por si se rompe. Las cosas se rompen, ¿eh? [whispers] Todo se rompe.")
d("peso", "worried", "¿Todo? ¡Bueno, sí! ¡Ponele la garantía!", sfx="kaching")
p("moni", "La garantía extendida es uno de los negocios más rentables de una tienda. Una organización de consumidores de Estados Unidos calculó que las tiendas se quedan con entre el cincuenta y el setenta por ciento de lo que cobran.",
  tipo="numero", valor=70, pre="hasta ", suf=" %", label="de la garantía extendida es ganancia de la tienda", fuente="Consumers' Checkbook (EE.UU.)")
p("moni", "O sea: de cada diez dólares que pagás por la garantía, hasta siete nunca vuelven a vos en forma de arreglo. Son ganancia.",
  tipo="calc", filas=[["Pagás por la garantía:   $10"], ["Ganancia de la tienda:   hasta $7"]], res="Arreglos:   $3", nota="por cada 10 dólares")
esc("tienda", [("peso", "worried"), ("tag", "sly")])
d("peso", "worried", "Pero si se me rompe el televisor...")
d("tag", "happy", "[laughs] Casi nunca se rompe en esos años. Por eso se la vendemos.", sticker="¡CASI NUNCA!")
p("moni", "Y la mayoría de los aparatos ya traen la garantía del fabricante, y muchas tarjetas la alargan gratis. Antes de pagarla, fijate si ya la tenés. Siguiente.", tipo="icono", emoji="🛡️", texto="Fijate si ya la tenés", sub="garantía del fabricante + la de tu tarjeta")
esc("casa", [("peso", "worried"), ("tag", "sly")])
d("peso", "worried", "Hola, ¿Ofertín? Quiero devolver la garantía.", prop=["📞", 1500, 300])
d("tag", "happy", "[laughs] Claro, caballero. Es un formulario cortito. Cuarenta páginas.", sticker="40 PÁGINAS")

# ── 2. Gimnasio ──────────────────────────────────────────────────────────
cap("2. El gimnasio que no usás")
esc("calle", [("centavito", "happy"), ("peso", "happy")])
d("centavito", "happy", "[excited] ¡Primo de Moni presente! Peso, ¿te anotás conmigo al gimnasio? ¡Cuota mensual, todo libre!")
d("peso", "happy", "¡Obvio! Este año voy todos los días. Bueno, día por medio. Bueno... los lunes.", sticker="LOS LUNES")
d("centavito", "sly", "Yo pago el año entero por adelantado, así me obligo.")
p("moni", "Hay un estudio famoso de dos economistas que miraron a miles de socios de gimnasios. Los que eligieron la cuota mensual de más de setenta dólares, fueron en promedio cuatro veces por mes.",
  tipo="numero", valor=4.3, dec=1, label="veces por mes que iban los socios con cuota mensual", fuente="DellaVigna y Malmendier, American Economic Review, 2006")
p("moni", "Así que cada visita les salía diecisiete dólares. Y el mismo gimnasio vendía el pase por visita a diez.",
  tipo="versus", a=["Pase por visita", "$10"], b2=["Con cuota mensual", "$17,27"], fuente="DellaVigna y Malmendier, 2006")
esc("calle", [("centavito", "shock"), ("peso", "shock")])
d("centavito", "shock", "¿Diecisiete dólares por visita? ¡Ni que te hicieran masajes!", sfx="boing")
p("moni", "Siete dólares de más por visita, cuatro visitas por mes, doce meses: trescientos setenta y cinco dólares por año. Pagados por ir menos de lo que uno cree.",
  tipo="calc", filas=[["$17,27 − $10 = $7,27 por visita"], ["× 4,3 visitas × 12 meses"]], res="$375 por año", nota="cálculo propio con los datos del estudio")
esc("calle", [("centavito", "worried"), ("peso", "shock")])
d("centavito", "worried", "[sighs] Yo fui dos veces. Una a anotarme y otra a buscar la campera.", sticker="2 VECES", sfx="boing")

# ── 3. Suscripciones ─────────────────────────────────────────────────────
cap("3. Las suscripciones zombis")
esc("casa", [("peso", "happy"), ("moni", "think")])
d("moni", "think", "Peso, rápido, sin pensar: ¿cuánto pagás por mes en suscripciones?")
d("peso", "happy", "Eh... ¿ochenta y pico? ¿Noventa?")
d("moni", "sly", "Bien. Ahora contá una por una.")
d("peso", "shock", "La de películas, la de series, la de música, la nube, el juego... ¿la app de meditación? [panicked] ¡Yo nunca medité!", sacudon=True, sfx="alerta")
p("moni", "Una encuesta a mil personas en Estados Unidos hizo exactamente esto. Cuando adivinaban rápido, decían ochenta y seis dólares por mes. Cuando las contaban, eran doscientos diecinueve.",
  tipo="versus", a=["Lo que creían pagar", "$86"], b2=["Lo que pagaban", "$219"], fuente="C+R Research, 2022 (EE.UU.)")
esc("casa", [("peso", "shock"), ("moni", "sly")])
d("peso", "shock", "[gulps] ¿Más del doble de lo que creían?", sacudon=True)
p("moni", "Ciento treinta y tres dólares por mes que no sabían que gastaban. Mil quinientos noventa y seis por año. Y cuatro de cada diez se habían olvidado de una suscripción que seguían pagando.",
  tipo="numero", valor=1596, pre="$", label="por año en suscripciones que no tenías en la cuenta", fuente="C+R Research, 2022 · cálculo propio")
p("moni", "Un truco: una vez por año, revisá el resumen de la tarjeta línea por línea, y dá de baja todo lo que no usaste en el último mes.", tipo="icono", emoji="🔍", texto="Una vez por año", sub="revisá el resumen línea por línea", pose="happy")
esc("casa", [("peso", "worried"), ("moni", "happy")])
d("peso", "worried", "¿Y la de meditación la puedo dar de baja?")
d("moni", "happy", "Sí. Y respirá hondo: es gratis.", sticker="GRATIS")

# ── 4. Cápsulas de café ──────────────────────────────────────────────────
cap("4. El café en cápsulas")
esc("super", [("peso", "happy"), ("tag", "sly")])
d("tag", "sly", "¡Cafetera de cápsulas a mitad de precio! Casi se la regalo.", prop=["☕️", 1520, 190])
d("peso", "happy", "¿Casi regalada? ¡Me la llevo!", sfx="kaching")
d("tag", "happy", "[mischievously] La cafetera, sí. Las cápsulas... esas no se las regalo nunca.")
p("moni", "La cafetera es el anzuelo. El negocio son las cápsulas. Cuando el New York Times hizo la cuenta, el café en cápsulas salía entre treinta y uno y más de cincuenta dólares la libra.",
  tipo="barras", unidad="dólares por libra de café", items=[["Café molido", 12], ["Cápsulas (barato)", 31], ["Cápsulas (caro)", 51]], foco=2, pre="$", fuente="The New York Times (2012) y TIME")
esc("super", [("peso", "worried"), ("tag", "sly")])
d("peso", "worried", "¿Cincuenta dólares? ¿Qué tiene adentro, oro?")
d("tag", "happy", "[whispers] Comodidad, caballero. La comodidad es carísima.")
p("moni", "El mismo café, molido, rondaba los doce. O sea, hasta cuatro veces más caro por la comodidad de apretar un botón.",
  tipo="numero", valor=4.25, dec=1, pre="×", label="más caro el café en cápsulas que el molido", fuente="cálculo propio: 51 / 12")
esc("super", [("peso", "shock"), ("tag", "sly")])
d("peso", "shock", "¿Cuatro veces? ¡Con esa plata me compro una vaca y la planto!", sticker="¿UNA VACA?")
d("tag", "sly", "[sarcastic] El café no sale de las vacas, caballero.")
p("moni", "Si ya tenés la cafetera, existen cápsulas recargables: las llenás vos con café molido, y la cuenta cambia por completo.", tipo="icono", emoji="♻️", texto="Cápsulas recargables", sub="con tu café molido", pose="happy")

# ── 5. Agua ──────────────────────────────────────────────────────────────
cap("5. El agua en botellita")
esc("calle", [("peso", "happy"), ("bottle", "sly")])
d("bottle", "sly", "[mischievously] Agua mineral, de manantial, de montaña, de... bueno, de algún lado.", prop=["🏔️", 1600, 260])
d("peso", "happy", "Me llevo una por día. ¡La salud no tiene precio!")
p("moni", "La salud no tiene precio. El agua, sí. Según la asociación de empresas de agua de Estados Unidos, el agua de la red cuesta menos de medio centavo el galón. En botellitas individuales, cerca de siete dólares y medio.",
  tipo="versus", a=["Agua de la canilla", "$0,004"], b2=["En botellitas", "$7,50"], fuente="AWWA, citada por Business Insider (2013) · por galón")
esc("calle", [("peso", "shock"), ("bottle", "worried")])
d("peso", "shock", "¿Siete dólares y medio el galón? ¡Es más cara que la nafta!", sticker="¿MÁS QUE LA NAFTA?")
p("moni", "Una botellita de medio litro por día son trescientos sesenta y dos dólares por año. La misma agua de la canilla: diecinueve centavos. Con un filtro, si no te gusta el gusto, igual ganás por goleada.",
  tipo="calc", filas=[["0,5 litros × 365 días"], ["en botellita: $1,98 el litro"]], res="$362 por año", nota="de la canilla: $0,19 por año")
esc("calle", [("peso", "shock"), ("bottle", "worried")])
d("peso", "shock", "¿Diecinueve centavos? ¡Eso lo tengo en el bolsillo!", sfx="pop")
d("bottle", "worried", "[gulps] Shh. No le cuentes a nadie.", sticker="SHH")

# ── 6. Celular ───────────────────────────────────────────────────────────
cap("6. El celular nuevo cada año")
esc("tienda", [("centavito", "happy"), ("peso", "happy"), ("phone", "sly")])
d("centavito", "happy", "[excited] ¡Salió el modelo nuevo! Tiene una cámara más. ¡Cuatro cámaras! Bueno, el mío tiene tres, pero esta es nueva.")
d("phone", "sly", "Y si me comprás hoy, entregás tu celular viejo y te doy algo por él.")
d("peso", "happy", "¡Ah, me lo canjean! Entonces sale casi gratis.")
p("moni", "No tan rápido. Un sitio de reventa de celulares midió cuánto pierden de valor los teléfonos de alta gama. Uno de los modelos más vendidos perdió casi la mitad en el primer año.",
  tipo="numero", valor=48.2, dec=1, suf=" %", label="del valor perdido en 12 meses (un celular de alta gama)", fuente="SellCell (EE.UU.)")
esc("tienda", [("centavito", "shock"), ("peso", "shock"), ("phone", "sly")])
d("centavito", "shock", "¿La mitad? ¿En un año? ¡Yo envejezco más lento!", sfx="desinfla")
p("moni", "Si pagás mil dólares, al año te dan alrededor de quinientos. Y en algunos modelos de otra marca, la caída fue de dos tercios. Cambiar todos los años es pagar la mitad del teléfono por una cámara más.",
  tipo="barras", unidad="valor perdido en el primer año, celular de $1.000", items=[["Modelo A", 482], ["Modelo B", 667]], foco=1, pre="$", fuente="SellCell · ejemplo ilustrativo")
esc("tienda", [("centavito", "worried"), ("peso", "worried"), ("phone", "sly")])
d("centavito", "worried", "[sighs] O sea que mi celular de este año vale la mitad...")
d("phone", "happy", "[laughs] ¡Pero tiene una cámara más!", sticker="+1 CÁMARA")
p("moni", "La cuenta es simple: cada año que estirás tu celular, te ahorrás la caída de ese año. Y una batería nueva sale mucho menos que un teléfono nuevo.", tipo="icono", emoji="🔋", texto="Estiralo un año más", sub="una batería nueva cuesta mucho menos", pose="happy")

# ── 7. Tinta ─────────────────────────────────────────────────────────────
cap("7. La tinta original")
esc("tienda", [("peso", "happy"), ("tag", "sly")])
d("tag", "sly", "¡Impresora a precio de costo! Se la llevo a su casa.", prop=["🖨️", 1520, 190])
d("peso", "happy", "¡Barata! ¿Y la tinta?")
d("tag", "happy", "[evil laugh] Ah, la tinta... la tinta es otra historia.", sacudon=True)
p("moni", "Una asociación de consumidores del Reino Unido comparó el precio de la tinta original por mililitro. Le ganaba por más de siete veces al champán más caro del mundo.",
  tipo="numero", valor=7.4, dec=1, pre="×", label="más cara por mililitro que el champán Dom Pérignon", fuente="Which? (Reino Unido), 2021")
esc("tienda", [("peso", "shock"), ("tag", "sly")])
d("peso", "shock", "[panicked] ¿Más que el champán? ¿Y yo qué imprimo, el título de un rey?")
p("moni", "Y encontraron que la tinta original podía costar hasta casi cuatro veces lo que cuesta la compatible. Si imprimís seguido, conviene una impresora con tanque de tinta. Si imprimís dos veces por año, conviene la fotocopiadora de la esquina.",
  tipo="versus", a=["Tinta compatible", "1×"], b2=["Tinta original", "hasta 3,9×"], fuente="Which? (Reino Unido), 2021")
esc("tienda", [("peso", "shock"), ("tag", "sly")])
d("peso", "shock", "¿Más cara que el champán? Entonces imprimo con champán.", sticker="🍾")
d("tag", "sly", "[sarcastic] No funciona así, caballero. Lo intentaron.")

# ── Cuándo sí conviene ───────────────────────────────────────────────────
cap("Cuándo sí conviene")
p("moni", "Ahora, justicia para Ofertín. Algunas de estas cosas sí convienen, en casos concretos.", tipo="titulo", kicker="Cuándo sí conviene", texto="No todo es trampa", pose="happy")
p("moni", "El gimnasio con cuota, si vas más de una vez y media por semana. Las suscripciones, si las usás todas las semanas. Un celular nuevo, cuando el viejo ya no anda, no cuando sale otro. Y la garantía extendida, en algo caro, frágil, y que la de tu tarjeta no cubre.",
  tipo="lista", titulo="Sí conviene si...", items=["Gimnasio: vas 2 o más veces por semana", "Suscripción: la usás cada semana", "Celular: el viejo ya no anda", "Garantía: caro, frágil y sin cobertura"], pose="happy")

# ── Cierre: vuelve a la noche ────────────────────────────────────────────
cap("La cuenta final")
esc("noche", [("peso", "worried"), ("moni", "think")], rotulo="Esa noche", flash=True)
d("peso", "worried", "Bueno. ¿Y cuánto me cuesta todo esto por año?")
p("moni", "Solo con tres de las siete, el gimnasio que no usás, las suscripciones olvidadas y el agua en botellita, se van más de dos mil trescientos dólares por año.",
  tipo="calc", filas=[["Gimnasio:   $375"], ["Suscripciones:   $1.596"], ["Agua en botellita:   $362"]], res="$2.333 por año", nota="ejemplo ilustrativo con los datos de cada estudio", pose="think")
esc("noche", [("peso", "shock"), ("moni", "happy")])
d("peso", "shock", "[panicked] ¡Dos mil trescientos! ¡Eso es más que el aguinaldo!", sacudon=True, sticker="$2.333", sfx="golpe")
d("moni", "happy", "Por eso la próxima vez, antes de comprar algo en oferta, preguntate cuánto te cuesta por año. No cuánto te ahorrás hoy.")
d("peso", "happy", "Tenés razón. Mañana devuelvo todo. [excited] ¡Y me compro la cafetera nueva que vi!")
d("moni", "sly", "[sighs] Peso.")
p("moni", "En el próximo episodio, Peso va al súper de Don Cobre y descubre la verdad sobre las segundas marcas. Suscribite para no perdértelo.", tipo="titulo", kicker="Próximo episodio", texto="La verdad sobre las segundas marcas", pose="wave")

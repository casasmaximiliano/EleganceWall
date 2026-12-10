# Serie de historias · Episodio 2 · "Segundas marcas que nadie compra (pero son iguales a las caras)"
# Formato MANUAL v2 + lecciones de la ronda 3 (10/12): gancho con comparación de precio en el segundo 1, nombre propio en cada
# capítulo, una cuenta por pantalla, nada de bloques técnicos largos. Cifras verificadas el 10/12/2026 (ver FUENTES).
from historia import *  # noqa: F401,F403

META = dict(
    n=108, slug="e08_segundas", fecha="2026-12-13", hora="18:00", color=["#F5B82E", "#FFD873"],
    titulo="Segundas marcas que nadie compra (pero son iguales a las caras)",
    titulo_alt="La verdad sobre las segundas marcas del súper, explicado con monedas",
    miniatura=dict(v2=True, top="LA MISMA", big="FÁBRICA", sub="mitad de precio", icon="🛒"),
    tags="segundas marcas, marcas blancas, marca propia, supermercado, ahorrar en el super, ibuprofeno generico, pilas kirkland, marca vs segunda marca, finanzas personales, moni finanzas",
    descripcion_intro="Peso llenó el changuito de marcas caras porque \"lo barato sale caro\". Moni le mostró qué segundas marcas son lo mismo con otra etiqueta, quién las fabrica, cuánto te ahorrás por año y en qué casos la marca sí vale la pena.",
    playlist="Historias de Villa Moneda",
    comentario="¿Qué producto comprás siempre de marca? Contame y vemos si vale la pena 👇",
)
FUENTES = [
    "Remedios: Bronnenberg, Dubé, Gentzkow y Shapiro, \"Do Pharmacists Buy Bayer? Informed Shoppers and the Brand Premium\" (NBER Working Paper 20295, 2014; Quarterly Journal of Economics, 2015), con datos de compras de 125.114 hogares (Nielsen Homescan, 2004-2011): los farmacéuticos compran la marca líder de analgésicos el 9 % de las veces; el consumidor promedio, el 26 %.",
    "Medicamentos de venta libre: FDA (EE.UU.), \"Generic Drugs: Questions & Answers\": el genérico aprobado tiene el mismo principio activo, la misma dosis, la misma forma y la misma vía que el de marca; pueden cambiar colorantes y sabores.",
    "Pilas: entrevista de WSB-TV Atlanta (2016) a Craig Jelinek, entonces CEO de Costco, que dijo que las pilas Kirkland Signature las fabrica Duracell (citada por Reader's Digest, BGR y otros).",
    "Cocineros: mismo estudio de Bronnenberg y otros (resumen del NBER Digest, noviembre 2014): en productos básicos de alacena, los chefs compran segunda marca cerca del 80 % de las veces; el consumidor promedio, cerca del 60 %.",
    "Quién las fabrica: Ma, Ailawadi, Martos-Partal y González-Benito, \"Dual Branding by National Brand Manufacturers\", Journal of Marketing (2023, citado por Tuck School of Business y la AMA): más del 70 % de los proveedores de marca propia de seis grandes supermercados de España también fabrican marcas conocidas.",
    "Sabor: Consumer Reports, prueba de 70 productos de marca propia: cerca de 3 de cada 4 igualaron en sabor a la marca líder y costaban entre 5 y 72 % menos por porción. En la prueba de 19 pares de 2012: 10 empates, 8 ganó la marca líder, 1 ganó la marca propia.",
    "Precio: Consumer Reports (2010): ahorro promedio de 30 % con marca propia, hasta 52 % en algunos productos.",
    "Ahorro total: Bronnenberg y otros estiman que los consumidores de EE.UU. gastan USD 196.000 millones por año en productos que tienen alternativa de marca propia, y ahorrarían cerca de USD 44.000 millones si cambiaran. Cálculo propio: 44 / 196 = 22 %. Ejemplo ilustrativo: USD 100 por semana × 22 % × 52 semanas = USD 1.167 por año.",
    "Mercado: PLMA con datos de Circana (enero 2026): las marcas propias vendieron USD 282.800 millones en EE.UU. en 2025, récord, con 21,3 % de participación en dólares.",
]

# ── Escena 0: flash-forward ──────────────────────────────────────────────
cap("Peso y el changuito de marca")
esc("noche", [("peso", "happy"), ("moni", "think")], rotulo="Esa misma noche", flash=True)
d("peso", "happy", "[excited] Moni, hoy hice la compra del mes. ¡Todo de marca! Lo barato sale caro.", prop=["🛒", 1500, 220])
d("moni", "sly", "Peso, la mitad de lo que pagaste hoy no fue comida. Fue el logo.", sfx="alerta")
d("peso", "shock", "[gulps] ¿Me cobraron el dibujito?", sacudon=True, sticker="¿EL DIBUJITO?")

esc("super", [("peso", "happy"), ("bag", "sly")], rotulo="Esa tarde")
d("bag", "sly", "[mischievously] Buenas tardes, caballero. Soy Marquín. Yo soy la marca. Brillo, comerciales, familia feliz en la mesa.")
d("peso", "happy", "¡Y el de al lado es igual pero sale la mitad!", prop=["🏷️", 1560, 230])
d("bag", "happy", "[whispers] Sí. Pero el de al lado no sale en la tele.", sticker="NO SALE EN LA TELE")
d("peso", "worried", "Uh, es verdad. ¿Y si es feo? ¿Y si me miran raro en la caja?")
d("bag", "sly", "[mischievously] Lo van a mirar, caballero. Con lástima. Llévese el mío, que tiene moñito.")
d("peso", "happy", "[excited] ¡Tiene moñito! ¡Dame tres!", sfx="kaching")

p("moni", "Este es Marquín. Y hoy vamos a ver siete segundas marcas que casi nadie compra, aunque por dentro son lo mismo. Quién las fabrica, cuánto te ahorrás por año, y las dos veces en que la marca sí vale la pena.", fin=1,
  tipo="lista", titulo="Segundas marcas que son iguales", items=["Remedios de venta libre", "Pilas", "Sal, azúcar y harina", "La fábrica de al lado", "La prueba a ciegas", "Ya no es de pobres", "La cuenta del año"], pose="sly")

# ── 1. Remedios ──────────────────────────────────────────────────────────
cap("1. El remedio para el dolor de cabeza")
esc("super", [("peso", "worried"), ("bag", "sly")])
d("peso", "worried", "[sighs] Me duele la cabeza de tanto elegir. Dame el ibuprofeno de marca, el bueno.", prop=["💊", 1520, 200])
d("bag", "sly", "Sabia decisión. El genérico... [whispers] tiene un nombre muy feo.")
p("moni", "Dos economistas miraron las compras de más de cien mil hogares. ¿Y quién compra menos el remedio de marca? Los farmacéuticos. Lo eligen nueve de cada cien veces. El resto de la gente, veintiséis.",
  tipo="versus", a=["💊 Farmacéuticos", "9 %"], b2=["🛒 Todos los demás", "26 %"], fuente="Bronnenberg y otros, Quarterly Journal of Economics, 2015 · compran la marca líder")
esc("super", [("peso", "shock"), ("bag", "worried")])
d("peso", "shock", "¿Los que saben de remedios no compran el de marca?", sacudon=True)
d("bag", "worried", "[nervously] Los farmacéuticos son gente muy rara.", sticker="GENTE RARA")
p("moni", "Porque leen la cajita. Mismo principio activo, misma dosis. Eso lo exige la ley. Lo único que puede cambiar es el color y el sabor.",
  tipo="icono", emoji="🔎", texto="Mirá el principio activo", sub="y los miligramos: si son iguales, es lo mismo", pose="happy")
esc("super", [("peso", "happy"), ("bag", "worried")])
d("peso", "happy", "O sea que el de marca es el mismo, pero con mejor peinado.", sticker="MEJOR PEINADO")
d("peso", "think", "[whispers] A ver la cajita... ibuprofeno, cuatrocientos miligramos. Y la del genérico... ibuprofeno, cuatrocientos miligramos.")
d("bag", "shock", "[panicked] ¡No lea la cajita, caballero! ¡Nadie lee la cajita!", sacudon=True, sticker="¡NO LEA!")

# ── 2. Pilas ─────────────────────────────────────────────────────────────
cap("2. Las pilas")
esc("super", [("centavito", "happy"), ("peso", "happy"), ("bag", "sly")])
d("centavito", "happy", "[excited] ¡Primo de Moni presente! Peso, llevá pilas de marca para el control. Las otras duran dos minutos.")
d("bag", "happy", "[laughs] Muy bien dicho, joven.", prop=["🔋", 1560, 230])
p("moni", "En Estados Unidos, la cadena Costco vende pilas con su propia etiqueta. En dos mil dieciséis, el jefe de la empresa contó en la tele quién se las fabrica: Duracell. Las mismas, con otra etiqueta y más baratas.",
  tipo="versus", a=["🔋 Pila de marca", "Duracell"], b2=["🔋 Pila de la cadena", "Duracell"], fuente="Craig Jelinek, CEO de Costco, entrevista en WSB-TV (2016)")
esc("super", [("centavito", "shock"), ("peso", "shock"), ("bag", "worried")])
d("centavito", "shock", "¿La misma pila? ¿Y yo pagué de más para que el control me dure igual?", sfx="boing")
d("bag", "worried", "[sighs] Shh. Eso no se cuenta delante de los clientes.", sticker="SHH")
esc("super", [("centavito", "think"), ("moni", "think")])
d("centavito", "think", "Moni, ¿entonces todas las pilas baratas son de marca por dentro?")
d("moni", "happy", "No, todas no. Este es un caso que se supo porque el jefe lo contó. La mayoría no lo cuenta. Por eso, lo que vale es probar.")

# ── 3. Sal, azúcar, harina ───────────────────────────────────────────────
cap("3. Sal, azúcar y harina")
esc("super", [("peso", "happy"), ("bag", "sly")])
d("bag", "sly", "Y para la cocina, caballero, sal premium. Cristales seleccionados. Del mar. De un mar caro.", prop=["🧂", 1540, 220])
d("peso", "happy", "¡Si es del mar caro, me la llevo!")
p("moni", "La sal es cloruro de sodio. La de marca y la del súper. El mismo estudio miró a los cocineros profesionales: en sal, azúcar, harina y esas cosas, compran segunda marca ocho de cada diez veces. El resto de la gente, seis.",
  tipo="versus", a=["👨‍🍳 Cocineros", "80 %"], b2=["🛒 Todos los demás", "60 %"], fuente="Bronnenberg y otros · resumen del NBER, 2014 · compran segunda marca en básicos")
esc("super", [("peso", "shock"), ("bag", "worried")])
d("peso", "shock", "¿Los que cocinan todo el día compran la sal más barata?")
d("bag", "worried", "[nervously] Los cocineros también son gente muy rara.", sticker="MÁS GENTE RARA")
d("bag", "sly", "[mischievously] Bueno, pero el azúcar de marca es más dulce. Seguro. Probablemente. Capaz.")
d("peso", "sly", "Marquín, el azúcar es azúcar. Hasta yo sé eso.", sticker="AZÚCAR ES AZÚCAR")

# ── 4. La fábrica de al lado ─────────────────────────────────────────────
cap("4. La fábrica de al lado")
esc("calle", [("peso", "think"), ("moni", "think")])
d("peso", "think", "Igual, Moni. La segunda marca la hace alguien desconocido, en un galpón oscuro.")
d("moni", "sly", "¿Querés saber quién la hace?")
p("moni", "Un grupo de investigadores averiguó quién le fabrica las marcas propias a seis supermercados grandes de España. Más del setenta por ciento de esos proveedores también fabrica marcas conocidas.",
  tipo="numero", valor=70, pre="más del ", suf=" %", label="de los que hacen la marca del súper también hacen marcas conocidas", fuente="Ma y otros, Journal of Marketing, 2023 (España)")
esc("calle", [("peso", "shock"), ("moni", "happy")])
d("peso", "shock", "[panicked] ¿Entonces Marquín fabrica a su propio rival?", sacudon=True, sfx="golpe")
d("moni", "happy", "A veces, sí. Les conviene: usan la misma máquina y venden por los dos lados.")
esc("super", [("peso", "sly"), ("bag", "worried")])
d("peso", "sly", "Marquín... ¿vos tenés un hermano gemelo más barato?")
d("bag", "worried", "[gulps] Yo no hablo de mi familia.", sticker="SIN COMENTARIOS")
p("moni", "Un truco: dá vuelta el paquete y buscá la letra chiquita que dice quién lo elaboró. A veces vas a encontrar un nombre muy conocido.",
  tipo="icono", emoji="🔍", texto="Leé el \"elaborado por\"", sub="en la letra chica del paquete", pose="happy")
esc("super", [("peso", "think"), ("bag", "worried")])
d("peso", "think", "[whispers] Elaborado por... a ver... no se lee. Marquín, ¿me prestás los anteojos?")
d("bag", "worried", "[nervously] No tengo. Y si tuviera, no se los presto.", sticker="NO SE LOS PRESTO")

# ── 5. La prueba a ciegas ────────────────────────────────────────────────
cap("5. La prueba a ciegas")
esc("casa", [("peso", "happy"), ("centavito", "happy")])
d("centavito", "happy", "[excited] ¡Prueba a ciegas! Peso, cerrá los ojos. ¿Cuál es la galletita cara?", prop=["🍪", 1500, 230])
d("peso", "happy", "[laughs] Fácil. Esta. Se nota la calidad.")
d("centavito", "sly", "Esa es la barata.", sticker="ERA LA BARATA", sfx="boing")
p("moni", "Una organización de consumidores de Estados Unidos hizo esto con setenta productos. Tres de cada cuatro segundas marcas empataron en sabor con la marca líder. Y costaban entre cinco y setenta y dos por ciento menos por porción.",
  tipo="numero", valor=76, suf=" %", label="de las segundas marcas probadas empató en sabor con la marca líder", fuente="Consumer Reports, prueba de 70 productos")
esc("casa", [("peso", "worried"), ("centavito", "happy")])
d("peso", "worried", "[sighs] Toda la vida pagué de más por el paquete brillante.")
d("centavito", "happy", "Tranqui. El paquete brillante quedaba lindo en la basura.", sticker="LINDO EN LA BASURA")

# ── 6. Ya no es de pobres ───────────────────────────────────────────────
cap("6. Ya no es de pobres")
esc("super", [("centavito", "worried"), ("peso", "happy")])
d("centavito", "worried", "[whispers] Peso, yo la segunda marca la escondo abajo de todo en el changuito. Que no me vean mis amigos.")
d("peso", "happy", "¿Por qué? ¿Qué tiene de malo?")
d("centavito", "worried", "Que es de gente que no tiene plata, primo.")
p("moni", "En Estados Unidos, el año pasado, las marcas propias de los supermercados vendieron un récord: casi doscientos ochenta y tres mil millones de dólares. Uno de cada cinco dólares que se gastan en el súper.",
  tipo="numero", valor=21.3, dec=1, suf=" %", label="de lo que se gasta en el súper ya es segunda marca (EE.UU., 2025, récord)", fuente="PLMA con datos de Circana, 2026")
esc("super", [("centavito", "shock"), ("peso", "happy")])
d("centavito", "shock", "¿Uno de cada cinco? ¿Y no se esconden?", sacudon=True)
d("peso", "happy", "[laughs] Centavito, el que se esconde es el que paga el doble.", sticker="EL QUE PAGA EL DOBLE")
d("centavito", "happy", "[excited] Entonces la pongo arriba de todo. ¡Que la vean!", sfx="pop")

# ── 7. La cuenta del año ─────────────────────────────────────────────────
cap("7. La cuenta del año")
esc("super", [("peso", "think"), ("moni", "think")])
d("peso", "think", "Bueno, pero son centavos. ¿Cuánto me puedo ahorrar, de verdad?")
p("moni", "La misma organización midió los precios: con la marca del súper, el ahorro promedio era de treinta por ciento. En algunos productos, más de la mitad.",
  tipo="barras", unidad="ahorro con segunda marca", items=[["Promedio", 30], ["En algunos productos", 52]], foco=1, suf=" %", fuente="Consumer Reports, 2010")
esc("super", [("peso", "shock"), ("moni", "happy")])
d("peso", "shock", "¿La mitad? ¿Y yo encima le dejaba propina al logo?", sfx="desinfla")
p("moni", "Los economistas del principio calcularon cuánto ahorraría la gente si cambiara a la segunda marca en todo lo que tiene una. Daba cerca del veintidós por ciento. Si gastás cien dólares por semana en el súper, son más de mil cien dólares por año.",
  tipo="numero", valor=1167, pre="$", label="por año, gastando $100 por semana", fuente="Bronnenberg y otros (22 % de ahorro estimado) · ejemplo ilustrativo")
esc("super", [("peso", "shock"), ("bag", "worried")])
d("peso", "shock", "[excited] ¡Mil cien dólares! ¡Eso es un televisor! ¡Sin garantía extendida!", sacudon=True, sticker="¡SIN GARANTÍA!")
d("bag", "worried", "[sighs] Ese chiste me duele.")
esc("casa", [("centavito", "think"), ("peso", "happy")])
d("centavito", "think", "Esperá que hago mi cuenta. Yo gasto la mitad que vos en el súper... me ahorro la mitad. ¡Quinientos y pico por año!")
d("peso", "happy", "[excited] ¡Centavito sabe dividir!", sticker="¡SABE DIVIDIR!")
d("centavito", "sly", "[sarcastic] Gracias, Peso. Muy amable.")

# ── Cuándo la marca sí vale la pena ──────────────────────────────────────
cap("Cuándo la marca sí vale la pena")
p("moni", "Ahora, justicia para Marquín. No todo es igual. En otra prueba de diecinueve productos, la marca líder ganó en ocho. El helado, por ejemplo. Y a veces la segunda marca ni siquiera es más barata.",
  tipo="lista", titulo="La marca sí puede valer la pena si...", items=["Lo que importa es el sabor (helado, café)", "Probaste las dos y notás la diferencia", "La segunda marca no es más barata", "Mirá el precio por kilo, no por paquete"], pose="happy")
esc("super", [("peso", "happy"), ("bag", "happy")])
d("bag", "happy", "[excited] ¡Gracias, señorita! Por fin alguien me defiende.")
d("moni", "sly", "No te emociones. Fue un empate.", sticker="EMPATE")
esc("casa", [("peso", "happy"), ("centavito", "happy")])
d("centavito", "happy", "[excited] Segunda prueba a ciegas: helado. Peso, ¿cuál es el caro?", prop=["🍦", 1500, 230])
d("peso", "happy", "Este. Seguro.")
d("centavito", "shock", "¡Era el caro! ¡Le acertaste!", sticker="¡LE ACERTÓ!", sfx="ding")
d("peso", "sly", "[laughs] Es que en el helado no se jode.")

# ── Cierre: vuelve a la noche ────────────────────────────────────────────
cap("La compra del mes que viene")
esc("noche", [("peso", "think"), ("moni", "happy")], rotulo="Esa noche", flash=True)
d("peso", "think", "Entonces el mes que viene compro remedios, pilas, sal, azúcar y harina de segunda marca. Y el helado, de marca.")
d("moni", "happy", "Y lo que no sepas, lo probás una vez. Si no notás la diferencia, la diferencia la tenés en el bolsillo.")
p("moni", "Tres reglas para la próxima compra. En remedios, mirá el principio activo y la dosis. En lo básico, como sal, azúcar o harina, andá directo a la más barata. Y en todo lo demás, probá una vez la segunda marca, y decidí con la lengua, no con el logo.",
  tipo="lista", titulo="La regla de Moni", items=["Remedios: principio activo y dosis", "Básicos: la más barata", "Lo demás: probá una vez", "Decidí con la lengua, no con el logo"], pose="happy")
esc("noche", [("peso", "think"), ("moni", "happy")])
d("peso", "happy", "[excited] ¡Y con lo que me ahorre, me compro el changuito de marca!", sticker="🛒")
d("moni", "sly", "[sighs] Peso.")
p("moni", "En el próximo episodio, a Centavito le ofrecen un negocio que no puede fallar. Spoiler: falla. Cómo funciona realmente una estafa piramidal. Suscribite para no perdértelo.", tipo="titulo", kicker="Próximo episodio", texto="La estafa piramidal, explicada", pose="wave")

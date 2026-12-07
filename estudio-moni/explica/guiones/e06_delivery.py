# Video largo explicativo · Delivery: cuánto gastás por año en pedir por app (miércoles 9/12/2026, 18:00)
# Tema ganador en Shorts: "Pagué $14 por una hamburguesa de $7" (55 % se quedaron), "Delivery me costó $2.340 este año" (44 %).
# Promesa: al final vas a saber cuánto te cuesta de verdad cada pedido, los 7 cobros que lo inflan y cuánto suma en un año.
# Cifras verificadas con Python el 7/12/2026 (ver FUENTES).
META = dict(
    n=106, slug="delivery", fecha="2026-12-09", hora="18:00", color=["#E5384F", "#FF8A5B"],
    titulo="Delivery: cuánto gastás por año en pedir por app (y cuánto se queda la app)",
    titulo_alt="7 cobros del delivery que pagás sin darte cuenta",
    miniatura=dict(top="DELIVERY", big="+80 %", sub="", puntos=[], icon="🛵"),
    tags="delivery, cuanto cuesta el delivery, apps de delivery, pedir comida por app, comisiones delivery, gastos hormiga, ahorrar dinero, finanzas personales, como ahorrar, delivery vs retirar, educacion financiera, moni finanzas",
    descripcion_intro="¿Cuánto te cuesta de verdad pedir comida por app? En este video desarmamos un pedido: los 7 cobros que lo inflan, cuánto se queda la app, cuánto suma en un año y 5 formas de seguir pidiendo sin pagar de más.",
    short=(0, 2), playlist="Lo que cuesta de verdad",
    comentario="¿Cuántas veces por semana pedís delivery? Contame y te hago la cuenta del año 👇",
    cta="Video completo en el canal 👆",
)
FUENTES = [
    "LendingTree, \"The Price of Lazy: Nearly 4 in 10 Americans Get Delivery Weekly — and It's Costing Them Nearly 80% More Than Pickup\" (octubre de 2025): comida de 5 cadenas grandes en las 10 áreas metropolitanas más grandes de EE.UU.; el delivery costó en promedio 79,5 % (USD 9,30) más que retirar en el local; Atlanta 92,2 %, Houston 67,0 %; 279,9 % (USD 15,48) más que una comida congelada parecida y 601,7 % (USD 17,98) más que cocinarla en casa. Encuesta a 2.000 consumidores (QuestionPro, 2 al 4/9/2025): 38 % pide delivery todas las semanas.",
    "Gordon Haskett Research Advisors, informe de primavera 2023 (citado por QSR Magazine y Food On Demand): 23 de 25 cadenas tenían precios más altos en las apps de delivery; el recargo promedio fue de cerca del 20 % sobre el precio del local y de 26 % en comida rápida. Edición 2020: McDonald's 19,6 % y Starbucks 20,3 % más caros por app.",
    "DoorDash, Merchant Fees & Pricing (EE.UU., consultado el 7/12/2026): comisión al restaurante de 15 % (Basic), 25 % (Plus) o 30 % (Premier) en pedidos con envío y 6 % en pedidos para retirar.",
    "Cálculos propios: si el delivery cuesta USD 9,30 más y eso es 79,5 %, retirar cuesta 9,30 / 0,795 = USD 11,70 y el delivery USD 21,00. Por año: 9,30 × 52 = USD 483,60 (1 pedido por semana); × 104 = USD 967,20 (2); × 156 = USD 1.450,80 (3). Contra cocinar: 17,98 × 52 = USD 934,96.",
    "Cálculos propios: para que el restaurante cobre USD 20 limpios con 15 % de comisión necesita poner USD 23,53 (+17,6 %); con 25 %, USD 26,67 (+33,3 %); con 30 %, USD 28,57 (+42,9 %).",
    "Cálculos propios: el tiempo. 9,30 / 0,5 h = USD 18,60 por hora; 9,30 / (10/60) h = USD 55,80 por hora. Comida en casa: 21,00 − 17,98 = USD 3,02; 21,00 / 3,02 = 6,95 ≈ 7 comidas.",
    "Ejemplo ilustrativo (cálculos propios): reparto de la pizza con 30 % de comisión: app 12 × 0,30 = USD 3,60 + servicio 1,80 = USD 5,40; restaurante 12 − 3,60 = USD 8,40. Pizza de USD 10 en el local; en la app +20 % = USD 12; envío USD 3; cargo de servicio 15 % = USD 1,80; propina USD 2. Total USD 18,80 (+88 %). Suscripción de envíos de USD 10 por mes contra envíos de USD 3: conviene desde 4 pedidos por mes.",
]
B = []
def cap(t): B.append(dict(cap=t))
def b(voz, **vis): B.append(dict(voz=voz, vis=vis))

cap("El mismo pedido")
b("La misma comida, del mismo local, el mismo día. Si la vas a buscar, pagás once dólares con setenta. Si la pedís por app, veintiuno.", tipo="versus", a=["Retirar en el local", "$11,70"], b2=["Pedir por app", "$21"], fuente="LendingTree, 2025 (EE.UU.)")
b("No es un caso raro. Un estudio comparó cinco cadenas de comida en las diez ciudades más grandes de Estados Unidos: pedir por app costó, en promedio, casi ochenta por ciento más que ir a buscarlo.", tipo="numero", valor=79.5, dec=1, pre="+", suf=" %", label="cuesta el delivery contra retirar", fuente="LendingTree, 2025 (EE.UU.)")
b("Y casi cuatro de cada diez personas piden delivery todas las semanas. En este video vamos a desarmar un pedido cobro por cobro, ver cuánto se queda la app, hacer la cuenta del año, y ver cómo seguir pidiendo sin pagar de más.", tipo="lista", titulo="Lo que vas a saber", items=["Los 7 cobros de un pedido", "Cuánto se queda la app", "Cuánto suma en un año", "5 formas de pagar menos"])

cap("Una pizza de $10")
b("Arranquemos con un ejemplo. Una pizza que en el local cuesta diez dólares. La pedís por app, y al final pagás casi diecinueve. ¿Dónde se fueron los otros nueve?", tipo="versus", a=["En el local", "$10"], b2=["Por app", "$18,80"], fuente="ejemplo ilustrativo")
b("Se fueron en siete cobros. Algunos los ves, y otros están escondidos en el precio. Vamos uno por uno.", tipo="moni", pose="think", texto="7 cobros en un solo pedido", sub="algunos no los ves", otro="bag_sly")

cap("Cobro 1: el menú más caro")
b("El primero no aparece en ningún lado: el menú de la app es más caro que el del local. La misma pizza que en el mostrador vale diez, en la app vale doce.", tipo="versus", a=["Menú del local", "$10"], b2=["Menú de la app", "$12"], fuente="ejemplo ilustrativo")
b("Una consultora revisó veinticinco cadenas grandes: veintitrés cobraban más caro en las apps. En promedio, un veinte por ciento más. Y en comida rápida, un veintiséis.", tipo="barras", unidad="cuánto más caro está el menú en la app", items=[["Promedio", 20], ["Comida rápida", 26]], foco=1, suf=" %")
b("Lo importante es esto: ese recargo lo pagás antes de ver cualquier cargo. Por eso cuando comparás, no alcanza con mirar el envío.", tipo="titulo", kicker="COBRO 1", texto="El menú inflado", marca="+20 % antes de empezar")

cap("Por qué el menú es más caro")
b("¿Y por qué el restaurante sube los precios? Porque la app le cobra una comisión por cada pedido.", tipo="pregunta", texto="¿Por qué sube el menú?", sub="la app le cobra al restaurante")
b("En la app de delivery más grande de Estados Unidos, el restaurante paga entre quince y treinta por ciento de cada pedido con envío. Si el cliente lo pasa a buscar, solo seis.", tipo="barras", unidad="comisión que paga el restaurante por pedido", items=[["Retiro", 6], ["Plan básico", 15], ["Plan medio", 25], ["Plan alto", 30]], foco=3, suf=" %", fuente="DoorDash, 2026 (EE.UU.)")
b("Hacé la cuenta del lado del restaurante. Para quedarse con veinte dólares limpios con una comisión del treinta por ciento, tiene que cobrar veintiocho con cincuenta y siete. Casi cuarenta y tres por ciento más.", tipo="calc", filas=[["Quiere cobrar: $20", ""], ["Comisión: 30 %", ""], ["$20 ÷ 0,70", ""]], res="$28,57 en la app", nota="cálculo propio")
b("Por eso, cuando ves el menú más caro, no es que el local sea malo. Te está pasando a vos una parte de lo que le cobra la app.", tipo="moni", pose="angry", texto="La comisión la terminás pagando vos", sub="dentro del precio", otro="tag_sly")

cap("Cobros 2, 3 y 4")
b("El cobro número dos es el que todos conocen: el envío. En nuestro ejemplo, tres dólares.", tipo="calc", filas=[["Pizza en la app: $12", ""], ["Envío: $3", ""]], res="$15", nota="ejemplo ilustrativo")
b("El tres es el cargo de servicio. Es un porcentaje del pedido que se queda la app, aparte del envío. Si es del quince por ciento, son un dólar con ochenta más.", tipo="calc", filas=[["Pizza en la app: $12", ""], ["Envío: $3", ""], ["Servicio 15 %: $1,80", ""]], res="$16,80", nota="ejemplo ilustrativo")
b("Y el cuatro es el cargo por pedido chico. Si no llegás a un mínimo, te cobran un extra. Es el mismo truco del envío gratis: te empuja a pedir más para no pagarlo.", tipo="titulo", kicker="COBRO 4", texto="Cargo por pedido chico", marca="te empuja a pedir más")

cap("Cobros 5, 6 y 7")
b("El cinco aparece cuando más ganas tenés de pedir: llueve, es viernes a la noche o hay un partido. Hay mucha demanda, y el envío sube.", tipo="icono", emoji="🌧️", texto="Tarifa por demanda", sub="llueve, viernes, partido: sube el envío")
b("El seis es la propina para el repartidor. Es justa: es la persona que maneja bajo la lluvia. Pero es parte del costo real del pedido, y hay que contarla. En el ejemplo, dos dólares.", tipo="calc", filas=[["Pizza en la app: $12", ""], ["Envío: $3", ""], ["Servicio: $1,80", ""], ["Propina: $2", ""]], res="$18,80", nota="ejemplo ilustrativo")
b("Y el siete es el que más cuesta: el pedido que no ibas a hacer. Con la app en el celular, pedir está a dos toques. Y lo fácil se repite.", tipo="moni", pose="worried", texto="Cobro 7: el pedido de más", sub="lo fácil se repite", otro="phone_sly")
b("Sumá todo: la pizza de diez terminó costando dieciocho con ochenta. Ochenta y ocho por ciento más. Muy parecido a lo que midió el estudio.", tipo="lista", titulo="Los 7 cobros", items=["Menú inflado", "Envío", "Cargo de servicio", "Pedido chico", "Tarifa por demanda", "Propina", "El pedido de más"])

cap("¿Quién se queda tu plata?")
b("Ahora, la pregunta del título: de esos dieciocho con ochenta, ¿cuánto se queda cada uno? Sigamos el ejemplo, con una comisión del treinta por ciento.", tipo="pregunta", texto="¿Quién se queda tu plata?", sub="los $18,80, repartidos")
b("De los doce dólares de la pizza, la app se queda con el treinta por ciento: tres con sesenta. Al restaurante le quedan ocho con cuarenta.", tipo="calc", filas=[["Pizza en la app: $12", ""], ["Comisión 30 %: $3,60", ""]], res="Al local le quedan $8,40", nota="ejemplo ilustrativo")
b("Fijate lo raro: el restaurante cobra menos que si vendía la pizza en el mostrador a diez. Subió el precio, y aun así gana menos por pizza.", tipo="versus", a=["Venta en el mostrador", "$10"], b2=["Venta por la app", "$8,40"], fuente="ejemplo ilustrativo")
b("A eso, la app le suma el cargo de servicio: uno con ochenta más. Solo entre comisión y servicio, se queda con cinco dólares con cuarenta de tu pedido, antes de contar su parte del envío.", tipo="calc", filas=[["Comisión: $3,60", ""], ["Cargo de servicio: $1,80", ""]], res="La app: $5,40 o más", nota="ejemplo ilustrativo")
b("Y el repartidor, que es el que hace el trabajo más duro, se lleva la propina y una parte del envío. El reparto exacto cambia según la app y el país, pero la foto es esta: el que menos cocina, más se queda.", tipo="lista", titulo="Tus $18,80, repartidos", items=["Restaurante: $8,40", "App: $5,40 o más", "Repartidor: propina + parte del envío"])

cap("¿Cuánto vale tu tiempo?")
b("Ahora seamos justos con el delivery. Ir a buscar la comida también cuesta: tiempo, viaje y ganas. ¿Cuánto vale eso?", tipo="moni", pose="think", texto="¿Y mi tiempo no vale?", sub="hagamos la cuenta", otro="bag_sly")
b("Si ir y volver del local te lleva media hora, y el delivery cuesta nueve con treinta más, estás pagando dieciocho dólares con sesenta por hora para no ir.", tipo="calc", filas=[["$9,30 de más", ""], ["30 minutos que te ahorrás", ""]], res="$18,60 por hora", nota="cálculo propio")
b("Si tu hora de trabajo vale más que eso, y en esa media hora hacés algo que te importa, el delivery puede tener sentido. Si esa media hora la pasás mirando el celular mientras esperás, no tanto.", tipo="versus", a=["Tu hora vale más que $18,60", "puede convenir"], b2=["Esperás mirando el celular", "no conviene"])
b("Y si el local queda a cinco minutos, la cuenta cambia mucho: son más de cincuenta dólares por hora para no caminar diez minutos.", tipo="titulo", kicker="SI QUEDA CERCA", texto="+$50 por hora", marca="para no caminar 10 minutos")

cap("Delivery, congelado o cocinar")
b("Y si lo comparamos con otras opciones, la diferencia crece. El mismo estudio midió cuánto más cuesta el delivery contra tres alternativas.", tipo="titulo", kicker="LA COMPARACIÓN", texto="¿Contra qué lo comparás?", marca="tres alternativas")
b("Contra ir a buscar la misma comida, nueve con treinta más. Contra una comida congelada parecida del súper, quince con cuarenta y ocho más. Y contra cocinar algo parecido en casa, diecisiete con noventa y ocho más por pedido.", tipo="barras", unidad="cuánto más cuesta el delivery, por pedido", items=[["Retirar", 9.30], ["Congelado", 15.48], ["Cocinar", 17.98]], foco=2, pre="$", fuente="LendingTree, 2025 (EE.UU.)")
b("Dicho de otra forma: lo que pagás por un delivery alcanza para casi siete comidas cocinadas en casa. No hace falta cocinar siempre. Con reemplazar un pedido por semana, ya se nota.", tipo="moni", pose="happy", texto="1 delivery ≈ 7 comidas en casa", sub="con cambiar uno por semana, se nota", otro="bag_worried")

cap("La cuenta del año")
b("Ahora, la cuenta que importa. Según el estudio, cada pedido sale nueve dólares con treinta más que ir a buscarlo.", tipo="numero", valor=9.30, dec=2, pre="$", suf="", label="de más por pedido, contra retirar", fuente="LendingTree, 2025")
b("Si pedís una vez por semana, son cuatrocientos ochenta y tres dólares por año. Dos veces por semana, novecientos sesenta y siete. Y tres veces, mil cuatrocientos cincuenta.", tipo="barras", unidad="lo que pagás de más por año, contra retirar", items=[["1 por semana", 484], ["2 por semana", 967], ["3 por semana", 1451]], foco=2, pre="$")
b("Y eso contra ir a buscar la misma comida. Contra cocinar en casa algo parecido, el mismo estudio midió casi dieciocho dólares de diferencia por pedido. Una vez por semana, novecientos treinta y cinco dólares al año.", tipo="calc", filas=[["$17,98 × 52 semanas", ""]], res="$935 por año", nota="LendingTree, 2025 + cálculo propio")
b("Novecientos treinta y cinco dólares. Es un viaje, un celular nuevo, o un fondo de emergencia armado en un año.", tipo="moni", pose="shock", texto="$935 por año", sub="pidiendo una vez por semana", otro="bag_worried")

cap("Hacé tu cuenta")
b("Hacé tu cuenta: cuántas veces por semana pedís, por nueve con treinta, por cincuenta y dos. Ese es el precio de no ir a buscarlo.", tipo="moni", pose="think", texto="pedidos por semana × $9,30 × 52", sub="hacé tu cuenta y contame 👇")
b("Y no es para dejar de pedir. Hay noches en que pedir vale cada centavo. La idea es que lo elijas sabiendo cuánto cuesta, no por costumbre.", tipo="titulo", kicker="LA IDEA", texto="Pedí sabiendo cuánto cuesta", marca="no por costumbre")

cap("5 formas de pagar menos")
b("Entonces, cinco formas de seguir pidiendo, pero pagando menos.", tipo="lista", titulo="5 formas de pagar menos", items=["Retiralo vos", "", "", "", ""])
b("Uno: si el local queda cerca, usá la app para pedir y pasalo a buscar. Te ahorrás envío, servicio y propina. Y como el restaurante paga mucho menos comisión, a veces el precio también baja.", tipo="lista", titulo="5 formas de pagar menos", items=["Retiralo vos", "", "", "", ""])
b("Dos: pedí directo al local, por teléfono o por su página. Muchos tienen su propio envío y precios de mostrador.", tipo="lista", titulo="5 formas de pagar menos", items=["Retiralo vos", "Pedí directo al local", "", "", ""])
b("Tres: compará el precio final, con todo sumado, no el precio del plato. Mirá el total antes de confirmar.", tipo="lista", titulo="5 formas de pagar menos", items=["Retiralo vos", "Pedí directo al local", "Mirá el total, no el plato", "", ""])
b("Cuatro: evitá las horas pico y los días de lluvia, cuando el envío sube. Y si pedís en grupo, juntá todo en un solo pedido: un envío en vez de tres.", tipo="lista", titulo="5 formas de pagar menos", items=["Retiralo vos", "Pedí directo al local", "Mirá el total, no el plato", "Juntá pedidos, evitá la hora pico", ""])
b("Y cinco: la suscripción de envíos solo conviene si pedís mucho. Si cuesta diez por mes y el envío sale tres, empieza a convenir desde cuatro pedidos por mes. Con menos, estás pagando de más.", tipo="lista", titulo="5 formas de pagar menos", items=["Retiralo vos", "Pedí directo al local", "Mirá el total, no el plato", "Juntá pedidos, evitá la hora pico", "Suscripción solo si pedís mucho"])

cap("Cierre")
b("El delivery no es el enemigo. El problema es no ver los siete cobros que hay entre el mostrador y tu puerta.", tipo="moni", pose="wave", texto="Ahora ya los ves", sub="los 7 cobros del delivery", otro="bag_sly")
b("Contame: ¿cuántas veces por semana pedís delivery? Dejámelo en los comentarios y te hago la cuenta del año.", tipo="pregunta", texto="¿Cuántas veces por semana pedís?", sub="te hago la cuenta del año 👇")

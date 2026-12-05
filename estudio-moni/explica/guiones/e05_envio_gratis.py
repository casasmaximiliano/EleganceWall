# Video largo explicativo · Envío gratis: cuánto te cuesta de verdad comprar online (domingo 6/12/2026, 18:00)
# Extiende el Short más visto del canal ("Gasté $20 más para ahorrarme $5 de envío", 62,8 % se quedó a mirar).
# Promesa: al final vas a saber cuánto te cuesta por año el "envío gratis" y cómo frenarlo.
META = dict(
    n=105, slug="envio_gratis", fecha="2026-12-06", hora="18:00", color=["#F5B82E", "#FFD873"],
    titulo="Envío gratis: cuánto te cuesta de verdad comprar online",
    titulo_alt="4 reglas para que el envío gratis no te cueste $360 al año",
    miniatura=dict(top="ENVÍO", big="¿GRATIS?", sub="", puntos=[], icon="📦"),
    tags="envio gratis, envío gratis conviene, compras online, comprar online, ahorrar dinero, gastos hormiga, finanzas personales, como ahorrar, compras por impulso, monto minimo envio gratis, educacion financiera, moni finanzas",
    descripcion_intro="¿Alguna vez agregaste algo al carrito solo para no pagar el envío? En este video hacemos la cuenta de cuánto te cuesta por año el \"envío gratis\", por qué la palabra gratis nos hace decidir mal y las 4 reglas para que no te vuelva a pasar.",
    short=(0, 2), short_titulo="Gasté $20 más para no pagar $5 de envío 📦",
    comentario="¿Qué fue lo último que agregaste al carrito solo para llegar al envío gratis? 👇",
    cta="¿Cuánto te cuesta a vos? Video completo en el canal 👆",
)
FUENTES = [
    "Shampanier, Mazar y Ariely, \"Zero as a Special Price: The True Value of Free Products\", Marketing Science 26(6), 2007: cuando un producto pasa a costar cero, mucha más gente lo elige, aunque la diferencia de precio con la otra opción sea la misma.",
    "YouGov, Delivery & Returns Report 2025 (EE.UU., más de 1.200 compradores online, febrero-marzo 2025): el 67 % dice que termina comprando más cosas para llegar al envío gratis (comunicado del 6/5/2025).",
    "FedEx, Ecommerce Merchant Report 2024: el 81 % de los compradores agrega productos al carrito para evitar el costo de envío cuando hay un monto mínimo.",
    "Baymard Institute, encuesta de febrero de 2024 (EE.UU.): el 48 % de quienes abandonaron una compra online lo hizo porque los costos extra (envío, impuestos, cargos) eran muy altos.",
    "Blake, Moshary, Sweeney y Tadelis, \"Price Salience and Product Choice\", Marketing Science, 2021 (experimento con millones de usuarios de StubHub): quienes vieron los cargos recién al pagar gastaron cerca de 21 % más y tuvieron 14 % más probabilidad de comprar (Berkeley Haas, 9/2/2021).",
    "FTC, Rule on Unfair or Deceptive Fees (Federal Register, 10/1/2025; vigente desde mayo de 2025): en EE.UU., la venta de entradas y alojamientos cortos debe mostrar el precio total con todos los cargos obligatorios.",
    "Ejemplos ilustrativos (cálculos propios): Sofía (10 − 4) × 12 = USD 72; Martín (20 − 5) × 24 = USD 360; Lucía (12 − 3) × 52 = USD 468. Cupón de USD 10 en compras desde 60: 60 − 10 = 50 contra 40 que ibas a gastar = USD 10 más. 3 × 2 con unidades de USD 8: 16 contra 8 = USD 8 más.",
    "Ejemplos ilustrativos (cálculos propios): carrito de USD 45, envío de USD 5, envío gratis desde USD 50; agregar USD 20 para ahorrar 5 = USD 15 de más. 15 × 2 compras por mes × 12 = USD 360 por año; × 5 = USD 1.800. Suscripción de envíos de USD 10 por mes con envíos de USD 5: se paga sola desde 2 pedidos por mes.",
]
B = []
def cap(t): B.append(dict(cap=t))
def b(voz, **vis): B.append(dict(voz=voz, vis=vis))

cap("Gratis")
b("Gastaste veinte dólares más… para no pagar cinco de envío. Y saliste contento, porque el envío fue gratis.", tipo="versus", a=["Pagar el envío", "$5"], b2=["Llegar al mínimo", "+$20"], fuente="ejemplo ilustrativo")
b("Si te pasó, no sos el único: en una encuesta en Estados Unidos, dos de cada tres compradores online dijeron que terminan comprando de más solo para llegar al envío gratis.", tipo="numero", valor=67, pre="", suf=" %", label="compra de más para llegar al envío gratis", fuente="YouGov, 2025 (EE.UU.)")
b("En este video vamos a hacer la cuenta de cuánto te cuesta eso en un año, por qué la palabra gratis nos hace decidir tan mal, y cuatro reglas para que no te vuelva a pasar.", tipo="lista", titulo="Lo que vas a saber", items=["Cuánto te cuesta por año", "Por qué “gratis” te engaña", "Cuándo sí conviene", "4 reglas para frenarlo"])

cap("El carrito de $45")
b("Arranquemos con un carrito normal. Tenés cosas por cuarenta y cinco dólares. El envío cuesta cinco. Pero la tienda te avisa: envío gratis desde cincuenta.", tipo="calc", filas=[["Carrito: $45", ""], ["Envío: $5", ""], ["Envío gratis desde: $50", ""]], res="Te faltan $5", nota="ejemplo ilustrativo")
b("Y ahí aparece el cartelito: te faltan cinco dólares para el envío gratis. Parece un regalo. En realidad es una pregunta: ¿cuánto más estás dispuesto a gastar?", tipo="moni", pose="think", texto="“Te faltan $5 para el envío gratis”", sub="¿regalo… o anzuelo?", otro="cart_sly")
b("Opción uno: pagás el envío. Total, cincuenta dólares, y te llevás exactamente lo que fuiste a buscar.", tipo="numero", valor=50, pre="$", suf="", label="opción 1: pagás el envío")
b("Opción dos: buscás algo para llegar al mínimo. Pero casi nunca encontrás algo de cinco justos. Terminás agregando algo de veinte.", tipo="numero", valor=65, pre="$", suf="", label="opción 2: agregás algo de $20")
b("Pagaste quince dólares más que en la opción uno. Ahorraste cinco de envío y gastaste veinte en algo que no estaba en tu lista.", tipo="calc", filas=[["Opción 2: $65", ""], ["Opción 1: $50", ""]], res="+$15 de más", nota="la diferencia que no ves")
b("Ojo: si eso que agregaste lo ibas a comprar igual, no perdiste nada. El problema es cuando lo agregás solo para llegar al número.", tipo="titulo", kicker="LA PREGUNTA CLAVE", texto="¿Lo ibas a comprar igual?", marca="si no, es plata perdida")

cap("La cuenta del año")
b("Ahora multiplicá. Si te pasa dos veces por mes, son treinta dólares por mes que se van en cosas que no ibas a comprar.", tipo="calc", filas=[["$15 × 2 compras por mes", ""]], res="$30 por mes", nota="ejemplo ilustrativo")
b("En un año, trescientos sesenta dólares.", tipo="numero", valor=360, pre="$", suf="", label="por año, solo por “llegar al mínimo”")
b("Y en cinco años, mil ochocientos. Sin contar que esas cosas ocupan lugar, se rompen o terminan en un cajón.", tipo="barras", unidad="lo que se va por llegar al envío gratis", items=[["1 mes", 30], ["1 año", 360], ["5 años", 1800]], foco=2)
b("Mil ochocientos dólares… por no pagar envíos de cinco. Es el truco perfecto: nunca sentís que gastaste de más, porque cada vez fueron solo veinte.", tipo="moni", pose="shock", texto="$1.800 en 5 años", sub="por no pagar envíos de $5", otro="cart_worried")

cap("Hacé tu cuenta")
b("Pero la cuenta cambia según cómo compres vos. Así que hagámosla con tres personas distintas, y al final te dejo la fórmula para que hagas la tuya.", tipo="titulo", kicker="AHORA VOS", texto="Hacé tu propia cuenta", marca="con tres ejemplos")
b("Sofía compra online una vez por mes. Cada vez, agrega algo de diez dólares para no pagar cuatro de envío. Pierde seis por compra: setenta y dos dólares por año.", tipo="calc", filas=[["($10 − $4) × 12 compras", ""]], res="Sofía: $72 por año", nota="ejemplo ilustrativo")
b("Martín, el del carrito de cuarenta y cinco, compra dos veces por mes y agrega veinte para ahorrar cinco. Trescientos sesenta por año.", tipo="calc", filas=[["($20 − $5) × 24 compras", ""]], res="Martín: $360 por año", nota="ejemplo ilustrativo")
b("Y Lucía hace el súper online todas las semanas. Para no pagar tres de envío, siempre suma algo de doce que no estaba en la lista. Cuatrocientos sesenta y ocho dólares por año.", tipo="calc", filas=[["($12 − $3) × 52 compras", ""]], res="Lucía: $468 por año", nota="ejemplo ilustrativo")
b("Fijate que Lucía es la que menos pierde por compra, nueve dólares, y la que más pierde en el año. Lo chiquito y frecuente es lo que más suma.", tipo="barras", unidad="lo que pierde cada uno por año", items=[["Sofía (1 por mes)", 72], ["Martín (2 por mes)", 360], ["Lucía (1 por semana)", 468]], foco=2)
b("La fórmula es esta: lo que agregás de más, menos el envío que te ahorraste, por la cantidad de compras del año. Hacela con tus números y contame cuánto te dio.", tipo="moni", pose="think", texto="(lo que agregás − el envío) × compras por año", sub="hacé tu cuenta y contame 👇")

cap("Por qué gratis te engaña")
b("¿Por qué caemos? Porque el cero no es un precio más. Para el cerebro, gratis es otra categoría.", tipo="titulo", kicker="EL EFECTO", texto="Precio cero", marca="el cerebro lo trata distinto")
b("Tres investigadores lo probaron con chocolates. Ofrecieron dos: uno barato, de marca común, y una trufa fina, más cara.", tipo="versus", a=["Chocolate común", "1 centavo"], b2=["Trufa fina", "14 centavos"], fuente="Shampanier, Mazar y Ariely, 2007")
b("Después bajaron los dos precios lo mismo: un centavo. El común quedó gratis, y la trufa a trece centavos. La diferencia entre los dos era exactamente la misma.", tipo="versus", a=["Chocolate común", "GRATIS"], b2=["Trufa fina", "13 centavos"], fuente="Shampanier, Mazar y Ariely, 2007")
b("Si fuéramos calculadoras, nadie cambiaría de opinión. Pero cuando uno pasó a ser gratis, muchísima más gente lo eligió, y la trufa se quedó sola.", tipo="titulo", kicker="RESULTADO", texto="Ganó el gratis", marca="aunque la diferencia era igual")
b("Con el envío pasa lo mismo. Pagar cinco de envío duele. Gastar veinte en un producto, no tanto. Y por eso preferimos lo segundo, aunque sea peor negocio.", tipo="versus", a=["Pagar $5 de envío", "duele"], b2=["Gastar $20 en algo", "no duele"])

cap("Las tiendas lo saben")
b("Y las tiendas lo saben. No ponen el mínimo para envío gratis por casualidad: lo ponen un poco arriba de lo que la gente suele gastar.", tipo="moni", pose="angry", texto="El mínimo no es casualidad", sub="está un poco arriba de lo que solés gastar", otro="tag_sly")
b("Funciona. Según un informe de FedEx, ocho de cada diez compradores agregan productos al carrito para no pagar el envío cuando hay un monto mínimo.", tipo="numero", valor=81, pre="", suf=" %", label="agrega productos para no pagar el envío", fuente="FedEx, 2024")
b("Y del otro lado, el envío es justo lo que más nos frena. Casi la mitad de los que abandonan una compra online lo hacen porque los costos extra, como el envío, eran muy altos.", tipo="numero", valor=48, pre="", suf=" %", label="abandonó la compra por costos extra", fuente="Baymard Institute, 2024 (EE.UU.)")
b("O sea: el envío pago espanta, y el envío gratis te hace gastar más. Por eso las tiendas prefieren darte el envío gratis… con un mínimo.", tipo="lista", titulo="La jugada de la tienda", items=["El envío pago espanta", "El gratis atrae", "El mínimo sube el ticket"])

cap("El mismo truco en todos lados")
b("Y este truco no es solo del envío. Una vez que lo ves, aparece en todos lados con otro disfraz.", tipo="moni", pose="shock", texto="El mismo truco, otro disfraz", otro="tag_worried")
b("El cupón: diez dólares de descuento en compras desde sesenta. Si ibas a gastar cuarenta, para usarlo tenés que llegar a sesenta. Pagás cincuenta en vez de cuarenta. El descuento te hizo gastar diez más.", tipo="calc", filas=[["Ibas a gastar: $40", ""], ["Para usar el cupón: $60 − $10 = $50", ""]], res="+$10 por el “descuento”", nota="ejemplo ilustrativo")
b("El tres por dos: necesitabas uno de ocho dólares y te llevás tres pagando dieciséis. Si los otros dos no los ibas a usar, el ahorro fue un gasto.", tipo="versus", a=["Lo que necesitabas", "1 × $8"], b2=["Con el 3 × 2", "$16"], fuente="ejemplo ilustrativo")
b("Y el combo: por un dólar más te lo agrandan. Siempre es la misma jugada: hacerte sentir que perdés si no gastás un poco más.", tipo="lista", titulo="El mismo truco", items=["Envío gratis desde $50", "$10 off desde $60", "Llevá 3, pagá 2", "Agrandalo por $1"])

cap("El precio que aparece al final")
b("Hay otra versión, más escondida: el precio que crece al final. Ves cuarenta dólares, y cuando vas a pagar aparecen el envío, el cargo de servicio y otros cargos.", tipo="versus", a=["Precio del cartel", "$40"], b2=["Precio al pagar", "$49"], fuente="ejemplo ilustrativo")
b("Un experimento enorme con millones de usuarios de una página de entradas lo midió. A la mitad le mostraron el precio total desde el principio. A la otra mitad, los cargos recién al pagar.", tipo="titulo", kicker="EL EXPERIMENTO", texto="Cargos al final", marca="millones de usuarios")
b("Los que vieron los cargos al final gastaron cerca de un veintiuno por ciento más. Ya estaban decididos, y les costaba volver atrás a comparar.", tipo="numero", valor=21, pre="+", suf=" %", label="gastaron los que vieron los cargos al final", fuente="Blake, Moshary, Sweeney y Tadelis, 2021")
b("Tanto funciona que en Estados Unidos, desde mayo de 2025, una regla obliga a mostrar el precio total desde el principio en entradas y alojamientos. En las compras online de todos los días, todavía depende de vos.", tipo="icono", emoji="🧾", texto="Mirá el precio final", sub="antes de decidir, no después")

cap("Gratis no existe")
b("Y hay algo más: el envío nunca es gratis. Alguien maneja la moto, alguien paga la nafta, alguien arma la caja.", tipo="icono", emoji="🛵", texto="Alguien lo paga", sub="el envío siempre cuesta")
b("Lo paga el vendedor, que lo saca de su ganancia. Lo paga la plataforma, que lo cobra en comisiones. O lo pagás vos, metido en el precio del producto.", tipo="lista", titulo="¿Quién paga el envío gratis?", items=["El vendedor, con su ganancia", "La plataforma, con comisiones", "Vos, dentro del precio"])
b("Por eso conviene comparar el precio final, con envío incluido, y no el cartel. A veces el producto con envío pago, sumado, sale más barato que el de envío gratis.", tipo="versus", a=["$30 + envío gratis", "$30"], b2=["$24 + $5 de envío", "$29"], fuente="ejemplo ilustrativo")

cap("Cuándo sí conviene")
b("Ahora, no todo es trampa. Hay veces en que llegar al envío gratis sí conviene.", tipo="moni", pose="happy", texto="A veces sí conviene", sub="y es fácil saber cuándo")
b("Primero: cuando lo que agregás lo ibas a comprar igual en las próximas semanas. Cosas que se gastan: pasta de dientes, jabón, comida que no vence.", tipo="lista", titulo="Sí conviene si…", items=["Lo ibas a comprar igual", "Es algo que se gasta", "Cuesta menos que el envío"])
b("Segundo: cuando lo que te falta es menos que el envío. Si te faltan tres dólares y el envío cuesta cinco, agregar algo útil de tres te ahorra dos.", tipo="calc", filas=[["Te falta: $3", ""], ["Envío: $5", ""]], res="Ahorrás $2", nota="solo si eso de $3 te sirve")
b("Y tercero: retiro en un punto. Muchas tiendas tienen retiro gratis en un local o en un punto de entrega. Tardás un poco más, pero no pagás envío ni sumás nada.", tipo="icono", emoji="📍", texto="Retiro en un punto", sub="sin envío y sin mínimo")

cap("Las suscripciones de envío")
b("¿Y las suscripciones que te dan envío gratis todo el mes? Ahí la cuenta es simple: cuántos pedidos hacés por mes.", tipo="pregunta", texto="¿Te conviene la suscripción de envíos?", sub="depende de cuántos pedidos hacés")
b("Imaginá una suscripción de diez dólares por mes, y envíos que normalmente cuestan cinco. Con dos pedidos por mes, quedás hecho. Con tres o más, ganás.", tipo="barras", unidad="lo que pagarías de envío en un mes (envíos de $5)", items=[["1 pedido", 5], ["2 pedidos", 10], ["3 pedidos", 15], ["4 pedidos", 20]], foco=1)
b("Pero si pedís una vez por mes, estás pagando diez por algo que te costaba cinco. Son sesenta dólares por año de diferencia.", tipo="calc", filas=[["Suscripción: $10 × 12 = $120", ""], ["Envíos pagos: $5 × 12 = $60", ""]], res="$60 de más por año", nota="ejemplo ilustrativo")
b("Y cuidado con lo otro: cuando el envío ya está pago, es más fácil pedir cosas chiquitas que no necesitás. La suscripción te tiene que ahorrar, no darte excusas.", tipo="moni", pose="worried", texto="¿Te ahorra… o te da excusas?", otro="phone_sly")

cap("Tus 4 reglas")
b("Entonces, para que el envío gratis no te cueste trescientos sesenta dólares por año, cuatro reglas.", tipo="numero", valor=360, pre="$", suf="", label="lo que podés frenar este año")
b("Regla uno: antes de agregar algo para llegar al mínimo, preguntate si lo ibas a comprar igual. Si la respuesta es no, pagá el envío.", tipo="lista", titulo="Tus 4 reglas", items=["¿Lo ibas a comprar igual?", "", "", ""])
b("Regla dos: si te falta menos que el envío, agregá algo que se gaste. Si te falta más, pagá el envío.", tipo="lista", titulo="Tus 4 reglas", items=["¿Lo ibas a comprar igual?", "¿Falta menos que el envío?", "", ""])
b("Regla tres: compará el precio final con envío, no el cartel. Y buscá el retiro en un punto.", tipo="lista", titulo="Tus 4 reglas", items=["¿Lo ibas a comprar igual?", "¿Falta menos que el envío?", "Precio final, no el cartel", ""])
b("Y regla cuatro: juntá las compras. Anotá lo que necesitás en una lista y hacé un solo pedido por semana o cada quince días. Así llegás al mínimo con cosas que sí querías.", tipo="lista", titulo="Tus 4 reglas", items=["¿Lo ibas a comprar igual?", "¿Falta menos que el envío?", "Precio final, no el cartel", "Juntá las compras"])

cap("Cierre")
b("El envío gratis no es el enemigo. El enemigo es comprar algo que no querías para sentir que ganaste.", tipo="moni", pose="wave", texto="Pagá el envío sin culpa", sub="si lo otro era algo que no querías", otro="cart_worried")
b("Ahora contame: ¿qué fue lo último que agregaste al carrito solo para llegar al envío gratis? Te leo en los comentarios.", tipo="pregunta", texto="¿Qué agregaste vos?", sub="te leo en los comentarios 👇")

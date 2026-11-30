# Video largo explicativo (sin personajes) · GTA VI: la plata detrás del lanzamiento más grande de la historia.
# Cada número está verificado en FUENTES (y calculado en Python antes de escribirlo).
META = dict(
    n=101, slug="gta6", fecha="2026-11-30", hora="18:00",
    titulo="GTA VI hizo $3.790 millones en un día: ¿a dónde va esa plata?",
    miniatura=dict(top="GTA VI", big="$3.790 M", sub="EN 1 SOLO DÍA", puntos=["$44.000 por segundo", "×3 Avengers Endgame", "¿Cuánto le queda a Rockstar?"], icon="🎮"),
    tags="gta 6, gta vi, gta 6 ventas, gta 6 precio, rockstar, take-two, cuánto ganó gta 6, videojuegos, finanzas, moni finanzas",
    descripcion_intro="GTA VI vendió 3.790 millones de dólares en su primer día, según Take-Two. Pero no toda esa plata es de Rockstar. En este video: el récord en números, cuántas copias son, a dónde va cada dólar, lo que nadie sabe del costo y un cálculo que te sirve a vos.",
    short=(0, 6), comentario="¿Lo compraste o lo vas a esperar en oferta? Te leo 👇",  # beats que se usan para el Short extra en vertical
)
FUENTES = [
    "Take-Two Interactive, comunicado del 20/11/2026: USD 3.790 M en ventas minoristas el primer día (estimación de la empresa, hasta el cierre del 19/11) y 32,5 M de unidades vendidas antes del lanzamiento.",
    "Precio: edición estándar USD 79,99 y Ultimate USD 99,99 (anuncio de Take-Two; cobertura de TechRadar y Complex).",
    "GTA V (2013): más de USD 800 M el primer día y USD 1.000 M en tres días (comunicados de Take-Two, septiembre de 2013; GameSpot).",
    "GTA V: más de 230 M de unidades colocadas; la saga, casi 475 M (Take-Two, resultados del primer trimestre fiscal 2027, agosto de 2026).",
    "Avengers: Endgame, estreno mundial de abril de 2019: USD 1.209 M (The Hollywood Reporter).",
    "Alinea Analytics, 27/11/2026: estimación de 53 M de copias y unos USD 4.700 M en la primera semana (estimación de un analista, no dato oficial).",
    "Fecha de salida: 19/11/2026, después de más de un retraso (Take-Two).",
    "Comisión habitual de las tiendas digitales de consola: 30 % (cobertura de Microsoft y Sony; puede variar por acuerdo).",
    "GTA Online: la compra de dinero virtual con dinero real (Shark Cards) es un modelo público de Rockstar.",
    "Forbes, deportistas mejor pagados 2026: Messi USD 140 M. INDEC, censo 2022: unos 46 M de habitantes en la Argentina.",
    "Cálculos propios: 3.790 M / 24 = 158 M por hora; 79,99 × 30 % = 24; 5 × 52 = 260; 800 × 30 % = 240; 80 / 240 = 1/3; 3.790 M / 86.400 s = USD 43.866 por segundo; 3.790 / 1.209 = 3,1; 3.790 / 800 = 4,7; 3.790 M / 79,99 = 47 M de copias si todas fueran estándar; 80 / 100 h = 0,80 por hora; 0,80 / 2 = 0,40; 10 / 2 h = 5 por hora (ejemplos ilustrativos).",
]
# vis: tipo de pantalla. titulo · numero · barras · calc · lista · versus · linea · pregunta · fuente
B = []
def cap(t): B.append(dict(cap=t))
def b(voz, **vis): B.append(dict(voz=voz, vis=vis))

cap("El récord")
b("Tres mil setecientos noventa millones de dólares. En un solo día.", tipo="numero", valor=3790, pre="$", suf=" M", label="en el primer día de GTA VI", fuente="Take-Two, 20/11/2026")
b("Es lo que vendió GTA seis el diecinueve de noviembre, según Take-Two, la empresa dueña de Rockstar.", tipo="titulo", kicker="19 DE NOVIEMBRE DE 2026", texto="GTA VI sale a la venta", marca="récord de cualquier estreno")
b("Pero ojo: esa plata no es toda de Rockstar. Quedate hasta el final, porque te muestro a dónde va cada dólar, y un cálculo que te sirve a vos aunque nunca hayas jugado.", tipo="pregunta", texto="¿A dónde va cada dólar?", sub="y un cálculo que te sirve a vos")
b("Arranquemos por dimensionar el número. Tres mil setecientos noventa millones en veinticuatro horas.", tipo="calc", filas=[["$3.790.000.000", ""], ["÷ 86.400 segundos", ""]], res="≈ $43.866 por segundo")
b("Son casi cuarenta y cuatro mil dólares por segundo. En lo que tardás en decir \"GTA seis\", entran decenas de miles.", tipo="numero", valor=43866, pre="$", suf="", label="por segundo, durante 24 horas", fuente="cálculo propio")
b("Y en una hora, ciento cincuenta y ocho millones. Más de lo que ganó Messi en todo un año, según Forbes: ciento cuarenta millones.", tipo="barras", unidad="millones de USD", items=[["Messi en un año (Forbes 2026)", 140], ["GTA VI en una hora", 158]], foco=1, fuente="Forbes 2026 · cálculo propio")
b("Para comparar: Avengers Endgame, la película que rompió todos los récords, hizo mil doscientos nueve millones en todo su fin de semana de estreno, en el mundo entero.", tipo="barras", unidad="millones de USD", items=[["Avengers: Endgame (fin de semana)", 1209], ["GTA VI (un día)", 3790]], foco=1, fuente="The Hollywood Reporter · Take-Two")
b("GTA seis hizo más del triple. En un día, contra un fin de semana.", tipo="titulo", kicker="UN DÍA CONTRA UN FIN DE SEMANA", texto="×3,1", marca="más que Endgame")
b("Y contra su propio hermano mayor: GTA cinco, en 2013, vendió ochocientos millones el primer día. Ya era un récord.", tipo="barras", unidad="millones de USD el primer día", items=[["GTA V (2013)", 800], ["GTA VI (2026)", 3790]], foco=1, fuente="Take-Two, 2013 y 2026")
b("Y en tres días ya había llegado a los mil millones. En ese momento, nada en el entretenimiento había llegado tan rápido a esa cifra.", tipo="numero", valor=1000, pre="$", suf=" M", label="GTA V en sus primeros 3 días (2013)", fuente="Take-Two, 2013")
b("GTA seis lo multiplicó casi por cinco. Trece años después, el mismo nombre vende casi cinco veces más.", tipo="titulo", kicker="13 AÑOS DESPUÉS", texto="×4,7", marca="el primer día")

cap("¿Cuántas copias son?")
b("Ahora, ¿cuántos juegos son? La edición estándar cuesta setenta y nueve con noventa y nueve dólares. La más completa, noventa y nueve con noventa y nueve.", tipo="versus", a=["Estándar", "$79,99"], b2=["Ultimate", "$99,99"], fuente="Take-Two")
b("Si todo hubiera sido la edición estándar, tres mil setecientos noventa millones serían unas cuarenta y siete millones de copias. En un día.", tipo="calc", filas=[["$3.790 M", ""], ["÷ $79,99", ""]], res="≈ 47 millones de copias", nota="si todas fueran la estándar")
b("Para que te des una idea: la Argentina tiene unos cuarenta y seis millones de habitantes. Es como si casi todo el país hubiera comprado una copia el mismo día.", tipo="versus", a=["Copias (si todas estándar)", "≈ 47 M"], b2=["Habitantes de Argentina", "≈ 46 M"], fuente="INDEC, censo 2022 · cálculo propio")
b("Y antes de salir ya había vendido treinta y dos millones y medio. Gente que pagó meses antes de poder jugar.", tipo="numero", valor=32.5, pre="", suf=" M", dec=1, label="copias vendidas antes del lanzamiento", fuente="Take-Two")
b("Eso tiene nombre: preventa. Para la empresa es oro, porque cobra antes de entregar. Es como si te pagaran el sueldo de todo el año en enero.", tipo="lista", titulo="La preventa", items=["Cobran antes de entregar", "Saben cuánto van a vender", "Vos pagás y esperás"])
b("¿Y para vos? Pagar por adelantado tiene un costo que no se ve. Este juego se retrasó más de una vez, y la plata de las preventas quedó esperando, sin que el comprador pudiera usarla para otra cosa.", tipo="lista", titulo="Pagar por adelantado", items=["Tu plata queda inmovilizada", "Si se retrasa, esperás más", "La empresa ya cobró"])
b("Antes de pagar algo por adelantado, preguntate: ¿qué gano yo con pagar hoy? Si la respuesta es nada, esa plata está mejor en tu bolsillo hasta el día que lo necesites.", tipo="pregunta", texto="¿Qué gano con pagar hoy?", sub="si es nada, esperá")
b("Una consultora, Alinea Analytics, estimó que en la primera semana se vendieron unas cincuenta y tres millones de copias, por unos cuatro mil setecientos millones.", tipo="numero", valor=53, pre="", suf=" M", label="copias en la primera semana (estimación)", fuente="Alinea Analytics, 27/11/2026 · no es dato oficial")
b("Ojo con esto: es una estimación de un analista, no un dato de la empresa. Cuando veas un número viral, fijate siempre quién lo dice.", tipo="titulo", kicker="REGLA DE ORO", texto="¿Quién lo dice?", marca="oficial ≠ estimación")

cap("¿A dónde va cada dólar?")
b("Acá viene la parte que casi nadie explica. Esos tres mil setecientos noventa millones son ventas minoristas: lo que pagó la gente en la caja.", tipo="titulo", kicker="VENTAS MINORISTAS", texto="Lo que pagó la gente", marca="no lo que cobra Rockstar")
b("De cada juego vendido en una tienda de consola digital, la tienda se queda una comisión. La habitual es de un treinta por ciento.", tipo="barras", unidad="de cada $79,99 en una tienda digital (ejemplo)", items=[["Comisión de la tienda (30 %)", 24], ["Para la empresa del juego", 56]], foco=0, fuente="comisión habitual de las tiendas de consola")
b("Si lo compraste en una tienda física, el negocio y el distribuidor también se llevan su parte. Y en muchos países, una porción se va en impuestos.", tipo="lista", titulo="Antes de llegar a Rockstar", items=["Tienda o plataforma", "Distribuidor", "Impuestos"])
b("Hagamos la cuenta con una sola copia digital de setenta y nueve con noventa y nueve. Si la tienda se queda el treinta por ciento, son unos veinticuatro dólares.", tipo="calc", filas=[["$79,99", ""], ["× 30 % de comisión", ""]], res="≈ $24 para la tienda", nota="ejemplo con la comisión habitual")
b("Quedan unos cincuenta y seis para la empresa del juego. Y con esa plata todavía tiene que pagar sueldos, publicidad, servidores y todo lo que gastó durante años.", tipo="lista", titulo="De esos $56 salen", items=["Sueldos de años de trabajo", "Publicidad mundial", "Servidores del modo online", "Y recién ahí, la ganancia"])
b("Fijate también en la palabra que usa el comunicado: ventas minoristas. Es el número más grande que se puede mostrar, porque es lo que pagó el público, antes de que cada uno se lleve su parte.", tipo="titulo", kicker="LEER LA LETRA CHICA", texto="El número más grande", marca="no siempre es el que importa")
b("Por eso, cuando Take-Two presente sus resultados, el número va a ser más chico. No es que vendieron menos: es que una cosa son las ventas, y otra lo que entra a la empresa.", tipo="versus", a=["Ventas", "lo que pagó la gente"], b2=["Ingresos", "lo que cobra la empresa"], fuente="")
b("Esto te pasa a vos también. Una cosa es tu sueldo bruto, y otra lo que te llega a la cuenta después de descuentos. Las empresas tienen lo mismo, pero con más ceros.", tipo="versus", a=["Bruto", "lo que figura"], b2=["Neto", "lo que te queda"], fuente="")

cap("Lo que nadie sabe")
b("¿Y cuánto costó hacer el juego? Vas a ver cifras de mil o de dos mil millones dando vueltas por internet.", tipo="pregunta", texto="¿Cuánto costó hacerlo?", sub="las cifras que circulan")
b("La verdad: Rockstar nunca publicó cuánto gastó. Todas esas cifras son estimaciones, y muchas no dicen de dónde salen.", tipo="titulo", kicker="DATO OFICIAL", texto="No existe", marca="todo lo demás es estimación")
b("Lo que sí sabemos es que se anunció años antes de salir, y que su salida se retrasó más de una vez.", tipo="linea", puntos=[["Anuncio", "tráiler"], ["Retrasos", "más de uno"], ["19/11/2026", "salida"]], foco=2)
b("Y que, aunque hubiera costado dos mil millones, con lo que vendió el primer día ya lo habría cubierto. Esa es la apuesta de un éxito así.", tipo="titulo", kicker="LA APUESTA", texto="Años de gasto", marca="y se recupera en días")

cap("El negocio que dura años")
b("Pero el verdadero negocio no es el primer día. Mirá lo que pasó con GTA cinco.", tipo="pregunta", texto="¿Y después del primer día?", sub="el caso de GTA V")
b("Salió en 2013 y trece años después sigue vendiendo. Ya colocó más de doscientas treinta millones de copias.", tipo="numero", valor=230, pre="+", suf=" M", label="copias de GTA V desde 2013", fuente="Take-Two, agosto de 2026")
b("Y la saga completa llega a casi cuatrocientos setenta y cinco millones. Es como un activo que rinde todos los años, sin tener que hacerlo de nuevo.", tipo="barras", unidad="millones de copias", items=[["GTA V", 230], ["Toda la saga GTA", 475]], foco=1, fuente="Take-Two, agosto de 2026")
b("Y hay otra máquina de hacer plata: el modo online. Ahí la gente compra dinero virtual del juego, pagando con plata real.", tipo="titulo", kicker="EL MODO ONLINE", texto="Plata real", marca="por dinero de mentira")
b("Parecen compras chiquitas. Pero cinco dólares por semana, en un año, son doscientos sesenta dólares. Más de tres juegos nuevos.", tipo="calc", filas=[["$5 por semana", ""], ["× 52 semanas", ""]], res="$260 por año", nota="ejemplo ilustrativo")
b("Es el mismo truco del cafecito o de las suscripciones: el gasto chico que se repite es el que más se lleva, porque no lo sentís.", tipo="lista", titulo="Gastos chicos que se repiten", items=["Compras dentro de juegos", "Suscripciones", "El cafecito de todos los días", "Envíos a domicilio"])
b("Esa es la lección más grande del video: lo que se construye una vez y sigue rindiendo vale mucho más que lo que se cobra una sola vez.", tipo="titulo", kicker="LA LECCIÓN", texto="Construir una vez", marca="cobrar muchas veces")

cap("Un cálculo para vos")
b("Ahora, la parte que te sirve a vos. ¿Ochenta dólares por un juego es caro?", tipo="pregunta", texto="¿$80 es caro?", sub="depende de cuántas horas lo uses")
b("Depende de cuántas horas lo uses. Si le metés cien horas, te sale ochenta centavos por hora de diversión.", tipo="calc", filas=[["$80", ""], ["÷ 100 horas", ""]], res="$0,80 por hora", nota="ejemplo ilustrativo")
b("Una entrada de cine de diez dólares por una película de dos horas te sale cinco dólares por hora. Más de seis veces más caro por hora.", tipo="barras", unidad="dólares por hora (ejemplo)", items=[["Juego de $80 · 100 h", 0.8], ["Cine de $10 · 2 h", 5]], foco=0, fuente="ejemplo ilustrativo")
b("Y si en tu casa lo juegan dos personas, la cuenta se parte al medio: cuarenta centavos por hora para cada uno.", tipo="calc", filas=[["$0,80 por hora", ""], ["÷ 2 personas", ""]], res="$0,40 por hora cada uno", nota="ejemplo ilustrativo")
b("Pero si lo comprás y lo jugás cinco horas, te salió dieciséis dólares por hora. El precio no te dice si algo es caro: te lo dice cuánto lo usás.", tipo="calc", filas=[["$80", ""], ["÷ 5 horas", ""]], res="$16 por hora", nota="el mismo juego, poco uso")
b("Otra cuenta: ¿cuánto te cuesta la ansiedad? Si esperás unos meses y el juego baja, por ejemplo, a sesenta dólares, te ahorrás veinte. Ese es el precio de jugarlo el primer día.", tipo="versus", a=["Día 1", "$80"], b2=["Esperando (ejemplo)", "$60"], fuente="ejemplo ilustrativo")
b("Y una más, para ponerlo en tu presupuesto. Con un ingreso de ochocientos dólares y un treinta por ciento para gustos, tenés doscientos cuarenta por mes. El juego se lleva un tercio.", tipo="calc", filas=[["$800 × 30 % = $240 para gustos", ""], ["$80 ÷ $240", ""]], res="1/3 de tus gustos del mes", nota="ejemplo ilustrativo")
b("No está mal comprarlo. Lo que está mal es comprarlo sin saber cuánto de tu mes se lleva.", tipo="titulo", kicker="LA CLAVE", texto="Saber cuánto se lleva", marca="antes de comprar")
b("Y la trampa clásica: la edición de veinte dólares más. Antes de pagarla, preguntate si vas a usar lo que trae de más. Si no, son veinte dólares que se van sin que te des cuenta.", tipo="versus", a=["Estándar", "$79,99"], b2=["+$20", "¿lo vas a usar?"], fuente="")
b("Esa regla sirve para todo: suscripciones, el gimnasio, el celular. Dividí lo que pagás por lo que lo usás, y vas a ver qué te conviene de verdad.", tipo="lista", titulo="La regla del costo por uso", items=["Suscripciones", "Gimnasio", "Celular", "Cualquier compra grande"])

cap("Resumen")
b("Y algo más que muestra este lanzamiento: el poder de una marca. El mismo nombre, después de trece años, vende casi cinco veces más en su primer día. La gente no compró solo un juego: compró la confianza en lo que ya conocía.", tipo="titulo", kicker="EL PODER DE UNA MARCA", texto="Confianza", marca="se paga en ventas")
b("Resumen: GTA seis vendió tres mil setecientos noventa millones en un día, más del triple que Endgame en su fin de semana.", tipo="lista", titulo="En 30 segundos", items=["$3.790 M en un día", "×3,1 Endgame", "Ventas ≠ lo que cobra la empresa", "El costo real no es oficial", "Lo que se usa mucho sale barato"])
b("Esa plata no es toda de Rockstar: ventas no es lo mismo que ingresos. El costo de hacerlo no es oficial. Y para vos, la cuenta que importa es cuánto pagás por hora de uso.", tipo="titulo", kicker="PARA LLEVARTE", texto="Costo ÷ uso", marca="la cuenta que importa")
b("Y la próxima vez que veas un número gigante en las noticias, hacete tres preguntas: ¿quién lo dice?, ¿es venta o es ganancia?, ¿y cuánto de eso llega de verdad a alguien?", tipo="lista", titulo="Tres preguntas ante un número viral", items=["¿Quién lo dice?", "¿Es venta o es ganancia?", "¿Cuánto llega de verdad?"])
b("Contame en los comentarios: ¿lo compraste o lo vas a esperar en oferta? ¿Y cuántas horas pensás meterle? Si te sirvió, suscribite: acá contamos la plata detrás de todo.", tipo="pregunta", texto="¿Lo compraste?", sub="contame en los comentarios")

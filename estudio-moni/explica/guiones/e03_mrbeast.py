# Video largo explicativo · MrBeast: el negocio detrás de los videos (martes 1/12/2026, 18:00).
META = dict(
    n=103, slug="mrbeast", fecha="2026-12-01", hora="18:00", color=["#3FB6F2", "#9BDDFF"],
    titulo="MrBeast pierde plata con sus videos… y su empresa vale $5.200 millones",
    miniatura=dict(top="MRBEAST", big="−$110 M", sub="Y VALE $5.200 M", puntos=["$3-4 M por cada video", "Los chocolates sí ganan", "¿Cómo puede ser?"], icon="🍫"),
    tags="mrbeast, mr beast, feastables, cuanto gana mrbeast, beast industries, youtube, negocios, finanzas, moni finanzas",
    descripcion_intro="MrBeast gasta millones en cada video y su empresa perdió más de 110 millones en 2024. Aun así, los inversores la valúan en unos 5.200 millones. Cómo funciona el negocio, qué parte gana plata y qué podés aprender vos.",
    short=(0, 6), short_titulo="MrBeast pierde plata con sus videos… y vale $5.200 millones 🍫",
    comentario="Si tuvieras 500 millones de seguidores, ¿qué venderías? 👇",
)
FUENTES = [
    "vidIQ, 13/11/2026: 526 M de suscriptores. Blog oficial de YouTube, junio de 2026: primer creador individual en llegar a 500 M.",
    "Forbes Top Creators 2026: MrBeast, unos USD 300 M de ingresos estimados (brutos).",
    "Bloomberg (2025, según Fortune y AOL): gasta entre USD 3 y 4 M por video; Beast Industries perdió más de USD 110 M en 2024; el negocio de medios pierde plata; Feastables vendió unos USD 250 M en 2024 con más de USD 20 M de ganancia.",
    "Ronda de inversión de septiembre de 2025 liderada por Alpha Wave Global: valuación de unos USD 5.200 M (cobertura de prensa; la empresa no cotiza en bolsa).",
    "YouTube, Programa de Socios: el creador recibe el 55 % de los ingresos netos de los anuncios en videos largos.",
    "Biografías publicadas (Wikipedia, Biography.com): abrió el canal en 2012 a los 13 años como MrBeast6000; primeros videos de juegos y estimaciones de la riqueza de otros youtubers; \"Conté hasta 100.000\" se publicó el 8/1/2017 (unas 40 horas de grabación).",
    "Cálculos propios: 2017 − 2012 = 5 años; 150 / 800 = 18,75 % (ejemplo); ejemplo de 100 M de vistas a USD 5 por mil = 500.000 (números supuestos); 520 M / 10 % = 5.200 M (ejemplo de valuación); 300 M / 365 = 822.000 por día; 20 / 250 = 8 % de margen; ejemplos ilustrativos marcados como tales.",
]
B = []
def cap(t): B.append(dict(cap=t))
def b(voz, **vis): B.append(dict(voz=voz, vis=vis))

cap("El negocio raro")
b("Gasta hasta cuatro millones de dólares en un solo video. Su empresa perdió más de ciento diez millones en un año. Y aun así, vale cinco mil doscientos millones.", tipo="numero", valor=5200, pre="$", suf=" M", label="lo que valuaron los inversores la empresa de MrBeast", fuente="ronda de inversión de 2025")
b("Es MrBeast, el youtuber más grande del mundo. Y su negocio no funciona como pensás.", tipo="icono", emoji="🎥", texto="MrBeast", sub="el canal más grande de YouTube")
b("Quedate hasta el final, porque te muestro qué parte de su empresa gana plata de verdad, y una idea que podés copiar aunque no tengas ni un seguidor.", tipo="pregunta", texto="¿Qué parte gana plata?", sub="y qué podés copiar vos")

b("En este video vamos por partes: cuánto gana, cuánto gasta, qué negocio le deja plata de verdad, por qué vale tanto, y qué podés aplicar en tu vida.", tipo="lista", titulo="Lo que vas a ver", items=["Cuánto gana", "Cuánto gasta", "Qué negocio gana plata", "Por qué vale tanto", "Qué podés copiar"])

cap("El canal más grande")
b("Arranquemos por el tamaño. MrBeast tiene unos quinientos veintiséis millones de suscriptores.", tipo="numero", valor=526, pre="", suf=" M", label="suscriptores (noviembre de 2026)", fuente="vidIQ, 13/11/2026")
b("En junio de este año fue el primer creador individual en pasar los quinientos millones. Ninguna persona había llegado ahí.", tipo="titulo", kicker="JUNIO DE 2026", texto="500 millones", marca="primer creador individual")
b("Para comparar: el segundo canal más grande del mundo es una discográfica de la India, con unos trescientos dieciséis millones. MrBeast le saca más de doscientos.", tipo="barras", unidad="millones de suscriptores", items=[["T-Series (discográfica)", 316], ["MrBeast (una persona)", 526]], foco=1, fuente="Soundstripe, octubre de 2026 · vidIQ")
b("Y según Forbes, en el último año generó unos trescientos millones de dólares. Lo mismo que Cristiano Ronaldo, el deportista mejor pago.", tipo="numero", valor=300, pre="$", suf=" M", label="ingresos estimados en un año", fuente="Forbes Top Creators 2026")
b("Son unos ochocientos veintidós mil dólares por día. Hasta acá, parece el negocio perfecto.", tipo="calc", filas=[["$300.000.000", ""], ["÷ 365 días", ""]], res="≈ $822.000 por día", nota="ingreso, no ganancia")

cap("Cómo empezó")
b("Pero no siempre fue así. Jimmy Donaldson, el nombre real de MrBeast, abrió su canal en 2012, con trece años.", tipo="linea", puntos=[["2012", "abre el canal, a los 13"], ["2017", "primer video viral"], ["2026", "526 M de suscriptores"]], foco=0)
b("Y un dato curioso: entre sus primeros videos había juegos y estimaciones de cuánta plata ganaban otros youtubers. Algo parecido a lo que hacemos acá.", tipo="icono", emoji="🧮", texto="Calculaba la plata de otros", sub="sus primeros videos")
b("Durante años casi nadie lo miraba. El primer video que explotó llegó recién en enero de 2017: se filmó contando hasta cien mil. Le llevó unas cuarenta horas.", tipo="numero", valor=100000, pre="", suf="", label="contó en voz alta en su primer video viral (2017)", fuente="biografías publicadas · Wikipedia")
b("Cinco años de subir videos antes del primero que funcionó. Esa parte de la historia casi nunca se cuenta.", tipo="calc", filas=[["2017", ""], ["− 2012", ""]], res="5 años hasta el primer viral", nota="la parte que no se ve")
b("Y desde ese video, en vez de guardarse la plata, la empezó a meter en videos cada vez más grandes. Ahí arranca el negocio raro.", tipo="titulo", kicker="DESDE 2017", texto="Todo a los videos", marca="videos cada vez más grandes")

cap("El video que pierde plata")
b("Pero acá viene lo raro. Según Bloomberg, cada video le cuesta entre tres y cuatro millones de dólares.", tipo="numero", valor=4, pre="$3-", suf=" M", label="lo que cuesta cada video", fuente="Bloomberg, 2025")
b("Premios gigantes, construcciones, viajes, cientos de personas trabajando. Y con lo que paga YouTube por los anuncios, muchos videos no se pagan solos.", tipo="lista", titulo="En qué se va la plata", items=["Premios millonarios", "Construcciones y escenarios", "Equipos enormes", "Viajes y logística"])
b("Por eso, según los documentos que vio Bloomberg, el negocio de los videos pierde plata. Y la empresa completa perdió más de ciento diez millones en 2024.", tipo="numero", valor=110, pre="−$", suf=" M", label="pérdida de la empresa en 2024", fuente="Bloomberg, 2025")
b("Ingresos de trescientos millones, y la empresa pierde plata. ¿Cómo se entiende?", tipo="versus", a=["Ingresos", "$300 M"], b2=["Empresa", "−$110 M"], fuente="Forbes · Bloomberg")
b("Es lo mismo que vimos con GTA seis: ingresar plata no es lo mismo que ganar plata. Lo que importa es lo que queda después de pagar todo.", tipo="titulo", kicker="LA REGLA DE SIEMPRE", texto="Ingresos ≠ ganancia", marca="lo que queda es lo que importa")
b("Hagamos una cuenta de ejemplo para entenderlo. YouTube le da al creador el cincuenta y cinco por ciento de lo que pagan los anuncios en los videos largos.", tipo="numero", valor=55, pre="", suf=" %", label="de los anuncios de un video largo va al creador", fuente="YouTube, Programa de Socios")
b("Supongamos un video que hace cien millones de vistas, y que al creador le quedan cinco dólares cada mil vistas. Es un número inventado para el ejemplo.", tipo="calc", filas=[["100.000.000 vistas", ""], ["÷ 1.000 × $5", ""]], res="$500.000", nota="ejemplo con números supuestos")
b("Quinientos mil dólares. Parece muchísimo, hasta que lo ponés al lado de lo que costó el video.", tipo="barras", unidad="dólares (ejemplo)", items=[["Lo que deja el video (ejemplo)", 0.5], ["Lo que costó (Bloomberg)", 3.5]], foco=0, fuente="ejemplo ilustrativo · Bloomberg, 2025")
b("Aunque cambies los números del ejemplo, la idea se mantiene: con los anuncios solos, un video de varios millones cuesta mucho recuperarlo.", tipo="titulo", kicker="CON SOLO ANUNCIOS", texto="No cierra", marca="hay que ganar por otro lado")
b("Y para MrBeast, gastar de más en los videos no es un error. Es una estrategia.", tipo="pregunta", texto="¿Por qué lo hace?", sub="no es un error")

b("Antes de seguir: si te está sirviendo, suscribite. Todos los días sale un video nuevo sobre la plata detrás de algo que conocés.", tipo="icono", emoji="🔔", texto="Video nuevo todos los días", sub="la plata detrás de todo")

cap("La chocolatera")
b("Acá entra Feastables, su marca de chocolates. Según Bloomberg, en 2024 vendió unos doscientos cincuenta millones de dólares.", tipo="icono", emoji="🍫", texto="Feastables", sub="unos $250 M en ventas en 2024")
b("Y a diferencia de los videos, deja ganancia: más de veinte millones de dólares en un año.", tipo="barras", unidad="millones de USD en 2024", items=[["Ventas de chocolates", 250], ["Ganancia", 20]], foco=1, fuente="Bloomberg, 2025")
b("Mirá el contraste: los videos, que todo el mundo ve, pierden plata. Los chocolates, de los que casi nadie habla, son los que dejan ganancia.", tipo="versus", a=["Videos", "famosos, pierden"], b2=["Chocolates", "callados, ganan"], fuente="Bloomberg, 2025")
b("Es un margen de alrededor del ocho por ciento. De cada cien dólares que vende, le quedan unos ocho.", tipo="calc", filas=[["$20 M de ganancia", ""], ["÷ $250 M de ventas", ""]], res="≈ 8 % de margen", nota="cálculo propio")
b("¿Y quién hace la publicidad de esos chocolates? Los videos. Cada video que ve medio planeta funciona como una publicidad que no tiene que pagar por separado.", tipo="lista", titulo="El circuito", items=["El video atrae gente", "La gente conoce la marca", "La marca vende chocolates", "Los chocolates dejan ganancia"])
b("Pensalo así: cualquier marca de chocolates tiene que pagar publicidad en la tele, en la calle y en internet para que la conozcas. MrBeast no: su publicidad es su propio contenido.", tipo="versus", a=["Otra marca", "paga publicidad"], b2=["MrBeast", "sus videos son la publicidad"], fuente="")
b("Y hay otra diferencia: un video lo mirás una vez. Un chocolate lo comprás una y otra vez. Un producto que se vuelve a comprar es mucho más estable que un video que hay que hacer de cero cada semana.", tipo="versus", a=["Un video", "se mira una vez"], b2=["Un chocolate", "se compra muchas veces"], fuente="")
b("Por eso el video puede perder plata: no es el producto. Es la vidriera.", tipo="titulo", kicker="LA CLAVE DEL NEGOCIO", texto="El video es la vidriera", marca="el chocolate es el negocio")

cap("¿Por qué vale tanto?")
b("Entonces, ¿cómo una empresa que pierde plata vale cinco mil doscientos millones?", tipo="pregunta", texto="¿Pierde plata y vale tanto?", sub="la diferencia entre valor y plata")
b("Porque ese número no es plata en una cuenta. Es lo que unos inversores aceptaron pagar por una parte de la empresa, en 2025, apostando a lo que puede ganar en el futuro.", tipo="versus", a=["Valuación", "una apuesta"], b2=["Plata en la cuenta", "otra cosa"], fuente="")
b("Un ejemplo para entender la cuenta: si un inversor paga quinientos veinte millones por el diez por ciento de una empresa, está diciendo que el total vale diez veces eso.", tipo="calc", filas=[["$520 M por el 10 %", ""], ["× 10", ""]], res="valuación de $5.200 M", nota="ejemplo ilustrativo de cómo se calcula")
b("Pero esa plata la puso el inversor por una parte chiquita. Nadie tiene los cinco mil doscientos millones juntos en una cuenta.", tipo="titulo", kicker="LO QUE NO TE DICEN", texto="Nadie tiene esa plata junta", marca="es un precio, no un ahorro")
b("La empresa no cotiza en la bolsa, así que no hay un precio de todos los días. Es la foto de un momento.", tipo="titulo", kicker="OJO CON LOS TITULARES", texto="Valuación ≠ efectivo", marca="es la foto de un momento")
b("Y como toda apuesta, puede salir mal. Si un día la gente deja de mirar, o los chocolates dejan de venderse, esa valuación puede bajar mucho. Nadie garantiza ese número.", tipo="titulo", kicker="EL RIESGO", texto="Una apuesta puede salir mal", marca="nadie garantiza la valuación")
b("Lo que compraron los inversores es la audiencia: más de quinientos millones de personas que conocen la marca. Eso hoy es más difícil de construir que una fábrica.", tipo="numero", valor=526, pre="", suf=" M", label="personas que siguen la marca", fuente="vidIQ, 13/11/2026")

cap("Lo que podés copiar")
b("Ahora, lo que te sirve a vos. No tenés que gastar millones para usar la misma idea.", tipo="icono", emoji="💡", texto="La idea que se copia", sub="sin gastar millones")
b("Primera idea: separá lo que te atrae gente de lo que te deja plata. Una peluquera que sube videos de cortes atrae clientes; la plata la hace cortando el pelo.", tipo="lista", titulo="1 · Vidriera y negocio", items=["Lo que muestra lo que sabés", "Lo que cobra", "No tienen que ser lo mismo"])
b("Pasa en todos lados. Un nutricionista que da consejos gratis en redes llena su agenda de consultas. Una panadería que muestra cómo hace el pan vende más pan. El contenido trae gente; el negocio cobra.", tipo="lista", titulo="La misma idea, en chico", items=["Nutricionista → consultas", "Panadería → pan", "Mecánico → arreglos"])
b("Segunda idea: no dependas de un solo ingreso. MrBeast tiene videos, chocolates y más negocios. Si uno falla, los otros sostienen.", tipo="lista", titulo="2 · Más de un ingreso", items=["Sueldo", "Algo que vendés o un servicio", "Ahorro que rinde"])
b("Un ejemplo con números de mentira: si ganás ochocientos dólares de sueldo y sumás ciento cincuenta con algo propio, ese extra es casi un veinte por ciento más. Y si perdés el trabajo, no quedás en cero.", tipo="calc", filas=[["$150 extra", ""], ["÷ $800 de sueldo", ""]], res="≈ 19 % más por mes", nota="ejemplo ilustrativo")
b("Tercera idea: la constancia paga, pero tarde. MrBeast tardó cinco años en tener su primer video viral. Con la plata pasa lo mismo: el ahorro y la inversión rinden de verdad después de años.", tipo="linea", puntos=[["Año 1", "casi nada"], ["Año 3", "empieza a notarse"], ["Año 5+", "rinde de verdad"]], foco=2)
b("Y la cuarta, la más importante: perder plata durante años solo funciona si alguien te banca. MrBeast tiene inversores. Vos, con tu sueldo, no.", tipo="titulo", kicker="CUIDADO", texto="No lo copies todo", marca="perder plata requiere un respaldo")
b("Las empresas que pierden plata durante años no lo hacen con la plata del almacén. Lo hacen con plata de inversores que aceptan el riesgo de perderla.", tipo="versus", a=["Empresa con inversores", "puede perder un tiempo"], b2=["Vos con tu sueldo", "no podés"], fuente="")
b("Si arrancás algo propio, empezá chico, medí qué te deja plata de verdad, y reinvertí solo lo que te sobra.", tipo="lista", titulo="Para arrancar", items=["Empezá chico", "Medí la ganancia, no las ventas", "Reinvertí lo que sobra"])

cap("Resumen")
b("Fijate que MrBeast hizo lo mismo que cualquier negocio sano: encontró qué parte le deja plata, y usó el resto para alimentar esa parte.", tipo="titulo", kicker="EL PATRÓN", texto="Encontrar lo que deja plata", marca="y alimentarlo")
b("Resumen: MrBeast ingresa unos trescientos millones por año, pero su empresa perdió más de ciento diez millones en 2024.", tipo="lista", titulo="En 30 segundos", items=["$3-4 M por video", "Los videos pierden plata", "Los chocolates ganan", "La valuación es una apuesta", "Ingresos ≠ ganancia"])
b("Los videos son la vidriera, el chocolate es el negocio, y los cinco mil doscientos millones son una apuesta de los inversores, no plata en la cuenta.", tipo="titulo", kicker="PARA LLEVARTE", texto="Vidriera + negocio", marca="separalos")
b("Y la próxima vez que leas que alguien vale miles de millones, hacete las preguntas de siempre: ¿es ingreso o ganancia? ¿Es plata o es una valuación? ¿Quién lo dice?", tipo="lista", titulo="Ante un número gigante", items=["¿Ingreso o ganancia?", "¿Plata o valuación?", "¿Quién lo dice?"])
b("Contame en los comentarios: si tuvieras quinientos millones de seguidores, ¿qué venderías? Y si te sirvió, suscribite: acá contamos la plata detrás de todo.", tipo="pregunta", texto="¿Qué venderías vos?", sub="contame en los comentarios")

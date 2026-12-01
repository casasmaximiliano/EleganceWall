# Video largo explicativo · ¿Cuánto paga YouTube por un millón de vistas? (miércoles 2/12/2026, 18:00)
META = dict(
    n=104, slug="youtube_paga", fecha="2026-12-02", hora="18:00", color=["#FF4D4D", "#FF9A8F"],
    titulo="Cuánto paga YouTube por 1 millón de vistas en 2026 (Argentina vs. EE.UU.)",
    miniatura=dict(top="1.000.000 DE VISTAS", big="¿$400 o $12.000?", sub="LO QUE PAGA YOUTUBE", puntos=["Shorts vs. videos largos", "Argentina vs. EE.UU.", "Cuántas vistas para vivir"], icon="▶️"),
    tags="cuanto paga youtube por 1 millon de vistas, cuanto paga youtube por 1000 vistas, cuanto paga youtube en argentina, cuanto paga youtube 2026, cuanto paga youtube, rpm, cpm, monetizar youtube, programa de socios, ganar dinero en youtube, finanzas, moni finanzas",
    descripcion_intro="¿Cuánto paga YouTube por un millón de vistas? Depende de si es un Short o un video largo, del país del público y de mucho más. En este video: cómo se reparte la plata de los anuncios, qué es el RPM, cuánto deja un millón de vistas en cada caso y cuántas vistas harían falta para vivir de esto.",
    short=(0, 6), short_titulo="Un millón de vistas en YouTube: ¿$400 o $12.000? ▶️",
    comentario="¿Cuánto creías que pagaba YouTube por un millón de vistas? 👇",
)
FUENTES = [
    "YouTube (Made on YouTube, 16/9/2025): más de USD 100.000 M pagados a creadores, artistas y empresas de medios en los últimos cuatro años.",
    "YouTube, Programa de Socios: en los videos largos el creador recibe el 55 % de los ingresos netos de los anuncios; en los Shorts, el 45 % de su parte del fondo de creadores.",
    "Ayuda de YouTube, \"Analíticas de ingresos publicitarios\": CPM = costo por mil impresiones de anuncios antes de la parte de YouTube; RPM = ingreso del creador por cada mil vistas, después de la parte de YouTube e incluyendo vistas sin anuncios.",
    "Ayuda de YouTube, políticas de monetización de Shorts: ejemplo oficial de un Short con 1 M de vistas que recibe el 1 % del fondo (USD 900) y cobra el 45 %: USD 405.",
    "Requisitos del Programa de Socios en 2026: 1.000 suscriptores y 4.000 horas en 12 meses, o 10 M de vistas de Shorts en 90 días; desde el 1/2/2027, 8.000 horas o 20 M de vistas (vidIQ, TechTimes).",
    "Rangos de RPM por país: estimaciones de sitios especializados (Fluxnote, Dynamoi, videodubbing.com y otros), con métodos poco transparentes y cifras que no coinciden; se usan como orden de magnitud, no como dato exacto.",
    "Forbes Top Creators 2026: MrBeast, USD 300 M estimados. Bloomberg (2025): Feastables, más de USD 20 M de ganancia en 2024.",
    "Ayuda de YouTube, requisitos fiscales de EE.UU.: con datos cargados, retención de 0 a 30 % sobre lo generado por espectadores de EE.UU. según el tratado del país; sin tratado, 30 %; sin datos, hasta 24 % de las ganancias mundiales. La Argentina no tiene tratado para evitar la doble imposición con EE.UU. No es asesoramiento impositivo.",
    "YouTube, cambios de 2027 (anuncio del 10/8/2026): desde el 1/2/2027 los canales necesitan 10 M de vistas de Shorts en 90 días para cobrar por Shorts; YouTube Premium aporta el 30 % de sus ingresos netos a fondos que se reparten por tiempo mirado.",
    "Política de YouTube sobre interacciones falsas: comprar vistas o suscriptores está prohibido.",
    "Cálculos propios: 1.000 × 20 % × 30 % = 60; 1.000.000 / 1.000 × RPM; 800 / 1 × 1.000 = 800.000 vistas por mes; 800.000 / 30 = 26.667 por día (ejemplos ilustrativos).",
]
B = []
def cap(t): B.append(dict(cap=t))
def b(voz, **vis): B.append(dict(voz=voz, vis=vis))

cap("Un millón de vistas")
b("Un millón de vistas en YouTube. ¿Cuánta plata es? Puede ser cuatrocientos dólares… o doce mil.", tipo="versus", a=["Un millón de vistas", "¿$400?"], b2=["El mismo millón", "¿$12.000?"], fuente="estimaciones · ver la descripción")
b("La diferencia entre un número y el otro no es suerte. Depende de cuatro cosas que casi nadie explica, y al final te las resumo en una cuenta que podés hacer vos.", tipo="lista", titulo="De qué depende", items=["Si es un Short o un video largo", "De qué país es el público", "De qué trata el video", "Si el canal cobra o no"])
b("Y algo para que dimensiones el negocio: según YouTube, en los últimos cuatro años le pagó más de cien mil millones de dólares a creadores, artistas y empresas de medios.", tipo="numero", valor=100000, pre="+$", suf=" M", label="pagados por YouTube en cuatro años", fuente="YouTube, Made on YouTube 2025")
b("Es muchísima plata. Pero repartida entre millones de canales, y muy desparejo. Vamos por partes.", tipo="titulo", kicker="LA PREGUNTA", texto="¿Cuánto le toca a cada uno?", marca="vamos por partes")

cap("Primero: ¿quién cobra?")
b("Lo primero que hay que saber: no todos los canales cobran. Un video con un millón de vistas en un canal que no está en el Programa de Socios no cobra nada por los anuncios.", tipo="numero", valor=0, pre="$", suf="", label="lo que cobra un canal fuera del Programa de Socios", fuente="YouTube, Programa de Socios")
b("Para entrar hoy hacen falta mil suscriptores, y además cuatro mil horas de reproducción en un año, o diez millones de vistas en Shorts en noventa días.", tipo="lista", titulo="Para cobrar por anuncios (2026)", items=["1.000 suscriptores", "4.000 horas en 12 meses", "o 10 M de vistas de Shorts en 90 días"])
b("Y ojo, porque eso cambia: desde el primero de febrero de 2027, las horas pasan a ocho mil y las vistas de Shorts a veinte millones. Se duplica.", tipo="barras", unidad="horas de reproducción necesarias", items=[["Hasta enero de 2027", 4000], ["Desde febrero de 2027", 8000]], foco=1, fuente="vidIQ · TechTimes")
b("Cuatro mil horas son doscientos cuarenta mil minutos. Si cada persona mira cuatro minutos, hacen falta sesenta mil vistas. Si mira doce, alcanzan veinte mil.", tipo="calc", filas=[["4.000 h × 60 = 240.000 min", ""], ["÷ 12 min por vista", ""]], res="20.000 vistas", nota="con 4 min por vista: 60.000")
b("Por eso los videos que la gente mira enteros valen más que los que se abandonan a los diez segundos. No por la vista: por el tiempo.", tipo="titulo", kicker="LA CLAVE PARA ENTRAR", texto="El tiempo mirado", marca="no solo las vistas")

cap("Cómo se reparte la plata")
b("Ahora, el reparto. Cuando un anunciante pone publicidad en un video largo, de lo que queda, el creador se lleva el cincuenta y cinco por ciento y YouTube el cuarenta y cinco.", tipo="barras", unidad="reparto de los anuncios en videos largos", items=[["Creador", 55], ["YouTube", 45]], foco=0, fuente="YouTube, Programa de Socios")
b("En los Shorts es distinto. Los anuncios que aparecen entre Shorts se juntan en un fondo común, y ese fondo se reparte según cuántas vistas tuvo cada canal.", tipo="lista", titulo="Cómo cobran los Shorts", items=["Los anuncios van a un fondo común", "Se reparte por vistas de cada canal", "El creador cobra el 45 % de su parte"])
b("YouTube publica un ejemplo oficial: un Short con un millón de vistas al que le tocan novecientos dólares del fondo. El creador cobra el cuarenta y cinco por ciento: cuatrocientos cinco dólares.", tipo="calc", filas=[["$900 del fondo", ""], ["× 45 %", ""]], res="$405", nota="ejemplo oficial de YouTube")
b("Es un ejemplo para explicar la cuenta, no una tarifa fija. Pero da una idea: un millón de vistas en un Short suele dejar cientos de dólares, no miles.", tipo="titulo", kicker="SHORTS", texto="Cientos, no miles", marca="por millón de vistas")

b("Y otro cambio que viene: desde febrero de 2027, un canal que ya cobra necesita diez millones de vistas de Shorts cada noventa días para seguir cobrando por sus Shorts. Si no llega, sigue cobrando por los videos largos.", tipo="numero", valor=10, pre="", suf=" M", label="vistas de Shorts cada 90 días para cobrar por Shorts (desde 2027)", fuente="YouTube, cambios de 2027")
b("Traducido: los Shorts sirven mucho para que te conozcan, pero cada vez menos para cobrar. La plata está en el tiempo que la gente mira videos largos.", tipo="versus", a=["Shorts", "para que te conozcan"], b2=["Videos largos", "para cobrar"], fuente="")

cap("CPM y RPM")
b("Acá aparecen dos siglas que vas a escuchar mucho: CPM y RPM. Parecen lo mismo, pero no.", tipo="versus", a=["CPM", "lo que paga el anunciante"], b2=["RPM", "lo que cobra el creador"], fuente="Ayuda de YouTube")
b("El CPM es lo que paga el anunciante cada mil veces que se muestra su anuncio, antes de que YouTube se quede su parte.", tipo="icono", emoji="📢", texto="CPM", sub="costo por mil anuncios, antes del reparto")
b("El RPM es lo que le queda al creador cada mil vistas, ya descontada la parte de YouTube. Y cuenta todas las vistas, también las que no tuvieron ningún anuncio.", tipo="icono", emoji="💵", texto="RPM", sub="lo que cobra el creador cada mil vistas")
b("Por eso el RPM siempre es más bajo que el CPM. Si un anunciante paga diez dólares de CPM, el creador no cobra diez por cada mil vistas: cobra bastante menos.", tipo="barras", unidad="ejemplo ilustrativo (dólares por mil)", items=[["CPM que paga el anunciante", 10], ["RPM que cobra el creador", 4]], foco=1, fuente="ejemplo ilustrativo")
b("Para saber cuánto deja un video, la cuenta es simple: vistas divididas por mil, por el RPM.", tipo="calc", filas=[["Vistas ÷ 1.000", ""], ["× RPM", ""]], res="= lo que cobrás", nota="la única cuenta que importa")

b("Y hay una plata más que pocos conocen: la de YouTube Premium. La gente que paga para no ver anuncios también le paga a los creadores.", tipo="icono", emoji="⭐", texto="YouTube Premium", sub="también le paga a los creadores")
b("YouTube pone el treinta por ciento de lo que cobra por Premium en un fondo, y lo reparte según cuánto tiempo miran los suscriptores de Premium a cada canal. De esa parte, el creador se queda el cincuenta y cinco por ciento en videos largos.", tipo="lista", titulo="Cómo paga Premium", items=["30 % de Premium va a un fondo", "Se reparte por tiempo mirado", "El creador cobra el 55 % (largos)"])

cap("El país lo cambia todo")
b("Y acá viene lo que más pesa: de dónde es el público. Los anunciantes pagan mucho más por mostrarle anuncios a alguien en Estados Unidos que en Argentina o en México.", tipo="icono", emoji="🌎", texto="El país del público", sub="lo que más cambia el RPM")
b("Los números exactos no son públicos, y cada sitio especializado da cifras distintas. Pero el orden de magnitud se repite: en videos largos, Estados Unidos suele estar entre tres y doce dólares por mil vistas.", tipo="barras", unidad="RPM estimado en videos largos (USD por mil vistas)", items=[["Estados Unidos (máx. estimado)", 12], ["Estados Unidos (mín. estimado)", 3]], foco=0, fuente="estimaciones de sitios especializados · no oficiales")
b("Y en Argentina o México, las estimaciones suelen quedar entre medio dólar y dos dólares por mil vistas.", tipo="barras", unidad="RPM estimado en videos largos (USD por mil vistas)", items=[["Argentina / México (mín.)", 0.5], ["Argentina / México (máx.)", 2]], foco=1, fuente="estimaciones de sitios especializados · no oficiales")
b("Con esos rangos, el mismo millón de vistas en un video largo puede dejar entre quinientos y mil quinientos dólares con público argentino, y entre tres mil y doce mil con público de Estados Unidos.", tipo="barras", unidad="un millón de vistas en un video largo (USD, estimado)", items=[["Público argentino (≈ $0,5-1,5)", 1500], ["Público de EE.UU. (≈ $3-12)", 12000]], foco=0, fuente="cálculo propio con rangos estimados")
b("Esa es la respuesta del principio: el mismo millón de vistas puede valer veinte veces más según quién mira.", tipo="titulo", kicker="EL MISMO MILLÓN", texto="×20", marca="según el país del público")

cap("El tema también paga")
b("El tema del video también cambia el RPM. Los anunciantes pagan más para aparecer en videos donde la gente está por tomar decisiones de plata: finanzas, tecnología, negocios.", tipo="lista", titulo="Temas que suelen pagar más", items=["Finanzas personales", "Tecnología", "Negocios", "Educación"])
b("Por eso un video de finanzas suele pagar más que uno de bromas, aunque tengan las mismas vistas. El anunciante paga por la intención del que mira.", tipo="versus", a=["Video de bromas", "anunciantes de todo"], b2=["Video de finanzas", "bancos, apps, inversiones"], fuente="")
b("Y la duración importa: en los videos de más de ocho minutos se pueden poner anuncios en el medio, no solo al principio. Más pausas de anuncios, más ingresos por cada vista.", tipo="numero", valor=8, pre="+", suf=" min", label="para poder poner anuncios en el medio del video", fuente="Ayuda de YouTube")

cap("Lo que no se ve")
b("Ahora, lo que no te muestran: para los canales grandes, la publicidad de YouTube muchas veces no es la parte más grande del ingreso.", tipo="pregunta", texto="¿De dónde sale el resto?", sub="lo que no se ve")
b("Están las marcas que pagan por aparecer en un video, las membresías del canal, las donaciones en los directos y, sobre todo, los productos propios.", tipo="lista", titulo="Otros ingresos de un canal", items=["Marcas que pagan por aparecer", "Membresías del canal", "Donaciones y Super Thanks", "Productos propios"])
b("Ya lo vimos con MrBeast: según Forbes generó unos trescientos millones en un año, y sus chocolates le dejan más ganancia que los videos.", tipo="versus", a=["Videos", "la vidriera"], b2=["Chocolates", "el negocio"], fuente="Forbes 2026 · Bloomberg 2025")
b("La publicidad de YouTube es el piso. El techo lo pone lo que construís con la gente que te mira.", tipo="titulo", kicker="LA IDEA", texto="Anuncios = piso", marca="el techo es lo que construís")

cap("Lo que se descuenta")
b("Y una parte que casi nadie cuenta: los impuestos de Estados Unidos. Aunque vivas en Argentina, YouTube te descuenta impuestos por lo que generan los espectadores de Estados Unidos.", tipo="icono", emoji="🧾", texto="Impuestos de EE.UU.", sub="aunque vivas en otro país")
b("Si cargás tus datos fiscales, el descuento va de cero a treinta por ciento sobre lo que generan los espectadores de Estados Unidos, según si tu país tiene un tratado con Estados Unidos.", tipo="barras", unidad="descuento sobre lo generado por espectadores de EE.UU.", items=[["Con tratado (según el país)", 10], ["Sin tratado, como la Argentina", 30]], foco=1, fuente="Ayuda de YouTube · el valor con tratado es un ejemplo")
b("Y si no cargás tus datos, puede ser peor: YouTube puede descontarte el veinticuatro por ciento de todo lo que ganás en el mundo, no solo de Estados Unidos.", tipo="numero", valor=24, pre="", suf=" %", label="de todo lo que ganás, si no cargás tus datos fiscales", fuente="Ayuda de YouTube")
b("Un ejemplo: ganás mil dólares en un mes y el veinte por ciento viene de espectadores de Estados Unidos. Sin tratado, te descuentan el treinta por ciento de esos doscientos: sesenta dólares.", tipo="calc", filas=[["$1.000 × 20 % = $200 de EE.UU.", ""], ["× 30 %", ""]], res="$60 de impuestos", nota="ejemplo ilustrativo · no es asesoramiento impositivo")
b("Por eso, si algún día cobrás de YouTube o de cualquier plataforma extranjera, hablá con un contador antes. Un formulario mal cargado puede costarte una cuarta parte de lo que ganás.", tipo="titulo", kicker="CONSEJO", texto="Hablá con un contador", marca="antes de cobrar")

cap("¿Se puede vivir de YouTube?")
b("La pregunta del millón: ¿cuántas vistas hacen falta para vivir de YouTube? Hagamos la cuenta con números de ejemplo.", tipo="pregunta", texto="¿Cuántas vistas para vivir?", sub="la cuenta con números de ejemplo")
b("Supongamos que querés ochocientos dólares por mes, y que tu RPM es de un dólar por cada mil vistas, algo posible con público latinoamericano.", tipo="calc", filas=[["$800 por mes", ""], ["÷ $1 cada mil vistas × 1.000", ""]], res="800.000 vistas por mes", nota="ejemplo ilustrativo")
b("Ochocientas mil vistas por mes son unas veintisiete mil por día. Todos los días. Solo de anuncios.", tipo="numero", valor=26667, pre="≈ ", suf="", label="vistas por día para cobrar $800 al mes (ejemplo)", fuente="cálculo propio")
b("Y ese ingreso sube y baja: un mes un video explota y al siguiente nada. Es un ingreso variable, como el de cualquier persona que trabaja por su cuenta.", tipo="linea", puntos=[["Mes 1", "$1.200"], ["Mes 2", "$300"], ["Mes 3", "$800"]], foco=1)
b("Por eso los que viven de esto hacen lo que haría cualquier persona con ingresos variables: arman un colchón de varios meses y no dependen de una sola fuente.", tipo="lista", titulo="Si tu ingreso es variable", items=["Colchón de 3 a 6 meses de gastos", "Más de una fuente de ingreso", "Gastos fijos bajos"])

b("Y algo que no sirve: comprar vistas o suscriptores. YouTube lo prohíbe, las vistas falsas se borran y el canal puede quedar fuera del programa. Es plata tirada.", tipo="titulo", kicker="NO LO HAGAS", texto="Comprar vistas", marca="es plata tirada")
b("Te cuento algo nuestro, para que veas que no es teoría: este canal todavía no cobra. Estamos juntando los mil suscriptores y las cuatro mil horas, como cualquier canal nuevo.", tipo="lista", titulo="Moni Finanzas hoy", items=["Todavía no cobra", "Juntando 1.000 suscriptores", "Juntando 4.000 horas"])
b("Si estos videos te sirven, suscribirte y mirarlos hasta el final es literalmente lo que nos ayuda a llegar. Gracias de verdad a los que ya están.", tipo="icono", emoji="🙌", texto="Gracias", sub="suscribirte nos ayuda a llegar")

cap("Lo que te sirve a vos")
b("Aunque nunca subas un video, esto te sirve. La cuenta de YouTube es la misma que la de cualquier trabajo por producción: cuánto te pagan por unidad, por cuántas unidades.", tipo="calc", filas=[["Unidades vendidas", ""], ["× lo que te queda por unidad", ""]], res="= tu ingreso real", nota="sirve para cualquier trabajo")
b("Y la lección de los anuncios vale para todo: el precio que paga el cliente no es lo que te queda a vos. Siempre hay alguien en el medio que se lleva una parte.", tipo="versus", a=["Lo que paga el cliente", "CPM"], b2=["Lo que te queda", "RPM"], fuente="")
b("Antes de emprender algo, hacé esa cuenta con números reales: cuánto paga el cliente, cuánto se queda el intermediario y cuánto te queda a vos por hora.", tipo="lista", titulo="Antes de emprender", items=["¿Cuánto paga el cliente?", "¿Cuánto se lleva el intermediario?", "¿Cuánto te queda por hora?"])

cap("Resumen")
b("Resumen: un millón de vistas puede dejar cero, cuatrocientos o doce mil dólares, según si el canal cobra, si es un Short o un video largo, y de dónde es el público.", tipo="lista", titulo="En 30 segundos", items=["Sin Programa de Socios: $0", "Short: cientos de dólares", "Video largo: depende del país", "El tema y la duración suman", "Los anuncios son el piso"])
b("Y para cobrar hay que entrar al Programa de Socios, que desde febrero de 2027 se vuelve el doble de difícil.", tipo="titulo", kicker="PARA LLEVARTE", texto="Vistas ÷ 1.000 × RPM", marca="la cuenta que importa")
b("Contame en los comentarios: ¿cuánto creías que pagaba YouTube por un millón de vistas? Y si te sirvió, suscribite: todos los días contamos la plata detrás de algo que conocés.", tipo="pregunta", texto="¿Cuánto creías?", sub="contame en los comentarios")

# Short explicativo vertical (sin personajes) · responde a un comentario: "¿Por qué el gobierno no imprime plata para que todos seamos ricos?"
# Estructura nueva (30/11): la respuesta no se dice al principio; un dato fuerte cada 3-5 s y un segundo gancho a la mitad.
META = dict(
    n=201, slug="imprimir", fecha="2026-12-01", hora="09:00",
    titulo="¿Por qué no imprimen plata para que todos seamos ricos? 💵",
    miniatura=dict(top="ZIMBABUE 2008", big="100 BILLONES", sub="Y NO ALCANZABA", puntos=[]),
    tags="inflacion, imprimir dinero, hiperinflacion, zimbabue, alemania 1923, economia, finanzas, moni finanzas",
    descripcion_intro="Lo preguntaron en los comentarios: si el gobierno imprime billetes, ¿por qué no somos todos ricos? La respuesta, con dos casos reales.",
    aviso="Responde al comentario de @Jordy_nose en el Short de Cristiano: cuando se publique, respondele con el link de este Short.",
    short=(0, 8), solo_short=True, cta="¿Qué querés que expliquemos? 👇",
)
FUENTES = [
    "Billete de 100 billones (100.000.000.000.000) de dólares de Zimbabue, Banco de la Reserva de Zimbabue, 2008 (Smithsonian, Museo Nacional de Historia Estadounidense).",
    "Hanke y Kwok (2009): en noviembre de 2008 los precios en Zimbabue se duplicaban cada 24,7 horas.",
    "Alemania 1923: el kilo de pan de centeno en Berlín pasó de 163 marcos (3/1/1923) a 233.000 millones de marcos (19/11/1923) (Historisches Lexikon Bayerns).",
    "Ejemplo ilustrativo del pan: 100 panes y 100 pesos → 1 peso por pan; 200 pesos para los mismos 100 panes → 2 pesos por pan.",
]
B = []
def b(voz, **vis): B.append(dict(voz=voz, vis=vis))
B.append(dict(cap="Imprimir plata"))
b("Si imprimir plata nos hiciera ricos, este billete te haría millonario.", tipo="numero", valor=100, pre="", suf=" billones", label="de dólares de Zimbabue en un solo billete", fuente="Banco de la Reserva de Zimbabue, 2008")
b("Es real. Zimbabue lo imprimió en 2008. Y aun así, no alcanzaba para casi nada. ¿Por qué?", tipo="pregunta", texto="¿Por qué no alcanzaba?", sub="Zimbabue, 2008")
b("Imaginate un país con cien panes y cien pesos. Cada pan cuesta un peso.", tipo="versus", a=["Panes", "100"], b2=["Pesos", "100"], fuente="ejemplo ilustrativo")
b("Ahora el gobierno imprime otros cien pesos. Hay doscientos pesos… para los mismos cien panes.", tipo="versus", a=["Panes", "100"], b2=["Pesos", "200"], fuente="ejemplo ilustrativo")
b("Los panes no se multiplicaron. Entonces el pan pasa a costar dos pesos. Tenés más billetes, pero comprás lo mismo.", tipo="calc", filas=[["200 pesos", ""], ["÷ 100 panes", ""]], res="2 pesos por pan", nota="más billetes, mismo pan")
b("Y no es un ejemplo inventado. En Alemania, en 1923, el kilo de pan pasó de ciento sesenta y tres marcos…", tipo="numero", valor=163, pre="", suf=" marcos", label="el kilo de pan en Berlín · enero de 1923", fuente="Historisches Lexikon Bayerns")
b("…a doscientos treinta y tres mil millones. En menos de un año.", tipo="numero", valor=233000000000, pre="", suf="", label="marcos el mismo kilo de pan · noviembre de 1923", fuente="Historisches Lexikon Bayerns")
b("Y en Zimbabue, en 2008, los precios se duplicaban casi todos los días.", tipo="titulo", kicker="ZIMBABUE · NOVIEMBRE DE 2008", texto="×2 por día", marca="los precios")
b("Por eso la riqueza no son los billetes: es lo que se produce. Si imprimís sin producir más, solo suben los precios. ¿Qué querés que expliquemos ahora?", tipo="titulo", kicker="LA CLAVE", texto="Billetes ≠ riqueza", marca="lo que se produce")

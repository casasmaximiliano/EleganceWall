# EP05 · Coffee shop (Pittsburgh, PA): títulos, miniaturas, fuentes y Shorts

Guion: `ep05_en.md` (104 líneas, 1.751 palabras habladas, ≈10:50 estimado). Números: `python3 ep05_numeros.py`.
Historia: fuiste la cafetería de Russ durante 6 años. Le da tu puesto a su hijo Corey (bebé de seis semanas, sin seguro médico; Russ con problemas del corazón) y te ofrece $15 para entrenarlo. Abrís enfrente. Russ no es un villano: te cruza un café, te presta la máquina que le hiciste comprar y al año te devuelve las llaves.

## Cuenta corta
- Capital $80,000 ($30,000 ahorros + $50,000 microcrédito SBA). Apertura $65,900. Colchón $14,100.
- Año 1: ventas $206,010, queda $29,829 ($8.44/h por 68 h; June gana $14; con Russ ganabas $17). Meses en rojo: mayo y agosto.
- Costos ocultos: #1 la pileta / cambio de uso $25,900 · #2 la máquina $1,650 + un mes en rojo · #3 impuestos $5,039 (sin contar el federal).

## Títulos (Probar y comparar)
1. **POV: Your Boss Gave Your Job to His Son. So You Opened a Coffee Shop Across the Street**
2. **Your Life as a Coffee Shop Owner (Across the Street From Your Old Boss)**

## Miniaturas (TÚ + antagonista + papel + número grande; legible a 160 px)
1. **A:** TÚ (remera amarilla, delantal, brazos cruzados, cara canchera) en su vereda; enfrente RUSS poniendo el llavero en la mano de COREY. Cartel en oro **$80,000**; etiqueta **YOUR BOSS** sobre Russ.
2. **B:** TÚ en primer plano con cara de shock; enfrente COREY pegando el cartel gigante **$2**; etiqueta **HIS SON**. Nieve. El $2 es el número grande.

## Descripción de YouTube
> You ran your boss's coffee shop for six years. Then he gave your job to his son and asked you to train him. So you put $80,000 into a coffee shop right across the street, in Pittsburgh, Pennsylvania.
>
> Every dollar of the first year: the sink that cost almost three espresso machines, the Saturday the machine died, a two-dollar price war, and the tax nobody took out of your pay. Then your old boss walks in holding your keys. Would you take them?
>
> (Poner los capítulos con los tiempos reales del render.)
>
> SOURCES: pegar la lista de abajo.
>
> This is an illustrative story. The characters, customers per day, the breakdown, the price war and both offers are part of the story. Costs are estimates; every real shop, lease and tax return is different. Sales are shown without sales tax. Educational content, not financial, legal or tax advice.
>
> #coffeeshop #smallbusiness #POV #pittsburgh #barista

**Etiquetas:** POV, open a coffee shop, coffee shop owner, how much does a coffee shop make, cafe startup costs, barista, small business, business owner, hidden costs, self employment tax, Pittsburgh, animation.

## Shorts: dónde se puede cortar (líneas de `partir_guion.py`)
Todos abren con conflicto o momento exacto y terminan en remate, sin placa. Publicar después del largo, con el largo como video relacionado.

| Short | Gancho | Líneas | ≈ | Remate |
|---|---|---|---|---|
| s1 | Train the guy who replaced you | s00_l00–l02, s01_l03–l07 | 50 s | "You'll be furious on the sidewalk." |
| s2 | Phones don't need a sink | s03_l01, s03_l04–l08 | 35 s | "...things no customer will ever see." |
| s3 | Any drink, $2 | s06_l02–l07 | 35 s | "Nobody on this street has." |
| s4 | The machine dies, the boss walks in | s05_l00, l01, l04–l06 | 28 s | "It still has your handwriting on it." |
| s5 | Lowest-paid person in your own shop | s07_l01, l02, s08_l04, l05 | 20 s | "You are the lowest-paid person in your own coffee shop." |
| s6 (opcional) | He brings your keys back | s09_l00, l02–l05 | 50 s | "...to save the man who replaced you." |

## Voces (agregar a `VOCES`/`NOMBRE`/`PARES` de `voz/voces_ep.py`; `WALT` ya estaba usado, por eso el jefe es Russ)
| Clave | Voz Gemini sugerida | NOMBRE | Líneas | Nota |
|---|---|---|---|---|
| `RUSS` | Orus | "Russ" | 5 | 61, cansado, seco, cariñoso a la fuerza |
| `COREY` | Fenrir | "Corey" | 4 | 29, inseguro, sin dormir; no es arrogante |
| `DOT` | Sulafat | "Dot" | 2 | cartera jubilada, cálida y filosa |
| `JUNE` | Laomedeia | "June" | 3 | 19, plana, rápida con los números |
| `RAY` | Iapetus | "Ray" | 1 | plomero, sin apuro |

PARES sugeridos: `'ep05': [['RUSS', 'RAY'], ['DOT', 'JUNE'], ['COREY']]`.

## Mapa de escenas
Ya existe: `setCafe` (`lib/sets_comida.js`) para el local de Russ, `cafetera`/`molinillo`, look `cafe` en `lib/tu.js`, `lib/calle.js` + `lib/locales.js`, `lib/particulas.js` (vapor), cocina de noche y `e4c_cafe` (EP04) como referencia.
Nuevo: la calle con los dos locales enfrentados (se usa mucho: armarlo como set), el ex local de teléfonos con el piso abierto y piletas, máquina chica de un grupo, carteles "$2" y "63", bebé en cochecito, sobre de impuestos.

## Fuentes
**Ojo: ninguna página se pudo abrir** (la red del entorno bloquea los sitios). Todo se leyó en extractos del buscador el 29/12/2026. Antes de publicar, alguien tiene que abrir los enlaces. (*) = floja: blog de vendedor, un solo aviso, o no queda claro de cuál de las páginas sale la cifra.

| Dato del guion | Fuentes |
|---|---|
| Alquiler: avisos de $17 a $30/ft² (usamos $2,000 por 900 ft² = $26.67) (*) | https://www.commercialcafe.com/commercial-property/us/pa/pittsburgh/4618-friendship-ave/ · https://www.crexi.com/lease/properties/1211548/pennsylvania-southside-opportunity---1731-east-carson-st |
| Máquina de 2 grupos: nueva $11,380–12,730; usada $8,000–16,000 (*) | https://freshcup.com/products/linea-classic-s-2-group/ · https://www.espressoparts.com/products/la-marzocco-linea-classic-s-2-group-ee-semi-automatic-espresso-machine · https://dipacciusa.com/blogs/news/used-la-marzocco-espresso-machines-buying-guide |
| Molinos $2,095 y $2,199 (*) | https://majestycoffee.com/pages/mahlkonig-vs-mazzer · https://majestycoffee.com/products/mahlkonig-e65s-espresso-grinder-e65s |
| Rangos totales de apertura (la nuestra es de las baratas) | https://merchants.doordash.com/en-us/blog/how-much-does-it-cost-to-open-a-coffee-shop · https://pos.toasttab.com/blog/on-the-line/how-much-does-it-cost-to-open-a-coffee-shop |
| Microcrédito SBA: hasta $50,000, 8–13 %, plazo 7 años (otros dicen 6) | https://www.sba.gov/funding-programs/loans/microloans · https://www.bankrate.com/loans/small-business/sba-microloans/ |
| El condado aprueba los planos antes de obrar; revisión de 6–8 semanas como mínimo | https://www.alleghenycounty.us/Services/Health-Department/Food-Safety/Permits-and-Registration/Permanent-Food-Facility · https://alleghenycounty.us/Services/Health-Department/Food-Safety/Permits-and-Registration/New-Construction-and-Remodel |
| Cambio de uso y tasas de obra ($7 por $1,000) | https://permitplace.com/city-pittsburgh-building-permit/ (*) · https://www.pittsburghpa.gov/files/assets/city/v/1/pli/documents/fees/2026-fee-schedule.pdf |
| Trampa de grasa bajo mesada $950–4,500 (*) | https://greasetraplocator.com/grease-interceptor-cost/ · https://www.septictankhub.com/blog/grease-trap-installation-cost/ |
| Piletas: mano, tres bachas, trapeador (*, guía nacional; no confirmado para Allegheny) | https://www.gofoodservice.com/guides/commercial-sink-sizing-guide · https://www.alleghenycounty.us/Services/Health-Department/Food-Safety/Food-Safety-Regulations |
| Tarjetas: 2.6 % + 15¢ | https://squareup.com/help/us/en/article/5068 · https://www.nerdwallet.com/article/small-business/square-fees |
| Precios: café de filtro $3.65, capuchino ~$4.94, ticket $8.47 (*) | https://pos.toasttab.com/blog/data/toast-restaurant-trends-report-coffee-prices-2026 · https://pos.toasttab.com/blog/on-the-line/how-much-is-a-cup-of-coffee · https://joe.coffee/coffee-industry-trends/ |
| Insumos 25–35 % de la venta (*) | https://freshcup.com/cost-of-goods-and-profitability/ |
| Leche $4.19/galón y café molido $9.33/lb (nov-2026) | https://www.bls.gov/regions/mid-atlantic/data/AverageRetailFoodAndEnergyPrices_USandNortheast_Table.htm · https://fred.stlouisfed.org/series/APU0000717311 |
| Sueldo de mostrador en Pittsburgh: mediana $13.58; barista $13–18 (*) | https://www.bls.gov/regions/mid-atlantic/news-release/2026/occupationalemploymentandwages_pittsburgh_20260710.htm · https://baristalife.co/blogs/blog/barista-pay-in-pittsburgh · https://indeedflex.com/career-hub/cities/pittsburgh/barista |
| Cargas del empleador (7,65 %) y workers' comp obligatorio | https://www.irs.gov/taxtopics/tc751 · https://www.pa.gov/agencies/dli/resources/for-employers-and-educators/workers--compensation-for-employers/libc-200-employer-information |
| Seguro (BOP ~$60–100/mes; usamos $200 con workers' comp) | https://www.moneygeek.com/insurance/business/food/coffee-shop/ · https://www.insureon.com/food-business-insurance/coffee-shops-cafes/cost |
| Servicios ~$600–1,200/mes (*, muy floja) | https://financialmodelslab.com/blogs/operating-costs/coffee-shop |
| Licencia de música | https://boston.gov/departments/entertainment-licensing/avoiding-copyright-infringement |
| Técnico de espresso $100–150/h, un taller $135 (*) | https://tevin-manuel.squarespace.com/articlesservice/2023/9/12/how-much-does-it-cost-to-repair-a-commercial-espresso-machine · https://elephant-cinnamon-fxst.squarespace.com/repair-and-preventative-maintenance |
| Impuesto de autónomos 15,3 % sobre 92,35 % | https://www.irs.gov/taxtopics/tc554 · https://www.nerdwallet.com/article/taxes/self-employment-tax |
| Pensilvania 3,07 % y Pittsburgh 3 % (1 % ciudad + 2 % escuelas) | https://www.pittsburghpa.gov/City-Government/Finances/Taxes · https://www.payroll.pitt.edu/us-tax-information |
| Pittsburgh, primera en cafeterías por habitante (WalletHub 2026) | https://www.axios.com/local/pittsburgh/2026/11/24/coffee-shops-per-capita-pittsburgh · https://streamlinefeed.co.ke/news/orlando-tops-wallethubs-2026-ranking-of-us-coffee-cities (*) |
| Clientes por día, referencia: 70–105 (no se dice) (*) | https://christopholivierconsulting.com/?p=23774 |

## Supuestos ilustrativos
- Personajes, fechas, 190 y 110 pedidos en lo de Russ, $17 de encargada y $15 para entrenar, 45 h en el viejo trabajo, 68 h como dueña.
- Ahorros $30,000; 11 % y 72 meses; alquiler $2,000; equipos, mobiliario, cartel, caja, stock y trámites de la servilleta.
- Obra: plomería y electricidad $14,500, planos $2,500, permisos $1,400, trampa $3,500; dos meses extra de alquiler.
- Ticket $7, insumos 30 %, 85 % paga con tarjeta, latte $5.25, café mayorista $12/lb, vaso $0.25.
- 60 h semanales de equipo a $14; carga del 10 %; servicios, seguro, software, insumos y publicidad.
- Clientes por día de cada mes; repuestos $840 y 6 h de técnico; cartel de $2.
- Impuestos: los 12 meses (mayo–abril) se tratan como un solo año fiscal; amortización lenta (sin bonus ni Section 179, que podrían bajar mucho el impuesto del primer año); sin impuesto federal a las ganancias.
- Ofertas de Russ: $36,000, 35 h de reemplazo; 30 clientes que cruzan, 25 h de refuerzo.

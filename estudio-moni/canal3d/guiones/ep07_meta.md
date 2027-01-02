# EP07 · Vending machines (Tulsa, OK): títulos, miniaturas, fuentes, cierre y Shorts

Guion: `ep07_en.md` (≈1.580 palabras habladas, ≈11 min estimado, como EP06). Números: `python3 ep07_numeros.py`.
Historia: en el cumpleaños de tu hermana Jen, su marido Brock te trata de quebrada y te vende sus 5 expendedoras por $8,000: "$2,000 por mes mientras duermo la siesta". Aparecen la calcomanía estatal vencida, el compresor en julio y el call center con candado. En diciembre llegás una sola vez a los $2,000 y Brock quiere recomprar por $6,000. Ahí Jen apoya su lapicera violeta en el cheque: la libreta es de ella, la ruta la hacía ella hasta que la espalda no dio más, y él vendió para no tener que levantar nada (y se compró una lancha). El número era cierto; lo falso era "pasivo".

## Cuenta corta
- Capital $10,000. Brock $8,000, arranque $830, quedan $1,170.
- Año 1: ventas $20,210, queda $2,278 antes de impuestos a las ganancias; en el banco $4,278 de los $10,000. 436 horas a $5.22/h (mínimo de Oklahoma $7.25; promedio de Tulsa $28.40).
- Costos ocultos ($2,345, más que lo que queda): #1 calcomanías y multa $875 · #2 compresor $780 · #3 mudanza y depósito $690.
- Decisión: aceptar los $6,000 (termina $278 arriba, $0.64/h) o seguir a medias con Jen (año 2 estimado $6,693; $3,346 cada una, $16.09/h).

## Títulos (Probar y comparar)
1. **POV: Your Brother-in-Law Sold You His "Passive Income" Vending Machines for $8,000**
2. **Your Life as a Vending Machine Owner (He Swore It Made $2,000 a Month)**

Qué rinde hoy en el tema (YouTube Data API, consultado el 2/1/2027; vistas de ese momento):
| Video | Vistas | Qué se toma |
|---|---|---|
| "Buying an $8,500 Vending Machine Route: Reality vs. Internet Math at Every Level" (Every Level HQ, nov 2026) | 214.000 | precio concreto + promesa contra realidad |
| "POV: You Start With One Vending Machine" (BGBID, nov 2026) | 110.000 | POV y una pérdida personal al arrancar |
| "How Much My Vending Machines Made In 1 Year (Real Results)" (Financial Wolf, abr 2026) | 65.000 | un año, plata real |
| "Your Life at Every Level of Owning a Vending Machine Business" (Penny Wise, dic 2026) | 5.800 | la fórmula "Your Life" rinde menos en este tema |

Lo nuevo frente a ellos: hay una persona contra VOS (ninguno de esos cuatro la tiene en el título). Los canales chicos con "broken machine" y "then they laid you off" tienen menos de 300 vistas: no conviene ir por ahí.

## Miniaturas (TÚ + antagonista + papel + número grande; legible a 160 px)
1. **A:** TÚ a la derecha, cara seria, con las cinco llaves; BROCK a la izquierda recostado sonriendo, con el chaleco de pesca; atrás una máquina con precinto rojo. Número en oro **$8,000**; texto **PASSIVE INCOME?**
2. **B:** primer plano de BROCK señalando con el dedo por encima de la torta; TÚ en shock; la libreta con **$2,000** rodeado en violeta. Número en oro **$8,000**; texto **HE LIED** (o, si se prefiere no decir que mintió sobre el número, **BROKE, HE SAID**).

## Descripción de YouTube
> Your brother-in-law calls you broke over your sister's birthday cake, then sells you his "passive income" vending route for $8,000. Tulsa, Oklahoma.
>
> Every dollar of the first year: the state sticker nobody mentioned, the compressor in July, the padlock in September, and what your hour actually paid. Then your sister puts her pen down. Would you sell the route back or split it with her?
>
> (Poner los capítulos con los tiempos reales del render.)
>
> SOURCES: pegar la lista de abajo.
>
> This is an illustrative story. The characters, locations, sales per machine, the inspection, the repair, the closure and the buy-back offer are part of the story. Costs are estimates; fees, rules and prices change and every business is different. Results are shown before income taxes. Educational content, not financial, legal or tax advice.
>
> #vendingmachine #passiveincome #POV #smallbusiness #tulsa

**Etiquetas:** POV, vending machine business, vending machine route, passive income, how much does a vending machine make, vending machine startup costs, side hustle, small business, hidden costs, brother in law, Tulsa, animation.

## Cierre para la pantalla final (unos 8 s, sin voz)
Va después de "Card or coins, Brock." (está marcado como `[ESC CIERRE]` en el guion). De noche, TÚ y JEN se van en la camioneta por la Ruta 66 con una máquina atada atrás que se bambolea; pasan luces de neón, la cámara sube despacio y en el mapa de Tulsa se encienden los cinco pines. Siempre hay algo moviéndose; sin texto, sin HUD y sin caja; los dos tercios de la derecha tranquilos para los elementos de YouTube. La música sigue y se apaga al final. Dejar 0,5 s de respiro entre la última frase y el primer elemento de pantalla final.
Para los Shorts no va: terminan en el remate.

## Shorts: dónde se puede cortar (líneas de `partir_guion.py`)
Publicar después del largo, con el largo como video relacionado. Dato o giro cerca del segundo 4-5; terminan en el remate.

| Short | Gancho | Líneas | ≈ | Remate |
|---|---|---|---|---|
| s1 | Your brother-in-law calls you broke | s00_l00–l05 | 25 s | "The two thousand is real." |
| s2 | The sticker on the machine | s03_l00–l07 | 55 s | "Eight hundred seventy-five dollars." |
| s3 | The chain on the door | s06_l00–l03 | 25 s | "He sold you the route in January." |
| s4 | Whose handwriting is it? | s07_l02–l08 | 55 s | "...and I had a back." |
| s5 | Family price | s09_l07–l09 | 10 s | "Card or coins, Brock." |

## Voces (agregar a `VOCES`/`NOMBRE`/`PARES` de `voz/voces_ep.py`)
| Clave | Voz Gemini sugerida | NOMBRE | Líneas | Nota |
|---|---|---|---|---|
| `BROCK` | Zubenelgenubi | "Brock" | 10 | 41, relajado, sobrador; se achica al final |
| `JEN` | Autonoe | "Jen" | 8 | 38, tranquila y seca; firme desde la lapicera |
| `PRUITT` | Schedar | "Inspector" | 3 | plano, paciente |
| `DALE` | Algenib | "Dale" | 1 | gomero, ronco |

PARES sugeridos: `'ep07': [['BROCK', 'JEN'], ['PRUITT', 'DALE']]`.

## Mapa de escenas
Ya existe: cocina de noche (EP01), lavadero y `maquinaCambio` (`lib/sets_lavanderia.js`, base para las expendedoras), `monedas` (`lib/props.js`), `monedasVuelan` (`escenas/ep01_n2.js`), mapa en miniatura (`e2a_mapa_austin`), termómetro (`escenas/ep01_n2.js`), torta y `cajaTorta` (`escenas/ep01_n3.js`), `perro` (`escenas/ep06_n1.js`).
Nuevo: máquina expendedora de bebidas y de snacks, comedor de Jen, camioneta con carretilla, sala del call center y puertas con candado, gomería, motel con cartel de Ruta 66, fondos de taller y estudio de danza, precinto rojo, calcomanía, libreta con tinta violeta, look `vending` en `lib/tu.js`.

## Fuentes
**Ojo: ninguna página se pudo abrir** (la red del entorno bloquea los sitios; para abrirlas hay que permitir al menos `oklahoma.gov`, `law.justia.com`, `www.law.cornell.edu` y `www.bls.gov`). Todo sale de extractos del buscador del 2/1/2027; lo único consultado en vivo fue la API de YouTube. Antes de publicar, alguien tiene que abrir los enlaces, sobre todo los de la calcomanía. (*) = floja: blog, vendedor, una sola fuente o fuentes que no coinciden.

| Dato del guion | Fuentes |
|---|---|
| Calcomanía: $75 por año y por máquina que toma monedas de 25¢ o más, en lugar del impuesto a las ventas | https://oklahoma.gov/content/dam/ok/en/tax/documents/resources/rules-and-policies/agency-rules/2025/Chapter_25-Coin_Operated_Vending_Devices-2025.pdf · https://law.justia.com/codes/oklahoma/title-68/section-68-1503/ · https://www.law.cornell.edu/regulations/oklahoma/OAC-710-25-1-2 |
| Año de la calcomanía de julio a junio; mitad de precio si se compra entre enero y junio | https://oklahoma.gov/content/dam/ok/en/tax/documents/resources/publications/infographics/CoinDecalCatalog-2025.pdf · https://oklahoma.gov/content/dam/ok/en/tax/documents/forms/businesses/general/COP-20001.pdf |
| Sin calcomanía: el arancel completo más $100 por máquina, y la pueden precintar | https://law.justia.com/codes/oklahoma/2021/title-68/section-68-1506/ · https://regulations.justia.com/states/oklahoma/title-710/chapter-25/section-710-25-1-10 · la guía de calcomanías 2025 |
| LLC en Oklahoma $100 (certificado anual $25) | https://law.justia.com/codes/oklahoma/title-18/section-18-2055/ · https://oklahoma.gov/sos/businesses/business-services/fees.html |
| Permiso de impuesto a las ventas $20 más cargo de gestión | https://oklahoma.gov/business/operate/licenses-and-permits.html · https://www.taxjar.com/blog/register-sales-tax-permit-in-oklahoma |
| Máquina usada ~$1,200 a $3,000 (*) | https://www.vendsoft.com/how-much-does-vending-machine-cost/ · https://pinpoint-vending.com/blog/how-much-does-a-vending-machine-cost · https://vendbuddy.io/blog/combo-vending-machine-price |
| Venta media por máquina $6,284 al año (~$524 al mes), censo de NAMA; es una proyección para 2023 | https://namanow.org/wp-content/uploads/NAMA-Census-FINAL.pdf |
| Lata de Coca a ~53¢ ($18.48 las 35) (*, precios que varían) | https://www.samsclub.com/p/coke-coca-cola-soda-35-12-oz-cans/prod11640583 · https://cooklist.com/product/coca-cola-35-pk-730745 |
| Producto 40–55 % de la venta (usamos 48 %; no se dice el porcentaje) (*) | https://www.vendingcircle.com/articles/wholesale-vending-snacks-guide-2026 · https://wendor.ai/how-to-price-vending-machine-products/ |
| Comisión al local 5–25 % (*) | https://vmfsusa.com/blogs/business/commission-vs-rent-vs-free-placement · https://vendingexchange.com/vending-machine-locators/vending-location-commission-explained |
| Lector de tarjetas $329, $9.95 al mes y 5.95 % | https://store.cantaloupe.com/products/g11-chip-kit · https://store.cantaloupe.com/products/g11-pulse-card-reader-kit-with-power-supply · https://vmfsusa.com/blogs/business/best-cantaloupe-card-reader |
| Lector de billetes usado ~$149 (*, anuncio suelto) | https://www.ebay.com/shop/validator · https://latestcost.com/vending-machine-repair-cost/ |
| Compresor $450–1,050 (*) | https://vendbuddy.io/blog/vending-machine-compressor-replacement-cost · https://latestcost.com/vending-machine-repair-cost/ |
| Mudanza $250–450 por máquina; depósito $75–175 al mes (*) | https://latestcost.com/vending-machine-move-cost-price/ · https://vmfsusa.com/blogs/business/relocate-vs-pull-the-machine-vending-decision-guide |
| Una máquina pesa 400–900 libras (*) | https://latestcost.com/vending-machine-move-cost-price/ · https://lugg.com/vending-machine-movers |
| Reparaciones $200–600 por máquina y año (año 2) (*) | https://vendbuddy.io/blog/vending-machine-repair-costs · https://vendingcore.com/how-much-does-it-cost-to-maintain-a-vending-machine/ |
| Seguro de responsabilidad ~$38 al mes (no se dice) | https://www.insureon.com/retail-business-insurance/vending-machine-operators/cost · https://www.insuranceopedia.com/business-insurance/vending-machine-business-insurance-cost |
| Máxima normal de julio en Tulsa 93.6 °F | https://www.weather.gov/tsa/climo_tulcli07 · https://www.weather.gov/tsa/climo_tuljulstemp |
| Nafta en Oklahoma $2.77 al 28/12/2026 (no se dice) (*, una fuente) | https://www.advisorperspectives.com/dshort/updates/2026/12/30/gasoline-prices-end-2026-at-10-month-low |
| Salario mínimo de Oklahoma $7.25 (la suba se votó en contra el 16/6/2026) | https://www.kgou.org/politics-and-government/2026-06-16/ballot-provision-to-raise-oklahomas-minimum-wage-fails · https://news.bloomberglaw.com/daily-labor-report/oklahoma-voters-reject-measure-to-raise-states-minimum-wage |
| Sueldo promedio por hora en el área de Tulsa $28.40 (mayo 2025, BLS) (una fuente, oficial) | https://www.bls.gov/regions/southwest/news-release/occupationalemploymentandwages_tulsa.htm |

## Lo que conviene verificar antes de publicar
1. **Permiso de salud o licencia municipal en Tulsa** para vender bebidas y snacks envasados en máquina: las fuentes se contradicen (la ficha de eventos del Tulsa Health Department pide permiso hasta para bebidas envasadas). No está en las cuentas. Teléfono que dan: (918) 595-4300.
2. **Multa por falta de calcomanía:** el guion cobra $75 + $100 por máquina. Confirmar que se cobra el arancel completo y no el de medio año ($37.50).
3. **$75 vigente:** hay un proyecto (SB 47) que bajaba a $50 las de música y entretenimiento; no se pudo confirmar si salió ni si toca a las de venta.
4. Que el permiso de venta y la LLC no hayan cambiado de precio.

## Supuestos ilustrativos
- Personajes, lugares, la libreta, los $8,000 y la oferta de $6,000, la lancha.
- Ventas por máquina y por mes, y la suba con los lectores; mitad de las ventas con tarjeta en las máquinas con lector; lata a $1.50.
- Primer stock $620, carretilla y cerraduras $90.
- El inspector y las cinco calcomanías vencidas; compresor $780 y 12 días; cierre del call center; 2 mudanzas a $300 y depósito $90; lector de billetes $149.
- Nafta: 70 millas por semana y 22 mpg; sin desgaste del auto.
- Horas: 5 de ruta, 2 de compras y 1 de cuentas por semana, más 20 en el año (436).
- Año 2: $1,900 de venta por mes, reparaciones $1,000, a medias y con las horas repartidas.
- Resultados antes de impuestos a las ganancias y al trabajo por cuenta propia; tampoco se descuenta la amortización de las máquinas (el impuesto depende de cómo la haga el contador y no se calculó).

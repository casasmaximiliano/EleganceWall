# EP06 · Cleaning business (Louisville, KY): títulos, miniaturas, fuentes y Shorts

Guion: `ep06_en.md` (113 líneas, ≈1.700 palabras habladas, ≈11 min estimado). Números: `python3 ep06_numeros.py`.
Historia: dejás el mostrador de la agencia de seguros de Gail un viernes 4:55 y ella se ríe: "¿Con qué?". Querés demostrarle que se equivocó; al año le estampás la ganancia en el escritorio y abre el cajón: hace veinte años empezó lo mismo con $400 y la dejó. Se rió porque te escuchó decir su propia frase. No hay rival enfrente, ni hijo del jefe, ni oferta para volver; la decisión es contratar o no a tu amiga.

## Cuenta corta
- Capital $500. Kit $422, quedan $78 (seguro $51 o nafta: elegís nafta).
- Año 1 (enero a diciembre): 308 casas, ventas $45,240, queda $36,177 antes de impuestos; después de impuestos (sin federal) $29,546 contra $28,837 del escritorio: +$709, sin plan de salud ni vacaciones pagas. $20.08/h contra $16.
- Costos ocultos: #1 el rociador de vinagre sobre mármol $650 · #2 el alternador y la grúa $935 · #3 el 6 % de Kentucky pasados los $12,000: $1,076.
- Decisión: sola, o contratar a Tasha (30 h a $15; costo $27,108; empata con 18 casas extra por mes; 24: +$9,410; 12: −$8,849).

## Títulos (Probar y comparar)
1. **POV: Your Boss Laughed When You Quit. So You Started a Cleaning Business With $500**
2. **Your Life as a House Cleaner (Your Old Boss Is Still Laughing)**

## Miniaturas (TÚ + antagonista + papel + número grande; legible a 160 px)
1. **A:** TÚ (remera amarilla, guantes, balde, cara seria) a la derecha; GAIL a la izquierda riéndose detrás del escritorio, anteojos en la mano. Número en oro **$500**; etiqueta **YOUR BOSS**.
2. **B:** primer plano de TÚ en shock con el rociador en la mano; atrás la isla de mármol con la mancha y GAIL riéndose en un recuadro. Número en oro **$500**; texto **SHE LAUGHED**.

## Descripción de YouTube
> Your boss laughed when you quit. "Cleaning houses? With what?" With $500, in Louisville, Kentucky.
>
> Every dollar of the first year: the spray bottle that cost more than January left you, the morning the car died, and the sales tax line you crossed without noticing. Then you find out why she really laughed. Would you hire your friend for year two?
>
> (Poner los capítulos con los tiempos reales del render.)
>
> SOURCES: pegar la lista de abajo.
>
> This is an illustrative story. The characters, houses per month, the damage, the car repair and the year-two plan are part of the story. Costs are estimates; rates and tax rules change and every business is different. Profit is shown before federal income tax. Educational content, not financial, legal or tax advice.
>
> #cleaningbusiness #smallbusiness #POV #louisville #sidehustle

**Etiquetas:** POV, cleaning business, start a cleaning business, house cleaner, how much does a house cleaner make, cleaning business startup costs, start a business with $500, self employed, small business, sales tax, quit your job, hidden costs, Louisville, animation.

## Shorts: dónde se puede cortar (líneas de `partir_guion.py`)
Publicar después del largo, con el largo como video relacionado. Dato o giro cerca del segundo 4-5; terminan en el remate.

| Short | Gancho | Líneas | ≈ | Remate |
|---|---|---|---|---|
| s1 | Your boss laughs when you quit | s00_l00–l02, s01_l04–l07 | 25 s | "Keep your receipts." |
| s2 | Vinegar on marble | s03_l00–l07 | 50 s | "That's more than your whole January left you." |
| s3 | "Where's the sales tax?" | s06_l01–l09 | 50 s | "...to have the bad news." |
| s4 | What was in the drawer | s07_l01–l07 | 55 s | "...crying at work." |
| s5 | The magnet | s09_l07–l09 | 12 s | "It was never very sticky." |

## Voces (agregar a `VOCES`/`NOMBRE`/`PARES` de `voz/voces_ep.py`)
| Clave | Voz Gemini sugerida | NOMBRE | Líneas | Nota |
|---|---|---|---|---|
| `GAIL` | Gacrux (fue Ruth en EP01) | "Gail" | 14 | 58, seca, rápida; se ablanda al final sin llorar |
| `LOIS` | Achernar | "Lois" | 4 | 79, filosa y cariñosa |
| `TASHA` | Callirrhoe | "Tasha" | 4 | floja, graciosa; seria al pedir trabajo |
| `PRIYA` | Despina | "Priya" | 3 | plana, práctica |

PARES sugeridos: `'ep06': [['GAIL', 'PRIYA'], ['LOIS', 'TASHA']]`.

## Mapa de escenas
Ya existe: cocina de noche (EP01), sala `casa` (`ep04_n2.js`), `escritorio` y `lampEscritorio` (`lib/props.js`), `balde`, `baldeTrapeador`, `modelos/sedan`, mapa en miniatura (ver `e3a_mapa`).
Nuevo: escritorio de Gail con reloj y cajón que se abre, cocina de Lois con isla de mármol y manchas, rociador con etiqueta, gato, imán amarillo (balde, sin texto si el motor no lo permite), capó abierto, look `limpieza` en `lib/tu.js`.

## Fuentes
**Ojo: ninguna página se pudo abrir** (la red del entorno bloquea los sitios). Todo sale de extractos del buscador del 30/12/2026. Antes de publicar, alguien tiene que abrir los enlaces, sobre todo los de impuestos. (*) = floja: blog, vendedor, una sola fuente o fuentes que no coinciden.

| Dato del guion | Fuentes |
|---|---|
| Kentucky grava la limpieza residencial al 6 %; el impuesto recae sobre el vendedor | https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=58186 · https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=54687 · https://fynex.ai/home-services/sales-tax/kentucky/ (*) |
| Exentos los primeros $12,000 del año; lo que pasa se grava y en los años siguientes, todo (*, fecha de vigencia contradictoria) | https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=55785 · https://www.lexology.com/library/detail.aspx?g=4a4d33f5-97b9-4fcb-ab6f-1ad63f82f04c · https://kentuckycreditcardprocessing.com/kentucky-sales-tax-on-services/ |
| Seguro de responsabilidad, limpieza de casas ~$51/mes (*, promedio de un vendedor; otros dan hasta $100) | https://insureon.com/cleaning-business-insurance/cost · https://www.moneygeek.com/insurance/business/cleaning/cost/ |
| Limpieza puntual en Louisville ~$168 ($118–232) (*) | https://www.homeadvisor.com/tloc/Louisville-KY/Maid-Service/ · https://www.bark.com/en/us/cleaners/kentucky/ |
| Los ácidos (vinagre) marcan el mármol | https://gsa.gov/real-estate/historic-preservation/historic-preservation-policy-tools/preservation-tools-resources/technical-procedures/removing-etch-marks-in-marble · https://naturalstoneinstitute.org/consumers/care/ |
| Pulido de mármol: $428–1,296 (piedra) y $300–1,200 (*) | https://homeadvisor.com/cost/flooring/restore-and-polish-stone · https://latestcost.com/cost-refinish-marble-countertop-2/ |
| Alternador $747–1,032 | https://repairpal.com/estimator/alternator-replacement-cost · https://www.kbb.com/service-repair-guide/alternator-replacement-costs |
| LLC en Kentucky $40 | https://www.sos.ky.gov/bus/business-filings/Pages/Fees.aspx · https://www.howtostartanllc.com/kentucky-llc/cost-to-form |
| Impuesto mínimo de la LLC (LLET) $175 por año | https://revenue.ky.gov/Forms/Form%20725.pdf · https://bizee.com/llc/kentucky/business-taxes |
| Workers' comp obligatorio con un solo empleado | https://elc.ky.gov/Workers-Compensation/Pages/Security-Compliance.aspx · https://elc.ky.gov/Workers-Compensation/Pages/Employer-Frequently-Asked-Questions.aspx |
| Costo del workers' comp en limpieza ~$114/mes (*) | https://insureon.com/cleaning-business-insurance/cost |
| Autónomos: 15,3 % sobre 92,35 % | https://www.irs.gov/taxtopics/tc554 · https://www.irs.gov/publications/p334 |
| Kentucky 3,5 % (2027: según fuente secundaria) | https://www.kiplinger.com/taxes/kentucky-has-a-new-income-tax-rate · https://www.visaverge.com/taxes/kentucky-state-income-tax-2027-rates-brackets/ (*) |
| Louisville 2,2 % para residentes | https://louisville.edu/finance/payroll/forms/city-county-tax-exemption-2025 · https://help.nfc.usda.gov/bulletins/2026/1769804374.htm |
| Millaje IRS 2027: 76,5¢ (no se dice; se usa en el cálculo) | https://www.irs.gov/newsroom/irs-sets-an-increase-in-the-business-standard-mileage-rate-to-765-cents-per-mile-for-2027 |
| Nafta en Kentucky $3.15 (no se dice) | https://www.chooseenergy.com/data-center/cost-of-driving-by-state/ · https://www.gasbuddy.com/usa/ky |
| Aspiradora comercial de entrada ~$150 (no se dice la marca) | https://www.staples.com/Upright-Vacuums/cat_CL140733/zqldq?pn=2 (*) |
| Sueldo de recepción en Louisville $15–16; limpieza ~$14.83 (no se dicen) (*) | https://www.payscale.com/research/US/Job=Receptionist/Hourly_Rate/43931b17/Louisville-KY · https://stacker.com/stories/kentucky/louisville/lowest-paying-jobs-louisville |
| Tarjeta 2,6 % + 15¢ (no se dice) | https://squareup.com/help/us/en/article/5068 |

## Lo que conviene verificar antes de publicar
1. La regla de los $12,000: texto vigente de KRS 139.470 y si en el año del cruce tributa solo el excedente.
2. Si Kentucky permite calcular el 6 % "incluido en el precio" cuando no se cobró aparte (daría unos $1,015 en vez de $1,076; usamos el número más alto).
3. Tasa de Louisville y si hay mínimos o exenciones para ingresos chicos.

## Supuestos ilustrativos
- Personajes, fechas, $16 en el mostrador, plan de salud, la carta de $19, la libreta de Gail ($400 y $11,400).
- Kit de arranque (salvo el costo de la LLC y la referencia de la aspiradora): trapeador, paños, productos, guantes, caddy, volantes.
- Precio $120 y $150, casas por mes, $7 de insumos por casa, 18 millas por casa más 100 por mes, 24 mpg, 60 % paga con tarjeta, teléfono $40, publicidad $40, mantenimiento del auto $50.
- El mármol ($650), el alternador ($840) y la grúa ($95); las dos casas que se van por el impuesto.
- Horas: 4,5 por casa (3,5 limpiando) y 8 de administración por semana (1.802 en el año).
- Impuestos: se calculan sobre la ganancia usando millaje en vez de gastos reales del auto; sin deducción estándar, sin deducción de medio autoempleo y sin impuesto federal a las ganancias. Mismo criterio para el sueldo de escritorio.
- Tasha: 30 h a $15, 10 % de cargas, $114 de workers' comp; sin contar el tiempo extra de administrarla.

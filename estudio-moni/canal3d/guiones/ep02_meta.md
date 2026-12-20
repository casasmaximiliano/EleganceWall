# EP02 · Food truck (Austin, TX): títulos, miniaturas, descripción y mapa de secciones

Guion: `ep02_en.md` (1.794 palabras habladas, ≈10–11 min a ritmo de EP01). Números: `python3 ep02_numeros.py`.
Personajes con voz (reutilizan voces de EP01; agregar a `VOCES`/`NOMBRE`/`PARES` de `voz/voces_ep.py` al generar):
- `ROSA` → Leda (voz de Dani), NOMBRE "Rosa". 2 líneas.
- `LA INSPECTORA DE BOMBEROS` → Kore (voz de la inspectora), NOMBRE "Inspector". 1 línea.
- `GRANT` → Sadaltager (voz del hombre de la oferta), NOMBRE "Grant". 3 líneas.
- PARES sugeridos: `[['ROSA', 'LA INSPECTORA DE BOMBEROS'], ['GRANT']]`.

## Títulos (Probar y comparar)
1. **POV: You Open a Food Truck With $75,000** (fórmula "With $X", 1,97×)
2. **Your Life as a Food Truck Owner (Every Real Dollar)** (fórmula "Your Life as a X Owner", 2,0×)

## Miniaturas (2 conceptos; diorama 3D + un número; legible a 160 px)
1. **"$75,000"**: el food truck de `set_foodtruck` en 3/4 a mediodía, asfalto con aire que tiembla, el aire acondicionado del techo largando humo; TÚ en la ventanilla con cara de shock (manos en la cabeza). **$75,000** en oro enorme arriba a la izquierda. Cielo blanco-amarillo quemado; sin otras palabras.
2. **"THE CHEAP PART"**: el camión chico a la izquierda con etiqueta **$45,000**, y a la derecha una pila altísima de facturas/recibos (commissary, propano, festival 20 %) que lo tapa, con **$63,539** en oro. TÚ arriba de la pila mirando para abajo. Máximo 3 palabras: "THE CHEAP PART?" en blanco con borde tinta.

## Descripción de YouTube
(Copia de `youopen/publicar/ep02/descripcion.txt`, que es la que se sube; capítulos ya ajustados al render.)
> You have $75,000. A used food truck costs $45,000. No landlord, no lease, just a grill and a window. So you open a food truck in Austin, Texas… and find out the truck is the cheap part.
>
> In this episode: the fire inspection you fail before opening day, the commissary your Austin food truck has to be tied to, a summer of 100-degree days, and the 20% a festival takes off the top. Then an offer: $40,000 cash for your truck. Would you sell?
>
> 0:00 Cold open
> 0:23 The premise
> 0:57 Level 1: The setup
> 2:32 Level 2: Opening month
> 3:34 Hidden cost #1: The commissary
> 5:00 Hidden cost #2: The heat
> 6:21 Level 5: The math
> 7:38 Hidden cost #3: The cut
> 9:06 Level 7: The decision
> 9:50 Year one: the real P&L
> 10:38 Close
>
> SOURCES (every number in the video):
> - Used truck $40,000–$80,000; permits: https://squareup.com/us/en/townsquare/food-truck-cost
> - Used truck ~$46,800 (2026): https://www.restroworks.com/blog/food-truck-cost/
> - New fitted truck $75,000–$200,000: https://merchants.doordash.com/en-us/blog/how-much-does-a-food-truck-cost
> - Average startup ~$100,000: https://www.joinhomebase.com/blog/how-much-does-it-cost-to-start-a-food-truck
> - Wrap $2,500–$5,000: https://www.profitableventure.com/cost-wrap-food-truck/
> - Fire suppression for a food truck $2,000–$6,500: https://mobilefoodmath.pages.dev/guides/food-truck-fire-suppression-system
> - Texas DSHS mobile food vendor license, Type III ($876 + $500 pre-licensing inspection, since July 1, 2026): https://www.dshs.texas.gov/retail-food-establishments/mobile-food-vendors
> - Commissary rules for Texas food trucks (HB 2844; exemption only for fully self-contained trucks): https://capitol.texas.gov/tlodocs/89R/analysis/html/HB02844H.htm
> - Austin Fire mobile vending inspection $222 / re-inspection $148/h, 2-hour minimum (FY26): https://www.austintexas.gov/sites/default/files/files/Fire/Prevention/FY26-Approved-Fee-Schedule.pdf
> - Austin commissary $1,000–$1,500/month: https://roaminghunger.com/blog/19663/austin-food-truck-rentals
> - Food truck park spot, Austin, $1,000/month: https://neuhausre.com/properties/austin/10014-lamar-blvd-02441804040000/
> - Fuel & propane, insurance, maintenance (monthly ranges): https://pos.toasttab.com/blog/on-the-line/food-truck-monthly-expenses
> - Average food truck margin 6–9%: https://pos.toasttab.com/blog/on-the-line/taco-truck-revenue
> - Average ticket $12–$18: https://dojobusiness.com/blogs/news/food-truck-average-ticket
> - Food cost 25–35%: https://dojobusiness.com/blogs/news/food-truck-profit-margins
> - Card fees (Square in-person 2.6% + 15¢): https://squareup.com/help/us/en/article/6109-processing-fees
> - Cook wages (BLS, May 2025, restaurant cooks median $17.98/h): https://www.bls.gov/ooh/food-preparation-and-serving/cooks.htm
> - Employer payroll tax 7.65%: https://www.irs.gov/taxtopics/tc751
> - Event fees (10–25% typical, 20% contracts, $250 + 10%): https://www.ticketfairy.com/blog/vendor-revenue-share-vs-stall-rental-weighing-risk-and-reward-for-food-festivals
> - Austin 100°F days (29/yr normal 1991–2020): https://www.weather.gov/media/ewx/climate/ATTtemprankings.pdf
> - ~44/yr since 2020: https://www.yahoo.com/news/articles/often-does-austin-hit-100-215006990.html
> - Austin food trucks in the heat (−20% sales, 10–20° hotter inside): https://communityimpact.com/austin/central-austin/business/2023/08/16/austin-area-food-trucks-struggle-in-scorching-heat
> - AC repair $250–$700: https://www.fixr.com/costs/central-air-conditioner-repair
>
> This is an illustrative story. Amounts sit inside published ranges, but customers per day, events, weather on specific days, the offer and the characters are part of the story. Every real business is different. Educational content, not financial or investment advice.
>
> Next episode: you open a laundromat.
>
> #foodtruck #smallbusiness #POV #entrepreneur #austin

## Mapa de secciones → qué se ve (para el plan de tomas; ~150 tomas como EP01)
Reutilizable tal cual de EP01 (cambiando look/props por parámetro): `n1_cocina_noche`, `n1_laptop`, `n1_noche_libreta`, `n1_mapa_playa` (como mapa de Austin), `n1_total`, `n1_breakeven`, `n1_brindis`, `n1_tu_sonrie`, `n1_tu_guino`, `n1_timelapse_sol`, `n2_extracto_banco`, `n2_fuga_monedas`, `n2_columnas_caja`, `n2_lluvia_calle`, `n2_split`, `n2_octubre_roja`, `n3_tu_libros_medianoche`, `n3_tu_primer_plano`, `n3_decision`, `n3_hombre_oferta` (como Grant), `n3_pyl`, `n3_mayo_fila_vuelve` (como abril), `n2_inspectora` (base para la inspectora de bomberos). Teaser: equivalente a `n3_food_truck_teaser` con `set_lavadero`.

| # | Sección | Qué se ve | Base 3D |
|---|---|---|---|
| 0 | COLD OPEN | Luz que se enciende sobre el camión sin wrap; montaje de wrap/toldo/menú; caja $75,000; teaser de los 3 costos (galpón de noche, termómetro 104°, pulsera de festival) | `set_foodtruck` + insertos nuevos |
| 1 | THE PREMISE | Cocina de noche con laptop (listado de camiones); callout $13 → $4,16; camión girando $45k vs $100k; mapa de Austin con pins | `n1_cocina_noche`, `n1_laptop`, `n1_cono_gira` (con el camión), `n1_mapa_playa` |
| 2 | LEVEL 1 · THE SETUP | Lote de camiones usados; recibo que imprime (camión, wrap, permisos, inspección); inspectora de bomberos con linterna en la campana; sello FAIL; calendario +9 días; barras $45,000 vs $15,100; entrevista a Rosa en mesa de picnic | `set_foodtruck` (mesa), `n1_permisos`, `n1_total`, `n1_dani_entrevista` (Rosa), `n2_inspectora` |
| 3 | LEVEL 2 · OPENING MONTH | Ventanilla que sube; contador 41 clientes; callout por ticket $13/−4,16/−0,49 → $8,45; recibo mensual; fila que crece; abril +$3,821; choque de palmas | `set_foodtruck` (fila), `n1_dia_apertura`, `n1_cono_costo`, `n1_facturas`, `n1_brindis` |
| 4 | HIDDEN COST #1: THE COMMISSARY | Camión entrando a un galpón con luces de sodio a las 11 p.m.; manguera de aguas grises; etiqueta REQUIRED BY STATE; barras $12,000 vs $45,000 (27 %); 90 min/396 h; Grant en la ventanilla; rally bajo tormenta; barras $250 vs $473 | **Nuevo: set commissary** (galpón + piletas + tanques; se puede armar con `set_darkkitchen`); `n2_lluvia_calle` |
| 5 | HIDDEN COST #2: THE HEAT | Plaza a mediodía con aire que tiembla; termómetro 104°; tarjeta NWS 29/44 días; Rosa con toalla dentro del camión; plaza vacía; barras 56 → 45 (−20 %); el aire del techo larga humo; julio −$256 (primer rojo) | `set_foodtruck` luz `mediodia`, `n2_compresor_humo` (adaptado al AC del techo), `n2_ola_calor`, `n2_octubre_roja`, `n2_dani_agotada` (Rosa) |
| 6 | THE MATH | Septiembre fresco; caja $29,608; libreta de noche; barra del camión $45,000 vs barra apilada que crece hasta $63,339 (+$18,339); camión nuevo brillante $100,000; break-even 37/día; camión solo bajo farola | `n1_noche_libreta`, `n2_columnas_caja`, `n1_breakeven` |
| 7 | HIDDEN COST #3: THE CUT | Grant con pulsera; festival con escenario, banderines y filas; contador 2,160; recibo 20 % −$5,616; callout $8,45 → $5,85; Grant contando billetes en carpa; línea de 12 meses; enero gris; TÚ en el commissary otra vez | **Nuevo: festival** (`set_foodtruck` + escenario, banderines y 3 camiones más); `n3_calle_invierno` (sin nieve), commissary |
| 8 | THE DECISION | Grant golpeando el costado del camión; callout $45,000 → $40,000; split plan A/plan B; caja $50,207 + $40,000 = $90,207; flashback del festival; TÚ niega | `n3_hombre_oferta`, `n2_split`, `n3_decision` |
| 9 | YEAR ONE · P&L | Línea de 12 meses; recibo P&L; 19¢ vs 6–9¢; barras −$60,100 vs $39,871 → −$20,229; $12.78/h vs $18; mapa ida y vuelta parque ↔ commissary | `n3_pyl`, `n1_mapa_playa` |
| 10 | CLOSE | Abril otra vez, ventanilla, la fila vuelve; Rosa guiña; pregunta "Would you sell?" 1/2; grúa hasta un lavadero (teaser EP03) | `set_foodtruck`, `n3_mayo_fila_vuelve`, `set_lavadero` |

Sets nuevos a pedir: commissary nocturno (galpón con tanques, piletas, luces de sodio) y festival (escenario, banderines, multitud). Lo demás sale de `set_foodtruck` con luces distintas (atardecer, mediodía, gris de invierno) y de tomas EP01 parametrizadas (ver `REUTILIZAR.md`).

## SHORTS (cortes verticales del largo, sin voces nuevas)
1. **"You fail."** (LEVEL 1, de "On inspection day" a "can't sell a single taco", ~30 s). −$3,500 + −$296 en pantalla.
2. **"The kitchen your truck has to sleep in"** (LEVEL 3, de "It's eleven at night" a "Nobody pays you for any of them.", ~45 s).
3. **"Would you sell for $40,000?"** (LEVEL 7 entero, ~45 s), cierra con la tarjeta `pregunta`.

## Teaser EP03
"Next time, you open a laundromat, the business everyone calls passive income, and find out what passive really means." Set: `set_lavadero`.

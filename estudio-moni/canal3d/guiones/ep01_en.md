# EP01 · POV: You Open an Ice Cream Shop With $60,000 (v2)

Alternativa para Probar y comparar: "POV: You Open an Ice Cream Shop That Only Earns 5 Months a Year".
Todos los números salen de `ep01_numeros.py` (python3 ep01_numeros.py). Fuentes al final y en la descripción. v1 en `ep01_en_v1.md`.
Marcas: [ESC] escena 3D · [HUD] gráfico (`lib/hud.js`: recibo, nivel, caja, callout, barras, linea, calendario, subtitulos, pregunta, gancho, etiqueta) · [SFX] sonido · [EV] evento físico · [VOZ 2] línea de un personaje secundario (otra voz TTS). La voz principal (Gemini · Charon) lee solo las líneas sin corchetes; las líneas entre comillas debajo de un [VOZ 2] las dice el personaje.
Sets disponibles: `set_heladeria` (verano | invierno), `heladeria_calle`. No hay SETS.md todavía: los demás planos son pedidos al equipo 3D.
Elenco: TÚ (chibi del canal) · DANI, tu primera empleada · RUTH, la dueña del local · WALT, el proveedor · la INSPECTORA · el HOMBRE DE LA OFERTA.
HUD de caja (`hud.caja`) visible del segundo 2 al final; cada monto dicho entra con su número en pantalla ≥1,5 s; subtítulos cortos con montos en oro.

---

## COLD OPEN (0:00–0:30)
[ESC negro → luz que se enciende sobre el diorama de `heladeria_calle`, órbita 90°] [HUD gancho: $60,000 · íconos cone → arrow → question] [SFX golpe grave + click de luz]
You have sixty thousand dollars. Every cent you saved in six years.
[HUD caja aparece: CASH $60,000] [ESC dolly-in al local vacío con cartel FOR RENT] [SFX ambiente de calle]
And there's an empty corner shop for rent, two blocks from the beach.
[ESC montaje de construcción: vitrina, toldo y cucurucho gigante caen en su lugar] [SFX pop por pieza]
So you do it. You open an ice cream shop.
[HUD caja cuenta hacia abajo → $14,500 · globo −$45,500] [SFX drain]
By opening day, forty-five thousand five hundred dollars are gone.
[ESC primer plano: TÚ tragás saliva]
And that's not the scary part.
[ESC montaje 3×2 s: lector de tarjetas, humo en la vitrina, nieve en la vidriera] [HUD #1 #2 #3 con signo de pregunta] [SFX tic-tac]
Three costs nobody puts in the business plan are coming for you. One of them, every single day.
[ESC grúa hacia arriba sobre el barrio] [HUD "Every number is real · Sources ↓"] [Música: entra el tema]
This is every real dollar of your first year.

## THE PREMISE (0:30–1:30)
[ESC interior nocturno: TÚ en la cocina de tu departamento, laptop, lámpara] [Música: ukelele suave]
It's a Tuesday night in March. You're at your kitchen table with a spreadsheet open.
[HUD callout sobre la laptop: $5.00 → $0.90]
Here's why you picked ice cream. A scoop sells for five dollars. It costs you about ninety cents to make.
[ESC inserto: cucurucho girando, etiqueta de góndola]
No cooking. No grill. No chef. Just freezers, cones and a line of happy people.
[HUD recibo chico: SAVINGS $60,000 · LOAN $0]
You don't borrow a dollar. No bank, no partner. It's all your money.
[ESC plano de mapa: pin en la esquina, ola de la playa a dos cuadras]
The corner gets beach traffic all summer. You walk past it every morning.
[ESC primer plano: TÚ sonriendo, la cámara deriva]
You tell yourself you'll earn it back in one good year.
[HUD #1 #2 #3 se ordenan en una fila, tapados]
You won't see the three hidden costs until they hit. But I'll number them for you as they arrive.

## LEVEL 1 · THE SETUP (1:30–3:45)
[HUD nivel: n 1 · icon store · sub $45,500 · of 7] [SFX stinger]
[ESC `heladeria_calle`, abril, día nublado, el local vacío con persianas]
It's April. Fifty-five degrees and windy. You meet the landlord on the sidewalk.
[VOZ 2 · RUTH, la dueña del local]
"Five-year lease. Twenty-five hundred a month. And you sign the personal guarantee. Everyone does."
[HUD etiqueta lower: RUTH · LANDLORD]
A personal guarantee means that if the shop can't pay, you pay. With your own savings.
[HUD recibo grande, imprime línea a línea: key −$7,500] [SFX impresora]
She wants two months of deposit plus the first month. Seven thousand five hundred dollars.
[ESC corte de techo: interior vacío, cables colgando]
The space used to be a phone repair store. There's no sink, no drain, no outlet for a freezer.
[HUD recibo: build −$18,000] [ESC montaje: plomero, caños que caen en su lugar]
Plumbing and build-out: eighteen thousand dollars. That's the biggest line on the receipt, and you can't even see it once it's done.
[ESC inserto: vitrina de doce gustos usada, etiqueta 3D $4,500 vs $8,500 tachado]
You find a used twelve-flavor dipping cabinet for four thousand five hundred. New, it would be eight thousand five hundred.
You save four thousand dollars. Remember that number.
[HUD recibo: permits −$2,000 · receipt −$1,500]
Permits and licenses: two thousand. A point-of-sale system and a card reader: fifteen hundred.
[HUD recibo: supplies −$3,000 · cone −$4,000]
Scoops, blenders and a waffle-cone iron: three thousand. Your first load of ice cream, cones and cups: four thousand.
[HUD recibo: store −$5,000] [ESC el cartel con el cucurucho se enciende]
Tables, chairs, and a sign big enough to read from the beach: five thousand.
[HUD recibo TOTAL −$45,500 · caja $14,500] [SFX drain]
Forty-five thousand five hundred dollars. You have fourteen thousand five hundred left. That's your safety net.
[ESC TÚ entrevistando a DANI en una mesa del local vacío]
Last thing. You need people. You hire Dani, nineteen, who worked two summers at a snack bar.
[VOZ 2 · DANI, tu primera empleada]
"I can do every weekend. And I already know how to roll a waffle cone."
[HUD callout: staff $15/h · 400 h/mo]
You hire her and one more person, at fifteen dollars an hour. Four hundred hours a month between the two of them.
[ESC TÚ dando vuelta el cartel CLOSED → OPEN] [SFX campanita de puerta]
On the first of May, you flip the sign.

## LEVEL 2 · OPENING MONTH (3:45–5:45)
[HUD nivel: n 2 · icon cone · sub MAY] [SFX stinger]
[ESC `set_heladeria` verano, pero vacío; cielo gris por la vidriera] [Música: marimba que se apaga]
Opening day is sixty-one degrees and cloudy. You sell thirty-eight cones. All day.
[ESC primer plano: TÚ mirando el reloj, Dani limpiando un mostrador que ya está limpio] [HUD callout: $190 vs −$333/day]
You do the math in your head. Thirty-eight cones is a hundred and ninety dollars. Just keeping the doors open costs you three hundred thirty-three dollars a day.
[HUD calendario: +4 days · from rain to sun]
Then the weekend comes, and the sun comes with it.
[ESC plano de fila: chicos, perros, bicis, la fila llega a la vereda] [SFX ka-ching]
[HUD contador de conos → 120/day]
By the end of May, you're averaging a hundred and twenty cones a day.
[HUD callout sobre el cono: $5.00 · $0.90]
Every cone is five dollars. Ice cream, cone and napkin cost you ninety cents.
That looks like four dollars and ten cents of profit on every single one.
[ESC el local de noche, TÚ con la libreta, la cámara deriva]
But the shop has bills before it sells anything.
[HUD recibo mensual: key −$2,500 · staff −$6,000 · power −$900 · −$600]
Rent: two thousand five hundred. Staff: six thousand. Electricity for the freezers: nine hundred. Insurance and everything else: six hundred.
[HUD barra de break-even: fijos $10,000/mes, meta 85 conos/día]
Ten thousand dollars a month before the first scoop. To cover it, you need about eighty-five cones every day. Every month. Including the cold ones.
[HUD calendario: mayo cierra · caja +$4,098] [SFX ka-ching]
May ends. You made four thousand and ninety-eight dollars.
[ESC TÚ y Dani chocando los cucuruchos como un brindis]
You did it. You're a business owner.

## LEVEL 3 · HIDDEN COST #1: THE CARD READER (5:45–7:45)
[SFX silencio 1 s] [HUD nivel: n 3 · icon percent · sub HIDDEN COST #1] [SFX stinger] [Música: bajo, pulso tenso]
[ESC inserto: teléfono con la app del banco]
June. You open your bank statement and something doesn't add up.
[ESC inserto: lector de tarjetas a pantalla completa, alguien acerca un teléfono] [SFX bip]
Eight out of ten customers pay with a card. And every tap costs you two point six percent, plus ten cents.
[HUD callout sobre el lector: −$0.23 por cono]
On a five-dollar cone, that's twenty-three cents. Four point six percent of every sale, gone before you touch it.
[HUD callout: $4.10 → $3.92]
Your four dollars and ten cents of profit per cone is really three ninety-two.
[HUD barras: −$7,428/yr vs key $2,500 ×3]
It sounds tiny. Over the whole year it adds up to seven thousand four hundred twenty-eight dollars.
That's three months of rent, paid to the card company. Nobody sends you an invoice for it. It just never arrives.
[ESC `heladeria_calle`, sábado, nubes negras] [EV lluvia sobre el toldo] [SFX trueno]
Then the last weekend of June, it rains. Saturday and Sunday. Nonstop.
[ESC split screen: la fila de un sábado normal vs la vereda vacía y mojada]
[HUD barras: sun 300 vs rain 70]
A sunny Saturday is three hundred cones. This one is seventy.
[HUD callout: −460 cones · −$2,300]
Two days of rain take four hundred sixty cones away. Twenty-three hundred dollars of sales that never happen.
[ESC primer plano: TÚ en la puerta mirando la lluvia, los freezers zumbando detrás]
And the rent, the staff, the freezers, they all still get paid.
[HUD calendario: junio cierra · caja +$10,363]
June still ends at ten thousand three hundred sixty-three dollars of profit. Without the rain, June would have sold twenty-eight thousand three hundred.

## LEVEL 4 · HIDDEN COST #2: THE COMPRESSOR (7:45–9:45)
[HUD nivel: n 4 · icon fire · sub HIDDEN COST #2] [SFX stinger]
[ESC plano de fila: la fila da la vuelta a la esquina, julio, sol fuerte] [Música: el pulso se acelera]
July. This is the month you dreamed about. Two hundred cones a day.
[HUD contador de conos → 200/day] [SFX ka-ching ×3]
The line wraps around the corner and Dani hasn't sat down since noon.
[VOZ 2 · DANI]
"We need another person. I'm not joking. I scooped through my lunch."
[HUD recibo: staff −$1,300 · July + August]
So you hire a summer helper. Twenty hours a week, thirteen hundred dollars a month, for July and August.
[ESC la INSPECTORA entra con portapapeles; TÚ detrás del mostrador con delantal manchado]
On a Wednesday at eleven in the morning, the health inspector walks in. No warning. There never is.
[ESC inserto: lavamanos tapado con cajas de cucuruchos]
She checks the freezer temperatures. Fine. She checks the hand sink. It's full of boxes of cones.
[VOZ 2 · LA INSPECTORA]
"The hand sink is for hands. I'll be back in ten days. The re-inspection is a hundred and fifty."
[HUD sello: REINSPECTION · −$150] [SFX sello]
A hundred and fifty dollars, for a stack of boxes in the wrong place.
[HUD calendario: julio cierra · caja +$12,046]
July still ends at twelve thousand and forty-six dollars of profit. Your best month ever.
[HUD calendario: +2 weeks · sun] [ESC agosto, termómetro en la vereda: 98°]
August. Heat wave. Ninety-eight degrees outside.
[ESC la fila más larga del año] 
It's Saturday, three in the afternoon. The busiest hour of the busiest day of the year.
[SFX silencio 1 s]
[EV humo saliendo de la vitrina, las luces parpadean, el compresor se apaga] [SFX chispa, compresor que muere]
And the compressor in your used dipping cabinet dies.
[ESC primer plano: TÚ con las manos en la cabeza, los doce gustos derritiéndose]
Twelve flavors start to melt in front of twenty customers.
[HUD recibo: repair −$3,200 · ítems: técnico de urgencia, compresor, inventario perdido]
The emergency visit on a weekend, the new compressor and the ice cream you throw away: three thousand two hundred dollars.
[HUD callout: saved $4,000 → −$3,200]
In April, the used cabinet saved you four thousand dollars. In August, it takes back most of it in one afternoon.
[HUD calendario: agosto cierra · caja +$7,430]
You still make seven thousand four hundred thirty dollars in August. Summer forgives a lot.
[HUD caja: $48,437]
Your bank account says forty-eight thousand four hundred thirty-seven. It feels like you're winning.

## LEVEL 5 · THE MATH (9:45–11:45)
[HUD nivel: n 5 · icon scale · sub THE MATH] [SFX stinger] [Música: piano solo, más lento]
[ESC `heladeria_calle`, primer lunes de septiembre, mochilas pasando]
September. The kids go back to school. The beach empties out on weekdays.
[ESC el camión de WALT en la vereda, cajas de helado bajando]
And your supplier hands you a new price sheet with the delivery.
[VOZ 2 · WALT, el proveedor]
"Everything's up eight percent on the first. Cream, cones, cups. It's not just you."
[HUD callout sobre el cono: $0.90 → $0.97]
Ninety cents a scoop becomes ninety-seven. Seven cents.
[HUD recibo: supplies −$1,373 · Sep–Apr]
From September to April, those seven cents cost you one thousand three hundred seventy-three dollars.
[ESC grúa hacia arriba: plano de mapa, a tres cuadras un local nuevo con globos] [HUD pin con signo de pregunta]
The same week, three blocks away, a frozen yogurt shop opens. Grand opening. Half price for a week.
[ESC split screen: su fila con globos vs tu local a medias]
[HUD barras: Sep −$1,500 · Oct −$1,500 · Nov −$1,000]
He takes fifteen hundred dollars of your sales in September, fifteen hundred in October, and a thousand in November.
[HUD callout: −$4,000 sales → −$3,077 profit]
Four thousand dollars of sales. Three thousand and seventy-seven of them would have been profit.
[HUD calendario: septiembre cierra · +$3,461] [HUD caja: $51,898]
September still makes three thousand four hundred sixty-one. Your account hits fifty-one thousand eight hundred ninety-eight. It's the highest it will ever be.
[ESC tarde de octubre, hojas cayendo, local medio vacío, Dani mirando el teléfono]
October: eighty-three cones a day. Your break-even is eighty-five.
[HUD calendario: octubre cierra · −$385] [HUD caja en rojo por primera vez en THIS MONTH] [SFX moneda que cae]
For the first time, a month ends in the red. Minus three hundred eighty-five dollars.
[HUD linea: 12 meses, se dibuja may → oct]
Here's the math every ice cream shop lives with: the rent doesn't know what season it is.
[HUD barras: sun $30,000 (julio) vs snow $9,000 (enero) · badge −70%]
Your best month sells thirty thousand dollars. Your worst one will sell nine.
[HUD barra de break-even fija en $10,000 sobre las dos barras]
And the ten thousand dollars of fixed costs stay exactly where they are.

## LEVEL 6 · HIDDEN COST #3: WINTER (11:45–13:45)
[SFX silencio 1 s] [HUD nivel: n 6 · icon snow · sub HIDDEN COST #3] [SFX stinger] [Música: drone y piano]
[ESC `set_heladeria` invierno: gustos tapados, abrigo en el perchero, cartel de oferta]
November. Sixty-seven cones a day.
[HUD calendario: noviembre cierra · −$2,308] [SFX drain]
Minus two thousand three hundred eight dollars.
[ESC TÚ y Dani sentados en una mesa vacía, afuera oscurece a las cinco]
Dani asks you the question you've been avoiding.
[VOZ 2 · DANI]
"Are you letting us go for the winter? You can tell me."
[ESC primer plano: TÚ, cara cansada]
You do the numbers. If you let them go, you save money now. And in May, you start over with strangers.
You keep them both. And you cut your own pay to zero.
[ESC inserto: molde de torta helada, cinta de regalo] [Música: una nota cálida entra]
Then you try something. Ice cream cakes for the holidays. Forty dollars each.
[HUD contador: cakes 70] [ESC montaje: tortas que salen por la puerta en cajas]
You sell seventy in December. Two thousand eight hundred dollars.
[HUD callout: cakes +$1,896]
After ingredients, boxes and card fees, the cakes leave you one thousand eight hundred ninety-six.
[HUD calendario: diciembre cierra · −$720 · vs sin tortas −$2,616]
December still loses seven hundred twenty dollars. Without the cakes, it would have lost two thousand six hundred sixteen.
[ESC noche, local cerrado, nieve en la vidriera] [EV las luces de la vitrina zumban solas en la oscuridad]
And here's the cost nobody warns you about.
Your freezers don't care that nobody's buying. They run all night, all winter.
[HUD callout sobre la vitrina: power $900/mo · ×4 = $3,600]
Nine hundred dollars of electricity a month. Three thousand six hundred over the winter, to keep cold a product nobody wants.
[ESC RUTH en la puerta, bufanda, sobre en la mano]
On January first, the landlord stops by.
[VOZ 2 · RUTH]
"Rent's due on the first. Snow doesn't change that."
[HUD recibo: key −$2,500 ×4 = −$10,000]
Four months of winter rent: ten thousand dollars.
[HUD calendario: enero cierra · 60/day · −$3,077]
January: sixty cones a day. Minus three thousand seventy-seven.
[ESC plano de mapa: el local de yogur a tres cuadras con las luces apagadas y un cartel FOR LEASE]
On the way home, you pass the frozen yogurt shop. The lights are off. There's a sign in the window. For lease.
He didn't make it to February.
[HUD calendario: febrero cierra · −$2,693]
February: minus two thousand six hundred ninety-three.
[HUD linea: noviembre → febrero en rojo · total −$8,798]
Four months of winter cost you eight thousand seven hundred ninety-eight dollars.
[ESC interior nocturno: TÚ sola haciendo cuentas a medianoche, la cámara deriva]
You scoop, you clean, you do the books at midnight. And you get paid nothing for any of it.

## LEVEL 7 · THE DECISION (13:45–14:50)
[HUD nivel: n 7 · icon scale · sub THE OFFER] [SFX stinger] [Música: cuerdas cálidas, tensión]
[ESC marzo, primer día de sol, el HOMBRE DE LA OFERTA entra y mira la vitrina]
In March, a man in a good coat walks in, orders one scoop of pistachio and doesn't eat it.
[VOZ 2 · EL HOMBRE DE LA OFERTA]
"Equipment, lease, the name. Forty thousand. Cash."
[HUD callout sobre el contrato: $40,000]
He knows exactly what you know.
[VOZ 2 · EL HOMBRE DE LA OFERTA]
"I always buy in March. Nobody sells in July."
[ESC split screen: plan A (TÚ con una valija y la caja) vs plan B (TÚ detrás del mostrador en verano)]
[HUD caja plan A: $42,715 + $40,000 = $82,715 vs savings $60,000]
Do the math. You have forty-two thousand seven hundred fifteen in the bank. Take his forty thousand and you walk away with eighty-two thousand seven hundred fifteen.
That's twenty-two thousand more than you started with.
[ESC flashback: la fila de julio dando la vuelta a la esquina]
But you think about the line around the corner. About Dani. About the cakes.
[ESC primer plano: TÚ negando con la cabeza]
You say no.
[HUD calendario: marzo cierra · $0] 
March ends at zero. Not a dollar up, not a dollar down.
[HUD calendario: abril cierra · +$3,076] [SFX ka-ching]
April: plus three thousand seventy-six. The sun is back.

## YEAR ONE · THE REAL P&L (14:50–15:40)
[HUD linea completa de 12 meses, total +$31,291] [Música: tema del canal, suave]
[HUD recibo grande P&L, línea por línea: sales $202,900 · supplies −$38,231 · percent −$7,428 · staff −$74,600 · rent −$30,000 · power −$10,800 · −$7,200 · repairs −$3,350 · TOTAL $31,291]
One year. Forty thousand and twenty cones. Two hundred two thousand nine hundred dollars in sales.
Then take out the ice cream, the card fees, the staff, the rent, the freezers, the inspection and a dead compressor.
The shop made thirty-one thousand two hundred ninety-one dollars.
[HUD barras: inversión −$45,500 vs ganancia $31,291 → −$14,209]
You still haven't earned back the forty-five thousand five hundred you spent to open. You're fourteen thousand two hundred nine dollars short.
[HUD barras: you $10.03/h vs staff $15.00/h]
And you worked sixty hours a week, all year. That's ten dollars and three cents an hour. Less than Dani.
[HUD tarjeta de fuente: BLS]
For context: of all the businesses opened in the US in 2013, only thirty-four point seven percent were still open ten years later.
Your neighbor with the frozen yogurt didn't make it one winter.

## CLOSE (15:40–16:10)
[ESC primer día de mayo otra vez, sol, `heladeria_calle`, la fila vuelve; plano idéntico al final de LEVEL 1] [Música: tema del canal]
It's the first of May again. You flip the sign. The line is back.
[ESC Dani atándose el delantal, te guiña un ojo]
And this time, you know exactly what every cone costs.
[HUD pregunta: amount $40,000 · q "Would you take it?" · options 1 ✓ 2 ✗]
So, the man in March. Forty thousand dollars, cash. Would you have taken it? One for yes, two for no. Tell me in the comments.
[ESC grúa hacia arriba, camión de comida cruzando la calle]
Next time, you open a food truck, and find out the truck is the cheap part.
[HUD disclaimer: "Educational story · Not financial advice"]

---

## FUENTES (descripción)
- Startup costs: restroworks.com/blog/how-much-does-it-cost-to-open-an-ice-cream-shop · upmetrics.co/startup-costs/ice-cream-shop
- Monthly revenue & seasonality: pos.toasttab.com/blog/on-the-line/ice-cream-shop-revenue
- Margins & cost per scoop: restroworks.com/blog/ice-cream-margins · dojobusiness.com (ice cream shop food cost)
- Card fees: fitsmallbusiness.com/credit-card-processing-fees-2 (Square in-person 2.6% + 10¢)
- Staff wages: bls.gov/oes/2023/may/oes353023.htm (counter workers, median $14.20/h) · bls.gov/ooh (food & beverage serving workers, median $15.24/h, May 2025)
- Health re-inspection fee: clackamas.us/publichealth/ehfees · fortbendcountytx.gov (environmental health permit fees), both $150
- Supplier prices: fred.stlouisfed.org/series/WPU0234 (PPI, ice cream & frozen desserts); new cost per scoop $0.97 stays inside the published $0.55–$1.20 range
- Ice cream cake prices: herrells.com/cakes-parties/ice-cream-cakes (8-inch $42.90 stock, $48.05 custom)
- Survival: bls.gov/opub/ted/2024 (34.7% of establishments born in 2013 still operating in 2023)
Montos ilustrativos dentro de los rangos publicados; cada local real es distinto. Clima, cantidades de conos por día y personajes son de la historia.

---

## SHORTS (cortes verticales de este largo, sin voces nuevas)
1. **"The compressor dies at 3 p.m."** (LEVEL 4, desde "August. Heat wave." hasta "takes back most of it in one afternoon.", ~40 s). Gancho visual: humo en la vitrina en el segundo 1. Texto en pantalla: −$3,200. Cierre en loop con la fila esperando.
2. **"The 23 cents nobody tells you about"** (LEVEL 3, desde "June. You open your bank statement" hasta "It just never arrives.", ~35 s). Primer plano del lector de tarjetas, callout −$0.23 → barras −$7,428 = 3 meses de alquiler.
3. **"Would you take $40,000?"** (LEVEL 7 entero, desde "In March, a man in a good coat" hasta "You say no.", ~45 s). Termina en la pregunta a comentarios (1 sí / 2 no) con la tarjeta `pregunta` en vertical.

## MINIATURAS (2 conceptos para Probar y comparar; render del diorama 3D + un número; legible a 160 px)
1. **"−$3,200"**: el diorama de la heladería en verano visto en 3/4, humo saliendo de la vitrina y helado chorreando por el mostrador; TÚ en primer plano con cara de shock (manos en la cabeza). Número rojo enorme arriba a la derecha: **−$3,200**. Fondo cielo azul saturado, sin otras palabras.
2. **"$60,000" partido en dos estaciones**: el mismo local en split diagonal, mitad verano (fila, sol, verde) y mitad invierno (nieve, vitrina tapada, vacío); TÚ en el medio detrás del mostrador. Una sola cifra centrada: **$60,000** en blanco con borde tinta, el "$60" sobre verde y el "000" sobre azul frío. Sin palabras.

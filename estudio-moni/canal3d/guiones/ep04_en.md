# EP04 · POV: You Open a Gym With $100,000

Alternativa para Probar y comparar: "Your Life as a Gym Owner (Pray Nobody Shows Up)".
Ciudad: Milwaukee, Wisconsin (gimnasio de barrio de 3.600 pies² en un ex dojo de karate). Todos los números salen de `ep04_numeros.py` (python3 ep04_numeros.py). Fuentes al final y en `ep04_meta.md`.
Marcas: [ESC] escena 3D · [HUD] gráfico (`lib/hud.js`) · [SFX] sonido · [EV] evento físico · [VOZ 2 · NOMBRE] línea de un personaje (otra voz TTS). La voz principal (Gemini · Charon) lee solo las líneas sin corchetes; las líneas entre comillas debajo de un [VOZ 2] las dice el personaje.
Sets: base `setGimnasio` (`lib/sets_servicios.js`), ampliado a SEIS cintas en fila, mostrador con lector de llaveros, molinete o puerta, y EL RELOJ de pared. Falta: consultorio de la dentista pegado (corte por la pared compartida) y fachada DENTIST · GYM · VACUUM REPAIR.
Elenco: TÚ (look `gimnasio`) · HAL, socio 001 (Umbriel) · TESS, la recepcionista (Zephyr) · DR. BRANDT, la dentista (Erinome) · KYLE, el vendedor de software (Puck) · DIANE, la compradora (Vindemiatrix).
Objetos que cuentan la historia: el reloj del gimnasio que cerró (vuelve en los niveles 1, 2, 5, 6 y 7), el llavero 001 de Hal, la tarjeta de tu mamá, la cinta número cuatro.
HUD de caja (`hud.caja`) visible desde "You put a hundred thousand" hasta el final; cada monto dicho entra con su número en pantalla ≥1,5 s; subtítulos cortos con montos en oro.
Supuestos ilustrativos ("in this story"): altas y bajas de cada mes, cuántos no vienen, Hal, la dentista, las llamadas, la oferta y los personajes.

---

## COLD OPEN (0:00–0:34)
[ESC 5:30 p.m., la puerta del gimnasio se abre de golpe; entra gente, y más gente, y más; la cámara retrocede empujada] [HUD contador: 247] [SFX puerta, zapatillas en estampida]
Two hundred forty-seven people pay for your gym. If they all walk in tonight, you're finished.
[ESC grúa: seis cintas, una multitud alrededor; TÚ en el medio con una toalla] [HUD callout: 6 treadmills]
You have six treadmills.
[ESC corte seco: el mismo salón, vacío, una sola cinta andando sola] [SFX silencio, tic-tac del reloj]
So your business runs on a quiet little miracle. Every month, more than half of them pay you, and stay home.
[HUD caja aparece: CASH $100,000 → baja en ráfaga a $1,417] [ESC TÚ contando billetes en el mostrador; afuera, fuegos artificiales de Año Nuevo] [SFX drain]
You put a hundred thousand dollars into this place. By New Year's Eve, you have one thousand four hundred seventeen.
[ESC montaje 3×1,5 s: una tarjeta que rebota en el lector, un taladro de dentista que tiembla, una cola en la vereda nevada] [HUD #1 #2 #3 tapados]
Along the way, you meet three hidden costs. One of them is a dentist.
[ESC una mano de mujer apoya un contrato en el mostrador; el teléfono del gimnasio, al lado, deja de sonar] [HUD callout: $94,800]
And in the spring, someone offers you ninety-four thousand eight hundred dollars, on one condition. Stop calling your own customers.

## THE PREMISE (0:34–1:12)
[ESC cocina de noche, TÚ con el resumen de cuenta y una taza (toma `n1_cocina_noche`)] [Música: piano con humor]
It starts in February, at your kitchen table, with your own bank statement.
[HUD callout sobre la hoja: GYM −$49 · −$49 · −$49 · ×8] [ESC inserto: el dedo baja por la lista]
There it is. A gym. Forty-nine dollars, eight months in a row. You went twice.
[ESC primer plano: TÚ, de la vergüenza a la idea]
A normal person would cancel. You think: I'm on the wrong side of this deal.
[HUD barras: monthly plan $17+ per visit vs 10-visit pass $10] [ESC un socio en una balanza contra una pila de monedas]
Economists studied people like you. Members on a monthly plan were paying more than seventeen dollars a visit. A ten-visit pass cost ten.
[HUD callout: 6,500 members · room for ~300] [ESC maqueta de un gimnasio gigante, un río de muñequitos que no entra por la puerta]
And NPR did the math on Planet Fitness. About sixty-five hundred members per gym. Room for around three hundred.
[ESC un sofá con un muñeco dormido; de su bolsillo sale una moneda que rueda hasta una cinta donde otro corre]
The people on the couch pay for the people on the treadmill.
[ESC TÚ cierra la laptop de golpe]
You never cancel that membership, by the way. You just open your own.

## LEVEL 1 · THE KARATE STUDIO (1:12–2:31)
[HUD nivel: n 1 · icon key · sub $100,000 · of 7] [SFX stinger]
[ESC mapa: Milwaukee, el lago Michigan, pin en el barrio; baja a la fachada: DENTIST · (vacío) · VACUUM REPAIR]
Milwaukee, Wisconsin. Between a dentist and a vacuum repair shop, there's an empty karate studio. Thirty-six hundred square feet.
[HUD recibo: rent $14.52/sq ft + taxes & upkeep $4.83/sq ft = $5,805/month]
Rent, property tax and upkeep come to five thousand eight hundred five a month. Two months down plus the first, and seventeen thousand four hundred fifteen is gone.
[ESC un gimnasio a oscuras con el cartel CLOSED; TÚ y dos hombres sacan cintas en carritos] [HUD callout: 52,000 · 20% down · $925/month · 5 years]
The equipment comes from a gym across town that just closed. Fifty-two thousand dollars, used. Twenty percent down, then nine twenty-five a month for five years.
[ESC el antiguo dueño, flaco y callado, te pone un reloj de pared en los brazos] [SFX tic-tac]
The owner throws in the wall clock for free. You don't ask why he closed.
[HUD recibo, tres renglones que caen iguales: rubber floor −$14,000 · paint, lights, showers, mirrors −$14,000 · sign, permits, key fobs, ads −$14,000] [SFX golpe, golpe, golpe]
Rubber floor, fourteen thousand. Paint, lights, showers, mirrors: fourteen thousand. Sign, permits, key fobs and ads: somehow, also fourteen thousand.
[HUD recibo TOTAL $69,815 · caja: $30,185] [SFX impresora]
Sixty-nine thousand eight hundred fifteen to open the door. Thirty thousand one hundred eighty-five left to keep it open.
[ESC TESS (vincha, chicle, campera de hockey) prueba la silla del mostrador]
At the front desk, you hire Tess. She used to drive the Zamboni at the ice rink. Seventeen ninety-five an hour.
[VOZ 2 · TESS, la recepcionista]
"So my job is to smile at people who aren't coming back."
[HUD etiqueta lower: TESS · FRONT DESK]
[HUD callout: $49 / month · U.S. median $38 · average $69]
You charge forty-nine a month. The national median is thirty-eight, the average is sixty-nine. No long contract.
[ESC la mesa de preventa en la vereda; HAL (71, gorra de chofer) firma primero; Tess le da el llavero 001]
A hundred thirty people sign up before you even open. Member number one is Hal. Seventy-one, retired bus driver.
[VOZ 2 · HAL, el socio 001]
"Put me down for every morning. Thirty-four years driving a bus. I have never once been late."
[HUD etiqueta lower: HAL · MEMBER 001]

## LEVEL 2 · THE SLEEPERS (2:31–3:41)
[HUD nivel: n 2 · icon calendar · sub MAY] [SFX stinger]
[ESC primero de mayo, 5 a.m., todavía oscuro: HAL esperando en la puerta con un termo; TÚ llega corriendo con las llaves]
May first, five a.m. Hal is there before you are.
[ESC timelapse: primera semana, salón lleno; tercera semana, tres personas y el reloj] [SFX el bullicio se apaga, queda el tic-tac]
The first week, you can't find a free bench. By the third week, you can hear the clock.
[HUD recibo: fixed costs $12,833/month · one member, after card fees $47.28]
A month costs you twelve thousand eight hundred thirty-three dollars before anybody sweats. Each membership leaves you forty-seven twenty-eight.
[HUD barra de equilibrio: 172 / 285 members]
To break even, you need two hundred eighty-five paying members. You have a hundred seventy-two.
[HUD calendario: mayo cierra · −$3,909] [SFX moneda que cae]
May: minus three thousand nine hundred nine.
[ESC videollamada en la tablet del mostrador: KYLE, sonrisa enorme, auriculares; TÚ y Tess miran]
The company that sold you the billing software calls to help. His name is Kyle.
[VOZ 2 · KYLE, el vendedor de software]
"Rule number one. Never contact the sleepers. You wake them up, they remember they have a gym."
[HUD etiqueta lower: KYLE · GYM SOFTWARE] [ESC estante de muñecos dormidos con su tarjeta en la mano, respirando]
Sleepers. That's the industry's word for people who pay and never come.
[ESC Kyle levanta un sobre certificado con orgullo]
He also suggests that anyone who wants to quit should do it by certified mail.
[HUD tarjeta de fuente: FTC "click to cancel" · 2024 passed → 2025 struck down → 2026 starting over] [ESC un sello que cae, un mazo que lo parte, el sello que vuelve a empezar]
In 2024, the government passed a rule: quitting has to be as easy as joining. In 2025, a court threw it out. In 2026, they started over. There's still no federal click-to-cancel rule.
[ESC TÚ pone una pila de formularios "CANCEL HERE" al lado de los caramelos]
So you make your own. You put the cancel forms on the front desk, next to the mints.
[VOZ 2 · TESS]
"This is the worst marketing I have ever seen. I'm so proud."
[ESC el gancho del llavero 001, quieto; pasan los días en la ventana de atrás]
Hal comes twice that month. And then he doesn't.

## LEVEL 3 · HIDDEN COST #1: THE CARDS THAT SAY NO (3:41–4:40)
[SFX silencio 1 s] [HUD nivel: n 3 · icon alert · sub HIDDEN COST #1] [SFX stinger] [Música: bajo, pulso tenso]
[ESC 1 de junio, TÚ con el dedo sobre un botón enorme BILL ALL; 192 tarjetas vuelan en fila hacia el lector]
June first. Billing day. You press one button, and a hundred ninety-two cards get charged.
[EV 17 tarjetas rebotan contra el lector y caen al piso] [HUD contador rojo: 17 DECLINED] [SFX bip de rechazo ×17]
Seventeen of them say no.
[HUD tarjeta de fuente: 7–12% of gym dues fail to process · ABC Fitness]
Expired. Replaced. Empty until Friday. Billing companies say seven to twelve percent of gym dues fail, every month.
[ESC una mujer hace yoga en su casa, feliz, sin saber que su tarjeta venció]
Nobody quit. Nobody's even mad at you. They just stopped paying, and they have no idea.
[ESC TÚ en el depósito con el teléfono y una lista, voz de maestra jardinera]
So now you have a second job. You're the politest debt collector in Wisconsin.
[HUD callout sobre la lista: #14 MOM · DECLINED] [SFX récord que se raya]
Number fourteen on the list is your mother.
[ESC de las 17 tarjetas, unas vuelven al lector y otras se evaporan]
About half of them fix it. A quarter just evaporate. New card, new number, no goodbye.
[ESC primer plano: el globo de un mensaje en el celular] [HUD globo: "wait, I still have a membership?"]
And here's the trap. To fix the card, you have to write to the person. And sometimes the person writes back: wait, I still have a membership?
[ESC corte: Kyle, en la tablet, niega con la cabeza]
[HUD recibo: 266 declined · 133 never paid · −$6,517] [SFX impresora]
In this story, two hundred sixty-six charges bounce over the year. A hundred thirty-three never get paid. Six thousand five hundred seventeen dollars, from people who still think they're members.
[HUD calendario: junio −$3,529 · julio −$3,271 · agosto −$2,769] [HUD caja: $16,707]
June, July, August: all red. But a little less red each time. At a gym, that counts as cardio.

## LEVEL 4 · HIDDEN COST #2: THE FLOOR (4:40–5:44)
[HUD nivel: n 4 · icon hammer · sub HIDDEN COST #2] [SFX stinger]
[ESC septiembre, seis levantadores enormes entran en fila, tiza en las manos; Tess los saluda como a un equipo]
In September, the lifters find you. They come every day. They never miss a payment. And they drop things.
[EV la barra cae: BUM; la cámara atraviesa la pared: al otro lado, un consultorio impecable salta entero] [SFX impacto grave, instrumental que tintinea]
On the other side of that wall is Doctor Brandt.
[ESC DR. BRANDT con guardapolvo y lupas, parada en tu puerta, tranquilísima; detrás, un paciente con la servilleta puesta]
[VOZ 2 · DR. BRANDT, la dentista]
"Every time one of them finishes a set, my patient thinks I did something."
[HUD etiqueta lower: DR. BRANDT · NEXT DOOR]
[ESC corte transversal: la onda baja por la goma, viaja por la losa y sube por el sillón de la dentista]
You offer to soundproof the wall. It isn't the wall. It's the slab. The hit goes down, travels through the concrete, and comes up through her chair.
[ESC inserto: el contrato de alquiler, una línea subrayada] [HUD callout: "NOISE: FIX IT OR LEAVE"]
And your lease has one sentence about noise. Fix it, or leave.
[HUD recibo: drop tiles 400 sq ft × $15.17 = $6,068 · acoustic layer + crew $3,000 · TOTAL −$9,068] [SFX impresora]
Drop tiles, two and a half inches thick: six thousand sixty-eight. The layer underneath, and the crew: three thousand. Nine thousand sixty-eight dollars.
[ESC los obreros apoyan el piso nuevo arriba del piso nuevo; TÚ mira la pila]
You just bought a floor for your floor.
[ESC prueba: un levantador suelta la barra; TÚ corre al consultorio; DR. BRANDT sentada en su propio sillón con los ojos cerrados]
Then comes the test. One lifter, four hundred pounds, and Doctor Brandt in her own chair.
[EV la barra cae; el vaso de agua del consultorio ni se mueve]
[VOZ 2 · DR. BRANDT]
"I didn't feel a thing. I say that all day. It's the first time it's been true."
[HUD calendario: septiembre cierra · −$10,516] [HUD caja en rojo: $6,191] [SFX drain]
September: minus ten thousand five hundred sixteen. You have six thousand one hundred ninety-one left.
[ESC otoño por la ventana: hojas, lluvia, primer copo] [HUD calendario: octubre −$1,151 · noviembre −$1,232]
October loses eleven hundred. November loses twelve. You start turning off lights when nobody's in the room. Which is often.

## LEVEL 5 · THE LIST (5:44–6:52)
[HUD nivel: n 5 · icon snow · sub DECEMBER] [SFX stinger] [Música: piano solo, más lento]
[ESC 4:30 p.m. y ya es de noche; nieve; el gimnasio vacío, el reloj, TÚ solo en el mostrador] [SFX tic-tac]
December. It's dark at four thirty, and the clock is back to being the loudest thing in the room.
[ESC TÚ aprieta un botón y la impresora escupe una lista que llega al piso]
So you print the report you've been avoiding. Everyone who hasn't scanned in for thirty days.
[HUD barras: 247 members · 139 asleep · 56%]
In this story, that's a hundred thirty-nine people, out of two hundred forty-seven. Fifty-six percent.
[ESC las 139 siluetas dormidas aparecen en las máquinas, traslúcidas, ordenadas y felices]
And they're your best customers. They don't sweat. They don't break anything. They have never once complained about the music.
[ESC primer plano: el dedo en el primer renglón de la lista: 001 · HAL · LAST VISIT: MAY] [HUD callout: 8 payments · $392 · 2 visits]
At the top of the list: member zero zero one. Last visit, May. Eight payments, two visits.
[HUD callout grande: $196 per workout]
A hundred ninety-six dollars a workout. You know the type. That was you, in February.
[ESC TÚ levanta el teléfono; en la tablet, Kyle se tapa la cara]
You break rule number one. You call him.
[ESC pantalla partida: HAL en su sillón, la pierna estirada, el llavero 001 colgado de la lámpara]
[VOZ 2 · HAL]
"I got my knee done in June. I kept paying. Figured if I quit, you'd close, and then I'd have no excuse."
[ESC TÚ sin palabras; mira el formulario CANCEL HERE en la mano]
You offer to refund every dollar. He sounds insulted.
[VOZ 2 · HAL]
"Leave it. January. You'll see me in January."
[ESC TÚ cuelga; el reloj; un cartel que se despliega: NEW YEAR] [HUD recibo: banner + ads −$800]
Everybody says January. So you spend eight hundred dollars you don't really have on a banner that says it too.
[HUD calendario: diciembre cierra · −$2,391] [HUD caja: $1,417 vs RENT TOMORROW $5,805]
December: minus two thousand three hundred ninety-one. You have one thousand four hundred seventeen dollars. Tomorrow's rent is five thousand eight hundred five.

## LEVEL 6 · HIDDEN COST #3: THE ONES WHO SHOW UP (6:52–8:29)
[ESC primero de enero, 5 a.m., nieve: TÚ dobla la esquina con las llaves y se frena; una cola de gente con vinchas da vuelta la manzana] [SFX murmullo, música que arranca]
January first. Five a.m. Eight degrees. There's a line around the building.
[HUD barras: January share of sign-ups · surveys 10–12% · you 18%]
Surveys say January brings ten to twelve percent of a gym's sign-ups, more than any other month. In this story, yours brings eighteen. Ninety-six people.
[ESC pizarra: 12 MONTHS FOR THE PRICE OF 10; TÚ enmarca un certificado del estado] [HUD callout: $490 upfront · guarantee on file]
You sell them a full year for the price of ten months. Four hundred ninety, up front. Wisconsin makes you file a financial guarantee before you take that much in advance. So you file it.
[ESC DR. BRANDT firma, se saca el guardapolvo: debajo tiene cinturón de levantar pesas]
Thirty-six people say yes. One of them is Doctor Brandt. She deadlifts now.
[HUD recibo: 36 × $490 = $17,640] [SFX ka-ching] [ESC el sobre del alquiler se desliza por debajo de una puerta]
Seventeen thousand six hundred forty dollars. The rent gets paid. Even your mother's card goes through.
[SFX silencio 1 s] [HUD nivel: n 6 · icon staff · sub HIDDEN COST #3] [SFX stinger] [Música: pulso tenso]
And then, the next day, they all come back.
[ESC 5:30 p.m.: 44 personas, 6 cintas; una fila para las cintas y otra fila para la fila] [HUD contador: 44 people · 6 treadmills]
Five thirty p.m. Forty-four people. Six treadmills. That's hidden cost number three: the members who show up.
[EV la cinta número cuatro echa humo y frena; el corredor sale despedido sobre las colchonetas] [SFX motor que muere]
Treadmill number four dies first.
[HUD recibo: belts, motor, cables −$3,480 · evening help −$3,350 · TOTAL −$6,830]
Belts, a motor, cables: three thousand four hundred eighty in two months. An extra person every evening: three thousand three hundred fifty.
[ESC los levantadores miran la multitud, levantan sus bolsos y se van en fila]
Your lifters take one look at the crowd and quit. The ones you bought a floor for.
[ESC jueves, 5:40 p.m.: entre la multitud entra HAL, bastón, zapatillas blancas sin estrenar, llavero 001 en alto] [Música: baja a una sola nota]
And on a Thursday, at five forty, Hal walks in. With a cane, and brand-new sneakers.
[ESC HAL parado junto a las bicicletas, todas ocupadas; el reloj avanza 25 minutos; nadie lo mira]
He waits twenty-five minutes for a bike. He looks at the clock. He zips up his coat.
[ESC TÚ al fondo, con un cable roto en las manos, ve cerrarse la puerta] [SFX puerta, viento]
You're across the room holding a broken cable. All you see is the door closing.
[HUD calendario: enero cierra · +$16,358] [SFX ka-ching apagado]
January: plus sixteen thousand three hundred fifty-eight. Your first good month.
[HUD recibo: January +$16,358 · without prepaid −$770]
Now take out the prepaid money, and the busiest month of your life loses seven hundred seventy dollars. That cash is a year of workouts you haven't delivered yet.
[HUD barras: lost May–Dec $28,768 · January covers 57%]
January was supposed to pay for the whole year. It paid fifty-seven cents of every dollar you'd lost.

## LEVEL 7 · THE PHONE CALLS (8:29–10:07)
[HUD nivel: n 7 · icon phone · sub MARCH] [SFX stinger] [Música: cuerdas cálidas]
[ESC febrero, el salón se vacía como una pileta sin tapón; Tess barre una vincha olvidada] [HUD calendario: febrero −$1,166]
February: minus eleven sixty-six. The line is gone. The clock is back.
[ESC TÚ con la lista de dormidos, un termo y el teléfono; Tess se sienta enfrente con otro teléfono]
So in March, you do the thing you're never supposed to do. You print the list, and you start dialing.
[ESC pizarra: 10 A.M. · THE SLOW HOUR] [HUD callout: 10 a.m. · six free treadmills · no music]
You offer them ten in the morning. The slow hour. Six empty treadmills, no music, nobody watching.
[VOZ 2 · TESS]
"You're calling people to remind them to quit."
[HUD recibo: 60 calls · 14 no answer · 20 quit · −$980/month] [SFX lápiz que tacha]
Tess isn't wrong. Sixty calls. Fourteen don't pick up. Twenty quit on the spot. That's nine hundred eighty dollars a month, gone, because you were polite.
[ESC martes, 10 a.m., la luz entra por la vidriera; la puerta se abre de a poco: el bastón primero] [HUD contador: 26 come back]
And twenty-six come back. Tuesday, ten a.m., the first one through the door has a cane. He's four minutes early.
[HUD calendario: marzo +$2,165 · abril +$1,199] [SFX ka-ching]
March makes two thousand one hundred sixty-five. April, eleven ninety-nine. No banner, no prepaid trick. Just two normal months that work.
[ESC DIANE (tapado claro, zapatillas blancas que nunca tocaron una cinta) entra y cuenta personas, no máquinas]
Then a woman walks in and starts counting heads. Diane owns eleven gyms.
[VOZ 2 · DIANE, la compradora]
"I don't buy treadmills. I buy members. Three hundred dollars for each one, counted on closing day."
[HUD etiqueta lower: DIANE · OWNS 11 GYMS] [HUD callout: 316 × $300 = $94,800]
You have three hundred sixteen. That's ninety-four thousand eight hundred, and she takes over the lease and the equipment loan.
[HUD caja plan A: $19,973 + $94,800 = $114,773 vs $100,000]
With what's in your account, you'd walk away with a hundred fourteen thousand seven hundred seventy-three. Fourteen thousand seven hundred seventy-three more than you started with.
[ESC DIANE apoya un dedo sobre el teléfono y lo baja despacio]
[VOZ 2 · DIANE]
"One condition. No more phone calls until we close."
[ESC DIANE levanta la vista hacia el reloj de pared; primer plano del reloj] [SFX tic-tac]
[VOZ 2 · DIANE]
"I know that clock. He used to call his members, too."
[ESC TÚ mira la lista: 148 nombres sin tachar] [HUD recibo: 148 sleepers · 1 in 3 quits · −49 members · offer $80,100]
There are a hundred forty-eight sleepers you haven't called. If one in three quits, like last time, her offer drops to eighty thousand one hundred.
[HUD caja plan B: $100,073] [HUD callout: +$73]
You'd leave with a hundred thousand and seventy-three dollars. One year of your life, for seventy-three bucks.
[ESC DIANE deja el contrato y una lapicera; TÚ no la agarra]
You ask her for one night.

## YEAR ONE · THE REAL P&L (10:07–10:43)
[ESC corte de techo del gimnasio de noche, casa de muñecas; TÚ en el mostrador con la calculadora] [Música: tema del canal, suave]
[HUD recibo grande P&L: monthly dues $139,944 · join fees $11,310 · prepaid years $17,640 · rent −$69,660 · Tess −$40,188 · evening help −$3,350 · equipment loan −$11,100 · utilities −$16,800 · insurance −$4,140 · software & card fees −$7,780 · the new floor −$9,068 · repairs −$5,520 · ads −$5,600 · everything else −$5,900 · TOTAL −$10,212]
That night, you add it all up. A hundred sixty-eight thousand eight hundred ninety-four dollars came in. Rent alone took sixty-nine thousand six hundred sixty.
[HUD línea de 12 meses, total en rojo −$10,212] [SFX moneda que cae]
Year one: minus ten thousand two hundred twelve dollars.
[HUD barras: signed up 520 · still members 316 · 61% · industry average retention 66%]
Five hundred twenty people signed up. Three hundred sixteen are still here. The average club keeps about two out of three in a year. You're close.
[HUD barras: you −$3.57/h · Tess $17.95/h]
You worked two thousand eight hundred sixty hours. That's minus three fifty-seven an hour. Tess makes seventeen ninety-five.
[ESC pantalla partida: el sillón vacío de Hal / TÚ dormido en un banco de pesas]
Hal paid five hundred eighty-eight dollars this year, mostly to not be here. You paid ten thousand to never leave.

## CLOSE (10:43–11:18)
[ESC martes, 10 a.m., sol en la vidriera; dos cintas en uso; HAL en la número cuatro, a paso de tortuga; DR. BRANDT cuenta sus repeticiones] [Música: tema del canal]
Ten a.m. The slow hour. Hal is on number four, doing one and a half miles an hour, like he's got passengers.
[ESC sobre el mostrador, en fila: el contrato, la lapicera, el teléfono, la lista de 148]
On the desk: a contract, a pen, a phone, and a hundred forty-eight names.
[ESC primer plano: TÚ mira a cámara, la mano queda en el aire entre la lapicera y el teléfono] [SFX tic-tac que se detiene]
I'm not going to tell you which one you pick up.
[HUD pregunta: amount $94,800 · q "Would you sell?" · options 1 SELL, LET THEM SLEEP · 2 KEEP IT, KEEP CALLING]
You tell me. One: you sell, and you let them sleep. Two: you keep the gym, and you keep calling. Put your number in the comments.
[HUD callout chico: MOM · CANCELED] [SFX notificación]
Oh, and your mother canceled. She used the form. She took a mint.
[ESC grúa hacia arriba; en la esquina se enciende el cartel de un café; adentro, todas las mesas ocupadas por laptops y una sola taza por mesa]
Next time, you open a coffee shop, where everybody shows up, nobody leaves, and one small latte rents a table for four hours.
[HUD disclaimer: "Educational story · Not financial advice"]

---

## FUENTES (descripción)
Lista completa con enlaces en `ep04_meta.md` y en `FUENTES` de `ep04_numeros.py`.
Montos ilustrativos dentro de los rangos publicados; cada gimnasio, contrato y alquiler es distinto. Altas y bajas de cada mes, los socios que no vienen, Hal, la dentista, las llamadas, la oferta y los personajes son de la historia.

# Competencia de "You Open a Business" (@youopenabusiness)

Investigación del 15/12/2026 para el canal nuevo en inglés: historias largas de 15 a 18 min en segunda persona ("POV: You open a…"), con costos reales en USD, en 3D tipo diorama (Three.js + Kenney/Quaternius) y voz de Gemini TTS (Charon).

**Fuentes de datos**
- Dataset propio: 11.269 canales y 465.474 videos (carpetas `inv`…`inv7` del scratchpad). Vistas a la fecha de cada scraping.
- 32 análisis de producción hechos con Gemini (`gemini-3.5-flash-lite`, que ve el video entero por URL), con un prompt de producción: lista de planos, gráficos, cámara, música, SFX, ritmo por minuto y primeros 30 s. Los JSON están en `scratchpad/inv8/gemini/` y el script en `scratchpad/inv8/gem_prod.py`.
- 32 miniaturas y 96 fotogramas (`hq1-3.jpg`) que revisé yo mismo en hojas de contacto (`scratchpad/inv8/sheet_win.jpg`, `sheet_other.jpg`, `frames1.jpg`, `frames2.jpg`).

**Cuánto creerle a cada cosa.** Flash-Lite acierta en la estructura, los montos, el texto en pantalla y el tipo de música. Falla en detalles: a dos videos en inglés les puso "acento español" y devolvió un número de cortes por minuto bastante redondo (12). Las cifras de ritmo se toman como orden de magnitud y las crucé con los fotogramas. El "ratio vs mediana" compara las vistas del video con la mediana de los videos de 8 min o más del mismo canal.

---

## (a) Videos analizados

### Ganadores en inglés (22)

| # | Canal | Video | Vistas | Subs | Dur. | Vistas/subs | vs mediana canal | Publicado |
|---|---|---|---|---|---|---|---|---|
| 1 | Mr. Ranks | Your Life as an Airport Owner | 400k | 33k | 25:42 | 12,0 | 24,8× | 2026-07-21 |
| 2 | Mr. Ranks | POV: You're a Crypto Miner Who Starts With One GPU | 269k | 33k | 28:05 | 8,1 | 16,7× | 2026-04-03 |
| 3 | Mr. Ranks | Your Life as a Casino Owner | 263k | 33k | 28:20 | 7,9 | 16,3× | 2026-09-24 |
| 4 | Mr. Ranks | Your Life as a Nightclub Owner | 255k | 33k | 27:56 | 7,7 | 15,8× | 2026-09-29 |
| 5 | Mr. Ranks | POV: You Start Running a Fake Online Casino That Never Loses | 162k | 33k | 29:42 | 4,9 | 10,0× | 2026-04-08 |
| 6 | Mr. Ranks | Your Life as a Football Club Owner | 154k | 33k | 25:33 | 4,6 | 9,5× | 2026-10-14 |
| 7 | Mr. Ranks | Your Life as the Owner of a $1 Billion Hotel Empire | 129k | 33k | 28:05 | 3,9 | 8,0× | 2026-08-06 |
| 8 | Toby Finance POV | POV: Your Siblings Took the Cash—You Took Dad's Laundromat | 340k | 1,7k | 30:51 | 199 | 63,5× | 2026-11-05 |
| 9 | Finance POV | POV: You're a Silent Businessman Building a $600M Empire | 303k | 20k | 13:38 | 15,1 | 41,1× | 2026-10-02 |
| 10 | Finance POV | POV: You Turned Grandpa's Failing Business Into a $650 Million Empire | 259k | 20k | 16:21 | 13,0 | 35,2× | 2026-10-15 |
| 11 | POV Wealth | POV: Your Boss Banned Side Hustles… Yours Pays $9,400 a Month | 291k | 7,3k | 17:03 | 39,7 | 34,3× | 2026-11-04 |
| 12 | BGBID Channel | POV: You Start a Prison Business With One Pack of Ramen | 157k | 4,5k | 26:08 | 35,2 | 6,3× | 2026-11-06 |
| 13 | BGBID Channel | Your Life as a Pawn Shop Owner | 136k | 4,5k | 26:22 | 30,6 | 5,5× | 2026-10-30 |
| 14 | BGBID Channel | POV: You Start Buying Storage Units With $500 | 86k | 4,5k | 25:08 | 19,3 | 3,5× | 2026-11-19 |
| 15 | BGBID Channel | POV: You Start With One Vending Machine | 79k | 4,5k | 26:10 | 17,7 | 3,2× | 2026-11-02 |
| 16 | BGBID Channel | POV: You Start Flipping Cars With $1,500 | 73k | 4,5k | 23:24 | 16,5 | 3,0× | 2026-11-21 |
| 17 | Law Student Explains Money | POV: You Built a Small Farm Business — Then Got Rich Like Old Money | 141k | 1,9k | 17:50 | 75,4 | 25,0× | 2026-09-21 |
| 18 | Law Student Explains Money | POV: You Started a Firewood Business — Then Outgrew Everyone Who Laughed | 122k | 1,9k | 33:57 | 65,5 | 21,7× | 2026-10-21 |
| 19 | The Odd Minute | POV: You Inherited a Failing Trucking Company and Built a 1,450-Truck Empire | 60k | 0,2k | 24:06 | 274 | 980× | 2026-10-10 |
| 20 | Hypothetically | Your Life as a Ruthless Hedge Fund CEO | 527k | 344k | 8:10 | 1,5 | 1,4× | 2025-12-11 |
| 21 | Remy Gaskell (vlog) | pov: you're a 22 y/o entrepreneur doing business in New York | 148k | 3,6k | 22:41 | 41,5 | 5,0× | 2026-11-16 |
| 22 | Steven Schapiro (live action) | POV: You Secretly Made a Dying Restaurant Go Viral | 979k | 3,83M | 22:10 | 0,3 | 1,5× | 2026-09-08 |

### Los mejores en español y portugués (5)

| Canal | Video | Vistas | Subs | Dur. | Vistas/subs | vs mediana |
|---|---|---|---|---|---|---|
| Mr Explica | POV: Creaste un negocio con $100 | 348k | 11k | 17:30 | 31,4 | 6,0× |
| Rico em Silêncio | POV: Você começa a revender celulares usados com R$3.000 | 329k | 1,4k | 10:52 | 228 | 77,8× |
| Hipoteticamente | POV: Você Comprou Um Terreno Barato… Renda de R$ 20 Mil por Mês | 210k | 12k | 27:22 | 18,0 | 15,3× |
| Por 1 dia | POV: Você Abriu Uma Barraca de Caldo de Cana… na Rodovia | 185k | 1,7k | 28:32 | 109 | 115,7× |
| La Primera Venta | POV Descubres la COMPRA-VENTA de CONSOLAS… y Te Haces MILLONARIO | 146k | 5,9k | 12:48 | 24,5 | 23,7× |

### Videos que quedaron por debajo de la mediana de su canal (5)

| Canal | Video | Vistas | vs mediana |
|---|---|---|---|
| Mr. Ranks | Your Life as a Plastic Surgery Clinic Owner | 4,7k | 0,29× |
| Mr. Ranks | Your Life as an Airline Owner | 16k | 0,99× (el "airport" del mismo canal hizo 400k) |
| Law Student Explains Money | POV: You Started a Small Coffee Shop Business — Your Life Changed | 1,5k | 0,26× |
| Law Student Explains Money | POV: You Bought a Dying Fast-Food Restaurant — Then Built a Million Dollar Life | 1,6k | 0,28× |
| Finance POV | POV: Your Side Hustle Started Paying More Than Your Job | 1,1k | 0,15× |

### El nicho en números (320 videos en inglés, 8 min o más, últimos 18 meses, títulos POV o "Your life as" con negocio)
- Los canales son muy nuevos y les va enorme. BGBID se creó el 28/10/2026 y en 9 días sacó un video de 157k. Toby Finance POV (1,7k subs) llegó a 340k. The Odd Minute (218 subs) llegó a 60k. **El algoritmo está empujando el formato a canales sin historia**: los ratios de 20 a 200 vistas por suscriptor son normales.
- Duración: los de 24 a 40 min tienen la mejor tasa de videos de 100k o más (16 de 113, o sea 14%). Siguen los de 13 a 18 min (8 de 97, 8%). Los de 8 a 13 min rinden peor (mediana 0,91× la del canal). La mediana de los ganadores animados es **26 min**. En español y portugués es 17,5 min.
- Nadie usa la fórmula "POV: You Open a…" en inglés: hay 4 títulos en todo el dataset y ninguno pasa los 21k. El nombre del canal tampoco aparece en ningún título.

---

## (b) Estructura común de los ganadores

Las plantillas dominantes son dos.

**A. "Levels" (Mr. Ranks y BGBID, 12 de los 22 ganadores).** Son 8 a 10 capítulos de unos 2:40 cada uno. Cada uno abre con una tarjeta negra de 1 a 2 s: "LEVEL ONE: THE COUNTER".

| Tiempo | Beat (promedio de los videos de Airport, Pawn, Vending, Cars, Storage y Nightclub) |
|---|---|
| 0:00 | Tarjeta "Level One: <nombre>" en negro, con un drone grave |
| 0:02–0:30 | Quién sos, dónde y con qué plata: "You're 23. It's March 2015, Fort Worth, Texas. $1,500 folded in your pocket." |
| 0:30–2:40 | Nivel 1: el trabajo de abajo o el primer activo, con sueldo exacto ($11/h, $12/h, $8 por cabeza) |
| ~2:40 | Nivel 2: la primera compra o apuesta (subasta de $500, máquina de $1.350, depósito de $500) |
| ~5:20 | Nivel 3: la firma, la deuda (préstamo de $94k, deuda de $1,4M con $1 en el bolsillo) |
| ~8:00 | Nivel 4: el caos de la primera semana o los costos ocultos (multas, reparaciones, licencias, seguros) |
| ~10:30 | Nivel 5: casi quiebra (no llega la nómina de $31.000, préstamos de la familia, tormenta o inundación) |
| ~13:00 | Nivel 6: la primera victoria real (primer vuelo operado, el primer mes con $6.100 de ganancia) |
| ~15:40 | Nivel 7: break-even, con la lección de "profitable ≠ solvent" |
| ~18:00 | Nivel 8: expansión (segunda sede, flota, cadena) |
| ~21:00 | Nivel 9: oferta de compra de private equity ($1,6M a $765M), que casi siempre se rechaza |
| ~23:30–fin | Nivel 10: cierre circular. Volvés al punto de partida (contratás a un pibe de 19 años igual a vos, el mismo auto oxidado, el mismo cliente del primer día) y queda una moraleja agridulce |

**B. "Revancha o herencia" (Toby, Finance POV, POV Wealth, LSE, Odd Minute).** Sin niveles, con capítulos opcionales ("Chapter 1. The Will.").
- 0:00: cold open *in media res* con una hora exacta ("It's 6:10 on a Tuesday morning…", "It is 5:53 in the morning", "10:20 in the morning").
- 0:20–1:30: el conflicto humano. Los hermanos se llevan la plata, el jefe prohíbe las changas, te ríen. Aparece la cifra grande del título ($650M, $9.400/mes).
- Después vienen años numerados con crisis y soluciones contables (costo por milla, depreciación, regla del 72).
- Cierra con el rival humillado o reconciliado, una lista de lecciones y una pregunta a los comentarios ("Would you have signed the paper?").

### Primeros 30 s, segundo a segundo (patrón "Levels", reconstruido de 6 ganadores)

| s | Se dice | Se ve | Texto en pantalla | Sonido |
|---|---|---|---|---|
| 0–2 | "Level one. The fifteen hundred dollars." | negro | LEVEL ONE / THE FIFTEEN HUNDRED DOLLARS | silencio o drone grave |
| 2–4 | "You're twenty-three years old." | plano general del protagonista solo en un lugar gris | — | entra un pad lo-fi |
| 4–8 | "It's March 2015, in Fort Worth, Texas," | establecimiento de la ciudad o la calle | (a veces la fecha) | ambiente (viento, tráfico) |
| 8–11 | "and you're standing in a stranger's driveway" | protagonista frente al objeto clave (auto, máquina, puerta) | — | — |
| 11–14 | "with every dollar you have… $1,500." | **inserto de la mano con el fajo o la app del banco** | **$1,500** / "Available balance $47.00" | clic o notificación |
| 14–20 | el dolor concreto: "Rent is $780, due on the first." | protagonista sentado mirando el teléfono | monto del alquiler | zumbido del teléfono |
| 20–30 | la tentación o el giro: "Three weeks ago you were a mover…", "You see a listing…" | 2 o 3 planos de contexto | anuncio, precio, subasta | la música se asienta |

Hay **4 montos en los primeros 30 s** (edad, año, plata en mano, deuda o alquiler). El primer número en dólares aparece entre el segundo 2 y el 14. No hay logo, no hay "en este video" ni pedido de suscripción.

Variantes del arranque:
- **Por 1 dia** (115×): en 0:00–0:15 cuenta la premisa ("te despidieron después de 8 años y abriste un puesto…"), después dice "Parece el negocio más simple de Brasil, **hasta que lo abrís**". En 0:18 promete "3 preguntas" o peligros que responde por capítulos. Cierra con el **P&L del año completo** (facturación de R$190k, ganancia neta de R$96,7k). **Es lo más parecido a nuestro formato y es el que mejor ratio tiene de los cinco en español y portugués.**
- **Hypothetically**: 4:15 AM con la alarma sonando, una mansión y una ironía cada 3 a 4 s, a unas 180 palabras por minuto, con stickman y stock. Funciona en 8 min porque el tono es comedia.

### Recursos de retención que se repiten (con su frecuencia en los 27 análisis animados)
1. **Tarjeta de nivel o capítulo cada 2,5 a 3 min** (12 de 22). Da sensación de progreso y funciona como cliffhanger.
2. **Monto exacto en cada frase de dinero** (27 de 27). Nunca dicen "a lot of money": dicen "$5.26 per $100", "$285.73 electric bill".
3. **"But then" / la cuenta no cierra** al final de cada nivel: el costo oculto aparece justo cuando parecía que andaba.
4. **Personaje humano recurrente** (el viejo dueño Walt, Mr. Lau, el cliente del primer día) que vuelve en el final.
5. **Oferta de compra rechazada** cerca del final (7 de 22).
6. **Final circular** (8 de 22): la última imagen rima con la primera.
7. **Pregunta directa al espectador** en los últimos 20 s ("What would you do with $350,000?").

---

## (c) Inventario de producción visual

### Qué se ve
- **Todos los ganadores animados son imágenes fijas generadas por IA** (estilo webtoon o cómic con línea negra y paleta apagada de marrones, grises y azul noche), animadas solo con Ken Burns. **No hay lipsync** en ninguno de los 27: bocas quietas y poses rígidas, a lo sumo un "bobbing". Gemini lo marca como debilidad en 25 de 27.
- **Protagonista fijo por canal**: Mr. Ranks y BGBID usan *el mismo* pelado con buzo negro o gris y cara de nada. Finance POV, LSE y Toby usan un muchacho morocho de campera negra. Mr Explica, Hipoteticamente y La Primera Venta usan cabeza blanca sin rostro con traje y corbata amarilla. Los secundarios suelen ser siluetas negras.
- **Locaciones**: 6 a 10 por video (oficina, interior del negocio, cocina, dormitorio de noche, auto, banco, calle, mapa). Se reciclan muchísimo: "la misma cocina 20 veces" aparece en las debilidades de LSE, Pawn, Hotel y Farm.
- **Cámara**: estática en un 75 a 95% de los planos. El resto son zoom-in lentos (Ken Burns) en momentos de revelación y algún paneo lento en mapas y exteriores. **No hay movimientos de cámara reales** (dolly, órbita, grúa), salvo en los vlogs (whip pans).

### Con qué frecuencia cambia la imagen
| Grupo | Cambios por minuto (Gemini) | Segundos por plano | Lo que vi en los fotogramas |
|---|---|---|---|
| Ganadores animados en inglés (19) | mediana 12 (rango 3,5–18) | ~5 s | ~4 a 7 s por imagen, sin movimiento interno |
| Español y portugués (5) | mediana 8,5 | ~7 s | más lento |
| Perdedores (5) | mediana 12 | ~5 s | **igual que los ganadores** |
| Vlogs y live action (Remy, Schapiro) | 28–35 | 1,7–2,1 s | — |

En la práctica: **1 a 2 cambios de imagen cada 10 s y nada se mueve dentro del plano**. La voz va a unas 130 palabras por minuto (pausada, tipo audiolibro). En los perdedores el montaje es idéntico, así que **el ritmo visual no explica el éxito ni el fracaso** (ver e).

### Cómo muestran la plata y los números (por frecuencia)
1. **Pila de billetes o monedas que crece o se achica** (22 de 27). Es la metáfora universal: torres verdes, monedas que caen en frascos, la tijera que corta una pila.
2. **App del banco o celular con saldo** (16 de 27): "Available balance $47.00", notificaciones verdes de depósito ($5.00, $1.9M).
3. **Documentos en primer plano** (15 de 27): facturas, contratos, libreta contable a lápiz, recibos térmicos largos, cheques, sobres rotulados ("Emergency Fund").
4. **Número grande sobreimpreso**, blanco, amarillo o rojo/verde (12 de 27). En varios es fugaz: "too fast to read" aparece en las debilidades.
5. **Gráficos simples** (calendarios con X rojas en 14, mapas de EE.UU. con pines en 12, barras o líneas en pizarrón en 11, tortas en 7, balanza de dos platos en 4).
6. **Resta en pantalla** ($2.000 − $1.200 = $800) o tabla de costos (Rico em Silêncio: "Pagou / Gastou / Dias parado / Sobrou"). Es raro (3 de 27) y aparece justo en los que tienen mejor ratio.

**Nadie muestra un P&L persistente ni un contador de caja siempre visible.** Las cifras se dicen y desaparecen. Varios análisis lo marcan como debilidad: "Lack of on-screen numerical counters makes tracking fast-paced figures harder".

### Recursos gráficos recurrentes
- Tarjeta de nivel o capítulo: fondo negro, sans-serif blanca en mayúsculas, unos 1,5 s.
- Subtítulos quemados (8 de 22: Toby, Finance POV, POV Wealth, LSE, Odd Minute, Por 1 dia): blancos con borde negro, abajo al centro, frase por frase o palabra por palabra. Mr. Ranks y BGBID no usan.
- Sellos o etiquetas: "PAST DUE!", "$5 OR BEST OFFER", el cartel de la subasta.
- Calendario que pasa los días con X rojas (es la transición temporal estándar).
- Mapa de EE.UU. o del estado con pines de expansión.
- Íconos blancos minimalistas, flechas y checklists con tildes verdes.

### Calidad percibida
Gemini les da 8 a 9,5 de 10 a todos, ganadores y perdedores. Se ven "lindos" y **todos se ven iguales**. En la miniatura y en el video es la misma estética IA de ChatGPT-image, con inconsistencias en los personajes secundarios entre escenas y carteles ilegibles.

---

## (d) Audio: música, efectos y ritmo

- **Voz**: un solo narrador masculino, grave, reflexivo y algo cínico, de 125 a 145 palabras por minuto en 24 de 27 (Hypothetically: ~180). Mitad humana, mitad TTS de alta calidad. **Ningún personaje tiene voz propia**: los diálogos los cuenta el narrador. Charon a ~135 palabras por minuto está en el rango correcto.
- **Música**: una sola "cama" de lo-fi, synth ambiental, piano o folk acústico durante todo el video. Cambia por intensidad, no por género:
  - Mr. Ranks: synthwave oscuro. Pasa de lo ambiental a un pulso en el nivel de expansión y a un drone sombrío en el final.
  - BGBID y LSE: folk acústico (guitarra, violín) que pasa a indie rock cálido en las victorias.
  - Finance POV, Toby y Odd Minute: piano melancólico en la crisis, cuerdas "esperanzadoras" cuando escala.
  - Los cambios caen en el **borde de cada nivel o capítulo** (cada ~2,5 min) y en la crisis (~10–11 min) y la victoria (~13 min).
- **Efectos (SFX)**: discretos, entre 2 y 6 por minuto, nunca de meme. El kit típico es caja registradora (en 20 de 27), notificación o zumbido del celular, whoosh suave en los cortes, papel, lapicera, monedas, puerta, lluvia o viento, tic-tac del reloj, riser grave en la tarjeta de nivel. Los únicos que usan pop, explosión o risas grabadas son Hypothetically y Schapiro.
- **Ritmo por minuto** (energía 1–5 según Gemini): plano entre 3 y 4 casi todo el tiempo, con un pico de 5 en el clímax (~70–85% del video). Es el problema más citado: "monotonous voice over 25+ minutes", "dense in the middle (levels 4–6)", "slow during ledger montages".

---

## (e) Fórmulas de miniatura y título: ganadores y perdedores

### Miniaturas (revisadas en la hoja de contacto)
1. **"Dueño en su trono"** (Mr. Ranks): el pelado de traje negro, centrado y simétrico, con dedos en pirámide detrás de un escritorio lleno de fajos. Atrás va el negocio por una ventana (aviones, casino, pista, estadio). Sin texto, o con una plaquita ("AIRPORT OWNER"). Es la miniatura de 400k… **y también la de Airline (16k) y Plastic Surgery (4,7k), casi idénticas.** La fórmula ya no diferencia: el tema decide.
2. **"Protagonista chibi en su negocio"** (BGBID): el mismo pelado, pero cabezón y sonriente, parado en el centro del local (pasillo de bauleras naranjas, vitrina de empeño con lupa y reloj de oro, galpón de máquinas expendedoras, lote de autos con banderines al atardecer). Colores cálidos de atardecer y sin texto. **Es lo más cercano a nuestra estética diorama.**
3. **"Vos vs los que se rieron"** (LSE, Finance POV, Toby): el protagonista sereno adelante a la derecha y en segundo plano 2 a 4 personas sorprendidas o enojadas. El activo (granja, leña, flota) en plano general.
4. **"Monto gigante + conflicto"** (POV Wealth, Toby): texto verde enorme con borde ("$9,400/MO", "THEY OFFERED $790,000"), flecha con "YOU" y un villano gritando con un cartel ("NO SIDE HUSTLES").
5. **"Antes/después partido"** (Hotel: motel ruinoso vs gran apertura; La Primera Venta; Rico em Silêncio: "R$ 3.000" en rojo y "R$ 74 MIL" en verde).
6. **"Cara + frase"** (Hypothetically: "You Are Pure Evil"; Por 1 dia: "VALE A PENA?" sobre una cara sudada con pastéis).

Lo que tienen en común los ganadores: un personaje, **un objeto o lugar que dice qué negocio es en menos de 0,5 s** y dinero físico visible. **Ninguna miniatura de ganador muestra un costo, una factura ni un número de pérdida.** Hay espacio para "la factura que te funde".

### Títulos
| Fórmula | Ejemplo | Mediana vs canal (n) |
|---|---|---|
| "POV: You Start … With One X" | With One Vending Machine / One Pack of Ramen / One GPU | **3,96×** (4) |
| "Your Life as a/an X Owner" | Airport, Casino, Nightclub | 2,01× (21) |
| "POV: You Start … With $X" | Storage Units With $500, Flipping Cars With $1,500 | 1,97× (4) |
| negocio "dying, failing, abandoned" | Dying Truck Stop, Grandpa's Failing Business | 1,72× (29) |
| "secret, quietly, told no one" | Silent Businessman | 1,49× (38) |
| "$" en el título | | 1,39× (85) vs 1,18× sin "$" |
| "— Then …" (giro con raya) | "— Then Got Rich Like Old Money" | **1,06×** (134) vs 1,41× sin raya |

Lo que pierde:
- **Tema de nicho, caro o lejano** con la misma plantilla: Plastic Surgery Clinic (0,29×), Airline (1×, contra 25× del Airport). Ser dueño de algo que el espectador nunca va a pensar en abrir *y* que no es un "lugar fascinante" no engancha.
- **Negocio banal con promesa vaga**: "Small Coffee Shop Business — Your Life Changed" (0,26×) y "Dying Fast-Food Restaurant — Then Built a Million Dollar Life" (0,28×). Sin monto, sin conflicto y con un final que ya está en el título.
- **"— Then…" contando el final**: es la fórmula más saturada (134 títulos) y rinde por debajo del resto.
- **Sin protagonista ni villano**: "Your Side Hustle Started Paying More Than Your Job" (0,15×).

**En resumen:** gana *un activo concreto y visual* (aeropuerto, máquina, bauleras, auto) + *un punto de partida mínimo y exacto* ($500, $1,500, "one") o un lugar mítico (casino, nightclub). Pierde lo abstracto, lo médico o regulado y el título que revela el desenlace.

---

## (f) Debilidades de la competencia que un diorama 3D con números reales puede aprovechar

1. **Nadie anima.** Son imágenes fijas de IA con Ken Burns y bocas quietas. Un diorama 3D con personajes chibi que caminan, gesticulan y *trabajan* (lavar, cobrar, cargar), con cámara que orbita el local, se ve distinto en la miniatura y en el primer segundo.
2. **Los números son ficción sin fuente.** En 26 de 27 Gemini anota "no cita fuentes". Hay montos absurdos ("$765,432.109", "$1,0000150") y sumas de cuento (de vending a $1,9M). Nosotros: **cada costo con fuente** (FDD de la franquicia, SBA, BLS, IBISWorld, cotizaciones reales) mostrada en pantalla en letra chica 2 s y listada en la descripción. "Every number in this video is real" es una promesa que nadie más puede hacer.
3. **No hay un tablero de caja.** El espectador pierde la cuenta. Un **HUD persistente de P&L** (Cash, This month, Debt), animado como en un videojuego tycoon, es el recurso visual que falta. Además es fácil en Three.js y es "nuestro".
4. **Un solo tono, todos iguales.** Los finales son 90% agridulces y con moraleja "el sistema"; casi todos rechazan la oferta. Nuestra promesa de "not always happy" con **cierres de verdad negativos** (cerrar, vender a pérdida, quedar con la deuda personal) es diferencial y además realista: hay que mostrar la estadística de cierre del rubro.
5. **El medio aburre.** Entre los niveles 4 y 6 (minutos 7 a 13) todos los análisis marcan baja de ritmo por "montajes contables". La solución es convertir cada costo oculto en un **evento físico en el diorama**: se rompe la máquina con humo, llega el inspector con multa, cae el cartel del alquiler.
6. **Escenarios reciclados.** "La misma cocina 20 veces." Un diorama modular (Kenney city/food/furniture kits) permite variar el ángulo, la hora del día (iluminación), la estación y el estado del local (vacío, lleno, sucio, remodelado) gratis.
7. **Personajes secundarios sin rostro**, siluetas negras. Nuestros secundarios recurrentes (proveedor, inspector, primer cliente, competidor) pueden tener diseño y "voz" (otra voz de Gemini) para 1 o 2 frases.
8. **Duración inflada.** La mediana es 26 min con una sola cama musical. 15 a 18 min densos, con cambios de música por acto, compiten bien: los de 13 a 18 min tienen la segunda mejor tasa de 100k o más.
9. **"You open" está libre en inglés**: 4 títulos en el dataset, ninguno de más de 21k. El formato "abrís un negocio común" (lavadero, food truck, pizzería) casi no está hecho en inglés con números reales. En portugués Por 1 dia lo hace y está en 115×.
10. **Miniaturas IA genéricas**: la de Airline y la de Airport son casi la misma. Un render 3D real, con tilt-shift de diorama y un número de costo en rojo, destaca en el feed.

---

## (g) Spec de producción para nuestros videos

### Duración y bloques (objetivo 16 min, unas 2.150 palabras a 135 por minuto)
| Bloque | Tiempo | Contenido |
|---|---|---|
| Cold open | 0:00–0:30 | ver el guion de 30 s abajo |
| Intro de premisa | 0:30–1:30 | por qué este negocio, con qué plata arrancás (ahorro, préstamo SBA). Promesa: "**3 costs nobody mentions**" (copiado de Por 1 dia) |
| Nivel 1 · The Setup | 1:30–4:00 | local, contrato de alquiler, equipamiento, licencias, con el **tablero de inversión inicial** completo |
| Nivel 2 · Opening Week | 4:00–6:30 | primeros clientes, ticket promedio real, primer día malo |
| Nivel 3 · Hidden Cost #1 | 6:30–8:30 | evento físico (se rompe algo, inspección, seguro) |
| Nivel 4 · The Math | 8:30–10:30 | costo por unidad, margen, break-even en vivo en el HUD |
| Nivel 5 · Hidden Cost #2 + crisis | 10:30–12:30 | el mes que no alcanza, deuda personal |
| Nivel 6 · The Decision | 12:30–14:30 | expandir, vender o cerrar (oferta de compra, segunda sede, competidor) |
| Nivel 7 · Year One P&L | 14:30–15:30 | **P&L anual completo en pantalla** (facturación → ganancia neta → por hora trabajada) + la estadística real de cierre del rubro |
| Cierre | 15:30–16:00 | final circular, pregunta a los comentarios, teaser del próximo negocio |

Hay que repartir 8 a 10 **montos exactos por minuto de narración**, cada uno con su fuente en el guion. Hay que nombrar 3 costos ocultos numerados (#1, #2, #3) porque generan un loop abierto.

### Primeros 30 s (plantilla)
| s | Voz | Imagen 3D | Overlay | Audio |
|---|---|---|---|---|
| 0–1,5 | "Level one. The lease." (o directo a la cifra) | negro → luz que se enciende sobre el diorama | tarjeta de nivel | golpe grave + click de luz |
| 1,5–4 | "You have $62,000 and a signed lease." | órbita rápida (~90°) alrededor del local vacío | **HUD aparece: CASH $62,000** | caja registradora inversa (pierde) |
| 4–8 | "It's a laundromat in Columbus, Ohio. 1,800 square feet." | dolly-in al cartel de la fachada | pin en un mini mapa | ambiente de calle |
| 8–12 | "The washers alone cost more than your car." | 18 lavarropas cayendo en su lugar uno a uno (efecto diorama) | etiqueta de precio por máquina, contador que sube | "pop" por máquina |
| 12–18 | "And that's not the expensive part." | primer plano del chibi tragando saliva | CASH baja en vivo | stinger de música |
| 18–25 | "By month four, three things you never budgeted will try to close you." | montaje de 3 planos de 2 s: caño roto, carta del municipio, factura de agua | "#1 #2 #3" con signo de pregunta | tic-tac |
| 25–30 | "This is every real dollar of year one." | grúa hacia arriba sobre el barrio | "Every number is real. Sources ↓" | entra el tema musical |

### Tipos de plano que el render tiene que poder hacer (Three.js)
1. **Establecimiento del diorama**: cámara ortográfica o perspectiva con FOV bajo y tilt-shift (DOF), el local recortado sobre una base flotante.
2. **Órbita** de 45 a 180° alrededor del local (en el open, el cambio de nivel y el final).
3. **Dolly-in / push-in** a un objeto (máquina, caja, factura).
4. **Grúa o pedestal** (sube para revelar el barrio o la competencia, baja para entrar al local).
5. **Corte de techo** (cutaway): se levanta el techo y se ve el interior con clientes.
6. **Primer plano del chibi** con expresión (cambio de textura de cara: alegre, preocupado, shock, cansado). Mínimo 5 expresiones.
7. **Inserto de objeto** a pantalla completa: teléfono con app del banco, factura, contrato, cartel de precio, termómetro, medidor.
8. **Time-lapse**: ciclo día/noche con sol y luces, clientes que entran y salen acelerados, calendario.
9. **Montaje de construcción o remodelación**: piezas que caen y rebotan en su lugar (el "efecto diorama" es nuestro sello).
10. **Plano de mapa**: barrio en miniatura con pines (competencia, proveedores, segunda sede).
11. **Split screen** de 2 dioramas (antes/después, vos vs el competidor, plan A vs plan B).
12. **Plano de multitud o fila**: N clientes chibi en fila (muestra demanda; la fila vacía muestra crisis).
13. **Evento destructivo**: humo, chispa, agua, la máquina que se apaga, el cartel "CLOSED" que se da vuelta.
14. **Interior nocturno** solo con la luz del monitor o la lámpara (la escena de hacer cuentas, pero con movimiento: el chibi que escribe y la cámara que deriva).

Personajes: protagonista chibi fijo del canal (diseño propio, reconocible en miniatura), más 4 secundarios recurrentes por video (proveedor, inspector, primer cliente, competidor o socio) y extras para la fila. Animaciones mínimas: idle, caminar, gesticular al hablar, contar plata, cargar caja, sentarse a cuentas, celebrar, cabeza entre las manos, señalar.

### Overlays gráficos necesarios
1. **HUD de caja persistente** (arriba a la izquierda): `CASH`, `DEBT`, `THIS MONTH ±`. Cuenta animada (count-up/down en 0,6 s), en verde o rojo y con SFX. Es la firma visual del canal.
2. **Tarjeta de nivel o capítulo** ("LEVEL 3 · HIDDEN COST #1"): negro, 1,5 s, con el número de costo oculto.
3. **Etiqueta de precio 3D** sobre los objetos (look de etiqueta de góndola), con fuente en letra chica.
4. **Recibo o factura** que se imprime de a líneas (receipt roll) para desglosar el costo inicial y las facturas mensuales.
5. **Tabla de costos** (al estilo de Rico em Silêncio): compra · gastos · días parado · margen.
6. **Barra de break-even**: progreso hacia "monthly costs covered", con una línea de meta.
7. **Gráfico de barras mensual** (12 meses del año 1) que se arma al final.
8. **Tarjeta de fuente**: "Source: SBA 2025 / Coin Laundry Assoc." en el rincón inferior, 2 a 3 s cada vez que aparece un dato duro.
9. **Mini mapa** con pines.
10. **Calendario** que pasa (transición temporal), en versión 3D: hojas que vuelan.
11. **Contador de clientes o unidades** (vasos vendidos, lavados, autos).
12. **Subtítulos quemados** en frase corta (2 a 5 palabras), blancos con borde, que resaltan los montos en amarillo. Ayudan a la retención sin audio y nos diferencian de Mr. Ranks y BGBID, que no tienen.
13. **Sello o stamp**: "PAST DUE", "DENIED", "APPROVED", "CLOSED".

### Tiempos y montaje
- **Cambio visual cada 3 a 4 s** (2,5 a 3 por cada 10 s): un corte, un movimiento de cámara nuevo o un overlay que entra. Es el doble que la competencia (~5 a 7 s), sin llegar al ritmo de vlog.
- **Un plano no puede quedarse quieto más de 2 s**: siempre hay deriva de cámara o un personaje en movimiento. Es la ventaja directa del 3D sobre el Ken Burns.
- **Un overlay numérico cada vez que se dice un monto** (sincronizado con la palabra, en pantalla al menos 1,5 s, para corregir el "too fast to read").
- **Una tarjeta de nivel cada 2 a 2,5 min.**
- **Un evento físico (hidden cost) cada 3 a 4 min** para cortar el bajón del medio.
- Pico de energía al ~75% (decisión o crisis final) y un respiro antes del P&L.

### Música y SFX (cues)
- Una cama lo-fi o acústica cálida (estética "cozy tycoon") de fondo, a -20/-24 LUFS respecto de la voz.
- **Cambio de tema en cada acto**: arranque optimista (ukelele, marimba suave), costos ocultos (bajo, pulso tenso), crisis (drone y piano, o silencio), victoria o decisión (cuerdas cálidas), P&L final (tema del canal).
- Stinger de 1 s en cada tarjeta de nivel (siempre el mismo: es marca).
- SFX en cada cambio del HUD: **ka-ching** cuando sube, "drain" o moneda que cae cuando baja. Pop en las etiquetas, impresora en el recibo, whoosh en las órbitas, sonido del evento (agua, chispa, sirena). Objetivo: 4 a 8 SFX por minuto, sin memes.
- Silencio total de 1 a 1,5 s antes de cada revelación de costo oculto.

### Checklist para ganarles (por video)
- [ ] El título tiene un **negocio cotidiano y visual** + un **monto o "one"** + una tensión, y **no revela el final**.
- [ ] La miniatura tiene un render del diorama con el chibi en el local, el **objeto que identifica el rubro** y **un número**: el costo en rojo o el contraste rojo/verde. Que se lea a 160 px.
- [ ] Primer monto en dólares antes del segundo 4; 4 montos en los primeros 30 s.
- [ ] Promesa numerada en los primeros 30 s ("3 costs nobody mentions").
- [ ] El HUD de caja está visible del segundo 2 al final.
- [ ] Cada dato tiene una fuente verificada en Python (regla de la casa) y se lista en la descripción.
- [ ] Hay 3 costos ocultos como **eventos físicos** en el diorama.
- [ ] El P&L anual completo aparece en pantalla + la estadística real de supervivencia del rubro.
- [ ] El final es honesto: no siempre feliz. En una de cada tres historias el negocio no se sostiene.
- [ ] El final es circular + una pregunta concreta a los comentarios ("Would you have signed the 10-year lease?").
- [ ] Hay un cambio visual cada 3 a 4 s y ningún plano estático de más de 2 s.
- [ ] Hay subtítulos cortos con los montos resaltados.
- [ ] La música cambia en cada acto y hay un stinger fijo en las tarjetas de nivel.
- [ ] La duración es de 15 a 18 min, sin relleno contable: si una cuenta dura más de 20 s, se convierte en gráfico.

---

## (h) 10 títulos en inglés comparados con el dataset

Comparé cada título contra los 465k títulos (similitud difflib mayor a 0,6, y mismo rubro con formato "you open / you buy / your life as / you start").

| # | Título | Repetidos en el dataset |
|---|---|---|
| 1 | POV: You Open a Laundromat — Every Hidden Cost of Year One | ninguno igual. El lavadero existe solo como historia de herencia o revancha (Toby, 340k), lo que **confirma la demanda** y el ángulo de "costo real" queda libre |
| 2 | POV: You Open a Car Wash With Your Entire Life Savings | ninguno. Cerca: "Your Life as a Car Wash Owner" (19k) y un Short |
| 3 | POV: You Open a Food Truck and the Truck Is the Cheap Part | ninguno en inglés (solo hay versiones en portugués, de 18k y 7k) |
| 4 | POV: You Buy a Subway Franchise (The Real Numbers) | 0 con Subway. Existe "The Economics of Owning a McDonald's Franchise" (200k): hay demanda de franquicias |
| 5 | POV: You Open a Coffee Shop Across From a Starbucks | ninguno. La de LSE "Small Coffee Shop" fracasó (1,5k): el rival concreto (Starbucks) es lo que la diferencia |
| 6 | POV: You Open a Gas Station That Barely Makes Money on Gas | ninguno igual. Cerca: "Dying Gas Station" (9k) y "How Gas Stations Actually Make Money" (28 vistas) |
| 7 | POV: You Open a Pizza Shop With One Oven | 0 en inglés. Las versiones en portugués hicieron 126k y 20k |
| 8 | POV: You Open a Dog Daycare That Costs More Than a Kid | 0 |
| 9 | POV: You Open an Ice Cream Shop That Only Earns 4 Months a Year | 0 |
| 10 | POV: You Open a Bowling Alley in a Dying Town | 0 |

Alternativas: "POV: You Open a Boba Tea Shop in a Half-Empty Strip Mall" (0) y "POV: You Open a Self-Storage Facility With $2 Million of Debt" (0; BGBID hizo "Storage Units With $500", 86k, con otro ángulo).

Notas:
- Los montos de los títulos (la cifra de "Life Savings", "4 months", "$2 Million") se fijan **después** de verificar las fuentes. No hay que publicar una cifra sin su respaldo.
- Prioridad sugerida para los 3 primeros: **Laundromat** (demanda probada de 340k + el ángulo libre), **Food Truck** (visual y barato de modelar con Kenney) y **Coffee Shop vs Starbucks** (rival concreto, demanda masiva). Los tres rubros tienen datos públicos (Coin Laundry Association, informes del sector y FDD).
- Conviene alternar "POV: You Open a X" con la variante "…With One X" (la fórmula de mejor mediana, 3,96×), por ejemplo "POV: You Open a Car Wash With One Bay".

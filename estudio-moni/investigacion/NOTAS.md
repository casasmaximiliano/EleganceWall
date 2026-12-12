# Cuaderno de investigación · Moni Finanzas

Investigación a gran escala de canales y videos de finanzas en español (y formatos vecinos), empezada el 9/12/2026.
Herramientas: YouTube Data API (datos públicos: vistas, fechas, duración, títulos) y Gemini (mira los videos: guion, ritmo, imagen).
Lo que **no** se puede ver de canales ajenos: CTR, retención, "se quedaron para mirar". Todo lo que diga sobre eso es inferencia.

Método: me hago una pregunta, busco el dato, la contesto con números, y la respuesta abre preguntas nuevas.
Cada respuesta dice de dónde sale (cuántos videos, qué filtro) y qué tan segura es.

## Preguntas abiertas

1. ¿Qué canales de finanzas en español crecieron más rápido en el último año, y qué tienen en común?
2. ¿Qué temas dan más vistas por video, en Shorts y en largos?
3. ¿Qué títulos funcionan? Largo, números, preguntas, primera persona, emojis.
4. ¿Qué duración rinde mejor en Shorts y en largos?
5. ¿Cómo arrancan los videos que funcionan (primeros 3 segundos) frente a los que no, dentro del mismo canal?
6. ¿Qué estructura de guion tienen los ganadores? Ritmo, cambios de plano, cierre.
7. ¿Qué miniaturas usan los largos que más rinden?
8. ¿Los canales animados (sin cara) pueden crecer en finanzas en español? ¿Cuáles lo lograron?
9. ¿Cuánto tarda un canal nuevo en llegar a 1.000 suscriptores y 4.000 horas, o a 10 M de vistas de Shorts?
10. ¿Qué frecuencia de publicación tienen los que crecen?

## Respuestas y notas

### 9/12 · Punto de partida
- **Nuestro canal (API, 9/12):** 39 suscriptores, 59.348 vistas, 68 videos, creado el 21/11/2026.
- **Ronda 1 de búsqueda:** 69 consultas de nicho y vecinos, último año, ordenadas por vistas. Salieron 3.439 videos de 2.309 canales; unos 1.721 canales son en español.
  - Tamaños de los canales en español: 467 con menos de 1k; 294 entre 1k y 10k; 458 entre 10k y 100k; 340 entre 100k y 1M; 162 con más de 1M.
  - Países: España 295, México 260, EE.UU. 172, Colombia 142, Argentina 110, Perú 73. Unos 421 no declaran país.

### 9/12 · Monetización: reglas y plata (fuentes externas)
- **P: ¿Un canal animado con voz sintética puede monetizar?**
  - **R:** Sí, si el guion es original y no es contenido "en masa" o de plantilla. El 15/7/2025 YouTube rebautizó "contenido repetitivo" como "contenido no auténtico". Fuentes: TechCrunch, 9/7/2025; YouTube Help, julio de 2025.
- **P: ¿Qué cambió en 2026?**
  - **R:** El 16/7/2026 YouTube aclaró 3 tipos de contenido no auténtico: genérico, repetitivo o de plantilla; perturbador; y personajes de IA usados para temas sensibles **como finanzas** y salud. El artículo define "personajes de IA" como representaciones con IA de personas reales. Un canal con demasiado de cualquiera de los 3 no monetiza. Fuente: TechCrunch, 20/7/2026; no pude leer el texto oficial.
  - **Riesgo para nosotros: medio.** Moni es un personaje inventado, no la imitación de una persona real, y no damos consejos de inversión puntuales. El riesgo más real es el primer tipo: Shorts que parezcan hechos con la misma plantilla. Hay que variar formatos, escenas y estructura, y mostrar trabajo propio (cálculos, fuentes, opinión).
- **P: ¿Cuánto paga?**
  - **R:** Las fuentes son comerciales y se contradicen. Rango orientativo:
    - Largos de finanzas con público hispano: RPM de USD 1 a 5 por cada 1.000 vistas. Con público de EE.UU., más.
    - Shorts: centavos por cada 1.000 vistas, entre USD 0,03 y 0,35.
  - **Conclusión:** la plata está en los largos. Los Shorts sirven para conseguir suscriptores y para el umbral de 10 M de vistas en 90 días, no para facturar.
  - Fuentes: vidIQ, Infobae (10/6/2026), Dynamoi, FluxNote. La cifra real va a salir de nuestro propio Studio.

### 9/12 · ⚠️ El umbral de monetización se duplica el 1/2/2027
- **P: ¿Siguen valiendo 1.000 suscriptores y 4.000 horas?**
  - **R:** Solo hasta el 31/1/2027. YouTube lo anunció en agosto de 2026 (Forbes y TechTimes, 11/8/2026). Desde el 1/2/2027, los canales que se postulen por primera vez necesitan:
    - 1.000 suscriptores, igual que ahora;
    - y además **8.000 horas** de visualización en 365 días **o 20 M de vistas de Shorts** en 90 días.
  - Los que ya están en el programa lo conservan, pero tienen que aceptar los términos nuevos antes del 31/1.
  - Las fuentes no se ponen de acuerdo en un punto: si alcanza con postularse antes del 31/1 o si hay que estar aprobado. No pude abrir la página oficial porque la red de este entorno la bloquea. **Hay que confirmarlo en YouTube Studio > Ganar dinero.**
- **P: ¿Llegamos antes del 31/1 con las reglas viejas?** Cuenta hecha con Python a partir de `metricas.csv`:
  - **Horas:** teníamos 103 h en 28 días, unas 3,7 h por día. Para 4.000 h en los 53 días que quedan hacen falta **75 h por día, unas 20 veces más**. Eso equivale a unas 1.300 vistas diarias de largos con 3,5 min vistos por persona. Hoy los largos tienen entre 1 y 102 vistas cada uno.
  - **Shorts:** 10 M en 90 días son 111.000 vistas por día. Hoy son unas 3.600 por día (4 Shorts de alrededor de 900 vistas), **unas 30 veces menos**.
  - **Conclusión honesta:** con el ritmo actual, el 31/1 no se alcanza salvo con un video viral. El plan tiene que apuntar al umbral nuevo (8.000 h o 20 M), sin dejar de aprovechar un pico si aparece.
  - Las horas de visualización salen de los **largos**: las vistas de Shorts no suman horas. Esto confirma que la palanca es que los largos consigan impresiones y CTR.

### 9/12 · Canales animados o explicativos en español: quién creció y cómo
Datos de la YouTube API del 9/12, con los últimos 50 videos de cada canal; de Los Ecomonos, el historial completo.

| canal | creado | subs | videos | qué hace | mediana de vistas |
|---|---|---|---|---|---|
| **Los Ecomonos** (ES) | 3/2025 | 476 k | 125, todos largos | "X, explicado con plátanos": monos animados, economía y macro | largos de 10 min: 250 k |
| Economía Ilustrada (ES) | 3/2024 | 62 k | 37 | economía ilustrada | largos de 9 min: 117 k |
| Cápsula Mental | — | 73 k | 39 | "cada tema importante, en un solo video" | largos de 18 min: 123 k |
| **Madrazzo 3D** (BR) | 11/2026 | 12 k en 1 mes | 9 | "o mundo por dentro" en 3D: esquemas de corrupción y lavado | horizontales de 2 min: 150 k (máx. 1,15 M) |
| Michi ciencia | 1/2026 | 10 k | 58, todos Shorts | economía y psicología | Shorts: 14 k |
| Craftonomista (MX) | — | 8 k | 48 | economía en Minecraft | Shorts: 33 k |
| Sir Cerdo | — | 9 k | 77 | dinero explicado | Shorts: 9 k; largos: 380 |
| FinanzaClara (MX) | 6/2026 | 5 k | 52 | dibujos | Shorts: 1,7 k; largos: 4 k |
| Historias De Marcas (CO) | 4/2026 | 10 k | 108 | historias de empresas | Shorts: 4 k; largos: 94 |

**Respuestas:**
- **P8: ¿Puede crecer un canal animado de finanzas en español?** Sí, y mucho. Los tres grandes (Ecomonos, Economía Ilustrada, Cápsula Mental) tienen tres cosas en común:
  1. Casi todo largos, de 9 a 18 minutos.
  2. **Pocos videos y muy trabajados**: de 37 a 125 en total, con 1 a 2 por semana.
  3. **Un concepto de serie fijo** que se ve en el título: "explicado con plátanos".
  - Los que hacen sobre todo Shorts (Michi, Craftonomista, Sir Cerdo, FinanzaClara) se estancan entre 5 k y 10 k suscriptores.
- **Los Ecomonos no tuvo arranque lento.** Su primer video, "Qué es una criptomoneda explicado con plátanos" (3:44), hizo 212 k. En el primer mes de 2025 la mediana mensual fue de 200 a 400 k.
  - Empezó con definiciones que la gente busca ("qué es una hipoteca", "qué es el socialismo"), de 3 a 9 min.
  - Después pasó a temas de actualidad con miedo ("está a punto de explotar", "qué país quebrará primero"), de 10 a 12 min.
  - Sus mejores videos: "Comprar coche vs leasing" con 1,4 M, "IA más cara que los trabajadores" con 1,2 M, "Comprar casa vs alquilar" con 887 k.
  - *Inferencia:* una **metáfora visual fija** (plátanos = dinero, monos = gente) y **un solo formato repetido con calidad** pesan más que el volumen.
- **Madrazzo 3D, de Brasil, hizo 3,6 M de vistas en un mes con 9 videos.** Es lo más parecido a nuestro Mundo 3D. Usa:
  - videos **horizontales de 2 minutos**, que suman horas de visualización a diferencia de los Shorts;
  - fórmula fija en el título: "**A EXPLICAÇÃO MAIS SIMPLES DO MUNDO**" o "**COMO FUNCIONA**";
  - temas con escándalo y dinero de actualidad: lavado de dinero, Petrolão, Banco Master.
- **Alerta sobre nuestro nicho de precios y costos cotidianos.** Dos canales con títulos casi iguales a los nuestros:
  - **Finanzas a lápiz:** "El mismo coche, dos cuotas…" tuvo **240 vistas** y "¿Oferta o trampa?…" **203**. En el mismo canal, "Si no entiendes los bonos, NO entiendes el dinero" hizo **110 k** y "6 maneras en que los ricos ganan dinero con la deuda" **91 k**.
  - **Concepto Dinero:** "El precio tachado puede hacerte comprar…" tuvo **1.341**. En el mismo canal, "¿Por qué despegan jets privados sin pasajeros?" hizo **1,4 M** y "¿Por qué a los multimillonarios les gusta Mónaco?" **1,05 M**.
  - Coincide con lo nuestro: los largos de "costo real" sacaron entre 1 y 102 vistas.
  - *Hipótesis:* "cómo funciona el sistema, los ricos o el escándalo" despierta curiosidad, y "lo que te cobran de más" suena a sermón o a algo que ya se sabe. **Hay que probarlo con nuestros propios datos, no darlo por cierto.**

### 9/12 · Análisis grande: 36.339 videos de 961 canales, comparados dentro de cada canal
Método: el puntaje de cada video es sus vistas divididas por la mediana del mismo canal y del mismo formato (Short o largo). Videos con más de 14 días.
"Ganador" = 3 veces o más la mediana del canal. Al comparar dentro del canal se saca de encima el tamaño del canal: lo que queda es el efecto del tema y del título.

- **Corrige la alerta anterior:** en **largos**, los temas que más le ganan a su propio canal son justamente los nuestros.
  - Base: en todos los largos, un 15,7 % son ganadores.
  - **cuánto gana:** 28,3 % (240 videos).
  - **costo real:** 27,1 % (321 videos).
  - mentalidad: 21,7 %; historia de empresa: 20,7 %; trucos de precios: 20,4 %; ahorro: 19,8 %.
  - Abajo: inversión 10,1 % y curiosidad general 11,5 %.
  - **Lectura:** los ejemplos de Finanzas a lápiz y Concepto Dinero eran anécdotas. Con 321 videos, "costo real" rinde por encima de la media de su canal. **El nicho no es el problema.** Lo nuestro (1 a 102 vistas) viene más por el canal: cero historial, pocas impresiones, CTR. *Confianza media:* las categorías salen de una expresión regular sobre el título.
- **Shorts:** el tema y el título casi no mueven la aguja. Ningún rasgo pasa de ×1,2, salvo "vs" con ×1,6 y apenas 2 % de los títulos. Las categorías van del 8 % (inversión) al 21 % (cuánto gana y curiosidad). *Inferencia:* en Shorts manda el video (gancho, retención), no el título. Coincide con lo nuestro: "se quedaron para mirar" tiene correlación 0,62 con las vistas.
- **Títulos de largos que rinden más:**
  - con "cuánto": ×1,8;
  - con formato de lista ("5 cosas…", "top"): ×1,5;
  - con número: ×1,15;
  - con emoji: ×0,83, peor que la media;
  - con pregunta: ×0,89.
- **Duración de largos:** la mediana de los ganadores es 19:49 y la de los perdedores 15:55. Dentro de un mismo canal, el largo más largo rinde más. *Ojo:* puede ser que los canales dediquen más tiempo a los temas fuertes.

### 9/12 · Miniaturas: 461 de largos etiquetadas a ciegas por Gemini y cruzadas después con el puntaje
Gemini no sabía qué video había ganado. Hay 176 ganadoras, 168 de puntaje medio y 117 perdedoras.

| rasgo | ganadoras | medias | perdedoras |
|---|---|---|---|
| tiene número o monto | **41 %** | 33 % | 30 % |
| flecha o círculo rojo | 22 % | 26 % | **32 %** |
| antes y después, o "vs" | 7 % | 11 % | **15 %** |
| ilustración, no foto | **27 %** | 17 % | 17 % |
| cara humana | 81 % | 88 % | 87 % |
| deja algo sin resolver | 91 % | 85 % | 84 % |
| contraste alto | 88 % | 86 % | 82 % |

- La mediana es de 4 palabras en los tres grupos.
- **Lectura:** suma poner un número o un monto grande y que sea ilustración. La flecha o el círculo rojo y el "vs" partido en dos aparecen más en las perdedoras.
  - Nuestra miniatura B ("MISMA PIZZA $10 vs $18,80") cae en el patrón "vs". La A ("DELIVERY +80 %", con el recibo) cae en el patrón "número". Probar y comparar lo va a decir. *Confianza baja-media:* son 461 miniaturas.

### 9/12 · Guiones: 85 videos (44 ganadores y 37 perdedores del mismo canal) más 5 de Los Ecomonos, mirados por Gemini
- **Gancho:**
  - en ganadores: afirmación polémica 34 %, pregunta 14 %;
  - en perdedores: afirmación polémica 22 %, **pregunta 24 %**.
  - Arrancar con una pregunta rinde peor que arrancar con una afirmación fuerte. *Muestra chica.*
- **Ritmo:** no hay diferencia.
  - Shorts: unas 160 palabras por minuto y 4 cortes cada 10 s, en ganadores y en perdedores.
  - Largos: 155 palabras por minuto y 3 cortes cada 10 s.
  - El ritmo es lo mínimo exigible y no explica por qué un video gana.
- **Noticias económicas:** 7 de 37 perdedores y casi ningún ganador. La actualidad pura tiene riesgo; la actualidad contada como historia, no.
- **Pedir suscripción o comentario:** pasa igual en los dos grupos (39 % y 49 %). No hace diferencia.

**Los Ecomonos por dentro**, sobre 5 videos analizados:
- **Es comedia con elenco fijo y un mundo propio.**
  - Personajes con nombre: Mongo, Monolo, Moncho, Don Banano, doña Banana.
  - Un vocabulario inventado: "hojas verdes" es plata, "troncomóvil" es auto, "Platanorra" es Andorra.
  - Narrador con voz de mono, chistes visuales, efectos cómicos.
- **Empieza con una escena y no con un dato.** El primer dato llega entre los 13 y los 38 segundos.
  - Ejemplo: "Monolo y Moncho entran a la tienda de troncomóviles". Muestra los dos finales: diez años después, uno está arruinado y el otro tiene casa en el árbol.
- **Se ordena en capítulos con números.** "Capítulo 1: Dos firmas distintas", "Las 3 señales del crash". Al final dice "cuándo sí conviene", y eso le da imparcialidad.
- **Ritmo:** entre 130 y 185 palabras por minuto y 3 a 5 cortes cada 10 s, igual que el resto. La diferencia no está en la velocidad.
- **Su peor video es el más parecido a lo nuestro:** "La trampa de los coches a 199€ al mes" hizo 71 k, abajo de su canal.
  - Ese video arranca con un dato a los 4 segundos ("OFERTA 1 TONELADA 100") y es el que Gemini marca con "muchos cálculos seguidos que saturan".
  - El mejor, "Comprar coche vs leasing", con 1,4 M, arranca con una historia de dos personajes.
- **Para Moni:** ya tenemos un mundo animado y un elenco (Moni, Centavito su primo, Peso su pareja, Tarjetín, Infla). **No lo usamos como comedia ni como historia.** Hoy los largos son una voz que recita datos sobre gráficos.

## Conclusiones al 9/12: qué haría con todo esto
Base de datos: 52.365 videos de 2.309 canales; 36.339 comparados dentro de su canal; 461 miniaturas; 90 guiones mirados por Gemini; el historial completo de Los Ecomonos.

1. **El objetivo cambió de forma.** El 31/1 con las reglas viejas no se alcanza con el ritmo actual: hacen falta unas 20 veces más horas. A partir del 1/2 son 8.000 horas o 20 M de vistas de Shorts.
   - **Las horas salen de los largos.** Toda la estrategia tiene que girar en torno a que los largos consigan impresiones y retengan.
2. **El nicho sirve.** Dentro de su propio canal, "cuánto gana" (28 % de ganadores) y "costo real" (27 %) son los temas de largo que más rinden. La base es 16 %.
3. **Lo que falla es la forma, no el tema.** Los canales animados que crecieron en español (Ecomonos con 476 k, Economía Ilustrada con 62 k, Cápsula Mental con 73 k) tienen en común:
   - **Pocos largos y muy cuidados:** 1 a 2 por semana.
   - **Una serie reconocible en el título:** "…explicado con plátanos".
   - **Personajes con nombre que viven una historia,** con humor y un vocabulario propio del mundo.
   - **Arrancan con una escena y no con un dato,** y avanzan por capítulos con números.
   - Los que publican sobre todo Shorts quedan entre 5 y 10 k suscriptores.
4. **Para Moni** (propuesta, a decidir el 3/1 cuando se termina el manual congelado):
   - **Largos:** 2 por semana en vez de 4, con más tiempo de guion y animación cada uno.
   - **Serie fija en el título.** Por ejemplo, "…, explicado con monedas" o "Moni hace la cuenta".
   - **Historias con el elenco que ya existe.** Ejemplo: Centavito y Peso compran lo mismo de dos maneras y 10 años después se ve el resultado; Tarjetín como villano de la letra chica.
   - **Escena en los primeros 10 segundos.** El dato fuerte entre los 15 y los 40, ordenado en capítulos con números, y al final "cuándo sí conviene".
   - Duración de **10 a 15 min**: los ganadores son más largos que los perdedores del mismo canal.
   - **Títulos** con "cuánto" o con lista y número. Sin emojis ni preguntas genéricas.
   - **Miniaturas** con monto o número grande y estilo ilustración. Sin flecha roja y con poco "vs" partido.
   - **Piloto aparte:** horizontales de 2 a 3 min en 3D, al estilo de Madrazzo 3D ("cómo funciona…", "la explicación más simple"). Suman horas y tienen mucho más alcance por video que nuestros largos de hoy.
   - **Shorts:** se mantienen como fuente de suscriptores. El tema y el título casi no importan; manda la retención: gancho, 13 a 16 s, se quedan a mirar.
5. **Qué falta confirmar:**
   - la regla oficial del 31/1: si alcanza con postularse o hay que estar aprobado (ver Studio);
   - una ronda 2 de búsqueda con el cupo de mañana: canales "explicado con…" en Latinoamérica y la competencia argentina;
   - reintentar los 34 guiones que fallaron por el límite de Gemini;
   - los datos propios de la prueba de duración y de la apertura v3 (13/12).

### 9/12 (tarde) · Corrección y hallazgos nuevos
- **Corrección sobre Madrazzo 3D:** sus videos de 2 minutos son **verticales**. Son Shorts largos, no horizontales, y **no suman horas de visualización**. Retiro lo de "horizontales de 2 min suman horas" para ese caso.
- **Nuestros Shorts están clavados en unas 1.000 vistas.** De 46 Shorts, casi todos quedaron entre 750 y 1.250, y el máximo fue 2.416 (Messi por día).
  - *Lectura:* YouTube le muestra cada Short a un primer grupo de prueba, de unas 1.000 personas. Ninguno pasó esa prueba para que lo empujara más. El límite es "se quedaron para mirar" (27–46 %).
- **Videos largos que explotaron en canales chicos con nuestros temas** (de 36 k analizados, con vistas mayores a 3 veces los suscriptores y más de 50 k):
  - **Sesgos Financieros** (33,6 k subs, 22 largos, mediana 45 k). "7 cosas que YA NO vale la pena comprar en 2026" con **1,35 M**; "7 cosas que NUNCA debes comprar nuevas" con 1,01 M; "7 cosas 'caras' en las que sí vale la pena gastar" con 767 k; "7 cosas BARATAS que hacen tu vida más 'lujosa'" con 560 k.
    - **Es nuestro nicho, en formato lista de 7, de 13 minutos.**
    - Miniatura: **un solo muñeco dibujado con expresión fuerte** (enojado, sonriendo, guiñando), una mesa con los objetos del tema y 2–3 palabras grandes en amarillo ("YA NO VALEN", "VALEN CADA CENTAVO", "SEGUNDA MANO").
    - Sus fracasos eran fuera del nicho: iglesias (2,4 k) y género (1,8 k).
  - **Moatseek** (75 k subs, mediana **238 k**, 13 min). "Por qué ya NADIE compra Doritos" con 1,74 M; "Por qué no ser dueño de nada es TAN caro" (suscripciones) con 1,02 M; "Cómo BYD está DESTRUYENDO a las automotrices" con 849 k; "El plan de Bimbo para destruir a…" con 762 k.
    - Formato: "**Por qué…**" y "**El plan de [marca] para…**", sobre empresas y consumo, con el producto o el logo enorme en la miniatura.
  - **OPCIÓN FRUGAL** (43 k subs). "¡NO TIRES TU DINERO! QLED vs OLED: la verdad que ningún vendedor te contará" con **2,1 M**; "La estafa de los Smart TV" con 693 k. Es un consejo de compra puntual con advertencia.
  - **Marca Cruda** (7,6 k subs). "Pepsi: se rompió 2 veces, fue rechazada 3 veces… y así nació la mayor rival de Coca-Cola" con **1,1 M**; "La historia de KFC" con 278 k; "McDonald's" con 255 k. Historia de una marca contada como drama, de 17 a 22 minutos.
  - **StreamFlix** (10,7 k subs). "¿Cuánto dinero tiene en realidad MrBeast?" con **1,8 M**, de 13 minutos.
- **Lectura:** el consumo cotidiano **sí explota** en largos cuando:
  1. va en **lista con número** ("7 cosas que…"), en la vereda de "qué comprar y qué no", y no "cuánto te cobran de más";
  2. se cuenta como **"por qué ya nadie compra X" o "el plan de X"**, con la empresa como protagonista;
  3. es **la historia de una marca famosa** contada como drama.
- **Miniaturas de los canales animados que funcionan** (las miré una por una: Ecomonos, Economía Ilustrada, Sesgos Financieros, Cápsula Mental):
  - **un personaje grande con emoción exagerada**: gotas de sudor, ojos abiertos, enojo;
  - **2 o 3 palabras dramáticas** en un cartel: "LA ESTAFA", "LA GRAN MENTIRA", "NO COMPRES", "YA NO VALEN";
  - fondo simple y el objeto del tema.
  - **Nuestras miniaturas** son infografías con muchos números y "$???", con Moni chiquita y sin emoción. Están en la vereda contraria.
- **Personajes de los que ganan:** son "un tipo común" que **sufre** la economía (el gorila Mongo, el triángulo de Economía Ilustrada, el muñeco de Sesgos). El espectador se ve en él.
  - Moni es la **plata** misma, sonriente y prolija: una mascota, no alguien que sufre.
  - Ecomonos es comedia del mundo, con un vocabulario propio.
- **Los canales nuevos despegan en sus primeros videos, así que "somos nuevos" no explica lo nuestro:**
  - **Sesgos Financieros** (creado el 2/8/2026):
    - video 3 con 13 k, video 4 con 56 k, video 5 con 109 k, video 8 con 310 k, video 14 con 1,35 M;
    - un largo cada 5 días, de 13 minutos;
    - **sus dos primeros videos (1,7 k y 2,4 k) eran temas de opinión** (mujeres contra hombres, iglesias). Despegó cuando pasó a listas de consumo.
  - **Marca Cruda** (creado el 7/5/2026): el video 2, sobre Levi's, hizo 236 k. Publica 2 por semana, de 15 a 24 minutos.
  - **Moatseek:** su primer video, "Cómo Nike creó a su peor amenaza", hizo 617 k. Sus Shorts de 1 minuto sacaron entre 2 y 4 k.
  - **Conclusión:** los primeros largos de un canal nuevo **se prueban igual**. Que los nuestros sacaran entre 1 y 102 vistas, con 0,7–1,1 % de CTR, es un problema de **presentación** (miniatura y título) y de **tema elegido**, no de la edad del canal. **Corrijo** lo que puse antes sobre "es por el canal".

### 9/12 · Ronda 2: 35 búsquedas, 1.093 canales y 26.638 videos más
(El límite diario de búsquedas cortó en 35 de 60. El resto de la ronda queda para mañana.)

- **Copiar y adaptar funciona:** **MonkeyExplains** (en inglés, 269 k subs, "Simple & Unserious explainers") es el original del que salió **Los Ecomonos** en español. La idea de "monos que explican la economía" llevada a otro idioma armó un canal de 476 k en 21 meses.
- **"La verdad sobre [marca o producto del súper]" es nuestro nicho y explota.** JPaniagua Docs, canal creado en 6/2026:
  - "La VERDAD sobre GREAT VALUE: ¿Walmart nos está engañando?" con **1,08 M**;
  - "La VERDAD sobre KIRKLAND" con 333 k;
  - "La crisis de DORITOS: ¿por qué ya nadie quiere comprarlos?" con 271 k;
  - "La verdad sobre EL BUEN FIN: ¿estafa o descuentos reales?" con 244 k;
  - "Cómo se fabrican los Ferrero Rocher" con 227 k.
- **"Cómo funciona REALMENTE X (paso a paso)":** Dinero Desarmado, canal creado el 3/11/2026, metió su primer video, sobre el lavado de dinero, en **2,69 M**.
  - Del mismo canal, "Cómo funcionan REALMENTE las TARJETAS DE CRÉDITO" sacó **436** y "las estafas por WhatsApp", 430.
  - **Lección:** la fórmula del título no alcanza. El tema tiene que tener algo prohibido, escondido o famoso (lavado, Ponzi, casinos, marcas). Un tema "de clase" como tarjetas o inflación, aunque esté bien explicado, no arranca.
- **"La explicación MÁS SIMPLE":** Lógica Neuronal (4 k subs) hizo **1,1 M** con "Así funciona la inteligencia artificial · la explicación más simple".
- **Patrón general (ronda 1 y 2):** cada canal vive de 1 a 3 golpes enormes y el resto anda bajo. **Hace falta volumen de intentos con calidad.** Con 2 largos por semana hay 8 intentos por mes. El que pega trae suscriptores que miran los siguientes.

### 9/12 · Gemini sobre NUESTROS largos, con la misma vara que a los demás
| video | vistas | gancho | 1.er dato | cortes cada 10 s | emoción |
|---|---|---|---|---|---|
| Cuánto paga YouTube | 106 | comparación ("$400 o $12.000") | 3 s | 2 | curiosidad |
| GTA 6 | 73 | cifra ("$3.790 M en un día") | 0 s | 2 | sorpresa |
| MrBeast | 5 | cifra en contradicción | 3 s | 2 | sorpresa |
| Plan 90 días | 4 | Moni con humor | 41 s | 3 | humor |
| Envío gratis | 2 | (Gemini no pudo verlo: video demasiado nuevo o privado) | | | |

- **Diferencias con los ganadores:**
  1. **Cortes:** nosotros, 2 cada 10 s. Los animados que ganan, de 3 a 5.
  2. **Arrancamos con un número;** los que ganan, con una escena o un personaje.
  3. **Puntos débiles que Gemini repite:** "exceso de datos numéricos seguidos", "transición rápida", "densa". Es la misma crítica que le hace al peor video de Ecomonos.
  4. **Música "corporativa o financiera"** contra música y efectos de comedia.
  5. **No hay personajes que vivan algo.** Moni presenta, pero no le pasa nada.
- **El mismo tema, con otro paquete:** "¿Cuánto dinero tiene en realidad MrBeast?" de StreamFlix (canal de 10 k) hizo **1,8 M**. El nuestro, de MrBeast, hizo **5**. El tema no era el problema.

### 9/12 · Plan completo
Propuesta escrita en el doc "Plan Moni Finanzas 2027": https://claude.ai/artifact/6mpBpDJg39PQVKGgFceJ3F

### 10/12 · Ronda 3: 76 búsquedas, 935 canales nuevos; total 4.504 canales y 158.952 videos
Datos crudos en el scratchpad (`inv3/`); los videos analizados por Gemini van con su id en `inv3/gemini/`.

**Shorts contra largos (lo que pidió el usuario):**
- Canales creados desde marzo de 2026 con 15 videos o más (465):

  | tipo de canal | n | subs (mediana) | con al menos 1 largo de más de 100 k | con 10 k subs o más |
  |---|---|---|---|---|
  | mayoría largos (menos de 30 % Shorts) | 120 | 7.195 | 69 % | 41 % |
  | mixtos | 29 | 2.460 | 41 % | 28 % |
  | mayoría Shorts (70 % o más) | 316 | 1.820 | 3 % | 27 % |

  - *Ojo:* los canales salieron de búsquedas de temas de largo, así que hay sesgo. Aun así, la diferencia es grande.
- **Los canales grandes separan los Shorts.** Los Ecomonos (476 k) no sube Shorts en el canal principal: los pone en "Ecomonos Shorts", que tiene 1.750 subs.
  - Moatseek (75 k), Cápsula Mental (73 k) y Economía Ilustrada (62 k) suben de 2 a 6 Shorts por cada 30 largos o más.
- **Los canales de Shorts animados de finanzas** (Craftonomista, Sir Cerdo, Michi ciencia, FinanzaClara) tienen entre 5 k y 10 k subs, con medianas de 1,7 k a 33 k vistas, y sus largos no arrancan: Sir Cerdo, 380; Craftonomista, 1.005.
- Gemini sobre 12 Shorts de referencia: los que más vistas tienen son de **humor o de una noticia del momento con analogía** ("La caída de UENO explicada con plátanos", con 78 k; "Gastos hormiga explicados en Minecraft", con 195 k). Los de mediana son consejos genéricos.
- **Conclusión:** el pausado es correcto. Los cortes de los largos se suben solo como apoyo: una escena graciosa y entera, no "el dato", con el largo como Video relacionado. Que no se espere que traigan horas.

**Fórmulas que explotaron en canales chicos (ronda 3; vistas contra suscriptores):**
1. **"El [producto] que TODOS compran (y el que deberías comprar)"**. Caro Por Dentro, creado el 29/9/2026, con 4,1 k subs:
   - heladera, **1,58 M**;
   - lavarropas, 151 k;
   - "7 cosas para casa que YA NO vale la pena comprar en 2026", 256 k (es el mismo tema que el e07);
   - "7 cosas que DEBES comprar para casa antes de ahorrar", 140 k.
   - Sus fracasos: "Alquilar o comprar", 433, y "8 compras que te dejan justo a fin de mes", 478. Fallan los temas abstractos o "de clase".
2. **"X baratos que NADIE compra (pero son iguales a los caros)"**. Ejemplos:
   - llantas de Walmart, 451 k en un canal de 1,5 k;
   - cremas de farmacia, 372 k y 649 k, en canales de 1,4 k y 4,6 k;
   - camionetas, 155 k (1,2 k subs);
   - whiskies de súper, 305 k (4,2 k subs).
   - Gancho típico: **"una llanta de $86 y una de $220 pueden salir de la misma fábrica"**, en el segundo 1.
   - Es el formato exacto de "segundas marcas".
3. **"Cómo funciona REALMENTE [algo prohibido]"**: lavado de dinero, 2,69 M y 891 k; esquema Ponzi; casinos. En los dos casos el primer dato llega a los 17–39 s, después de una escena imaginada ("Imaginá que alguien te deja un bolso con un millón de dólares").
4. **"La caída de [empresa conocida] / ¿Qué pasó con X?"**:
   - Movistar, 1,22 M (Salva tu bolsillo, 21 k subs);
   - VEVO, 966 k, y "Por qué todo el mundo odia a Nestlé", 635 k (Hiper Curioso, 11,6 k);
   - "Por qué ya nadie quiere la Cybertruck", 116 k en un canal de 1,7 k.
5. **"China le está comiendo el negocio a [marca]"**. Titanes Tecnológicos, creado el 23/9/2026: JBL, **5,4 M**; freidora de aire, 1,1 M. Su lectura: "lo que pagás por la marca".
6. **"¿Cuánto gana el dueño de un McDonald's?"**, 219 k (1,8 k subs), y **"¿Cuánto dinero tiene en realidad MrBeast?"**, 1,8 M.
7. **"Productos populares que son una estafa en secreto"** (en inglés, animado 2D), 800 k con 2,9 k subs. Arranca con el agua embotellada en el segundo 4.

**Lo que Gemini repite de los ganadores** (18 analizados):
- **El gancho es una comparación de precio o una escena imaginada**, nunca una definición. En las listas el primer dato llega en 1–4 s; en "cómo funciona", a los 17 s, después de la escena.
- **De 3 a 4 cortes cada 10 s** (igual que la meta del manual).
- **Siempre un nombre propio**: una marca, una cadena o un famoso. Nunca "los bancos" en general.
- **Sus puntos débiles son los nuestros**: "bloque explicativo/técnico que frena la lista" (UTQG en llantas, química en cremas, bujes en camionetas). Es lo mismo que nos marcó en el 1:10 y el 3:00 del e07.
- **Los perdedores del mismo canal** tenían gancho igual de bueno, pero temas sin marca ni objeto ("errores bancarios", "sesgos cognitivos", "presión de las llantas").

**Patrón general (las 3 rondas):** cada canal nuevo vive de 1 a 3 golpes. El tema con **objeto o marca concreta + decisión de compra** ("cuál comprar", "nadie compra", "ya no vale") es el que más golpes da en canales chicos. Lo abstracto ("ahorro", "inflación", "tarjetas") no arranca ni bien hecho.

### 11/12 · Ronda 4: ¿canal nuevo de "ganar dinero con IA"? 54 búsquedas, 1.050 canales y 48.357 videos más
Pedido del usuario: analizar si conviene un canal nuevo que enseñe a ganar dinero con IA (Claude, canales, webs, imágenes, videos, copywriting, cursos), y el canal de Adrián Sáenz y parecidos.

**El mercado:**
- En los datos hay 212 canales de IA en español y 258 en inglés (con 40 % o más de títulos de IA).
- Canales de IA en español con 8 videos o más:
  - suscriptores: mediana de 31 k;
  - mediana de vistas por largo: 4,1 k;
  - por Short: 1,3 k.
  - En inglés las medianas son de 105 k suscriptores y 22 k vistas por largo.
- **Canales nuevos** (creados desde 6/2025) de largos en español:
  - **IA** (n=18, muestra chica): 44 % llegó a 10 k subs; **28 % a 50 k**; 61 % tiene un video de más de 100 k.
  - **Otros temas** (finanzas, consumo, empresas, curiosidades; n=254): 48 % llegó a 10 k; 15 % a 50 k; 70 % tiene un video de más de 100 k.
  - La IA da techos más altos, pero no es más fácil arrancar.
- **Se está saturando rápido.** Videos en español con "Claude" en el título, por mes:

  | mes | videos | mediana de vistas |
  |---|---|---|
  | 4/2026 | 37 | 9,2 k |
  | 8/2026 | 90 | 5,7 k |
  | 10/2026 | 193 | 3,7 k |
  | 11/2026 | 403 | 2,7 k |

  - *Ojo:* las búsquedas traen más lo reciente, así que los números de cada mes no son exactos. La tendencia igual es clara: 10 veces más videos y la mitad de vistas cada uno.
- **Temas dentro de IA** (largos en español; vistas contra la mediana del propio canal):
  - Gemini, 1,71×;
  - automatización y agentes, 1,23×;
  - videos con IA, 1,19×;
  - curso o tutorial, 1,17×;
  - Claude, 1,16×;
  - "ganar dinero", 1,05×;
  - imágenes, 0,92×;
  - TikTok y redes, 0,88×.
  - **"Ganar dinero con IA" rinde igual que el resto del canal: el título solo ya no empuja.**

**Adrián Sáenz** (4,15 M subs, canal de 2013, España):
- 50 largos, mediana de **268 k**, sin Shorts (los Shorts van a un segundo canal de podcast con 77 k subs).
- Mezcla tres formatos:
  - entrevistas largas de 80 a 120 min (la de un médico del sueño tiene 3,7 M);
  - "ganar dinero con Claude": "Dame 34 minutos y te doy 1.000 horas de conocimiento sobre Claude", 1,5 M; "6 formas de ganar dinero con Claude siendo estudiante", 650 k; "He creado un canal de YouTube solo con Claude", 519 k;
  - "la gente se está haciendo millonaria con X".
- **Sus últimos videos de Claude bajan:** "Cómo ganar $179 al día con fábricas de Claude", 89 k, y "3 negocios para reemplazar tu sueldo con Claude", 214 k. Contra 1,5 M en septiembre.
- Gemini: cara a cámara, 0,2 a 3 cortes cada 10 s; vive de su credibilidad ("portafolio de 7 cifras") y de 14 años de audiencia. **No se puede copiar sin cara ni historia propia.**

**Parecidos que crecieron desde cero:**
- Ramiro Cubria (Argentina, 43 k): "11 negocios MUY rentables con Claude que podés hacer de noche", 289 k. Cara a cámara y muestra sus ventas ("$1.105.000 en 90 días").
- Claridad Artificial (6/2025, 60 k): "La versión de Claude que nadie te explica", 345 k. Voz y pantalla.
- Patricia Palazón (6/2026, 14 k): DeepSeek, 301 k. Cara y pantalla.
- Sebastian Lillo (5,7 k): "Así creo Shorts virales de esqueletos con IA", 339 k.
- Date Un Top (69 k): "Nueva IA mejor que Nano Banana", **7,3 M**. Herramienta nueva el día que sale.
- David Hurtado Torán (9/2026): "Te explico los agentes de IA en 20 minutos", 523 k.
- **Sr. Valdés** (8/2026, 4,5 k subs): "La IA va a ACABAR con casi todas las carreras universitarias… menos estas 10", **662 k**, con mediana de 45 k. **Es animación 2D con un narrador animado y personajes.** Es el único ganador animado y no es un tutorial: habla de IA, trabajo y plata.

**Lo que repiten los ganadores (Gemini, 15 videos):**
- cara o voz real y grabación de pantalla;
- prueba de resultados (ventas, ingresos, "lo probé");
- **herramienta nueva el día que sale**.
- Los perdedores son tutoriales de una herramienta chica ("time lapse de plantas con IA", 1 k; "esta IA te ahorra horas de escritura", 6 k) o comparativas de modelos que se vencen en semanas.

**Conclusión:**
1. Un canal sin cara que enseñe "cómo ganar plata con IA" compite con 400 videos por mes, se vence cada mes (cambian las herramientas) y necesita **prueba de resultados**. Sin eso, YouTube y el público lo leen como "gurú".
2. Lo que sí encaja con lo que sabemos hacer (animación con historia) es el ángulo de **Sr. Valdés**: IA, trabajo y plata contados como historia ("qué trabajos sobreviven", "cuánto cuesta la IA", "cómo gana plata OpenAI", "la estafa de los cursos de IA"). Puede ir **dentro de Moni** como temporada o en un canal hermano.
3. Si el usuario quiere el canal de "ganar plata con IA", el formato que tiene evidencia es **el suyo, con su cara y sus números**: "armé un canal animado entero con Claude: cuánto costó y cuánto ganó", con grabación de pantalla real. Es la historia que ya estamos viviendo y la única que nadie puede copiar.

## 12/12 · Ronda 5: búsqueda amplia de nichos

Consultas: `scripts/consultas_5.txt` (127 búsquedas en nichos generales, desde 01/12/2025). Canales nuevos respecto de la ronda 4: 2.396. Enriquecidos: 2.460 canales, 107.539 videos.

Mediana de suscriptores y porcentaje de canales con 10k+, 50k+ y con algún video >100k (solo canales nuevos, con 8+ videos, y al menos 40 % de sus videos en el nicho por título):

| Nicho | n | Subs (mediana) | 10k+ | 50k+ | Video >100k |
|---|---|---|---|---|---|
| Cine/series | 9 | 124.000 | 89 % | 78 % | 78 % |
| Estafas/crimen | 6 | 206.030 | 50 % | 50 % | 67 % |
| Autos | 41 | 36.000 | 73 % | 46 % | 59 % |
| Comida/bebidas | 10 | 5.915 | 30 % | 20 % | 50 % |
| Videojuegos | 53 | 8.720 | 47 % | 38 % | 47 % |
| Precios/consumo | 34 | 4.410 | 38 % | 15 % | 41 % |
| Deportes | 11 | 1.230 | 36 % | 18 % | 36 % |
| Viajes/hoteles | 22 | 5.985 | 41 % | 14 % | 27 % |
| Mascotas | 13 | 1.260 | 15 % | 15 % | 23 % |
| Economía/países | 40 | 1.133 | 30 % | 8 % | 22 % |
| Marcas/empresas | 44 | 352 | 16 % | 9 % | 18 % |
| Cosmética/moda | 26 | 2.290 | 23 % | 8 % | 15 % |
| IA/tecnología | 45 | 2.940 | 33 % | 16 % | 13 % |
| Dinero/millonarios | 102 | 110 | 16 % | 12 % | 12 % |

Lectura: la clasificación por palabras clave es aproximada (n chico en algunos nichos). Los nichos con más canales que superan 100k en un video son cine/series, estafas/crimen, autos y comida/bebidas. "Dinero/millonarios" tiene muchos canales pero casi ninguno despega: la competencia es alta y el techo es bajo.

Videos largos de canales nuevos que superaron 5× sus suscriptores y 100k vistas en menos de un año: 671. Los ejemplos más fuertes: "Destino Real Vadube" (951 k subs; 15,9 M, 9,7 M y 7,1 M), "Carlos Brandt | El Mer" (320 k; 13,0 M sobre productos de ROSS), "Detrás del Enigma" (600 k; 7,0 M, 5,0 M, 4,0 M), "Alerta de Consumo" (31,8 k; "8 whiskys que NO debes comprar", 4,6 M), "The Philosophy Of Mark" (116 k; Panera 3,3 M, Crumbl 3,3 M), "Fábrica Oculta" (Rolex 2,6 M con 72,5 k subs), "Detrás del titular" (38 k; Sinaloa 3,1 M), "Nigel Lewis" (347 k; cerdo 4,5 M).

Conclusión para un canal nuevo: el patrón que más se repite en formatos de "por dentro" (cómo se fabrica, la verdad sobre productos, la fábrica, lo que nadie cuenta de una marca) con video largo. Las historias animadas de estafas y crímen también aparecen mucho. Dinero/millonarios genérico está saturado.

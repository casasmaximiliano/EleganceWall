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

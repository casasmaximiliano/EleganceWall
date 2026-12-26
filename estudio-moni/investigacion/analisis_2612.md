# Análisis de métricas y competencia (26/12/2026)

## Datos propios (Studio + Metricool, ~26/12 18:30 ART)
| Short | Texto del cuadro 1 | Se quedaron | Retención media |
|---|---|---|---|
| ep01_s4 | $40,000 cash. Would you sell? | 50,7 % | 52,2 % |
| ep01_s1 | The $4,000 mistake | 48,8 % | 66,3 % |
| ep01_s3 | An ice cream shop in January | 39,5 % | 63,3 % |
| ep02_s3 | You paid to make less | 37,7 % | n/d (5 h de vida) |
| ep02_s1 | She only needed 4 minutes | 37,4 % | 67,0 % |
| ep01_s5 | Never hide boxes in this sink | 33,9 % | 74,7 % |
| ep02_s4 | She only asked for one thing | 27,8 % | 81,2 % |

Largos: EP02 205 impresiones, CTR 1,5 %, 11 vistas (exploración 45 %, búsqueda 27 %, sugeridos 18 %). EP01 50 impresiones, 0 % CTR, 1 vista.

## Lectura (hipótesis, muestra chica)
- Shorts: el freno es el primer cuadro (local vacío o sujeto tapado, sin caras). Las dos tarjetas con cifra en dólares retienen más; las de "She…" sin contexto, menos.
- ep01_s4 cae de golpe en la cola (tarjeta final). Probar cierre en el remate, sin tarjeta.
- Largos: casi no hay impresiones; miniaturas sin conflicto ni "vos".

## Competencia (API de YouTube + Gemini, canales chicos con 20k–175k vistas desde sep 2026)
Miniaturas: personaje "YOU" con flecha, un antagonista, un papel/objeto del conflicto, a veces una cifra grande.
Títulos: "POV: pasó X — entonces vos Y". Guion: escena concreta con persona y conflicto en los primeros 6–19 s.
Estilo dominante: cómic 2D. Ritmo de cambios de imagen 1–5 por 10 s (el nuestro está en ese rango: no es el problema).

Herramientas: `scripts/yt_buscar.py`, `scripts/gemini_video.py` (mira y escucha por URL).
Los puntajes de gancho de Gemini no sirven (7–10 a todo, sin relación con los datos reales).

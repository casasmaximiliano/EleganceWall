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

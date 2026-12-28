# Quién hace cada cosa (28/12)

Medido con 15 errores escondidos en el guion del especial (se quitó la acción que mostraba lo que se dice):

| Revisor | Encontró | Costo |
|---|---|---|
| Gemini 3.1 Flash-Lite, preguntando «qué falta» | 4 de 15 | gratis |
| Gemini 3.1 Flash-Lite, frase por frase | 10 de 15 (y muchas falsas alarmas) | gratis, 24 s a 95 s |
| Gemini 3.5 Flash-Lite, frase por frase | 7 de 15 | gratis |
| Claude Haiku | 8 de 15 | 154 000 tokens |
| Claude Sonnet | 7 de 15 (menos falsas alarmas) | 106 000 tokens |
| Gemini 3.1 + Haiku | 13 de 15 | |
| Gemini 3 Flash y Gemma 4 | sin respuesta: cupo agotado o servicio saturado | gratis |

Una sola prueba: los números orientan, no son exactos.

| Tarea | Quién |
|---|---|
| Que lo dicho se vea, en el guion | Gemini gratis filtra → Claude decide y corrige |
| Caras u objetos sin dibujar, choques, saltos, tirones, compresión | programas propios, sin IA |
| Primera mirada a miniaturas y escenas (`ojo.py`) | Gemini gratis; si no contesta, Claude |
| Buscar tendencias, mirar videos ajenos, leer la curva | tarea diaria programada + Gemini |
| Impresiones y clics | Apps Script de Google (falta conectarlo) |
| Guion, motor, 3D, última mirada | Claude |
| Render | este contenedor (4 procesadores, sin placa de video): es el cuello de botella |

Límites: en el plan gratis Google puede usar lo que se manda para mejorar sus productos; solo se mandan guiones e imágenes propias, nunca datos personales. El cupo es por proyecto: más claves del mismo proyecto no suman.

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

## Otras IA miradas el 28/12 (búsqueda en internet; confirmar precios antes de pagar)

- **OpenAI (GPT), por API:** no hay crédito gratis al registrarse. A cuentas elegibles les regalan tokens por día si aceptan compartir lo que mandan (página de ayuda oficial: de 250 000 a 1 millón en los modelos grandes y de 2,5 a 10 millones en los chicos, según el nivel). Es lo más prometedor como segundo revisor. ChatGPT Plus no incluye la API.
- **Nano Banana (Google):** por API no tiene nivel gratis (unos 0,034 USD por imagen de 1K); en la app de Gemini sí, a mano. No sirve para miniaturas: tienen que salir del motor.
- **Grok (xAI):** sin nivel gratis claro; las fuentes se contradicen. Descartada.
- **Groq, OpenRouter, Mistral, Cerebras:** cupos chicos o de prueba; sin confirmar que miren imágenes gratis.
- **vidIQ (conector de Claude):** plan gratis de unos 150 créditos por mes, unos 5 por consulta. Títulos y palabras que se buscan. Para probar.
- **Kaggle:** máquinas gratis con placa de video. Serviría para Blender, no para el render final (usa procesador). Falta confirmar si sus reglas permiten este uso.
- **Render:** `herramientas/render_tramos.py` (tramos cortos, cuida la memoria, reintenta). Con 4 procesos y tramos largos el sistema mató uno por falta de memoria.
- La revisión diaria corre con Sonnet (aceptado por el usuario si la calidad alcanza): si sus informes salen flojos, volver al modelo de siempre.

## Pendiente al 29/12
- **OpenAI:** la clave está guardada como secreto del entorno y responde, pero la cuenta no tiene crédito. Cuando tenga: prueba de los 15 errores plantados contra Gemini antes de darle tareas.
- **El repositorio es público:** nunca guardar claves ni datos personales. Falta que el usuario decida si se separa lo privado de los videos.

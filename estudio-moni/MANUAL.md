# Manual de Moni Finanzas (v2, vigente desde el 10/12/2026)

Este manual manda sobre todo lo demás. Sale de la investigación del 9/12: unos 88 mil videos de unos 3.400 canales, 461 miniaturas y unos 100 guiones. Las notas están en `investigacion/NOTAS.md`. El plan completo está en el doc https://claude.ai/artifact/6mpBpDJg39PQVKGgFceJ3F.
Lo anterior (manual v1, estrategia de diciembre, plan de contenido) está en `archivo/2026-12-plan-viejo/` y ya no vale.

## Meta
- **Postularse al Programa de socios antes del 31/1/2027 a las 23:59 UTC** (20:59 en Argentina), con 1.000 suscriptores y 4.000 horas. Si la solicitud entra antes de esa hora, se revisa con las reglas viejas aunque la aprobación llegue en febrero (dato de Studio que confirmó el usuario).
- Si no llegamos, la meta pasa a las reglas nuevas: 8.000 horas en 365 días (22 h por día) o 20 M de vistas de Shorts en 90 días.
- **Las horas salen de los largos.** Los Shorts traen suscriptores.

## Cuenta
- Un solo canal: @moni.finanzas. No se abren canales nuevos antes del 31/1.
- Se mantiene @moni.finanzas. No se borra ni se oculta nada.
- Si después de 6 largos con el formato nuevo la mediana del CTR sigue por debajo de 2 % y ninguno pasa las 1.000 vistas en 7 días, se evalúa abrir un canal nuevo con el mismo formato.

## Nicho: la plata detrás de lo que comprás
- Consumo, marcas y precios para Latinoamérica. Montos en dólares, voseo, cada número verificado con Python y con su fuente.
- Cuatro ángulos para los largos:
  1. Lista: "7 cosas que ya no vale la pena comprar en 2027".
  2. La verdad sobre una marca: "La verdad sobre [marca]", "Por qué ya nadie compra [X]", "El plan de [marca] para…".
  3. Cuánto tiene un famoso: "Cuánta plata tiene de verdad [famoso]".
  4. Cómo funciona lo prohibido: "Cómo funciona REALMENTE [estafa o esquema]".
- **Queda afuera:**
  - lecciones de manual (tarjetas, interés compuesto, 50/30/20);
  - inversión;
  - noticias económicas sueltas;
  - opinión;
  - el tono de sermón.

## Personajes
- **Peso** (pareja de Moni) cae en todas las trampas. Es la cara de las miniaturas, con emoción exagerada: sudor, pánico, enojo.
- **Moni** hace la cuenta, rápida e irónica. Nunca sermonea.
- **Centavito** (primo de Moni) es el de 20 años: FOMO, cripto, celular nuevo.
- Hay **un villano por episodio**: Tarjetín, Ofertín, Cuotín, Infla, Fomito, los Zombis.
- **Mundo:** Villa Moneda. La plata son "billetitos" y el súper es el de Don Cobre. Los chistes salen de ese vocabulario.

## Largo de serie (3 por semana hasta el 31/1: miércoles, viernes y domingo a las 18:00; desde febrero se decide si se pasa a 2)
- Un largo no sale si no pasó la revisión de Gemini ("espectador crítico") y la aprobación del usuario.
- Historia en 2D con humor, de 8 a 12 minutos, entre 1.300 y 1.800 palabras.
- **Estructura:**
  - **0:00–0:20:** una escena de Peso. Se adelanta el final ("10 años después…").
  - **0:20–0:45:** la promesa y el número del título.
  - **Capítulos numerados** de 1 a 1,5 min: una miniescena, la cuenta de Moni en la pizarra (un número por pantalla), un chiste y un pase al siguiente.
  - **Antes del final:** "cuándo sí conviene".
  - **Cierre:** se resuelve la escena inicial y se manda al próximo episodio.
- **Ritmo:**
  - de 3 a 5 cortes cada 10 s;
  - nunca dos cuentas seguidas sin una escena en el medio;
  - un chiste cada 30 s;
  - música y efectos de comedia, no música corporativa.
- **Miniatura:** Peso o Moni grande con emoción, 2 o 3 palabras en un cartel ("YA NO VALEN", "LA ESTAFA"), el objeto del tema y, si suma, un número grande.
  - **No van:** flechas rojas, "vs" partido, infografías ni "$???".
  - En Probar y comparar, la A lleva emoción y palabras, y la B emoción y número.
- **Títulos:** con "cuánto", lista con número o "la verdad sobre". Sin emojis ni preguntas genéricas. Se prueba el remate fijo ", explicado con monedas".

## Shorts (en pausa desde el 10/12, decisión del usuario)
- **No se producen Shorts nuevos** ni se gastan créditos de ElevenLabs en ellos: los datos dicen que no mueven lo que necesitamos (horas de largos).
- **Solo cortes de los propios largos:** un fragmento vertical del episodio (la mejor escena o el gancho), con las voces ya grabadas, que acompaña al largo y lo lleva como "Video relacionado". Sin voces nuevas.
- Lo viejo (3 por día con `plan/plan_titulos.md`) queda guardado por si se retoma; se decide con los datos de la ronda 3 de investigación.
- **Meta de cada corte:** que más del 50 % se quede a mirar y que lleve gente al largo.

## Medición
- **Largos:** se leen a las 24 h y a los 7 días.
  - CTR: bien si llega a 4 % o más; mal si queda por debajo de 2 %.
  - Retención a los 30 s: 70 % o más.
  - Porcentaje visto: 35 % o más.
- **Shorts:** se leen al día siguiente; la meta es que se quede a mirar el 50 % o más.
- Todo se registra en `metricas.csv`.
- **Lectura grande:** después de 6 largos y después de 16.

## Agentes y cupo
- Las tareas pesadas van a otras IA mediante scripts que devuelven resúmenes cortos: ver videos y miniaturas, investigar, primeros borradores y revisiones. Se usan Gemini y, si se habilita, OpenAI.
- La versión final del guion, la verificación de los números y el render los hace Claude.

## Ciclo de trabajo
- Todos los días: datos del día anterior, el informe de 5 líneas y la producción del día siguiente con la entrega completa en el calendario del iPhone (https://claude.ai/artifact/SPLppXuGb86ztkgUvsncoA).
- Una vez por semana: una búsqueda de canales y videos nuevos en YouTube, anotada en `investigacion/NOTAS.md`.

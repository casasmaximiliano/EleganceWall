# Estrategia del canal (vigente desde diciembre 2026)

Reglas surgidas de las analíticas de los primeros 11 días (41 Shorts, 4 largos) y de Ask Studio.
Estas reglas mandan sobre cualquier regla anterior que las contradiga.

## 1. Nicho, subnicho y promesa
- **Nicho:** finanzas personales cotidianas para Latinoamérica (48 % AR, 12,5 % MX, 4 % PE). Montos en dólares, voseo.
- **Subnicho principal (4 de cada 5 piezas):** las trampas del consumo y cuánto te cuestan de verdad: envíos, delivery, precios $9,99, 2x1, promos, gastos hormiga, suscripciones, cuotas, supermercado, kiosco.
- **Subnicho secundario (1 de cada 5):** cuánto gana o cuánto cuesta algo de famosos y marcas (Messi, McDonald's, Coca-Cola), siempre bajado a tu bolsillo.
- **En pausa (3–4 semanas como mínimo):** videojuegos (GTA), tecnología, empresas sin relación con el consumo diario y conceptos sueltos (interés compuesto, 50/30/20, empezar a los 25 vs. 35, alquilar vs. comprar) si no hay una historia de compra que los ancle.
- **Promesa de cada video (obligatoria, se escribe antes del guion):** "Al final vas a saber cuánto te cuesta **[X]** por año y cómo frenarlo." Si un tema no entra en esa frase, no es para el canal.

## 2. Prueba de demanda (obligatoria antes de escribir)
Cada tema necesita **al menos 2 de estas 3 pruebas**, anotadas en `plan_contenido.md`:
1. **Datos propios:** un Short nuestro del mismo tema con 45 % o más de "se quedó a mirar", o un comentario de un espectador que lo pida.
2. **Búsqueda real:** la frase aparece en el autocompletado del buscador de YouTube (se prueba desde el celular), o en YouTube Studio → Analytics → **Investigación**. Ojo: nuestros largos se descubren desde Inicio (74 %), así que esta prueba se puede reemplazar por la 3.
3. **Ya funcionó afuera:** 3 o más videos del último año, de canales con menos de 100.000 suscriptores, con más vistas que suscriptores. También vale un video que haya funcionado muy por encima del resto en un canal parecido (por ejemplo, las listas de hábitos y reglas de Finanzas Simplificadas).

## 3. Shorts
- **Formato único:** 2D en la sala cálida, Moni contra la tentación (carrito, cafecito, Tarjetín, etc.). Se pausan los Shorts explicativos de fondo oscuro, las tarjetas violetas y los 3D.
- **Duración:** 15 a 25 s. Nunca más de 30 s. La duración no explica el rendimiento (correlación −0,04 entre los de hasta 30 s); lo que decide es el segundo 4.
- **Primeros 3 segundos:** se arranca por la consecuencia que duele, en primera persona ("Me acabás de hacer gastar $20 al pedo"). Prohibidos la cuenta "Pensalo: 3, 2, 1", los datos duros de entrada y los conceptos abstractos. En los 5 peores Shorts la gente se fue en el segundo 4 o 5.
- **Estructura:** el conflicto (0–3 s), la cuenta con el número que va subiendo, un giro y, al final, el cierre.
- **Cierre:** una pregunta para etiquetar a alguien ("¿A quién conocés que…?") o una última frase que enganche con la primera para que se vea en bucle. Sin el cartel "Seguí a Moni" (hoy tenemos 0 compartidos en casi todos).
- **Títulos:** en primera persona, con una cifra y una contradicción ("Gasté $20 más para ahorrarme $5 de envío").
- **Calidad (a aplicar en el renderizador):**
  - Zoom suave al que habla, oscureciendo un poco al que escucha.
  - Un primer plano de la cara en el número final.
  - Cambio de expresión justo en la palabra clave.
  - Efectos de sonido: caja registradora al sumar, alerta cuando Moni frena, "desinflado" cuando el enemigo pierde.
  - Primeros 2 s limpios: solo los personajes; el pizarrón baja cuando empieza la cuenta.
  - El número en pantalla tiene que coincidir con la voz (nada de pasar por +$19 antes de +$20).
  - Voces diferenciadas por personaje (tono y velocidad).
- **Horarios (AR):** 13:00, 19:30 y 21:30 (más el Short del largo a las 18:30, siempre DESPUÉS del largo de las 18:00, para poder vincularlo como "Video relacionado"). Fines de semana, el primero a las 14:00. Entre las 02:00 y las 10:00 casi no hay actividad.

## 4. Videos largos
- **4 por semana,** cada uno como versión extendida de un Short que ya funcionó, y de cada largo salen 2–3 Shorts de unos 20 s con el largo como "Video relacionado". El cafecito, el único vinculado así, recibió 40 % de sus vistas desde Shorts; GTA y MrBeast, 0.
- **Formato "Moni investiga":** 8–15 min, sin estirar. Probar alguno de 12–15 min con estructura de lista, que es más fácil de alargar sin relleno.
  - Explicativo con placas, pero cortando la plantilla cada 60–90 s con escenas ilustradas (factura, carrito, ticket).
  - Moni presenta cada cambio de capítulo.
- **Arranque:** la premisa en los primeros 8 s. Nada de datos de contexto antes de responder lo que prometió el gancho (ver lo que marcó Ask Studio en "Cuánto paga YouTube").
- **Locución:** medio segundo de pausa antes de cada dato fuerte y entonación distinta para preguntas y respuestas. Los nombres en inglés se escriben de forma fonética para la voz (Take-Two → "Teik Tu", Avengers → "Avényers").
- **Pantalla final:** 6 s (mínimo de YouTube: 5 s).
- **Títulos:** 2 por video para Probar y comparar.
  - El A plantea el problema ("Envío gratis: cuánto te cuesta de verdad comprar online").
  - El B va en formato lista, con número y beneficio tranquilo ("4 reglas para que el envío gratis no te cueste $360 al año").
  - Nada de títulos de "curso" ("el plan de Moni") ni de copiar frases de otros canales.

### Formato decidido (5/12/2026, con datos)
- **Video largo = explicativo + Moni 2D.** Base de placas con datos (rápida de producir, 4 por semana). Moni (PNG de `explica/poses/`, mismos personajes que los Shorts) presenta cada capítulo y aparece en escenas ilustradas (`tipo="moni"`, con `pose`, `texto`, `sub` y `otro`) cada 60–90 s. Las poses se regeneran con `node explica/mk_poses.js`.
- **El 3D completo queda para piezas especiales:** es demasiado caro para 4 videos por semana y no rindió más (cafecito 3D: 1,1 % de CTR).
- **Datos que respaldan la decisión:**
  - "Cuánto paga YouTube" (explicativo, miniatura ilustrada con montos ocultos): **3,9 % de CTR**, 2:14 de duración promedio (25,7 %), 72 vistas en 2 días, 74 % desde Inicio.
  - GTA 6 (placa oscura con texto): 0,6 % de CTR y 2:46 (34 %).
  - La miniatura ilustrada, que se entiende sola, fue lo que más movió la aguja.

## 5. Miniaturas (largos)
- **Prueba del segundo:** alguien que no conoce el canal ni ve el título tiene que poder decir de qué trata en 1 segundo.
- **Siempre lleva:**
  - El **objeto reconocible** del tema (moto de delivery, carrito, tarjeta, ticket).
  - **Moni con una emoción clara:** la pose 2D de `explica/poses/` o la 3D.
  - **Como mucho 3 palabras.**
  - **Una sola idea:** nada de 6 textos como en MrBeast.
- **Mostrar el problema, no la respuesta:** la cifra final va oculta ("$ ???") o no va.
- **No repetir el título:** el título plantea la pregunta y la miniatura muestra el objeto y la emoción.
- **2 variantes por video para Probar y comparar:**
  - **A, oscura:** fondo azul noche con resplandor.
  - **B, cálida:** fondo claro, luz de tarde, antes/después en la misma imagen (Moni preocupada con el problema → Moni tranquila) y texto blanco y amarillo con borde marrón oscuro.
  - Ganadora a definir con datos; la B se basa en lo que funciona en el canal más grande del rubro.
- **Referencia de CTR:** las placas oscuras con texto dieron 0,42–0,94 %; el cafecito, con Moni 3D, 1,1 %; "Cuánto paga YouTube", ilustrada, 3,9 %.

## 6. Monetización y autenticidad
- **Lo que mira YouTube:** no rechaza un canal por usar IA, sino el contenido "no auténtico" (en serie, repetitivo, sin aporte propio). En la revisión, una persona mira los videos recientes y los más vistos.
- **Para no parecer hecho en serie:**
  - Cada video con su propio ángulo y una investigación con fuentes.
  - Variar las escenas y las estructuras.
  - Responder los comentarios y sumar alguna pieza con aporte personal del dueño del canal.
- **Prohibido:** clonar voces de terceros o imitar marcas y personas reales.

## 7. Comentarios
- Responder todos los comentarios de espectadores en las primeras 24 h.
- Si un comentario dio pie a un video, se responde con el nombre de ese video.

## 8. Lo que aprendimos de otros canales de finanzas (5/12/2026)
Capturas de 7 canales chicos o medianos en español y prueba del autocompletado desde el celular.
- **El que funciona (Finanzas Simplificadas):** un solo personaje ilustrado y siempre igual, escenas cálidas (living, luz de tarde, plantas), listas con número en el título ("12 reglas minimalistas…", "10 hábitos…") y una identidad aspiracional ("minimalista", "japonés", "en silencio", "discretamente ricas"). Duran 15–27 min. Sus éxitos: 386 k, 217 k, 95 k, 84 k y 76 k vistas.
  - **Miniatura:** personaje grande con una emoción, 2 líneas de texto (blanco y amarillo o verde con borde oscuro) y antes/después (caos → orden) en la misma imagen, con fondo claro y cálido.
- **Lo que no funciona:**
  - Humanos realistas hechos con IA (Valito, Fredy, Sin vueltas, USA): casi siempre menos de 100 vistas.
  - Miniaturas oscuras y cargadas, con 6 elementos.
  - Temas genéricos ("cómo hacerte rico").
  - Videos de 2–3 minutos.
- **Noticias con miedo (Finanzas Cerca):** a veces explotan (burbuja de IA, 14 k), pero son irregulares y quedan fuera de nuestro nicho.
- **Autocompletado:**
  - "envío gratis…" sugiere tiendas (Mercado Libre, Shein, Temu, Tienda Nube), no "conviene".
  - "cuánto gasto en delivery" no aparece; lo que se busca es "cuánto se gana como delivery".
  - Nuestros largos se descubren desde Inicio (74 %), no desde el buscador. La prueba B pesa menos: puede reemplazarse por un video atípico de un canal parecido (prueba A).
- **Qué aplicamos:**
  - Títulos de largos en formato lista con número y beneficio tranquilo, dentro de nuestro nicho (por ejemplo, "9 gastos que la gente que siempre tiene plata no hace").
  - Miniaturas con fondo claro y cálido y antes/después.
  - Probar largos de 12–15 min con estructura de lista.
  - Sin copiar personajes, frases ni diseños de otros canales.

## 9. El techo de las 1.000 vistas en los Shorts (diagnóstico del 6/12/2026)
- **Qué pasa:** cada Short recibe una tanda de prueba de unas 1.000 vistas en las primeras 1–2 horas (98,5 % desde el feed) y después la curva queda plana. Studio lo confirma: "similar a lo habitual (entre 870 y 1.100)". YouTube no lo pasa a la siguiente tanda.
- **Por qué no pasa la prueba:**
  - Solo el 47–50 % se queda a mirar; la mitad desliza en el primer segundo.
  - El porcentaje promedio de reproducción es de 42–72 %, cuando lo que se expande suele dar más del 80–100 %, con repeticiones. Es una referencia de creadores, no un dato oficial.
  - 0 comentarios, 0 compartidos y casi 0 suscriptores: no hay señales extra.
  - Las búsquedas que llegan ("videos graciosos", "arcilla fría", "grwm") muestran que YouTube todavía no sabe a quién mostrarlo.
- **Qué falla en la imagen:**
  - El primer fotograma es una escena quieta, con los personajes chicos en el tercio de abajo, colores pálidos y medio cuadro de piso vacío (en el 124, Moni sale con los ojos cerrados por el parpadeo).
  - El número recién aparece a los 2,5 s y en una tarjeta chica. Visto en el feed, parece un dibujito infantil de charla y no dice de qué se trata en medio segundo.
- **Qué falla en el ritmo:** la curva del colchón se mantiene hasta el segundo 4 y cae fuerte entre el 4 y el 10, justo durante la cuenta. Explicar la cuenta aburre.
- **Reglas nuevas para Shorts:**
  1. **Fotograma 0 = gancho visual:** primer plano grande del objeto o de la cara de Moni en shock, con la cifra que duele enorme ("$600 🥤") en el centro, y movimiento desde el primer fotograma (zoom o sacudón). Nunca los ojos cerrados ni una escena quieta.
  2. **Nada de cuadro vacío:** los personajes grandes (que ocupen 60–70 % del alto) y los colores saturados.
  3. **Corte o cambio de cámara cada 1,5–2 s;** nada queda quieto más de 2 s.
  4. **Duración de 12–18 s.** Una cifra, un giro y el final. La cuenta se muestra, no se explica.
  5. **Final en bucle:** la última frase lleva a la primera.
  6. **Pregunta que divide opiniones** en el texto y en el comentario fijado ("¿Pagarías $600 por año por esto? Sí o no"), para generar comentarios.
  7. **Variar el formato:** no todos con la misma escena de dos personajes charlando, para que el feed no los reconozca como "lo mismo de siempre".
- **Objetivo (6/12):** 80 % o más se queda a mirar y 80 % o más de porcentaje promedio de reproducción. La duración de los Shorts no cambia.
- **Aplicado en `video/renderer.html` (v3, desde el 7/12):**
  - **Gancho:** cifra enorme con sacudón desde el fotograma 0, Moni en shock en primer plano y sin parpadeo el primer segundo y medio.
  - **Cámara:** un plano nuevo cada 1,7 s (el que habla, los dos, el que escucha) y un golpe de zoom sobre el que pierde cuando cae la cifra.
  - **Personajes:** más grandes.
  - **Variedad con semilla por Short:**
    - fondo, con 2 nuevos: dormitorio y calle;
    - escena espejada o no;
    - tinte de hora del día;
    - color del panel;
    - Moni a la izquierda o a la derecha;
    - patrón de planos.
- **Para que YouTube sepa que el público es de finanzas:**
  - Una cifra en dólares visible en el fotograma 0.
  - Las palabras "plata / pagué / ahorro" en el título y en la primera frase.
  - #finanzaspersonales #ahorro #plata en la descripción.
  - Una pregunta que divide opiniones como comentario fijado.
  - Cada largo vinculado como "Video relacionado".
  - Playlists por tema.
  - Constancia de nicho: nada de temas fuera de las finanzas.
  - El que responde y comenta es el que le enseña a YouTube quién es tu público.

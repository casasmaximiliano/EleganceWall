# Manual del canal · Moni Finanzas

Reglas congeladas del **7/12/2026 al 3/1/2027**. Durante estas 4 semanas no se cambia el nicho, el formato, el estilo ni los horarios. Lo único que cambia cada día es el tema y la primera frase.
Si algo de otro archivo contradice este manual, manda el manual.

## Qué hacemos

- **Nicho:** finanzas personales del día a día. Precios, trampas de consumo y cuánto cuesta de verdad algo cotidiano.
- **Público:** de 25 a 44 años, mitad hombres y mitad mujeres, Argentina primero y después el resto de Latinoamérica.
- **Idioma:** español rioplatense con voseo. Los montos van en dólares, y cada número se verifica con Python y lleva su fuente.

## Volumen fijo

| Formato | Cantidad | Horarios (Argentina) |
|---|---|---|
| Largo explicativo (Moni 2D, `explica/`) | 4 por semana | lunes, miércoles, viernes y domingo a las 18:00 |
| Shorts sitcom (renderer v3, `video/`) | 4 por día | días con largo: 13:00, 18:30 (apunta al largo), 19:30 y 21:30 |
| | | días sin largo: 13:00, 16:00, 19:30 y 21:30 |
| | | sábado y domingo: el primero va a las 14:00 en vez de las 13:00 |

- Cada largo se sube con 2 miniaturas (A oscura y B cálida con antes y después) y 2 títulos (el B en formato lista), en Probar y comparar.
- El Short de las 18:30 ya **no sale del largo**: los 5 cortes de largos tuvieron entre 37 y 116 vistas. Es un Short normal de un tema ganador, y en "Video relacionado" apunta al largo del día.
- **Nunca se repite un tema ya publicado.** La segunda versión del Short de envío tuvo 116 vistas; la primera, 3.042.
- **Temas que funcionan:** cuánto gana alguien famoso, cuánto cuesta de verdad algo cotidiano, trucos de precios y empresas por dentro. Siempre con un número concreto en el título.
- **Temas que se dejan:** lecciones clásicas de finanzas (interés compuesto, empezar a los 25, pago mínimo, alquilar), que tuvieron entre 11 y 20 % de "se quedaron".
- **Playlists fijas:** Cuánto gana · Precios que te engañan · Lo que cuesta de verdad · Empresas por dentro.
- Títulos y horarios hasta el 3/1: `plan/plan_titulos.md` (se genera con `plan/plan_titulos.py`).
- Formatos retirados: telenovela, simulador, 3D y GTA. Quedan solo para piezas especiales, fuera del calendario.

## El ciclo diario

1. **A la mañana**, el usuario manda la exportación de Studio (Estadísticas → Modo avanzado → Exportar → CSV, últimos 28 días), que trae todos los videos con "Se quedaron para mirar".
2. Claude las carga en `metricas.csv`, una fila por video.
3. Claude responde con un parte de 5 líneas:
   - qué mejoró;
   - qué empeoró;
   - qué tema repetir;
   - qué tema evitar;
   - el estado de la prueba de la semana.
4. Cuando el usuario pide "prepará lo de mañana", Claude:
   - busca información actual sobre cada tema del plan y verifica cada número con Python y su fuente;
   - escribe el guion aplicando lo aprendido en las métricas (primera línea, ritmo, cierre);
   - lo revisa contra la retención: gancho con número en el primer segundo, sin relleno y un cierre que vuelve al inicio;
   - renderiza y entrega en el calendario todo listo para cargar tal cual:
     - video o Short, título (A y B en los largos), miniaturas A y B;
     - descripción, etiquetas, playlist, video relacionado, horario;
     - comentario fijado y configuración (audiencia, categoría, idioma, licencia).
   - Si un dato no se puede verificar, cambia el título o el tema. Nunca se publica una cifra sin fuente.

## Datos a 7 días de los largos

Claude **pide** las estadísticas de cada largo a los 7 días de su publicación: impresiones, CTR, duración media, retención, fuentes de tráfico y el resultado de Probar y comparar.
Así cada largo tiene dos lecturas, a las 24 horas y a los 7 días, y se puede juzgar la miniatura.

| Largo | Publicado | Pedir datos |
|---|---|---|
| e05 Envío gratis | 6/12 | 13/12 |
| Largos siguientes | fecha de publicación | 7 días después |

## Una sola prueba por semana

**Semana del 10 al 13/12: duración.** La mitad de los Shorts dura de 13 a 16 s (C) y la otra mitad de 21 a 24 s (L). En los datos al 7/12, los de 12 a 16 s tuvieron 81 % de promedio de reproducción y los de 21 a 30 s, 64 %. Gana el que tenga más "se quedaron" y vistas; el domingo 13/12 se decide y queda fijo.


- Se cambia **una sola** variable y solo en la mitad de los Shorts. Por ejemplo, el tipo de gancho, el panel del inicio o el final.
- La otra mitad queda igual, como control.
- El domingo se comparan las dos mitades en "se quedaron" y en porcentaje medio visto. Lo que gana queda fijo.

## Decisiones pendientes de datos

- **Arranque del programa nuevo (desde el 7/12):** los 3 primeros Shorts tuvieron 27 a 32 % de "se quedaron", contra 46 % de la semana anterior. Decisión del 8/12: **no se toca** hasta tener más datos. Se juzga el domingo 13/12 con todos los Shorts de la semana, junto con la prueba de duración.

## Metas que medimos

- **Shorts:** más de 50 % "se quedaron para mirar" y más de 70 % de porcentaje medio visto. La meta de largo plazo es 80 % en ambos.
- **Largos:** CTR de 5 % o más y retención media de 35 % o más.
- **Canal:** el Programa de socios de YouTube antes del 31/1/2027.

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
| Shorts sitcom (renderer v3, `video/`) | 4 por día | días con largo: 13:00, 18:30 (el Short del largo), 19:30 y 21:30 |
| | | días sin largo: 13:00, 16:00, 19:30 y 21:30 |
| | | sábado y domingo: el primero va a las 14:00 en vez de las 13:00 |

- Cada largo se sube con 2 miniaturas (A oscura y B cálida con antes y después) y 2 títulos (el B en formato lista), en Probar y comparar.
- El Short del largo se sube **después** del largo, con "Video relacionado" apuntando a ese largo.
- Formatos retirados: telenovela, simulador, 3D y GTA. Quedan solo para piezas especiales, fuera del calendario.

## El ciclo diario

1. **A la mañana**, el usuario manda las estadísticas de Studio del día anterior: cada Short y cada largo publicado.
2. Claude las carga en `metricas.csv`, una fila por video.
3. Claude responde con un parte de 5 líneas:
   - qué mejoró;
   - qué empeoró;
   - qué tema repetir;
   - qué tema evitar;
   - el estado de la prueba de la semana.
4. Claude produce el contenido del día siguiente con esa información y lo sube al calendario.

## Datos a 7 días de los largos

Claude **pide** las estadísticas de cada largo a los 7 días de su publicación: impresiones, CTR, duración media, retención, fuentes de tráfico y el resultado de Probar y comparar.
Así cada largo tiene dos lecturas, a las 24 horas y a los 7 días, y se puede juzgar la miniatura.

| Largo | Publicado | Pedir datos |
|---|---|---|
| e05 Envío gratis | 6/12 | 13/12 |
| Largos siguientes | fecha de publicación | 7 días después |

## Una sola prueba por semana

- Se cambia **una sola** variable y solo en la mitad de los Shorts. Por ejemplo, el tipo de gancho, el panel del inicio o el final.
- La otra mitad queda igual, como control.
- El domingo se comparan las dos mitades en "se quedaron" y en porcentaje medio visto. Lo que gana queda fijo.

## Metas que medimos

- **Shorts:** más de 50 % "se quedaron para mirar" y más de 70 % de porcentaje medio visto. La meta de largo plazo es 80 % en ambos.
- **Largos:** CTR de 5 % o más y retención media de 35 % o más.
- **Canal:** el Programa de socios de YouTube antes del 31/1/2027.

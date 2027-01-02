# Estado del canal (actualizar al cerrar cada fase)

Última actualización: 27/12/2026. Fechas en hora de Argentina.

| Ep. | Título | Estado | Fecha |
|---|---|---|---|
| 01 | POV: You Open an Ice Cream Shop With $60,000 | Publicado | sáb 19/12 |
| 02 | POV: You Open a Food Truck With $75,000 | Publicado (youtube V2S3CapN08o) | mié 23/12 18:00 |
| 03 | POV: You Buy a $440,000 Laundromat. Then the Machines Start Dying | Programado con miniatura C (Metricool 487524590) | objetivo dom 27/12 18:00 |
| 04 | POV: You Open a Gym With $100,000. Pray Nobody Shows Up | Aprobado y programado (Metricool 488162198); Shorts programados del 31/12 al 3/1 | mié 30/12 18:00 |

**Shorts:** 5 del EP01 y 4 del EP02. El primero se publicó el 22/12; los otros 8 están programados hasta el dom 27/12 (detalle en `publicar/shorts/metricool.json`).

## EP03
- Video final, miniaturas A y B y descripción en `publicar/ep03/`. Aprobado en el segundo control (26/12).
- Shorts del EP03: 6 programados del lun 28 13:00 al jue 31 13:00 (Metricool 488208257, 488208308, 488208371, 488208421, 488208488, 488208563; descripciones con el título nuevo del EP03). La cola ya no trae voz de la línea siguiente.
- Shorts ep01_s2 (sáb 26 20:00) y ep02_s2 (dom 27 13:00): reemplazados en Metricool por `_v2` con el final corregido (487303027, 487303556).
- Detalles menores sin tocar: tubos de luz sin techo en la vista general; tabla blanca sobre el pelo de Marcus (8:33).

## Analítica
- Vistas en vivo: `investigacion/scripts/yoab_videos.py` (Metricool va atrasado). Retención: Windsor, conector youtube, cuenta 287118 (You open a business); trae % visto y curva por video (con pocas vistas no hay curva). La cuenta 265919 es Bombolín, no usarla. Clics de miniatura: solo por captura de Studio.

## Pendiente de Maxi
- YouTube Studio: video relacionado de cada Short; en el EP02, miniatura B y título alternativo "Your Life as a Food Truck Owner (Every Real Dollar)" en Probar y comparar; verificar el teléfono.

## Defectos conocidos que quedaron publicados
- EP01: panel del técnico que titila y un poste que tapa un precio. Ya corregidos en el código; el video no se reemplaza.

## EP04
- Video, miniaturas A y B y descripción en `publicar/ep04/`. QA aprobado (27/12). El mp4 se recomprimió (CRF 21) a 367 MB: Metricool no llega a bajar archivos de 528 MB.
- Shorts del EP04: 7 programados del jue 31/12 20:00 al dom 3/1 20:00 (Metricool 488777524, 488777784, 488777890, 488777981, 488778079, 488778147, 488778227). Encuadres corregidos tras el control.
- Antes del 3/1: volver a verificar que siga sin haber regla federal de "click to cancel" (lo afirma ep04_s6).
- Miniaturas, fórmula nueva: TÚ + antagonista + papel + número grande (`escenas/mini_gimnasio.js`).

## EP05 (cafetería, Pittsburgh)
- Largo programado vie 1/1/2027 18:00 ART, Metricool id 494234499 (uuid 8453817377864764597). Miniatura A; B y título 2 en `canal3d/guiones/ep05_meta.md`. QA: aprobado con observaciones menores.
- Hay una copia en borrador (id 494235313, "DUPLICATE - DO NOT PUBLISH") que Maxi puede borrar.
- Falta: Shorts después de publicado; abrir enlaces de fuentes (bloqueados desde el entorno); confirmar plazo "6–8 semanas" de Sanidad.
- Cuota: el 29/12 20:00 un Short falló por "Video Uploads per day" de YouTube vía Metricool; salió el 30/12 08:16.
- Shorts EP05 (7) programados del 4/1 13:00 al 7/1 13:00 (13 y 20 h), ids Metricool 494622304, 494622632, 494622827, 494622995, 494623117, 494623248, 494623392. Falta que Maxi ponga el largo como video relacionado en cada uno.

## EP06 (limpieza, Louisville)
- Largo programado lun 4/1/2027 18:00 ART. Metricool id 495862501, uuid -6443622456936217597. QA: aprobado con observaciones (retoques aplicados después).
- Fuentes sin abrir (salen de extractos del buscador): Maxi debe revisarlas antes del 4/1, sobre todo la regla de los $12,000.
- Pendiente: Shorts (desde el 7/1 20:00, después de los de EP05) y "Probar y comparar" (mini B + título 2).
- EP06 Shorts programados 7/1 20:00 a 11/1 13:00 ART: s1 498582834, s5 498583017, s3 498583129, s2 498583247, s4 498583418, s6 498583573, s8 498583701, s7 498583843. Pendiente: video relacionado en Studio tras el 4/1.

## EP07 (vending, Tulsa)
- Largo programado: mié 6/1/2027 18:00 ART, id 499924877, uuid -5900027599985619199. QA aprobado con observaciones (la caja tapa "CARD" en 4:02).
- Antes de que salga: abrir las fuentes (calcomanía y multa; si Tulsa pide permiso de salud) y escuchar "Card or coins, Brock" (~9:40).
- Pendiente: Shorts (programar después de los del EP06, desde el 12/1), video relacionado y "Probar y comparar" (mini B).

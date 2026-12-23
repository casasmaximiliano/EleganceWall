---
name: yoab-produccion
description: Producir y publicar un episodio o los Shorts de "You Open a Business" repartiendo el trabajo entre los agentes yoab-*. Usar cuando Maxi pida hacer, seguir, renderizar o programar un episodio (EP03, EP04…) o sus Shorts.
---
# Producción de un episodio (para la sesión principal)

Primero cargá `yoab-reglas` y leé `estudio-moni/youopen/ESTADO.md`. **Una sesión nueva por episodio.** Al terminar cada fase actualizá ESTADO.md y hacé commit: así otra sesión puede seguir desde ahí.

Maxi autorizó trabajar con este equipo. Vos coordinás: no leas guiones ni escenas enteras, pasale a cada agente lo que necesita y quedate con su informe.

## Fases
| # | Quién | Pedido | Listo cuando |
|---|---|---|---|
| 1 | `yoab-guionista` | negocio, ciudad, capital y número de episodio | existen `guiones/epNN_{en.md,numeros.py,meta.md}` y el script de números corre sin error |
| 2 | `yoab-montaje` | "voces de epNN" | existe `voz/epNN/lineas.json` sin líneas dudosas |
| 3 | `yoab-escenas` ×3 en paralelo | uno por parte: secciones 0–3 (`_n1`), 4–6 (`_n2`), 7–10 (`_n3`) | sus tomas renderizan en borrador y su plan está escrito |
| 4 | sesión principal | `herramientas/producir.sh epNN plan`, y después sin `plan`, en segundo plano | imprime `LISTO` |
| 5 | `yoab-qa` | "revisá epNN" | APROBADO, o lista de arreglos |
| 6 | `yoab-escenas` o `yoab-montaje` | solo los arreglos de QA; repetir 4 y 5 | APROBADO |
| 7 | `yoab-montaje` | miniaturas A y B y descripción con capítulos reales | están en `youopen/publicar/epNN/` |
| 8 | `yoab-publicador` | "programá epNN" con fecha y hora | devuelve el id de Metricool |
| 9 | `yoab-shorts`, `yoab-qa` y `yoab-publicador` | Shorts del episodio | programados después del largo |

- El guion (fase 1) lo revisás vos antes de seguir: es lo que más pesa en el resultado.
- En las fases 2, 7 y 8, que son mecánicas, pasá en `model` un modelo más liviano. Guion, escenas y QA van con el de la sesión.
- Para corregir, seguí con el mismo agente (`SendMessage`) si acaba de trabajar; si pasó más de una hora, abrí uno nuevo con el pedido puntual.
- No mandes agentes a hacer cosas de un solo comando: hacelas vos.

## Render
- `herramientas/producir.sh epNN` en segundo plano, con límite de 2 h (`timeout` 7200000). Si se corta, el mismo comando sigue donde quedó. Un episodio de 11 min lleva unas 5 h con 4 CPU.
- Rehacer solo algunas tomas: cambiá el código, borrá **solo** el `.ok` de esas tomas, o `TOMAS=3,7 node render_episodio.js epNN media 4 en`.
- Shorts: `node shorts/render.js 4 ids` (pasar solo los que faltan: re-arma los que recibe).
- Contenedor nuevo: `herramientas/preparar.sh` (lo llama solo `producir.sh`).

## Publicar
- Archivos en `youopen/publicar/epNN/`: `epNN_en.mp4`, `epNN_mini_A.png`, `epNN_mini_B.png`, `descripcion.txt`. Commit y push antes de programar.
- URL pública: `https://media.githubusercontent.com/media/casasmaximiliano/EleganceWall/<rama>/estudio-moni/youopen/publicar/…`. Comprobar con `curl -sIL` que `content-length` sea igual al tamaño local.
- Metricool: marca 8922638, zona `America/Argentina/Cordoba`, `createScheduledPost`. Largo: `youtubeData.type` = `video` y la miniatura A en `videoThumbnailUrl`. Short: `type` = `short`, con el `info` que genera `shorts/publicar.py`. Siempre `privacy: public`, `madeForKids: false`, `category: EDUCATION`.
- **Antes de crear, `getScheduledPosts`** de esas fechas para no duplicar; después, otra vez para confirmar.
- Lo que queda para Maxi en YouTube Studio: segunda miniatura y segundo título en "Probar y comparar", y el video relacionado de cada Short.

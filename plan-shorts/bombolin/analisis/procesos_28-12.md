# Procesos y gasto de Claude (28/12/2026)

**Cómo leer las cifras:** «medido» sale de la transcripción o de las notas; «supuesto» es una estimación mía sin probar. Los porcentajes usan los precios de lista de la API como peso (entrada 1, escritura de caché de 1 h 2, lectura de caché 0,05, salida 5). La suscripción no publica cómo cuenta su límite, así que sirven para comparar, no como factura.

## 1. Lo más importante

El gasto no está en escribir guiones ni código. Está en **trabajar siempre en la misma conversación gigante**: cada pedido al modelo vuelve a leer unos 250 000 tokens.

Las 5 acciones que más ahorran (el ahorro es supuesto y **no se suma**, porque se pisan):

| # | Acción | Ahorro supuesto |
|---|---|---|
| 1 | Una sesión por tarea (guion, render, publicación, estadísticas), con las notas de `memoria/` como puente y `/clear` entre tareas. Si hay sesión larga, compactar a los 200 000 en vez de ~370 000 | 30–45 % |
| 2 | No sondear los renders: lanzarlos con `run_in_background` y esperar el aviso | 7–9 % |
| 3 | Sonnet para publicar, estadísticas, textos de redes y revisar hojas (cuesta la mitad que Opus) | 10–20 % |
| 4 | Controles y publicación en un comando (`herramientas/`) y las habilidades de §4 | 5–10 % |
| 5 | Menos imágenes y más chicas: una hoja de 1 200 px con varios cuadros, mirada una sola vez | 4–5 % |

Sobre la 1: el tamaño de compactación es el ajuste `autoCompactWindow` o la variable `CLAUDE_CODE_AUTO_COMPACT_WINDOW` (o `/autocompact 200k`). No lo cambié. Con `/clear` es mejor que con compactar más seguido, porque compactar también cuesta.

## 2. Medición del gasto (medido)

Transcripción del 19/12 al 28/12 (673 MB). El contador de la sesión, que empieza el 20/11, marca ~1 265 USD a precio de lista (no es lo que pagas): 79 % Opus 5.5, 21 % Opus 5.6, casi nada Sonnet y Haiku.

| | Conversación principal | Agentes (7) |
|---|---|---|
| Pedidos al modelo | 2 034 | 108 |
| Entrada nueva | 4 000 tokens | 200 |
| Escritura de caché | 18,2 M (**49 %** del peso) | 2,5 M (65 %) |
| Lectura de caché | 491 M (**33 %**) | 16,7 M (17 %) |
| Salida | 2,5 M (**17 %**) | 0,17 M (18 %) |

Los agentes pesan ~6 % del total. Contexto por pedido en la principal: mediana **253 000**, máximo 374 000. Solo 6 pedidos con menos de 100 000.

- **Herramientas:** Bash 2 007, Read 739 (707 devolvieron imágenes), crear publicación en Metricool 112, ToolSearch 50, Monitor 32, leer publicaciones 31.
- **Resultados más largos:** búsqueda de complementos (43 000 y 28 000 caracteres), lista de publicaciones de Metricool (35 000, 28 000, 28 000), trozos de `episode.py`, `vistas.py`, `rig.py` y de guiones (27 000–29 000). Hay 144 resultados de más de 15 000 caracteres (2,9 M de 8,2 M).
- **Imágenes:** 707 (~2,3 M de tokens), 626 de 1 500 px o más, 171 relecturas del mismo archivo.
- **Fallos:** 117 resultados con error y 42 salidas con error de Python. 42 llamadas a Metricool quedaron con «this call did not run»; 30 lecturas de archivos que no existían (casi siempre por la ruta).
- **Reinicios:** la sesión figura retomada al menos una vez; las notas registran contenedores reiniciados el 20/12 y el 22/12 (se perdieron los renders y hubo que reconstruir).

### Los 10 desperdicios evitables

| # | Desperdicio | Cifra medida | Remedio |
|---|---|---|---|
| 1 | Contexto gigante releído en cada paso | 33 % del peso | Sesiones por tarea |
| 2 | Compactar (50 veces): resumen y reescritura | ~18 % (13 % reescritura + ~5 % resumen, este estimado) | `/clear` con notas |
| 3 | Volver después de más de 1 h: caché vencida | ~11 % (28 pausas) | Al retomar, sesión nueva |
| 4 | Pedidos solo para esperar o mirar el avance | 216 pedidos, **9 %**; 349 comandos con `sleep` | Aviso de fin |
| 5 | Imágenes grandes y repetidas | ~9 % entre escribirlas y releerlas | Hojas de 1 200 px |
| 6 | Leer el motor a trozos con `sed`/`grep` | 420 llamadas, 3,2 M de caracteres; `episode.py` 165 veces, `mundo.py` 73 | `herramientas/mapa.py` |
| 7 | Correr aparte controles que `auditoria.py` ya incluye | 60 + 67 + 46 comandos | `herramientas/revisar.py` |
| 8 | Guiones de un solo uso y ediciones con Python o `sed` | 197 archivos creados; 372 comandos | Comandos fijos (§3); Edit para cambios |
| 9 | Metricool: listas enteras y reintentos | 308 000 caracteres de listas; 42 llamadas sin efecto | Pedir un día; validar antes |
| 10 | Todo con el modelo más caro | 100 % de la principal en Opus | Sonnet o Haiku según la tarea |

En los agentes hay otro: el 30 % de su gasto fue reescribir caché después de esperar entre 5 y 60 minutos (su caché dura 5). **Un agente no debe quedarse esperando un render.**

## 3. Pasos a mano que deberían ser un solo comando

| Comando | Entrada | Salida | Comprueba | Estado |
|---|---|---|---|---|
| `herramientas/revisar.py DIA` | número de día; `--solo-guion` | conteo de avisos y los primeros 25; log completo | acciones, objetos, choques, modelos 3D; no gasta voces | **Nuevo.** Probado solo con `--solo-guion` (había un render en marcha) |
| `herramientas/verificar_video.py VIDEO` | video; `--hoja` | resumen y una hoja con los cuadros marcados | peso, audio, silencios, negro, parpadeos, tirones | **Nuevo.** Probado con un video de prueba de 4 s |
| `herramientas/preparar_publicacion.py FICHA.json` | ficha del video | argumentos de `createScheduledPost` o «NO PROGRAMAR» | título, hora, fecha, capítulos, repetidos, URL | **Nuevo.** Probado, incluidas las dos URL del día 30 |
| `herramientas/mapa.py ARCHIVO [PALABRA]` | archivo Python | funciones con sus líneas | — | **Nuevo.** Probado |
| `render.py DIA` | día, carpeta | video, .srt, capítulos | que no haya otro proceso pesado, disco libre, voces completas; retoma tramos; llama a `revisar.py` antes y `verificar_video.py` después; un solo aviso al final | Diseño |
| `entregar.py VIDEO MINIATURA` | archivos | URL públicas | tamaño (si pasa 440 MB llama a `comprimir.py`), LFS, copia a `videos-bombolin`, commit, push, que la URL responda con el mismo peso | Diseño |
| `recopilacion.py canciones ID…` | lista de canciones | video unido y capítulos para la descripción | selección distinta de las anteriores, reutiliza canciones ya renderizadas, recorta colas mudas, < 450 MB | Diseño. Hoy `armar_canciones.py` y `unir_canciones.py` tienen carpeta y lista fijas |
| `tanda.py FICHA.json` | videos y textos de Reels | argumentos de las 4 redes | `title` de TikTok, Facebook ≤ 400, sin emojis compuestos, horarios, inventario | Diseño |
| `estadisticas.py` | métricas de Metricool | filas nuevas en `estadisticas.md` | fecha y hora, sin duplicar | Diseño |

Aviso encontrado al probar: `revisar.py 31 --solo-guion` da **7 frases del especial de Año Nuevo sin su acción** (escenas 4, 5, 12, 13, 15 y 31). No toqué el guion.

## 4. Habilidades (skills)

**Qué son** ([documentación](https://code.claude.com/docs/en/skills)): una carpeta `.claude/skills/<nombre>/SKILL.md` con un encabezado (`name`, `description`) e instrucciones. En cada conversación solo está la descripción; el texto entra cuando se usa. Puede traer archivos y programas al lado, que se leen o ejecutan solo si hacen falta. Tras compactar se conservan los primeros 5 000 tokens de cada una (25 000 entre todas). Conviene que sean cortas, porque una vez cargadas se releen en cada paso.

Borradores (sin instalar) en `analisis/skills_propuestas/<nombre>/SKILL.md`. El ahorro es supuesto: lo que hoy se lee para recordar cómo se hace, contra 250–500 tokens de la habilidad.

| Habilidad | Para qué | Se activa con | Evita leer (tokens aprox.) |
|---|---|---|---|
| `guion` | reglas de guion y canción | «guion», «capítulo nuevo», letra | REGLAS + catálogo + notas: hasta 20 000 |
| `revision-y-render` | controles, render, video terminado | «revisa», «renderiza», «retoma» | notas del motor: ~11 000 |
| `miniatura-y-titulo` | miniatura y título | «miniatura», «portada», «título» | ~5 000 |
| `publicacion` | programar en Metricool | «sube», «programa» | notas de publicación: ~5 000 y errores |
| `reels` | tandas de Reels y shorts | «reels», «shorts», «clips» | ~8 000 |
| `recopilacion` | miércoles y domingo | «recopilación» | ~5 000 |
| `estadisticas` | guardar y analizar números | cuando llegan números | archivo entero: ~10 000 |

Para instalarlas: copiar cada carpeta a `/home/user/EleganceWall/.claude/skills/` (lo decides tú). No les puse `model:` porque cambiar de modelo a mitad de la conversación obliga a reescribir la caché; para usar Sonnet, mejor una sesión o un agente aparte.

**Disponibles públicamente**

| Cuál | ¿Sirve? | Motivo |
|---|---|---|
| `skill-creator` (ya disponible) | Sí, una vez | probar que las nuestras se activan bien |
| `deep-research` | Poco | investiga bien, pero lanza varios agentes: solo para estudios puntuales |
| `dataviz` | Poco | gráficos de estadísticas, si los quieres |
| Complemento de Python (`pyright`, [mercado oficial](https://code.claude.com/docs/en/costs)) | Probar | salta a la definición sin leer archivos enteros |
| `docx`, `pptx`, `xlsx`, `pdf`, `doc-coauthoring`, `internal-comms` | No | documentos de oficina |
| `canvas-design`, `algorithmic-art`, `brand-guidelines`, `theme-factory`, `slack-gif-creator` | No | las miniaturas salen del motor 3D y la marca ya está |
| `frontend-design`, `web-artifacts-builder`, `webapp-testing`, `mcp-builder`, `claude-api` | No | son para programar aplicaciones |
| `vant-*`, `maxi-casas-shorts` (tu cuenta) | No | son de otros proyectos |

No hay complementos activos en la cuenta. No instalé nada.

## 5. Reutilización

Conteo sobre 20 archivos de guion (días 14–31, cortos y uniones). No incluye los días 1–13, así que «sin uso» significa «sin uso reciente».

- **Objetos:** 269 renderizados; **107 sin uso reciente**, 137 en un solo archivo, solo 2 en cuatro o más (pelota y galleta). Listos para historias nuevas: auto, autobús, casa, cometa, guitarra, micrófono, cohete, delfín, caballito de mar, lupa, reloj de arena, semilla, tijeras, tobogán, podio, medallas y banderas.
- **Invitados:** **39 de 52 sin uso** (guepardo, canguro, gallina, cerdito, elefante, perrito, gato, pato, vaca, rana, mono, león, jirafa, pulpo, ballena, conejo, mariposa, entre otros). Un invitado por capítulo da variedad sin modelar.
- **Escenarios:** se concentran en el cuarto (11 archivos), jardín (7) y nieve (7). Casi sin usar: baño nuevo, playa, valle, bosque, casa de Abu, cocina sin Navidad y escenario con telón.
- **Poses y verbos:** sin uso caparazón y rodar como verbo, y momentos con física; casi sin uso asomarse, sentarse, patear y empujar. En cambio señalar (373) y mirar a cámara (380) se repiten mucho.
- **Canciones:** 34; 10 sin usar en guiones recientes (cepillo, cumple, reno, esperar, pingüino, sueño, correr, guardar, plic, navidad). Sirven para recopilaciones y Reels sin gastar.
- **Temas que salen de lo que ya hay:** día de playa; visita a la granja (gallina, cerdito, vaca, pato); safari (león, jirafa, mono); bajo el mar; casa de Abu en día de lluvia.

**Piezas que faltan y servirían para muchos capítulos** (supuesto): mochila y ropa para vestirse; inodoro/pelela; mesa servida con verduras; autobús o auto en el que los personajes viajen; consultorio; aula o jardín de infantes; poses de comer, lavarse las manos, llorar con consuelo y trepar.

## 6. Rendimiento del render

**Medido**
- Capítulos a 1440p: ~6 cuadros por segundo con 4 procesos; 13 min de video tardan ~2 h 15 min (notas).
- Ahora mismo (cuatro canciones a la vez): los 4 Python usan ~85 % de procesador cada uno y los ffmpeg ~11 %: **los 4 procesadores están llenos**. ~1,3 GB por proceso; 8 GB libres.
- Compresión en dos pasadas de una recopilación 1440p60: 6 h. HEVC CRF rápido: ~1,8 veces la duración, SSIM ~0,987.
- Los capítulos recientes pesan 254–290 MB y entran sin recomprimir.
- Disco: la carpeta temporal ocupa 21 GB; quedan 30 GB.

**Propuestas (ganancia supuesta)**

| Propuesta | Ganancia | Riesgo |
|---|---|---|
| Guardar en `videos-bombolin` cada canción ya renderizada y no rehacerla en las recopilaciones | ~1 h por recopilación de 4 canciones | ocupa espacio en LFS |
| No recomprimir si pesa menos de 440 MB (`--max-mb 440`) | 1–2 h cuando se hacía | subida más pesada |
| En recopilaciones, unir sin recodificar (`unir_entrelazada.py` ya lo hace) | hasta horas | parámetros iguales en todos los tramos |
| Nada más en paralelo durante el render | evita rehacer tramos | ninguno |
| 8 tramos con 4 procesos | menos pérdida ante un reinicio | ninguno medido |
| Medir con un perfil de 300 cuadros qué capa tarda más, antes de tocar el motor | desconocida | ninguno |
| Cachear capas que no cambian dentro de un plano | 10–25 % | cambia el motor; probar aparte |
| Renderizar a 30 cuadros por segundo | ~50 % | baja la fluidez: decisión tuya, no la recomiendo sin probar |
| Borrar de la carpeta temporal los tramos de capítulos ya publicados | espacio | pedir permiso antes; no borré nada |

# Canal y decisiones

> Nombre, personajes, nombres descartados, presupuesto y la historia de decisiones del usuario, en orden de la memoria original.
> Si algo choca con `plan-shorts/bombolin/REGLAS.md`, manda REGLAS.md (lo viejo lleva la marca «Superado»).

## Notas originales (copiadas tal cual de la memoria del 25/12)

### Notas del proyecto (memoria para Claude)

Este repositorio tiene una app React (wallpapers) y, en `plan-shorts/`, el proyecto de un **canal infantil de shorts animados**. Conversar con el usuario en **español** (tuteo con «tú»).

> **IMPORTANTE: el usuario solo entiende español.** Todo lo que vea tiene que estar en español (también lo que Claude piensa o razona antes de responder, porque el usuario lo ve): los mensajes, los resúmenes, las descripciones cortas de cada comando o paso, los títulos de las tareas y los textos de los archivos que se le mandan. Nunca escribirle en inglés.

> ⚠ Manda REGLAS.md, actualizado el 23/12 (no el 22/12).

> **REGLAS VIGENTES: `plan-shorts/bombolin/REGLAS.md`** (22/12/2026, en PDF para el usuario con `herramientas/reglas_pdf.py`). Si una nota vieja de este archivo la contradice, vale REGLAS.md. Dudas A–E respondidas el 23/12.

> ⚠ Encabezado de la memoria vieja.

### Canal infantil: decisiones tomadas

- **Nombre del canal:** **«Bombolín y sus amigos»** (español) y **«Bombolín & Friends»** (inglés). Son dos canales separados, uno por idioma, en YouTube, Instagram y TikTok.

> ⚠ Ojo: el canal en inglés quedó en pausa.
- **Usuarios sugeridos:** @BombolinYSusAmigos y @BombolinAndFriends (sin tilde en el usuario; con tilde en el nombre visible).
- **Protagonista:** **Bombolín**, un dinosaurio bebé verde menta que usa medio cascarón con lunares azules como gorrito. Es curioso, risueño y valiente.
- **Amigos:** Toto (monstruito naranja del desorden, «¡Uy, uy, uy!»), Lula (nubecita que cambia de color con las emociones), Zumbi (abejita apurada, «¡Zzzí!») y Abu Tortu (abuela tortuga, narradora; en inglés, «Grandma Tortu»).
- **Rima del canal:** «¡Un, dos, tres, a descubrir otra vez!» / «One, two, three, come discover with me!».
- **Público:** niños de 3 a 8 años. En YouTube se marca como «contenido creado para niños». En Instagram y TikTok los textos se dirigen a las familias (son redes para mayores de 13).
- **Nombres descartados** porque ya están usados: El mundo de Pipo, Pipo's World y todo lo que contenga «Pipo» (existe el Capitán Pipo de El Reino Infantil), Cascarín/Cascarón y sus amigos, Dino Mimo/DinoMimi, todo lo que empiece con «Dino», Pompón, Tuti (TuTiTu), Dudú (Dudu Dada), Chimpún, Bumbú, Pumpi y todo lo que empiece con «Huevo» (Huevocartoon).

> ⚠ SUPERADO el ritmo (10–12 min, 3 shorts, horarios 12:30/15:30/20:00): vale REGLAS.md §2, §3 y §10.
- **Ritmo (desde el 24/11/2026, decisión final):** **solo en español**, **un programa por día de 10 a 12 minutos**, 1920x1080 a **60 fps**, más **3 shorts por programa** (1080x1920, 60 fps; desde el 26/11: 2 de la historia y 1 canción, juego o dato de la biblioteca, elegido con `lib_short(n)` en `programa.py` para no repetir). Los programas salen de lunes a viernes a las 17:00 y sábados y domingos a las 09:00; los shorts, a las 12:30, 15:30 y 20:00 (hora argentina). El calendario arranca el **jueves 26/11/2026** con el día 1 (se corrió 2 días porque no se había publicado nada); día n = 26/11 + (n−1). El día 1 sale a las 18:00. El canal en inglés quedó en pausa. Plan completo y calendario de historias: `plan-shorts/bombolin/plan-videos-largos.md`.

> ⚠ Superado en la duración (ahora 12 a 20 min).
- **Decisiones del 4/12 (usuario):** se aprueba el subnicho «emociones y rutinas de los chiquitos». Se mantienen **7 videos por semana** hasta monetizar, de **10 a 13 min**. El usuario probablemente pague Metricool (no preocuparse por el límite). Va a mandar más imágenes de referencia.
- **6/12 — decisiones del usuario sobre el análisis:** el ícono (!) era solo «funciones limitadas» por ser contenido para niños (sin comentarios ni notificaciones), no una penalización. **Pantallas finales y tarjetas NO se pueden en videos «para niños»**; las listas de reproducción sí (propuestas: rutinas, miedos y emociones, canciones, nieve y Navidad, todos los episodios; el usuario las crea en YouTube Studio). **Recopilación semanal:** solo la historia nueva de cada programa de la semana (se corta cada video en el primer capítulo repetido de su .json: «¿Sabías qué?», juegos, cuentos, «¡Otra aventura!», «¡Hora de cantar!» o «Libro de Descubrimientos»). Script `scratchpad/recop/armar.py`; miniatura `episodios/mini_recop.py SALIDA FONDO MINUTOS` (varios personajes en la nieve y sello «N MIN»). La primera (días 5 a 11, 32 min, empieza con Ramito y termina con «no tiene sueño») quedó programada en Metricool (id 457529372, ya no borrador; la programé yo el 7/12 a pedido del usuario porque a él no lo dejaba) para el lunes 7/12 11:00. Para videos largos, el HEVC a 2 pasadas de `comprimir.py` tarda más de 2 h: usar H.264 veryfast CRF 21 (438 MB, SSIM 0,983) y Git LFS en la rama de videos; la URL es `https://media.githubusercontent.com/media/casasmaximiliano/EleganceWall/videos-bombolin/ARCHIVO` (Metricool la aceptó).

> ⚠ Superado: ahora de 12 a 20 min.
- **Decisiones del 9/12 (usuario):** el viernes 11/12 (día 16) se cierra el primer álbum con festejo y el sábado 12/12 (día 17) arranca el segundo. **Duración nueva: de 10 a 20 min** (la mayoría de 10–15 y 1 o 2 por semana de 16–20) para variar, sin estirar historias ni hacerlas más lentas: los largos van en dos actos (dos problemas encadenados, una canción por acto, giro en la mitad). El usuario da más tiempo para hacer los largos (empezarlos un día antes).

> ⚠ Superado en parte: publicación diaria a las 17:00 (la regla de 24 h no mueve el horario).
- **Decisiones del 13/12 (usuario):**
  - **Nuestro público es de TV:** no se cambia nada pensando en el celular (no se acortan los comienzos ni se adapta el formato para el público frío del celular).
  - **Una publicación cada 24 h como mínimo.**
  - **Diciembre:** mucho contenido de Navidad y nieve; la última semana del año, Año Nuevo (fuegos artificiales, Año Nuevo chino, festejos y cosas así).
  - **Miniaturas:** un personaje con la boca muy abierta, un objeto grande y simple y un fondo que contraste (sin personajes del mismo color que el fondo, sin cargarlas).
  - **Canciones:** menos canciones sueltas. Un día por semana se dedica a las canciones con una recopilación de las mejores y más pegadizas (no cualquier canción). No sale la canción suelta «¡Bola, bola, bolita!» el martes 15/12: va a ese día.
  - **Listas de reproducción:** cada video que se manda a Metricool va con su lista. Metricool no tiene un campo para listas de YouTube (`youtubeData` solo tiene título, tipo, privacidad, etiquetas, categoría y para niños), así que en cada borrador se le dice al usuario a qué lista va y la agrega él en YouTube Studio. Listas: «Todos los episodios», «Rutinas», «Emociones y miedos», «Compartir y amigos», «Nieve y Navidad», «Canciones de Bombolín» y «Recopilaciones largas» (un video puede estar en varias).
  - El día 19 ya estaba programado (id 466109016, lunes 14/12 17:00, `draft: false`), y la recopilación de 1 hora ya se publicó (YouTube 8F_4sc32ox4).
- **Idioma:** el usuario solo entiende español. TODO lo que ve debe estar en español, incluidas las descripciones cortas de cada comando o paso.

> ⚠ SUPERADO: plan de Metricool pago, sin ese límite.
- **Límite de Metricool gratis:** 20 publicaciones por mes (cuentan las publicadas, no las programadas). No se paga ninguna suscripción en noviembre 2026.
- **Zona horaria del usuario:** GMT-3 (Argentina). Los horarios de publicación son en hora argentina. El canal es 100 % nuevo: al 26/11/2026 no se publicó nada.

> ⚠ SUPERADO: hoy se gasta ElevenLabs (voces y una generación por canción) y el mundo es 3D.
- **Presupuesto:** por ahora cero. Se sigue con este 3D (2.5D) y se mejora video tras video. Voces mejores, canciones cantadas o GPU recién cuando el canal empiece a pagar. Preguntarle de nuevo por el presupuesto los primeros días de diciembre.

> ⚠ Vigente: se publica solo por Metricool.
- **Subidas:** el usuario quiere que Claude suba los videos de forma segura y él solo apriete «Publicar». Metricool ya está conectado en su cuenta de claude.ai (falta activarlo en el chat); alternativa: YouTube Data API con OAuth.
- **Episodios autoconclusivos con un hilo suave:** el Libro de Descubrimientos (una figurita por episodio) y el anticipo del próximo. Bloques fijos en cada episodio: «¿Sabías qué?» o un cuento, «¡Hora de cantar!» y «¡Hora de jugar!».

> ⚠ El plan de 90 shorts quedó archivado; nada repetido en los capítulos.
- El plan anterior de 90 shorts (3 por día) quedó como biblioteca: sus canciones, juegos y explicaciones se reutilizan dentro de los episodios.

> ⚠ Semana tipo: REGLAS.md la fija desde el 28/12.
- **Decisiones del 22/12 (usuario, tarde):**
  - Sigue **una publicación por día, siempre a las 17:00**; el horario no se toca más. Sin prueba de 2 semanas: es una mejora permanente.
  - Semana tipo (desde el sábado 26/12): 4 capítulos (lun, mar, jue, vie), miércoles recopilación de canciones, sábado canción nueva en 3D, domingo recopilación **entrelazada**. Un capítulo menos para ganar calidad.
  - **Recopilación entrelazada:** tiene que sentirse como un solo capítulo largo, con una historia que une y escenas nuevas de unión. Idea para el 27/12 (días 24, 25, 26 y 27): el farol más grande de la plaza no prende; cada aventura termina con una lucecita y con las cuatro se enciende al final.
  - **Miniaturas en 3D de verdad y distintas entre sí:** `3d/mini3d.py SALIDA.png ESCENA [--prueba]` (una función por miniatura, con su cámara y sus poses) y después `episodios/mini3d_post.py ENTRADA SALIDA.jpg MIN --logo izq`. La primera carga de un escenario tarda ~2,5 min y queda en `_sets/*.blend`; después, una prueba tarda menos de 1 min. Una boca abierta redonda parece susto: usar `sonrisa()` para la alegría (`toto_feliz`, `pipo_feliz`). Nada cruza la cara (los palillos del tambor arruinaban a Toto). Toto puede aparecer, pero no en todas.
  - Canciones del 24/12 17:00: miniatura 3D nueva (la banda en la nieve), id de Metricool ahora 480768263.
- **23/12 — decisiones del usuario (valen sobre todo lo anterior; detalle en REGLAS.md):**
  - Cada capítulo diario es **individual**; solo la recopilación del domingo se entrelaza (lo que une se crea para la recopilación).
  - Capítulos de **12 a 20 min** (ya no de 10): medir con `taller.py tiempos` antes de renderizar y sumar escenas si no llega. Álbum final de ~15 s.
  - **Especial de Año Nuevo de 20 a 30 min** (31/12) con fuegos artificiales muy bien modelados y renderizados.
  - Se mantiene el tema emociones y rutinas. Alternar comienzo con canción / con acción.
  - **Miniaturas: las bocas de los capítulos** (`M.bombolin(True, False)`, `M.toto(False, False)`…; la sonrisa grande inventada se borró). «3D» = el mundo actual mejorado, no otro estilo. Nadie tapa a nadie. Mostrar una SITUACIÓN entre dos personajes en un lugar.
  - Descripción real del canal en `canal.md`.
- **24/12 — tareas programadas a pedido del usuario (en esta misma conversación):** jueves 24/12 15:00 búsqueda de temas virales en YouTube (resultado en `plan-shorts/bombolin/analisis/temas_25-12.md`: tema, 3 títulos, miniatura y esquema del guion; sin renderizar ni gastar ElevenLabs), id trig_014AmMVVC4YTRej5KCnWiNKQ; viernes 25/12 12:00 armar con el equipo de agentes el capítulo 27 (12 a 20 min) y programarlo en Metricool para las 17:00, id trig_01L7wNkMKQwYSkVp56fLCrAS. Si a las 15:30 no llega, avisar al usuario; no subir un video con errores ni otro en su lugar sin preguntarle.
- **REGLA (25/12, usuario): cada vez que mande estadísticas, guardarlas solas en este archivo, sin que lo pida,** y actualizar los números de los videos viejos que aparezcan (sirven para ver cómo crecen).

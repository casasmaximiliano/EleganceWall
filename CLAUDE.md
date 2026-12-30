# Notas del proyecto (memoria corta)

> **El usuario solo entiende español.** Todo lo que vea va en español (también lo que piensas, las descripciones de comandos, los títulos de tareas y los archivos). Háblale de «tú».

Este repositorio tiene una app React (wallpapers) y, en `plan-shorts/bombolin/`, el canal infantil de YouTube **«Bombolín y sus amigos»** (solo en español; niños de 2 a 6 años; se mira sobre todo en la TV).

**Norma: `plan-shorts/bombolin/REGLAS.md`** (actualizado el 23/12). Si algo viejo la contradice, vale REGLAS.md.

**Memoria detallada:** `plan-shorts/bombolin/memoria/INDICE.md`. **Lee solo la parte que necesites** (antes de crear algo, mira `reutilizable.md`). Lo nuevo se anota allí, no aquí.

## Ritmo vigente
- **Una publicación larga por día en YouTube, a las 17:00** (Argentina, GMT-3). El horario no se toca.
- Semana tipo (decidida el 22/12; REGLAS.md: desde el 28/12): lunes, martes, jueves y viernes capítulo; miércoles recopilación de canciones; sábado canción nueva en 3D; domingo recopilación **entrelazada** (como un solo capítulo, con escenas de unión).
- **Capítulos individuales de 12 a 20 min**, historia y canción nuevas, nada repetido. Medir con `taller.py tiempos` antes de renderizar.
- **Especial de Año Nuevo, 31/12,** de 20 a 30 min con fuegos artificiales. Del 2 al 5/1, Reyes.
- **Un short 3D por semana** con una canción. **Reels: 2 por día, planificados desde cero** (no recortes; 12:30 y 18:00 lun–vie; 10:00 y 18:00 fin de semana; desde el 28/12 sin el de baile de las 20:30) en TikTok, Instagram, Facebook y YouTube Shorts.

## Guion (resumen)
Problema claro en 30 s y **resuelto recién al final**; algo nuevo cada 60–90 s; nunca más de 40 s solo de diálogo; frases de ≤10 palabras; nunca silencios esperando al niño; vocabulario latinoamericano neutro. Alternar comienzo con canción y con acción. Sin cartel ni «¡Hola!». **Todo lo que se dice se ve.**

## Títulos y miniaturas
- Título de **100 caracteres como máximo** (contar con `len()`), sin repetir otro del canal. Forma: «Tema que cualquiera conoce + problema en 3–6 palabras + emoji | **Dibujos animados para niños** (o «Canciones infantiles», «Dinosaurios para niños») | Bombolín y sus amigos» (29/12; ya no «Capítulo completo»). Siempre con 10 a 13 etiquetas. **Nunca «¡!» junto con «¿?».** Shorts: palabras que la gente busca.
- Miniatura: **3D, sin texto** (logo chico y sello de minutos), **situación entre dos personajes** en su lugar, **bocas de los capítulos** (no inventar sonrisas), **nadie tapa a nadie**, nada cruza la cara, distinta de las últimas 5, esquina inferior derecha libre.

## Personajes
Bombolín (dino bebé verde menta, gorrito de cascarón con lunares azules), Toto (monstruito naranja desordenado, «¡Uy, uy, uy!»), Lula (nube que cambia de color), Zumbi (abejita apurada), Abu Tortu (abuela tortuga, bastón entre las patas). Sin cejas. Toto, Lula y Zumbi no tienen brazos. Rima: «¡Un, dos, tres, a descubrir otra vez!».

## Nunca
- `git checkout` (ni nada que descarte) en un archivo con cambios sin guardar.
- Música o grabaciones con derechos; copiar personajes, canciones o voces.
- Más de **una generación de música por canción** (lo mal cantado se corta).
- Subir con la API propia de YouTube (quedan bloqueados): solo Metricool.
- Más de 3 Blender a la vez; Blender u otro proceso pesado junto al render de 4 procesos (sin memoria).
- Tareas en segundo plano de más de 2 h (se cortan): render por tramos.
- Pedir secretos o claves en el chat; mandar datos personales a servicios externos.
- Publicar un video con errores, o poner otro en su lugar sin preguntar. Dos títulos parecidos el mismo día.

## Controles obligatorios
- **Antes de renderizar:** `. plan-shorts/bombolin/env_motor.sh`; voces generadas con `taller.py tiempos`; `revisar_acciones.py`, `revisar_objetos.py`, `revisar_choques.py` y `auditoria.py` en **0**; hoja de control (una imagen por frase) revisada; cada modelo 3D nuevo, revisado.
- **Después:** `detectar_saltos.py` y `tirones.py` (mirar los cuadros marcados), `comprimir.py` con **SSIM ≥ 0,96** (ningún segundo < 0,90).
- **Al programar:** comprobar título, miniatura, fecha y hora en Metricool, y decirle al usuario a qué lista va.

## Autonomía (pedido del usuario, 28/12)
- Guion, miniatura, retención, calidad y ahorro: **mejorar sin esperar su aprobación**; su opinión es la decisión final. Sí se pregunta por gastos nuevos, calendario, borrar o reemplazar lo publicado y conectar cuentas.
- Antes de armar un capítulo, leer y aplicar `analisis/diario/por_aplicar.md` (lo llena la revisión diaria de las 5:13).

## Equipo de agentes (pedido del usuario, 25/12)
- El que coordina reparte; cada agente recibe UNA tarea detallada, sus archivos propios (nadie toca los de otro) y entrega un informe corto en español.
- Modelo según la tarea: **Haiku** para listar y contar; **Sonnet** para buscar datos, ordenar textos, redes, revisar hojas y modelar objetos simples; **Opus** para guion, motor y decisiones de calidad.
- Agentes fijos en `.claude/agents/` (29/12): `Explore` (Haiku, lee y busca), `programador` (Sonnet), `revisor-visual` (Sonnet: primera mirada de las hojas; lo marcado y la aprobación final los mira el que coordina).
- **Una conversación por trabajo:** lo que más gasta es releer una conversación larga. Al terminar un capítulo, dejar todo guardado en el repositorio y proponer una nueva.
- Otro agente verifica lo que hizo el primero. No usar agentes para lo que se hace en uno o dos pasos (arrancan de cero y gastan).

## Datos fijos
- **Metricool** (plan pago): `blogId` 8387546, zona America/Argentina/Cordoba, `madeForKids` true, categoría FILM_ANIMATION. Los posts quedan programados (`draft: false`). Máximo ~450 MB por archivo.
- **Videos:** rama huérfana `videos-bombolin` (autorizada). URL normal: `https://raw.githubusercontent.com/casasmaximiliano/EleganceWall/videos-bombolin/ARCHIVO`; con Git LFS (> 100 MB): `https://media.githubusercontent.com/media/casasmaximiliano/EleganceWall/videos-bombolin/ARCHIVO`.
- **Listas** (las agrega el usuario en YouTube Studio; nombres reales, 30/12): Capítulos completos, Recopilaciones largas, Emociones: miedo, enojo y paciencia, Aventuras en la nieve y Navidad, Canciones infantiles, Rutinas: baño, dientes, dormir y ordenar.
- **ElevenLabs:** la clave es un secreto del entorno que inyecta el proxy (api.elevenlabs.io, `xi-api-key`). Voces generadas una sola vez y guardadas. YouTube Data API (solo lectura): igual, secreto del proxy.
- El scratchpad se pierde al reiniciar el contenedor: `plan-shorts/bombolin/reconstruir.sh`.

## Estadísticas
**Cada vez que el usuario mande estadísticas, guárdalas solas, sin que lo pida**, en `plan-shorts/bombolin/memoria/estadisticas.md`, y actualiza los números de los videos viejos.

## Audiencia: lo aprendido
- La mayoría se va en los primeros 30 s: empezar con acción o estribillo, sin presentación ni instrucciones.
- La miniatura y el título deciden los clics; cara clara y objeto gigante que cuente el problema.
- Más aventura y menos consejos retiene más; lo nuevo y de calidad retiene más que lo repetido.
- Recopilaciones largas (sobre todo de canciones) suman horas en TV; canciones sueltas retienen ~0:20.
- Muchos estrenos no reciben prueba de impresiones (común en canales chicos).
- Emociones y rutinas es el tema elegido y sí funciona; dinosaurios y Navidad tienen mucha demanda.
- Meta: monetizar. **Desde el 1/2/2027 pide 1 000 suscriptores y 8 000 h en 12 meses** (antes 4 000 h). El freno son los suscriptores.

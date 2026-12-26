# Miniaturas y títulos

> Historia de las fórmulas de miniatura, estudio de canales grandes y regla de los 100 caracteres.
> Lo vigente está en REGLAS.md §7 y §8; aquí están el porqué y los scripts.

## Notas originales (copiadas tal cual de la memoria del 25/12)

> ⚠ SUPERADO: miniaturas 3D sin texto (REGLAS.md §7).
- **Miniaturas v4 (desde el 27/11):** una cara enorme con emoción, objeto 3D, 2-3 palabras gigantes y fondo complementario (tabla `T4` en `thumbs.py`). El CTR del día 1 fue 2 %.
- **Estudio de miniaturas de canales grandes (4/12, 65 capturas: El Reino Infantil/Granja de Zenón, Sheriff Labrador, Peppa Pig, Bebés Llorones, ¿Dónde está Chicky?, Plim Plim, Bebefinn, LiaChaCha, Masha, CoComelon, BabyBus, Dino Ranch, WB Kids):**
  1. **Plantilla fija de canal** (se reconoce el canal antes de leer): Sheriff Labrador siempre los dos perros policías con caras exageradas + problema en el centro + sello redondo «30/40/60 MIN»; Bebés Llorones siempre logo arriba a la izquierda + corazón con minutos + 1–2 bebés en primer plano + fondo rosa-violeta saturado; Peppa siempre sello «NUEVOS» o «1 hora/40 mins» + Peppa con boca muy abierta; Chicky sin texto, solo el personaje enorme con ojos gigantes en un fondo de un color.
  2. **Ninguna usa frases largas sobre la imagen**; casi ninguna tiene texto (Masha «¿ES MÍO O TUYO?» es la excepción). El texto va en el TÍTULO.
  3. **Caras de reacción extrema**: boca muy abierta, ojos enormes, lágrimas, sorpresa, miedo; siempre 1–3 personajes en primer plano mirando al problema u objeto.
  4. **El problema/objeto se ve en el centro y se entiende sin leer** (árbol enfermo con suero, palomitas que tapan el auto, bebé con el pañal sucio, globo gigante, OVNI).
  5. **Títulos**: «Problema o situación + emoji | Nombre de la serie | Dibujos Animados» (Sheriff: «El Árbol Está Enfermo 🌳 La Patrulla de Seguridad | Dibujos Animados»; Peppa: «Los Cuentos de Peppa la Cerdita 🍎 El almuerzo perfecto»). Mayúsculas en 1–3 palabras clave (Peppa, Bebés Llorones).
  6. **Duración**: casi todo lo que crece son compilaciones de 20 min a 2 h; los episodios nuevos se suben ya dentro de recopilaciones (Peppa «NUEVOS», Chicky 30:40 y 1:00:30). Las canciones son de 2–3 min (Zenón, Plim Plim, Bichikids) y tienen millones porque los niños las repiten.
  7. **Sellos de duración** («30 MIN», «1 hora», «2HR») son parte de la plantilla: le dicen a la mamá «esto lo entretiene un rato».
  8. Personaje recurrente de serie (Chicky, Peppa, Sheriff) = suscriptores: el niño pide «el de Chicky».
- **REGLA DE TÍTULOS (4/12, por el error del 3/12):** YouTube permite **como máximo 100 caracteres** en el título; si se pasa, Metricool no sube el video (eso pasó con el día 8: «¿Quién habla en la cueva? 🦇 El eco y Chispi la murciélaga | Bombolín y sus amigos | Dibujos animados para niños» tenía más de 100). Antes de crear cada borrador: contar los caracteres con `len()` (los emojis cuentan) y comprobar que el título no repita el de otro video del canal. Para el día 9 el usuario pidió dos miniaturas: una con 1–2 palabras y otra sin texto (estilo Chicky), para comparar.

> ⚠ SUPERADO desde el 22/12: miniaturas 3D de escena propia y todas distintas (REGLAS.md §7).
- **Plantilla de miniatura elegida por el usuario (4/12):** **sin texto** (prefirió la de Chicky a la de «¡NO LLEGO!») y **con el escenario 3D de la historia de fondo** (vista del mundo 3D con cielo en degradé y un poco de desenfoque), el personaje enorme con emoción, el objeto del problema grande y en escala que cuente la historia (el árbol más alto que Toto), sin borde blanco grueso, logo chiquito abajo a la derecha y sello rojo «N MIN» arriba a la derecha. Script: `episodios/mini_plantilla.py SALIDA PERSONAJE OBJETO VISTA.png MINUTOS` (`MINI_OBJ_ALTO=px` para objetos altos).
- **YouTube «para niños» no permite la prueba A/B de miniaturas:** se hacen 3 miniaturas por video y se rotan a mano cada 3 días según el porcentaje de clics (CTR).
- **Desde el 27/12:** la miniatura se arma con el escenario, la luz y los personajes del propio capítulo (`mini_escena.py`), sin borde blanco de figurita.

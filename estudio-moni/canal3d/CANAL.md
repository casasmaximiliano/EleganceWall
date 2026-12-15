# You Open a Business: ficha del canal (desde el 15/12)

Reemplaza a `canal2/CANAL.md` ("Hoy Abres", ya no vale). La investigación está en `../investigacion/canal_nuevo.md` y `../investigacion/competencia_you_open.md`.

## Identidad
- **Nombre:** You Open a Business. **Handle:** @youopenabusiness, libre el 15/12/2026 según la API de YouTube. Alternativas libres: @youopenabusinesspov y @youopenbusiness.
- **Idioma principal:** inglés, con la voz Charon de Gemini TTS. **Segunda pista:** español con Puck. Hasta que YouTube habilite el audio multilingüe se usa su doblaje automático.
- **Lema:** "You open it. We show you every dollar."
- **Descripción del canal:**
  > Every episode, YOU open a business: an ice cream shop, a laundromat, a car wash, a franchise. We show you what it really costs to open, what each sale leaves you, the hidden costs nobody mentions, and whether the math works after year one. Animated stories, real sourced numbers, all in US dollars.
  > Stories are illustrative. Not financial or investment advice.
- **Palabras clave:** POV, open a business, small business, how much does a business make, business owner, startup costs, franchise, laundromat, ice cream shop, entrepreneurship, animation.

## Formato (lo que gana en el nicho, con datos)
- POV en segunda persona ("You…"). Entre 15 y 18 minutos, con un cold open y 7 niveles. Cada 3 a 4 minutos aparece un costo oculto numerado (#1, #2, #3).
- Todos los números son reales y llevan fuente en la descripción. Final honesto: año 1 en positivo o en negativo, con el pago por hora del dueño comparado con el de un empleado.
- **Títulos:** las fórmulas que rinden más que la mediana del canal son "With One X" (3,96×), "Your Life as a X Owner" (2,0×), "With $X" (1,97×) y "dying/failing" (1,72×). La fórmula "— Then…" es la peor (1,06×). Los 10 primeros están en `competencia_you_open.md` (h).
- **Miniatura:** el diorama del local, la protagonista (TÚ) con una expresión clara, un número grande en oro (el monto del título) y como mucho 3 palabras. Van 2 versiones en Probar y comparar.

## Estilo visual
- Diorama 3D lowpoly con modelos CC0 (Kenney y Quaternius) y sets modelados en código (`lib/sets_*.js`). Luz suave con oclusión ambiental, profundidad de campo tipo tilt-shift y tono fílmico.
- **Gráficos (`lib/hud.js`, ver `HUD.md`):** la caja siempre visible, el recibo que se imprime, las tarjetas de nivel, los callouts sobre objetos 3D, los gráficos y subtítulos cortos con los montos en oro.
- **Ritmo:** un cambio visual cada 3 a 4 segundos y ningún plano quieto más de 2. Cada monto que dice la voz aparece en pantalla.
- **Protagonista TÚ:** mini_female_b con remera amarilla y pañuelo turquesa (`lib/tu.js`). El elenco fijo también está en `lib/tu.js`.
- **Música y SFX:** compuestos en código con FluidSynth y FluidR3 GM (licencia MIT), en `musica/` y `sfx/`.

## Pipeline (piloto: `render_piloto.js` + `mezcla_piloto.py`)
1. Guion con los números verificados en Python (`guiones/epNN_numeros.py` → `guiones/epNN_en.md`).
2. Voz: `python3 voz/tts.py frases.json out.wav Charon`, solo texto plano porque el TTS lee en voz alta las instrucciones de estilo. Después se alinea.
3. Tomas: `escenas/epNN.js?toma=X`. EDL y HUD: `escenas/epNN_hud.js`. El HUD se renderiza aparte con fondo transparente (`hud.html`) y se superpone.
4. Mezcla a −14 LUFS, con la música bajada mientras habla la voz.

## Reglas fijas
- Montos siempre en USD.
- Cada número se verifica con Python y lleva fuente.
- Nada de consejos de inversión.
- Contenido original: guion propio, investigación propia y sets propios.

## Configuración (la hace el usuario)
1. Crear el canal como cuenta de marca, separada de la cuenta de Bombolín.
2. Verificar el teléfono para habilitar videos largos y miniaturas propias. Pedir las Funciones avanzadas.
3. País: Estados Unidos. Idioma del video: inglés. Categoría: Educación o Entretenimiento. "Hecho para niños": no.
4. Cargar avatar, banner, descripción y palabras clave.
5. En Metricool, crear la marca "You Open a Business", conectar YouTube y darme acceso. Conectar también Moni.
6. No publicar nada hasta tener listos los primeros 10 videos.

---
name: moni-videos-largos
description: Producir videos largos (8-15 min, 16:9) y Shorts del canal Moni Finanzas: estrategia, guiones, voz, render, miniaturas y entrega al calendario. Usar cuando haya que planificar, escribir guiones, generar voz, renderizar, hacer miniaturas o preparar la subida de videos de Moni Finanzas (@moni.finanzas).
---

# Videos de Moni Finanzas

Canal animado de finanzas personales cotidianas para Latinoamérica, en español rioplatense con voseo y montos en dólares.
Protagonista: **Moni**, una moneda dorada con un brote verde. El código está en `estudio-moni/`.

**Primero leé `references/estrategia.md`.** Ahí está todo lo que decidimos con datos: nicho, promesa, prueba de demanda, formato de Shorts y largos, miniaturas, títulos y lo que aprendimos de otros canales. Manda sobre cualquier otro archivo.

Según la tarea, leé también:
- `references/canal.md`: personajes y continuidad.
- `references/guiones.md`: reglas de escritura.
- `references/youtube.md`: horarios y configuración de subida.
- `references/pipeline.md`: preparación del entorno y problemas conocidos.

## Video largo: formato explicativo con Moni en 2D
1. **Tema y prueba de demanda:** sale de `estudio-moni/MANUAL.md` (los cuatro ángulos). Escribí la promesa antes del guion.
2. **Guion:** `estudio-moni/explica/guiones/eNN_slug.py`, con `META` (título, `titulo_alt` en formato lista, tags, `short`, `short_titulo`, comentario) y beats `b(texto, tipo=…)`.
   - Cada 60–90 s va una escena `tipo="moni"`.
   - Tiene que tener 1.230 palabras o más (unos 8 min).
   - Cada número se verifica con Python y va con su fuente.
3. **Audio:** `cd explica && python3 build_explica.py slug`.
4. **Render:** `node render_explica.js slug --workers 4`, después `--short` (vertical, del tramo `META.short`). Para revisar, `--stills t1,t2`.
5. **Miniaturas:** se hacen 2 para Probar y comparar.
   - A: `explica/miniaturas/<slug>.html` → `--thumb`.
   - B: `<slug>_b.html`, cálida y con antes/después; se guarda como `out/thumbs/eNN_slug_B.jpg`.
   - Las poses de Moni se generan con `node explica/mk_poses.js`.
6. **Entrega al iPhone:**
   - Partí el MP4 en partes de 15 MB.
   - Subilas como assets del artefacto calendario.
   - Cargá `cal_art/assets.json`.
   - Corré `python3 calendario_artifact.py cal_art/assets.json` y publicá `cal_art/index.html` con `plan.json` y las miniaturas.

## Shorts: 2D en la sala cálida, 15–25 s
Los datos van en `shorts_data.py` y `shorts_pantalla.py`. Después: `build_shorts.py` → `video/build_audio.py N…` → `node video/render.js --workers 2 N…`. El calendario se arma en `calendario.py` (dict `DIA`).

## Reglas que no se negocian
- Un solo estilo: Moni 2D y sus tentaciones. Nada de humanos realistas hechos con IA, ni imitar marcas, personas reales u otros canales.
- Cada dato se calcula y lleva su fuente. Los ejemplos se aclaran como "ejemplo ilustrativo".
- Al final va "Contenido educativo. No es asesoramiento financiero."
- Cada video con su propio ángulo e investigación, para no caer en "contenido repetitivo".
- Sin política partidaria ni recomendaciones de instrumentos puntuales.
- Continuidad: Centavito es **primo** de Moni y Peso es su **pareja**.
- Avisarle al usuario que **escuche** el resultado: el TTS puede pronunciar mal alguna palabra.

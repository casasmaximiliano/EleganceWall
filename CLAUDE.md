# EleganceWall · Estudio Moni Finanzas

## Dos canales en este repo
- **You Open a Business** (@youopenabusiness, en inglés): `estudio-moni/canal3d/` y `estudio-moni/youopen/`. Antes de cualquier tarea cargá la skill `yoab-reglas` (reglamento e índice); para producir, `yoab-produccion`. Estado: `estudio-moni/youopen/ESTADO.md`. Maxi autorizó usar el equipo de agentes `yoab-*` de `.claude/agents/`.
- **Moni Finanzas** (@moni.finanzas, en español): todo lo que sigue abajo vale solo para ese canal.

Siempre: hablarle a Maxi en español rioplatense, nunca pedir claves por el chat y no leer archivos enteros si alcanza con buscar.

## Moni Finanzas

Este repo contiene la producción del canal animado de finanzas **Moni Finanzas** (@moni.finanzas), en `estudio-moni/`.
El resto del repo (`src/`, `public/`) es una app de Create React App sin relación con el canal.

- **Manual del canal (v2, manda sobre todo lo demás)**: `estudio-moni/MANUAL.md`. Leerlo antes de producir cualquier cosa. Métricas diarias: `estudio-moni/metricas.csv`. Investigación: `estudio-moni/investigacion/NOTAS.md`.
- Lo viejo (manual v1, estrategia de diciembre) está en `estudio-moni/archivo/` y ya no vale.
- Videos largos: serie de historias en 2D con el elenco (`estudio-moni/explica/`), 3 por semana hasta el 31/1 (miércoles, viernes y domingo a las 18:00), con 2 miniaturas y 2 títulos en Probar y comparar. Shorts: en pausa desde el 10/12; solo cortes verticales de los propios largos, sin voces nuevas de ElevenLabs. El 3D (`mundo3d/`) queda solo para piezas especiales.
- Temas de Shorts viejos (en pausa): `estudio-moni/plan/plan_titulos.md`. Calendario para el iPhone: artefacto https://claude.ai/artifact/SPLppXuGb86ztkgUvsncoA (`calendario_artifact.py`).
- Shorts verticales: `estudio-moni/video/` (`build_audio.py` + `render.js`), con los datos de `estudio-moni/shorts_data.py` y `shorts_pantalla.py`.
- Calendario de Shorts: `estudio-moni/calendario.py`. 
- Kit de marca: `estudio-moni/marca/`.
- Los renders (`*/out/`) no se versionan: son pesados y se regeneran con los scripts.
- Idioma del canal: español rioplatense con voseo. Montos en dólares. Cada dato numérico se verifica con Python y lleva su fuente.
- Continuidad: Centavito es primo de Moni. Peso es su pareja.

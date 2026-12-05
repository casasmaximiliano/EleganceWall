# EleganceWall · Estudio Moni Finanzas

Este repo contiene la producción del canal animado de finanzas **Moni Finanzas** (@moni.finanzas), en `estudio-moni/`.
El resto del repo (`src/`, `public/`) es una app de Create React App sin relación con el canal.

- **Estrategia vigente** (nicho, formatos, miniaturas, títulos, análisis de competencia): `.claude/skills/moni-videos-largos/references/estrategia.md`. Leerla antes de producir cualquier cosa.
- Videos largos: explicativo con Moni 2D (`estudio-moni/explica/`), 4 por semana (lunes, miércoles, viernes y domingo a las 18:00), 2 miniaturas (A oscura y B cálida antes/después) y 2 títulos (el B en formato lista) para Probar y comparar. El 3D (`mundo3d/`) queda solo para piezas especiales.
- Plan de temas con prueba de demanda: `estudio-moni/plan_contenido.md`. Calendario para el iPhone: artefacto https://claude.ai/artifact/SPLppXuGb86ztkgUvsncoA (`calendario_artifact.py`).
- Shorts verticales: `estudio-moni/video/` (`build_audio.py` + `render.js`), con los datos de `estudio-moni/shorts_data.py` y `shorts_pantalla.py`.
- Calendario de Shorts: `estudio-moni/calendario.py`. 
- Kit de marca: `estudio-moni/marca/`.
- Los renders (`*/out/`) no se versionan: son pesados y se regeneran con los scripts.
- Idioma del canal: español rioplatense con voseo. Montos en dólares. Cada dato numérico se verifica con Python y lleva su fuente.
- Continuidad: Centavito es primo de Moni. Peso es su pareja.

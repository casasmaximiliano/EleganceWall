---
name: recopilacion
description: Armar la recopilación de canciones (miércoles) o la recopilación entrelazada de la semana (domingo).
---

# Recopilaciones

Norma: REGLAS.md §2 y §9. Rutas relativas a `plan-shorts/bombolin/`. Menos de 450 MB, a las 17:00.

## Canciones (miércoles)
- Selección distinta de las anteriores (ver `memoria/episodios.md`); catálogo en `memoria/reutilizable.md`.
- Antes de renderizar una canción, buscar si ya está hecha y guardada; no renderizarla dos veces.
- `python3 episodios/cancion.py ID SALIDA.mp4 --res 2560x1440` (hasta 4 a la vez, solas).
- Base: `herramientas/armar_canciones.py` y `unir_canciones.py` (tienen rutas y lista fijas: ajustarlas antes).

## Entrelazada (domingo)
- Debe sentirse como un solo capítulo: promesa al principio, avanza en cada unión y se resuelve al final.
- Uniones de 30–45 s (molde `episodios/uniones_r27.py`, se ven con `uniones.py MODULO CACHE hoja|video SALIDA`).
- Quitar comienzos, finales, álbum y «Mañana…». El mejor capítulo primero. 30–60 min.
- Unir sin recodificar los capítulos: `herramientas/unir_entrelazada.py`.

## Cierre
`herramientas/verificar_video.py` y después la habilidad `publicacion`.

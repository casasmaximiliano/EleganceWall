---
name: publicacion
description: Programar en Metricool un video largo de YouTube (capítulo, especial o recopilación). Usar para «sube», «programa» o «publica» un video de Bombolín.
---

# Publicación larga

Solo Metricool (nunca la API de YouTube). `blogId` 8387546, a las 17:00 (America/Argentina/Cordoba), `madeForKids` true, FILM_ANIMATION, `draft` false.

## Pasos
1. Video y miniatura en la rama `videos-bombolin`. Más de 100 MB: Git LFS (URL `media.githubusercontent.com`).
2. Escribir la ficha JSON (título, descripción con capítulos desde 0:00, fecha, video, miniatura, lfs, lista).
3. `python3 herramientas/preparar_publicacion.py ficha.json` → si dice «NO PROGRAMAR», corregir.
4. `createScheduledPost` con lo que imprimió. Si responde «did not run», mirar primero `getScheduledPosts` de ese día antes de repetir.
5. Comprobar con `getScheduledPosts` **solo de ese día**: título, miniatura, fecha y hora.
6. Decirle al usuario a qué lista va; anotar el id en `memoria/episodios.md`.

Nunca publicar un video con errores ni reemplazar uno sin preguntar.

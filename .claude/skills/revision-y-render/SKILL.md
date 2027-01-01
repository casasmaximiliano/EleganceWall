---
name: revision-y-render
description: Revisar un capítulo antes de renderizar, renderizarlo por tramos y controlar el video terminado. Usar para «renderizar», «revisar el capítulo», «hoja de control» o «retomar el render».
---

# Revisión y render

Rutas relativas a `plan-shorts/bombolin/`. Primero: `. ./env_motor.sh`. Si el contenedor es nuevo: `reconstruir.sh`.

## Antes
1. `python3 herramientas/revisar.py DIA` → 0 avisos (ya incluye acciones, objetos y choques: no correrlos aparte).
2. `python3 episodios/taller.py tiempos DIA VOCES CACHE` (genera voces que falten: gasta ElevenLabs).
3. Con voces ya hechas: `HTTPS_PROXY=http://127.0.0.1:9 https_proxy=http://127.0.0.1:9 BOMBOLIN_SOLO_CACHE=1`.
4. `taller.py hoja DIA VOCES CACHE hoja.jpg` y mirarla una vez. Para un arreglo, `cuadros` con esos segundos (BOMBOLIN_FRASES para solo unas frases).
5. **Sonido:** `python3 herramientas/revisar_sonidos.py DIA VOCES CACHE` (medio minuto, gratis): sin efectos que falten, huecos de más de 20 s ni repetidos más de 12 veces. **Ritmo:** `python3 herramientas/revisar_ritmo.py DIA VOCES CACHE` (un minuto, gratis): ningún aviso en los primeros 3 minutos.
   **Que se vea al que habla:** `python3 herramientas/revisar_encuadre.py DIA VOCES CACHE` (segundos, gratis). Cada frase marcada se arregla o es a propósito (voz que llega de afuera, lo que él mira).
6. **Personaje, objeto o movimiento nuevo:** antes de usarlo en el capítulo, pedacito de 5 a 8 s, mirarlo cuadro por cuadro y `herramientas/ojo.py CLIP.mp4 --tipo movimiento --debe "…"`. Recién entonces mostrarlo. Lo que marque el usuario se suma a la lista de `ojo.py`.

## Render
- `BOMBOLIN_RES=1440 BOMBOLIN_RIG_MB=350 python3 herramientas/render_tramos.py DIA VOCES CACHE SALIDA_DIR 24 4 --unir` con `run_in_background` (tope 2 h: se retoma con el mismo comando y saltea lo hecho; reintenta solo). Si cambió el guion, carpeta nueva. No usar `taller.py partes`: con tramos largos se queda sin memoria.
- Mientras renderiza: nada pesado (ni hoja, ni cuadros, ni Blender) y **no sondear**: esperar el aviso de fin.

## Después
1. `python3 herramientas/verificar_video.py VIDEO --hoja marcas.jpg`; mirar esa hoja y, además, 9 caras **ampliadas** (ojos y boca, incluido alguien sentado).
2. Más de ~440 MB: `episodios/comprimir.py ORIGINAL SALIDA --max-mb 440` (SSIM ≥ 0,96).
3. Anotar lo aprendido en `memoria/motor-y-herramientas.md` (dos líneas).

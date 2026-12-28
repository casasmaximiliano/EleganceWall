---
name: reels
description: Crear y programar Reels y shorts de Bombolín (TikTok, Instagram, Facebook, YouTube Shorts). Usar para «reels», «shorts», «clips» o «tanda».
---

# Reels y shorts

Norma: REGLAS.md §2.4 y §10. Detalle: `memoria/publicacion-redes.md`. Estudio: `analisis/estudio_shorts_26-12.md`.

- 2 por día, planificados desde cero (no recortes): 12:30 y 18:00 (lun–vie), 10:00 y 18:00 (fin de semana). Un short 3D por semana con canción.
- Guiones en `episodios/eps_cortos.py`, render con `redes/corto.py`. Sin voces nuevas salvo que haga falta (`BOMBOLIN_SOLO_CACHE=1`).
- Acción y sonido en el primer segundo; sin cartel; no repetir frases ni estribillos entre clips.
- Antes de renderizar, en 0: `redes/revisar_vertical.py VOCES CACHE N` y `redes/parpadeos.py N VOCES CACHE`.
- Textos: TikTok corto con 5 etiquetas y `title` obligatorio; Instagram para mamás y papás; Facebook ≤ 400 caracteres. Sin emojis compuestos.
- Subir a `videos-bombolin` de a 2 por commit. Programar en tandas de 3 o 4 y anotar ids en `redes/inventario.md`.

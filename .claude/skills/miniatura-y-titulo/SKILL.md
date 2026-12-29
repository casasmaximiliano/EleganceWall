---
name: miniatura-y-titulo
description: Crear o corregir la miniatura y el título de un video de «Bombolín y sus amigos». Usar para «miniatura», «portada» o «título».
---

# Miniatura y título

Norma: REGLAS.md §7 y §8. Porqués: `memoria/miniaturas.md`. Rutas relativas a `plan-shorts/bombolin/`.

## Miniatura
- Con el motor, la luz y los personajes del capítulo: `episodios/mini_escena.py MODULO CACHE SALIDA.jpg MINUTOS [segundo]`.
- 3D, sin texto (solo logo chico y sello de minutos). Situación entre dos personajes en su lugar; se entiende sin leer.
- Bocas de los capítulos (no inventar sonrisas). Nada cruza una cara; nadie tapa a nadie ni ocupa más de media imagen.
- Distinta de las últimas 5: personaje, lugar, lado, cámara, pose y color. Personaje de color distinto del fondo. Esquina inferior derecha libre.
- El primer cuadro del video se le parece.
- **Nunca `3d/mini3d.py`** (retirado: no arranca). Los fuegos, la luz y el fondo son los del capítulo.
- Armar 3 encuadres distintos, mirarlos juntos a 320 px y elegir el que se entiende más rápido. Que el protagonista no sea siempre Toto.
- Antes de mostrarla: `herramientas/ojo.py MINIATURA.jpg --debe "qué pasa"` y mirarla en grande: pies apoyados con su sombra, nada cortado, ojos al otro personaje.

## Título
- «Tema que cualquiera conoce + problema en 3–6 palabras + emoji | Dibujos animados para niños | Bombolín y sus amigos» (29/12; ya no «Capítulo completo»; también «Canciones infantiles» o «Dinosaurios para niños» si es verdad). Los nombres Zumbi, Lula o Ramito no los conoce nadie todavía: no van primeros.
- 100 caracteres como máximo (contar con `len()`). Nunca «¡!» con «¿?». 1–2 palabras en mayúscula como máximo.
- No repetir uno del canal ni publicar dos parecidos el mismo día.
- Entregar 3 opciones en un solo mensaje, con la recomendada.

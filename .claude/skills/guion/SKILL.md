---
name: guion
description: Escribir o corregir el guion de un capítulo, especial o canción de «Bombolín y sus amigos». Usar antes de crear o editar episodios/eps_N_nuevo.py o la letra de una canción.
---

# Guion

Norma: `plan-shorts/bombolin/REGLAS.md` §3, §5 y §6 (si algo de aquí la contradice, vale REGLAS.md). Rutas relativas a `plan-shorts/bombolin/`.

## Antes
0. Lee y aplica `analisis/diario/por_aplicar.md` (lo llena la revisión diaria con la curva de nuestros videos).
1. Tema: mira la tabla de `memoria/episodios.md` (no repetir tema ni título).
2. Piezas: `memoria/reutilizable.md` (escenarios, objetos, invitados, poses). Primero lo que ya existe y se usó poco.
3. Molde: el último `episodios/eps_N_nuevo.py`; no leas el motor entero (`herramientas/mapa.py ARCHIVO PALABRA`).

## Reglas
- Historia y canción nuevas; problema claro en 30 s y resuelto recién al final.
- 12 a 20 min (16–20 en dos actos). Algo nuevo cada 60–90 s. Nunca más de 40 s solo de diálogo.
- Frases de 10 palabras o menos. Sin silencios esperando al niño. Un tropezón gracioso por minuto; participación cada 1–2 min.
- Una situación que se repite tres veces. Alternar comienzo con canción y con acción. Sin cartel ni «¡Hola!».
- Español neutro, «tú». Todo lo que se dice se ve. Álbum final de unos 15 s.
- Canción: estribillo desde el segundo 0, 4 veces igual, versos de 6 a 9 sílabas, ≥ 80 en `canciones/revisar_letra.py ID`, una sola generación.

## Cierre
1. Mientras escribes: `python3 herramientas/revisar.py DIA --solo-guion` (gratis).
2. `python3 herramientas/guion_visible.py DIA` (gratis, medio minuto): una IA de Google lee cada frase junto con lo que está programado que se vea y marca lo que falta. Marca de más y se le escapan cosas (10 de 15 errores plantados): lee la lista entera, arregla lo que valga y, en un especial, léela también tú con `--texto`. «CARA SIN DIBUJO» y «SIN DIBUJAR» se arreglan siempre. Antes de las voces: ahí corregir es gratis.
3. Voces solo cuando el guion esté cerrado; después `taller.py tiempos` para confirmar la duración.
4. Anota en `memoria/episodios.md`.

**Primeros 3 minutos:** cumplir la sección «Primeros 3 minutos» de REGLAS.md (8 acciones por minuto, 4 lugares, un corte cada 3 a 4 s, nunca más de 5 s con todos parados hablando).

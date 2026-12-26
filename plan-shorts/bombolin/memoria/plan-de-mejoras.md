# Plan de mejoras de calidad (análisis del 26/12, pedido del usuario)

> **Aprobado por el usuario el 26/12: los 7 puntos.** Los movimientos van antes que la plaza, para que interactúen bien con los juegos.
> Tras el estudio (`../analisis/estudio_26-12.md`), la playa queda última (13 %) y el bosque/casa del árbol pasa antes.

> **Estado al 26/12:** puntos 1 a 4 y 6 hechos; 5 y 7 (baño, jardín, bosque, casa de Abu, playa y codos) armados. Bailes propios: hechos (`episodios/bailes.py`).

## Lo medido (guiones de los días 22 a 28 y video del día 28)
- 783 acciones: senalar 145, mirar_camara 141, brazos_arriba 101, saltar_alto 84, temblar 78, girar 67 = 79 %. Trabajos con las manos, casi todos por otra vía (TRABAJO).
- Caras pedidas: sorpresa 107, triste 14. No hay risa, enojo, miedo ni vergüenza (solo Lula tiene más estados).
- Cámaras pedidas a mano: 170; general 96 (56 %), izq 28, detalle 21, der 12, otras 13.
- Caminatas y corridas por capítulo: 22, 5, 13, 22, 24, 53, 38.
- Piso del cuarto: 21 × 14,5 unidades. El lugar alcanza; se usa poco (personajes en fila).
- Huevo, hojas, arbusto y Rosaura tienen contorno negro; los cinco personajes y el escenario, no.
- Los personajes son capas renderizadas en 10 lados, con brazos de una pieza (sin codo). No hay poses de sentarse, trepar, gatear ni rodar.
- bath, meadow, night y show no están renderizados en la carpeta actual y no tienen las mejoras nuevas.

## Orden propuesto
1. Movimientos con todo el cuerpo: sentarse, empujar/tirar, rodar (Toto), caparazón (Abu), trepar y deslizarse, asomarse, bailes propios.
2. Caras: risa, miedo, enojo, vergüenza, orgullo; parpadeos espaciados.
3. Plaza de juegos en 3D (tobogán, columpios, subibaja, arenero).
4. Objetos sin contorno negro y con la luz del escenario.
5. Baño y jardín al nivel del cuarto y la cocina.
6. Cámara que acompaña, y personajes en distintas profundidades.
7. Después: playa, bosque con casa del árbol, casa de Abu; codos de Bombolín.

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

## Revisión de calidad del 28/12 (antes del especial, pedido del usuario)
**Regla:** el especial del 31/12 se termina DESPUÉS de esta revisión.
Hecho y mirado en la escena de la playa de noche (`cancion.py anonuevo … --cuadros`):
- Fuegos: en TV salían quemados (mancha blanca) y cortados arriba. `fuegos_hd.py` ajusta brillo y grosor al tamaño; `pirotecnia.py` los hace entrar enteros en el cielo.
- Cielo de noche: estrellas de distinto tamaño y vía láctea (`episode.cielo_noche`); sirve para todos los temas de noche.
- Canciones: corte seco entre versos (el círculo amarillo tapaba la palabra cantada).
Programado, falta renderizar las vistas en Blender y mirarlas (cuando termine el render de 4 procesos):
- Arroyo del bosque (el agua salía rota), nubes y mar de noche demasiado claros, sombras con grano (40 muestras en vez de 20).
- Vista «fiesta» de la playa (más cielo), «reloj», «tobogan» y «columpio»; Añito y sus objetos.
Falta mejorar:
- Cámaras del especial: 141 de 211 tomas (67 %) usan la vista «general». Meta: menos de 45 %.
- Caras risa, miedo, enojo y vergüenza: según `reutilizable.md`, solo se ven de frente. Hacerlas también en tres cuartos.

Procesos (`../analisis/procesos_28-12.md`): 7 habilidades instaladas en `.claude/skills/` (guion, revision-y-render, miniatura-y-titulo, publicacion, recopilacion, reels, estadisticas) y comandos `herramientas/revisar.py`, `verificar_video.py`, `preparar_publicacion.py`, `mapa.py`. `revisar.py` completo y `verificar_video.py` con un video real: falta probarlos.
Especial (31/12): 7 frases sin su acción (escenas 4, 5, 12, 13, 15 y 31), se ven con `revisar.py 31 --solo-guion`.

## 28/12, noche: control temprano (video del usuario sobre un «equipo de agentes»)
El video muestra: tendencias con alarma (un video 10 veces por encima de lo normal), guion, voz, animación, 10 miniaturas, publicación y un analista que avisa al guionista dónde se va la gente. Es una publicidad animada: sus números (90 videos, 11 millones de vistas) no están comprobados.
- **Ya teníamos:** búsqueda diaria, guion, voz, animación, publicación.
- **Aplicado hoy:** `herramientas/ojo.py` (otro modelo mira miniaturas y movimientos antes que el usuario); `mini3d.py` retirado con freno (la regla estaba escrita y aun así se usó); 3 encuadres por miniatura; prueba corta obligatoria de todo movimiento nuevo.
- **Propuesto:** analista diario con Windsor (retención por video, 2 días de atraso) que compare con lo habitual, busque el segundo de la caída y anote qué escena había; alarma «10 veces» en la búsqueda diaria. Impresiones y clics no se pueden leer: solo en YouTube Studio.
- **Cuidado:** Windsor trae también otro canal del usuario; filtrar por la cuenta de Bombolín.
- **Error propio del 28/12:** la miniatura del 30/12 (recopilación de canciones) también salió de `mini3d.py`.

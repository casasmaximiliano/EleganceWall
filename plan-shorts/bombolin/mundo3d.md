# Mundo 3D: escenarios como habitaciones, personajes que se mueven y cámara con varios ángulos

Pedido del usuario (28/11/2026): que los personajes puedan moverse por todo el escenario como si fuera una
habitación (ir a la cama, a la ventana, al fondo, pasar por detrás de los muebles) y que la cámara no sea una sola
vista: que muestre otros ángulos y otras cosas del lugar. Todo pasa por el agente de control de calidad.

## Cómo funciona (sin GPU)

Cada escenario se renderiza UNA vez por vista en Blender, con **color + profundidad**. El compositor (Python) pone a
los personajes (sprites/rig) como carteles parados en el piso: proyecta su punto del piso con la cámara de esa vista,
calcula su tamaño por la distancia y los tapa donde el escenario está más cerca de la cámara que ellos (comparando
con la profundidad por píxel). Así pueden caminar por todo el piso y quedar detrás de la cama, de la bañera o de un
árbol sin recortes a mano.

## Contrato entre las dos partes (no cambiar sin avisar)

Carpeta de vistas: variable `BOMBOLIN_VISTAS` (por defecto `$SCRATCH/vistas`). Para cada tema y vista:

- `<tema>_<vista>.png`: color, 2560x1440 RGBA (cielo transparente en exteriores, igual que hoy).
- `<tema>_<vista>_z.png`: profundidad, 2560x1440, PNG de 16 bits en escala de grises: valor = distancia a lo largo
  del eje de la cámara (z de vista), lineal, `d = near + v/65535*(far-near)`; píxeles de cielo = 65535.
- `<tema>_<vista>.json`:
  ```json
  {"tema": "room", "vista": "general", "res": [2560, 1440],
   "camara": {"loc": [x, y, z], "rot_euler": [rx, ry, rz], "lens_mm": 32, "sensor_w_mm": 36, "shift": [0, 0]},
   "near": 0.1, "far": 80.0,
   "piso_z": 0.0,
   "caminable": [[x, y], ...],
   "lugares": {"cama": [x, y], "ventana": [x, y], "puerta": [x, y], "centro": [x, y], ...},
   "alto_personajes": {"PIPO": 1.5, "TOTO": 1.35, "LULA": 0.95, "ZUMBI": 0.8, "ABU": 1.1},
   "vuelo": {"LULA": 0.9, "ZUMBI": 0.7}}
  ```
  Coordenadas del mundo de Blender (z arriba, piso en `piso_z`). `lugares` son puntos con nombre en el piso para
  la puesta en escena. `alto_personajes` en unidades del mundo, elegidas para que en la vista general los personajes
  se vean del mismo tamaño que hoy. `vuelo` = altura sobre el piso de los que vuelan.

Vistas mínimas por tema: `general` (la de siempre, misma cámara que `escenarios.py`), `izq` y `der` (desde los
costados, ~30–40° girada, mostrando otra parte del lugar) y `detalle` (más cerca de un rincón con cosas: la cama, el
lavabo, la laguna). Temas en orden: `room`, `bath`, `meadow`; después `night`, `show`, `snow`, `sea`, `cave`, `xmas`.

## Puesta en escena (staging.py)

- `dict(mode="mundo")`: la escena usa el mundo 3D (si las vistas del tema existen; si no, como hoy).
- `dict(mode="pos", who="TOTO", at="cama")` o `at=(x, y)`: dónde arranca cada uno (si no, se reparten solos en el
  piso visible sin taparse).
- `dict(mode="walk", who="TOTO", to="ventana", frm=1, dur=1.6)`: camina hasta un lugar cuando empieza la frase `frm`
  (con pasitos, rebote y mirando hacia donde va).
- `dict(mode="cam", vista="izq", frm=2)`: desde la frase `frm` se ve desde esa vista (corte con la transición
  de círculo o corte directo); dentro de cada vista sigue el movimiento suave y los planos general/medio/primer plano.

## Equipo

- Agente de escenarios (`3d/vistas.py`): vistas, profundidad, JSON y lugares.
- Agente de motor (`episodios/mundo.py` + `episode.py`): proyección, tamaño por distancia, oclusión por
  profundidad, caminatas, orden de dibujo, cámaras por frase; compatible con todo lo anterior.
- Agente de control de calidad: revisa hojas de cada vista y cuadros de prueba, aprueba o devuelve a corregir.

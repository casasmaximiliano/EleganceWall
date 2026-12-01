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

## Personajes de costado, traspasos y bordes (desde el 30/11)

- **Orientación** (`rig.py` `Orient`, `mundo.Escena.orientacion`, `episode.Painter._orient`): si existe
  `$BOMBOLIN_RIG/<PERSONAJE>/<orient>/rig.json` (`orient` = `perfil` | `tres4`, mirando a la DERECHA; a la izquierda
  se espeja), el personaje se dibuja de costado: de perfil cuando se desplaza de costado respecto de la cámara, de
  tres cuartos en diagonal (y como paso intermedio al arrancar y al frenar), y de frente quieto o viniendo hacia la
  cámara. Capas: `body_m{m}_c{c}.png` (o `body.png` + `head_m{m}_c{c}.png`), `legs_caminar_{0..7}.png`,
  `legs_correr_{0..7}.png`, brazos y alas con pivote. `rig.json` como el de frente + `"ciclos"`
  (`{"caminar": {"n": 8, "zancada": px}, "correr": {...}}`; zancada = lo que avanza el cuerpo en un ciclo, en px del
  lienzo de 900), `"pies_y"` (px), `"adelante"`; opcionales `"centro_x"` y `"escala"`. Mismo lienzo y escala que las
  capas de frente. El cuadro de piernas sale de la distancia recorrida / zancada (no patina) y la boca sigue
  moviéndose. En la carrera 2.5D (`race`) corren de perfil hacia la derecha. Sin esas capas, todo queda como antes.
- **Separación mínima** (`Escena.track`): nadie se pisa. Radio de cada uno = `RADIO` × ancho/alto × alto; el que
  camina rodea al que está quieto. No cuenta para los escondidos ni para los que están dentro de la bañera.
- **Objetos pegados** (`on`, `front`): se dibujan junto con su personaje (el de adelante los tapa). Un objeto largo
  que cruza el cuerpo (un mástil) va detrás: automático o con `detras=True` / `detras=False`. Si del lado pedido se
  mete en otro personaje, pasa a la otra mano.
- **Objetos del piso** (`ground`) en el mundo 3D: se intercalan por profundidad con los personajes.
- **Burbujas, moscas y chispas**: esquivan las caras (las burbujas se desvían de costado; las moscas pasan por arriba).
- **Bordes**: fuera del mundo 3D (carrera 2.5D y escenas de siempre) la cámara se corre o abre el plano hasta que
  ninguna cara quede cortada (`Painter.sin_cortes`) y, con el plano abierto, el personaje se corre adentro o del todo
  afuera (`_dentro_o_fuera`).

## Carrera en la pista 3D (`race3d`)

Tema `pista` (agente de escenarios): vistas `general`, `largada`, `llegada`, `lateral_cerca`, `izq`, `der` y en el
JSON `"carriles"`: polilíneas en el piso de la largada a la meta (lista de listas de `[x, y]`, o dicts con
`"puntos"`, o `{"1": [...], ...}`), y lugares `largada` y `meta`.

```python
(4, 3): [dict(mode="mundo"),
         dict(mode="race3d", v=[0.0, 4.0], v0=0.0, tramo=(0.0, 0.3),
              corredores=["PIPO", "TOTO", "ZUMBI"], carril={"PIPO": 1},
              lead={"TOTO": [0.0, -0.8]}),
         dict(mode="pos", who="ABU", at="meta"),
         dict(sp="finish", em="🏁", mode="ground", at="meta", alto=2.2, solo3d=True),
         dict(mode="race", v=[0.0, 0.32]),                       # respaldo 2.5D mientras no esté la pista
         dict(sp="start_line", em="🏁", mode="ground", x=0.5, size=0.1, world="start", solo25d=True)]
```

- `v`: velocidad de cada frase (unidades del mundo por segundo; con arranques suaves), `v0` la inicial,
  `stop_at` (segundos) frena hasta parar. `tramo=(desde, hasta)`: parte del carril (fracciones del largo) que
  recorre la escena; la distancia se reescala para terminar justo ahí (las escenas de una carrera se encadenan:
  0–0,3, 0,3–0,7, 0,7–1).
- `corredores` (por defecto, todos los que no tienen `pos`), `carril` (por defecto, en orden), `lead` (corrimiento
  en unidades del mundo por frase: se adelanta o se queda atrás).
- Cámara: si la escena no trae `cam`, se elige sola por frase según por dónde van (largada al principio, llegada al
  final, en el medio lateral cercana, general y costados); el que habla corriendo va con plano de seguimiento.
- La meta y la línea de largada van como objetos `ground` con `at="meta"` / `at="largada"` (con profundidad).
- Respaldo: si la pista todavía no está renderizada, la escena usa su `dict(mode="race")` de siempre.
  `solo3d=True` / `solo25d=True` marcan los objetos que van solo en uno de los dos modos.
- En pantalla, de perfil y con el ciclo de correr (si están las capas).

### Motor conectado a las capas y vistas reales (30/11, tarde)

- `rig.Orient` alinea con `"centro_x"` y con la altura de los pies del frente (misma cámara); usa `rebote_px` y
  `shadow_<ciclo>_<k>` de cada cuadro, brazos adelante/atrás, alas, cola y la pupila del ojo de adelante. Respaldo:
  sin `espalda` → perfil; sin `tres4` → perfil. Los invitados con capas (`rig.load_guest_rigs`: Pingüino, Guepardo,
  Canguro) caminan y corren de costado (con contorno); quietos siguen con su sprite de frente.
- Espalda: cuando se alejan de la cámara (más de 125°), si existen esas capas.
- Tira `seguimiento` (y cualquier vista en vertical durante una carrera): la vista se escala una sola vez y cada
  cuadro recorta su ventana, que sigue a los corredores (promedio del último medio segundo, adelantada hacia donde
  van). `Escena.ox_at`, `Escena.sigue`, `Vista.angosta`.
- Relieve (`"relieve"` en el JSON, lomas en campana): los pies siguen la altura del piso al caminar; los lugares que
  el relieve ya explica (arriba_loma) se suben caminando, sin saltito. Los objetos del piso también se apoyan en él.
- Frases de todos («ALL»): la vista elegida tiene que mostrar al menos a la mitad.
- Día 4: las escenas (4,3), (4,4) y (4,11) ya están en `race3d` (con su `race` de respaldo).

## Equipo

- Agente de escenarios (`3d/vistas.py`): vistas, profundidad, JSON y lugares.
- Agente de motor (`episodios/mundo.py` + `episode.py`): proyección, tamaño por distancia, oclusión por
  profundidad, caminatas, orden de dibujo, cámaras por frase; compatible con todo lo anterior.
- Agente de control de calidad: revisa hojas de cada vista y cuadros de prueba, aprueba o devuelve a corregir.

## Nieve (tema `snow`, para «¡Nieve! Bombolín conoce a los pingüinos»)

Vistas: `general` (la misma cámara de siempre), `izq` (iglú, cerca, casita de pájaros y trineo), `der` (loma del
trineo y lago), `detalle` (la loma del trineo de cerca) y `lago` (el lago congelado con los pingüinos y el tobogán).
La loma es una campana (`relieve` en el JSON); los lugares sobre ella traen su altura en `lugares_z` (arriba_loma 1,6).
El motor todavía no lee `relieve`: para subir a la loma hay que caminar a `arriba_loma` (sube con un saltito, como a la
bañera); no dejar a nadie parado sobre la falda de la loma con altura 0 porque queda hundido.
Lugares para la historia: `trineo`, `fila_1..3` (la fila para esperar el turno, al pie de la loma), `abajo_loma`,
`mitad_loma`, `arriba_loma`, `pinguino`/`pinguinos` (donde se para el pingüino que habla, delante del lago, sin
taparse con los pingüinos de adorno), `junto_pinguino`, `ronda` (el «abrazo de pingüino», en el medio y bien visible),
`hielo` y `lago` (sobre el hielo, z 0,1), `orilla_lago`, `iglu`, `junto_iglu`, `casita_pajaros`, `detras_monton`
(escondido a propósito), `centro`, `frente`, `izquierda`, `derecha`, `fondo`.

## Pista de carrera (tema `pista`)

Reemplaza a las dos capas planas de `3d/carrera.py` (modo «race»). Modelo en `3d/pista.py`, vistas en `3d/vistas.py`.

**Medidas.** La pista corre a lo largo del eje X, hacia +x. Largada en x = -24 (línea blanca y círculos de color de
cada carril en x = -25), meta en x = +24 (línea a cuadros): 48 m de carrera. La tierra sigue de -44 a +44 y las puntas
se cierran con árboles y lomas, así nunca se ve el fin del mundo. 5 carriles de 1,8 m: carril 1 en y = -3,6 (el más
cercano a la cámara de costado) … carril 5 en y = +3,6. Bombolín mide 1,78, así que dos corredores en carriles vecinos
no se pisan nunca.

**Objetos con profundidad y fuera de los carriles.** Los postes de la largada (y = ±5,4) y del arco de llegada
(y = ±5,7, a rayas rojas y blancas, con globos) están afuera de la tierra; el cartel a cuadros de la meta pasa por arriba
a 3,85–4,75 m (más alto que todos, también Lula y Zumbi volando). La cerca blanca y los mástiles con banderines van del
lado de atrás (y = +7); del lado de la cámara de costado no hay cerca (taparía los pies): solo flores bajas lejos.
Ya no hace falta poner la meta como objeto suelto: está en el escenario y el motor la tapa bien por profundidad.

**JSON** (además del contrato): `"carriles"`: una línea [[x0, y0], [x1, y1]] por carril (de x = -28 a x = +30),
`"carriles_y"`, `"ancho_carril"`, `"largada_x"`, `"meta_x"`, `"sentido"` ([1, 0]: se corre hacia +x) y
`"cartel_meta_z"`. Lugares: `largada_1..5` (sobre el círculo de cada carril, detrás de la línea), `largada`,
`meta_1..5`, `meta`, `antes_meta`, `despues_meta`, `despues_meta_1..5`, `centro`, `centro_1..5`, `mitad`,
`lateral_1..5` (en x = 8, delante de `lateral_cerca`), y para
los que miran desde afuera (Abu Tortu, el que da la largada): `costado_largada`, `costado_centro`, `costado_meta`,
`tribuna_meta` (estos están fuera del caminable, que es solo la tierra de x = -34 a 34).
Tapados a propósito (profundidad, no traspasos): en `seguimiento` el poste cercano de la largada queda delante de
`largada_1` y el poste cercano del arco delante de quien pasa la meta por el carril 4; en `der`, ese mismo poste
tapa en parte `despues_meta_1`. Para esos momentos conviene
cortar a `largada`, `izq`, `llegada` o `der`.

**Vistas.**
- `general`: de costado, centrada en la mitad (x = 0); en el carril 3 entran unos 15 m de pista.
- `largada`: desde atrás y un poco arriba de la línea de largada, mirando hacia la meta (se ve el arco al fondo).
  Los corredores se ven DE ESPALDA: hacen falta poses de espalda (o de 3/4 de atrás) de cada personaje.
- `llegada`: de frente, desde detrás del arco de llegada; los corredores vienen hacia la cámara por debajo del cartel.
  Hacen falta poses de frente corriendo (las de hoy sirven para el que llega).
- `lateral_cerca`: de costado, cámara baja y cerca, en x = 8 (primeros planos corriendo, perfil).
- `izq` / `der`: de 3/4 desde adelante y de cerca: la izquierda muestra la largada y la derecha el arco de llegada.
- `seguimiento`: tira ancha de costado de **10240 x 1440** (`res` en el JSON) con la cámara a 60 m y lente larga
  (37,9 mm sobre 36 mm de sensor a lo ancho de los 10240 px): cubre de x = -28 a x = +28 (la largada y la meta
  enteras) con poca deformación en los bordes, y Bombolín mide ~320 px (22 % del alto) en cualquier carril. Del lado
  de la cámara no hay árboles en el medio (taparían esta cámara lejana): solo cerca de las puntas.

**Cómo seguir a alguien que corre 40 m (motor).** La `general` no alcanza (15 m). Para seguir a un corredor se usa
`seguimiento`: en cada cuadro se recorta una ventana de 2560 x 1440 de la tira, centrada en el corredor (con suavizado
y adelantando un poco la ventana hacia donde corre), y se limita a [0, 10240 - 2560]. Recortar una ventana corrida
`ox` píxeles es exactamente una cámara con el mismo lugar y giro y un corrimiento de lente: para proyectar un punto se
usa la cámara del JSON con el ancho completo (f = lens/sensor·10240) y después u_ventana = u - ox. Profundidad y
oclusión, igual que siempre (la `_z.png` también mide 10240 de ancho). Los planos medio y primer plano se recortan
dentro de esa ventana. Como el fondo está quieto y la ventana se mueve, el paralaje entre la pista, los árboles y las
lomas sale solo (la tira tiene perspectiva real). Para los primeros planos corriendo, mejor cortar a `lateral_cerca`
cuando el corredor pasa por x ≈ 8, y a `llegada` en los últimos metros.

**Personajes que corren.** El piso ya no se mueve: los personajes avanzan de verdad por su carril (x crece con el
tiempo) y la cámara los sigue. En las vistas de costado van de perfil mirando a +x (a la derecha de la pantalla); en
`largada`, de espalda; en `llegada`, de frente. `carrera.py` queda para los videos viejos.

## Orientaciones y ciclos (capas de perfil y de 3/4, `3d/perfiles.py`)

`python3 3d/perfiles.py $BOMBOLIN_RIG [PIPO TOTO ABU LULA ZUMBI Pingüino Guepardo Canguro] [--orient perfil,tres4]`.
Usa los constructores de `modelos.py` / `invitados.py` y las pasadas de `partes.py` (que no cambia). No repite lo
que ya existe. Misma cámara, lienzo 900x900, luz y escala que el frente: el personaje se gira alrededor de un eje
vertical que pasa por el centro de sus pies (el **ancla**), y como la cámara es ortográfica el ancla cae en el MISMO
píxel en el frente, el perfil y el 3/4 (no salta de tamaño ni de altura de pies).

- `perfil`: cuerpo a 90° de la cámara mirando a la DERECHA; la cara 72° (Toto 60°) para que se vean ojo y boca.
- `tres4`: cuerpo 45°, cara 35°. La izquierda la hace el motor espejando.
- `espalda`: de atrás (180°), para la vista `largada` de la pista. Solo `body.png` (sin cabeza aparte, bocas ni
  pupilas: no se ve la cara; Lula en calm), piernas `legs_caminar/correr_{0..7}`, brazos/alas, sombras y `rig.json`
  (`"adelante"` ≈ [0, -1]: hacia el fondo).
- Lula es una nube plana: girada quedaba finita y con la cara flotando. De perfil y 3/4 la nube NO se gira; la cara
  se corre hacia la derecha por el frente de la nube (0,36 / 0,2 unidades) y cada rasgo mira a la derecha (40° / 22°).
  De espalda sí se gira entera.
- Abu Tortu de costado va sin bastón (las 4 patas caminan) y con las patas en rectángulo según la marcha.
- Si el personaje girado no entra en el lienzo (Abu: la cabeza se salía por la derecha) se corre la cámara de costado
  sin cambiar la escala: `"corrimiento_px"` en el `rig.json` (Abu perfil 85, Abu 3/4 30; el resto 0). Por eso el motor
  tiene que alinear con `"centro_x"`/`"pies_y"` del `rig.json`, no con el píxel del frente. `"escala"` = 1,0 siempre.

Archivos en `$BOMBOLIN_RIG/<PERSONAJE>/<orient>/`:
- `body_m{m}_c{c}.png` (Toto, Zumbi; Lula: `body_<ánimo>_m{m}_c{c}.png` y `body_m{m}_c{c}.png` = calm) o
  `body.png` + `head_m{m}_c{c}.png` (Bombolín y Abu, con `head_pivot`). Sin pies ni partes que se mueven.
- `legs_parado.png`, `legs_caminar_{0..7}.png`, `legs_correr_{0..7}.png`: **solo la parte visible** de los pies
  (lo que tapa el cuerpo ya viene recortado): se dibuja DELANTE del cuerpo (en `order`, `"legs"` va justo después de
  `"body"`). `legs_<...>_entera.png`: los pies enteros, para dibujar DETRÁS de todo (`"legs_entera"`, primero en
  `order`); por tiempo de render solo existe `legs_parado_entera.png` (opcional: tapa huecos si el motor inclina
  el cuerpo). Lula y Zumbi no tienen piernas.
- `shadow_parado.png`, `shadow_<ciclo>_<k>.png`: sombra suave de los pies en el piso (más chica si el pie está
  levantado). Va debajo de todo y no rebota.
- `arm_adelante.png` / `arm_atras.png` (+ `_front`), `wing_adelante` / `wing_atras` (+ `_front`), `tail.png`
  (Bombolín, + `_front`): adelante/atrás = cerca/lejos de la cámara. Pivotes en `rig.json` `"arms"`, `"wings"`
  (con «adelante» primero: `rig.Orient` le da +brazos y al otro −brazos) y `"tail"`.
- `pupil.png`, `eyes_mask.png`, `"eyes"`: de costado **solo el ojo de adelante** (el más cercano a la cámara) lleva
  pupila móvil; el iris del ojo de atrás (que de perfil apenas asoma) va pintado fijo en la cabeza o el cuerpo,
  porque la misma pupila no entra en los dos. Rangos de la pupila como de frente (`pupil_range_xy`; x = adelante).
- `rig.json`: lo de frente + `"ancla"` [x, y] y `"pies_y"`, `"centro_x"` (= x del ancla), `"adelante"` [dx, dy]
  (vector unitario en pantalla hacia donde camina), `"px_por_unidad"`, `"order"`,
  `"ciclos": {"caminar": {"n": 8, "zancada": px}, "correr": {...}}` (zancada = lo que avanza el cuerpo en un ciclo,
  en px del lienzo de 900 a la escala del personaje, largo REAL sin escorzo: el motor lo pasa a fracción del alto;
  `ciclos_info.<ciclo>.avance_en_pantalla_px` es lo proyectado en esa orientación), `"ciclos_info"` (además `rebote_px` por cuadro, cuadros por segundo
  y grados de brazos sugeridos), `"angulos"`, `"verify"` (error de las capas contra el render normal).
- Ciclo: 8 cuadros; caminar con medio ciclo de apoyo por pie, correr con 3/8 de apoyo (hay cuadros con los dos
  pies en el aire); los pies se levantan, se adelantan y se inclinan (talón arriba al despegar, punta arriba al
  llegar). Abu: diagonales en fase. Canguro: salta con los dos pies juntos.
- Al correr el personaje entero se inclina hacia adelante: `"ciclos".<ciclo>."inclinacion"` (= `ciclos_info.<ciclo>.inclinacion_grados`,
  grados, girando alrededor del ancla hacia «adelante»; Toto 14° al correr, el resto 9°; caminar 3°; ya viene
  multiplicado por cuánto mira de costado, en espalda es 0). Las capas NO vienen inclinadas: lo hace el motor.
- Ojos cerrados de costado (Toto, Zumbi): el párpado va hundido en el cuerpo (antes salía como un disco).
- Invitados (`Pingüino`, `Guepardo`, `Canguro`): `body_m{m}.png` (m = boca; ojos pintados en el cuerpo), piernas,
  brazos/aletas y sombra igual que arriba. Pingüino: caminar y correr, con material mate (el azul brillante parecía de vidrio). Guepardo: vincha que gira
  con la cabeza y ajustada a ella, cara a 60° de perfil para que se vea la boca.
- Hojas de revisión: `$BOMBOLIN_RIG/<PERSONAJE>/contact_<orient>.png` (capas contra render) y
  `$SCRATCH/perfiles_rev/<PERSONAJE>_<orient>_{300,110}_{verde,cielo,noche}.png` + GIF de cada ciclo.

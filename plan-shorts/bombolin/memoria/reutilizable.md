# Biblioteca de piezas reutilizables

> Lo que ya está hecho y se puede usar sin gastar de nuevo: canciones, escenarios, objetos 3D, invitados, voces, poses, sonidos y material para redes.
> Rutas relativas a `plan-shorts/bombolin/`. Generado el 25/12 mirando las carpetas: si agregas algo, anótalo aquí.

## 1. Canciones (`canciones/<id>/`: cancion.mp3, cancion_align.json, plan.json)

Uso en guion: `("SONG", id)` entera o `("SONGCLIP", id, a, b)` un pedacito (cortar en estribillos enteros). Escenas en `episodios/cancion.py` (`SONGS`, `ESCENAS_*`). Video suelto: `python3 cancion.py ID SALIDA.mp4 [--vertical]`. Tiempos de estribillo = los del plan (s), salvo nota; antes de cortar, comprobar en el _align. `bpm` «—» = no leído del código.

| id | Usada en | Dura | bpm | Estilo | Estribillo | Estribillos (s) |
|---|---|---|---|---|---|---|
| `achis` | d26 | 88 s | 120 | upbeat happy ska | ¡Achís, achís, achís! / ¡Cosquillitas en la nariz! | 0–12, 24–36, 48–60, 72–84 |
| `adorno` | d24 | 95 s | 100 | soft reggae | ¡Hecho con amor, con amor! / ¡No es perfecto, es mejor! | 0–12, 24,2–36,2, 48,4–60,4, 81,35–94,9 (arreglada) |
| `cepillo` | d5 | 103 s | 116 | children's song | Arriba, abajo, chiki-chiki-brilla, / dos minutos, ¡sí!, mañana y noche, ¡sí! | 22–38, 54–70, 80–96 |
| `correr` | carrera | 105 s | 124 | children's song | ¡A correr, a correr, un pasito y otro más! / ¡A correr, a correr, nadie se queda atrás! | 22–38, 54–70, 82–98 |
| `cumple` | d7 | 105 s | 116 | children's birthday party song | ¡Feliz, feliz, feliz cumple, Abu Tortu! / ¡Sopla las velitas, uno, dos, tres! | 22–38, 54–70, 82–98 |
| `esperar` | d13 | 108 s | 100 | children's song | ¡Espera, espera, un poquito más! / La semillita crece, ¡ya lo verás! | 0–15, 30–45, 73–88, 88–103 |
| `estrella` | d11 (jingle) | 9 s | 108 | children's song | ¡Una estrella de sueño, tilín, tilín, tilín! / ¡Brilla, brilla, brilla para ti! | 0–9 |
| `galletas` | d22 | 96 s | 112 | kids pop with hand claps | ¡Galletita, galletita, / redondita y calentita! | 0–12, 24–36, 48–60, 71–83, 83–96 |
| `grr` | d27 | 93 s | 118 | playful cha-cha-chá | ¡Grrr, grrr, grrr! ¿Quién será? / ¿Será grande? ¡Ja, ja, ja! | 0–12, 24–36, 48–60, 84–97 |
| `guardar` | d12 | 107 s | 112 | children's song | ¡A guardar, a guardar, cada cosa en su lugar! / El autito y el osito al baúl se van. | 0–15, 30–45, 72–87, 87–102 |
| `luces` | d21 | 96 s | 118 | soft kids rock | ¡Cinco, cuatro, tres, dos, uno, / no hay miedo ninguno! | 0–12, 24–36, 48–60, 71–83, 83–96 |
| `muneco` | d19 | 100 s | 124 | Latin merengue for kids | ¡Bola, bola, bolita, / ruedo la nieve blanquita! | 0–13,5, 27–40,5, 54–67,5, 91–105,5 |
| `navidad` | villancico (recopilación) | 85 s | 120 | traditional children's Christmas carol, festive Christmas march | ¡Navidad, Navidad, / hoy es la Navidad! | cortada en 72,75 y pegado el estribillo 3; revisar con el _align |
| `noel` | d25 | 84 s | 120 | festive Mexican mariachi | ¡Jo, jo, jo! ¿Quién llegó? / ¡Jo, jo, jo! ¡Ya llegó! | cantados 4–12, 28–36, 52–60, 72–80 (puente cortado) |
| `otravez` | d16 | 100 s | 110 | children's song | ¡Otra vez, otra vez, lo intento otra vez! / ¡Si me caigo, me levanto: uno, dos y tres! | 0–15, 30–45, 70–85, 85–100 |
| `pedacito` | d17 | 100 s | 112 | children's song | ¡Pedacito a pedacito, lo vamos a arreglar! / ¡Pegamento y una mano: clic, clic, clac! | 0–15, 30–45, 70–85, 85–100 |
| `pinguino` | d6 | 105 s | 108 | children's song | ¡Abrazo de pingüino, abrazo de verdad! / ¡Uno afuera, otro adentro, nos vamos a turnar! | 22–38, 54–70, 82–98 |
| `plic` | lluvia | 117 s | 112 | children's song | ¡Plic, plic, ploc! ¡Canta la lluvia! / ¡Plic, plic, ploc! ¡Salto en el charco! | 25–43, 61–79, 91–109 |
| `regalos` | d20 | 107 s | 104 | Latin cumbia for kids | ¡Uno para ti, uno para mí, / compartir es lindo, ¡sí, sí, sí! | 0–13,5, 27–40,5, 54–67,5, 92–106,5 |
| `reno` | d10 | 100 s | 104 | children's song | ¡Respira, respira, como un globito! / ¡Inflo la pancita y suelto despacito! | 20–36, 52–68, 78–94 |
| `shhh` | d28 | 97 s | 112 | playful funky spy theme | ¡Shhh, shhh, shhh! ¡No hagas ruido! / ¡que el T-Rex está dormido! | 0–12, 24–36, 48–60, 84–97 |
| `sueno` | d11 | 108 s | 108 | children's song | ¡A dormir, a dormir, ya la luna está aquí! / Un bostezo grande, ¡aaah!, y me estiro así. | 0–15, 30–45, 72–87, 87–102 |
| `tortuga` | d15 | 100 s | 110 | children's song | ¡Me escondo, me escondo, como la tortuga! / ¡Uno, dos, tres, respiro despacito! | 0–15, 30–45, 70–85, 85–100 |
| `turno` | d14 | 108 s | 112 | children's song | ¡Uno, dos, tres, te toca a ti! / La pelota rueda y vuelve a mí, | 0–15, 30–45, 73–88, 88–103 |
| `verdad` | d17 | 100 s | 108 | children's song | ¡Digo la verdad, la verdad, la verdad! / ¡Fue sin querer y lo voy a contar! | 0–15, 30–45, 70–85, 85–100 |
| `volar` | d23 | 96 s | 116 | playful Christmas swing | ¡Arriba, arriba, a volar! / ¡Con miedo puedo empezar! | 0–12, 24–36, 48–60, 71–83, 83–96 |

`canciones/REGLAS.md` = reglas de letra; `revisar_letra.py ID` (≥ 80); `generar_cancion.py ID musica|stt|alinear`; `_ejemplo/` = plantilla.

## 2. Escenarios y vistas (`3d/vistas.py` → `BOMBOLIN_VISTAS`)

| Tema | Vistas | Nota |
|---|---|---|
| `bath` (`3d/banio.py`) | general, izq, der, detalle, banera | baño 3D nuevo (26/12): dentro_banera, sobre_banquito; vapor, sol y cortinas |
| `meadow` (`3d/jardin.py`) | general, izq, der, detalle, casa, huerta | jardín 3D nuevo (26/12): casa de Bombolín, huerta y estanque; viento y humito |
| `night` | las del meadow | el mismo jardín de noche: farolitos y luciérnagas |
| `plaza` (`3d/plaza.py`) | general, tobogan, columpio, subibaja, arenero; a pedido: arriba (cara de quien está por tirarse), cima (lo que ve desde arriba), escalera (por detrás, se ve subir) | juegos con `JUEGO(...)` (26/12). Con luz `atardecer`, cielo durazno propio (27/12) |
| `bosque` (`3d/bosque.py`) | general, izq, der, casa, puente, tronco | casa del árbol: `JUEGO("casa_arbol", QUIÉN, frase, hasta=, lugar="escalera"|"balcon"|"derecha")` trepa de espaldas (para hablar, `escalera`: sin baranda delante de la cara), camina arriba y baja |
| `casaabu` (`3d/casa_abu.py`) | general, izq, der, sillon, chimenea | casa de Abu: fuego, reloj de péndulo, tejido, té; lugar `en_sillon` |
| `playa` (`3d/playa.py`) | general, izq, der, castillo, orilla, helados | mar que se mueve, palmeras, faro y castillo |
| `show` | general, izq, der, detalle | escenario con telón |
| `snow` | general, izq, der, detalle, lago | nieve y lago |
| `pueblo_navidad` | general, izq, der, detalle, aldea | en aldea solo camino y fondo |
| `pueblo_sinestrella` | las de pueblo_navidad | árbol sin estrella |
| `cuarto_navidad` | ver `3d/vistas.py` (faltaban detalle y ventana) | cuarto navideño |
| `cuarto_noche` | general y otras (lugar `en_cama`) | cuarto de noche |
| `room` | general, izq, der, detalle, ventana | cuarto de día, con reloj casita y jardín 3D por la ventana (26/12) |
| `cocina` (`3d/cocina.py`, `TEMA_DIA`) | general, izq, der, detalle, ventana, piso | la cocina sin Navidad: jardín verde, tetera, olla con vapor, reloj (26/12) |
| `cocina_navidad` (`3d/cocina.py`) | general, izq, der, detalle, ventana, piso | horno desde ventana |
| `valle_dinos` (`3d/valle.py`) | general, izq, der, detalle, abajo, nido | volcán y Rosaura (día 28) |
| `pista` (`3d/pista.py`) | general, largada, llegada, lateral_cerca, izq, der, seguimiento | carrera |

Todo tema nuevo necesita `$BOMBOLIN_BG3D/<tema>_h.png`. Fondos 2.5D viejos: `3d/escenarios.py` (meadow room bath night snow xmas cave sea show); carreras planas: `3d/carrera.py`.

## 3. Objetos 3D (`3d/objetos*.py` → `BOMBOLIN_OBJ3D`; mapa en `episodios/props3d.py`)

| Archivo | Qué trae |
|---|---|
| `objetos.py` | cama, bañera, fideos, media, patito, esponja, jabón, peine, burbuja, barro |
| `objetos2.py` | cometa, nube de lluvia, linterna, peluche, libro, arcoíris, paraguas |
| `objetos3.py` | carrera: meta, bandera, zapatillas, banana, botella, medalla, trofeo, podio, conos |
| `objetos4.py`, `objetos5.py` | objetos de la biblioteca: globo, fresa, delfín, araña, guitarra, casa, sol, auto, hojas, árbol, huesos, reloj, estrella, cepillo, micrófono, huevo, foco, luna, corazón, frutas, hongo, copo; caballito de mar, ventana, huellas, lupa, sombrero |
| `objetos6.py` | muñeco de nieve, trineo, taza, bufanda, miel, planeta, edificio, autobús |
| `objetos7.py` | pastel (y mojado, de frutas), lista, teclado, notas, piedra pintada, pinturas, cohete, nube, guirnalda, regalo, uvas, globo azul |
| `objetos8.py`, `objetos9.py` | cristal, cuchara; árbol de Navidad, adorno, helado, tijeras, tobogán, plato, leche |
| `objetos11.py`, `objetos13.py` | pijama, pantuflas; semilla, tierra, brote, capullo, flor, regadera |
| `objetos14.py`–`objetos16.py` | pelota roja; cuadro arcoíris limpio y embarrado; figurita |
| `objetos17.py` | jarrón entero, roto, pedazo, mitad, con agujero, arreglado, pegamento, girasoles |
| `objetos19.py` | muñeco de nieve por etapas (snow_b1..b6), bola, bufanda, gorro, carbones |
| `objetos20.py`, `objetos21.py` | cartas, buzón, regalos de colores y torre; lucecitas, tira de luces, caja de adornos |
| `objetos22.py` | cocina: harina, huevo, bol, masa, palote, cortantes, bandeja, guante, reloj, glaseado, plato, leche, receta |
| `objetos24.py` | manualidades: estrellas por etapas, tijera, pincel, pegamento, brillantina, pinturas |
| `objetos25.py`, `objetos26.py` | trineos, bolsa, campana; termómetro, estetoscopio, olla, sopa, papa, pimentero, pañuelos, tachito, lavabo, cobija |
| `objetos27.py`, `objetos28.py` | tambor, trompeta, regalo monstruo; huevo de Rosaura, ramita, hojas, arbusto |
| `contenedores.py` | caja de juguetes en dos capas (`CAJA`) |
| `girar.py`, `rodar.py`, `momentos.py`, `en_escena.py` | 16 lados (`_gNN`), pelota rodando (`_rNN`), física (jarron_mesita, jarron_piso), objetos renderizados en el escenario (lista `MODULOS`: sumar cada objetosNN nuevo) |

## 4. Invitados 3D (`3d/invitados.py`; en el reparto «G:Nombre», con espacio: «G:Papá_Noel»)

Guepardo, Canguro, Mariquita, Pájaro, Gallina, Cerdito, Elefante, Pingüino, Perrito, Gato, Pato, Vaca, Oveja, Rana, Mono, León, Jirafa, Pulpo, Ballena, Búho, Ardilla, Conejo, Avestruz, Cocodrilo, Colibrí, Koala (dormido, bostezo), Castor, Camaleón, Caracol, Murciélago, Pez, Braquiosaurio, Tricerátops, Flamenco, Hormiga, Perezoso, Tortuga, Abeja, Mariposa, Reno, Copito, Nutria, Cebra, Hipopótamo, Tiburón, Jengibrito, Papá Noel (resfriado, dormido, achis, codo), Rugi.

Aparte: **Rosaura** (mamá T-Rex) y **Rorro** (bebé) en `3d/rosaura.py`.

## 5. Voces ElevenLabs (`video/voces_elevenlabs.json`, modelo eleven_v3; asignación en `GUESTS` de `video/render.py`)

| Clave | voice_id |
|---|---|
| PIPO | `AlJMiRp5YocIFYRlSinB` |
| TOTO | `hTOt5Hm31k0p8nP1orye` |
| LULA | `jeVhe3AGbBSHgk1AlQYu` |
| ZUMBI | `rWOQDZ25hfLE07xg1RTY` |
| ABU | `2VNnRd0H1pfxQrQxVVu8` |
| GM | `La4XaBglgfNWyEmsEipU` |
| GF | `jeVhe3AGbBSHgk1AlQYu` |
| RENO | `pZ5HXXhySYtroJs9dkiX` |
| MAMARENO | `kWQAB5GqY0ySrVzVfnLd` |
| BUHO | `owrwDALWvl0op6Z9XaEk` |
| PINGUINO | `8flKyDrSHimYQh3ZWzfT` |
| KOALA | `sGn5eWBtCYv95mTE0BZ2` |
| COPITO | `dGniBjCHQMUbNNArjDCf` |
| JENGIBRITO | `njlpk51GbxRLKjKqAOVH` |
| PAPANOEL | `5F4tRuyzeXcQcvvR2Hic` |
| RUGI | `p1Ir6cRJVQVj57GZweAV` |
| ROSAURA | `5z2DWokEpXHRav6zt773` |
| RORRO | `njlpk51GbxRLKjKqAOVH` |

## 6. Poses, acciones y modos

- Personajes: `3d/modelos.py` (sprites), `3d/partes.py` (capas del rig y emociones sorpresa/triste), `3d/perfiles.py` (leve, tres4, perfil, atras4, espalda), `3d/pies.py` (patear).
- Variantes: Toto sucio/banera/cama/limpio (`3d/variantes.py`); Bombolín estornudando «codo» (`3d/poses26.py`); poses de invitados con `dict(mode="pose")`.
- Acciones (`episodios/acciones.py`): cabeza_abajo (queda patas arriba), girar, senalar, brazos_arriba, estirarse, bostezar, dormir, abrazar, agacharse, esconderse, temblar, caer, saltar_alto, mirar_camara, recoger, patear, estornudar, aplaudir y las de trabajo con las manos (`trabajos.py`).
- Modos de puesta en escena: ver `motor-y-herramientas.md`.

## 7. Música y efectos

- Música de fondo (`musica/<id>/loop.wav`; `musica/generar.py`): cuna, cuna_accion, juego, juego_accion, navidad, navidad_accion.
- Efectos (`sfx/<nombre>.wav`; `sfx/generar.py`; `mode="sfx"`): barriga, barro, boing, brillito, caja, clic, crac, crash, ding, grunido, hojas, nam, pasos, pedito, pegote, plop, ronquido, rugido, suspenso, tada, tambor, tijera, trompeta, trueno, whoosh.
- **Biblioteca nueva (30/12), `mode="sfx"`:** movimientos `aplauso abrazo temblor rodar deslizar frenar choque trepar agacharse saltito`; pisadas `paso_suave paso_gordito paso_madera paso_nieve paso_arena paso_gigante`; de los personajes `campanita` (Bombolín), `resorte` (Toto), `soplido` (Lula), `zumbido` (Zumbi), `baston` (Abu); comida y objetos `mordisco sorbo servir_helado pop globo columpio puerta toctoc agua cascara papel pelota burbuja cofre`; momentos `idea magia error latido viento_golpe`; Reyes `camello cascabeles cofre`; ambientes `amb_playa amb_plaza amb_valle amb_noche amb_nieve amb_lluvia amb_agua`.
- **Reacciones con la voz de cada uno:** `voz_risa_`, `voz_asombro_`, `voz_susto_`, `voz_suspiro_` + `pipo|toto|lula|zumbi|abu`. No mueven la boca: con boca ya abierta (carcajada) o fuera de cuadro.
- **Suenan solos** (`episodios/sonidos.py`, desde el día 33 del motor): pasos, juegos, acciones, ambiente y variantes. En shorts y canciones sueltas: `BOMBOLIN_SONIDOS=1`. Revisar con `herramientas/revisar_sonidos.py`. Elegir la mejor de varias tomas: `sfx/reconocer.py --tomas 3 NOMBRE`.

## 8. Material para redes y miniaturas

- Clips verticales: `redes/clip_v.py`; inventario de usados en `redes/inventario.md`; textos en `redes/tanda1.md`, `redes/tanda2.py`/`.md`/`.json`, `redes/bailes_tanda.py`.
- Reels de baile (`redes/baile.py`, tabla `BAILES`): regalos_toto, muneco_pipo, galletas_zumbi, luces_lula, regalos_grupo, muneco_grupo, navidad_grupo, galletas_grupo, luces_grupo, noel_trineo. Sin baile todavía: tortuga, otravez, turno, guardar, esperar, verdad, pedacito.
- Short 3D: `3d/short_noel.py` + `redes/short_noel_post.py`.
- Dibujos para colorear: `redes/colorear.py` (personajes) y `redes/colorear2.py` (láminas: pelota, jarron, flor, arcoiris, copito, ramito, arbol, regalos, nieve, abu). Archivos en la rama `videos-bombolin/redes/`.
- Miniaturas: `3d/mini3d.py` (escenas: banda_navidad, lula_noel, regalo_monstruo, shhh_rex) + `episodios/mini3d_post.py`; viejas: `mini_plantilla.py`, `mini_recop.py`, `mini_lio.py`, `mini_correr.py`, `mini_cumple_ayno.py`, `thumbs.py`.
- Marca: `branding/` (logo, banners, fuentes Fredoka). Textos del canal: `canal.md`, `voces.md`.
- Recopilaciones: `herramientas/armar_canciones.py`, `herramientas/unir_canciones.py`.
- Análisis de YouTube: `analisis/*.py`. Guiones viejos reutilizables (90 shorts): `src/data_*.py`.
- **Nuevo (26/12):** farol de los recuerdos `farol30_0..3` (0 a 3 estrellas encendidas, `3d/objetos30.py`); hamaca y tabla `columpio31`, `tabla31`; escenario `plaza` con cinco vistas.
- **Nuevo (26/12, shorts y día 29):** `3d/objetos34.py` (número 7 despierto y dormido, zapato, nube, paraguas, hoja y hoja doblada, sombrero, sol); lluvia sobre un solo personaje `dict(mode="rain", who="TOTO")`; canción con un pedazo sacado `cancion=dict(corte=…, mapa=…)` en `redes/corto.py`; plaza de noche (`noche_plaza`, vista general); Nino el mapache, ojos que brillan, piedra, ratón y grillo (`3d/mapache.py`, `3d/objetos29.py`).

## Mejoras de los shorts (27/12)
- **Pasos de baile al compás** (`acciones.py`): `paso`, `meneo`, `palmas`, `ola` y `bajito`. En los shorts: `*BL("ola", "PIPO", "ZUMBI", "TOTO", d=0.5)` (d = pulsos de retraso entre uno y otro; `bpm=`). `bajito` baila agachado sin cara triste (para «¡Abajo!» y «¡Quieto!»).
- **Planos cortos con corte seco** (`eps_cortos.py`): `PC("TOTO", frase, desde, hasta)` = cara; `PP((x, y, alto), frase, desde, hasta)` = objeto. desde/hasta van de 0 a 1 dentro de la frase. Un cambio cada ~3 s.
- **Bocas nuevas**: `CARA("TOTO", "grito", f)` («¡AAAH!») y `"iih"` («¡IIIH!»), modeladas para Toto, Bombolín, Zumbi y Abu (Lula no).
- **Helado que se come**: `helado34`, `helado34_1`, `helado34_2` (con chorritos) y `MANCHA("TOTO", f)` alrededor de la boca.
- **Abrazo de costado**: `abrazar` se frena solo antes de taparle la cara al otro.
- **Control vertical**: `python3 redes/revisar_vertical.py VOCES CACHE N` tiene que dar 0 antes de renderizar (tapados, cortados, letras sobre caras, congelados en el aire, planos de más de 4,5 s).
- **También del 27/12:** `OREJAS(f, h)` (Bombolín se tapa las orejas de verdad con `brazo34`), `vaso34` (vaso de agua), Toto sucio con cara (`sucioenojo`, `suciosorpresa`), gotas de otro color (`GOTAS(f, col=(r, g, b))`), `WALK(..., alto=, ya=True)` (el que vuela empieza arriba, sin subir desde el piso).
- **Cuidado:** las caras nuevas solo se ven de frente: si el personaje mira a otro, agregar `A(quien, "mirar_camara", f)`. Lula con cara «risa» se vuelve celeste: si tiene que ser rosada, no usarla. El nombre de una variante no puede llevar guion bajo.
- **Parpadeo en los cortes (27/12, corregido):** en los shorts, el primer cuadro de cada escena salía con otra cámara. `redes/parpadeos.py N VOCES CACHE` lo comprueba sin renderizar (tiene que dar 0).

## Fuegos artificiales de alta calidad y shorts en bucle (27/12)
- `episodios/fuegos_hd.py`: 11 tipos (peonia, crisantemo, sauce, palmera, anillo, corazon, estrella, cruz, crepita, letras, junta). `luz(fuegos, t, W, H, T)` + `mezclar(cielo, luz)`; con `T` todo se repite (bucle). «letras» escribe un texto en el cielo; «junta» forma un texto con chispas sueltas. Hoja: `python3 episodios/fuegos_hd.py HOJA.jpg`. **Usarlo en el especial de Año Nuevo.**
- `redes/anio_fuegos.py` (lista de fuegos) + `3d/short_anio.py` (cinco personajes en 3D, playa de noche; la luz de los fuegos cae de verdad sobre ellos) + `redes/short_anio_post.py` (cielo, reflejo en el mar, letra, sonido de explosiones que da la vuelta). 
- Bucle: canción cortada en compases (0–8 y 12–20 s), poses y cámara periódicas, estrellas con vueltas enteras, y el efecto del final forma el primer cuadro.
- Blender rápido: solo la luz principal con sombra, nube y letras convertidas a malla, recorte a la franja con personajes. Tres procesos con cuadros salteados.
- Letras 3D gordas: usar `contorno()` de `3d/short_anio.py` (la fuente trae microvueltas que sacan puntas en el 8, el 6 y el 9).
- **Nuevo (27/12, día 30):** invitado **Lolo**, el caracol (`3d/caracol30.py`, `G:Lolo`, seis lados; pose «Lolo escondido» dentro del caparazón); `lolo30` (Lolo para llevar en la cabeza: `ON("lolo30", "TOTO", 0, at=(0.0, 0.0), w=0.36)`), `globo30`, `pop30` y `monte30` (montañita de arena; con `solido=False` se puede pisar) en `3d/objetos32.py`. Canción `canciones/tobogan` («¡Subo, subo, un, dos, tres!»).
- **Puesta en escena en la plaza (lugares que no tapan el tobogán en la vista `tobogan`):** (-0,9; 2,35), (-2,0; 3,4), Lula (-7,4; 2,8), Abu (-6,8; 2,1), Zumbi (-6,5; 3,8). Volando al lado de la torre, alto 1,4 a 1,5.
- **Motor (27/12):** `dict(mode="luz", nivel="atardecer", frm=0, at="escena")` vale desde el primer cuadro y también en canciones; `A(x, "dormir", n, zetas=False)` solo cierra los ojos; en `3d/vistas.py`, `relleno=N` suma luz desde la cámara a las vistas a contraluz.

## Efectos de cuerpo, agua y puente (28/12)
- `dict(mode="puente", golpes=[(frase, fuerza)])`: el puente del bosque de noche rebota y lleva a los que están arriba. Lugares: `puente`, `puente_izq`, `puente_der`, `agua`.
- `WALK(quien, "agua", frase, cae=True, dur=0.95, sube=1.1)`: sale volando y cae adentro del arroyo.
- `dict(mode="cuerpo", who=, como="mojado"|"esponjoso"|"nevado"|"huevo", frm=, dt=, hasta=)` y `dict(mode="chapuzon", who= o at=, frm=, dt=, de="agua"|"nieve"|"cascara")` (`episodios/cuerpos.py`).
- `empuja` con `crece=(alto inicial, alto final)`; objeto con `fuera=(frase, segundos)` desaparece; `en=(x, y, altura)` lo apoya en alto.
- Fuegos: tipos `rosquilla` y `arcoiris` (cambia de color). Sonido `splash`.

## Agregado el 28/12 a la noche (especial)
- **Rosaura camina:** `3d/rosaura.py CARPETA 0-47` dibuja 48 cuadros de un paso (`Rosaura camina_NN.png`, van en guests3d); `episodios/andar_gigante.py` elige el cuadro por la distancia recorrida (no patina). Usar con `WALK("G:Rosaura", …, dur=, libre=True)`; conviene cambiar de plano justo antes de que arranque.
- **Carrito que se arrastra:** `carrito31` + `carrito31_r0..r9` (ruedas girando). `G("carrito31", lugar, 1.24, 0, con=(quién, dx, dy), mostrar=False)` con `solido=False`: sigue a ese personaje. `con=` sirve para cualquier objeto llevado a la rastra.
- **Viajan juntos:** `WALK(..., junto="nombre")` en los dos: el motor no los separa en la pantalla (en el carrito, uno arriba del otro).
- **Cuenta regresiva:** `episodios/numeros.py`: si la frase tiene solo números (tres o más), salta cada número gigante cuando se dice. Es automático.
- **Objetos:** `hielo31`, `charco31` (plano=True), `galletas31` (montaña), `bush28` (para esconderse), `orejeras33`.
- **Fondos de noche:** `valle_noche`, `noche_plaza`, `noche_nieve`, `noche_playa`, `noche_bosque`, `night` (la vista «huerta» sirve para escenas de cerca).
- **Error repetido:** si un personaje habla o actúa pero no está en la lista de la escena, no se dibuja (pasó con Añito en el nido). Controlarlo siempre.

## Caras de los invitados (28/12)
Los invitados solo tenían dos bocas: `CARA("G:…", "miedo")` no cambiaba nada en pantalla. Ahora `3d/caras_invitados.py RIG INVITADO leve,tres4,perfil miedo,risa,sorpresa,verguenza` (de costado, ~1 min por dibujo) y `BOMBOLIN_CARA=miedo 3d/invitados.py GUESTS3D INVITADO` (de frente). Hechas: Añito y Añito orejeras (miedo, risa, vergüenza; Añito también sorpresa), Nino (risa), Copito (risa, solo de frente), Lolo y Rorro (sorpresa). Si falta una, el motor usa la de siempre y `guion_visible.py` avisa «CARA SIN DIBUJO».

## Render con poca memoria (28/12)
- `herramientas/render_tramos.py`: 24 tramos cortos, un proceso nuevo por tramo, reintentos y control de la memoria real (tope de la sesión: 14 GB). `BOMBOLIN_VISTAS_MB` (700) limita las vistas guardadas sin cambiar la imagen.

## Día 32: el bebé T-Rex y el helado (30/12)
- **`3d/objetos36.py`:** `helado36_0`…`helado36_5` (cono con 0 a 5 sabores; `helado36_1i` dado vuelta), `derretido36_1`, bolas sueltas `bola36_*`, gorros de helado `gorro36_*` (rosa, verde, azul, amarilla, choco), charcos `charco36_*`, `rock36` (roca para apoyar cosas).
- **Canción `miohelado`** («¡Mío, mío, es mi helado!», twist, 132): cuenta la historia por tramos entre las escenas. Escenas en `cancion_miohelado.py`.
- **Objetos en la mano:** `adelante=True` (delante de la cara de quien lo lleva), `tambalea=GRADOS`, `cola=True` (agarrado con la cola: al girar pasa por detrás). Lluvia de sabores: `mode="rain", sabores=True`.
- **Rorro** ya tiene cinco caras de frente y de costado: `bash 3d/caras_rorro.sh risa miedo sorpresa triste verguenza`.
- **Rosaura:** la pose «Rosaura lengua» es la de acostada: no usarla si está de pie (se ve gigante). Para lamer: que se acerque y `POSE(RS, "Rosaura rugido")`.

## Ritmo y emociones automáticos (1/1/2027)
- `mundo.Escena._ritmo`: ningún plano de más de ~3,5 s en los primeros 3 min (5 s después): acerca al que habla o al que escucha y vuelve. Apagar: `BOMBOLIN_RITMO=0`. No actúa en vertical, carreras ni canciones.
- `episode._emo_dura`: miedo, tristeza y enojo duran hasta 5 s o hasta un alivio («¡Bravo!», risa), y los demás se preocupan. Apagar: `BOMBOLIN_EMO_DURA=0`.
- `herramientas/revisar_ritmo.py`: lista los planos largos y los personajes chiquitos. Lo que no pudo cortar se arregla con CAM a mano.

## Nuevo del 1/1 y 2/1 (canción de la curita)
- **Canción `curita`** (`canciones/curita`, 149,7 s, 120 bpm, folk pop con ukelele): estribillo 1–11, 23,5–34, 47–58, 69–80,5, 91–103,5 y final 138–147. Escenas en `episodios/cancion_curita.py`; capítulo `eps_33_nuevo.py` (canción entera + despedida; `sin_album=True` en `EPS` quita el álbum del final).
- **Objetos `objetos37.py`:** `curita37_amarilla|roja|azul|rosa|gigante`, `botiquin37`. **`objetos38.py`:** `cofre38_0…3` (tres candados: helado, tobogán, estrella) y `corona38`.
- **Pegado al cuerpo:** `ON(..., piel=True)` gira con el personaje y se esconde de espaldas; `lomo=True` va sobre el caparazón de Abu.
- **Soplar:** `A(w, "soplar", 0, palabra=n)` + `dict(mode="rafaga", who=w, frm=0, lado=1, chico=True, palabra=n)` + `CARA(w, "sorpresa", 0)`: una bocanada de aire que sale de la boca en esa palabra.
- **Cámara en canciones:** `CAM(..., punto=(x, y, alto), zoom=z)` queda encuadrada desde el primer cuadro (antes parpadeaba el plano lejano en cada corte); dos planos cercanos seguidos se unen sin volver al lejano.
- **Efectos dentro de las canciones:** `SFX(...)` ya suena en las escenas cantadas desde el día 33 (antes se perdían). Bocas quietas hasta que empieza la voz.

## Reyes Magos, Camilo y el desierto (capítulos del 4 y 5/1, hecho el 1 y 2/1)
- **Invitados** (`3d/invitados39.py`, `3d/camello.py`, costados con `3d/rig39.py`): `G:Melchor`, `G:Gaspar`, `G:Baltasar`, `G:Camilo`. Poses de Camilo con `POSE(CA, …)`: «Camilo corona», «Camilo echado», «Camilo corona echado», «Camilo corona patita» (pata delantera levantada), «Camilo panza», «Camilo dormido»; «Melchor sin corona». Las poses con boca propia hablan y cambian de cara solas.
- **Fondos:** `desierto`, `desierto_seco`, `noche_desierto`, `noche_desierto_seco` (vistas general, oasis, duna, cielo…), `casaabu_luna` (ventana con luna).
- **Objetos `objetos39.py`:** `regalo39` y `regalo39_abierto`, `bolsa39`, `bolsa39_vacia`, `monton39`, `corona39`, `coco39`, `zapato39` (zapatote), `zapatos39`, `pizza39`, `soga39`, `soga39_larga`, `estrella39`, `melena39`, `espina39`, `cactus39`, `pasto39`, `balde39`, `rueda39`, etiquetas `etiqueta39_pies|pestanas|jorobas`.
- **Soga entre dos personajes:** `ON("soga39_larga", A, 0, 5, at=(mano), une=(B, (x, y)), mano=False, fijo=True)`; se afloja sola y se tensa cuando A hace «jalar».
- **Llevar a alguien en brazos o ir montado:** los dos con `junto="nombre"`, `libre=True` y el MISMO `dur=`; el de arriba con `VUELA(..., alto)`. Ejemplos en `eps_35_nuevo.py` (carro, alza, globo).
- **Rastro de huellas:** modo `rastro`. **Tarjeta con pista:** modo `ficha`. **Tormenta de arena**, **laguna** y `cielo_tarde` también son modos.
- **Canciones** `eps_34`/`eps_35`: «¿De quién es?» y «Camilo se sentó» (`episodios/cancion_camilo.py`).

## Nuevo del 2/1 a la noche (adivinanzas, sombras y sonidos)
- **Sombras de invitados:** `herramientas/siluetas.py GUESTS3D OBJ3D "Nombre"…` crea `sil_Nombre` (silueta violeta con borde claro). Hechas: Rorro, Tricerátops, Braquiosaurio, Camilo, Rugi, Caracol, Pingüino, Jirafa, Elefante, Gallina, Rosaura.
- **Shorts 121 a 126** (`episodios/eps_cortos4.py`): adivinanzas. La sombra y su dueño van en escenas separadas (si no, el dueño se ve desde el principio). `_planos` encuadra solo: todos enteros y después la cara del que habla.
- **Shorts 127 a 134** (mismo archivo, 2/1): animales por su sombra, regalo que salta, colores de Lula (emociones), quién se comió la pizza, contar dinosaurios, sonidos de animales, canción de la curita (33 s) y corona de los Reyes. Voces generadas; falta la hoja de control y el render.
- **Sonidos nuevos:** `estornudo`, `gallina`, y tres variantes de `duda` y `tada`. El Libro de Descubrimientos del final ya suena (hoja, figurita, brillo).

## Motor y caras (2/1/2027)
- **Arena que salta:** `dict(mode="chapuzon", at=(x, y), frm=, dt=, de="arena", fuerza=)` (caídas y tropezones en el desierto).
- **Las caras duran:** `CARA(...)` ya no vuelve a la sonrisa al terminar la voz; sigue hasta la frase siguiente.
- **Lula enojada** ya no sonríe (`3d/boca_enojo_lula.py`; en `reconstruir.sh`, paso `caras`).
- **Shorts verticales:** el objeto importante va ADELANTE, en `(0.95, -2.9)` y de 0,75 a 1,45 de alto: atrás queda tapado por Toto y Bombolín. El que vuela (`WALK` con `ya=True`) va también en `_cast`, en el mismo lugar; si no, entra de espaldas o deslizándose.
- **Segundos 0:07 a 0:22:** mirar cuadros sueltos, no solo el guion. En los capítulos 34 y 35 el texto parecía activo y en la imagen estaban parados y sonriendo.

### Aprendido con los shorts y el Tobogán (2/1/2027)
- Invitado que ya está en escena (`WALK(..., ya=True)`): lleva también `_cast` en el mismo lugar; si no, «llega» y empuja a los demás fuera del cuadro.
- Invitado grande en vertical: Toto y Bombolín un paso atrás y más juntos (`_JUNTOS` en `eps_cortos4.py`), y el invitado más al fondo (y = 3).
- Antes de escribir que un invitado camina: mirar que exista `rig_hd/<Nombre>/<orientación>/rig.json`. Sin eso, se desliza.
- En las canciones no actúa la cámara estable: con «saltitos» en un plano cercano, la cámara rebota y corta la boca. Usar plano abierto (`_va30("general")`).

## Cámaras de costado, sombras y mariposas (2/1/2027)
- **Primeros planos desde el costado, solos:** `Mundo._angulos` cambia cada `CER(...)` de frente a la cámara de la derecha o de la izquierda si la cara se ve entera, nadie queda cortado (ni por los pies) y el tamaño es el mismo. Vuelve a la de frente en la frase siguiente, con corte. En los días 34 y 35 pasaron 106 de 246. Para dejar uno de frente: `angulo=False` en ese plano; para apagarlo todo: `BOMBOLIN_ANGULOS=0`. Antes, el 80 % de los planos era la misma vista de frente.
- **Sombras de los pies:** `Painter._put_piso` las apoya por franjas con la profundidad real del piso (antes se cortaban en línea recta).
- **Mariposas:** `vida.mariposa` (tres colores, tamaños y ritmos; a veces planean).
- **El piso contesta a los saltos:** `Painter._caida`, solo; reconoce el salto por la altura. En interiores no sale.
- **Sombra de los invitados:** también con `_put_piso`.

## El lugar vivo, sonidos por material y reacciones (2/1/2027)
Se aplican solos desde el motor; en los capítulos nuevos no hay que pedir nada, salvo lo marcado «a mano».
- **Lava que corre** (`episodios/lava.py`), **viento por capas** (`viento.py`: ráfagas, hojas, ondas en el pasto, plantas que se sacuden al rozarlas; adentro de las casas no hay viento) y **fuego de la chimenea** (`fuego.py`). Mirarlos sin personajes: `python3 herramientas/fondo_vivo.py TEMA VISTA SALIDA.png|.mp4 x0,y0,x1,y1 t1 t2…|desde-hasta`. Apagar: `BOMBOLIN_LAVA=0`, `BOMBOLIN_FUEGO=0`.
- **Cada cosa suena a su material** (`episodios/materiales.py`): cerámica, metal, madera, cartón, tela, vidrio, plástico, piedra, coco, goma, fruta, pelota (patada y piques), caídas en arena/pasto/madera/nieve, arrastres, ruedas, hojas rozadas. Objeto nuevo: agregar cómo empieza su nombre a `MATERIAL`. El lugar también suena: lava, chispas del fuego, goteo del oasis.
- **El cuerpo del que escucha reacciona** (`episodios/reacciones.py`): respingo con golpes, rugidos y caídas; asombro con magia; asco con olores. Solo a quien está quieto, escalonado. En una escena: `dict(mode="sonido", reacciones=False)`.
- **Acciones nuevas**: `respingo`, `asombro`, `asco`, `apoyarse` (contra alguien o algo; primero caminar hasta ahí).
- **A mano, en cada guion**: nadie quieto más de dos frases. Modelo: `episodios/uso_lugar.py` (sentarse, `escondido()` = corre, se esconde detrás de alguien y espía, taparse la cara, reírse, apoyarse). Para ver quién está quieto: `python3 herramientas/quieto.py DIA VOCES CACHE`.

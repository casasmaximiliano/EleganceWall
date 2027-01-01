# Auditoría de guiones (días 24–33) y faltantes para los capítulos del 4, 5, 7 y 8/1

**Método:** se importaron `episodios/eps_24…33_nuevo.py` y se contó la puesta en escena programada (no se miraron cuadros ni se renderizó).
Lo automático (objetos vivos, caras y sonidos automáticos) puede cubrir algo: confirmar en la hoja de control. Referencias `día:escena:frase` (desde 0).

## 1. Cifras (días 24–32; el 33 es casi solo canción)
| Día | Frases | Acciones | Acc/min* | Tipos | Caras | Efectos | Escenarios |
|---|---|---|---|---|---|---|---|
| 24 | 113 | 106 | 10,5 | 18 | 14 | 15 | cocina navidad, pueblo |
| 25 | 119 | 128 | 12,7 | 12 | 10 | 25 | pueblo |
| 26 | 139 | 138 | 12,6 | 18 | 16 | 35 | pueblo, cuarto, cocina |
| 27 | 202 | 187 | 14,2 | 18 | 28 | 73 | cuarto, cocina |
| 28 | 219 | 184 | 13,4 | 16 | 34 | 47 | valle |
| 29 | 192 | 180 | 13,6 | 20 | 57 | 62 | bosque de noche |
| 30 | 181 | 112 | 9,1 | 16 | 44 | 23 | plaza |
| 31 | 318 | 276 | — | 19 | 122 | 62 | 7 temas |
| 32 | 203 | 198 | 16,1 | 16 | 97 | 64 | playa, plaza, valle |

\*Con la duración real; cuenta cada personaje por separado (en pantalla se percibe menos: `revision_01-01.md` midió 4,3 en Tobogán).
- **10 acciones más usadas:** saltar_alto 246, mirar_camara 206, senalar 204, saltitos 183, temblar 133, girar 123, brazos_arriba 117, agacharse 47, balancearse 42, estirarse 39. **Las 7 primeras son el 80 %** de 1 509: los gestos se repiten.
- **Casi sin usar:** abrazar 24, carcajada 16, aplaudir 8, empujar 5, rodar 1, patear 1; `sentarse` 0. Objeto entregado de mano en mano (`da`): 6 veces en 10 capítulos, 0 en los días 30–32.
- **Caras:** sorpresa 185, risa 113, miedo 74, vergüenza 25, triste 19, enojo 6. No hay ninguna otra.
- **Cámaras:** `general` 574 de 1 033 (56 %; la meta escrita es menos de 45 %). **Escenas de puro diálogo:** ninguna detectada.
- **Sonidos:** whoosh 69, boing 36, caja 36, plop 33, suspenso 25, tada 24. Nunca a mano las reacciones `voz_*` ni la biblioteca del 30/12 (automáticos recién desde el día 33).

## 2. Lo dicho que no se ve o se ve pobre
| Frase | Qué se programó | Qué falta |
|---|---|---|
| 25:9:2 «lo saludas con la mano» | mirar_camara | saludar |
| 24:11:3 «dame la patita» · 24:18:3 «levanta la mano» | Abu señala / revisar | dar la mano, levantar mano |
| 25:22:1 «un regalo para ti: ¡una campanita!» | nada | entregar (`da`) + brillo + `campanita` |
| 28:12:1 «¡La agarré!» · 31:5:1 «¡La agarro!» | nada / solo plop | agarrar de verdad |
| 29:2:1 «¡Empujo una piedra!» | nada | `empujar` |
| 30:0:5 «¡No mires abajo!» | nada | mirar abajo + taparse los ojos |
| 27:16:6 «¿A qué huele?» | agacharse | oler (nariz, rayitas de olor) |
| 32:3:2 «una lamidita» · 32:1:3 «estira la lengua» | caminar / risa | lengua y lamer |
| 25:8:1 «Snif» · 27:18:2 «¡Buaaa!» | sin lágrimas | cara de llanto + sonido |
| 26:5:4 «sopla: ¡fuuu!» · 28:18:4 «¡Soplen!» | giro / mirar | `soplar` + rafaga (ya existen desde el 1/1) |
| 31:27:6 «con un abrazo» | Zumbi gira | abrazar |
| 28:31:6 «un beso para Toto» | pose + brillitos | beso (boca, corazón, sonido) |
| 25:17:1 «¡sorbo!» | solo `nam` | beber con vaso; usar `sorbo` |

## 3. Qué falta, de más a menos valor
| # | Qué falta | Dónde se necesita | Veces | Dif. |
|---|---|---|---|---|
| 1 | Cara de llanto/puchero con lágrimas (solo Nino y Rorro lloran) | Reyes tristes sin regalo, camello, mamá sin huevo, Toto afuera | 4/4 cap. | media |
| 2 | Acciones «no» y «sí» con la cabeza | 73 frases que empiezan o incluyen no/sí (24:10:4); camello | muy alta | baja |
| 3 | Acción pensar/duda + cara pensativa | «Tengo una idea» 25:5:0, «A ver…» 26:4:0; pistas del huevo | ~30 | baja-media |
| 4 | Acción saludar (ala, cola, brillo) | 25:9:2, llegada y despedida de Reyes | cada cap. | baja |
| 5 | Dar/recibir visible, también entre invitados (`da` ya existe: usarlo) | regalo de Reyes, huevo a su mamá | 10+ | baja |
| 6 | Tirar/jalar de una soga (con soga dibujada) | 27:26:0 «jalar la cinta»; camello, Toto trabado | camello y gigante | media |
| 7 | Levantar / ayudar a levantarse; tomarse de la mano | tras `caer` (26 caídas); 24:11:3 | alta | media |
| 8 | Reyes Melchor, Gaspar y Baltasar 3D (base Papá Noel), 3 voces, lados y caras | 4/1, 5/1, recopilación del 3/1 | 2–3 cap. | alta |
| 9 | Camello 3D: parado, echado, caminando (como `andar_gigante`), caras, se niega; voz | 5/1 entero, 4/1 | 2 cap. | alta |
| 10 | Toto gigante: `alto_personajes` existe en `mundo.py` y **nunca se usó**; probar ya. Falta crecer de a poco | 8/1 | 1 cap. + shorts | media |
| 11 | Casa de Toto con puerta y ventana (y vista adentro/afuera); trabado en la puerta | 8/1 | 1–2 cap. | media-alta |
| 12 | Gags de tamaño: pisada gigante (huella y temblor), objetos minúsculos al lado, cámara desde abajo | 8/1 (`paso_gigante` existe) | 1 cap. + shorts | media |
| 13 | Escenario desierto con oasis, día y noche con estrella grande | 4/1 y 5/1 | 2 cap. | media-alta |
| 14 | Montar: ir sentado sobre otro y moverse juntos (hay `junto=` y `carrito31`) | camello con carga o jinete | 5/1, paseos | media |
| 15 | Beber y lamer con lengua visible | 32:3:2, camello con sed, 28:11:4 | 15 frases | media |
| 16 | Escuchar (inclinar, orejita, ondas) y oler | 39 frases de escuchar; huevo: crac dentro | alta | baja-media |
| 17 | Mirar arriba/abajo/a algo (cabeza y pupilas con `hacia`) | estrella de Reyes, 30:0:5, 25:17:5 | alta | baja |
| 18 | Usar `sentarse` y sumar «cansado» (cara y jadeo) | camello echado, Reyes cansados | 2+ cap. | baja |
| 19 | Beso (gesto, corazón, sonido) | 28:24:3; mamá y bebé dino | 3–5 | baja |
| 20 | Objetos Reyes: regalo único reconocible, bolsa de Reyes, pasto y cubo de agua, zapatitos en fila, carta (hay `cartas`, `zapato`, `corona38`) | 4/1, 5/1 | 2 cap. | baja |
| 21 | Huevo de dinosaurio perdido en etapas (late, raja, asoma, nace), huellas en camino, manta/nido vacío (hay `egg28`, `huevo31`, lupa) | 7/1; adivinanzas en shorts | 1 cap. + shorts | media |
| 22 | Bebé dino nuevo con caras y mamá dino distinta de Rosaura (o reutilizar Rorro con motivo) | 7/1 | 1–2 | alta |
| 23 | Llevar entre dos (huevo, regalo) sin tapar caras | 4/1, 7/1 | 3–5 | media |
| 24 | Sonidos: llanto, sniff, beso, «mmm» de duda, voz del camello con humor, viento de desierto, puerta trabada/«pop» al salir | puntos 1, 3, 9, 11, 13 | muchas | baja |
| 25 | Poner a mano `voz_risa/asombro/susto/suspiro`, `camello`, `cascabeles`, `cofre`, `papel` | todos; hoy sin uso | cada cap. | baja |
| 26 | Lados y caras tres cuartos de invitados nuevos (avisa «CARA SIN DIBUJO») | Reyes, camello, mamá dino | siempre | media |
| 27 | Más planos cercanos y vistas por escenario nuevo (bajar `general` de 56 %) | todos | siempre | baja |

## 4. Por capítulo: existe / falta
| Capítulo | Ya existe | Falta |
|---|---|---|
| 4/1 Reyes pierden un regalo | regalos, torre, corona38, cofre38, zapato, lupa, huellas, estrella, noche_plaza, cascabeles, camello (sonido) | 1, 3, 5, 8, 13, 17, 20 |
| 5/1 Camello no camina | `empujar`, `carrito31`, `sentarse`, sonido camello | 2, 6, 9, 13, 14, 15, 18 |
| 7/1 Huevo robado | `egg28`, nido y valle, `huevo31`, lupa, sombrero34, Nino, Rosaura, `crac`, `rugido` | 1, 3, 16, 21, 22, 23 |
| 8/1 Toto gigante | `alto_personajes` (sin probar), `paso_gigante`, `crece=` de objetos, `temblor` | 10, 11, 12, 2, 1 |

**Orden sugerido:** 2, 4, 17, 18, 25 (baratos) → 1 y 3 → 8, 9, 13 (antes del 4/1) → 10 con prueba corta → 11 y 21.

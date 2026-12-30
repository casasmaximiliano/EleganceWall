# Efectos de sonido: qué tenemos y qué falta (30/12)

Fuentes: 27 videos estudiados el 28/12 (los sonidos los anotó Gemini, es aproximado) y nuestros capítulos 28, 29, 30 y 32 (cuenta exacta del motor).

## Comparación
- **Sonidos distinguibles por minuto (mediana):** nuevos exitosos 2,7; marcas grandes 3,4; flojos 1,9; nosotros 2,7. **La cantidad no nos separa de los exitosos, y dos flojos tienen más de 5.** No hay prueba de que poner más sonidos dé más vistas.
- **Lo que cambia es que sean específicos:** los otros suenan a lo que se ve (chorro de helado, cáscara que cruje, frenazo, mordisco, balido, pisadas pesadas). Lo nuestro se repite: el mismo «boing» 44 veces en el capítulo 32.

## Nuestros capítulos (cuenta del motor)
| Capítulo | Efectos por minuto | Sin contar el «fiu» de cambio de escena | Mayor tramo sin efectos |
|---|---|---|---|
| 28 T-Rex | 8,8 | 5,0 | 120 s |
| 29 Zumbi | 9,3 | 5,8 | 96 s |
| 30 Tobogán | 5,7 | **1,9** | 102 s |
| 32 T-Rex y helado | 11,9 | 7,5 | 27 s |

- Efectos automáticos: solo caer, saltar alto, girar, dormir, contador, cambio de escena y «¡Uy!». Sin sonido propio: saltitos (44 a 56 por capítulo), caminar, señalar, abrazar, aplaudir, temblar, carcajada, agacharse, rodar.
- Canciones: 113 a 143 s por capítulo con solo 5 a 8 efectos.
- No hay sonido de ambiente (mar, pájaros, grillos, viento).
- El Tobogán no tenía sonido de deslizarse.
- 34 efectos en la biblioteca, una sola versión de cada uno.

## Qué hacer, por orden
1. **Variantes** de los repetidos (boing, fiu, plop, ñam, pasos): 3 o 4 de cada uno, alternadas y con el tono según el tamaño del personaje.
2. **Movimientos sin sonido:** pasitos por personaje, saltitos, aplauso, abrazo, temblor, rodar, deslizarse, frenazo, choque suave, trepar.
3. **Ambiente muy bajito por lugar:** playa, plaza, valle, bosque de noche, casa, lluvia, nieve.
4. **Firma de cada personaje:** Bombolín campanita, Toto resorte y barriga, Lula soplido y brillo, Zumbi zumbido, Abu bastón y caparazón, Rosaura pisadas.
5. **Comida y objetos:** chorro de helado, sorbo, mordisco crocante, pop, globo que se desinfla, columpio, puerta, agua, cáscara.
6. **Reacciones sin palabras** (con las voces de los personajes): risa, susto, «ohhh», llanto suave, alivio, estornudo. En español y propias.
7. **En las canciones:** un efecto a tiempo por acción de la letra, sin tapar la voz.

## Reglas
- Solo lo que se ve; nunca un sonido fuerte de golpe ni que asuste; no tapa la voz; no más de 3 iguales seguidos.
- Efectos propios generados con ElevenLabs; nada copiado de otros canales.
- Medir: ningún tramo de más de 20 s sin efecto en capítulo hablado y ningún archivo usado más de 12 veces. Son metas nuestras, no datos.
- Primero en Reyes; comparar la retención a 0:30 y 1:00. Como cambian más cosas a la vez, no va a probar que fue el sonido.

## Hecho (30/12)
- Efectos, reacciones con voz y ambientes nuevos generados (varias tomas; se eligió la que mejor reconoció un modelo local, `sfx/reconocer.py`).
- `episodios/sonidos.py`: suena solo lo que se ve. Prueba en capítulos viejos (sin volver a publicarlos), sin contar pasos ni cambios de escena: Tobogán de 1,9 a 8,6 por minuto; helado de 7,5 a 12.
- Gemini con varios audios juntos confunde uno con otro: no sirve para controlar efectos sueltos.
- El especial de Año Nuevo tiene 75 sonidos de fuegos (silbido, «pum» y chispas) que se oyen claros; no se tocó.

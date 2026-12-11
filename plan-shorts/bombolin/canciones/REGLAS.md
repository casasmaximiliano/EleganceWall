# Reglas para escribir canciones (desde el 11/12/2026)

El usuario notó que las canciones perdían calidad: las letras no riman y no entretienen.
`revisar_letra.py --todas` lo confirmó: de 15 canciones, solo 4 pasaban 80/100 y apenas.

## Qué fallaba
1. **Estrofas que no riman.** Ejemplo: «Lula pintó un arcoíris de colores / ¡pero Toto pasó corriendo y pum, barro!»
2. **Versos larguísimos y disparejos**, de 13 a 16 sílabas mezclados con versos de 7. La cantante corre, se come palabras o cambia la letra (en «turno» repitió una estrofa entera).
3. **Las estrofas cuentan el episodio** con nombres y detalles («Toto encuentra un zapato debajo de la cama…»). El niño que llega desde Baby Shark o 5 monos no conoce la historia.
4. **Canciones que dan una lección en lugar de proponer un juego.** Los videos de donde llegan los chicos (5 monos, Un elefante se balanceaba, Familia de dedos, Baby Shark) tienen todos una **mecánica**: contar hacia atrás, sumar uno por estrofa, imitar un animal, ir cada vez más rápido o quedarse congelado.
5. **Siempre el mismo sonido.** Las últimas 6 canciones usan el mismo estilo («bouncy happy action song, bright piano, xylophone»).

## Reglas (las controla `revisar_letra.py`, que tiene que dar 80 o más antes de generar)
1. **Mecánica primero.** En `_req.json` va `"mecanica"`, que dice a qué juega el niño mientras canta. Opciones:
   - cuenta regresiva (5, 4, 3…);
   - acumulativa (cada estrofa suma un animal o un gesto);
   - eco o repite conmigo;
   - imitar animales con su sonido;
   - congelados (la música para y todos quietos);
   - cada estribillo más rápido;
   - fuerte y bajito;
   - partes del cuerpo.
2. **Rima consonante o asonante en todas las estrofas**, AABB o ABAB. Los pareados son lo más fácil de aprender.
3. **Versos de 6 a 9 sílabas.** El octosílabo es el verso natural de las canciones infantiles en español («Un elefante se balanceaba»). Nunca más de 12, y dentro de una estrofa la diferencia no pasa de 3.
4. **El estribillo arranca la canción y suena 4 veces, idéntico.** La lección va en un solo verso del estribillo; el resto es juego y sonido.
5. **Un gesto o sonido por verso** para imitar: ¡pum!, ¡fiuuu!, ¡grrr!, ¡plas, plas!
6. **Estrofas sin la historia del episodio.** Como máximo 2 nombres de personajes. La canción tiene que funcionar sola, como video suelto.
7. **Puente de pregunta y respuesta** («¿Cómo hace el león? ¡Grrr! ¿Y la tortuga? ¡Shhh!»).
8. **Variar el género musical** y anotarlo en `positive_global_styles`, con el bpm. Rotar entre ritmos latinos que conoce el público (México, Perú, Colombia, Argentina):
   - cumbia infantil (acordeón, güiro);
   - merengue;
   - rock infantil (guitarra eléctrica suave);
   - marcha;
   - reggae suave;
   - pop con palmas;
   - canción de cuna (solo para dormir).
9. **Lenguaje neutro latinoamericano** (tú, no vos).

## Ejemplo (la idea de «la tortuga» reescrita, nota 97: `_ejemplo/_req.json`)
```
¡Tortuguita, tortuguita,          Si me enojo como un león,
me escondo en mi casita!          ¡grrr!, me ruge el corazón.
Respiro: ¡fuuu, fuuu, fuuu!       Pateo el piso: ¡pum, pum, pum!
¡Ya estoy bien! ¿Y tú?            ¡Soy un volcán que hace buuum!
```

## Pasos para cada canción
1. Escribir `_req.json` con la mecánica, el género, el bpm y la letra.
2. Correr `python3 revisar_letra.py ID` hasta que dé 80 o más.
3. `generar_cancion.py ID musica` (una sola generación).
4. `generar_cancion.py ID stt` y comparar con la letra.
5. `generar_cancion.py ID alinear` y armar las escenas en `cancion.py`.

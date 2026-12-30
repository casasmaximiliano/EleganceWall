# ¿Por qué YouTube no muestra algunos videos? (29/12)

Datos: nuestros 34 videos largos y 940 videos de 31 canales infantiles (30 a 5 000 suscriptores), leídos con la API pública. Ayuda oficial de YouTube leída a través del buscador (la página no abre desde aquí).

## Lo comprobado
- **El canal no está castigado.** Con 68 suscriptores, la mediana es de 993 vistas por video largo; casi todos los canales de menos de 150 suscriptores medidos tienen menos.
- **El 92 % de las vistas llega por «sugeridos».** Si YouTube no hace la prueba grande (15 000 a 35 000 impresiones) el video queda en 10 a 80 vistas. Zumbi: 1 152 impresiones, 5,0 % de clics y retención normal: no fallaron ni la miniatura ni el video.
- **Es común:** en los demás canales, 1 de cada 6 videos queda en menos de la quinta parte de lo habitual. **Pero lo nuestro empeoró:** 0 de 24 por debajo de 200 vistas hasta el 18/12; 4 de 10 entre el 19 y el 28/12.
- **Algunos reviven solos:** cumpleaños 27 → 993, estrella (4/12) 0 → 2 417, ordenar 52 → 496, pelota 74 → 417. Otros no: Ramito 39, estrella chueca 14.
- **No es la hora** (16 a 20 h rinde igual o mejor en los otros canales; YouTube dice que la hora no cambia el resultado a largo plazo), **ni la cantidad de días entre videos, ni publicar un short cerca.** Nuestros 7 videos de la mañana rindieron el doble, pero son pocos y de otra época.
- **12 a 20 min es la duración que mejor rinde** en los otros canales (1,17 veces lo habitual).

## La causa más probable (no demostrada del todo)
**El título no le decía a YouTube de qué trata ni para quién es.**
- Nuestros títulos con «Dibujos animados», «Canciones infantiles»…: 10 videos, mediana 1 461, **ninguno** quedó sin mostrar (mínimo 705).
- Sin esas palabras: 24 videos, mediana 893, **5** por debajo de 250.
- En los otros canales: quedan flojos el 15 % con esas palabras y el 27 % sin ellas. En vistas habituales el resultado es mixto.
- Los videos que explotaron en canales chicos nombran algo que todos conocen (dinosaurios, helado, mi turno, pañal, no puedo dormir), casi nunca un personaje desconocido.
- **Dudas honestas:** 7 de los 10 títulos «con palabras» son de los primeros días del canal, y del 5 al 18/12 hubo títulos sin ellas que sí se mostraron. Así que el título solo no explica por qué empeoró desde el 19/12; puede haber influido la competencia de Navidad. Se cambia porque es gratis y los datos apuntan ahí, no porque esté demostrado.
- Además, el 30 y el 31/12 estaban programados sin etiquetas.

## Temas con más público (videos desde el 20/11, canales de menos de 20 000 suscriptores)
Dinosaurios: 9 de 11 pasan 500 vistas por día. Helado y comida: 7 de 10 (la mediana la sube mucho un solo canal). Rescate: 7 de 11. Compartir y «mi turno»: 1,6 veces lo habitual y ninguno flojo (11 videos).

## Qué se aplicó
Título nuevo y etiquetas en el 30 y el 31/12; regla de títulos cambiada; `preparar_publicacion.py` exige etiquetas.

## Cómo sabremos si funciona
Del 30/12 al 8/1: de los videos largos nuevos, **como mucho 1 de cada 6** debería quedar por debajo de 200 vistas a las 48 h. Si siguen siendo 4 de 10, la causa es otra y se prueba lo siguiente: subir uno a mano desde YouTube Studio y pedir permiso para probar el horario de la mañana.

## Corrección (30/12)
El Tobogán, con la forma vieja de título, pasó de 2 a 2 033 vistas entre las 20:45 y las 23:59 del estreno. **El título no explica por sí solo que un video no se muestre.** Se mantiene la prueba del 30/12 al 8/1, se anota la hora en que arranca cada estreno y no se cambia nada en los videos que ya arrancaron.

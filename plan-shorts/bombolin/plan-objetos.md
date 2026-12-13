# Plan: objetos que se mueven y forman parte del escenario (13/12/2026)

Pedido del usuario: que los objetos se puedan mover, patear, guardar y romper con más realismo. En el día 12
los juguetes desaparecían «por arte de magia» y en el día 17 el jarrón parecía una imagen pegada. La solución
tiene que servir para todos los videos que vengan, sin corregir video por video.

## Por qué pasa hoy
1. **Los objetos aparecen y desaparecen por frase.** En la puesta en escena cada objeto vive «de la frase A
   a la frase B» (`frm`/`hasta`). Por ejemplo, en el día 12 el auto está en el piso hasta la frase 1 y
   aparece en Toto en la frase 2. Nada une las dos cosas: el auto salta de un lado al otro y al llegar al
   baúl se borra.
2. **Cada objeto es una foto suelta.** Se renderiza solo, con una luz genérica y visto siempre desde el
   mismo lado. Después se pega en el escenario. Por eso la luz, la perspectiva y la sombra no coinciden con
   el cuarto. Ese es el caso del jarrón.
3. **Todo se escribe a mano en cada episodio.** No hay ningún control que avise «este objeto se borró sin
   que nadie lo guardara». El mismo error puede volver en cada video.

## Propuestas

### A. Objetos con vida propia (el motor)
Cada objeto se declara una sola vez por episodio, con un nombre, dónde empieza y una lista de lo que le pasa:
```python
OBJ("auto", en=(-1.9, -0.2), alto=0.45, pasa=[
    ("agarra", "TOTO", 2), ("lleva", "baul"), ("guarda", "baul", 3)])
```
El motor calcula dónde está el objeto en cada cuadro:
1. Toto se agacha.
2. El auto sube a sus manos en un arco.
3. Lo sigue mientras camina.
4. En el baúl hace otro arco, entra y queda tapado por el borde, con un «toc».

**Regla: un objeto nunca desaparece.** Sale de la imagen solo si entra en algo, se rompe o sale de cuadro.
El estado pasa de una escena a otra: si el auto quedó en el baúl, en la escena siguiente sigue en el baúl.

Verbos: agarrar, soltar, dar a otro, guardar en, sacar de, llevar, patear, tirar, empujar, rodar, caer,
rebotar, romper, volar con el viento, apilar, colgar y ponerse (gorro o bufanda).

### B. Física de dibujo animado
Los objetos se mueven en coordenadas del mundo 3D (metros del piso más la altura), con:
- gravedad;
- rebote que pierde fuerza;
- rodar girando sobre sí mismo;
- rozamiento hasta frenar;
- choque con las paredes y los muebles (el piso caminable de cada vista);
- un pequeño aplastamiento al pegar en el piso.

Una patada funciona así: la pelota sale justo cuando el pie la toca, rebota 2 o 3 veces y rueda hasta parar.
Como todo está en coordenadas del mundo, sirve igual en todas las vistas y en los clips verticales.

### C. Objetos que pertenecen al escenario (la solución del jarrón)
- **C1. Objeto renderizado desde la misma cámara y con la misma luz de cada vista** (la cámara de `vistas.py`),
  más su mapa de profundidad. Así tiene la luz del cuarto, la perspectiva correcta, su sombra sobre la mesa o
  el piso, y lo que está delante lo tapa como en 3D.
  Costo: un render por objeto y por vista (1 a 3 min), una sola vez, y queda guardado.
- **C2. Objetos que se mueven vistos desde 16 ángulos** (y con la luz de cada escenario). Cuando la pelota
  rueda, gira de verdad. Cuando cambia la cámara, se ve desde el lado que corresponde.
- **C3. Superficies con altura en cada vista** (mesa, repisa, tapa del baúl, cama), para apoyar cosas
  arriba y sacarlas de ahí. Hoy solo existe el piso.

### D. Momentos clave en 3D de verdad (opcional)
Para 1 a 3 momentos fuertes por episodio (el jarrón que cae y se rompe, la torre de bloques que se desarma,
la bola de nieve que rueda), se simula con la física de Blender: cuerpos rígidos y fractura. Se renderiza solo
la capa del objeto, con la cámara de la vista, a 60 fps y con profundidad. Los personajes siguen como están.

En el jarrón, los pedazos vuelan, caen y quedan en el piso. Son los mismos pedazos que después se buscan.

Costo: unos 3 s = 180 cuadros, de 6 a 15 min de render por momento, sin GPU.

### E. Cómo agarran las cosas los personajes
| Personaje | Cómo agarra o lleva |
|---|---|
| Bombolín y Abu | con las manos, con un brazo o con los dos |
| Toto | en la cabeza o empujando con la panza (no tiene brazos) |
| Zumbi | colgando de las patitas |
| Lula | con un remolino de viento |

Para patear hace falta una capa nueva de piernas y pies en el rig de Bombolín y de Toto (hoy el rig tiene
cuerpo, cabeza, brazos, alas y pupilas). El cuadro del contacto es el mismo cuadro en que el objeto empieza
a moverse. Sonidos automáticos: patada, rebote, rodar, «toc» al guardar y crash.

### F. Control automático (lo que evita corregir cada video)
- `auditoria.py` marca **APARECE/DESAPARECE**: un objeto que entra o sale de la imagen sin un verbo que lo
  explique. Cuenta como error, igual que los emojis: tiene que dar 0.
- `revisar_acciones.py` también revisa los verbos de objetos en el texto (guarda, patea, tira, agarra, da,
  rompe, empuja, levanta). Si el texto lo dice, el objeto lo tiene que hacer.
- La hoja de control dibuja el camino de cada objeto.

## Orden propuesto (con una prueba antes de usarlo en un episodio)
| Fase | Qué | Prueba (clip corto, no se publica) | Tiempo |
|---|---|---|---|
| 1 | A + E (agarrar, llevar, guardar) + F | escena de los juguetes al baúl del día 12 | ~1 día |
| 2 | C1 + C3 | el jarrón sobre la mesa del día 17 | ~1 día |
| 3 | B + C2 + piernas (patear) | la patada a la pelota del día 14 | 1–2 días |
| 4 | D (opcional) | el jarrón que se cae y se rompe | ~1 día |

La producción diaria sigue mientras tanto. Cada fase entra en el episodio siguiente apenas se aprueba su prueba.
Costo en dinero: 0 (todo en CPU). Tiempo extra de render por episodio: C1, de 10 a 30 min; D, de 15 a
45 min.

# Especial de Año Nuevo: lo que se dice y todavía NO se ve (28/12, mirado cuadro por cuadro)

| Escena | Se dice | Se ve hoy | Arreglo |
|---|---|---|---|
| Puente | «¡El puente baila!», «¡Un baño de noche!» | Puente quieto; Toto se queda en la orilla, seco | Puente en capa aparte que se dobla y rebota; Toto y Añito suben y bajan con él; Toto cae al arroyo con salpicadura 3D y sale mojado |
| Nido | «¡Hay muchos huevos!», «¡Huevo a la fuga!» | Nido vacío, Añito a la vista | Tres huevos 3D en el nido y Añito metido en un cascarón con patitas |
| Bola de nieve | «¡Cada vez es más grande!», «Toto es un muñeco» | La bola no crece, Toto limpio | Bola que crece al rodar, choque con nube de nieve y Toto cubierto de nieve |
| Fuegos de cada uno | Rosquilla, RORRO, AÑITO | Se ven, pero la rosquilla parece un planeta y los nombres salen tarde y tapados | Aro de frente, nombres grandes, solos y a tiempo |
| Valle | | Lava con borde en escalera; hongos lisos y quemados de blanco | Lava como pieza suave que late; hongos con sombrero, lunares y láminas |
| Todos los lados | | Búho, Pingüino, Copito y Rosaura solo tienen frente | Hacer sus lados si caminan o giran |

Después de esto: mirar TODAS las escenas en la hoja con la misma pregunta («¿se ve lo que se dice?»). El revisor automático dio 0 y no lo detectó.

## Estado (28/12, 19:00 UTC)
Hechos y mirados: puente que rebota (`episodios/puente.py`, capas de `3d/capa_puente.py`; falta la capa de la vista «der»), caída al arroyo, salpicadura, mojado y esponjoso (`episodios/cuerpos.py`), huevos en el nido y huevo con patitas, bola que crece (`crece=(a, b)` en `empuja`), Toto nevado, rosquilla de frente, fuego que cambia de color y nombres a tiempo.
En proceso: volver a dibujar el valle con la lava suave (`volcan`) y los hongos nuevos (`hongo_luz`). Falta mirar «esponjoso» y la hoja completa.

## Revisión de las 394 frases (28/12, 19:10 UTC): lo que todavía NO se ve
| Frase | Se dice | Qué pasaba | Arreglo |
|---|---|---|---|
| 11–15 | «¿Quién apagó la luz?» | la campana flota arriba de Toto | que le tape los ojos |
| 17–18 | «Lo tapo con la manta / ¡Soy yo!» | la manta cae al piso, lejos de Zumbi | cae sobre Zumbi |
| 19–20 | Abu «¡TIC!», Añito «¡TAC!» | ninguno de los dos se ve | plano donde están los dos |
| 33–36 | la zanahoria | diminuta y Bombolín tapa a Toto | plano cercano |
| 45 | «¡TAC!» en el tronco | Bombolín de espaldas tapa todo | correrlo |
| 74 | «¡Sus huellitas van a la plaza!» | no hay huellitas | dibujarlas |
| 93 | Toto baja por el tobogán | no se ve | mirar tiempos |
| 101 | «¡Todos a esconderse!» | nadie se esconde | detrás de algo |
| 106 | Toto come la segunda galleta | tapa a Bombolín | separarlos |
| 113–118 | «Está en el columpio» | Añito parado en el piso | sentado en la hamaca |
| 134–135 | «¡TAC!», «Está en el nido» | nido vacío | que asome del nido |
| 153–157 | «Yo camino por ustedes» | nadie sube a Rosaura | los lleva arriba |
| 162–241 | la nieve | es de DÍA en medio de la noche | nieve de noche |
| 239–240 | «Caí en una almohada» | Toto no cae sobre Lula | cae sobre Lula |
| 266–270 | orejas tapadas, hielo, derretido, mil galletas | no se ven | orejeras, cubo, charco, montaña |
| 319–321 | la cuenta regresiva | no hay números | números grandes en el cielo |
| 369 | «Un arcoíris cada día» | flor roja | arcoíris |
| 376, 378 | habla Lolo | cortado abajo | encuadre |

## Arreglado el 28/12 a la noche (mirado en la hoja)
Campana que tapa los ojos, manta sobre Zumbi, Abu y Añito juntos, huerta con la vista «huerta», tronco sin Bombolín delante, huellitas, Toto bajando el tobogán, arbusto para esconderse, Añito sentado en el columpio y en el nido, nieve de noche, Toto sobre la nube de Lula, orejeras, hielo, charquito, montaña de galletas, números de la cuenta regresiva, deseos (galletas, arcoíris, luna), Lolo entero.
**Pedido del usuario:** Rosaura llevaba a los dos en el lomo y quedaba raro → ahora tira de un carrito (`carrito31`) y ellos van adentro; las patas de Rosaura y las ruedas se mueven de verdad (48 cuadros del paso).
**Hecho (28/12, 18:05):** caminata, ruedas y soga miradas en movimiento; `revisar.py 31` sin choques; miniatura con el motor del capítulo (`episodios/mini31.py`: Añito y Rosaura).
**Falta:** render, control del video terminado, programar jueves 31/12 17:00.

# Tanda 3 de shorts y reels: planificados desde cero (28/12 al 3/1)

Guiones en `episodios/eps_cortos.py`; armado: `redes/corto.py N VOCES CACHE tiempos|hoja|render`. Objetos: `3d/objetos34.py`. Canción nueva: `canciones/quieto`.

**Ritmo (26/12, segundo análisis):** 2 por día. Faltan escribir otros siete para completar la semana.
Estudio y fórmula: `analisis/estudio_shorts_26-12.md`. Un mismo video va a TikTok, Instagram, Facebook y YouTube Shorts.

| N.º | Día propuesto | Formato | Título (YouTube Shorts) | Dura |
|---|---|---|---|---|
| 111 | lun 28/12 (18:00) | ¡Algo anda mal!, cantado (`canciones/paraguas`) | ¡El paraguas de Toto llueve POR DENTRO! ☔ | 23 s |
| 101 | lun 28/12 (12:30) | ¡Algo anda mal! | ¡Se perdió el 7! 🎆 Cuenta regresiva de Año Nuevo | 31 s |
| 102 | mar 29/12 | El truco de Abu | El truco para que no le asusten los fuegos artificiales 🎇 | 26 s |
| 103 | mié 30/12 | Baile-juego | Baila como un dino… ¡y QUIETO! 🦖 Juego para niños | 21 s |
| 104 | jue 31/12 | Adivina | ¿Qué forma tiene? 🎆 Adivina el fuego artificial | 20 s |
| 105 | vie 1/1 | ¡NO quiero! | ¡Toto NO se quiere bañar! 🛁 | 24 s |
| 106 | sáb 2/1 | ¡Algo anda mal! | ¡El zapato de Toto es GIGANTE! 👞 Reyes Magos | 24 s |
| 107 | dom 3/1 | ¿Dónde está? | ¿Dónde está LULA? ☁ Encuéntrala | 22 s |

## Textos (Instagram y TikTok; en Facebook, igual y sin los últimos hashtags)
- **111:** ☔ ¡El paraguas de Toto llueve por DENTRO! Prueba con una hoja, con un sombrero… ¡y con Lula! 😂 ¿Qué usaría tu peque? #cancionesinfantiles #lluvia #dibujosanimados #niños
- **101:** 🎆 ¡Diez, nueve, ocho… SEIS! ¿Y el 7? Tu peque lo va a ver antes que Toto 😂 ¿Con quién cuentan ustedes el 31? #añonuevo #cuentaregresiva #dibujosanimados #niños
- **102:** 🎇 ¿A tu peque le asustan los fuegos artificiales? El truco de Abu: 1) orejas tapadas, 2) abrazo fuerte, 3) gritar ¡PUM! juntos. Guárdalo para el 31 y mándaselo a otra mamá 💛 #añonuevo #fuegosartificiales #miedos #crianza
- **103:** 🦖 Camina, salta, gira… ¡y QUIETO! ¿Quién se movió primero en tu casa? #bailar #juegosparaniños #dinosaurios #cancionesinfantiles
- **104:** 🎆 Toto dice que todo es pizza 🍕 ¿Cuántos adivinó tu peque? #añonuevo #adivinanzas #fuegosartificiales #niños
- **105:** 🛁 Primero no quiere entrar… y después no quiere salir. ¿Te suena? 😂 #horadelbaño #bañarse #mamás #dibujosanimados
- **106:** 👞 Toto dejó un zapato GIGANTE para que entren más regalos. ¿Qué le van a pedir a los Reyes? 👑 #reyesmagos #6deenero #niños #dibujosanimados
- **107:** ☁ ¿Quién encuentra primero a Lula, tu peque o tú? #dondeesta #juegosparaniños #dibujosanimados #niños

## Pendientes de la tanda
- **111 (paraguas) y 101 (el 7):** revisados con hoja de control el 26/12. El pedazo mal cantado (1,66 a 6,15 s) se sacó con `corte` y lo dicen los personajes (`mapa`: qué frase es cantada y cuál hablada).
- **Lo aprendido al encuadrar en vertical:** entran unas 3 unidades de ancho: dos personajes adelante (x de −0,4 a 1,75) y un objeto grande atrás; `todo=True` en `CAM` evita que la cámara se acerque en las frases de todos; el objeto chico va adelante y abajo (y = −2) para no tapar bocas. Los shorts 102 a 107 todavía tienen las posiciones viejas: revisar igual.
- Faltan seis guiones más (112 a 117, turno de las 18:00 de martes a domingo), la mitad cantados.
- Toda canción de short: escucharla con `generar_cancion.py stt` y, si hay duda, con Gemini.

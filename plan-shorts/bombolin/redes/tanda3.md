# Tanda 3 de shorts y reels: planificados desde cero (28/12 al 3/1)

Guiones en `episodios/eps_cortos.py`; armado: `redes/corto.py N VOCES CACHE tiempos|hoja|render`. Objetos: `3d/objetos34.py`. Canción nueva: `canciones/quieto`.

**Estado (27/12): los 14 están terminados y programados en las 4 redes** (números en `memoria/publicacion-redes.md`). 2 por día. Los otros siete (111 a 117): 111 lun, 112 mar, 113 mié, 114 jue y 115 vie a las 18:00; 116 sáb y 117 dom a las 18:00. Los 106 y 107 van a las 10:00; los demás de la primera serie, a las 12:30.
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

## Turno de las 18:00 (escritos el 27/12)
| N.º | Día | Formato | Título | Dura |
|---|---|---|---|---|
| 112 | mar 29/12 | ¡Algo anda mal!, cantado (`canciones/helado`) | ¡El helado de Toto se DERRITE! 🍦 ¡Rápido! | 21 s |
| 113 | mié 30/12 | ¿Quién es? | ¿Quién RONCA tan fuerte? 😴 Encuéntralo | 24 s |
| 114 | jue 31/12 | Cantado (`canciones/anonuevo`), en bucle: del «10» de fuego vuelve al «10» del comienzo (`3d/short_anio.py` + `redes/short_anio_post.py`) | ¡10, 9, 8… Feliz AÑO NUEVO! 🎆 Canción para niños | 16 s |
| 115 | vie 1/1 | El truco de Abu | El truco para lavarse los dientes SIN pelear 🪥 | 24 s |
| 116 | sáb 2/1 | Baile-juego (`canciones/arriba`) | ¡Arriba, abajo, rápido y LENTO! 🕺 Juego para bailar | 21 s |
| 117 | dom 3/1 | ¡Algo anda mal! | ¡La carta de Toto es LARGUÍSIMA! 📜 Reyes Magos | 21 s |

- **112:** 🍦 ¡Se derrite el helado de Toto! ¿Soplar? ¿Con las alas de Zumbi? ¡Mira dónde cae! 😂 ¿De qué sabor lo quiere tu peque? #helado #cancionesinfantiles #dibujosanimados #niños
- **113:** 😴 Alguien ronca MUY fuerte… ¿Tu peque lo encontró antes que Toto? ¿Quién ronca así en tu casa? 😂 #dondeesta #juegosparaniños #dibujosanimados #niños
- **114:** 🎆 ¡Diez, nueve, ocho…! La canción para contar juntos esta noche. ¡Feliz Año Nuevo, familia! 💛 #añonuevo #cuentaregresiva #cancionesinfantiles #niños
- **115:** 🪥 ¿No se quiere lavar los dientes? El truco de Abu: 1) boca de león, 2) boca de cocodrilo, 3) agua y a escupir. Pruébalo hoy y mándaselo a otra mamá 💛 #lavarselosdientes #crianza #mamás #dibujosanimados
- **116:** 🕺 ¡Arriba, abajo, rápido… y leeento! ¿Quién se durmió primero? 😂 #bailar #juegosparaniños #cancionesinfantiles #niños
- **117:** 📜 Toto quiere una pelota… ¡y otra, y otra, y otra! ¿Qué le va a pedir tu peque a los Reyes? 👑 #reyesmagos #6deenero #dibujosanimados #niños

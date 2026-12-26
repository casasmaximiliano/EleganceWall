# Lecciones (leé solo tu sección; sumá una línea cuando algo te haga perder tiempo)

## Escenas
- Parpadeo de superficies: dos caras en el mismo plano. Pasó en el panel del técnico, las ruedas, la freidora y los lavarropas. Separar 0,02 o más.
- Un poste o soporte tapaba un precio: mandarlo detrás del cartel (z negativa).
- Aperturas con un plano vacío y lento no enganchan: pasar `p.rapida`.
- `bush.glb` se ve roto: usar macetas. `mini_female_a` lleva un arma: no usar.
- three r160 no tiene `scene.environmentIntensity`: el motor ya lo compensa de noche.

## Montaje y gráficos
- Con `"palabra"` el tiempo es proporcional al texto y puede adelantarse hasta 1 s: el monto no tiene que salir antes de que se diga. `palabra` no admite `mas`; usar `en` + `mas` (función `tarde()` de `ep02_plan_n2.py`).
- `producir.sh` regenera el plan desde `guiones/gen/`: no correrlo sobre episodios ya publicados (EP01 y EP02), cambia unos tiempos del plan.
- Zócalo con nombre y subtítulo a la vez: poner el zócalo en y = 690.
- Mover un globo puede hacerlo chocar con el recibo: mirar el cuadro después de cada cambio.
- Los globos miden su ancho en el cuadro anterior: quien renderice el HUD salteando cuadros tiene que precalentar unos cuadros (ya está en `render_episodio.js`).
- `alinear_ep.py`: si se acaba el cupo de Gemini, reparte las líneas a ciegas y las corta mal (EP03: 26 líneas). Un `sim` bajo en líneas seguidas es la señal: verificar con pocketsphinx antes de armar el plan. No correrlo de nuevo entero sobre un episodio ya corregido.
- Gemini TTS lee en voz alta las instrucciones de estilo: mandar solo el texto.
- `alinear_ep.py` ahora frena si no puede transcribir. Las tandas de personajes se cortan solo por duración: revisar las líneas de varias frases (EP04: Hal quedó partido mal). Control final: transcribir cada .wav de línea entero.

## Render
- Si todas las tomas dan tiempo agotado, falta three.js: `herramientas/preparar.sh`.
- Las tareas en segundo plano se cortan a las 2 h; los "browser has been closed" del final son por ese corte. Repetir el mismo comando.
- La oclusión ambiental era el 70% del costo. En `media` va a media resolución: 2,1 veces más rápido y sin diferencia visible (similitud 99,2%).
- `shorts/render.js` vuelve a armar los Shorts que recibe aunque estén listos: pasar solo los que faltan.

## Control de calidad
- `qa_video.py` da muchos falsos RECHAZADO (lluvia, monedas, sellos, gestos). Mirar cuadros seguidos antes de decidir; una vez sí era un defecto real.

## Publicación
- Metricool no tiene campo de video relacionado: lo pone Maxi.
- Si la sesión se reinicia a mitad de una programación, consultar `getScheduledPosts` antes de repetir.
- No insistir con la API interna de YouTube (youtubei).

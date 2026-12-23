# Cómo se arma un episodio (contrato para tomas y plan)

Pipeline:
1. Voz: `voz/voces_ep.py` + `voz/alinear_ep.py` generan `voz/EP/lineas.json`, con una entrada por línea del guion: `{sec, n, quien, texto, wav, dur}`. La clave de cada línea es `sSS_lLL`; la sección 0 es el COLD OPEN, la 1 THE PREMISE, la 2 LEVEL 1, y así.
2. Plan: los archivos `guiones/EP_plan_*.json` se fusionan. Ver el docstring de `episodio.py`, que tiene el formato completo y los ejemplos de `guiones/ep01_plan_n0.json`. Cada archivo cubre solo sus secciones.
3. Línea de tiempo: `python3 episodio.py ep01 [--audio]` genera `out/ep01/{timeline,edl}.json` y `hud_datos.js`, y la mezcla si se pasa `--audio`.
4. Todo junto: `herramientas/producir.sh epNN`. Solo render: `node render_episodio.js ep01 media 4` corre a 24 fps y se reanuda solo.
5. QA: `qa/qa_video.py` (ver `qa/README.md`).

## Tomas 3D
- Cada toma es una función de `TOMAS` en un módulo `escenas/ep01_nX.js`: `export const TOMAS = {n1_cocina: async (M, p) => ({camara(t) {...}})}`. `escenas/ep01.js` las junta con las del piloto (`A`…`L`, en `escenas/ep01_piloto.js`).
- `p.dur` es la duración de la toma en el video. La cámara recorre su movimiento en función de `t / p.dur`, nunca con duraciones fijas. `p` también trae los parámetros que puso el plan, por ejemplo `{"k": "n2_calle", "p": {"clima": "lluvia"}}`.
- Cada toma se renderiza en una página nueva y empieza en `t = 0`. Tiene que ser **determinista**: nada de `Math.random` sin semilla (usar `rnd(seed)` de `lib/kit.js`) ni `Date`.
- Prueba rápida: `node foto.js "ep01&q=borrador&toma=n1_cocina&dur=6" out/prueba/n1_cocina 0,3,5.9`, y mirar las imágenes. Pruebas finales con `q=alta`. El costo es de unos 2–3 s por cuadro, así que no conviene hacer escenas carísimas: preferí sets compactos.
- Bloques disponibles:
  - sets: `lib/sets_comida.js` (`setHeladeria` verano o invierno, `techo:false` para cortes) y `lib/sets_servicios.js`;
  - calle: `lib/calle.js` y `lib/locales.js`, con macetas en vez de `bush`, que se ve roto;
  - personajes: `lib/tu.js` (`tu`, `extra`, `ELENCO`, `LOOKS`);
  - utilería: `lib/props.js` (registradora, posnet, laptop, calculadora, monedas, papel/factura, cajas, reloj, calendario de pared…);
  - luces: `lib/luces.js` (manana, mediodia, atardecer, noche, invierno, lluvia, interior, interiorNoche, interiorFrio) y `encenderNoche`;
  - partículas: `lib/particulas.js` (nieve, lluvia);
  - modelos CC0 en `modelos/` (`catalogo.html` sirve para verlos).
- Las caras dibujadas (expresiones) están en `escenas/mini_comun.js` → `caraDibujada()`. Sirven para primeros planos con emoción.
- Ejemplos de tomas con caída de piezas, local vacío y cámaras: `escenas/ep01_piloto.js` (`armarCaida`, `calleBase`, `forRent`).

## Reglas de dirección (de la investigación de la competencia)
- Hay un cambio visual cada 3–4 s, con un corte o un movimiento claro de cámara. Ningún plano queda quieto más de 2 s.
- Cada monto que dice la voz aparece en pantalla: subtítulo corto con el monto en oro (`sub`), callout, recibo o caja. **Va sincronizado con la palabra:** `"palabra": "seven thousand"` usa el texto real de la línea.
- La caja (`caja`) se actualiza cada vez que cambia el saldo según `guiones/ep01_numeros.py`. Corré ese script y usá sus números exactos.
- Los costos ocultos #1, #2 y #3 se anuncian con `ocultos`, y cuando llega cada uno se destapa con un evento físico en 3D (humo, lluvia, nieve) más `stinger_costo` en SFX.
- Cada nivel abre con una tarjeta: en `secciones.<i>.antes`, `{"dur": 2.4, "toma": ..., "hud": [{"c": "nivel", "n": N, "icon": ..., "sub": {"en": "THE SETUP", "es": "..."}, "of": 7}], "sfx": [{"s": "whoosh"}, {"s": "stinger_nivel", "mas": 0.1}]}`. Cada sección elige su música (`musica/README.md`).
- El HUD nunca tapa caras. Los subtítulos van abajo (y = 930), así que en primeros planos la cara va en el tercio superior. Los callouts con `at: {x, y}` en píxeles de 1920×1080 apuntan a un objeto real del cuadro, y eso se verifica con una foto.
- Las líneas de personajes (`quien` distinto de NARRADOR) muestran a ese personaje hablando en cámara: `extra()` con la animación `interact-*` o `emote-*` y la etiqueta `etiqueta` en modo `lower` con su nombre.
- SFX disponibles: ka_ching, drain, pop, impresora, whoosh, click_luz, golpe_grave, tic_tac, ding, sello, monedas, puerta_campanita, más `stinger_nivel` y `stinger_costo` de `musica/`.

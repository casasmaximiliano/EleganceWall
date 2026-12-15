# QA de videos · canal 3D ("You Open a Business")

Regla del canal: **ningún video se entrega ni se programa sin pasar por este QA** y sin una revisión del agente que mire las hojas.

## Correr

Desde `canal3d/`:

```bash
python3 qa/qa_video.py out/piloto/piloto_ep01_en.mp4 \
  --edl escenas/ep01_piloto_hud.js \
  --voz-inicios voz/piloto_tiempos.json \
  --voz voz/piloto.wav --voz-offset 0.3 \
  --hud-dir out/piloto/hud_en
```

Para otro episodio se cambian las rutas: el video final, el módulo HUD del episodio (tiene que exportar `DUR` y `EDL`), el json de tiempos de la voz (`{"inicio": [...], "frases": [...]}`, en segundos relativos a la pista de voz), la pista de voz sola y dónde arranca la voz en el video. Si no se pasa `--voz-offset`, se mide por correlación (y el informe muestra igual lo medido, sirve para ver si la voz quedó corrida).

Opciones:

| Opción | Para qué |
|---|---|
| `--hud-dir` | PNG del HUD (`00000.png`…). Separa los saltos del HUD de los del 3D y mide cuánto tapa el HUD cada toma. Muy recomendable. |
| `--tol 0.4` | Tolerancia (s) entre monto en pantalla y monto dicho. |
| `--cada 1.5` · `--por-hoja 12` | Muestreo y tamaño de las hojas de contacto (además, 2 cuadros después de cada corte y los cuadros sospechosos). |
| `--max-gemini 6` | Tope de pedidos a gemini-3.8-flash (≈20 por día en total). Si falla o se acaba, usa flash-lite. |
| `--sin-gemini` | Sin red: usa solo lo que ya está en la cache. |
| `--out` | Carpeta de salida (por defecto `out/qa/<nombre del video>/`). |

Tarda ~1 min de CPU (ffmpeg con 2 hilos, corre con `nice`) más lo que tarde Gemini. Las respuestas de Gemini quedan en `cache_gemini.json`: volver a correr no gasta cuota salvo que cambien las imágenes o el audio.

## Qué revisa

1. **Técnico**: duración, resolución, fps, códec, audio, loudness integrado (−14 LUFS ±1), true peak (≤ −1 dBTP), clipping, clicks, cuadros negros, congelados ≥ 1 s (los quietos de 0,4–1 s salen como info), silencios > 1,5 s.
2. **Flicker y pops** (a 320x180 en gris): diferencia cuadro a cuadro y luminancia; marca saltos fuera de los cortes del EDL (±1 cuadro), cuadros sueltos distintos de sus dos vecinos (flicker), parpadeos de luz y bloques que aparecen/desaparecen de golpe. Con `--hud-dir` dice si el cambio viene del HUD o del 3D. Para los del 3D guarda `detalle_NNNNN.jpg` (cuadro anterior, sospechoso, siguiente + recorte a resolución completa). Gráfico: `diferencias.png`. Ojo: las piezas que caen a propósito, los emotes rápidos y los objetos que entran por el borde también saltan: hay que mirarlos.
3. **Sincronía**: dónde está la voz dentro de la mezcla (correlación) y si deriva frase a frase; inicio real de cada frase vs. el esperado; relación voz/fondo por frase; cuándo se dice cada monto (tramos de habla de la pista de voz + transcripción de cada tramo con gemini flash-lite) vs. cuándo aparece en el HUD (subtítulos, resaltado karaoke, caja, recibo, callouts, gancho, nivel); subtítulos vs. la frase que suena. Los montos se leen del módulo HUD: `$1,234` en textos y `value`/`amount`/`keys` en los componentes. El karaoke se calcula igual que `subtitulos()` de `lib/hud.js` (si cambia ese reparto, actualizar `leer_edl`).
4. **Visual**: hojas de contacto `hoja_NN.jpg` (etiqueta arriba de cada cuadro: número, tiempo, toma) mandadas a Gemini con una lista de defectos a buscar. **Gemini solo asiste**: el agente tiene que abrir las hojas y los detalles y decidir.
5. **Veredicto**: el script calcula uno automático. El definitivo lo escribe el agente en `out/qa/<nombre>/revision.json` y se vuelve a correr el script (con `--sin-gemini` alcanza) para que entre al informe:

```json
{
  "veredicto": "APROBADO | APROBADO CON OBSERVACIONES | RECHAZADO",
  "resumen": "dos o tres líneas",
  "arreglos": [{"prioridad": "1 alta", "t": "0:29.4", "toma": "I", "problema": "...", "arreglo": "..."}],
  "notas_visuales": ["lo que se vio en las hojas"]
}
```

## Salida

`out/qa/<nombre>/informe.md` (en castellano, con el veredicto arriba), `diferencias.png`, `hoja_*.jpg`, `detalle_*.jpg`, `datos.json` (todo lo medido) y `cache_gemini.json`.

## Criterio

- **RECHAZADO**: flicker o pops reales en el 3D, clipping, voz corrida, montos o subtítulos que no van con lo que se dice, HUD tapando caras, algo que arruine el video.
- **APROBADO CON OBSERVACIONES**: cosas menores (loudness al borde, un encuadre flojo, un quieto largo) que no frenan la publicación.
- **APROBADO**: nada para arreglar.

# Marca y miniaturas: You Open a Business (@youopenabusiness)

Todo se genera con código: escenas 3D de `canal3d/` (Playwright + SwiftShader, igual que `foto.js`) y una capa HTML para el texto.
Se corre desde `canal3d/`. Usa una sola página de navegador a la vez.

```bash
node marca/miniatura.js todo      # avatar + banner + todas las miniaturas de EP (~30 s)
node marca/miniatura.js ep01      # solo EP01 (A y B) + comparacion.jpg
node marca/miniatura.js avatar    # avatar.png (3D) + avatar_flat.png
node marca/miniatura.js banner    # banner.png
node marca/miniatura.js componer ep01                 # vuelve a armar el texto sin re-renderizar el 3D
node marca/miniatura.js 3d "mini_heladeria?toma=A&x=1.4" 960 540 .5 /tmp/x.png media   # solo el 3D, para encuadrar
# --q=media: borrador rápido sin tilt-shift. Por defecto se usa 'alta' (AO + tilt-shift).
```

## Archivos

| Archivo | Qué es |
|---|---|
| `avatar.png` | Avatar 800×800, render 3D: TÚ feliz delante de un localcito con moneda `$` en el techo, base-diorama, fondo azul de marca. |
| `avatar_flat.png` | Respaldo gráfico plano (SVG): local con toldo rayado y moneda `$`. Se lee mejor a 32–48 px (favicon, redes). |
| `banner.png` | Banner 2560×1440: cuadra-diorama (lavandería, heladería · cartel del canal · café, lavadero de autos; food truck en la punta). |
| `ep01_mini_A.png`, `ep01_mini_B.png` | Miniaturas 1280×720 de EP01 para Probar y comparar. |
| `comparacion.jpg` | Hoja de control: las nuestras a 168×94 mezcladas en un feed con la competencia + la hoja de referencia. |
| `miniatura.js` | Renderer (CLI y módulo) y configuración de episodios (`EP`). |
| `miniatura.html` · `banner.html` · `avatar.html` · `comparacion.html` | Plantillas de composición (texto, viñeta, flechas, sellos). |
| `render/` | Renders 3D intermedios y hojas de control (`banner_guias.jpg`, `avatar_prueba.png`). No se versiona. |
| `ref/refs.jpg` | Hoja de miniaturas de la competencia (material de investigación). No se versiona. |
| `../escenas/mini_comun.js` | Base de las escenas de marca: tamaño por URL, `camaraMini` (tilt-shift), `caraDibujada`, `enMano`. |
| `../escenas/mini_heladeria.js` | Escena de miniaturas de EP01 (`?toma=A` verano, `?toma=B` invierno). |
| `../escenas/marca_avatar.js`, `../escenas/marca_banner.js` | Escenas del avatar y del banner. |
| `../escenas/mini_caras.js` | Hoja de prueba de las 5 caras. |

## Especificaciones

- **Avatar:** 800×800 PNG, YouTube lo recorta en círculo. Todo lo importante está en el círculo central. Revisar `render/avatar_prueba.png` (160/98/48/32 px, sobre claro y oscuro).
- **Banner:** 2560×1440 PNG, menos de 6 MB. Zona segura de 1546×423 centrada (x 507–2053, y 508–931): ahí van el cartel del canal y al menos una tienda de cada lado. En escritorio se ve la franja de 2560×423. La TV muestra todo. Las guías están en `render/banner_guias.jpg`.
- **Miniatura:** 1280×720 PNG, menos de 2 MB (hoy pesan ~1 MB). El 3D se renderiza a 1920×1080 y se reduce, lo que suaviza los bordes.
- **Paleta:** crema `#FFF6EF`, tinta `#1F2433`, verde `#2FAE74`, rojo `#E4513F`, oro `#F5B83D`, azul `#5AA9E6` (avatar `#4A9FE3`).
- **Tipografías:** Fredoka 700 (nombre y números) y Nunito 900 (palabras), las dos en `../lib/fonts` con licencia OFL.
- **Lockup del nombre:** "You" en una píldora oro con borde tinta, inclinada −3°, seguida de "Open a Business" en tinta. Lema: "You open it. We show you **every dollar.**" (con "every dollar." en verde).

## Fórmula de miniatura (una llamada por variante)

Lo que gana en el nicho es **un número grande + un personaje con emoción clara + el frente del negocio + como mucho 3 palabras**. Tiene que leerse a 168×94.

1. **Escena 3D** `escenas/mini_<negocio>.js` con 2 tomas (`?toma=A|B`). Se copia `mini_heladeria.js` y se cambia el set:
   - Local al fondo (z ≈ −6) y TÚ adelante, a unos 3 m de la cámara. Así la relación de distancias ronda 3 y entran el personaje grande y el local entero con su cartel.
   - `camaraMini(M, {pos, mira, foco, fov: 38, apertura: .0017})`: tilt-shift de diorama, con el foco en TÚ.
   - `caraDibujada(M, yo, 'feliz'|'wow'|'triste'|'shock'|'canchera')`: la cara del modelo es fija y esta le da emoción legible.
   - `enMano(M, yo, g => …)`: el objeto del rubro en el puño (cucurucho, taza, manguera…). Va mejor con el clip `holding-right`.
   - El cielo saturado se pone a mano (`M.skyU`) y el lado del texto (arriba a la izquierda) se deja limpio.
   - A = el sueño (verano, fila, billetes, cara feliz). B = el golpe (invierno o noche, local apagado, cara triste o shock).
2. **Variante en `EP`** (`miniatura.js`):

```js
ep02: {titulo: 'POV: You Open a Laundromat With $250,000', variantes: [
  {out: 'ep02_mini_A.png', escena: 'mini_lavanderia?toma=A', t: .5, numero: '$250,000', color: 'oro', palabras: 'WORTH IT?', palabrasChip: true, lado: 'izq'},
  {out: 'ep02_mini_B.png', escena: 'mini_lavanderia?toma=B', t: .2, sobre: 'ONLY', numero: '$9/HOUR', color: 'rojo', lado: 'izq', titulo: 'POV: …título B…'},
]},
```
   y `node marca/miniatura.js ep02`. Como módulo: `require('./marca/miniatura.js').miniatura({...})`.

| Parámetro | Uso |
|---|---|
| `escena` | `'mini_<negocio>?toma=A'`, más ajustes de encuadre por URL (`x,z,ry` de TÚ · `cx,cy,cz` cámara · `mx,my` mira · `fov` · `ap` apertura · `emo` clip · `cara`) |
| `t` | Cuadro del clip de animación (los clips de los mini duran 0,17 a 0,67 s) |
| `numero` | El número grande. Es el mismo monto del título, y si no, el dato del gancho (`'$60,000'`, `'5 MONTHS'`, `'−$3,200'`). Se ajusta solo a `numMaxW` (700 px) |
| `color` | `oro` (por defecto, plata invertida), `rojo` (pérdida o costo), `verde` (ganancia), `blanco` |
| `sobre` | Una palabra en píldora roja arriba del número (`ONLY`, `EVERY`) |
| `palabras`, `palabrasChip` | Línea de abajo, en blanco con borde, o en chip rojo si `palabrasChip: true` |
| `lado` | `izq` o `der`: dónde va el bloque de texto (el personaje va del otro lado) |
| `flecha` | `{x, y, rot, largo, curva}` en px de 1280×720: flecha roja curva con borde tinta |
| `sello` | `{texto, x, y, rot, color: 'rojo'|'oro'}`: sello tipo "CLOSED" o "SOLD" |
| `vineta`, `rot`, `rotPal`, `numTam`, `bloqueTop` | Ajustes finos (opacidad de la viñeta, inclinación, tamaño, posición) |
| `render: false` | Reusa `render/<nombre>_3d.png` y solo recompone el texto |

**Control antes de subir:** abrir `comparacion.jpg` y comprobar que a 168×94 se leen el número, la cara y el rubro. Contar las palabras: el número más 3 palabras como máximo. A y B tienen que contar historias distintas (sueño contra golpe), no ser la misma imagen con otro texto.

## Notas
- La cara dibujada se calibró para los `mini_*` de Kenney: el parche de piel usa el mismo material y el UV de la piel del modelo, así que sirve para cualquier tono de piel del elenco.
- `mini_heladeria.js` mueve el local más atrás que `heladeria_calle.js` y le baja la luz a la vidriera (en blanco se quemaba). En la toma B el local queda apagado.
- Los textos de la miniatura y del banner están en inglés (idioma principal del canal). Para la pista en español se puede volver a componer con otros `numero`/`palabras` y `render: false`.

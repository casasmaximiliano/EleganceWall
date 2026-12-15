# HUD: gráficos en pantalla de "You Open a Business"

Capa HTML/CSS (`lib/hud.js` + `lib/hud.css`) puesta encima del canvas WebGL de 1920×1080, dentro de la misma página: el `page.screenshot` de `foto.js` y `clip.js` la captura sin pasos extra.
Todo es **determinista**: cada componente arma su DOM una sola vez y `hud.update(t)` recalcula estilos y textos a partir de `t`. No hay CSS transitions/animations (el CSS las anula), ni `Date` ni `Math.random`.

- Fuentes locales (OFL, en `lib/fonts/`): **Fredoka** (números y títulos, redondeada) y **Nunito** 700/800/900 (etiquetas). Los montos del recibo usan **JetBrains Mono**, que viene instalada en el sistema.
- Íconos: `lib/hud_iconos.js`, un subconjunto de Lucide (licencia ISC). Nombres: `cone store house key staff you power supplies cash coins wallet calendar sun snow leaf flower rain clock up down ads repair truck percent flag star question piggy receipt income cart fridge milk bank build business arrow fire scale crown sparkles party cold trophy alert check x tax loan heart map`.
- Paleta (`COL`): crema `#FFF6EF`, tinta `#1F2433`, verde `#2FAE74`, rojo `#E4513F`, oro `#F5B83D`, azul `#5AA9E6`.

## Cómo se engancha

```js
// escenas/mi_escena.js
import {crearHud, COL} from '../lib/hud.js';
export default async function (M) {
  // ... armar la escena 3D ...
  const hud = await crearHud();                 // carga CSS y fuentes antes de que plano.html marque listo
  hud.caja({t0: 1, keys: [{t: 1, v: 18000}, {t: 4, v: 15600}]});
  return {dur: 10, camara(t) { /* ... */ }, hud};   // plano.html llama esc.hud?.update(t) después de M.render(t)
}
```
Los componentes se dibujan en el orden en que se crean: el último queda arriba. Conviene crear al final los que tapan toda la pantalla (`nivel`, `gancho`).

## Idioma

`?lang=en|es`, inglés por defecto: `node foto.js "hud_demo&q=media&lang=es" out/x 4`. Todo texto pasa por `tr()`:
- `'level'`, o cualquier otra clave de `DIC`: se traduce. Un string que no es clave se muestra tal cual (sirve para números como `'$18,000'`).
- `{en: 'Would you open it?', es: '¿La abrirías?'}`: texto libre en los dos idiomas.
- `tr('months', 6)`: plural (`MONTH`/`MONTHS`, `MES`/`MESES`).

Para sumar palabras se extiende `DIC` en `lib/hud.js` o se pasan objetos `{en, es}`. Los montos se escriben igual en los dos idiomas (`$18,000`, con signo menos U+2212).

## Ayudantes exportados
`money(v, {sign, dec, short})` · `env(t,t0,t1,din,dout)` · `k01` · `lerp` · `E` (curvas: outCubic, outBack, inOutCubic, outQuint, outElastic…) · `pulse` · `shake` · `animVal(keys,t)` · `icon(name,size)` · `chip(name,{size,bg,fg})` · `proyectar(vec3, cam)` · `tr` · `setLang` · `DIC` · `COL`.
En el objeto hud: `hud.proyectar(vec3, cam)` devuelve `{x, y, visible}`. `hud.ancla3d(vec3, cam, {x,y}?)` devuelve una función `t→{x,y,visible}` que se puede pasar como `at` para que un callout o una etiqueta sigan un objeto 3D. Con `hud.add(t => …)` se registra un componente propio.

Cada componente tiene nombre en español y alias en inglés: recibo/receipt, nivel/level, caja/cash, callout, barras/bars, linea/line, calendario/calendar, subtitulos/captions, pregunta/endCard, gancho/hook, etiqueta/label. Las posiciones están en px de la pantalla de 1920×1080.

### 1. Recibo (sello del canal)
```js
hud.recibo({t0: 6, t1: 16, icon: 'cone', no: '0001', max: 6, width: 560,
  lines: [{t: 6.6, icon: 'key', label: 'rent', amount: -2400}, {t: 13.6, icon: 'cone', label: 'sales', amount: 840}],
  states: [{t: 6, mode: 'big', x: 1560, y: 110}, {t: 11.2, mode: 'small'}]});
```
El papel entra rotando desde abajo y tiene bordes en zig-zag y código de barras. Cada línea se "imprime" así: la fila crece, el monto aparece carácter por carácter, hay un resaltado dorado y el papel da un tironcito. El TOTAL acumula con count-up y late cuando cambia. `label` es opcional (usar solo íconos es lo más bilingüe). `states` mueve el recibo entre `big` (centrado; `x` es el centro y `y` el borde superior) y `small` (esquina superior derecha, escala .55) con 0,8 s de transición. Cuando hay más de `max` líneas, las más viejas se pliegan. Para "actualizar entre niveles" se suman `lines` con `t` posterior, o se crea otro recibo por nivel.

### 2. Tarjeta de nivel
```js
hud.nivel({t0: 3, dur: 2.2, n: 1, icon: 'store', sub: '$18,000', of: 5, color: COL.oro});
```
Barrido diagonal (franja de color y panel tinta) a pantalla completa, "LEVEL" con número gigante e ícono, subtítulo, puntitos de progreso `n/of` y salida con barrido hacia la derecha.

### 3. Caja / saldo
```js
hud.caja({t0: 5.4, t1: 28, x: 48, y: 40, keys: [{t: 5.4, v: 18000}, {t: 7.05, v: 15600}], ref: 18000});
```
El saldo hace count-up de 0,9 s en cada key. La píldora se pone roja cuando el saldo es negativo. La barra se llena según |v|/ref. Por cada cambio sale un globito `+$840`/`−$2,400` que sube y se desvanece, y la píldora tiembla en las bajas.

### 4. Callout sobre un objeto 3D
```js
hud.callout({t0: 12, t1: 15.8, at: hud.ancla3d(new THREE.Vector3(-1.4, 1.6, .4), M.cam), dx: -230, dy: -170,
  icon: 'cone', value: 840, unit: 'perDay'});      // o text: 'x2' / {en, es} en lugar de value
```
Tiene un punto con onda, una línea que se dibuja y un globo que hace pop con count-up. Con `dx < 0` el globo queda a la izquierda. `at` también acepta un `{x, y}` fijo.

### 5. Gráficos
```js
hud.barras({t0: 16.3, t1: 20.2, items: [{v: 25200, icon: 'sun', color: COL.oro}, {v: 6300, icon: 'snow', color: COL.azul}], icon: 'cone', badge: '−75%'});
hud.linea({t0: 23.4, t1: 28.3, data: [/* 12 valores */], start: 6, letters: true, draw: [24, 27.2],
  marks: [{m: 7, icon: 'snow', color: COL.azul}], total: true});
```
- `barras`: las barras crecen escalonadas con el valor en count-up y un ícono abajo. `badge` hace pop al final.
- `linea`: la línea se dibuja durante `draw` y el área queda verde arriba de 0 y roja abajo. La cabeza lleva una etiqueta con el valor del mes. Los meses van como números 1–12, o como letras del diccionario con `letters: true` (`start` es el mes inicial). `total` muestra la suma acumulada hasta la cabeza.

### 6. Calendario / salto de tiempo
```js
hud.calendario({t0: 20.5, dur: 2.6, n: 6, unit: 'months', from: 'sun', to: 'snow'});   // unit: hours|days|weeks|months|years
```
Oscurece el fondo y muestra una hoja de calendario con "+N" que pasa páginas, más "MONTHS / LATER" del diccionario. El disco de estación gira de `from` a `to` (sun, snow, leaf, flower, rain). Con `unit: 'hours'` usa el ícono de reloj.

### 7. Subtítulos palabra por palabra (opcionales)
```js
hud.subtitulos({y: 930, cues: [{t0: 6, t1: 8.4, text: {en: 'First, the rent…', es: 'Primero, el alquiler…'}}]});
```
Texto blanco con contorno tinta y la palabra activa en oro con un pop. El tiempo de cada palabra es proporcional a su largo. Si se usan los CC de YouTube, alcanza con no crearlos.

### 8. Pregunta final / end card
```js
hud.pregunta({t0: 28.5, amount: 18000, icon: 'cone', q: 'wouldYou', options: [{icon: 'check', color: COL.verde}, {icon: 'x', color: COL.rojo}]});
```
Monto grande en count-up, pregunta del diccionario, opciones con números 1/2 (para "comentá 1 o 2") y la línea `disclaimer` ("Educational story · Not financial advice") abajo.

### 9. Gancho y etiqueta "You"
```js
hud.gancho({t0: 0, t1: 2.9, amount: 18000, icon: 'cone', then: ['arrow', 'snow', 'question']});
hud.etiqueta({t0: 6.2, t1: 11, at: hud.ancla3d(new THREE.Vector3(1.2, 1.95, .9), M.cam)});        // globo "YOU" con flecha, sigue al personaje
hud.etiqueta({t0: 12.2, t1: 15.8, mode: 'lower', name: 'you', sub: 4090, at: {x: 90, y: 850}});   // zócalo inferior
```
`gancho`: el número golpea y se contrae con count-up, y después aparece una fila de íconos. `etiqueta`: `name` es una clave de DIC o un `{en, es}`; `sub` puede ser un número (se formatea como monto) o un texto.

## Escenas de prueba
- `escenas/hud_demo.js`: 31 s sobre `heladeria_calle` con todos los componentes. Exporta `armar(hud, anclas)`.
- `escenas/hud_lab.js`: la misma línea de tiempo sobre un fondo mínimo, unas 3 veces más rápida. Sirve para iterar el diseño.
- Hoja de contacto: `out/hud_hoja.jpg` (12 tomas de `hud_demo`).

```
node foto.js "hud_lab&q=borrador" out/hud_lab 1.6,4,8.6,14,18.5,22.4,26,30
node foto.js "hud_demo&q=media" out/hud_demo 1.6,4,7.2,8.6,10.2,12.6,14.5,18.5,22.4,26,27.6,30
```

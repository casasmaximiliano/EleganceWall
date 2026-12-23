# Reutilizar partes entre episodios (You Open a Business)

Objetivo: del EP02 en adelante, menos trabajo SIN bajar la cantidad de tomas (~150 por episodio, un cambio cada 3-4 s, como EP01). La retención manda.

## Qué ya es común (no se toca por episodio)
- Motor (`motor.js`), HUD (`lib/hud.js`, `escenas/episodio_hud.js`), `episodio.py`, `render_episodio.js`.
- Voz: `voz/partir_guion.py`, `voz/voces_ep.py`, `voz/alinear_ep.py`.
- Música (`musica/`), SFX (`sfx/`), miniaturas (`marca/`), QA (`qa/`).
- Locales ya modelados: `escenas/set_*.js` (heladería, café, barbería, food truck, dark kitchen,
  gimnasio, kiosco, lavadero).

Buscador de piezas: `python3 herramientas/biblioteca.py palabra` (índice generado en `BIBLIOTECA.md`).

## Ideas pendientes (sin construir)
1. `escenas/comunes.js`: tomas genéricas parametrizadas por local, `TOMAS_COMUNES[clave](M, p)` con
   `p.set` (qué `set_*.js` cargar), `p.look` (ropa del dueño), `p.dur`. Candidatas a extraer de
   ep01_n1/n2/n3: fachada día/noche, dueño en la caja, cliente entra (campanita), mostrador lleno/vacío,
   cuentas en la mesa, invierno/lluvia en la calle, "FOR RENT", decisión final, P&L, cartel del próximo episodio.
2. `escenas/epNN.js` mezcla `TOMAS_COMUNES` + las tomas propias del negocio. Total igual que EP01
   (~150 tomas, cambio cada 3-4 s): lo común ahorra escribir 3D, no recorta tomas.
3. El plan (`guiones/epNN_plan_*.json`) referencia tomas comunes por clave, así un agente arma el plan
   sin escribir 3D.
4. Caché de tomas: si una toma común tiene la misma clave, parámetros y duración que una ya renderizada,
   se copia el mp4 en vez de renderizarla (hash de `{clave, p}` en `out/cache_tomas/`).

## Render
- Siempre 1920x1080 a 24 fps. Calidad `media` (sombras 2048, AO, sin desenfoque de fondo) es la
  estándar del canal; `alta` solo para miniaturas o tomas especiales: tarda ~3x.

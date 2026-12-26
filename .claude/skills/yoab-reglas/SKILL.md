---
name: yoab-reglas
description: Reglamento e índice del canal "You Open a Business" (@youopenabusiness). Cargarlo SIEMPRE antes de cualquier tarea del canal. Los agentes yoab-* lo traen precargado.
---
# Reglamento de You Open a Business

Base de todas las rutas: `estudio-moni/canal3d/` (C3D) y `estudio-moni/youopen/` (YO), dentro del repo.

## 1. Reglas que no se negocian
1. **Con Maxi se habla en español rioplatense con voseo.** Los videos van en inglés; montos siempre en USD.
2. **Cada número se verifica con Python y lleva fuente real.** Lo inventado (clientes por día, clima puntual, ofertas, personajes) se declara "in this story". Nada de consejos de inversión.
3. **No se bajan las tomas:** 150 o más por video largo, un cambio visual cada 3–4 s, ningún plano quieto más de 2 s. Reutilizar sirve para escribir menos código, nunca para recortar.
4. **Full HD como mínimo** (1920×1080 a 24 fps; Shorts 1080×1920 nativos). Calidad de render: `media`.
5. **Nada se programa sin control de calidad** de un agente que no haya hecho ese trabajo: sin errores, voz sincronizada, sin parpadeos.
6. **Shorts:** siempre después de publicado el largo del que salen, y con ese largo como "video relacionado" (lo pone Maxi a mano en YouTube Studio). La cantidad no es fija: solo los que sean entretenidos.
7. **Cadencia:** videos 1 a 10, tres por semana (lun, mié y vie 18:00 de Argentina); desde el 11, dos por semana. Manda `YO/ESTADO.md`.
8. Lo que Maxi pida frenar no se toca hasta que él lo retome (ver `YO/ESTADO.md`).

## 2. Seguridad
- Nunca pedir ni escribir claves o secretos en el chat, en el código o en commits. Las credenciales van por el formulario seguro o la configuración del entorno.
- No usar las credenciales de Google de Maxi. Su correo es privado: no va en archivos ni en pedidos a servicios.
- La clave de ElevenLabs se comparte con Bombolín: no tocar las voces de Bombolín. Este canal usa Gemini TTS.
- El repo es **público**: todo lo que se sube lo puede ver cualquiera.
- No borrar ni reemplazar publicaciones de Metricool, renders de `out/` o archivos ajenos sin permiso.

## 3. Git
- Solo la rama que indique la sesión. Sin pull request salvo pedido. Commits en castellano, cortos.
- `out/` no se versiona. Los mp4 finales van en `YO/publicar/` (Git LFS).
- Si trabajan varios agentes a la vez, cada uno toca solo sus archivos y **no hace commit**: lo hace la sesión principal.
- **Procesos:** cortá solo los que vos lanzaste y cuyo número guardaste al lanzarlos (`node … & P=$!`). Nada de `pkill`, `killall` ni matar por nombre: el 25/12 un agente mató así un proceso ajeno y el servidor se cayó. En el scratchpad compartido, cada agente trabaja en su propia subcarpeta.

## 4. Gastar poco (obligatorio)
- Leé solo lo de tu fila en el índice. No abras archivos enteros: `grep -n` y después el tramo que necesitás.
- Para encontrar piezas 3D, tomas, sonidos o modelos: `python3 herramientas/biblioteca.py palabra`. **Nunca** leas `BIBLIOTECA.md` completa.
- Salidas largas a un archivo, y mostrá las últimas líneas. Varias imágenes se miran en una sola hoja, no de a una.
- Lo mecánico va con un solo comando (`herramientas/producir.sh`). No vigiles un render: termina solo y avisa.
- Tu informe final: 15 líneas como máximo. Qué hiciste, qué archivos, qué falta, qué te preocupa. Sin pegar código.
- Si algo falla dos veces igual, frená y contalo en el informe.

## 5. Índice: dónde está cada cosa
| Necesito… | Está en | Lo lee |
|---|---|---|
| Qué está hecho y qué sigue | `YO/ESTADO.md` | todos (es corto) |
| Errores ya resueltos | `C3D/LECCIONES.md` | solo la sección de tu área |
| Formato, títulos, identidad | `C3D/CANAL.md` | guionista |
| Ejemplo de guion · números · metadatos | `C3D/guiones/ep02_en.md` · `ep02_numeros.py` · `ep02_meta.md` | guionista |
| Voces | `C3D/voz/` (`partir_guion.py` → `voces_ep.py` → `alinear_ep.py`; el docstring explica el uso) | montaje |
| Cómo se escribe una toma | `C3D/EPISODIO.md`, "Tomas 3D" y "Reglas de dirección" | escenas |
| Piezas reutilizables | `python3 herramientas/biblioteca.py palabra` | escenas, montaje |
| Formato del plan | docstring de `C3D/episodio.py`; ejemplo en `guiones/gen/ep02_plan_n2.py` | montaje |
| Componentes de gráficos | `C3D/HUD.md` (buscá `### ` y leé solo ese componente) | montaje |
| Música y efectos | tabla de `C3D/musica/README.md` | montaje |
| Miniaturas | `C3D/marca/README.md` | montaje |
| Control de calidad | `C3D/qa/README.md` | qa |
| Shorts | encabezados de `C3D/shorts/datos.py`, `armar.py`, `render.js`, `publicar.py` | shorts |
| Publicación | sección "Publicar" de `yoab-produccion` | publicador |

## 6. Nombres
- Episodios `epNN`, secciones 0 a 10, líneas `sSS_lLL`. Tomas nuevas: `eNa_`, `eNb_` y `eNc_` según el archivo (`epNN_n1.js`, `_n2.js`, `_n3.js`), más un nombre en castellano.
- Protagonista: TÚ (`lib/tu.js`), siempre con remera amarilla y pañuelo turquesa. No usar nunca `mini_female_a` (lleva un arma).

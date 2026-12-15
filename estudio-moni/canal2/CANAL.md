# Hoy Abres: ficha del canal nuevo

> **Obsoleta desde el 15/12:** el canal nuevo es "You Open a Business", en inglés. La ficha vigente es `../canal3d/CANAL.md`.

Formato: historias de negocios en primera persona ("POV: Abres…"). Narrador en segunda persona (tú) y números reales en una "cuenta". Ver `../investigacion/canal_nuevo.md`.

## Identidad
- **Nombre:** el usuario prefiere "Abres un Negocio" (@abresunnegocio) o "Dueño por un Día" (@duenoporundia, también libre con ñ). Los dos handles estaban libres el 14/12/2026 según la API de YouTube. "Hoy Abres" quedó como alternativa.
- **Lema:** "Abres un negocio. Te mostramos la cuenta."
- **Avatar y banner:** `marca/marca.html`, se generan con `node marca/hacer.js` y salen en `marca/out/`.
- **Descripción:**
  > Cada episodio, tú abres un negocio: una heladería, un lavadero, una franquicia, una tienda de celulares. Te mostramos cuánto cuesta abrir, cuánto deja cada venta, qué sale mal y si al final la cuenta cierra. Historias animadas con números reales, en dólares, para que se entiendan en cualquier país.
  > Las historias son ilustrativas. No es asesoramiento financiero ni de inversión.
- **Palabras clave:** negocios, emprender, abrir un negocio, POV, cuánto gana un negocio, historias de negocios, emprendimiento, finanzas, animación, rentabilidad.

## Estilo visual (desde el 14/12)
- 3D tipo diorama, en `../canal3d/`. Modelos CC0 de Kenney y Quaternius (`canal3d/modelos/`, licencia en `NOTICE_CC0.txt`), con personajes animados (idle, walk, sit, pick-up, emote-yes/no, interact).
- Los locales de cada negocio se modelan en código, en el mismo estilo.
- Luz de sol con sombras suaves, oclusión ambiental (GTAO), desenfoque de profundidad tipo tilt-shift y tono fílmico.
- Descartados: dibujos vectoriales en 2D (se veían pobres) e imágenes con IA (sin cuota gratis).

## Reglas fijas
- **Montos siempre en dólares (USD),** en español y en inglés, para que se entienda en Argentina, Chile, México o EE. UU. sin convertir.
- **Las imágenes no llevan palabras,** solo números, signos ($, %) e íconos. El texto va en la voz y en los subtítulos. Así el mismo video sirve para los dos idiomas.
- **Voces:** Puck (español neutro) y Charon (inglés).

## Dos idiomas en un mismo canal
- **Pista de audio en inglés propia** (YouTube Studio > Idiomas > Agregar audio). Requiere el acceso a "Funciones avanzadas" y que YouTube le haya habilitado el audio multilingüe al canal, que se está activando de a poco. Metricool no sube pistas extra, así que se carga a mano en Studio. Son unos 2 minutos por video.
- **Mientras tanto:** doblaje automático de YouTube, abierto a todos desde el 4/2/2026. No da trabajo, pero usa la voz de YouTube. Si se sube una pista propia, antes hay que borrar el doblaje automático de ese idioma.
- **Título y descripción traducidos:** Studio > Idiomas. Los preparo en cada entrega.
- **Subtítulos:** dos archivos .srt por video, uno en español y otro en inglés.

## Configuración (la hace el usuario)
1. Crear el canal como **cuenta de marca** (recomendado con el mismo Gmail de Moni).
2. Verificar el teléfono para habilitar videos de más de 15 minutos y miniaturas propias. Pedir las Funciones avanzadas: hacen falta para el audio en inglés.
3. País: Argentina. Idioma del video: español. Categoría: Entretenimiento. "Hecho para niños": no.
4. Cargar avatar, banner, descripción y palabras clave.
5. Metricool: crear la marca "Hoy Abres" y conectar YouTube. Conectar también Moni.
6. No subir nada hasta tener los primeros 10 videos listos.

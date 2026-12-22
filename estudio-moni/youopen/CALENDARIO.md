# You Open a Business · calendario de publicación

Decidido con Maxi el 20/12/2026:
- Videos 1 a 10: **3 por semana** (lunes, miércoles y viernes a las 18:00, hora de Argentina), desde el lunes 28/12.
- Desde el video 11: **2 por semana**.
- Transición: EP01 sáb 19/12 · EP02 mié 23/12 · EP03 dom 27/12 · EP04 lun 28/12 · EP05 mié 30/12 · EP06 vie 1/1 …
- Cada video pasa por el control de calidad (qa/qa_video.py + agente revisor) antes de programarse en Metricool (marca "You open a business", blogId 8922638).

## Shorts (decidido con Maxi el 22/12/2026)
- Van en el mismo canal y **siempre después de publicado el video largo** del que salen, con ese largo como "video relacionado" (se pone a mano en YouTube Studio: Metricool no tiene ese campo).
- La cantidad no es fija: se sacan los que den momentos entretenidos con gancho, giro y remate propios. Si dos momentos cuentan lo mismo, va uno solo.
- Se renderizan en vertical nativo con canal3d/shorts/: `datos.py` (guion de cada Short) → `python3 shorts/armar.py` → `node shorts/render.js` (se reanuda solo).

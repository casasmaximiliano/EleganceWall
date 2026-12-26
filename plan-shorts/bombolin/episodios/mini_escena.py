"""Miniatura armada con el MISMO motor, escenario, luz y personajes del capítulo (idea del usuario, 26/12).
Se escribe una escena de una sola toma en un módulo con MINI = (tema, props, elenco, [frase]) y MINI_STAGE = [...] (como en
eps_*.py: posiciones, CARA, sentarse, objetos…). No se ven subtítulos ni logo del video; se suman el logo chico y los minutos.
Uso: mini_escena.py MODULO CACHE SALIDA.jpg MINUTOS [segundo=1.5]"""
import importlib
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import uniones as U  # noqa: E402

mod, cache, sal, mins = sys.argv[1:5]
t = float(sys.argv[5]) if len(sys.argv) > 5 else 1.5
m = importlib.import_module(mod)
m.UNIONES, m.STAGE = [m.MINI], [m.MINI_STAGE]
_mudo = lambda *a, **k: (U.np.sin(U.np.arange(int(U.E.SR * 2.6)) / 9) * 3000).astype(U.np.int16)  # noqa: E731
U.R.chorus = _mudo
U.R.tts = lambda sp, txt, *a, **k: (U.np.sin(U.np.arange(int(U.E.SR * 2.6)) / 9) * 3000).astype(U.np.int16)  # no gasta voces
U.E.Painter.subtitles = lambda *a, **k: None
U.E.LOGO = "/no"
# el módulo puede acercar la foto: ZOOM = (x0, y0, x1, y1) en fracciones del cuadro
cu, *_ = U.pintor(mod, 0, cache, 2560, 1440)
f = int(t * 60)
for g in range(max(0, f - 75), f):
    if g % 3 == 0:
        cu(g)
im = cu(f)
z = getattr(m, "ZOOM", None)
if z:
    im = im.crop((int(z[0] * im.width), int(z[1] * im.height), int(z[2] * im.width), int(z[3] * im.height)))
im.save(sal + ".png")
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "mini3d_post.py"), sal + ".png", sal, mins, "--logo", "izq", "--logo-arriba"], check=True)
os.remove(sal + ".png")

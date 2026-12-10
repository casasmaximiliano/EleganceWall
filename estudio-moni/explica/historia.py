"""Ayudantes para escribir guiones de la serie de historias (formato MANUAL v2).
En el guion:  from historia import *   y después cap(), esc(), d(), p().
  esc(fondo, [(personaje, pose), ...], rotulo=None, flash=False)  → arranca una escena nueva (fondo: super, tienda, casa, calle, noche)
  d(quien, pose, "línea", plano=None, sticker=None, prop=None, sfx=None, sacudon=False)  → línea de diálogo en la escena actual
  p(quien, "línea", tipo=..., ...)  → pizarra de Moni (tipos de explica.html: numero, calc, barras, versus, lista, titulo, pregunta, icono)
Etiquetas de ElevenLabs v3 ([sighs], [excited], [whispers], [laughs]...) van dentro de la línea: no salen en subtítulos.
"""
B = []
_E = {"n": 0, "fondo": None, "actores": [], "lineas": 0, "rotulo": None, "flash": False}

def cap(t):
    B.append(dict(cap=t))

def esc(fondo, actores, rotulo=None, flash=False):
    _E.update(n=_E["n"] + 1, fondo=fondo, actores=[list(a) for a in actores], lineas=0, rotulo=rotulo, flash=flash)

def d(quien, pose, voz, plano=None, sticker=None, prop=None, sfx=None, sacudon=False):
    ks = [a[0] for a in _E["actores"]]
    habla = ks.index(quien) if quien in ks else -1
    if habla >= 0 and pose:
        _E["actores"][habla][1] = pose
    if plano is None:  # corte en cada línea: general al abrir, después alterna primer plano y plano medio
        plano = "general" if _E["lineas"] == 0 else ("cerca" if _E["lineas"] % 2 else "medio")
    _E["lineas"] += 1
    vis = dict(tipo="escena", escena=_E["n"], fondo=_E["fondo"], actores=[list(a) for a in _E["actores"]], habla=habla, plano=plano,
               rotulo=_E["rotulo"], flash=_E["flash"])
    if sticker: vis["sticker"] = sticker
    if prop: vis["prop"] = prop
    if sacudon: vis["sacudon"] = True
    B.append(dict(voz=voz, quien=quien, vis=vis, sfx=sfx))

def react(quien, pose):
    """Cambia la pose de alguien sin que hable (se ve en la próxima línea)."""
    for a in _E["actores"]:
        if a[0] == quien: a[1] = pose

def p(quien, voz, sfx=None, ini=0, fin=0, **vis):
    """Pizarra de Moni. con=(personaje, pose) elige quién reacciona al lado (por defecto, el otro de la escena actual)."""
    if "con" not in vis:
        otros = [a for a in _E["actores"] if a[0] != "moni"]
        vis["con"] = list(otros[-1]) if otros else ["peso", "shock"]
    else:
        vis["con"] = list(vis["con"])
    B.append(dict(voz=voz, quien=quien, vis=vis, sfx=sfx, ini=ini, fin=fin))

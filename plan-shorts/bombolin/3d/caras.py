"""Capas de las caras nuevas (26/12): risa, miedo, enojo y verguenza, y (27/12) grito «¡AAAH!» e iih «¡IIIH!», para el rig de partes.py (de frente).
Archivos: head_<cara>_m_c.png (Bombolín, Abu) | body_<cara>_m_c.png (Toto, Zumbi, Lula) y eyes_mask_enojo.png (el blanco
del ojo que deja ver el párpado). «risa» va siempre con los ojos cerrados (c0 = c1).
Uso: BOMBOLIN_HD=160 python3 caras.py CARPETA_RIG [PIPO TOTO LULA ZUMBI ABU]"""
import os
import shutil

import partes as PA

for who in PA.CHARS:
    PA.M.GRITO = (0.72, 0.3) if who == "PIPO" else (1.0, 0.0)
    d = os.path.join(PA.OUT, who)
    head = PA.HEAD.get(who, set())
    pre = "head" if head else "body"
    iris = lambda o: PA.base(o) in PA.IRIS  # noqa: E731
    mov = lambda o: PA.is_arm(o) or PA.base(o) == "wing"  # noqa: E731
    for e in (("risa", "miedo") if who == "LULA" else ("risa", "miedo", "enojo", "verguenza", "grito", "iih")):
        for m in (0, 1):
            for c in ((1,) if e == "risa" else (0, 1)):
                p = os.path.join(d, f"{pre}_{e}_m{m}_c{c}.png")
                mk = os.path.join(d, "eyes_mask_enojo.png")
                falta_mk = e == "enojo" and c == 0 and m == 0 and not os.path.exists(mk)
                if not os.path.exists(p) or falta_mk:
                    PA.M.EMO = e
                    sc = PA.build(who, m, c, "happy" if e == "risa" else "calm")
                    if head:
                        PA.render_pass(sc, p, lambda o: PA.base(o) in head, holdout=lambda o: not iris(o) and not mov(o))
                    else:
                        PA.render_pass(sc, p, lambda o: not iris(o) and not mov(o))
                    if falta_mk:
                        PA.render_pass(sc, mk, lambda o: PA.base(o) == "eyew", holdout=lambda o: not iris(o))
                if e == "risa":
                    for a, b in ((p, p.replace("_c1", "_c0")), *(((os.path.join(d, "hd", os.path.basename(p)),
                                  os.path.join(d, "hd", os.path.basename(p).replace("_c1", "_c0"))),) if PA.HD else ())):
                        shutil.copy(a, b)
print("LISTO", PA.CHARS, flush=True)

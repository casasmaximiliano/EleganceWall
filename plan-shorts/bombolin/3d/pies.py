"""Pies sueltos para patear (fase 3 del plan de objetos, 14/12/2026).

Agrega al rig de partes.py, para Bombolín, Toto y Abu:
  pie_L.png, pie_R.png            el pie (zapatito / pie / pata) solo, a lienzo completo
  body_sinpie_L.png / _R.png      el cuerpo sin ese pie (Bombolín y Abu: la capa «body» sin cabeza)
  body_sinpie_L_m0_c0.png ...     (Toto, que es todo cuerpo: boca cerrada y abierta, ojos abiertos)
y en rig.json «pies»: {L/R: {pivot}} (el talón, donde gira el pie). episodios/rig.py los usa cuando la pose trae «pie».
Uso: python3 pies.py CARPETA_RIG [PIPO TOTO ABU]
"""
import json
import os
import sys

import partes as PA  # lee OUT = sys.argv[1] y los personajes de sys.argv[2:]
from mathutils import Vector

PIES = {"PIPO": {"shoe", "lace"}, "TOTO": {"foot"}, "ABU": {"leg", "foot", "toe"}}


def es_pie(o, who):
    return PA.base(o) in PIES[who]


def hacer(who):
    d = os.path.join(PA.OUT, who)
    head = PA.HEAD.get(who, set())
    moving = lambda o: PA.is_arm(o) or PA.base(o) == "wing"  # noqa: E731
    iris = lambda o: PA.base(o) in PA.IRIS  # noqa: E731
    combos = [(0, 0)] if head else [(0, 0), (1, 0)]
    pies = {}
    for m, c in combos:
        PA.M.EMO = None
        sc = PA.build(who, m, c, None)
        for s in ("L", "R"):
            pie = lambda o, s=s: es_pie(o, who) and PA.side(o) == s  # noqa: E731
            if m == 0:
                PA.render_pass(sc, os.path.join(d, f"pie_{s}.png"), pie)
                obs = [o for o in PA.geo() if pie(o)]
                pts = [o.matrix_world @ Vector(k) for o in obs for k in o.bound_box]
                cx = sum(p.x for p in pts) / len(pts)
                cy = max(p.y for p in pts)  # el talón (atrás)
                cz = max(p.z for p in pts)
                pies[s] = {"pivot": PA.px(sc, (cx, cy, cz))}
            if head:
                PA.render_pass(sc, os.path.join(d, f"body_sinpie_{s}.png"),
                               lambda o, pie=pie: PA.base(o) not in head and not iris(o) and not moving(o) and not pie(o),
                               lambda o: PA.base(o) in head)
            else:
                PA.render_pass(sc, os.path.join(d, f"body_sinpie_{s}_m{m}_c{c}.png"),
                               lambda o, pie=pie: not iris(o) and not moving(o) and not pie(o))
    pj = os.path.join(d, "rig.json")
    cfg = json.load(open(pj))
    cfg["pies"] = pies
    with open(pj, "w") as f:
        json.dump(cfg, f, indent=1)
    print("LISTO", who, pies, flush=True)


if __name__ == "__main__":
    for w in (PA.CHARS if sys.argv[2:] else ["PIPO", "TOTO", "ABU"]):
        if w in PIES:
            hacer(w)

"""Auditoría antes de renderizar: lista todo lo que saldría en pantalla como emoji (y no como modelo 3D) y, en las
escenas del mundo 3D, las frases en que el que habla no se ve bien en ninguna vista (avisos de mundo.py).

Uso: BOMBOLIN_ESTILO=2 BOMBOLIN_OBJ3D=... BOMBOLIN_GUESTS3D=... BOMBOLIN_BG3D=... python3 auditoria.py DIA [DIA...]
Regla del canal: si la lista no está vacía, no se renderiza hasta modelar lo que falta.
"""
import os
import sys
from collections import Counter

import episode as E
import programa as P
from props3d import EMOJI3D

R = E.R


def ok3d(ch):
    m = EMOJI3D.get(ch)
    if not m:
        return False
    if m[0] == "none":  # idea que no se dibuja (tristeza, turnarse...): no falta nada
        return True
    if m[0] == "prop":
        return bool(E.OBJ3D_DIR and os.path.exists(os.path.join(E.OBJ3D_DIR, m[1] + ".png")))
    base = E.GUEST_ALIAS.get(m[1], (m[1], 1))[0]
    return bool(E.GUEST3D_DIR and os.path.exists(os.path.join(E.GUEST3D_DIR, base + "_0.png")))


def guest_ok(g):
    base = E.GUEST_ALIAS.get(g, (g, 1))[0]
    return bool(E.GUEST3D_DIR and os.path.exists(os.path.join(E.GUEST3D_DIR, base + "_0.png")))


def mundo_avisos(segs, events, W=1920, H=1080):
    """Arma el plan de cámara de las escenas del mundo 3D (como el Painter) y devuelve sus avisos."""
    out = []
    for si, sg in enumerate(segs):
        if sg.get("kind") != "scene" or not sg.get("mundo") or sg.get("race") or W <= H:
            continue
        evs = [dict(t=e["t"], dur=len(e["a"]) / E.SR, sp=e["sp"], text=e["text"]) for e in events if e["seg"] == si]
        esc = E.MW.Escena(sg["theme"], sg["mundo"], sg["chars"] + ["G:" + g for g in sg["guests"]], evs, sg["t0"],
                          W, H, label=str(sg.get("key", si)))
        out += esc.avisos if esc.ok else []
    return out


def audit(n, vdir, cache):
    segs, events, _ = P.build_program(n, vdir, cache)
    shorts = [P.build_short(n, k, vdir, cache)[:2] for k in range(P.n_shorts(n))]
    falta = Counter()
    where = {}
    for a in mundo_avisos(segs, events):
        falta[a] += 1
        where.setdefault(a, set()).add("programa")
    for tag, ss in [("programa", segs)] + [(f"short{k + 1}", s[0]) for k, s in enumerate(shorts)]:
        for sg in ss:
            items = []
            if sg["kind"] == "bumper":
                items.append(sg["icon"])
            if sg["kind"] == "album":
                items += [E.EPISODES[k]["sticker"] for k in E.EPISODES if k <= n]
            if sg["kind"] == "scene":
                st = sg.get("stage")
                if st:
                    for it in st:
                        if it.get("em") and not (it.get("sp") and E.OBJ3D_DIR and
                                                  os.path.exists(os.path.join(E.OBJ3D_DIR, it["sp"] + ".png"))):
                            items.append(it["em"])
                else:
                    for lp in (sg.get("line_props") or [sg.get("props", [])]):
                        items += list(lp)
                for g in sg.get("guests", []):
                    if not guest_ok(g):
                        items.append("G:" + g)
            for ch in items:
                if ch.startswith("G:") or not ok3d(ch):
                    falta[ch] += 1
                    where.setdefault(ch, set()).add(tag)
    return falta, where


if __name__ == "__main__":
    S = os.environ.get("BOMBOLIN_SCRATCH", ".")
    for d in sys.argv[1:]:
        falta, where = audit(int(d), os.path.join(S, "voices"), os.path.join(S, "audit_cache"))
        print(f"== Día {d}: {len(falta)} cosas todavía sin modelo 3D o mal encuadradas en el mundo 3D")
        for ch, c in falta.most_common():
            if ch.startswith("AVISO mundo"):
                print(f"  {ch}")
            else:
                print(f"  {ch}  x{c}  ({', '.join(sorted(where[ch]))})  -> {EMOJI3D.get(ch, 'SIN MAPEO')}")

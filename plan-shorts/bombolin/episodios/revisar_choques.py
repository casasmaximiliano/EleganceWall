"""Choques: ¿alguien se mete en una pared, en un mueble, en un objeto de la historia o en otro personaje?

Recorre el episodio cada 0,15 s y mira dónde se VE cada personaje (con las correcciones en pantalla incluidas) en la
vista de ese momento. Uso (con env_motor.sh cargado):  python3 revisar_choques.py DIA [DIA...] [--ventana=VOCES,CACHE]
Lo llama auditoria.py desde el día 26. Tiene que dar 0 antes de renderizar.
"""
import math
import os
import sys

import episode as E
import solidos as SO

PASO = 0.15
MUEBLE = 0.18   # se tolera que el cuerpo toque hasta esta fracción de su radio (apoyarse)
PAR = 0.72      # dos personajes: distancia mínima en fracciones de la suma de sus radios


def _objetos(esc, stage):
    f = getattr(esc, "_objetos_solidos", None)
    if f:
        return f(stage)
    out = []  # motor viejo (para comparar)
    for it in stage or []:
        if it.get("mode") in ("ground", "caja") and not it.get("sobre") and (it.get("alto") or 0) >= 0.3:
            at = it.get("at") if it["mode"] == "ground" else it.get("en")
            if at is not None:
                x, y = esc._pt(at, True)
                asp = E.MW.ASPECTO_OBJETO(it.get("sp")) if it["mode"] == "ground" else 1.3
                out.append(dict(c=[x, y], r=0.40 * min(2.2, asp) * it["alto"], alto=it["alto"], nombre=str(it.get("sp"))))
    return out


def _vuelo(esc, w):
    return esc.vuelo.get(w[2:] if w.startswith("G:") else w, 0.0)


def escena(esc, stage, evs, t0, t1, nombre):
    """[(aviso, segundos)] de una escena."""
    sol = SO.Solidos(esc.g.cfg, esc.poly, _objetos(esc, stage))
    exento = getattr(esc, "exento", None) or (lambda w, t: esc._escondido(w, t))
    aliados = {}  # se abrazan, se llevan de la mano...: pueden tocarse
    for it in stage or []:
        if it.get("mode") == "accion" and it.get("que") in ("abrazar",) and it.get("hacia"):
            aliados.setdefault(frozenset((it["who"], it["hacia"])), 1)
    cuenta = {}
    n = max(1, int((t1 - t0) / PASO))
    for k in range(n):
        t = t0 + 0.05 + k * PASO
        vn = esc.vista_at(t)[0]
        V = esc.vistas[vn]
        pl = esc.places(V, t)
        li = max(0, sum(1 for e in evs if e["t"] <= t) - 1)
        P = {}
        for w, o in pl.items():
            if not o["vis"] or exento(w, t) or esc._elev_base(w, t) > 0.05:
                continue
            x, y = esc.track(w, t)[:2]
            u = V.project((x, y, V.piso), esc.W, esc.H)[0]
            d = (o["px"] - u) / o["ppu"]
            P[w] = (x + V.right[0] * d, y + V.right[1] * d)
        for w, p in P.items():
            r = esc.radio(w)
            m, q = sol.choque(p, r, _vuelo(esc, w))
            if m > MUEBLE * r + 0.03:
                c = cuenta.setdefault((li, w, q), [0, 0.0])
                c[0] += 1
                c[1] = max(c[1], m / r)
        ws = sorted(P)
        for i, a in enumerate(ws):
            for b in ws[i + 1:]:
                if frozenset((a, b)) in aliados or (_vuelo(esc, a) > 0) != (_vuelo(esc, b) > 0):
                    continue
                d = math.hypot(P[a][0] - P[b][0], P[a][1] - P[b][1])
                R_ = esc.radio(a) + esc.radio(b)
                if d < PAR * R_:
                    c = cuenta.setdefault((li, a, b), [0, 0.0])
                    c[0] += 1
                    c[1] = max(c[1], 1 - d / R_)
    out = []
    for (li, w, q), (nc, peor) in sorted(cuenta.items()):
        if nc * PASO < 0.3:  # un roce de un instante no se ve
            continue
        out.append(f"CHOQUE {nombre} frase {li}: {w} se mete en {q} ({peor * 100:.0f} % del cuerpo, {nc * PASO:.1f} s)")
    return out


def revisar(segs, events, W=1920, H=1080):
    out = []
    for si, sg in enumerate(segs):
        if sg.get("kind") != "scene" or not sg.get("mundo") or sg.get("race"):
            continue
        evs = [dict(t=e["t"], dur=len(e["a"]) / E.SR, sp=e["sp"], text=e["text"]) for e in events if e["seg"] == si]
        st = sg.get("stage") or []
        cfg = dict(sg["mundo"], accion=[it for it in st if it.get("mode") == "accion"], stage=st)
        esc = E.MW.Escena(sg["theme"], cfg, sg["chars"] + ["G:" + g for g in sg["guests"]], evs, sg["t0"], W, H,
                          label=str(sg.get("key", si)))
        if esc.ok:
            nom = "canción" if sg.get("clip") else "escena"
            out += escena(esc, st, evs, sg["t0"], sg["t1"], f"{nom} {sg.get('key', si)}")
    return out


if __name__ == "__main__":
    import programa as P
    S = os.environ.get("BOMBOLIN_SCRATCH", ".")
    for d in [a for a in sys.argv[1:] if a.isdigit()]:
        segs, events, _ = P.build_program(int(d), os.path.join(S, "voices"), os.environ.get("BOMBOLIN_CACHE") or os.path.join(S, "audit_cache"))
        av = revisar(segs, events)
        print(f"== Día {d}: {len(av)} choques")
        for a in av:
            print("  " + a)

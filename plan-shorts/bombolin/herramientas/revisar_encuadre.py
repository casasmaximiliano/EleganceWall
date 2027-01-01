"""¿Se ve al que habla? Sin dibujar ni gastar. Uso (con env_motor.sh): python3 herramientas/revisar_encuadre.py DIA VOCES CACHE
Marca cada frase en la que la cabeza del que habla (o canta) queda fuera del cuadro más del 30 % de la frase. Nació el 1/1/2027: en el helado
se oían voces de personajes que no estaban en pantalla y parecía que la voz no estaba sincronizada. Lo marcado se mira en la hoja de control."""
import contextlib, io, os, sys
os.environ.setdefault("BOMBOLIN_SOLO_CACHE", "1")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "episodios"))
import taller as T
import episode as E
W, H = 1920, 1080


def fuera(segs, events):
    out = []
    for si, sg in enumerate(segs):
        if sg.get("kind") != "scene" or not sg.get("mundo") or sg.get("race"):
            continue
        ids = [k for k, e in enumerate(events) if e["seg"] == si]
        evs = [dict(t=events[k]["t"], dur=len(events[k]["a"]) / E.SR, sp=events[k]["sp"], text=events[k]["text"]) for k in ids]
        cfg = dict(sg["mundo"], accion=[i for i in (sg.get("stage") or []) if i.get("mode") == "accion"], stage=sg.get("stage") or [])
        esc = E.MW.Escena(sg["theme"], cfg, sg["chars"] + ["G:" + g for g in sg["guests"]], evs, sg["t0"], W, H, label=str(si))
        if not esc.ok:
            continue
        for k, e in zip(ids, evs):
            if e["sp"] not in esc.tracks:
                continue
            n = mal = 0
            t = e["t"] + 0.05
            while t < e["t"] + e["dur"]:
                p = esc.plan_at(t)
                if p:
                    s = esc.seguimiento(t, W, H)
                    z, cx, cy = (s[2], s[0], s[1]) if s else (p.get("z", 1.0), p.get("cx", W / 2), p.get("cy", H / 2))
                    x0, y0, x1, y1 = esc.ventana(z, cx, cy)
                    o = esc.places(esc.vistas[p["vista"]], t).get(e["sp"])
                    n += 1
                    if not o or not o["vis"]:
                        mal += 1
                    else:
                        alto = o["alto"] * o["ppu"]
                        cabeza = o["by"] - alto * 0.72
                        mal += not (x0 < o["px"] < x1 and y0 < cabeza < y1)
                t += 0.15
            if n and mal / n > 0.3:
                out.append((k, e, si, mal / n, p and p["vista"], bool(sg.get("clip"))))
    return out


if __name__ == "__main__":
    d = int(sys.argv[1])
    with contextlib.redirect_stdout(io.StringIO()):
        segs, ev, _ = T._armar(d, sys.argv[2], sys.argv[3])
        L = fuera(segs, ev)
    for k, e, si, m, v, c in L:
        print(f"  #{k} esc{si} {int(e['t'] // 60)}:{e['t'] % 60:04.1f} {e['sp']} no se ve el {m:.0%} de la frase (vista {v}{', canción' if c else ''}): {e['text']}")
    print(f"Día {d}: " + ("BIEN, siempre se ve al que habla" if not L else f"{len(L)} frases para mirar"))

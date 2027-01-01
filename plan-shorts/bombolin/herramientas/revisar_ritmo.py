"""Ritmo de un capítulo antes de renderizar (sin gastar voces). Uso (con env_motor.sh): python3 herramientas/revisar_ritmo.py DIA VOCES CACHE [hasta_segundos=180]
Cuenta los planos de las escenas habladas y avisa: plano de más de 5 s (7 s después del minuto 3), y todos chiquitos (el más grande mide menos del 25 % del alto) más de 4 s seguidos.
Meta de los canales que funcionan (8 videos, 1/1/2027): un corte cada 1,6 a 3,1 s y de 8 a 12 acciones por minuto. Las canciones y el movimiento no se miden aquí (`detectar_saltos.py` y la hoja de control)."""
import contextlib, io, os, sys
os.environ.setdefault("BOMBOLIN_SOLO_CACHE", "1")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "episodios"))
import taller as T
import episode as E
W, H = 1920, 1080


def planos(segs, events, hasta):
    """[(t0, t1, escena, vista, alto del más grande / H)] de las escenas del mundo 3D, cuadro cada 0,1 s."""
    out = []
    for si, sg in enumerate(segs):
        if sg["t0"] > hasta or sg.get("kind") != "scene" or not sg.get("mundo") or sg.get("race"):
            continue
        evs = [dict(t=e["t"], dur=len(e["a"]) / E.SR, sp=e["sp"], text=e["text"]) for e in events if e["seg"] == si]
        cfg = dict(sg["mundo"], accion=[i for i in (sg.get("stage") or []) if i.get("mode") == "accion"], stage=sg.get("stage") or [])
        esc = E.MW.Escena(sg["theme"], cfg, sg["chars"] + ["G:" + g for g in sg["guests"]], evs, sg["t0"], W, H, label=str(si))
        if not esc.ok:
            continue
        t, ult = sg["t0"], None
        while t < min(sg["t1"], hasta):
            p = esc.plan_at(t)
            s = esc.seguimiento(t, W, H) if p else None
            au = next((c["ta"] for c in getattr(esc, "auto", []) if c["ta"] <= t < c["tb"]), None)
            k = (si, au, None if au else esc.clave_plano(t))
            z = s[2] if s else (p or {}).get("z", 1.0)
            win = esc.ventana(z, *(s[:2] if s else ((p or {}).get("cx", W / 2), (p or {}).get("cy", H / 2))))
            g = 0
            if p:
                for o in esc.places(esc.vistas[p["vista"]], t).values():
                    if o["vis"] and win[0] < o["px"] < win[2]:
                        g = max(g, o["alto"] * o["ppu"] * z / H)
            if k != ult:
                out.append([t, t, si, p and p["vista"], g]); ult = k
            out[-1][1], out[-1][4] = t + 0.1, max(out[-1][4], g)
            t += 0.1
    return out


if __name__ == "__main__":
    d, hasta = int(sys.argv[1]), float(sys.argv[4]) if len(sys.argv) > 4 else 180.0
    with contextlib.redirect_stdout(io.StringIO()):
        segs, ev, tot = T._armar(d, sys.argv[2], sys.argv[3])
        P = planos(segs, ev, hasta)
    dur = sum(b - a for a, b, *_ in P)
    mal = 0
    print(f"Día {d}: {dur:.0f} s de escenas habladas, {len(P)} planos, uno cada {dur / max(1, len(P)):.1f} s; el más largo, {max(b - a for a, b, *_ in P):.1f} s; "
          f"el personaje más grande mide en promedio {sum((b - a) * g for a, b, _, _, g in P) / dur:.0%} del alto")
    for a, b, si, v, g in P:
        m = []
        if b - a > (5 if a < 180 else 7):
            m.append(f"plano de {b - a:.1f} s")
        if g < 0.25 and b - a > 4:
            m.append(f"todos chiquitos ({g:.0%} del alto)")
        if m:
            mal += 1
            print(f"  {int(a // 60)}:{a % 60:04.1f} escena {si}, vista {v}: " + "; ".join(m))
    print("BIEN" if not mal else f"{mal} para mirar")

"""El cuerpo del que escucha también reacciona (2/1/2027). Las caras ya cambiaban solas; el cuerpo se quedaba parado.
sumar(stage, seg, clave) agrega acciones SOLO a quien no tiene nada que hacer en esa frase:
  - golpe, rugido, trueno, salpicada…: respingo de los demás, escalonado (no todos a la vez, como soldaditos)
  - alguien se cae: respingo hacia él; algo mágico o brillante: asombro; un olor feo: asco
Nunca al que habla, camina, duerme, está sentado, lleva a alguien o ya tiene una acción; y cada uno como mucho una vez cada dos frases.
Lo puesto a mano manda. En una escena: dict(mode="sonido", reacciones=False). Apagar todo: BOMBOLIN_REACCIONES=0."""
import os

import uso_lugar as UL

DESDE = 33
FUERTE = {"pum", "crash", "rugido", "trueno", "crac", "choque", "estornudo", "splash", "paso_gigante", "riing", "trompeta", "grunido"}
MAGIA = {"magia", "brillito", "tada", "cofre", "idea", "estrella"}
FEO = {"pedito"}
QUIETO = ("dormir", "sentarse", "caparazon", "cabeza_abajo", "empujar", "jalar", "trepar", "llorar", "esconderse", "apoyarse")
FUERZA = {"ABU": 0.45, "TOTO": 1.15, "PIPO": 1.0, "ZUMBI": 1.1, "LULA": 0.8}


def activo(clave):
    n = clave[0] if isinstance(clave, tuple) else clave
    return os.environ.get("BOMBOLIN_REACCIONES", "1") != "0" and isinstance(n, int) and n >= DESDE


def _ocupado(stage, w, f):
    for it in stage:
        if it.get("who") != w:
            continue
        m, a = it.get("mode"), it.get("frm", 0)
        b = it.get("hasta", a) if isinstance(it.get("hasta", a), int) else a
        if m in ("accion", "pose", "giro") and a <= f <= b or m == "walk" and a in (f, f - 1) or m == "juego":
            return True
        if m == "walk" and (it.get("junto") or it.get("alto")) and a <= f:  # viaja subido a algo o está en el aire
            return True
    return False


def sumar(stage, seg, clave):
    """La escena con lo puesto a mano en uso_lugar.py y las reacciones solas."""
    stage = list(stage) + [dict(x) for x in UL.USO.get(clave, [])]
    if not activo(clave) or any(it.get("mode") == "sonido" and it.get("reacciones") is False for it in stage):
        return stage
    lin = seg["lines"]
    quienes = seg["chars"] + ["G:" + g for g in seg["guests"]]
    lugares = {it["who"]: it.get("at") for it in stage if it.get("mode") == "pos"}
    quienes = [w for w in quienes if w in lugares]
    fijos = {it["who"] for it in stage if it.get("mode") == "pose" and it.get("hasta", 99) >= len(lin) - 1 and it.get("frm", 0) == 0}
    habla = [q[0] for q in lin]
    ev = {}  # frase -> (prioridad, tipo, hacia, atraso)
    for it in stage:
        f = it.get("frm", 0)
        if it.get("mode") == "sfx" and it.get("at") in (None, "inicio") or it.get("mode") == "sfx" and isinstance(it.get("at"), (int, float)):
            d = float(it["at"]) if isinstance(it.get("at"), (int, float)) else 0.0
            tipo = "respingo" if it["name"] in FUERTE else "asombro" if it["name"] in MAGIA else "asco" if it["name"] in FEO else None
            if tipo == "asombro" and not ("¡" in lin[min(f, len(lin) - 1)][1]):  # un brillo tierno o triste no es una sorpresa
                continue
            if tipo:
                ev.setdefault(f, []).append(({"respingo": 0, "asco": 1, "asombro": 3}[tipo], tipo, None, d))
        elif it.get("mode") == "accion" and it.get("que") == "caer":
            ev.setdefault(f, []).append((2, "respingo", it.get("who"), 0.35 + float(it.get("delay", 0.0))))
    out, ult = list(stage), {}
    for f in sorted(ev):
        if not 0 <= f < len(lin):
            continue
        _, tipo, hacia, d = min(ev[f], key=lambda q: q[0])
        n = 0
        for w in quienes:
            nom = w[2:] if w.startswith("G:") else w
            if habla[f] in (w, nom, "ALL") or w == hacia or w in fijos or f - ult.get(w, -9) < 2 or _ocupado(out, w, f):
                continue
            ac = dict(mode="accion", who=w, que=tipo, frm=f, delay=round(d + 0.10 + 0.13 * n, 2), reac=True)
            if hacia:
                ac["hacia"] = hacia
            if tipo == "respingo":
                ac["fuerza"] = FUERZA.get(w, 0.7)
            out.append(ac)
            ult[w], n = f, n + 1
    return out

"""Sonido automático desde el capítulo del 4/1 (30/12/2026): lo que se ve, suena. Lo usa retencion.py si activo(n).

  - pasos según el piso y el personaje, a tiempo con las patas (la misma fase que el dibujo); la abeja zumba y la nube sopla
  - juegos de la plaza: trepar, deslizarse, columpio
  - acciones: aplaudir, abrazar, temblar, rodar, saltitos, agacharse, trepar, comer
  - variantes: los efectos que más se repiten rotan entre varias versiones y nunca suena la misma dos veces seguidas
  - ambiente muy bajito según el escenario (en las canciones no)
Solo suena lo que entra en el cuadro. Un efecto puesto a mano en el guion manda: el automático parecido no se le encima.
En STAGE: dict(mode="sonido", pasos=False, ambiente="amb_playa"|None) cambia una escena.
Los capítulos ya hechos (hasta el 32) no cambian. Forzar o apagar: BOMBOLIN_SONIDOS=1 | 0.
Medir: python3 herramientas/revisar_sonidos.py DIA VOCES CACHE"""
import math
import os

import numpy as np

import materiales as MT

DESDE = 33
VARIANTES = {"boing": ("boing", "boing2", "boing3", "boing4"), "whoosh": ("whoosh", "whoosh2", "whoosh3"),
             "plop": ("plop", "plop2", "plop3"), "nam": ("nam", "nam2", "nam3"), "duda": ("duda", "duda2", "duda3"), "tada": ("tada", "tada2", "tada3"),
             "deslizar": ("deslizar", "deslizar2", "deslizar3"), "trepar": ("trepar", "trepar2"), "saltito": ("saltito", "saltito2", "saltito3")}
ACCION = {"aplaudir": ("aplauso", 0.8), "palmas": ("aplauso", 0.6), "abrazar": ("abrazo", 0.7), "temblar": ("temblor", 0.6),
          "rodar": ("rodar", 0.7), "saltitos": ("saltito", 0.6), "agacharse": ("agacharse", 0.4), "trepar": ("trepar", 0.7),
          "morder": ("nam", 0.8), "llorar": ("llanto", 0.6), "puchero": ("snif", 0.6), "beso": ("beso", 0.9),
          "pensar": ("duda", 0.5), "cansado": ("jadeo", 0.5), "oler": ("olfateo", 0.7), "jalar": ("soga", 0.7)}
GOLPE = ("golpe_", "cae_", "pique_", "patada_", "roce_", "arrastra_")
VOL = {"zumbido": 0.4, "soplido": 0.4, "columpio": 0.45, "deslizar": 0.8, "trepar": 0.6, "baston": 0.3, "paso_gigante": 0.6}
VOCES = ("PIPO", "TOTO", "LULA", "ZUMBI", "ABU")  # voz_risa_, voz_asombro_, voz_susto_ y voz_suspiro_ de cada uno
GIGANTES = ("Rosaura", "Rugi")
VUELAN = {"ZUMBI": "zumbido", "LULA": "soplido"}
DB_AMB, DB_AMB_VOZ = -30.0, -35.0  # ambiente, respecto de la voz: libre y con alguien hablando


def activo(n=None):
    v = os.environ.get("BOMBOLIN_SONIDOS")
    return v != "0" and (v == "1" or bool(n and n >= DESDE))


def ajuste(sg, clave, defecto):
    for it in list(sg.get("ret") or []) + list(sg.get("stage") or []):
        if it.get("mode") == "sonido" and clave in it:
            return it[clave]
    return defecto


def piso(theme):
    t = theme or ""
    if "nieve" in t or "snow" in t or "pueblo" in t:
        return "paso_nieve"
    if "playa" in t or "beach" in t or "desierto" in t:
        return "paso_arena"
    if any(k in t for k in ("room", "cuarto", "cocina", "casa", "bath")):
        return "paso_madera"
    return "paso_suave"


def ambiente(theme):
    t = theme or ""
    if any(k in t for k in ("room", "cuarto", "cocina", "casaabu", "bath")):
        return None  # adentro no hace falta: la música alcanza
    if "desierto" in t:
        return "amb_noche" if "noche" in t else "amb_desierto"
    if "playa" in t or "beach" in t:
        return "amb_playa"
    if "nieve" in t or "snow" in t or "pueblo" in t:
        return "amb_nieve"
    if "rain" in t or "lluvia" in t:
        return "amb_lluvia"
    if "noche" in t or "night" in t:
        return "amb_noche"
    if "valle" in t:
        return "amb_valle"
    return "amb_plaza" if any(k in t for k in ("plaza", "meadow", "bosque")) else None


def _escena(sg, si, events, W=1920, H=1080):
    """La misma escena del mundo que arma el Painter (sin dibujarla)."""
    import episode as E
    if sg.get("kind") != "scene" or not sg.get("mundo") or sg.get("race"):
        return None
    evs = [dict(t=e["t"], dur=len(e["a"]) / E.SR, sp=e["sp"], text=e["text"]) for e in events if e["seg"] == si]
    st = sg.get("stage") or []
    esc = E.MW.Escena(sg["theme"], dict(sg["mundo"], accion=[i for i in st if i.get("mode") == "accion"], stage=st),
                      sg["chars"] + ["G:" + g for g in sg["guests"]], evs, sg["t0"], W, H, label=str(sg.get("key", si)))
    esc.desde_inicio = bool(sg.get("plano_desde_inicio"))
    return esc if esc.ok else None


def _se_ve(esc, who, t, W=1920, H=1080):
    """¿Entra en el cuadro, con la cámara y el acercamiento de ese momento?"""
    if esc._escondido(who, t):
        return False
    V = esc.vistas[esc.vista_at(t)[0]]
    ox = esc.ox_at(V, t) if esc.sigue(V) else None
    x, y = esc._track_raw(who, t)[:2]
    u, v, z = V.project((x, y, V.piso + esc.elev(who, t)), W, H, ox)
    if z < 0.6:
        return False
    s = esc.seguimiento(t, W, H, ox)
    if s:
        cx, cy, zz = s
        u, v = (u - cx) * zz + W / 2, (v - cy) * zz + H / 2
    alto = 1.3 * V.ppu(z, W, H) * (s[2] if s else 1.0)
    return -0.05 * W < u < 1.05 * W and v > 0 and v - alto < H


def _pasos(sg, esc):
    out, suelo = [], piso(sg.get("theme"))
    for who, tr in esc.tracks.items():
        key = who[2:] if who.startswith("G:") else who
        alto = esc.alto.get(key, 1.3)
        gig = key.startswith(GIGANTES)
        for s in tr["segs"]:
            a, b, L = s["t0"], min(s["t1"], sg["t1"]), float(s["L"][-1])
            if s.get("juego"):
                out += _juego(s["juego"], who, esc)
                continue
            if b - a < 0.2 or L < 0.3 or s.get("wk", {}).get("cae"):
                continue
            if s["vuela"] or key in VUELAN or esc._vuela(who) > 0.05:
                nom = VUELAN.get(key)
                if nom and L > 1.0 and _se_ve(esc, who, a + 0.3):
                    out.append((a, nom, VOL[nom]))
                continue
            # la misma cuenta de fase que mundo_places: una pisada por cada vuelta entera de «phase»
            paso, ult, n = 0.32 * max(0.4, alto) * (3.0 if gig else 1.0), -9.0, 0
            cada = 0.42 if gig else (0.16 if s["correr"] else 0.24)  # nunca más seguido que esto: que no ametralle
            t, prev = a, None
            while t < b:
                f = math.floor(esc._track_raw(who, t)[4] / paso)
                if prev is not None and f != prev and t - ult >= cada:
                    ult, n = t, n + 1
                    if _se_ve(esc, who, t):
                        nom = "paso_gigante" if gig else "paso_gordito" if key == "TOTO" and suelo == "paso_suave" else suelo
                        lejos = max(0.45, 1 - 0.05 * n)  # en las caminatas largas se van apagando: el oído ya entendió
                        out.append((t, nom, VOL.get(nom, 0.32) * lejos * (0.85 + 0.3 * (n % 2))))
                        if key == "ABU" and n % 2:
                            out.append((t + 0.09, "baston", VOL["baston"] * lejos))
                prev = f
                t += 1 / 60
    # solo lo que pasa dentro de la escena (quien empieza ya arriba del tobogán «subió» antes de que se vea)
    return [x for x in out if sg["t0"] - 0.05 <= x[0] < sg["t1"] - 0.1]


def _juego(j, who, esc):
    import juegos as JG
    out, n = [], j["nombre"]
    if n in ("tobogan", "casa_arbol"):
        t = j["t0"]
        while t < j["t0"] + (j.get("sube") or JG.SUBE) - 1.0:  # una subida larga suena de a ratos
            out.append((t, "trepar", VOL["trepar"]))
            t += 3.2
        if n == "tobogan" and not j.get("vuelve"):
            out.append((max(j["t0"], j["t1"] - JG.BAJA - 0.5 + 0.1), "deslizar", VOL["deslizar"]))
    elif n.startswith(("hamaca", "columpio")):
        t = j["t0"] + JG.HOP + 0.4
        while t < min(j["fin"], j["t0"] + 8):
            out.append((t, "columpio", VOL["columpio"]))
            t += 2.4
    return [x for x in out if _se_ve(esc, who, x[0] + 0.2)]


def plan(segs, events, manual):
    """manual: [(t, nombre, vol)] de siempre (guion y automáticos viejos). Devuelve la lista completa, ordenada."""
    import acciones as AC
    out = []
    for si, sg in enumerate(segs):
        if sg.get("kind") == "album":  # el Libro de Descubrimientos: se da vuelta la hoja, se pega la figurita y brilla (2/1: antes, 25 s sin un solo sonido)
            ts = [e["t"] for e in events if e["seg"] == si] or [sg["t0"]]
            out += [(sg["t0"] + 0.15, "papel", 0.8), (ts[0] + 0.9, "plop", 0.8), (ts[0] + 1.3, "ding", 0.7)]
            out += [(t + 0.1, "brillito", 0.5) for t in ts[1:]]
            continue
        esc = _escena(sg, si, events)
        if esc is not None and ajuste(sg, "pasos", True):
            out += _pasos(sg, esc)
        evs = [dict(t=e["t"], dur=len(e["a"]) / 44100) for e in events if e["seg"] == si and not e.get("mute")]
        if ajuste(sg, "materiales", True):
            todas = [dict(t=e["t"], dur=len(e["a"]) / 44100, text=e["text"], sp=e["sp"]) for e in events if e["seg"] == si]
            out += MT.golpes(sg, esc, todas)
            lg = MT.lugar(sg.get("theme"))
            if lg and not sg.get("clip"):  # lo que hace el lugar, en los respiros
                t = sg["t0"] + 2.0 + (si % 3)
                while t < sg["t1"] - 1.0:
                    if not any(e["t"] - 0.1 < t + 0.3 < e["t"] + e["dur"] for e in todas):
                        out.append((t, lg[0], lg[2]))
                        t += lg[1]
                    t += 0.25
        for it in sg.get("stage") or []:
            if it.get("mode") != "accion" or not evs:
                continue
            if it.get("que") == "carcajada" and it.get("who") in VOCES:
                nom, vol = "voz_risa_" + it["who"].lower(), 0.9
            elif it.get("que") in ACCION:
                nom, vol = ACCION[it["que"]]
            else:
                continue
            a, b = AC.ventana(it, evs)
            who = it.get("who")
            if esc is not None and who in esc.tracks and not _se_ve(esc, who, a + 0.3):
                continue
            veces = 3 if nom == "aplauso" and not sg.get("clip") else 1
            for k in range(veces):  # los que duran: se repiten un poco, no toda la frase
                t = a + 0.1 + k * 1.3
                if k and t > b - 0.2:
                    break
                out.append((t, nom, vol * (1 - 0.2 * k)))
    habla = [(e["t"] - 0.05, e["t"] + len(e["a"]) / 44100) for e in events if not e.get("mute")]
    out = [(t, n, v * (0.6 if any(a <= t <= b for a, b in habla) else 1.0)) for t, n, v in out]  # encima de una voz, más bajito
    fijos = [(t, base(n)) for t, n, _ in manual]
    out = [x for x in out if not any(abs(x[0] - t) < 0.5 and (n == base(x[1]) or n == "pasos" and x[1].startswith("paso_"))
                                     for t, n in fijos)]
    return rotar(sorted(ralear(sorted(out)) + list(manual)))


def ralear(out):
    """Que no aturda: dos que hacen lo mismo a la vez suenan una sola vez, y las pisadas de varios no se amontonan."""
    res, ult = [], {}
    for t, nom, vol in out:
        paso = nom.startswith("paso_")
        k = "paso" if paso else "roce" if nom.startswith("roce_") else nom
        espera = 0.09 if paso else 35.0 if nom in ("goteo", "burbuja_lava", "chispas_fuego") else 5.0 if nom.startswith("roce_") else 0.16 if nom.startswith(GOLPE) else 10.0 if nom == "saltito" else 8.0 if nom == "temblor" else 0.3 if nom == "baston" else 2.0 if nom == "columpio" else 1.2 if nom == "aplauso" else 3.0
        if t - ult.get(k, -99) < espera:
            continue
        ult[k] = t
        res.append((t, nom, vol))
    return res


def tono(x, i, nom):
    """El mismo efecto nunca suena idéntico: cada vez un poquito más agudo o más grave (hasta 7 %)."""
    if nom.startswith(("voz_", "amb_", "tada", "ding", "campan")):
        return x
    k = 1 + (0.0, 0.05, -0.05, 0.02, -0.03, 0.07, -0.07)[i % 7]
    return np.interp(np.arange(0, len(x) - 1, k), np.arange(len(x)), x).astype(np.float32)


def base(nom):
    return next((b for b, v in VARIANTES.items() if nom in v), nom)


def rotar(res):
    cuenta, fin = {}, []
    for t, nom, vol in res:
        if nom in VARIANTES:  # solo el nombre general rota; «boing3» escrito a mano queda como está
            k = cuenta[nom] = cuenta.get(nom, -1) + 1
            nom = VARIANTES[nom][k % len(VARIANTES[nom])]
        fin.append((t, nom, vol))
    return fin


def colchon(segs, nsamp, duck, ref, leer, suave, sr=44100):
    """El ambiente de cada lugar, en loop, con fundidos de un segundo y más bajo cuando alguien habla."""
    out, sel = np.zeros(nsamp, np.float32), {}
    for sg in segs:
        if sg.get("clip") or sg.get("kind") != "scene":
            continue
        nom = ajuste(sg, "ambiente", ambiente(sg.get("theme")))
        for q in (nom, MT.segundo_ambiente(sg.get("theme")) if ajuste(sg, "ambiente", "x") == "x" else None):
            if q:
                sel.setdefault(q, np.zeros(nsamp, np.float32))[int(sg["t0"] * sr):int(sg["t1"] * sr)] = 0.7 if q != nom else 1
    g = ref * 10 ** ((DB_AMB + (DB_AMB_VOZ - DB_AMB) * duck) / 20)
    for nom, env in sel.items():
        x = leer(nom)
        if nom in ("amb_fuego", "amb_lava", "amb_viento"):  # grabados a otro volumen: parejos con los demás (amb_plaza = 0,033)
            x = x * min(3.0, 0.033 * float(np.abs(x).max() or 1) / 0.9 / max(1e-4, float(np.sqrt(np.mean(x ** 2)))))
        out += np.tile(x, nsamp // len(x) + 1)[:nsamp] * suave(env, 1.0) * g
    return out

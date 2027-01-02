"""Acciones de los personajes: que se haga lo que se dice (dict(mode="accion", ...) en staging.py / eps_*.py).

    dict(mode="accion", who="PIPO" | "TOTO" | "LULA" | "ZUMBI" | "ABU" | "G:Koala", que=TIPO, frm=frase,
         hasta=frase_final (opcional, por defecto frm), hacia="TOTO" | "G:Koala" | lugar del mundo | "cielo" |
         nombre de un objeto de la escena (opcional), delay=segundos (opcional))

La acción empieza cuando empieza la frase «frm» y dura hasta que termina la frase «hasta». Las sostenidas entran y
salen suave (fundido de la pose); las de una vez (girar, caer, saltar_alto, bostezar) duran lo suyo desde que empieza
la frase. Varias acciones del mismo personaje en la misma frase se combinan (mirar_camara + bostezar, dormir +
abrazar). Tipos:

- "cabeza_abajo": queda invertido (da la vuelta saltando y se apoya en la cabeza, «la vertical») con un balanceo
  suave; con colgado=True queda colgado en el aire (como un murciélago de una rama) a la altura de su cabeza.
- "girar":        una vuelta completa sobre sí mismo (se aplasta de costado, se espeja a la mitad) con un saltito.
- "senalar":      Bombolín estira el brazo del lado de «hacia» apuntando ahí; los demás (sin brazos articulados) se
                  inclinan y se estiran hacia allá. Todos lo miran. «hacia»="cielo" apunta arriba.
- "brazos_arriba": los dos brazos arriba con saltitos de festejo (sin brazos: saltitos y se estira).
- "estirarse":    brazos arriba lento, el cuerpo se alarga, ojos cerrados (al despertarse o con sueño).
- "bostezar":     boca abierta sostenida ~1 s, ojos cerrados, brazos un poco arriba, se estira.
- "dormir":       ojos cerrados, respiración lenta, cabeza ladeada, letras «Z» que suben; no salta al hablar.
- "abrazar":      se acerca a «hacia» hasta tocarlo (sin atravesarlo) con los brazos adelante y ojos felices
                  cerrados; si «hacia» es un objeto que lleva pegado (el peluche), lo aprieta contra el cuerpo.
- "taparse":      se tapa las orejas con las manos (aprieta los ojos cada tanto).
- "agacharse":    se achica en alto ~25 % y vuelve.
- "recoger":      se agacha a agarrar o dejar algo y se endereza (1 s); la ponen solos los objetos vivos (vivos.py).
- "patear":       toma impulso para atrás y patea hacia «lado» (+1 derecha, −1 izquierda de la pantalla); el pie
                  toca la pelota a los 0,3 s (la ponen solos los objetos vivos con el verbo «patea»).
- "alcanzar":     estira los brazos hacia adelante a la altura de una mesa, sin agacharse (objeto arriba de un mueble).
- "esconderse":   detrás de «hacia» si es un personaje (se corre detrás y queda tapado), o hacia un lugar del mundo
                  (camina hasta ahí y queda escondido); sin «hacia», se achica, se tapa con los brazos y tiembla.
- "temblar":      vibración pequeña y rápida (miedo o frío).
- "caer":         tropieza, cae de costado, se aplasta al tocar el piso (con estrellitas), rebota y se levanta.
- "saltar_alto":  salto grande: se agacha, se estira en el aire y se aplasta al caer.
- "mirar_camara": mira al espectador (pupilas al frente, cabeza derecha) y la cámara va a primer plano suyo.
- "saltitos":     saltitos cortos al compás (¡pum, pum, pum!, ¡tip, tap!), con aplastamiento al caer.
- "aplaudir":     brazos que van y vienen al compás con un rebote chiquito (¡plas, plas!).
- "balancearse":  se mece de un lado al otro al compás (despacito, canción de cuna).

- "sentarse":     se sienta (Bombolín, Toto, Abu: pies para adelante, 3d/poses.py; las que vuelan bajan un poco). Sigue
                  hablando y mirando. alto=unidades del mundo: sentado sobre algo (cama, banco, hamaca).
- "rodar":        Toto rueda como una pelota (con WALK: avanza rodando; quieto: una vuelta en el lugar).
- "caparazon":    Abu se guarda en el caparazón; asoma=True: queda asomada y puede hablar.
- "empujar":      de perfil, inclinado contra «hacia» y con los brazos adelante (el objeto se mueve con el verbo
                  "empuja" de vivos.py).
- "trepar":       de espaldas, sube una escalera alternando brazos y pies; alto=unidades que sube (con hasta=).
- "asomarse":     sale de costado desde atrás de algo, espía y vuelve (lado=+1 derecha, −1 izquierda).
Pasos de baile (27/12), al compás (bpm= de la canción; desfase=pulsos para que uno entre después del otro):
- "paso":         paso al costado: va, junta, vuelve y junta, levantando el pie y con los brazos que acompañan.
- "meneo":        mueve la cadera de un lado al otro y se aplasta en cada golpe.
- "palmas":       palmas por encima de la cabeza (sin brazos: se estira y rebota).
- "ola":          se agacha y sube con los brazos en alto; con desfase= 0, 1, 2… la ola pasa de uno a otro.
- "bajito":       baila agachado, sin poner cara triste («agacharse» pone cara triste).
- "carcajada":    se ríe con todo el cuerpo: se echa para atrás y rebota.

Gestos del 1/1/2027:
- "llorar":       llanto con lágrimas que saltan (lagrimas.py), cara triste y los hombros que se sacuden.
- "puchero":      una sola lágrima que resbala, cabeza gacha.
- "pensar":       cabeza ladeada, mira arriba a un costado y se lleva la mano a la cara («mmm…»).
- "decir_no" / "decir_si": niega o asiente todo lo que dura la frase (las palabras «no» y «sí» ya lo hacen solas: gestos.py).
- "saludar":      mueve la mano en alto; sin brazos, se hamaca contento.
- "cansado":      jadea encorvado, con los brazos colgando.
- "mirar_arriba" / "mirar_abajo": cabeza y ojos para allá (con hacia= mira justo ese punto).
- "beso":         se inclina hacia «hacia», da un beso y salen corazones.
- "escuchar":     se inclina hacia «hacia» con la mano en la oreja, quieto. "oler": se acerca y olfatea en tres tiempos.
- "respingo":     susto cortito: se encoge, salta con los brazos abiertos y cae aplastándose (0,95 s). "asombro": se estira hacia
                  «hacia» con las manos en la cara. "asco": se echa para atrás, aprieta los ojos y niega (un olor feo).
- "apoyarse":     se recuesta contra «hacia» (pared, árbol, cofre, un amigo) con un brazo apoyado; lado=-1/+1 si no hay «hacia».
- "jalar":        tira de algo que está en «hacia»: se echa para atrás a tirones, con los brazos adelante.

palabra=n (opcional): la acción empieza en la palabra n de la frase frm (0 = la primera), con los tiempos de cada
palabra (las canciones los tienen por la alineación); sin tiempos, empieza con la frase.

Este módulo solo calcula la pose (desplazamientos, escalas, giro, ojos, boca, brazos); episode.py la aplica.
"""
import math

# tipo: (duración de una vez en s, o None = dura la ventana de frases), entrada, salida
TIPOS = {
    "cabeza_abajo": (None, 0.5, 0.45),
    "girar": (0.9, 0.0, 0.0),
    "senalar": (None, 0.25, 0.3),
    "brazos_arriba": (None, 0.2, 0.3),
    "estirarse": (None, 0.9, 0.5),
    "taparse": (None, 0.3, 0.35),  # las manos a los costados de la cabeza: se tapa las orejas (31/12)
    "bostezar": (1.7, 0.0, 0.0),
    "soplar": (0.55, 0.0, 0.0),  # un «fu»: se infla, redondea la boca y se estira hacia adelante (con CARA «sorpresa»; palabra=n en canciones)
    "dormir": (None, 0.6, 0.5),
    "abrazar": (None, 0.45, 0.4),
    "agacharse": (None, 0.3, 0.3),
    "recoger": (1.0, 0.0, 0.0),  # se agacha a agarrar (o dejar) algo y vuelve (la usan los objetos vivos)
    "alcanzar": (1.0, 0.0, 0.0),
    "patear": (0.8, 0.0, 0.0),  # impulso (0–0,25 s), patada (contacto a los 0,3 s) y vuelve  # agarra (o deja) algo arriba de un mueble, sin agacharse
    "esconderse": (None, 0.35, 0.35),
    "temblar": (None, 0.12, 0.2),
    "caer": (1.7, 0.0, 0.0),
    "saltar_alto": (1.0, 0.0, 0.0),
    "mirar_camara": (None, 0.2, 0.25),
    "estornudar": (1.5, 0.0, 0.0),  # se echa para atrás y ¡achís!: se sacude hacia adelante y queda temblequeando
    # para las canciones (11/12): se sostienen mientras dura la frase, al compás (it["bpm"], por defecto 112)
    "saltitos": (None, 0.1, 0.2),
    "sentarse": (None, 0.45, 0.45),
    "rodar": (None, 0.15, 0.2),
    "caparazon": (None, 0.55, 0.6),
    "empujar": (None, 0.3, 0.3),
    "trepar": (None, 0.3, 0.3),
    "asomarse": (None, 0.45, 0.35),
    "carcajada": (None, 0.25, 0.35),
    "aplaudir": (None, 0.1, 0.2),
    "balancearse": (None, 0.3, 0.4),
    "paso": (None, 0.12, 0.2), "meneo": (None, 0.12, 0.2), "palmas": (None, 0.12, 0.2), "ola": (None, 0.12, 0.2),
    "bajito": (None, 0.25, 0.25),
    # gestos del 1/1/2027 (auditoría de guiones)
    "llorar": (None, 0.25, 0.5), "puchero": (None, 0.35, 0.5), "pensar": (None, 0.3, 0.3), "decir_no": (None, 0.12, 0.25),
    "decir_si": (None, 0.12, 0.25), "saludar": (None, 0.25, 0.3), "cansado": (None, 0.5, 0.5), "mirar_arriba": (None, 0.25, 0.3),
    "mirar_abajo": (None, 0.25, 0.3), "beso": (1.1, 0.0, 0.0), "escuchar": (None, 0.3, 0.3), "oler": (None, 0.3, 0.3),
    "jalar": (None, 0.25, 0.3),
    # 2/1/2027: reacciones del que escucha (las pone solas reacciones.py) y uso del lugar
    "respingo": (0.95, 0.0, 0.0), "asombro": (None, 0.3, 0.35), "asco": (None, 0.25, 0.35), "apoyarse": (None, 0.45, 0.4),
}
BAILE = ("paso", "meneo", "palmas", "ola", "bajito")
# trabajos con las manos (20/12, trabajos.py): se sostienen mientras dura la ventana, al ritmo de su golpe
for _q in ("amasar", "rodillo", "cortar", "recortar", "morder", "pintar", "pegar", "brillantina", "mezclar", "escribir",
           "frotar", "colgar", "atar"):
    TIPOS[_q] = (None, 0.25, 0.3)
TRABAJOS = ("amasar", "rodillo", "cortar", "recortar", "morder", "pintar", "pegar", "brillantina", "mezclar",
            "escribir", "frotar", "colgar", "atar")
# brazos de Bombolín (grados; 0 = colgando, 90 = de costado, 120 = arriba; más de 140 se meten detrás del cuerpo)
ARRIBA = 120.0
TAPARSE = 150.0


def suave(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def ventana(it, evs):
    """(t desde, t hasta) de la acción: desde que empieza la frase frm hasta que termina la frase hasta.
    evs = frases de la escena (dicts con t y dur), en orden."""
    if not evs:
        return None
    a = min(max(0, it.get("frm", 0)), len(evs) - 1)
    b = it.get("hasta", it.get("frm", 0))
    b = min(max(a, b if isinstance(b, int) else a), len(evs) - 1)
    ta = evs[a]["t"] - 0.05 + it.get("delay", 0.0)
    ws = evs[a].get("words")
    if it.get("palabra") is not None and ws:
        ta = ws[min(int(it["palabra"]), len(ws) - 1)][0] - 0.12 + it.get("delay", 0.0)
    tb = evs[b]["t"] + evs[b]["dur"]
    if it.get("que") == "empujar" and it.get("_dura"):  # empuja lo que dura el empujón (vivos.py)
        tb = ta + it["_dura"]
    return ta, tb


def estado(it, evs, tt):
    """None si la acción no está activa en tt; si no, dict(que, k = cuánto de la pose (0..1), p = avance de las de
    una vez (0..1), t = segundos desde que empezó, it)."""
    que = it.get("que")
    if que not in TIPOS:
        return None
    w = ventana(it, evs)
    if w is None:
        return None
    ta, tb = w
    dur, ent, sal = TIPOS[que]
    t = tt - ta
    if t < 0:
        return None
    if dur is not None:
        if t > dur:
            return None
        return dict(que=que, k=1.0, p=t / dur, t=t, it=it)
    if tt > tb + sal:
        return None
    k = suave(t / ent) if ent > 0 else 1.0
    if tt > tb:
        k *= 1 - suave((tt - tb) / sal)
    return dict(que=que, k=k, p=None, t=t, it=it)


def pose(estados, ctx):
    """Combina las acciones activas de un personaje. ctx: dict(hh = alto en px, dirx = hacia dónde está «hacia» en
    pantalla (-1..1, por acción), tdx = cuánto hay que correrse para tocar a «hacia» (px, por acción), brazos = si
    tiene brazos articulados, tt). Devuelve los cambios a aplicar (todos neutros si no hay acciones)."""
    hh = ctx["hh"]
    m = dict(dx=0.0, dy=0.0, sx=1.0, sy=1.0, rot=0.0, flip=False, ojos=False, boca=None, mirada=None, w_mirada=0.0,
             head=0.0, brazos=None, w_brazos=0.0, quieto=0.0, zzz=0.0, estrellas=0.0, camara=False, detras=None,
             invertido=False, colgado=0.0, apunta=None, sentado=0.0, toma=None, lado3d=None, alto=0.0, llora=0.0, besos=0.0)
    tt = ctx["tt"]

    def brazos(ra, rb, w):
        if w >= m["w_brazos"]:
            m["brazos"], m["w_brazos"] = (ra, rb), w

    def mirar(gx, gy, w):
        if w >= m["w_mirada"]:
            m["mirada"], m["w_mirada"] = (gx, gy), w

    for e in estados:
        q, k, p, t, it = e["que"], e["k"], e["p"], e["t"], e["it"]
        key = id(it)
        dirx = ctx.get("dirx", {}).get(key, 0.0)
        side = 1 if dirx >= 0 else -1
        if q == "cabeza_abajo":
            # media vuelta en el aire al entrar y al salir (sin meterse en el piso: se apoya lo de más abajo)
            m["rot"] += 180.0 * k + 5.0 * math.sin(tt * 2.2) * k
            m["dy"] += math.sin(math.pi * k) * 0.35 * hh if 0 < k < 1 else 0.0
            if it.get("colgado"):
                m["colgado"] = max(m["colgado"], k)
            m["invertido"] = m["invertido"] or k > 0.5
            m["quieto"] = max(m["quieto"], k)
        elif q == "girar":
            a = 2 * math.pi * suave(p)
            c = math.cos(a)
            m["sx"] *= max(0.06, abs(c))
            m["flip"] = m["flip"] ^ (c < 0)
            m["dy"] += math.sin(math.pi * p) * 0.14 * hh
            brazos(70.0, 70.0, math.sin(math.pi * p))
        elif q == "senalar":
            m["rot"] += -7.0 * side * k * (0 if ctx.get("con_brazos") else 1)  # sin brazos: se inclina hacia allá
            m["dx"] += 0.04 * hh * side * k * (0 if ctx.get("con_brazos") else 1)
            m["apunta"] = (key, k)
            tgt = ctx.get("mira", {}).get(key)
            if tgt:
                mirar(tgt[0], tgt[1], k)
        elif q == "brazos_arriba":
            brazos(ARRIBA, ARRIBA, k)
            m["dy"] += abs(math.sin(2 * math.pi * 1.6 * t)) * 0.07 * hh * k
            m["sy"] *= 1 + 0.04 * k
            mirar(0.0, -0.6, 0.5 * k)
        elif q == "taparse":
            brazos(TAPARSE, TAPARSE, k)
            m["sy"] *= 1 - 0.05 * k
            m["head"] += 3.0 * math.sin(tt * 5.0) * k
            m["ojos"] = m["ojos"] or (0.4 < k and (t % 1.6) > 1.0)
        elif q == "soplar":
            T = p * TIPOS["soplar"][0]
            inf = math.sin(math.pi * min(1.0, T / 0.24)) if T < 0.24 else 0.0
            e_ = suave((T - 0.12) / 0.10) * (1 - suave((T - 0.42) / 0.12))
            m["sx"] *= 1 + 0.07 * inf - 0.04 * e_
            m["sy"] *= 1 + 0.03 * inf - 0.02 * e_
            m["boca"] = 1 if 0.10 < T < 0.50 else 0
        elif q == "estirarse":
            brazos(ARRIBA * k, ARRIBA * k, k)
            m["sy"] *= 1 + 0.11 * k
            m["sx"] *= 1 - 0.05 * k
            m["ojos"] = m["ojos"] or k > 0.4
            m["quieto"] = max(m["quieto"], k)
        elif q == "bostezar":
            T = p * TIPOS["bostezar"][0]
            e_ = suave(T / 0.3) * (1 - suave((T - 1.25) / 0.45))
            m["boca"] = 1 if e_ > 0.25 else m["boca"]
            m["ojos"] = m["ojos"] or e_ > 0.3
            m["sy"] *= 1 + 0.07 * e_
            m["sx"] *= 1 - 0.03 * e_
            m["head"] += 6.0 * e_
            brazos(65.0 * e_, 65.0 * e_, e_)
            m["quieto"] = max(m["quieto"], e_)
        elif q == "dormir":
            m["ojos"] = m["ojos"] or k > 0.3
            r = math.sin(2 * math.pi * t / 3.2)
            m["sy"] *= 1 + 0.035 * r * k
            m["sx"] *= 1 - 0.015 * r * k
            m["head"] += 12.0 * k
            m["rot"] += 5.0 * k
            m["boca"] = 0 if m["boca"] is None else m["boca"]
            m["quieto"] = max(m["quieto"], k)
            m["zzz"] = max(m["zzz"], k if it.get("zetas", True) else 0.0)   # zetas=False: solo cierra los ojos
            brazos(0.0, 0.0, 0.6 * k)
        elif q in ("llorar", "puchero"):
            f = 1.0 if q == "llorar" else 0.35
            m["llora"] = max(m["llora"], k * f)
            if q == "llorar":  # sollozos: tres sacudidas y un suspiro
                u = (t * 0.62) % 1.0
                sol = abs(math.sin(math.pi * u * 4.0)) if u < 0.75 else 0.0
                m["sy"] *= 1 + (0.030 * sol - 0.03) * k
                m["rot"] += 2.2 * math.sin(tt * 6.0) * k
                m["head"] += 4.0 * math.sin(tt * 3.0) * k
                brazos(22.0 + 16 * sol, 22.0 + 16 * sol, 0.8 * k)
            else:
                m["sy"] *= 1 - 0.035 * k
                m["head"] += -7.0 * k
                mirar(0.0, 0.8, 0.9 * k)
        elif q == "pensar":
            l_ = it.get("lado", 1)
            m["head"] += -9.0 * l_ * k + 2.0 * math.sin(tt * 1.6) * k
            m["rot"] += 2.5 * l_ * math.sin(tt * 1.3) * k
            mirar(0.75 * l_, -0.85 + 0.15 * math.sin(tt * 1.1), k)
            brazos(*((8.0, 104.0 + 5 * math.sin(tt * 7.0)) if l_ > 0 else (104.0 + 5 * math.sin(tt * 7.0), 8.0)), k)
            m["quieto"] = max(m["quieto"], 0.7 * k)
        elif q in ("decir_no", "decir_si"):
            if q == "decir_no":
                x = math.sin(2 * math.pi * 2.1 * t)
                m["head"] += 9.0 * x * k
                m["rot"] += 4.0 * x * k
                mirar(0.8 * x, 0.0, k)
            else:
                x = 0.5 - 0.5 * math.cos(2 * math.pi * 2.3 * t)
                m["sy"] *= 1 - 0.055 * x * k
                mirar(0.0, -0.2 + 0.8 * x, k)
        elif q == "saludar":
            x = math.sin(2 * math.pi * 2.3 * t)
            l_ = it.get("lado", 1)
            brazos(*((8.0, 118.0 + 18.0 * x) if l_ > 0 else (118.0 + 18.0 * x, 8.0)), k)
            m["rot"] += (2.0 if ctx.get("con_brazos") else 8.0) * x * k
            m["head"] += 4.0 * math.sin(2 * math.pi * 1.1 * t) * k
            m["dy"] += 0.02 * hh * abs(x) * k
        elif q == "cansado":
            x = math.sin(2 * math.pi * 1.5 * t)
            m["sy"] *= 1 + (-0.075 + 0.030 * x) * k
            m["sx"] *= 1 + (0.030 + 0.012 * x) * k
            m["head"] += -8.0 * k
            m["boca"] = (1 if x > 0 else 0) if k > 0.5 and m["boca"] is None else m["boca"]
            brazos(4.0, 4.0, k)
            m["quieto"] = max(m["quieto"], 0.8 * k)
        elif q in ("mirar_arriba", "mirar_abajo"):
            g = ctx.get("mira", {}).get(key)
            a_ = -1.0 if q == "mirar_arriba" else 1.0
            mirar(g[0] if g else 0.0, a_ if not g else max(-1.0, min(1.0, g[1] + 0.4 * a_)), k)
            m["sy"] *= 1 + (0.035 if a_ < 0 else -0.05) * k
            m["head"] += -5.0 * (g[0] if g else 0.4) * k
            m["quieto"] = max(m["quieto"], 0.6 * k)
        elif q == "beso":
            T = p * TIPOS["beso"][0]
            e_ = suave(T / 0.35) * (1 - suave((T - 0.65) / 0.4))
            m["rot"] += -11.0 * side * e_
            m["dx"] += 0.09 * hh * side * e_
            m["ojos"] = m["ojos"] or e_ > 0.5
            m["boca"] = 1 if 0.30 < T < 0.62 else 0
            m["sx"] *= 1 - 0.03 * e_
            m["besos"] = max(m["besos"], max(0.0, T - 0.5))
        elif q == "escuchar":
            m["rot"] += -9.0 * side * k
            m["head"] += -8.0 * side * k
            mirar(0.9 * side, -0.5 + 0.1 * math.sin(tt * 2.0), k)
            brazos(*((6.0, 112.0) if side > 0 else (112.0, 6.0)), k)
            m["quieto"] = max(m["quieto"], k)
        elif q == "oler":
            x = max(0.0, math.sin(2 * math.pi * 2.6 * t)) * (1 if (t % 1.5) < 1.15 else 0)
            m["rot"] += -8.0 * side * k
            m["dx"] += 0.05 * hh * side * k
            m["sy"] *= 1 + 0.030 * x * k
            m["ojos"] = m["ojos"] or (k > 0.6 and (t % 1.5) < 1.15)
            m["quieto"] = max(m["quieto"], k)
        elif q == "jalar":
            u = (t % 0.9) / 0.9
            x = suave(u / 0.35) * (1 - suave((u - 0.6) / 0.4))
            m["rot"] += (6.0 + 11.0 * x) * side * k
            m["dx"] += -0.05 * hh * x * side * k
            m["sy"] *= 1 - 0.04 * x * k
            brazos(*((20.0, 88.0) if side > 0 else (88.0, 20.0)), k)
            mirar(0.9 * side, 0.1, k)
            m["quieto"] = max(m["quieto"], k)
        elif q == "respingo":
            T = t
            enc = suave(T / 0.09) * (1 - suave((T - 0.09) / 0.07))
            sal = math.sin(math.pi * min(1.0, max(0.0, (T - 0.13) / 0.34)))
            cae = math.exp(-9 * (T - 0.47)) * math.cos(20 * (T - 0.47)) if T > 0.47 else 0.0
            m["sy"] *= 1 - 0.13 * enc + 0.10 * sal - 0.11 * cae
            m["sx"] *= 1 + 0.07 * enc - 0.05 * sal + 0.07 * cae
            m["dy"] += 0.17 * hh * sal * float(it.get("fuerza", 1.0))
            at_ = suave((T - 0.10) / 0.2) * (1 - suave((T - 0.75) / 0.2))  # queda un poquito corrido hacia atrás y vuelve
            m["dx"] += -0.07 * hh * side * at_
            m["rot"] += 6.0 * side * at_
            brazos(96.0, 96.0, suave((T - 0.08) / 0.1) * (1 - suave((T - 0.55) / 0.35)))
        elif q == "asombro":
            m["sy"] *= 1 + (0.055 + 0.008 * math.sin(tt * 4.0)) * k
            m["sx"] *= 1 - 0.025 * k
            m["rot"] += -5.0 * side * k * (1 if key in ctx.get("dirx", {}) else 0)
            g = ctx.get("mira", {}).get(key)
            if g:
                mirar(g[0], g[1], k)
            brazos(112.0, 112.0, k)
            m["quieto"] = max(m["quieto"], 0.8 * k)
        elif q == "asco":
            x = math.sin(2 * math.pi * 1.9 * t)
            m["rot"] += 7.0 * side * k
            m["dx"] += -0.05 * hh * side * k
            m["head"] += 7.0 * x * k
            m["ojos"] = m["ojos"] or (k > 0.5 and (t % 1.7) < 1.1)
            m["sy"] *= 1 - 0.05 * k
            brazos(*((102.0, 30.0) if side < 0 else (30.0, 102.0)), k)
        elif q == "apoyarse":
            l_ = it["lado"] if it.get("lado") else side
            m["rot"] += -(10.5 + 0.7 * math.sin(tt * 1.5)) * l_ * k
            m["dx"] += ctx["tdx"].get(key, 0.05 * hh * l_) * k if ctx.get("tdx") is not None else 0.05 * hh * l_ * k
            m["head"] += 6.0 * l_ * k
            brazos(*((16.0, 92.0) if l_ > 0 else (92.0, 16.0)), k)
            m["quieto"] = max(m["quieto"], 0.75 * k)
        elif q == "abrazar":
            m["dx"] += ctx.get("tdx", {}).get(key, 0.0) * k
            m["rot"] += -5.0 * side * k if ctx.get("tdx", {}).get(key) else 0.0
            if ctx.get("de_costado", {}).get(key):  # mejilla con mejilla: el brazo de ese lado rodea al otro
                brazos(98.0 if side < 0 else 40.0, 98.0 if side > 0 else 40.0, k)
                m["head"] += -7.0 * side * k
            else:
                brazos(75.0, 75.0, k)
            m["ojos"] = m["ojos"] or k > 0.7
            m["sy"] *= 1 - 0.03 * k * (0.5 + 0.5 * math.sin(t * 5))
        elif q == "recoger":  # baja, toma o deja el objeto (a la mitad) y se endereza
            kk = math.sin(math.pi * min(1.0, e["p"]))
            m["sy"] *= 1 - 0.22 * kk
            m["sx"] *= 1 + 0.08 * kk
            brazos(35.0, 35.0, kk)
        elif q == "patear":
            T = p * TIPOS["patear"][0]
            sd = it.get("lado") or 1
            if T < 0.25:  # se echa para atrás y se agacha un poquito (toma impulso)
                u = suave(T / 0.25)
                m["rot"] += 9.0 * sd * u
                m["dx"] -= 0.04 * hh * sd * u
                m["sy"] *= 1 - 0.06 * u
            elif T < 0.4:  # ¡patada!: se tira para adelante y se estira
                u = (T - 0.25) / 0.15
                m["rot"] += 9.0 * sd + (-21.0 * sd) * u
                m["dx"] += (-0.04 + 0.14 * u) * hh * sd
                m["sy"] *= 0.94 + 0.12 * u
                m["pie"] = (sd, u)
            else:  # vuelve a su lugar
                u = suave((T - 0.4) / 0.4)
                m["rot"] += -12.0 * sd * (1 - u)
                m["dx"] += 0.10 * hh * sd * (1 - u)
                m["sy"] *= 1.06 - 0.06 * u
                m["pie"] = (sd, 1 - u)
            brazos(70.0, 70.0, 0.8 if 0.25 <= T < 0.6 else 0.3)
        elif q == "alcanzar":  # se estira un poquito y adelanta los brazos
            kk = math.sin(math.pi * min(1.0, e["p"]))
            m["sy"] *= 1 + 0.04 * kk
            brazos(60.0, 60.0, kk)
        elif q == "agacharse":
            m["sy"] *= 1 - 0.25 * k
            m["sx"] *= 1 + 0.10 * k
        elif q == "esconderse":
            tdx = ctx.get("tdx", {}).get(key)
            if tdx is not None and ctx.get("detras", {}).get(key):
                m["dx"] += tdx * k
                m["detras"] = (ctx["detras"][key], k)
                m["sy"] *= 1 - 0.12 * k
            else:
                m["sy"] *= 1 - 0.18 * k
                m["sx"] *= 1 + 0.06 * k
                brazos(105.0, 105.0, k)
                m["ojos"] = m["ojos"] or k > 0.5
                m["dx"] += 0.008 * hh * math.sin(2 * math.pi * 15 * t) * k
        elif q == "temblar":
            hz, am = it.get("hz", 17), it.get("amp", 1.0)  # en primer plano: hz=9, amp=0.6 (a 17 parece un parpadeo del video)
            vdx, vrot = 0.016 * hh * am * math.sin(2 * math.pi * hz * t) * k, 1.8 * am * math.sin(2 * math.pi * hz * 0.65 * t) * k
            m["dx"] += vdx
            m["rot"] += vrot
            m["vib"] = (m.get("vib", (0.0, 0.0))[0] + vdx, m.get("vib", (0.0, 0.0))[1] + vrot)  # la cámara no lo sigue
            m["sy"] *= 1 - 0.02 * k
        elif q == "caer":
            T = p * TIPOS["caer"][0]
            sd = it.get("lado") or (side if key in ctx.get("dirx", {}) else 1)  # lado=-1: se cae a la izquierda
            if T < 0.12:  # tropieza: se va para atrás
                u = T / 0.12
                m["rot"] += 12.0 * sd * suave(u)
                m["dx"] -= 0.05 * hh * sd * suave(u)
            elif T < 0.42:  # se cae de costado
                u = (T - 0.12) / 0.30
                # 2/1/2027: más de dibujo animado: sale despedido, queda un instante arriba estirado y recién ahí cae
                m["rot"] += 12.0 * sd + (-95.0 * sd - 12.0 * sd) * u ** 2.7
                m["dx"] += (-0.05 + 0.25 * u) * hh * sd
                m["dy"] += (1 - abs(2 * u - 1) ** 3.2) * 0.24 * hh
                m["sy"] *= 1 + 0.11 * math.sin(math.pi * u)
                m["sx"] *= 1 - 0.06 * math.sin(math.pi * u)
            elif T < 1.05:  # en el piso: se aplasta, rebota, estrellitas
                u = (T - 0.42) / 0.63
                m["rot"] += -95.0 * sd
                m["dx"] += 0.20 * hh * sd
                sq = math.exp(-u * 5) * math.cos(u * 14)
                m["sy"] *= 1 - 0.32 * sq
                m["sx"] *= 1 + 0.27 * sq
                m["dy"] += max(0.0, math.sin(math.pi * (u - 0.2) / 0.35)) * 0.10 * hh if 0.2 < u < 0.55 else 0.0
                m["ojos"] = m["ojos"] or u < 0.6
                m["boca"] = 1 if u < 0.35 else m["boca"]
                m["estrellas"] = max(m["estrellas"], min(1.0, u * 4) * (1 - suave((u - 0.7) / 0.3)))
            else:  # se levanta de un saltito
                u = (T - 1.05) / 0.65
                m["rot"] += -95.0 * sd * (1 - suave(u / 0.6))
                m["dx"] += 0.20 * hh * sd * (1 - suave(u))
                m["dy"] += math.sin(math.pi * min(1.0, u / 0.7)) * 0.12 * hh
                if u > 0.75:
                    s = math.sin(math.pi * (u - 0.75) / 0.25)
                    m["sy"] *= 1 - 0.10 * s
                    m["sx"] *= 1 + 0.08 * s
            m["quieto"] = 1.0
            brazos(90.0, 90.0, 1.0 if 0.12 < T < 1.3 else 0.0)
        elif q == "estornudar":
            T = p * TIPOS["estornudar"][0]
            if T < 0.22:  # junta aire: para atrás y se estira
                u = suave(T / 0.22)
                m["rot"] += 6.0 * u
                m["sy"] *= 1 + 0.10 * u
                m["sx"] *= 1 - 0.05 * u
            elif T < 0.34:  # ¡ACHÍS!: se sacude, se aplasta y despega del piso
                u = (T - 0.22) / 0.12
                m["rot"] += 6.0 - 17.0 * u
                m["sy"] *= 1.10 - 0.28 * u
                m["sx"] *= 0.95 + 0.20 * u
            else:  # vuelve con un temblequeo que se apaga
                u = (T - 0.34) / 1.16
                k_ = math.exp(-4.0 * u) * math.cos(u * 26)
                m["rot"] += -11.0 * k_
                m["sy"] *= 1 - 0.18 * k_
                m["sx"] *= 1 + 0.15 * k_
                m["dy"] += max(0.0, math.sin(math.pi * u / 0.2)) * 0.06 * hh if u < 0.2 else 0.0
            m["ojos"] = m["ojos"] or T < 0.9
            m["boca"] = 1 if T < 0.6 else m["boca"]
            m["quieto"] = 1.0
        elif q == "saltar_alto":
            T = p * TIPOS["saltar_alto"][0]
            if T < 0.15:
                s = math.sin(math.pi * T / 0.3)
                m["sy"] *= 1 - 0.20 * s
                m["sx"] *= 1 + 0.12 * s
            elif T < 0.72:
                u = (T - 0.15) / 0.57
                m["dy"] += 4 * u * (1 - u) * 0.60 * hh
                m["sy"] *= 1 + 0.14 * (1 - u)
                m["sx"] *= 1 - 0.07 * (1 - u)
                brazos(ARRIBA, ARRIBA, math.sin(math.pi * u))
            else:
                u = (T - 0.72) / 0.28
                s = math.sin(math.pi * u)
                m["sy"] *= 1 - 0.20 * s
                m["sx"] *= 1 + 0.14 * s
            m["quieto"] = 1.0
        elif q in ("saltitos", "aplaudir", "balancearse"):
            beat = 60.0 / float(it.get("bpm") or 112)
            ph = (t / beat) % 1.0
            if q == "saltitos":
                m["dy"] += math.sin(math.pi * ph) * 0.13 * hh * k
                sq = max(0.0, 1 - ph / 0.18) if ph < 0.18 else 0.0
                m["sy"] *= 1 - 0.10 * sq * k
                m["sx"] *= 1 + 0.07 * sq * k
                brazos(55.0, 55.0, 0.6 * k)
            elif q == "aplaudir":
                a_ = 50.0 + 40.0 * abs(math.cos(math.pi * t / beat))
                brazos(a_, a_, k)
                m["dy"] += math.sin(math.pi * ph) * 0.03 * hh * k
            else:
                m["rot"] += 7.0 * math.sin(math.pi * t / beat) * k
                m["dx"] += 0.02 * hh * math.sin(math.pi * t / beat) * k
        elif q in BAILE:
            b = max(0.0, t * float(it.get("bpm") or 112) / 60 - it.get("desfase", 0.0))  # pulsos desde que empezó
            fr = b % 1.0
            golpe = math.exp(-5 * fr)  # 1 en el golpe y se apaga: el paso «cae» en el ritmo
            m["quieto"] = max(m["quieto"], 0.8 * k)
            if q == "paso":
                # recorrido: 0 → +1 → 0 → −1 → 0 …, un pulso por tramo, con arranque y freno suaves
                ps = (0.0, 1.0, 0.0, -1.0, 0.0)
                j = int(b) % 4
                x_ = ps[j] + (ps[j + 1] - ps[j]) * suave(fr / 0.7)
                sd = 1 if j in (0, 3) else -1  # hacia dónde va
                sube = math.sin(math.pi * min(1.0, fr / 0.7))
                m["dx"] += 0.2 * hh * x_ * it.get("amplitud", 1.0) * k
                m["dy"] += 0.07 * hh * sube * k
                m["rot"] += -6.0 * sd * sube * k
                m["sy"] *= 1 - 0.07 * golpe * k
                m["sx"] *= 1 + 0.05 * golpe * k
                m["pie"] = (sd, 0.9 * sube * k, "paso")
                brazos(55.0 + 40.0 * sd * sube, 55.0 - 40.0 * sd * sube, k)
            elif q == "meneo":
                s_ = math.sin(math.pi * b)
                m["rot"] += 11.0 * s_ * k
                m["dx"] += 0.06 * hh * s_ * k
                m["sy"] *= 1 - 0.09 * abs(math.cos(math.pi * b)) * k
                m["sx"] *= 1 + 0.07 * abs(math.cos(math.pi * b)) * k
                m["head"] += -9.0 * s_ * k
                brazos(72.0 + 24.0 * s_, 72.0 - 24.0 * s_, k)
            elif q == "palmas":
                a_ = 96.0 + 34.0 * abs(math.cos(math.pi * b))
                brazos(a_, a_, k)
                m["dy"] += 0.10 * hh * math.sin(math.pi * fr) * k
                m["sy"] *= 1 + (0.07 * math.sin(math.pi * fr) - 0.10 * golpe) * k
                m["sx"] *= 1 + (0.08 * golpe - 0.03 * math.sin(math.pi * fr)) * k
                m["rot"] += 4.0 * math.sin(math.pi * b / 2) * k
            elif q == "ola":  # cuatro pulsos: baja (1), sube y estira (1), vuelve (2)
                c_ = b % 4.0
                baja = math.sin(math.pi * min(1.0, c_)) if c_ < 1 else 0.0
                alto_ = math.sin(math.pi * min(1.0, (c_ - 0.8) / 1.6)) if 0.8 < c_ < 2.4 else 0.0
                m["sy"] *= 1 + (0.16 * alto_ - 0.20 * baja) * k
                m["sx"] *= 1 + (0.14 * baja - 0.07 * alto_) * k
                m["dy"] += 0.20 * hh * alto_ * k
                brazos(20.0 + 105.0 * alto_, 20.0 + 105.0 * alto_, k)
            else:  # bajito
                s_ = math.sin(math.pi * b)
                m["sy"] *= 1 - (0.27 + 0.05 * golpe) * k
                m["sx"] *= 1 + (0.12 + 0.04 * golpe) * k
                m["rot"] += 5.0 * s_ * k
                m["dx"] += 0.05 * hh * s_ * k
                brazos(60.0 + 20.0 * s_, 60.0 - 20.0 * s_, k)
        elif q in TRABAJOS:
            import trabajos as TJ
            p_, _ = TJ.pulso(q, t)
            s_ = math.sin(2 * math.pi * TJ.RITMO[q][0] * t)
            cb = ctx.get("con_brazos")
            # se inclina hacia el objeto y mira lo que hace (no a la cámara)
            m["rot"] += -5.0 * side * k
            m["dx"] += 0.03 * hh * side * k
            tgt = ctx.get("mira", {}).get(key)
            if tgt:
                mirar(tgt[0], max(0.3, tgt[1]), 0.9 * k)
            m["head"] += 7.0 * k
            m["quieto"] = max(m["quieto"], 0.6 * k)
            if q in ("amasar", "cortar", "pegar"):  # aprieta con las dos manos (o con la panza) y el cuerpo baja
                brazos(70.0 - 35.0 * p_, 70.0 - 35.0 * p_, k)
                m["sy"] *= 1 - (0.05 if cb else 0.12) * p_ * k
                m["sx"] *= 1 + (0.03 if cb else 0.08) * p_ * k
                m["dy"] -= (0.0 if cb else 0.03) * hh * p_ * k
            elif q == "rodillo":  # las dos manos adelante y el cuerpo va y viene con el rodillo
                brazos(62.0, 62.0, k)
                m["dx"] += 0.025 * hh * s_ * k
                m["rot"] += 2.5 * s_ * k
            elif q in ("recortar", "pintar", "escribir", "brillantina", "mezclar"):
                a_ = 58.0 + 12.0 * s_
                brazos(a_ if side < 0 else 25.0, a_ if side > 0 else 25.0, k)
                if not cb:  # sin brazos: la colita, el ala o el cuerpo hacen el trazo
                    m["rot"] += 6.0 * s_ * k
                    m["dx"] += 0.02 * hh * s_ * k
                    m["dy"] += 0.02 * hh * abs(s_) * k
            elif q == "morder":  # Toto recorta mordiendo: ñam, ñam (la boca se abre y cierra)
                m["boca"] = 1 if p_ > 0.4 else 0
                m["sy"] *= 1 + 0.05 * p_ * k
                m["dy"] -= 0.02 * hh * p_ * k
            elif q == "frotar":  # se frota las manos (lavarse)
                a_ = 45.0 + 12.0 * s_
                brazos(a_, 90.0 - a_, k)
                m["dx"] += 0.006 * hh * s_ * k
            elif q == "atar":
                brazos(55.0 + 20.0 * s_, 55.0 - 20.0 * s_, k)
            elif q == "colgar":  # se estira hacia arriba con el adorno
                brazos(ARRIBA * (1 if side < 0 else 0.3), ARRIBA * (1 if side > 0 else 0.3), k)
                m["sy"] *= 1 + 0.08 * k
                m["dy"] += 0.04 * hh * k
            if it.get("_trab") is not None and q not in ("amasar", "frotar", "atar", "colgar", "morder") and cb:
                m["apunta"] = (key, k)  # el brazo de Bombolín / Abu agarra la herramienta (va donde va ella)
        elif q == "sentarse":
            m["sentado"] = max(m["sentado"], k)
            m["alto"] += float(it.get("alto") or 0.0) * k
            m["dy"] += math.sin(math.pi * k) * 0.05 * hh if 0 < k < 1 else 0.0  # saltito para acomodarse
            if ctx.get("quien") in ("LULA", "ZUMBI"):
                m["dy"] -= 0.12 * hh * k
            brazos(22.0, 22.0, 0.5 * k)
        elif q == "rodar":
            if ctx.get("quien") == "TOTO":
                m["toma"] = ("rodar", t, it)
                m["quieto"] = 1.0
            else:
                m["rot"] -= side * 360.0 * t
        elif q == "caparazon":
            m["toma"] = ("capa", 0.5 * k if it.get("asoma") else k, it)
            m["quieto"] = 1.0
        elif q == "empujar":
            m["lado3d"] = ("perfil", side)
            fza = 0.75 + 0.25 * math.sin(2 * math.pi * 1.4 * t)
            m["rot"] += -11.0 * side * k * fza
            brazos(78.0, 78.0, k)
            m["empuja"] = k > 0.02  # las manos van adelante, sobre el objeto, también mientras camina
            m["quieto"] = max(m["quieto"], 0.7 * k)
        elif q == "trepar":
            m["lado3d"] = ("espalda", 1)
            paso = t * 1.5
            sube = min(1.0, t / max(0.5, it.get("_dura") or 2.0))
            esc = (math.floor(sube * 6) + suave((sube * 6) % 1.0)) / 6
            m["alto"] += float(it.get("alto") or 1.0) * esc * (1.0 if k > 0 else 0.0)
            s_ = math.sin(math.pi * paso * 2)
            brazos(95.0 + 30.0 * s_, 95.0 - 30.0 * s_, k)
            m["rot"] += 4.0 * s_ * k
            m["quieto"] = 1.0
        elif q == "asomarse":
            sd = it.get("lado") or 1
            ida = k * (0.85 + 0.15 * math.sin(t * 2.6))
            m["dx"] += 0.42 * hh * sd * ida
            m["rot"] += -14.0 * sd * ida
            mirar(0.6 * sd, 0.0, 0.8 * k)
        elif q == "carcajada":
            r_ = abs(math.sin(2 * math.pi * 1.7 * t))
            m["rot"] += (6.0 + 2.5 * math.sin(2 * math.pi * 1.7 * t)) * k * (it.get("lado") or 1)
            m["dy"] += 0.035 * hh * r_ * k
            m["sy"] *= 1 - 0.05 * r_ * k
            m["sx"] *= 1 + 0.03 * r_ * k
            brazos(50.0 + 20.0 * r_, 50.0 + 20.0 * r_, k)
            m["risa"] = k > 0.2
        elif q == "mirar_camara":
            mirar(0.0, 0.0, 1.0 * k)
            m["head"] *= 1 - k
            m["camara"] = m["camara"] or k > 0.5
    return m

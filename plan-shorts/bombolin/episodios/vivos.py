"""Objetos con vida propia (fase 1 del plan de objetos, 13/12/2026).

Un objeto se declara UNA vez por escena, con dónde empieza y la lista de lo que le pasa; el motor hace el
movimiento completo (el personaje camina hasta él, se agacha, el objeto sube a su mano en un arco, lo acompaña
mientras camina, entra en la caja por arriba y queda tapado por la pared de adelante). Nada aparece ni desaparece
por arte de magia: si sale de la imagen es porque entró en algo, se lo llevaron o salió de cuadro.

En la puesta en escena (solo escenas del mundo 3D, dict(mode="mundo")):

    CAJA("caja", "toybox", en=(-3.2, 3.0), alto=0.9)            # contenedor abierto (3d/contenedores.py)
    OBJ("auto", "car", en=(-1.9, -0.2), alto=0.45, pasa=[
        ("agarra", "TOTO", 2),                                     # frase 2: va hasta el auto, se agacha y lo toma
        ("guarda", "caja", 3),                                     # frase 3: lo lleva a la caja y lo mete
    ])

Verbos (verbo, argumento, frase[, opciones]):
    agarra  QUIÉN           camina hasta el objeto (va=False: no camina), se agacha y lo toma
    guarda  CAJA            camina hasta la caja (va=False: no) y lo mete adentro (queda tapado por el frente)
    saca    QUIÉN           (el objeto está en una caja) camina hasta la caja, se agacha y lo saca
    suelta  LUGAR o (x, y)  lo deja en el piso (camina hasta ahí si es un lugar lejano: va=True)
    da      QUIÉN           se lo pasa a otro, de mano en mano, en un arco
    tira    LUGAR o (x, y)  lo tira: vuela alto, cae y rebota dos veces
    patea   QUIÉN           (opciones hacia=LUGAR o (x, y), fuerza=m/s (4.5), alto=0.35) camina detrás de la pelota,
                            toma impulso y patea; la pelota sale cuando el pie la toca y sigue la física de
                            fisica.py (pica, choca con paredes y muebles, rueda girando y frena). Después de una
                            patada nadie camina solo hasta la pelota (no se sabe dónde queda hasta simularla).
    empuja  QUIÉN           (opciones hacia=(x, y), dur=s, rueda=True: gira al avanzar) se para detrás, apoya las manos y lo lleva deslizando por el piso
                            hasta hacia; el objeto va pegado a quien empuja (mismo paso, mismo momento)
    echa    (x, y, alto)    lo echa adentro de algo sin capas (la olla): sube en un arco hasta esa altura y se hunde ahí
Un objeto puede empezar en la mano de alguien: en=("mano", QUIÉN). Si tiene sus vueltas (3d/girar.py), muestra el
lado hacia el que mira quien lo lleva y da vueltas de verdad en el aire.
Opciones: en=segundos desde que empieza la frase; arco=alto del arco en metros del mundo; giro=grados que gira.
Un objeto puede empezar dentro de una caja: en="caja:ID".

Momentos clave con física de verdad (fase 4, 3d/momentos.py; carpeta en BOMBOLIN_MOMENTOS):
    MOMENTO("jarron", "jarron_mesita", frase=5, en=1.2)
El objeto está en la escena desde el principio (el cuadro 0 del render: entero, con la luz y la perspectiva de la
vista) y en la frase 5 (+1,2 s) se inclina, cae y se rompe con la física de Blender; después quedan los pedazos
quietos en el piso. Suena «crash» en el cuadro del golpe. Se ve solo en la vista con la que se renderizó (el
control avisa si la cámara está en otra).

Cómo agarra cada uno: Bombolín y Abu con la mano; Toto en la cabeza; Zumbi colgando de las patitas; Lula al
costado (con su viento).
"""
import json
import math
import os

from PIL import Image

DUR = dict(agarra=0.45, saca=0.55, guarda=0.85, suelta=0.5, da=0.6, tira=1.0, echa=0.9, come=1.7)
RECOGER = 1.0  # lo que dura la acción «recoger» (se agacha y vuelve); el objeto sube entre 0.35 y 0.8
CAJA_D = 1.0 / 0.9  # fondo de la caja de juguetes por unidad de alto (para ubicar la pared de adelante)


def MOMENTO(id, nombre, frase, en=0.0, frm=0, crash=True):
    """Un momento clave renderizado con física (3d/momentos.py)."""
    d = dict(mode="momento", id=id, nombre=nombre, frase=frase, en=en, frm=frm, crash=crash)
    info, _ = _info_momento(nombre)
    if info:  # la cámara lo encuadra en la frase en que se cae y la siguiente (y nadie se para donde caen los pedazos)
        d.update(vista=info["vista"], mostrar=True, at=(info["x"] + 0.2, info["y"] - 1.0), alto=1.5, em=id,
                 frm_mostrar=frase)
    return d


def _info_momento(nombre):
    base = os.environ.get("BOMBOLIN_MOMENTOS", "")
    try:
        with open(os.path.join(base, nombre, "info.json")) as f:
            return json.load(f), os.path.join(base, nombre)
    except OSError:
        print(f"AVISO vivos: falta el momento {nombre} en BOMBOLIN_MOMENTOS (3d/momentos.py)", flush=True)
        return None, None


def OBJ(id, sp, en, alto, pasa=(), frm=0, em="•", mostrar=True, sobre=None, giro=0.0):
    """Objeto con vida propia (ver arriba). sobre="mesita": empieza arriba de ese mueble (en=(x, y) es el punto del
    mueble donde está apoyado; se agarra estirando los brazos, sin agacharse)."""
    dentro = isinstance(en, str) and en.startswith("caja:") or isinstance(en, tuple) and en[0] == "mano"
    return dict(mode="vivo", id=id, sp=sp, en=en, at=None if dentro else en, alto=alto, pasa=list(pasa), frm=frm,
                em=em, mostrar=mostrar and not dentro, sobre=sobre, giro=giro)


def CAJA(id, sp, en, alto=0.9, frm=0):
    """Contenedor abierto en el piso (dos capas: atrás y frente)."""
    return dict(mode="caja", id=id, sp=sp, en=en, at=en, alto=alto, frm=frm, mostrar=True)


def _ev(e):
    v, arg, fr = e[:3]
    return v, arg, int(fr), (e[3] if len(e) > 3 else {})


def _junto(destino, desde, ancho, delante=0.1):
    """Lugar para pararse al lado de algo (nunca detrás: la caja lo taparía): del costado por donde viene, un poco
    más cerca de la cámara. destino y desde son (x, y); si no se conocen, devuelve destino tal cual."""
    if not isinstance(destino, tuple) or len(destino) != 2:
        return destino, False
    lado = 1.0
    if isinstance(desde, tuple) and len(desde) == 2 and abs(desde[0] - destino[0]) > 1e-3:
        lado = 1.0 if desde[0] > destino[0] else -1.0
    return (destino[0] + lado * ancho, destino[1] - delante), True


ALCANCE = dict(PIPO=0.36, TOTO=0.70, LULA=0.72, ZUMBI=0.42, ABU=0.80)  # del centro del cuerpo a lo que toca el objeto (manos, panza o nariz)


def _atras(alto, op, quien=None):
    """A qué distancia del centro del objeto se para quien lo empuja (las manos justo en el borde)."""
    return op.get("atras", ALCANCE.get(quien, 0.5) + 0.43 * alto * op.get("ancho", 1.0))


def expandir(stage):
    """Agrega a la puesta en escena las caminatas y las acciones que piden los verbos (la hora exacta de cada acción
    se ajusta después, cuando se sabe cuándo llega cada uno: ver Vivos)."""
    out = list(stage)
    for it in stage:  # el «crash» de cada momento clave, en el cuadro del golpe
        if it.get("mode") == "momento" and it.get("crash"):
            info, _ = _info_momento(it["nombre"])
            if info and info.get("golpe") is not None:
                t = it.get("en", 0.0) + (info["golpe"] - info["quieto"]) / info["fps"]
                out.append(dict(mode="sfx", name="crash", frm=it["frase"], at=round(t, 3)))
    cajas = {it["id"]: it for it in stage if it.get("mode") == "caja"}
    donde = {it["who"]: it.get("at") for it in stage if it.get("mode") == "pos"}  # dónde está cada uno (si se sabe)
    eventos = []  # (frase, orden, objeto, evento): los verbos de todos los objetos en el orden en que pasan
    for it in stage:
        if it.get("mode") == "vivo":
            for j, e in enumerate(it["pasa"]):
                eventos.append((_ev(e)[2], j, it, e))
    estado = {it["id"]: (None, it["en"]) for it in stage if it.get("mode") == "vivo"}  # (quién lo tiene, dónde)

    agacho = {}  # quién se acaba de agachar (la próxima caminata espera a que se enderece)

    def camina(who, destino, ancho, fr, oid, e, delante=0.1):
        tgt, junto = _junto(destino, donde.get(who), ancho, delante)
        wk = dict(mode="walk", who=who, to=tgt, frm=fr, _vivo=oid, _e=e, dentro=junto)
        if agacho.get(who) == fr:
            wk["espera_prev"] = RECOGER
        out.append(wk)
        donde[who] = tgt

    for fr, _, it, e in sorted(eventos, key=lambda x: (x[0], x[1])):
        v, arg, fr, op = _ev(e)
        quien, lugar = estado[it["id"]]
        if quien is None and isinstance(lugar, tuple) and lugar and lugar[0] == "mano":
            quien = lugar[1]
        alto = it["alto"]
        if v in ("agarra", "saca"):
            if isinstance(lugar, str) and lugar.startswith("caja:"):
                c = cajas[lugar[5:]]
                destino, ancho, dl = c["en"], 0.7 * c["alto"] / 0.9 + 0.45, 0.5 * CAJA_D * c["alto"] + 0.45
            else:
                destino, ancho, dl = lugar, 0.25 + 0.5 * alto + 0.35, 0.1
                if it.get("sobre") and lugar == it["en"]:  # arriba de un mueble: se para al costado del mueble
                    ancho, dl = ancho + 0.9, 0.5
            if op.get("va", True) and destino is not None:
                camina(arg, destino, op.get("lado_ancho", ancho), fr, it["id"], e, dl)
            alto_mueble = it.get("sobre") and lugar == it["en"]
            out.append(dict(mode="accion", who=arg, que="alcanzar" if alto_mueble else "recoger", frm=fr,
                            _vivo=(it["id"], e)))
            agacho[arg] = fr
            estado[it["id"]] = (arg, ("mano", arg))
        elif v == "guarda":
            c = cajas[arg]
            if op.get("va", True) and quien:
                camina(quien, c["en"], op.get("lado_ancho", 0.7 * c["alto"] / 0.9 + 1.25), fr, it["id"], e, 0.5 * CAJA_D * c["alto"] + 0.2)
            out.append(dict(mode="accion", who=quien, que="recoger", frm=fr, _vivo=(it["id"], e)))
            agacho[quien] = fr
            estado[it["id"]] = (None, "caja:" + arg)
        elif v == "suelta":
            if op.get("va", False) and quien:
                camina(quien, arg, 0.7, fr, it["id"], e)
            out.append(dict(mode="accion", who=quien, que="alcanzar" if op.get("sobre") else "recoger", frm=fr,
                            _vivo=(it["id"], e)))
            estado[it["id"]] = (None, arg)
        elif v == "patea":
            hacia = op.get("hacia")
            lado = op.get("lado")
            if isinstance(lugar, tuple) and isinstance(hacia, tuple):
                ux, uy = hacia[0] - lugar[0], hacia[1] - lugar[1]
                d = math.hypot(ux, uy) or 1.0
                ux, uy = ux / d, uy / d
                atras = 0.45 + 0.5 * alto
                tgt = (lugar[0] - ux * atras, lugar[1] - uy * atras)
                lado = lado or (1 if ux >= 0 else -1)
                if op.get("va", True):
                    wk = dict(mode="walk", who=arg, to=tgt, frm=fr, _vivo=it["id"], _e=e, dentro=True)
                    if agacho.get(arg) == fr:
                        wk["espera_prev"] = RECOGER
                    out.append(wk)
                    donde[arg] = tgt
            elif op.get("va", True) and lugar is not None:
                camina(arg, lugar, 0.55 + 0.5 * alto, fr, it["id"], e)
            out.append(dict(mode="accion", who=arg, que="patear", frm=fr, lado=lado or 1, _vivo=(it["id"], e)))
            estado[it["id"]] = (None, None)
        elif v == "empuja":
            hacia = op["hacia"]
            ux, uy = hacia[0] - lugar[0], hacia[1] - lugar[1]
            d = math.hypot(ux, uy) or 1.0
            h0, h1 = op.get("crece", (alto, alto))  # crece=(alto al empezar, alto al llegar): la bola de nieve (28/12)
            dx, dy = ux / d * _atras(h1, op, arg), uy / d * _atras(h1, op, arg)
            ax, ay = ux / d * _atras(h0, op, arg), uy / d * _atras(h0, op, arg)
            out.append(dict(mode="walk", who=arg, to=(lugar[0] - ax, lugar[1] - ay), frm=fr, _vivo=it["id"], _e=e, dentro=True, _empuja=True))
            out.append(dict(mode="walk", who=arg, to=(hacia[0] - dx, hacia[1] - dy), frm=fr, _vivo=it["id"], _e2=e, dentro=True, _empuja=True,
                            dur=op.get("dur") or max(1.2, d / 0.9)))
            out.append(dict(mode="accion", who=arg, que="empujar", frm=fr, hasta=fr, lado=1 if ux >= 0 else -1, _dir=(tuple(lugar), tuple(hacia)), _vivo=(it["id"], e)))
            donde[arg] = (hacia[0] - dx, hacia[1] - dy)
            estado[it["id"]] = (None, hacia)
        elif v == "da":
            estado[it["id"]] = (arg, ("mano", arg))
        elif v in ("tira", "echa"):
            estado[it["id"]] = (None, arg)
        elif v == "come":
            estado[it["id"]] = (None, None)
    return out


class Vivos:
    """Los objetos vivos y las cajas de una escena del mundo 3D, con su recorrido en el tiempo."""

    def __init__(self, stage, evs, esc, obj_dir, outline=None, realzar=None):
        self.esc, self.evs, self.dir = esc, evs, obj_dir
        self.outline, self.realzar = outline, realzar
        self.cajas = {it["id"]: dict(it) for it in stage if it.get("mode") == "caja"}
        for c in self.cajas.values():
            c["x"], c["y"] = esc._pt(c["en"], True)
            c["img"] = self._capas(c["sp"])
        self.momentos = []
        for it in stage:
            if it.get("mode") != "momento":
                continue
            info, d = _info_momento(it["nombre"])
            if info is None:
                continue
            fr = it["frase"]
            t0 = (evs[fr]["t"] if fr < len(evs) else 1e9) + it.get("en", 0.0)
            self.momentos.append(dict(it=it, info=info, dir=d, t0=t0, cache={}))
        self.objs = []
        accs = {id(a.get("_vivo", (None, None))[1]): a for a in stage
                if a.get("mode") == "accion" and isinstance(a.get("_vivo"), tuple)}
        for it in stage:
            if it.get("mode") != "vivo":
                continue
            o = dict(it=it, segs=[])
            lug = self._lugar(it["en"], it.get("sobre"))
            quien = None
            t_prev = -1e9
            for e in it["pasa"]:
                v, arg, fr, op = _ev(e)
                if fr >= len(evs):
                    print(f"AVISO vivos: {it['id']}: la frase {fr} no existe", flush=True)
                    continue
                te = evs[fr]["t"] + op.get("en", 0.0)
                actor = arg if v in ("agarra", "saca") else quien
                if v in ("patea", "empuja"):
                    actor = arg
                if v in ("agarra", "saca", "guarda", "suelta", "patea", "empuja") and actor:
                    te = max(te, self._llega(actor, e))
                te = max(te, t_prev + 0.05)
                acc = accs.get(id(e))
                if acc is not None:  # la acción de agacharse empieza cuando llegó (y no antes)
                    acc["delay"] = te - evs[fr]["t"] + 0.05
                if v in ("agarra", "saca"):
                    t0 = te + 0.35
                    dest = ("mano", arg)
                    quien = arg
                elif v == "guarda":
                    t0, dest, quien = te + 0.25, ("dentro", arg), None
                elif v == "suelta":
                    t0, dest, quien = te + 0.3, self._lugar(arg, op.get("sobre")), None
                elif v == "da":
                    t0, dest, quien = te, ("mano", arg), arg
                elif v == "come":  # va a la boca y se acaba en tres mordiscos
                    t0, dest, quien = te, ("fin", 0, 0, 0), None
                elif v == "echa":
                    t0, dest, quien = te + 0.1, ("fin", *arg), None
                elif v == "tira":
                    t0, dest, quien = te + 0.1, self._lugar(arg), None
                elif v == "patea":  # la pelota sale cuando el pie la toca (0,3 s después de empezar la patada)
                    import fisica as F
                    if lug[0] != "piso":
                        print(f"AVISO vivos: {it['id']}: solo se puede patear algo que está en el piso", flush=True)
                        continue
                    hx, hy = self.esc._pt(op.get("hacia", (lug[1], lug[2] - 2.0)), True)
                    obst = [ob for ob in self.esc.g.cfg.get("obstaculos", [])]
                    tray, golpes = F.lanzar(lug[1], lug[2], hx, hy, op.get("fuerza", 4.5), op.get("alto", 0.35),
                                            0.5 * it["alto"], self.esc.poly, obst)
                    t0 = te + 0.3
                    fin = tray[-1]
                    o["segs"].append(dict(t0=t0, t1=t0 + fin[0], a=lug, b=("piso", fin[1], fin[2]), v=v, arco=0.0,
                                          giro=0.0, tray=tray, golpes=golpes))
                    lug, quien, t_prev = ("piso", fin[1], fin[2]), None, t0 + fin[0]
                    continue
                elif v == "empuja":  # va pegado a quien empuja mientras dura su segunda caminata
                    sg = next((g for g in (self.esc.tracks.get(arg) or {}).get("segs", [])
                               if g.get("wk") is not None and g["wk"].get("_e2") is e), None)
                    if sg is None or lug[0] != "piso":
                        print(f"AVISO vivos: {it['id']}: {arg} no puede empujarlo (tiene que estar en el piso)", flush=True)
                        continue
                    fin = ("piso", *self.esc._pt(op["hacia"], True))
                    if acc is not None:
                        acc["delay"] = max(0.0, sg["t0"] - 0.25 - evs[fr]["t"])
                        acc["_dura"] = sg["t1"] - sg["t0"] + 0.3
                    o["segs"].append(dict(t0=sg["t0"], t1=sg["t1"], a=lug, b=fin, v=v, arco=0.0, giro=0.0, quien=arg, rueda=op.get("rueda"), crece=op.get("crece")))
                    lug, quien, t_prev = fin, None, sg["t1"]
                    continue
                else:
                    print(f"AVISO vivos: {it['id']}: verbo «{v}» desconocido", flush=True)
                    continue
                d = op.get("dur", DUR[v])
                o["segs"].append(dict(t0=t0, t1=t0 + d, a=lug, b=dest, v=v, arco=op.get("arco"),
                                      giro=op.get("giro", 25.0 if v in ("tira", "guarda") else 10.0)))
                lug, t_prev = dest, t0 + d
            o["ini"] = self._lugar(it["en"], it.get("sobre"))
            self.objs.append(o)

    # ---------------------------------------------------------------- armado
    def _lugar(self, en, sobre=None):
        if isinstance(en, str) and en.startswith("caja:"):
            return ("dentro", en[5:])
        if isinstance(en, tuple) and en and en[0] in ("mano", "dentro"):
            return en
        if sobre:  # arriba de un mueble: a su altura (los muebles con «alto» de la vista general)
            import escena3d as E3
            m = E3.sobre(self.esc.g, sobre)
            if m is None:
                print(f"AVISO vivos: no hay un mueble «{sobre}» con alto en esta vista", flush=True)
            else:
                x, y = self.esc._pt(en, True) if en is not None else (m[0], m[1])
                return ("piso", x, y, m[2])
        x, y = self.esc._pt(en, True)
        if isinstance(en, tuple) and len(en) == 3:  # (x, y, altura): adentro del nido
            return ("piso", x, y, float(en[2]))
        return ("piso", x, y)

    def _llega(self, who, e):
        """Cuándo termina la caminata que pidió el evento e (si no caminó para eso: -inf)."""
        tr = self.esc.tracks.get(who)
        for sg in (tr or {}).get("segs", []):
            if sg.get("wk") is not None and sg["wk"].get("_e") is e:
                return sg["t1"] + 0.1
        return -1e9

    def _capas(self, sp):
        base = os.path.join(self.dir, sp)
        try:
            at = Image.open(base + "_atras.png").convert("RGBA")
            fr = Image.open(base + "_frente.png").convert("RGBA")
            with open(base + ".json") as f:
                js = json.load(f)
        except OSError:
            print(f"AVISO vivos: falta el contenedor {sp} en {self.dir} (3d/contenedores.py)", flush=True)
            return None
        if self.realzar:
            at, fr = self.realzar(at), self.realzar(fr)
        if self.outline:
            at, fr = self.outline(at), self.outline(fr)
            pad = (at.width - Image.open(base + "_atras.png").width) // 2
        else:
            pad = 0
        return dict(atras=at, frente=fr, js=js, pad=pad, w0=at.width - 2 * pad, h0=at.height - 2 * pad, cache={})

    # ---------------------------------------------------------------- estado en el tiempo
    def visible(self, o, li):
        return li >= o["it"].get("frm", 0)

    def estado(self, o, tt):
        """(lugar, None) quieto, o (seg, k) en movimiento."""
        lug = o["ini"]
        for s in o["segs"]:
            if tt < s["t0"]:
                break
            if tt < s["t1"]:
                return s, (tt - s["t0"]) / (s["t1"] - s["t0"])
            lug = s["b"]
        return lug, None

    def quien_lleva(self, tt):
        """{personaje: id del objeto} de lo que cada uno tiene en la mano en tt (para no dibujarle otra cosa)."""
        out = {}
        for o in self.objs:
            lug, k = self.estado(o, tt)
            if k is None and lug[0] == "mano":
                out[lug[1]] = o["it"]["id"]
        return out


# -------------------------------------------------------------------- dibujo (lo usa episode.Painter)
def _ease(k):
    return k * k * (3 - 2 * k)


class Dibujo:
    """Convierte el estado de cada objeto en algo para dibujar en el cuadro, con su profundidad."""

    def __init__(self, P, vv, tt, li):
        self.P, self.vv, self.tt, self.li = P, vv, tt, li
        mc = P.mcur
        self.V, self.ox, self.esc = mc["V"], mc["ox"], mc["esc"]
        self.W, self.H = P.W, P.H

    def proy(self, x, y, h=0.0):
        V = self.V
        u, v, z = V.project((x, y, V.piso + self.esc.terreno(x, y) + h), self.W, self.H, self.ox)
        return u, v, z, V.ppu(z, self.W, self.H) if z > 0.05 else 0.0

    def mano(self, who, alto):
        """Punto de apoyo del objeto en who: (u, v_abajo del objeto, z, alto_px, cómo)."""
        P = self.P
        b = P.box.get(who) or getattr(P, "_box_prev", {}).get(who)
        z = P.zd.get(who, P._zd_prev.get(who))
        if b is None or z is None:
            return None
        px, top, ww, hh = b
        h = alto * self.V.ppu(z, self.W, self.H)
        z = z - 0.12  # delante del cuerpo
        if who == "TOTO":  # sin brazos: lo lleva en la cabeza
            h = min(h, 0.55 * hh)
            return px, top + 0.08 * hh, z, h, "cabeza"
        if who == "ZUMBI":  # colgando de las patitas
            h = min(h, 0.9 * hh)
            return px, top + 0.9 * hh + h, z, h, "colgado"
        if who == "LULA":  # al costado, con su viento
            return px + 0.45 * ww, top + 0.85 * hh, z, min(h, 0.6 * hh), "costado"
        mm = P.manos.get(who) or {}
        m = mm.get("der") or mm.get("izq")
        if m is not None:
            return m[0], m[1] + 0.5 * h, z, h, "mano"
        return px + 0.38 * ww, top + 0.55 * hh + 0.5 * h, z, h, "mano"

    def punto(self, lug, o):
        """Lugar → (u, v_abajo, z, alto_px)."""
        alto = o["it"]["alto"]
        if lug[0] == "piso":
            u, v, z, ppu = self.proy(lug[1], lug[2], lug[3] if len(lug) > 3 else 0.0)
            return u, v, z, alto * ppu
        if lug[0] == "mano":
            m = self.mano(lug[1], alto)
            return None if m is None else m[:4]
        if lug[0] == "fin":  # adentro de la olla: ya no se ve
            u, v, z, ppu = self.proy(*lug[1:4])
            return u, v, z - 0.1, alto * ppu
        if lug[0] == "dentro":
            c = self.vv.cajas[lug[1]]
            k = c["alto"] / 0.9
            u, v, z, ppu = self.proy(c["x"], c["y"], 0.08 * k)
            return u, v, z + 0.05, alto * ppu
        return None

    def boca(self, cid, o, alto_px):
        """Arriba de la boca de la caja (el objeto pasa por ahí antes de caer adentro)."""
        c = self.vv.cajas[cid]
        u, v, z, ppu = self.proy(c["x"], c["y"], c["alto"] + 0.1)
        return u, v, z, alto_px

    def dibujables(self):
        """Lista de (z, pegado_a, función(layer)) para este cuadro."""
        out = []
        for c in self.vv.cajas.values():
            if self.li < c.get("frm", 0) or c["img"] is None:
                continue
            out += self._caja(c)
        for m in self.vv.momentos:
            out += self._momento(m)
        for o in self.vv.objs:
            if not self.vv.visible(o, self.li):
                continue
            q_ = o["it"].get("fuera")  # fuera=(frase, segundos): desaparece ahí (la bola que se deshace)
            if q_:
                ev_ = self.P._evs_de(self.P._si)
                if q_[0] < len(ev_) and self.tt >= ev_[q_[0]]["t"] + q_[1]:
                    continue
            peg = self._peg(o)
            if peg is not None:  # pegado a un personaje: la posición se calcula recién al dibujarlo (su mano de ahora)
                def f(layer, o=o):
                    r2 = self._objeto(o)
                    if r2 is not None:
                        r2[2](layer)
                out.append((0.0, peg, f))
                continue
            r = self._objeto(o)
            if r is not None:
                out.append(r)
        return out

    def _peg(self, o):
        """A quién va pegado el objeto en este cuadro (se dibuja junto con ese personaje), o None."""
        st, k = self.vv.estado(o, self.tt)
        if k is None:
            return st[1] if st[0] == "mano" else None
        if st["v"] == "come":
            return st["a"][1]
        if st["b"][0] == "dentro":
            return st["a"][1] if (st["a"][0] == "mano" and k < 0.35) else None
        if st["b"][0] == "mano" and k > 0.5:
            return st["b"][1]
        if st["a"][0] == "mano" and k <= 0.5:
            return st["a"][1]
        return None

    def _caja(self, c):
        P, I = self.P, c["img"]
        js, k = I["js"], c["alto"] / 0.9
        yf = c["y"] - 0.5 * CAJA_D * c["alto"]  # pared de adelante
        uf, vf, zf, ppu = self.proy(c["x"], yf)
        _, vt, _, _ = self.proy(c["x"], yf, c["alto"])
        if zf < 0.6 or vf - vt < 2:
            return []
        hpx = (vf - vt) / max(1e-3, js["piso"] - js["borde_frente"])  # alto de la imagen original en px
        s = hpx / I["h0"]
        key = int(hpx)
        if key not in I["cache"]:
            if len(I["cache"]) > 60:
                I["cache"].clear()
            I["cache"][key] = tuple(im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
                                    for im in (I["atras"], I["frente"]))
        at, fr = I["cache"][key]
        x0 = uf - (js["boca"][0] * I["w0"] + I["pad"]) * s
        y0 = vf - (js["piso"] * I["h0"] + I["pad"]) * s
        _, _, zc, _ = self.proy(c["x"], c["y"])
        eps = 0.6 * at.width / max(1e-6, ppu)
        from episode import soft_shadow  # noqa (import tardío: episode importa este módulo)
        shd = soft_shadow(int(at.width * 0.55), 0.55)
        xy = (int(x0), int(y0))

        def f_at(layer, at=at, xy=xy, z=zc + 0.3):
            P._put(layer, shd, (int(uf - shd.width / 2), int(vf - shd.height / 2)), z, eps=eps)
            P._put(layer, at, xy, z, eps=eps)

        def f_fr(layer, fr=fr, xy=xy, z=zc - 0.3):
            P._put(layer, fr, xy, z, eps=eps)
        return [(zc + 0.3, None, f_at), (zc - 0.3, None, f_fr)]

    def _momento(self, m):
        """El cuadro del render con física que toca ahora, ubicado con el mismo mapeo que el fondo de la vista."""
        info, V = m["info"], self.V
        if self.li < m["it"].get("frm", 0):
            return []
        if os.path.basename(V.base) != f"{info['tema']}_{info['vista']}":
            return []  # la cámara está en otra vista: el render no sirve (lo avisa el control)
        tt = self.tt
        if tt < m["t0"]:
            idx = 0
        else:
            idx = min(info["cuadros"] - 1, info["quieto"] + int((tt - m["t0"]) * info["fps"]))
        paso = info.get("paso", 1)
        idx = min(idx // paso * paso, (info["cuadros"] - 1) // paso * paso)
        s, x0, y0 = V.mapping(self.W, self.H, self.ox)
        k = s * V.Wv / info["res"][0]  # píxeles de la salida por píxel del render
        key = (idx, round(k, 4))
        if key not in m["cache"]:
            if len(m["cache"]) > 8:
                m["cache"].clear()
            capas = []
            for pre in ("s", "c"):
                im = Image.open(os.path.join(m["dir"], f"{pre}_{idx:04d}.png")).convert("RGBA")
                bb = im.getchannel("A").getbbox()
                if bb is None:
                    capas.append(None)
                    continue
                im = im.crop(bb)
                if pre == "c" and self.vv.realzar:
                    im = self.vv.realzar(im)
                im = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)
                capas.append((im, (bb[0] * k, bb[1] * k)))
            m["cache"][key] = capas
        sh, co = m["cache"][key]
        z = info["z"][min(idx, len(info["z"]) - 1)]
        P = self.P
        out = []
        if co is not None:
            im, (dx, dy) = co
            eps = 0.6 * im.width / max(1e-6, V.ppu(z, self.W, self.H)) + 0.4

            def f(layer, im=im, xy=(int(x0 + dx), int(y0 + dy)), sh=sh, eps=eps):
                if sh is not None:
                    P._put(layer, sh[0], (int(x0 + sh[1][0]), int(y0 + sh[1][1])), z + 0.4, eps=eps)
                P._put(layer, im, xy, z, eps=eps)
            out.append((z, None, f))
        return out

    def _img(self, o, h, rot=0.0, sq=1.0, fase=None):
        from episode import prop_img
        sp = o["it"]["sp"]
        if fase is not None:  # objeto que rueda: la vuelta que toca, con la luz quieta (sp_r00..sp_r15, 16 vueltas)
            fz = f"{sp}_r{int(fase * 16) % 16:02d}"
            if os.path.exists(os.path.join(self.vv.dir, fz + ".png")):
                sp = fz
            else:  # sin las vueltas renderizadas: se gira la imagen
                rot += -360.0 * fase
        if fase is None and o.get("_lado"):
            from episode import prop_lado
            sp = prop_lado(sp, o["_lado"])
        im = prop_img(sp, h=max(8, int(h * sq)))
        if sq != 1.0:
            im = im.resize((max(1, int(im.width / max(0.6, sq) ** 0.5)), im.height), Image.LANCZOS)
        if abs(rot) > 0.5:
            im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
        return im

    def _objeto(self, o):
        P, tt = self.P, self.tt
        for sg_ in o["segs"]:  # crece mientras la empujan
            if sg_.get("crece") and tt >= sg_["t0"]:
                c0, c1 = sg_["crece"]
                o["it"]["alto"] = c0 + (c1 - c0) * _ease(min(1.0, (tt - sg_["t0"]) / max(0.1, sg_["t1"] - sg_["t0"])))
        st, k = self.vv.estado(o, tt)
        if k is None:  # quieto
            lug = st
            if lug[0] == "fin":
                return None
            o["_lado"] = self.P._yaw_obj.get(lug[1], 0) if lug[0] == "mano" else 0
            pt = self.punto(lug, o)  # adentro de una caja también se dibuja: asoma si es más alto que la pared
            if pt is None:
                return None
            u, v, z, h = pt
            if lug[0] == "piso":  # quieto en el piso o en un mueble: el render dentro del escenario, si está hecho
                import escena3d as E3
                zb = (lug[3] if len(lug) > 3 else 0.0) + self.esc.terreno(lug[1], lug[2])
                dd = E3.dibujables(P, self.V, self.ox, o["it"]["sp"], lug[1], lug[2], zb, o["it"]["alto"],
                                   o["it"].get("giro", 0.0))
                if dd:
                    fns = [fn for _, fn in dd]

                    def f(layer, fns=fns):
                        for fn in fns:
                            fn(layer)
                    return dd[0][0], None, f
            peg = lug[1] if lug[0] == "mano" else None
            bal = 3.0 * math.sin(tt * 4) if lug[0] == "mano" else 0.0  # se balancea un poquito al caminar
            return z, peg, self._f(o, u, v, z, h, rot=bal, sombra=lug[0] == "piso", ocl=lug[0] != "mano")
        s = st
        if s["v"] == "patea":  # física de dibujo animado (fisica.py): vuela, pica, choca, rueda girando y frena
            import fisica as F
            dur = s["t1"] - s["t0"]
            x, y, hgt, rod = F.en(s["tray"], k * dur)
            u, v, z, ppu = self.proy(x, y, hgt)
            if z < 0.05:
                return None
            ug, vg, _, _ = self.proy(x, y, 0.0)
            x2, y2, h2, _ = F.en(s["tray"], min(dur, k * dur + 0.05))
            u2 = self.proy(x2, y2, h2)[0]
            sentido = 1.0 if u2 >= u else -1.0
            radio = 0.5 * o["it"]["alto"]
            vueltas = rod / (2 * math.pi * radio)
            tk = k * dur
            sq = 0.8 if any(g == "piso" and abs(tk - tg) < 0.04 for tg, g in s["golpes"]) else 1.0
            hpx = o["it"]["alto"] * ppu
            return z, None, self._f(o, u, v, z, hpx, sq=sq, sombra=True, sombra_uv=(ug, vg),
                                    fase=(vueltas * sentido) % 1.0)
        if s["v"] == "empuja":  # avanza lo mismo que quien empuja (así las manos no se despegan ni lo atraviesan)
            (_, ax, ay, *_), (_, bx, by, *_) = s["a"], s["b"]
            p0, p1, p = (self.esc.track(s["quien"], t)[:2] for t in (s["t0"], s["t1"], tt))
            L = math.hypot(p1[0] - p0[0], p1[1] - p0[1]) or 1.0
            q = max(0.0, min(1.0, math.hypot(p[0] - p0[0], p[1] - p0[1]) / L))
            u, v, z, ppu = self.proy(ax + (bx - ax) * q, ay + (by - ay) * q, 0.0)
            rot = 0.8 * math.sin(tt * 13)
            if s.get("rueda"):  # opción rueda=True: da vueltas enteras mientras la empujan (llega como salió)
                n = max(1, round(math.hypot(bx - ax, by - ay) / (math.pi * (sum(s["crece"]) / 2 if s.get("crece") else o["it"]["alto"]))))
                rot = -math.copysign(360.0 * n * q, self.proy(bx, by, 0.0)[0] - self.proy(ax, ay, 0.0)[0])
            return z, None, self._f(o, u, v, z, o["it"]["alto"] * ppu, rot=rot, sombra=True)
        if s["v"] == "come":
            A, who = self.punto(s["a"], o), s["a"][1]
            b = P.box.get(who)
            if A is None or b is None:
                return None
            q = _ease(min(1.0, k / 0.25))
            if k < 0.35:
                kk = 1.0
            else:  # cada mordisco le saca un pedazo
                n = min(2, int((k - 0.35) / 0.22))
                kk = (0.72, 0.45, 0.2)[n]
            h = A[3] * kk
            u = A[0] + (b[0] + o["it"].get("boca", 0.0) * b[2] - A[0]) * q
            v = A[1] + (b[1] + 0.6 * b[3] + 0.5 * h - A[1]) * q
            return A[2], who, self._f(o, u, v, A[2], h, rot=8 * math.sin(tt * 14) if k > 0.25 else 0, ocl=False)
        A, B = self.punto(s["a"], o), self.punto(s["b"], o)
        o["_lado"] = 360 * k if s["v"] in ("tira", "echa", "da") else 0  # da una vuelta en el aire (3d/girar.py)
        if A is None or B is None:
            return None
        ke = _ease(k)
        if s["b"][0] == "dentro":  # arco hasta arriba de la boca (70 %) y después cae adentro
            M = self.boca(s["b"][1], o, B[3])
            if k < 0.7:
                q = k / 0.7
                qe = _ease(q)
                u = A[0] + (M[0] - A[0]) * qe
                v = A[1] + (M[1] - A[1]) * qe - (s["arco"] or 0.45) * self.V.ppu(M[2], self.W, self.H) * 4 * q * (1 - q)
                z = A[2] + (B[2] - A[2]) * qe
                h = A[3] + (B[3] - A[3]) * qe
            else:
                q = (k - 0.7) / 0.3
                u, v = M[0] + (B[0] - M[0]) * q, M[1] + (B[1] - M[1]) * q * q
                z, h = B[2], B[3]
            rot = s["giro"] * math.sin(math.pi * k)
            peg = s["a"][1] if (s["a"][0] == "mano" and k < 0.35) else None
            return z, peg, self._f(o, u, v, z, h, rot=rot, ocl=peg is None)
        arco = s["arco"]
        if arco is None:
            arco = {"agarra": 0.15, "saca": 0.35, "suelta": 0.12, "da": 0.3, "tira": 1.2, "echa": 0.9}.get(s["v"], 0.2)
        pp = self.V.ppu(0.5 * (A[2] + B[2]), self.W, self.H)
        if s["v"] == "tira":  # vuelo alto y dos rebotes que pierden fuerza
            k1 = min(1.0, k / 0.62)
            u = A[0] + (B[0] - A[0]) * min(1.0, k / 0.8)
            if k < 0.62:
                v = A[1] + (B[1] - A[1]) * k1 - arco * pp * 4 * k1 * (1 - k1)
            else:
                r = (k - 0.62) / 0.38
                n, rr = (0, r / 0.6) if r < 0.6 else (1, (r - 0.6) / 0.4)
                v = B[1] - arco * pp * (0.28 if n == 0 else 0.1) * 4 * rr * (1 - rr)
            z = A[2] + (B[2] - A[2]) * min(1.0, k / 0.8)
            h = A[3] + (B[3] - A[3]) * min(1.0, k / 0.8)
            rot = s["giro"] * 4 * k
            sq = 0.85 if (0.62 <= k < 0.66 or 0.85 <= k < 0.88) else 1.0  # se aplasta al pegar en el piso
            return z, None, self._f(o, u, v, z, h, rot=rot, sq=sq, sombra=True, ocl=True)
        u = A[0] + (B[0] - A[0]) * ke
        v = A[1] + (B[1] - A[1]) * ke - arco * pp * 4 * k * (1 - k)
        z = A[2] + (B[2] - A[2]) * ke
        h = A[3] + (B[3] - A[3]) * ke
        rot = s["giro"] * math.sin(math.pi * k)
        # pegado al personaje que lo tiene (o lo va a tener): se dibuja con él (lo tapan los que están delante)
        if s["b"][0] == "mano" and k > 0.5:
            peg = s["b"][1]
        elif s["a"][0] == "mano" and k <= 0.5:
            peg = s["a"][1]
        else:
            peg = None
        sq = 0.88 if (s["b"][0] == "piso" and k > 0.93) else 1.0
        return z, peg, self._f(o, u, v, z, h, rot=rot, sq=sq, sombra=s["b"][0] == "piso" and k > 0.6, ocl=peg is None)

    def _f(self, o, u, v, z, h, rot=0.0, sq=1.0, sombra=False, ocl=True, sombra_uv=None, fase=None):
        P = self.P
        im = self._img(o, h, rot, sq, fase)
        if fase is not None or abs(rot) > 0.5:  # girado: se ubica por el centro (la imagen girada crece)
            xy = (int(u - im.width / 2), int(v - 0.5 * h * sq - im.height / 2))
        else:
            xy = (int(u - im.width / 2), int(v - im.height * 0.94))
        eps = 0.6 * im.width / max(1e-6, self.V.ppu(z, self.W, self.H))
        su, sv = sombra_uv if sombra_uv else (u, v)
        alto_aire = max(0.0, (sv - v) / max(1.0, h))  # en el aire: la sombra se achica y se aclara

        def f(layer):
            if sombra:
                from episode import soft_shadow
                shd = soft_shadow(max(4, int(im.width * 0.5 / (1 + 0.6 * alto_aire))), 0.6 / (1 + alto_aire))
                P._put(layer, shd, (int(su - shd.width / 2), int(sv - shd.height / 2)), z, eps=eps)
                if alto_aire < 0.5 and im.height > 20:
                    P._sombra_sol(layer, im, su, sv, z, min(1.0, 2 * alto_aire), P._tema_now)
            # en el piso o en la caja: margen grande (el piso de adelante no le corta la base); en la mano: lo tapa lo
            # mismo que al personaje
            P._put(layer, P._luz(im, P._tema_now), xy, z, eps=eps if ocl else None)
        return f

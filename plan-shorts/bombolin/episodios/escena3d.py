"""Objetos renderizados dentro del escenario (fase 2 del plan de objetos, 14/12/2026). Lo usan episode.py y vivos.py.

Un objeto quieto del mundo 3D (mode="ground", o un objeto vivo apoyado) se dibuja con su render de 3d/en_escena.py
si existe para la vista activa: con la luz del escenario, su perspectiva, tapado por los muebles de adelante y con
su sombra de verdad. Si no existe, se dibuja la imagen de siempre y se anota el pedido.

Superficies con altura (C3): un objeto puede ir arriba de un mueble con sobre="mesita" (los muebles con «alto» de
los obstáculos de la vista: mesita, puf, cama...): se apoya en el centro del mueble (o en at=(x, y) si se da) a la
altura del mueble.

Carpeta de los renders: BOMBOLIN_ESCENA. Pedidos que faltan: se guardan en BOMBOLIN_ESCENA/pedidos.json (los
renderiza episodios/preparar_escena.py, que se corre después de la hoja de control y antes del render final).
"""
import json
import os

from PIL import Image

DIR = os.environ.get("BOMBOLIN_ESCENA", "")
_INFO, _IMG, _PEDIDOS = {}, {}, None


def clave(sp, x, y, z, alto, giro=0.0):
    return f"{sp}_{x:+.2f}_{y:+.2f}_{z:.2f}_{alto:.2f}_{giro:.0f}".replace("+", "p").replace("-", "m")


def _redondo(v):
    return round(float(v), 2)


def tema_vista(V):
    """«room_general» → ("room", "general")."""
    b = os.path.basename(V.base)
    t, _, v = b.rpartition("_")
    return t, v


def sobre(V, nombre):
    """(x, y, alto) del mueble con ese nombre en la vista (obstáculos con «alto»), o None."""
    for o in V.cfg.get("obstaculos", []):
        if o.get("nombre") == nombre and o.get("alto") is not None:
            if "c" in o:
                return o["c"][0], o["c"][1], o["alto"]
            r = o["rect"]
            return (r[0] + r[2]) / 2, (r[1] + r[3]) / 2, o["alto"]
    return None


def _pedir(tema, sp, x, y, z, alto, giro):
    global _PEDIDOS
    if not DIR:
        return
    p = os.path.join(DIR, "pedidos.json")
    if _PEDIDOS is None:
        try:
            with open(p) as f:
                _PEDIDOS = json.load(f)
        except (OSError, ValueError):
            _PEDIDOS = []
    req = dict(tema=tema, sp=sp, x=x, y=y, z=z, alto=alto, giro=giro)
    if req not in _PEDIDOS:
        _PEDIDOS.append(req)
        os.makedirs(DIR, exist_ok=True)
        with open(p, "w") as f:
            json.dump(_PEDIDOS, f, indent=0)


def buscar(V, sp, x, y, z, alto, giro=0.0, pedir=True):
    """(info de la vista, carpeta) del render del objeto en la vista activa, o None (y lo anota si falta)."""
    if not DIR or not sp:
        return None
    x, y, z, alto = _redondo(x), _redondo(y), _redondo(z), _redondo(alto)
    tema, vn = tema_vista(V)
    d = os.path.join(DIR, tema, clave(sp, x, y, z, alto, giro))
    if d not in _INFO:
        try:
            with open(os.path.join(d, "info.json")) as f:
                _INFO[d] = json.load(f)
        except (OSError, ValueError):
            _INFO[d] = None
    info = _INFO[d]
    if info is None:
        if pedir:
            _pedir(tema, sp, x, y, z, alto, giro)
        return None
    iv = info["vistas"].get(vn)
    if iv is None or iv.get("fuera"):
        return None
    return iv, d


def como_fondo(im):
    """El mismo retoque de color que el fondo del mundo 3D (episode.mundo_bg): el objeto es parte del escenario."""
    from PIL import ImageEnhance
    a = im.getchannel("A")
    im = ImageEnhance.Color(im.convert("RGB")).enhance(1.12).convert("RGBA")
    im.putalpha(a)
    return im


def dibujables(P, V, ox, sp, x, y, z, alto, giro=0.0, realzar=como_fondo):
    """Lista de (profundidad, función(layer)) para dibujar el render (vacía si no hay render para esta vista)."""
    r = buscar(V, sp, x, y, z, alto, giro)
    if r is None:
        return []
    iv, d = r
    tema, vn = tema_vista(V)
    W, H = P.W, P.H
    s, x0, y0 = V.mapping(W, H, ox)
    k = s * V.Wv / iv["res"][0]
    key = (d, vn, round(k, 4))
    if key not in _IMG:
        if len(_IMG) > 40:
            _IMG.clear()
        capas = []
        for suf in ("s", "c"):
            try:
                im = Image.open(os.path.join(d, f"{vn}_{suf}.png")).convert("RGBA")
            except OSError:
                capas.append(None)
                continue
            bb = im.getchannel("A").getbbox()
            if bb is None:
                capas.append(None)
                continue
            im = im.crop(bb)
            if suf == "c" and realzar:
                im = realzar(im)
            im = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)
            capas.append((im, (bb[0] * k, bb[1] * k)))
        _IMG[key] = capas
    sh, co = _IMG[key]
    if co is None:
        return []
    zc = iv["z"]
    im, (dx, dy) = co

    def f(layer, im=im, sh=sh):
        # el render ya viene tapado por los muebles de adelante: margen grande para que el piso no lo corte
        eps = 0.6 * im.width / max(1e-6, V.ppu(zc, W, H)) + 0.6
        if sh is not None:
            P._put(layer, sh[0], (int(x0 + sh[1][0]), int(y0 + sh[1][1])), zc + 0.5, eps=eps)
        P._put(layer, im, (int(x0 + dx), int(y0 + dy)), zc, eps=eps)
    return [(zc, f)]

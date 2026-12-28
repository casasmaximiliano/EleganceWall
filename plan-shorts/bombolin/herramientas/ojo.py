"""El ojo de afuera (28/12): otro modelo (Gemini) mira una miniatura, una hoja o un pedacito de video ANTES de que lo vea el usuario,
y busca los errores que él ya tuvo que marcar. Solo se mandan imágenes de nuestros personajes.
Uso: python3 herramientas/ojo.py ARCHIVO [--tipo miniatura|escena|movimiento] [--debe "lo que se tiene que ver"]
Si dice NO PUDO MIRAR (la versión gratis se satura), lo mira otro agente con esta misma lista.
Termina con 1 si hay CUALQUIER error (el 28/12 llamó «leve» a unos pies que no apoyaban, y el usuario lo marcó) o si no pudo mirar. No reemplaza mirar la hoja: es un segundo par de ojos.
Cada error que marque el usuario se agrega a LISTA, para que no lo tenga que decir dos veces."""
import argparse
import base64
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

LISTA = {
    "todos": ["pies o cuerpo hundidos en el piso, o el personaje flotando separado de su sombra",
              "un personaje u objeto que atraviesa a otro o a una pared",
              "partes cortadas por el borde del cuadro (cabeza, pies, objeto importante)",
              "una cara tapada o cruzada por algo", "ojos bizcos o que miran a cualquier lado",
              "un personaje montado o apoyado sobre otro de forma rara o imposible",
              "un pie, brazo u ojo que falta", "personajes del mismo color que el fondo"],
    "miniatura": ["un personaje tapa a otro", "no se entiende qué pasa sin leer", "los personajes se ven chicos (menos de un tercio del alto el principal)",
                  "algo importante en la esquina de abajo a la derecha (ahí va la duración)", "texto aparte del logo y del sello de minutos",
                  "el sello o el logo tocan a un personaje"],
    "escena": ["no se ve lo que la frase dice"],
    "movimiento": ["el personaje avanza deslizándose, sin que las patas acompañen", "ruedas que no giran mientras el carro avanza",
                   "la pata apoyada patina sobre el piso", "saltos o cambios bruscos de un cuadro al otro",
                   "objetos que aparecen o desaparecen de golpe", "una soga o un objeto llevado que se separa de quien lo lleva"],
}
MODELOS = ("gemini-3.5-flash", "gemini-3-flash-preview")
ESQ = dict(type="OBJECT", properties=dict(
    que_se_ve=dict(type="STRING"), errores=dict(type="ARRAY", items=dict(type="OBJECT", properties=dict(
        donde=dict(type="STRING"), error=dict(type="STRING"), gravedad=dict(type="STRING", enum=["grave", "leve"])), required=["donde", "error", "gravedad"])),
    se_ve_lo_pedido=dict(type="BOOLEAN")), required=["que_se_ve", "errores", "se_ve_lo_pedido"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("archivo")
    ap.add_argument("--tipo", default="miniatura", choices=["miniatura", "escena", "movimiento"])
    ap.add_argument("--debe", default="")
    a = ap.parse_args()
    f, mime = a.archivo, "image/jpeg"
    tmp = tempfile.mkdtemp()
    if a.tipo == "movimiento":
        f, mime = os.path.join(tmp, "v.mp4"), "video/mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.archivo, "-an", "-vf", "scale=1280:-2,fps=24", "-t", "20", "-crf", "24", f], check=True)
    else:
        from PIL import Image
        im = Image.open(a.archivo).convert("RGB")
        im.thumbnail((1600, 1600))
        f = os.path.join(tmp, "i.jpg")
        im.save(f, quality=92)
    txt = ("Eres un revisor muy severo de animación 3D infantil. Mira con atención y busca SOLO errores que se vean de verdad; no inventes. "
           "Revisa uno por uno: " + "; ".join(LISTA["todos"] + LISTA[a.tipo]) + ". Es normal que Toto, Lula y Zumbi no tengan brazos. "
           + (f"Se tiene que ver: {a.debe}. " if a.debe else "") + "Contesta en español, corto. Si está bien, deja la lista de errores vacía.")
    dato = dict(mime_type=mime, data=base64.b64encode(open(f, "rb").read()).decode())
    parte = dict(inline_data=dato)
    if a.tipo == "movimiento":
        parte["video_metadata"] = dict(fps=8)
    cuerpo = json.dumps(dict(contents=[dict(parts=[parte, dict(text=txt)])],
                             generationConfig=dict(temperature=0, response_mime_type="application/json", response_schema=ESQ))).encode()
    ult = ""
    for k in range(4):
        m = MODELOS[k % 2]
        try:
            q = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", cuerpo, {"Content-Type": "application/json"})
            r = json.load(urllib.request.urlopen(q, timeout=80))
            d = json.loads("".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"]))
            break
        except urllib.error.HTTPError as e:
            ult = f"{m}: {e.code}"
            time.sleep(4)
        except Exception as e:  # noqa: BLE001
            ult = f"{m}: {str(e)[:120]}"
    else:
        sys.exit("NO PUDO MIRAR (" + ult + "): revisar a mano")
    print("Ve:", d["que_se_ve"])
    for e in d["errores"]:
        print(f"  [{e['gravedad'].upper()}] {e['donde']}: {e['error']}")
    if a.debe and not d["se_ve_lo_pedido"]:
        print("  [GRAVE] no se ve lo pedido:", a.debe)
    mal = bool(d["errores"]) or bool(a.debe and not d["se_ve_lo_pedido"])
    print("ARREGLAR" if mal else "PASA")
    sys.exit(1 if mal else 0)


if __name__ == "__main__":
    main()

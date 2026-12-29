"""Valida y arma los datos de una publicación larga de YouTube para Metricool. No publica nada.

Uso: python3 herramientas/preparar_publicacion.py FICHA.json [--sin-red]
FICHA.json: {"titulo", "descripcion", "fecha": "AAAA-MM-DD", "etiquetas": [10 a 13], "hora": "17:00" (opcional),
             "video": NOMBRE_EN_videos-bombolin, "miniatura": NOMBRE, "lfs": true|false, "lista", "usados": []}
Comprueba: título ≤ 100 caracteres, sin «¡!» junto con «¿?», no repetido (busca en la memoria y en "usados"),
hora 17:00, fecha no pasada, descripción con capítulos desde 0:00, sin caracteres compuestos invisibles y que
las dos URL respondan (se saltea con --sin-red). Imprime los argumentos para createScheduledPost."""
import datetime as dt
import glob
import json
import os
import re
import sys
import urllib.request

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = "https://raw.githubusercontent.com/casasmaximiliano/EleganceWall/videos-bombolin/"
LFS = "https://media.githubusercontent.com/media/casasmaximiliano/EleganceWall/videos-bombolin/"


def revisar_ficha(f, sin_red=False, hoy=None):
    mal = []
    t, d = f["titulo"].strip(), f["descripcion"]
    hora = f.get("hora", "17:00")
    if len(t) > 100:
        mal.append(f"título de {len(t)} caracteres (máximo 100)")
    if re.search("[¡!]", t) and re.search("[¿?]", t):
        mal.append("el título junta «¡!» con «¿?»")
    usados = [x.lower() for x in f.get("usados", [])]
    for p in glob.glob(os.path.join(B, "memoria", "*.md")):
        if t.lower() in open(p, encoding="utf-8").read().lower():
            mal.append(f"el título ya figura en memoria/{os.path.basename(p)} (mirar si es de otro video)")
    if t.lower() in usados:
        mal.append("título repetido (lista «usados»)")
    if hora != "17:00":
        mal.append(f"hora {hora}: lo largo va a las 17:00")
    if dt.date.fromisoformat(f["fecha"]) < (hoy or dt.date.today()):
        mal.append("la fecha ya pasó")
    if not 8 <= len(f.get("etiquetas", [])) <= 15:
        mal.append("faltan etiquetas (campo «etiquetas»: de 10 a 13; el 29/12 había dos videos programados sin ninguna)")
    if not re.search(r"dibujos animados|canci[oó]n|canciones|para niños|infantil", t, re.I):
        mal.append("el título no dice qué es («Dibujos animados para niños», «Canciones infantiles»…); ver analisis/por_que_no_se_muestra_29-12.md")
    if not re.search(r"^0:00 ", d, re.M):
        mal.append("la descripción no tiene capítulos desde 0:00")
    if re.search("[\u20e3\u200b\u200d\ufe0f]", t + d):
        print("aviso: hay emojis compuestos; la app puede mostrar «se omiten algunos caracteres»")
    urls = [(LFS if f.get("lfs") else RAW) + f["video"], RAW + f["miniatura"]]
    if not sin_red:
        for u in urls:
            try:
                with urllib.request.urlopen(urllib.request.Request(u, method="HEAD"), timeout=30) as r:
                    n = int(r.headers.get("Content-Length") or 0)
                    print(f"URL bien ({n / 1e6:.1f} MB): {u.rsplit('/', 1)[1]}")
                    if u is urls[0] and n < 1_000_000:
                        mal.append("el video pesa menos de 1 MB: ¿puntero LFS con URL raw? usar \"lfs\": true")
            except Exception as e:
                mal.append(f"URL no responde: {u} ({e})")
    fecha = f"{f['fecha']}T{hora}:00"
    info = dict(autoPublish=True, draft=False, descendants=[], firstCommentText="", hasNotReadNotes=False,
                media=[urls[0]], videoThumbnailUrl=urls[1], mediaAltText=[], providers=[{"network": "youtube"}],
                publicationDate=dict(dateTime=fecha, timezone="America/Argentina/Cordoba"), shortener=False, text=d,
                youtubeData=dict(title=t, type="video", privacy="public", madeForKids=True, category="FILM_ANIMATION", tags=f["etiquetas"]))
    return mal, dict(blogId="8387546", date=fecha + "-03:00", info=json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ficha = json.load(open(sys.argv[1], encoding="utf-8"))
    mal, args = revisar_ficha(ficha, "--sin-red" in sys.argv)
    if mal:
        print("NO PROGRAMAR:")
        for m in mal:
            print(" -", m)
        sys.exit(1)
    print(json.dumps(args, ensure_ascii=False))
    print("Después de programar: comprobar con getScheduledPosts solo ese día. Lista:", ficha.get("lista", "¿?"))

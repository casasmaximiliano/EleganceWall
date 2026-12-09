"""Busca cifras con fuente usando Gemini con búsqueda de Google (la clave la inyecta el proxy).
Uso: python3 gemini_fuentes.py preguntas.txt salida.json   (una pregunta por línea)
Devuelve por pregunta: respuesta y las URLs que usó Gemini. Las cifras igual se verifican a mano antes de usarlas.
"""
import json, sys, time, urllib.request, urllib.error, concurrent.futures as cf
qs = [l.strip() for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
MODELOS = ["gemini-3.5-flash", "gemini-flash-latest", "gemini-3.5-flash-lite"]
PIDE = ("Respondé en español, conciso. Dame cifras concretas con: el número exacto, qué mide, año, país, y el nombre de la fuente "
        "original (estudio, organismo o medio) con su URL. Si una cifra famosa es un mito o no tiene fuente sólida, decilo. Pregunta: ")
def run(q):
    body = {"contents": [{"parts": [{"text": PIDE + q}]}], "tools": [{"google_search": {}}]}
    for k in range(6):
        m = MODELOS[k % len(MODELOS)]
        try:
            req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",
                                         data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
            d = json.load(urllib.request.urlopen(req, timeout=300)); c = d["candidates"][0]
            txt = "".join(p.get("text", "") for p in c["content"]["parts"])
            gm = c.get("groundingMetadata", {})
            urls = [ch.get("web", {}).get("title", "") + " | " + ch.get("web", {}).get("uri", "") for ch in gm.get("groundingChunks", [])]
            return {"q": q, "a": txt, "fuentes": urls, "modelo": m}
        except urllib.error.HTTPError as e:
            err = e.read().decode()[:200]; time.sleep(10 * (k + 1))
        except Exception as e:
            err = str(e); time.sleep(10 * (k + 1))
    return {"q": q, "error": err}
with cf.ThreadPoolExecutor(4) as ex:
    res = list(ex.map(run, qs))
json.dump(res, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
print("ok", sum("a" in r for r in res), "de", len(res))

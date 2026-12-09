"""Descubre videos y canales con la YouTube Data API (la clave la inyecta el proxy del entorno).
Uso: python3 yt_buscar.py consultas.txt salida_dir [--desde 2025-12-01] [--max-busquedas 70]
Cada búsqueda cuesta 100 unidades (cuota diaria: 10.000). Guarda cada respuesta cruda en salida_dir/busquedas/.
"""
import json, os, sys, time, urllib.parse, urllib.request, urllib.error, hashlib
API = "https://www.googleapis.com/youtube/v3/"
def get(ep, **p):
    for k in range(4):
        try:
            return json.load(urllib.request.urlopen(API + ep + "?" + urllib.parse.urlencode(p), timeout=60))
        except urllib.error.HTTPError as e:
            body = e.read().decode()[:300]
            if e.code == 403 and "quota" in body.lower():
                raise SystemExit("CUOTA AGOTADA: " + body)
            if k == 3: raise
            time.sleep(2 * (k + 1))
        except Exception:
            if k == 3: raise
            time.sleep(2 * (k + 1))
args = sys.argv[1:]
cons, out = args[0], args[1]
desde = args[args.index("--desde") + 1] if "--desde" in args else "2025-12-01"
maxb = int(args[args.index("--max-busquedas") + 1]) if "--max-busquedas" in args else 70
os.makedirs(os.path.join(out, "busquedas"), exist_ok=True)
hechas = 0
for line in open(cons, encoding="utf-8"):
    line = line.strip()
    if not line or line.startswith("#"): continue
    q, _, orden = line.partition("|"); orden = orden or "viewCount"
    f = os.path.join(out, "busquedas", hashlib.md5((q + orden + desde).encode()).hexdigest()[:12] + ".json")
    if os.path.exists(f): continue
    if hechas >= maxb: break
    d = get("search", part="snippet", type="video", q=q, order=orden, maxResults=50, relevanceLanguage="es",
            publishedAfter=desde + "T00:00:00Z")
    d["_q"] = q; d["_orden"] = orden
    json.dump(d, open(f, "w"), ensure_ascii=False); hechas += 1
    print(f"{hechas:3d} {len(d.get('items', [])):2d} {q} [{orden}]", flush=True)
print("búsquedas nuevas:", hechas)

"""Revisión de "espectador crítico" de un video propio con Gemini (MANUAL v2: ningún episodio sale sin esto).
Uso: python3 gemini_critico.py video.mp4 salida.json   (la clave la inyecta el proxy)
"""
import json, os, sys, time, urllib.request, urllib.error
video, out = sys.argv[1], sys.argv[2]
BASE = "https://generativelanguage.googleapis.com"
MODELOS = ["gemini-3.5-flash", "gemini-flash-latest", "gemini-3.5-flash-lite"]
PROMPT = """Sos un espectador crítico de YouTube de 25 años de Latinoamérica: mirás videos de finanzas y de animación, te aburrís rápido y te vas si algo no te engancha.
Mirá este episodio completo de un canal animado de finanzas (personajes: Moni, la moneda dorada que hace las cuentas; Peso, su pareja, que cae en todas las trampas; Centavito, primo de Moni; Ofertín, el villano etiqueta).
Respondé SOLO JSON válido en español:
{
 "nota_general": 1-10,
 "me_quedaria_hasta": "mm:ss en que te irías si fueras un espectador normal, y por qué",
 "gancho_0_30": "qué funciona y qué no en los primeros 30 segundos",
 "momentos_aburridos": ["mm:ss - por qué"],
 "chistes_que_funcionan": ["mm:ss - cuál"],
 "chistes_que_no": ["mm:ss - cuál y por qué"],
 "voces": "naturalidad, acento, errores de pronunciación con el segundo exacto",
 "problemas_visuales": ["mm:ss - qué se ve mal"],
 "ritmo": "cortes, música, efectos: qué cambiarías",
 "claridad_de_datos": "se entienden los números? alguno confuso o sospechoso?",
 "titulo_y_miniatura": "si el título es '7 cosas que ya no vale la pena comprar en 2027', ¿el video cumple la promesa?",
 "cambios_obligatorios": ["los 3 a 6 cambios más importantes antes de publicar, concretos"],
 "publicaria": "sí / no / con cambios"
}"""

def req(url, data=None, headers=None, method=None):
    r = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    return urllib.request.urlopen(r, timeout=900)

size = os.path.getsize(video)
r = req(f"{BASE}/upload/v1beta/files", json.dumps({"file": {"display_name": os.path.basename(video)}}).encode(),
        {"X-Goog-Upload-Protocol": "resumable", "X-Goog-Upload-Command": "start", "X-Goog-Upload-Header-Content-Length": str(size),
         "X-Goog-Upload-Header-Content-Type": "video/mp4", "Content-Type": "application/json"})
up = r.headers["X-Goog-Upload-URL"]
f = json.load(req(up, open(video, "rb").read(), {"X-Goog-Upload-Offset": "0", "X-Goog-Upload-Command": "upload, finalize", "Content-Length": str(size)}))["file"]
print("subido", f["name"], flush=True)
while f.get("state") == "PROCESSING":
    time.sleep(10); f = json.load(req(f"{BASE}/v1beta/{f['name']}"))
if f.get("state") != "ACTIVE": sys.exit(f"falló el procesamiento: {f}")
body = {"contents": [{"parts": [{"file_data": {"file_uri": f["uri"], "mime_type": "video/mp4"}}, {"text": PROMPT}]}],
        "generationConfig": {"responseMimeType": "application/json"}}
for k in range(8):
    m = MODELOS[k % len(MODELOS)]
    try:
        d = json.load(req(f"{BASE}/v1beta/models/{m}:generateContent", json.dumps(body).encode(), {"Content-Type": "application/json"}))
        txt = d["candidates"][0]["content"]["parts"][-1]["text"]
        try: res = json.loads(txt)
        except Exception: res = {"_crudo": txt}
        res["_modelo"] = d.get("modelVersion"); json.dump(res, open(out, "w"), ensure_ascii=False, indent=1); print("ok", m); break
    except urllib.error.HTTPError as e:
        print("error", m, e.code, e.read().decode()[:200], flush=True); time.sleep(15 * (k + 1))
try: req(f"{BASE}/v1beta/{f['name']}", method="DELETE")
except Exception: pass

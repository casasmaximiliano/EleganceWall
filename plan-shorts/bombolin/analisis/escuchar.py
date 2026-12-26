"""Ver y ESCUCHAR videos públicos de YouTube con Gemini (la clave la pone el proxy). Uso: python3 escuchar.py CARPETA id1 id2 …
Guarda CARPETA/ID.json: frases con segundos y quién habla, música, efectos, planos, gancho, final. Gratis hasta 8 h de video por día.
Lo que devuelve es material para analizar: no se copian letras, frases ni personajes."""
import json, os, re, sys, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor as T
MODS = os.environ.get("GEMINI_MODELO", "gemini-3.5-flash-lite,gemini-3.7-flash,gemini-3.6-flash,gemini-3.1-flash-lite,gemini-3.5-flash").split(",")
LLENO = set()   # gratis: 20 pedidos por día y por modelo; el que se agota no se vuelve a llamar
PED = """Mira y escucha este video infantil completo. Responde SOLO un JSON, en español, con: idioma; duracion_s;
frases: lista de {t, quien, texto, cantado} con TODO lo que se oye, textual, en su idioma; musica (estilo, velocidad, si es cantada, desde qué segundo);
efectos: lista de {t, sonido}; planos: lista de {t, que_se_ve}, uno por cada corte de cámara; gancho (qué pasa exactamente entre 0 y 2 s, en imagen y sonido);
problema; intentos; solucion_t (segundo en que se resuelve, o null); final (cómo termina y si enlaza con el principio); texto_en_pantalla;
por_que_engancha (una frase). Si algo no se oye o no se entiende, escribe "no se entiende": no inventes."""
def pedir(i, O):
    r = f"{O}/{i}.json"
    if os.path.exists(r): return i, "ya estaba"
    c = dict(contents=[dict(parts=[dict(file_data=dict(file_uri=f"https://www.youtube.com/watch?v={i}")), dict(text=PED)])], generationConfig=dict(responseMimeType="application/json", temperature=0.1))
    e = "sin modelos con cupo"
    for m in MODS:
        if m in LLENO: continue
        try:
            q = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", json.dumps(c).encode(), {"Content-Type": "application/json"})
            d = json.load(urllib.request.urlopen(q, timeout=100))
            j = json.loads("".join(p.get("text", "") for p in d["candidates"][0]["content"]["parts"]))
            j = j[0] if isinstance(j, list) else j
            j["_modelo"] = m
            json.dump(j, open(r, "w"), ensure_ascii=False, indent=1); return i, "OK " + m
        except urllib.error.HTTPError as x:
            e = f"{m} {x.code}"
            if x.code in (404, 429): LLENO.add(m)
        except Exception as x: e = f"{m} {x!r}"[:200]
    return i, "ERROR " + e
if __name__ == "__main__":
    O = sys.argv[1]; os.makedirs(O, exist_ok=True)
    with T(3) as p:
        for x in p.map(lambda i: pedir(i, O), sys.argv[2:]): print(*x, flush=True)

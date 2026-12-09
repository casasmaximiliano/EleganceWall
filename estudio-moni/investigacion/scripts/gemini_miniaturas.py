"""Etiqueta miniaturas a ciegas con Gemini (no sabe cuáles ganaron) para después cruzar con el puntaje.
Uso: python3 gemini_miniaturas.py ids.txt salida.jsonl [--lote 8] [--hilos 4]
"""
import base64, json, os, sys, urllib.request, concurrent.futures as cf, time
a = sys.argv[1:]; ids = open(a[0]).read().split(); out = a[1]
lote = int(a[a.index("--lote") + 1]) if "--lote" in a else 8
hilos = int(a[a.index("--hilos") + 1]) if "--hilos" in a else 4
hechos = set()
if os.path.exists(out):
    hechos = {json.loads(l)["id"] for l in open(out) if l.strip()}
ids = [i for i in ids if i not in hechos]
PROMPT = """Te paso {n} miniaturas de YouTube en orden, con su id antes de cada imagen. Para CADA una devolvé un objeto JSON con:
id, hay_cara (bool), emocion_cara (ninguna/sorpresa/miedo/alegria/enojo/seria), personaje_animado (bool),
palabras_texto (número de palabras escritas), texto_literal, numero_o_monto (bool), flecha_o_circulo (bool),
contraste (alto/medio/bajo), color_dominante, fondo (liso/foto/escena/captura), objeto_central (qué es),
logo_marca (bool), antes_despues_o_vs (bool), curiosidad_incompleta (bool: deja algo sin resolver),
legible_en_movil (bool), estilo (foto_real/ilustracion/3d/captura/collage).
Respondé SOLO una lista JSON."""
def baja(i):
    for q in ("hqdefault", "mqdefault"):
        try: return urllib.request.urlopen(f"https://i.ytimg.com/vi/{i}/{q}.jpg", timeout=20).read()
        except Exception: pass
def run(grupo):
    parts = [{"text": PROMPT.format(n=len(grupo))}]
    for i in grupo:
        img = baja(i)
        if not img: continue
        parts += [{"text": f"id: {i}"}, {"inline_data": {"mime_type": "image/jpeg", "data": base64.b64encode(img).decode()}}]
    body = {"contents": [{"parts": parts}], "generationConfig": {"responseMimeType": "application/json"}}
    for k in range(8):
        m = ["gemini-flash-latest", "gemini-3.5-flash", "gemini-3.5-flash-lite"][k % 3]
        try:
            req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",
                                         data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
            r = json.load(urllib.request.urlopen(req, timeout=300))
            return json.loads(r["candidates"][0]["content"]["parts"][-1]["text"])
        except Exception as e:
            time.sleep(10 * (k + 1)); err = e
    print("error", grupo[0], err, flush=True); return []
grupos = [ids[i:i + lote] for i in range(0, len(ids), lote)]
with cf.ThreadPoolExecutor(hilos) as ex, open(out, "a") as f:
    for n, res in enumerate((f.result() for f in cf.as_completed([ex.submit(run, g) for g in grupos])), 1):
        for o in res: f.write(json.dumps(o, ensure_ascii=False) + "\n")
        f.flush(); print(f"{n}/{len(grupos)}", flush=True)

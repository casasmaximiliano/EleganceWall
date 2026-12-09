"""Analiza videos de YouTube con Gemini (la clave la inyecta el proxy). Salida: un JSON por video.
Uso: python3 gemini_video.py lista_ids.txt salida_dir [--modelo gemini-flash-latest] [--hilos 6]
lista_ids.txt: un video_id por línea (opcional: id|grupo).
"""
import json, os, sys, time, urllib.request, urllib.error, concurrent.futures as cf
a = sys.argv[1:]; lista, out = a[0], a[1]
modelo = a[a.index("--modelo") + 1] if "--modelo" in a else "gemini-flash-latest"
MODELOS = [modelo, "gemini-3.5-flash", "gemini-3.5-flash-lite"]
hilos = int(a[a.index("--hilos") + 1]) if "--hilos" in a else 6
os.makedirs(out, exist_ok=True)
PROMPT = """Analizá este video de YouTube como guionista y estratega de un canal de finanzas personales. Respondé SOLO JSON válido, en español, con estas claves:
{
 "transcripcion": "guion completo palabra por palabra con marcas [mm:ss] cada frase (si dura más de 3 min, las frases de los primeros 60 s completas y después un resumen por bloques de 30 s)",
 "formato_visual": "una de: cara_a_camara, animacion_2d, animacion_3d, stock_y_voz, gameplay_dividido, texto_y_voz, entrevista_calle, slides, mixto",
 "personajes": "quién aparece o habla (narrador, persona, personajes animados)",
 "gancho_texto": "lo que se dice en los primeros 3 segundos, literal",
 "gancho_visual": "qué se ve en los primeros 3 segundos",
 "texto_en_pantalla_inicio": "texto escrito en pantalla en el primer segundo",
 "tipo_gancho": "una de: pregunta, cifra_impactante, afirmacion_polemica, historia_personal, promesa, curiosidad_incompleta, consecuencia_dolorosa, comparacion, otro",
 "segundos_hasta_primer_dato": numero,
 "promesa": "qué le promete al espectador, en una frase",
 "tema": "tema concreto",
 "categoria": "una de: cuanto_gana_famoso, costo_real_cotidiano, truco_precios, empresa_por_dentro, historia_empresa, ahorro_consejos, deuda_tarjeta, inversion, inflacion_macro, noticia_economica, mentalidad_habitos, curiosidad_dinero, otro",
 "estructura": ["lista de beats en orden: [mm:ss] qué pasa"],
 "cortes_por_10s": numero aproximado de cambios de plano/imagen cada 10 segundos,
 "ritmo_palabras_por_minuto": numero aproximado,
 "emocion_dominante": "una de: sorpresa, indignacion, curiosidad, miedo, humor, aspiracion, empatia, calma",
 "cierre": "cómo termina (loop, CTA suscribirse, pregunta, remate, corte abrupto) y frase literal final",
 "pide_suscribirse_o_comentar": "texto literal si lo hace, o vacío",
 "fuentes_mencionadas": "si cita fuentes de los datos",
 "musica_y_sonido": "música, efectos, voz humana o sintética",
 "puntos_fuertes": ["3 a 5 cosas concretas que retienen al espectador, con el segundo"],
 "puntos_debiles": ["2 a 4 momentos donde alguien deslizaría o se iría, con el segundo y por qué"],
 "pais_o_acento": "país o acento del narrador"
}"""
def run(vid):
    f = os.path.join(out, vid + ".json")
    if os.path.exists(f): return vid, "ya"
    body = {"contents": [{"parts": [{"file_data": {"file_uri": f"https://www.youtube.com/watch?v={vid}"}}, {"text": PROMPT}]}],
            "generationConfig": {"mediaResolution": "MEDIA_RESOLUTION_LOW", "responseMimeType": "application/json"}}
    for k in range(8):
        m = MODELOS[k % len(MODELOS)]
        try:
            req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",
                                         data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
            d = json.load(urllib.request.urlopen(req, timeout=600))
            txt = d["candidates"][0]["content"]["parts"][-1]["text"]
            try: res = json.loads(txt)
            except Exception: res = {"_crudo": txt}
            res["_uso"] = d.get("usageMetadata", {}); res["_modelo"] = d.get("modelVersion")
            json.dump(res, open(f, "w"), ensure_ascii=False, indent=1); return vid, "ok"
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:300]
            if e.code in (429, 503): time.sleep(15 * (k + 1)); continue
            if e.code in (400, 403, 404):
                json.dump({"_error": msg}, open(f, "w")); return vid, f"error {e.code}"
            time.sleep(10 * (k + 1))
        except Exception as e:
            time.sleep(10 * (k + 1))
    return vid, "falló"
ids = [l.split("|")[0].strip() for l in open(lista) if l.strip() and not l.startswith("#")]
with cf.ThreadPoolExecutor(hilos) as ex:
    for i, (v, st) in enumerate((f.result() for f in cf.as_completed([ex.submit(run, x) for x in ids])), 1):
        print(f"{i}/{len(ids)} {v} {st}", flush=True)

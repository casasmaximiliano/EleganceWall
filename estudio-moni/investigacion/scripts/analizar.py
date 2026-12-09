"""Análisis cuantitativo de canales y videos. Uso: python3 analizar.py dir_datos salida_dir
Calcula por video el 'puntaje' = vistas / mediana de vistas del mismo canal y formato (Short o largo), para comparar
dentro de cada canal (controla tamaño del canal). Exporta CSV y un resumen de rasgos de títulos de ganadores vs perdedores.
Solo usa videos con más de 14 días (para que las vistas se estabilicen)."""
import json, os, sys, re, csv, statistics as st, datetime as dt, collections
D, O = sys.argv[1], sys.argv[2]; os.makedirs(O, exist_ok=True)
C = json.load(open(os.path.join(D, "canales.json"))); V = json.load(open(os.path.join(D, "videos.json")))
HOY = dt.datetime(2026, 12, 9)
EMO = re.compile("[\U0001F300-\U0001FAFF☀-➿]")
CAT = [("cuanto_gana", r"cu[aá]nto (gana|dinero gana|cobra|ganan)|sueldo de|salario de|fortuna de|patrimonio"),
       ("costo_real", r"cu[aá]nto (cuesta|sale|gast|pag)|me cost[oó]|pagu[eé]|costo de vida|precio real"),
       ("truco_precios", r"truco|trampa|supermercado|oferta|descuento|black friday|marketing|te enga"),
       ("empresa_dentro", r"c[oó]mo gana dinero|modelo de negocio|negocio de|por dentro|c[oó]mo funciona"),
       ("historia_empresa", r"quebr|historia de|la ca[ií]da|el fin de|c[oó]mo naci[oó]|imperio"),
       ("ahorro", r"ahorr|gastos hormiga|presupuesto|50/30/20|fondo de emergencia|frugal|minimalis"),
       ("deuda", r"deuda|tarjeta de cr[eé]dito|cuotas|pr[eé]stamo|intereses"),
       ("inversion", r"invert|inversi[oó]n|acciones|bolsa|cripto|bitcoin|etf|s&p|dividend|cedear|plazo fijo"),
       ("macro", r"inflaci[oó]n|d[oó]lar|econom[ií]a|crisis|milei|banco central|recesi"),
       ("mentalidad", r"h[aá]bito|ricos|millonari|pobre|mentalidad|libertad financiera|errores"),
       ("curiosidad", r"qu[eé] pasar[ií]a|curios|sab[ií]as|datos")]
def cat(t):
    t = t.lower()
    for k, rx in CAT:
        if re.search(rx, t): return k
    return "otro"
def rasgos(t):
    tl = t.lower()
    return dict(largo=len(t), palabras=len(t.split()), numero=bool(re.search(r"\d", t)), dinero=bool(re.search(r"[$€]|\bd[oó]lar|\busd\b|millon", tl)),
                pregunta="?" in t, emoji=bool(EMO.search(t)), mayus=bool(re.search(r"\b[A-ZÁÉÍÓÚÑ]{4,}\b", t)),
                primera_persona=bool(re.search(r"\b(me|mi|mis|yo|pagu[eé]|gast[eé]|ahorr[eé]|compr[eé]|dej[eé]|hice|prob[eé])\b", tl)),
                vos=bool(re.search(r"\b(vos|ten[eé]s|pod[eé]s|sab[eé]s|hac[eé]s)\b", tl)), tu=bool(re.search(r"\b(tu|tus|t[uú]|puedes|tienes|sabes|haces)\b", tl)),
                cuanto=bool(re.search(r"cu[aá]nto", tl)), porque=bool(re.search(r"por qu[eé]", tl)), como=bool(re.search(r"\bc[oó]mo\b", tl)),
                lista=bool(re.search(r"^\d+\s|\b\d+\s+(cosas|formas|h[aá]bitos|errores|trucos|reglas|consejos|pasos|maneras|ideas)", tl)),
                hashtag="#" in t, vs=bool(re.search(r"\bvs\.?\b", tl)))
filas = []
porc = collections.defaultdict(list)
for v in V.values():
    edad = (HOY - dt.datetime.fromisoformat(v["pub"])).days
    if edad < 14 or v["dur"] == 0: continue
    v["_edad"] = edad; v["_short"] = v["dur"] <= 180
    porc[(v["canal"], v["_short"])].append(v["vistas"])
med = {k: st.median(x) for k, x in porc.items() if len(x) >= 5}
for v in V.values():
    if "_edad" not in v: continue
    k = (v["canal"], v["_short"])
    if k not in med or med[k] < 50: continue
    c = C.get(v["canal"], {})
    r = dict(id=v["id"], canal=c.get("titulo", ""), canal_id=v["canal"], subs=c.get("subs", 0), pais=c.get("pais", ""), short=v["_short"], dur=v["dur"],
             pub=v["pub"][:10], edad=v["_edad"], vistas=v["vistas"], likes=v["likes"], coms=v["coms"], mediana_canal=med[k],
             puntaje=round(v["vistas"] / med[k], 3), cat=cat(v["titulo"] + " " + " ".join(v.get("tags", [])[:5])), titulo=v["titulo"])
    r.update(rasgos(v["titulo"])); filas.append(r)
with open(os.path.join(O, "videos_puntaje.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(filas[0].keys())); w.writeheader(); w.writerows(filas)
def resumen(sub, nombre):
    gan = [r for r in sub if r["puntaje"] >= 3]; per = [r for r in sub if r["puntaje"] <= 0.33]; tod = sub
    out = [f"## {nombre}: {len(tod)} videos · ganadores (≥3× la mediana del canal) {len(gan)} · perdedores (≤⅓) {len(per)}"]
    out.append("| rasgo del título | todos | ganadores | perdedores | ganadores ÷ todos |"); out.append("|---|---|---|---|---|")
    for k in ["numero", "dinero", "pregunta", "emoji", "mayus", "primera_persona", "vos", "tu", "cuanto", "porque", "como", "lista", "hashtag", "vs"]:
        p = lambda xs: sum(1 for r in xs if r[k]) / max(1, len(xs)) * 100
        out.append(f"| {k} | {p(tod):.0f} % | {p(gan):.0f} % | {p(per):.0f} % | {p(gan) / max(.1, p(tod)):.2f} |")
    for k in ["largo", "palabras", "dur"]:
        m = lambda xs: st.median([r[k] for r in xs]) if xs else 0
        out.append(f"| {k} (mediana) | {m(tod):.0f} | {m(gan):.0f} | {m(per):.0f} | |")
    out.append(""); out.append("| categoría | videos | % de ganadores en la categoría | puntaje mediano |"); out.append("|---|---|---|---|")
    cs = collections.defaultdict(list)
    for r in tod: cs[r["cat"]].append(r)
    for k, xs in sorted(cs.items(), key=lambda kv: -sum(1 for r in kv[1] if r["puntaje"] >= 3) / len(kv[1])):
        if len(xs) < 30: continue
        out.append(f"| {k} | {len(xs)} | {sum(1 for r in xs if r['puntaje'] >= 3) / len(xs) * 100:.1f} % | {st.median([r['puntaje'] for r in xs]):.2f} |")
    return "\n".join(out)
txt = [resumen([r for r in filas if r["short"]], "Shorts (≤3 min)"), "", resumen([r for r in filas if not r["short"]], "Largos (>3 min)")]
open(os.path.join(O, "rasgos_titulos.md"), "w").write("\n".join(txt) + "\n")
print(len(filas), "videos analizados ·", len(set(r["canal_id"] for r in filas)), "canales")
print("\n".join(txt))

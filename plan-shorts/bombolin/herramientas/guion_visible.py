"""«Todo lo que se dice se ve», revisado en el GUION, antes de dibujar nada (28/12, idea del usuario).
Una IA gratuita (Gemini) lee cada frase junto con lo que está programado que pase en pantalla en esa frase (quién está, qué hace,
cara, objetos, caminatas, vista) y dice qué falta. Antes, un control sin IA: nadie puede hablar ni actuar si no está en la escena.

Uso: python3 herramientas/guion_visible.py DIA [--escenas 3,16] [--modelo M] [--texto]     (--texto: solo muestra lo que se manda)
Salida: DIA/frase, qué falta y con qué acción del motor se arregla. Termina con 1 si falta algo y con 2 si quedó algo sin revisar.
No reemplaza la hoja de control: el guion puede pedir la acción y el dibujo salir mal. Se usan los dos."""
import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(B, "episodios"))
# cada modelo tiene su propio cupo gratis: si uno se llena, sigue el otro. El primero es el que mejor anduvo en la prueba
MODELOS = ("gemini-3.1-flash-lite", "gemini-3.5-flash-lite", "gemini-3-flash-preview")
QUIEN = {"PIPO": "Bombolín", "TOTO": "Toto", "LULA": "Lula", "ZUMBI": "Zumbi", "ABU": "Abu Tortu", "ALL": "Todos"}
LUGAR = {"plaza": "plaza con tobogán, columpio, subibaja, fuente y banco", "noche_plaza": "plaza de noche con tobogán, columpio, subibaja, fuente y banco",
         "casaabu": "living de la abuela con reloj de pie grande, sillón, ventana, lámpara", "valle_noche": "valle de dinosaurios de noche con volcán con lava, hongos que brillan, palmeras, nido",
         "valle_dinos": "valle de dinosaurios con volcán, palmeras, nido", "noche_nieve": "nieve de noche con lago helado, pinos y cabaña", "snow": "nieve con lago helado, pinos y cabaña",
         "noche_bosque": "bosque de noche con tronco hueco, árboles, arroyo y luciérnagas", "bosque": "bosque con tronco hueco, árboles y arroyo",
         "night": "jardín de noche con huerta de zanahorias, flores y casa", "meadow": "jardín con huerta, flores y casa", "noche_playa": "playa de noche con mar, luna, muelle y puente", "playa": "playa con mar, muelle y palmeras"}
NOTA = "quien habla mueve la boca solo; las risas y gritos se oyen"
nom = lambda w: QUIEN.get(w, str(w).replace("G:", ""))  # noqa: E731


def tramo(it, k, n):
    a = it.get("frm", 0)
    a = a if isinstance(a, int) else a[0]
    b = it.get("hasta", None)
    b = b[0] if isinstance(b, (tuple, list)) else b
    m = it.get("mode")
    if m == "walk":  # hasta que llega (o hasta la frase siguiente)
        b = a + (3 if (it.get("dur") or 0) > 6 else 1)
    if b is None:
        b = a if m in ("accion", "cara", "sfx", "heart", "fuegos", "rafaga") else n
    return a <= k <= b


def describe(it):
    m, w = it.get("mode"), nom(it.get("who", ""))
    if m == "accion":
        return f"{w}: {it['que']}" + (f" (hacia {nom(it['hacia'])})" if it.get("hacia") else "")
    if m == "cara":
        return f"{w}: cara de {it['emo']}"
    if m == "on":
        return f"objeto «{it.get('sp') or it.get('em')}» sobre {w}"
    if m == "ground":
        return f"objeto en el piso «{it.get('sp') or it.get('em')}»" + (f" que {nom(it['con'][0])} arrastra" if it.get("con") else "")
    if m == "vivo":
        return "objeto «%s»%s" % (it.get("sp") or it.get("id"), " (en manos de %s)" % nom(it["en"]) if isinstance(it.get("en"), str) else "")
    if m == "fuegos":
        return f"fuego artificial {it.get('tipo') or it.get('show')}" + (f" que escribe {it['texto']}" if it.get("texto") else "")
    if m == "sfx":
        return f"sonido {it.get('name')}"
    if m == "walk":
        z = it.get("alto") or 0
        t = it["to"] if isinstance(it["to"], str) else "otro lugar"
        return f"{w}: " + ("vuela o viaja por el aire a " if z > 1 else "corre a " if it.get("correr") else "va a ") + t
    extra = {q: v for q, v in it.items() if q not in ("mode", "frm", "hasta", "who", "dt", "vol") and isinstance(v, (str, int, float))}
    return f"{m} {w} {extra}".strip()


def escenas(dia, solo=None):
    import programa as P
    out, malos = [], []
    for i, sc in enumerate(P.story(dia)):
        if sc[0] in ("SONG", "SONGCLIP") or (solo and i not in solo):
            continue
        sg = P.scene_seg(sc, (dia, i))
        if sg.get("clip") or sg.get("dance"):
            continue
        mu = sg.get("mundo") or {}
        its = list(sg.get("stage") or []) + list(sg.get("ret") or []) + list(mu.get("walk") or []) + list(mu.get("juegos") or mu.get("juego") or [])
        gente = list(sg.get("chars", [])) + ["G:" + g for g in sg.get("guests", [])]
        n = len(sg["lines"])
        for it in its:
            w = it.get("who")
            if isinstance(w, str) and w not in gente and w != "ALL":
                malos.append((i, it.get("frm", 0), f"{nom(w)} actúa ({describe(it)}) pero no está en la lista de la escena: no se dibuja"))
        for k, (sp, _) in enumerate(sg["lines"]):
            if sp not in gente and sp != "ALL" and not sp.endswith(" eco"):  # el eco es una voz que viene de lejos
                malos.append((i, k, f"{nom(sp)} habla y no está en la lista de la escena: no se dibuja"))
        its = [it for it in its if it.get("mode") not in ("luz", "ritmo", "cam")]
        otros = {q: v for q, v in mu.items() if q not in ("pos", "walk", "cam", "theme", "name") and v}
        t = [f"ESCENA {i} · lugar: {LUGAR.get(sg.get('theme'), sg.get('theme'))} · en pantalla: {', '.join(nom(w) for w in gente)}"
             + (f" · además: {str(otros)[:300]}" if otros else "")]
        cams = [c for c in mu.get("cam", []) if isinstance(c.get("frm", 0), int)]
        for k, (sp, tx) in enumerate(sg["lines"]):
            v = [c.get("vista") for c in cams if c.get("frm", 0) <= k]
            ve = [describe(it) for it in its if tramo(it, k, n)]
            t.append(f"  {i}.{k} {nom(sp)} dice «{tx}» → se ve: {'; '.join(ve) or 'nada especial, están parados'}" + (f" [vista {v[-1]}]" if v else ""))
        out.append((i, "\n".join(t)))
    return out, malos


# Se le pide un juicio por CADA frase. Medido el 28/12 con 15 errores plantados en el especial: pidiendo «solo lo que falta», 3 de 15; frase por
# frase, 10 de 15 (gemini-3.1-flash-lite) y 7 de 15 (3.5-flash-lite), con ~1 aviso cada 4 frases; en dos pasos marca demasiado y agota el cupo.
# Haiku 8 y Sonnet 7 de 15 con 100 000 a 150 000 tokens cada uno. Por eso: esto filtra gratis y quien arma el capítulo decide.
CAMPOS = dict(frase="escena.frase, por ejemplo 16.2", se_dice="la frase, textual", deberia_verse="lo concreto que un niño espera VER al oírla; «nada» si no nombra nada concreto",
              prueba="copia textual de lo que lo muestra; «no está» si nada lo muestra", veredicto="", arreglo="acción, cara u objeto para agregar; vacío si se ve")
ESQ = dict(type="OBJECT", required=["frases"], properties=dict(frases=dict(type="ARRAY", items=dict(
    type="OBJECT", propertyOrdering=list(CAMPOS), required=list(CAMPOS),
    properties={k: dict(type="STRING", enum=["se ve", "no se ve", "nada concreto"]) if k == "veredicto" else dict(type="STRING", description=d) for k, d in CAMPOS.items()}))))


def pregunta():
    import acciones
    return ("Eres el revisor estricto de un dibujo animado para niños de 2 a 6 años que se tiene que entender SIN sonido. Regla: todo lo que se dice se ve. "
            "Abajo está cada frase con lo que está programado que se vea justo en ella. Da una entrada por CADA frase, sin saltear ninguna. Primero escribe qué debería "
            "verse según la frase, sin mirar lo programado; después busca la prueba textual. Un movimiento distinto o de otro personaje NO es prueba: si dice que llueve y solo hay "
            "«Lula: saltitos», no se ve; señalar algo no prueba que ese algo pase. Si alguien se cae, se esconde, tiembla de frío, abraza o usa un juego, tiene que estar ESA "
            "acción de ESE personaje. «va a otro lugar» solo prueba que camina. Un objeto que se nombra tiene que figurar como objeto o ser parte del lugar. «¡Adiós!» pide que se vaya; "
            "«¡No lo tengo!», que se le escape. Si es un deseo, una pregunta, un plan a futuro o un saludo: «nada concreto». "
            f"{NOTA}. Acciones del motor (no inventes otras): {', '.join(sorted(acciones.TIPOS))}. Caras: risa, miedo, enojo, verguenza, sorpresa, triste. Contesta en español.\n\n")


def preguntar(txt, modelos):
    cuerpo = json.dumps(dict(contents=[dict(parts=[dict(text=pregunta() + txt)])], generationConfig=dict(temperature=0, response_mime_type="application/json", response_schema=ESQ))).encode()
    err = ""
    for v in range(3):
        for m in modelos:
            try:
                q = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", cuerpo, {"Content-Type": "application/json"})
                r = json.load(urllib.request.urlopen(q, timeout=60))
                return json.loads("".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"]))["frases"], m
            except urllib.error.HTTPError as e:
                err = f"{m} {e.code}"
            except Exception as e:  # noqa: BLE001
                err = f"{m} {str(e)[:60]}"
        time.sleep(10 + 15 * v)
    return None, err


def caras_que_no_existen(dia, solo=None):
    """CARA(invitado, emoción) sin dibujo de esa cara: en pantalla no cambia nada."""
    import programa as P
    rig = os.environ.get("BOMBOLIN_RIG") or os.path.join(os.environ.get("BOMBOLIN_ASSETS", ""), "rig_hd")
    out = {}
    for i, sc in enumerate(P.story(dia)):
        if sc[0] in ("SONG", "SONGCLIP") or (solo and i not in solo):
            continue
        for it in P.scene_seg(sc, (dia, i)).get("stage") or []:
            w = str(it.get("who", ""))
            if it.get("mode") == "cara" and w.startswith("G:") and not os.path.exists(os.path.join(rig, w[2:], "tres4", f"body_{it['emo']}_m0.png")):
                out.setdefault((w[2:], it["emo"]), []).append(f"{i}.{it.get('frm', 0)}")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dia", type=int)
    ap.add_argument("--escenas")
    ap.add_argument("--modelo")
    ap.add_argument("--texto", action="store_true")
    a = ap.parse_args()
    es, malos = escenas(a.dia, set(map(int, a.escenas.split(","))) if a.escenas else None)
    if a.texto:
        print("\n".join(t for _, t in es))
        return 0
    for i, k, t in malos:
        print(f"SIN DIBUJAR {i}.{k}: {t}")
    for (w, e), fs in caras_que_no_existen(a.dia, set(map(int, a.escenas.split(","))) if a.escenas else None).items():
        malos.append((0, 0, ""))
        print(f"CARA SIN DIBUJO: {w} con «{e}» no cambia nada en pantalla (frases {', '.join(fs)}) · python3 3d/caras_invitados.py")
    lotes = [es[j:j + 3] for j in range(0, len(es), 3)]
    with ThreadPoolExecutor(3) as p:
        res = list(p.map(lambda L: preguntar("\n\n".join(t for _, t in L), (a.modelo,) if a.modelo else MODELOS), lotes))
    n = sin = 0
    for L, (f, m) in zip(lotes, res):
        if f is None:
            sin += 1
            print(f"SIN REVISAR escenas {L[0][0]}–{L[-1][0]} ({m})")
            continue
        dichas = {x["frase"] for x in f}
        falta = [q for _, t in L for q in re.findall(r"^  (\d+\.\d+) ", t, re.M) if q not in dichas]
        if falta:
            sin += 1
            print("SIN REVISAR (la IA las salteó): " + ", ".join(falta))
        for x in f:
            if x["veredicto"] == "no se ve":
                n += 1
                print(f"FALTA {x['frase']} «{x['se_dice'][:60]}» → {x['deberia_verse']} · arreglo: {x['arreglo']}")
    print(f"TOTAL: {len(malos)} sin dibujar, {n} frases para mirar, {sin} grupos sin revisar · {sorted({m for _, m in res if m})}")
    return 2 if sin else 1 if n or malos else 0


if __name__ == "__main__":
    sys.exit(main())

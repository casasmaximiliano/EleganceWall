"""Serie de historias (MANUAL v2): diálogos con voces de ElevenLabs v3 por personaje, escenas, pizarra, música de comedia y efectos.
Uso: python3 build_historia.py e07_7cosas  → out/timeline, out/audio, out/srt (después: node render_explica.js e07_7cosas)
"""
import importlib.util, json, os, re, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "video"))
import build_audio as A  # noqa: E402  (efectos sintetizados)
import eleven as EL  # noqa: E402
from build_explica import srt_time, chunks, OUT  # noqa: E402
SR = EL.SR; assert A.SR == SR
CARD, INTRO, OUTRO = 1.6, 0.15, 6.0
GAP = {"escena": 0.12, "pizarra": 0.32}
TAG = re.compile(r"\[[^\]]*\]\s*")
MUSICA = "playful cartoon comedy background music loop, pizzicato strings, bassoon, light percussion, bouncy and sneaky, no vocals"
SFX = {"kaching": lambda: A.kaching(.2), "boing": lambda: A.boing(.2), "pop": lambda: A.pop(.25), "desinfla": lambda: A.deflate(.18),
       "alerta": lambda: A.alert(.14), "golpe": lambda: A.thump(110, .35, .4), "ding": lambda: A.ding(.12), "whoosh": lambda: A.whoosh(.3, .1)}

def load(slug):
    import historia; historia.B.clear()
    p = os.path.join(HERE, "guiones", slug + ".py")
    sp = importlib.util.spec_from_file_location(slug, p); g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
    return g

def efecto(k):
    if k in SFX: return SFX[k]()
    return EL.sfx(k, None, .6) * .5  # descripción libre → ElevenLabs

def build(slug):
    g = load(slug); M = g.META
    t = INTRO; scenes = []; clips = []; chapters = []; srt = []
    for it in g.B:
        if "cap" in it:
            chapters.append({"t": round(t, 2), "title": it["cap"]})
            if len(chapters) == 1: continue  # arranque en frío
            scenes.append({"type": "card", "start": round(t, 3), "dur": CARD, "title": it["cap"], "num": len(chapters) - 1}); t += CARD
            continue
        clip = EL.tts(it["voz"], it["quien"]); ad = len(clip) / SR
        txt = TAG.sub("", it["voz"]).strip()
        kind = "escena" if it["vis"].get("tipo") == "escena" else "pizarra"
        gap = GAP[kind]
        if kind == "pizarra" and scenes and scenes[-1]["type"] == "beat" and scenes[-1]["vis"].get("tipo") == "escena":
            gap_prev = .25; scenes[-1]["dur"] = round(scenes[-1]["dur"] + gap_prev, 3); t += gap_prev
        sc = {"type": "beat", "start": round(t, 3), "dur": round(ad + gap, 3), "audio": round(ad, 3), "text": txt, "quien": it["quien"],
              "vis": it["vis"], "subs": chunks(txt, ad), "cap": chapters[-1]["title"] if len(chapters) > 1 else "", "sfx": it.get("sfx")}
        scenes.append(sc); clips.append((t, clip)); srt.append((t, t + ad, txt)); t += ad + gap
    outro = t; scenes.append({"type": "outro", "start": round(t, 3), "dur": OUTRO}); total = round(t + OUTRO, 3)

    track = np.zeros(int((total + .5) * SR), dtype=np.float32)
    for st, c in clips: A.mix_at(track, c * .95, st)
    prev = None
    for sc in scenes:
        if sc["type"] == "card":
            A.mix_at(track, A.whoosh(.5, .14), max(0, sc["start"] - .1)); A.mix_at(track, A.thump(110, .25, .4), sc["start"] + .15); prev = None
        elif sc["type"] == "beat":
            v = sc["vis"]; key = (v.get("tipo"), v.get("escena")) if v.get("tipo") == "escena" else json.dumps(v, sort_keys=True)
            if key != prev: A.mix_at(track, A.whoosh(.28, .07), max(0, sc["start"] - .05))
            if v.get("tipo") in ("numero", "calc"): A.mix_at(track, A.ding(.07), sc["start"] + min(1.4, sc["audio"] * .6))
            if v.get("sticker"): A.mix_at(track, A.pop(.2), sc["start"] + .25)
            if sc.get("sfx"):
                for k in sc["sfx"].split("+"): A.mix_at(track, efecto(k.strip()), sc["start"] + (.0 if k.strip() in ("whoosh",) else .3))
            prev = key
    loop = EL.sfx(MUSICA, 22, .6); fl = int(1.0 * SR); n = len(track)
    m = np.zeros(n + len(loop), dtype=np.float32); pos = 0; ramp = np.linspace(0, 1, fl, dtype=np.float32)
    while pos < n:
        seg = loop.copy(); seg[:fl] *= ramp; seg[-fl:] *= ramp[::-1]
        m[pos:pos + len(seg)] += seg; pos += len(seg) - fl
    m = m[:n] / (np.max(np.abs(loop)) + 1e-6)
    gain = np.full(n, .055, dtype=np.float32)
    for sc in scenes:
        if sc["type"] in ("card", "outro"):
            a = int(sc["start"] * SR); b = int((sc["start"] + sc["dur"]) * SR); gain[a:b] = .16
    k = int(.4 * SR); gain = np.convolve(gain, np.ones(k) / k, mode="same").astype(np.float32)
    track += m * gain
    fade = int(2 * SR); track[-fade:] *= np.linspace(1, 0, fade)
    pk = np.max(np.abs(track))
    if pk > .98: track *= .98 / pk
    sf.write(os.path.join(OUT, "audio", f"{slug}.wav"), track, SR, subtype="PCM_16")
    with open(os.path.join(OUT, "srt", f"{slug}.srt"), "w", encoding="utf-8") as f:
        for i, (a, b, txt) in enumerate(srt, 1): f.write(f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{txt}\n\n")
    ts = lambda x: f"{int(x) // 60:02d}:{int(x) % 60:02d}"
    chap = "\n".join(f"{'00:00' if i == 0 else ts(c['t'])} {c['title']}" for i, c in enumerate(chapters))
    desc = (f"{M['descripcion_intro']}\n\n⏱️ Capítulos\n{chap}\n\n🪙 Moni Finanzas: historias de Villa Moneda con la plata de verdad detrás. Episodios nuevos miércoles, viernes y domingo.\n\n"
            "📚 Fuentes y supuestos:\n" + "\n".join("• " + f for f in g.FUENTES) +
            "\n\nContenido educativo. No es asesoramiento financiero. Voces y animaciones creadas con herramientas digitales.\n\n#finanzaspersonales #educacionfinanciera #monifinanzas")
    tl = dict(slug=slug, meta=M, fuentes=g.FUENTES, total=total, outro=round(outro, 3), scenes=scenes, chapters=chapters, descripcion=desc)
    json.dump(tl, open(os.path.join(OUT, "timeline", f"{slug}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    words = sum(len(s["text"].split()) for s in scenes if s["type"] == "beat")
    cortes = sum(1 for s in scenes if s["type"] == "beat")
    return total, words, len(chapters), cortes

if __name__ == "__main__":
    for slug in sys.argv[1:]:
        tot, w, c, k = build(slug)
        print(f"{slug}: {tot / 60:.1f} min · {w} palabras · {c} capítulos · {k} líneas ({k / tot * 10:.1f} cortes cada 10 s)", flush=True)

"""Videos largos explicativos SIN personajes: voz del narrador, música, efectos, línea de tiempo, subtítulos y descripción.
Uso: python3 build_explica.py e01_gta6   → out/timeline/e01_gta6.json, out/audio/e01_gta6.wav, out/srt/e01_gta6.srt
"""
import importlib.util, json, os, re, sys
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "video"))
import build_audio as A  # noqa: E402  (TTS Kokoro, música y efectos)

SR = A.SR
OUT = os.path.join(HERE, "out")
for d in ("timeline", "audio", "srt", "mp4", "stills", "thumbs"):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)
SPEAKER = "Narrador"
SPEED = 0.9      # un poco más pausado que en los Shorts
GAP = 0.5        # silencio entre frases
CARD = 1.9        # placa de capítulo
INTRO = 0.25
PAUSA = 0.35      # silencio extra antes de un número grande
OUTRO = 6.0       # pantalla final corta: alcanza para la pantalla final de YouTube (mínimo 5 s) sin que la gente se vaya

def load(slug):
    p = os.path.join(HERE, "guiones", slug + ".py")
    sp = importlib.util.spec_from_file_location(slug, p); g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
    return g

def srt_time(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s % 1) * 1000):03d}"

def chunks(text, ad):
    """Subtítulos de 2 a 5 palabras, con tiempos proporcionales a las letras."""
    words = text.split(); out = []; cur = []
    for w in words:
        cur.append(w)
        if len(cur) >= 5 or (len(cur) >= 2 and re.search(r"[.,:;?!]$", w)):
            out.append(" ".join(cur)); cur = []
    if cur:
        out.append(" ".join(cur))
    total = sum(len(c) + 1 for c in out); t = 0.0; res = []
    for c in out:
        d = ad * (len(c) + 1) / total; res.append({"t": round(t, 3), "d": round(d, 3), "txt": c}); t += d
    return res

def build(slug):
    g = load(slug); M = g.META
    t = INTRO; scenes = []; clips = []; chapters = []; srt = []
    for it in g.B:
        if "cap" in it:
            chapters.append({"t": round(t, 2), "title": it["cap"]})
            if len(chapters) == 1:
                continue  # arranque en frío
            scenes.append({"type": "card", "start": round(t, 3), "dur": CARD, "title": it["cap"], "num": len(chapters)})
            t += CARD
            continue
        if it["vis"].get("tipo") in ("numero", "calc") and scenes and scenes[-1]["type"] == "beat":
            scenes[-1]["dur"] = round(scenes[-1]["dur"] + PAUSA, 3); t += PAUSA  # respiro antes del dato fuerte
        clip = A.tts(it["voz"], SPEAKER, SPEED); ad = len(clip) / SR
        scenes.append({"type": "beat", "start": round(t, 3), "dur": round(ad + GAP, 3), "audio": round(ad, 3), "text": it["voz"],
                       "vis": it["vis"], "subs": chunks(it["voz"], ad), "cap": chapters[-1]["title"] if chapters else ""})
        clips.append((t, clip)); srt.append((t, t + ad, it["voz"])); t += ad + GAP
    outro = t
    scenes.append({"type": "outro", "start": round(t, 3), "dur": OUTRO})
    total = round(t + OUTRO, 3)

    track = np.zeros(int((total + .5) * SR), dtype=np.float32)
    for st, c in clips:
        A.mix_at(track, c * .95, st)
    prev = None
    for sc in scenes:  # efectos: whoosh en cada pantalla nueva, golpe en placas, ding en números grandes
        if sc["type"] == "card":
            A.mix_at(track, A.whoosh(.5, .14), max(0, sc["start"] - .1)); A.mix_at(track, A.thump(110, .25, .4), sc["start"] + .15)
        elif sc["type"] == "beat":
            v = sc["vis"]
            if v != prev:
                A.mix_at(track, A.whoosh(.28, .07), max(0, sc["start"] - .05))
            if v.get("tipo") in ("numero", "calc"):
                A.mix_at(track, A.ding(.07), sc["start"] + min(1.4, sc["audio"] * .6))
            prev = v
    m = A.music("minor", len(track) / SR)
    if len(m) < len(track):
        m = np.pad(m, (0, len(track) - len(m)))
    gain = np.full(len(track), .06, dtype=np.float32)
    for sc in scenes:
        if sc["type"] in ("card", "outro"):
            a = int(sc["start"] * SR); b = int((sc["start"] + sc["dur"]) * SR); gain[a:b] = .15
    k = int(.4 * SR); gain = np.convolve(gain, np.ones(k) / k, mode="same").astype(np.float32)
    track += m[:len(track)] * gain
    fade = int(2 * SR); track[-fade:] *= np.linspace(1, 0, fade)
    pk = np.max(np.abs(track))
    if pk > .98:
        track *= .98 / pk
    sf.write(os.path.join(OUT, "audio", f"{slug}.wav"), track, SR, subtype="PCM_16")
    with open(os.path.join(OUT, "srt", f"{slug}.srt"), "w", encoding="utf-8") as f:
        for i, (a, b, txt) in enumerate(srt, 1):
            f.write(f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{txt}\n\n")

    ts = lambda x: f"{int(x) // 60:02d}:{int(x) % 60:02d}"
    chap = "\n".join(f"{'00:00' if i == 0 else ts(c['t'])} {c['title']}" for i, c in enumerate(chapters))
    desc = (f"{M['descripcion_intro']}\n\n⏱️ Capítulos\n{chap}\n\n📺 Moni Finanzas: la plata detrás de todo. Videos nuevos cuatro veces por semana y shorts todos los días.\n\n"
            "📚 Fuentes y supuestos:\n" + "\n".join("• " + f for f in g.FUENTES) +
            "\n\nContenido educativo. No es asesoramiento financiero. Voz y animaciones creadas con herramientas digitales.\n\n#finanzaspersonales #educacionfinanciera #monifinanzas")
    tl = dict(slug=slug, meta=M, fuentes=g.FUENTES, total=total, outro=round(outro, 3), scenes=scenes, chapters=chapters, descripcion=desc)
    json.dump(tl, open(os.path.join(OUT, "timeline", f"{slug}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    words = sum(len(s["text"].split()) for s in scenes if s["type"] == "beat")
    return total, words, len(chapters)

if __name__ == "__main__":
    for slug in sys.argv[1:]:
        tot, w, c = build(slug)
        print(f"{slug}: {tot / 60:.1f} min · {w} palabras · {c} capítulos", flush=True)

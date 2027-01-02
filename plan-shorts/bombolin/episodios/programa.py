"""Programa diario de «Bombolín y sus amigos»: 10 a 12 minutos, 1920x1080 a 60 fps, solo en español.

Cada programa = gancho + presentación + historia del día (4–5 min) + bloques de la biblioteca
(¿Sabías qué?, canciones, juegos, cuentos cortitos) + «¡Otra aventura!» (repite la historia del día anterior)
+ Libro de Descubrimientos + «¡Hoy aprendimos!» + anticipo de mañana. Además, 2 shorts verticales por programa.

Uso: python3 programa.py --voices DIR --out DIR --dias 1,2,3 [--what prog,short] [--jobs 4]
"""
import argparse
import datetime as dt
import json
import re
import os
import subprocess
import sys
import wave
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import episode as E  # noqa: E402
import vivos as VV  # noqa: E402  (objetos con vida propia)
import reacciones as RX
import retencion as RT  # noqa: E402  (música de fondo, efectos, contador de la misión y luz bajita)
from extras_s1 import EXTRA, SHORTS  # noqa: E402
from staging import STAGE  # noqa: E402

E.FPS = 60
FPS = 60
R = E.R
SR = E.SR
START = dt.date(2026, 11, 26)
TARGET_MIN, TARGET_MAX = 630.0, 700.0  # contenido antes del cierre: 10:30 a 11:40 (con el cierre queda entre 11 y 12 min)

LIB = {
    "B": ["B01", "B04", "B02", "B03", "B08", "B09", "B05", "B06", "B10", "B07", "B11"],
    "F": ["F01", "F03", "F02", "F05", "F07", "F04", "F09", "F06", "F08", "F10", "F11", "F12", "F13", "F14", "F15"],
    "E": ["E01", "E02", "E04", "E03", "E05", "E06", "E07", "E08", "E09", "E10", "E11", "E12", "E13", "E14"],
    "C": ["C01", "C03", "C02", "C06", "C04", "C10", "C05", "C07", "C09", "C11", "C12", "C13", "C14", "C15", "C16",
          "C17", "C18", "D01", "D02", "D03", "D04", "D05", "D06", "D07", "D08", "D09", "D10"],
}
LABEL = {"B": ("💡", "¿Sabías qué?"), "F": ("🎸", "¡Hora de cantar!"), "SONG": ("🎸", "¡Hora de cantar!"),
         "E": ("🎲", "¡Hora de jugar!"),
         "C": ("📚", "¡Un cuento cortito!"), "OTRA": ("⭐", "¡Otra aventura de Bombolín!")}
# Desde el 28/11, «¡Hora de cantar!» es siempre una canción cantada de verdad (canciones/, ElevenLabs Music) con
# letra karaoke; las rimas habladas de la biblioteca («F») ya no entran en el programa.
PATTERN = [("B", 1), ("SONG", 1), ("E", 2), ("C", 2), ("OTRA", 1), ("E", 2), ("C", 2), ("B", 2), ("SONG", 1), ("E", 2),
           ("C", 2), ("B", 2), ("E", 2)]
SONG_LIST = ["plic", "correr", "cepillo", "pinguino", "cumple"]
ORIGINAL = {10, 11, 12, 13, 14, 15, 16, 17, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, *range(34, 200)}  # desde el 5/12: solo historia nueva (sin biblioteca ni «¡Otra aventura!»), por la regla de contenido reutilizado
SONG_DAY = {4: ["correr", "plic"], 5: ["cepillo", "correr"], 6: ["pinguino", "plic"], 7: ["cumple", "cepillo"]}  # el día de cada historia abre con su canción
# Renglones de la historia que se cantan con la canción de verdad: texto → (canción, primer renglón, último renglón)
SUNG = {"¡Plic, plic, ploc, llueve despacito, plic, plic, ploc, ya sale el solcito!": ("plic", 0, 1),
        "Arriba, abajo, chiki-chiki-brilla, dos minutos, ¡sí!, mañana y noche, ¡sí!": ("cepillo", 4, 5),
        "¡Feliz, feliz, feliz cumple, Abu Tortu!": ("cumple", 4, 4)}


def day_songs(n):
    if n in SONG_DAY:
        return list(SONG_DAY[n])
    k = n % len(SONG_LIST)
    return SONG_LIST[k:] + SONG_LIST[:k]


def song_block(sid):
    """«¡Hora de cantar!»: presentación + pedacito de la canción (cantada, con karaoke y baile) + aviso de la completa."""
    import cancion
    icon, label = LABEL["SONG"]
    body = cancion.clip(sid)
    tail = dict(kind="scene", theme="show", props=[], chars=["PIPO", "ABU"], guests=[], mood="happy", idx=0,
                lines=[("ABU", f"¡La canción completa de «{cancion.SONGS[sid]['nombre']}» está en el canal!")])
    return [dict(kind="bumper", icon=icon, label=label, lines=[("ABU", label)])] + body + [tail]


def story(n):
    """Historia alargada del día n: escenas originales + escenas extra."""
    ep = E.EPISODES[n]
    base = list(ep["s"])
    extra = EXTRA.get(n, [])
    out = []
    for i, sc in enumerate(base):
        out.append(sc)
        out += [x for (k, x) in extra if k == i]
    return out


MUNDO_MODES = ("mundo", "pos", "walk", "cam", "race3d", "juego")


def pista3d():
    """¿Ya está renderizado el tema «pista» del mundo 3D (vista general con carriles)?"""
    return "general" in E.MW.temas_disponibles("pista")


def scene_seg(sc, key=None):
    th, props, cast, lines = sc
    chars, guests, mood = E.parse_cast(cast)
    seg = dict(kind="scene", theme=th, props=props, chars=chars, guests=guests, mood=mood,
               lines=[(x[0].replace("_", " "), x[1]) for x in lines], idx=0)
    if E.STYLE2 and key in STAGE:
        stg = RX.sumar(VV.expandir(STAGE[key]), seg, key)  # objetos vivos: suman sus caminatas y acciones (vivos.py); y el cuerpo del que escucha (reacciones.py)
        seg["ret"] = [it for it in stg if it["mode"] in RT.MODOS]  # efectos, misión, música y luz
        seg["stage"] = [it for it in stg if it["mode"] not in ("theme", "guest", "race") + MUNDO_MODES + RT.MODOS]
        r3 = next((it for it in stg if it["mode"] == "race3d"), None)
        en_pista = r3 is not None and pista3d()
        if r3 is not None and not en_pista:
            # todavía no está la pista 3D: queda la carrera de siempre (si la escena trae su dict(mode="race"))
            seg["stage"] = [it for it in seg["stage"] if not it.get("solo3d")]
        else:
            seg["stage"] = [it for it in seg["stage"] if not it.get("solo25d")]
        if any(it["mode"] == "mundo" for it in stg) and (r3 is None or en_pista):
            # mundo 3D: lugares, caminatas y cámaras (mundo.py)
            seg["mundo"] = {m: [it for it in stg if it["mode"] == m] for m in ("pos", "walk", "cam", "juego")}
            # objetos que se nombran y tienen que verse (la cámara los incluye en las frases desde su "frm")
            seg["mundo"]["mostrar"] = [it for it in stg if it.get("mostrar") and it.get("at") is not None]
            solo = sorted({it["vista"] for it in stg if it.get("mode") == "momento" and it.get("vista")})
            if solo:  # el render con física sirve solo para su cámara: la escena usa esa vista (con sus planos)
                seg["mundo"]["solo_vistas"] = solo
            seg["key"] = key
            if en_pista:  # carrera dentro del mundo: corren por sus carriles de la pista 3D
                seg["mundo"]["race3d"] = r3
                seg["theme"] = "pista"
        for it in stg:
            if it["mode"] == "race" and not en_pista:  # carrera: pista que se mueve (3d/carrera.py); si no está, la pradera de siempre
                seg["race"] = it
                if os.path.exists(os.path.join(E.BG3D_DIR or "", "track_near_h.png")):
                    seg["theme"] = "track"
        seg["guests"] = guests + [it["name"] for it in STAGE[key] if it["mode"] == "guest" and it["name"] not in guests]
        for it in STAGE[key]:
            if it["mode"] == "theme" and (os.path.exists(os.path.join(E.BG3D_DIR or "", it["name"] + "_h.png"))
                                          or os.path.exists(os.path.join(os.environ.get("BOMBOLIN_VISTAS") or "", it["name"] + "_general.json"))):  # las variantes (casaabu_luna) solo tienen vistas
                seg["theme"] = it["name"]  # escenario más adecuado (p. ej. el baño) si ya está renderizado
    return seg


def lib_pick(kind, n, used):
    lst = LIB[kind]
    i = (n * 3) % len(lst)
    for k in range(len(lst)):
        cand = lst[(i + k) % len(lst)]
        if cand not in used:
            used.add(cand)
            return cand
    return lst[i]


def _tramos_voz(a, piso=0.02, hueco=0.0):
    """[(inicio, fin)] en muestras de los pedazos con voz (ventanas de 10 ms)."""
    n = SR // 100
    e = np.sqrt((a[:len(a) // n * n].reshape(-1, n).astype(np.float64) ** 2).mean(1)) if len(a) >= n else np.zeros(0)
    on = e > piso * (np.percentile(e, 97) if len(e) else 1)
    out = []
    for i in np.nonzero(on)[0]:
        if out and i * n - out[-1][1] <= hueco:
            out[-1][1] = (i + 1) * n
        else:
            out.append([i * n, (i + 1) * n])
    return out


def _unir(peds, silencios):
    """Une pedazos con un silencio (segundos) entre cada uno, sin chasquidos."""
    k = SR // 200
    r = np.linspace(0, 1, k, dtype=np.float32)
    out = []
    for i, p in enumerate(peds):
        p = p.astype(np.float32).copy()
        if len(p) > 2 * k:
            p[:k] *= r
            p[-k:] *= r[::-1]
        out += [p] + ([np.zeros(int(silencios[i] * SR), np.float32)] if i < len(silencios) else [])
    return np.concatenate(out)


def pulir_voz(a, text):
    """(1/1/2027) La voz sin silencios de sobra: 0,04 s al principio, 0,08 s al final y ninguna pausa interna de más de 0,45 s (0,65 con «…»).
    Una cuenta («¡DIEZ! ¡NUEVE!…») va a un número por segundo, para que se oiga, se vea y los chicos cuenten."""
    import labios
    import numeros
    a = np.asarray(a, np.float32)
    if len(a) < 0.2 * SR or not np.abs(a).max() > 0.01:
        return a
    v = _tramos_voz(a, hueco=int(0.3 * SR))
    if not v:
        return a
    a = a[max(0, v[0][0] - int(0.04 * SR)):v[-1][1] + int(0.08 * SR)]
    ns = numeros.cuenta(text)
    if len(ns) >= 3 and len(ns) == len(re.findall(r"\w+", text)):
        ev = dict(t=0.0, a=a, text=text, sp="ALL")
        labios.poner([ev], SR)
        ps = ev.get("pals")
        if ps and len(ps) == len(ns):
            peds = [a[max(0, int((x - 0.07) * SR)):int((y + 0.10) * SR)] for x, y in ps]
            return _unir(peds, [max(0.0, numeros.PASO - len(p) / SR) for p in peds[:-1]])
        return a
    v = _tramos_voz(a, hueco=int(0.3 * SR))
    mx = 0.65 if "…" in text else 0.45
    if any((q[0] - p[1]) / SR > mx + 0.1 for p, q in zip(v, v[1:])):
        b = [0] + [x for p, q in zip(v, v[1:]) for x in ((p[1] + int(0.06 * SR), q[0] - int(0.04 * SR)) if (q[0] - p[1]) / SR > mx + 0.1 else ())] + [len(a)]
        peds = [a[x:y] for x, y in zip(b[::2], b[1::2])]
        a = _unir(peds, [mx - 0.10] * (len(peds) - 1))
    return a


def mudas(events):
    """Frases que quedaron sin voz. Con una sola, no se renderiza (el especial salió con 13 coros mudos)."""
    return [(round(e["t"], 1), e["sp"], e["text"]) for e in events if not e.get("words") and not e.get("mute") and not (len(e["a"]) and np.abs(e["a"]).max() > 0.01)]


def timeline(segs, vdir, cache):
    events, tt = [], 0.05
    base = 0.0
    for si, sg in enumerate(segs):
        sg["t0"] = tt if si else 0.0
        if si == 0:
            sg["sin_entrada"] = True  # el primer cuadro = la miniatura: los personajes ya están en su lugar
        if sg.get("clip"):  # pedacito de canción: tiempos fijos de la canción, el audio va entero en «bed»
            c = sg["clip"]
            if c.get("first"):
                base = tt
            sg["t0"] = base + c["t0"]
            for ev in c["events"]:
                events.append(dict(t=base + ev["t"], a=ev["a"], sp="ALL", text=ev["text"], seg=si, mute=True,
                                   words=[(x + base, y + base) for (x, y) in ev["words"]] if ev["words"] else None))
            tt = base + c["t1"]
            sg["t1"] = tt
            continue
        if sg["kind"] == "title":
            tt += 0.6
        for sp, text in sg["lines"]:
            if sp == "ALL" and text in SUNG:  # se canta con la canción de verdad
                import cancion
                a = cancion.sung_line(*SUNG[text])
            elif sp == "ALL":
                a = R.chorus(text, vdir, cache)
            elif sp.startswith("G:"):
                g = sp[2:]
                a = R.tts(R.GUESTS.get(g, (None, "GM"))[1], text, vdir, cache, echo=(g == "Eco"))
            else:
                a = R.tts(sp, text, vdir, cache)
            a = pulir_voz(a, text)
            events.append(dict(t=tt, a=a, sp=sp, text=text, seg=si))
            tt += len(a) / SR + (0.45 if E.STYLE2 else 0.8)
        if sg["kind"] == "end":
            tt += 4.0
        elif sg["kind"] == "title":
            tt = max(tt, sg["t0"] + (2.4 if E.STYLE2 else 5.5))
        elif sg["kind"] == "bumper":
            tt = max(tt, sg["t0"] + 2.6)
        else:
            tt = max(tt, sg["t0"] + (2.4 if E.STYLE2 else 3.0)) + (0.7 if E.STYLE2 else 1.4)
        sg["t1"] = tt
    return events, tt + 0.3


def build_program(n, vdir, cache):
    ep = E.EPISODES[n]
    st = story(n)
    # desde el día 22 (17/12): sin cartel de presentación y el programa puede arrancar con el estribillo cantado
    # (la mitad del público se iba en los primeros 15 s con gancho hablado + cartel + presentación)
    head = []
    for i, sc in enumerate(st):
        if i == 1 and n < 22:
            head.append(dict(kind="title", lines=[("ALL", "¡Bombolín y sus amigos!")]))  # presentación corta (29/11)
        if sc[0] == "SONG":  # canción nueva entera dentro de la historia (con karaoke y baile)
            import cancion
            plan_, song_, _ = cancion.load_song(sc[1])
            head += cancion.clip(sc[1], 0.0, len(song_) / SR)
        elif sc[0] == "SONGCLIP":  # pedacito de la canción (el estribillo bailado al principio o después de cada estrella)
            import cancion
            head += cancion.clip(*sc[1:])
        else:
            head.append(scene_seg(sc, (n, i)))
    # bloques de relleno (en orden), con su presentación
    used, blocks = set(), []
    songs = day_songs(n)
    for kind, count in ([] if n in ORIGINAL else PATTERN):  # programas 100 % originales: sin bloques repetidos
        icon, label = LABEL[kind]
        if kind == "SONG":
            if songs:
                blocks.append(song_block(songs.pop(0)))
            continue
        if kind == "OTRA":
            if n - 1 not in E.EPISODES:
                continue
            body = [scene_seg(sc, (n - 1, i)) for i, sc in enumerate(story(n - 1))]
            blocks.append([dict(kind="bumper", icon=icon, label=label, lines=[("ABU", label)])] + body)
            continue
        for j in range(count):
            body = E.library_segments(lib_pick(kind, n, used))
            bump = [dict(kind="bumper", icon=icon, label=label, lines=[("ABU", label)])] if j == 0 else []
            blocks.append(bump + body)
    nxt = E.EPISODES.get(n + 1)
    tease = ep["manana"] if ep.get("manana") else f"Mañana: {nxt['tes']}" + ("" if nxt["tes"][-1] in "?!." else ".") if nxt else "¡Mañana, una aventura nueva!"
    closing = [dict(kind="album", lines=[("PIPO", "¡Una figurita nueva para mi Libro de Descubrimientos!"),
                                         ("ABU", f"¡Hoy aprendimos que {ep['les']}!"),
                                         ("ALL", "¡Un, dos, tres, a descubrir otra vez!"), ("ABU", tease)]),
               dict(kind="end", lines=[])]
    if ep.get("sin_album"):  # canción suelta (2/1): termina en la despedida, sin el Libro de Descubrimientos
        closing = closing[1:]
    # elegir cuántos bloques entran para llegar a 10:30–11:40 antes del cierre
    chosen = []
    _, t_head = timeline([dict(s) for s in head], vdir, cache)
    t = t_head
    for b in blocks:
        _, tb = timeline([dict(s) for s in b], vdir, cache)
        if t >= TARGET_MIN:
            break
        if t + tb > TARGET_MAX and b[0].get("label") == LABEL["OTRA"][1]:
            continue  # la repetición no entra entera: se saltea
        chosen.append(b)
        t += tb
    segs = [dict(s) for s in head] + [dict(s) for b in chosen for s in b] + [dict(s) for s in closing]
    events, total = timeline(segs, vdir, cache)
    return segs, events, total


def program_picks(n):
    """Bloques de la biblioteca que entran seguro en el programa del día n (antes de «¡Otra aventura!»)."""
    used, picks = set(), []
    for kind, count in PATTERN:
        if kind == "OTRA":
            break
        if kind not in LIB:
            continue
        picks += [(kind, lib_pick(kind, n, used)) for _ in range(count)]
    return picks


def lib_short(n):
    """Tercer short del día: una canción, un juego o un dato del programa que no haya sido short antes."""
    prev = {lib_short(d) for d in range(1, n) if d in E.EPISODES} if n > 1 else set()
    order = ["F", "E", "B"]
    order = order[(n - 1) % 3:] + order[:(n - 1) % 3]
    picks = program_picks(n)
    for kind in order:
        for kd, sid in picks:
            if kd == kind and sid not in prev:
                return sid
    return picks[0][1]


def n_shorts(n):
    return len(SHORTS[n]) + 1 if n in SHORTS else 0


def build_short(n, k, vdir, cache):
    if k >= len(SHORTS[n]):
        sid = lib_short(n)
        segs = [dict(s) for s in E.library_segments(sid)]
        hook = R.get_short(sid)["hes"]
        a_theme = next((s.get("theme") for s in segs if s.get("theme")), "show")
    else:
        st = story(n)
        a, b, hook = SHORTS[n][k]
        segs = [scene_seg(sc, (n, a + j)) for j, sc in enumerate(st[a:b + 1])]
        a_theme = st[a][0]
    segs.append(dict(kind="scene", theme=a_theme, props=[E.EPISODES[n]["sticker"]], chars=["PIPO", "ABU"], guests=[],
                     mood="happy", lines=[("ABU", "¡El programa completo está en el canal!"),
                                          ("ALL", "¡Un, dos, tres, a descubrir otra vez!")], idx=-1, closing=True))
    events, total = timeline(segs, vdir, cache)
    return segs, events, total, hook


def render_job(job):
    kind, n, k, vdir, out, cache = job
    R.set_lang("es")
    ep = E.EPISODES[n]
    fecha = START + dt.timedelta(days=n - 1)
    if kind == "prog":
        W, H = (2560, 1440) if os.environ.get("BOMBOLIN_RES") == "1440" else (1920, 1080)  # 1440p desde el día 5
        segs, events, total = build_program(n, vdir, cache)
        name = f"Bombolin_Dia{n:02d}_{fecha.strftime('%d-%m')}_{R.safe(ep['tes'])}"
        hook = ep["thumb"]["t1_es"] if E.STYLE2 else None
    else:
        W, H = 1080, 1920
        segs, events, total, hook = build_short(n, k, vdir, cache)
        name = f"Bombolin_Dia{n:02d}_Short{k + 1}"
    mix = RT.mezclar(n, segs, events, total, kind == "short")  # días con música propia (RT.MUSICA)
    if mix is None:
        mix = E.mix_audio(segs, events, total, kind == "short")
    wav_p = os.path.join(cache, name + ".wav")
    with wave.open(wav_p, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    nf = int(total * FPS) + 1
    if os.environ.get("BOMBOLIN_MAXT"):
        nf = min(nf, int(float(os.environ["BOMBOLIN_MAXT"]) * FPS))
    P = E.Painter(W, H, ep, "es", segs, events, nf, kind == "short")
    mp4 = os.path.join(out, name + ".mp4")
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-i", wav_p, "-c:v", "libx264", "-preset", "veryfast", "-crf", "18" if W >= 2560 else "21", "-g", "120",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", mp4]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    luz, mision = RT.Luz(segs, events, W, H), RT.Mision(segs, events, W, H)
    for fi in range(nf):
        img = P.frame(fi, hook)
        img = mision.aplicar(luz.aplicar(img, fi / FPS), fi / FPS)
        pr.stdin.write(img.convert("RGB").tobytes())
    pr.stdin.close()
    pr.wait()
    os.remove(wav_p)
    if kind == "prog":
        E.write_srt(events, mp4[:-4] + ".srt")
        chapters, last = [], None
        for sg in segs:
            lab = {"title": "Presentación", "album": "Libro de Descubrimientos"}.get(sg["kind"])
            if sg["kind"] == "bumper":
                lab = sg["label"]
            if sg is segs[0]:
                lab = "¡Empieza!"
            if lab and lab != last:
                chapters.append((sg["t0"], lab))
                last = lab
        json.dump({"duration": total, "chapters": chapters, "fecha": fecha.isoformat()},
                  open(mp4[:-4] + ".json", "w"), ensure_ascii=False)
    return name, round(total, 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voices", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--dias", required=True)
    ap.add_argument("--what", default="prog,short")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    cache = os.path.join(a.out, "_cache")
    os.makedirs(cache, exist_ok=True)
    R.set_lang("es")
    dias = [int(x) for x in a.dias.split(",")]
    jobs = []
    for n in dias:
        if "prog" in a.what:
            jobs.append(("prog", n, 0, a.voices, a.out, cache))
        if "short" in a.what:
            jobs += [("short", n, k, a.voices, a.out, cache) for k in range(n_shorts(n))]
    for n in dias:  # voces primero, en serie
        s, e, t = build_program(n, a.voices, cache)
        print(f"día {n}: {t / 60:.1f} min", flush=True)
        for k in range(n_shorts(n)):
            build_short(n, k, a.voices, cache)
    jobs.sort(key=lambda j: j[0] != "prog")
    with Pool(a.jobs) as p:
        for name, dur in p.imap_unordered(render_job, jobs):
            print("OK", name, dur, flush=True)


if __name__ == "__main__":
    main()

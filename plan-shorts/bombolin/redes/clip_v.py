"""Arma clips verticales (1080x1920, 60 fps) de los programas usando las voces ya guardadas (no llama a ElevenLabs).
Uso: python3 clip_v.py S OUT "DIA:T0:T1,DIA:T0:T1,..." """
import os, sys, subprocess, wave
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, "/home/user/EleganceWall/plan-shorts/bombolin/episodios")
import programa as PG
from PIL import Image, ImageDraw, ImageFilter
E, RT, R = PG.E, PG.RT, PG.R
S, OUT = sys.argv[1], sys.argv[2]
JOBS = [tuple(float(x) for x in j.split(":")) for j in sys.argv[3].split(",")]
W, H, FPS, SR = 1080, 1920, 60, 44100
CARD = 4.0  # segundos del cartel final (encima del final del clip, sin silencio)
LOGO = Image.open("/home/user/EleganceWall/plan-shorts/bombolin/branding/logo_1080.png").convert("RGBA")

def cartel(img, k):
    """k de 0 a 1: aparición del cartel «Episodio completo en YouTube»."""
    a = min(1.0, k * 4)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    y0 = int(H * 0.08 + (1 - a) * -60)
    d.rounded_rectangle((60, y0, W - 60, y0 + 520), 48, fill=(255, 255, 255, int(235 * a)), outline=(255, 90, 60, int(255 * a)), width=10)
    lg = LOGO.copy(); lg.thumbnail((300, 300))
    lg.putalpha(lg.getchannel("A").point(lambda v: int(v * a)))
    ov.alpha_composite(lg, ((W - lg.width) // 2, y0 + 20))
    f1, f2 = E.font(E.F700, 66), E.font(E.F600, 50)
    d.text((W // 2, y0 + 370), "¡Mira el episodio completo!", font=f1, fill=(40, 40, 70, int(255 * a)), anchor="mm")
    d.text((W // 2, y0 + 450), "YouTube: Bombolín y sus amigos", font=f2, fill=(220, 40, 40, int(255 * a)), anchor="mm")
    return Image.alpha_composite(img.convert("RGBA"), ov)

def hacer(job):
    n, t0, t1 = int(job[0]), job[1], job[2]
    R.set_lang("es")
    segs, events, total = PG.build_program(n, S + "/voices", S + "/audit_cache")
    ep = E.EPISODES[n]
    nf = int(total * FPS) + 1
    hook = ep["thumb"]["t1_es"] if E.STYLE2 else None
    P = E.Painter(W, H, ep, "es", segs, events, nf, False)
    luz, mision = RT.Luz(segs, events, W, H), RT.Mision(segs, events, W, H)
    name = f"Clip_Dia{n:02d}"
    tmp = os.path.join(OUT, name + "_v.mp4")
    a, b = int(t0 * FPS), int(t1 * FPS)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", tmp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fi in range(max(0, a - 3 * FPS), b):
        img = P.frame(fi, hook)
        if fi < a:
            continue
        img = mision.aplicar(luz.aplicar(img, fi / FPS), fi / FPS)
        t = fi / FPS
        if t > t1 - CARD:
            img = cartel(img, (t - (t1 - CARD)) / CARD)
        pr.stdin.write(img.convert("RGB").tobytes())
    pr.stdin.close(); pr.wait()
    mix = RT.mezclar(n, segs, events, total, False)
    if mix is None:
        mix = E.mix_audio(segs, events, total, False)
    seg = mix[int(t0 * SR):int(t1 * SR)].copy()
    fo = int(0.8 * SR); seg[-fo:] *= np.linspace(1, 0, fo)
    wav = os.path.join(OUT, name + ".wav")
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(seg, -1, 1) * 32767).astype(np.int16).tobytes())
    final = os.path.join(OUT, name + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", final], check=True)
    os.remove(tmp); os.remove(wav)
    return name, round(t1 - t0, 1)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    with Pool(4) as p:
        for r in p.imap_unordered(hacer, JOBS):
            print("OK", *r, flush=True)
    print("FIN", flush=True)

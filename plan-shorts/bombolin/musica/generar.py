"""Genera la música de fondo (colchón instrumental) de los programas con ElevenLabs Music y la deja en loop sin costura.

Uso: python3 musica/generar.py ID [ID ...]   (IDs definidos en PIEZAS; ej.: cuna cuna_accion)
Salida: musica/<id>/plan.json, crudo.mp3 (lo que devolvió la API) y loop.wav (mono 44,1 kHz, loop sin costura).
La clave de ElevenLabs la inyecta el proxy (header xi-api-key de relleno).
"""
import json
import os
import subprocess
import sys

import numpy as np
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 44100
NEG = ["vocals", "voice", "singing", "choir", "humming", "lyrics", "spoken word", "dark", "sad", "aggressive",
       "distorted", "heavy bass", "loud drums", "sleepy drone", "reverb wash"]


def plan(estilos, bpm, secciones):
    return {"composition_plan": {
        "positive_global_styles": estilos + ["instrumental only", "no vocals", f"{bpm} bpm", "major key",
                                             "loopable background music", "preschool cartoon underscore"],
        "negative_global_styles": NEG,
        "sections": [dict(section_name=n, positive_local_styles=p, negative_local_styles=["vocals"],
                          duration_ms=d, lines=[]) for (n, p, d) in secciones]}}


# bpm y compases: la duración del loop se corta en un número entero de compases (4/4)
PIEZAS = {
    "cuna": dict(bpm=96, plan=plan(
        ["playful lullaby", "bedtime cartoon", "celesta", "glockenspiel", "music box", "pizzicato strings",
         "soft brushed shaker", "light bouncy rhythm", "warm and smiley", "gentle but awake"], 96,
        [("Theme A", ["celesta melody", "pizzicato bass", "soft shaker"], 20000),
         ("Theme B", ["glockenspiel answer", "pizzicato strings", "light tambourine"], 20000),
         ("Theme A again", ["celesta and music box", "pizzicato", "soft shaker"], 20000),
         ("Bridge back", ["same groove as start", "no ending", "no fade"], 6000)])),
    "cuna_accion": dict(bpm=120, plan=plan(
        ["playful cartoon chase", "bouncy", "pizzicato strings", "glockenspiel", "xylophone", "celesta",
         "light claps", "soft snare", "tiptoe funny", "energetic but gentle", "nighttime adventure"], 120,
        [("Chase A", ["fast pizzicato", "xylophone runs", "light claps"], 18000),
         ("Chase B", ["glockenspiel hook", "bouncy bass", "soft snare"], 18000),
         ("Chase A again", ["pizzicato", "xylophone", "claps"], 18000),
         ("Bridge back", ["same groove as start", "no ending", "no fade"], 6000)])),
    "juego": dict(bpm=104, plan=plan(
        ["playful daytime cartoon", "marimba", "ukulele", "pizzicato strings", "glockenspiel", "light hand claps",
         "soft shaker", "bouncy and sunny", "curious and cheerful", "gentle background"], 104,
        [("Theme A", ["marimba melody", "ukulele strum", "soft shaker"], 20000),
         ("Theme B", ["glockenspiel answer", "pizzicato", "light claps"], 20000),
         ("Theme A again", ["marimba and ukulele", "pizzicato", "soft shaker"], 20000),
         ("Bridge back", ["same groove as start", "no ending", "no fade"], 6000)])),
    "juego_accion": dict(bpm=124, plan=plan(
        ["playful cartoon chase", "bouncy", "xylophone", "marimba", "pizzicato strings", "slide whistle accents",
         "light claps", "soft snare", "funny hurry", "energetic but gentle", "daytime"], 124,
        [("Chase A", ["fast xylophone", "pizzicato runs", "light claps"], 18000),
         ("Chase B", ["marimba hook", "bouncy bass", "soft snare"], 18000),
         ("Chase A again", ["xylophone", "pizzicato", "claps"], 18000),
         ("Bridge back", ["same groove as start", "no ending", "no fade"], 6000)])),
    # Navidad (día 19 en adelante): cascabeles de trineo, celesta y pizzicato (alegre, de dibujo, sin villancico conocido)
    "navidad": dict(bpm=108, plan=plan(
        ["cozy christmas cartoon", "sleigh bells", "celesta", "glockenspiel", "pizzicato strings", "soft brushed snare",
         "warm and twinkly", "playful winter wonderland", "gentle background", "original melody"], 108,
        [("Theme A", ["celesta melody", "sleigh bells", "pizzicato bass"], 20000),
         ("Theme B", ["glockenspiel answer", "pizzicato strings", "soft brushed snare"], 20000),
         ("Theme A again", ["celesta and bells", "pizzicato", "sleigh bells"], 20000),
         ("Bridge back", ["same groove as start", "no ending", "no fade"], 6000)])),
    "navidad_accion": dict(bpm=126, plan=plan(
        ["playful christmas cartoon chase", "fast sleigh bells", "xylophone", "pizzicato strings", "glockenspiel",
         "light claps", "bouncy and funny", "snowy adventure", "energetic but gentle", "original melody"], 126,
        [("Chase A", ["fast pizzicato", "xylophone runs", "sleigh bells"], 18000),
         ("Chase B", ["glockenspiel hook", "bouncy bass", "light claps"], 18000),
         ("Chase A again", ["pizzicato", "xylophone", "sleigh bells"], 18000),
         ("Bridge back", ["same groove as start", "no ending", "no fade"], 6000)])),
}


def pedir(pid):
    d = os.path.join(HERE, pid)
    os.makedirs(d, exist_ok=True)
    p = PIEZAS[pid]
    json.dump(p["plan"], open(os.path.join(d, "plan.json"), "w"), ensure_ascii=False, indent=1)
    crudo = os.path.join(d, "crudo.mp3")
    if not os.path.exists(crudo):
        r = requests.post("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128",
                          headers={"xi-api-key": "x", "Content-Type": "application/json"},
                          json=dict(p["plan"], model_id="music_v1"), timeout=600)
        if r.status_code != 200:
            raise SystemExit(f"{pid}: error {r.status_code} {r.text[:400]}")
        open(crudo, "wb").write(r.content)
    hacer_loop(pid)


def leer(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def hacer_loop(pid):
    """Loop sin costura: un número entero de compases desde el primer golpe; la cola se funde sobre el comienzo."""
    d = os.path.join(HERE, pid)
    x = leer(os.path.join(d, "crudo.mp3"))
    bpm = PIEZAS[pid]["bpm"]
    bar = 4 * 60 / bpm
    # primer sonido (saltea silencio inicial)
    e = np.abs(x)
    i0 = int(np.argmax(e > 0.02 * e.max()))
    dur = (len(x) - i0) / SR
    nb = int((dur - 8.0) / bar)  # deja ~8 s de cola (puente) para el fundido y descarta el final
    L = int(round(nb * bar * SR))
    X = int(2.0 * SR)
    y = x[i0:i0 + L + X].copy()
    w = np.linspace(0, 1, X, dtype=np.float32)
    w = np.sin(w * np.pi / 2) ** 2
    out = y[:L].copy()
    out[:X] = y[:X] * w + y[L:L + X] * (1 - w)
    out /= max(1e-6, np.abs(out).max()) / 0.9
    import wave
    with wave.open(os.path.join(d, "loop.wav"), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((out * 32767).astype(np.int16).tobytes())
    print(f"{pid}: loop de {nb} compases = {L / SR:.1f} s (crudo {len(x) / SR:.1f} s)")


if __name__ == "__main__":
    for pid in sys.argv[1:]:
        pedir(pid)

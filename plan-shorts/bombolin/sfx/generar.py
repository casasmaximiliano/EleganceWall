"""Biblioteca de efectos de sonido infantiles cortos (ElevenLabs, POST /v1/sound-generation).

Uso: python3 sfx/generar.py [nombre ...]   (sin nombres: todos los que falten)
Salida: sfx/<nombre>.mp3 (crudo de la API) y sfx/<nombre>.wav (mono 44,1 kHz, recortado y normalizado).
"""
import os
import subprocess
import sys

import numpy as np
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 44100

EFECTOS = {
    # shorts planificados (tanda 3)
    "burbujas": ("Funny cartoon gargling water bubbles, glug glug glug, cute small character rinsing mouth, clean, no music", 1.6),
    "splash": ("Cartoon splash, round character plopping into a small stream, funny big water splash with droplets falling after, clean, no music", 1.6),
    "plaf": ("Cartoon wet splat, ice cream dropping on a soft hat, short funny squishy splat, clean, no music", 0.8),
    # especial de Año Nuevo: suaves, para niños de 2 a 6
    "pum": ("Soft distant muffled firework pop, gentle low thump with light sparkle tail, cozy, not loud, not scary, no music", 1.8),
    "silbido": ("Small cute firework rising whistle, soft gentle slide whistle going up, kids cartoon, no explosion, no music", 0.9),
    "chispitas": ("Gentle firework crackle sparkles falling, soft twinkling crackling glitter, distant, not loud, no music", 1.8),
    "tictac": ("Small toy alarm clock ticking, cute light tick tock tick tock, close, clean, no music", 1.8),
    "riing": ("Tiny cute wind-up alarm clock bell ringing briefly, bright and funny, kids cartoon, not loud, no music", 1.3),
    "campanada": ("Big friendly grandfather clock chime, single warm deep bong, magical, clean, no music", 2.4),  # nombre: (descripción para la API, duración en s)
    "boing": ("Cartoon boing spring jump sound effect, bouncy and funny, for a kids animation, clean, no music", 0.8),
    "plop": ("Cartoon comic fall plop and soft thud, funny bonk for a preschool cartoon, clean, no music", 0.8),
    "whoosh": ("Soft gentle cartoon whoosh swish transition, airy, short, kids animation, no music", 0.7),
    "ding": ("Bright little bell ding chime, achievement reward sound, sparkling, kids game, single hit", 1.2),
    "brillito": ("Magic sparkle twinkle shimmer chimes, fairy dust glitter sound, cartoon, gentle", 1.4),
    "ronquido": ("Cute soft comic cartoon snore, a small cartoon animal snoring gently, funny, two breaths", 2.4),
    "pasos": ("Soft light cartoon footsteps tiptoe, small character walking, playful, kids animation", 1.6),
    "suspenso": ("Short soft cartoon drum roll suspense, timpani and snare, playful kids show, ends with a light hit", 1.6),
    "clic": ("Single soft light switch click, small lamp switch turned off, close, clean, no music", 0.5),
    "trueno": ("Soft gentle cartoon thunder rumble, not scary, a small grumpy cloud thundering, kids animation, short", 1.8),
    "barro": ("Cartoon mud splat splash, squishy wet funny splat, kids animation, clean, no music", 0.9),
    "crash": ("Cartoon ceramic vase falling and breaking into a few pieces, funny clinky crash, kids animation, not scary, no music", 1.2),
    "pegote": ("Cartoon sticky gooey squelch, funny stretchy glue sound, kids animation, clean, no music", 0.8),
    "tada": ("Cheerful cartoon ta-da fanfare, short brass and glockenspiel, kids show reveal, happy", 1.4),
    # día 24 (manualidades)
    "tijera": ("Small kids safety scissors cutting paper, two quick snip snip sounds, close, clean, no music", 0.9),
    "nam": ("Cartoon munching chomp chomp, a funny little monster biting cardboard, two bites, kids animation, no music", 1.0),
    # día 27 (el regalo que gruñe)
    "grunido": ("Tiny cute wind-up toy dinosaur growl, short funny grrr muffled inside a cardboard box, kids cartoon, not scary, no music", 1.2),
    "caja": ("Empty cardboard box hopping once on a wooden floor, short cute hollow cardboard thump, kids cartoon, no music", 0.6),
    "barriga": ("Funny cartoon hungry stomach growl, gurgling tummy rumble, comic, kids animation, clean, no music", 1.3),
    # día 28 (la T-Rex dormida)
    "crac": ("Single dry twig snapping, crisp short crack, close, clean, no music", 0.6),
    "hojas": ("Footsteps crunching on a pile of dry autumn leaves, playful, three crunches, clean, no music", 1.3),
    "pedito": ("Funny cartoon fart, long bouncy silly toot of a giant sleepy animal, kids comedy, clean, no music", 1.5),
    "rugido": ("Big cartoon T-Rex dinosaur roar, powerful but friendly and joyful, kids animation, no music", 2.2),
    "tambor": ("Toy drum, three cheerful hits pom pom pom, kids toy, clean, no melody", 1.2),
    "trompeta": ("Toy trumpet, short silly happy toot tururu, kids toy instrument, clean", 1.3),
}


def leer(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def pedir(nom):
    txt, dur = EFECTOS[nom]
    mp3 = os.path.join(HERE, nom + ".mp3")
    if not os.path.exists(mp3):
        r = requests.post("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128",
                          headers={"xi-api-key": "x", "Content-Type": "application/json"},
                          json=dict(text=txt, duration_seconds=max(0.5, dur), prompt_influence=0.6), timeout=300)
        if r.status_code != 200:
            raise SystemExit(f"{nom}: error {r.status_code} {r.text[:300]}")
        open(mp3, "wb").write(r.content)
    x = leer(mp3)
    e = np.abs(x)
    on = np.where(e > 0.03 * e.max())[0]
    a, b = max(0, on[0] - int(0.005 * SR)), min(len(x), on[-1] + int(0.05 * SR))
    x = x[a:b]
    k = min(len(x) // 4, int(0.03 * SR))
    x[-k:] *= np.linspace(1, 0, k)
    x /= max(1e-6, np.abs(x).max()) / 0.9
    import wave
    with wave.open(os.path.join(HERE, nom + ".wav"), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((x * 32767).astype(np.int16).tobytes())
    print(f"{nom}: {len(x) / SR:.2f} s")


if __name__ == "__main__":
    for nom in sys.argv[1:] or list(EFECTOS):
        pedir(nom)

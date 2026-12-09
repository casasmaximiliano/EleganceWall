"""Voces y efectos con ElevenLabs (la clave la inyecta el proxy). Siempre eleven_v3: nunca Flash.
tts(texto, personaje) → audio float32 mono a SR, con caché en out/eleven_cache (no se paga dos veces la misma frase).
sfx(descripcion, segundos) → efecto o música corta generada, también con caché.
"""
import hashlib, json, os, subprocess, time, urllib.request, urllib.error
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "out", "eleven_cache"); os.makedirs(CACHE, exist_ok=True)
VOCES = json.load(open(os.path.join(HERE, "voces_eleven.json"), encoding="utf-8"))
MODELO = VOCES["modelo"]; assert MODELO == "eleven_v3"
SR = 24000
API = "https://api.elevenlabs.io/v1"
VILLANOS = {"ofertin", "tarjetin", "cuotin", "infla", "fomito", "zombi", "villano", "tag", "card", "bottle", "phone", "cup", "cart", "bag", "car"}

def _post(url, body, out):
    for k in range(5):
        try:
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "xi-api-key": "x"})
            data = urllib.request.urlopen(req, timeout=300).read()
            open(out, "wb").write(data); return
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:300]
            if e.code in (429, 500, 502, 503): time.sleep(8 * (k + 1)); continue
            raise RuntimeError(f"ElevenLabs {e.code}: {msg}")
    raise RuntimeError("ElevenLabs no respondió")

def decode(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()

def trim(a, thr=0.012):
    idx = np.where(np.abs(a) > thr)[0]
    if not len(idx): return a
    return a[max(0, idx[0] - int(.03 * SR)): idx[-1] + int(.08 * SR)]

def voz_de(quien):
    return VOCES["villano" if quien in VILLANOS else quien]["voice_id"]

def tts(texto, quien):
    vid = voz_de(quien)
    h = hashlib.sha1(f"{MODELO}|{vid}|{texto}".encode()).hexdigest()[:16]
    f = os.path.join(CACHE, f"{quien}_{h}.mp3")
    if not os.path.exists(f):
        _post(f"{API}/text-to-speech/{vid}?output_format=mp3_44100_128", {"text": texto, "model_id": MODELO}, f)
    return trim(decode(f))

def sfx(desc, dur=None, influencia=0.5):
    h = hashlib.sha1(f"{desc}|{dur}|{influencia}".encode()).hexdigest()[:16]
    f = os.path.join(CACHE, f"sfx_{h}.mp3")
    if not os.path.exists(f):
        body = {"text": desc, "prompt_influence": influencia}
        if dur: body["duration_seconds"] = dur
        _post(f"{API}/sound-generation", body, f)
    return decode(f)

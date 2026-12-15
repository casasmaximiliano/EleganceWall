"""Gemini TTS sin instrucción de estilo (se leería en voz alta). Uso: python3 tts.py frases.json salida.wav [Voz] [modelo]"""
import json, sys, base64, urllib.request, urllib.error, subprocess
fr = json.load(open(sys.argv[1])); out = sys.argv[2]; voz = sys.argv[3] if len(sys.argv) > 3 else "Charon"
mods = [sys.argv[4]] if len(sys.argv) > 4 else ["gemini-3.8-flash-tts", "gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts"]
body = {"contents": [{"parts": [{"text": "\n".join(fr)}]}],
        "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voz}}}}}
for m in mods:
    try:
        r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
        d = json.load(urllib.request.urlopen(r, timeout=600)); break
    except urllib.error.HTTPError as e: print("falló", m, e.code, e.read()[:200])
raw = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
fmt = [] if raw[:4] == b"RIFF" else ["-f", "s16le", "-ar", "24000", "-ac", "1"]
open(out + ".raw", "wb").write(raw)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *fmt, "-i", out + ".raw", "-ar", "48000", out], check=True)
print("ok", m, d.get("usageMetadata", {}).get("totalTokenCount"))

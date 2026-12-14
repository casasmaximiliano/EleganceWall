"""Voz con Gemini TTS (plan gratis: 10 pedidos por día con gemini-3.8-flash-tts). Un pedido por muestra.
Uso: python3 tts_gemini.py muestras.json CLAVE  -> out/CLAVE.wav y out/CLAVE_tiempos.json (inicio de cada frase)"""
import json, sys, base64, urllib.request, subprocess, re, os
M = json.load(open(sys.argv[1]))[sys.argv[2]]; k = sys.argv[2]; os.makedirs("out", exist_ok=True)
texto = "\n".join(M["frases"])
body = {"contents": [{"parts": [{"text": M["estilo"] + "\n\n" + texto}]}],
        "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": M["voz"]}}}}}
wav = f"out/{k}.wav"
if not os.path.exists(wav):
    r = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash-tts:generateContent",
                               data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(r, timeout=300))
    raw = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    open(wav + ".raw", "wb").write(raw)
    fmt = [] if raw[:4] == b"RIFF" else ["-f", "s16le", "-ar", "24000", "-ac", "1"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *fmt, "-i", wav + ".raw", "-ar", "48000", wav], check=True)
    print("uso", d.get("usageMetadata"))
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", wav], capture_output=True, text=True).stdout)
sil = subprocess.run(["ffmpeg", "-i", wav, "-af", "silencedetect=noise=-38dB:d=0.22", "-f", "null", "-"], capture_output=True, text=True).stderr
ini = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", sil)]; fin = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", sil)]
pausas = [((a + b) / 2) for a, b in zip(ini, fin) if a > 0.3]
L = [len(f) for f in M["frases"]]; tot = sum(L); acc = 0; t = [0.0]; usadas = set()
for i in range(len(L) - 1):
    acc += L[i]; esp = acc / tot * dur
    cand = sorted((abs(p - esp), p) for p in pausas if p not in usadas and p > t[-1] + 0.4)
    p = cand[0][1] if cand and cand[0][0] < 3.5 else esp
    usadas.add(p); t.append(round(p, 2))
json.dump({"dur": dur, "inicio": t, "frases": M["frases"], "titulo": M["titulo"]}, open(f"out/{k}_tiempos.json", "w"), ensure_ascii=False, indent=1)
print(k, round(dur, 1), "s", t)

"""Ubica el comienzo de cada frase usando las pausas del audio (programación dinámica) y lo verifica transcribiendo cada tramo con Gemini.
Uso: python3 alinear.py CLAVE"""
import json, sys, re, subprocess, base64, urllib.request, difflib, time
k = sys.argv[1]; T = json.load(open(f"out/{k}_tiempos.json")); F = T["frases"]; dur = T["dur"]
sil = subprocess.run(["ffmpeg", "-i", f"out/{k}.wav", "-af", "silencedetect=noise=-38dB:d=0.2", "-f", "null", "-"], capture_output=True, text=True).stderr
S = [(float(a), float(b)) for a, b in zip(re.findall(r"silence_start: ([\d.]+)", sil), re.findall(r"silence_end: ([\d.]+)", sil))]
S = [(a, b) for a, b in S if 0.3 < a < dur - 0.3]
voz0 = 0.0
# peso de cada frase: caracteres + pausas internas (… : .) que alargan el habla
def peso(f): return len(f) + 9 * (f.count("…") + f.count(":") + f.count(". ") + f.count("?"))
W = [peso(f) for f in F]; tot = sum(W); esp = []; acc = 0
for w in W[:-1]: acc += w; esp.append(acc / tot * dur)
n, m = len(esp), len(S); INF = 1e9
# dp[i][j]: costo de asignar las primeras i fronteras usando la pausa j como la i-ésima
dp = [[INF] * m for _ in range(n)]; prev = [[-1] * m for _ in range(n)]
def c(i, j): a, b = S[j]; mid = (a + b) / 2; return abs(mid - esp[i]) * 1.0 - (b - a) * 6.0
for j in range(m): dp[0][j] = c(0, j)
for i in range(1, n):
    best, bj = INF, -1
    for j in range(m):
        if j > 0 and dp[i - 1][j - 1] < best: best, bj = dp[i - 1][j - 1], j - 1
        if bj >= 0: dp[i][j] = best + c(i, j); prev[i][j] = bj
j = min(range(m), key=lambda j: dp[n - 1][j]); idx = []
for i in range(n - 1, -1, -1): idx.append(j); j = prev[i][j]
idx.reverse(); ini = [0.0] + [round(S[j][1] - 0.05, 2) for j in idx]
T["inicio"] = ini; json.dump(T, open(f"out/{k}_tiempos.json", "w"), ensure_ascii=False, indent=1)
# verificación: transcribir cada tramo
def norm(s): return re.sub(r"[^a-záéíóúñü0-9 ]", "", s.lower())
malas = 0
for i, f in enumerate(F):
    a = ini[i]; b = ini[i + 1] if i + 1 < len(ini) else dur
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(a), "-to", str(b), "-i", f"out/{k}.wav", "-ac", "1", "-ar", "16000", "/tmp/_seg.mp3"], check=True)
    body = {"contents": [{"parts": [{"inlineData": {"mimeType": "audio/mp3", "data": base64.b64encode(open("/tmp/_seg.mp3", "rb").read()).decode()}},
            {"text": "Transcribe exactly what is said in this Spanish audio. Only the words."}]}], "generationConfig": {"temperature": 0}}
    tx = "?"
    for intento in range(6):
        try:
            mod = ["gemini-3.5-flash-lite", "gemini-3.6-flash"][intento % 2]
            r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{mod}:generateContent", data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
            tx = json.load(urllib.request.urlopen(r, timeout=120))["candidates"][0]["content"]["parts"][0]["text"].strip(); break
        except Exception: time.sleep(5)
    time.sleep(4)
    sim = difflib.SequenceMatcher(None, norm(tx), norm(f)).ratio(); malas += sim < .75
    print(f"{a:6.2f} {sim:.2f} | {f[:45]:45} | oído: {tx[:60]}")
print(k, "frases dudosas:", malas)

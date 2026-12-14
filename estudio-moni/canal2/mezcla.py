"""Música de fondo y efectos hechos por código (sin servicios pagos) + voz. Uso: python3 mezcla.py CLAVE -> out/CLAVE_mix.wav"""
import json, sys, numpy as np, subprocess, wave
SR = 48000; k = sys.argv[1]; T = json.load(open(f"out/{k}_tiempos.json")); S = T["inicio"]; TOT = T["dur"] + 3
def leer(f):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
voz = leer(f"out/{k}.wav"); n = int(TOT * SR); out = np.zeros(n, np.float32); out[:len(voz)] += voz[:n]
tt = np.arange(n) / SR
NOTE = lambda m: 440 * 2 ** ((m - 69) / 12)
CH = {"A_loteria": ([[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]], 84), "B_heladeria": ([[48, 52, 55], [55, 59, 62], [57, 60, 64], [53, 57, 60]], 104),
      "C_dos_caminos": ([[52, 55, 59], [48, 52, 55], [55, 59, 62], [50, 54, 57]], 76)}[k]
chords, bpm = CH; beat = 60 / bpm; bar = beat * 4
mus = np.zeros(n, np.float32)
# colchón: acordes suaves con pocas armónicas
for i in range(int(TOT / bar) + 1):
    a = int(i * bar * SR); b = min(n, int((i + 1) * bar * SR) + SR // 4)
    if a >= n: break
    seg = tt[a:b] - i * bar; env = np.minimum(1, seg / .6) * np.exp(-seg * .15)
    for m in chords[i % 4]:
        f = NOTE(m - 12); mus[a:b] += .05 * env * (np.sin(2 * np.pi * f * seg) + .3 * np.sin(4 * np.pi * f * seg) + .12 * np.sin(6 * np.pi * f * seg))
# arpegio punteado
for j in range(int(TOT / (beat / 2))):
    a = int(j * beat / 2 * SR); L = int(.5 * SR); b = min(n, a + L)
    if a >= n: break
    seg = np.arange(b - a) / SR; ch = chords[int(j * beat / 2 / bar) % 4]; m = ch[[0, 1, 2, 1][j % 4]] + 12
    mus[a:b] += .035 * np.exp(-seg * 7) * np.sin(2 * np.pi * NOTE(m) * seg) * (1 + .4 * np.sin(2 * np.pi * NOTE(m) * 2 * seg))
# bombo suave
if k != "C_dos_caminos":
    for j in range(int(TOT / beat)):
        a = int(j * beat * SR); b = min(n, a + int(.25 * SR)); seg = np.arange(b - a) / SR
        mus[a:b] += .09 * np.exp(-seg * 18) * np.sin(2 * np.pi * (55 + 60 * np.exp(-seg * 30)) * seg)
# ducking bajo la voz
envv = np.convolve(np.abs(out), np.ones(4800) / 4800, "same"); duck = 1 - .55 * np.clip(envv / .05, 0, 1)
fx = np.zeros(n, np.float32)
def add(t0, sig, g=1.0):
    a = int(t0 * SR); b = min(n, a + len(sig));
    if 0 <= a < n: fx[a:b] += g * sig[:b - a]
def ding(): s = np.arange(int(.7 * SR)) / SR; return .35 * np.exp(-s * 6) * (np.sin(2 * np.pi * 1318 * s) + .6 * np.sin(2 * np.pi * 1975 * s))
def caja(): s = np.arange(int(.35 * SR)) / SR; r = np.random.default_rng(1).standard_normal(len(s)); return .25 * np.exp(-s * 25) * r + .3 * np.exp(-s * 9) * np.sin(2 * np.pi * 2093 * s)
def whoosh(): s = np.arange(int(.6 * SR)) / SR; r = np.random.default_rng(2).standard_normal(len(s)); r = np.convolve(r, np.ones(30) / 30, "same"); return .5 * np.sin(np.pi * s / .6) ** 2 * r
def pop(): s = np.arange(int(.2 * SR)) / SR; return .4 * np.exp(-s * 30) * np.sin(2 * np.pi * (500 + 900 * np.exp(-s * 40)) * s)
def beep(): s = np.arange(int(.18 * SR)) / SR; return .22 * np.sign(np.sin(2 * np.pi * 1760 * s)) * (s < .15)
def hit(): s = np.arange(int(1.5 * SR)) / SR; r = np.random.default_rng(3).standard_normal(len(s)); return .5 * np.exp(-s * 3) * (np.sin(2 * np.pi * 60 * s) + .3 * r * np.exp(-s * 12))
if k == "A_loteria":
    for i in range(10): add(S[1] + i * .22, beep())
    for t0 in [S[2], S[3], S[5], S[7], S[9], S[10], S[11]]: add(t0 - .25, whoosh(), .7)
    for t0 in [S[4] + .45, S[4] + 1.25, S[4] + 2.05] + [T["marcas"]["losseis"] + d for d in (0, .15, .3)]: add(t0, pop())
    add(S[5] + .2, hit()); add(S[2] + 4.6, caja()); add(S[7] + .2, caja()); add(S[7] + 2.4, caja()); add(S[8] + .2, caja()); add(S[8] + 1.4, ding())
if k == "B_heladeria":
    for t0 in [S[3], S[5], S[6], S[8], S[9], S[10]]: add(t0 - .25, whoosh(), .7)
    add(S[1], caja())
    for d in (.55, 1.35, 2.15, 2.95): add(S[3] + d, caja())
    add(S[4] + .3, ding()); add(S[7] + .3, ding())
if k == "C_dos_caminos":
    for t0 in [S[1], S[5], S[6], S[8]]: add(t0 - .25, whoosh(), .7)
    add(S[2] + 3, caja()); add(S[3] + .5, caja()); add(S[4] + .6, ding()); add(S[7] + .3, ding())
fin = np.clip(np.minimum(1, (TOT - tt) / 2.5), 0, 1)
mix = out + mus * duck * fin * .9 + fx * .8
mix = mix / max(1, np.abs(mix).max() / .97)
w = wave.open(f"out/{k}_mix.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
print("ok", k, round(TOT, 1), "s")

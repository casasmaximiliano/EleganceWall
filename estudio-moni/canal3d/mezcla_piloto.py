#!/usr/bin/env python3
"""Mezcla del piloto EP01: voz (voz/piloto.wav desde t=0.3) + música por acto + SFX en los mismos tiempos que el HUD.
Ducking: la música baja ~9 dB mientras hay voz. Salida normalizada a -14 LUFS y unida al video.
    python3 mezcla_piloto.py [en]
"""
import subprocess, sys, os, json
import numpy as np

AQ = os.path.dirname(os.path.abspath(__file__))
SR = 48000
DUR = 57.0
LANG = sys.argv[1] if len(sys.argv) > 1 else 'en'
OUT = f'{AQ}/out/piloto'


def leer(p):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def media(x, w):
    c = np.cumsum(np.concatenate([[0.], x.astype(np.float64)]))
    r = (c[w:] - c[:-w]) / w
    pad = len(x) - len(r)
    return np.pad(r, (pad // 2, pad - pad // 2), 'edge').astype(np.float32)


def db(x):
    return 10 ** (x / 20)


pista = np.zeros((int(DUR * SR), 2), np.float32)


def poner(a, t, gan=0.0, hasta=None, fade=0.25):
    i = int(t * SR)
    if hasta is not None:
        a = a[:max(0, int((hasta - t) * SR))].copy()
        n = min(len(a), int(fade * SR))
        if n:
            a[-n:] *= np.linspace(1, 0, n)[:, None]
    j = min(len(pista), i + len(a))
    pista[i:j] += a[:j - i] * db(gan)


def bucle(a, largo):
    r = np.tile(a, (int(np.ceil(largo * SR / len(a))) + 1, 1))
    return r[:int(largo * SR)]


M = f'{AQ}/musica'
S = f'{AQ}/sfx'
voz = leer(f'{AQ}/voz/piloto.wav')
T_VOZ = 0.3

# ---- música (sobre una pista aparte para el ducking)
mus = np.zeros_like(pista)


def musica(nombre, t0, t1, gan=0.0, fin=.6):
    a = bucle(leer(f'{M}/{nombre}.wav'), t1 - t0) * db(gan)
    n = int(fin * SR)
    a[-n:] *= np.linspace(1, 0, n)[:, None]
    m = int(.08 * SR)
    a[:m] *= np.linspace(0, 1, m)[:, None]
    i = int(t0 * SR)
    mus[i:i + len(a)] += a[:len(mus) - i]


musica('tema_apertura', 0.0, 26.9, gan=-3)
musica('tema_construccion', 29.1, DUR, fin=1.5)

# ducking según la envolvente de la voz
env = np.zeros(len(pista), np.float32)
v = np.abs(voz).max(1)
w = int(.05 * SR)
v = media(v, w)
i0 = int(T_VOZ * SR)
env[i0:i0 + len(v)] = (v > .02)[:len(env) - i0]
k = int(.25 * SR)  # ataque/relajación suaves
env = media(env, k)
duck = 1 - env * (1 - db(-9))
pista += mus * duck[:, None] * db(-2)

# ---- voz
poner(voz, T_VOZ, 0)

# ---- SFX (mismos tiempos que escenas/ep01_piloto_hud.js)
sfx = {n: leer(f'{S}/{n}.wav') for n in ['golpe_grave', 'click_luz', 'ding', 'pop', 'drain', 'tic_tac', 'whoosh', 'impresora', 'ka_ching', 'monedas']}
poner(sfx['golpe_grave'], 0.05, -5)
poner(sfx['click_luz'], 0.35, -6)
poner(sfx['ding'], 5.2, -8)
for i in range(8):
    poner(sfx['pop'], 9.95 + i * .17, -10 - (i % 2) * 2)
poner(sfx['drain'], 12.3, -4)
poner(sfx['tic_tac'], 17.6, -12, hasta=23.6)
for t in (17.85, 19.85, 21.85):
    poner(sfx['pop'], t, -6)
poner(sfx['whoosh'], 24.0, -10)
poner(sfx['whoosh'], 26.85, -6)
poner(leer(f'{M}/stinger_nivel.wav'), 27.05, -2)
poner(sfx['pop'], 33.6, -8)
for t in (36.0, 38.7, 48.3, 52.5):
    poner(sfx['impresora'], t, -11)
for t, g in ((39.05, -8), (48.65, -6), (52.85, -8)):
    poner(sfx['drain'], t, g)
for i in range(18):
    poner(sfx['pop'], 42.25 + i * .36, -18 - (i % 3) * 2)
poner(sfx['pop'], 52.4, -8)
poner(sfx['pop'], 54.0, -8)

pk = np.abs(pista).max()
if pk > .98:
    pista *= .98 / pk
wav = f'{OUT}/piloto_mezcla_{LANG}.wav'
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-',
                '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), wav], input=pista.astype(np.float32).tobytes(), check=True)
vid = f'{OUT}/piloto_video_{LANG}.mp4'
fin = f'{OUT}/piloto_ep01_{LANG}.mp4'
if os.path.exists(vid):
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', vid, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
                    '-shortest', '-movflags', '+faststart', fin], check=True)
    print('listo', fin)
else:
    print('mezcla lista (falta el video)', wav)

#!/usr/bin/env python3
"""Efectos de sonido de "You Open a Business", sintetizados con numpy (sin muestras de terceros).

Salida: sfx/*.wav, 48 kHz estéreo 16 bits, pico -3.5 dBFS, fundido de entrada de 2 ms y de salida
de 15 ms o más. Determinístico (semilla fija): correrlo de nuevo da los mismos archivos.

Uso: python3 hacer_sfx.py [nombre ...]
"""
import os, sys, wave
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
SR = 48000
PICO_DB = -4.0
rng = np.random.default_rng(2026)


# ---------------------------------------------------------------- utilidades
def t_(dur):
    return np.arange(int(dur * SR)) / SR


def env_exp(dur, tau, ataque=0.002):
    t = t_(dur)
    e = np.exp(-t / tau)
    a = int(ataque * SR)
    if a:
        e[:a] *= np.linspace(0, 1, a)
    return e


def parcial(dur, f, tau, amp=1.0, fase=None, ataque=0.001):
    t = t_(dur)
    fase = rng.random() * 2 * np.pi if fase is None else fase
    if f >= SR * 0.45:  # sin aliasing
        return np.zeros(len(t))
    return amp * np.sin(2 * np.pi * f * t + fase) * env_exp(dur, tau, ataque)


def svf(x, fc, q=0.7, modo="lp"):
    """Filtro de estado variable TPT (Zavalishin); fc puede variar en el tiempo."""
    fc = np.broadcast_to(np.asarray(fc, dtype=float), x.shape)
    g = np.tan(np.pi * np.clip(fc, 10, SR * 0.45) / SR)
    k = 1.0 / q
    a1 = 1 / (1 + g * (g + k))
    a2, a3 = g * a1, g * g * a1
    ic1 = ic2 = 0.0
    y = np.empty_like(x)
    for n in range(len(x)):
        v3 = x[n] - ic2
        v1 = a1[n] * ic1 + a2[n] * v3
        v2 = ic2 + a2[n] * ic1 + a3[n] * v3
        ic1, ic2 = 2 * v1 - ic1, 2 * v2 - ic2
        y[n] = v2 if modo == "lp" else v1 if modo == "bp" else x[n] - k * v1 - v2
    return y


def suma(*xs):
    """Suma señales mono de distinto largo (rellena con ceros)."""
    out = np.zeros(max(len(x) for x in xs))
    for x in xs:
        out[: len(x)] += x
    return out


def ruido(dur):
    return rng.standard_normal(int(dur * SR))


def estereo(m, pan=0.0):
    """pan -1..1, ley de potencia constante."""
    ang = (pan + 1) * np.pi / 4
    return np.stack([m * np.cos(ang), m * np.sin(ang)], axis=1) * np.sqrt(2)


def mezclar(largo, *capas):
    """capas: (señal estéreo o mono, tiempo s, pan)."""
    out = np.zeros((int(largo * SR), 2))
    for sig, t0, pan in capas:
        s = estereo(sig, pan) if sig.ndim == 1 else sig
        a = int(t0 * SR)
        s = s[: len(out) - a]
        out[a:a + len(s)] += s
    return out


def reverb_corta(x, tiempo=0.35, mezcla=0.18, seed=1):
    """Reverb de habitación chica: convolución con ruido decayente distinto por canal (ancho)."""
    r = np.random.default_rng(seed)
    n = int(tiempo * SR)
    t = np.arange(n) / SR
    out = x.copy()
    for c in range(2):
        ir = r.standard_normal(n) * np.exp(-t / (tiempo / 6.9))
        ir = svf(ir, 6000, 0.7, "lp")
        ir[: int(0.008 * SR)] = 0
        ir /= np.sqrt((ir ** 2).sum())
        y = np.fft.irfft(np.fft.rfft(x[:, c], len(x) + n) * np.fft.rfft(ir, len(x) + n))[: len(x)]
        out[:, c] = x[:, c] + mezcla * y
    return out


def terminar(nombre, x, cola=0.0, fade_out=0.015):
    if cola:
        x = np.vstack([x, np.zeros((int(cola * SR), 2))])
    x = x - x.mean(axis=0)  # sin DC
    n_in, n_out = int(0.002 * SR), int(fade_out * SR)
    x[:n_in] *= np.linspace(0, 1, n_in)[:, None]
    x[-n_out:] *= np.linspace(1, 0, n_out)[:, None] ** 2
    x *= 10 ** (PICO_DB / 20) / np.abs(x).max()
    d = (rng.random(x.shape) - rng.random(x.shape)) / 32768.0
    y = np.clip(np.round((x + d) * 32767), -32768, 32767).astype("<i2")
    with wave.open(os.path.join(AQUI, nombre + ".wav"), "wb") as w:
        w.setnchannels(2), w.setsampwidth(2), w.setframerate(SR)
        w.writeframes(y.tobytes())
    print(f"{nombre:18s} {len(x) / SR:5.2f} s")


# ---------------------------------------------------------------- piezas
def campana(dur, f0, tau, ratios=(1, 2.76, 5.40, 8.93), amps=(1, .45, .22, .1), brillo=1.0):
    """Campana inarmónica (modos de placa/campana chica)."""
    s = np.zeros(int(dur * SR))
    for r, a in zip(ratios, amps):
        s += parcial(dur, f0 * r, tau / (r ** (0.6 / brillo)), a)
    return s


def moneda(dur=0.25, f0=None, fuerza=1.0):
    """Choque metálico corto: parciales agudos inarmónicos + clic."""
    f0 = f0 or rng.uniform(3200, 5200)
    s = np.zeros(int(dur * SR))
    for r, a in zip((1, 1.47, 2.09, 2.83, 3.61), (1, .7, .5, .35, .2)):
        s += parcial(dur, f0 * r * rng.uniform(.99, 1.01), rng.uniform(.02, .07) / r ** .3, a)
    clic = ruido(0.003) * np.linspace(1, 0, int(0.003 * SR)) * 0.6
    s[: len(clic)] += clic
    return svf(s, 9000, 0.7, "lp") * fuerza


def golpe(dur, f_ini, f_fin, tau, glide=0.04):
    t = t_(dur)
    f = f_fin + (f_ini - f_fin) * np.exp(-t / glide)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(dur, tau, 0.001)


# ---------------------------------------------------------------- efectos
def ka_ching():
    # "ka": cajón y palanca (clac grave + ruido filtrado)
    ka = suma(svf(ruido(0.09), 1800, 1.2, "bp") * env_exp(0.09, 0.015) * 1.2, golpe(0.12, 180, 90, 0.03) * 0.8)
    ka2 = svf(ruido(0.05), 3200, 1.5, "bp") * env_exp(0.05, 0.008) * 0.8
    # "ching": dos campanitas afinadas en cuarta + monedas que tintinean
    b1 = campana(1.4, 2093, 0.55) + campana(1.4, 2793, 0.45) * 0.6
    capas = [(ka, 0.0, -0.1), (ka2, 0.055, 0.1), (b1 * 0.55, 0.1, 0.0)]
    for i in range(9):
        capas.append((moneda(0.25, fuerza=rng.uniform(.25, .5)), 0.13 + rng.uniform(0, 0.35), rng.uniform(-.6, .6)))
    x = mezclar(1.5, *capas)
    terminar("ka_ching", reverb_corta(x, 0.4, 0.15), fade_out=0.05)


def drain():
    dur = 1.6
    t = t_(dur)
    fc = 3500 * (180 / 3500) ** (t / dur)  # barrido descendente exponencial
    wh = svf(ruido(dur), fc, 2.5, "bp") * np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.8
    f = 880 * (140 / 880) ** (t / dur) * (1 + 0.01 * np.sin(2 * np.pi * 6 * t))
    tono = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.9) * np.minimum(1, t / 0.02) * 0.25
    tono = svf(tono, 2500, 0.7)
    gl = np.zeros(len(t))  # "glug" final: el dinero se va por la rejilla
    for k, t0 in enumerate((1.05, 1.2, 1.32)):
        g = golpe(0.12, 420 - 60 * k, 160, 0.04) * 0.25
        a = int(t0 * SR)
        gl[a:a + len(g)] += g[: len(gl) - a]
    x = mezclar(dur, (wh * 0.8, 0, 0), (tono, 0, 0), (gl, 0, 0), (moneda(0.3, 4200, 0.6), 0.0, 0.2),
                (moneda(0.3, 3700, 0.4), 0.09, -0.2))
    terminar("drain", reverb_corta(x, 0.4, 0.12), fade_out=0.15)


def pop():
    p = golpe(0.12, 950, 330, 0.025, glide=0.012)
    clic = svf(ruido(0.01), 4000, 1.0, "bp") * env_exp(0.01, 0.0015) * 0.5
    cuerpo = svf(ruido(0.06), 700, 2.0, "bp") * env_exp(0.06, 0.01) * 0.5
    x = mezclar(0.18, (p, 0, 0), (clic, 0, 0), (cuerpo, 0.002, 0))
    terminar("pop", x, fade_out=0.03)


def impresora():
    dur = 1.0
    t = t_(dur)
    # motor paso a paso: tren de pulsos a ~380 Hz modulado por líneas impresas
    pulsos = np.zeros(len(t))
    paso = int(SR / 380)
    for a in range(0, len(t), paso):
        pulsos[a] = rng.uniform(.7, 1)
    motor = svf(pulsos, 2400, 4.0, "bp") * 3 + svf(ruido(dur), 5000, 1.0, "bp") * 0.08
    lineas = np.zeros(len(t))
    tt = 0.03
    while tt < 0.88:
        largo = rng.uniform(0.05, 0.09)
        a, b = int(tt * SR), int((tt + largo) * SR)
        lineas[a:b] = 1
        tt += largo + rng.uniform(0.015, 0.03)
    lineas = svf(lineas, 120, 0.7)  # bordes suaves, sin clics
    zumbido = np.sin(2 * np.pi * 190 * t) * 0.05 * (lineas > 0.1)
    corte = svf(ruido(0.03), 3000, 1.0, "bp") * env_exp(0.03, 0.006) * 0.8
    x = mezclar(1.05, (motor * lineas + zumbido, 0, 0), (corte, 0.93, 0.1))
    terminar("impresora", reverb_corta(x, 0.25, 0.08), fade_out=0.03)


def whoosh():
    dur = 0.75
    t = t_(dur)
    u = t / dur
    fc = 300 + 2600 * np.sin(np.pi * u) ** 2
    env = np.sin(np.pi * u ** 0.8) ** 2
    izq = svf(ruido(dur), fc, 1.3, "bp") * env
    der = svf(ruido(dur), fc * 1.05, 1.3, "bp") * env
    pan = np.clip(u * 1.4 - 0.2, 0, 1)  # cruza de izquierda a derecha
    x = np.stack([izq * np.cos(pan * np.pi / 2), der * np.sin(pan * np.pi / 2)], axis=1) * 1.4
    terminar("whoosh", x, fade_out=0.03)


def click_luz():
    def clic(f):
        return suma(svf(ruido(0.012), f, 3.0, "bp") * env_exp(0.012, 0.0018), parcial(0.03, f * 0.7, 0.004, 0.3))
    x = mezclar(0.2, (clic(3200), 0, -0.05), (golpe(0.05, 180, 110, 0.012) * 0.3, 0, 0),
                (clic(2600) * 0.6, 0.045, 0.05))
    terminar("click_luz", reverb_corta(x, 0.2, 0.1), fade_out=0.04)


def golpe_grave():
    dur = 2.4
    sub = golpe(dur, 70, 38, 0.7, glide=0.25)
    cuerpo = svf(ruido(dur), 160, 0.9) * env_exp(dur, 0.12) * 1.5
    ataque = svf(ruido(0.05), 900, 0.8) * env_exp(0.05, 0.01) * 0.5
    sub = np.tanh(sub * 1.2) / np.tanh(1.2)  # saturación suave para que se oiga en parlantes chicos
    x = mezclar(dur, (sub, 0, 0), (cuerpo, 0, 0), (ataque, 0, 0))
    terminar("golpe_grave", reverb_corta(x, 0.9, 0.2), fade_out=0.3)


def tic_tac():
    x = np.zeros((int(4.0 * SR), 2))
    for i in range(8):  # dos golpes por segundo, alternando tic (agudo) y tac (más grave)
        f = 2600 if i % 2 == 0 else 1900
        c = suma(svf(ruido(0.03), f, 6.0, "bp") * env_exp(0.03, 0.004), parcial(0.04, f * 0.5, 0.006, 0.25),
                 golpe(0.04, 600, 400, 0.008) * 0.15)
        s = estereo(c, -0.1 if i % 2 == 0 else 0.1)
        a = int((0.02 + i * 0.5) * SR)
        x[a:a + len(s)] += s
    terminar("tic_tac", reverb_corta(x, 0.3, 0.12), fade_out=0.1)


def ding():
    d = campana(1.3, 1568, 0.5, ratios=(1, 2.0, 3.01, 4.2), amps=(1, .25, .08, .03), brillo=1.5)
    d2 = campana(1.3, 2349, 0.4, ratios=(1, 2.0, 3.01), amps=(1, .2, .05), brillo=1.5) * 0.35
    x = mezclar(1.3, (d * env_exp(1.3, 9, 0.004), 0, -0.05), (d2, 0.0, 0.05))
    terminar("ding", reverb_corta(x, 0.5, 0.15), fade_out=0.25)


def sello():
    thud = golpe(0.35, 140, 70, 0.07, glide=0.02)
    goma = svf(ruido(0.12), 600, 0.8) * env_exp(0.12, 0.025) * 0.9
    tinta = svf(ruido(0.08), 2500, 1.2, "bp") * env_exp(0.08, 0.012) * 0.15
    mesa = svf(ruido(0.3), 240, 3.0, "bp") * env_exp(0.3, 0.06) * 0.8
    x = mezclar(0.45, (thud, 0, 0), (goma, 0, 0), (tinta, 0.003, 0), (mesa, 0, 0))
    terminar("sello", reverb_corta(x, 0.3, 0.12), fade_out=0.06)


def monedas():
    capas = []
    t = 0.0
    while t < 1.15:  # caída de una pila: densa al principio, se va asentando
        capas.append((moneda(0.3, fuerza=rng.uniform(.3, 1.0) * (1 - t / 1.6)), t, rng.uniform(-.7, .7)))
        t += rng.exponential(0.012 + 0.05 * t)
    capas.append((moneda(0.4, 3900, 0.35), 1.25, 0.2))  # la última que gira y se acuesta
    capas.append((moneda(0.4, 3950, 0.2), 1.33, 0.2))
    x = mezclar(1.8, *capas)
    terminar("monedas", reverb_corta(x, 0.35, 0.15), fade_out=0.1)


def puerta_campanita():
    capas = []
    afinaciones = [(2637, 0.0), (3136, -0.3), (3520, 0.3)]
    golpes = [0.0, 0.11, 0.19, 0.33, 0.42, 0.6, 0.8, 1.05]  # la campanita se balancea y se calma
    for k, t0 in enumerate(golpes):
        f, pan = afinaciones[(k * 2) % 3]
        fuerza = 0.9 ** (k * 1.5) * rng.uniform(.7, 1)
        capas.append((campana(1.6, f * rng.uniform(.998, 1.002), 0.6) * fuerza, t0, pan))
    capas.append((golpe(0.1, 150, 90, 0.03) * 0.25, 0.0, 0))  # la puerta que empuja
    x = mezclar(2.6, *capas)
    terminar("puerta_campanita", reverb_corta(x, 0.5, 0.18), fade_out=0.4)


EFECTOS = [ka_ching, drain, pop, impresora, whoosh, click_luz, golpe_grave, tic_tac, ding, sello, monedas,
           puerta_campanita]

if __name__ == "__main__":
    pedidos = sys.argv[1:]
    for f in EFECTOS:
        if not pedidos or f.__name__ in pedidos:
            f()

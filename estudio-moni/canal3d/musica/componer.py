#!/usr/bin/env python3
"""Música original de "You Open a Business", compuesta en código.

MIDI con mido -> FluidSynth (FluidR3_GM, MIT) a WAV 48 kHz estéreo -> ganancia
fija medida con ffmpeg loudnorm a -20 LUFS (queda debajo de la voz).

Loops sin costura: cada tema se renderiza como [compás vacío][pasada 1][pasada 2]
[primer compás de la pasada 3] con los MISMOS eventos (humanización incluida) y se
corta exactamente la pasada 2. El inicio ya trae la cola de reverb del último compás
y el final continúa en lo que suena al principio: no hace falta crossfade.

Uso:
  python3 componer.py                 # todo: temas, stingers, control y demo
  python3 componer.py tema_tension    # solo los que se nombran (+ control)
  python3 componer.py --demo          # solo control + demo_mezcla.wav
"""
import json, math, os, random, re, subprocess, sys, tempfile
from itertools import combinations
import numpy as np
import mido

AQUI = os.path.dirname(os.path.abspath(__file__))
SFX = os.path.join(os.path.dirname(AQUI), "sfx")
SF2 = "/usr/share/sounds/sf2/FluidR3_GM.sf2"
SR, PPQ, LUFS_OBJ, PICO_MAX = 48000, 480, -20.0, -3.0

# ---------------------------------------------------------------- armonía
NOTAS = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
CALIDAD = {"": [0, 4, 7], "m": [0, 3, 7], "7": [0, 4, 7, 10], "maj7": [0, 4, 7, 11],
           "m7": [0, 3, 7, 10], "6": [0, 4, 7, 9], "m6": [0, 3, 7, 9], "sus2": [0, 2, 7],
           "sus4": [0, 5, 7], "7sus4": [0, 5, 7, 10], "add9": [0, 4, 7, 2], "madd9": [0, 3, 7, 2],
           "dim": [0, 3, 6], "m7b5": [0, 3, 6, 10], "9": [0, 4, 7, 10, 2], "maj9": [0, 4, 7, 11, 2]}
ESCALA = {"mayor": [0, 2, 4, 5, 7, 9, 11], "menor": [0, 2, 3, 5, 7, 8, 10]}


def pc(nombre):
    v = NOTAS[nombre[0]]
    for c in nombre[1:]:
        v += 1 if c == "#" else -1
    return v % 12


class Acorde:
    def __init__(self, txt):
        m = re.match(r"^([A-G][#b]?)(.*?)(?:/([A-G][#b]?))?$", txt)
        raiz, cal, bajo = m.groups()
        self.txt, self.raiz = txt, pc(raiz)
        self.int = CALIDAD[cal]
        self.pcs = [(self.raiz + i) % 12 for i in self.int]
        self.bajo = pc(bajo) if bajo else self.raiz
        ter = [i for i in self.int if i in (3, 4)] or [i for i in self.int if i in (5, 2)] or [7]
        self.tercera = (self.raiz + ter[0]) % 12


def clamp(v, a, b):
    return max(a, min(b, v))


# ---------------------------------------------------------------- tema
class Tema:
    def __init__(self, nombre, bpm, bpb, tonica, modo, compases, seed, swing=0.5):
        self.nombre, self.bpm, self.bpb, self.swing = nombre, bpm, bpb, swing
        self.tonica, self.escala = pc(tonica), [(pc(tonica) + i) % 12 for i in ESCALA[modo]]
        self.rng = random.Random(seed)
        self.N = len(compases)
        self.acordes = []  # (inicio, duración, Acorde)
        for i, barra in enumerate(compases):
            ch = barra.split()
            durs = {1: [bpb], 2: [bpb / 2] * 2 if bpb == 4 else [2, 1], 3: [2, 1, 1]}[len(ch)]
            t = i * bpb
            for a, d in zip(ch, durs):
                self.acordes.append((t, d, Acorde(a)))
                t += d
        self.partes, self.ev, self._ch = [], [], 0
        self.fuertes = {0, 2} if bpb == 4 else {0}

    # partes / eventos
    def parte(self, prog, vol=100, pan=64, rev=40, drums=False):
        if drums:
            ch = 9
        else:
            ch = self._ch
            self._ch += 2 if self._ch == 8 else 1
        self.partes.append((ch, prog, vol, pan, rev))
        return ch

    def sw(self, b):
        ib = math.floor(b + 1e-9)
        f, a = b - ib, self.swing
        return ib + (f * a / 0.5 if f < 0.5 else a + (f - 0.5) * (1 - a) / 0.5)

    def add(self, beat, dur, ch, nota, vel, extra_ms=0.0, jit=True):
        b0, b1 = self.sw(beat), self.sw(beat + dur)
        j = clamp(self.rng.gauss(0, 3.5), -8, 8) if jit else 0.0
        v = clamp(int(vel + self.rng.randint(-6, 6)), 1, 127)
        if 0 <= nota <= 127:
            self.ev.append((b0, b1 - b0, ch, int(nota), v, j + extra_ms))

    def acorde_en(self, b):
        for t, d, a in self.acordes:
            if t <= b + 1e-6 < t + d:
                return a
        return self.acordes[-1][2]

    def compas(self, b):
        return int(b // self.bpb)

    # escalas y voicings
    def escala_local(self, a):
        res = set(a.pcs)
        cromaticos = [c for c in a.pcs if c not in self.escala]
        for s in self.escala:
            if not any((s - c) % 12 in (1, 11) for c in cromaticos):
                res.add(s)
        return sorted(res)

    def mover(self, p, paso, a):
        sp = [q for q in range(128) if q % 12 in self.escala_local(a)]
        i = min(range(len(sp)), key=lambda k: abs(sp[k] - p))
        return sp[clamp(i + paso, 0, len(sp) - 1)]

    def ajustar(self, p, a, pref=0, tonos=None):
        tonos = tonos or a.pcs
        cand = [q for q in range(p - 7, p + 8) if q % 12 in tonos]
        return min(cand, key=lambda q: abs(q - p) - (0.4 if (q - p) * pref > 0 else 0))

    def voicing(self, a, lo, hi, n, prev):
        cand = [p for p in range(lo, hi + 1) if p % 12 in a.pcs]
        req = set(a.pcs) if len(a.pcs) <= n else set(a.pcs) - {(a.raiz + 7) % 12}
        guia = {a.tercera} | {(a.raiz + i) % 12 for i in a.int if i in (10, 11, 9)}
        if len(req) > n:
            req = ({a.raiz} | guia) if len(guia) < n else guia
        if len(req) > n:
            req = {a.tercera}
        mejor, mejor_s = None, 1e9
        for comb in combinations(cand, n):
            if not req <= {p % 12 for p in comb}:
                continue
            if comb[-1] - comb[0] > 16 or any(y - x < 2 for x, y in zip(comb, comb[1:]) if x < 60):
                continue
            if prev:
                s = sum(abs(x - y) for x, y in zip(comb, prev))
            else:
                s = abs(sum(comb) / n - (lo + hi) / 2) * n
            if s < mejor_s:
                mejor, mejor_s = comb, s
        if mejor is None:  # sin voicing válido: tonos del acorde más cercanos al centro
            mejor = sorted(sorted(cand, key=lambda q: abs(q - (lo + hi) / 2))[:n])
        return list(mejor)

    # generadores
    def acordes_parte(self, ch, lo, hi, n, vel, compases=None, ritmo=None, legato=0.97):
        prev = None
        for t, d, a in self.acordes:
            if compases is not None and self.compas(t) not in compases:
                prev = None
                continue
            v = self.voicing(a, lo, hi, n, prev)
            prev = v
            if ritmo is None:
                for p in v:
                    self.add(t, d * legato, ch, p, vel)
            else:
                ini = self.compas(t) * self.bpb
                for on, du, vm in ritmo:
                    if t - 1e-6 <= ini + on < t + d - 1e-6:
                        for p in v:
                            self.add(ini + on, du, ch, p, vel * vm)

    def arpegio(self, ch, lo, hi, n, paso, patron, vel, compases=None, dur=1.0, acentos=None):
        prev = None
        for t, d, a in self.acordes:
            if compases is not None and self.compas(t) not in compases:
                continue
            v = self.voicing(a, lo, hi, n, prev)
            prev = v
            ini = self.compas(t) * self.bpb
            x = t
            while x < t + d - 1e-6:
                k = int(round((x - ini) / paso))
                idx = patron[k % len(patron)]
                x += paso
                if idx is None:
                    continue
                if idx == -1:  # bajo del acorde debajo del voicing
                    p = max(q for q in range(26, v[0] - 2) if q % 12 == a.bajo)
                else:
                    p = v[idx % n] + 12 * (idx // n)
                ve = vel * (acentos[k % len(acentos)] if acentos else 1.0)
                self.add(x - paso, paso * dur, ch, p, ve)

    def rasgueo(self, ch, lo, hi, n, patron, vel, compases=None):
        prev = None
        for t, d, a in self.acordes:
            if compases is not None and self.compas(t) not in compases:
                continue
            v = self.voicing(a, lo, hi, n, prev)
            prev = v
            ini = self.compas(t) * self.bpb
            for on, dirc, vm, du in patron:
                if t - 1e-6 <= ini + on < t + d - 1e-6:
                    notas = v if dirc == "D" else list(reversed(v))[:3]
                    sep = 11.0 if dirc == "D" else 8.0
                    for i, p in enumerate(notas):
                        self.add(ini + on, du, ch, p, vel * vm * (1 if dirc == "D" else 0.72) * (0.92 + 0.03 * i),
                                 extra_ms=i * sep)

    def bajo(self, ch, lo, hi, patron, vel, compases=None):
        prev = (lo + hi) // 2
        for i, (t, d, a) in enumerate(self.acordes):
            if compases is not None and self.compas(t) not in compases:
                continue
            raiz = min((q for q in range(lo, hi + 1) if q % 12 == a.bajo), key=lambda q: abs(q - prev))
            prev = raiz
            sig = self.acordes[(i + 1) % len(self.acordes)][2]
            raiz_sig = min((q for q in range(lo, hi + 1) if q % 12 == sig.bajo), key=lambda q: abs(q - raiz))
            ini = self.compas(t) * self.bpb
            for on, du, tipo, vm in patron:
                if not (t - 1e-6 <= ini + on < t + d - 1e-6):
                    continue
                if tipo == "R":
                    p = raiz
                elif tipo == "5":
                    p = raiz + 7 if raiz + 7 <= hi else raiz - 5
                elif tipo == "8":
                    p = raiz + 12 if raiz + 12 <= hi + 5 else raiz
                elif tipo == "3":
                    p = self.ajustar(raiz + 4, a, tonos=[a.tercera])
                else:  # 'A' aproximación a la próxima fundamental
                    p = raiz_sig - 1 if raiz_sig > raiz else raiz_sig + 1
                    if p % 12 not in self.escala_local(a) and abs(raiz_sig - raiz) > 2:
                        p = self.mover(raiz_sig, -1 if raiz_sig > raiz else 1, a)
                self.add(ini + on, du, ch, p, vel * vm)

    def bateria(self, ch, patron, compases, relleno=None):
        for c in compases:
            pat = relleno if (relleno and c % 4 == 3) else patron
            for on, nota, vel in pat:
                self.add(c * self.bpb + on, 0.25, ch, nota, vel)

    # melodía por motivos
    def motivo(self, ritmos, cadencia):
        rs = [self.rng.choice(ritmos) for _ in range(2)]
        if cadencia:
            rs[1] = [(0, 1), (1, self.bpb - 1)] if self.bpb == 4 else [(0, 1), (1, 2)]
        notas, prev, acum = [], 0, 0
        for c, r in enumerate(rs):
            for on, du in r:
                if not notas:
                    st = 0
                else:
                    opciones, pesos = [-3, -2, -1, 0, 1, 2, 3, 4], [1, 4, 6, 1.5, 6, 4, 1.5, 0.5]
                    st = self.rng.choices(opciones, pesos)[0]
                    if abs(prev) >= 3:
                        st = -int(math.copysign(self.rng.choice([1, 2]), prev))
                    if acum > 5:
                        st = -abs(st) or -1
                    if acum < -5:
                        st = abs(st) or 1
                notas.append((c * self.bpb + on, du, st))
                prev, acum = st, acum + st
        return notas

    def melodia(self, ch, forma, ritmos, lo, hi, vel, cadencias="C", compas0=0):
        motivos, salida, centro, ultimo = {}, [], (lo + hi) // 2 - 2, None
        for k, tok in enumerate(forma.split()):
            if tok == "-":
                continue
            letra, desp = tok[0], int(tok[1:] or 0)
            if letra not in motivos:
                motivos[letra] = self.motivo(ritmos, letra in cadencias)
            mot, inicio = motivos[letra], (compas0 + 2 * k) * self.bpb
            ancla = centro + desp if ultimo is None else (ultimo + centro) // 2 + desp
            p = None
            for i, (on, du, st) in enumerate(mot):
                b = inicio + on
                a = self.acorde_en(b)
                if p is None:
                    p = self.ajustar(ancla, a)
                else:
                    if p + 2 * st > hi:
                        st = -abs(st)
                    if p + 2 * st < lo:
                        st = abs(st)
                    p = self.mover(p, st, a)
                choca = p % 12 not in a.pcs and any((p - c) % 12 in (1, 11) for c in a.pcs)
                if (on % self.bpb) in self.fuertes or du >= 2 or (du >= 1 and choca):
                    p = self.ajustar(p, a, pref=st)
                if letra in cadencias and i == len(mot) - 1:
                    p = self.ajustar(p, a, tonos=[a.raiz, a.tercera])
                while p > hi:
                    p -= 12
                while p < lo:
                    p += 12
                acento = 8 if (on % self.bpb) in self.fuertes else 0
                self.add(b, du * 0.95, ch, p, vel + acento)
                salida.append((b, du * 0.95, p))
            ultimo = p
        return salida

    def doblar(self, ch, notas, compases, transp, vel):
        for b, du, p in notas:
            if self.compas(b) in compases:
                self.add(b, du, ch, p + transp, vel)


def rango(a, b):
    return set(range(a, b))


# ---------------------------------------------------------------- MIDI y render
def escribir_midi(ruta, tema, eventos, fin_beats):
    tempo = mido.bpm2tempo(tema.bpm)
    tick_ms = PPQ * tema.bpm / 60000.0
    msgs = [(0, 0, mido.MetaMessage("set_tempo", tempo=tempo)),
            (0, 0, mido.MetaMessage("time_signature", numerator=tema.bpb, denominator=4))]
    for ch, prog, vol, pan, rev in tema.partes:
        msgs += [(0, 0, mido.Message("control_change", channel=ch, control=c, value=v))
                 for c, v in ((7, vol), (10, pan), (91, rev), (93, 0), (11, 127))]
        msgs.append((0, 0, mido.Message("program_change", channel=ch, program=prog)))
    notas = []
    for b, d, ch, n, v, j in eventos:
        on = max(0, int(round(b * PPQ + j * tick_ms)))
        off = max(on + 10, int(round((b + d) * PPQ + j * tick_ms)))
        notas.append([on, off, ch, n, v])
    notas.sort(key=lambda x: (x[2], x[3], x[0]))
    for x, y in zip(notas, notas[1:]):  # misma nota superpuesta en el mismo canal
        if x[2] == y[2] and x[3] == y[3] and x[1] > y[0] - 2:
            x[1] = max(x[0] + 5, y[0] - 2)
    for on, off, ch, n, v in notas:
        msgs.append((on, 2, mido.Message("note_on", channel=ch, note=n, velocity=v)))
        msgs.append((off, 1, mido.Message("note_off", channel=ch, note=n, velocity=0)))
    msgs.sort(key=lambda x: (x[0], x[1]))
    mid = mido.MidiFile(ticks_per_beat=PPQ)
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    t = 0
    for tick, _, m in msgs:
        tr.append(m.copy(time=tick - t))
        t = tick
    tr.append(mido.MetaMessage("end_of_track", time=max(0, int(fin_beats * PPQ) - t)))
    mid.save(ruta)
    return tempo / 1e6  # segundos por negra (exacto, el que usa el reproductor)


def fluidsynth(mid, wav):
    subprocess.run(["fluidsynth", "-ni", "-q", "-C", "0", "-R", "1", "-g", "0.5", "-O", "float",
                    "-o", "synth.reverb.room-size=0.55", "-o", "synth.reverb.damp=0.45",
                    "-o", "synth.reverb.width=0.9", "-o", "synth.reverb.level=0.6",
                    "-o", "synth.polyphony=384", "-F", wav, "-r", str(SR), SF2, mid],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def leer(ruta):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", ruta, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).astype(np.float64)


def escribir(ruta, x, seed=0):
    r = np.random.default_rng(seed)
    d = (r.random(x.shape) - r.random(x.shape)) / 32768.0  # dither TPDF
    y = np.clip(np.round((x + d) * 32767), -32768, 32767).astype("<i2")
    import wave
    with wave.open(ruta, "wb") as w:
        w.setnchannels(2), w.setsampwidth(2), w.setframerate(SR)
        w.writeframes(y.tobytes())


def medir_loudnorm(x):
    """Mide con ffmpeg loudnorm (primera pasada). Devuelve (I LUFS, true peak dBTP)."""
    p = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                        "-af", f"loudnorm=I={LUFS_OBJ}:TP={PICO_MAX}:LRA=11:print_format=json", "-f", "null", "-"],
                       input=x.astype(np.float32).tobytes(), capture_output=True)
    j = json.loads(p.stderr.decode()[p.stderr.decode().rindex("{"):])
    return float(j["input_i"]), float(j["input_tp"])


def normalizar(x):
    """Ganancia fija (equivale a loudnorm en modo lineal): no rompe la costura del loop."""
    i, tp = medir_loudnorm(x)
    g = LUFS_OBJ - i
    if tp + g > PICO_MAX - 0.3:  # nunca por encima de -3 dBTP
        g = PICO_MAX - 0.3 - tp
    return x * 10 ** (g / 20)


def render_loop(tema, carpeta):
    nb = tema.N * tema.bpb
    eventos = []
    for k in range(3):
        off = (1 + k * tema.N) * tema.bpb
        for e in tema.ev:
            if k < 2 or e[0] < tema.bpb:
                eventos.append((e[0] + off, *e[1:]))
    mid, wav = os.path.join(carpeta, tema.nombre + ".mid"), os.path.join(carpeta, tema.nombre + "_raw.wav")
    spb = escribir_midi(mid, tema, eventos, (2 + 2 * tema.N) * tema.bpb + 4)
    fluidsynth(mid, wav)
    x = leer(wav)
    s0 = int(round((1 + tema.N) * tema.bpb * spb * SR))
    s1 = int(round((1 + 2 * tema.N) * tema.bpb * spb * SR))
    # El reproductor de FluidSynth programa los eventos por bloques de audio, así que la pasada real
    # dura unas decenas de muestras más o menos que la teórica: se mide con correlación y se corrige.
    n, w = int(0.25 * SR), int(0.01 * SR)
    ref = x[s0 - w:s0 + n].sum(1)
    lag = max(range(-400, 401), key=lambda L: float(np.dot(ref, x[s1 - w + L:s1 + n + L].sum(1))))
    s1 += lag
    seg = x[s0:s1].copy()
    # Crossfade de 60 ms: el final del loop pasa a ser, muestra a muestra, lo que en el render continuo
    # precede al compás 1 (cola de la pasada 1). Así la última muestra empalma exacta con la primera.
    m = int(0.06 * SR)
    f = np.linspace(0, 1, m)[:, None]
    seg[-m:] = seg[-m:] * (1 - f) + x[s0 - m:s0] * f
    return seg, lag


def render_stinger(tema, carpeta, largo, fade):
    eventos = [(e[0] + 0.25, *e[1:]) for e in tema.ev]
    mid, wav = os.path.join(carpeta, tema.nombre + ".mid"), os.path.join(carpeta, tema.nombre + "_raw.wav")
    spb = escribir_midi(mid, tema, eventos, 0.25 + largo / (60 / tema.bpm) + 4)
    fluidsynth(mid, wav)
    x = leer(wav)
    s0 = int(round(0.25 * spb * SR)) - int(0.004 * SR)
    seg = x[s0:s0 + int(largo * SR)].copy()
    n = int(fade * SR)
    seg[-n:] *= (np.cos(np.linspace(0, np.pi / 2, n)) ** 2)[:, None]
    seg[:96] *= np.linspace(0, 1, 96)[:, None]
    return seg


# ---------------------------------------------------------------- temas
def tema_apertura():
    """Re mayor, 112 bpm. Brillante: marimba al frente, nylon rasgueado, glock en la vuelta final."""
    A = ["D", "A/C#", "Bm7", "G", "D/F#", "G", "Em7 A7", "D"]
    A2 = ["D", "A/C#", "Bm7", "Gmaj7", "Em7", "F#m7", "G A", "D"]
    B = ["G", "A", "F#m7", "Bm", "Em7", "A", "Bm7", "Asus4 A7"]
    A3 = ["D", "A/C#", "Bm7", "G", "Em7", "D/F#", "G A7", "D"]
    t = Tema("tema_apertura", 112, 4, "D", "mayor", A + A2 + B + A3, seed=112, swing=0.53)
    mar = t.parte(12, 110, 54, 45)
    glk = t.parte(9, 72, 76, 55)
    gtr = t.parte(24, 92, 84, 35)
    pno = t.parte(0, 70, 58, 45)
    bjo = t.parte(32, 105, 64, 20)
    drm = t.parte(40, 82, 64, 30, drums=True)
    ritmos = [[(0, 1), (1, .5), (1.5, 1), (2.5, .5), (3, 1)], [(0, .5), (.5, .5), (1, 1.5), (3, .5), (3.5, .5)],
              [(0, 1.5), (1.5, .5), (2, 2)], [(0, 2), (2.5, .5), (3, 1)], [(.5, .5), (1, .5), (1.5, 1.5), (3, 1)]]
    mel = t.melodia(mar, "A A+2 B C A A+2 B D E E+2 F G A A+2 B C", ritmos, 64, 86, 84, cadencias="CDG")
    t.doblar(glk, mel, rango(24, 32), 12, 62)
    t.arpegio(glk, 79, 93, 3, 1.0, [2, 1, 0, 1], 48, compases=rango(16, 24), dur=0.9)
    t.rasgueo(gtr, 52, 72, 5, [(0, "D", 1, 1), (1, "D", .8, .5), (1.5, "U", 1, .5), (2.5, "U", 1, .5),
                               (3, "D", .9, .5), (3.5, "U", 1, .5)], 62)
    t.acordes_parte(pno, 55, 74, 3, 44, compases=rango(8, 32), ritmo=[(0, 1.8, 1), (2, 1.8, .85)])
    t.bajo(bjo, 38, 55, [(0, 1.5, "R", 1), (1.5, .5, "5", .7), (2, 1.5, "8", .8), (3.5, .5, "A", .7)], 78)
    groove = [(0, 36, 62), (2, 36, 52), (2.5, 36, 38), (1, 38, 48), (3, 38, 52)] + \
             [(i / 2, 42, 34 if i % 2 else 44) for i in range(8)]
    fill = groove[:-2] + [(3, 38, 50), (3.25, 38, 40), (3.5, 38, 50), (3.75, 38, 58)]
    t.bateria(drm, groove, range(32), relleno=fill)
    t.bateria(drm, [(0, 49, 48)], [0, 16])
    t.bateria(drm, [(1, 54, 34), (3, 54, 38)], range(16, 32))
    return t


def tema_construccion():
    """Sol mayor, 120 bpm. Obra en marcha: pizzicato en corcheas, marimba en semicorcheas, xilofón."""
    A = ["G", "C/G", "D/F#", "Em", "C", "G/B", "Am7", "D7"]
    A2 = ["G", "C/G", "D/F#", "Em", "C", "D", "G/B C", "D"]
    B = ["Em", "C", "G", "D", "Em", "C", "Am7", "D"]
    A3 = ["G", "C", "Am7", "D/F#", "Em", "C", "Am7 D7", "G"]
    t = Tema("tema_construccion", 120, 4, "G", "mayor", A + A2 + B + A3, seed=120, swing=0.5)
    piz = t.parte(45, 100, 44, 30)
    mar = t.parte(12, 88, 86, 35)
    xil = t.parte(13, 92, 64, 45)
    cla = t.parte(71, 70, 30, 45)
    bjo = t.parte(33, 100, 64, 15)
    drm = t.parte(40, 80, 64, 25, drums=True)
    t.arpegio(piz, 48, 67, 3, 0.5, [0, 2, 1, 2, 0, 2, 1, 2], 70, dur=0.45, acentos=[1.2, .8, 1, .8])
    t.arpegio(mar, 62, 79, 4, 0.25, [0, 1, 2, 3, 2, 1, 2, 3, 4, 3, 2, 1, 2, 1, 0, 1], 52,
              compases=rango(8, 32), dur=0.9, acentos=[1.25, .8, 1, .8])
    ritmos = [[(0, .5), (.5, .5), (1, .5), (1.5, .5), (2, 1), (3, .5), (3.5, .5)],
              [(0, .25), (.25, .25), (.5, .5), (1, 1), (2, .5), (2.5, .5), (3, 1)],
              [(0, 1), (1, .5), (1.5, .5), (2, 2)], [(0, .5), (.5, 1), (1.5, .5), (2, .5), (2.5, 1.5)]]
    t.melodia(xil, "A A+2 B C - - - - D D-2 E C A A+2 B C", ritmos, 67, 88, 80, cadencias="C")
    t.acordes_parte(cla, 55, 70, 2, 52, compases=rango(16, 24), legato=0.95)
    t.bajo(bjo, 36, 52, [(0, .5, "R", 1), (.5, .5, "R", .6), (1, .5, "8", .8), (1.5, .5, "R", .6),
                         (2, .5, "5", .9), (2.5, .5, "R", .6), (3, .5, "8", .8), (3.5, .5, "A", .7)], 74)
    groove = [(i / 4, 70, 36 + (10 if i % 4 == 0 else 0) + (4 if i % 2 == 0 else 0)) for i in range(16)] + \
             [(0, 36, 60), (2.5, 36, 46), (1, 38, 46), (3, 38, 50)]
    fill = groove + [(3.5, 76, 46), (3.75, 77, 52)]
    t.bateria(drm, [g for g in groove if g[1] == 70], range(0, 8))
    t.bateria(drm, groove, range(8, 32), relleno=fill)
    return t


def tema_verano():
    """Fa mayor, 104 bpm con swing. Temporada alta: nylon tipo ukelele, marimba, flauta dulce."""
    A = ["F", "Dm7", "Gm7", "C7", "F", "Am7", "Bb", "C7"]
    A2 = ["F", "Dm7", "Gm7", "C7", "Am7", "Dm7", "Gm7 C7", "F"]
    B = ["Bb", "C", "Am7", "Dm7", "Bb", "C", "Gm7", "C7sus4 C7"]
    A3 = ["F", "Dm7", "Gm7", "C7", "F", "A7", "Bb C7", "F"]
    t = Tema("tema_verano", 104, 4, "F", "mayor", A + A2 + B + A3, seed=104, swing=0.62)
    uke = t.parte(24, 100, 40, 30)
    mar = t.parte(12, 110, 74, 40)
    rec = t.parte(74, 74, 56, 50)
    vib = t.parte(11, 62, 88, 50)
    bjo = t.parte(32, 108, 64, 15)
    drm = t.parte(40, 78, 64, 30, drums=True)
    t.rasgueo(uke, 60, 77, 4, [(0, "D", 1, .9), (1, "D", .85, .5), (1.5, "U", 1, .5), (2.5, "U", 1, .5),
                               (3, "D", .9, .5), (3.5, "U", 1, .5)], 66)
    ritmos = [[(0, .5), (.5, 1), (1.5, .5), (2, 1), (3, .5), (3.5, .5)], [(0, 1.5), (1.5, 1), (2.5, 1.5)],
              [(.5, .5), (1, .5), (1.5, 1), (2.5, .5), (3, 1)], [(0, 1), (1, .5), (1.5, .5), (2, .5), (2.5, 1.5)]]
    t.melodia(mar, "A A+2 B C A A+3 B C - - - - A A+2 B C", ritmos, 65, 86, 86, cadencias="C")
    t.melodia(rec, "D D-2 E F", [[(0, 2), (2, 2)], [(0, 1.5), (1.5, .5), (2, 2)], [(0, 3), (3, 1)]],
              67, 84, 70, cadencias="F", compas0=16)
    t.arpegio(vib, 72, 86, 3, 2.0, [0, 1], 40, compases=rango(16, 24), dur=1.0)
    t.bajo(bjo, 36, 53, [(0, 1, "R", 1), (1, .5, "5", .6), (1.5, .5, "R", .7), (2, 1, "5", .9),
                         (3, .5, "8", .7), (3.5, .5, "A", .7)], 78)
    groove = [(0, 36, 56), (2.5, 36, 40), (1, 38, 46), (3, 38, 50)] + \
             [(i / 2, 42, 30 if i % 2 else 40) for i in range(8)] + [(1.5, 75, 34)]
    t.bateria(drm, groove, range(32), relleno=groove + [(3.5, 39, 40)])
    return t


def tema_tension():
    """Mi menor, 90 bpm. Costo escondido: pulso grave de cuerdas, piano ralo, celesta suelta."""
    A = ["Em", "Em", "C", "C", "Am", "Am", "B7", "B7"]
    B = ["Em", "Em/D", "Cmaj7", "Am6", "Am", "F#m7b5", "B7sus4", "B7"]
    C = ["C", "C", "Am", "Am", "F#m7b5", "B7", "Em", "Em"]
    t = Tema("tema_tension", 90, 4, "E", "menor", A + B + C, seed=90, swing=0.5)
    cue = t.parte(48, 96, 54, 40)
    cb = t.parte(43, 90, 74, 30)
    pno = t.parte(0, 90, 64, 50)
    cel = t.parte(8, 78, 84, 70)
    pad = t.parte(49, 66, 64, 70)
    tim = t.parte(47, 80, 64, 40)
    drm = t.parte(40, 70, 64, 20, drums=True)
    t.arpegio(cue, 40, 55, 2, 0.5, [0, 0, 1, 0, 0, 1, 0, 1], 62, dur=0.4, acentos=[1.2, .7, .9, .7])
    t.bajo(cb, 28, 43, [(0, 3.6, "R", 1)], 60, compases=rango(8, 24))
    t.bajo(pno, 28, 43, [(0, 3.6, "R", .9)], 66)
    t.bajo(pno, 40, 55, [(0, 3.6, "R", .8), (2.5, 1, "5", .5)], 50)
    t.melodia(cel, "- - A B A+3 C - - B A C D", [[(0, 2), (2, 2)], [(0, 3)], [(1, 1), (2, 2)], [(0, 1), (2, 2)]],
              71, 88, 58, cadencias="CD")
    t.acordes_parte(pad, 52, 71, 3, 42, compases=rango(8, 24))
    for c in (0, 8, 16, 22):
        a = t.acorde_en(c * 4)
        t.add(c * 4, 2, tim, min((q for q in range(38, 51) if q % 12 == a.raiz)), 58)
    t.bateria(drm, [(0, 36, 50), (0.5, 36, 34)], range(8, 24))
    return t


def tema_invierno():
    """Mi bemol mayor, 76 bpm, 3/4. Temporada baja: celesta, piano en vals lento, cuerdas suaves."""
    A = ["Eb", "Bb/D", "Cm7", "Ab", "Eb/G", "Fm7", "Bb7sus4", "Bb7"]
    A2 = ["Eb", "Bb/D", "Cm7", "Gm7", "Abmaj7", "Fm7", "Bb7", "Eb"]
    B = ["Abmaj7", "Bb", "Gm7", "Cm7", "Fm7", "Abm6", "Eb/Bb", "Bb7"]
    A3 = ["Eb", "Bb/D", "Cm7", "Ab", "Eb/G", "Abm6", "Fm7 Bb7", "Eb"]
    t = Tema("tema_invierno", 76, 3, "Eb", "mayor", A + A2 + B + A3, seed=76, swing=0.5)
    cel = t.parte(8, 108, 70, 65)
    pno = t.parte(0, 92, 58, 60)
    pad = t.parte(49, 70, 64, 75)
    cel2 = t.parte(10, 60, 90, 70)
    vc = t.parte(42, 72, 50, 55)
    ritmos = [[(0, 1), (1, 1), (2, 1)], [(0, 2), (2, 1)], [(0, 1.5), (1.5, .5), (2, 1)], [(0, 3)]]
    mel = t.melodia(cel, "A A+2 B C A A+2 B D E E+2 F D A A+2 B D", ritmos, 67, 87, 78, cadencias="CD")
    t.doblar(cel2, mel, rango(24, 32), 12, 46)
    t.bajo(pno, 36, 51, [(0, 2.9, "R", 1)], 64)
    t.arpegio(pno, 55, 72, 3, 0.5, [None, 0, 1, 2, 1, 0], 44, dur=1.6, acentos=[1, 1, .9, 1, .85, .9])
    t.acordes_parte(pad, 51, 70, 3, 38, compases=rango(8, 32))
    t.bajo(vc, 43, 58, [(0, 3, "R", 1)], 46, compases=rango(16, 24))
    return t


def tema_cierre():
    """Si bemol mayor, 96 bpm. Balance del año: piano, nylon punteado, cuerdas cálidas, glock al final."""
    A = ["Bb", "F/A", "Gm7", "Ebmaj7", "Bb/D", "Eb", "Cm7", "F"]
    A2 = ["Bb", "F/A", "Gm7", "Ebmaj7", "Eb", "Ebm6", "Bb/F F7", "Bb"]
    B = ["Ebmaj7", "F", "Dm7", "Gm7", "Cm7", "F", "Bbmaj7", "Bb7"]
    B2 = ["Ebmaj7", "Ebm6", "Dm7", "Gm7", "Cm7", "F7sus4", "F7", "Bb"]
    t = Tema("tema_cierre", 96, 4, "Bb", "mayor", A + A2 + B + B2, seed=96, swing=0.55)
    pno = t.parte(0, 104, 60, 55)
    gtr = t.parte(24, 90, 82, 40)
    cue = t.parte(48, 70, 64, 65)
    glk = t.parte(9, 62, 74, 60)
    bjo = t.parte(32, 100, 64, 20)
    drm = t.parte(40, 70, 64, 35, drums=True)
    ritmos = [[(0, 1), (1, 1), (2, 1.5), (3.5, .5)], [(0, 2), (2, 1), (3, 1)], [(0, .5), (.5, 1.5), (2, 2)],
              [(0, 3), (3, 1)], [(1, 1), (2, 1), (3, 1)]]
    mel = t.melodia(pno, "A A+2 B C A A+2 B D E E+2 F D E E+2 F D", ritmos, 65, 84, 76, cadencias="CD")
    t.doblar(glk, mel, rango(24, 32), 12, 52)
    t.acordes_parte(pno, 50, 64, 3, 40, ritmo=[(0, 1.9, 1), (2, 1.9, .8)])
    t.arpegio(gtr, 50, 69, 4, 0.5, [-1, 1, 2, 3, -1, 2, 1, 3], 50, dur=1.6, acentos=[1.2, .8, 1, .8])
    t.acordes_parte(cue, 53, 72, 3, 40, compases=rango(8, 32))
    t.bajo(bjo, 34, 50, [(0, 1.9, "R", 1), (2, 1.4, "5", .75), (3.5, .5, "A", .6)], 70, compases=rango(8, 32))
    groove = [(0, 36, 42), (1, 38, 30), (3, 38, 34), (0, 40, 28), (2, 40, 24)] + \
             [(i / 2, 42, 22 if i % 2 else 28) for i in range(8)]
    t.bateria(drm, groove, range(8, 32))
    return t


def stinger_nivel():
    t = Tema("stinger_nivel", 120, 4, "D", "mayor", ["D"], seed=7)
    glk, mar, vib, drm = t.parte(9, 100, 70, 60), t.parte(12, 110, 54, 45), t.parte(11, 80, 64, 70), \
        t.parte(0, 70, 64, 50, drums=True)
    asc = [62, 66, 69, 74, 78, 81]
    for i, p in enumerate(asc):
        t.add(i * 0.11, 0.3, mar, p, 70 + 4 * i, jit=False)
        t.add(i * 0.11, 0.3, glk, p + 12, 60 + 5 * i, jit=False)
    fin = len(asc) * 0.11 + 0.04
    for p in (86, 90, 93):
        t.add(fin, 1.6, glk, p, 92, jit=False)
    for p in (62, 66, 69, 74):
        t.add(fin, 1.6, mar, p, 84, jit=False)
        t.add(fin, 1.6, vib, p + 12, 70, jit=False)
    t.add(fin, 1.0, drm, 81, 60, jit=False)
    return t


def stinger_costo():
    t = Tema("stinger_costo", 120, 4, "E", "menor", ["Em"], seed=8)
    mar, piz, fag = t.parte(12, 105, 70, 35), t.parte(45, 100, 50, 35), t.parte(70, 90, 64, 45)
    pno, trm, tim = t.parte(0, 100, 60, 55), t.parte(44, 80, 64, 60), t.parte(47, 95, 64, 50)
    for on, p in ((0.0, 71), (0.5, 67)):  # "uh-oh": tercera menor descendente
        t.add(on, 0.42, mar, p, 92, jit=False)
        t.add(on, 0.42, piz, p - 12, 84, jit=False)
        t.add(on, 0.45, fag, p - 24, 78, jit=False)
    for p in (28, 40, 47, 55):
        t.add(1.1, 2.0, pno, p, 88, jit=False)
    for p in (52, 55, 58):
        t.add(1.1, 1.8, trm, p, 52, jit=False)
    t.add(1.1, 1.5, tim, 40, 90, jit=False)
    return t


TEMAS = {f.__name__: f for f in (tema_apertura, tema_construccion, tema_verano, tema_tension,
                                 tema_invierno, tema_cierre)}
STINGERS = {"stinger_nivel": (stinger_nivel, 1.2, 0.35), "stinger_costo": (stinger_costo, 1.5, 0.45)}


# ---------------------------------------------------------------- control de calidad
def ebur128(ruta):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", ruta, "-af", "ebur128=peak=true",
                        "-f", "null", "-"], capture_output=True).stderr.decode()
    resumen = e[e.rindex("Summary:"):]
    i = float(re.search(r"I:\s+(-?[\d.]+|-inf) LUFS", resumen).group(1))
    tp = float(re.search(r"Peak:\s+(-?[\d.]+|-inf) dBFS", resumen).group(1))
    return i, tp


def db(v):
    return 20 * math.log10(max(v, 1e-12))


def control(ruta, compas=None):
    """Duración, pico, LUFS integrados. Si es loop (compas = segundos por compás), revisa la costura:
    RMS de los últimos/primeros 20 ms, salto de muestra en el empalme, y que el cambio de nivel en la
    costura no sea mayor que el de cualquier otro inicio de compás del mismo tema (ahí también entra
    un ataque)."""
    x = leer(ruta)
    i, tp = ebur128(ruta)
    linea = f"{os.path.relpath(ruta, os.path.dirname(AQUI)):30s} {len(x) / SR:6.2f} s  pico {db(np.abs(x).max()):5.1f} dBFS" \
            f"  TP {tp:5.1f}  " + (f"{i:6.1f} LUFS" if i > -69 else "  (muy corto para LUFS)")
    if not compas:
        print(linea)
        return True
    n = int(0.02 * SR)
    rms = lambda y: db(np.sqrt((y ** 2).mean()))
    rf, ri = rms(x[-n:]), rms(x[:n])
    pasos = []
    for k in range(1, int(len(x) / SR / compas)):
        c = int(round(k * compas * SR))
        pasos.append(rms(x[c:c + n]) - rms(x[c - n:c]))
    salto = np.abs(x[0] - x[-1]).max()
    tipico = np.percentile(np.abs(np.diff(x, axis=0)), 99.9)
    ok = (ri - rf) <= max(pasos) + 1.5 and salto <= tipico
    linea += f"\n{'':30s} costura: RMS fin {rf:5.1f} / ini {ri:5.1f} dB (máx. en otros compases {max(pasos):+.1f})," \
             f" salto {salto:.4f} (p99.9 {tipico:.4f}) {'OK' if ok else 'REVISAR'}"
    print(linea)
    return ok


# ---------------------------------------------------------------- demo
def demo():
    sfx_necesarios = ["ka_ching", "drain", "pop", "golpe_grave", "impresora"]
    if not all(os.path.exists(os.path.join(SFX, s + ".wav")) for s in sfx_necesarios):
        subprocess.run([sys.executable, os.path.join(SFX, "hacer_sfx.py")], check=True)
    L = lambda n: leer(os.path.join(AQUI, n + ".wav"))
    S = lambda n: leer(os.path.join(SFX, n + ".wav")) * 10 ** (-9 / 20)
    mez = np.zeros((40 * SR, 2))

    def poner(x, t, largo=None, fin=0.4, ini=0.0):
        a = int(t * SR)
        x = x[: int(largo * SR)].copy() if largo else x.copy()
        x = x[: len(mez) - a]
        if ini:
            n = int(ini * SR)
            x[:n] *= np.linspace(0, 1, n)[:, None]
        if fin:
            n = int(fin * SR)
            x[-n:] *= np.linspace(1, 0, n)[:, None]
        mez[a:a + len(x)] += x

    poner(L("tema_apertura"), 0.0, 9.6, fin=0.5)
    poner(S("ka_ching"), 4.2, fin=0)
    poner(S("ka_ching"), 7.0, fin=0)
    poner(L("stinger_nivel"), 9.2, fin=0)
    poner(L("tema_construccion"), 10.2, 11.8, fin=0.6, ini=0.05)
    for t in (12.0, 13.0, 14.0):
        poner(S("pop"), t, fin=0)
    poner(S("ka_ching"), 16.5, fin=0)
    poner(S("impresora"), 18.6, fin=0)
    poner(L("stinger_costo"), 21.8, fin=0)
    poner(S("golpe_grave"), 22.9, fin=0)
    poner(L("tema_tension"), 23.0, 17.0, fin=2.0, ini=0.3)
    poner(S("drain"), 25.0, fin=0)
    poner(S("drain"), 31.5, fin=0)
    pico = np.abs(mez).max()
    if db(pico) > PICO_MAX:
        mez *= 10 ** ((PICO_MAX - 0.3 - db(pico)) / 20)
    escribir(os.path.join(AQUI, "demo_mezcla.wav"), mez, seed=40)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    solo_demo = "--demo" in sys.argv
    nombres = [] if solo_demo else (args or list(TEMAS) + list(STINGERS))
    with tempfile.TemporaryDirectory() as tmp:
        for n in nombres:
            if n in TEMAS:
                t = TEMAS[n]()
                seg, lag = render_loop(t, tmp)
                seg = normalizar(seg)
            else:
                f, largo, fade = STINGERS[n]
                seg = normalizar(render_stinger(f(), tmp, largo, fade))
            escribir(os.path.join(AQUI, n + ".wav"), seg, seed=len(n))
    if not args or solo_demo:
        demo()
    print("\ncontrol de calidad (objetivo música -20 LUFS, pico <= -3 dBFS)")
    malos = 0
    for n in list(TEMAS) + list(STINGERS):
        r = os.path.join(AQUI, n + ".wav")
        if os.path.exists(r):
            malos += not control(r, compas=TEMAS[n]().bpb * 60.0 / TEMAS[n]().bpm if n in TEMAS else None)
    if os.path.exists(os.path.join(AQUI, "demo_mezcla.wav")):
        control(os.path.join(AQUI, "demo_mezcla.wav"))
    if os.path.isdir(SFX):
        for f in sorted(os.listdir(SFX)):
            if f.endswith(".wav"):
                control(os.path.join(SFX, f))
    sys.exit(1 if malos else 0)


if __name__ == "__main__":
    main()

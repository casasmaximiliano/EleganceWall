"""Shorts verticales planificados (tanda 3): guiones de episodios/eps_cortos.py con el motor de los capítulos. 1080x1920, 60 fps.
Uso: python3 corto.py N VOCES CACHE tiempos | hoja HOJA.jpg [t1,t2,…] | render SALIDA.mp4
Ritmo: 0,12 s entre frases (0,45 en los capítulos), sin cierre. La palabra gigante va arriba del centro: abajo la tapan los botones."""
import os, sys, wave, subprocess
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "episodios"))
import programa as PG  # noqa: E402
import eps_cortos as X  # noqa: E402
E, RT, R = PG.E, PG.RT, PG.R
W, H, FPS, SR = 1080, 1920, 60, PG.SR
PAUSA, COLA = 0.12, 0.25
COL = dict(oro=(255, 205, 40), rojo=(255, 70, 60), verde=(90, 215, 90), celeste=(70, 190, 255), rosa=(255, 120, 190))
for n_, c_ in X.CORTOS.items():
    for i_, st_ in c_["st"].items():
        PG.STAGE[(n_, i_)] = st_
    RT.MUSICA[n_] = dict(base="juego", accion="juego_accion")


def armar(n, vdir, cache):
    R.set_lang("es")
    c = X.CORTOS[n]
    segs = [PG.scene_seg(sc, (n, i)) for i, sc in enumerate(c["s"])]
    ev, tt = [], 0.0
    if c.get("cancion", {}).get("corte"):
        return con_corte(c, segs, vdir, cache)
    if c.get("cancion"):
        return cantado(c, segs, vdir, cache)
    for si, sg in enumerate(segs):
        sg["t0"] = tt
        sg["sin_entrada"] = True
        for sp, tx in sg["lines"]:
            if sp == "ALL":
                a = R.chorus(tx, vdir, cache)
            elif sp.startswith("G:"):
                a = R.tts(R.GUESTS.get(sp[2:], (None, "GM"))[1], tx, vdir, cache)
            else:
                a = R.tts(sp, tx, vdir, cache)
            ev.append(dict(t=tt, a=a, sp=sp, text=tx, seg=si))
            tt += len(a) / SR + PAUSA
        tt += COLA
        sg["t1"] = tt
    return segs, ev, tt


def pista(c):
    """Audio de la canción desde «desde», con un silencio real en cada «¡quieto!» (t: tiempo de la canción → del short)."""
    import cancion as K
    plan, song, al = K.load_song(c["id"])
    out, ini, sil = [], c["desde"], []
    suma = 0.0
    for t, d in c["pausas"]:
        x = song[int(ini * SR):int(t * SR)].copy()
        x[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))
        out += [x, np.zeros(int(d * SR), np.float32)]
        sil.append((t, d))
        ini = t
    def tt(t):
        return t - c["desde"] + sum(d for x, d in sil if t > x)
    return np.concatenate(out), K.line_times(plan, al), tt


def cantado(c, segs, vdir, cache):
    """Un renglón de la canción por escena; en las pausas todos quedan congelados. Al final, una frase hablada."""
    cc = c["cancion"]
    bed, lt, f = pista(cc)
    ev = []
    for i, sg in enumerate(segs):
        ws = [(f(a), f(b)) for a, b in lt[i]]
        sg["t0"] = 0.0 if i == 0 else ws[0][0] - 0.06
        sg["sin_entrada"] = True
        if i:
            segs[i - 1]["t1"] = sg["t0"]
        ev.append(dict(t=ws[0][0], a=bed[int(ws[0][0] * SR):int(ws[-1][1] * SR)], sp="ALL", text=sg["lines"][0][1], seg=i, mute=True, words=ws))
    tt = len(bed) / SR
    for sp, tx in segs[-1]["lines"][1:]:
        a = R.tts(sp, tx, vdir, cache)
        ev.append(dict(t=tt, a=a, sp=sp, text=tx, seg=len(segs) - 1))
        tt += len(a) / SR + PAUSA
    segs[-1]["t1"] = tt + COLA
    c["_bed"] = bed
    c["_quieto"] = [(f(t) + 0.0, f(t) + d) for t, d in cc["pausas"]]
    return segs, ev, tt + COLA


def con_corte(c, segs, vdir, cache):
    """Canción con un pedazo sacado (mal cantado) y dicho por los personajes. «mapa»: por escena, una entrada por frase:
    (renglón, palabra_desde, palabra_hasta) = cantada; None = hablada. «corte» = (hasta, sigue_en), en segundos de la canción."""
    import cancion as K
    cc = c["cancion"]
    plan, song, al = K.load_song(cc["id"])
    lt, (t1, t2) = K.line_times(plan, al), cc["corte"]
    ev, hab = [], cc.get("aire", 0.1)
    t0 = t1 - cc["desde"] + cc.get("aire", 0.1)
    for i, (sg, mp) in enumerate(zip(segs, cc["mapa"])):
        for (sp, tx), m in zip(sg["lines"], mp):
            if m is None:
                a = R.tts(sp, tx, vdir, cache)
                ev.append(dict(t=t0 + hab - cc.get("aire", 0.1), a=a, sp=sp, text=tx, seg=i))
                hab += len(a) / SR + PAUSA
            else:
                ev.append(dict(m=m, sp=sp, text=tx, seg=i, mute=True))
    f = lambda t: t - cc["desde"] if t <= t1 else t - t2 + t1 - cc["desde"] + hab  # noqa: E731
    x = song[int(cc["desde"] * SR):int(t1 * SR)].copy()
    x[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))
    y = song[int(t2 * SR):int(cc.get("fin", len(song) / SR) * SR)].copy()
    y[:int(0.02 * SR)] *= np.linspace(0, 1, int(0.02 * SR))
    bed = np.concatenate([x, np.zeros(int(hab * SR), np.float32), y])
    for e in ev:
        if "m" in e:
            r, a, b = e.pop("m")
            ws = [(f(p), f(q)) for p, q in lt[r][a:b]]
            e.update(t=ws[0][0], a=bed[int(ws[0][0] * SR):int(ws[-1][1] * SR)], words=ws)
    for i, sg in enumerate(segs):
        sg["t0"] = 0.0 if i == 0 else min(e["t"] for e in ev if e["seg"] == i) - 0.06
        sg["sin_entrada"] = True
        if i:
            segs[i - 1]["t1"] = sg["t0"]
    tot = len(bed) / SR
    segs[-1]["t1"] = tot
    c["_bed"], c["_quieto"] = bed, []
    return segs, ev, tot


def _letra(im, texto, col, k, y=0.115):
    """Palabra gigante con borde blanco y sombra; k = segundos desde que aparece (entra con rebote)."""
    e = min(1.0, k / 0.12)
    e = e * (1 + 0.18 * max(0.0, 1 - abs(k - 0.14) / 0.1))
    tam = 170
    while E.font(E.F700, tam).getlength(texto) > W * 0.84 and tam > 60:
        tam -= 6
    e = min(e, max(1.0, (W * 0.97 - 40) / max(1.0, E.font(E.F700, tam).getlength(texto))))  # el rebote nunca toca los bordes
    f = E.font(E.F700, max(8, int(tam * max(0.05, e))))
    d = ImageDraw.Draw(im)
    c = (W // 2, int(H * y))
    d.text((c[0] + 5, c[1] + 11), texto, font=f, anchor="mm", fill=(25, 25, 50), stroke_width=18, stroke_fill=(25, 25, 50))
    d.text(c, texto, font=f, anchor="mm", fill=COL[col], stroke_width=15, stroke_fill=(255, 255, 255))


class Corto:
    def __init__(self, n, vdir, cache):
        self.segs, self.ev, self.total = armar(n, vdir, cache)
        self.nf = int(self.total * FPS)
        ep = dict(E.EPISODES[3])
        self.P = E.Painter(W, H, ep, "es", self.segs, self.ev, self.nf + 1, False)
        self.P.corte_seco = E.MW.CORTE_SECO = True
        self.luz = RT.Luz(self.segs, self.ev, W, H)
        self.quieto = X.CORTOS[n].get("_quieto", [])
        self.tx, self.y = [], X.CORTOS[n].get("y", 0.115)
        for fr, t, col in X.CORTOS[n]["texto"]:
            e = self.ev[fr]
            a, b = e["t"], e["t"] + len(e["a"]) / SR
            if col == "cuenta":      # un número por vez, repartidos en la frase
                ns = t.split()
                p = (b - a) / len(ns)
                self.tx += [(a + p * i, a + p * (i + 1), x, "oro") for i, x in enumerate(ns)]
            else:
                fin = max([b, a + 0.9] + [y for x, y in self.quieto if abs(x - b) < 0.6])
                self.tx.append((a, fin, t, col))

    def cuadro(self, fi):
        t = fi / FPS
        for a, b in self.quieto:
            if a <= t < b:          # «¡quieto!»: todos congelados
                fi = int(a * FPS)
        im = self.luz.aplicar(self.P.frame(fi, None), t).convert("RGB")
        for a, b, x, col in self.tx:
            if a <= t < b:
                _letra(im, x, col, t - a, self.y)
        return im


def _parte(a):
    n, vd, ca, i, j, ruta = a
    c = Corto(n, vd, ca)
    pr = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", ruta], stdin=subprocess.PIPE)
    for fi in range(max(0, i - 3 * FPS), min(j, c.nf)):
        im = c.cuadro(fi)
        if fi >= i:
            pr.stdin.write(im.tobytes())
    pr.stdin.close()
    return pr.wait()


def _uno(a):
    n, vd, ca, ts = a
    c = Corto(n, vd, ca)
    out = []
    for t in ts:
        fi = int(t * FPS)
        for k in range(max(0, fi - 8), fi):
            c.P.frame(k, None)
        out.append((t, c.cuadro(fi).resize((360, 640), Image.LANCZOS)))
    return out


def main():
    n, vd, ca, cmd = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
    os.makedirs(ca, exist_ok=True)
    if cmd == "tiempos":
        _, ev, tot = armar(n, vd, ca)
        print(n, X.CORTOS[n]["id"], round(tot, 1), "s |", " ".join(f"{e['t']:.1f}" for e in ev))
    elif cmd == "hoja":
        _, ev, tot = armar(n, vd, ca)
        ts = [float(x) for x in sys.argv[6].split(",")] if len(sys.argv) > 6 else [min(tot - 0.1, e["t"] + len(e["a"]) / SR * 0.6) for e in ev]
        with Pool(3) as p:
            r = sorted((x for l in p.map(_uno, [(n, vd, ca, ts[i::3]) for i in range(3)]) for x in l), key=lambda q: q[0])
        cols = 6
        hj = Image.new("RGB", (cols * 364, -(-len(r) // cols) * 664), (20, 20, 20))
        for i, (t, im) in enumerate(r):
            x, y = i % cols * 364, i // cols * 664
            hj.paste(im, (x, y + 22))
            ImageDraw.Draw(hj).text((x + 6, y + 4), f"{t:.1f} s", fill=(255, 255, 0))
        hj.save(sys.argv[5], quality=88)
    else:
        sal = sys.argv[5]
        segs, ev, tot = armar(n, vd, ca)
        nf = int(tot * FPS)
        cs = [round(nf * i / 4) for i in range(5)]
        ps = [f"{sal[:-4]}_p{i}.mp4" for i in range(4)]
        with Pool(4) as p:
            if any(p.map(_parte, [(n, vd, ca, cs[i], cs[i + 1], ps[i]) for i in range(4)], chunksize=1)):
                raise SystemExit("falló un tramo")
        if X.CORTOS[n].get("_bed") is not None:   # cantado: la canción manda; encima, la frase hablada
            bed = X.CORTOS[n]["_bed"]
            mix = np.zeros(int(nf / FPS * SR) + SR, np.float32)
            mix[:len(bed)] = bed * 0.9
            for e in ev:
                if not e.get("mute"):
                    i = int(e["t"] * SR)
                    mix[i:i + len(e["a"])] += e["a"]
            ref = float(np.sqrt(np.mean(bed ** 2)) + 1e-9)
            for t, nom, vol in RT.plan_sfx(segs, ev):  # efectos (plaf, pum, ronquido…) por encima de la canción
                i = int(t * SR)
                try:
                    x = RT.sfx(nom) * ref * 0.75 * vol * RT.VOL_SFX.get(nom, 1.0)
                except FileNotFoundError:
                    continue
                if 0 <= i < len(mix):
                    mix[i:i + len(x)] += x[:len(mix) - i]
            mix = np.tanh(mix * 1.05) * 0.95
            mix = mix[:int(nf / FPS * SR)]
        else:
            mix = RT.mezclar(n, segs, ev, tot, False)[:int(nf / FPS * SR)]
        wv = sal[:-4] + ".wav"
        with wave.open(wv, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
        ls = sal[:-4] + ".txt"
        open(ls, "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in ps))
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", ls, "-i", wv, "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", sal], check=True)
        for x in ps + [wv, ls]:
            os.remove(x)
        print("LISTO", sal, round(nf / FPS, 1))


if __name__ == "__main__":
    main()

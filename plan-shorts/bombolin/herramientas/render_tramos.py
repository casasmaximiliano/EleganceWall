"""Render en tramos cortos, con poca memoria (28/12: con 4 procesos y 8 tramos largos el sistema mató uno por falta de memoria y la
tanda quedaba colgada). Cada tramo corre en un proceso nuevo; si uno muere, se reintenta; lo ya hecho no se repite.
Uso: BOMBOLIN_RES=1440 python3 render_tramos.py DIA VOCES CACHE CARPETA [TRAMOS=24] [PROCESOS=3] [--solo 0,1,12-23] [--unir]
Si en la carpeta hay tramos largos hechos con «taller.py partes … 8» (…_parteN.mp4), se aprovechan al unir (TRAMOS múltiplo de 8)."""
import glob
import os
import subprocess
import sys
import time

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(B, "episodios"))
a = [x for x in sys.argv[1:] if not x.startswith("--")]
solo = sys.argv[sys.argv.index("--solo") + 1] if "--solo" in sys.argv else None
uno = int(sys.argv[sys.argv.index("--uno") + 1]) if "--uno" in sys.argv else None
if solo:
    a.remove(solo)
if uno is not None:
    a.pop() if a[-1] == str(uno) else None  # el último, no el primero: el tramo 31 del día 31 borraba el número del día
dia, voces, cache, out = int(a[0]), a[1], a[2], a[3]
K, J = int(a[4]) if len(a) > 4 else 24, int(a[5]) if len(a) > 5 else 3
nom = lambda i: os.path.join(out, f"t{i:02d}de{K}.mp4")  # noqa: E731
largo = lambda i: next(iter(glob.glob(os.path.join(out, f"*_parte{i // (K // 8)}.mp4"))), None)  # noqa: E731


def libre():
    """MB libres de verdad: la sesión tiene un tope propio de 14 GB, menor que la memoria de la máquina (16 GB)."""
    m = int(next(x for x in open("/proc/meminfo") if x.startswith("MemAvailable")).split()[1]) / 1024
    try:
        g = next(x for x in open("/proc/self/cgroup") if ":memory:" in x).strip().split(":", 2)[2]
        d = "/sys/fs/cgroup/memory" + g
        st = dict(x.split() for x in open(d + "/memory.stat"))
        m = min(m, (int(st["hierarchical_memory_limit"]) - int(st["total_rss"]) - int(st["total_shmem"])) / 1048576)
    except Exception:
        m -= 2000
    return m


def main():
    if uno is not None:
        import taller as T
        segs, events, total = T._armar(dia, voces, cache)
        nf = int(total * T.FPS) + 1
        W, H = T._res()
        r = T._parte_job((dia, voces, cache, round(nf * uno / K), round(nf * (uno + 1) / K), nom(uno), W, H))
        return r[1] or 0
    os.makedirs(out, exist_ok=True)
    # el sonido entero en un proceso aparte (después libera la memoria). 1/1/2027: se rehace solo si cambió algún tiempo; no arranca con
    # una voz muda (el especial salió con 13 coros mudos) ni mezcla tramos de otra versión del guion
    r = subprocess.run([sys.executable, "-c", f"""
import sys, wave, hashlib, os; sys.path.insert(0, {os.path.join(B, 'episodios')!r})
import numpy as np, taller as T
segs, ev, tot = T._armar({dia}, {voces!r}, {cache!r})
mudas = T.PG.mudas(ev)
if mudas:
    print('VOCES MUDAS, no se renderiza:', mudas, file=sys.stderr); sys.exit(7)
import labios
labios.poner(ev, T.PG.SR, pedir=False)
sin = [(round(e['t'], 1), e['text']) for e in ev if not e.get('words') and not e.get('letras')]
if sin:
    print('AVISO, voces sin tiempos de letras (boca vieja):', sin, file=sys.stderr)
fir = hashlib.md5(repr([(round(e['t'], 3), len(e['a']), e['text']) for e in ev]).encode()).hexdigest()
wav, ft = {os.path.join(out, f'Bombolin_Dia{dia}.wav')!r}, {os.path.join(out, 'tiempos.txt')!r}
vieja = open(ft).read() if os.path.exists(ft) else ''
if vieja and vieja != fir and [f for f in os.listdir({out!r}) if f.startswith('t') and f.endswith('.mp4')]:
    print('Los tramos de la carpeta son de otra versión del guion: usa una carpeta nueva', file=sys.stderr); sys.exit(8)
if vieja != fir or not os.path.exists(wav):
    mix = T.RT.mezclar({dia}, segs, ev, tot, False)
    mix = T.E.mix_audio(segs, ev, tot, False) if mix is None else mix
    w = wave.open(wav, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(T.PG.SR)
    w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    open(ft, 'w').write(fir)"""], stdout=subprocess.DEVNULL)
    if r.returncode:
        return r.returncode
    quiero = [i for p in (solo or f"0-{K - 1}").split(",") for i in range(int(p.split("-")[0]), int(p.split("-")[-1]) + 1)]
    cola, corre, fallos = [i for i in quiero if not os.path.exists(nom(i)) and not largo(i)], {}, {}
    ult, fin, dura = 0, float(os.environ.get("BOMBOLIN_FIN", 0)), 25 * 60  # BOMBOLIN_FIN (hora en segundos): no empieza un tramo que no llegaría a terminar antes
    while cola or corre:
        if fin and cola and time.time() + dura * 1.1 > fin:
            print(f"PAUSA: quedan {len(cola)} tramos para la próxima tanda", flush=True)
            cola = []
        # cada proceso crece hasta unos 2,8 GB con su ffmpeg: solo arranca otro si hay lugar, y con 90 s de diferencia para verlo crecer
        if cola and len(corre) < J and libre() > 3300 and time.time() - ult > 90:
            ult = time.time()
            i = cola.pop(0)
            corre[i] = (subprocess.Popen([sys.executable, __file__, *map(str, (dia, voces, cache, out, K, J)), "--uno", str(i)], stdout=subprocess.DEVNULL, stderr=open(nom(i) + ".log", "w")), time.time())
        time.sleep(2)
        for i, (p, t0) in list(corre.items()):
            if p.poll() is not None:
                del corre[i]
                dura = max(time.time() - t0, 300)
                ok = p.returncode == 0 and os.path.exists(nom(i))
                print(f"{time.strftime('%H:%M')} tramo {i} {'listo' if ok else f'FALLÓ ({p.returncode})'} en {(time.time() - t0) / 60:.0f} min; faltan {len(cola) + len(corre)}", flush=True)
                if not ok:
                    fallos[i] = fallos.get(i, 0) + 1
                    if fallos[i] < 3:
                        cola.append(i)
    if "--unir" in sys.argv:
        ruta, i = [], 0
        while i < K:
            v = largo(i) if i % (K // 8) == 0 and not os.path.exists(nom(i)) else None
            ruta.append(v or nom(i))
            i += K // 8 if v else 1
        falta = [r for r in ruta if not os.path.exists(r)]
        if falta:
            print("FALTAN", falta)
            return 1
        lista, wav = os.path.join(out, "lista.txt"), glob.glob(os.path.join(out, "*.wav"))[0]
        open(lista, "w").write("".join(f"file '{r}'\n" for r in ruta))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                        "-shortest", "-movflags", "+faststart", wav[:-4] + ".mp4"], check=True)
        print("LISTO", wav[:-4] + ".mp4")
    return 1 if any(n >= 3 for n in fallos.values()) else 0


if __name__ == "__main__":
    sys.exit(main())

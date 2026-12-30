"""Cuenta los efectos de un capítulo antes de renderizar (sin gastar voces). Uso (con env_motor.sh):
  python3 herramientas/revisar_sonidos.py DIA VOCES CACHE [mezcla.wav]
Metas: ningún hueco de más de 20 s sin un efecto (sin contar pasos ni cambios de escena), ningún archivo más de 12 veces (salvo pasos), nada que falte."""
import collections, contextlib, io, os, sys
os.environ.setdefault("BOMBOLIN_SOLO_CACHE", "1")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "episodios"))
import retencion as R
import taller as T
d = int(sys.argv[1])
with contextlib.redirect_stdout(io.StringIO()):  # los avisos de cámara son de auditoria.py
    segs, ev, tot = T._armar(d, sys.argv[2], sys.argv[3])
    p = R.plan_sfx(segs, ev, d)
c = collections.Counter(n for _, n, _ in p)
paso = lambda n: n.startswith(("paso_", "whoosh", "baston"))
q = [0.0] + [t for t, n, _ in p if not paso(n)] + [tot]
print(f"Día {d}: {tot / 60:.1f} min; {len(p)} efectos; {sum(1 for _, n, _ in p if not paso(n)) / tot * 60:.1f} por minuto sin pasos ni cambios de escena; {sum(c[n] for n in c if n.startswith('paso_'))} pisadas")
print(dict(c.most_common()))
mal = 0
for a, b in zip(q, q[1:]):
    if b - a > 20:
        mal += 1; print(f"HUECO de {b - a:.0f} s: {int(a // 60)}:{int(a % 60):02d} a {int(b // 60)}:{int(b % 60):02d}")
for n, k in c.items():
    if k > 12 and not paso(n):
        mal += 1; print(f"REPETIDO {k} veces: {n}")
    if not os.path.exists(os.path.join(R.SFX_DIR, n + ".wav")):
        mal += 1; print("NO EXISTE:", n)
print("BIEN" if not mal else f"{mal} para mirar")
if len(sys.argv) > 4:
    import wave
    with contextlib.redirect_stdout(io.StringIO()):
        x = R.mezclar(d, segs, ev, tot)
    with wave.open(sys.argv[4], "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(R.SR); w.writeframes((x * 32767).astype("<i2").tobytes())

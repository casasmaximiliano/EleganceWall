"""Controles de antes del render en un solo comando y con salida corta.

Uso (desde cualquier carpeta):
  python3 herramientas/revisar.py DIA [--solo-guion] [--max 25] [--log ARCHIVO]

- Sin opciones corre episodios/auditoria.py, que ya incluye acciones, objetos y choques (no hace falta
  correr los cuatro por separado). Bloquea ElevenLabs: nunca gasta voces.
- --solo-guion corre solo revisar_acciones.py (rápido, sin voces; sirve mientras se escribe el guion).
Muestra cuántos avisos hay de cada tipo y los primeros --max; la lista completa queda en --log.
Termina con 0 si no hay avisos, 1 si los hay y 2 si el control no se pudo correr."""
import argparse
import collections
import os
import re
import subprocess
import sys

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TIPOS = ("ACCION", "OBJETO", "CHOQUE", "AVISO")


def entorno(dia=None):
    """Variables de env_motor.sh + ElevenLabs bloqueado."""
    r = subprocess.run(["bash", "-c", f". {B}/env_motor.sh; env -0"], capture_output=True, check=True)
    env = dict(x.split("=", 1) for x in r.stdout.decode().split("\0") if "=" in x)
    env.update(HTTPS_PROXY="http://127.0.0.1:9", https_proxy="http://127.0.0.1:9", BOMBOLIN_SOLO_CACHE="1")
    real = os.path.join(os.path.dirname(env["BOMBOLIN_BASE"]), f"cache{dia}")  # voces ya grabadas del capítulo
    if os.path.isdir(real):
        env.setdefault("BOMBOLIN_CACHE", real)
    return env


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dia", type=int)
    ap.add_argument("--solo-guion", action="store_true")
    ap.add_argument("--max", type=int, default=25)
    ap.add_argument("--log")
    a = ap.parse_args()
    script = "revisar_acciones.py" if a.solo_guion else "auditoria.py"
    log = a.log or os.path.join(os.environ.get("TMPDIR", "/tmp"), f"revisar_dia{a.dia}.log")
    r = subprocess.run(["nice", sys.executable, script, str(a.dia)], cwd=os.path.join(B, "episodios"),
                       env=entorno(a.dia), capture_output=True, text=True)
    salida = r.stdout + r.stderr
    open(log, "w").write(salida)
    cab = [l for l in r.stdout.splitlines() if l.startswith("== Día")]
    if r.returncode or not cab:
        print(f"NO SE PUDO REVISAR (código {r.returncode}). Final del error:")
        print("\n".join(salida.strip().splitlines()[-8:]))
        print("Lista completa:", log)
        sys.exit(2)
    avisos = [l.strip() for l in r.stdout.splitlines() if l.startswith("  ")]
    cuenta = collections.Counter(next((t for t in TIPOS if x.startswith(t)), "SIN MODELO 3D") for x in avisos)
    sin_voz = len(re.findall("SIN VOZ GUARDADA", salida))
    print(f"Día {a.dia} ({script}): {len(avisos)} avisos", dict(cuenta) if avisos else "")
    if sin_voz:
        print(f"OJO: {sin_voz} frases sin voz guardada (los tiempos no son reales; generar voces y repetir)")
    for x in avisos[:a.max]:
        print(" ", x[:220])
    if len(avisos) > a.max:
        print(f"  … y {len(avisos) - a.max} más en {log}")
    sys.exit(1 if avisos else 0)


if __name__ == "__main__":
    main()

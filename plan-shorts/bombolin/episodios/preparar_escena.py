"""Renderiza los objetos «dentro del escenario» que faltan (fase 2 del plan de objetos, 14/12/2026).

El motor anota en BOMBOLIN_ESCENA/pedidos.json cada objeto quieto del mundo 3D que todavía no tiene su render
(escena3d.py). Flujo de cada día: hoja de control (qa10.py) → python3 preparar_escena.py → render final.
Cada objeto tarda ~1,5 min por vista (se hace una sola vez y queda guardado).
Uso: python3 preparar_escena.py [--vistas general,izq] [--jobs 2]
"""
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import escena3d as E3

AQUI = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(AQUI, "..", "3d", "en_escena.py")


def main():
    args = sys.argv[1:]
    vistas = args[args.index("--vistas") + 1] if "--vistas" in args else None
    jobs = int(args[args.index("--jobs") + 1]) if "--jobs" in args else 2
    p = os.path.join(E3.DIR, "pedidos.json")
    try:
        with open(p) as f:
            pedidos = json.load(f)
    except (OSError, ValueError):
        print("no hay pedidos")
        return
    faltan = [r for r in pedidos if not os.path.exists(os.path.join(
        E3.DIR, r["tema"], E3.clave(r["sp"], r["x"], r["y"], r["z"], r["alto"], r["giro"]), "info.json"))]
    print(f"{len(faltan)} objetos para renderizar", flush=True)

    def uno(r):
        cmd = [sys.executable, SCRIPT, E3.DIR, r["tema"], r["sp"], str(r["x"]), str(r["y"]), str(r["z"]),
               str(r["alto"]), "--giro", str(r["giro"])] + (["--vistas", vistas] if vistas else [])
        res = subprocess.run(cmd, capture_output=True, text=True)
        ok = "LISTO" in res.stdout
        print(("OK  " if ok else "MAL ") + f"{r['tema']} {r['sp']} ({r['x']}, {r['y']}, {r['z']})", flush=True)
        if not ok:
            print(res.stdout[-800:], res.stderr[-800:], flush=True)
        return ok

    with ThreadPoolExecutor(jobs) as ex:
        res = list(ex.map(uno, faltan))
    print(f"listos {sum(res)} de {len(res)}")


if __name__ == "__main__":
    main()

"""Tabla por minuto de lo que anotó mirar_completo.py. Uso: resumir_completo.py CARPETA [ID para ver el detalle]"""
import json, glob, sys, os
K = ("usa_el_lugar", "el_lugar_responde", "reacciones", "contacto", "camara", "fondo_vivo", "sonidos", "exageracion", "defectos")
N = ("escenario", "movimiento", "expresiones", "integracion", "sonido", "camara", "guion")
print("ID           min  " + " ".join(k[:9].rjust(9) for k in K) + "  cortes cerca%gen% quieto | notas " + " ".join(n[:4] for n in N))
for f in sorted(glob.glob(sys.argv[1] + "/c_*.json")):
    L = json.load(open(f)); m = sum(r["t1"] - r["t0"] for r in L) / 60; i = os.path.basename(f)[2:-5]
    if len(sys.argv) > 2 and i != sys.argv[2]: continue
    pr = lambda k: sum(r[k] for r in L) / len(L)
    print(i, f"{m:5.1f} ", " ".join(f"{sum(len(r[k]) for r in L) / m:9.1f}" for k in K), f"{sum(r['cortes'] for r in L) / m:7.1f} {pr('planos_cerca_pct'):5.0f} {pr('planos_generales_pct'):4.0f} {max(r['segundos_sin_nada_nuevo'] for r in L):5.0f}  |      ", " ".join(f"{pr('nota_' + n):4.1f}" for n in N))
    if len(sys.argv) > 2:
        for r in L:
            print(f"\n=== {r['t0']}–{r['t1']}\nNOTAS:", r["por_que_notas"], "\nTRUCO:", r["truco_para_imitar"])
            for k in ("historia",) + K: print(" ", k.upper(), " · ".join(f"{e['s']} {e['que']}" for e in r[k]))

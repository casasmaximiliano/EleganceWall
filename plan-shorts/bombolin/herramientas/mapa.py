"""Índice de un archivo grande del motor, para leer solo el trozo que hace falta.

Uso: python3 herramientas/mapa.py ARCHIVO.py [PALABRA]
Lista funciones, clases y métodos con su primera y última línea (y la primera línea de su explicación).
Con PALABRA muestra solo las definiciones cuyo nombre o cuerpo la contienen. Después: Read con offset y limit."""
import ast
import sys

if len(sys.argv) < 2:
    sys.exit(__doc__)
src = open(sys.argv[1], encoding="utf-8").read()
lin = src.splitlines()
pal = sys.argv[2].lower() if len(sys.argv) > 2 else ""


def ver(nodo, pref=""):
    for n in nodo.body:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            clase = isinstance(n, ast.ClassDef)
            cuerpo = "\n".join(lin[n.lineno - 1:n.end_lineno]).lower()
            if not pal or pal in (n.name.lower() if clase else cuerpo):
                doc = (ast.get_docstring(n) or "").strip().split("\n")[0]
                print(f"{n.lineno:5d}-{n.end_lineno:<5d} {pref}{n.name}  {doc[:80]}")
            if clase:
                ver(n, pref + n.name + ".")


print(f"{sys.argv[1]}: {len(lin)} líneas")
ver(ast.parse(src))

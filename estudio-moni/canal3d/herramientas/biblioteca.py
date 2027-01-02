#!/usr/bin/env python3
"""Biblioteca de piezas reutilizables. Se genera del código, así nunca queda vieja.
  python3 herramientas/biblioteca.py            regenera BIBLIOTECA.md
  python3 herramientas/biblioteca.py freezer noche   busca (todas las palabras) y muestra archivo:línea · nombre · qué es. No hace falta leer BIBLIOTECA.md entera."""
import glob, json, os, re, sys, unicodedata
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sin = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
corto = lambda s, n=150: re.sub(r'\s+', ' ', s).strip(' =-/')[:n]
P = []   # (grupo, nombre, archivo:línea, descripción)
def comentario(L, i):
    c = []
    while i > 0 and L[i - 1].strip().startswith('//'): i -= 1; c.insert(0, L[i].strip().lstrip('/ '))
    return corto(' '.join(c))
usos = {}
for f in glob.glob('out/ep*/edl.json') + glob.glob('guiones/*_plan_*.json'):
    ep = re.search(r'ep\d\d', f)[0]
    for k in re.findall(r'"(?:k|toma)": "(\w+)"', open(f).read()): usos.setdefault(k, set()).add(ep)
GR = {'props': 'Utilería', 'sets_comida': 'Sets y equipos: comida', 'sets_lavanderia': 'Sets y equipos: lavandería', 'sets_servicios': 'Sets y equipos: servicios', 'sets_ep07': 'Sets y equipos: expendedoras (EP07)', 'luces': 'Luces', 'particulas': 'Clima y partículas',
      'tu': 'Personajes', 'calle': 'Calle y locales', 'locales': 'Calle y locales', 'sala': 'Calle y locales', 'kit': 'Primitivas', 'iconos': 'Primitivas', 'hud': 'HUD', 'mini_comun': 'Personajes'}
for f in sorted(glob.glob('lib/*.js')) + ['escenas/mini_comun.js']:
    b = os.path.basename(f)[:-3]
    if b not in GR: continue
    L = open(f).read().split('\n')
    for i, l in enumerate(L):
        m = re.match(r'export (?:async )?(?:function|const) (\w+)\s*(\([^{]*(?:\{[^}]*\})?[^)]*\))?', l)
        if m:
            op = sorted(set(re.findall(r'\bo\.(\w+)', ' '.join(L[i:i + 12]).split('export ')[1])) - {'parent', 'x', 'y', 'z', 'ry', 's'})
            d = comentario(L, i); P.append((GR[b], m[1], f'{f}:{i + 1}', d + ((' · ' if d else '') + 'opciones: ' + ', '.join(op) if op else '')))
for f in sorted(glob.glob('escenas/ep*_*.js')):
    s = open(f).read()
    if 'TOMAS' not in s or 'hud' in f: continue
    L = s.split('\n'); dentro = False
    for i, l in enumerate(L):
        if 'TOMAS = {' in l or 'assign(TOMAS' in l: dentro = True
        m = re.match(r"^  (?:async (\w+)\(M|(\w+): )", l)
        if dentro and m:
            k = m[1] or m[2]; fin = next((j for j in range(i + 1, len(L)) if re.match(r"^  (?:async \w+\(M|\w+: )|^\}", L[j])), len(L))
            ps = sorted(set(re.findall(r'\bp\.(\w+)', '\n'.join(L[i:fin]))) - {'dur', 'rapida'})
            P.append(('Tomas ' + os.path.basename(f)[:4], k, f'{f}:{i + 1}', comentario(L, i) + (f" · p: {', '.join(ps)}" if ps else '') + (f" · usada en {', '.join(sorted(usos[k]))}" if k in usos else ' · sin usar')))
        elif not dentro:
            m = re.match(r'^(?:export )?(?:async )?function (\w+)\((?:M|K)\b', l)
            if m: P.append(('Armadores de escena (internos de cada episodio)', m[1], f'{f}:{i + 1}', comentario(L, i)))
for f in sorted(glob.glob('sfx/*.wav')) + sorted(glob.glob('musica/tema_*.wav')) + sorted(glob.glob('musica/stinger_*.wav')): P.append(('Sonido', os.path.basename(f)[:-4], f, ''))
mod = [os.path.basename(f)[:-4] for f in sorted(glob.glob('modelos/*.glb'))]
if len(sys.argv) > 1:
    q = [sin(x) for x in sys.argv[1:]]; r = [p for p in P if all(x in sin(' '.join(p)) for x in q)]
    for g, n, a, d in r[:40]: print(f'{a} · {n} · {d}')
    if len(r) > 40: print(f'… {len(r) - 40} más: agregá otra palabra')
    m = [x for x in mod if any(y in x for y in q)]
    if m: print('modelos/', ', '.join(m))
    if not r and not m: print('Nada con esas palabras. Probá un sinónimo (los nombres están en castellano, los modelos en inglés).')
else:
    o = ['# Biblioteca de piezas (generada: no editar a mano)', '', 'Para encontrar algo NO leas este archivo: `python3 herramientas/biblioteca.py palabra [palabra]`. Para regenerarla: el mismo comando sin palabras.', '']
    for g in dict.fromkeys(p[0] for p in P):
        o += [f'## {g}', ''] + [f'- `{n}` · {a}' + (f' · {d}' if d else '') for gg, n, a, d in P if gg == g] + ['']
    o += ['## Modelos CC0 (`modelos/*.glb`, se cargan con `M.put(nombre)`)', '', ', '.join(mod), '']
    open('BIBLIOTECA.md', 'w').write('\n'.join(o)); print('BIBLIOTECA.md', len(P), 'piezas,', len(mod), 'modelos')

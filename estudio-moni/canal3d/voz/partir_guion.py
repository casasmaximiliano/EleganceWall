"""Parte un guion epNN_en.md en bloques de voz por sección: narrador (Charon) + personajes ([VOZ 2 · NOMBRE]).
Salida: voz/epNN/bloques.json = [{seccion, lineas: [{quien, texto}]}]. Uso: python3 partir_guion.py ../guiones/ep01_en.md ep01"""
import re, sys, json
src, ep = sys.argv[1], sys.argv[2]
secs, cur, quien = [], None, None
for l in open(src, encoding='utf-8'):
    l = l.strip()
    if l.startswith('## '):
        t = l[3:]
        if t.startswith(('FUENTES', 'SHORTS', 'MINIATURAS')): cur = None; continue
        cur = {'seccion': t, 'lineas': []}; secs.append(cur); continue
    if cur is None or not l: continue
    m = re.match(r'\[VOZ 2 · ([^,\]]+)', l)
    if m: quien = m.group(1).strip().upper(); continue
    if l.startswith('['):
        continue
    txt = re.sub(r'\[.*?\]', '', l).strip()
    if not txt: continue
    if quien and txt.startswith(('"', '“')):
        cur['lineas'].append({'quien': quien, 'texto': txt.strip('"“”')}); quien = None
    else:
        quien = None; cur['lineas'].append({'quien': 'NARRADOR', 'texto': txt})
json.dump(secs, open(f'{ep}/bloques.json', 'w'), ensure_ascii=False, indent=1)
for s in secs:
    w = sum(len(x['texto'].split()) for x in s['lineas']); ps = sorted({x['quien'] for x in s['lineas']} - {'NARRADOR'})
    print(f"{s['seccion'][:40]:40} {len(s['lineas']):3} líneas {w:4} palabras {ps}")

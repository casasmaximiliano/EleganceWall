"""¿Conviene publicar más shorts por día? Canales infantiles de shorts.json: vistas TOTALES por día según cuántos shorts publican, y,
dentro de cada canal, los días de 1 contra los días de 2 o más. Uso: python3 frecuencia.py CARPETA"""
import json, os, sys, statistics as st, datetime as D
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor as T
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from leer import g, seg
O = sys.argv[1]
F = [f for f in json.load(open(O + '/shorts.json')) if f['mfk']]
subs = {f['cid']: f['subs'] for f in F}
def canal(c):
    try:
        ids = []; tok = None
        for _ in range(2):
            r = g('playlistItems', part='contentDetails', playlistId='UU' + c[2:], maxResults=50, **({'pageToken': tok} if tok else {}))
            ids += [x['contentDetails']['videoId'] for x in r['items']]; tok = r.get('nextPageToken')
            if not tok: break
        vs = []
        for i in range(0, len(ids), 50):
            for v in g('videos', part='snippet,statistics,contentDetails', id=','.join(ids[i:i + 50]))['items']:
                vs.append((v['snippet']['publishedAt'][:10], seg(v['contentDetails'].get('duration', 'PT0S')), int(v['statistics'].get('viewCount', 0)), v['snippet']['title']))
        return c, vs
    except Exception as e:
        return c, []
with T(8) as p: R = dict(p.map(canal, list(subs)))
json.dump(R, open(O + '/frecuencia.json', 'w'), ensure_ascii=False)
hoy = D.date.today(); ini = str(hoy - D.timedelta(days=60)); fin = str(hoy - D.timedelta(days=4))
fil, dentro = [], []
for c, vs in R.items():
    d = defaultdict(list)
    for f, s, v, t in vs:
        if 4 <= s <= 65 and ini <= f <= fin: d[f].append(v)
    n = sum(map(len, d.values()))
    if n < 8: continue
    dias = (D.date.fromisoformat(max(d)) - D.date.fromisoformat(min(d))).days + 1
    if dias < 7: continue
    todo = [v for x in d.values() for v in x]
    fil.append((n / dias, sum(todo) / dias, st.median(todo), subs[c]))
    a = [sum(x) for x in d.values() if len(x) == 1]; b = [sum(x) for x in d.values() if len(x) >= 2]
    if len(a) >= 3 and len(b) >= 3:
        m1 = [v for x in d.values() if len(x) == 1 for v in x]; m2 = [v for x in d.values() if len(x) >= 2 for v in x]
        dentro.append((st.median(b) / max(1, st.median(a)), st.median(m2) / max(1, st.median(m1)), subs[c]))
for nom, k in (('todos', lambda s: True), ('menos de 50 000 subs', lambda s: s < 50000)):
    print('==', nom)
    for a, b in ((0, .5), (.5, .9), (.9, 1.3), (1.3, 2.2), (2.2, 99)):
        q = [f for f in fil if a <= f[0] < b and k(f[3])]
        if len(q) >= 4: print(f'{a}-{b}/día: {len(q)} canales | por short {st.median(x[2] for x in q):.0f} | por día {st.median(x[1] for x in q):.0f} | subs med {st.median(x[3] for x in q):.0f}')
    q = [x for x in dentro if k(x[2])]
    if q: print(f'DENTRO del mismo canal ({len(q)}): total del día con 2+ / con 1 = {st.median(x[0] for x in q):.2f} (gana 2+ en {sum(x[0] > 1 for x in q)}); por short = {st.median(x[1] for x in q):.2f} (cada uno rinde menos en {sum(x[1] < 1 for x in q)})')

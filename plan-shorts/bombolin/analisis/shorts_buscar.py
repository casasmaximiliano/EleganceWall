"""Shorts infantiles recientes que más se ven, en español y en el mundo. Uso: python3 shorts_buscar.py CARPETA [días]
Guarda shorts.json (video + canal). Cuesta 100 unidades de cuota por búsqueda (10 000 por día)."""
import json, os, sys, datetime as D
from concurrent.futures import ThreadPoolExecutor as T
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from leer import g, seg
O = sys.argv[1]; dias = int(sys.argv[2]) if len(sys.argv) > 2 else 45
desde = (D.datetime.utcnow() - D.timedelta(days=dias)).strftime('%Y-%m-%dT00:00:00Z')
ES = ["dibujos animados shorts niños", "canciones infantiles shorts", "animación 3d para niños shorts", "personaje animado bailando niños", "dinosaurio bebé animado", "risa bebé dibujos animados",
      "adivina el animal niños", "encuentra la diferencia niños", "aprende colores niños shorts", "lavarse los dientes canción", "rutina de dormir niños dibujos", "berrinche niños dibujos animados", "monstruo bajo la cama animado",
      "caricaturas graciosas niños", "año nuevo niños dibujos animados", "reyes magos niños canción", "baile infantil fácil"]
EN = ["cute 3d animation kids shorts", "funny baby dinosaur animation", "kids dance animation shorts", "nursery rhymes shorts 3d", "satisfying kids animation colors", "pixar style short funny monster", "guess the sound kids", "toddler song dance shorts"]
def b(a):
    q, l, r = a
    try:
        return [x['id']['videoId'] for x in g('search', part='snippet', q=q, type='video', order='viewCount', publishedAfter=desde, relevanceLanguage=l, regionCode=r, videoDuration='short', maxResults=50)['items']]
    except Exception as e:
        print(q, repr(e)[:120]); return []
ids = set()
with T(6) as p:
    for r in p.map(b, [(q, 'es', 'MX') for q in ES] + [(q, 'en', 'US') for q in EN]): ids |= set(r)
ids = list(ids); vs = []
for i in range(0, len(ids), 50): vs += g('videos', part='snippet,statistics,contentDetails,status', id=','.join(ids[i:i + 50]))['items']
ch = list({v['snippet']['channelId'] for v in vs}); cs = {}
for i in range(0, len(ch), 50):
    for c in g('channels', part='snippet,statistics', id=','.join(ch[i:i + 50]))['items']: cs[c['id']] = c
hoy = D.date.today(); F = []
for v in vs:
    c = cs.get(v['snippet']['channelId']); d = seg(v['contentDetails'].get('duration', 'PT0S'))
    if not c or not 4 <= d <= 65: continue
    F.append(dict(id=v['id'], t=v['snippet']['title'], des=v['snippet'].get('description', '')[:300], f=v['snippet']['publishedAt'][:10], e=max(1, (hoy - D.date.fromisoformat(v['snippet']['publishedAt'][:10])).days), d=d, v=int(v['statistics'].get('viewCount', 0)), l=int(v['statistics'].get('likeCount', 0)),
             mfk=v['status'].get('madeForKids'), lang=v['snippet'].get('defaultAudioLanguage'), cid=c['id'], canal=c['snippet']['title'], subs=int(c['statistics'].get('subscriberCount', 0)), cv=int(c['statistics']['viewCount']), cn=int(c['statistics']['videoCount']), cr=c['snippet']['publishedAt'][:10]))
json.dump(F, open(O + '/shorts.json', 'w'), ensure_ascii=False); print(len(ids), 'videos,', len(F), 'shorts,', len({f['cid'] for f in F}), 'canales')

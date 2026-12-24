"""Qué se vio en la misma temporada del año pasado (25/12 al 8/1). Uso: python3 temporada.py CARPETA"""
import json,sys; from leer import g,seg; from concurrent.futures import ThreadPoolExecutor as T
Q=["dibujos animados para niños juguetes nuevos compartir","reyes magos dibujos animados niños","dibujos animados infantiles capítulo nuevo","canciones infantiles nuevas niños","año nuevo dibujos animados niños"]
def b(q):
    try: return [x['id']['videoId'] for x in g('search',part='snippet',q=q,type='video',order='viewCount',publishedAfter='2025-12-24T00:00:00Z',publishedBefore='2026-01-09T00:00:00Z',relevanceLanguage='es',regionCode='MX',maxResults=50)['items']]
    except Exception as e: print('ERR',q,e); return []
ids=[]
with T(5) as p:
    for r in p.map(b,Q): ids+=[i for i in r if i not in ids]
vs=[]
for i in range(0,len(ids),50): vs+=g('videos',part='snippet,statistics,contentDetails,status',id=','.join(ids[i:i+50]))['items']
V=[dict(id=v['id'],t=v['snippet']['title'],c=v['snippet']['channelTitle'],f=v['snippet']['publishedAt'][:10],d=seg(v['contentDetails'].get('duration','PT0S')),v=int(v['statistics'].get('viewCount',0)),mfk=v['status'].get('madeForKids')) for v in vs]
json.dump(V,open(sys.argv[1]+'/temporada.json','w'),ensure_ascii=False)
V=[v for v in V if v['mfk'] and v['d']>=90]; print(len(V))
for v in sorted(V,key=lambda v:-v['v'])[:60]: print(v['v'],v['f'],f"{v['d']//60}m",v['id'],v['c'][:20],'|',v['t'][:95])

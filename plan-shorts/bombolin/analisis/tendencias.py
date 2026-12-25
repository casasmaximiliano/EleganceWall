"""Refresca los canales ya conocidos (barato) y busca lo más visto de los últimos días, videos y shorts.
Uso: python3 tendencias.py CARPETA CANALES_VIEJO.json"""
import sys,json,os,re,datetime as D,statistics as st,collections
from concurrent.futures import ThreadPoolExecutor as T
from leer import g,seg
O=sys.argv[1]; hoy=D.date.today()
def fila(v): return dict(id=v['id'],t=v['snippet']['title'],f=v['snippet']['publishedAt'][:10],d=seg(v['contentDetails'].get('duration','PT0S')),v=int(v['statistics'].get('viewCount',0)),mfk=v['status'].get('madeForKids'),cid=v['snippet']['channelId'],c=v['snippet']['channelTitle'],lang=v['snippet'].get('defaultAudioLanguage') or '')
def b(a):
    q,o,dur,dias=a
    try: return [i['id']['videoId'] for i in g('search',part='snippet',q=q,type='video',order=o,videoDuration=dur,publishedAfter=(hoy-D.timedelta(dias)).isoformat()+'T00:00:00Z',relevanceLanguage='es',regionCode='MX',maxResults=50)['items']]
    except Exception as e: print('ERR',q,e); return []
L=["dibujos animados para niños","caricaturas infantiles capítulo nuevo","canciones infantiles","cuentos para niños animados","dinosaurios para niños"]
C=["shorts dibujos animados niños","canción infantil baile shorts","dinosaurio niños shorts","caricatura graciosa niños shorts","canciones infantiles para bailar"]
P=[(q,'viewCount','medium',14) for q in L]+[(q,'viewCount','long',14) for q in L[:3]]+[(q,'viewCount','short',14) for q in C]+[(q,'viewCount','short',5) for q in C[:3]]
ids=set()
with T(8) as p:
    for r in p.map(b,P): ids|=set(r)
ids=list(ids); vs=[]
for i in range(0,len(ids),50): vs+=g('videos',part='snippet,statistics,contentDetails,status',id=','.join(ids[i:i+50]))['items']
json.dump([fila(v) for v in vs],open(O+'/buscados.json','w'),ensure_ascii=False); print('buscados',len(vs))
viejo=json.load(open(sys.argv[2])); ch=list({c['id'] for c in viejo}|{v['snippet']['channelId'] for v in vs}); K=[]
for i in range(0,len(ch),50): K+=g('channels',part='snippet,statistics,contentDetails',id=','.join(ch[i:i+50]))['items']
def canal(c):
    try:
        up=c['contentDetails']['relatedPlaylists']['uploads']; x=[a['contentDetails']['videoId'] for a in g('playlistItems',part='contentDetails',playlistId=up,maxResults=50)['items']]
        w=g('videos',part='snippet,statistics,contentDetails,status',id=','.join(x))['items']
        return dict(id=c['id'],canal=c['snippet']['title'],creado=c['snippet']['publishedAt'][:10],subs=int(c['statistics'].get('subscriberCount',0)),v=[fila(v) for v in w])
    except Exception: return None
with T(16) as p: R=[r for r in p.map(canal,K) if r]
json.dump(R,open(O+'/canales.json','w'),ensure_ascii=False); print('canales',len(R),'videos',sum(len(r['v']) for r in R))

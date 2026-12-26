"""Búsqueda del 26/12: refresca los canales conocidos + suma canales de temas nuevos. Uso: busqueda_26.py CARPETA CANALES_VIEJO.json"""
import sys,json,datetime as D
from concurrent.futures import ThreadPoolExecutor as T
from leer import g
from importlib import util
O=sys.argv[1]; hoy=D.date.today()
from leer import seg
def fila(v): return dict(id=v['id'],t=v['snippet']['title'],f=v['snippet']['publishedAt'][:10],d=seg(v['contentDetails'].get('duration','PT0S')),v=int(v['statistics'].get('viewCount',0)),mfk=v['status'].get('madeForKids'),cid=v['snippet']['channelId'],c=v['snippet']['channelTitle'],lang=v['snippet'].get('defaultAudioLanguage') or '')
TEMAS=["parque de juegos","tobogán","columpio","esperar mi turno","playa","piscina","escuela primer día","doctor","perdido en el supermercado","hora de dormir no quiero dormir","monstruo debajo de la cama","dinosaurio bebé","huevo sorpresa","tormenta truenos miedo","mascota perdida","berrinche enojado","casa del árbol","esconderse escondite","camión de bomberos rescate","helado","comer verduras","reyes magos","año nuevo","piratas tesoro","espacio cohete","robot","magia varita","burbujas baño","hermanito bebé","carrera"]
def b(q):
    try: return [(i['id']['videoId'],i['snippet']['channelId']) for i in g('search',part='snippet',q=q+' dibujos animados para niños',type='video',order='viewCount',publishedAfter=(hoy-D.timedelta(75)).isoformat()+'T00:00:00Z',relevanceLanguage='es',regionCode='MX',maxResults=50)['items']]
    except Exception as e: print('ERR',q,e); return []
with T(6) as p: R=list(p.map(b,TEMAS))
print('búsquedas con datos',sum(bool(r) for r in R),'de',len(TEMAS))
ch=list({c['id'] for c in json.load(open(sys.argv[2]))}|{c for r in R for _,c in r}); K=[]
for i in range(0,len(ch),50): K+=g('channels',part='snippet,statistics,contentDetails',id=','.join(ch[i:i+50]))['items']
def canal(c):
    try:
        up=c['contentDetails']['relatedPlaylists']['uploads']; x=[a['contentDetails']['videoId'] for a in g('playlistItems',part='contentDetails',playlistId=up,maxResults=50)['items']]
        w=g('videos',part='snippet,statistics,contentDetails,status',id=','.join(x))['items']
        return dict(id=c['id'],canal=c['snippet']['title'],creado=c['snippet']['publishedAt'][:10],subs=int(c['statistics'].get('subscriberCount',0)),v=[fila(v) for v in w])
    except Exception: return None
with T(16) as p: Z=[r for r in p.map(canal,K) if r]
json.dump(Z,open(O+'/canales.json','w'),ensure_ascii=False); print('canales',len(Z),'videos',sum(len(r['v']) for r in Z))

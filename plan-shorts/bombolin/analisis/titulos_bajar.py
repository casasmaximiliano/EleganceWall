"""Baja los últimos 100 videos de cientos de canales infantiles en español (YouTube Data API, datos públicos).
Uso: python3 titulos_bajar.py CARPETA"""
import sys,os,json,re
from concurrent.futures import ThreadPoolExecutor as T
sys.argv_=sys.argv; from leer import g,seg
O=sys.argv[1]
Q=["dibujos animados para niños en español","canciones infantiles","capítulos completos dibujos animados","bebés llorones capítulos","la granja de zenón","el reino infantil","cocomelon español","masha y el oso capítulos","peppa pig español latino","sheriff labrador español","plim plim","pocoyo español","bluey español","blippi español","babybus español","caricaturas para niños pequeños","cuentos infantiles animados","hábitos para niños dibujos animados","emociones para niños dibujos animados","miedo a la oscuridad niños dibujos","lavarse los dientes canción niños","no quiero dormir dibujos animados","aprender a compartir niños dibujos","dinosaurios para niños","buenos modales niños caricatura","paw patrol español episodios","luli pampin","canciones navidad niños","dibujos animados educativos preescolar","recopilación dibujos animados 1 hora"]
def b(a):
    q,o=a
    try: return [i['snippet']['channelId'] for i in g('search',part='snippet',q=q,type='video',order=o,publishedAfter='2026-01-01T00:00:00Z',relevanceLanguage='es',maxResults=50)['items']]
    except Exception as e: print('ERR',q,e); return []
ch=set()
with T(8) as p:
    for r in p.map(b,[(q,o) for q in Q for o in('relevance','viewCount')]): ch|=set(r)
ch=list(ch); C=[]
for i in range(0,len(ch),50): C+=g('channels',part='snippet,statistics,status,contentDetails',id=','.join(ch[i:i+50]))['items']
print('canales encontrados',len(C))
def canal(c):
    try:
        up=c['contentDetails']['relatedPlaylists']['uploads']; ids=[];t=None
        for _ in range(2):
            k=dict(part='contentDetails',playlistId=up,maxResults=50)
            if t:k['pageToken']=t
            r=g('playlistItems',**k); ids+=[x['contentDetails']['videoId'] for x in r['items']]; t=r.get('nextPageToken')
            if not t:break
        vs=[]
        for i in range(0,len(ids),50): vs+=g('videos',part='snippet,statistics,contentDetails,status',id=','.join(ids[i:i+50]))['items']
        return dict(id=c['id'],canal=c['snippet']['title'],creado=c['snippet']['publishedAt'][:10],subs=int(c['statistics'].get('subscriberCount',0)),
          v=[dict(id=v['id'],t=v['snippet']['title'],f=v['snippet']['publishedAt'][:10],d=seg(v['contentDetails'].get('duration','PT0S')),v=int(v['statistics'].get('viewCount',0)),lang=v['snippet'].get('defaultAudioLanguage') or '',mfk=v['status'].get('madeForKids')) for v in vs])
    except Exception as e: return None
with T(12) as p: R=[r for r in p.map(canal,C) if r]
json.dump(R,open(os.path.join(O,'canales.json'),'w'),ensure_ascii=False)
print('bajados',len(R),'videos',sum(len(r['v']) for r in R))

# canales infantiles en español de 30 a 5000 suscriptores: cuántos de sus videos largos quedan casi sin vistas
import json,re,urllib.request,urllib.parse,datetime as D,statistics as st,collections
from concurrent.futures import ThreadPoolExecutor as T
B='https://www.googleapis.com/youtube/v3/'
def g(p,**q): return json.load(urllib.request.urlopen(B+p+'?'+urllib.parse.urlencode(q),timeout=40))
def dur(s):
    m=re.match(r'P(?:\d+D)?T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',s);return sum(int(x or 0)*k for x,k in zip(m.groups(),(3600,60,1))) if m else 0
Q=['dibujos animados para niños capítulo completo','dibujos animados 3D para niños','cuentos animados para niños','caricaturas infantiles 2026','canciones infantiles animadas 3D','dinosaurios para niños dibujos animados','serie infantil animada','aventuras para niños dibujos animados']
ch=set()
def b(a):
    q,o,d=a
    try:return {i['snippet']['channelId'] for i in g('search',part='snippet',q=q,type='video',order=o,videoDuration=d,publishedAfter='2026-12-01T00:00:00Z',relevanceLanguage='es',maxResults=50)['items']}
    except Exception as e:print(e);return set()
with T(6) as p:
    for r in p.map(b,[(q,o,'medium') for q in Q for o in('date','relevance')]):ch|=r
ch=list(ch);C=[]
for i in range(0,len(ch),50):C+=g('channels',part='snippet,statistics,contentDetails',id=','.join(ch[i:i+50]))['items']
print('canales',len(C))
C=[c for c in C if 30<=int(c['statistics'].get('subscriberCount',0))<=5000 and int(c['statistics']['videoCount'])>=20]
print('chicos',len(C))
def v(c):
    try:
        up=c['contentDetails']['relatedPlaylists']['uploads'];ids=[]; t=None
        for _ in range(2):
            r=g('playlistItems',part='contentDetails',playlistId=up,maxResults=50,**({'pageToken':t} if t else {}));ids+=[i['contentDetails']['videoId'] for i in r['items']];t=r.get('nextPageToken')
            if not t:break
        o=[]
        for i in range(0,len(ids),50):o+=g('videos',part='snippet,contentDetails,statistics,status',id=','.join(ids[i:i+50]))['items']
        return dict(c=c['snippet']['title'],id=c['id'],subs=int(c['statistics']['subscriberCount']),creado=c['snippet']['publishedAt'][:10],v=[dict(t=x['snippet']['title'],f=x['snippet']['publishedAt'],d=dur(x['contentDetails'].get('duration','PT0S')),w=int(x['statistics'].get('viewCount',0)),k=x['status'].get('madeForKids'),leng=x['snippet'].get('defaultAudioLanguage')) for x in o])
    except Exception as e:print(e);return None
with T(8) as p:R=[r for r in p.map(v,C) if r]
json.dump(R,open('pares.json','w'),ensure_ascii=False)

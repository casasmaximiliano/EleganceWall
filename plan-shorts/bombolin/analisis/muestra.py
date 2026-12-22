# muestra de canales nuevos: videos infantiles subidos entre el 24/11 y el 15/12, ordenados por FECHA (no por vistas)
import sys,json,statistics as st; sys.path.insert(0,'/tmp/yt/')
from leer import g,seg
from concurrent.futures import ThreadPoolExecutor as T
Q=["dibujos animados para niños","canciones infantiles","cuentos infantiles animados","episodio dibujos animados amigos"]
V=[('2026-11-24','2026-11-28'),('2026-12-01','2026-12-05'),('2026-12-08','2026-12-13')]
def b(a):
    q,(x,y),d=a
    try: return [i['snippet']['channelId'] for i in g('search',part='snippet',q=q,type='video',order='date',publishedAfter=x+'T00:00:00Z',publishedBefore=y+'T00:00:00Z',relevanceLanguage='es',videoDuration=d,maxResults=50)['items']]
    except Exception as e: print(e); return []
ch=set()
with T(8) as p:
    for r in p.map(b,[(q,v,d) for q in Q for v in V for d in('medium','long')]): ch|=set(r)
ch=list(ch); C=[]
for i in range(0,len(ch),50): C+=g('channels',part='snippet,statistics,status',id=','.join(ch[i:i+50]))['items']
N=[(int(c['statistics']['viewCount']),int(c['statistics']['videoCount']),int(c['statistics'].get('subscriberCount',0)),c['snippet']['publishedAt'][:10],c['snippet']['title'][:40]) for c in C if c['snippet']['publishedAt']>='2026-10-01' and int(c['statistics']['videoCount'])>=8 and c['status'].get('madeForKids')]
print('canales',len(ch),'infantiles creados desde octubre con 8+ videos:',len(N))
N.sort(reverse=True); vt=[n[0] for n in N]; vp=[n[0]/n[1] for n in N]
if N:
    print('mediana vistas totales',st.median(vt),'mediana vistas por video',round(st.median(vp)))
    print('con más de 39.312 vistas:',sum(x>39312 for x in vt),'| más de 802 por video:',sum(x>802 for x in vp))
    for n in N[:25]: print(n)

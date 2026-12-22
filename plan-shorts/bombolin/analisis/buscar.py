import sys,json; sys.path.insert(0,'/tmp/yt/')
from leer import g,seg
from concurrent.futures import ThreadPoolExecutor as T
Q=["dibujos animados para niños","canciones infantiles nuevas","cuentos infantiles animados","dibujos animados navidad","canciones infantiles navidad","dibujos animados emociones niños","dibujos animados dinosaurio bebé","caricaturas para niños pequeños","canciones infantiles animales","dibujos animados rutina bañarse dientes"]
def b(a):
    q,d=a
    try: return [x['id']['videoId'] for x in g('search',part='snippet',q=q,type='video',order='viewCount',publishedAfter='2026-10-15T00:00:00Z',relevanceLanguage='es',regionCode='MX',videoDuration=d,maxResults=50)['items']]
    except Exception as e: print(q,d,e); return []
ids=set()
with T(8) as p:
    for r in p.map(b,[(q,d) for q in Q for d in ('medium','long','short')]): ids|=set(r)
ids=list(ids); print('videos',len(ids)); vs=[]
for i in range(0,len(ids),50): vs+=g('videos',part='snippet,statistics,contentDetails,status',id=','.join(ids[i:i+50]))['items']
ch=list({v['snippet']['channelId'] for v in vs}); cs={}
for i in range(0,len(ch),50):
    for c in g('channels',part='snippet,statistics',id=','.join(ch[i:i+50]))['items']: cs[c['id']]=c
json.dump(dict(v=vs,c=cs),open('/tmp/yt/busq.json','w'))
R=[]
for v in vs:
    c=cs.get(v['snippet']['channelId']); 
    if not c: continue
    R.append((c['snippet']['publishedAt'][:10],int(c['statistics'].get('subscriberCount',0)),int(c['statistics']['viewCount']),int(c['statistics']['videoCount']),c['snippet']['title'][:28],int(v['statistics'].get('viewCount',0)),seg(v['contentDetails'].get('duration','PT0S')),v['status'].get('madeForKids'),v['snippet']['publishedAt'][:10],v['snippet']['title'][:70],c['id']))
print('--- canales creados desde 2026-01 o con < 30 mil suscriptores, videos con más de 5000 vistas')
R.sort(key=lambda r:-r[5]); vis={}
for r in R:
    if (r[0]>='2026-01' or r[1]<30000) and r[5]>5000 and vis.get(r[10],0)<2:
        vis[r[10]]=vis.get(r[10],0)+1; print(r[0],r[1],r[2],r[3],'|',r[4],'|',r[5],f'{r[6]//60}:{r[6]%60:02d}',r[7],r[8],r[9],r[10])

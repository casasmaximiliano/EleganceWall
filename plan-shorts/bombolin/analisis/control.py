# 1) ¿bajaron otros canales chicos el 20-21/12? 2) temas que funcionan en canales nuevos
import sys,json,re,statistics as st; sys.path.insert(0,'.')
from leer import g,seg
from concurrent.futures import ThreadPoolExecutor as T
dias=['17','18','19','20','21']
def b(a):
    q,d,o=a
    try: return d,[i['id']['videoId'] for i in g('search',part='snippet',q=q,type='video',order='date',publishedAfter=f'2026-12-{d}T{o:02d}:00:00Z',publishedBefore=f'2026-12-{d}T{o+7:02d}:59:59Z',relevanceLanguage='es',videoDuration='medium',maxResults=50)['items']]
    except Exception as e: print(e); return d,[]
D={d:set() for d in dias}
with T(6) as p:
    for d,r in p.map(b,[(q,d,o) for q in ("dibujos animados para niños","canciones infantiles") for d in dias for o in (12,)]): D[d]|=set(r)
for d in dias:
    vs=[]; ids=list(D[d])
    for i in range(0,len(ids),50): vs+=g('videos',part='snippet,statistics,status',id=','.join(ids[i:i+50]))['items']
    cs={}
    ch=list({v['snippet']['channelId'] for v in vs})
    for i in range(0,len(ch),50):
        for c in g('channels',part='statistics',id=','.join(ch[i:i+50]))['items']: cs[c['id']]=int(c['statistics'].get('subscriberCount',0))
    x=[int(v['statistics'].get('viewCount',0)) for v in vs if v['status'].get('madeForKids') and cs.get(v['snippet']['channelId'],1e9)<5000]
    if x: print('subidos el',d,'de canales infantiles <5000 subs: n',len(x),'mediana',st.median(x),'| con menos de 25 vistas: %d%%'%(100*sum(y<25 for y in x)/len(x)),'| máx',max(x))
b=json.load(open('busq.json'))
print(); tem={'dinosaurios':'dinosaur','familia de dedos':'dedo','compartir':'compart','helado/piruleta':'helado|piruleta','huevo sorpresa':'huevo','monitos/diez en la cama':'monit|monos|en la cama','autobús':'autob','boo boo/enfermo':'boo|bu bu|enferm|doctor|herida','baño/dientes':'baño|bañ|dientes|cepill','emociones/miedo':'emocion|miedo|triste|enojad','navidad':'navid|santa|noel|villanc','colores':'color'}
for k,r in tem.items():
    x=[int(v['statistics'].get('viewCount',0)) for v in b['v'] if re.search(r,v['snippet']['title'].lower()) and v['status'].get('madeForKids') and v['snippet']['channelId'] in b['c'] and int(b['c'][v['snippet']['channelId']]['statistics'].get('subscriberCount',0))<50000]
    if x: print(f"{k:26s} videos {len(x):3d} mediana {int(st.median(x)):>8d} con >100 mil: {sum(y>1e5 for y in x)}")

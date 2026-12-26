"""¿Rinden más las miniaturas que se parecen a su propio video? Pares mejor/peor del MISMO canal. Compara la miniatura con los
3 cuadros que YouTube guarda (hq1..hq3) por color. Además arma hojas mezcladas y SIN decir cuál ganó. Uso: minis_escena.py CARPETA"""
import sys,json,collections as C,random,urllib.request,os,statistics as st,re
from concurrent.futures import ThreadPoolExecutor as Th
from PIL import Image,ImageDraw
import numpy as np
O=sys.argv[1]; M=O+'/m'; os.makedirs(M,exist_ok=True); random.seed(26)
sub={c['id']:c['subs'] for c in json.load(open(O+'/canales.json'))}; F=json.load(open(O+'/filas.json')); P=C.defaultdict(list)
for f in F:
    if f['g']!='cancion' and f['e' if 'e' in f else 'd']>=0 and not re.search(r'en vivo|🔴|live',f['t'],re.I): P[(f['cid'],f['g'])].append(f)
par=[]
for l in P.values():
    l.sort(key=lambda f:f['r']); n=min(3,len(l)//5)
    par+=list(zip([f for f in l[-n:] if f['r']>=2],[f for f in l[:n] if f['r']<=.7])) if n else []
def b(a):
    i,n=a; p=f'{M}/{i}_{n}.jpg'
    if not os.path.exists(p):
        try: open(p,'wb').write(urllib.request.urlopen(f'https://i.ytimg.com/vi/{i}/{n}.jpg',timeout=12).read())
        except Exception: pass
with Th(32) as p: list(p.map(b,[(f['id'],n) for q in par for f in q for n in('mqdefault','mq1','mq2','mq3')]))
def his(p):
    a=np.asarray(Image.open(p).convert('RGB').resize((96,54)).convert('HSV')).reshape(-1,3)
    h=np.histogramdd(a,bins=(12,4,4),range=((0,256),)*3)[0].ravel(); return np.sqrt(h/h.sum())
def par_(f):
    try: t=his(f"{M}/{f['id']}_mqdefault.jpg"); return max(float((t*his(f"{M}/{f['id']}_mq{k}.jpg")).sum()) for k in(1,2,3))
    except Exception: return None
D=[(x,y,par_(x),par_(y)) for x,y in par]; D=[d for d in D if d[2] and d[3] and abs(d[2]-d[3])>.02]
def inf(n,L):
    if len(L)>=10: print(f"{n}: {len(L)} pares, {len({d[0]['cid'] for d in L})} canales; parecido mejores {st.mean(d[2] for d in L):.3f} peores {st.mean(d[3] for d in L):.3f}; la mejor se parece MÁS a su video en {sum(d[2]>d[3] for d in L)/len(L):.0%}")
inf('todos',D); inf('canales chicos',[d for d in D if d[0]['subs']<1e5]); inf('canales grandes',[d for d in D if d[0]['subs']>=1e5])
json.dump([(x,y) for x,y in par],open(O+'/pares.json','w'),ensure_ascii=False)
# hojas a ciegas: un par por canal
vis=set(); L=[]
R=par[:]; random.shuffle(R); R.sort(key=lambda q:-min(q[0]['r'],8))
for x,y in R:
    if x['cid'] in vis: continue
    if not all(os.path.exists(f"{M}/{f['id']}_mqdefault.jpg") for f in(x,y)): continue
    vis.add(x['cid']); q=[x,y]; random.shuffle(q); L.append(q)
L=L[:72]; clave=[]
for h in range(3):
    W=Image.new('RGB',(8*250,6*158),'white'); d=ImageDraw.Draw(W)
    for i,q in enumerate(L[h*24:(h+1)*24]):
        for j,f in enumerate(q):
            x,y=(i%4*2+j)*250,i//4*158; W.paste(Image.open(f"{M}/{f['id']}_mqdefault.jpg").convert('RGB').resize((244,137)),(x+(6 if j==0 else 0),y)); d.text((x+8,y+140),f"{h*24+i+1}{'AB'[j]}",fill='black')
    W.save(O+f'/ciega{h}.jpg')
json.dump([['A' if q[0]['r']>q[1]['r'] else 'B',max(f['r'] for f in q),q[0]['c'],[f['t'][:80] for f in q],[f['id'] for f in q]] for q in L],open(O+'/clave.json','w'),ensure_ascii=False); print('pares a ciegas',len(L))

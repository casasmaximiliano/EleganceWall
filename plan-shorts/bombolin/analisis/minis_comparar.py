"""Miniaturas: mejores contra peores videos del MISMO canal (hojas para mirar + medidas simples). Uso: minis_comparar.py CARPETA"""
import sys,json,collections,random,urllib.request,os,io,statistics as st,colorsys
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image,ImageDraw
import numpy as np
O=sys.argv[1]; os.makedirs(O+'/m',exist_ok=True); F=json.load(open(O+'/filas.json')); random.seed(4)
P=collections.defaultdict(list)
for f in F:
    if f['g']!='cancion': P[(f['cid'],f['g'])].append(f)
pares=[]
for k,l in P.items():
    l.sort(key=lambda f:f['r'])
    n=min(3,len(l)//6); A=[f for f in l[-n:] if f['r']>=2]; B=[f for f in l[:n] if f['r']<=.6]
    pares+=list(zip(A,B))
def b(f):
    p=f"{O}/m/{f['id']}.jpg"
    if not os.path.exists(p):
        try: open(p,'wb').write(urllib.request.urlopen(f"https://i.ytimg.com/vi/{f['id']}/mqdefault.jpg",timeout=15).read())
        except Exception as e: return None
    return p
with T(24) as p: list(p.map(b,[f for q in pares for f in q]))
def m(f):
    a=np.asarray(Image.open(f"{O}/m/{f['id']}.jpg").convert('RGB').resize((160,90)),float)/255
    mx,mn=a.max(2),a.min(2); s=(mx-mn)/np.maximum(mx,.01); g=a.mean(2)
    bor=(np.abs(np.diff(g,axis=0)).mean()+np.abs(np.diff(g,axis=1)).mean())
    return dict(brillo=g.mean(),saturacion=s.mean(),contraste=g.std(),detalle=bor)
ok=[(x,y) for x,y in pares if all(os.path.exists(f"{O}/m/{f['id']}.jpg") for f in(x,y))]
M=[(m(x),m(y)) for x,y in ok]; print('pares',len(ok),'canales',len({x['cid'] for x,_ in ok}))
for k in M[0][0]: print(k,'mejores',round(st.mean(a[k] for a,_ in M),3),'peores',round(st.mean(b[k] for _,b in M),3),'el mejor tiene más en',f"{sum(a[k]>b[k] for a,b in M)/len(M):.0%}")
def hoja(L,s):
    W=Image.new('RGB',(6*320,((len(L)*2-1)//6+1)*196),'white'); d=ImageDraw.Draw(W)
    for i,f in enumerate([f for q in L for f in q]):
        x,y=i%6*320,i//6*196; W.paste(Image.open(f"{O}/m/{f['id']}.jpg").resize((320,180)),(x,y)); d.text((x+3,y+182),f"{'MEJOR' if i%2==0 else 'peor'} {f['r']:.1f}x {f['c'][:30]}",fill='green' if i%2==0 else 'red')
    W.save(s)
import re
C=[q for q in ok if re.search(r'llorones|labrador|masha|peppa|bluey|pocoy|zen[oó]n|plim|chicky|piccoletta|morphle|bebefinn|babybus|cocomelon|reino|blippi|wolfoo',q[0]['c'],re.I)]
random.shuffle(C); hoja(C[:18],O+'/h1.jpg')
R=[q for q in ok if q not in C and q[0]['r']>=5]; random.shuffle(R); hoja(R[:18],O+'/h2.jpg')

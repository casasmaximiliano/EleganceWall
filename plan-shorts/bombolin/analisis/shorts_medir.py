"""Shorts infantiles (<=65 s) que superan a los demás shorts de su canal. Uso: python3 shorts_medir.py CARPETA"""
import json,sys,re,statistics as st,datetime as D,collections
O=sys.argv[1]; hoy=D.date.today(); ES=re.compile(r"\b(el|la|los|las|de|para|niños|con|del|y|un|una|canción|español|qué|mi|se)\b",re.I); F=[]
for c in json.load(open(O+'/canales.json')):
    vs=[dict(v,e=max(1,(hoy-D.date.fromisoformat(v['f'])).days)) for v in c['v'] if v['mfk'] and 5<=v['d']<=65]
    if len(vs)<8 or sum(bool(ES.search(v['t'])) for v in vs)<.6*len(vs): continue
    m=st.median(v['v']/v['e']**.4 for v in vs)
    for v in vs:
        if m>0 and v['e']<=45: F.append(dict(v,r=v['v']/v['e']**.4/m,subs=c['subs'],canal=c['canal']))
print(len(F),'shorts',len({f['cid'] for f in F}),'canales; vistas mediana',st.median(f['v'] for f in F))
def fil(n,k):
    print('\n--',n)
    for a,s in k:
        if len(s)>=8: print(f"{a:24s} n={len(s):4d} rend={st.median(x['r'] for x in s):.2f} doble={sum(x['r']>=2 for x in s)/len(s):.0%} vistas={st.median(x['v'] for x in s):.0f}")
fil('duración',[(f'{a}-{b}s',[x for x in F if a<=x['d']<b]) for a,b in((5,15),(15,22),(22,32),(32,45),(45,66))])
TEM={'navidad':r'navid|santa|noel|villanc','dinosaurio':r'dino|rex','baile':r'bail|dance|tiktok|trend','canción':r'canci|canta|song','monstruo/miedo':r'monstr|miedo|fantasma|zombi','comida':r'comida|helad|fruta|galleta|pastel|chocol|comer','baño/popó/pedo':r'baño|pop[oó]|pedo|pip[ií]|dient','reto/adivina':r'adivin|reto|encuentra|cu[aá]l|qui[eé]n','colores':r'color|roj|azul','vehículos':r'auto|carro|camion|camión|tren|bus|polic','risa':r'risa|graci|divertid|jaja|😂|🤣'}
fil('tema',[(k,[x for x in F if re.search(p,x['t'],re.I)]) for k,p in TEM.items()])
vis=collections.Counter(); print('\n-- mejores')
for x in sorted(F,key=lambda x:-x['r']):
    if x['v']<5000 or vis[x['cid']]>=2: continue
    vis[x['cid']]+=1; print(f"{x['r']:.0f}x {x['v']} {x['e']}d {x['d']}s {x['subs']//1000}k {x['id']} {x['canal'][:18]} | {x['t'][:90]}")
    if sum(vis.values())>=32: break

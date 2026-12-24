"""Videos infantiles en español de los últimos días que rinden más que sus vecinos del mismo canal, y qué temas se repiten.
Uso: python3 recientes.py CARPETA [DIAS_MIN DIAS_MAX]   (CARPETA con canales.json de titulos_bajar.py)"""
import json,sys,re,statistics as st,datetime as D,collections
O=sys.argv[1]; A,Z=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (2,30)
hoy=D.date.today(); ES=re.compile(r"\b(el|la|los|las|de|para|niños|con|del|y|un|una|canción|canciones|capítulo|español)\b",re.I)
F=[]
for c in json.load(open(O+'/canales.json')):
    vs=[dict(v,e=(hoy-D.date.fromisoformat(v['f'])).days) for v in c['v'] if v['mfk'] and v['d']>=90]
    vs=[v for v in vs if v['e']>=A]
    if len(vs)<8 or sum(bool(ES.search(v['t'])) for v in vs)<.6*len(vs): continue
    for g,(a,b) in dict(cancion=(90,360),episodio=(360,1500),largo=(1500,99999)).items():
        w=sorted([v for v in vs if a<=v['d']<b],key=lambda v:v['f'])
        for i,v in enumerate(w):
            if v['e']>Z: continue
            k=max(0,min(i-6,len(w)-13)); vec=[x['v']/max(1,x['e'])**.5 for j,x in enumerate(w[k:k+13],k) if j!=i]
            if len(vec)<5: continue
            m=st.median(vec)
            if m>0: F.append(dict(id=v['id'],t=v['t'],e=v['e'],d=v['d'],v=v['v'],vd=v['v']/v['e'],r=v['v']/v['e']**.5/m,g=g,c=c['canal'],cid=c['id'],subs=c['subs']))
json.dump(F,open(O+'/recientes.json','w'),ensure_ascii=False); print(len(F),'videos',len({f['cid'] for f in F}),'canales')
TEM={'navidad':r'navid|santa|noel|villancic','reyes magos':r'reyes mag','año nuevo':r'año nuevo|fuegos art','verano/playa/piscina':r'verano|playa|piscina|alberca|nadar','miedo/monstruo':r'miedo|monstruo|fantasma|asust|oscur','dormir':r'dorm|sueñ|noche(?!buena)|cuna','enojo/llanto/emociones':r'enoj|llor|emoci|trist|berrinche|celos|enfad','compartir/turno/modales':r'compart|turno|modales|por favor|gracias|obedec|prestar','juguetes':r'juguet|muñec|pelota','regalo/sorpresa':r'regalo|sorpresa|cumplea','comida':r'comida|helado|pastel|dulce|verdura|fruta|pizza|galleta|chocolate|hambre|cocin|come','baño/dientes/popó':r'bañ[oa]|dient|pañal|pop[oó]|pip[ií]|lava','enfermo/doctor':r'enferm|doctor|curita|boo ?boo|hospital|vacuna|fiebre|accident','escape/perdido/roto':r'romp|perd|escap|desaparec|rob[oó]','dinosaurio':r'dino|t-?rex','vehículos':r'auto|carro|cami[oó]n|tren\b|bus\b|avi[oó]n|tractor|bomber','bebé/familia':r'beb[eé](?!s llor)|hermanit|mam[aá]|pap[aá]\b','desorden/limpieza':r'orden|limpi|desorden|sucio'}
for n,f in(('chicos (<100 mil)',lambda x:x['subs']<1e5),('grandes',lambda x:x['subs']>=1e5)):
    G=[x for x in F if f(x)]; print(f'\n== {n}: {len(G)} videos; {sum(x["r"]>=2 for x in G)/max(1,len(G)):.0%} rinden el doble')
    for k,p in TEM.items():
        s=[x for x in G if re.search(p,x['t'],re.I)]
        if len(s)>=8: print(f"{k:26s} n={len(s):4d} canales={len({x['cid'] for x in s}):3d} rend={st.median(x['r'] for x in s):.2f} doble={sum(x['r']>=2 for x in s)/len(s):.0%} vistas/día={st.median(x['vd'] for x in s):.0f}")
    print('-- los que más superan a su canal'); vis=collections.Counter()
    for x in sorted(G,key=lambda x:-x['r']):
        if x['vd']<(300 if x['subs']<1e5 else 3000) or vis[x['cid']]>=2 or re.search(r'live|en vivo',x['t'],re.I): continue
        vis[x['cid']]+=1; print(f"{x['r']:.1f}x {x['vd']:.0f}/d {x['e']}d {x['d']//60}m {x['subs']//1000}k {x['id']} {x['c'][:20]} | {x['t'][:95]}")
        if sum(vis.values())>=45: break

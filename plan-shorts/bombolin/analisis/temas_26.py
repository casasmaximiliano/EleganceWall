"""Temas y formas de título contra lo normal del mismo canal (75 días). Uso: temas_26.py CARPETA"""
import json,sys,re,statistics as st,datetime as D,collections as C
O=sys.argv[1]; hoy=D.date.today(); ES=re.compile(r"\b(el|la|los|las|de|para|niños|con|del|y|un|una|canción|canciones|capítulo|español)\b",re.I); F=[]
for c in json.load(open(O+'/canales.json')):
    vs=[dict(v,e=(hoy-D.date.fromisoformat(v['f'])).days) for v in c['v'] if v['mfk'] and v['d']>=90]
    vs=[v for v in vs if v['e']>=3]
    if len(vs)<8 or sum(bool(ES.search(v['t'])) for v in vs)<.6*len(vs): continue
    for g,(a,b) in dict(cancion=(90,360),episodio=(360,1500),largo=(1500,99999)).items():
        w=sorted([v for v in vs if a<=v['d']<b],key=lambda v:v['f'])
        for i,v in enumerate(w):
            if v['e']>150: continue
            k=max(0,min(i-6,len(w)-13)); vec=[x['v']/max(1,x['e'])**.5 for j,x in enumerate(w[k:k+13],k) if j!=i]
            if len(vec)<5: continue
            m=st.median(vec)
            if m>0 and v['v']>=100: F.append(dict(id=v['id'],t=v['t'],e=v['e'],d=v['d'],v=v['v'],vd=v['v']/v['e'],r=v['v']/v['e']**.5/m,g=g,c=c['canal'],cid=c['id'],subs=c['subs']))
json.dump(F,open(O+'/filas.json','w'),ensure_ascii=False)
print(len(F),'videos',len({f['cid'] for f in F}),'canales; doble normal',round(sum(f['r']>=2 for f in F)/len(F),2))
T={'dinosaurio':r'dino|t-?rex','monstruo':r'monstruo|fantasma|zombi','miedo/oscuridad':r'miedo|asust|oscur','dormir':r'dormir|duerm|sueño','parque/plaza/tobogán':r'parque|tobog|columpio|resbalad','playa/piscina':r'playa|piscina|alberca|nadar|\bmar\b','escuela':r'escuela|cole\b|clase|maestr','doctor/enfermo':r'doctor|enferm|hospital|vacuna|curita|boo ?boo','perdido/perdida':r'perd','esconderse/escondite':r'escond','atrapado/atascado':r'atrap|atasc|atorad','robo/ladrón/quién':r'rob[oó]|ladr[oó]n|qui[eé]n','bebé':r'beb[eé]','hermano':r'herman','mascota/perrito/gatito':r'mascota|perrit|gatit|cachorr','huevo':r'huevo','sorpresa':r'sorpresa','regalo':r'regalo','helado/dulces':r'helado|dulce|chocolate|caramelo','comida/verdura':r'verdura|comida|fruta|cocin|pizza|pastel','baño/burbujas':r'bañ|burbuja|jab[oó]n','popó/pipí/orinal':r'pop[oó]|pip[ií]|orinal|inodoro','dientes':r'dient','turno/compartir':r'turno|compart','enojo/llanto':r'enoj|llor|berrinche|celos|trist','rescate/ayuda':r'rescat|ayuda|salv','vehículos':r'carro|auto\b|autob|cami[oó]n|tren\b|bombero|polic|ambulanc','carrera':r'carrera|r[aá]pido','lluvia/tormenta':r'lluvi|torment|truen','magia':r'm[aá]gi','superhéroe':r'h[eé]roe','robot':r'robot','espacio':r'espacio|luna|cohete|planeta|alien','pirata/tesoro':r'pirata|tesoro','gigante':r'gigante|enorme','volar':r'volar|vuela','colores':r'color','reyes magos':r'reyes mag','año nuevo':r'año nuevo','navidad':r'navid|santa|noel','juguetes':r'juguet','casa del árbol/casita':r'casita|casa del [aá]rbol','puerta misteriosa/misterio':r'misteri|puerta','accidente/cuidado/peligro':r'cuidado|peligro|accident','cumpleaños':r'cumplea','disfraz':r'disfra','globo':r'globo','pelota':r'pelota|bal[oó]n','mamá/papá/abuela':r'mam[aá]|pap[aá]\b|abuel'}
def med(G,p):
    s=[x for x in G if re.search(p,re.split(r'[|]',x['t'])[0],re.I)]
    # un canal no puede pesar más que otro: mediana por canal
    por=C.defaultdict(list); [por[x['cid']].append(x['r']) for x in s]
    return len(s),len(por),(st.median(st.median(l) for l in por.values()) if por else 0),(sum(x['r']>=2 for x in s)/max(1,len(s)))
for n,f in(('CHICOS (<100 mil), 6 min o más',lambda x:x['subs']<1e5 and x['g']!='cancion'),('CHICOS, canciones y cortos',lambda x:x['subs']<1e5 and x['g']=='cancion'),('GRANDES, 6 min o más',lambda x:x['subs']>=1e5 and x['g']!='cancion')):
    G=[x for x in F if f(x)]; print(f"\n== {n}: {len(G)} videos, doble {sum(x['r']>=2 for x in G)/len(G):.0%}")
    L=sorted([(k,)+med(G,p) for k,p in T.items()],key=lambda x:-x[4])
    print(' · '.join(f"{k}: n{a}/c{b} {m:.2f} {d:.0%}" for k,a,b,m,d in L if b>=5))
G=[x for x in F if x['g']!='cancion' and x['subs']<1e6 and x['r']>=3 and x['vd']>=150 and x['e']<=90 and not re.search(r'en vivo|live|🔴|minutos|hora|recopil|mix|navid|santa',x['t'],re.I)]
vis=C.Counter(); print('\n== capítulos que más superan a su canal')
for x in sorted(G,key=lambda x:-x['r']):
    if vis[x['cid']]>=2: continue
    vis[x['cid']]+=1; print(f"{x['r']:.0f}x {x['vd']:.0f}/d {x['d']//60}m {x['subs']//1000}k {x['id']} {x['c'][:18]} | {x['t'][:90]}")
    if sum(vis.values())>=70: break

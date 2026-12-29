import json,re,statistics as st,collections
R=json.load(open('pares.json'))
def tema(t):
    t=t.lower()
    k=[]
    for n,p in dict(cancion=r'canci[oó]n|canciones|song|música|musica',dinos=r'dinosaur|t-rex|dino\b|🦖|🦕',oscuridad_dormir=r'oscur|dormir|sueño|sleep|dark|monstruo|miedo',compartir=r'compart|turno|share|mi[oa]!',navidad=r'navid|papá noel|santa|christmas|🎄|🎅',clasico=r'pollitos|lobo|cerditos|caperucita|vaca lola|ruedas del|elefante|patito|jingle|burro|chuchu|arroz con|pinocho|cinco|granja',baño_comida=r'baño|helado|dona|pañal|comida|pizza|dientes|diaper',vehiculos=r'carro|coche|polic|bomber|camión|autob|car\b',animales=r'animales|perro|gato|cat\b|dog').items():
        if re.search(p,t):k.append(n)
    return k or ['ninguno']
g=collections.defaultdict(list)
for r in R:
    if 'Bombol' in r['c']:continue
    L=[x for x in r['v'] if x['d']>240 and '2026-11-01'<x['f']<'2026-12-26' and x['k']]
    if len(L)<10:continue
    m=st.median([x['w'] for x in L])
    if m<100:continue
    for x in L:
        for k in tema(x['t']):g[k].append((x['w']/m,x['w'],r['c'],x['t']))
for k,v in sorted(g.items(),key=lambda a:-st.median(x[0] for x in a[1])):print(k,'n',len(v),'can',len({x[2] for x in v}),'rel %.2f'%st.median(x[0] for x in v),'5x: %d%%'%(100*sum(x[0]>5 for x in v)/len(v)),'flojos %d%%'%(100*sum(x[0]<.2 for x in v)/len(v)))
A=[]
for r in R:
    if 'Bombol' in r['c']:continue
    L=[x for x in r['v'] if x['d']>240 and x['f']<'2026-12-26' and x['k'] and x['f']>'2026-10-01']
    if len(L)<8:continue
    m=st.median([x['w'] for x in L])or 1
    A+=[(x['w'],x['w']/m,r['subs'],r['c'],x['d']//60,x['t']) for x in L if x['w']>10000 and x['w']>5*m]
print('EXPLOTARON',len(A))
for a in sorted(A,reverse=True)[:45]:print(a[0],'x%d'%a[1],a[2],a[3][:18],a[4],'min',a[5][:85],sep='|')
# titulo nombra personaje desconocido

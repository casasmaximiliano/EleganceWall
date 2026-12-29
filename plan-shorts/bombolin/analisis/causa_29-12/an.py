import json,statistics as st,datetime as D,collections,math
R=json.load(open('pares.json'));P=lambda s:D.datetime.fromisoformat(s.replace('Z','+00:00'))
rows=[]
for r in R:
    V=sorted([x for x in r['v'] if x['f']>'2026-11-01'],key=lambda x:x['f'])
    L=[x for x in V if x['d']>240 and x['f']<'2026-12-27']
    if len(L)<12:continue
    m=st.median([x['w'] for x in L])
    if m<100:continue
    for i,x in enumerate(L):
        t=P(x['f']);prev=(t-P(L[i-1]['f'])).total_seconds()/3600 if i else None
        sh=sum(1 for y in V if y['d']<=180 and abs((P(y['f'])-t).total_seconds())<12*3600)
        rows.append(dict(c=r['c'],rel=x['w']/m,low=x['w']<.2*m,hot=x['w']>2*m,h=(t.hour-3)%24,gap=prev,sh=sh,d=x['d'],prevrel=(L[i-1]['w']/m if i else None),wd=t.weekday()))
print(len(rows),'videos',len({r['c'] for r in rows}),'canales')
def tab(n,f,L=rows):
    g=collections.defaultdict(list)
    for r in L:
        k=f(r)
        if k is not None:g[k].append(r)
    print('--',n)
    for k in sorted(g):
        x=g[k];print(k,'n',len(x),'can',len({r['c'] for r in x}),'mediana rel %.2f'%st.median(r['rel'] for r in x),'flojos %d%%'%(100*sum(r['low'] for r in x)/len(x)),'exitos %d%%'%(100*sum(r['hot'] for r in x)/len(x)))
for nom,L in (('OTROS',[r for r in rows if 'Bombol' not in r['c']]),('NOSOTROS',[r for r in rows if 'Bombol' in r['c']])):
    print('=====',nom)
    tab('hora AR',lambda r:'%02d-%02d'%(r['h']//4*4,r['h']//4*4+4),L)
    tab('horas desde el largo anterior',lambda r:None if r['gap'] is None else('a<12' if r['gap']<12 else 'b12-20' if r['gap']<20 else 'c20-30' if r['gap']<30 else 'd30-60' if r['gap']<60 else 'e>60'),L)
    tab('shorts a +-12h',lambda r:min(r['sh'],3),L)
    tab('duracion',lambda r:'a4-8' if r['d']<480 else 'b8-12' if r['d']<720 else 'c12-20' if r['d']<1200 else 'd20-40' if r['d']<2400 else 'e40+',L)
    tab('anterior',lambda r:None if r['prevrel'] is None else('flojo' if r['prevrel']<.2 else 'exito' if r['prevrel']>2 else 'normal'),L)
print()
for r in R:
    if r['c'].startswith(('Elementies','Lolo','Domi','El Abuelo','BeBé Fire','Dulces','Cuentos y juegos','Sophia','Cuentos Infantiles Anim','TITILA')):
        L=[x for x in r['v'] if x['d']>240 and x['f']>'2026-11-15'];print('##',r['c'],r['subs'],r['creado'],'largos',len(L),'horas',collections.Counter((P(x['f']).hour-3)%24 for x in L).most_common(3))
        for x in sorted(L,key=lambda x:-x['w'])[:6]:print('  ',x['w'],x['f'][5:10],x['d']//60,'min',x['leng'],x['t'][:90])

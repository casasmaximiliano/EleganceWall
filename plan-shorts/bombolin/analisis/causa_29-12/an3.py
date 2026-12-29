import json,re,statistics as st,collections,math
V=json.load(open('v.json'))
G=re.compile(r'dibujos animados|canci[oó]n|canciones|cuentos? |caricatura|para niños|infantil',re.I)
L=[(int(v['statistics'].get('viewCount',0)),v['snippet']['publishedAt'][:10],v['snippet']['title']) for v in V if v['dur']>240 and v['snippet']['publishedAt']<'2026-12-29']
def res(n,X):
    w=[x[0] for x in X]
    print(n,'n',len(w),'mediana',st.median(w) if w else '-','<250:',sum(x<250 for x in w),'min',min(w) if w else '-')
res('CON tipo',[x for x in L if G.search(x[2])]);res('SIN tipo',[x for x in L if not G.search(x[2])])
for a,b in(('2026-11','2026-12-10'),('2026-12-10','2026-12-30')):
    X=[x for x in L if a<=x[1]<b];res(f' {a}-{b} CON',[x for x in X if G.search(x[2])]);res(f' {a}-{b} SIN',[x for x in X if not G.search(x[2])])
for x in sorted(L,key=lambda x:x[1]):print(x[1],x[0],'CON' if G.search(x[2]) else '-',x[2][:80])
R=json.load(open('pares.json'));dif=[]
c=collections.Counter()
for r in R:
    if 'Bombol' in r['c']:continue
    X=[x for x in r['v'] if x['d']>240 and x['k'] and '2026-10-15'<x['f']<'2026-12-26'];
    if len(X)<10:continue
    m=st.median(x['w'] for x in X)
    if m<100:continue
    a=[x['w'] for x in X if G.search(x['t'])];b=[x['w'] for x in X if not G.search(x['t'])]
    for x in X:c[(bool(G.search(x['t'])),x['w']<.2*m)]+=1;c[(bool(G.search(x['t'])),'5x')]+=x['w']>5*m
    if len(a)>=4 and len(b)>=4:dif.append((r['c'][:25],len(a),st.median(a),len(b),st.median(b)))
print(c)
for d in dif:print(d)

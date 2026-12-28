"""Videos que rinden 10x la mediana de su canal. Uso: python3 radar_outliers.py dir  (dir con videos.json y canales.json de yt_enriquecer.py)"""
import json,re,sys,os,datetime,statistics as st; os.chdir(sys.argv[1]); DESDE=(datetime.date.today()-datetime.timedelta(days=31)).isoformat()
v=json.load(open('videos.json')); c=json.load(open('canales.json'))
g={}
for x in v.values(): g.setdefault((x['canal'],x['dur']>180),[]).append(x)
kw=re.compile(r"pov|you (open|buy|own|start|run)|business|owner|shop|store|restaurant|cafe|gym|laundromat|franchise",re.I)
R=[]
for (ch,lg),L in g.items():
    if len(L)<8: continue
    med=st.median([x['vistas'] for x in L])
    for x in L:
        r=x['vistas']/max(med,100)
        if x['pub']>=DESDE and r>=10 and x['vistas']>=20000 and kw.search(x['titulo']) and x.get('idioma','en') in('en','',None):
            R.append((r,x,med,c.get(ch,{}).get('titulo'),lg))
R.sort(key=lambda t:-t[1]['vistas'])
print(len(R))
for lg in (True,False):
    print('== largos' if lg else '== shorts')
    for r,x,med,n,l in [t for t in R if t[4]==lg][:25]:
        print(f"{x['id']} {x['vistas']:>9} x{r:.0f} {x['pub'][5:10]} {x['dur']}s [{n}] {x['titulo'][:90]}")
print('== POV/you-open largos recientes por vistas')
for x in sorted([x for x in v.values() if x['pub']>=DESDE and x['dur']>180 and re.search(r"\bpov\b|you (open|buy|own|start|run) ",x['titulo'],re.I)],key=lambda x:-x['vistas'])[:20]:
    print(f"{x['id']} {x['vistas']:>8} {x['pub'][5:10]} {x['dur']}s [{c.get(x['canal'],{}).get('titulo')}] {x['titulo'][:90]}")

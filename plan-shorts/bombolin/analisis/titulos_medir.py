"""Qué rasgos del título rinden más que lo normal DENTRO del mismo canal (vistas / mediana de sus vecinos en fecha y duración).
Uso: python3 titulos_medir.py CARPETA"""
import json,sys,re,statistics as st,datetime as D,random,collections
R=json.load(open(sys.argv[1]+'/canales.json')); hoy=D.date(2026,12,23)
ES=re.compile(r"\b(el|la|los|las|de|para|niños|con|del|y|un|una|canción|canciones|capítulo|español)\b",re.I)
F=[]; nc=set()
for c in R:
    vs=[v for v in c['v'] if v['mfk'] and 14<=(hoy-D.date.fromisoformat(v['f'])).days<=500 and v['d']>=90]
    if len(vs)<12 or sum(bool(ES.search(v['t'])) for v in vs)<.6*len(vs): continue
    for g,(a,b) in dict(cancion=(90,360),episodio=(360,1500),largo=(1500,99999)).items():
        w=sorted([v for v in vs if a<=v['d']<b],key=lambda v:v['f'])
        if len(w)<8: continue
        nc.add(c['id'])
        for i,v in enumerate(w):
            k=max(0,min(i-6,len(w)-13)); vec=[x['v'] for j,x in enumerate(w[k:k+13],k) if j!=i]
            m=st.median(vec)
            if m>=50: F.append(dict(v,g=g,r=v['v']/m,c=c['canal'],cid=c['id'],subs=c['subs']))
json.dump(F,open(sys.argv[1]+'/filas.json','w'),ensure_ascii=False)
print('canales en español',len(nc),'videos medidos',len(F),collections.Counter(f['g'] for f in F))
EMO=re.compile('[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50]')
def pr(t): return re.split(r'[|]| - ',t)[0]
RX=lambda p:(lambda t:bool(re.search(p,t,re.I)))
RAS={
 'emoji':lambda t:bool(EMO.search(t)),'2+ emojis':lambda t:len(EMO.findall(t))>=2,'pregunta ¿?':lambda t:'?' in pr(t),'exclamación ¡!':lambda t:'!' in pr(t),
 'exclamación Y pregunta':lambda t:'!' in pr(t) and '?' in pr(t),
 'palabra(s) en MAYÚSCULA (no todo)':lambda t:0<len(re.findall(r'\b[A-ZÁÉÍÓÚÑ]{4,}\b',t))<=3 and not t.isupper(),
 'todo en mayúsculas':lambda t:len(re.findall(r'[A-ZÁÉÍÓÚÑ]',pr(t)))>.8*max(1,len(re.findall(r'[A-Za-zÁÉÍÓÚÑáéíóúñ]',pr(t)))),
 'parte principal ≤ 30 letras':lambda t:len(pr(t).strip())<=30,'parte principal 31-50':lambda t:30<len(pr(t).strip())<=50,'parte principal > 50':lambda t:len(pr(t).strip())>50,
 'título entero > 80':lambda t:len(t)>80,
 'dice NUEVO/estreno':RX(r'nuev[oa]|estreno'),'dice minutos/hora':RX(r'\b\d+ ?(min|hora|hr)|\bhora'),'episodio/capítulo completo':RX(r'cap[ií]tulos? complet|episodios? complet'),
 'número de episodio':RX(r'(ep\.?|episodio|cap[ií]tulo) ?\d+|T\d+ ?E\d+'),'dibujos animados/caricaturas':RX(r'dibujos animados|caricatura'),'canción(es)':RX(r'canci[oó]n'),'para niños':RX(r'para niñ|infantil'),
 'aprende/aprender':RX(r'aprend'),'en primera persona (mi, me, quiero)':lambda t:bool(re.search(r'\b(mi|mis|me|quiero|soy|tengo)\b',pr(t),re.I)),'empieza con NO / No':RX(r'^\W*no\b'),
 'peligro/cuidado/ayuda':RX(r'cuidado|peligro|ayuda|rescat|socorro|salv'),'algo se rompe/pierde/escapa':RX(r'romp|perd|escap|desaparec|rob[oó]'),
 'bebé':RX(r'beb[eé]'),'mamá/papá/familia':RX(r'mam[aá]|pap[aá]\b|famil|abuel'),'enfermo/doctor/boo boo':RX(r'enferm|doctor|curita|boo ?boo|hospital|vacuna|fiebre'),
 'baño/dientes/pañal/popó':RX(r'bañ[oa]|dient|pañal|pop[oó]|pip[ií]|lava'),'dormir/sueño/noche':RX(r'dorm|sueñ|noche|cuna'),'miedo/monstruo':RX(r'miedo|monstruo|fantasma|asust|oscur'),
 'enojo/llorar/emociones':RX(r'enoj|llor|emoci|trist|berrinche|celos'),'compartir/turno/modales':RX(r'compart|turno|modales|por favor|gracias|obedec'),
 'comida':RX(r'comida|helado|pastel|dulce|verdura|fruta|pizza|galleta|chocolate|hambre|cocin'),'animales':RX(r'animal|perr|gat|vaca|poll|pato|le[oó]n|caball|cerd|oso\b|elefant'),
 'dinosaurio':RX(r'dino|t-?rex'),'vehículos':RX(r'auto|carro|cami[oó]n|tren|bus\b|avi[oó]n|coche|tractor|ambulanc|polic|bomber'),'colores/números/formas':RX(r'color|n[uú]mero|forma|letra|vocal|abc|contar'),
 'juguetes/juego/parque':RX(r'juguet|jugar|juego|parque|tobog|columpio|piscina'),'Navidad':RX(r'navid|santa|noel|villancic|reyes magos'),'Año Nuevo':RX(r'año nuevo|fuegos artif'),'Halloween':RX(r'hallow|calabaz|bruj'),
 'regalo/sorpresa/cumpleaños':RX(r'regalo|sorpresa|cumplea'),'magia/princesa/superhéroe':RX(r'm[aá]gi|princes|hero[eí]|h[eé]roe|hada'),'escuela':RX(r'escuela|cole\b|clase|maestr'),
}
def med(g,fn):
    por=collections.defaultdict(lambda:([],[]))
    for f in g: por[f['cid']][0 if fn(f['t']) else 1].append(f['r'])
    si=[r for a,b in por.values() for r in a]; 
    d=[(st.median(a)/max(.01,st.median(b))) for a,b in por.values() if len(a)>=3 and len(b)>=3]
    return len(si),(st.median(si) if si else 0),(sum(r>=2 for r in si)/max(1,len(si))),len(d),(st.median(d) if d else 0),(sum(x>1 for x in d)/max(1,len(d)))
for g in('episodio','largo','cancion'):
    G=[f for f in F if f['g']==g]; print(f"\n== {g}: {len(G)} videos, {len({f['cid'] for f in G})} canales; ≥2x normal: {sum(f['r']>=2 for f in G)/len(G):.0%}")
    L=[(n,)+med(G,fn) for n,fn in RAS.items()]
    for x in sorted(L,key=lambda x:-x[5]):
        if x[1]>=25: print(f"{x[0]:38s} n={x[1]:5d} rend={x[2]:.2f} exitos={x[3]:.0%} | canales={x[4]:3d} con/sin={x[5]:.2f} mejor_en={x[6]:.0%}")

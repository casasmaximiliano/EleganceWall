"""Búsqueda diaria (barata): qué funciona HOY en dibujos para niños, y qué hacen esos videos por dentro.
Uso: python3 diario.py CARPETA_TEMPORAL [--sin-mirar]
1) Busca videos infantiles nuevos (últimos 21 días) y los ordena por vistas POR DÍA, con lugar aparte para los canales chicos.
2) Mira los primeros 3 minutos de los 3 mejores que no miramos nunca (mirar_videos.py).
3) Lee los números públicos de nuestros últimos videos.
Escribe diario/AAAA-MM-DD.json y agrega lo visto a diario/vistos.json. El texto con conclusiones lo escribe quien lo ejecuta.
Cuota de YouTube: 8 búsquedas por día (unas 830 de 10 000 unidades). Tarda de 2 a 5 minutos."""
import datetime as D,json,os,sys
from concurrent.futures import ThreadPoolExecutor as T
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,B)
from leer import g,seg
NUESTRO="UCw5O90fmJjZODpO6QsbT2ZQ"
TEMAS=["dibujos animados para niños","canciones infantiles 3D","dinosaurios para niños dibujos","caricaturas para niños pequeños","cuentos animados para niños","dibujos animados bebés graciosos",
 "dibujos animados sin diálogos","canción infantil buenos hábitos","dibujos animados miedo oscuridad niños","dibujos animados plaza tobogán niños","familia dedo canción","dibujos animados monstruos niños","rescate carros dibujos niños","animales granja canción niños","dibujos animados comida helado niños","escuela primer día dibujos niños"]
hoy=D.date.today(); dia=hoy.isoformat(); n=hoy.toordinal()
temas=[TEMAS[(n*4+k)%len(TEMAS)] for k in range(4)]          # cuatro temas por día; la lista entera cada cuatro días
def busca(a):
    q,dur=a
    try: return [i["id"]["videoId"] for i in g("search",part="snippet",q=q,type="video",order="viewCount",videoDuration=dur,publishedAfter=(hoy-D.timedelta(21)).isoformat()+"T00:00:00Z",relevanceLanguage="es",regionCode="MX",maxResults=50)["items"]]
    except Exception as e: print("AVISO: falló la búsqueda",q,str(e)[:80]); return []
def fila(v,cs):
    c=cs.get(v["snippet"]["channelId"],{}); f=v["snippet"]["publishedAt"][:10]; w=int(v["statistics"].get("viewCount",0)); d=max(1,(hoy-D.date.fromisoformat(f)).days)
    return dict(id=v["id"],titulo=v["snippet"]["title"],fecha=f,dur=seg(v["contentDetails"].get("duration","PT0S")),vistas=w,por_dia=round(w/d),canal=v["snippet"]["channelTitle"],cid=v["snippet"]["channelId"],subs=int(c.get("statistics",{}).get("subscriberCount",0)),creado=c.get("snippet",{}).get("publishedAt","")[:7])
def pide(ids):
    vs=[]
    for i in range(0,len(ids),50): vs+=g("videos",part="snippet,statistics,contentDetails,status",id=",".join(ids[i:i+50]))["items"]
    return vs
def main():
    tmp=sys.argv[1]; os.makedirs(tmp,exist_ok=True); os.makedirs(B+"/diario",exist_ok=True)
    fv=B+"/diario/vistos.json"; vistos=json.load(open(fv)) if os.path.exists(fv) else []
    ids=set()
    with T(8) as p:
        for r in p.map(busca,[(q,d) for q in temas for d in ("medium","long")]): ids|=set(r)
    vs=[v for v in pide(list(ids)) if v["status"].get("madeForKids")]; ch=list({v["snippet"]["channelId"] for v in vs}); cs={}
    for i in range(0,len(ch),50):
        for c in g("channels",part="snippet,statistics",id=",".join(ch[i:i+50]))["items"]: cs[c["id"]]=c
    R=sorted((fila(v,cs) for v in vs),key=lambda r:-r["por_dia"])
    def uno(L,k):
        o=[]; c=set()
        for r in L:
            if r["cid"] not in c: c.add(r["cid"]); o.append(r)
        return o[:k]
    chicos=uno([r for r in R if r["subs"]<100000],12); grandes=uno([r for r in R if r["subs"]>=100000],12)
    mirados=[]
    if "--sin-mirar" not in sys.argv:
        from mirar_videos import mirar,medidas
        L=[r for r in chicos if r["id"] not in vistos][:2]+[r for r in grandes if r["id"] not in vistos][:1]
        with T(3) as p:
            for r,d in zip(L,p.map(lambda r:mirar(r["id"],tmp),L)):
                if d:
                    mirados.append(dict(r,medidas=medidas(d),**{k:d[k] for k in ("primeros_10s","gancho","estructura_repetida","por_que_mudo","resumen","lo_mejor","lo_peor")},acciones=[f'{a["s"]:.0f} s: {a["quien"]}: {a["accion"]}' for a in d["acciones"]][:25],frases=[f["texto"] for f in d["frases"]][:15])); vistos.append(r["id"])
                else: print("AVISO: no se pudo mirar",r["titulo"])
    x=[a["contentDetails"]["videoId"] for a in g("playlistItems",part="contentDetails",playlistId="UU"+NUESTRO[2:],maxResults=15)["items"]]
    nuestros=[fila(v,{}) for v in pide(x)]; c=g("channels",part="statistics",id=NUESTRO)["items"][0]["statistics"]
    json.dump(dict(dia=dia,temas=temas,canal=c,nuestros=nuestros,chicos=chicos,grandes=grandes,mirados=mirados),open(f"{B}/diario/{dia}.json","w"),ensure_ascii=False,indent=1)
    json.dump(vistos,open(fv,"w"))
    print("Temas:",", ".join(temas)); print("Canal:",c)
    for t,L in (("CHICOS",chicos),("GRANDES",grandes),("NUESTROS",nuestros)):
        print("\n"+t)
        for r in L: print(r["por_dia"],"por día |",r["vistas"],"|",f'{r["dur"]//60}:{r["dur"]%60:02d}',"|",r["canal"][:22],r["subs"],r["creado"],"|",r["titulo"][:80])
    for m in mirados: print("\nMIRADO:",m["titulo"][:80],m["medidas"],"\n ",m["primeros_10s"],"\n ",m["gancho"],"\n ",m["lo_mejor"])
if __name__=="__main__": main()

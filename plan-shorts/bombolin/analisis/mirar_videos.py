"""Mira de verdad videos públicos de YouTube (Gemini) y anota, con segundos, cortes, lugares, acciones, frases, sonidos y bromas.
Uso: python3 mirar_videos.py CARPETA ID [ID…]      → CARPETA/r_ID.json y una tabla por minuto
Mira los primeros 180 s. La clave la pone el proxy del entorno. Unos 22 000 tokens y 1 a 3 minutos por video."""
import json,os,sys,time,urllib.error,urllib.request
from concurrent.futures import ThreadPoolExecutor as T
def ver(url,preg,a=0,b=180,modelo="gemini-3.5-flash",fps=None,esquema=None,t=110):
    vm=dict(start_offset=f"{a}s",end_offset=f"{b}s")
    if fps: vm["fps"]=fps
    gc=dict(temperature=0)
    if esquema: gc.update(response_mime_type="application/json",response_schema=esquema)
    q=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent",json.dumps(dict(contents=[dict(parts=[dict(file_data=dict(file_uri=url),video_metadata=vm),dict(text=preg)])],generationConfig=gc)).encode(),{"Content-Type":"application/json"})
    try:
        r=json.load(urllib.request.urlopen(q,timeout=t)); return "".join(p.get("text","") for p in r["candidates"][0]["content"]["parts"]), r.get("usageMetadata",{}).get("totalTokenCount")
    except urllib.error.HTTPError as e: return "ERROR %d %s"%(e.code,e.read()[:300].decode(errors="replace")),0
    except Exception as e: return "ERROR "+str(e)[:200],0
num=dict(type="NUMBER"); mmss=dict(type="STRING",description="tiempo MM:SS, por ejemplo 01:07"); ent=dict(type="INTEGER"); tx=dict(type="STRING")
E=dict(type="OBJECT",properties=dict(
 planos=dict(type="ARRAY",items=mmss,description="momento MM:SS de cada corte o cambio de plano"),
 lugares=dict(type="ARRAY",items=dict(type="OBJECT",properties=dict(s=mmss,lugar=tx),required=["s","lugar"])),
 acciones=dict(type="ARRAY",items=dict(type="OBJECT",properties=dict(s=mmss,quien=tx,accion=tx,tipo=dict(type="STRING",enum=["salta","corre","gira","baila","cae_o_choca","come","llora","rie","grita_o_susto","festeja","trepa_o_tobogan","persigue","agarra_o_usa_objeto","transforma_o_magia","abraza","otra"])),required=["s","quien","accion","tipo"]),description="toda acción FÍSICA visible y grande; no cuenta hablar, parpadear ni balancearse en el lugar"),
 frases=dict(type="ARRAY",items=dict(type="OBJECT",properties=dict(s=mmss,texto=tx,cantado=dict(type="BOOLEAN")),required=["s","texto","cantado"])),
 sonidos=dict(type="ARRAY",items=dict(type="OBJECT",properties=dict(s=mmss,sonido=tx),required=["s","sonido"]),description="efectos de sonido, no música ni voz"),
 bromas=dict(type="ARRAY",items=dict(type="OBJECT",properties=dict(s=mmss,broma=tx),required=["s","broma"])),
 segundos_quietos=dict(type="NUMBER",description="segundos en que los personajes solo están parados hablando o quietos"),
 primer_problema_s=mmss, primeros_10s=tx, se_entiende_mudo=dict(type="INTEGER",description="0 a 10: cuánto se entiende y divierte SIN sonido"), por_que_mudo=tx, tamano_personajes=tx, colores_fondo=tx, estructura_repetida=tx, gancho=tx, resumen=tx, lo_mejor=tx, lo_peor=tx),
 required=["planos","lugares","acciones","frases","sonidos","bromas","segundos_quietos","primer_problema_s","primeros_10s","se_entiende_mudo","por_que_mudo","tamano_personajes","colores_fondo","estructura_repetida","gancho","resumen","lo_mejor","lo_peor"])
P="Eres un analista de animación infantil muy exacto. Mira y escucha estos primeros 3 minutos (0 a 180 s). Anota con su tiempo en formato MM:SS, sin saltarte ningún tramo hasta 03:00, TODOS los cortes de plano, cambios de lugar, acciones físicas, frases dichas o cantadas, efectos de sonido y bromas. Todo en español. Sé severo y no inventes: si no lo ves, no lo pongas."

def seg(t):
    a=str(t).strip().split(":")
    try: return sum(float(x)*60**k for k,x in enumerate(reversed(a)))
    except ValueError: return 999.0
def arregla(L): return [seg(e) if isinstance(e,str) else dict(e,s=seg(e["s"])) for e in L]
def mirar(i,carpeta,extra=None):
    o=f"{carpeta}/r_{i}.json"
    if os.path.exists(o): d=json.load(open(o))
    else:
        d=None
        for k in range(8):
            r,tk=ver("https://www.youtube.com/watch?v="+i,P,0,180,("gemini-3.5-flash","gemini-3.5-flash","gemini-3-flash-preview")[k%3],esquema=E,t=280)
            try: d=json.loads(r); break
            except Exception: time.sleep(20 if "429" in r or "503" in r else 3)
        if d is None: return None
        d.update(id=i,**(extra or {})); json.dump(d,open(o,"w"),ensure_ascii=False)
    for k in ("planos","lugares","acciones","frases","sonidos","bromas"): d[k]=[e for e in arregla(d[k]) if (e if isinstance(e,float) else e["s"])<=181]
    return d
def medidas(d,dur=180):
    m=dur/60; p=sorted(set([0.0]+d["planos"]+[dur])); h=max(b-a for a,b in zip(p,p[1:]))
    A=sorted(a["s"] for a in d["acciones"]); q=[0]+A+[dur]
    return dict(corte_cada=round(dur/max(1,len(p)-1),1),plano_mas_largo=round(h),acc_min=round(len(A)/m,1),tipos=len({a["tipo"] for a in d["acciones"]}),sin_accion_max=round(max(b-a for a,b in zip(q,q[1:]))),lugares=len({l["lugar"] for l in d["lugares"]}),frases_min=round(len(d["frases"])/m,1),pal_min=round(sum(len(f["texto"].split()) for f in d["frases"])/m),cantado=round(100*sum(f["cantado"] for f in d["frases"])/max(1,len(d["frases"]))),son_min=round(len(d["sonidos"])/m,1),bromas=len(d["bromas"]),quietos=round(d["segundos_quietos"]),problema_s=round(seg(d["primer_problema_s"])),mudo=d["se_entiende_mudo"])
if __name__=="__main__":
    c=sys.argv[1]; os.makedirs(c,exist_ok=True)
    with T(4) as p:
        for i,d in zip(sys.argv[2:],p.map(lambda i:mirar(i,c),sys.argv[2:])): print(i,medidas(d) if d else "NO SE PUDO MIRAR",flush=True)

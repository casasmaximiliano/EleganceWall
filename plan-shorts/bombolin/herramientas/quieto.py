# Por escena: qué hace cada uno en cada frase («.» = quieto, «*» = reacción sola). Uso: quieto.py DIA (desde plan-shorts/bombolin, con env_motor)
import sys; sys.path.insert(0,"episodios")
import taller as T, acciones as AC
import os; S=os.environ["BOMBOLIN_BASE"].rstrip("/")+"/" if os.environ.get("BOMBOLIN_BASE") else "/tmp/claude-0/s/127443299000/scratchpad/"
d=int(sys.argv[1]); segs,ev,tot=T._armar(d,S+"voces",S+f"cache{d}")
import programa as PG
for si,sg in enumerate(segs):
    mu=sg.get("mundo")
    if not mu or sg.get("clip") or not sg.get("key"): continue
    es=[e for e in ev if e["seg"]==si]
    if len(es)<3: continue
    n=len(es); st=sg.get("stage") or []
    print(f'## {sg["key"]} t={sg["t0"]:.0f} {sg["theme"]}')
    print("  ", " / ".join(f'{i}{e["sp"][:6]}:{e["text"][:34]}' for i,e in enumerate(es)))
    for p in mu["pos"]:
        w=p["who"]; r=[]
        for f in range(n):
            a=[it["que"] for it in st if it.get("mode")=="accion" and it.get("who")==w and not it.get("reac") and it.get("frm",0)<=f<=(it.get("hasta") if isinstance(it.get("hasta"),int) else it.get("frm",0))]
            wk=[1 for it in mu["walk"] if it["who"]==w and it.get("frm",0)==f]
            x=[it for it in st if it.get("who")==w and it.get("reac") and it["frm"]==f]
            r.append((a[0][:6] if a else "camina" if wk else "*"+x[0]["que"][:4] if x else "habla" if es[f]["sp"]==w else "."))
        print("    ",w,p.get("at"),r)

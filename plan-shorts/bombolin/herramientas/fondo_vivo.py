# TEMA VISTA SALIDA.png|.mp4 x0,y0,x1,y1(fracciones) t1 t2… | desde-hasta : fondo con vida, sin personajes
import sys,os; sys.path.insert(0,"episodios")
import episode as E, mundo as MW, numpy as np, subprocess, time
from PIL import Image
tema,vn,out=sys.argv[1:4]; rx=[float(q) for q in sys.argv[4].split(",")]
W,H=int(os.environ.get("AN","1280")),int(os.environ.get("AL","720")); C=[c for c in vars(E).values() if isinstance(c,type) and hasattr(c,"mundo_bg")][0]
P=C.__new__(C); P.W,P.H=W,H; P._mbg={}; P._seg_luz=None; P._todo_stage=[]; P._si=0
V=MW.Vista(f"{os.environ['BOMBOLIN_VISTAS']}/{tema}_{vn}.json"); ox=0.0
P.mcur=dict(V=V,vn=vn,ox=ox,D=V.depth(W,H,ox),esc=type("X",(),dict(theme=tema,sigue=lambda s,v:False))())
win=(rx[0]*W,rx[1]*H,rx[2]*W,rx[3]*H)
def cu(tt):
    big,ks=P.mundo_bg(tema,vn,V,ox)
    fr=big.crop(tuple(int(round(v*ks)) for v in win)).resize((W,H),Image.BILINEAR)
    fr=P._viento(fr,tema,win,tt); fr=P._lava(fr,tema,big,win,tt) if hasattr(P,"_lava") else fr
    fr=P._fuego(fr,tema,big,win,tt).convert("RGB"); P._luces(fr,tema,vn,big,ks,win,tt); return fr
if out.endswith(".mp4"):
    a,b=(float(q) for q in sys.argv[5].split("-")); p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 20 -pix_fmt yuv420p {out}".split(),stdin=subprocess.PIPE)
    for k in range(int((b-a)*30)): p.stdin.write(np.asarray(cu(a+k/30)).tobytes())
    p.stdin.close(); p.wait()
else:
    ts=[float(q) for q in sys.argv[5:]]; n=2; im=Image.new("RGB",(n*900,-(-len(ts)//n)*506))
    for k,t in enumerate(ts):
        a=time.time(); im.paste(cu(t).resize((900,506)),((k%n)*900,k//n*506)); print(round(time.time()-a,2),end=" ")
    im.save(out)

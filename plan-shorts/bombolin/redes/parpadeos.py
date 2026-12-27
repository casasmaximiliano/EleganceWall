"""Busca parpadeos de cámara: recorre la cámara de cada cuadro sin dibujar todo (solo alrededor de cada corte)."""
import sys,os
sys.path.insert(0,'redes'); import corto as C
n=int(sys.argv[1]); c=C.Corto(n,sys.argv[2],sys.argv[3]); mal=0
for sg in c.segs[1:]:
    f=int(sg["t0"]*60); v=[]
    for fi in range(f-1,f+6):
        c.P.frame(fi,None); v.append(tuple(round(float(x),2) for x in c.P._cam_now))
    d=[abs(a[0]-b[0])+abs(a[1]-b[1])+800*abs(a[2]-b[2]) for a,b in zip(v,v[1:])]
    if sum(x>15 for x in d)>1: mal+=1; print(n,round(sg["t0"],2),v)
print(n,"PARPADEOS",mal)

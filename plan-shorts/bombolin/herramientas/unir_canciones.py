"""Une las canciones ya comprimidas: recorta los finales mudos (sin recomprimir) y pone campanitas en los carteles con intro callada."""
import subprocess as sp,numpy as np
S='/tmp/claude-0/s/127443299000/scratchpad/c27/'; B='/home/user/EleganceWall/plan-shorts/bombolin/'; SR=48000
fin=dict(navidad=85.10,noel=81.0,galletas=93.25,luces=92.9,volar=93.15,adorno=92.65,achis=87.1,muneco=95.55,regalos=103.1)
callada={"navidad","noel","luces","volar","adorno"}
def au(p): return np.frombuffer(sp.run(["ffmpeg","-v","error","-i",p,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
ch=au(B+'sfx/brillito.mp3'); ch=ch/np.abs(ch).max()*0.42; ch=ch[:int(2.4*SR)]; k=int(.5*SR); ch[-k:]*=np.linspace(1,0,k)[:,None]; print('campanita',len(ch)/SR)
L=open(S+'l27.txt','w'); A=[]; t=0
for i,e in fin.items():
    h=S+f'h_{i}.mp4'
    pts=[float(x.strip(',')) for x in sp.run(["ffprobe","-v","error","-select_streams","v","-show_entries","packet=pts_time","-of","csv=p=0",h],capture_output=True,text=True).stdout.split()]
    f=np.round(np.array(pts)*60).astype(int); f-=f.min(); mx=np.maximum.accumulate(f)
    n=round((e+.4 if i!='regalos' else e+1.5)*60); n=min(n,len(f))
    while mx[n-1]!=n-1: n+=1
    c=S+f'c_{i}.mp4'; sp.run(["ffmpeg","-nostdin","-v","error","-y","-i",h,"-an","-c","copy","-frames:v",str(n),"-tag:v","hvc1",c],check=True); L.write(f"file '{c}'\n")
    x=au(B+f'canciones/{i}/cancion.mp3'); m=n*SR//60; x=np.pad(x,((0,max(0,m-len(x))),(0,0)))[:m]; q=int(.25*SR); x[-q:]*=np.linspace(1,0,q)[:,None]
    if i in callada: x[:len(ch)]+=ch
    A.append(np.clip(x*0.95,-1,1)); print(f'{int(t//60)}:{int(t%60):02d}',i,n); t+=n/60
L.close(); a=np.concatenate(A); sp.run(["ffmpeg","-nostdin","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","2","-i","-",S+"a27.wav"],input=a.astype(np.float32).tobytes(),check=True)
sp.run(["ffmpeg","-nostdin","-v","error","-y","-f","concat","-safe","0","-i",S+"l27.txt","-i",S+"a27.wav","-map","0:v","-map","1:a","-c:v","copy","-tag:v","hvc1","-c:a","aac","-b:a","192k","-movflags","+faststart",S+"Bombolin_Canciones_Navidad.mp4"],check=True); print('total',t)

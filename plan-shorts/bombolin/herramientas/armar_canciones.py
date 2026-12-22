"""armar27.py prep|comp ID … : prep = pega los tramos corregidos; comp = comprime a HEVC y mide SSIM. unir = todo junto."""
import sys,subprocess as sp,glob,os,re
S='/tmp/claude-0/s/127443299000/scratchpad/c27/'
CAN='/home/user/EleganceWall/plan-shorts/bombolin/canciones/'
ORD="navidad noel galletas luces volar adorno achis muneco regalos".split()
def nf(p): return int(sp.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=nb_frames","-of","csv=p=0",p],capture_output=True,text=True).stdout.strip().strip(','))
def orig(i): return S+(f'fin_{i}.mp4' if glob.glob(S+i+'_p*.mp4') else f'{i}.mp4')
m=sys.argv[1]
if m=='prep':
    for i in sys.argv[2:]:
        ps=sorted((round(float(re.search(r'_p([\d.]+)\.mp4',p)[1])*60),p) for p in glob.glob(S+i+'_p*.mp4'))
        if not ps: continue
        n=nf(S+i+'.mp4'); segs=[];c=0
        for a,p in ps: segs+= [(0,c,a)]; k=len([x for x in segs]); segs+=[(p,0,nf(p))]; c=a+nf(p)
        segs+=[(0,c,n)]; ins=[S+i+'.mp4']+[p for _,p in ps]; L=open(S+f'lp_{i}.txt','w')
        for k,(p,a,b) in enumerate(segs):
            src=ins[0] if p==0 else p; o=S+f'tr_{i}_{k:02d}.mp4'
            sp.run(["ffmpeg","-nostdin","-v","error","-y","-ss",f"{max(0,a/60-0.004):.4f}","-i",src,"-an","-frames:v",str(b-a),"-c:v","libx264","-threads","2","-preset","veryfast","-crf","15","-g","120","-pix_fmt","yuv420p",o],check=True)
            assert nf(o)==b-a,(o,nf(o),b-a); L.write(f"file '{o}'\n")
        L.close(); sp.run(["ffmpeg","-nostdin","-v","error","-y","-f","concat","-safe","0","-i",S+f'lp_{i}.txt',"-c","copy",S+f'fin_{i}.mp4'],check=True)
        print(i,n,nf(S+f'fin_{i}.mp4'))
elif m=='comp':
    for i in sys.argv[2:]:
        o=orig(i); h=S+f'h_{i}.mp4'
        if not os.path.exists(h):
            sp.run(["ffmpeg","-nostdin","-v","error","-y","-i",o,"-an","-c:v","libx265","-preset","fast","-crf","25","-g","120","-x265-params","log-level=error:pools=2:open-gop=0","-tag:v","hvc1","-pix_fmt","yuv420p",S+f't_{i}.mp4'],check=True); os.rename(S+f't_{i}.mp4',h)
        st=S+f'ss_{i}.txt'
        sp.run(["ffmpeg","-nostdin","-v","error","-i",h,"-i",o,"-lavfi",f"[0:v]setpts=N/60/TB,scale=1280:-2[a];[1:v]setpts=N/60/TB,scale=1280:-2[b];[a][b]ssim=stats_file={st}","-f","null","-"],check=True)
        v=[float(x) for x in re.findall(r'All:([\d.]+)',open(st).read())]; s=[sum(v[k:k+60])/len(v[k:k+60]) for k in range(0,len(v),60)]
        print(i,'SSIM %.3f peor %.3f'%(sum(v)/len(v),min(s)),'MB %.1f'%(os.path.getsize(h)/1e6),nf(h),nf(o),flush=True)
elif m=='unir':
    t=0; L=open(S+'lista.txt','w'); w=[]
    for i in ORD:
        n=nf(S+f'h_{i}.mp4'); d=n/60; L.write(f"file 'h_{i}.mp4'\n"); a=S+f'a_{i}.wav'
        sp.run(["ffmpeg","-nostdin","-v","error","-y","-i",CAN+i+"/cancion.mp3","-af",f"aresample=48000,apad,atrim=0:{d:.6f},afade=t=out:st={d-0.5:.3f}:d=0.5","-ac","2",a],check=True); w.append(a)
        print(f'{int(t//60)}:{int(t%60):02d}',i); t+=d
    L.close(); open(S+'la.txt','w').write(''.join(f"file '{x}'\n" for x in w))
    sp.run(["ffmpeg","-nostdin","-v","error","-y","-f","concat","-safe","0","-i",S+"lista.txt","-f","concat","-safe","0","-i",S+"la.txt","-map","0:v","-map","1:a","-c:v","copy","-tag:v","hvc1","-c:a","aac","-b:a","192k","-movflags","+faststart",S+"Bombolin_Canciones_Navidad.mp4"],check=True)
    print('total',t)

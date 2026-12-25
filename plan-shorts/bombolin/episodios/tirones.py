"""Busca tirones de cámara (se va y vuelve en menos de 0,4 s): python3 tirones.py VIDEO.mp4

Los de «y» suelen ser el golpe de zoom de cada frase o el baile; los de «x» hay que mirarlos."""
import subprocess,numpy as np,cv2,sys
from multiprocessing import Pool
V = sys.argv[1]
N = int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=nb_frames', '-of', 'csv=p=0', V], capture_output=True, text=True).stdout.strip().strip(','))
cv2.setNumThreads(1)
def job(k):
    a=k*(N//4); n=N//4+20
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{max(0,a/60-0.002):.5f}','-i',V,'-frames:v',str(n),'-vf','scale=640:360,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
    w=cv2.createHanningWindow((640,130),cv2.CV_32F); pr=None; out=[]
    while 1:
        b=p.stdout.read(640*360)
        if len(b)<640*360: break
        c=np.frombuffer(b,np.uint8).reshape(360,640)[:130].astype(np.float32)
        if pr is not None:
            (x,y),r=cv2.phaseCorrelate(pr,c,w); out.append((x*4,y*4,r))
        pr=c
    return a,out
if __name__=='__main__':
    d={}
    for a,o in Pool(4).map(job,range(4)):
        for j,v in enumerate(o): d[a+j]=v
    n=max(d)+1; x=np.array([d[i][0] if d[i][2]>0.15 and abs(d[i][0])<60 else 0 for i in range(n)])
    y=np.array([d[i][1] if d[i][2]>0.15 and abs(d[i][1])<60 else 0 for i in range(n)])
    for nom,z in(('x',x),('y',y)):
        ult=-99
        for i in range(n-24):
            for L in (6,12,18,24):
                c=np.cumsum(z[i:i+L]); m=np.abs(c).max()
                if m>16 and abs(c[-1])<m*0.25 and i-ult>30:
                    print(nom,f'{int(i/60//60)}:{i/60%60:05.2f}',i,'amplitud',round(float(m)),'px en',L,'cuadros'); ult=i; break

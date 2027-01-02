"""Montaje v2: todo a 1x menos el drenado (5x). C0284-C0299 traen 12 imagenes reales/s: se quitan copias y RIFE crea la intermedia."""
import sys; sys.path[:0]=['v2','.']
import subprocess,numpy as np,cv2
from concurrent.futures import ProcessPoolExecutor
from nitidez import nitido
from final9 import fase
import rife
W,H=1080,1920; F='24000/1001'
# clip, inicio, fin, velocidad, (clip, inicio) del audio, disolvencia con el anterior
E=[('285',26.6,27.5,1,('285',33),0),('286',5.0,7.2,1,0,0),('289',9.4,11.4,1,0,0),('290',1.2,3.3,1,0,0),('291',10.9,16.9,1,0,0),('291',21.4,22.7,1,0,1),
('292',1.6,3.4,1,0,0),('293',51.2,52.8,1,0,0),('295',10.8,12.3,1,0,1),('296',4.0,6.4,1,0,0),('297',1.5,3.9,1,0,0),('298',6.4,9.5,1,0,0),
('300',1.8,3.9,1,0,0),('299',4.0,6.4,1,('300',4.3),0),('302',6.3,9.0,1,0,0),('303',.8,4.8,1,0,0),('304',2.2,6.4,1,0,0),('304',11.6,26.6,5,('304',17),1),('305',6.5,9.9,1,0,0),('307',2.9,6.6,1,0,0),('307',9.8,13.65,1,0,1)]
def seg(i):
    cv2.setNumThreads(1); n,s,e,v,au,_=E[i]; s0=s; fr=round((e-s)/v*24000/1001); d=fr*1001/24000; dup=int(n)<=299; an,a0=au or (n,s0)
    if dup:
        if fase(n,s)[0]: s=round(s-1001/24000,4)
        assert fase(n,s)[0]==0; net=rife.red(1)
    paso=2 if dup else v
    r=subprocess.Popen(['ffmpeg','-v','error','-threads','1','-ss',str(s),'-i',f'raw/C0{n}.MP4','-vf',f"select='not(mod(n,{paso}))',hqdn3d=1:1:3.2:4,scale=in_color_matrix=bt709:in_range=tv,format=gbrp16le,lut3d=v2/luts/{n}.cube:interp=tetrahedral,format=bgr48le",'-fps_mode','passthrough','-f','rawvideo','-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    baja=",volume=0.12:enable='between(t,0.4,0.9)'" if n=='300' else ''
    w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr48le','-s',f'{W}x{H}','-r',F,'-i','-','-ss',str(a0),'-t',str(d+1),'-i',f'raw/C0{an}.MP4','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv:sws_dither=ed,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709',
      '-af',f'aresample=48000,highpass=f=110,afftdn=nf=-45:nr=14{baja},volume=9dB,alimiter=limit=0.5:level=0,atrim=0:{d},afade=t=in:d=0.05,afade=t=out:st={d-.08}:d=0.08,apad=whole_dur={d}','-c:v','libx264','-threads','2','-preset','veryfast','-crf','10','-ac','2','-c:a','pcm_s16le',f'v2/b/{i:02d}.mov'],stdin=subprocess.PIPE)
    def rd():
        b=r.stdout.read(W*H*6); return np.frombuffer(b,np.uint16).reshape(H,W,3) if len(b)==W*H*6 else None
    u=[rd(),rd()]; k=0
    for j in range(fr):
        q=j//2 if dup else j
        while k<q:
            z=rd(); u=[u[1],z if z is not None else u[1]]; k+=1
        w.stdin.write((nitido(rife.medio(net,*u),.95) if dup and j%2 else nitido(u[0],.75)).tobytes())
    w.stdin.close(); w.wait(); r.kill(); return f'{i:02d} {n} {fr} {d:.2f}'
if __name__=='__main__':
    O=sorted(map(int,sys.argv[1:]) if sys.argv[1:] else range(len(E)),key=lambda i:-(E[i][2]-E[i][1])/E[i][3]*(3 if int(E[i][0])<=299 else 1))
    with ProcessPoolExecutor(4) as x:
        for l in x.map(seg,O): print(l,flush=True)

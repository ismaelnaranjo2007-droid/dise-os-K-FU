"""C0284-C0298 vienen con cada cuadro repetido (12 imagenes reales/s). Quita copias y crea el cuadro intermedio con flujo optico."""
from nitidez import nitido
import subprocess,numpy as np,cv2,re,sys
from concurrent.futures import ProcessPoolExecutor
W,H=1080,1920; F='24000/1001'
def mid(a,b):
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(1)
    s=(W//2,H//2); c=cv2.createCLAHE(3,(8,8))
    g=[c.apply(cv2.resize(cv2.cvtColor((x>>8).astype(np.uint8),cv2.COLOR_BGR2GRAY),s,interpolation=cv2.INTER_AREA)) for x in(a,b)]
    f=cv2.resize(d.calc(g[0],g[1],None),(W,H))*2; r=cv2.resize(d.calc(g[1],g[0],None),(W,H))*2
    Y,X=np.mgrid[0:H,0:W].astype(np.float32)
    A=cv2.remap(a,X-f[...,0]/2,Y-f[...,1]/2,1,borderMode=1).astype(np.float32)
    B=cv2.remap(b,X-r[...,0]/2,Y-r[...,1]/2,1,borderMode=1).astype(np.float32)
    e=cv2.GaussianBlur(np.abs(A-B).mean(2)/257,(0,0),4); k=np.clip((e-8)/14,0,1)[...,None]
    return ((A+B)/2*(1-k)+(a.astype(np.float32)+b)/2*k).round().clip(0,65535).astype(np.uint16)
def fase(n,s):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-i',f'raw/C0{n}.MP4','-frames:v','49','-vf','scale=540:960,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    x=np.frombuffer(p,np.uint8).reshape(-1,H//2,W//2).astype(np.float32); m=np.abs(np.diff(x,axis=0)).mean((1,2))
    return (0 if m[0::2].mean()<m[1::2].mean() else 1), m[0::2].mean(), m[1::2].mean()
def seg(a):
    cv2.setNumThreads(1); i,(n,s,e,v,_),fr,au=a; dup=int(n)<=298
    if dup:
        ph,m0,m1=fase(n,s)
        if ph: s=round(s-1001/24000,4)
        assert fase(n,s)[0]==0,(n,s)
    paso=2 if dup else v
    r=subprocess.Popen(['ffmpeg','-v','error','-threads','1','-ss',str(s),'-i',f'raw/C0{n}.MP4','-vf',f"select='not(mod(n,{paso}))',hqdn3d=1:1:3.2:4,scale=in_color_matrix=bt709:in_range=tv,format=gbrp16le,lut3d=luts9/{n}.cube:interp=tetrahedral,format=bgr48le",'-fps_mode','passthrough','-f','rawvideo','-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    d=fr*1001/24000
    w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr48le','-s',f'{W}x{H}','-r',F,'-i','-','-i',au,'-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv:sws_dither=ed,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709','-af',f'atrim=0:{d},afade=t=out:st={d-.1}:d=0.1','-c:v','libx264','-threads','2','-preset','veryfast','-crf','11','-c:a','pcm_s16le',f'final/{i:02d}.mov'],stdin=subprocess.PIPE)
    def rd():
        b=r.stdout.read(W*H*6); return np.frombuffer(b,np.uint16).reshape(H,W,3) if len(b)==W*H*6 else None
    u=[rd(),rd()]; k=0
    for j in range(fr):
        p=v*j if dup else 2*j; q=p//2
        while k<q:
            z=rd(); u=[u[1],z if z is not None else u[1]]; k+=1
        w.stdin.write((nitido(u[0],.75) if p%2==0 else nitido(mid(*u),.95)).tobytes())
    w.stdin.close(); w.wait(); r.kill(); return f'{i:02d} {n} {fr}'
if __name__=='__main__':
    src=open('montaje.py').read(); ns={}; exec(re.search(r'E=\[.*?\)\]',src,re.S).group(0),ns); E=ns['E']
    A=[x.split("'")[1] for x in open('list.txt')]
    nf=lambda f:int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip(' ,\n'))
    J=[(i,E[i],nf(A[i]),A[i]) for i in range(len(E))]; J.sort(key=lambda t:-t[2])
    with ProcessPoolExecutor(4) as x:
        for l in x.map(seg,J): print(l,flush=True)

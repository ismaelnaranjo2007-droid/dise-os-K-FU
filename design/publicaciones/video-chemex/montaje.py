import subprocess,sys,json
from concurrent.futures import ThreadPoolExecutor
F='24000/1001'
E=[# clip, ini, fin, velocidad, audio_ini (None = silencio)
('285',26.6,28.4,1,33),('286',5.0,7.4,1,5.0),('289',9.0,11.2,1,9.0),('290',.5,2.8,1,.5),
('291',8.3,10.1,1,8.3),('291',10.1,16.4,3,12),('291',21.4,22.8,1,21.4),('292',1.6,3.6,1,1.6),('293',50,65,7,50),
('295',10.8,12.3,1,10.8),('296',4.0,6.6,1,4.0),
('297',.9,3.3,1,.9),('298',3.6,9.6,2,3.6),('300',1.4,6.9,2,3.0),('302',4.6,9.0,2,5),
('303',.6,4.8,1,.6),('304',1.8,6.6,1,1.8),('304',8.1,10.4,1,8.1),('304',11.6,26.6,5,17),
('305',6.5,14.7,2,10),('307',2.6,6.6,1,2.6),('307',6.6,11,2,7),('307',11,13.65,1,11)]
def seg(a):
    i,(n,s,e,v,au)=a; fr=round((e-s)/v*24000/1001); d=fr*1001/24000
    vf=f"hqdn3d=1.2:1:4:4,select='not(mod(n,{v}))',setpts=N*1001/24000/TB,format=gbrp16le,lut3d=luts/{n}.cube:interp=tetrahedral,scale=out_color_matrix=bt709:out_range=tv:sws_dither=ed,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709"
    A=['-f','lavfi','-t',str(d+1),'-i','anullsrc=r=48000:cl=stereo'] if au is None else ['-ss',str(au),'-t',str(d+1),'-i',f'raw/C0{n}.MP4']
    af=f"aresample=48000,highpass=f=110,afftdn=nf=-45:nr=14,volume={0 if au is None else 9}dB,alimiter=limit=0.35:level=0,atrim=0:{d},afade=t=in:d=0.08,afade=t=out:st={d-.12}:d=0.12,apad=whole_dur={d}"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s),'-t',str(e-s+.3),'-i',f'raw/C0{n}.MP4',*A,'-filter_complex',f'[0:v]{vf}[v];[1:a]{af}[a]','-map','[v]','-map','[a]','-r',F,'-frames:v',str(fr),'-t',str(d),'-ac','2','-c:v','libx264','-threads','2','-preset','medium','-crf','15','-c:a','pcm_s16le',f'seg/{i:02d}.mov'],check=True)
    return fr
with ThreadPoolExecutor(4) as x: fr=list(x.map(seg,enumerate(E)))

open('list.txt','w').write(''.join(f"file 'seg/{i:02d}.mov'\n" for i in range(len(E))))

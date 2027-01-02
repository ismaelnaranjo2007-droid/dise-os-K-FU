"""Acerca el volumen de los tramos entre si (ganancia limitada para no levantar el soplido)."""
import subprocess,numpy as np,re,wave
D='v2/v4.mp4'; a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D,'-vn','-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
n=[int(re.search(r'^(\d+) \d+ (\d+)',l).group(2)) for l in sorted(open('v2/m.log'))]; O=[0,1,2,4,5,6,7,9,8]+list(range(10,21)); n=[n[i] for i in O]
g=np.zeros(len(a)); t=0
for i,k in enumerate(n):
    if O[i] in(5,17,20): t-=6
    s,e=int(t*2002),int((t+k)*2002); r=20*np.log10(np.sqrt((a[s:e]**2).mean())+1e-6); q=np.clip(.75*(-27-r),-9,6); g[s:e]=q; print(O[i],'%.0f -> %.0f'%(r,r+q),end=' | '); t+=k
g[t*2002:]=q; h=np.hanning(2401); g=np.convolve(np.pad(g,1200,'edge'),h/h.sum(),'valid'); o=a*10**(g/20)[:,None]
with wave.open('v2/a.wav','wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(48000); w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes())

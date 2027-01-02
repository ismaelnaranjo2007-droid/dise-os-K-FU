"""Color unico: lleva madera y pared de cada clip a los mismos valores con una curva suave, sobre los LUT previos."""
import sys; sys.path[:0]=['v2','.']
import numpy as np,cv2,subprocess,med
from grade_all import look,params
from scipy.interpolate import PchipInterpolator as P
W=np.array([.2126,.7152,.0722])
T={'285':(27,0),'286':(6,1),'289':(10.5,2),'290':(2.2,3),'291':(21.8,5),'292':(2.5,6),'293':(51.7,7),'295':(11.7,8),'296':(5,9),'297':(2.6,10),'298':(8,11),'299':(5,None),'300':(6.8,12),'302':(7.5,13),'303':(2.6,14),'304':(4.2,15),'305':(8,18),'307':(5,19)}
med.WD[20]=(430,530,890,950); med.WL[20]=(220,330,40,150); med.WD[12]=(440,535,640,740)
MAD,PAR=.565,.845
def cubo(f): return np.loadtxt(f,skiprows=1)
def aplica(c,x):
    n=33; q=np.clip(x,0,1)*(n-1); i=np.minimum(q.astype(int),n-2); f=q-i; L=c.reshape(n,n,n,3); o=0
    for a in(0,1):
        for b in(0,1):
            for d in(0,1):
                k=(f[...,0] if a else 1-f[...,0])*(f[...,1] if b else 1-f[...,1])*(f[...,2] if d else 1-f[...,2]); o=o+k[...,None]*L[i[...,2]+d,i[...,1]+b,i[...,0]+a]
    return o
S=[]
for n,(t,j) in T.items():
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',f'raw/C0{n}.MP4','-frames:v','1','-vf','scale=540:960:in_color_matrix=bt709:in_range=tv,format=rgb24','-f','rawvideo','-'],capture_output=True).stdout
    x=np.frombuffer(r,np.uint8).reshape(960,540,3)/255.
    if n=='299':
        b,g,rr=np.meshgrid(*[np.linspace(0,1,33)]*3,indexing='ij'); c=look(np.stack([rr,g,b],-1).reshape(-1,3),2.4,np.array([.985,1,1.06])); j=20
    else: c=cubo(f'luts9/{n}.cube')
    y=aplica(c,x); R=lambda D,im: med.m(im[...,::-1]*255,D[j])/255 if j in D else None
    a,b=R(med.WD,y),R(med.WL,y); lw=a@W; lp=b@W if b is not None else None
    k=.8; xs=[0,.10,lw]; ys=[0,.10,lw+k*(MAD-lw)]
    if lp is not None and lp>lw+.1: xs.append(lp); ys.append(lp+k*(PAR-lp))
    else: xs.append(.87); ys.append(.87)
    xs.append(1); ys.append(1); cur=P(xs,ys)
    def f(v):
        l=v@W; z=cur(np.clip(l,0,1))/np.maximum(l,1e-4); return np.clip(v*z[...,None],0,1)
    d=f(c); open(f'v2/luts/{n}.cube','w').write('LUT_3D_SIZE 33\n'+'\n'.join('%.6f %.6f %.6f'%tuple(q) for q in d)+'\n')
    z=aplica(d,x); a2,b2=R(med.WD,z),R(med.WL,z)
    print(n,'madera %3.0f -> %3.0f r/g %.2f b/g %.2f'%(lw*255,a2@W*255,a2[0]/a2[1],a2[2]/a2[1]),'' if b is None else 'pared %3.0f -> %3.0f r/g %.2f b/g %.2f'%(lp*255,b2@W*255,b2[0]/b2[1],b2[2]/b2[1]),'pend max %.2f'%np.max(np.diff(cur(np.linspace(0,1,200)))*199))
    o=(z[...,::-1]*255).round().astype(np.uint8).copy(); cv2.putText(o,n,(8,40),0,1.2,(0,0,255),3); S.append(cv2.resize(o,(270,480),interpolation=3))
S+= [S[0]*0]*((-len(S))%7); cv2.imwrite('v2/c/hoja.jpg',np.vstack([np.hstack(S[i:i+7]) for i in range(0,len(S),7)]))

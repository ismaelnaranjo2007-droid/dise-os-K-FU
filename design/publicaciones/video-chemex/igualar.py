"""Iguala el tono entre clips sobre los LUT de color.py. Referencia: C0293 (tetera a 72 grados)."""
import cv2,numpy as np,med
W=np.array([.2126,.7152,.0722]); REF=7
ID=['285','286','289','290','291','291','292','293','295','296','297','298','300','302','303','304','304','304','305','307']
rd=lambda i:cv2.imread(f'u/{i:02d}.png')
def basis(p):
    r,g,b=p[...,0],p[...,1],p[...,2]; y=p@W
    return np.stack([r,g,b,y*r,y*g,y*b,y*y*(1-y)],-1)
def ajuste(i):
    a,b=rd(i),rd(REF); s=cv2.SIFT_create(4000); g=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)
    ka,da=s.detectAndCompute(g(a),None); kb,db=s.detectAndCompute(g(b),None)
    M=[m for m,n in cv2.BFMatcher().knnMatch(da,db,k=2) if m.distance<.72*n.distance]
    H,ok=cv2.findHomography(np.float32([ka[m.queryIdx].pt for m in M]),np.float32([kb[m.trainIdx].pt for m in M]),cv2.RANSAC,5)
    print(ID[i],'puntos alineados',int(ok.sum()),'de',len(M))
    A=cv2.GaussianBlur(cv2.warpPerspective(a,H,(540,960),borderValue=(1,254,1)),(0,0),6)[...,::-1]/255.; B=cv2.GaussianBlur(b,(0,0),6)[...,::-1]/255.
    v=cv2.warpPerspective(np.ones(a.shape[:2],np.uint8),H,(540,960)); v=cv2.erode(v,np.ones((41,41)))>0
    v&=np.abs((A-B)@W)<.13
    v&=~((B[...,2]>B[...,0]+.03)|(A[...,2]>A[...,0]+.03))
    X,Y=A[v],B[v]; d=Y-X; Q=basis(X); w=np.ones(len(X)); 
    for _ in range(4):
        lam=len(X)*2e-4; C=np.linalg.solve((Q*w[:,None]).T@Q+lam*np.eye(Q.shape[1]),(Q*w[:,None]).T@d); e=np.abs(d-Q@C).mean(1); w=1/(1+(e/.02)**2)
    print('   dif media antes %.1f despues %.1f'%(np.abs(d).mean()*255,np.abs(d-Q@C).mean()*255))
    return lambda p:np.clip(p+basis(p)@C,0,1)
def tono(i):
    p=med.m(rd(i).astype(float),med.WD[i])/255; L=p@W; T=L+.5*max(.56-L,0)
    def f(q):
        y=q@W; k=(T-L)/(L*(.86-L)*1.0)                       # sube medios; negro y pared quedan fijos
        n=y+k*np.clip(y*(.86-y),0,None)*np.clip(y/.12,0,1); r=(n/np.maximum(y,1e-4))[...,None]; o=q*r
        c=p*(T/L); cu=c/(c@W); tu=np.array([1.28,1,.765]); tu=tu/(tu@W); tu=cu+.8*(tu-cu)
        y=o@W; u=o/np.maximum(y,1e-4)[...,None]-1; ch=np.linalg.norm(u,axis=-1); cc=np.linalg.norm(cu-1)
        cs=np.clip((u@(cu-1))/(np.maximum(ch,1e-4)*cc),0,1)**6*np.clip(ch/cc,0,1)      # solo tonos madera
        return np.clip(o+y[...,None]*(tu-cu)*cs[...,None],0,1)
    return f
def azul(q):   # 307: pared azulada -> neutra
    y=q@W; c=q-y[...,None]; m=np.clip((c[...,2]-c[...,0])/.02,0,1)*np.clip((y-.25)/.2,0,1)*np.clip((.2-(q[...,2]-q[...,0]))/.08,0,1)
    return np.clip(y[...,None]+c*(1-.65*m)[...,None],0,1)
F={}
for i in range(20):
    n=ID[i]
    if n in F: continue
    if i==REF or n in('297','300','302','305'): F[n]=lambda p:p
    elif i in(0,8): F[n]=ajuste(i)
    elif n=='291': F[n]=ajuste(5)
    elif n=='307': F[n]=azul
    else: F[n]=tono(15 if n=='304' else i)
for n,f in F.items():
    g=np.loadtxt(f'luts/{n}.cube',skiprows=1); open(f'luts9/{n}.cube','w').write('LUT_3D_SIZE 33\n'+'\n'.join('%.6f %.6f %.6f'%tuple(x) for x in f(g))+'\n')
for i in range(20):
    x=rd(i)[...,::-1]/255.; cv2.imwrite(f'u9/{i:02d}.png',(F[ID[i]](x)[...,::-1]*255).round().astype(np.uint8))

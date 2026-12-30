import numpy as np,cv2,json,os
# muro: rect en 360x640 (x0,x1,y0,y1); sin muro -> madera con ganancia manual
W={'305':(290,350,60,300),'284':(290,350,60,160),'301':(260,350,40,200),'285':(290,350,60,160),'286':(250,350,80,220),'291':(200,350,60,220),'292':(300,350,40,110),'293':(200,350,60,200),'295':(200,350,60,200),
'296':(230,340,30,130),'297':(290,350,20,110),'298':(320,355,20,90),'300':(330,355,100,250),'302':(260,350,40,300),'303':(260,350,40,140),'304':(260,350,40,140)}
MAN={'305':(1.85,None),'307':(2.15,(1.125,.978,.945)),'289':(3.6,(.97,1,1.05)),'290':(3.4,(.99,.99,1.08)),'292':(3.0,None),'296':(2.4,None),'298':(2.3,None),'285':(1.2,None),'293':(1.2,None),'291':(2.15,None),'295':(1.95,None),'300':(2.4,(.985,1,1.06)),'302':(2.35,None),'303':(2.15,None),'304':(2.0,None),'301':(2.35,None),'284':(1.3,None),'299':(2.4,(.95,1,1.08)),'287':(3.6,(.97,1,1.05)),'288':(3.5,(.99,1,1.03))}
P=[l.split() for l in open('cuadros-de-referencia.txt')]; G=2.2; T=(203/255)**G
def params(n,im):
    wb=np.ones(3);g=None
    if n in W:
        x0,x1,y0,y1=[int(v*1.5) for v in W[n]]
        p=np.median(im[y0:y1,x0:x1].reshape(-1,3),0)/255
        lin=p**G; Y=lin@[.2126,.7152,.0722]; tgt=np.array([1.015,1,.985]); wb=(Y*tgt/lin)**.8; g=min(T/Y,2.7)
    if n in MAN:
        g=MAN[n][0]
        if MAN[n][1]: wb=np.array(MAN[n][1])
    return g,wb
def look(x,g,wb):
    l=np.clip(x,0,1)**G*g*wb
    v=l**(1/G)
    k=.74; m=v>k; v=np.where(m,k+(1-k)*(1-np.exp(-(np.maximum(v,k)-k)/(1-k)))*1.0,v)   # hombro suave en altas luces
    Y=v@[.2126,.7152,.0722]
    # contraste suave en S sobre luma, negro levemente abierto
    s=Y+.045*np.sin(2*np.pi*(Y-.0))*-1*np.where(Y<.5,.55,.8); s=.012+.985*s
    r=(s/np.maximum(Y,1e-4))[...,None]; v=v*np.clip(r,0,3)+0
    Y=v@[.2126,.7152,.0722]; c=v-Y[...,None]
    C=np.max(v,-1)-np.min(v,-1)
    # saturacion general .90 y compresion progresiva de lo muy saturado (rojos/naranjas)
    f=.92/(1+.55*np.maximum(C-.18,0)/.5)
    return np.clip(Y[...,None]+c*f[...,None],0,1)
if __name__=='__main__':
    N=33;b,gg,r=np.meshgrid(*[np.linspace(0,1,N)]*3,indexing='ij');grid=np.stack([r,gg,b],-1).reshape(-1,3)
    done={}
    for n,t in P:
        im=cv2.imread(f'k/{n}_{t}.png')[...,::-1].astype(float)
        if n not in done:
            done[n]=params(n,im); o=look(grid,*done[n])
            open(f'luts/{n}.cube','w').write(f'LUT_3D_SIZE {N}\n'+'\n'.join('%.6f %.6f %.6f'%tuple(q) for q in o)+'\n')
            print(n,'gan %.2f'%done[n][0],'wb',np.round(done[n][1],3))
        o=look(im/255,*done[n]);h=cv2.cvtColor(np.float32(o),cv2.COLOR_RGB2HSV)
        print('   ',n,t,'media %.0f p99 %.0f clip %.2f%% satP95 %.2f'%(o.mean()*255,np.percentile(o,99)*255,(o>.995).mean()*100,np.percentile(h[...,1][o.max(-1)>.25],95)))
        cv2.imwrite(f'g/{n}_{t}.png',(o[...,::-1]*255).round().astype(np.uint8))

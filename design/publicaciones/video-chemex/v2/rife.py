"""Cuadro intermedio con RIFE 4.6 en CPU: flujo y mezcla a media resolucion, aplicados a los cuadros completos en 16 bits."""
import onnxruntime as ort,numpy as np,cv2
def red(hilos=1):
    o=ort.SessionOptions(); o.intra_op_num_threads=hilos; o.log_severity_level=3
    return ort.InferenceSession('v2/rife46.onnx',o,providers=['CPUExecutionProvider'])
def medio(n,a,b,w=544,h=960):
    H,W=a.shape[:2]; f=lambda x:(cv2.resize(x,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/65535)[...,::-1].transpose(2,0,1)[None]
    F,m=n.run(['327','332'],{'in0':f(a),'in1':f(b),'in2':np.full((1,1,h,w),.5,np.float32)})
    F=cv2.resize(F[0].transpose(1,2,0),(W,H),interpolation=1); m=cv2.resize(m[0,0],(W,H),interpolation=1)[...,None]
    sx,sy=W/w,H/h; Y,X=np.mgrid[0:H,0:W].astype(np.float32)
    A=cv2.remap(a,X+F[...,0]*sx,Y+F[...,1]*sy,cv2.INTER_CUBIC,borderMode=1).astype(np.float32)
    B=cv2.remap(b,X+F[...,2]*sx,Y+F[...,3]*sy,cv2.INTER_CUBIC,borderMode=1).astype(np.float32)
    q=np.exp(-(cv2.GaussianBlur(np.abs(A-B).mean(2)/257,(0,0),2)/6)**2)[...,None]; m=m*(1-q)+.5*q   # en lo quieto, mitad y mitad: cadencia pareja
    return (A*m+B*(1-m)).round().clip(0,65535).astype(np.uint16)

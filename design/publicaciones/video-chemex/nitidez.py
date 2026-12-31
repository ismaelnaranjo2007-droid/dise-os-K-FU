import cv2,numpy as np
def nitido(x,amt=1.0,cl=.22):
    """x: BGR uint16. Enfoque en dos radios sobre la luma + claridad suave; umbral para no realzar grano y limite de halo."""
    v=x.astype(np.float32)/65535; y=v@np.float32([.0722,.7152,.2126])
    d1=y-cv2.GaussianBlur(y,(0,0),1.1); d2=y-cv2.GaussianBlur(y,(0,0),2.4)
    s=cv2.resize(cv2.GaussianBlur(cv2.resize(y,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),7),(y.shape[1],y.shape[0]))
    d=.9*d1+.8*d2
    t=.011; d=np.sign(d)*np.maximum(np.abs(d)-t*np.exp(-np.abs(d)/t),0)   # coring
    e=amt*d+cl*(y-s)*4*y*(1-y)
    e=.09*np.tanh(e/.09)
    n=np.clip(y+e,0,1); r=np.clip((n+.02)/(y+.02),.5,1.8)[...,None]
    return (np.clip(v*r,0,1)*65535).astype(np.uint16)

"""Pasa RIFE 4.6 de ncnn a ONNX (mismos pesos). Salidas: flujo (327) y mezcla (332)."""
import numpy as np,onnx,sys
from onnx import helper as h,numpy_helper as nh,TensorProto as T
M='/home/user/nihui/rife-ncnn-vulkan/models/rife-v4.6/flownet'; B=open(M+'.bin','rb').read(); pos=0
N=[];I=[]; u=0
def const(a,n=None):
    global u; u+=1; n=n or f'c{u}'; I.append(nh.from_array(np.asarray(a),n)); return n
def w(k):
    global pos; fl=int.from_bytes(B[pos:pos+4],'little'); pos+=4
    if fl==0x01306B47: a=np.frombuffer(B,np.float16,k,pos).astype(np.float32); pos+=(k*2+3)//4*4
    else: assert fl==0,hex(fl); a=np.frombuffer(B,np.float32,k,pos); pos+=4*k
    return a
def bias(k):
    global pos; a=np.frombuffer(B,np.float32,k,pos); pos+=4*k; return a
def add(op,i,o,**k): N.append(h.make_node(op,i,o,**k))
def arr(v): x=v.split(','); return [float(t) for t in x[1:]]
for l in list(open(M+'.param'))[2:]:
    s=l.split(); t=s[0]; ni,no=int(s[2]),int(s[3]); i=s[4:4+ni]; o=s[4+ni:4+ni+no]; p=dict(x.split('=') for x in s[4+ni+no:]); g=lambda k,d=0:type(d)(float(p.get(str(k),d)))
    if t=='Input': continue
    if t=='Split':
        for z in o: add('Identity',i,[z])
    elif t=='Concat': add('Concat',i,o,axis=1)
    elif t=='Interp':
        add('Resize',[i[0],'',const(np.float32([1,1,g(1,1.),g(2,1.)]))],o,mode='linear',coordinate_transformation_mode='half_pixel')
    elif t in('Convolution','Deconvolution'):
        c,k,st,pad=g(0),g(1),g(3,1),g(4); n=g(6); ci=n//(c*k*k); W=w(n).reshape(c,ci,k,k)
        if t=='Deconvolution': W=W.transpose(1,0,2,3)
        b=bias(c) if g(5) else np.zeros(c,np.float32); act=g(9); y=o[0]+('_r' if act else '')
        add('Conv' if t=='Convolution' else 'ConvTranspose',[i[0],const(W.copy()),const(b.copy())],[y],kernel_shape=[k,k],strides=[st,st],pads=[pad]*4)
        if act==2: add('LeakyRelu',[y],o,alpha=arr(p['-23310'])[0])
        else: assert act==0,act
    elif t=='ReLU': add('LeakyRelu',i,o,alpha=g(0,0.))
    elif t=='PixelShuffle': add('DepthToSpace',i,o,blocksize=g(0,1),mode='CRD')
    elif t=='Sigmoid': add('Sigmoid',i,o)
    elif t=='Crop':
        ax=[int(v)+1 for v in arr(p['-23311'])]; add('Slice',[i[0],const(np.int64(arr(p['-23309']))),const(np.int64(arr(p['-23310']))),const(np.int64(ax))],o)
    elif t=='BinaryOp':
        op=g(0); q=[i[0],i[1]] if len(i)>1 else [i[0],const(np.float32(g(2,0.)))]
        if op==7: op=1; q=q[::-1]
        add({0:'Add',1:'Sub',2:'Mul',3:'Div'}[op],q,o)
    elif t=='Eltwise':
        assert g(0)==1; co=arr(p['-23301']) if '-23301' in p else [1]*ni; q=[]
        for z,c in zip(i,co): y=f'{o[0]}_{z}'; add('Mul',[z,const(np.float32(c))],[y]); q.append(y)
        add('Sum',q,o)
    elif t=='rife.Warp': add('Transpose',[i[1]],[o[0]+'_f'],perm=[0,2,3,1]); add('Mul',[o[0]+'_f','norm'],[o[0]+'_n']); add('Add',['malla',o[0]+'_n'],[o[0]+'_g']); add('GridSample',[i[0],o[0]+'_g'],o,mode='bilinear' ,padding_mode='border',align_corners=1)
    else: raise SystemExit(t)
assert pos==len(B),(pos,len(B))
H_,W_=960,544; yy,xx=np.meshgrid(np.linspace(-1,1,H_),np.linspace(-1,1,W_),indexing='ij')
const(np.stack([xx,yy],-1)[None].astype(np.float32),'malla'); const(np.float32([2/(W_-1),2/(H_-1)]),'norm')
f=lambda n,c:h.make_tensor_value_info(n,T.FLOAT,[1,c,H_,W_])
G=h.make_graph(N,'rife',[f('in0',3),f('in1',3),f('in2',1)],[f('327',4),f('332',1)],I)
m=h.make_model(G,opset_imports=[h.make_opsetid('',16)]); m.ir_version=8; onnx.save(m,'v2/rife46.onnx'); print('ok',pos)

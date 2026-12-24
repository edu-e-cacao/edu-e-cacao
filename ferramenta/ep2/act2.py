from toon import *
import cv2
cv2.setNumThreads(1)
import types
KK={k:types.SimpleNamespace(**v) for k,v in pickle.load(open(CF,'rb')).items()}
LD=np.array([-.52,-.66,.62],f32);LD/=np.linalg.norm(LD)
def nz(v):v=np.asarray(v,float);return v/(np.linalg.norm(v)+1e-9)
def fr(d,p):
  z=nz(d);y=np.asarray(p,float);y=y-z*(y@z);y=nz(y);return np.stack([np.cross(y,z),y,z],1)
def ik(S,W,l1,l2,pole):
  d=W-S;L_=np.linalg.norm(d);W=S+d*min(1,(l1+l2)*.999/L_);d=W-S;L_=max(np.linalg.norm(d),abs(l1-l2)+.02);u=nz(d);p=np.asarray(pole,float);p=nz(p-u*(p@u));a=(l1*l1+L_*L_-l2*l2)/(2*l1*L_);a=max(-1,min(1,a));return S+u*l1*a+p*l1*math.sqrt(max(0,1-a*a)),W
def sm(a,b,x):t=np.clip((x-a)/(b-a),0,1);return (t*t*(3-2*t)).astype(f32)
def render(parts,R,scale,H,W,cx,cy,shade=1.,ol=(.16,.07,.05),ow=2,sph_=None):
  """desenha em (H,W): origem dos pes em (cx,cy) px; scale px/unidade. devolve sprite premult e canto"""
  R=np.asarray(R,f32);vs=[v@R.T for _,v in parts];lo=np.min([v.min(0) for v in vs],0);hi=np.max([v.max(0) for v in vs],0);pad=8
  D=14.;x0=int(max(0,cx+lo[0]*scale*1.09-pad));x1=int(min(W,cx+hi[0]*scale*1.09+pad));y0=int(max(0,cy-hi[2]*scale*1.09-pad));y1=int(min(H,cy-lo[2]*scale*1.0+.12*scale+pad))
  if x1-x0<4 or y1-y0<4:return None
  w,h=x1-x0,y1-y0;W2,H2=w*2,h*2;zb=np.full(W2*H2,1e9,f32);o=np.zeros(W2*H2*4,f32);zc=1.9
  for (m,_),v in zip(parts,vs):
    n=np.zeros_like(v);v=np.ascontiguousarray(v,dtype=f32);LIB.nrm(P_(v),len(v),P_(m.f),len(m.f),P_(n))
    if not hasattr(m,'sg'):
      n0=np.zeros_like(m.v);LIB.nrm(P_(m.v),len(m.v),P_(m.f),len(m.f),P_(n0));m.sg=1
    pz=D/(D+v[:,1]);q=np.empty_like(v);q[:,0]=(cx-x0+v[:,0]*pz*scale)*2;q[:,1]=(cy-y0-(zc+(v[:,2]-zc)*pz)*scale)*2;q[:,2]=v[:,1]
    n=np.ascontiguousarray(n*SG,dtype=f32);LIB.ras(P_(q),P_(n),P_(m.c),P_(m.a),P_(m.m),len(m.f),P_(m.f),W2,H2,P_(zb),P_(o),P_(LD))
  out=np.zeros((h,w,4),np.uint8);O=np.array(ol,f32);LIB.fin(P_(zb),P_(o),W2,H2,max(1,int(ow*2)),.085,P_(O),P_(out));return out,x0,y0
SG=-1.
def blit(F,sp):
  if sp is None:return
  o,x,y=sp;h,w=o.shape[:2];r=F[y:y+h,x:x+w];F[y:y+h,x:x+w]=cv2.add(cv2.multiply(r,cv2.cvtColor(255-o[...,3],cv2.COLOR_GRAY2BGR),scale=1/255.),o[...,:3])

import numpy as np
from skimage.measure import marching_cubes
f32=np.float32
V=lambda *a:np.array(a,f32)
def grid(lo,hi,h):
  ax=[np.arange(lo[i],hi[i]+h,h,dtype=f32) for i in range(3)];return np.stack(np.meshgrid(*ax,indexing='ij'),-1)
def L(v):return np.sqrt((v*v).sum(-1))
def ell(p,c,r,R=None):
  q=p-V(*c)
  if R is not None:q=q@np.asarray(R,f32)
  r=V(*r);k0=L(q/r);k1=L(q/(r*r));return k0*(k0-1)/(k1+1e-6)
def sph(p,c,r):return L(p-V(*c))-r
def cap(p,a,b,ra,rb):
  a,b=V(*a),V(*b);d=b-a;t=np.clip(((p-a)@d)/(d@d+1e-9),0,1);return L(p-a-t[...,None]*d)-(ra+(rb-ra)*t)
def su(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def ss(a,b,k):return -su(-a,b,k)      # a menos b
def si(a,b,k):return -su(-a,-b,k)
def tor(p,c,R,r,n=(0,1,0)):
  q=p-V(*c);n=V(*n);n/=np.linalg.norm(n);h=q@n;l=L(q-h[...,None]*n);return np.sqrt((l-R)**2+h*h)-r
def rbox(p,c,b,r,R=None):
  q=p-V(*c)
  if R is not None:q=q@np.asarray(R,f32)
  q=np.abs(q)-V(*b)+r;return L(np.maximum(q,0))+np.minimum(q.max(-1),0)-r
def smst(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def rot(ax,d):
  a=np.radians(d);c,s=np.cos(a),np.sin(a);return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax],f32)
def frame(d,up=(0,0,1)):
  """matriz com colunas: x lateral, y normal, z=d"""
  z=np.array(d,float);z/=np.linalg.norm(z);u=np.array(up,float);x=np.cross(u,z)
  if np.linalg.norm(x)<1e-3:x=np.cross((0,1,0),z)
  x/=np.linalg.norm(x);return np.stack([x,np.cross(z,x),z],1).astype(f32)
Q=[1.]
def mesh(fn,lo,hi,h):
  h=h*Q[0]
  g=grid(lo,hi,h);d=fn(g)
  if d.min()>0 or d.max()<0:return None
  v,f,_,_=marching_cubes(d,0,spacing=(h,h,h));return (v+np.array(lo)).astype(f32),f[:,::-1]

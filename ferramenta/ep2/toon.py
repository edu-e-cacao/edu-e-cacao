import sys,os,ctypes,pickle,math
sys.path.insert(0,'/home/claude/ep2')
import numpy as np
import sdf
from sdf import *
class FA(np.ndarray):pass
_m0=sdf.mesh
def mesh2(fn,lo,hi,h):
  h=h*QM[0];g=grid(lo,hi,h);d=fn(g)
  if d.min()>0 or d.max()<0:return None
  v,f,_,_=marching_cubes(d,0,spacing=(h,h,h));v=(v+np.array(lo)).astype(f32);f=f[:,::-1]
  for _ in range(2): # suaviza
    n=np.zeros_like(v);c=np.zeros(len(v),f32)
    for a,b in((0,1),(1,2),(2,0)):np.add.at(n,f[:,a],v[f[:,b]]);np.add.at(c,f[:,a],1)
    v=v*.45+.55*n/np.maximum(c,1)[:,None]
  F=np.ascontiguousarray(f.astype(np.int32)).view(FA);nn=np.zeros_like(v);LIB.nrm(v.ctypes.data,len(v),F.ctypes.data,len(F),nn.ctypes.data);nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-9
  if fn(v[:1]+0*v[:1]+nn[:1]*.02)[0]<fn(v[:1]-nn[:1]*.02)[0]:nn=-nn
  F.ao=np.clip(.5*fn(v+nn*.10)/.10+.5*fn(v+nn*.22)/.22,0,1).astype(f32);return v,F
LIB=ctypes.CDLL('/home/claude/ep2/ras.so')
def P_(a):return a.ctypes.data_as(ctypes.c_void_p)
LIB.nrm.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p]
LIB.ras.argtypes=[ctypes.c_void_p]*5+[ctypes.c_int,ctypes.c_void_p,ctypes.c_int,ctypes.c_int]+[ctypes.c_void_p]*3
LIB.fin.argtypes=[ctypes.c_void_p]*2+[ctypes.c_int]*3+[ctypes.c_float]+[ctypes.c_void_p]*2
QM=[1.35]
MT=dict(skin=3,shark=3,eye=1,glow=2,hair=3,tooth=3,wet=1,gloss=1,cloth=0,denim=0,rubber=3)
srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.clip(c,1e-9,None)**(1/2.4)-.055)
class M:
  """malha unica: v,f,col,ao,mat"""
  def __init__(s,ms):
    V_,F_,C_,A_,T_=[],[],[],[],[];n=0
    for v,f,c,m in ms:
      V_.append(np.asarray(v,f32));F_.append(np.asarray(f)+n);C_.append(np.broadcast_to(srgb(np.asarray(c,float)),v.shape).astype(f32));A_.append(getattr(f,'ao',np.ones(len(v),f32)) if m not in('glow','tooth','eye') else np.ones(len(v),f32));T_.append(np.full(len(v),MT[m],np.uint8));n+=len(v)
    s.v=np.concatenate(V_);s.f=np.ascontiguousarray(np.concatenate(F_).astype(np.int32));s.c=np.ascontiguousarray(np.concatenate(C_));s.a=np.concatenate(A_).astype(f32);s.m=np.concatenate(T_);s.w=None
def cat(ms):
  o=M.__new__(M);n=np.cumsum([0]+[len(m.v) for m in ms]);o.v=np.concatenate([m.v for m in ms]);o.f=np.ascontiguousarray(np.concatenate([m.f+k for m,k in zip(ms,n)]));o.c=np.ascontiguousarray(np.concatenate([m.c for m in ms]));o.a=np.concatenate([m.a for m in ms]);o.m=np.concatenate([m.m for m in ms]);return o
CF='/home/claude/ep2/toon.pkl'
OPS=(0.,.28,.52,.76,1.)
RS=dict(U=.47,L=.44)
ad=math.radians(28);RD=np.array([math.cos(ad),0,-math.sin(ad)])
def build():
  import chars
  chars.mesh=mesh2;K={}
  import time;z=time.time()
  # ---- Edu cabeca
  for sad in(0,1):
    for op in OPS:
      for bl in(0,1):
        fc=dict(open=op,blink=bl,sad=sad,smile=1. if not sad else -.55,brow=0);h=chars.edu_head(fc);hs=[q for q in h if q[3] not in('eye','glow')];br=[i for i,q in enumerate(hs) if q[3]=='hair'][0];K['h',sad,op,bl]=M([q for i,q in enumerate(hs) if i!=br])
        if op==0 and bl==0:K['br',sad]=M([hs[br]])
    print('head',sad,time.time()-z,flush=True)
  import types
  for gx,gz in((0,0),(.38,0),(-.38,0),(0,.32),(0,-.30)):
    h=chars.edu_head(dict(open=0,gx=gx,gz=gz));K['ey',gx,gz]=M([q for q in h if q[3] in('eye','glow')])
    c=chars.cacao(dict(face=dict(open=0,gx=gx,gz=gz),h=.05));K['cey',gx,gz]=M([q for q in c if q[3] in('eye','glow')])
  # ---- Edu corpo
  e={};S_=np.array([.40,0,2.54])
  for s,k in((-1,'L'),(1,'R')):
    m=np.array([s,1,1.]);e['e'+k]=(S_+RD*RS['U'])*m;e['w'+k]=(S_+RD*(RS['U']+RS['L']))*m
  eh=chars.edu_head;chars.edu_head=lambda f:[]
  b=chars.edu(dict(e,nohand=1));chars.edu_head=eh
  # ordem: bracos, relogio, pescoco, camiseta, barra, calca, tenis(6x2)
  K['arm']=M(b[:1]);K['watch']=M(b[1:2]);K['neck']=M(b[2:3]);K['shirt']=M(b[3:5]);K['pants']=M(b[5:6]);sh=b[6:];K['shoeL']=M(sh[:len(sh)//2]);K['shoeR']=M(sh[len(sh)//2:])
  for kd in('open','relax','fist','point','thumb'):
    for sd in(-1,1):
      v,f=mesh2(lambda p:chars.hand(p,(0,0,.03),(0,0,1),(0,1,0),sd,kd,1.12),V(-.42,-.3,-.16),V(.42,.26,.62),.0135);K['hand',kd,sd]=M([(v,f,chars.C('#f2aa7a'),'skin')])
  print('body',time.time()-z,flush=True)
  # ---- Cacao
  F=dict(eL=(-.93,-.10,1.60),tL=(-1.36,-.16,1.52),eR=(.93,-.10,1.60),tR=(1.36,-.16,1.52))
  for op in OPS:
    for bl in(0,1):
      c=chars.cacao(dict(F,face=dict(open=op,blink=bl),h=.0165));K['c',op,bl]=M([q for q in c if q[3] not in('eye','glow')])
  print('cacao',time.time()-z,flush=True);pickle.dump(K,open(CF,'wb'),4);return K
if __name__=='__main__':
  K=build();print({k:len(m.v) for k,m in K.items() if k[0] in('h','c','arm','shirt')} )

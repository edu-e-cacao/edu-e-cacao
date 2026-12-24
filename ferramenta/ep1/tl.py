import soundfile as sf,numpy as np
from lines import L
FPS=30;TX={l[0]:(l[1],l[2]) for l in L};D={k:2.0 for k in TX}
V={};SH=[];t=0.
def sh(n,d=None,seq=None,pre=.3,post=.3):
  """seq: lista de (pausa,id)"""
  global t
  a=t
  if seq:
    u=t+pre
    for i,k in enumerate(seq):
      if isinstance(k,(int,float)):u+=k;continue
      V[k]=u;u+=D[k]+.22
    d=u-.22+post-t
  t=round((a+d)*FPS)/FPS;SH.append((n,a,t))
sh('title',3.4);sh('walk',3.4);sh('selfie',seq=['e1',.1,'e1b',.25,'e1c'],post=.35);sh('trip',2.6);sh('sand',seq=['e2'],pre=.5,post=1.5)
sh('look',2.0);sh('scream',seq=['e3',.05,'e3b'],pre=.15,post=.2);sh('emerge',3.9)
sh('c1',seq=['c1','c1b'],pre=.15,post=.5);sh('e4',seq=[.5,'e4',.1,'e4b'],post=.3);sh('c2',seq=['c2','c2b'],post=.35);sh('e5',seq=['e5'],pre=.15,post=.25)
sh('c3',seq=['c3',.1,'c3b','c3c'],pre=.15,post=.3);sh('e6',seq=[.35,'e6'],post=.3);sh('jet',4.0);sh('c4',seq=['c4',.1,'c4b'],pre=.15,post=.8);sh('end',3.6)
TOT=t;A={n:a for n,a,b in SH};B={n:b for n,a,b in SH}
_e={}
def env(k):
  if k not in _e:
    x,sr=sf.read(f'/home/claude/ep1/aud/{k}.wav');h=sr//FPS;n=len(x)//h+1;x=np.pad(x,(0,n*h-len(x)));r=np.sqrt((x.reshape(n,h)**2).mean(1));r=r/np.percentile(r,92);_e[k]=np.clip(r,0,1)
  return _e[k]
def talk(who,t):
  for k,s in V.items():
    if TX[k][0]==who and s<=t<s+D[k]:
      e=env(k);i=int((t-s)*FPS);v=e[min(i,len(e)-1)];w=e[max(0,i-1)];z=.7*v+.3*w
      return 0 if z<.13 else 1+z*5*(.82+.18*np.sin(i*2.4)),k
  return 0,None
if __name__=='__main__':
  for x in SH:print(x)
  print(TOT)

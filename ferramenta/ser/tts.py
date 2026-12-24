import sys,os;sys.path.insert(0,'/home/claude/ep1');sys.path.insert(0,'/home/claude/ep2');os.chdir('/home/claude/ep1')
import numpy as np,soundfile as sf,subprocess
from casting import gen,act;from pk import score
import casting;from nv import say
def gen(sid,t,sp,n=4):
  b=None
  for k in range(n):
    x,sr=say('S',sid,t,sp,12);r,h=score(x,sr,t)
    if b is None or r>b[0]:b=(r,x,h)
    if r>.9:break
  i=np.nonzero(np.abs(b[1])>.008)[0];return b[0],b[1][max(0,i[0]-400):i[-1]+1500],b[2]
sys.path.insert(0,'/home/claude/ser');from roteiro import EPS,RLS,JS_
NS=[int(x) for x in sys.argv[3:]] or sorted(JS_)
J=[(n,str(q[4]),q[1],q[2]) for n in NS for q in EPS[n]]+[(n,'r'+str(i),q[1],q[2]) for n in NS for i,q in enumerate(RLS[n])]
VO=dict(E=(5,3.5,1.10,1.35,1.06,'equalizer=f=3200:t=q:w=1:g=2'),C=(6,0,.88,1.6,1.0,'equalizer=f=180:t=q:w=1:g=3,equalizer=f=3000:t=q:w=1:g=3'),P=(2,1,1.0,1.4,1.02,'equalizer=f=3500:t=q:w=1:g=1'),K=(4,4.5,1.24,1.4,1.02,'equalizer=f=3200:t=q:w=1:g=1'),G=(3,7,1.22,1.5,1.05,'equalizer=f=3000:t=q:w=1:g=2'))
k0,m=int(sys.argv[1]),int(sys.argv[2])
for j_,(n,i,w,t) in enumerate(J):
  if w in '*M' or j_%m!=k0:continue
  o=f'/home/claude/ser/a{n}/{i}.wav'
  if os.path.exists(o):continue
  sid,sm,fo,rg,sp,fx=VO[w];r,x,h=gen(sid,t,sp,4);y=act(x,sm,fo,rg);y=y/(np.sqrt(np.mean(y[np.abs(y)>.02]**2))+1e-6)*.12;tm=f'/home/claude/ser/out/_t{k0}.wav';sf.write(tm,y,44100)
  subprocess.run(['ffmpeg','-v','error','-y','-i',tm,'-af',f'highpass=f=70,{fx},acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1.5,loudnorm=I=-16:TP=-1.5','-ar','48000','-ac','1',o],check=True)
  print(n,i,w,round(r,2),round(len(y)/44100,1),'' if r>.88 else t+' | '+h,flush=True)
print('FIM')

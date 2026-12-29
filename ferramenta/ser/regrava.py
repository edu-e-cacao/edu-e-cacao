import sys,os,subprocess;sys.path.insert(0,'/home/claude/ep1');sys.path.insert(0,'/home/claude/ser');os.chdir('/home/claude/ep1')
import numpy as np,soundfile as sf
from casting import act;from nv import say;from pk import score
from roteiro import EPS,RLS
VO=dict(K=(4,4.5,1.24,1.4,1.02,'equalizer=f=3200:t=q:w=1:g=1'),E=(5,3.5,1.10,1.35,1.06,'equalizer=f=3200:t=q:w=1:g=2'),C=(6,0,.88,1.6,1.0,'equalizer=f=180:t=q:w=1:g=3,equalizer=f=3000:t=q:w=1:g=3'),G=(3,7,1.22,1.5,1.05,'equalizer=f=3000:t=q:w=1:g=2'))
for a in sys.argv[1:]:
  n,i=a.split(':');n=int(n);w,t=next((q[1],q[2]) for q in EPS[n] if str(q[4])==i) if i[0]!='r' else RLS[n][int(i[1:])][1:3]
  p=f'/home/claude/ser/a{n}/{i}.wav';o,sr=sf.read(p);sid,sm,fo,rg,sp,fx=VO[w];b=None
  for k in range(9):
    x,s_=say('S',sid,t,sp*(1-.02*(k%4)),16);y=act(x,sm,fo,rg);r,h=score(y,44100,t)
    if b is None or r>b[0]:b=(r,y,h)
    if r>.95:break
  y=b[1];z=np.nonzero(np.abs(y)>.008)[0];y=y[max(0,z[0]-400):z[-1]+1500];y=y/np.sqrt(np.mean(y[np.abs(y)>.02]**2))*.12;sf.write('/tmp/g.wav',y,44100);tp=max(1.,len(y)/44100/(len(o)/sr))
  if tp>1.25:print('LONGO',a,tp)
  subprocess.run(f"ffmpeg -v error -y -i /tmp/g.wav -af 'highpass=f=70,{fx},acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1.5,loudnorm=I=-16:TP=-1.5,rubberband=tempo={tp}' -ar 48000 -ac 1 /tmp/h.wav",shell=True,check=True)
  v,_=sf.read('/tmp/h.wav');v=np.pad(v,(0,max(0,len(o)-len(v))))[:len(o)];sf.write(p,v,48000);print(a,round(b[0],2),round(tp,2),t,'|',b[2],flush=True)

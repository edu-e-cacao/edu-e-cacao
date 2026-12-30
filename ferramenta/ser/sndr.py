import sys,os,math;sys.path.insert(0,'/home/claude/ser')
import json
sys.path.insert(0,'/home/claude/ep1');os.chdir('/home/claude/ep1')
import numpy as np,soundfile as sf
from ep_snd import *
EP=int(sys.argv[1]);AD=f'/home/claude/ser/a{EP}/';T,RE=json.load(open(f'/home/claude/ser/out/re{EP}_ev.json'))
mu,fx,vo=bus(T),bus(T),bus(T);X=FX(fx)
dn=next(e for e in RE if e['act']=='dance');J=json.load(open(AD+'mA.json'));b0=84*60/J['bpm'];y,_=sf.read(AD+'mA.wav');y=y[int(b0*SR):];i=int(dn['s']*SR);y=y[:len(mu)-i];mu[i:i+len(y)]+=y*.62
bed=np.load(f'/home/claude/ser/out/bed{EP%4}.npy')[:i].copy();bed[-int(.1*SR):]*=np.linspace(1,0,int(.1*SR))[:,None];mu[:i]+=bed*(.11/np.sqrt((bed**2).mean()))
g=np.ones(len(mu)//480+1)
for e in RE:
  y,sr=sf.read(AD+f"r{e['i']}.wav");y=y/np.sqrt((y[np.abs(y)>.02]**2).mean())*.18;put(vo,rv(y),e['a'],1.,-.06 if e['w']=='E' else .06);g[int((e['a']-.1)*100):int((e['b']+.08)*100)]=.38
  s0,va,ve=e['s'],e['a'],e['b'];t=e['act'].split();n=t[0];at=lambda q:va+(ve-va)*q
  if s0>0:X.whoosh(s0-.12,.3,.16)
  if e['i']==0:X.boing(s0+.05);X.pop(va+.3,.8,.3)
  if 'ronco' in t:put(fx,ronco(),ve+.1,.5)
  if n=='mess':[X.pop(s0+.05*q,.7+.1*q,.2) for q in range(9)];X.crash(s0+.05)
  if n=='breath':X.grow(s0,1.2);X.whoosh(s0,1.3,.4)
  if n=='germs':X.fan(s0+.05);X.bub(s0,1.,10)
  if n=='item':[put(fx,f(nz(.13),1500,6000)*np.sin(np.pi*ts(.13)/.13),q,.14) for q in np.arange(s0,e['e'],.19)];X.chime(ve)
  if n=='crab':[put(fx,mar(m_),s0+.18*q,.2) for q,m_ in enumerate((52,50,48,46,45))];X.boing(va+.4)
  if n=='balloon':x=ts(1.6);put(fx,np.sin(2*np.pi*np.cumsum(700+380*np.sin(2*np.pi*7*x)-160*x)/SR)*np.exp(-x*1.1)*.5+f(nz(1.6),900,5000)*np.exp(-x*1.4)*.25,s0+.3,.22)
  if n=='barba':X.boing(s0+.2);X.chime(s0+.5)
  if n=='ped':X.chime(va+.4)
  if n=='dino':x=ts(1.);put(fx,np.tanh(3*np.sin(2*np.pi*np.cumsum(150-60*x+18*np.sin(2*np.pi*23*x))/SR))*np.sin(np.pi*x)*.4,s0+.02,.14)
  if n=='tomate':X.grow(va,1.);X.pop(va+.8,.8,.3)
  if n=='dance':X.crash(s0);X.chime(at(.5))
  if n=='end':X.fan(s0+.2);X.pop(s0+1.1,1.,.3)
  if n=='end2':X.chime(va+.2);X.fan(ve+.2)
G=smooth(g)[:len(mu)];G=np.pad(G,(0,len(mu)-len(G)))[:,None];m=(vo+fx*.6+mu*G)[:int(T*SR)];fo=int(.6*SR);m[-fo:]*=np.linspace(1,0,fo)[:,None];master(m,f'/home/claude/ser/out/re{EP}_mix.wav');print('ok',T)

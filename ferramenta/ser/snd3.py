import sys,os,math
sys.path.insert(0,'/home/claude/ser')
import json;EP=int(sys.argv[1]);AD=f'/home/claude/ser/a{EP}/'
sys.path.insert(0,'/home/claude/ep1');os.chdir('/home/claude/ep1')
import numpy as np,soundfile as sf
from ep_snd import *
import ep_snd as Q
END,E=json.load(open(f'/home/claude/ser/out/{EP}_ev.json'));mu,fx,vo=bus(END),bus(END),bus(END);X=FX(fx)
g=np.ones(len(mu)//480+1);dip=lambda a,b,v:g.__setitem__(slice(int(max(0,a)*100),int(b*100)),np.minimum(g[int(max(0,a)*100):int(b*100)],v))
# trilha pop instrumental por cena
runs=[];
for e in E:
  if e['w']=='M':runs.append([e['sc'],e['s'],e['e'],1]);continue
  if not runs or runs[-1][0]!=e['sc'] or runs[-1][3]:runs.append([e['sc'],e['s'],e['e'],0])
  else:runs[-1][2]=e['e']
ST=[(112,['F','G','Am','C'],-7,'rap'),(116,['C','G','Am','F'],-5,'rap'),(104,['Am','F','Dm','E'],-9,'rap'),(120,['F','C','G','Am'],-7,'rap')]
cache={}
def bed(n):
  if n not in cache:
    bpm,ch,tr,_=ST[n];T=64*60/bpm;cache[n]=np.load(f'/home/claude/ser/out/bed{n}.npy')
  return cache[n]
for q,(sc,a,b,m) in enumerate(runs):
  if m:continue
  n=2 if sc=='boca' else 0 if sc[:3]=='sal' else {'banho':1,'quarto':3,'cozinha':0,'cozinha2':1,'cred':3,'beach':1,'beach2':3,'beach3':0,'coveA':0,'coveB':3,'coveC':1,'coveD':0,'coveE':2,'coveF':3}.get(sc,sum(map(ord,sc))%4);y=bed(n).astype(np.float32);N=int((b-a)*SR);z=np.tile(y,(N//len(y)+1,1))[:N].copy()
  f1=int(.25*SR);z[:f1]*=np.linspace(0,1,f1)[:,None];z[-f1:]*=np.linspace(1,0,f1)[:,None];r=np.sqrt((z**2).mean());i=int(a*SR);mu[i:i+N]+=z*(.105/r)
i_wow=lambda e:e['i']%2==0
prev=None
for j,e in enumerate(E):
  s0,e0,k=e['s'],e['e'],e['k'];a=e['act'];t=a.split();n=t[0];sc=e['sc']
  if prev and sc!=prev or n=='card':X.whoosh(s0-.38,.75,.22);X.chime(s0-.1,.04)
  prev=sc
  if n=='card':X.fan(s0+.2);dip(s0-.1,e0,.35);continue
  if e['w']=='M':
    y,_=sf.read(AD+f"m{'A' if sc=='m1' else 'B'}.wav");vo_=y*1.0;i=int(s0*SR);vo[i:i+len(y)]+=vo_[:len(vo)-i]*.80
    continue
  if not k:continue
  va,ve=e['a'],e['b'];vd=ve-va;y,_=sf.read(AD+f'{k}.wav');y=y if y.ndim==1 else y.mean(1);w=e['w']
  if _!=SR:import librosa;y=librosa.resample(y.astype(np.float32),orig_sr=_,target_sr=SR)
  y=y/np.sqrt((y[np.abs(y)>.02]**2).mean())*.17;put(vo,rv(y,.05 if sc!='boca' else .16),va,{'E':1.,'C':1.08,'P':1.0,'K':1.05,'G':.85}[w],{'E':-.08,'C':.08,'P':.15,'K':.12,'G':0}[w]);dip(va-.12,ve+.10,.40)
  AT=lambda q:va+vd*q
  if a=='plant faint':X.whoosh(s0+.15,.4,.2);X.crash(s0+.62);put(fx,mar(55),s0+.75,.3)
  if n=='arrive':X.boing(s0+.2);X.boing(s0+.6)
  if n=='breath':X.whoosh(va+.7,1.5,.5);X.grow(va+.7,1.2);dip(va+.6,e0,.2)
  if n=='aqua':X.bub(s0,e0-s0,int(12*(e0-s0)))
  if n=='phone':
    for q in(0,.5):[put(fx,glk(m_)*1.0,s0+q+i_*.045,.10) for i_,m_ in enumerate((88,91)*4)]
    X.no(va+2.3)
  if 'panic' in t:X.buzz(s0+.05);X.boing(s0+.1)
  if n=='title':X.fan(va+.2);X.fan(va+.9);X.crash(va+.6)
  if 'tube' in t:put(fx,f(nz(1.3),300,2500)*np.sin(np.pi*ts(1.3)/1.3),va+1.6,.22);X.splash(va+1.7,.5)
  if n=='pea':X.pop(va+1.7,.8,.35);X.ok(va+1.95)
  if 'teeth' in t and n=='c':X.chime(va+1.6)
  if n=='germs':
    X.bub(s0,e0-s0,10)
    if 'brush' in t or 'run' in t:
      for q in np.arange(s0+.1,e0,.17):put(fx,f(nz(.13),1500,6000)*np.sin(np.pi*ts(.13)/.13),q,.12)
    if 'run' in t:[X.boing(s0+.3+.15*q) for q in range(4)]
  if n=='teeth':
    for q in np.arange(s0+.1,ve,.2):put(fx,f(nz(.14),1500,6000)*np.sin(np.pi*ts(.14)/.14),q,.08)
    X.chime(ve+.1)
  if 'think' in t:X.pop(va,.7)
  if 'rope' in t:X.grow(va,.9);X.boing(va+.9)
  if a=='zoom':X.whoosh(s0+.2,.8,.2);[X.pop(s0+1.0+.15*q,.7+.1*q,.25) for q in range(5)]
  if n=='wash':
    X.bub(s0,e0-s0,int(14*(e0-s0)));z=nz(e0-s0);put(fx,f(z,900,6000),s0,.025)
    if e['i']==42:[X.pop(AT(q),1+.1*i_,.25) for i_,q in enumerate((.22,.38,.52,.78))]
  if 'hurt' in t:X.pop(s0+.5,.6,.3);X.boing(s0+.55);X.boing(s0+1.0)
  if a=='two sock':[put(fx,mar(m_),s0+.3*i_,.2) for i_,m_ in enumerate((52,51,50,49,48,47,46,45))]
  if n=='crab':X.fan(s0+.4);[put(fx,clap(),s0+q,.1) for q in np.arange(1.,e0-s0,.3)]
  if n=='tidy':
    if 'cacao' in t:[X.pop(va+q,1.,.3) for q in(.8,vd*.33+.5)];X.whoosh(AT(.66),.4,.3);X.boing(AT(.66)+.3)
    else:[(X.whoosh(va+.9+q*.36,.4,.12),X.pop(va+1.4+q*.36,.8+.08*q,.25)) for q in range(8)]
  if n=='bed':X.whoosh(AT(.4),.7,.3);X.chime(AT(.62))
  if 'faint' in t and n=='e':X.grow(ve,.5);X.crash(ve+.55)
  if n in('basket','sort'):[X.pop(va+.8+q*.28,.9+.06*q,.2) for q in range(9) if va+.8+q*.28<e0]
  if n=='help':[X.ok(AT(q)) for q in(0,.33,.62)]
  if a=='danger':[X.no(va+q) for q in(.2,.95,1.75)]
  if a=='danger no':[X.buzz(va+.25+.18*q,.18) for q in range(3)];X.crash(va+1.4)
  if n=='trash':
    if t[1]=='2':X.pop(va+.8,.8,.3);X.ok(AT(.62)+.7)
    if t[1]=='3':X.boing(AT(.5))
  if n=='shower':
    d_=(vd*.35+va-s0) if 'off' in t else e0-s0;put(fx,f(nz(d_),1200,8000)*np.minimum(1,np.minimum(ts(d_)/.1,(d_-ts(d_)).clip(0)/.15)),s0,.055);X.bub(s0,e0-s0,int(8*(e0-s0)))
    if 'off' in t:X.pop(AT(.35),.5,.35);X.chime(AT(.6))
  if 'sniff' in t:[put(fx,f(nz(.22),1500,5000)*np.sin(np.pi*ts(.22)/.22),ve+.02+q,.12) for q in(0,.28)]
  if n=='door':
    for q,m_ in((.1,76),(.6,72)):put(fx,glk(m_,1.8)*1.,s0+q,.32)
    dip(s0,va,.3)
  if a=='closet':X.grow(AT(.6),1.2)
  if a=='closet fall':
    X.crash(s0+.12);X.crash(s0+.5);X.crash(s0+.9);[X.pop(s0+.2+q*.05,rg.uniform(.5,1.2),.16) for q in range(30)];[X.boing(s0+.4+.3*q) for q in range(4)];dip(s0,e0,.12)
  if n in('beach','cove'):pass
  if n=='item':
    X.pop(s0+.1,.8,.3)
    if t[1] in('tambor','violao','flauta','chocalho'):toca(put,fx,t[1],ve+.02);dip(ve,e0,.25)
    else:X.chime(s0+.5)
  if n=='e' and 'ronco' in t or a.startswith('item dorminhoco'):put(fx,ronco(),ve+.2,.5);dip(ve,e0,.15)
  if 'palmas' in t:[put(fx,clap(),AT(q),.45) for q in(.5,.63,.78,.92)]
  if n in('steps3','list'):
    m_=a.count('|')+1;[X.pop(AT(.12+.80*q/m_),1+.12*q,.25) for q in range(m_)]
  if n=='balloon':
    if t[1]=='away':
      x=ts(1.8);put(fx,np.sin(2*np.pi*np.cumsum(700+380*np.sin(2*np.pi*7*x)-160*x)/SR)*np.exp(-x*1.1)*.5+f(nz(1.8),900,5000)*np.exp(-x*1.4)*.25,s0+.5,.22)
    if t[1]=='back':X.whoosh(s0+.2,.8,.2);X.chime(s0+1.2)
    if t[1]=='many':[X.pop(AT(q/13),.8+.05*q,.25) for q in range(13)]
    if t[1]=='fly':X.grow(s0+.2,1.4)
  if n=='fila':[X.pop(s0+.4+.35*q,.8+.2*q,.25) for q in range(3)]
  if n=='count':[X.ok(AT(q)) for q in(.50,.59,.68,.78,.89)]
  if n=='share':[X.pop(AT(.13+.21*q),.9+.12*q,.3) for q in range(4)]
  if n=='feel':[X.pop(AT(.26+.11*q),.7+.2*q,.3) for q in range(4)];X.chime(AT(.74))
  if n=='barba':X.boing(va+.7);X.fan(va+1.4)
  if n=='ears':X.boing(AT(.55));X.boing(AT(.55)+.25)
  if n=='under' or n=='puffer':X.bub(s0,e0-s0,int(12*(e0-s0)))
  if a=='puffer big':X.grow(s0,1.3);X.boing(s0+1.35)
  if 'listen' in t:X.pop(ve+.1,1.3,.25)
  if n=='five':X.splash(ve+.05,1.3);put(fx,clap(),ve+.05,.6);X.chime(ve+.2)
  if a=='edped castle':X.fan(s0+.1)
  if n=='frutas':[X.ok(AT(q)) for q in(.02,.34,.60)]
  if n=='cores':[X.pop(AT(q),.8+.2*i_,.3) for i_,q in enumerate((.02,.25,.44,.66))];X.fan(AT(.9))
  if n=='dino':
    x=ts(1.1);put(fx,np.tanh(3*np.sin(2*np.pi*np.cumsum(150-60*x+18*np.sin(2*np.pi*23*x))/SR))*np.sin(np.pi*x/1.1)*.4,s0+.05,.16);[put(fx,f(nz(.09),700,5000)*np.exp(-ts(.09)*40),AT(.6)+.45*q,.4) for q in range(6)]
  if n=='jump':[X.boing(q) for q in np.arange(s0+.3,e0-.2,math.pi/4.6)]
  if n=='along':[X.whoosh(q,.6,.12) for q in np.arange(s0,e0-.5,1.2)]
  if n=='tomate':X.grow(va+.3,1.4);put(fx,f(nz(2.2),3500,9000)*np.minimum(1,ts(2.2)/.3)*np.exp(-ts(2.2)*.8),AT(.5),.05)
  if n=='quadrado':X.buzz(AT(.5));X.buzz(AT(.5)+.4)
  if n=='tela':dip(s0,e0,.5)
  if n=='dorme':dip(s0,e0,.3);X.chime(s0+.2,.04,(84,79,76,72))
  if n=='heart':[put(fx,sweep(95,48,.2)*np.exp(-ts(.2)*13),q,.7) for q in np.arange(s0+.1,e0-.1,2*math.pi/9)]
  if n=='race':
    if t[1]=='go':[X.no(va),X.no(AT(.38)),X.fan(AT(.75))]
    if t[1]=='mid':[put(fx,f(nz(.05),200,1800)*np.exp(-ts(.05)*50),q,.35) for q in np.arange(s0,e0,.12)]
    if t[1]=='fall':X.crash(s0+.6);X.boing(s0+.75)
    if t[1]=='help':X.chime(AT(.6))
    if t[1]=='end':X.fan(s0+1.2);X.fan(s0+2.0);put(fx,f(nz(2.6),700,5000)*np.sin(np.pi*ts(2.6)/2.6),s0+1.2,.10)
  if 'wow' in t and i_wow(e):X.boing(s0+.05)
  if 'sad' in t:dip(s0,e0,.25)
  if 'hearts' in t or a=='plant happy':X.chime(s0+.3,.07,(76,79,83,88))
  if 'happy' in t and n=='e':X.chime(va,.05)
c=E[-1];X.fan(c['s']+.3);[X.pop(c['s']+q,1,.25) for q in(1.3,2.2)]
G=smooth(g)[:len(mu)].astype(np.float32);G=np.pad(G,(0,len(mu)-len(G)))[:,None];mu*=G;fx*=np.float32(.62);mu+=fx;mu+=vo;del fx,vo,G
N=int(END*SR);m=mu[:N];fo=int(1.2*SR);m[-fo:]*=np.linspace(1,0,fo,dtype=np.float32)[:,None];master(m,f'/home/claude/ser/out/{EP}_mix.wav');print('mix',END)

import numpy as np,soundfile as sf,subprocess,sys
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;rg=np.random.default_rng(3)
def f(x,lo=None,hi=None,o=2):
  s=butter(o,[lo,hi],'band',fs=SR,output='sos') if lo and hi else butter(o,lo or hi,'high' if lo else 'low',fs=SR,output='sos');return sosfilt(s,x,axis=0)
ts=lambda d:np.arange(int(d*SR))/SR
nz=lambda d:rg.standard_normal(int(d*SR))
def sweep(a,b,d):x=ts(d);fr=a*(b/a)**(x/d);return np.sin(2*np.pi*np.cumsum(fr)/SR)
def put(b,x,t,g=1,p=0):
  i=int(t*SR)
  if i<0 or i>=len(b):return
  x=x[:len(b)-i];b[i:i+len(x),0]+=x*g*np.sqrt((1-p)/2)*1.41;b[i:i+len(x),1]+=x*g*np.sqrt((1+p)/2)*1.41
bus=lambda T:np.zeros((int((T+3)*SR),2),np.float32)
hz=lambda m:440*2**((m-69)/12)
_c={}
def pl(m,d=1.3):
  if m not in _c:
    fr=hz(m);p=SR/fr;n=int(p);b=f(rg.uniform(-1,1,n),None,5200);y=np.zeros(int(d*SR));y[:n]=b-b.mean();fc=p-n
    for i in range(n,len(y),n-1):
      e=min(i+n-1,len(y));s=y[i-n:e-n];s1=y[max(0,i-n-1):e-n-1]
      if len(s1)<len(s):s1=np.concatenate([[0],s1])
      y[i:e]=.9955*((1-(.35+fc*.3))*s+(.35+fc*.3)*s1)
    _c[m]=f(y*np.minimum(1,(d-ts(d))/.2),160)/(np.abs(y).max()+1e-6)
  return _c[m]
def glk(m,d=1.):x=ts(d);return(np.sin(2*np.pi*hz(m)*x)+.3*np.sin(2*np.pi*hz(m)*3*x)*np.exp(-x*8))*np.exp(-x*5)
def mar(m):x=ts(.45);return(np.sin(2*np.pi*hz(m)*x)+.35*np.sin(2*np.pi*hz(m)*4*x)*np.exp(-x*30))*np.exp(-x*9)
def bas(m,d=.6):x=ts(d);return(np.sin(2*np.pi*hz(m)*x)+.25*np.sin(4*np.pi*hz(m)*x))*np.exp(-x*4)*np.minimum(1,x/.005)
kick=lambda:sweep(150,48,.22)*np.exp(-ts(.22)*14)
clap=lambda:f(nz(.16),900,5000)*np.exp(-ts(.16)*26)
shk=lambda:f(nz(.06),6000)*np.exp(-ts(.06)*60)
CH={'C':(67,60,64,72),'G':(67,62,67,71),'Am':(69,60,64,69),'F':(69,60,65,69)};BA={'C':48,'G':43,'Am':45,'F':41}
def songarr(b,t0,sg,bpm,intro=2,outro=2,tr=-3,vol=1.,lead=False):
  bt=60/bpm;bars=['C','G'][:intro]+sum([[('C','G'),('Am','F'),('C','G'),('F','GC')][i%4] for i in range(len(sg))],())if 0 else ['C','G'][:intro]
  for i in range(len(sg)):bars+=[('C','G'),('Am','F'),('C','G'),('F','GC')][i%4]
  bars+=['F','C'][:outro]
  for q,c in enumerate(bars):
    ln=(q-intro)//2;cho=0<=ln<len(sg) and 'K' in sg[ln][0]
    for h in range(8):
      cc=c if c!='GC' else ('G' if h<4 else 'C');t=t0+(q*4+h*.5+(.04 if h%2 else 0))*bt;dn=h%2==0
      if h in(0,2,3,4,6,7) or cho:
        for w,m in enumerate(CH[cc] if dn else CH[cc][::-1]):put(b,pl(m+tr),t+w*.011,(.085 if dn else .055)*vol,.3)
      if h%4==0:put(b,bas(BA[cc]+tr+(7 if h==4 and c!='GC' else 0)),t,.24*vol)
      put(b,shk(),t,(.045 if dn else .03)*vol,-.35)
      if q>=intro-1:
        if h%4==0 or (cho and h==5):put(b,kick(),t,.42*vol)
        if h%4==2:put(b,clap(),t,(.16 if cho else .09)*vol,.1)
  for i,(w,x,no) in enumerate(sg):
    t=0
    for m,d in no:
      if 'K' in w or lead:put(b,glk(m+12+tr),t0+((intro*4+i*8)+t)*bt,(.045 if not lead else .09)*vol,-.3)
      t+=d
  for h,m in enumerate((67,69,71,72,76,74,71,67) if intro else ()):put(b,glk(m+12+tr),t0+h*bt,.07*vol,-.3)
  put(b,pl(72+tr),t0+len(bars)*4*bt,.12*vol)
def loop(b,a,e,kind):
  """fundo dos dialogos"""
  bt=60/{'alegre':112,'esperto':104,'doce':84}[kind];pr={'alegre':['C','G','Am','F','C','G','F','G'],'esperto':['C','C','F','G','Am','F','G','G'],'doce':['F','C','G','Am','F','C','G','C']}[kind];mel={'alegre':[76,0,79,76,74,0,72,74,72,0,69,72,76,74,72,0],'esperto':[72,0,67,0,69,71,72,0,65,0,69,72,71,0,67,0],'doce':[69,0,0,72,67,0,64,0,67,0,0,71,72,0,0,0]}[kind];t=a;i=0
  while t<e:
    c=pr[(i//4)%8]
    if kind=='doce':
      for w in(0,1):put(b,pl(CH[c][(i*2+w)%4]),t+w*.5*bt,.12,.2)
    elif kind=='esperto':
      for w in(0,1):put(b,mar([CH[c][1],CH[c][2],CH[c][0],CH[c][3]][(i*2+w)%4]),t+w*.5*bt,.11,.25)
      if i%2:put(b,clap(),t,.03)
    else:
      for w,m in enumerate(CH[c]):put(b,pl(m),t+w*.012,.09,.25);put(b,pl(m),t+(.54*bt)+w*.012,.05,.25)
    if i%2==0:put(b,bas(BA[c]+(7 if i%4==2 else 0)),t,.17)
    for h in(0,1):
      m=mel[(i*2+h)%16]
      if m:put(b,(mar if kind!='doce' else glk)(m+(0 if kind!='doce' else 12)),t+h*.5*bt,.07 if kind!='doce' else .04,-.25)
    if kind!='doce':put(b,shk(),t+.5*bt,.04,-.3)
    t+=bt;i+=1
# efeitos
class FX:
  def __init__(s,b):s.b=b
  def splash(s,t,g=1,d=1.1):
    x=nz(d);put(s.b,f(x,500,7000)*np.exp(-ts(d)*4)*np.minimum(1,ts(d)/.02),t,.33*g);put(s.b,f(x,None,300)*np.exp(-ts(d)*9),t,.8*g)
  def pop(s,t,p=1.,g=.2):put(s.b,sweep(420*p,1100*p,.09)*np.sin(np.pi*ts(.09)/.09),t,g)
  def coin(s,t):
    for q,(a,d) in enumerate(((1976,0),(2637,.07))):put(s.b,np.sin(2*np.pi*a*ts(.6))*np.exp(-ts(.6)*8),t+d,.10)
    put(s.b,f(nz(.05),3000,9000)*np.exp(-ts(.05)*70),t,.12)
  def whoosh(s,t,d=.5,g=.2):put(s.b,f(nz(d),400,3000)*np.sin(np.pi*ts(d)/d)**2,t,g)
  def chime(s,t,g=.07,ns=(72,76,79,84)):[put(s.b,glk(m+12),t+i*.08,g,.2*(-1)**i) for i,m in enumerate(ns)]
  def fan(s,t):
    for i,(m,d) in enumerate(((67,0),(72,.13),(76,.26),(79,.39),(84,.55))):
      put(s.b,glk(m+12,1.2),t+d,.09);put(s.b,pl(m),t+d,.16);put(s.b,pl(m-12),t+d,.10)
    put(s.b,f(nz(1.2),5000)*np.exp(-ts(1.2)*3),t+.55,.05)
  def ok(s,t):s.chime(t,.08,(79,84))
  def no(s,t):put(s.b,mar(60),t,.25);put(s.b,mar(55),t+.16,.25)
  def boing(s,t):x=ts(.5);put(s.b,np.sin(2*np.pi*(230*x+18*np.sin(2*np.pi*9*x)*np.exp(-x*5)+110*x*x))*np.exp(-x*6),t,.22)
  def crash(s,t):put(s.b,f(nz(.7),150,3000)*np.exp(-ts(.7)*7),t,.4);put(s.b,sweep(150,45,.3)*np.exp(-ts(.3)*12),t,.6)
  def bub(s,t,d=1.5,n=22):
    for i in range(n):a=rg.uniform(220,700);q=rg.uniform(.05,.11);put(s.b,sweep(a,a*2.1,q)*np.sin(np.pi*ts(q)/q),t+rg.uniform(0,d),.09,rg.uniform(-.5,.5))
  def buzz(s,t,d=.35):x=ts(d);put(s.b,f(np.sign(np.sin(2*np.pi*155*x)),None,900),t,.08)
  def grow(s,t,d=1.3):x=sweep(130,420,d);put(s.b,x*(1+.5*np.sin(2*np.pi*14*ts(d)))*np.sin(np.pi*ts(d)/d)**.5,t,.16)
def waves(b,g=1.):
  n=len(b);t=np.arange(n)/SR
  for ch,ph in((0,0),(1,.9)):
    w=f(rg.standard_normal(n).astype(np.float32),250,2600,1);l=(.5+.5*np.sin(2*np.pi*t/6.5+ph))**2;b[:,ch]+=.022*g*w*(.25+l)
ir=nz(.35)*np.exp(-ts(.35)*14);ir/=np.sqrt((ir**2).sum());rv=lambda x,g=.05:x+g*fftconvolve(x,ir)[:len(x)]
def smooth(g):
  k=np.hanning(int(.3*SR/480));return np.repeat(fftconvolve(g,k/k.sum(),'same'),480)
def master(m,out):
  m=np.tanh(m*1.05)/1.05;sf.write('aud/_m.wav',m/max(1,np.abs(m).max()),SR);subprocess.run(f'ffmpeg -v error -y -i aud/_m.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 {out}',shell=True,check=True)
import sing,tl
def episode():
  import ep_tl
  E,END=ep_tl.build();mu,fx,vo,am=bus(END),bus(END),bus(END),bus(END);X=FX(fx);waves(am)
  a0,_=sf.read('aud/mix0.wav');n=int(ep_tl.OFF*SR);old=a0[:n].copy();fo=int(.25*SR);old[-fo:]*=np.linspace(1,0,fo)[:,None]
  g=np.ones(len(mu)//480+1);dip=lambda a,b,v:g.__setitem__(slice(int(max(0,a)*100),int(b*100)),np.minimum(g[int(max(0,a)*100):int(b*100)],v))
  sc={};
  for e in E:
    if e[3].startswith('card') or e[5]<=e[4]:continue
    sc.setdefault(e[0],[e[4],e[5]])[1]=e[5]
  for k,kd in dict(l2='esperto',l3='alegre',l4='alegre',l5='doce',l6='esperto',l7='doce',l8='esperto',l9='doce',l10='alegre',fim='alegre',cred='alegre').items():loop(mu,sc[k][0],sc[k][1]-(.3 if k!='fim' else 0),kd)
  prev=None
  for i,e in enumerate(E):
    s,w,x,a,s0,e0,k=e;t=a.split()
    if s!=prev and s!='cred' or t[0]=='card':X.whoosh(s0-.38,.75,.22);X.splash(s0-.1,.18,.7)
    prev=s
    if t[0]=='card':X.fan(s0+.2);dip(s0-.2,e0,0);continue
    if w=='M':
      sg,bpm=(sing.SONG1,116) if s=='m1' else (sing.SONG2,108);songarr(mu,s0,sg,bpm)
      for q,gg,p in(('E',.95,-.12),('C',.95,.12),('K',.42,0)):
        y,_=sf.read(f'aud/{s}_{q}.wav');y=rv(f(y,90),.16)
        if q=='K':put(vo,y,s0+.012,gg*.8,-.55);put(vo,y,s0+.028,gg*.8,.55)
        else:put(vo,y,s0,gg,p)
      continue
    if not k:continue
    va,vd=tl.V[k],tl.D[k];y,_=sf.read(f'aud/{k}.wav');put(vo,rv(y),va,1.06 if w=='C' else 1.,{'E':-.08,'C':.08,'P':0}[w]);dip(va-.15,va+vd+.12,.30)
    ve=va+vd
    if 'wish' in t:[X.pop(va+q,1+.15*j) for j,q in enumerate((.6,2.1,3.0))]
    if t[0]=='puffer':
      X.bub(s0,e0-s0,int(14*(e0-s0)))
      if t[1]=='eat':[X.pop(s0+1.2+j*.42,.6+.1*j,.25) for j in range(7) if s0+1.2+j*.42<e0]
      else:X.grow(s0,1.3);X.boing(s0+1.35);put(fx,sweep(500,120,.9)*np.sin(np.pi*ts(.9)/.9)*.5+f(nz(.9),300,1200)*np.sin(np.pi*ts(.9)/.9)*.4,s0+2.5,.15)
    if t[0]=='under':X.bub(s0,e0-s0,int(10*(e0-s0)))
    if a=='two jars':X.chime(s0+.1)
    if t[0]=='jar':
      if len(t)==2 and i and E[i-1][3]!=a:X.pop(s0+.05,.8);X.chime(s0+.3,.05)
      if 'count' in t:X.coin(va+.16)
      if 'drop' in t:X.coin(va+1.53)
      if 'has' in t:X.chime(s0,.06)
    if a=='choice':[X.pop(s0+.85+.35*j,1+.2*j) for j in range(3)]
    if 'pick' in t:X.ok(va+.95)
    if 'bike' in t:X.whoosh(s0+.1,.9,.2);[X.ok(s0+1.1+.25*j) for j in range(2)]
    if 'math' in t:X.pop(va);X.ok(va+1.75)
    if a=='edped coin':X.coin(va+1.8)
    if 'bucket' in t and t[0]=='ped':X.chime(s0+.1)
    if 'hearts' in t:X.chime(s0+.3,.05,(76,79,83,88))
    if t[0] in('quest','steps'):[X.pop(va+vd*q,1+.15*j) for j,q in enumerate((.40,.56,.78) if t[0]=='quest' else (.36,.56,.80))]
    if t[0]=='quiz':X.pop(s0+.05) if len(t)==2 else (X.ok(va) if t[2]=='yes' else X.no(va))
    if a=='build 0':X.splash(va+.9,.4)
    if a=='build 1':[put(fx,kick(),va+.24+j*.483,.4) for j in range(int(vd/.483))]
    if a=='build 2':X.fan(va+1.75)
    if 'find' in t:X.ok(ve+.38)
    if t[0]=='trash' and t[1] in '123':X.whoosh(s0,.8,.2);X.boing(s0+.8)
    if a=='trash 3':X.fan(s0+.9)
    if t[0]=='crab':[put(fx,clap(),s0+j*.37,.10) for j in range(int((e0-s0)/.37))]
    if t[0]=='broken':X.crash(s0+.5);dip(s0,s0+1.3,0)
    if a=='edped castle':X.fan(s0+.1)
    if t[0]=='cam':[X.pop(va+vd*q) for q in(.33,.5,.66)]
    if t[0]=='five':X.splash(ve+.05,1.3);put(fx,clap(),ve+.05,.6);X.chime(ve+.2)
    if 'laugh' in t and s=='l7':pass
    if t[0]=='flip':X.whoosh(s0,1.2,.35);X.splash(s0+1.35,1.6,1.6);X.splash(s0+1.95,1.0);X.bub(s0+2,.8,12);dip(s0+1.2,e0,.25)
  c=[e for e in E if e[0]=='cred'][0];put(fx,f(nz(.08),2000,9000)*np.exp(-ts(.08)*50),c[4],.5);X.chime(c[4]+1.2)
  G=smooth(g)[:len(mu)];G=np.pad(G,(0,len(mu)-len(G)))[:,None]
  # nas musicas sem reducao
  m=vo+fx*.85+mu*G*.85+am;m[:n]=old;N=int(END*SR);m=m[:N];fo=int(1.0*SR);m[-fo:]*=np.linspace(1,0,fo)[:,None];master(m,'aud/ep_mix.wav');print('ep',END)
def reels():
  import ep
  ep.s.setf('V');T=ep.loadr();mu,fx,vo,am=bus(T),bus(T),bus(T),bus(T);X=FX(fx);RE=ep.RE
  songarr(mu,RE[4]['s'],sing.SONG1[4:8],116,0,0,vol=1.1,lead=True);loop(mu,RE[1]['s'],RE[2]['s']-.05,'esperto')
  g=np.ones(len(mu)//480+1)
  for r in RE:
    y,_=sf.read(f"aud/r{r['i']}.wav");put(vo,rv(y),r['a'],1.05,-.06 if r['w']=='E' else .06);g[int((r['a']-.1)*100):int((r['b']+.1)*100)]=.42
  X.boing(RE[0]['s']+.05);X.pop(RE[0]['a']+.9,.8,.3);[X.buzz(RE[1]['s']+q) for q in(.2,1.1,2.0)];X.splash(RE[2]['s']+.3,1.6,1.6);X.chime(RE[2]['s']+.6);X.whoosh(RE[3]['s'],.3,.3);X.boing(RE[3]['s'])
  a,b=RE[5]['a'],RE[5]['b'];X.chime(RE[5]['s']+.1);X.pop(a+.36*(b-a));X.fan(a+.6*(b-a)-.1);X.bub(RE[6]['s'],1.8,24);X.grow(RE[6]['a']+.4,.7);X.fan(RE[7]['s']+.1);X.pop(RE[7]['s']+1.2);X.chime(RE[8]['a']+.2)
  end=RE[8]['b']
  G=smooth(g)[:len(mu)];G=np.pad(G,(0,len(mu)-len(G)))[:,None];m=(vo+fx*.85+mu*G*.95+am)[:int(T*SR)];fo=int(.5*SR);m[-fo:]*=np.linspace(1,0,fo)[:,None];master(m,'aud/re_mix.wav');print('re',T,[round(r['s'],1) for r in RE])
if __name__=='__main__':episode() if sys.argv[1]=='e' else reels()
def ronco():
  x=ts(1.5);e1=np.sin(np.pi*np.clip(x/.8,0,1))**.7;y=np.tanh(3*np.sin(2*np.pi*np.cumsum(72+26*x)/SR)*(.55+.45*np.sign(np.sin(2*np.pi*26*x))))*e1*.5+f(nz(1.5),150,900)*e1*.35
  q=np.clip((x-.85)/.6,0,1);return y+np.sin(2*np.pi*np.cumsum(620+260*np.sin(np.pi*q))/SR)*np.sin(np.pi*q)*.16
def toca(put,fx,n,t0):   # som dos instrumentos
  if n=='tambor':[put(fx,sweep(170,70,.25)*np.exp(-ts(.25)*13),t0+q,.55) for q in(0,.22,.44)]
  if n=='violao':[put(fx,(np.sin(2*np.pi*hz(m)*ts(1.1))+.5*np.sin(4*np.pi*hz(m)*ts(1.1))+.25*np.sin(6*np.pi*hz(m)*ts(1.1)))*np.exp(-ts(1.1)*4.5),t0+.09*i,.13) for i,m in enumerate((60,64,67,72))]
  if n=='flauta':[put(fx,(np.sin(2*np.pi*hz(m)*ts(.24)+.12*np.sin(2*np.pi*5.5*ts(.24)))+.03*nz(.24))*np.sin(np.pi*ts(.24)/.24)**.5,t0+.2*i,.13) for i,m in enumerate((79,83,86,91))]
  if n=='chocalho':[put(fx,f(nz(.1),4000,11000)*np.exp(-ts(.1)*30),t0+.15*i,.35) for i in range(6)]

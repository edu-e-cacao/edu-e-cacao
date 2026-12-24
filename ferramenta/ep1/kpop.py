import sys
from mus import *
import mus,ep_snd as Q
OUT='/home/claude/ep2/a/'
CHD={'F':(65,69,72),'G':(67,71,74),'Am':(69,72,76),'C':(72,76,79),'E':(64,68,71),'Dm':(62,65,69),'D':(62,66,69),'Bm':(71,74,78),'A':(69,73,76)}
RT={'F':41,'G':43,'Am':45,'C':48,'E':40,'Dm':38,'D':38,'Bm':47,'A':45}
def ssaw(ms,d,ct=4200):
  x=ts(d);L=np.zeros(len(x));Rr=np.zeros(len(x))
  for m in ms:
    for i,dt in enumerate((-.14,-.08,0,.07,.13)):
      s=saw(hz(m+dt),x+rg_(i,m));L+=s*(1 if i%2 else .6);Rr+=s*(.6 if i%2 else 1)
  e=np.minimum(1,x/.008)*np.minimum(1,(d-x)/.03);return np.stack([f(L,180,ct)*e,f(Rr,180,ct)*e],1)/(len(ms)*4)
rg_=lambda i,m:(i*.37+m*.013)%1
def puts(b,y,t,g):
  i=int(t*SR);n=min(len(y),len(b)-i)
  if i>=0 and n>0:b[i:i+n]+=y[:n]*g
def kk():x=ts(.28);return np.tanh(2.2*np.sin(2*np.pi*np.cumsum(48+150*np.exp(-x*38))/SR)*np.exp(-x*9))
def sn():x=ts(.24);return np.tanh(1.6*(f(nz(.24),900,9500)*np.exp(-x*17)+.7*np.sin(2*np.pi*205*x)*np.exp(-x*24)))
def bs(m,d):x=ts(d);return f(np.tanh(2.5*(np.sin(2*np.pi*hz(m)*x)+.5*saw(hz(m),x)+.3*saw(hz(m)*1.005,x))),None,900)*np.minimum(1,x/.004)*np.minimum(1,(d-x)/.02)
def rise(d):x=ts(d);y=nz(d);return f(y,1500,9000)*(x/d)**2.2+.35*np.sin(2*np.pi*np.cumsum(300*(8**(x/d)))/SR)*(x/d)**2
def crash():return f(nz(1.6),3500)*np.exp(-ts(1.6)*2.8)
def arr(T,bpm,secs,tr):
  """secs: (inicio em tempos, compassos, tipo, acordes por compasso)"""
  bt=60/bpm;mu,dr=Q.bus(T),Q.bus(T);kt=[]
  for st,nb,kind,ch in secs:
    for q in range(nb):
      c=ch[q%len(ch)];t=(st+q*4)*bt;ms=[m+tr for m in CHD[c]];r=RT[c]+tr;r=r+12 if r<34 else r
      if kind=='drop':
        for h in range(4):kt.append(t+h*bt);put(dr,kk(),t+h*bt,.62)
        for h in(1,3):put(dr,sn(),t+h*bt,.26);put(dr,clap(),t+h*bt,.30)
        for h in range(16):put(dr,hat(h%4==2),t+h*.25*bt,.05 if h%2 else .075,.35 if h%2 else -.3)
        for h,dd in((0,.7),(.75,.7),(1.5,1.),(2.5,.7),(3.25,.7)):puts(mu,ssaw([ms[0]-12]+ms+[ms[1]+12],dd*bt),t+h*bt,.22)
        for h in(0,.75,1.5,2,2.75,3.5):put(mu,bs(r,.42*bt),t+h*bt,.24)
        for h in range(8):put(mu,chip(ms[(h*2)%3]+12+(12 if h%4==3 else 0),.22*bt,.3),t+h*.5*bt,.045,.5 if h%2 else -.5)
      elif kind=='rap':
        for h in(0,1.75,2.5):kt.append(t+h*bt);put(dr,kk(),t+h*bt,.62)
        for h in(1,3):put(dr,sn(),t+h*bt,.32)
        for h in range(16):put(dr,hat(),t+h*.25*bt,.07 if h%2==0 else .035,.3)
        if q%2:[put(dr,hat(),t+(3+w/6)*bt,.05,.3) for w in range(6)]
        for h,d in((0,1.4),(1.75,.6),(2.5,1.2)):put(mu,bs(r,d*bt),t+h*bt,.30)
        for h in(.5,1.5,2.5,3.5):puts(mu,ssaw(ms,.16),t+h*bt,.10)
      elif kind=='pre':
        for h in range(4*(1 if q<nb-1 else 2)):put(dr,sn(),t+h*(1 if q<nb-1 else .5)*bt,.12+.16*(q*4+h)/(nb*4))
        puts(mu,ssaw([ms[0]-12]+ms,4*bt*.98,1200+900*q),t,.20);put(mu,bs(r,3.6*bt),t,.18)
    if kind=='drop':put(dr,crash(),st*bt,.16)
    if kind=='pre':put(dr,rise(nb*4*bt),st*bt,.13)
  g=np.ones(len(mu))
  for t in kt:i=int(t*SR);n=int(.26*SR);g[i:i+n]=np.minimum(g[i:i+n],.28+.72*(np.arange(n)/n)[:len(g[i:i+n])]**1.4)
  return mu*g[:,None]+dr
MG=.60
def shout(b,tx,t,d,g=.8):gang(b,lambda s,fo:chant(s,tx,d,2,fo-.02,1.3),t,g)
def finish(vo,mu,T,name):
  ir=nz(.9)*np.exp(-ts(.9)*6);ir/=np.sqrt((ir**2).sum());w=np.stack([fftconvolve(vo[:,c],np.roll(ir,c*37))[:len(vo)] for c in(0,1)],1);e=np.sqrt(sosfilt(butter(1,6,fs=SR,output='sos'),vo.mean(1)**2).clip(0));g=1/(1+3.6*e)[:,None]
  m=(vo*1.22+.17*w+mu*MG*g)[:int(T*SR)];k=int(.5*SR);m[-k:]*=np.linspace(1,0,k)[:,None];Q.master(m,OUT+name+'.wav');sf.write(OUT+name+'_v.wav',vo[:int(T*SR)].mean(1),SR);print(name,T,flush=True)
VS_=[(1,1.0,0,.92,0),(3,1.04,-.55,.46,0),(2,1.02,.55,.46,0)]
def lead(vo,ly,no,be,bpm,tr,t,full=True):
  for sid,fo,p,g,o in VS_:
    y,pre=sing(sid,ly,no,be,bpm,tr+o,1.0 if o else 1.1,fo,.2 if not o else .5);put(vo,y,t-pre+(.012 if p else 0),g,p)
cl=lambda l:re.sub('[-_]',lambda m:'' if m[0]=='-' else ' ',l)
import json
def A():
  global VS_,MG;MG=.50;VS_=[(3,1.0,0,.95,0),(5,1.0,0,.60,-12),(1,1.03,-.6,.36,0),(4,1.03,.6,.36,0)]
  bpm=126;bt=60/bpm;tr=-7;H=[('Es-co-va, es-co-va!',[69,72,76,74,72,74],[.5,.5,1,.5,.5,1]),('Faz o den-te bri-lhar!',[72,72,74,76,79,76],[.5,.5,.5,.5,.5,1.5]),('Bri-lha, bri-lha, sor-ri-so no ar!',[77,76,74,72,74,76,74,72,74],[.5,.5,.5,.5,1,.5,.5,1,2]),('Xi-qui, xi-qui, xá! Xi-qui, xi-qui, xá!',[76,76,79,79,76,74,74,72,71,69],[.5,.5,.5,.5,2,.5,.5,.5,.5,2])]
  ch=['F','G','Am','C','F','G','Am','Am'];N=0;L=[];se=[(0,1,'pre',['Am'])];x0=4
  def chorus(b0):
    se.append((b0,8,'drop',ch))
    for i,(ly,no,be) in enumerate(H):
      t=(b0+i*8)*bt;lead(vo,ly,no,be,bpm,tr,t);L.append((b0+i*8,cl(ly),be,'K'))
      if i==0:shout(vo,'Ê! Ê!',t+5*bt,1.3*bt,.7);L.append((b0+i*8+5,'Ê! Ê!',[1,1],'G'))
      if i==1:shout(vo,'Uô, ô, ô!',t+5*bt,2.2*bt,.7);L.append((b0+i*8+5,'Uô, ô, ô!',[1,.5,.5],'G'))
  T=(4+32+32+16+32+32+4)*bt;vo=Q.bus(T);chorus(4);b=36
  se.append((b,8,'rap',['Am','F','C','G']))
  for i,l in enumerate(['Acordei com um bafo de dragão!','Peguei minha escova com a mão!','Uma ervilha de pasta, e então...','começa logo a agitação!']):put(vo,chant(5,l,6.4*bt,3,1.08,1.3),(b+i*8)*bt,1.05);L.append((b+i*8,l,None,'E'))
  b=68;se.append((b,4,'pre',['F','G','Am','E']))
  for i,(l,r) in enumerate((('Escova em cima!','Em cima!'),('Escova embaixo!','Embaixo!'),('Escova a língua!','A língua!'),('E agora, vai!',None))):
    put(vo,chant(6,l,2.3*bt,1,.9,1.5),(b+i*4)*bt,1.1);L.append((b+i*4,l,None,'C'))
    if r:shout(vo,r,(b+i*4+2.6)*bt,1.2*bt,.75)
  chorus(84);chorus(116);se.append((148,1,'drop',['Am']));mu=arr(T,bpm,se,tr);finish(vo,mu,T,'mA');json.dump(dict(bpm=bpm,T=T,L=L),open(OUT+'mA.json','w'))
def B_():
  bpm=128;bt=60/bpm;tr=-7;H=[('Vapt! Vupt! Var-re_o chão!',[76,79,76,74,72],[1,1,.5,.5,1.5]),('Vapt! Vupt! Sa-bão na mão!',[76,79,77,76,74,71],[1,1,.5,.5,.5,1.5]),('To-do mun-do_a-ju-dan-do_a ca-sa vai bri-lhar!',[72,72,74,76,76,74,72,74,76,77,76,74],[.5]*10+[1,1.5]),('Vapt! Vupt! Lá, lá, lá, lá, lá!',[76,79,79,77,76,74,72],[1,1,.5,.5,.5,.5,2])]
  ch=['C','G','Am','F','C','G','F','C'];L=[];se=[(0,1,'pre',['G'])]
  T=(4+32+32+16+32+32+4)*bt;vo=Q.bus(T)
  def chorus(b0):
    se.append((b0,8,'drop',ch))
    for i,(ly,no,be) in enumerate(H):
      t=(b0+i*8)*bt;lead(vo,ly,no,be,bpm,tr,t);L.append((b0+i*8,cl(ly),be,'K'))
      if i<2:r=['Varre o chão!','Sabão na mão!'][i];shout(vo,r,t+5.2*bt,1.9*bt,.75);L.append((b0+i*8+5.2,r,None,'G'))
  chorus(4);b=36;se.append((b,8,'rap',['Am','F','C','G']))
  for i,(w,l) in enumerate((('C','Cada coisa no seu lugar, rapaz!'),('C','Brinquedo na caixa! Roupa no cesto!'),('E','Eu lavo, você seca, e a gente faz a festa!'),('E','Com a mamãe e o papai, é muito mais legal!'))):put(vo,chant(6 if w=='C' else 5,l,6.4*bt,0 if w=='C' else 3,.9 if w=='C' else 1.08,1.5 if w=='C' else 1.3),(b+i*8)*bt,1.08);L.append((b+i*8,l,None,w))
  b=68;se.append((b,4,'pre',['F','G','Am','G']))
  for i,(l,r) in enumerate((('Quem ajuda em casa?','Eu, eu!'),('Quem guarda o brinquedo?','Eu, eu!'),('Quem é campeão?','Eu, eu!'),('Então, vai!',None))):
    put(vo,chant(5,l,2.4*bt,3,1.08,1.4),(b+i*4)*bt,1.1);L.append((b+i*4,l,None,'E'))
    if r:shout(vo,r,(b+i*4+2.7)*bt,1.1*bt,.8);L.append((b+i*4+2.7,r,None,'G'))
  chorus(84);chorus(116);se.append((148,1,'drop',['C']));mu=arr(T,bpm,se,tr);finish(vo,mu,T,'mB');json.dump(dict(bpm=bpm,T=T,L=L),open(OUT+'mB.json','w'))
if __name__=='__main__':
  (A if sys.argv[1]=='A' else B_)()
  from tts import asr;import librosa
  x,sr=sf.read(OUT+'m'+sys.argv[1]+'.wav');y=librosa.resample(x.mean(1).astype(np.float32),orig_sr=sr,target_sr=16000)
  for q in range(0,int(len(y)/16000),15):s=y[q*16000:(q+15)*16000];print(q,'P',rec(s,16000)[0][:150],'| W',asr(s,16000)[:150])

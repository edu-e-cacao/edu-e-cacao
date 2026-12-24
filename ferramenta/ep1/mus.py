import numpy as np,soundfile as sf,subprocess,pyworld as pw,difflib,re,sys
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from scipy.ndimage import gaussian_filter1d as gf
from nv import say;from pk import rec,score
from casting import act
import ep_snd as Q
from ep_snd import put,pl,glk,bas,kick,clap,shk,ts,nz,sweep,hz
SR=48000;VS=44100;FP=5.
f=Q.f
import os
_tm={}
def tts(sid,t,sp,n=3):
  k_=(sid,t,round(float(sp),2))
  if k_ not in _tm:_tm[k_]=_tts(sid,t,sp,min(n,3))
  return _tm[k_]
def _tts(sid,t,sp,n=5):
  b=None
  n=max(n,4)
  for k in range(n):
    x,sr=say('S',sid,t if k<2 else t.strip('!?.')+'.',sp*(1-.06*k),16)
    if (np.abs(x)>.02).sum()<2000:
      if b is None and k==n-1:x,sr=say('S',(sid+1)%5,t+' '+t,1.0,16)
      else:n_=0;continue
    r,h=score(x,sr,t)
    if b is None or r>b[0]:b=(r,x)
    if r>.97:break
  i=np.nonzero(np.abs(b[1])>.008)[0];return b[1][max(0,i[0]-300):i[-1]+1500].astype(np.float64)
strip=lambda s:''.join(dict(zip('áàâãéêíóôõúç','aaaaeeiooouc')).get(c,c) for c in s.lower())
def align(x,syl):
  """tempo (s) da vogal de cada silaba"""
  _,tk=rec(x,VS);T=len(x)/VS;hy='';ht=[]
  for j,(w,a) in enumerate(tk):
    w=re.sub('[^a-z0-9]','',strip(w));e=tk[j+1][1] if j+1<len(tk) else T-.1
    e=min(e,a+.09*max(1,len(w)))
    for q,c in enumerate(w):hy+=c;ht.append(a+(e-a)*(q+.3)/len(w))
  rf='';vi=[]
  for s_ in syl:
    c=re.sub('[^a-z]','',strip(s_));v=next((q for q,ch in enumerate(c) if ch in 'aeiou'),0);vi.append(len(rf)+v);rf+=c
  px=[-1];py=[0.02]
  for b in difflib.SequenceMatcher(None,rf,hy,autojunk=False).get_matching_blocks():
    for q in range(b.size):px.append(b.a+q);py.append(ht[b.b+q])
  px.append(len(rf));py.append(T-.08);t=np.interp(vi,px,np.maximum.accumulate(py))
  h=int(VS*.005);e=np.sqrt(np.convolve(sosfilt(butter(2,[250,3000],'band',fs=VS,output='sos'),x)**2,np.ones(h*5)/(h*5),'same'))[::h];o=[]
  for i,a in enumerate(t):
    lo=max((o[-1]+.07) if o else 0,a-.06);hi=max(lo+.03,a+.07);k=e[int(lo/.005):int(hi/.005)+1];o.append(lo+.005*int(np.argmax(k)) if len(k) else lo)
  return np.array(o)
_a={}
def sing(sid,ly,notes,beats,bpm,tr=0,sp=1.1,form=1.,nat=.25):
  syl=[s for w in ly.split() for s in w.split('-')];assert len(syl)==len(notes)==len(beats),(ly,len(syl),len(notes),len(beats));txt=ly.replace('-','').replace('_',' ');k=(sid,ly)
  if k not in _a:
    x=tts(sid,txt,sp);nu=align(x,syl);f0,t=pw.harvest(x,VS,f0_floor=70,f0_ceil=700,frame_period=FP);f0=pw.stonemask(x,f0,t,VS);_a[k]=(x,nu,f0,pw.cheaptrick(x,f0,t,VS),pw.d4c(x,f0,t,VS))
  x,nu,f0,S,A=_a[k];bt=60/bpm;st=np.cumsum([0]+list(beats))*bt;n=len(nu);nu=nu*1000/FP;T=len(f0);pre=min(nu[0]*FP/1000,.18);out=[0.];src=[max(0,nu[0]-pre*200)]
  for i in range(n):
    o0=pre+st[i];nx=nu[i+1] if i<n-1 else T-1;gap=nx-nu[i];d=st[i+1]-st[i];out.append(o0);src.append(nu[i]);tail=min(.62*gap*FP/1000,.6*d);out.append(o0+max(.02,d-tail));src.append(nu[i]+.30*gap)
  out.append(pre+st[-1]+.08);src.append(T-1);out=np.maximum.accumulate(np.array(out)+1e-5*np.arange(len(out)));N=int(out[-1]*200);q=np.interp(np.arange(N)/200,out,src);i0=np.clip(q.astype(int),0,T-2);a=(q-i0)[:,None]
  S2=np.exp((1-a)*np.log(S[i0]+1e-16)+a*np.log(S[i0+1]+1e-16));A2=(1-a)*A[i0]+a*A[i0+1];vo=gf((f0>0).astype(float),1.5)[i0]>.4;tt=np.arange(N)/200-pre;m=np.full(N,float(notes[0]))
  for i in range(n):m[tt>=st[i]-.04]=notes[i]
  m=gf(m,6)
  lf=np.interp(np.arange(T),np.nonzero(f0>0)[0],69+12*np.log2(f0[f0>0]/440));mi=(gf(lf,1.5)-gf(lf,14))[i0];m=m+tr+nat*np.clip(mi,-1.5,1.5)
  for i in range(n):
    if beats[i]*bt>.55:k_=(tt>st[i]+.22)&(tt<st[i+1]);m[k_]+=.25*np.sin(2*np.pi*5.6*(tt[k_]-st[i]-.22))*np.minimum(1,(tt[k_]-st[i]-.22)/.25)
  if form!=1:ix=np.arange(S2.shape[1])/form;S2=np.stack([np.interp(ix,np.arange(S2.shape[1]),r) for r in S2])
  y=pw.synthesize(hz(m)*vo,np.ascontiguousarray(S2),np.ascontiguousarray(np.clip(A2,0,1)),VS,FP);y[-900:]*=np.linspace(1,0,900);return norm(y),pre
def norm(y,l=.13):
  y=resample_poly(y,160,147);y=f(y,110);y/=np.sqrt(np.mean(y[np.abs(y)>.02*np.abs(y).max()]**2))+1e-9;return np.tanh(y*l*1.6)/1.6
def chant(sid,t,dur,semi=0,form=1.,rng=1.2,sp=1.05,scale=None):
  """fala ritmada que ocupa 'dur' segundos"""
  x=tts(sid,t,sp);r=(len(x)/VS)/dur
  if not .93<r<1.07:x=tts(sid,t,np.clip(sp*r,.7,1.7),4)
  r=(len(x)/VS)/dur;sf.write('cast/_a2.wav',x,VS);subprocess.run(['ffmpeg','-v','error','-y','-i','cast/_a2.wav','-af',f'rubberband=tempo={np.clip(r,.75,1.35)}:transients=crisp','cast/_b2.wav'],check=True);x,_=sf.read('cast/_b2.wav');return norm(act(x,semi,form,rng))
def gang(b,fn,t,g=.6):
  for i,(sid,fo,p) in enumerate(((1,1.12,-.6),(3,1.10,.55),(4,1.14,0))):
    y=fn(sid,fo)
    y,pre=y if isinstance(y,tuple) else (y,.0);put(b,y,t-pre+[0,.014,.026][i],g*.62,p)
saw=lambda fr,x:2*((fr*x)%1)-1
def acc(ms,d):
  x=ts(d);y=sum(saw(hz(m),x)+saw(hz(m)*1.006,x)+.6*saw(hz(m)*2.003,x) for m in ms);return f(y,250,3600)*np.minimum(1,x/.02)*np.minimum(1,(d-x)/.05)*(1+.12*np.sin(2*np.pi*6*x))/len(ms)
def gtr(ms,d,dr=5):
  y=sum(np.pad(pl(m,1.3),(0,0))[:int(d*SR)] for m in ms);y=np.tanh(y*dr);return f(y,110,3800)*np.minimum(1,(len(y)-np.arange(len(y)))/900)
def sqr(m,d,du=.25):x=ts(d);return(((hz(m)*x)%1)<du)*2.-1.
def chip(m,d,du=.25):x=ts(d);return f(sqr(m,d,du),120,9000)*np.exp(-x*2.5)*np.minimum(1,(d-x)/.01)
def snr():x=ts(.2);return f(nz(.2),1200,9000)*np.exp(-x*20)+.6*np.sin(2*np.pi*190*x)*np.exp(-x*26)
def hat(o=0):d=.22 if o else .05;return f(nz(d),7000)*np.exp(-ts(d)*(14 if o else 75))
def sub(m,d):x=ts(d);return np.tanh(1.8*np.sin(2*np.pi*hz(m)*x*(1+.25*np.exp(-x*40))))*np.exp(-x*2.2)*np.minimum(1,(d-x)/.02)
def tri():x=ts(.12);return(np.sin(2*np.pi*5200*x)+.6*np.sin(2*np.pi*7900*x))*np.exp(-x*38)
CH=Q.CH;BA=Q.BA;TX={}
def fin(vo,mu,T,n):
  ir=nz(.5)*np.exp(-ts(.5)*10);ir/=np.sqrt((ir**2).sum());w=np.stack([fftconvolve(vo[:,c],np.roll(ir,c*37))[:len(vo)] for c in(0,1)],1);e=np.sqrt(Q.sosfilt(butter(1,6,fs=SR,output='sos'),vo.mean(1)**2).clip(0));g=1/(1+3.2*e)[:,None]
  m=(vo*1.15+.13*w+mu*.62*g)[:int(T*SR)];k=int(.6*SR);m[-k:]*=np.linspace(1,0,k)[:,None];Q.master(m,f'cast/mus{n}.wav');h=rec(sf.read(f'cast/mus{n}.wav')[0].mean(1).astype(np.float32),SR)[0];print(n,round(T,1),h,flush=True)
def bars(bt,t,k): return t+k*4*bt
def m1():
  bpm=118;bt=60/bpm;L=[('Es-co-va pra cá, es-co-va pra lá,',[64,65,67,67,67,62,64,65,65,67],[.5,.5,.5,.5,2]*2),('dei-xa_o den-ti-nho bri-lhar!',[69,69,67,64,65,67,69],[1,1,.5,.5,1,1,3]),('Em ci-ma, em-bai-xo, sem se can-sar,',[64,65,67,67,67,62,64,65,65,67],[.5,.5,1,.5,.5,1,1,.5,1,2]),('sor-ri-so bo-ni-to vai fi-car!',[65,65,64,62,62,64,62,59,60],[.5,.5,1,.5,.5,1,1,1,2])]
  T=(4+8*8+3)*bt;vo,mu=Q.bus(T),Q.bus(T);C_=['C']+['C','G','Am','F','C','G','F','C']*2
  for q,c in enumerate(C_):
    t=q*4*bt
    for h in range(8):
      if h in(0,2,3,5,6):
        for w,m in enumerate(CH[c]):put(mu,pl(m),t+h*.5*bt+w*.008,.10,.35)
      put(mu,bas(BA[c]+(12 if h%2 else 0),.3),t+h*.5*bt,.26);put(mu,hat(),t+h*.5*bt,.09,-.3)
      if h%2==0:put(mu,kick(),t+h*.5*bt,.55)
      if h%4==2:put(mu,clap(),t+h*.5*bt,.28)
      put(mu,glk([CH[c][1],CH[c][2],CH[c][0]][h%3]+12),t+h*.5*bt,.035,-.4)
  for r in(0,1):
    for i,(ly,no,be) in enumerate(L):
      t=(4+r*32+i*8)*bt
      if r==0:y,p=sing(1 if i%2==0 else 3,ly,no,be,bpm,0);put(vo,y,t-p,1.)
      else:
        gang(vo,lambda s,fo:sing(s,ly,no,be,bpm,0,form=fo-.04),t,.95)
  TX[1]=[(4*bt+(r*32+i*8)*bt,re.sub('[-_]',lambda m:'' if m[0]=='-' else ' ',l[0])) for r in(0,1) for i,l in enumerate(L)];fin(vo,mu,T,1)
def m2():
  bpm=94;bt=60/bpm;b4=4*bt;T=b4*10.5;vo,mu=Q.bus(T),Q.bus(T);ro=[45,45,41,43]
  for q in range(10):
    t=q*b4;r=ro[q%4]
    for h in(0,1.5,2.5):put(mu,kick(),t+h*bt,.75);put(mu,sub(r-12+12,.45),t+h*bt,.34)
    for h in(1,3):put(mu,snr(),t+h*bt,.32);put(mu,clap(),t+h*bt,.2)
    for h in range(8):put(mu,hat(h==7),t+h*.5*bt,.11,.2)
    if q%2:put(mu,hat(),t+3.75*bt,.09)
    for h,m in((0,69),(.75,72),(1.5,76),(2.5,74),(3.25,72)):put(mu,Q.mar(m+[0,0,-4,-2][q%4]+12),t+h*bt,.12,-.3)
    put(mu,pl(r+24,1.3),t,.12,.4);put(mu,pl(r+31,1.3),t+2*bt,.12,.4)
  RP=['Acordei com um bafo de leão!','Peguei minha escova com a mão!','Uma ervilha de pasta, e então...','começa logo a esfregação!'];HK=['Esfrega em cima! Esfrega embaixo!','Gira, gira! E não tem relaxo!','Esfrega a língua! Que cosquinha!','Cuspiu, sorriu! Boca limpinha!'];TX[2]=[]
  for i,l in enumerate(RP):t=(1+i)*b4;put(vo,chant(5,l,b4*.86,3,1.08,1.3),t,1.);TX[2].append((t,l))
  for i,l in enumerate(HK):t=(5+i)*b4;gang(vo,lambda s,fo:chant(s,l,b4*.88,0,fo-.02,1.15),t,1.05);TX[2].append((t,l))
  put(vo,chant(6,'Boca limpinha, rapaz!',b4*.6,0,.9,1.6),9*b4,1.05);TX[2].append((9*b4,'Boca limpinha, rapaz!'));fin(vo,mu,T,2)
def m3():
  bpm=112;bt=60/bpm;L=[('Var-re, var-re, var-re_o chão!',[67,67,69,69,70,69,67],[.75,.25,.75,.25,.5,.5,1]),('Quem a-ju-da_é cam-pe-ão!',[65,65,67,67,69,67,64],[.5,.5,.5,.5,.5,.5,1]),('Lim-pa_a me-sa_e la-va_a mão!',[67,67,69,69,70,72,67],[.75,.25,.75,.25,.5,.5,1]),('Que be-le-za de mu-ti-rão!',[65,65,64,64,62,64,62,60],[.5,.5,.5,.5,.5,.5,.5,1])]
  L=[(a,b,[q*(4/sum(c)) if 0 else q for q in c]) for a,b,c in L];cy=8*4.;T=(8+16*3+4)*bt;vo,mu=Q.bus(T),Q.bus(T);CC=['C','C']+['C','F','C','G']*3+['C'];TX[3]=[]
  ri=[67,69,70,72,70,69,67,64]
  for q,c in enumerate(CC):
    t=q*4*bt
    for h in(0,1.5,2,3.5):put(mu,kick(),t+h*bt,.55 if h in(0,2) else .35)
    for h in(1,3):put(mu,clap(),t+h*bt,.10)
    for h in range(16):put(mu,tri(),t+h*.25*bt,.055 if h%4==2 else .022,.4)
    for h in(.5,1.5,2.5,3.5):put(mu,acc([m for m in CH[c][1:]],.18),t+h*bt,.12,-.2)
    for h in(0,1.5,2,3):put(mu,bas(BA[c]+(7 if h in(1.5,3) else 0),.35),t+h*bt,.3)
    if q<2 or q==len(CC)-1:
      for h,m in enumerate(ri):put(mu,acc([m+12],.26),t+h*.5*bt,.17,.1)
  t=8*bt
  for r in range(3):
    for i,(ly,no,be) in enumerate(L):
      s=(5,None,8)[r]
      if s is None:gang(vo,lambda s_,fo:sing(s_,ly,no,be,bpm,0,1.25,fo-.04),t,.95)
      else:y,p=sing(s,ly,no,be,bpm,-9 if s==5 else -12,1.25);put(vo,y,t-p,1.02)
      TX[3].append((t,re.sub('[-_]',lambda m:'' if m[0]=='-' else ' ',ly)));t+=4*bt
  fin(vo,mu,T,3)
def m4():
  bpm=156;bt=60/bpm;b8=8*bt;TX[4]=[];T=b8*8.6;vo,mu=Q.bus(T),Q.bus(T);P=['Am','F','C','G'];ln=[57,60,64,69,67,64,62,60]
  for q in range(17):
    c=P[(q//2)%4];t=q*4*bt;rt=BA[c]
    for h in range(8):
      put(mu,gtr([rt+12,rt+19],.5*bt*.9,4),t+h*.5*bt,.075,.45);put(mu,bas(rt,.22),t+h*.5*bt,.26);put(mu,hat(),t+h*.5*bt,.08,-.2)
    put(mu,kick(),t,.6);put(mu,kick(),t+2*bt,.55);put(mu,snr(),t+bt,.32);put(mu,snr(),t+3*bt,.32);put(mu,snr(),t+2.5*bt,.16)
    if q<2 or q>=15:
      for h in range(8):x=ts(.5*bt);put(mu,gtr([ln[h]+12],.5*bt,3),t+h*.5*bt,.13,-.35);put(mu,gtr([ln[h]+12],.5*bt,3),t+(h*.5+.25)*bt,.07,-.35)
  S_=[('C','Tem tubarão no banheiro!'),('G','Tem o quê?'),('C','Tem tubarão no chuveiro!'),('G','Tem o quê?'),('C','Lava atrás da orelha! Lava o dedão!'),('G','Uh! Uh! Tubarão!'),('C','Banho tomado, cheirinho de sabão!'),('G','Uh! Uh! Tubarão!')];t=8*bt
  for w,l in S_:
    n=8 if len(l)>26 else 5 if w=='C' else 3
    if w=='C':put(vo,chant(6,l,n*bt*.93,1.5,.92,1.6),t,1.08)
    else:gang(vo,lambda s,fo:chant(s,l,min(n,3 if len(l)<12 else 4)*bt*.85,1,fo-.02,1.3),t,1.1)
    TX[4].append((t,l));t+=n*bt if w=='C' else (3 if len(l)<12 else 4)*bt
  T=min(T,t+8*bt);fin(vo,mu,T,4)
def m5():
  bpm=136;bt=60/bpm;L=[('Fa-se um: ca-ma_es-ti-ca-da!',[67,67,72,72,71,69,71,67],[.5,.5,2,1,.5,.5,1,2]),('Fa-se dois: rou-pa guar-da-da!',[65,65,69,69,67,65,67,64],[.5,.5,2,1,.5,.5,1,2]),('Fa-se três: lou-ça la-va-da!',[67,67,72,72,74,72,71,69],[.5,.5,2,1,.5,.5,1,2]),('Su-biu de ní-vel, cri-an-ça-da!',[65,65,65,69,67,67,69,71,72],[.5,.5,.5,1,1,.5,1,1,2])]
  T=(8+32*2+6)*bt;vo,mu=Q.bus(T),Q.bus(T);CC=['C','G']+['C','C','F','F','C','Am','F','G']*2+['C'];TX[5]=[]
  for q,c in enumerate(CC):
    t=q*4*bt
    for h in range(16):put(mu,chip([CH[c][1],CH[c][2],CH[c][0],CH[c][0]+12 if h%8==7 else CH[c][2]][h%4]+12,.25*bt,.25),t+h*.25*bt,.034,.45 if h%2 else -.45)
    for h in range(8):put(mu,f(chip(BA[c]+(12 if h%2 else 0),.45*bt,.5),None,1800),t+h*.5*bt,.13);put(mu,hat(),t+h*.5*bt,.07)
    for h in range(4):put(mu,kick(),t+h*bt,.5)
    for h in(1,3):put(mu,snr(),t+h*bt,.2)
    if q<2:
      for h,m in enumerate([72,76,79,84,79,76,79,72] if q==0 else [71,74,79,83,86,83,79,74]):put(mu,chip(m,.5*bt,.5),t+h*.5*bt,.07)
  for r in(0,1):
    for i,(ly,no,be) in enumerate(L):
      t=(8+r*32+i*8)*bt
      if r==0 and i<3:y,p=sing(5,ly,no,be,bpm,-7,1.1);put(vo,y,t-p,1.02)
      else:gang(vo,lambda s,fo:sing(s,ly,no,be,bpm,0,1.1,fo-.04),t,.95)
      [put(mu,chip(m,.09,.5),t+(7.2 if i<3 else 7)*bt+k*.07,.08) for k,m in enumerate((84,88,91,96) if i==3 else (88,95))];TX[5].append((t,re.sub('[-_]',lambda m:'' if m[0]=='-' else ' ',ly)))
  fin(vo,mu,T,5)
if __name__=='__main__':
  import json
  for i in(1,2,3,4,5):globals()[f'm{i}']()
  json.dump(TX,open('cast/tx.json','w'))

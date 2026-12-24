import numpy as np,pyworld as pw,soundfile as sf,re
from scipy.signal import find_peaks
from scipy.ndimage import gaussian_filter1d as gf
try:from piper import PiperVoice,SynthesisConfig
except Exception:PiperVoice=SynthesisConfig=None
SR=22050;FP=5.
P={}
def tts(w,t,ls=1.25):
  v=dict(E='faber',C='cadu',K='faber')[w]
  if v not in P:P[v]=PiperVoice.load(f'dl/vits-piper-pt_BR-{v}-medium/pt_BR-{v}-medium.onnx')
  x=np.concatenate([q.audio_float_array for q in P[v].synthesize(t,SynthesisConfig(length_scale=ls,noise_scale=.5,noise_w_scale=.5))]).astype(np.float64)
  i=np.nonzero(np.abs(x)>.02)[0];return x[max(0,i[0]-300):i[-1]+600]
C_={}
def sing(w,text,notes,bpm,tr=0):
  k=(w,text)
  if k in C_:return render(C_[k],w,notes,bpm,tr)
  import difflib
  from tts import asr
  nm=lambda s:re.sub(r'[^a-zà-ú]','',s.lower());bs=None
  for q in range(9):
    a=analyze(w,text,notes,1.0+.07*(q%4));y,p=render(a,w,notes,bpm,tr);r=difflib.SequenceMatcher(None,nm(asr(y.astype(np.float32),SR)),nm(text)).ratio()
    if bs is None or r>bs[0]:bs=(r,a)
    if r>.9:break
  C_[k]=bs[1];print(w,text,'| nota',round(bs[0],2));return render(bs[1],w,notes,bpm,tr)
def analyze(w,text,notes,ls):
  """notes: [(midi,beats)] uma por silaba"""
  n=len(notes);best=None
  for k in range(1):
    x=tts(w,text,ls);f0,t=pw.harvest(x,SR,f0_floor=60,f0_ceil=420,frame_period=FP);f0=pw.stonemask(x,f0,t,SR);sp=pw.cheaptrick(x,f0,t,SR);ap=pw.d4c(x,f0,t,SR)
    fr=np.linspace(0,SR/2,sp.shape[1]);b=(fr>250)&(fr<2800);e=np.log(sp[:,b].sum(1)+1e-9);e=gf(e,4);e-=np.percentile(e,10);e=np.clip(e,0,None)*(gf((f0>0).astype(float),3)+.05)
    pk,pr=find_peaks(e,distance=12,prominence=.02);pp=pr['prominences']
    # DP: n nucleos, bem destacados e espacados
    T=len(e);dt=T/n;cand=list(pk)+[int(q) for q in np.linspace(6,T-7,n*3)];pro={int(a):float(q) for a,q in zip(pk,pp)};cand=sorted(set(int(c) for c in cand))
    sc=[1.5*min(1.5,pro.get(c,0))+.35*e[c]/(e.max()+1e-9) for c in cand];M=np.full((n,len(cand)),-1e9);B=np.zeros((n,len(cand)),int)
    for j,c in enumerate(cand):M[0,j]=sc[j]-1.2*(max(0,c-dt*1.1)/dt)
    for i in range(1,n):
      for j,c in enumerate(cand):
        for q in range(j):
          g=(c-cand[q])/dt
          if g<.35:continue
          v=M[i-1,q]+sc[j]-1.1*(np.log(g))**2
          if v>M[i,j]:M[i,j]=v;B[i,j]=q
    en=[M[n-1,j]-1.2*max(0,(T-c)/dt-1.3) for j,c in enumerate(cand)];j=int(np.argmax(en));s_=en[j];path=[j]
    for i in range(n-1,0,-1):j=B[i,j];path.append(j)
    nu=[cand[j] for j in path[::-1]]
    if best is None or s_>best[0]:best=(s_,f0,sp,ap,nu)
  return best
def render(best,w,notes,bpm,tr):
  n=len(notes);_,f0,sp,ap,nu=best;bt=60/bpm;st=np.cumsum([0]+[b for _,b in notes])*bt
  L=int((st[-1])*1000/FP);T=len(f0);
  A=[0.];Bq=[0.];pre=min(nu[0]*FP/1000,.16)
  # tempo de saida (com pre=consoante antes do tempo forte)
  out=[0.];src=[max(0,nu[0]-pre*1000/FP)]
  for i in range(n):
    o0=pre+st[i]+.02;out.append(o0);src.append(nu[i])
    d=st[i+1]-st[i];nx=nu[i+1] if i<n-1 else T-1;gap=nx-nu[i]
    hold=d-min(.55*d,gap*.62*FP/1000);out.append(o0+max(.03,hold));src.append(nu[i]+gap*.22)
  out.append(pre+st[-1]+.05);src.append(T-1);out=np.maximum.accumulate(np.array(out)+np.arange(len(out))*1e-5)
  N=int(out[-1]*1000/FP);q=np.interp(np.arange(N)*FP/1000,out,src);i0=np.clip(q.astype(int),0,T-2);a=(q-i0)[:,None]
  S2=np.exp((1-a)*np.log(sp[i0]+1e-16)+a*np.log(sp[i0+1]+1e-16));A2=(1-a)*ap[i0]+a*ap[i0+1];vo=gf((f0>0).astype(float),2)[i0]>.35
  mel=np.zeros(N);tt=np.arange(N)*FP/1000-pre
  for i,(m,b) in enumerate(notes):mel[tt>=st[i]-.03]=m+tr
  mel[tt<st[0]]=notes[0][0]+tr;mel=gf(mel,5)
  for i,(m,b) in enumerate(notes):
    if b*bt>.7:k=(tt>st[i]+.25)&(tt<st[i+1]);mel[k]+=.28*np.sin(2*np.pi*5.4*(tt[k]-st[i]-.25))*np.minimum(1,(tt[k]-st[i]-.25)/.3)
  F=440*2**((mel-69)/12)*vo
  if w in 'KC': # formantes
    al=1.2 if w=='K' else .93;ix=np.arange(S2.shape[1])/al;S2=np.stack([np.interp(ix,np.arange(S2.shape[1]),r) for r in S2])
  y=pw.synthesize(F.astype(np.float64),np.ascontiguousarray(S2),np.ascontiguousarray(np.clip(A2,0,1)),SR,FP);y[-600:]*=np.linspace(1,0,600);y/=np.sqrt(np.mean(y[np.abs(y)>.01]**2))+1e-9
  return y*.13,pre
p7=[1,.5,.5,1,1,1,2];p8=[.5,.5,1,.5,1.5,.5,.5,2];q8=[.5,.5,1,1,.5,.5,1,2]
Z=lambda m,b:list(zip(m,b))
v1=[64,64,65,67,69,67,67];v2=[69,69,67,64,65,67,69];v3=[67,67,69,67,64,65,62];v4=[65,65,64,62,64,62,60]
c1=[67,72,72,67,71,69,69,67];c2=[69,69,72,69,67,67,65,69];c4=[65,67,69,67,65,62,60]
SONG1=[('E','Uma pra hoje brincar',Z(v1,p7)),('C','Outra pra depois guardar',Z(v2,p7)),('E','Mais uma pra ajudar',Z(v3,p7)),('EC','Três potinhos junto ao mar',Z(v4,p7)),
 ('ECK','Agora, depois, ajudar!',Z(c1,p8)),('ECK','Um pouquinho em cada lugar',Z(c2,q8)),('ECK','Agora, depois, ajudar!',Z(c1,p8)),('ECK','E o tesouro vai brilhar!',Z(c4,p7)),
 ('C','Quando a vontade apertar',Z(v1,p7)),('E','Respira e sabe esperar',Z(v2,p7)),('C','Grão a grão eu vou juntar',Z(v3,p7)),('EC','E um sonho realizar',Z(v4,p7)),
 ('ECK','Agora, depois, ajudar!',Z(c1,p8)),('ECK','Um pouquinho em cada lugar',Z(c2,q8)),('ECK','Agora, depois, ajudar!',Z(c1,p8)),('ECK','E o tesouro vai brilhar!',Z(c4,p7))]
w1=[67,67,64,65,67,69,67];w2=[69,67,65,64,65,67,69];w3=[67,67,64,65,67,71,67];w4=[69,67,65,64,62,64,60]
h1=[67,72,71,69,67,69,67];h2=[69,69,72,69,67,65,67,69];h3=[67,72,71,69,67,69,71,67];h4=[69,67,65,67,65,62,60]
SONG2=[('E','Tanta coisa eu aprendi',Z(w1,p7)),('C','Com você do lado aqui',Z(w2,p7)),('E','Esperar e dividir',Z(w3,p7)),('EC','Pedir desculpa e sorrir',Z(w4,p7)),
 ('ECK','O tempo é pra aproveitar',Z(h1,p7)),('ECK','O mar é pra gente cuidar',Z(h2,q8)),('ECK','Amizade não tem preço',Z(h3,q8)),('ECK','Vem com a gente navegar',Z(h4,p7)),
 ('ECK','O tempo é pra aproveitar',Z(h1,p7)),('ECK','O mar é pra gente cuidar',Z(h2,q8)),('ECK','Amizade não tem preço',Z(h3,q8)),('ECK','Vem com a gente navegar',Z(h4,p7))]
if __name__=='__main__':
  from tts import asr
  import librosa
  for nm,sg,bpm in(('m1',SONG1,116),('m2',SONG2,108)):
    bt=60/bpm;I=2 # compassos de intro
    tot=(I*4+len(sg)*8+8)*bt;v={k:np.zeros(int((tot+2)*SR)) for k in 'ECK'}
    for i,(ws,t,no) in enumerate(sg):
      for w in ws:
        y,pre=sing(w,t,no,bpm,{'E':-3,'C':-15,'K':-3}[w]);a=int(((I*4+i*8)*bt-pre)*SR);v[w][a:a+len(y)]+=y
        pass
    for w in 'ECK':sf.write(f'aud/{nm}_{w}.wav',librosa.resample(v[w].astype(np.float32),orig_sr=SR,target_sr=48000),48000)
    print(nm,tot)

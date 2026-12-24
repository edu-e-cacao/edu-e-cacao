import numpy as np,soundfile as sf,subprocess,os,parselmouth,sys
from parselmouth.praat import call
from nv import say;from pk import score
SR=44100
def gen(sid,t,sp,n=4):
  b=None
  for k in range(n):
    x,sr=say('S',sid,t,sp,16);r,h=score(x,sr,t)
    if b is None or r>b[0]:b=(r,x,h)
    if r>.96:break
  i=np.nonzero(np.abs(b[1])>.008)[0];return b[0],b[1][max(0,i[0]-400):i[-1]+1500],b[2]
def act(x,semi,form,rng):
  s=parselmouth.Sound(x.astype(np.float64),SR);p=s.to_pitch(pitch_floor=60,pitch_ceiling=600);f=p.selected_array['frequency'];f=f[f>0];md=float(np.median(f))
  y=call(s,'Change gender',60 if md<160 else 90,600,form,md*2**(semi/12),rng,1.0);return y.values[0]
EDU=[("E aí, galerinha! Bem-vindos ao meu apê!",1.5,1.05,.12),("Olha só: três computadores, cinco câmeras...",0,1.06,.05),("e uma meia fedida em cima do teclado!",.5,.98,.12),("Eca! Que nojo!",3,.95,.25),("Cação, corre aqui!",3,1.12,.16),("Acho que a minha meia... piscou pra mim!",-1,.95,.3)]
CAC=[("Ô, Edu! Eu tenho trezentos dentinhos, rapaz!",0,1.0,.2),("Sabe quanto tempo eu demoro pra escovar tudo?",.5,1.0,.18),("Eu começo na segunda, e termino na quinta!",-1,.95,.12),("Rá rá rá rá!",2,1.05,.3),("Vem, criançada! Vem escovar comigo!",1.5,1.03,.12),("Esfrega, esfrega, esfrega!",2,1.05,.3)]
# nome, sid, semitons, formante, variacao, velocidade, efeito
VE=[('Moleque elétrico',5,3.5,1.10,1.35,1.06,'equalizer=f=3200:t=q:w=1:g=2'),
    ('Desenho animado fininho',7,6.5,1.17,1.35,.96,'equalizer=f=2800:t=q:w=1:g=2'),
    ('Garoto fofinho',4,2.0,1.04,1.45,1.08,'equalizer=f=4500:t=q:w=1:g=1.5'),
    ('Atrapalhado, meio fanho',8,5,1.11,1.3,.95,'equalizer=f=1100:t=q:w=1.2:g=5,equalizer=f=450:t=q:w=1:g=-4'),
    ('Sapeca serelepe',1,1.0,1.08,1.25,1.05,'equalizer=f=3500:t=q:w=1:g=1.5')]
VC=[('Gorducho bonachão',6,0,.88,1.6,.97,'equalizer=f=180:t=q:w=1:g=3,equalizer=f=3000:t=q:w=1:g=3'),
    ('Tio bobão do mar',9,1.5,.92,1.8,.94,'equalizer=f=250:t=q:w=1:g=2,equalizer=f=2800:t=q:w=1:g=3'),
    ('Bebê tubarão',2,5,1.18,1.4,1.0,'equalizer=f=3800:t=q:w=1:g=1.5'),
    ('Fofão redondinho',5,0,.86,1.7,.95,'equalizer=f=220:t=q:w=1:g=2,equalizer=f=2600:t=q:w=1:g=3'),
    ('Monstrinho rouquinho',7,2.5,.95,1.6,.98,'equalizer=f=2600:t=q:w=1:g=2')]
os.makedirs('cast',exist_ok=True)
if __name__=='__main__':
 for who,VV,TX in (('edu',VE,EDU),('cacao',VC,CAC))[:1 if 'E' in sys.argv else 2]:
  for i,(nome,sid,sm,fo,rg,sp,fx) in enumerate(VV,1):
    out=[];rs=[]
    for t,ds,dv,pa in TX:
      r,x,h=gen(sid,t,sp*dv);y=act(x,sm+ds,fo,rg)
      if nome.startswith('Monstr'):
        tt=np.arange(len(y))/SR;y=y*(1+.28*np.sin(2*np.pi*(62+6*np.sin(2*np.pi*3*tt))*tt))
      y=y/(np.sqrt(np.mean(y[np.abs(y)>.02]**2))+1e-6)*.12;r2,h2=score(y,SR,t);rs.append(round(r2,2));out+=[y,np.zeros(int(pa*SR))]
      if r2<.85:print('   ',t,'->',h2)
    sf.write('cast/_t.wav',np.concatenate(out),SR)
    subprocess.run(['ffmpeg','-v','error','-y','-i','cast/_t.wav','-af',f'highpass=f=70,{fx},acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1.5,loudnorm=I=-16:TP=-1.5','-ar','48000',f'cast/{who}{i}.wav'],check=True);print(who,i,nome,round(len(np.concatenate(out))/SR,1),rs,flush=True)

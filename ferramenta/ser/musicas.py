import sys,os,json;sys.path.insert(0,'/home/claude/ep1');os.chdir('/home/claude/ep1')
sys.path.insert(0,'/home/claude/ser')
import kpop as k
from kpop import *
h=.5
SG={
'2A':dict(bpm=126,ch=['F','G','Am','C','F','G','Am','Am'],r=['Am','F','C','G'],p=['F','G','Am','E'],H=[('Es-co-va, es-co-va!',[69,72,76,74,72,74],[h,h,1,h,h,1],'Ê! Ê!'),('Den-te a bri-lhar!',[72,74,76,79,76],[1,h,h,h,1.5],'Uô, ô, ô!'),('Bri-lha, bri-lha, sor-ri-so no ar!',[77,76,74,72,74,76,74,72,74],[h,h,h,h,1,h,h,1,2],0),('Es-co-va, es-co-va, lá, lá, lá!',[76,76,79,79,76,74,74,72,69],[h,h,1,h,h,1,h,h,2],0)],
 R=[('E','Acordei com um bafo de dragão!'),('E','Peguei minha escova com a mão!'),('E','Uma ervilha de pasta, e então...'),('E','começa logo a agitação!')],P=[('Escova em cima!','Em cima!'),('Escova embaixo!','Embaixo!'),('Escova a língua!','A língua!'),('E agora, vai!',0)],pw='C'),
'3A':dict(bpm=124,ch=['C','G','Am','F','C','G','F','C'],r=['F','C','G','Am'],p=['F','G','Am','G'],H=[('Por fa-vor, por fa-vor!',[72,72,76,72,72,79],[h,h,1,h,h,1],'Por favor!'),('O-bri-ga-do, meu a-mor!',[76,76,74,72,74,76,79],[h,h,h,h,h,h,1.5],'Obrigado!'),('Pa-la-vri-nha tão pe-que-na, faz o mun-do me-lhor!',[72,74,76,76,77,76,74,72,74,76,77,76,74,76],[h]*13+[1.5],0),('Lá, lá, lá! Bom di-a, meu sol!',[79,77,76,74,76,74,74,72],[h,h,1,h,h,1,h,2],0)],
 R=[('E','Acordei e falei bom dia pro mar!'),('E','Bom dia pro siri que tá ali a dançar!'),('C','Se você errou, não precisa fugir!'),('C','Pede desculpa, e ajuda a corrigir!')],P=[('Na hora de pedir?','Por favor!'),('Na hora que ganhar?','Obrigado!'),('Pisou no pé?','Desculpa!'),('Todo mundo, vai!',0)],pw='E'),
'3B':dict(bpm=122,ch=['F','C','G','Am','F','C','G','C'],r=['Am','F','C','G'],p=['F','G','Am','G'],H=[('A-mi-go, a-mi-go!',[76,79,76,76,79,76],[h,1,h,h,1,h],'Ê! Ê!'),('Vem brin-car co-mi-go!',[74,74,76,74,77,76],[h,h,h,h,1,1],'Vem brincar!'),('Um a-bra-ço, um sor-ri-so, e_a fes-ta co-me-çou!',[72,74,76,76,77,76,74,72,74,76,77,76,74,79],[h]*13+[1.5],0),('Ô, ô, ô! Vi-va_a a-mi-za-de!',[79,77,76,74,76,77,76,74,72],[h,h,1,h,h,h,h,1,1.5],0)],
 R=[('C','Tem bolo pra dividir, tem balão pra soltar!'),('C','Espera a sua vez, que ela vai chegar!'),('E','Se eu fico triste, eu posso contar!'),('E','Um amigo de verdade sabe escutar!')],P=[('Quem quer brincar?','Eu, eu!'),('Quem quer dividir?','Eu, eu!'),('Quem é meu amigo?','Eu, eu!'),('Então, vai!',0)],pw='E'),
'4A':dict(bpm=130,ch=['Am','F','C','G','Am','F','G','Am'],r=['F','G','Am','C'],p=['F','G','Am','E'],H=[('Me-xe, me-xe, me-xe!',[76,74,76,74,79,76],[h,h,h,h,1,1],'Mexe!'),('Pu-la, pu-la, pu-la!',[77,76,77,76,79,77],[h,h,h,h,1,1],'Pula!'),('Bra-ço pra ci-ma, mão no pé, e ro-da co-mo quer!',[72,72,74,76,76,77,76,74,72,74,76,77,76,74],[h]*13+[1.5],0),('Su-per-cor-po, lá, lá, lá!',[72,74,76,74,79,77,76],[h,h,h,h,1,1,2],0)],
 R=[('E','Eu era devagar, igual um caramujo!'),('E','Comi uma banana, e virei um dito-cujo!'),('C','Dança na cozinha, dança no quintal!'),('C','Dança de pijama, que é sensacional!')],P=[('Mão na cabeça!','Na cabeça!'),('Mão na barriga!','Na barriga!'),('Mão no joelho!','No joelho!'),('E agora, pula!',0)],pw='C'),
'4B':dict(bpm=120,ch=['C','Am','F','G','C','Am','F','C'],r=['Am','F','C','G'],p=['F','G','Am','G'],H=[('Eu con-si-go! Eu con-si-go!',[72,74,79,76,72,74,79,76],[h,h,1,1,h,h,1,1],'Eu consigo!'),('Vou com_o meu a-mi-go!',[74,74,76,74,77,76],[h,h,h,h,1,1],'Meu amigo!'),('Se ca-ir, a gen-te le-van-ta, e vol-ta_a so-nhar!',[72,74,76,76,77,76,74,72,74,76,77,76,74,79],[h]*13+[1.5],0),('Cam-pe-ão! Lá, lá, lá, lá!',[72,76,79,79,77,76,72],[h,h,1,h,h,1,2],0)],
 R=[('E','Meu coração bateu igual um tambor!'),('E','Respirei bem fundo, e mandei o medo embora!'),('C','Bebi muita água, comi a cenoura!'),('C','Dormi bem cedinho, e chegou a hora!')],P=[('Quem é corajoso?','Eu, eu!'),('Quem ajuda o amigo?','Eu, eu!'),('Quem é campeão?','Eu, eu!'),('Então, vai!',0)],pw='C'),
}
from roteiro import JS_
for _n,_j in JS_.items():
  for _q,_m in _j['musicas'].items():SG[f'{_n}{_q}']=_m
k.VS_=[(1,1.0,0,.92,0),(3,1.04,-.55,.46,0),(2,1.02,.55,.46,0),(5,1.0,.1,.42,-12)];k.MG=.52
def mk(n):
  s=SG[n];bpm=s['bpm'];bt=60/bpm;tr=-7;L=[];se=[(0,1,'pre',[s['p'][-1]])];T=152*bt;vo=Q.bus(T)
  V_=dict(E=(5,3,1.08,1.3),C=(6,0,.9,1.5))
  def chorus(b0):
    se.append((b0,8,'drop',s['ch']))
    for i,(ly,no,be,sh) in enumerate(s['H']):
      t=(b0+i*8)*bt;lead(vo,ly,no,be,bpm,tr,t);L.append((b0+i*8,cl(ly),be,'K'))
      if sh:q=max(4.6,sum(be)+.5);shout(vo,sh,t+q*bt,1.9*bt,.72);L.append((b0+i*8+q,sh,None,'G'))
  chorus(4);se.append((36,8,'rap',s['r']*2 if 0 else s['r']))
  for i,(w,l) in enumerate(s['R']):v=V_[w];put(vo,chant(v[0],l,6.4*bt,*v[1:]),(36+i*8)*bt,1.08);L.append((36+i*8,l,None,w))
  se.append((68,4,'pre',s['p']))
  for i,(l,r) in enumerate(s['P']):
    v=V_[s['pw']];put(vo,chant(v[0],l,2.4*bt,*v[1:]),(68+i*4)*bt,1.1);L.append((68+i*4,l,None,s['pw']))
    if r:shout(vo,r,(68+i*4+2.7)*bt,1.1*bt,.8);L.append((68+i*4+2.7,r,None,'G'))
  chorus(84);chorus(116);se.append((148,1,'drop',[s['ch'][-1]]));L.sort(key=lambda l:l[0])
  k.OUT=f'/home/claude/ser/a{n[:-1]}/';mu=arr(T,bpm,se,tr);finish(vo,mu,T,'m'+n[-1]);json.dump(dict(bpm=bpm,T=T,L=L),open(k.OUT+f'm{n[-1]}.json','w'))
if __name__=='__main__':
  import librosa
  for n in sys.argv[1:]:
    mk(n);x,sr=sf.read(k.OUT+f'm{n[-1]}.wav');y=librosa.resample(x.mean(1).astype(np.float32),orig_sr=sr,target_sr=16000)
    for q in range(0,int(len(y)/16000),15):print(n,q,rec(y[q*16000:(q+15)*16000],16000)[0][:170],flush=True)

import sys;import eng as G
from eng import *
def go(n,room,big,sub,prop,bub):
  F=np.zeros((1080,1920,3),np.uint8)
  if room=='boca':bg0(F,cam(0,2.2,.80),'boca',0)
  else:bg(F,cam(0,2.3,1.0),room,1.,1)
  rays(F,960,560,1.,((120,235,255),),.30);draw(F,GLOW,T(960,520)@Sc(20)@T(-64,-64),.55,add=True)
  s.E_(F,ep.ea(400,2230,1.12),1.,hd=3,m=4,hL=(-320,-1360),hR=(330,-1330),gL='o',gR='o',hrot=-4,bl='')
  X2.rig.cacao(F,I3,1560,1010,1.12,rot=4,m=5,aL=14,aR=10,clip=False)
  for q in prop:put(F,I3,*q)
  lab(F,960,185,big,215,9,'#ffd23d','#d4201c',-3,30,'#6b0d0a');lab(F,960,425,sub,150,9,'#ffffff','#1479b8',-2,22,'#0a3a5e')
  spark(F,[(130,130),(1800,140),(1130,650),(820,980)],1.2,1.6);lab(F,1790,1000,f'EP {EP}',78,9,'#ffffff','#c81e1e',0,8,'#7a0f0f')
  F=cv2.convertScaleAbs(F,alpha=1.06,beta=4);cv2.imwrite(f'/home/claude/ser/fin/Edu_e_Cacao_Ep{EP:02d}_Thumbnail.jpg',cv2.resize(F,(1280,720),interpolation=cv2.INTER_AREA),[1,93])
A=lambda n,x,y,h_,r=0,fx=1:(n,x,y,h_,r,1,.5,fx)
C_={2:('banho','BAFO DE','DRAGÃO?!',[A('germ0',820,720,300,-8),A('germ1',1120,780,300,8),A('brush',960,960,120,-6)],0),
3:('cove','PALAVRAS','MÁGICAS!',[A('bolo',960,790,480),A('balao',760,560,260,-8),A('balao3',1160,560,260,8)],0),
4:('beach','QUEM VAI','GANHAR?!',[A('crab',960,770,440),A('medalha',960,1000,1)],0)}
if EP==2:
  pass
J=JS_.get(EP,{}).get('thumb')
if J:C_[EP]=(J['cenario'],J['linha1'],J['linha2'],[A(*q) for q in J['objetos']],0)
go(EP,*C_[EP])

"""Capa do YouTube. Uso: python3 thumb.py N [layout]
8 layouts. Sem 'layout' no json, usa o rodizio (nunca repete antes de 8 episodios)."""
import sys;import eng as G
from eng import *
LAY=['gigante','closeedu','duelo','espiando','chuva','closecacao','lupa','fuga']
# paletas: (fundo claro, fundo escuro, letra1, contorno1, sombra1, letra2, contorno2, sombra2)
PAL=[('#ffe14d','#ff9a1f','#ffffff','#7a22c9','#43107a','#ffe14d','#d4201c','#6b0d0a'),
('#5fe0ff','#1277d6','#ffe14d','#d4201c','#6b0d0a','#ffffff','#0d2f7a','#071a47'),
('#ff9ad0','#e0307f','#ffffff','#5a1fb0','#32106a','#ffe14d','#1b1b4d','#0d0d2b'),
('#a8f06a','#22a350','#ffffff','#d4201c','#6b0d0a','#ffe14d','#0f4f8a','#082c4f'),
('#c9a2ff','#6a2fd0','#ffe14d','#c2185b','#6a0c32','#ffffff','#1479b8','#0a3a5e'),
('#ffb36b','#ee4a2a','#ffffff','#0f4f8a','#082c4f','#ffe14d','#3a1470','#1f0a40'),
('#7ff0d2','#0b9a8d','#ffe14d','#7a22c9','#43107a','#ffffff','#d4201c','#6b0d0a')]
bgr=lambda h:np.array([int(h[i:i+2],16) for i in(5,3,1)],np.float32)
yy,xx=np.mgrid[0:1080,0:1920].astype(np.float32)
def fundo(p,cx,cy,n=14,al=.22):
  d=np.clip(np.hypot(xx-cx,yy-cy)/1250,0,1)[...,None];F=(bgr(p[0])*(1-d)+bgr(p[1])*d)
  a=np.arctan2(yy-cy,xx-cx);w=np.clip(np.sin(a*n)*14,-1,1)[...,None]*.5+.5
  return np.ascontiguousarray(np.clip(F+w*255*al*(.25+.75*(1-d)),0,255).astype(np.uint8))
def cena(room,z=1.):
  NOITE[0]='noite' in room
  F=np.zeros((1080,1920,3),np.uint8)
  if room=='boca':bg0(F,cam(0,2.2,.80),'boca',0)
  else:bg(F,cam(0,2.3,z),room,1.,0)
  return F
def edu(F,x,y,k,hd=0,m=0,rot=0,hrot=0,hL=(-215,-845),hR=(215,-845),g='o'):
  """x,y = centro do rosto"""
  r=math.radians(rot);X=x-1540*k*sin(r);Y=y+1540*k*cos(r)
  X2.rig.edu(F,I3,X,Y,k,rot=rot,hd=hd,m=m,hrot=hrot,hL=hL,hR=hR,gL=g,gR=g)
def cac(F,x,y,k,m=5,rot=0,aL=14,aR=10):
  """x,y = centro do rosto"""
  r=math.radians(rot);X2.rig.cacao(F,I3,x-530*k*sin(r),y+530*k*cos(r),k,rot=rot,m=m,aL=aL,aR=aR,clip=False)
def it(F,n,x,y,h_,r=0,fx=1):
  q=pr(n);h_=min(h_,h_*1.25*q.h/max(q.w,1)) if q.w>q.h*1.25 else h_
  put(F,I3,n,x,y,h_,r,1,.5,fx)
def brilho(F,x,y,k,al=.6):draw(F,GLOW,T(x,y)@Sc(k)@T(-64,-64),al,add=True)
def txt(F,x,y,t,size,p,i=0,rot=-3,maxw=1100):
  size=int(min(size,maxw/(.62*max(len(t),1))));lab(F,x,y,t,size,9,p[2+3*i],p[3+3*i],rot,int(max(14,size*.13)),p[4+3*i])
def disco(F,x,y,r,cor,borda='#ffffff',b=22):
  cv2.circle(F,(x,y),r+b,tuple(map(float,bgr(borda))),-1,cv2.LINE_AA);cv2.circle(F,(x,y),r,tuple(map(float,bgr(cor))),-1,cv2.LINE_AA)
UP=dict(hL=(-320,-1360),hR=(330,-1330));CH=dict(hL=(-320,-1500),hR=(330,-1500))
def go(lay,room,a,b,ob,p):
  o1=ob[0];o2=ob[1%len(ob)];o3=ob[2%len(ob)]
  if lay=='gigante':      # objeto enorme no meio, os dois pequenos reagindo
    F=fundo(p,960,640);brilho(F,960,680,13);cac(F,1660,640,.62,rot=8);edu(F,265,610,.60,hd=3,m=4,rot=-6,**UP)
    it(F,o1,960,690,760,-5);txt(F,960,165,f'{a} {b}',230,p,0,-2,1780)
  elif lay=='closeedu':   # cara do Edu gigante de um lado
    F=cena(room);rays(F,1330,560,1.,((255,255,255),),.22);edu(F,1370,640,1.75,hd=3,m=5,hrot=6)
    it(F,o1,470,800,480,-10);txt(F,520,190,a,240,p,0,-5,900);txt(F,520,440,b,210,p,1,-5,900)
  elif lay=='duelo':      # tela rachada: Edu x Cacao
    F=fundo(p,480,600);q=PAL[(PAL.index(p)+1)%len(PAL)];R=fundo(q,1440,600);M=(xx>1090-yy*.24);F[M]=R[M]
    edu(F,400,620,1.05,hd=0,m=3,hrot=-6,**UP);cac(F,1520,610,1.05,m=5,rot=5)
    cv2.line(F,(1090,0),(831,1080),(255,255,255),26,cv2.LINE_AA);disco(F,950,740,235,p[0]);it(F,o1,950,740,370,6)
    txt(F,960,130,a,200,p,0,-2,1100);txt(F,960,345,b,190,p,1,-2,1000)
  elif lay=='espiando':   # so as cabecas aparecendo embaixo, texto enorme
    F=fundo(p,960,1080,18);it(F,o1,960,800,430,4);edu(F,400,890,1.0,hd=0,m=0,hrot=9);cac(F,1520,900,.92,m=2,rot=-9)
    txt(F,960,225,a,290,p,0,-3,1700);txt(F,960,475,b,250,p,1,-3,1300)
  elif lay=='chuva':      # chuva de objetos, Edu no centro
    F=cena(room)
    for i,(x,y,h_,r) in enumerate([(170,190,250,-20),(480,120,200,15),(1450,130,210,-12),(1760,220,260,22),(130,560,230,12),(1790,600,240,-18),(330,900,260,-8),(1590,910,270,14)]):it(F,ob[i%len(ob)],x,y,h_,r)
    brilho(F,960,500,11,.45);edu(F,960,470,.92,hd=3,m=5,**CH);txt(F,960,835,a,190,p,0,-2,1100);txt(F,960,995,b,170,p,1,-2,1100)
  elif lay=='closecacao': # cara do Cacao gigante
    F=fundo(p,560,560,16);cac(F,560,690,1.62,m=5,rot=-7,aL=0,aR=30)
    it(F,o1,1440,800,470,9);txt(F,1390,180,a,240,p,0,4,960);txt(F,1390,430,b,210,p,1,4,960)
  elif lay=='lupa':       # misterio dentro da lupa
    F=cv2.convertScaleAbs(cena(room),alpha=.62);L=Sc(1)
    cv2.line(F,(1560,900),(1790,1120),(28,60,110),88,cv2.LINE_AA);disco(F,1320,620,390,p[0],'#ffc93d',44);brilho(F,1320,620,7,.5);it(F,o1,1320,630,540,-6)
    cv2.ellipse(F,(1320,620),(335,335),0,200,250,(255,255,255),18,cv2.LINE_AA)
    edu(F,400,690,1.02,hd=3,m=3,hrot=8,hR=(345,-1230));txt(F,640,140,a,220,p,0,-3,1150);txt(F,760,345,b,180,p,1,-3,760)
  else:                   # fuga: tudo torto, correndo do objeto
    F=cena(room);v=cv2.blur(F,(161,1));F=cv2.warpAffine(v,cv2.getRotationMatrix2D((960,540),-9,1.3)[:2],(1920,1080))
    F=np.ascontiguousarray(F)
    for i in range(16):y=70+i*66;x=(i*577)%1500;cv2.line(F,(x,y),(x+300+(i*97)%260,y-70),(255,255,255),5+i%3*4,cv2.LINE_AA)
    it(F,o1,1500,560,700,14);cac(F,960,660,.72,rot=-16,m=5);edu(F,400,620,.86,hd=3,m=5,rot=-14,**CH)
    txt(F,1000,175,a,200,p,0,-4,1250);txt(F,1330,930,b,190,p,1,-4,1000)
  return F
J=JS_.get(EP,{}).get('thumb') or dict(cenario='cove',linha1='',linha2='',objetos=[['crab']])
hist=[JS_[n]['thumb'].get('layout') for n in range(EP-5,EP) if n in JS_ and 'thumb' in JS_[n]]
lay=sys.argv[2] if len(sys.argv)>2 else J.get('layout') or LAY[EP%len(LAY)]
if lay not in LAY:sys.exit(f'layout desconhecido: {lay}. Use um destes: {LAY}')
if len(sys.argv)<3 and lay in hist:sys.exit(f'CAPA REPETIDA: "{lay}" ja saiu nos ultimos 5 episodios {hist}. Troque o layout.')
pal=PAL[J.get('paleta',EP)%len(PAL)]
F=go(lay,J['cenario'],J['linha1'],J['linha2'],[q[0] if isinstance(q,list) else q for q in J['objetos']],pal)
lab(F,1800 if lay not in('closeedu','fuga') else 110,1010,f'EP {EP}',66,9,'#ffffff','#c81e1e',0,8,'#7a0f0f')
F=cv2.convertScaleAbs(F,alpha=1.05,beta=3)
out=f'/tmp/capa_{lay}.jpg' if len(sys.argv)>2 else f'/home/claude/ser/fin/Edu_e_Cacao_Ep{EP:02d}_Thumbnail.jpg'
cv2.imwrite(out,cv2.resize(F,(1280,720),interpolation=cv2.INTER_AREA),[1,93]);print('capa',lay,out)

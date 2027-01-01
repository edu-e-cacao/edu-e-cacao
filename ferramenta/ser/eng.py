import sys,os,math,json,subprocess
sys.path.insert(0,'/home/claude/ep2');sys.path.insert(0,'/home/claude/ep1');os.chdir('/home/claude/ep1')
import numpy as np,cv2,soundfile as sf
import scene as s,ep,tl
EP=int(sys.argv[1])
from rig import T,Ro,Spr,draw,rd,hx,C,surf,arr
from rig import S as Sc
from scene import K,ss,ob,blob,BUB,DROP,SND,PUF,GLOW,SHD
import act2 as A
sys.path.insert(0,'/home/claude/ser')
import actors as X2
from roteiro import EPS,RLS,TIT,JS_
LS=EPS[EP];AD=f'/home/claude/ser/a{EP}/'
sin,cos=math.sin,math.cos
s.setf('H');W,H=1920,1080;FPS=30;I3=np.eye(3)
SETD='/home/claude/ser/set/';LOW=False
_p={}
def pr(n):
  if n not in _p:
    q=SETD+n+'.png';q=q if os.path.exists(q) else '/home/claude/ep1/r3d/'+n+'.png';i=rd(q);a=i[...,3]>25;ys=np.nonzero(a.any(1))[0];xs=np.nonzero(a.any(0))[0];_p[n]=Spr(i[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1])
  return _p[n]
ep.pr=pr;put,lab,confetti,hearts,wave,think_b=ep.put,ep.lab,ep.confetti,ep.hearts,ep.wave,ep.think_b
# ------- linha do tempo
V,D,TX=tl.V,tl.D,tl.TX
EV=[];GAP=.3
EXT={'plant':(.5,.3),'plant faint':(1.0,.5),'arrive':(.9,.3),'breath':(.2,1.7),'aqua fish':(.2,.8),'phone':(1.1,.3),'title':(.2,2.6),'pea':(.2,.8),'germs brush':(.3,.9),'germs run':(.1,.9),'teeth clean':(.2,1.3),'zoom':(.2,1.2),'zoom germs':(.2,.5),'wash':(.1,.7),'e hurt':(.7,.5),'two sock':(.3,.7),'crab':(.6,.8),'tidy':(.2,1.),'tidy cacao':(.1,.9),'bed make':(.2,1.1),'e faint':(.2,1.1),'basket':(.3,.8),'sort':(.2,.8),'help':(.2,.7),'danger no':(.2,.7),'shower':(.2,.6),'shower off':(.2,.7),'door':(1.2,.3),'closet':(.2,.7),'closet fall':(1.3,1.1),'plant happy':(.3,1.2),
 'balloon away':(.7,.6),'balloon back':(.3,.8),'balloon many':(.2,.8),'balloon fly':(.3,.8),'fila':(.3,.7),'count':(.2,.7),'share':(.2,1.),'feel':(.3,.9),'barba':(.3,1.3),'ears':(.2,.6),'c listen':(.1,2.0),'e breathe':(.2,1.2),'c breathe':(.2,.6),'puffer big':(.3,.6),'under puffer':(.3,.6),'frutas':(.2,.9),'cores':(.2,1.),'dino':(.3,1.3),'along':(.2,1.6),'jump':(.2,1.4),'tomate':(.3,.9),'tela':(.4,.5),'quadrado':(.2,.9),'dorme':(.2,1.5),'heart':(.2,.9),'race go':(.3,.9),'race mid':(.1,.8),'race fall':(.8,.6),'race help':(.2,1.),'race end':(.8,1.2),'five':(.3,1.3),'edped castle':(.4,.9)}
MISS=[]
def mj(n):
  p=AD+f'm{n}.json'
  if os.path.exists(p):return json.load(open(p))
  MISS.append('m'+n);return dict(bpm=126,T=152*60/({'2A':126,'2B':128,'3A':124,'3B':122,'4A':130,'4B':120}.get(f'{EP}{n}') or JS_[EP]['musicas'][n]['bpm']),L=[[4,'Escova, escova!',[.5,.5,1,.5,.5,1],'K'],[36,'Acordei com um bafo!',None,'E'],[52,'Acordei com um bafo!',None,'C'],[68,'Vamos lá!',None,'C']])
def build(rec=True):
  global GAP
  def run(gap):
    t=0.;prev=None;ev=[]
    for sc,w,x,a,i in LS:
      tk=a.split();k=None
      if w=='*':d=3.0
      elif w=='M':d=mj('A' if sc=='m1' else 'B')['T']
      else:
        k=str(i);dd=sf.info(AD+k+'.wav').duration if os.path.exists(AD+k+'.wav') else MISS.append(k) or len(x)/13+.5;pre=.12 if sc==prev else .7;post=gap+(.2 if x.endswith('?') else 0)
        for q in(a,tk[0]):
          if q in EXT:pre=max(pre,EXT[q][0]);post=max(post,EXT[q][1]+gap*.4);break
        if 'ronco' in tk or 'dorminhoco' in tk:post=max(post,1.9)
        if tk[0]=='trash' and tk[1]!='0':post=.9
        if a=='e point' and x.endswith('!') and 'Oi!' in x:post=2.
        d=pre+dd+post;V[k]=t+pre;D[k]=dd;TX[k]=(w,x)
      e=round((t+d)*FPS)/FPS;ev.append(dict(i=i,sc=sc,w=w,tx=x,act=a,s=t,e=e,a=V[k] if k else None,b=V[k]+D[k] if k else None,k=k));t=e;prev=sc
    ev.append(dict(i=999,sc='cred',w='*',tx='',act='credits',s=t,e=round(t+8),a=None,b=None,k=None));return ev
  V.clear();D.clear();TX.clear();gap=.22
  while True:
    ev=run(gap)
    if ev[-1]['e']>=606 or gap>.95:break
    gap+=.02
  GAP=gap;EV[:]=ev;return ev[-1]['e']
_e={}
def env(p):
  p=p if '/' in p else AD+p+'.wav'
  if not os.path.exists(p):return np.abs(np.sin(np.arange(4000)*.5))
  if p not in _e:
    x,sr=sf.read(p);x=x if x.ndim==1 else x.mean(1);h=sr//FPS;n=len(x)//h+1;x=np.pad(x,(0,n*h-len(x)));r=np.sqrt((x.reshape(n,h)**2).mean(1));_e[p]=np.clip(r/np.percentile(r[r>1e-4],90),0,1)
  return _e[p]
tl.env=env
def talk(w,t):return max(0,tl.talk(w,t)[0]/5)
# ------- cenarios
_pl={}
def plate(n):
  if n not in _pl:
    i=cv2.imread(SETD+n+'.png');i=cv2.resize(i,(2800,1575),interpolation=cv2.INTER_CUBIC)
    if n=='sala':i=cv2.convertScaleAbs(i,alpha=1.18,beta=10)
    if n=='boca':i=cv2.convertScaleAbs(i,alpha=1.08,beta=6)
    _pl[n]=[i,cv2.resize(i,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),cv2.GaussianBlur(cv2.resize(i,(700,394),interpolation=cv2.INTER_AREA),(0,0),3.2)]
  return _pl[n]
wx=lambda x:1400+205*x
wy=lambda z:787.5-205*(z-2.25)
def cam(cx,cz,z,shk=0,t=0):
  """cx,cz em unidades; z zoom"""
  X,Y=wx(cx),wy(cz);w,h=W/z,H/z;X=min(max(X,w/2+6),2794-w/2) if w<2788 else 1400;Y=min(max(Y,h/2+6),1569-h/2) if h<1563 else 787
  if shk:X+=shk*sin(t*61);Y+=shk*sin(t*47+1)
  return T(W/2,H/2)@Sc(z)@T(-X,-Y)
def bg(F,M,n,t,blur=0):
  P=plate(n);l=2 if blur else (0 if M[0,0]>.75 else 1);k=[1,2,4][l];cv2.warpAffine(P[l],(M@Sc(k)@T(.5-.5/k,.5-.5/k))[:2],(W,H),dst=F,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
  if n=='sala':
    for q in range(6):
      sp=.16+.05*(q%3);ph=q*1.7;u=sin(t*sp*2+ph);dx=cos(t*sp*2+ph);X=1400+300*u;Y=640+44*q+14*sin(t*1.3+q)
      draw(F,pr(f'fish{q%3}'),M@T(X,Y)@Sc((.17+.02*(q%2))*(1 if dx>0 else -1),.17+.02*(q%2))@T(-pr(f'fish{q%3}').w/2,-pr(f'fish{q%3}').h/2),.96 if not blur else .7)
    for q in range(7):z=(t*.35+q/7)%1;draw(F,BUB,M@T(1190+q*70+8*sin(t*3+q),950-370*z)@Sc(.07+.03*(q%3))@T(-64,-64),.8*(1-z))
# ------- atores
_c={}
def spr(key,t,M,fn):return fn(1)
def shadow(F,M,x,y0=0,w=1.,al=.42):draw(F,SHD,M@T(wx(x),wy(-.10+y0))@Sc(205*w/128,205*w*.22/128)@T(-128,-128),al)
TG=['openR','both','openL','up1','both']
def EDU(F,M,t,x=-1.5,**p):X2.EDU(F,M,t,x,wx=wx,wy=wy,**p)
def CAC(F,M,t,x=1.6,**p):X2.CAC(F,M,t,x,wx=wx,wy=wy,**p)
IN=('sala','banho','quarto','quartonoite','cozinha','boca','palco')
base=lambda sc:sc.rstrip('0123456789')
def bcam(cx,cy,z,shk=0,t=0):return s.cam(cx,cy,z,shk,t)
def isb(r):return r.startswith('beach') or r.startswith('cove')
ROOM=['sala']
# praia a noite: cenarios beachnoite e covenoite (some numero no fim pra licao nova)
NOITE=[0];_sbg=s.bg;_luz=None
def _nbg(F,M,t,blur=0):
  _sbg(F,M,t,blur)
  if not NOITE[0]:return
  h_,w_=F.shape[:2];hy=(M@np.array([1400,1075,1]))[1];yy_=np.arange(h_,dtype=np.float32)[:,None,None];q=np.clip((hy-yy_)/max(1,900*M[0,0]),0,1)
  G=F.astype(np.float32);l_=G.mean(2,keepdims=True);N=(G*.45+l_*.55)*np.array([.74,.43,.33],np.float32)
  sky=np.array([96,40,22],np.float32)*(.55+.45*(1-q))+np.array([60,30,20],np.float32)*(1-q);m_=np.clip((hy-yy_)/30,0,1)*np.clip((G[...,:1]-G[...,1:2]*.50)/60,0,1)*.62
  F[:]=np.clip(N*(1-m_)+(sky+N*.25)*m_,0,255).astype(np.uint8)
  g_=np.random.RandomState(5)
  for i in range(70):
    x,y,r=g_.uniform(-200,3000),g_.uniform(-250,930),g_.uniform(.10,.26);X,Y=(M@np.array([x,y,1]))[:2]
    if -20<X<w_+20 and -20<Y<min(h_,hy-25):draw(F,GLOW,T(X,Y)@Sc(r*M[0,0]*(1+.35*sin(t*2+i*1.7))*1.5)@T(-64,-64),.9,add=True)
  X,Y=(M@np.array([1455,965,1]))[:2]
  if Y>-250:draw(F,GLOW,T(X,Y)@Sc(3.6*M[0,0])@T(-64,-64),.55,add=True);put(F,I3,'luacheia',X,Y,118*M[0,0],0,1,.5)
s.bg=_nbg;ep.bg=_nbg
_obg=s.bg
def nbg(F,M,t,blur=0):
  if isb(ROOM[0]):_obg(F,M,t,blur)
  else:bg0(F,cam(0,2.2,.95*M[0,0]/1.05 if M[0,0]>.6 else .95),ROOM[0],t,1)
ep.bg=nbg
bg0=bg
def bg(F,M,n,t,blur=0):
  n=base(n)
  if n in IN:return bg0(F,M,n,t,blur)
  ep.plate('cove' if n.startswith('cove') else 'beach')
  if blur:_obg(F,s.cam(1500,1330,1.05),t,3)
  else:_obg(F,M@T(-100,-741),t)
OFFX,OFFY=100,741
def B2(M):return M@T(-OFFX,-OFFY)      # mundo da praia -> tela
def CW(F,M,t,**k):s.C_(F,B2(M),t,**k)  # cacao dentro do mar
def old(F,e,t):
  sc=e['sc'];ROOM[0]=base(sc) if base(sc) in IN else sc
  ep.shot(F,dict(e,sc='l3' if sc.startswith('cove') else 'l9'),t)
def P3(M,x,z):return (M@np.array([wx(x),wy(z),1]))[:2]
def obj(F,M,n,x,z,h_,r=0,al=1,anc=1.,fx=1,sq=1):put(F,M,n,wx(x),wy(z),h_*205,r,al,anc,fx,sq)
RAY=[None]
def rays(F,cx,cy,t,cols=((190,240,255),),al=.28,n=12):
  o=F[::2,::2].copy()
  for q in range(n):a=q/n*math.tau+t*.35;P_=np.array([(cx,cy),(cx+1700*cos(a),cy+1700*sin(a)),(cx+1700*cos(a+math.pi/n*.8),cy+1700*sin(a+math.pi/n*.8))],np.int32);cv2.fillPoly(o,[P_//2],cols[q%len(cols)],cv2.LINE_AA)
  F[:]=cv2.addWeighted(F,1-al,cv2.resize(o,(W,H)),al,0)
def _spk(c):
  c.move_to(64,2);c.curve_to(68,50,78,60,126,64);c.curve_to(78,68,68,78,64,126);c.curve_to(60,78,50,68,2,64);c.curve_to(50,60,60,50,64,2);c.close_path();c.set_source_rgba(1,1,1,1);c.fill_preserve();c.set_line_width(3);c.set_source_rgba(*hx('#ffe27a'));c.stroke()
SPK=Spr(blob(_spk))
def spark(F,pts,t,k=1.):
  for i,(x,y) in enumerate(pts):q=abs(sin(t*3.4+i*1.7))**2;draw(F,SPK,T(x,y)@Ro(20*sin(t+i))@Sc(.9*k*q+.02)@T(-64,-64))
def _cld(col):
  def f(c):
    for x,y,r in((130,130,80),(230,95,85),(340,120,85),(410,165,65),(100,190,65),(200,210,75),(310,215,80)):c.arc(x,y,r,0,7);c.set_source_rgba(*hx(col));c.fill()
  return f
STK=Spr(blob(_cld('#a7d94a'),500,310));PF=Spr(blob(_cld('#ffffff'),500,310))
def poof(F,x,y,u,k=1.):
  if 0<=u<.6:
    for i in range(6):a=i*1.05;r=170*k*ss(u/.45);draw(F,PF,T(x+r*cos(a),y+r*.6*sin(a))@Sc(k*(.35+.5*u))@T(-250,-155),1-u/.6)
def _pas(c):
  g=C.RadialGradient(100,60,5,120,80,110)
  for o,cl in((0,'#ffffff'),(.55,'#a9f0dc'),(1,'#4fcfae')):g.add_color_stop_rgba(o,*hx(cl))
  c.move_to(20,110);c.curve_to(0,60,60,40,90,50);c.curve_to(110,0,170,10,165,55);c.curve_to(230,50,250,110,210,120);c.close_path();c.set_source(g);c.fill()
PEA=Spr(blob(_pas,250,130))
def tooth_glow(F):pass
# ------- planos
MIS=0
def two(F,t,e,room,M=None,ek={},ck={},props=None,ex=-1.75,cx_=1.55,blur=0):
  p=(t-e['s'])/(e['e']-e['s']);M=M if M is not None else cam(0,2.16,.98*(1+.035*p));bg(F,M,room,t,blur)
  if props:props(F,M,0)
  i=e['i'];ge=(TG[i%5],e['a'],e['b']) if e['w']=='E' else None;gc=(['wave','both','L'][i%3],e['a'],e['b']) if e['w']=='C' else None
  EDU(F,M,t,ex,**{**dict(yaw=16 if e['w']!='E' else 12,g=ge,gx=.38 if e['w']!='E' else 0),**ek});CAC(F,M,t,cx_,**{**dict(yaw=-18 if e['w']!='C' else -10,g=gc,gx=-.38 if e['w']!='C' else 0),**ck})
  if props:props(F,M,1)
  return M
def ce(p,i=0,x=-1.75,z=1.62):return cam(x+.25,2.98,z*(1+.05*p)+.06*(i%2))
def cc(p,i=0,x=1.55,z=1.66):return cam(x-.2,2.30,z*(1+.05*p)+.06*(i%2))
CHR=dict(ek=dict(g=('cheer',-9,1e9),open=.8,brow=1.),ck=dict(g=('cheer',-9,1e9),open=.9))
def shot(F,e,t):
  a=e['act'];k=a.split();n=k[0];u=t-e['s'];du=e['e']-e['s'];p=u/du;i=e['i'];w=e['w'];va,vb=e['a'] or e['s'],e['b'] or e['e'];v=t-va;af=t-vb;room=base(e['sc']) if not isb(e['sc']) else e['sc'];NOITE[0]='noite' in room;ROOM[0]=room if room in IN or isb(room) else 'sala'
  jmp=lambda t:.16*abs(sin(t*6));hopE=dict(add=dict(hip=lambda t:(0,0,.10*abs(sin(t*6)))))
  if new(F,e,t,n,k,u,du,p,i,w,va,vb,v,af,room):return
  if isb(room) and n in('two','e','c','ped','edped','puffer','under','five','vista'):return old(F,e,t)
  if n=='two':
    ek,ck={},{}
    if 'happy' in k:
      ck=dict(hop=jmp);ek=dict(z0=0)
      if w=='C':ek=dict(g=('cheer',va,vb+.3),open=.75)
      elif w=='E':ck.update(g=('cheer',va,vb+.3),open=.85);ek=dict(g=('both',va,vb))
      else:ek=dict(g=('cheer',va,vb),open=.7);ck.update(g=('cheer',va,vb))
    if 'panic' in k:ek=dict(g=('scared',va,1e9),brow=1.,sad=1,yaw=lambda t:18*sin(t*9),add=dict(hip=lambda t:(.05*sin(t*22),0,0)));ck=dict(open=.4,g=('scared',va,1e9))
    if 'hearts' in k:ek=dict(g=('hug',va,1e9),open=.4)
    def props(F,M,l):
      if 'mess' in k and l==1:
        for nm,x,z,h_,r in(('ball',-3.6,-.35,.62,20),('car',.0,-.42,.5,0),('brick',-.7,-.55,.30,10),('brick',3.2,-.5,.30,-15),('ball',3.9,-.1,.45,0),('sock',.9,-.6,.5,80),('brick',2.4,-.62,.28,30)):obj(F,M,nm,x,z,h_,r)
      if 'sock' in k and l==1:x=-.2+.55*sin(u*1.5);obj(F,M,'sock',x,-.35+.06*abs(sin(u*12)),.62,8*sin(u*12),fx=-1 if cos(u*1.5)<0 else 1)
      if 'bed' in k and l==0:obj(F,M,'bed0',3.55,.45,2.25)
    Mx=two(F,t,e,room,None if 'bed' not in k else cam(.7,2.1,.84*(1+.03*p)),ek,ck,props,ex=-1.75 if 'bed' not in k else -2.2,cx_=1.55 if 'bed' not in k else .6)
    if 'hearts' in k:hearts(F,960,760,t,9,1.,420)
    if 'mess' in k and u<1.6:lab(F,960,130,'Que bagunça!',110,u-.1,'#ffd23d','#c2451f',-2,10,'#7a2412')
  elif n=='e':
    M=ce(p,i);bg(F,M,room,t,1);g=(TG[i%5],va,vb);ek={}
    if 'proud' in k:g=('hips',va,vb);ek=dict(head=(-7,0,6))
    if 'wow' in k:g=('scared',va,1e9);ek=dict(brow=1.,sad=1,add=dict(hip=lambda t:(.03*sin(t*30),0,0)))
    if 'sad' in k:g=('hug',va,1e9);ek=dict(sad=1,head=(12,0,8),gz=-.30)
    if 'think' in k:g=('think',va,1e9);ek=dict(gz=.32,head=(-3,6,10))
    if 'happy' in k:g=('cheer' if i%2 else 'both',va,vb+.2);ek=dict(add=dict(hip=lambda t:(0,0,.05*abs(sin(t*6)))))
    if 'angry' in k:g=('hips',va,1e9);ek=dict(brow=-.6,head=(4,0,-6))
    if 'laugh' in k:g=('cheer',va,vb);ek=dict(head=lambda t:(-6,0,8*sin(t*13)))
    if 'hand' in k:g=('up1',va,1e9);ek=dict(hR='open')
    if 'point' in k:g=('you',va,vb)
    if 'tube' in k:g=('hold',va-.4,1e9)
    if 'sniff' in k or 'faint' in k:g=('hold',va-.4,1e9) if 'faint' in k else ('nose',vb-.9,1e9)
    if 'faint' in k:q=ss((af-.05)/.5);ek=dict(add=dict(head=(10*q,30*q,0)),lean=25*q,z0=-.5*q,sad=int(v>1.),blink=int(q>.3) if q>.3 else 0)
    if 'hurt' in k:
      M=cam(-1.5,2.2,1.1);bg(F,M,room,t,0);h_=.75*abs(sin(max(0,u-.55)*7))*max(0,1-(u-.55)/2.6) if u>.55 else 0;obj(F,M,'brick',-1.5,-.28,.34,8);EDU(F,M,t,-1.5,yaw=5,g=('scared',va-.1,1e9) if u>.55 else None,z0=h_,sad=int(u>.55),brow=1.,aR=(.05,-.35,.55) if u>.55 else (0,0,0))
      for q in range(5):
        z=(t*1.4+q/5)%1
        if u>.55:x,y=P3(M,-1.2+.9*cos(q*1.26),.2+.8*z);draw(F,ep.STAR,T(x,y)@Ro(z*200)@Sc(.24*(1-z))@T(-128,-132))
      return
    EDU(F,M,t,g=g,**ek)
    if 'tube' in k:
      x,y=P3(M,-.85,2.95);put(F,I3,'paste',x+90,y,270,-28+4*sin(t*4),anc=.5,fx=-1)
      if v>1.6:
        for q in range(7):z=min(1,(v-1.6)*1.4-q*.1);z>0 and draw(F,PEA,T(x-215-q*6,y+190+52*q*z)@Sc(1.0*z)@T(-125,-65))
    if 'faint' in k and af<.05:x,y=P3(M,-.95,3.0);put(F,I3,'sock',x,y,330,10*sin(t*5),anc=.6);[draw(F,STK,T(x+60*sin(q*2+t),y-150-130*((t*.7+q/3)%1))@Sc(.35)@T(-250,-155),.7*(1-(t*.7+q/3)%1)) for q in range(3)]
    if 'sniff' in k:[draw(F,STK,T(560+q*330,420-200*((t*.4+q/3)%1))@Sc(.6)@T(-250,-155),.6*(1-(t*.4+q/3)%1)) for q in range(3)]
    if 'pot' in k:x,y=P3(M,-.72,2.62);put(F,I3,'pot',1420,640+10*sin(t*4),360,3*sin(t*3),anc=.5);[draw(F,PF,T(1400+60*sin(t*2+q*2),430-260*((t*.5+q/3)%1))@Sc(.3)@T(-250,-155),.6*(1-(t*.5+q/3)%1)) for q in range(3)]
    if 'happy' in k:spark(F,[(430,260),(1420,220),(1560,520),(330,560),(1300,760)],t)
    if 'think' in k:lab(F,1450,330,'?',250,v,'#ffd23d','#a3281c',8)
  elif n=='c':
    M=cc(p,i);bg(F,M,room,t,1);g=(['wave','both','L','point'][i%4],va,vb);ck={}
    if 'scared' in k:g=('scared',va-.2,1e9);ck=dict(open=.9,head=lambda t:(0,4*sin(t*26),0))
    if 'angry' in k:g=('hip',va,1e9)
    if 'teeth' in k:ck=dict(open=1.,head=(-6,0,6))
    CAC(F,M,t,g=g,**ck)
    if 'teeth' in k:lab(F,430,250,'300 dentes!',120,v-1.6,'#d9f6ff','#1479b8',-5,10,'#0c4f7d');spark(F,[(820,640),(1000,690),(1160,640),(930,600)],t,.8)
    if 'rope' in k:
      pts=np.array([(q*40,520+140*sin(q*.13)+30*sin(q*.35-t*9)) for q in range(50)],np.int32);cv2.polylines(F,[pts],False,(40,80,130),58,cv2.LINE_AA);cv2.polylines(F,[pts],False,(110,170,215),46,cv2.LINE_AA)
      for q in range(0,49):cv2.line(F,tuple(int(z) for z in pts[q]+[-6,-20]),tuple(int(z) for z in pts[q]+[10,20]),(60,110,160),5,cv2.LINE_AA)
      lab(F,960,180,'Fio dental tamanho tubarão!',92,v-.3,'#ffd23d','#1479b8',-2,8,'#0c4f7d')
  elif n=='plant':
    M=cam(-.4,2.16,1.0*(1+.03*p));bg(F,M,room,t);fa='faint' in k;hp='happy' in k;q=ob((u-.25)/.5)*85 if fa else 0;kx=1.35
    shadow(F,M,kx,0,.7);obj(F,M,'plant',kx-.3*(q/85),-.12+.42*(q/85)+(.12*abs(sin(t*7)) if hp else 0),2.1,q+(5*sin(t*7) if hp else 1.5*sin(t*2)),sq=1+(.05*sin(t*14) if hp else 0))
    if fa:lab(F,1250,300,'POF!',150,u-.3,'#ffd23d','#a3281c',-8,10,'#6e1a12')
    if hp:x,y=P3(M,kx,1.8);hearts(F,x,y,t,6,1,150)
    EDU(F,M,t,-1.75,yaw=18,g=(('cheer' if i==0 else 'openR',va,vb) if not fa else ('scared',va,1e9)),open=lambda t:max(talk('E',t),1. if i==0 and t<va+1.2 and t>va else 0),gx=.38)
    if hp:CAC(F,M,t,3.4,yaw=-20,g=('cheer',va,1e9),open=.8)
    if not fa and i<2:
      for q in range(5):z=(t*.5+q/5)%1;x,y=P3(M,-1.0+1.8*z,3.1+.3*sin(q));draw(F,STK,T(x,y)@Sc(.18+.35*z)@T(-250,-155),.65*(1-z))
  elif n=='arrive':
    M=cam(.4,2.16,.96);bg(F,M,room,t);EDU(F,M,t,-1.75,yaw=20,gx=.38);q=ss(u/.8);X=5.6-3.6*q;sc_=vb-1.9<t;CAC(F,M,t,X,yaw=-24,g=('wave',va,va+1.8) if not sc_ else ('scared',vb-1.9,1e9),hop=lambda t:.35*abs(sin((t-e['s'])*7))*(t-e['s']<.85),gx=-.38,open=(lambda t:.9 if sc_ else max(.2,talk('C',t))))
    obj(F,M,'pao',X-.95,1.35+.05*sin(t*5),.72,4*sin(t*4));lab(F,1500,170,'Pão de queijo!',84,v-.7,'#ffe58a','#b0451f',3,8,'#6e2410') if v<2.6 else None
    for q in range(6):z=(t*.45+q/6)%1;x,y=P3(M,-1.1+3.0*z,3.0+.4*sin(q*2));draw(F,STK,T(x,y)@Sc(.2+.4*z)@T(-250,-155),.65*(1-z))
  elif n=='breath':
    M=cam(0,2.16,1.0,6*(v>.8),t);bg(F,M,room,t);bl=max(0,v-.75);EDU(F,M,t,-1.75,yaw=48,g=('both',va,1e9),open=1. if v>.6 else .3,head=(-4,0,18));CAC(F,M,t,1.55+.7*ss(bl/.8),yaw=lambda t:-20,g=('scared',va+.8,1e9),open=.95,blink=int(bl>.5),head=lambda t:(0,20*ss((t-va-.8)/.5),0))
    for q in range(26):
      z=(bl-q*.045)/.9
      if 0<z<1:x,y=P3(M,-1.0+3.4*z,3.05+.5*sin(q*2.4)*z);draw(F,STK,T(x,y)@Ro(q*40+t*60)@Sc(.18+.75*z)@T(-250,-155),.85*(1-z*.7))
    lab(F,1300,140,'BAFÃO!',190,bl-.2,'#dcff8a','#4f7d12',-4,14,'#2f4d08')
  elif n=='aqua':
    M=cam(0,2.55,1.95*(1+.04*p));bg(F,M,room,t)
    for q in range(3):x=480+q*480;put(F,I3,f'fish{q}',x+18*sin(t*2+q),420+150*(q%2)+18*sin(t*3+q),250,6*sin(t*14),anc=.5,fx=1 if q<2 else -1);lab(F,x+20,250+150*(q%2),['Eca!','Socorro!','Ui!'][q],80,v-.5-q*.5,'#ffffff','#1479b8',(-6,3,6)[q],6)
    for q in range(4):z=(t*.3+q/4)%1;draw(F,STK,T(200+500*q+60*sin(t+q),980-700*z)@Sc(.7)@T(-250,-155),.42*(1-z))
  elif n=='phone':
    M=ce(p,0,z=1.45);bg(F,M,room,t,1);an=u>1.0;EDU(F,M,t,g=('phone',e['s']+.9,1e9),yaw=-6,sad=int(v>2.),brow=1. if v>1.2 else .3,open=.45 if v>2.2 else 0);sk=0 if an else 9*sin(t*50);x,y=1430,560;draw(F,GLOW,T(x,y)@Sc(9)@T(-64,-64),.5,add=True);put(F,I3,'phone',x,y,760,6+sk*.4,anc=.5)
    s.tdraw(F,s.text('Mamãe',92,'#ffffff','#ffffff','#1d3a6e',.2),x+4,y-130,1,6);draw(F,ep.HRT,T(x-10,y+60)@Ro(6)@Sc(1.6+.15*sin(t*6))@T(-64,-64))
    if not an:lab(F,1430,120,'TRIM! TRIM!',110,u,'#ffd23d','#a3281c',4*sin(t*30),10,'#6e1a12')
    elif v>2.2:lab(F,1430,120,'10 minutinhos!',100,v-2.3,'#ffd23d','#a3281c',-3,10,'#6e1a12')
  elif n=='title':
    M=cam(0,2.16,.95);bg(F,M,room,t,1);rays(F,960,520,t);EDU(F,M,t,-3.7,yaw=16,g=('cheer',va,1e9),open=lambda t:max(.6,talk('E',t)),**hopE);CAC(F,M,t,3.7,g=('cheer',va,1e9),open=.9,hop=jmp)
    lab(F,960,330,TIT[EP][0],170,v-.2,'#ffffff','#1d3a6e',-3,14,'#142a52');lab(F,960,540,TIT[EP][1],230,v-.6,'#ffc23d','#c2451f',-2,22,'#7a2412');lab(F,960,790,f'Episódio {EP}',92,v-1.2,'#d9f6ff','#1479b8',2,8,'#0c4f7d');confetti(F,v-.6,90,8) if v>.6 else None
  elif n=='pea':
    M=cam(0,2.3,1.3);bg(F,M,room,t,1);draw(F,GLOW,T(960,560)@Sc(15)@T(-64,-64),.6,add=True);put(F,I3,'brush',1000,700,215,-4+2*sin(t*2),anc=.5);z=ob((v-1.7)/.4);draw(F,PEA,T(1500,632)@Sc(.85*z+.01)@T(-125,-120));lab(F,900,250,'1 ervilha de pasta!',130,v-1.7,'#c9ffb0','#1b7a3a',-2,12,'#0f4626')
    CAC(F,cam(0,2.3,1.0),t,-3.4,yaw=16,g=('both',va,vb),key='C2')
  elif n in('germs','teeth'):
    M=cam(0,2.2,.80*(1+.05*p));bg(F,M,'boca',t);cl_=n=='teeth'
    if cl_ or 'run' in k:F[:]=cv2.convertScaleAbs(F,alpha=1.05,beta=10)
    if n=='germs':
      GP=[(-3.6,.95,0),(-1.7,1.0,1),(.2,1.0,0),(2.1,1.0,1)];br='brush' in k;rn='run' in k
      for q,(x,z,m_) in enumerate(GP):
        ho=abs(sin(t*(7 if 'party' in k or rn else 3)+q));X=x
        if rn:X=x+(9 if q%2 else -9)*ss((u-.2-q*.1)/1.6)
        gt=talk('G',t);obj(F,M,f'germ{m_}',X,z+.45*ho*(1 if 'party' in k or rn else .3),1.75,8*sin(t*8+q)+(200*max(0,u-.4) if rn else 0),sq=1+.10*gt*sin(t*20))
      if 'party' in k:confetti(F,u,60,4);lab(F,960,140,'Festa da cárie!',130,v-.4,'#dcff8a','#7c36d6',-3,12,'#45208a')
      cx=4.1 if not br else K(u,(.2,5.6),(1.3,-.6),(du,-2.6))
      CAC(F,M,t,float(cx),z0=.55,yaw=-24,g=('wave',va-.5,1e9),k=.80,open=lambda t:max(.35,talk('C',t)))
      if br or rn:
        x=float(cx)-1.2 if br else 1.0;obj(F,M,'brush',x+.35*sin(t*18),1.5,1.0,180,anc=.5,fx=1)
        for q in range(18):z=(t*1.1+q/18)%1;X,Y=P3(M,x+1.6*sin(q*2.1),1.3+1.5*z);draw(F,BUB,T(X,Y)@Sc(.35+.3*(q%3)/3)@T(-64,-64),1-z)
        if rn:lab(F,960,150,'Fora, cárie!',150,u-.2,'#d9f6ff','#1479b8',-3,12,'#0c4f7d')
    else:
      pt=['Em cima!','Embaixo!','Atrás!','Na frente!','No fundão!'];fr_=[.0,.24,.43,.55,.78];q=max(j for j in range(5) if v>=(vb-va)*fr_[j] or j==0);X,Y=[(0,3.9),(0,1.25),(-2.6,1.3),(1.6,1.3),(3.6,1.4)][q]
      obj(F,M,'brush',X+.6*sin(t*16),Y,1.1,180 if q else 0,anc=.5);lab(F,960,800 if q==0 else 330,pt[q],150,v-(vb-va)*fr_[q],'#d9f6ff','#1479b8',-3,12,'#0c4f7d')
      for j in range(26):z=(t*.9+j/26)%1;x,y=P3(M,X+2.2*sin(j*2.1),Y-.4+1.6*z);draw(F,BUB,T(x,y)@Sc(.3+.4*(j%3)/3)@T(-64,-64),1-z)
      spark(F,[(260+j*175,(300 if j%2 else 800)+30*sin(j)) for j in range(9)],t,1.3)
  elif n in('zoom','wash'):
    M=cam(0,2.4,1.25);bg(F,M,room,t,1);draw(F,GLOW,T(960,560)@Sc(17)@T(-64,-64),.5,add=True)
    HN=A.KK['hand','open',1];an=(8*sin(t*2) if n=='zoom' else 10*sin(t*9));z=1 if 'germs' in k or n=='wash' else .45+.55*ob((u-.2)/.9);tq=math.floor(t*15)/15
    def fn(go,dx=0,sd=1,ro=0):
      if go is None:return 960+dx,1010
      H_=A.KK['hand','open',sd];R=A.rot('y',an*.5+ro)@A.rot('z',180);return A.render([(H_,H_.v)],R,1150*z,H,W,int(960+dx),1010,ow=5)
    if n=='zoom':A.blit(F,spr('hz',t,M,fn))
    else:A.blit(F,spr('h1',t,M,lambda g:fn(g,-170+46*sin(tq*9),1,8)));A.blit(F,spr('h2',t,M,lambda g:fn(g,170-46*sin(tq*9),-1,-8)))
    if n=='zoom':
      for q,(x,y,m_) in enumerate(((820,700,0),(1080,620,1),(960,860,0),(840,420,1),(1120,840,1))):
        zz=ob((u-1.0-q*.15)/.4) if 'germs' not in k else 1;zz>.02 and put(F,I3,f'germ{m_}',x,y-20*abs(sin(t*6+q)),190*zz,8*sin(t*5+q),anc=.5)
      c_=(960,600);r=int(470*min(1,z+.0));mk=np.zeros((H,W),np.uint8);cv2.circle(mk,c_,r,255,-1,cv2.LINE_AA);F[:]=np.where(mk[...,None]>127,F,cv2.convertScaleAbs(F,alpha=.55));cv2.circle(F,c_,r,(60,50,45),34,cv2.LINE_AA);cv2.circle(F,c_,r,(235,225,215),16,cv2.LINE_AA);cv2.line(F,(int(960+r*.72),int(600+r*.72)),(1560,1160),(45,70,150),70,cv2.LINE_AA)
    else:
      put(F,I3,'soap',960,300+20*sin(t*3),230,6*sin(t*4),anc=.5)
      for q in range(46):z=(t*.7+q/46)%1;x=960+520*sin(q*2.4+t*.3);draw(F,BUB,T(x,980-760*z+40*sin(q))@Sc(.3+.7*((q*7)%5)/5)@T(-64,-64),.95*(1-z**3))
      it=['Palma!','Costas!','Entre os dedos!','Dedão!'];fr_=[.22,.38,.52,.78]
      if 'Palma' in e['tx']:
        for q in range(4):
          if v>(vb-va)*fr_[q]:lab(F,[330,330,1590,1590][q],[330,620,330,620][q],it[q],84,v-(vb-va)*fr_[q],'#d9f6ff','#1479b8',[-4,3,4,-3][q],8,'#0c4f7d')
      else:lab(F,960,150,'Parabéns pra você, 2 vezes!',96,v-.8,'#ffd23d','#b52c63',-2,8,'#6f1539')
  elif n=='crab':
    M=cam(-.3,2.16,1.0*(1+.03*p));bg(F,M,room,t);EDU(F,M,t,-1.9,yaw=22,g=('both',va,vb),gx=.38,gz=0,head=(8,0,18));x=.9+.25*sin(t*2);b=abs(sin(t*7));shadow(F,M,x,0,.9);obj(F,M,'crab',x,-.1+.12*b,1.25,6*sin(t*7));q=ob((u-.4)/.5);obj(F,M,'sock',x+.12+(1-q)*.2,.98+.12*b+1.3*max(0,u-.4 if q<.1 else 0),.75,-8+6*sin(t*7));lab(F,1400,250,'Tcharam!',110,u-.5,'#ffd23d','#c2451f',4,10,'#7a2412')
  elif n=='tidy':
    M=cam(.2,2.0,.98,0,t);bg(F,M,room,t);cq='cacao' in k;bx=.35;EDU(F,M,t,-2.1,yaw=26,g=('openR',va+(.5*int(v/.5) if 0 else 0),1e9),gx=.38,add=dict(wR=lambda t:(.25*sin(t*11),0,.25*abs(sin(t*11)))))
    shadow(F,M,bx,0,1.4);inb=cq and v>(vb-va)*.66
    if inb:q=ob((v-(vb-va)*.66)/.45);obj(F,M,'box',bx,-.25,1.5);CAC(F,M,t,bx,yaw=-6,z0=float(.95-.55*0)*q-.2,k=.72,g=('scared',0,1e9),open=.8,sh=0,clipz=.95);obj(F,M,'box',bx,-.25,1.5)
    else:CAC(F,M,t,3.0,yaw=-24,g=('wave' if not cq else 'both',va,vb),hop=jmp if not cq else None)
    if inb:pass
    IT=['ball','car','brick','sock','ball','brick','car','brick']
    for q in range(8 if not cq else 2):
      z=(v-(.9+q*.36 if not cq else [.3,(vb-va)*.33][q]))/.55
      if 0<z<1:X=(-1.0 if q%2==0 else 2.2);obj(F,M,IT[q],X+(bx-X)*z,1.6+(1.0-1.6)*z+1.5*4*z*(1-z)*.6,[.62,.5,.32,.5][q%4],z*400,anc=.5)
    if not inb:obj(F,M,'box',bx,-.25,1.5)
  elif n in('bed','clothes','basket','sort'):
    M=cam(.7,2.1,.86*(1+.03*p));bg(F,M,room,t);md=n!='bed' or v>(vb-va)*.55;obj(F,M,'bed1' if md else 'bed0',3.55,.45,2.25,(1.5*sin(t*30) if n=='bed' and not md and v>0 else 0))
    if n=='bed':x,y=P3(M,3.4,1.2);poof(F,x,y,v-(vb-va)*.55+.05,2.0);md and spark(F,[(x-220,y-130),(x+150,y-200),(x+20,y+40),(x+260,y-40)],t,1.2)
    if n=='clothes':shadow(F,M,-.2,0,1.2);obj(F,M,'pile',-.2,-.2,1.7,1.5*sin(t*3));[draw(F,STK,T(*(P3(M,-.2+.7*sin(q*2),1.6+1.2*((t*.4+q/3)%1))))@Sc(.35)@T(-250,-155),.6*(1-(t*.4+q/3)%1)) for q in range(3)]
    if n in('basket','sort'):
      for q,x in(((0,-.6),(1,.75)) if n=='sort' else ((1,.1),)):shadow(F,M,x,0,.8);obj(F,M,f'basket{q}',x,-.22,1.25)
      for q in range(9):
        z=(v-.3-q*.28)/.55
        if 0<z<1:tx=(-.6 if q%2==0 else .75) if n=='sort' else .1;X=-1.7;obj(F,M,'sock',X+(tx-X)*z,2.2-1.2*z+.9*4*z*(1-z),.55,z*420,anc=.5)
      if n=='sort':x,y=P3(M,-.6,1.55);lab(F,x,y,'Claras',58,v-(vb-va)*.55,'#ffffff','#8a6a30',-3,5);x,y=P3(M,.75,1.55);lab(F,x,y,'Escuras',58,v-(vb-va)*.75,'#ffffff','#3a2f8a',3,5)
    EDU(F,M,t,-2.4,yaw=20,g=('openR' if n!='clothes' else 'both',va,1e9 if n!='clothes' else vb),gx=.38);CAC(F,M,t,1.9 if n!='bed' else .7,yaw=-16,g=('both',va,vb) if w=='C' else None,k=.85)
  elif n=='help':
    M=cam(0,2.3,1.2);bg(F,M,room,t,1);draw(F,GLOW,T(960,540)@Sc(16)@T(-64,-64),.55,add=True);IT=[('dish','Prato na pia!',.0,400),('spoon','Secar a colher!',.33,960),('napkin','Pôr a mesa!',.62,1520)]
    for q,(nm,tx,f_,x) in enumerate(IT):
      z=v-(vb-va)*f_
      if z>0:h_=380*ob(z/.35);put(F,I3,nm,x,470+16*sin(t*3+q),h_,(6 if nm!='spoon' else 18)*sin(t*3+q),anc=.5);lab(F,x,790,tx,80,z-.1,['#ffd23d','#bfe9ff','#ffc2d6'][q],['#a3441c','#17689c','#b52c63'][q],[-3,2,-2][q],8,['#6e2a10','#0c3d5e','#6f1539'][q]);spark(F,[(x-150,330),(x+160,380)],t+q)
  elif n=='danger':
    M=cam(0,2.3,1.2);bg(F,M,room,t,1);no='no' in k
    for q,(nm,x) in enumerate((('fire',430),('knife',960),('clean',1490))):
      z=1 if no else v-[.2,.95,1.75][q]
      if z>0:put(F,I3,nm,x,520,(380 if nm!='knife' else 96)*ob(z/.35),5*sin(t*4+q) if nm!='knife' else -30,anc=.5)
      if no and v>.25+q*.18:r=int(235*ob((v-.25-q*.18)/.3));cv2.circle(F,(x,520),r,(50,50,235),30,cv2.LINE_AA);cv2.line(F,(int(x-r*.7),int(520-r*.7)),(int(x+r*.7),int(520+r*.7)),(50,50,235),30,cv2.LINE_AA)
    if no:lab(F,960,900,'Só com um adulto!',140,v-1.4,'#ffffff','#c81e1e',-2,14,'#7a0f0f')
  elif n=='trash':
    j=int(k[1]);M=cam(0,2.16,.95*(1+.02*p));bg(F,M,room,t);EDU(F,M,t,-2.75,yaw=22,g=(TG[i%5],va,vb) if w=='E' else None,gx=.38);CAC(F,M,t,3.1,yaw=-22,g=('both',va,vb) if w=='C' else None,gx=-.38)
    for q,x in((0,-.85),(1,.85)):shadow(F,M,x,0,.9);obj(F,M,f'bin{q}',x,-.22,1.75);X,Y=P3(M,x,1.95);lab(F,X,Y,['Orgânico','Reciclável'][q],56,9,'#ffffff',['#6b3f1c','#17589c'][q],0,5)
    IT=['banana','bottle','can'];fly={2:[('banana',-.85,.1),('bottle',.85,(vb-va)*.62)]}.get(j,[]);sh_=['banana','bottle'] if j==0 else ['banana'] if j==1 else []
    for q,nm in enumerate(sh_):obj(F,M,nm,(-.5+q*1.0) if j==0 else 0,3.1+.08*sin(t*4+q),.75,8*sin(t*3),anc=.5)
    for nm,x,t0 in fly:
      z=(v-t0)/.7
      if z<1:z=max(0,z);X0=0 if nm=='banana' else .5;obj(F,M,nm,X0+(x-X0)*z,3.1-1.5*z+.7*4*z*(1-z),.75,z*360,anc=.5)
      elif z<2.5:X,Y=P3(M,x,1.5);spark(F,[(X-90,Y-60),(X+90,Y-90),(X,Y-160)],t)
    if j==3:
      sp=A.KK['shoeR'];sp_=A.render([(sp,sp.v-np.array([.27,.03,.2],np.float32))],A.rot('z',-60+30*sin(t*2)),620,H,W,960,int(330+20*sin(t*4)),ow=4);A.blit(F,sp_);[draw(F,STK,T(960+90*sin(q*2+t),250-150*((t*.6+q/3)%1))@Sc(.35)@T(-250,-155),.7*(1-(t*.6+q/3)%1)) for q in range(3)]
  elif n=='shower':
    M=cam(3.1,2.5,1.03*(1+.03*p));bg(F,M,room,t);off='off' in k;sing_=0;EDU(F,M,t,4.1,yaw=-6,g=('cheer' if i%2 else 'scared',va-.5,1e9),blink=int(t%1.3<.14),z0=.35,sh=0,wob=3.,aL=(0,0,0),head=lambda t:(-4,8*sin(t*6),6*sin(t*4)))
    CAC(F,M,t,1.55,yaw=14,g=('both',va,vb) if w=='C' else ('cheer',va,vb),gx=.38)
    on=not off or v<(vb-va)*.35
    if on:
      for q in range(70):z=(t*1.9+q*.0143*7)%1;x=5.0-1.9*((q*37)%70)/70;X,Y=P3(M,x-.15*z,5.0-4.6*z);cv2.line(F,(int(X),int(Y)),(int(X-3),int(Y+34)),(255,235,205),4,cv2.LINE_AA)
    for q in range(38):a_=q*2.4;x=4.1+.62*cos(a_)*(1 if q%3 else .6);z_=[4.86,2.35,1.3][q%3]+[.13,.3,.35][q%3]*sin(a_*1.7);X,Y=P3(M,x,z_+.05*sin(t*3+q));draw(F,BUB if q%2 else PUFF,T(X,Y)@Sc((.5+.35*(q%4)/4)*M[0,0]*.8)@T(-64,-64),.95)
    if off:lab(F,560,190,'Economize água!',104,v-(vb-va)*.55,'#d9f6ff','#1479b8',-3,10,'#0c4f7d')
    elif i%2==0 and w=='C':[lab(F,430,190+q*140,x_,84,v-(vb-va)*f_,'#d9f6ff','#1479b8',(-3,2,-2)[q],8,'#0c4f7d') for q,(x_,f_) in enumerate((('Orelha!',.1),('Sovaco!',.38),('Dedinhos!',.72)))]
  elif n=='door':
    M=two(F,t,e,room,None,dict(g=('scared',va,1e9),open=.4,yaw=-14),dict(yaw=-30,open=.5));lab(F,1230,150,'DING DONG!',170,u-.1,'#ffd23d','#b52c63',3*sin(t*24)*(u<1.2),14,'#6f1539')
  elif n=='closet':
    fa='fall' in k;M=cam(-3.0,2.2,1.05*(1+.03*p),9*(fa and u<1.6),t);bg(F,M,'quarto',t);X=-5.2*.77
    if not fa:lab(F,620,140,'Armário...',110,v-1.5,'#ffd23d','#7c36d6',-2,10,'#45208a');[draw(F,s.HEART if 0 else ep.STAR,T(*(P3(M,X+.8*cos(q*2.1),3.9+.3*sin(t*3+q))))@Sc(.0001)@T(-128,-132)) for q in range(1)];EDU(F,M,t,-1.2,yaw=-26,g=('scared',va+1.2,1e9),sad=1,open=.3,gx=-.38)
    else:
      q4=lambda pts,c:cv2.fillPoly(F,[np.array([P3(M,x,z) for x,z in pts]).astype(np.int32)],c,cv2.LINE_AA)
      if u>.12:
        q4([(-5.12,4.08),(-3.09,4.08),(-3.09,.6),(-5.12,.6)],(70,28,52));q4([(-5.12,2.3),(-3.09,2.3),(-3.09,2.2),(-5.12,2.2)],(120,60,95))
        q4([(-5.12,4.08),(-5.75,4.3),(-5.75,.35),(-5.12,.6)],(225,110,160));q4([(-3.09,4.08),(-2.45,4.3),(-2.45,.35),(-3.09,.6)],(225,110,160))
      g_=np.random.RandomState(4)
      for q in range(90):
        z=u-.05-q*.016;x0=X+g_.uniform(-.8,.8);vx=g_.uniform(-.6,2.6);r_=g_.uniform(-300,300);fl=g_.uniform(-.5,.3)
        if z>0:y=3.4+g_.uniform(-1,1)*.8+2.2*z-7.5*z*z;xx=x0+vx*min(z,1.0);y=max(y,fl+.012*q);obj(F,M,['sock','sock','ball','sock','car','sock'][q%6],xx,y,.62,r_*min(z,.9),anc=.5)
      EDU(F,M,t,-.4,yaw=-20,g=('scared',e['s'],1e9),sad=1,open=.8);lab(F,690,150,'CABRUUUM!',150,u-.1,'#ffd23d','#a3281c',-4,14,'#6e1a12')
  elif n=='card':old(F,e,t)
  elif n=='song':song(F,e,t,u)
  elif n=='credits':
    old(F,e,t)
PUFF=Spr(blob(lambda c:(c.arc(64,64,54,0,7),c.set_source_rgba(1,1,1,.96),c.fill())))
# ------- show
JS={}
STG={'A':('palco','under','beach'),'B':('palco','cove','under')}
def song(F,e,t,u):
  nm='A' if e['sc']=='m1' else 'B'
  if nm not in JS:JS[nm]=mj(nm)
  J=JS[nm];bt=60/J['bpm'];b=u/bt;sec='cho' if 4<=b<36 or 84<=b<148 else 'rap' if 36<=b<68 else 'pre' if 68<=b<84 else 'in';bn=abs(sin(math.pi*b));who='E'
  for st,tx,be,w in J['L']:
    if st<=b and w in 'EC':who=w
  C4=math.floor(b/8);sw=lambda t:sin(math.pi*(t-e['s'])/bt);be_=lambda t:abs(sin(math.pi*(t-e['s'])/bt));vm=env_s(nm,u);mo=(.35+.65*abs(sin(b*math.pi*2+.6)))
  sE=mo if sec=='cho' else vm if who=='E' and sec!='in' else .15;sC=mo if sec=='cho' else vm if who=='C' and sec!='in' else .2
  f8=b%8;up=be_(t);R0=dict(hL=(-215,-845),hR=(215,-845),gL='f',gR='f');k2=int(b)%2
  if sec=='rap':ps=dict(hL=(-315,-1130+60*sw(t)),hR=(320,-1130-60*sw(t)),gL='o',gR='o')
  elif EP==2 and nm=='A' and f8<4 and sec=='cho':ps=dict(hL=(-185,-820),hR=(200+22*sin(2*math.pi*b),-1190),gL='f',gR='f')
  elif EP==2 and nm=='B' and f8<4 and sec=='cho':ps=dict(hL=(-185,-820),hR=(270,-1060+20*sw(t)),gL='f',gR='f')
  elif EP==4 and nm=='A' and sec=='cho' and 4<=f8:ps=dict(hL=(-150-150*up,-1000-520*up),hR=(150+150*up,-1000-520*up),gL='o',gR='o')
  elif f8<4:ps=dict(hL=(-320,-1330-170*sw(t)),hR=(320,-1330+170*sw(t)),gL='o',gR='o')
  elif f8<6:ps=dict(hL=(-320,-1520),hR=(330,-1520),gL='o',gR='o')
  else:ps=dict(hL=(-185,-820),hR=(340,-1330),gL='f',gR='o') if k2 else dict(hL=(-340,-1330),hR=(185,-820),gL='o',gR='f')
  dE=dict(pose=lambda t:ps,open=sE,lean=5*sw(t),head=lambda t:(0,0,8*sw(t)),legs=(5*sw(t),5*sw(t)),sq=.97+.05*up);dC=dict(aL=-10+26*sw(t),aR=22+26*sw(t),rot=6*sw(t),open=sC,hop=lambda t:.22*be_(t)*(sec=='cho'))
  jp=(.55*up if EP==4 and nm=='A' and 8<=(b-4)%32<16 else .12*up)*(sec=='cho');ROOM[0]='palco'
  P_=J['L']
  if sec=='rap':
    if who=='E':
      if nm=='A' and EP==2:M=cam(-1.5,2.75,1.5+.03*bn);bg(F,M,'palco',t);EDU(F,M,t,-1.5,**dE)
      else:rm='beach' if nm=='A' else 'cove';ROOM[0]=rm;M=cam(-1.75,2.55,1.3+.03*bn);bg(F,M,rm,t,1);EDU(F,M,t,-1.75,**dE)
    else:
      ep.ubg(F,t);put(F,I3,'puffer',470,480+30*sin(t*2),(300+40*bn),8*sw(t),anc=.5)
      for q in range(5):x=(t*(150+30*q)+q*430)%2400-240;put(F,I3,f'fish{q%3}',x,200+q*150+25*sin(t*2+q),130,4*sin(t*3+q),anc=.5)
      X2.rig.cacao(F,I3,1150,930-24*bn,.82,rot=6*sw(t),m=int(round(5*sC)),aL=dC['aL'],aR=dC['aR'],clip=False)
  else:
    cut=C4%4 if sec=='cho' else 0;z=[.95,1.25,.78,1.06][cut] if sec!='pre' else .98+.22*(b-68)/16;M=cam(0,[2.25,2.6,2.05,2.3][cut],z+.02*bn,4*(sec=='pre' and b>80),t);bg(F,M,'palco',t)
    o=np.zeros((H//4,W//4,3),np.uint8)
    for q in range(8):
      a_=.55*sin(t*1.1+q*.9)+(q-3.5)*.16;x0=(120+q*240)/4;cl=[(216,79,255),(255,232,64),(77,225,255),(255,108,166)][(q+int(b/4))%4];L_=420;cv2.fillPoly(o,[np.array([(x0-4,-5),(x0+4,-5),(x0+L_*sin(a_)+38,L_*cos(a_)),(x0+L_*sin(a_)-38,L_*cos(a_))],np.int32)],tuple(int(c*(.30+.25*bn)) for c in cl),cv2.LINE_AA)
    F[:]=cv2.add(F,cv2.resize(cv2.GaussianBlur(o,(0,0),3),(W,H)));xE,xC=-1.6,1.55
    if EP>2:
      it={'3A':['balao','balao2','balao3'],'3B':['bolo','balao','fatia'],'4A':['maca','banana','melancia'],'4B':['medalha','copo','abacaxi']}.get(f'{EP}{nm}') or JS_[EP]['musicas'][nm]['enfeites']
      for q,x in enumerate((-4.4,4.35)):obj(F,M,it[(q+int(b/8))%3],x,2.6+.35*be_(t+q*.2),1.5,10*sw(t+q),anc=.5)
    EDU(F,M,t,xE,z0=jp,**dE);CAC(F,M,t,xC,**dC)
    if EP==2 and nm=='A' and sec=='cho' and f8<4:x,y=P3(M,xE+.27+.10*sin(2*math.pi*b),2.92+jp);put(F,I3,'brush',x,y,100*M[0,0],176,anc=.5)
    if EP==2 and nm=='B' and sec=='cho' and f8<4:x,y=P3(M,xE+.72,2.45+jp);put(F,I3,'broom',x,y,560*M[0,0],10*sw(t),anc=.42)
  if sec=='cho':
    for q in range(16):z=(t*.8+q/16)%1;draw(F,ep.HRT if q%2 else SPK,T(960+950*sin(q*2.4),1000-1000*z)@Ro(14*sin(t*3+q))@Sc(.42+.2*(q%3))@T(-64,-64),(1-z)*.85)
    fl=max(0,1-((b-4)%8)*2)
    if fl>0:F[:]=cv2.addWeighted(F,1-.4*fl,np.full_like(F,255),.4*fl,0)
  for q in range(8):draw(F,ep.NOTE[q%2],T(150+q*235,800-560*((t*.35+q*.37)%1))@Ro(14*sin(t*3+q))@Sc(.55)@T(-64,-64),.8*(1-((t*.35+q*.37)%1)))
  if sec!='rap':
    for q in range(13):sx=q*160-10;put(F,I3,'stick',sx+34*sin(math.pi*b+q*.3),1130-26*bn,185,16*sin(math.pi*b+q*.2),anc=1.)
  if b<4:lab(F,1240,190,{'2A':'Escova, escova!','2B':'Vapt! Vupt!','3A':'Palavra mágica!','3B':'Vem brincar!','4A':'Mexe, mexe!','4B':'Eu consigo!'}.get(f'{EP}{nm}') or JS_[EP]['musicas'][nm]['nome'],150,u-.15,'#fff2a0','#c21f8a',-3,18,'#5a0f4a')
  cur=[l for l in P_ if l[3]!='G' and l[0]<=b+.05];cur=cur[-1] if cur else None
  if cur and b-cur[0]<8.05:lyric(F,cur[1],b-cur[0],cur[2],{'K':0,'E':1,'C':2}[cur[3]])
  gg=[l for l in P_ if l[3]=='G' and l[0]<=b<l[0]+2.4]
  if gg:lab(F,1390,170,gg[-1][1],120,(b-gg[-1][0])*bt,'#ffffff','#c21f8a',-3,12,'#5a0f4a')
def env_s(nm,u):
  e_=env(f'{AD}m{nm}_v.wav');i=int(u*FPS);v=e_[min(max(0,i),len(e_)-1)];return 0 if v<.10 else min(1,.1+v)
def lyric(F,tx,b,be,c):
  wd=tx.split();n=[ep.sylls(q) for q in wd];tot=sum(n);st=np.cumsum([0]+list(be)) if be else None;sz=96 if len(tx)<34 else 78;ol=['#c21f8a','#a3441c','#17589c'][c];sp=[s.text(q,sz,'#ffffff','#ffffff','#2a1158',.24) for q in wd];ht=[s.text(q,sz,'#fff2a0','#ffd23d',ol,.24) for q in wd];g=sz*.30-2*int(sz*.4);tw=sum(q.w for q in sp)+g*(len(wd)-1);x=960-tw/2;ac=0
  for i in range(len(wd)):
    a=(st[min(len(be),int(round(ac/tot*len(be))))] if be else 6.0*ac/tot);ac+=n[i];on=a<=b+.1;j=max(0,1-abs(b-a-.15)/.35);s.tdraw(F,(ht if on else sp)[i],x+sp[i].w/2,858-16*j,1+.15*j);x+=sp[i].w+g
END=0
NEW=None
from planos import make
new=make(globals())
def caixa(F,e,t):   # acao 'e ... caixa': o Edu dentro da caixa de papelao
  k=e['act'].split()
  if k[0]=='e' and 'caixa' in k:put(F,I3,'caixa',865,905+7*sin(t*22),440,1.6*sin(t*17),1,.5)
  if k[0]=='e' and 'ronco' in k:   # acao 'e ... ronco': ronco misterioso depois da fala
    u=t-e['b']-.2
    if u>0:lab(F,1470+9*sin(t*34),300,'ROOONC!',150,u,'#ffd23d','#5b2aa8',5+2*sin(t*20),13,'#35156e')
def frame(t,raw=False):
  F=np.zeros((H,W,3),np.uint8);j=next((q for q,e in enumerate(EV) if e['s']<=t<e['e']),len(EV)-1);e=EV[j];shot(F,e,t);caixa(F,e,t);F=cv2.multiply(F,s.VIG,scale=1/255.) if e['act']!='credits' else F
  if raw:return F
  d_=sum(1 for q in EV[:j] if q['act'].startswith('card'))
  if e['act'].split()[0] not in('song','credits','title','card') and j>11:draw(F,ep.STAR,T(92,86)@Sc(.42)@T(-128,-132));s.tdraw(F,s.text(f'{d_}/10',54,'#ffffff','#ffffff','#5a2410',.22),190,90)
  for q in(j,j+1):
    if 0<q<len(EV) and (EV[q]['sc']!=EV[q-1]['sc'] and EV[q]['sc']!='cred' or EV[q]['act'].startswith('card') or EV[q-1]['act'].startswith('card')):
      d=(t-EV[q]['s'])/.40
      if -1<d<1:wave(F,d*.98)
  return F
ep.frame2=frame
def rend(i,o,out):
  tmp=out.replace('.mp4','.tmp.mp4');pp=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','1',tmp],stdin=subprocess.PIPE)
  for n in range(i,o):pp.stdin.write(cv2.cvtColor(frame((n+.01)/FPS),cv2.COLOR_BGR2RGB).tobytes())
  pp.stdin.close()
  if pp.wait()==0:os.rename(tmp,out)
if __name__=='__main__':
  END=build();O=f'/home/claude/ser/out/{EP}_';ep.FPS=FPS;ep.EV=EV
  if sys.argv[2]=='ev':assert not MISS,MISS;json.dump([END,EV],open(O+'ev.json','w'))
  elif sys.argv[2]=='tl':
    p=None
    for e in EV:
      if e['sc']!=p:print(e['sc'],round(e['s'],1),end=' | ');p=e['sc']
    print(END)
  elif sys.argv[2]=='t':
    import time,traceback;ims=[];z=time.time()
    for q in sys.argv[4:]:
      n,d=q.split('+');e=next(z_ for z_ in EV if z_['i']==int(n));t=(e['a'] or e['s'])+float(d);t=round(t*15)/15+.001
      try:im=frame(t)
      except Exception:traceback.print_exc();im=np.zeros((H,W,3),np.uint8)
      ims.append(cv2.resize(im,(640,360),interpolation=cv2.INTER_AREA));cv2.putText(ims[-1],q,(6,350),0,.5,(255,255,255),1)
    print((time.time()-z)/len(ims),'s')
    while len(ims)%3:ims.append(ims[0]*0)
    cv2.imwrite(O+sys.argv[3]+'.jpg',np.vstack([np.hstack(ims[q:q+3]) for q in range(0,len(ims),3)]))
  else:
    seg=[];assert not [q for q in MISS if q[0]!='m'],MISS
    for e in EV:
      if not seg or e['e']-seg[-1][0]>24 or e['w']=='M' or seg[-1][2]:seg.append([e['s'],e['e'],e['w']=='M'])
      else:seg[-1][1]=e['e']
    json.dump(seg,open(O+'seg.json','w'))
    for n,(a,b,_) in enumerate(seg):
      out=f'{O}s{n:03d}.mp4'
      if _ and not os.path.exists(AD+('mA' if a<300 else 'mB')+'_v.wav'):continue
      try:fd=os.open(out+'.lock',os.O_CREAT|os.O_EXCL);os.close(fd)
      except FileExistsError:continue
      rend(round(a*FPS),round(b*FPS),out);print(n,flush=True)

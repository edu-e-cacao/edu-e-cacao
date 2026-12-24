import sys,os,subprocess,math
import scene as s
from scene import *
import tl
R3=R
_pr={}
def pr(n):
  if n not in _pr:
    i=rd(R3+n+'.png');a=i[...,3]>25;ys=np.nonzero(a.any(1))[0];xs=np.nonzero(a.any(0))[0];_pr[n]=Spr(i[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1])
  return _pr[n]
def put(F,M,n,x,y,h_,rot=0,al=1,anc=1.,fx=1,sq=1):
  p=pr(n);k=h_/p.h;draw(F,p,M@T(x,y)@Ro(rot)@S(k*fx/sq,k*sq)@T(-p.w/2,-p.h*anc),al)
I3=np.eye(3)
# ---------- cenarios
ST={}
def mips(a):o=[a];o.append(cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA));o.append(cv2.resize(o[1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA));return o
def plate(n):
  if not ST:ST['beach']=(s.PL,s.SM,s.YS,s.SK,s.GL)
  if n not in ST:
    b=rd(R3+'cove.png').astype(np.float32);b[...,:3]*=b[...,3:]/255;m=cv2.GaussianBlur(cv2.medianBlur(((cv2.imread(R3+'seamask_cove.png',0)>250)*255).astype(np.uint8),5),(0,0),1);q=m>120
    Y=np.array([np.max(np.nonzero(q[1250:1600,x])[0],initial=0)+1250 for x in range(0,2880,12)],float);md=np.median(Y[70:190]);Y=np.where(np.abs(Y-md)>60,md,Y);Y=gaussian_filter1d(median_filter(Y,25),2)
    y=np.linspace(0,1,1300);c=[(0,'#2f86e6'),(.35,'#5fb2f6'),(.65,'#a5dcff'),(.83,'#e2f6ff'),(1,'#f2fbff')];sk=np.stack([np.interp(y,[a[0] for a in c],[hx(a[1])[k]*255 for a in c]) for k in(2,1,0)],1)[:,None].repeat(2880,1).astype(np.uint8)
    g=np.random.RandomState(8);GLc=[(p:=g.rand(),g.uniform(600,2500),1070+p*330,g.uniform(1.5,4),g.uniform(0,7)) for _ in range(60)]
    ST[n]=(mips(np.clip(b,0,255).astype(np.uint8)),mips(m),Y,mips(sk),GLc)
  s.PL,s.SM,s.YS,s.SK,s.GL=ST[n];global MND;MND=MNC if n=='cove' else s.MND
UN=[None]
MNC=Spr(np.dstack([np.clip(s._m[...,:3]*np.array([1.28,1.27,1.03]),0,255),s._m[...,3]]))
def ubg(F,t,z=1.,blur=0):
  if UN[0] is None:UN[0]=cv2.imread(R3+'under.png')[...,:3]
  im=UN[0];H,W=s.H,s.W;k=max(W/2100,H/1200)*z;w,h_=W//2,H//2
  X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h_,dtype=np.float32));x=(X*2-W/2)/k+1100+30*sin(t*.3);y=(Y*2-H/2)/k+620
  x+=4*np.sin(y/60+t*1.7);y+=3*np.sin(x/80+t*1.3);D=cv2.remap(im,x.astype(np.float32),y.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
  ra=np.zeros((h_,w),np.uint8)
  for i in range(6):
    a=w*(.05+.18*i)+40*sin(t*.5+i*1.7);b=w*(.02+.035*(i%3));cv2.fillPoly(ra,[np.array([(a,-5),(a+b,-5),(a+b*3-h_*.25,h_),(a-h_*.32,h_)],np.int32)],int(38+22*sin(t*.9+i*2)))
  ra=cv2.resize(cv2.GaussianBlur(cv2.resize(ra,(w//4,h_//4)),(0,0),4),(w,h_));ra=(ra*np.linspace(1,.1,h_)[:,None]).astype(np.uint8);D=cv2.add(D,cv2.merge([ra,ra,cv2.convertScaleAbs(ra,alpha=.7)]))
  F[:]=cv2.resize(D,(W,H),interpolation=cv2.INTER_LINEAR)
  g=np.random.RandomState(4)
  for i in range(16):
    sp=g.uniform(60,150);x=g.uniform(0,W);y=(H+100-(t*sp+g.uniform(0,2000))%(H+200));z_=g.uniform(.1,.4);draw(F,BUB,T(x+20*sin(t*2+i),y)@S(z_)@T(-64,-64),.7)
def _hr(c):
  c.move_to(64,112);c.curve_to(10,70,4,24,38,16);c.curve_to(54,14,62,26,64,36);c.curve_to(66,26,74,14,90,16);c.curve_to(124,24,118,70,64,112);c.close_path()
  g=C.RadialGradient(48,40,4,64,60,66);g.add_color_stop_rgba(0,*hx('#ffb0b8'));g.add_color_stop_rgba(.5,*hx('#ff5a6a'));g.add_color_stop_rgba(1,*hx('#d42f4a'));c.set_source(g);c.fill()
HRT=Spr(blob(_hr))
def _st(c):
  for i in range(10):
    a=i*math.pi/5-math.pi/2;r=112 if i%2==0 else 62;(c.move_to if i==0 else c.line_to)(128+r*math.cos(a),132+r*math.sin(a))
  c.close_path();c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(26);c.set_source_rgba(*hx('#d9711c'));c.stroke_preserve();g=C.LinearGradient(0,20,0,240);g.add_color_stop_rgba(0,*hx('#fff2a0'));g.add_color_stop_rgba(1,*hx('#ffb52e'));c.set_source(g);c.fill_preserve();c.set_line_width(10);c.set_source_rgba(*hx('#ffd65c'));c.stroke()
STAR=Spr(blob(_st,256,256))
def _cl(c):
  for x,y,r in((130,130,80),(230,95,85),(340,120,85),(410,165,65),(100,190,65),(200,210,75),(310,215,80)):c.arc(x,y,r,0,7);c.set_source_rgba(1,1,1,1);c.fill()
def think_b(F,x,y,n,t,q,h_=170):
  k=ob(q/.35)
  if k<=.02:return
  if 'CLB' not in _pr:_pr['CLB']=Spr(blob(_cl,500,310))
  for i,(dx,dy,r) in enumerate(((-250,190,.22),(-205,140,.34))):draw(F,PUFW,T(x+dx*k,y+dy)@S(r*k)@T(-64,-64))
  draw(F,_pr['CLB'],T(x,y)@S(k*(1+.015*sin(t*3)))@T(-255,-155))
  N=n if isinstance(n,list) else [n]
  for i,q_ in enumerate(N):put(F,I3,q_,x+(i-(len(N)-1)/2)*125*k-5,y+h_*.5*k,h_*k*(1 if len(N)==1 else .85),4*sin(t*4+i))
PUFW=Spr(blob(lambda c:(c.arc(64,64,56,0,7),c.set_source_rgba(1,1,1,1),c.fill())))
CF=['#ff5a50','#ffd23d','#41b6e6','#7bd36a','#ff8fb4','#a45cff'];_cf=[Spr(blob(lambda c,k=k:(c.rectangle(4,4,40,24),c.set_source_rgba(*hx(k)),c.fill()),48,32)) for k in CF]
def confetti(F,u,n=70,seed=1):
  g=np.random.RandomState(seed);W,H=s.W,s.H
  for i in range(n):
    x=g.uniform(0,W);v=g.uniform(240,520);y=-60-g.uniform(0,700)+v*u*1.6
    if -40<y<H+40:draw(F,_cf[i%6],T(x+40*sin(u*3+i),y)@Ro(u*200*g.uniform(-1,1)+i*40)@S(.8,.8*abs(sin(u*5+i))+.05)@T(-24,-16))
def hearts(F,x,y,t,n=6,sp=1.,w=140):
  for i in range(n):
    q=(t*.55*sp+i/n)%1;draw(F,HRT,T(x+w*sin(i*2.3+q*2),y-330*q)@Ro(10*sin(t*3+i))@S((.35+.25*(i%3)/2)*min(1,q*6))@T(-64,-64),1-q**2)
# ---------- Pedrinho
@lru_cache(None)
def pedspr(up,mood,m,bl):
  im=rd(R3+('ped_up' if up else 'ped_down')+'.png').astype(np.float32);sf_,c=surf(im.shape[1],im.shape[0])
  if bl:im=lids(im,[(420,330,58,66),(580,330,58,66)],np.median(im[395:410,380:420,:3].reshape(-1,3),0),bl,9,'#3a2218');
  if mood=='sad':mouth(c,(462,440),(538,440),-15,m/6*46)
  else:mouth(c,(446,424),(554,424),20,m/6*50)
  c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(15);c.set_source_rgba(*hx('#3a2218'))
  for sx in(-1,1):
    if mood=='sad':c.move_to(500+sx*48,246);c.curve_to(500+sx*70,240,500+sx*100,250,500+sx*122,266)
    else:c.move_to(500+sx*46,250);c.curve_to(500+sx*68,232,500+sx*98,232,500+sx*122,248)
    c.stroke()
  return Spr(over(im,arr(sf_)),.3)
def ped(F,M,t,x,y,k=.62,mood='happy',up=0,bl='',cry=0):
  m=int(round(talk('P',t)[0]));shadow(F,M,x+10,y-6,150*k/.62,30)
  if not bl and (t+.7)%3.3<.13:bl='blink'
  j=0 if not cry else 6*sin(t*24);b=1+.012*sin(t*3.1);A=M@T(x+j,y)@Ro((1.2+m*.5)*sin(t*4))@S(k*(2-b),k*b)@T(-500,-1012);draw(F,pedspr(up,mood,m,bl),A)
  if cry:
    for sx in(-1,1):
      for i in range(4):q=(t*1.6+i/4)%1;draw(F,DROP,A@T(500+sx*(105+60*q),370+170*q*q)@S(.32*(1-.4*q))@T(-64,-64),.95)
# ---------- gestos
GE=[((-215,-845,'f'),(330,-1190,'o')),((-330,-1190,'o'),(225,-850,'f')),((-315,-1130,'o'),(320,-1130,'o')),((-215,-845,'f'),(300,-1330,'o'))]
def ge(t,a,b,seed):
  L_,R_=GE[seed%4];q=K(t,(a,0),(a+.3,1),(b-.25,1),(b+.05,0));o=16*sin(t*5.2)
  mix=lambda r,g_:(r[0]+(g_[0]-r[0])*q,r[1]+(g_[1]-r[1])*q+(o*q if g_[2]=='o' else 0))
  return dict(hL=mix((-215,-845),L_),hR=mix((215,-845),R_),gL=L_[2] if q>.1 else 'f',gR=R_[2] if q>.1 else 'f')
def cg(t,a,b,seed):
  q=K(t,(a,0),(a+.3,1),(b-.25,1),(b+.1,0));x=[(-5,RR),(RL,30),(-12,40),(RL,10)][seed%4];return dict(aL=RL+(x[0]-RL)*q+5*sin(t*4),aR=RR+(x[1]-RR)*q+5*sin(t*4+1))
def at(x,y,k):return T(x,y)@S(k/s.CS)@T(-s.CX,-s.CY)
def ea(x,y,k):return T(x,y)@S(k/s.ES)@T(-s.EX,-s.EY)
def duo(F,t,e,hd=0,ck={},ek={},blur=3,gz=True):
  """os dois em primeiro plano, centro livre"""
  bg(F,cam(1500,1330,1.05),t,blur);i=e['i'];E_(F,ea(330,1905,.86),t,**{**dict(hd=hd,hrot=5+2*sin(t*2)),**(ge(t,e['a'],e['b'],3) if e['w']=='E' and e['a'] else {}),**ek})
  C_(F,at(1610,1150,.86),t,**{**dict(aL=-8+6*sin(t*3),clip=True),**ck})
def coins_in(F,A,n):
  g=np.random.RandomState(6)
  for i in range(n):
    r=i//5;x=(i%5-2)*62+g.uniform(-10,10)+(r%2)*22;p=pr('coin');draw(F,p,A@T(x,-52-r*50)@Ro(g.uniform(-25,25))@S(118/p.h*1,118/p.h*.62)@T(-p.w/2,-p.h/2))
def jar(F,x,y,h_,k,n=0,t=0,wob=0):
  p=pr(f'jar{k}');A=T(x,y)@Ro(wob)@S(h_/640);coins_in(F,A,n);draw(F,p,A@S(640/p.h)@T(-p.w/2,-p.h))
def jars3(F,M,x,y,h_,t,n=(0,0,0),dx=1.):
  for k in range(3):
    A=M@T(x+(k-1)*h_*.86*dx,y)@Ro(2.5*sin(t*4+k)*(dx>1))@S(h_/640);shadow(F,M,x+(k-1)*h_*.86*dx,y-3,h_*.42,h_*.08);coins_in(F,A,n[k]);p=pr(f'jar{k}');draw(F,p,A@S(640/p.h)@T(-p.w/2,-p.h))
def castle_(F,M,x,y,k,wob=0):shadow(F,M,x+20,y-8,540*k,80*k,.5);draw(F,castle,M@T(x,y)@Ro(wob)@S(k)@T(-450,-800))
def rubble(F,M,x,y,t):
  for dx,dy,k in((-90,0,.42),(80,8,.48),(0,18,.6)):draw(F,MND,M@T(x+dx,y+dy)@S(k,k*.7)@T(-340,-280))
  draw(F,castle,M@T(x+70,y-20)@Ro(74)@S(.24)@T(-450,-500));put(F,M,'bucket',x-190,y,110,-70)
def lab(F,x,y,tx,sz,q,c2='#ffe58a',ol='#1d3a6e',r=0,ext=0,exc='#142a52'):tdraw(F,s.text(tx,sz,'#ffffff',c2,ol,.22,ext,exc),x,y,ob(q/.35),r)
def wave(F,q):
  """onda que cobre o corte: q de -1 a 1"""
  W,H=s.W,s.H;off=q*(W+700);ys=np.linspace(-20,H+20,30)
  for d,c in((0,(214,150,40)),(70,(235,195,90)),(130,(255,250,244)),(165,(226,172,50))):
    a=off-W/2-d*0+d-350+45*np.sin(ys/90+q*9+d);b=off+W/2+350-d+45*np.sin(ys/80+q*8+d);x0=a+W/2;x1=b+W/2
    P_=np.concatenate([np.stack([x0,ys],1),np.stack([x1,ys],1)[::-1]]);cv2.fillPoly(F,[(P_*8).astype(np.int32)],c,cv2.LINE_AA,3)
def rday(t):return t
# ---------- interprete de planos
def cc2(t,p=0,z=1):return cam(s.CX-20,1112,1.27*z*(1+.05*p))
def shot(F,e,t):
  a=e['act'];k=a.split();u=t-e['s'];du=e['e']-e['s'];p=u/du;i=e['i'];w=e['w'];sc=e['sc'];va,vb=e['a'] or e['s'],e['b'] or e['e'];sp=va<=t<vb;v=t-va;H,W=s.H,s.W
  plate('cove' if sc in('l2','l3','l4','l5','l6','l7','l8','m1') else 'beach');n=k[0]
  Eg=(ge(t,va,vb,i) if w=='E' else {});Cg=(cg(t,va,vb,i) if w=='C' else {})
  if n=='two':
    M=s.two(e['s'],e['e'],t,dz=.04 if i%2 else .02);bg(F,M,t);hp='happy' in k or 'laugh' in k;hd=5 if 'worried' in k else 0
    ck=dict(Cg);ek=dict(Eg)
    if hp:
      j=abs(sin(t*6));ck.update(aL=10*sin(t*8),aR=12+10*sin(t*8+1),dy=-16*j)
      if w!='E' or 'laugh' in k:ek=dict(hL=(-320,-1480+30*sin(t*11)),hR=(330,-1480-30*sin(t*11)),gL='o',gR='o')
      if 'laugh' in k:ek.update(bl='happy');ck.update(bl='happy');ck['m']=max(2,int(3+3*sin(t*15)))
    C_(F,M,t,**ck);cx=(s.EX+s.CX)/2+40
    if 'chest' in k:shadow(F,M,cx+10,1975,230,36);put(F,M,'chest',cx,1985,270,1.5*sin(t*14)*(u<.5))
    if 'jars' in k:put(F,M,'chest_open',cx,1880,390);jars3(F,M,cx+20,1992,200*ob(u/.4)+1,t)
    if 'bike' in k:x=K(u,(.1,3000),(1.1,cx+20));put(F,M,'bike',x,1995,300,-3*sin(t*9)*(u<1.2),fx=-1)
    E_(F,M,t,hd=hd,**{**dict(hrot=3+2*sin(t*2)),**ek})
    if 'hearts' in k:
      for x,y in((s.EX,1150),(s.CX,900)):q=M@np.array([x,y,1]);hearts(F,q[0],q[1],t)
    if sc=='l2' and i==0 and u<2.6:lab(F,560,120,'No dia seguinte...',92,u-.55,'#d9f6ff','#1479b8',-2,8,'#0c4f7d')
  elif n=='e':
    M=ce(t,p,1+.05*(i%3));bg(F,M,t,3);hd=5 if 'sad' in k else 3 if 'wow' in k else 0;ek=dict(Eg)
    if 'think' in k:ek=dict(hR=(150,-1290),hL=(-215,-845),gR='f',hrot=7)
    if 'wow' in k:ek=dict(hL=(-300,-1330),hR=(310,-1330),gL='o',gR='o',bl='')
    if 'breathe' in k:
      q=K(v,(0,0),(1.0,1),(1.5,1),(2.4,0));ek=dict(sq=1+.035*q,hL=(-300,-1000-330*q),hR=(300,-1000-330*q),gL='o',gR='o',bl='happy' if v<2.6 else '')
    E_(F,M,t,hd=hd,**ek)
    if 'coins' in k:
      for q in range(3):put(F,M,'coin',s.EX+210+q*110,1290+16*sin(t*4+q),92,8*sin(t*3+q),anc=.5)
    if 'lens' in k:think_b(F,1520,330,'camera',t,v-2.2,190)
    if 'hearts' in k:hearts(F,1010,560,t,8,1.2,330)
    if 'math' in k:lab(F,1480,330,'4 x 7',150,v-.1,'#ffd23d','#a3281c',-4,10,'#6e1a12');lab(F,1480,520,'= 28!',170,v-1.75,'#9dff8a','#1b6b3a',3,10,'#0f4626')
    if sc=='l7' and 'think' in k:lab(F,1480,330,'?',260,v,'#ffd23d','#a3281c',8)
  elif n=='c':
    M=cc2(t,p,.97+.05*(i%2));bg(F,M,t,2.4);ck=dict(Cg)
    if 'point' in k:ck=dict(aR=K(v,(.1,RR),(.5,42))+4*sin(t*7),aL=RL)
    if 'breathe' in k:q=K(v,(2.4,0),(3.4,1),(4.0,1),(5.0,0));ck=dict(sq=1+.05*q,aL=RL+50*q,aR=RR-80*q)
    C_(F,M,t,**ck)
    if 'snack' in k:think_b(F,1530,300,'snack',t,v-.3,200)
  elif n in('ped','edped'):
    px,py=(2140,1985) if n=='ped' else (1660,1990);md='sad' if 'sad' in k or 'cry' in k else 'happy'
    if n=='ped':
      M=cam(px-70,1660,1.28*(1+.05*p));bg(F,M,t,1.6)
      if 'broken' in k:rubble(F,M,px-330,py+30,t)
      ped(F,M,t,px,py-abs(sin(t*7))*26*(md=='happy'),.66,md,up=int(md=='happy' or 'wish' in k),cry='cry' in k)
      if 'bucket' in k:put(F,M,'bucket',px-255,py+10,210,4*sin(t*5))
      if 'wish' in k:
        for q,(nm,x,y,hh) in enumerate((('ice3',520,560,330),('bucket',300,860,240),('kite',1560,520,360))):
          z=ob((v-[.6,2.1,3.0][q])/.35);z>.03 and put(F,I3,nm,x,y,hh*z,6*sin(t*4+q),anc=.6)
    else:
      M=cam(1410,1530,1.02*(1+.04*p));bg(F,M,t)
      if 'castle' in k:castle_(F,M,1985,2060,.80*ob(u/.5));confetti(F,u,60,5)
      if 'sorry' in k:rubble(F,M,2010,2050,t)
      ped(F,M,t,px,py-abs(sin(t*7))*24*('castle' in k or 'happy' in k),.55,'happy' if ('castle' in k or 'coin' in k or 'happy' in k) else 'sad',up=int('castle' in k or 'happy' in k))
      E_(F,M,t,x=1130,hd=0 if 'sorry' not in k else 5,**({**Eg,**dict(lean=4)} if 'coin' not in k else dict(hR=(K(v,(1.0,230),(1.7,360)),-1010),gR='o',hrot=6)))
      if 'coin' in k and v>.4:x=K(v,(1.0,1330),(1.9,1480));put(F,M,'coin',x,1500+8*sin(t*5),95,8*sin(t*4),anc=.5)
  elif n=='puffer':
    ubg(F,t);big='big' in k;g=K(u,(0,1.0 if big else .55),(1.4 if big else du,1.75 if big else 1.0));wob=1+.03*sin(t*(16 if big else 6))
    if not big:
      for q in range(7):
        z=(u-.7-q*.42)/.6;nm=['ice3','coin','bucket','coin','kite','ice1','coin'][q]
        if 0<z<1:sd=1 if q%2 else -1;put(F,I3,nm,960+sd*(900*(1-z)),610-170*sin(z*3.1),190*(1-z*.85),z*300*sd,anc=.5)
    if big and u>2.2:g*=K(u,(2.2,1),(2.5,1.12),(3.4,.5))
    put(F,I3,'puffer',960+(60*sin(u*18)*(u>2.4 and big)),620+22*sin(t*2),470*g*wob,5*sin(t*2.4)+(big and u>2.4)*40*sin(u*9),anc=.5,sq=1+.03*sin(t*9))
    if big:lab(F,960,115,'Síndrome do Baiacu!',120,u-.1,'#ffd23d','#c2451f',-2,12,'#7a2412')
    draw(F,pr('fish1'),T(300+60*t%300,330+20*sin(t*2))@S(.3)@T(-300,-200))
  elif n=='jar':
    j=int(k[1]);N=0
    if 'drop' in k:N=1 if v>K(0,(0,1.35)) else 0
    if 'count' in k:N=int(k[3])
    if 'has' in k:N=int(k[3])
    pop=ob(u/.4) if i in FIRSTJAR else 1;fall=None
    if 'count' in k or 'drop' in k:
      t0=va-.12 if 'count' in k else va+1.25;q=(t-t0)/.28
      if q<1:N-=1 if 'count' in k else 0;N=0 if 'drop' in k else N
      if 0<=q<1:fall=q
    hap=dict(bl='happy' if 'has' in k else '');duo(F,t,e,ck=dict(Cg,**hap) if w=='C' else hap,ek=(Eg if w=='E' and 'count' not in k else {}))
    wob=3*sin(t*22)*max(0,1-abs((t-va)-.3)/.3) if 'count' in k else 1.2*sin(t*2)
    draw(F,GLOW,T(960,640)@S(8+.4*sin(t*3))@T(-64,-64),.55,add=True);draw(F,SHD,T(960,985)@S(2.2,.3)@T(-128,-128),.4);jar(F,960,990,640*pop+1,j,N,t,wob)
    if fall is not None:put(F,I3,'coin',960,60+500*fall*fall,130,fall*200,anc=.5)
    nm=['Pote do Agora','Pote do Depois','Pote de Ajudar'][j]
    if 'count' in k or 'has' in k:lab(F,960,150,str(max(N,int(k[3]) if v>-.05 else N)),230,min(9,v+.12) if 'count' in k else 9,'#ffd23d','#c2451f',0,14,'#7a2412')
    elif 'drop' in k:lab(F,960,150,'1',230,v-1.3,'#ffd23d','#c2451f',0,14,'#7a2412')
    else:lab(F,960,170,nm,128,u-.3 if i in FIRSTJAR else 9,['#ffc2d6','#bfe9ff','#ffb3a8'][j],['#b52c63','#17689c','#b0271f'][j],-2,12,['#6f1539','#0c3d5e','#6e120c'][j])
  elif n=='choice':
    duo(F,t,e,ek=dict(hR=(150,-1290),hL=(-215,-845),gR='f',hrot=8) if 'pick' in k and v<.9 else {})
    for q,(nm,hh) in enumerate((('ice1',330),('bucket',300),('kite',370))):
      z=ob((u-.8-q*.35)/.35) if 'pick' not in k else 1;pk='pick' in k and v>.9;sel=q==0
      if pk:z=1+.25*ob((v-.9)/.4) if sel else max(0,1-(v-.9)*2.2)
      if z>.02:draw(F,GLOW,T(960+(q-1)*265*(1 if not(pk and sel) else 1-min(1,(v-.9)*2.5)),560)@S(5*z)@T(-64,-64),.5,add=True);put(F,I3,nm,960+(q-1)*265*(1 if not(pk and sel) else 1-min(1,(v-.9)*2.5)),560,hh*z,5*sin(t*3+q),anc=.5)
    lab(F,960,150,'Escolhe uma!',120,u-.3 if 'pick' not in k else 9,'#ffd23d','#c2451f',-2,12,'#7a2412')
    if 'pick' in k and v>1.0:confetti(F,v-1,50,3)
  elif n in('quest','steps'):
    duo(F,t,e,ck=Cg);IT=['Eu preciso?','Eu já tenho um?','Eu posso esperar?'] if n=='quest' else ['Contar o que fez','Dizer que sente muito','Ajudar a consertar'];fr=[.40,.56,.78] if n=='quest' else [.36,.56,.80]
    for q,x in enumerate(IT):
      z=v-(vb-va)*fr[q]
      if z>0:lab(F,960,250+q*225,f'{q+1}. {x}' if n=='steps' else x,78,z,['#ffd23d','#bfe9ff','#c9ffb0'][q],['#a3441c','#17689c','#1b6b3a'][q],[-2,1.5,-1][q],8,['#6e2a10','#0c3d5e','#0f4626'][q])
  elif n=='quiz':
    nm={'water':'bottle','hat':'hat','glasses':'glasses','snack':'snack'}[k[1]];an=k[2] if len(k)>2 else None
    duo(F,t,e,ck=Cg if an else dict(aL=-30),ek=Eg);z=1 if an else ob(u/.35);draw(F,GLOW,T(960,560)@S(8*z)@T(-64,-64),.6,add=True);put(F,I3,nm,960,560,{'bottle':470,'hat':300,'glasses':210,'snack':430}[nm]*z,4*sin(t*3),anc=.5)
    if an:lab(F,960,880,'Precisa!' if an=='yes' else 'É só vontade!',130,v-.05,'#c9ffb0' if an=='yes' else '#ffd9a0','#1b7a3a' if an=='yes' else '#b0451f',-3,12,'#0f4626' if an=='yes' else '#6e2410')
    else:lab(F,960,880,'Precisa ou é vontade?',88,u-.4,'#ffffff','#1d3a6e',0,8)
  elif n=='hour':
    duo(F,t,e,ck=Cg,hd=5);put(F,I3,'hour',960,560,640,6*sin(t*1.5),anc=.5)
    for q in range(26):z=(t*1.4+q/26)%1;draw(F,SND,T(960+8*sin(q*5),560+210*z)@S(.07)@T(-64,-64))
  elif n=='build':
    j=int(k[1]);M=cam(1480,1430,.84*(1+.03*p));bg(F,M,t);X=1490;Y=2010
    C_(F,M,t,**(Cg or dict(aL=0,aR=20)))
    if j==0:
      draw(F,MND,M@T(X,Y)@S(.55,.5)@T(-340,-280));put(F,M,'bucket',X+K(v,(0,190),(.6,150)),Y-210,190,K(v,(.5,0),(1.0,-105)));
      if v>.9:parts_(F,M,(v-.9)%.6,DROP,X+60,Y-210,18,120,int(v*3),1.2,.7,Y-60)
    if j==1:
      draw(F,MND,M@T(X,Y)@S(.55,.42)@T(-340,-280));b=abs(sin(v*6.5));put(F,M,'bucket',X,Y-40,230,0,sq=1-.10*b);v>0 and parts_(F,M,(v%.48),SND,X,Y-250,10,260,int(v/.48),1.6,.4,Y)
    if j==2:
      z=(v-1.75)/.45
      if z<0:put(F,M,'bucket',X,Y-10,230,180,anc=.5) if 0 else put(F,M,'bucket',X,Y-120-110*sin(min(1,max(0,v/1.7))*3.14),230,K(v,(.2,0),(1.2,180)),anc=.5)
      else:castle_(F,M,X,Y,.52*ob(z));confetti(F,v-1.75,70,2);draw(F,GLOW,M@T(X,Y-200)@S(8)@T(-64,-64),max(0,.8-z*.4),add=True)
    E_(F,M,t,x=1110,hd=0,**(dict(hR=(330,-900+40*sin(t*12)),gR='o',hL=(-250,-900),lean=7) if j<2 or v<1.75 else dict(hL=(-330,-1520),hR=(330,-1520),gL='o',gR='o',bl='happy')))
  elif n=='trash':
    j=int(k[1]);fnd='find' in k;M=cam(1560,1440,.83*(1+.03*p));bg(F,M,t);IT=[('bottle',880,2040,190,68),('can',1500,2010,125,-80),('bag',2020,2030,200,0)]
    C_(F,M,t,**(dict(Cg) or {}));put(F,M,'bin',1790,2060,330) if False else None
    bx=2350;shadow(F,M,bx+10,2050,140,28);put(F,M,'bin',bx,2060,330,2*sin(t*20)*0)
    for q,(nm,x,y,hh,r) in enumerate(IT):
      if q<j-1 or (j==3 and q<2):continue
      if q==j-1 and j>0:
        z=u/.85
        if z>=1:continue
        z=ss(z);put(F,M,nm,x+(bx-x)*z,y-40+(1760-y)*z-520*4*z*(1-z)*.5,hh*(1-.35*z),r+z*400,anc=.5);continue
      put(F,M,nm,x,y-hh*.35,hh,r+3*sin(t*3)*(nm=='bag'),anc=.5);
      if fnd and q==j and t>vb+.35:
        z=t-vb-.35;c_=M@np.array([x,y-hh*.35,1]);f_=1+.06*sin(t*12);cv2.circle(F,(int(c_[0]),int(c_[1])),int(145*ob(z/.3)*f_),(60,215,255),12,cv2.LINE_AA)
    E_(F,M,t,x=1190,hd=5 if j==0 and not fnd else 0,**({**Eg} if w=='E' else {}))
    if j==3:confetti(F,u-.8,60,4) if u>.8 else None
  elif n=='crab':
    M=cam(1500,1430,.84*(1+.04*p));bg(F,M,t);C_(F,M,t,aL=12*sin(t*8),aR=10+12*sin(t*8),bl='happy');E_(F,M,t,hd=0,**Eg);x=1560+170*sin(t*2.2);b=abs(sin(t*8.5));shadow(F,M,x,2050,130,26);put(F,M,'crab',x,2055-34*b,230,7*sin(t*8.5),sq=1-.07*(1-b))
    draw(F,GLOW,M@T(2300,900)@S(10)@T(-64,-64),.5,add=True)
  elif n=='under':
    ubg(F,t);C_(F,at(960,1010,.78),t,**{**Cg,'clip':False,'dy':18*sin(t*1.6)})if 0 else None
    for q in range(6):x=(t*(130+30*q)+q*430)%2400-240;d=q%2;x=W-x if d else x;put(F,I3,f'fish{q%3}',x,240+q*125+25*sin(t*2+q),120+18*(q%3),4*sin(t*3+q),anc=.5,fx=-1 if d else 1)
    cacao(F,I3,960,900+20*sin(t*1.6),.72,rot=4*sin(t*1.4),m=int(round(talk('C',t)[0])),aL=Cg['aL'],aR=Cg['aR'],clip=False)
  elif n=='vista':
    M=cam(K(p,(0,1200),(1,1640)),1130,.78);bg(F,M,t);C_(F,M,t,aL=10+5*sin(t*4),aR=5+5*sin(t*4));E_(F,M,t,hd=0,hrot=7)
  elif n=='broken':
    M=cam(1420,1590,1.08,9*max(0,1-abs(u-.55)/.25),t);bg(F,M,t);X=1560
    if u<.5:castle_(F,M,X,2050,.5,30*max(0,(u-.35)/.15))
    else:rubble(F,M,X,2040,t);parts_(F,M,u-.5,SND,X,1960,50,800,3,1.6,.9,2060)
    xx=K(u,(0,900),(.5,1250),(.9,1150));E_(F,M,t,x=xx,hd=3,lean=K(u,(.2,0),(.5,16),(.9,0)),hL=(-310,-1380+40*sin(t*20)*(u<1.4)),hR=(320,-1380-40*sin(t*18)*(u<1.4)),gL='o',gR='o',bl='')
    if .5<u<1.3:lab(F,1130,330,'CRASH!',150,u-.5,'#ffd23d','#a3281c',-7,10,'#6e1a12')
  elif n=='cam':
    M=ce(t,p,1.0);bg(F,M,t,3);E_(F,M,t,hd=0,hR=(270,-1210),hL=(-215,-845),gR='f',hrot=5);put(F,M,'camera',s.EX+175,1385,175*ob((v+.2)/.4)+1,5*sin(t*2),anc=.5)
    for q,(x,z) in enumerate((('sem notificação',.33),('sem internet',.50),('não vibra',.66))):v>(vb-va)*z and lab(F,1500,250+q*150,x,76,v-(vb-va)*z,'#ffe58a','#1d3a6e',(-2,1,-1)[q],6)
  elif n=='five':
    z=t-vb-.05;M=cam((s.EX+s.CX)/2+20,1400,.95*(1+.10*ss((z+.3)/.5)),10*max(0,1-abs(z-.1)/.2),t);bg(F,M,t);q=K(z,(-.9,0),(0,1),(.6,1),(1.0,.4));X=s.EX+K(z,(-1.2,0),(-.3,265))
    C_(F,M,t,aL=RL+(24-RL)*q,aR=20,bl='happy' if z>0 else '');E_(F,M,t,x=X,hd=0,hR=(230+130*q,-900-700*q),gR='o',bl='happy' if z>0 else '',m=5 if z>0 else int(round(talk('E',t)[0])))
    hx_,hy_=X+185,1175
    if z>0:parts_(F,M,z,DROP,hx_,hy_,70,850,5,3.2,1.1,2000,1400);draw(F,GLOW,M@T(hx_,hy_)@S(12*min(1,z*8))@T(-64,-64),max(0,1-z*1.4),add=True);lab(F,470,170,'SPLASH!',160,z,'#d9f6ff','#1479b8',-4,12,'#0c4f7d')
  elif n=='film':
    M=cam(s.EX+350,1410,.92*(1+.05*p));bg(F,M,t);C_(F,M,t,**(Cg or {}));E_(F,M,t,hd=0,**Eg);x,y=(1900,1010)
    L=54;[cv2.line(F,(a_,b_),(a_+dx,b_+dy),(255,255,255),6,cv2.LINE_AA) for a_,b_,sx,sy in((50,50,1,1),(W-50,50,-1,1),(50,H-50,1,-1),(W-50,H-50,-1,-1)) for dx,dy in((sx*90,0),(0,sy*90))]
    if t%1<.6:cv2.circle(F,(130,125),16,(60,60,235),-1,cv2.LINE_AA)
    tdraw(F,s.text('REC',50,'#ffffff','#ffffff','#1d1d28',.16),215,125)
  elif n=='flip':
    M=cam(s.EX+340,1330,.88);bg(F,M,t);z=u/1.35
    if z<1:
      yy=-400*4*z*(1-z);A=M@T(s.CX,s.CY+yy-260)@Ro(-360*ss(z)*1.0)@T(-s.CX,-(s.CY-260));cacao(F,A,s.CX,s.CY,s.CS,m=6,bl='happy',aL=20,aR=0,clip=z<.08 or z>.95);ring(F,M,s.CX,s.CY,185,t)
      parts_(F,M,u,DROP,s.CX,s.CY,40,900,2,1.2)
    else:
      z=u-1.35;parts_(F,M,z,DROP,s.CX,s.CY,130,1700,3,1.5,1.4,s.CY+20)
      if z>1.2:C_(F,M,t,m=5,bl='happy',dy=420*(1-ob((z-1.2)/.5)),aL=0,aR=10)
      for q in range(150):
        zz=(z-.05-(q%50)*.012)/.55
        if 0<zz<1:g=np.random.RandomState(q);x=s.CX+(s.EX-s.CX)*zz+g.normal(0,60);y=1300-520*4*zz*(1-zz)*.8+g.normal(0,60);draw(F,DROP,M@T(x,y)@S(g.uniform(.3,.8))@T(-64,-64))
    wet=u>1.95;E_(F,M,t,hd=0 if (wet and v>.2) or u<1.2 else 3,**(dict(hL=(-300,-1130),hR=(310,-1130),gL='o',gR='o') if wet else {}),hrot=0)
    if wet:
      m_=talk('E',t)[0];put(F,M,'alga',s.EX+6,s.EY-.5*1700-m_*.6,120*ob((u-1.95)/.25),6*sin(t*3),anc=.35)
      for q in range(10):zz=(t*1.3+q/10)%1;draw(F,DROP,M@T(s.EX-160+q*36,1250+q%3*130+420*zz*zz)@S(.2)@T(-64,-64),1-zz)
  elif n=='card':
    bg(F,cam(1500,1230,.9),t,4);ls=int(k[1]);z=u
    draw(F,GLOW,T(W/2,H*.46)@S(17+sin(t*3))@T(-64,-64),.55,add=True)
    for q in range(12):
      a_=q/12*math.tau+t*.35;P_=np.array([(W/2,H*.40),(W/2+1500*math.cos(a_),H*.4+1500*sin(a_)),(W/2+1500*math.cos(a_+.2),H*.4+1500*sin(a_+.2))],np.int32);o=F[::2,::2].copy() if q==0 else o;cv2.fillPoly(o,[P_//2],(190,240,255),cv2.LINE_AA)
    F[:]=cv2.addWeighted(F,.72,cv2.resize(o,(W,H)),.28,0)
    b=ob(z/.45);E_(F,ea(300,1990+380*(1-b)-26*abs(sin(t*6)),.8),t,hd=0,m=4,bl='happy' if u%1.4>.7 else '',hL=(-330,-1540),hR=(320,-1540),gL='o',gR='o');C_(F,at(1640,1190+380*(1-b)-26*abs(sin(t*6+1)),.8),t,m=5,bl='happy' if u%1.4<.7 else '',aL=10*sin(t*9),aR=10*sin(t*9+1))
    draw(F,STAR,T(W/2,330)@Ro(8*sin(t*2.4)+(1-b)*180)@S(1.45*ob((z-.12)/.4))@T(-128,-132));lab(F,W/2,340,str(ls),190,z-.35,'#ffe9c0','#a3441c',0,8,'#6e2a10')
    lab(F,W/2,590,'Aprendi:',74,z-.4,'#d9f6ff','#1479b8',-1,6,'#0c4f7d')
    tx=e['tx'];wd=tx.split();
    if len(tx)>18:
      c_=min(range(1,len(wd)),key=lambda q:abs(len(' '.join(wd[:q]))-len(tx)/2));tx=' '.join(wd[:c_])+'\n'+' '.join(wd[c_:])
    lab(F,W/2,745 if '\n' in tx else 720,tx,112,z-.55,'#ffd23d','#c2451f',-1.5,12,'#7a2412');confetti(F,z-.3,90,ls) if z>.3 else None
  elif n=='song':song(F,e,t,u)
  elif n=='credits':
    f0=e['s']-1/FPS
    if 'fz' not in _pr:
      G=frame2(f0,True);G=cv2.bilateralFilter(cv2.resize(G,(W//2,H//2)),9,60,9);G=cv2.bilateralFilter(G,9,60,9);q=(G//32)*32+16;ed=cv2.adaptiveThreshold(cv2.medianBlur(cv2.cvtColor(G,cv2.COLOR_BGR2GRAY),5),255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,9,5);hs=cv2.cvtColor(q,cv2.COLOR_BGR2HSV);hs[...,1]=cv2.convertScaleAbs(hs[...,1],alpha=1.25);q=cv2.bitwise_and(cv2.cvtColor(hs,cv2.COLOR_HSV2BGR),cv2.cvtColor(ed,cv2.COLOR_GRAY2BGR));_pr['fz']=cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC)
    F[:]=_pr['fz'];z=ss((u-.9)/.7);F[:]=cv2.convertScaleAbs(F,alpha=1-.45*z)
    if u<.12:F[:]=cv2.addWeighted(F,.4,np.full_like(F,255),.6,0)
    lab(F,W/2,250,'As Aventuras de',84,u-1.2,'#ffffff','#1d3a6e',0,8);lab(F,W/2,420,'Edu e Cação',210,u-1.4,'#ffc23d','#c2451f',-2,20,'#7a2412');lab(F,W/2,660,'Obrigado por assistir!',84,u-2.3,'#d9f6ff','#1479b8',0,8,'#0c4f7d');lab(F,W/2,810,'Tem mais aventura no canal!',92,u-3.0,'#ffe58a','#b0451f',0,8,'#6e2410')
    q=(e['e']-t)/.8
    if q<1:F[:]=cv2.convertScaleAbs(F,alpha=max(0,q))
# ---------- numeros musicais
import sing
def song(F,e,t,u):
  sg,bpm=(sing.SONG1,116) if e['sc']=='m1' else (sing.SONG2,108);bt=60/bpm;b=u/bt;W,H=s.W,s.H;ln=int((b-8)//8);one=e['sc']=='m1';bn=abs(sin(math.pi*b));sw=sin(math.pi*b)
  ed=dict(y=None);dE=dict(hL=(-320,-1330-170*sw),hR=(320,-1330+170*sw),gL='o',gR='o',hrot=7*sw,lean=4*sw,legs=(5*sw,5*sw));dC=dict(aL=-10+26*sw,aR=22+26*sw,rot=6*sw,dy=-20*bn);mE,mC=int(round(talk('E',t)[0])),int(round(talk('C',t)[0]))
  if ln<0:md='two'
  elif ln>=len(sg):md='two'
  else:md=(['e1','c1','e2','two','stage','under','stage','two','c1','e1','c2','two','stage','under','stage','two'] if one else ['e1','c1','two','stage','sun','under','two','sail','stage','under','sun','two'])[ln]
  if md in('two','stage','sun','sail'):
    z=1+.02*bn
    if md=='stage' and True:
      bg(F,cam(1500,1330,1.0),t,3)
      for q in range(12):a_=q/12*math.tau+t*.5;P_=np.array([(W/2,H*.5),(W/2+1500*math.cos(a_),H*.5+1500*sin(a_)),(W/2+1500*math.cos(a_+.22),H*.5+1500*sin(a_+.22))],np.int32);o=F[::2,::2].copy() if q==0 else o;cv2.fillPoly(o,[P_//2],[(120,220,255),(255,210,120),(200,160,255)][q%3],cv2.LINE_AA)
      F[:]=cv2.addWeighted(F,.7,cv2.resize(o,(W,H)),.3,0)
      E_(F,ea(360,1790-30*bn,.78),t,hd=0,m=mE,**dE);C_(F,at(1570,1120,.8),t,m=mC,**dC)
      sy=int((b-8)%8)
      if one:
        for q in range(3):hot=[0<=((b-8)%8)<2,2<=((b-8)%8)<3.5,3.5<=((b-8)%8)<8][q] if sg[ln][1].startswith('Agora') else (int(b*1)%3==q);jar(F,960+(q-1)*270,820-(60 if hot else 0)*bn-10*bn,300*(1.18 if hot else 1),q,3+2*q+ln%4,t,4*sw)
      else:
        for q in range(5):draw(F,STAR,T(960+(q-2)*170,540-70*abs(sin(math.pi*b+q*.5)))@Ro(12*sw)@S(.6)@T(-128,-132))
    else:
      M=cam((s.EX+s.CX)/2+20,1476,.80*z) if md!='sun' else cam(1700,1330,.80*z);bg(F,M,t);C_(F,M,t,m=mC,**dC);cx=(s.EX+s.CX)/2+40
      if one:jars3(F,M,cx+20,1990,215,t*1.5,(3,5,4),1.12)
      elif md=='sail':
        for q in range(3):put(F,M,'crab' if q==1 else f'fish{q}',cx+60+(q-1)*230,1960-60*abs(sin(math.pi*b+q)),150,8*sw)
      else:x=cx;put(F,M,'crab',x+40*sw,1985-40*bn,190,8*sw)
      E_(F,M,t,y=s.EY-46*bn,hd=0,m=mE,**dE)
      if not one:q=M@np.array([cx,1500,1]);hearts(F,q[0],q[1],t,6,1,300)
  elif md in('e1','e2'):
    M=ce(t,0,1+.02*bn);bg(F,M,t,3);E_(F,M,t,y=s.EY-20*bn,hd=0,m=mE,**dE)
    it=(['coin','ice1'] if md=='e1' and ln<8 else ['coin','kite'] if md=='e1' else ['coin','bucket']) if one else ['camera','coin']
    for q,x in enumerate((420,1500)):put(F,I3,it[q],x,430-45*abs(sin(math.pi*b+q)),230,14*sw,anc=.5)
  elif md in('c1','c2'):
    M=cc2(t,0,1+.02*bn);bg(F,M,t,2.4);C_(F,M,t,m=mC,**dC)
    if one:jar(F,370,860-20*bn,400,1,3+ln,t,4*sw);put(F,I3,'coin',370,330-60*bn,130,20*sw,anc=.5)
  elif md=='under':
    ubg(F,t);put(F,I3,'puffer',560,560-30*bn,330*(1+.10*bn),12*sw,anc=.5)
    for q in range(6):x=(t*(160+30*q)+q*410)%2400-240;d=q%2;x=W-x if d else x;put(F,I3,f'fish{q%3}',x,170+q*135+30*sin(t*3+q),120,8*sw,anc=.5,fx=-1 if d else 1)
  if md=='under':cacao(F,I3,1250,860-26*bn,.68,rot=9*sw,m=mC,aL=dC['aL'],aR=dC['aR'],clip=False)
  # notas musicais
  for q in range(7):z=(t*.35+q/7)%1;draw(F,NOTE[q%2],T(120+q*280+40*sin(t*2+q),H-160-820*z)@Ro(14*sin(t*3+q))@S(.55)@T(-64,-64),min(1,4*z)*(1-z))
  if ln<0:lab(F,640,170,'Três Potinhos' if one else 'Vem Navegar',150,u-.2,'#ffd23d','#c2451f',-2,14,'#7a2412')
  elif ln<len(sg):lyric(F,sg[ln],(b-8)%8)
NOTE=[]
def _nt(two):
  def f(c):
    for lw,cl in((16,'#ffffff'),(0,'#ff5a8a' if two else '#7b5cff')):
      c.set_source_rgba(*hx(cl));c.save();c.translate(38,98);c.rotate(-.35);c.scale(22+lw/2,16+lw/2);c.arc(0,0,1,0,7);c.restore();c.fill();c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(9+lw);c.move_to(57,92);c.line_to(57,26)
      if two:
        c.line_to(104,18);c.line_to(104,80);c.stroke();c.save();c.translate(86,86);c.rotate(-.35);c.scale(22+lw/2,16+lw/2);c.arc(0,0,1,0,7);c.restore();c.fill()
      else:c.curve_to(64,46,92,46,88,72);c.stroke()
  return f
NOTE=[Spr(blob(_nt(0))),Spr(blob(_nt(1)))]
def sylls(w):
  v='aeiouáéíóúâêôãõ';n=0;pr_=False
  for ch in w.lower():
    q=ch in v
    if q and not pr_:n+=1
    pr_=q
  return max(1,n)
def lyric(F,l,b):
  W,H=s.W,s.H;wd=l[1].split();no=l[2];ct=[sylls(w) for w in wd];tot=sum(ct);st=np.cumsum([0]+[q[1] for q in no]);acc=0;sz=92 if s.W>1200 else 66;sp=[s.text(w,sz,'#ffffff','#ffffff','#12305c',.24) for w in wd];hot=[s.text(w,sz,'#fff2a0','#ffb52e','#a3281c',.24) for w in wd];g=sz*.30-2*int(sz*.4);tw=sum(q.w for q in sp)+g*(len(wd)-1);x=W/2-tw/2;y=H-68 if W>1200 else 1440
  for i,w in enumerate(wd):
    a=st[min(len(no),int(round(acc/tot*len(no))))];acc+=ct[i];z=st[min(len(no),int(round(acc/tot*len(no))))];on=a<=b+.1;q=1+.14*max(0,1-abs(b-a-.15)/.35);tdraw(F,(hot if on else sp)[i],x+sp[i].w/2,y-(14*max(0,1-abs(b-a-.15)/.35)),q);x+=sp[i].w+g
# ---------- episodio
EV=[];END=0;FIRSTJAR=set()
def load():
  global EV,END
  import ep_tl
  E,END=ep_tl.build();seen=set();r=[]
  for q,(sc,w,x,a,s0,e0,k) in enumerate(E):
    i=q-1;j=a.split()
    if j[0]=='jar' and j[1] not in seen:seen.add(j[1]);FIRSTJAR.add(i)
    r.append(dict(sc=sc,w=w,tx=x,act=a,s=s0,e=e0,i=i,a=tl.V[k] if k else None,b=tl.V[k]+tl.D[k] if k else None))
  EV=r
def frame2(t,raw=False):
  F=np.zeros((s.H,s.W,3),np.uint8);j=next((q for q,e in enumerate(EV) if e['s']<=t<e['e']),len(EV)-1);e=EV[j];shot(F,e,t)
  if e['act']!='credits':F=cv2.multiply(F,s.VIG,scale=1/255.)
  if not raw:
    for q in(j,j+1):
      if 0<q<len(EV) and (EV[q]['sc']!=EV[q-1]['sc'] and EV[q]['sc'] not in('cred',) or (EV[q]['act'].startswith('card'))):
        d=(t-EV[q]['s'])/.42
        if -1<d<1:wave(F,d*.98)
  return F
def rend(i,o,out):
  tmp=out.replace('.mp4','.tmp.mp4');pp=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{s.W}x{s.H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','1',tmp],stdin=subprocess.PIPE)
  for n in range(i,o):pp.stdin.write(frame2((n+.01)/FPS).tobytes())
  pp.stdin.close()
  if pp.wait()==0:os.rename(tmp,out)
# ---------- reels de convite
RE=[]
def loadr():
  import soundfile as sf
  from ep_lines import R as LR
  global RE,EV;t=0.;RE=[];ks=[]
  for i,(sc,w,x,a) in enumerate(LR):
    pre={0:.35,2:.45,3:.12,5:.15,7:.35}.get(i,.12);post={2:.45,6:.35,8:2.4,3:.3}.get(i,.12);d=sf.info(f'aud/r{i}.wav').duration;k=f'r{i}';tl.V[k]=t+pre;tl.D[k]=d;tl.TX[k]=(w,x);ks.append(k);e=round((t+pre+d+post)*FPS)/FPS;RE.append(dict(i=i,w=w,s=t,e=e,a=t+pre,b=t+pre+d));t=e
  s.CAP=[c for k in ks for c in s.chunks(k,22)];return t
def framer(t):
  W,H=s.W,s.H;F=np.zeros((H,W,3),np.uint8);e=next((x for x in RE if x['s']<=t<x['e']),RE[-1]);i=e['i'];u=t-e['s'];p=u/(e['e']-e['s']);v=t-e['a'];plate('beach')
  if i==0:
    plate('cove');M=cam(s.EX+10,1330,1.7*(1+.12*ob(u/.4)));bg(F,M,t,3);E_(F,M,t,hd=3 if v<1.0 else 0,hL=(-300,-1330+20*sin(t*16)),hR=(310,-1330-20*sin(t*16)),gL='o',gR='o',bl='');lab(F,W/2,300,'PARA TUDO!',165,v-.9,'#ffd23d','#c2451f',-4,16,'#7a2412')
  elif i==1:
    M=cam(s.EX+30,1360,1.45*(1+.05*p));bg(F,M,t,2);E_(F,M,t,hd=5,bag=True,ph=True,phrot=8+3*sin(t*50)*(sin(t*4)>.2),hR=(270,-1260),hL=(-215,-820),hrot=9,lean=4)
    for q in range(3):
      z=(t*1.3+q/3)%1;tdraw(F,s.text(['BZZZ!','PLIM!','TRIM!'][q],84,'#ffffff',['#7fe0ff','#ff9fc0','#ffd23d'][q],'#3a1d4e',.2),[830,250,800][q],[420,360,620][q]-120*z,ob(z*4)*(1-max(0,z-.7)*3),[8,-8,5][q])
  elif i==2:
    M=cam(s.CX,1230,1.3,10*max(0,1-abs(u-.35)/.25),t);bg(F,M,t);z=max(0,u-.3);C_(F,M,t,dy=720*(1-ob(z/.55)),aL=10,aR=8,hatl=50*max(0,1-abs(z-.4)/.25));parts_(F,M,z,DROP,s.CX,s.CY-10,95,1500,1,1.1,1.2) if u>.3 else None
  elif i==3:
    M=s.two(e['s'],e['e'],t);bg(F,M,t);C_(F,M,t,aL=10,aR=8);j=max(0,sin(min(1,u/.45)*math.pi))*200;E_(F,M,t,y=s.EY-j,hd=3,hL=(-330,-1560+40*sin(t*40)),hR=(340,-1560-40*sin(t*37)),gL='o',gR='o',hrot=3*sin(t*50),bl='');lab(F,W/2,300,'AAAH!',190,u-.1,'#ff9d5c','#a3281c',-5,14,'#6e1a12')
  elif i==4:M=cam(s.CX,1240,1.4*(1+.05*p));bg(F,M,t,2.4);C_(F,M,t,**cg(t,e['a'],e['b'],3))
  elif i==5:
    plate('cove');f=v/(e['b']-e['a']);bg(F,cam(1500,1300,1.05),t,3)
    if f<.36:draw(F,GLOW,T(W/2,900)@S(16)@T(-64,-64),.7,add=True);put(F,I3,'chest_open',W/2,1010,620*ob(u/.35)+1);[jar(F,W/2+(q-1)*300,1330,360*ob((u-.2-q*.12)/.35)+1,q,4,t,3*sin(t*5+q)) for q in range(3)];lab(F,W/2,300,'Tesouro!',170,u-.1,'#ffd23d','#c2451f',-3,14,'#7a2412')
    elif f<.60:
      sw=sin(t*12);bn=abs(sw);E_(F,ea(300,1900-30*bn,.72),t,hd=0,m=int(3+2*sin(t*15)),hL=(-320,-1330-170*sw),hR=(320,-1330+170*sw),gL='o',gR='o',hrot=7*sw);C_(F,at(770,1330-24*bn,.80),t,m=int(3+2*sin(t*14)),rot=6*sw,aL=-10+26*sw,aR=30+26*sw);[draw(F,NOTE[q%2],T(120+q*170,760-260*((t*.8+q/6)%1))@Ro(14*sin(t*4+q))@S(1.1)@T(-64,-64),1-((t*.8+q/6)%1)) for q in range(6)];lab(F,W/2,300,'Música!',180,9,'#ffc2d6','#b52c63',3,14,'#6f1539')
    else:
      z=t-(e['a']+.6*(e['b']-e['a']));draw(F,GLOW,T(W/2,800)@S(16)@T(-64,-64),.7,add=True);draw(F,STAR,T(W/2,820)@Ro(8*sin(t*3))@S(3.2*ob(z/.35))@T(-128,-132));lab(F,W/2,840,'10',330,z-.15,'#ffe9c0','#a3441c',0,14,'#6e2a10');lab(F,W/2,300,'coisas novas!',140,z-.1,'#d9f6ff','#1479b8',-3,12,'#0c4f7d');confetti(F,z,90,3)
  elif i==6:ubg(F,t,1.0);g=.8+.75*ob((v-.5)/.6);put(F,I3,'puffer',W/2,860+20*sin(t*3),560*g*(1+.03*sin(t*15)),5*sin(t*3),anc=.5);[put(F,I3,f'fish{q}',(t*(200+60*q)+q*500)%1500-200,350+q*150 if q<2 else 1250,130,4*sin(t*4),anc=.5) for q in range(3)]
  else:
    u7=t-RE[7]['s'];M=cam(1500,1230,1.0);bg(F,M,t,2);sw=sin(t*7);hp=i==8
    for q in range(12):a_=q/12*math.tau+t*.35;P_=np.array([(W/2,820),(W/2+1700*math.cos(a_),820+1700*sin(a_)),(W/2+1700*math.cos(a_+.2),820+1700*sin(a_+.2))],np.int32);o=F[::2,::2].copy() if q==0 else o;cv2.fillPoly(o,[P_//2],(190,240,255),cv2.LINE_AA)
    F[:]=cv2.addWeighted(F,.75,cv2.resize(o,(W,H)),.25,0);E_(F,ea(285,2230-24*abs(sw),.86),t,hd=0,hL=(-330,-1500+40*sw),hR=(200,-850),gL='o',bl='happy' if t>RE[8]['b']+.3 else '');C_(F,at(780,1420-24*abs(sin(t*7+1)),.88),t,aL=-14,aR=6+16*sw)
    lab(F,W/2,250,'As Aventuras de',86,u7-.1,'#ffffff','#1d3a6e',0,8);lab(F,W/2,400,'Edu e Cação',188,u7-.25,'#ffc23d','#c2451f',-2,20,'#7a2412');lab(F,W/2,590,'1º episódio no YouTube!',80,u7-1.2,'#ffffff','#c81e1e',1,8,'#7a0f0f')
    if hp:lab(F,W/2,1590,'Toda sexta, às 19h!',104,v-.2,'#ffd23d','#1479b8',-2,12,'#0c4f7d');confetti(F,v,80,6)
  F=cv2.multiply(F,s.VIG,scale=1/255.);s.caption(F,t)
  return F
if __name__=='__main__':
  if sys.argv[1] in('rt','rr'):
    s.setf('V');EN=loadr();print(EN)
    if sys.argv[1]=='rt':
      ims=[]
      for x in RE:
        for f in(.25,.6,.92):ims.append(cv2.resize(framer(x['s']+f*(x['e']-x['s'])),(270,480),interpolation=cv2.INTER_AREA))
      cv2.imwrite('out/re.jpg',np.vstack([np.hstack(ims[q:q+9]) for q in range(0,27,9)]))
    else:frame2=lambda t,raw=False:framer(t);rend(0,round(EN*FPS),'out/reels.mp4')
    sys.exit()
  s.setf('H');load()
  if sys.argv[1]=='t':
    import time;ims=[];z=time.time()
    for q in sys.argv[2:]:
      if q[0]=='@':t=float(q[1:])
      else:
        q=q.replace('-','+-') if q[0]!='-' and '-' in q else q
        n,d=q.split('+');e=next(e for e in EV if e['i']==int(n));t=(e['a'] or e['s'])+float(d)
      try:im=frame2(t)
      except Exception as x:import traceback;traceback.print_exc();im=np.zeros((s.H,s.W,3),np.uint8)
      ims.append(cv2.resize(im,(640,360),interpolation=cv2.INTER_AREA));cv2.putText(ims[-1],q,(6,16),0,.5,(255,255,255),1)
    print((time.time()-z)/len(ims))
    while len(ims)%3:ims.append(ims[0]*0)
    cv2.imwrite('out/ep.jpg',np.vstack([np.hstack(ims[k:k+3]) for k in range(0,len(ims),3)]))
  else: # blocos: worker n
    seg=[];
    for e in EV:
      if not seg or seg[-1][2]!=e['sc'] :seg.append([e['s'],e['e'],e['sc']])
      else:seg[-1][1]=e['e']
    todo=seg if len(sys.argv)<3 else [q for q in seg if q[2] in sys.argv[2:]]
    for a,b,n in todo:
      out=f'out/ep_{n}.mp4'
      try:fd=os.open(out+'.lock',os.O_CREAT|os.O_EXCL);os.close(fd)
      except FileExistsError:continue
      rend(round(a*FPS),round(b*FPS),out);print(n,flush=True)

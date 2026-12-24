import sys,subprocess
from rig import *
from tl import *
FM='H'
def setf(f):
  global FM,W,H,EX,EY,ES,CX,CY,CS,KX,KY,KS,VIG,PH
  FM=f;W,H=(1920,1080) if f=='H' else (1080,1920)
  EX,EY,ES=(1130,1990,.5) if f=='H' else (1175,2010,.5)
  CX,CY,CS=(1790,1404,.74) if f=='H' else (1665,1404,.66)
  KX,KY,KS=(2330,1960,.5) if f=='H' else (1610,2030,.40)
  PH=(KX+8*KS,KY-330*KS)
  yy,xx=np.mgrid[0:H,0:W].astype(np.float32);r=np.hypot((xx/W-.5)*1.0,(yy/H-.5)*1.0);v=1-.42*np.clip(r-.38,0,1)**1.3*2
  VIG=(np.repeat(v[...,None],3,2)*255).clip(0,255).astype(np.uint8)
h=lambda a,b:a if FM=='H' else b
def ss(x):x=max(0,min(1,x));return x*x*(3-2*x)
def K(t,*ks):
  if t<=ks[0][0]:return ks[0][1]
  for (a,u),(b,v) in zip(ks,ks[1:]):
    if t<b:return u+(v-u)*ss((t-a)/(b-a))
  return ks[-1][1]
def ob(x):x=max(0,min(1,x))-1;return 1+2.7*x**3+1.7*x*x
sin=math.sin
def cam(cx,cy,z,shake=0,t=0):
  w,hh=W/z,H/z;cx=min(max(cx,w/2+20),2860-w/2) if w<2840 else 1440;cy=min(max(cy,hh/2+4),2156-hh/2) if hh<2150 else 1080
  if shake:cx+=shake*sin(t*61);cy+=shake*sin(t*47+1)
  return T(W/2,H/2)@S(z)@T(-cx,-cy)
# ---- fundo
bp=rd(R+'beach.png').astype(np.float32);a_=bp[...,3:]/255;bp[...,:3]*=a_;PL=[np.clip(bp,0,255).astype(np.uint8)]
SM=[cv2.medianBlur(((cv2.imread(R+'seamask.png',0)>250)*255).astype(np.uint8),5)];SM[0]=cv2.GaussianBlur(SM[0],(0,0),1)
_y=np.linspace(0,1,1300)[:,None];cs=[(0,'#4d63b8'),(.3,'#8a78c4'),(.55,'#ee8fa0'),(.72,'#ffab78'),(.83,'#ffd48a'),(1,'#ffe0a0')]
sky=np.stack([np.interp(_y[:,0],[c[0] for c in cs],[hx(c[1])[k]*255 for c in cs]) for k in(2,1,0)],1)[:,None].repeat(2880,1).astype(np.float32)
SX,SY=2400,930;yy,xx=np.mgrid[0:1300,0:2880].astype(np.float32);d=np.hypot(xx-SX,yy-SY)
for r,g,c in((60,1,(200,240,255)),(260,.55,(110,190,255)),(900,.35,(90,130,255))):sky+=g*np.exp(-(d/r)**2)[...,None]*np.array(c,np.float32)
sun=np.clip((82-d)/3,0,1)[...,None];sky=sky*(1-sun)+np.array([205,244,255.])*sun
SK=[np.clip(sky,0,255).astype(np.uint8)]
for l in(PL,SM,SK):l.append(cv2.resize(l[0],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA));l.append(cv2.resize(l[1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
_s=SM[0][:, :]>120;YS=np.array([np.max(np.nonzero(_s[1250:1600,x])[0],initial=0)+1250 for x in range(0,2880,12)],float)
from scipy.ndimage import median_filter,gaussian_filter1d
YS=np.where(YS<1300,np.median(YS),YS);YS=gaussian_filter1d(median_filter(YS,25),2);XS=np.arange(0,2880,12)
rg=np.random.RandomState(5);GL=[(p:=rg.rand()**.7,SX+rg.normal(0,45+110*p),1066+p*340,rg.uniform(1.5,4),rg.uniform(0,7)) for _ in range(110)]
def blob(fn,w=128,h_=128):s,c=surf(w,h_);fn(c);i=arr(s).astype(np.float32);a=np.maximum(i[...,3:],1);i[...,:3]=np.clip(i[...,:3]*255/a,0,255);return i
def soft(col,p=2,w=128,a=1):
  y,x=np.mgrid[0:w,0:w]/(w-1)*2-1;r=np.clip(1-np.hypot(x,y),0,1)**p*a;i=np.zeros((w,w,4),np.float32);i[...,:3]=np.array(hx(col)[:3][::-1])*255;i[...,3]=r*255;return Spr(i)
GLOW=soft('#ffe6b0',2.5);SHD=soft('#4a2a30',.8,256);PUF=soft('#fff6ea',.9);SMK=soft('#f3eef2',.6);DARK=soft('#1c1030',.5,256)
def _dr(c):
  g=C.RadialGradient(50,46,4,64,64,52);g.add_color_stop_rgba(0,1,1,1,1);g.add_color_stop_rgba(.45,*hx('#c9f3fb',.95));g.add_color_stop_rgba(1,*hx('#4fb6d8',.9));c.arc(64,64,52,0,7);c.set_source(g);c.fill()
def _bu(c):
  g=C.RadialGradient(64,64,30,64,64,54);g.add_color_stop_rgba(0,1,1,1,.12);g.add_color_stop_rgba(1,*hx('#e8fbff',.85));c.arc(64,64,54,0,7);c.set_source(g);c.fill();c.arc(46,42,9,0,7);c.set_source_rgba(1,1,1,.95);c.fill()
def _sa(c):c.arc(64,64,50,0,7);c.set_source_rgba(*hx('#efc488'));c.fill()
DROP=Spr(blob(_dr));BUB=Spr(blob(_bu));SND=Spr(blob(_sa))
def _mo(c):
  c.move_to(0,300);c.curve_to(90,280,120,60,300,40);c.curve_to(420,28,520,90,560,180);c.curve_to(590,250,660,290,720,300);c.close_path()
  g=C.LinearGradient(0,30,0,300);g.add_color_stop_rgba(0,*hx('#f7cf96'));g.add_color_stop_rgba(.6,*hx('#e3a873'));g.add_color_stop_rgba(1,*hx('#d99c70'));c.set_source(g);c.fill()
_m=blob(_mo,720,300);_n=cv2.GaussianBlur(rg.normal(0,1,(300,720)).astype(np.float32),(0,0),1.2)*22;_m[...,:3]=np.clip(_m[...,:3]+_n[...,None],0,255);_m[250:,:,3]*=np.linspace(1,0,50)[:,None];_m[...,:3]=np.clip(_m[...,:3]*np.array([.86,.84,.98]),0,255);MND=Spr(_m)
def _ht(c):
  r=np.random.RandomState(1)
  for i in range(260):
    a=i/260*math.tau;k=r.uniform(.0,1)**.6;x=16*sin(a)**3;y=-(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a));c.arc(256+x*11*k,240+y*11*k,r.uniform(22,38),0,7);v=r.uniform(.84,1);c.set_source_rgba(v,v*.95,v*.97,1);c.fill()
_h=blob(_ht,512,480);_h=cv2.GaussianBlur(_h,(0,0),7);_h[...,3]*=.93
_l=np.linspace(1.04,.86,480)[:,None,None];_h[...,:3]=np.clip(_h[...,:3]*_l*np.array([1,.93,1.02]),0,255);HEART=Spr(_h)
def _zap(c):
  c.move_to(70,5);c.line_to(30,68);c.line_to(60,68);c.line_to(42,123);c.line_to(98,50);c.line_to(66,50);c.line_to(92,5);c.close_path();c.set_source_rgba(*hx('#ffe23d'));c.fill_preserve();c.set_line_width(6);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(*hx('#d9711c'));c.stroke()
ZAP=Spr(blob(_zap))
def bg(F,M,t,blur=0):
  k=2 if blur else 1;w,hh=W//k,H//k;A=S(1/k)@M;z=A[0,0]
  l=0 if z>.72 else 1 if z>.36 else 2;q=2.**l;B=A@S(q)
  f=cv2.INTER_LINEAR;D=cv2.warpAffine(SK[l],B[:2],(w,hh),flags=f,borderMode=cv2.BORDER_REPLICATE)
  for i,(x,y,s,v,cl) in enumerate(((560,560,.72,5,0),(1500,330,.62,4,2),(2150,640,.5,7,1),(1120,800,.36,8,3),(2650,300,.6,4,0),(150,250,.5,5,2))):
    if A[1,1]*(y+200)+A[1,2]>0:draw(D,clouds[cl],A@T(x+v*t,y)@S(s)@T(-550,-260),.95)
  p=cv2.warpAffine(PL[l],B[:2],(w,hh),flags=f)
  # mar em movimento
  y0=int(max(0,A[1,1]*1062+A[1,2]));y1=int(min(hh,A[1,1]*1490+A[1,2]))
  if y1>y0+4:
    X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(y0,y1,dtype=np.float32));wx=(X-A[0,2])/z;wy=(Y-A[1,2])/z;pp=np.clip((wy-1062)/400,0,1)
    dx=(1.5+12*pp)*np.sin(wy/(5+16*pp)+t*2.1+wx/140);dy=(.8+5*pp)*np.sin(wx/(45+80*pp)-t*1.6+wy/12)
    mx,my=((wx+dx)/q).astype(np.float32),((wy+dy)/q).astype(np.float32);r=cv2.remap(PL[l],mx,my,f,borderMode=cv2.BORDER_REPLICATE);m=cv2.remap(SM[l],mx,my,f);m0=cv2.warpAffine(SM[l],B[:2],(w,hh),flags=f)[y0:y1]
    m=cv2.min(m,m0);m3=cv2.cvtColor(m,cv2.COLOR_GRAY2BGRA);p[y0:y1]=cv2.add(cv2.multiply(r,m3|np.array([0,0,0,0],np.uint8),scale=1/255.),cv2.multiply(p[y0:y1],255-m3,scale=1/255.)) if False else np.where(m[...,None]>127,r,p[y0:y1])
  D=cv2.add(cv2.multiply(D,cv2.cvtColor(255-p[...,3],cv2.COLOR_GRAY2BGR),scale=1/255.),p[...,:3])
  for pr,x,y,sp,ph in GL:
    b=max(0,sin(ph+t*sp))**5
    if b>.05:draw(D,GLOW,A@T(x,y)@S((.25+.8*pr)*(.6+.6*b),.05+.10*pr)@T(-64,-64),b,add=True)
  # espuma
  o=13+15*sin(t*.95);j=6*np.sin(XS/70+t*.8)+4*np.sin(XS/29-t*1.3);u=YS+o+j
  def band(a,b,c,al):
    P_=np.concatenate([np.stack([XS,a],1),np.stack([XS,b],1)[::-1]]);P_=P_*z+np.array([A[0,2],A[1,2]]);ya,yb=int(max(0,P_[:,1].min()-2)),int(min(hh,P_[:,1].max()+3))
    if yb<=ya:return
    R_=D[ya:yb].copy();cv2.fillPoly(R_,[((P_-[0,ya])*16).astype(np.int32)],c,cv2.LINE_AA,4);D[ya:yb]=cv2.addWeighted(R_,al,D[ya:yb],1-al,0)
  band(YS-14,u,(205,214,140),.55);band(u-9-3*np.sin(XS/17+t),u+7+3*np.sin(XS/13-t*2),(244,250,255),.88);band(YS-34+j*.5+5*sin(t*1.3),YS-28+j*.9,(235,245,250),.4)
  if blur:
    D=cv2.GaussianBlur(cv2.resize(D,(w//2,hh//2),interpolation=cv2.INTER_AREA),(0,0),blur);D=cv2.resize(D,(W,H),interpolation=cv2.INTER_CUBIC)
  F[:]=D
def shadow(F,M,x,y,w,hh,al=.5):draw(F,SHD,M@T(x,y)@S(w/128,hh/128)@T(-128,-128),al)
def parts_(F,M,t,sp,x,y,n,pw,seed=0,spread=1,size=1,floor=None,g=2300,ud=1):
  if t<0:return
  r=np.random.RandomState(seed)
  for i in range(n):
    a=-math.pi/2+r.normal(0,.42)*spread;v=pw*r.uniform(.45,1.1);s0=r.uniform(.08,.3)*size;vx,vy=v*math.cos(a),v*sin(a);px,py=x+r.normal(0,40)*spread+vx*t,y+vy*t+.5*g*t*t
    if py>(floor or y+30) and t>.1:continue
    V_=vy+g*t;q=min(1.8,1+abs(math.hypot(vx,V_))/1800);draw(F,sp,M@T(px,py)@Ro(ang(vx,V_))@S(s0*q,s0/q)@T(-64,-64),.95)
def ring(F,M,x,y,w,t,al=.9):
  A=M;z=A[0,0]
  for k in range(3):
    f=1+.09*k+.03*sin(t*2+k);c=(int(A[0,0]*x+A[0,2]),int(A[1,1]*y+A[1,2]));ax=(int(w*f*z),int(w*f*z*(.10+.012*k)));o=F
    y0,y1=max(0,c[1]-ax[1]-9),min(H,c[1]+ax[1]+10)
    if y1<=y0:continue
    R_=F[y0:y1].copy();cv2.ellipse(R_,(c[0],c[1]-y0),ax,0,(0 if k else -4),(180 if k else 184),(250,252,255),max(2,int((13-4*k)*z)),cv2.LINE_AA);aa=al*(1-.3*k);F[y0:y1]=cv2.addWeighted(R_,aa,F[y0:y1],1-aa,0)
# ---- textos
FONT=[f for f in ('Lilita One','Baloo 2','Fredoka','Luckiest Guy','Poppins ExtraBold','Poppins') if f in subprocess.run('fc-list : family',shell=True,capture_output=True,text=True).stdout][0]
@lru_cache(None)
def text(tx,sz,c1='#ffffff',c2='#ffe58a',ol='#1d3a6e',ow=.2,ext=0,exc='#b5431f'):
  ls=tx.split('\n');s,c=surf(8,8);c.select_font_face(FONT,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_NORMAL);c.set_font_size(sz);ws=[c.text_extents(l)[4] for l in ls];pad=int(sz*.4+ext);w,h_=int(max(ws)+2*pad),int(sz*1.02*len(ls)+2*pad)
  s,c=surf(w,h_);c.select_font_face(FONT,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_NORMAL);c.set_font_size(sz);c.set_line_join(C.LINE_JOIN_ROUND)
  def path(dy=0):
    for i,l in enumerate(ls):c.move_to((w-ws[i])/2,pad+sz*(.8+1.02*i)+dy);c.text_path(l)
  for e in range(ext,-1,-2):path(e);c.set_line_width(sz*ow);c.set_source_rgba(*hx(exc if e else ol));c.stroke()
  for i,l in enumerate(ls):
    y=pad+sz*1.02*i;g=C.LinearGradient(0,y+sz*.1,0,y+sz*.85);g.add_color_stop_rgba(0,*hx(c1));g.add_color_stop_rgba(1,*hx(c2));c.move_to((w-ws[i])/2,pad+sz*(.8+1.02*i));c.text_path(l);c.set_source(g);c.fill()
  i=arr(s).astype(np.float32);a=np.maximum(i[...,3:],1);i[...,:3]=np.clip(i[...,:3]*255/a,0,255);return Spr(i)
def tdraw(F,sp,x,y,s=1,r=0,al=1):
  if s>.01:draw(F,sp,T(x,y)@Ro(r)@S(s)@T(-sp.w/2,-sp.h/2),al)
SUB={'c2b':'Olha só pra você, Edu. Passou 2026 inteiro olhando pra essa tela pequena, e esqueceu de olhar pro mundão aqui fora!','e1':'Fala, galera! Último vídeo de 2026!'}
def chunks(k,mx=24):
  tx=SUB.get(k,TX[k][1]).split();o=[];c=''
  for w in tx:
    if c and len(c)+len(w)+1>mx:o.append(c);c=w
    else:c=(c+' '+w).strip()
    if c and c[-1] in '.!?' and len(c)>9:o.append(c);c=''
  if c:o.append(c)
  n=[len(x)+4 for x in o];u=V[k];r=[]
  for x,q in zip(o,n):d=D[k]*q/sum(n);r.append((u,u+d,x,TX[k][0]));u+=d
  return r
CAP=[c for k in V for c in chunks(k)]
def caption(F,t):
  for a,b,x,w in CAP:
    if a<=t<b+.08:
      tdraw(F,text(x,62,'#ffffff','#ffffff' ,'#12305c' if w=='C' else '#5a2410',.24),W/2,980 if V['c2b']+.4*D['c2b']<=t<V['c2b']+.6*D['c2b'] else 1440,.86+.14*ob((t-a)/.18));return
# ---- atores
def E_(F,M,t,x=None,y=None,**k):
  x=EX if x is None else x;y=EY if y is None else y;m,_=talk('E',t);k.setdefault('m',int(round(m)));b=sin(t*2.6)
  if not k.pop('noshadow',0):shadow(F,M,x+20,y-8,230,42)
  if 'bl' not in k and (t%3.1)<.13:k['bl']='blink'
  k.setdefault('hrot',2.2*sin(t*1.9)+m*.7*sin(t*7));k.setdefault('sq',1+.006*b);k.setdefault('hoff',(0,2*b-m*1.2));edu(F,M,x,y,k.pop('s',ES),**k)
RL,RR=-42,96
def C_(F,M,t,**k):
  m,_=talk('C',t);k.setdefault('m',int(round(m)))
  if 'bl' not in k and ((t+1.3)%3.7)<.13:k['bl']='blink'
  k.setdefault('aL',RL+5*sin(t*2)+m*2*sin(t*5));k.setdefault('aR',RR+5*sin(t*2+1)-m*2*sin(t*5.5));k.setdefault('rot',2*sin(t*1.5)+m*.5*sin(t*6));k.setdefault('dy',7*sin(t*1.8))
  cacao(F,M,CX,CY,CS,**k);ring(F,M,CX+12,CY-2,185*CS/.74,t)
def KST(F,M,t,on=True,phone_=True,shk=0):
  shadow(F,M,KX+20,KY-8,270*KS/.5,40,.5);draw(F,castle,M@T(KX,KY)@S(KS)@T(-450,-800))
  if phone_:draw(F,phone if on else phoff,M@T(PH[0]+shk*sin(t*90),PH[1])@Ro(9+shk*.6*sin(t*75))@S(.21*KS/.5)@T(-210,-380))
def BAG(F,M,x=None,y=None):
  x=EX-h(330,255) if x is None else x;y=y or EY-40;shadow(F,M,x,y-5,170,34,.5);draw(F,pack,M@T(x,y)@Ro(-7)@S(.5)@T(-400,-860))
def FIN(F,M,t,x,y,s,al=1):
  A=M@T(x,y+70*s)@Ro(-38+3*sin(t*3))@S(s*.95)@T(-120,-330);draw(F,finS,A,al,(M@np.array([x,y,1]))[1]);ring(F,M,x,y,150*s,t*2,.8)
LYY=1930;LYXF=lambda:h(660,560)
def lying(F,M,t,kick=0,m=0):
  shadow(F,M,LYXF()+430,LYY+100,560,60,.5);BAG(F,M,LYXF()+120,LYY-60)
  edu(F,M,LYXF(),LYY,ES,rot=90,m=m,hL=(-300,-1500),hR=(190,-900),gL='o',gR='o',legs=(-8-kick*14*max(0,sin(t*7)),kick*14*max(0,-sin(t*7))),hrot=0)
  draw(F,MND,M@T(LYXF()+790,LYY+145)@S(.80,.98)@T(-340,-290))
def two(t0,t1,t,z0=None,dz=.04):
  p=(t-t0)/(t1-t0);return cam(h(EX+CX,EX+CX)/2+h(20,10),h(1398,1390),h(.86,1.03)*(1+dz*ss(p)))
def ce(t,p=0,z=1):return cam(EX+h(60,0),h(1300,1370),h(1.55,1.5)*z*(1+.05*p))
def cc(t,p=0,z=1):return cam(CX+h(-20,0),h(1160,1270),h(1.35,1.3)*z*(1+.05*p))
def onom(F,M,t,x,y,t0,tx,c2,r):
  q=t-t0
  if 0<=q<.75:p=(M@np.array([x,y,1]));tdraw(F,text(tx,120,'#ffffff',c2,'#3a1d4e',.2),p[0],p[1]-60*q,ob(q/.2)*h(.62,.72)*(1 if q<.55 else 1-(q-.55)/.2),r+4*sin(t*30))
def frame(t):
  F=np.zeros((H,W,3),np.uint8)
  n,a,b=next((s for s in SH if s[1]<=t<s[2]),SH[-1]);u=t-a;p=u/(b-a);ts_=t
  if n=='title':
    M=cam(h(1500,1620),h(1080,1060),h(.80,1.0)*(1+.05*p));bg(F,M,t);fx=K(u,(0,h(800,1150)),(3.4,h(2100,2000)));FIN(F,M,t,fx,1400,.5)
    q=ob((u-.35)/.5)
    tdraw(F,text('As Aventuras de',h(92,84),'#ffffff','#ffffff','#1d3a6e',.22,8,'#142a52'),W/2,h(190,360),q)
    q=ob((u-.6)/.55);tdraw(F,text(h('Edu e Cação','Edu\ne Cação'),h(230,235),'#fff7d6','#ffc23d','#c2451f',.17,22,'#7a2412'),W/2,h(375,660),q,-2+1.2*sin(t*2))
    q=ob((u-1.1)/.4);tdraw(F,text('Episódio 1',h(74,72),'#ffffff','#d9f6ff','#1479b8',.24,6,'#0c4f7d'),W/2,h(560,960),q,2)
  elif n in('walk','trip'):
    if n=='walk':
      x=h(330,560)+u/(3.4)*h(560,330);ph=u*math.pi/.52;M=cam(h(x+330,x+140),h(1500,1430),h(1.0,1.12))
      bg(F,M,t,0);shadow(F,M,h(1150,1080)+20,EY-6,130,30);draw(F,shell,M@T(h(1150,1080),EY+2)@S(.27)@T(-400,-390));KST(F,M,t,phone_=False) if FM=='H' else 0
      E_(F,M,t,x,EY+4*sin(ph*2),hd=5,bag=True,ph=True,phrot=8+3*sin(t*60)*(sin(t*4)>.2),hR=(250,-1080+14*sin(ph)),hL=(-215,-790),legs=(9*sin(ph),-9*sin(ph)),lift=(22*max(0,math.cos(ph)),22*max(0,-math.cos(ph))),lean=6+2*sin(ph*2),hrot=8+3*sin(ph))
      for t0,tx,c,dx,dy,r in((.5,'TRIM!','#ffd23d',300,-760,-8),(1.25,'BZZZ!','#7fe0ff',330,-640,7),(2.0,'PLIM!','#ff9fc0',270,-800,-5),(2.7,'TRIM!','#ffd23d',330,-700,8)):onom(F,M,u,x+h(dx,dx*.8),EY+dy,t0,tx,c,r)
    else:
      x0=h(890,890);M=cam(K(u,(0,h(1220,1030)),(.6,h(1250,1060)),(1.9,h(1600,1290))),h(1480,1400),K(u,(0,h(1.0,1.12)),(.6,h(1.0,1.12)),(1.9,h(.86,1.0))),shake=9*max(0,1-abs(u-1.42)/.18) if u>1.35 else 0,t=t)
      bg(F,M,t);sx=h(1150,1080);shadow(F,M,sx+20,EY-6,130,30);draw(F,shell,M@T(sx,EY+2)@S(.27)@T(-400,-390));KST(F,M,t,phone_=u>1.95,shk=4*(u<2.3))
      if u<.55:
        ph=(3.4+u)*math.pi/.52;x=x0+u*h(165,120);E_(F,M,t,x,EY,hd=5,bag=True,ph=True,phrot=8,hR=(250,-1080),hL=(-215,-790),legs=(9*sin(ph),-9*sin(ph)),lean=8,hrot=10)
      elif u<1.35:
        q=(u-.55)/.8;xs=x0+.55*h(165,120);E_(F,M,t,xs+(LYXF()-xs)*q,EY+(LYY-EY)*q-430*4*q*(1-q)*.55,hd=3,m=6,rot=90*ss(q),hL=(-300,-1450+80*sin(t*25)),hR=(330,-1480-80*sin(t*25)),gL='o',gR='o',legs=(-14*sin(t*22),14*sin(t*22)),noshadow=1)
      else:lying(F,M,t,.6*max(0,1-(u-1.35)))
      if u>=1.35:parts_(F,M,u-1.35,SND,LYXF()+790,LYY+90,45,760,3,1.7,.9,LYY+150);[draw(F,PUF,M@T(LYXF()+790+k*170,LYY+60-60*(u-1.35))@S((1.2+2*(u-1.35))*1.4,1+1.2*(u-1.35))@T(-64,-64),max(0,.55-(u-1.35)*.7)) for k in(-1.5,0,1.4)]
      if .6<u<1.95:q=(u-.6)/1.35;px=x0+240+(PH[0]-x0-240)*q;py=1450+(PH[1]-1450)*q-560*4*q*(1-q)*.8;draw(F,phone,M@T(px,py)@Ro(q*729)@S(.19)@T(-210,-380))
    if n=='walk' and u<.33:
      G=frame(a-1/FPS);F=cv2.addWeighted(F,ss(u/.33),G,1-ss(u/.33),0)
      return F
  elif n=='selfie':
    tired=t>V['e1b']-.1;fl=t>V['e1c']+.75;M=ce(t,p,.97);bg(F,M,t,3)
    E_(F,M,t,hd=5 if tired else 0,bag=True,ph=True,phrot=10+2*sin(t*1.7),hR=(K(t,(V['e1c']+.6,300),(V['e1c']+1.1,290)),K(t,(V['e1c']+.6,-1320),(V['e1c']+1.1,-1130))+8*sin(t*2)),gL='o',hL=(K(u,(.1,-230),(.5,-330),(2.6,-330),(3.1,-215)),K(u,(.1,-850),(.5,-1500),(2.6,-1500),(3.1,-830))+(30*sin(t*11) if .5<u<2.6 else 0)),hrot=(3+2*sin(t*2.5)) if not tired else (7+6*ss((t-V['e1c']-.6)/.6)),hoff=(0,14*fl),lean=3*tired)
  elif n=='sand':
    M=cam(h(1240,1075),h(1650,1430),h(1.08,.98)*(1+.06*p));bg(F,M,t);e=V['e2']+D['e2'];q=(t-e)/(b-e)
    if q>0:FIN(F,M,t,K(q,(0,h(2350,1900)),(1,h(1650,1500))),1405,.62)
    m,_=talk('E',t);lying(F,M,t,.5 if m else .15);parts_(F,M,(t%.5) if m>2 else -1,SND,LYXF()+800,LYY-60,5,300,int(t*2),1.4,.5,LYY+100)
    if q>0:draw(F,DARK,M@T(LYXF()+560,LYY-40)@S(8.5,3.6)@T(-128,-128),.62*ss(q))
  elif n=='look':
    M=cam(EX+h(30,0),h(1540,1500),h(1.75,1.55)*(1+.05*p));bg(F,M,t,3);up=ob((u-.15)/.4)*250;sc=.62
    yb=2010-up*1.0;w=u>1.1;r=5*sin(t*4)*(not w)
    edu(F,M,EX,yb+1345*sc,sc,hd=3 if w else 5,m=5 if w else 0,bl='' if w or (u>.65 and not .85<u<.97) else 'blink',sand=1 if not w else 1,hrot=r,headonly=True,hoff=(0,-35))
    draw(F,MND,M@T(EX,2015)@S(1.2,1.12)@T(-340,-270))
    parts_(F,M,u-.2,SND,EX,1850,40,650,7,1.6,.6,2050)
    if w:c_=(M@np.array([EX+230,1540,1]));tdraw(F,text('?!',190,'#ffffff','#ffd23d','#a3281c',.2),c_[0],c_[1],ob((u-1.1)/.25),12)
  elif n=='scream':
    wd=t<V['e3b']-.1
    if wd:
      M=cam((EX+CX)/2,h(1400,1370),h(.95,1.03),6,t);bg(F,M,t);FIN(F,M,t,CX,CY,1.0);BAG(F,M);j=max(0,sin(min(1,u/.5)*math.pi))*230;E_(F,M,t,y=EY-j,hd=3,sand=1,hL=(-330,-1560+40*sin(t*40)),hR=(340,-1560-40*sin(t*37)),gL='o',gR='o',legs=(8,-8),lift=(j*.1,j*.1),hrot=3*sin(t*50),bl='')
      M2=(M@np.array([EX,900,1]));tdraw(F,text('AAAH!',150,'#ffffff','#ff9d5c','#a3281c',.2),M2[0]+h(290,0),h(200,max(300,M2[1]-110)),ob(u/.25),-5+4*sin(t*35))
    else:M=ce(t,p,1.05)@T(4*sin(t*60),0);bg(F,M,t,3);E_(F,M,t,hd=3,sand=1,hL=(-190,-1010+25*sin(t*22)),hR=(200,-1010-25*sin(t*22)),gL='o',gR='o',hrot=2.5*sin(t*28),bl='')
  elif n=='emerge':
    M=cam(K(u,(0,CX-h(130,60)),(3.9,CX-h(60,10))),h(1230,1250),h(1.08,1.12)*(1+.12*ss(p)),shake=8*max(0,1-abs(u-1.1)/.3),t=t);bg(F,M,t)
    if u<1.0:FIN(F,M,t,CX,CY,1-.95*ss((u-.1)/.6))
    r=np.random.RandomState(2)
    for i in range(46):
      t0=r.uniform(0,1.1);q=(u-t0)/.45;x,s_=CX+r.normal(0,120),r.uniform(.12,.5)
      if 0<q<1 and u<1.5:draw(F,BUB,M@T(x,CY+10-55*q*s_*3)@S(s_*(.5+.5*q))@T(-64,-64))
    if u>=1.0:
      q=(u-1)/.6;dy=720*(1-ob(q));l=u>2.35 and u<3.85;hb=l and .55*abs(sin(u*13)) or 0;adj=K(u,(1.7,0),(2.0,1),(2.25,1),(2.5,0))
      C_(F,M,t,dy=dy-14*hb,m=int(2+4*abs(sin(u*13))) if l else (5 if u<1.7 else 1),bl='happy' if l else '',aR=K(u,(1.0,-20),(1.7,10),(2.0,-27),(2.25,-27),(2.6,RR)),aL=K(u,(1.0,10),(1.8,5),(2.5,RL)),hatr=adj*(8*sin(u*22)),hatl=60*max(0,1-abs(u-1.45)/.3),rot=5*sin(u*6)*l)
      parts_(F,M,u-1.0,DROP,CX,CY-10,95,1500,1,1.15,1.25);parts_(F,M,u-1.55,DROP,CX,CY-10,30,700,4,1.8,.8)
  elif n in('c1','c2','c3'):
    if n=='c1':
      if t<V['c1b']-.12:M=cc(t,p);bg(F,M,t,2.2);C_(F,M,t,aR=K(t,(V['c1']+1.9,RR),(V['c1']+2.3,20),(V['c1']+3.4,30),(V['c1']+3.9,RR)))
      else:M=two(V['c1b'],b,t);bg(F,M,t);C_(F,M,t,aL=-8+8*sin(t*4));BAG(F,M);E_(F,M,t,hd=5 if t>V['c1b']+1.6 else 3,sand=1,hL=(-190,-960),hR=(190,-960),hrot=2+1.5*sin(t*(20 if t<V['c1b']+1.6 else 2)))
    elif n=='c2':
      q=(t-V['c2b'])/D['c2b']
      if t<V['c2b']-.1:M=cc(t,p,1.05);bg(F,M,t,2.2);C_(F,M,t,aR=K(u,(.2,RR),(.5,-26),(1.4,-26),(1.7,RR)),hatr=5*sin(t*9)*(u>.4 and u<1.4))
      elif q<.40:M=two(a,b,t);bg(F,M,t);C_(F,M,t,aL=-5+7*sin(t*5));BAG(F,M);E_(F,M,t,hd=5,hrot=5)
      elif q<.60:
        M=cam(KX+h(-40,0),PH[1]+h(-10,20),h(2.0,1.9)*(1+.3*(q-.4)));bg(F,M,t,3);KST(F,M,t,shk=5*(sin(t*9)>-.2))
        for i in range(3):
          w=(t*1.1+i/3)%1;draw(F,HEART,M@T(PH[0]+h(70,60)+40*sin(w*5+i),PH[1]-60-190*w)@S(.10),(1-w)*.95)
      else:w=(q-.6)/.4;M=cam(K(w,(0,h(1300,1330)),(1,h(1560,1500))),h(1180,1130),h(.80,1.0)*(1-.02*w));bg(F,M,t);C_(F,M,t,aL=K(w,(0,RL),(.4,18)),aR=K(w,(0,RR),(.4,5)));BAG(F,M);KST(F,M,t);E_(F,M,t,hd=0,hrot=7)
    else:
      if t<V['c3b']-.15:M=cc(t,p*2);bg(F,M,t,2.2);s_=t-V['c3'];C_(F,M,t,aL=K(s_,(.4,RL),(.7,8+6*sin(t*14)),(1.9,8),(2.3,RL)),aR=K(s_,(2.4,RR),(2.8,45),(3.8,45),(4.2,RR)))
      elif t<V['c3c']-.12:M=cc(t,p,1.22);bg(F,M,t,3);C_(F,M,t,aL=RL)
      else:M=two(V['c3c'],b,t,dz=.09);bg(F,M,t);s_=t-V['c3c'];C_(F,M,t,aL=K(s_,(.8,RL),(1.4,-2),(4,-2),(4.8,RL)),aR=K(s_,(2.2,RR),(2.8,20)));BAG(F,M);E_(F,M,t,hd=5 if s_<2.2 else 0,hL=(-210,-840),gR='o',hR=(K(s_,(2.4,215),(3,320)),K(s_,(2.4,-840),(3,-1180))),hrot=5+2*sin(t*2))
  elif n in('e4','e5'):
    if n=='e4':
      if t<V['e4b']-.1:
        M=ce(t,p);bg(F,M,t,3);tap=u<.75;k=abs(sin(math.pi*(u-.065)/.17)) if tap else 0
        E_(F,M,t,hd=5 if u>.6 else 3,sand=1,gL='o',hL=(K(u,(.0,-235),(.75,-235),(1.1,-200))-60*k*(1-tap*0),K(u,(0,-1400),(.75,-1400),(1.2,-900))),hrot=(6*(1-k) if tap else 3*sin(t*3)),bl='blink' if (.8<u<.92 or 1.05<u<1.17) else '')
      else:M=two(V['e4b'],b,t);bg(F,M,t);C_(F,M,t,aL=-10+16*sin(t*9),m=2,bl='');BAG(F,M);s_=t-V['e4b'];E_(F,M,t,hd=3,gR='o',hR=(K(s_,(0,215),(.3,330)),K(s_,(0,-840),(.3,-1240),(1.1,-1240),(1.4,-1330))))
    else:M=ce(t,p*2,1.08);bg(F,M,t,3);E_(F,M,t,hd=3,gL='o',gR='o',hL=(-300,-1130),hR=(310,-1130),bl='')
  elif n=='e6':
    if u<.6:M=cam(KX,PH[1],h(2.0,1.9));bg(F,M,t,3);KST(F,M,t,shk=6);onom(F,M,u,PH[0]+h(160,120),PH[1]-110,.05,'BZZZ!','#7fe0ff',8)
    else:M=ce(t,p);bg(F,M,t,3);s_=t-V['e6'];E_(F,M,t,hd=5,gL='o',gR='o',hR=(K(s_,(-.1,220),(.2,350)),K(s_,(-.1,-850),(.2,-1200),(1,-1160),(1.3,-1330))),hL=(K(s_,(1,-210),(1.3,-330)),K(s_,(1,-850),(1.3,-1330))),hrot=4+3*sin(t*3))
  elif n=='jet':
    if u<1.6:
      M=cam(h(1730,1440),h(1420,1330),h(.9,1.0));bg(F,M,t);dp=K(u,(.1,0),(.5,1),(1.0,1),(1.5,0));C_(F,M,t,dy=200*dp,rot=-14*dp,m=2,bl='happy' if u>.5 else '',aL=RL,aR=RR)
      tx=CX+h(260,235);ta=K(u,(.25,0),(.5,1),(1.1,1),(1.5,0));draw(F,tailS,M@T(tx,CY+20+260*(1-ta))@Ro(K(u,(.5,-38),(.72,48),(1.0,20)))@S(.85)@T(-220,-240),1,(M@np.array([0,CY,1]))[1]);ring(F,M,tx,CY,90,t,ta)
      BAG(F,M);E_(F,M,t,hd=3,hrot=6,m=3 if u>.8 else 0);KST(F,M,t,shk=4*(u<1.3))
      parts_(F,M,u-.62,DROP,tx,CY-10,34,900,3,1.2)
      for i in range(120):
        q=(u-.68-i*.0052)/.72
        if 0<q<1:r=np.random.RandomState(i);x=tx+(PH[0]-tx)*q+r.normal(0,14+16*q);y=CY-60+(PH[1]-CY+60)*q-h(520,480)*4*q*(1-q)*.62+r.normal(0,14+16*q);draw(F,DROP,M@T(x,y)@S(r.uniform(.18,.5))@T(-64,-64),.95)
      parts_(F,M,u-1.38,DROP,*PH,30,650,8,1.6,.7,KY)
    else:
      w=u-1.6;M=cam(KX,PH[1]-h(150,60),h(1.65,1.75)*(1+.05*p),shake=5*(w<.9)*(1-w/.9),t=t);bg(F,M,t,3);off=w>.65;KST(F,M,t,on=not off and sin(t*50)>-.3,shk=9*(w<.65))
      parts_(F,M,w,DROP,*PH,40,700,9,1.8,.5,KY)
      if .1<w<.85:
        for i in range(5):
          if sin(t*40+i*2)>0:draw(F,ZAP,M@T(PH[0]+95*math.cos(i*1.26+int(w*9)),PH[1]+95*sin(i*1.26+int(w*9)))@Ro(i*50)@S(.42)@T(-64,-64))
      if off:
        q=w-.65;[draw(F,SMK,M@T(PH[0]+14*sin(i*2+t*3),PH[1]-85-i*16*min(1,q*3))@S(.35+.1*i)@T(-64,-64),.5*max(0,1-q/1.9)) for i in range(5)]
        draw(F,HEART,M@T(PH[0]+16*sin(t*2.2),PH[1]-90-h(170,190)*ss(q/1.6))@Ro(5*sin(t*2.5))@S(.44*ob(q/.7),.44*ob(q/.7))@T(-256,-330),min(1,q*4)*.96)
  elif n=='c4':
    if t<V['c4b']-.12:M=cc(t,p*1.5);bg(F,M,t,2.2);C_(F,M,t,aL=K(u,(.1,RL),(.5,5)),aR=K(u,(1.0,RR),(1.4,0)))
    else:
      M=two(V['c4b'],b,t,dz=.05);bg(F,M,t);s_=t-V['c4b'];j=abs(sin(s_*5))*70*(s_>.5);C_(F,M,t,aL=8+10*sin(t*9),aR=-5+10*sin(t*9+1),dy=-26*abs(sin(s_*5)),bl='happy' if s_>1.1 else '',m=int(round(talk('C',t)[0])) or (4 if s_>1.15 else 0));BAG(F,M)
      E_(F,M,t,y=EY-j,hd=0,m=int(3+2*sin(t*14)) if s_>.7 else 1,bl='happy' if s_>.6 else '',gL='o',gR='o',hL=(K(s_,(.4,-215),(.75,-330)),K(s_,(.4,-840),(.75,-1560+30*sin(t*12)))),hR=(K(s_,(.4,215),(.75,340)),K(s_,(.4,-840),(.75,-1560-30*sin(t*12)))),lift=(j*.12,j*.12))
      parts_(F,M,s_-D['c4b']-.05,DROP,CX,CY,60,1200,12,1.4)
  else:
    M=cam(h(1500,1420),h(1250,1180),h(.80,1.0)*(1.06-.06*ss(p)));bg(F,M,t);C_(F,M,t,aR=0+16*sin(t*8),aL=-20,m=3,bl='happy' if 1<u<2 else '');BAG(F,M);KST(F,M,t,on=False);E_(F,M,t,hd=0,m=3,gR='o',hR=(330+40*sin(t*8),-1530),hrot=4*sin(t*3))
    tdraw(F,text('Continua...',h(170,165),'#fff7d6','#ffc23d','#c2451f',.18,16,'#7a2412'),W/2,h(200,430),ob((u-.35)/.5),-3)
    q=(u-2.7)/.7
    if q>0:
      r=int((1-ss(q))*h(1150,1150));m=np.zeros((H,W),np.uint8);cv2.circle(m,(W//2,int(H*h(.6,.62))),r,255,-1,cv2.LINE_AA) if r>0 else 0;F=cv2.multiply(F,cv2.cvtColor(m,cv2.COLOR_GRAY2BGR),scale=1/255.)
  F=cv2.multiply(F,VIG,scale=1/255.)
  if FM=='V':caption(F,t)
  return F
def render(f,i,o,out):
  setf(f);tmp=out.replace('.mp4','.tmp.mp4')
  p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','1',tmp],stdin=subprocess.PIPE)
  for n in range(i,o):p.stdin.write(frame((n+.01)/FPS).tobytes())
  p.stdin.close()
  if p.wait()==0:import os;os.rename(tmp,out)
if __name__=='__main__':
  if sys.argv[1]=='full':
    setf(sys.argv[2]);cv2.imwrite(sys.argv[4],frame(float(sys.argv[3])))
  elif sys.argv[1]=='all':
    for n,a,b in SH:render(sys.argv[2],round(a*FPS),round(b*FPS),f'out/{sys.argv[2]}_{n}.mp4');print(n,flush=True)
  elif sys.argv[1]=='r':render(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5])
  else:
    import time
    setf(sys.argv[2]);ims=[];z=time.time()
    for q in sys.argv[3:]:
      n,d=q.split('+') if '+' in q else (q,'0');t=(V[n] if n in V else A[n])+float(d);i=frame(t);ims.append(cv2.resize(i,(640,360) if FM=='H' else (304,540),interpolation=cv2.INTER_AREA));cv2.putText(ims[-1],q,(6,16),0,.5,(255,255,255),1)
    print((time.time()-z)/len(ims),'s/quadro',FONT);c=3 if FM=='H' else 7
    while len(ims)%c:ims.append(ims[0]*0)
    cv2.imwrite(f'out/t{FM}.jpg',np.vstack([np.hstack(ims[k:k+c]) for k in range(0,len(ims),c)]))

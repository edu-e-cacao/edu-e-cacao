"""bonecos 2D do ep. 1 com a interface usada no motor novo"""
import sys,os,math;sys.path.insert(0,'/home/claude/ep1');sys.path.insert(0,'/home/claude/ep2');sys.path.insert(0,'/home/claude/ser');os.chdir('/home/claude/ep1')
import numpy as np,cv2
import scene as s,ep,rig,tl
from scene import *
R0=dict(hL=(-215,-845),hR=(215,-845),gL='f',gR='f')
o,f_='o','f'
G=dict(rest={},openR=dict(hR=(330,-1190),gR=o),openL=dict(hL=(-330,-1190),gL=o),both=dict(hL=(-315,-1130),hR=(320,-1130),gL=o,gR=o),pointR=dict(hR=(345,-1230),gR=o),you=dict(hR=(285,-1190),gR=o),up1=dict(hR=(300,-1330),gR=o),
 think=dict(hR=(205,-1160)),cheer=dict(hL=(-320,-1500),hR=(330,-1500),gL=o,gR=o),hips=dict(hL=(-185,-820),hR=(185,-820)),scared=dict(hL=(-310,-1340),hR=(320,-1340),gL=o,gR=o),thumb=dict(hR=(300,-1230)),brush=dict(hR=(200,-1190)),hold=dict(hR=(280,-1080)),phone=dict(hR=(270,-1230)),nose=dict(hR=(200,-1190)),hug=dict(hL=(80,-1010),hR=(-60,-1040)))
def EDU(F,M,t,x=-1.5,yaw=0,g=None,z0=0.,k=1.,wob=1.,sh=1,wx=None,wy=None,**p):
  v=lambda n,d=None:(p[n](t) if callable(p.get(n)) else p.get(n,d))
  q=float(K(t,(g[1],0.),(g[1]+.28,1.),(g[2]-.22,1.),(g[2]+.08,0.))) if g else 0;T_={**R0,**G[g[0] if g else 'rest']};m=talk('E',t)[0]
  mix=lambda a,b,w:(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q+(16*sin(t*5.2+w)*q*wob if b[1]<-1000 else 0));kw=dict(hL=mix(R0['hL'],T_['hL'],0),hR=mix(R0['hR'],T_['hR'],1),gL=T_['gL'] if q>.1 else 'f',gR=T_['gR'] if q>.1 else 'f')
  if 'pose' in p:kw=v('pose')
  op=v('open',None);sad=v('sad',0);br=v('brow',0) or 0
  if op is not None and m<=0:m=op*5
  hd=5 if sad else 3 if (g and g[0]=='scared') or br>=1 else 0;hd=p.get('hd',hd)
  h_=v('head',(0,0,0));bl=p.get('bl','')
  if v('blink',0) or (not bl and (t%3.1)<.13):bl='blink'
  X,Y=wx(x),wy(z0)
  if sh:s.shadow(F,M,wx(x)+8,wy(0)-3,240*k,44*k)
  b=sin(t*2.6);kk=dict(legs=v('legs',(0,0)),lift=v('lift',(0,0)));rig.edu(F,M,X,Y,.505*k,hd=hd,m=int(round(max(0,m))),bl=bl,hrot=2.2*sin(t*1.9)+m*.7*sin(t*7)+h_[2]*.8,sq=v('sq',1+.006*b),hoff=(0,2*b-m*1.2),lean=v('lean',0)*.8,**kk,**kw)
CG=dict(wave=(-42,12),both=(0,34),L=(12,90),cheer=(12,2),point=(-42,42),down=(-60,100),scared=(16,0),hip=(-60,104),hug=(-10,60))
def CAC(F,M,t,x=1.6,yaw=0,g=None,z0=.10,k=.95,sh=1,clipz=None,hop=None,wx=None,wy=None,**p):
  v=lambda n,d=None:(p[n](t) if callable(p.get(n)) else p.get(n,d));m=talk('C',t)[0]
  a,b=RL,RR
  if g:q=float(K(t,(g[1],0.),(g[1]+.3,1.),(g[2]-.25,1.),(g[2]+.1,0.)));a+=(CG[g[0]][0]-a)*q;b+=(CG[g[0]][1]-b)*q
  w=5+5*(1 if g else 0);a+=w*sin(t*(5 if g else 2));b+=w*sin(t*(5 if g else 2)+1)
  op=v('open',None);m=op*5.5 if (op is not None and m<=0) else m;bl=p.get('bl','')
  if v('blink',0) or (not bl and ((t+1.3)%3.7)<.13):bl='blink'
  h_=v('head',(0,0,0));z=z0+.05*sin(t*2.6)+(hop(t) if hop else 0);X,Y=wx(x),wy(z+.62)
  if sh:s.shadow(F,M,wx(x)+8,wy(0)-3,220*k,40*k,.4)
  S0=.60*k
  if clipz is not None:
    F0=F.copy();yy=int((M@np.array([0,wy(clipz),1]))[1])
  rig.cacao(F,M,X,Y,S0,rot=2*sin(t*1.5)+m*.5*sin(t*6)+v('rot',0),m=int(round(max(0,m))),bl=bl,aL=a if v('aL') is None else v('aL'),aR=b if v('aR') is None else v('aR'),clip=False,hatr=h_[2],sq=v('sq',1))
  if clipz is not None and yy<F.shape[0]:F[max(0,yy):]=F0[max(0,yy):]

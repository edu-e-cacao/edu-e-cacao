import cv2,numpy as np,math,cairocffi as C
from functools import lru_cache
cv2.setNumThreads(1)
P='/home/claude/ep1/parts/';R='/home/claude/ep1/r3d/'
def T(x,y):return np.array([[1,0,x],[0,1,y],[0,0,1]],float)
def S(a,b=None):return np.diag([a,a if b is None else b,1.])
def Ro(d):
  r=math.radians(d);c,s=math.cos(r),math.sin(r);return np.array([[c,-s,0],[s,c,0],[0,0,1]])
class Spr:
  def __init__(s,img,rim=0,tint=None):
    im=img.astype(np.float32);a=im[...,3:]/255
    if tint is not None:im[...,:3]*=np.array(tint,np.float32)
    if rim:
      al=a[...,0];k=max(6,int(.011*max(al.shape)));sh=np.roll(np.roll(al,-k,1),k//2,0);r=np.clip(al-sh,0,1);r=cv2.GaussianBlur(r,(0,0),k*.6)*rim
      im[...,:3]+=(255-im[...,:3])*0+r[...,None]*np.array([70,150,255],np.float32)
    im[...,:3]=np.clip(im[...,:3],0,255)*a;im=np.clip(im,0,255).astype(np.uint8)
    im=cv2.copyMakeBorder(im,8,8,8,8,cv2.BORDER_CONSTANT,value=(0,0,0,0));s.m=[im]
    while min(s.m[-1].shape[:2])>24:s.m.append(cv2.resize(s.m[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    s.h,s.w=img.shape[:2]
def draw(F,sp,M,al=1.,clip=None,add=False):
  H,W=F.shape[:2];sc=math.sqrt(abs(M[0,0]*M[1,1]-M[0,1]*M[1,0]))
  if sc<1e-3 or al<=.003:return
  l=min(len(sp.m)-1,max(0,int(math.floor(-math.log2(sc)+.15))));im=sp.m[l];k=sp.m[0].shape[1]/im.shape[1];ky=sp.m[0].shape[0]/im.shape[0]
  A=M@T(-8,-8)@S(k,ky);h,w=im.shape[:2];c=A@np.array([[0,w,w,0],[0,0,h,h],[1,1,1,1.]])
  x0,x1=max(0,int(c[0].min())),min(W,int(c[0].max())+2);y0,y1=max(0,int(c[1].min())),min(H,int(c[1].max())+2)
  if clip is not None:y1=min(y1,int(clip)); 
  if x1<=x0 or y1<=y0:return
  A=T(-x0,-y0)@A;o=cv2.warpAffine(im,A[:2],(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)
  if al<1:o=cv2.convertScaleAbs(o,alpha=al)
  roi=F[y0:y1,x0:x1]
  if add:F[y0:y1,x0:x1]=cv2.add(roi,o[...,:3]);return
  ia=cv2.cvtColor(255-o[...,3],cv2.COLOR_GRAY2BGR)
  F[y0:y1,x0:x1]=cv2.add(cv2.multiply(roi,ia,scale=1/255.),o[...,:3])
def rd(p):return cv2.imread(p,-1)
def surf(w,h):
  s=C.ImageSurface(C.FORMAT_ARGB32,w,h);return s,C.Context(s)
def arr(s):
  return np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_stride()//4,4).copy()
def over(img,o): # o premult cairo; img straight rgba
  a=o[...,3:]/255.;img[...,:3]=np.clip(img[...,:3]*(1-a)+o[...,:3],0,255);return img
def hx(c,a=1):c=c.lstrip('#');return tuple(int(c[i:i+2],16)/255 for i in(0,2,4))+(a,)
TW=(.90,.97,1.03) # luz quente
def smo(a,k=7):return np.clip((cv2.GaussianBlur(a,(0,0),k)-105)*6,0,255)
# ---- cabecas
def fillreg(im,mask,col,f=7):
  m=cv2.GaussianBlur(mask,(0,0),f).astype(np.float32)[...,None]/255;im[...,:3]=im[...,:3]*(1-m)+np.array(col,np.float32)*m;return im
def poly(shape,pts):
  m=np.zeros(shape[:2],np.uint8);cv2.fillPoly(m,[np.array(pts,np.int32)],255,cv2.LINE_AA);return m
def eyes(shape,E,g=1.):
  m=np.zeros(shape[:2],np.uint8)
  for x,y,a,b in E:cv2.ellipse(m,(x,y),(int(a*g),int(b*g)),0,0,360,255,-1,cv2.LINE_AA)
  return m
HD={0:dict(E=[(227,345,64,56),(447,360,58,54)],erase=[(222,503),(330,528),(440,510),(425,545),(335,562),(240,545)],mc=((235,510),(428,516)),sag=14,mus=512,maxd=78),
    3:dict(E=[(192,322,68,58),(400,335,64,56)],erase=None,mc=((192,556),(343,558)),sag=-52,maxd=58),
    5:dict(E=[(186,342,62,54),(392,354,60,52)],erase=[(195,556),(212,524),(272,516),(335,522),(358,560),(275,556)],mc=((212,550),(340,556)),sag=-24,maxd=58)}
def mouth(c,a,b,sag,dep,shark=False):
  mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2;w=b[0]-a[0]
  def top():c.curve_to(a[0]+w*.3,a[1]+sag*1.33,b[0]-w*.3,b[1]+sag*1.33,*b)
  if dep<7:
    c.move_to(*a);top();c.set_line_width(9 if shark else 7);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgba(*hx('#2a0c10' if shark else '#5a2018'));c.stroke();return
  c.move_to(*a);top();k=(max(sag,0)+dep)*1.33+(0 if sag>0 else sag)
  c.curve_to(b[0]-w*.08,b[1]+k*.85,a[0]+w*.08,a[1]+k*.85,*a);c.close_path();pt=c.copy_path()
  g=C.LinearGradient(0,my,0,my+k);g.add_color_stop_rgba(0,*hx('#2b0508'));g.add_color_stop_rgba(1,*hx('#6b1518'));c.set_source(g);c.fill()
  c.save();c.append_path(pt);c.clip()
  c.save();c.translate(mx+w*.02,my+k*.72);c.scale(w*.27,max(6,dep*.32));c.arc(0,0,1,0,7);c.restore()
  g=C.RadialGradient(mx,my+k*.5,2,mx,my+k*.7,w*.35);g.add_color_stop_rgba(0,*hx('#ff7d70'));g.add_color_stop_rgba(1,*hx('#cf3a35'));c.set_source(g);c.fill()
  if shark:
    n=6
    for i in range(n):
      t=(i+.75)/(n+.5);u=1-t;x=u**3*a[0]+3*u*u*t*(a[0]+w*.3)+3*u*t*t*(b[0]-w*.3)+t**3*b[0];y=u**3*a[1]+3*u*u*t*(a[1]+sag*1.33)+3*u*t*t*(b[1]+sag*1.33)+t**3*b[1]
      c.save();c.translate(x,y-3);c.scale(w*.08,min(w*.075,dep*.4)*(.75+.5*math.sin(math.pi*t)));c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(1,1,1,1);c.fill()
  else:
    th=min(24,dep*.4) if sag>0 else min(14,dep*.3);c.move_to(a[0]+4,a[1]-12);c.line_to(*a);top();c.line_to(b[0],b[1]-60);c.line_to(a[0],a[1]-60);c.close_path()
    c.move_to(*a);top();c.set_line_width(th*2);c.set_source_rgba(*hx('#fffaf4'));c.stroke()
  c.restore();c.append_path(pt);c.set_line_width(4);c.set_source_rgba(*hx('#5a1512',.75));c.stroke()
@lru_cache(None)
def headbase(i):
  im=rd(P+f'head{i}.png').astype(np.float32);h,w=im.shape[:2]
  m=np.zeros((h,w),np.uint8);cv2.rectangle(m,(78 if i==0 else 58,0),({0:560,3:530}.get(i,515),h),255,-1)
  r=70;x0,y0,x1,y1={3:(22,318,562,520),5:(8,296,w-6,512)}.get(i,(0,290,w-1,515))
  cv2.rectangle(m,(x0+r,y0),(x1-r,y1),255,-1);cv2.rectangle(m,(x0,y0+r),(x1,y1-r),255,-1)
  for x in(x0+r,x1-r):
    for y in(y0+r,y1-r):cv2.circle(m,(x,y),r,255,-1,cv2.LINE_AA)
  if i==3:
    m[:, :22]=np.minimum(m[:, :22],0);cv2.fillPoly(m,[np.array([(533,225),(576,225),(576,345),(536,345)])],0);cv2.fillPoly(m,[np.array([(0,220),(56,220),(52,308),(0,318)])],0)
  im[...,3]=np.minimum(im[...,3],cv2.GaussianBlur(m,(0,0),1.5));d=HD[i]
  sk=np.median(im[575:590,(290 if i==0 else 235):(330 if i==0 else 250),:3].reshape(-1,3),0) if i!=3 else np.median(im[600:612,230:290,:3].reshape(-1,3),0)
  if i==3:
    e=np.zeros((h,w),np.uint8);cv2.ellipse(e,(266,550),(84,60),0,0,360,255,-1);fillreg(im,e,sk,6)
  else:fillreg(im,poly(im.shape,d['erase']),sk,4)
  return im
def lids(im,E,col,mode,lw=9,lc='#2a1712'):
  im=fillreg(im,eyes(im.shape,E,1.06),col,3) if col is not None else im
  s,c=surf(im.shape[1],im.shape[0]);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(lw);c.set_source_rgba(*hx(lc))
  for x,y,a,b in E:
    if mode=='happy':c.move_to(x-a*.8,y+b*.25);c.curve_to(x-a*.4,y-b*.65,x+a*.4,y-b*.65,x+a*.8,y+b*.25)
    else:c.move_to(x-a*.85,y+b*.1);c.curve_to(x-a*.4,y+b*.6,x+a*.4,y+b*.6,x+a*.85,y+b*.1)
    c.stroke()
  return over(im,arr(s))
@lru_cache(None)
def head(i,o,bl='',sand=0):
  im=headbase(i).copy();d=HD[i]
  if bl:im=lids(im,d['E'],np.median(im[395:408,190:240,:3].reshape(-1,3),0) if i==0 else np.median(im[388:400,180:230,:3].reshape(-1,3),0),bl)
  s,c=surf(im.shape[1],im.shape[0]);a,b=d['mc'];mouth(c,a,b,d['sag'],o/6*d['maxd'])
  if sand:
    rg=np.random.RandomState(3)
    for k in range(230):
      x,y=(rg.normal(330,55),rg.normal(440,30)) if k<110 else (rg.uniform(120,520),rg.uniform(470,650)) if k<190 else (rg.uniform(150,480),rg.uniform(60,200))
      c.arc(x,y,rg.uniform(2,6.5),0,7);c.set_source_rgba(*hx(['#e8bd80','#d6a463','#f6d6a2'][k%3]));c.fill()
  im=over(im,arr(s));return Spr(im,.55,TW)
# ---- cacao
SE=[(297,304,60,62),(552,261,63,66)]
@lru_cache(None)
def sharkbase():
  im=rd(P+'sharkbody.png').astype(np.float32);im[...,3]=smo(cv2.erode(im[...,3],np.ones((3,3)),iterations=5));h,w=im.shape[:2]
  L=poly(im.shape,[(0,300),(120,340),(193,462),(232,520),(288,568),(284,640),(276,700),(200,720),(0,600)])
  Rr=poly(im.shape,[(880,100),(740,100),(712,330),(690,420),(655,495),(672,560),(712,616),(880,560)])
  aL=im.copy();aL[...,3]=np.minimum(aL[...,3],L);aR=im.copy();aR[...,3]=np.minimum(aR[...,3],Rr)
  for a,(cx,cy),tip,sm_ in((aL,(262,602),(45,400),(200,590)),(aR,(712,556),(835,170),(735,470))): # raiz arredondada
    m=np.zeros((h,w),np.uint8);cv2.line(m,(cx,cy),tip,255,150,cv2.LINE_AA);e=a[...,3]<200;rt=np.zeros((h,w),np.uint8);cv2.circle(rt,(cx,cy),75 if cx<400 else 58,255,-1,cv2.LINE_AA)
    co=np.median(im[sm_[1]-12:sm_[1]+12,sm_[0]-12:sm_[0]+12,:3].reshape(-1,3),0);al=np.minimum(a[...,3],m);k=cv2.GaussianBlur((al>200).astype(np.float32),(0,0),9);k=np.clip(k*2-1,0,1)
    rr=(rt>0)[...,None];a[...,:3]=np.where(rr,a[...,:3]*k[...,None]+co*(1-k[...,None]),a[...,:3]);a[...,3]=cv2.GaussianBlur(np.maximum(al,rt),(0,0),1.5)
  im[...,3]=np.where((L>127)|(Rr>127),0,im[...,3]);im[...,3]=cv2.GaussianBlur(im[...,3],(0,0),1.5)
  m=poly(im.shape,[(262,400),(280,388),(330,408),(440,414),(530,392),(585,345),(612,338),(618,370),(600,430),(550,510),(450,545),(360,520),(300,460)])
  q=cv2.resize(im[...,:3],None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA).astype(np.uint8);mq=(cv2.resize(m,(q.shape[1],q.shape[0]))>10).astype(np.uint8)
  q=cv2.inpaint(q,mq,5,cv2.INPAINT_TELEA);q=cv2.GaussianBlur(q,(0,0),7);fl=cv2.resize(q,(w,h)).astype(np.float32)
  mm=cv2.GaussianBlur(m,(0,0),5)[...,None]/255.;im[...,:3]=im[...,:3]*(1-mm)+fl*mm
  return im,Spr(aL,.4,TW),Spr(aR,.6,TW)
@lru_cache(None)
def _sh():
  im=sharkbase()[0].copy();h,w=im.shape[:2];m=eyes(im.shape,SE,1.13);q=cv2.resize(im[...,:3],None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA).astype(np.uint8)
  q=cv2.inpaint(q,(cv2.resize(m,(q.shape[1],q.shape[0]))>5).astype(np.uint8),6,cv2.INPAINT_TELEA);q=cv2.GaussianBlur(q,(0,0),4);f=cv2.resize(q,(w,h)).astype(np.float32);k=cv2.GaussianBlur(m,(0,0),3)[...,None]/255.
  im[...,:3]=im[...,:3]*(1-k)+f*k;return im
def shut():return _sh().copy()
@lru_cache(None)
def shark(o,bl=''):
  im=sharkbase()[0].copy()
  if bl:
    im=lids(shut(),SE,None,bl,12,'#0b2140')
  s,c=surf(im.shape[1],im.shape[0]);mouth(c,(292,402),(592,358),46,o/6*112,True);return Spr(over(im,arr(s)),.55,TW)
# ---- corpo do Edu
def lim(n):
  i=rd(P+n+'.png').astype(np.float32);i[...,3]=smo(i[...,3]);return i
_p=lim('pants');_g=np.arange(_p.shape[1])[None];_y=np.arange(_p.shape[0])[:,None]
def msk(im,m):i=im.copy();i[...,3]=np.minimum(i[...,3],cv2.GaussianBlur((m*255).astype(np.uint8),(0,0),1));return i
hips=Spr(msk(_p,poly(_p.shape,[(0,0),(760,0),(760,105),(530,118),(450,205),(200,205),(110,118),(0,105)])>0),0,TW)
legL=Spr(msk(_p,(_y>95)&(_g<326)),.5,TW);legR=Spr(msk(_p,(_y>95)&(_g>=322)),.5,TW)
_s=lim('shirt');sm=poly(_s.shape,[(0,0),(128,0),(135,60),(150,250),(140,300),(0,320)])>0;sm2=poly(_s.shape,[(628,0),(500,0),(493,60),(478,250),(488,300),(628,320)])>0
torso=Spr(msk(_s,~(sm|sm2)),0,TW)
_sc=np.median(_s[150:220,170:230,:3].reshape(-1,3),0)
def slv(m,cx):
  i=msk(_s,m);q=np.zeros(m.shape,np.uint8);cv2.circle(q,(cx,112),50,255,-1,cv2.LINE_AA);q=np.where(i[...,3]>200,0,q);i[...,:3]=np.where(q[...,None]>0,_sc,i[...,:3]);i[...,3]=np.maximum(i[...,3],q);return Spr(i,0,TW)
slL=slv(sm,160);slR=slv(sm2,470)
def capsule(L=200,w0=86,w1=66):
  s,c=surf(L+120,120)
  for f,cl in((1,'#c9713f'),(.9,'#e08a55'),(.74,'#f0a06c'),(.42,'#fbb588'),(.2,'#ffc59c')):
    a,b=w0/2*f,w1/2*f;yy=60-(1-f)*9;c.arc(60,yy,a,math.pi/2,-math.pi/2);c.line_to(60+L,yy-b);c.arc(60+L,yy,b,-math.pi/2,math.pi/2);c.close_path();c.set_source_rgba(*hx(cl));c.fill()
  i=arr(s).astype(np.float32);i=cv2.GaussianBlur(i,(0,0),2.2);a=np.maximum(i[...,3:],1);i[...,:3]=np.clip(i[...,:3]*255/a,0,255);return Spr(i,.35,TW)
fore=capsule()
U=rd(P+'up_rgba.png')
def crop(x0,y0,x1,y1):
  p=U[y0*4:y1*4,x0*4:x1*4].astype(np.float32);nl,lab,st,_=cv2.connectedComponentsWithStats((p[...,3]>40).astype(np.uint8));k=1+np.argmax(st[1:,4]);p[...,3][lab!=k]=0;p[...,3]=cv2.GaussianBlur(cv2.erode(p[...,3],np.ones((3,3)),iterations=2),(0,0),1.5);return p
fist=Spr(crop(273,830,318,889),.4,TW);opn=Spr(crop(355,588,412,664),.4,TW)
print('hands',fist.w,fist.h,opn.w,opn.h) if __name__=='__main__' else None
hat=Spr(rd(R+'hat.png'));pack=Spr(rd(R+'pack.png'));phone=Spr(rd(R+'phone.png'));phoff=Spr(rd(R+'phone_off.png'));castle=Spr(rd(R+'castle.png'));shell=Spr(rd(R+'shell.png'))
clouds=[Spr(rd(R+f'cloud{i}.png')) for i in range(4)]
finS=Spr(lim('fin'),.6,TW);tailS=Spr(lim('tail'),.6,TW)
def ang(x,y):return math.degrees(math.atan2(y,x))
def ik(sx,sy,tx,ty,l1,l2,side):
  dx,dy=tx-sx,ty-sy;d=max(30,min(math.hypot(dx,dy),(l1+l2)*.995));a=math.atan2(dy,dx);b=math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d))));a1=a+side*b
  ex,ey=sx+l1*math.cos(a1),sy+l1*math.sin(a1);return ex,ey,sx+d*math.cos(a),sy+d*math.sin(a)
def edu(F,cam,x,y,s,rot=0,hd=0,m=0,bl='',sand=0,hL=(-230,-800),hR=(230,-800),gL='f',gR='f',legs=(0,0),lift=(0,0),hrot=0,hoff=(0,0),lean=0,bag=False,ph=False,phrot=0,sq=1,headonly=False,phon=phone):
  B=cam@T(x,y)@Ro(rot)@S(s*(2-sq),s*sq);Bu=B@T(0,-860)@Ro(lean)@T(0,860)
  J={-1:(-137,-1262),1:(151,-1262)}
  def arm(side):
    sx,sy=J[side];tx,ty=hL if side<0 else hR;g=gL if side<0 else gR
    ex,ey,hx_,hy=max((ik(sx,sy,tx,ty,178,205,q) for q in(1,-1)),key=lambda v:v[1]+.7*side*v[0])
    a=ang(hx_-ex,hy-ey);L=math.hypot(hx_-ex,hy-ey)
    draw(F,fore,Bu@T(ex,ey)@Ro(a)@S(L/200,.93)@T(-60,-60))
    if ph and side>0:draw(F,phon,Bu@T(hx_+math.cos(math.radians(a))*62,hy+math.sin(math.radians(a))*62)@Ro(phrot)@S(.34)@T(-210,-470))
    if g=='f':draw(F,fist,Bu@T(hx_,hy)@Ro(a+90)@S(.74*(1 if side>0 else -1),.74)@T(-90,-190))
    else:draw(F,opn,Bu@T(hx_,hy)@Ro(a+90-20*(1 if side>0 else -1))@S(.74*(1 if side>0 else -1),.74)@T(-88,-235))
    if side<0:sp,cx,base=slL,160,ang(95-160,265-112)
    else:sp,cx,base=slR,470,ang(535-470,265-112)
    draw(F,sp,Bu@T(sx,sy)@Ro(ang(ex-sx,ey-sy)-base)@S(.93)@T(-cx,-112))
  if bag:draw(F,pack,Bu@T(20,-1130)@S(1.12)@T(-400,-480))
  if not headonly:
    for sp,(px,py),r,dy in((legL,(225,130),legs[0],lift[0]),(legR,(415,130),legs[1]+9,lift[1])):
      draw(F,sp,B@T((px-318)*.9,-900+(py-20)*.9-dy)@Ro(r)@S(.9)@T(-px,-py))
    draw(F,hips,B@T(0,-900)@S(.9)@T(-318,-20))
    draw(F,fore,Bu@T(8,-1290)@Ro(-90)@S(.55,1.25)@T(-60,-60))
    up=[hL[1]<-1420,hR[1]<-1420]
    if up[0]:arm(-1)
    if up[1]:arm(1)
    draw(F,torso,Bu@T(0,-862)@S(.95,.95)@T(-308,-540))
    if not up[0]:arm(-1)
    if not up[1]:arm(1)
  draw(F,head(hd,m,bl,sand),Bu@T(5+hoff[0],-1345+hoff[1])@Ro(hrot)@S(.74)@T(-(315 if hd==0 else 285),-630))
def cacao(F,cam,x,y,s,rot=0,m=0,bl='',aL=0,aR=0,hatr=0,hatl=0,sq=1,clip=True,dy=0):
  B=cam@T(x,y+dy)@Ro(rot)@S(s*(2-sq),s*sq)@T(-470,-830);wl=(cam@np.array([x,y,1]))[1]
  def body(c,al):
    draw(F,sharkbase()[1],B@T(262,625)@Ro(aL)@T(-262,-625),al,c);draw(F,sharkbase()[2],B@T(690,545)@Ro(aR)@T(-690,-545),al,c);draw(F,shark(m,bl),B,al,c)
  body(wl if clip else None,1)
  draw(F,hat,B@T(424,150-hatl)@Ro(-13+hatr)@S(.66)@T(-450,-395))

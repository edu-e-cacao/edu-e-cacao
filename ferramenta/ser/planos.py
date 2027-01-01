import math,numpy as np,cv2
def make(G):
  globals().update({k:v for k,v in G.items() if not k.startswith('__')});return new
COL=[('#ffd23d','#a3441c','#6e2a10'),('#bfe9ff','#17689c','#0c3d5e'),('#c9ffb0','#1b6b3a','#0f4626'),('#ffc2d6','#b52c63','#6f1539')]
def _barb(c):
  c.move_to(60,20);c.curve_to(40,150,90,260,200,300);c.curve_to(215,380,205,430,190,470);c.curve_to(250,440,265,360,262,300);c.curve_to(370,250,400,150,372,20);c.curve_to(330,110,280,130,216,120);c.curve_to(150,130,100,110,60,20);c.close_path()
  g=C.LinearGradient(0,0,0,460);g.add_color_stop_rgba(0,*hx('#4a2c1c'));g.add_color_stop_rgba(1,*hx('#2a1710'));c.set_source(g);c.fill()
  c.set_line_width(7);c.set_source_rgba(*hx('#6b442c'))
  for x in(110,160,216,270,325):c.move_to(x,150);c.curve_to(x+6,200,x-4,230,x+(216-x)*.3,275);c.stroke()
_B=[]
def GL(F,x,y,k,al=.55):draw(F,GLOW,T(x,y)@Sc(k)@T(-64,-64),al,add=True)
def P(F,n,x,y,h_,r=0,fx=1,sq=1,al=1):put(F,I3,n,x,y,h_,r,al,.5,fx,sq)
CL='#d9f6ff','#1479b8','#0c4f7d'
def duo(F,t,e,**k):ep.duo(F,t,e,**k)
def ground(F,t,room,cx=.0,z=.95,p=0,shk=0):
  M=cam(cx,2.16,z*(1+.03*p),shk,t)
  if isb(room):
    M=s.cam(1500+cx*205+20,1400,z*.90*(1+.03*p),shk,t)@T(OFFX,OFFY)
  bg(F,M,room,t);return M
def cc_(F,M,t,room,x=1.9,g=None,**k):
  """cacao: no mar se for praia, flutuando se for casa"""
  if isb(room):
    aL,aR=X2.CG[g[0]] if g and g[1]<=t<g[2] else (RL,RR);q=5*sin(t*5);kk=dict(aL=aL+q,aR=aR+q)
    if k.get('open') is not None:kk['m']=int(round(5*k['open']))
    if k.get('bl'):kk['bl']=k['bl']
    CW(F,M,t,**kk)
  else:CAC(F,M,t,x,g=g,**k)
RL,RR=-42,96
def new(F,e,t,n,k,u,du,p,i,w,va,vb,v,af,room):
  a=e['act'];f_=v/(vb-va);W,H=1920,1080;sp=(w=='E');spc=(w=='C');hop=lambda t:.16*abs(sin(t*6))
  if isb(room):ep.plate('cove' if room.startswith('cove') else 'beach')
  gE=ep.ge(t,va,vb,i) if w=='E' else {};gC=ep.cg(t,va,vb,i) if w=='C' else {}
  if n=='crab' and isb(room) or n=='five':
    if n=='crab':old(F,e,t);return True
  if n=='item' and k[1]=='brush' and 0:return
  if n=='item':
    duo(F,t,e,ck=dict(gC,**(dict(bl='happy') if w!='C' else {})),ek=gE);z=float(ob((u-.1)/.4));GL(F,960,560,9*z);hh={'brush':170,'shell':330,'bolo':520,'copo':520,'bottle':520,'protetor':560,'medalha':580,'doce':430,'violao':600,'chocalho':560,'flauta':250,'dorminhoco':470,'ovo':190,'hat':290,'tartaruga':300,'borboleta':400,'fases':210,'glasses':130,'luabalde':540,'foguete':600,'arcoiris':430,'sol':520,'nuvem':520}.get(k[1],440)
    P(F,k[1],960,570+10*sin(t*2.4),hh*z+1,5*sin(t*2.6));lab(F,960,165,' '.join(k[2:]),118,u-.5,COL[i%4][0],COL[i%4][1],-2,11,COL[i%4][2]);ep_sp(F,t,u)
  elif n in('steps3','list'):
    duo(F,t,e,ck=gC,ek=gE);it=a[len(n)+1:].split('|');m_=len(it)
    for q,x in enumerate(it):
      z=v-(vb-va)*(.12+.80*q/m_)
      if z>0:c=COL[q%4];lab(F,960,540+(q-(m_-1)/2)*(215 if m_<4 else 185),(f'{q+1}. ' if n=='steps3' and 'Falar' in it[0] else '')+x,84,z,c[0],c[1],(-2,1.5,-1,2)[q],8,c[2])
  elif n=='balloon':
    md=k[1];M=ground(F,t,room) if md!='fly' else s.cam(1500,1190,.80)@T(OFFX,OFFY)
    if md=='fly':bg(F,M,room,t)
    C_g=('both',va,vb)
    cc_(F,M,t,room,g=C_g if w=='C' else ('cheer',va,1e9) if md in('fly','many') else None);x0,z0=-.55,3.35
    ez=0
    if md=='away':q=ss((u-.5)/2.2);x0+=2.2*q+.3*sin(t*5)*q;z0+=3.6*q
    if md=='back':q=1-float(ob((u-.2)/1.3));x0+=2*q;z0+=3.4*q
    if md=='fly':ez=.95+.35*sin(t*1.9)+min(0,(u-1.0))*0.9
    if md=='many':ez=.0
    EDU(F,M,t,-1.75,g=('cheer' if md in('fly','many','back') else 'scared' if md=='away' else 'openR',va-.3 if md!='away' else e['s'],1e9),z0=max(0,ez),lean=5*sin(t*2) if md=='fly' else 0,brow=1. if md in('fly',) else 0,bl='happy' if md in('back','many') and not sp else '')
    if md in('away','back'):obj(F,M,'balao',x0-.1,z0+.2,1.75,7*sin(t*2.4),anc=.5)
    else:
      N=11 if md=='fly' else int(1+min(1,max(0,f_))*13);g_=np.random.RandomState(3)
      hx0,hz0=-1.75+.1,3.4+max(0,ez)
      for q in range(N):
        dx=(q%5-2)*.62+g_.uniform(-.1,.1);dz=1.0+.55*(q//5)+g_.uniform(-.15,.15)
        if md=='many':dx,dz=[(1.0,-.6),(2.3,-1.0),(3.6,-.5),(4.9,-1.1),(6.0,-.5),(1.5,-1.9),(2.9,-2.0),(4.2,-1.9),(5.5,-2.1),(-1.4,-.7),(-1.5,-1.9),(1.0,-2.9),(3.5,-2.9),(6.3,-1.7)][q%14]
        pa=P3(M,hx0+(.6 if md=='fly' else 0),hz0+.05);pb=P3(M,hx0+dx+.25,hz0+dz-.4)
        if md=='fly':cv2.line(F,tuple(int(c) for c in pa),tuple(int(c) for c in pb),(255,255,255),3,cv2.LINE_AA)
        obj(F,M,['balao','balao2','balao3'][q%3],hx0+dx+.25+.06*sin(t*2+q),hz0+dz,1.35,6*sin(t*2.2+q),anc=.5)
    if md=='away':lab(F,560,130,'Fuuuiu!',120,u-.6,*CL[:2],-4,10,CL[2])
    if md=='many':lab(F,640,930,'Por favor! x 1.000.000',74,v-.8,COL[0][0],COL[0][1],-2,10,COL[0][2])
  elif n=='fila':
    M=ground(F,t,room,cx=-.1,z=.92);cc_(F,M,t,room,g=('point',va,vb));EDU(F,M,t,-2.9,hd=5,g=('hips',va,1e9))
    for q,(nm,hh) in enumerate((('puffer',1.05),('tartaruga',.95),('fish0',.75))):
      z=float(ob((u-.4-q*.35)/.4));x=-1.35+q*1.35;b=abs(sin(t*4+q))
      if z>.02:shadow(F,M,x,0,.6);obj(F,M,nm,x,.02+.12*b,hh*z,4*sin(t*4+q),fx=-1 if nm!='tartaruga' else -1)
    lab(F,560,140,'Olha a fila!',120,v-.4,*COL[0][:2],-2,10,COL[0][2])
  elif n=='count':
    duo(F,t,e,ck=dict(aL=12+8*sin(t*8),aR=8+8*sin(t*8)),ek=dict(hL=(-320,-1330),hR=(330,-1330),gL='o',gR='o'));fr=[.50,.59,.68,.78,.89];m_=sum(f_>=q for q in fr)
    if m_>0:GL(F,960,540,11);draw(F,ep.STAR,T(960,540)@Ro(6*sin(t*3))@Sc(2.4)@T(-128,-132));lab(F,960,560,str(m_+(int(k[1])-1 if len(k)>1 else 0)),330,v-fr[m_-1]*(vb-va),'#ffe9c0','#a3441c',0,14,'#6e2a10')
    else:lab(F,960,540,'Conta comigo!',120,v-.2,*COL[1][:2],-2,10,COL[1][2])
  elif n=='share':
    ROOM[0]=room;ep.plate('beach');bg(F,cam(0,2.2,1),room,t,1);GL(F,960,540,16);nm=['Pedrinho','Cação','Caranguejo','Edu']
    P(F,'bolo',960,250+8*sin(t*2),350)
    for q in range(4):
      z=float(ob((v-(vb-va)*(.13+.21*q))/.4))
      if z>.02:x=300+q*440;y=790-(1-z)*300;P(F,'fatia',x,y,300*z,3*sin(t*3+q));lab(F,x,y+205,nm[q],64,v-(vb-va)*(.13+.21*q)-.1,*COL[q][:2],0,6,COL[q][2])
  elif n=='under':
    if len(k)>1:
      ep.ubg(F,t);big=1.;P(F,'puffer',1330+20*sin(t),560+22*sin(t*2),(330 if i==319 else 480)*(1+.03*sin(t*6)),5*sin(t*2.4))
      for q in range(4):x=(t*(130+30*q)+q*430)%2400-240;P(F,f'fish{q%3}',x,240+q*170+25*sin(t*2+q),130,4*sin(t*3+q))
      rig_c(F,560,900+20*sin(t*1.6),.74,t,gC)
      if i==319:lab(F,1330,240,'Ufa!',150,v-1.2,*CL[:2],-4,12,CL[2]);hearts(F,1330,520,t,5,1.,120)
      else:lab(F,1330,240,'Hunf!',130,v-.6,'#ffd23d','#a3281c',5,10,'#6e1a12')
    else:old(F,e,t)
  elif n=='feel':
    bg(F,cam(0,2.2,1),room,t,1);GL(F,960,540,16)
    for q,(nm,tx) in enumerate((('raiva','Raiva'),('triste','Tristeza'),('medo','Medo'),('alegre','Alegria'))):
      z=v-(vb-va)*(.26+.11*q)
      if z>0:x=300+q*440;b=[8*sin(t*30),6*sin(t*1.5),5*sin(t*40),-30*abs(sin(t*7))][q];P(F,nm,x+(b if q in(0,2) else 0),480+(b if q in(1,3) else 0),360*float(ob(z/.35)));lab(F,x,760,tx,84,z-.1,'#ffffff',['#c81e1e','#17689c','#5b2aa8','#c27a0a'][q],[-3,2,-2,3][q],8,['#7a0f0f','#0c3d5e','#35156e','#7a4a00'][q])
    lab(F,960,930,'Sentir não é errado!',100,v-(vb-va)*.74,*COL[2][:2],-1,10,COL[2][2])
  elif n=='barba':
    if not _B:_B.append(Spr(blob(_barb,430,480)))
    M=s.cam(s.CX-20,1120,1.30*(1+.05*p));bg(F,cam(1.7,3.1,1.3),room,t,1) if not isb(room) else ep.bg(F,M,t,2.4);s.C_(F,M,t,aL=RL+20+8*sin(t*3),aR=30+10*sin(t*5),rot=0,dy=0);q=float(ob((v-.7)/.4))
    if q>.02:X,Y=(M@np.array([s.CX,s.CY,1]))[:2];k_=s.CS*M[0,0];draw(F,_B[0],T(X+(488-470)*k_,Y+(505-830)*k_)@Ro(2*sin(t*4)-4)@Sc(1.02*k_*q)@T(-216,-60))
    lab(F,470,220,'Vovô Cação!',130,v-1.5,*COL[0][:2],-5,12,COL[0][2]);spark(F,[(700,500),(1240,400),(1300,800)],t)
  elif n=='ears':
    M=s.ce(t,p,1.0);ep.bg(F,M,t,3);q=float(ob((v-(vb-va)*.55)/.4));X,Y=(M@np.array([s.EX,s.EY-.5*1470,1]))[:2]
    if q>.02:P(F,'orelha',X+235*q,Y+10,430*q,8+6*sin(t*7));P(F,'orelha',X-235*q,Y+10,430*q,-8-6*sin(t*7),fx=-1)
    s.E_(F,M,t,hd=0,**gE);(lab(F,1530,230,'Sou todo',110,v-(vb-va)*.6,*COL[1][:2],4,10,COL[1][2]),lab(F,1530,370,'ouvidos!',110,v-(vb-va)*.6,*COL[1][:2],4,10,COL[1][2])) if q>.02 else None
  elif a=='c listen':
    old(F,e,t);lab(F,440,250,'Fala aí!',150,t-vb-.1,*COL[0][:2],-5,12,COL[0][2])
    for q in range(3):
      z=(t*1.2+q/3)%1
      if t>vb:cv2.ellipse(F,(560,560),(int(90+130*z),int(130+190*z)),0,120,240,(255,240,200),int(14*(1-z))+2,cv2.LINE_AA)
  elif n=='frutas':
    bg(F,cam(0,2.2,1),room,t,1);GL(F,960,540,16)
    for q,(nm,tx,fr,h_) in enumerate((('banana2','Energia!',.02,400),('maca','Crocante!',.34,400),('melancia','Mata a sede!',.60,310))):
      z=v-(vb-va)*fr
      if z>0:x=380+q*580;P(F,nm,x,470-30*abs(sin(t*5+q)),h_*float(ob(z/.35)),7*sin(t*3+q));lab(F,x,790,tx,92,z-.15,*COL[q][:2],[-3,2,-2][q],9,COL[q][2]);spark(F,[(x-190,300),(x+200,360)],t+q)
  elif n=='cores':
    duo(F,t,e,ck=gC);GL(F,960,600,11);P(F,'prato1' if f_>.8 else 'prato0',960,820,330,0);sh_=[('brocolis',-330,430,.02),('cenoura',-115,290,.25),('tomate',95,300,.44),('feijao',330,420,.66)]
    for nm,x,y,fr in sh_:
      z=v-(vb-va)*fr
      if z>0:
        q=ss((v-(vb-va)*.86)/.5);P(F,nm,960+x*(1-q),y-20*abs(sin(t*6+x))+(800-y)*q,dict(cenoura=290,feijao=165).get(nm,215)*float(ob(z/.35))*(1-.95*q),6*sin(t*4+x))
    if f_>.9:spark(F,[(700,760),(1220,760),(960,600)],t,1.3);lab(F,960,140,'Prato arco-íris!',110,v-(vb-va)*.95,*COL[2][:2],-2,10,COL[2][2])
  elif n=='dino':
    M=ground(F,t,room,z=.90);EDU(F,M,t,.2+.5*sin(t*1.6),pose=lambda t:dict(hL=(-240,-1180+50*sin(t*9)),hR=(250,-1180-50*sin(t*9)),gL='o',gR='o'),open=lambda t:.9*abs(sin(t*7)) if v>1 else 1.,lean=6*sin(t*4),legs=(7*sin(t*8),-7*sin(t*8)),k=1.0)
    for q in range(8):
      x=-4.3+q*1.22;ea_=(v>(vb-va)*.6 and int((v-(vb-va)*.6)/.45)>=[3,5,0,2,1,4,6,7][q]);
      if not ea_:obj(F,M,'brocolis',x,-.35+.1*abs(sin(t*4+q)),1.35+.3*(q%3),5*sin(t*4+q))
      else:X,Y=P3(M,x,.4);poof(F,X,Y,v-(vb-va)*.6-[3,5,0,2,1,4,6,7][q]*.45,.7)
    lab(F,400,230,'RAAAAU!' if f_<.55 else 'NHAC! NHAC!',118,v if f_<.55 else v-(vb-va)*.55,*COL[2][:2],3*sin(t*20),14,COL[2][2])
  elif n in('along','jump'):
    M=ground(F,t,room,z=.93);q=(sin(t*2.6)+1)/2
    if n=='along':
      ps=lambda t:dict(hL=(-150-130*q,-1000-600*q),hR=(150+130*q,-1000-600*q),gL='o',gR='o');EDU(F,M,t,-1.75,pose=ps,lean=48*(1-q),sq=.95+.08*q);cc_(F,M,t,room,g=('cheer' if q>.5 else 'down',-9,1e9));lab(F,1330,900,'Mão lá em cima!' if q>.5 else 'Mão no pé!',104,9,*COL[0 if q>.5 else 1][:2],0,10,COL[0 if q>.5 else 1][2])
    else:
      j=abs(sin(t*4.6));EDU(F,M,t,-1.75,g=('cheer',-9,1e9),z0=1.0*j,sq=.94+.10*j,open=.8,legs=(10*j,-10*j));M_=M@T(0,-150*abs(sin(t*4.6+.5)));cc_(F,M_,t,room,g=('cheer',-9,1e9),bl='happy');n_=int(3*f_);lab(F,1330,900,'Pula! Pula! Pula!',110,v-.4,*COL[2][:2],3*sin(t*9),11,COL[2][2])
  elif n=='tomate':
    M=s.ce(t,p,1.02);ep.bg(F,M,t,3) if isb(room) else bg(F,cam(0,2.2,1),room,t,1);B=F.copy();s.E_(F,M,t,hd=5 if f_>.4 else 0,hL=(-300,-1330) if f_>.4 else (-215,-845),hR=(310,-1330) if f_>.4 else (215,-845),gL='o' if f_>.4 else 'f',gR='o' if f_>.4 else 'f',hrot=0)
    q=ss((v-.4)/1.4);X,Y=(M@np.array([s.EX+4,s.EY-.5*1640,1]))[:2];r=int(155*M[0,0]/1.55*1.2);yy,xx=np.ogrid[:H,:W];d_=((xx-X)/(r*1.05))**2+((yy-Y)/(r*.95))**2;m_=(np.clip(1.25-d_,0,1)*q)[...,None]*(np.abs(F.astype(np.int16)-B).max(2)>8)[...,None]
    F[:]=np.clip(F*(1-m_*np.array([.62,.55,.05]))+m_*np.array([10,5,40]),0,255).astype(np.uint8);P(F,'ovo',X,Y-130*M[0,0]/1.55,170*float(ob((v-(vb-va)*.8)/.4))+1,4*sin(t*12))
    for q_ in range(5):z=(t*.8+q_/5)%1;draw(F,PF,T(X-160+q_*80,Y-150-260*z)@Sc(.16+.12*z)@T(-250,-155),.55*(1-z)*q)
    P(F,'tomate',1500,430,330*float(ob((v-(vb-va)*.45)/.4))+1,6*sin(t*4));lab(F,1500,690,'Igualzinho!',100,v-(vb-va)*.6,'#ffd23d','#c81e1e',-3,10,'#7a0f0f')
  elif n=='tela':
    M=cam(-1.0,2.7,1.35*(1+.12*p));bg(F,M,room,t);ov=np.zeros_like(F);ov[:]=(70,30,10);F[:]=cv2.addWeighted(F,.72,ov,.28,0);EDU(F,M,t,-1.4,hd=5,g=('hold',-9,1e9),blink=0,lean=6);x,y=P3(M,-.62,2.45);GL(F,x,y,11,.55+.08*sin(t*17));P(F,'phone',x,y,330,8);
    q=int(u*1.5)%6;lab(F,1480,220,['20:00','20:47','21:35','22:10','22:58','23:00'][min(5,int(6*p))],150,9,'#d9f6ff','#3a2f8a',2,12,'#1f1758')
  elif n=='quadrado':
    M=s.ce(t,p,1.05);bg(F,cam(-1.5,2.9,1.5),room,t,1);s.E_(F,M,t,hd=3,hrot=0,hoff=(0,0),bl='x',**{q:v_ for q,v_ in gE.items()});q=float(ob((v-(vb-va)*.5)/.4))
    for sx in(-1,1):
      X,Y=(M@np.array([s.EX+4+sx*41,s.EY-.5*1592,1]))[:2];r=int(50*M[0,0]/1.5*q)
      if r>4:
        cv2.rectangle(F,(int(X-r),int(Y-r)),(int(X+r),int(Y+r)),(30,24,22),-1,cv2.LINE_AA);cv2.rectangle(F,(int(X-r+7),int(Y-r+7)),(int(X+r-7),int(Y+r-7)),(255,240,190),-1,cv2.LINE_AA)
        for z in range(4):cv2.rectangle(F,(int(X-r+14),int(Y-r+16+z*r*.42)),(int(X-r+14+(r*(.8+.6*abs(sin(t*6+z))))),int(Y-r+16+z*r*.42+r*.2)),[(255,150,80),(120,90,255),(90,200,120),(60,190,255)][z],-1)
    lab(F,1500,330,'BZZT!',160,v-(vb-va)*.5,*COL[1][:2],6*sin(t*20),12,COL[1][2])
  elif n=='dorme':
    M=cam(2.2,1.9,1.35*(1+.05*p));bg(F,M,room,t);obj(F,M,'bed1',3.35,.35,2.6);X,Y=P3(M,4.25,1.75);k_=.60*M[0,0];A_=T(X-20,Y+30)
    X2.rig.edu(F,A_@Ro(78)@T(0,0),0,int(.5*1500*M[0,0]*.62),.5*M[0,0]*.62*1.25,hd=0,m=int(2+2*sin(t*2.2)),bl='happy',headonly=True);obj(F,M,'bed1',3.35,.35,2.6,al=0)
    cv2.addWeighted(F,.62,np.full_like(F,(120,50,25)),.38,0,dst=F);CAC(F,M,t,.7,g=('point',va,vb) if w=='C' else None,blink=0)
    for q in range(5):z=(t*.45+q/5)%1;s.tdraw(F,s.text('Z',150,'#ffffff','#bfe9ff','#1d3a6e',.2),X-60+130*z+30*sin(z*8),Y-120-420*z,.4+.7*z,12*sin(t+q),1-z)
    draw(F,ep.STAR,T(1700,150)@Sc(.4)@T(-128,-132),.9)
  elif n=='heart':
    M=s.ce(t,p,1.0);ep.bg(F,M,t,3);s.E_(F,M,t,hd=3 if not sp else 5,**{**gE,'hR':(20,-1080),'gR':'f'});b=max(0,sin(t*9))**3;X,Y=(M@np.array([s.EX,s.EY-.5*1120,1]))[:2];draw(F,ep.HRT,T(X,Y)@Sc(1.3+.7*b)@T(-64,-64));
    for q,x in enumerate((1420,1600)):lab(F,x,330+q*170,'TUM!',130*1,max(0,(sin(t*9+q*.6)>0)*.3+.01),*COL[3][:2],6*(-1)**q,10,COL[3][2])
  elif n=='race':
    md=k[1];sc=t*(5.2 if md in('go','mid') and v>(.0 if md=='mid' else (vb-va)*.8) else 0);M=s.cam(1500,1400,.86,0,t)@T(OFFX,OFFY);bg(F,s.cam(1500+(sc*40)%1*0+60*sin(t*.3)*(md=='mid'),1400,.9)@T(OFFX,OFFY),room,t);run=(md=='mid' and True) or (md=='go' and v>(vb-va)*.85)
    ph=t*13;leg=(24*sin(ph),-24*sin(ph)) if run else (0,0);ps=(lambda t:dict(hL=(-250,-1000+170*sin(ph)),hR=(250,-1000-170*sin(ph)),gL='f',gR='f')) if run else None
    if run:
      for q in range(16):yy=int(700+q*24);x=int(2100-((t*1700+q*433)%2500));cv2.line(F,(x,yy),(x+170,yy),(255,255,255),5,cv2.LINE_AA)
      for q in range(5):z=(t*2.2+q/5)%1;X,Y=P3(M,-1.6-1.4*z,.1+.2*z);draw(F,PF,T(X,Y)@Sc(.12+.2*z)@T(-250,-155),.6*(1-z))
    ex=-1.6 if md!='help' else -.3;cx_=1.1 if md!='mid' else 1.3+.4*sin(t*1.3)
    if md=='end':
      q=ss(u/1.4);ex=-3.6+4.2*q;cx_=ex+1.25;obj(F,M,'chegada',.9,.35,4.6);ph=t*13;mv=q<1;leg=(20*sin(ph),-20*sin(ph)) if mv else (0,0);ps=None
    if md!='end':CW(F,M,t,aL=12+10*sin(t*8),aR=8+10*sin(t*8),bl='happy' if w!='C' else '')
    else:CW(F,M@T(330,0),t,aL=12+10*sin(t*8),aR=8+10*sin(t*8))
    b=abs(sin(t*11)) if md in('go','mid') and run or md=='end' and u<1.4 else .3*abs(sin(t*4));fl=180*float(ob((u-.3)/.5)) if md=='fall' else 180 if md=='help' and v<(vb-va)*.6 else 0;hz=(.45 if fl>90 else -.1)+.2*b
    kw=dict(pose=ps) if ps else dict(g=('cheer',e['s']+1.2,1e9) if md=='end' else ('scared',va,1e9) if md=='fall' else ('openR',va,1e9) if md=='help' else ('hips',va,1e9))
    EDU(F,M,t,ex,legs=leg,lift=(24*max(0,cos(ph)),24*max(0,-cos(ph))) if (run or md=='end' and u<1.4) else (0,0),lean=8 if run else 0,z0=.1*abs(sin(ph)) if run else 0,open=.7 if run and not sp else None,sad=1 if md=='fall' else 0,**kw)
    shadow(F,M,cx_,.05,.9);obj(F,M,'crab',cx_,.02+(.12*b if fl<90 else 0),1.25,fl+8*sin(t*(20 if fl>90 else 9))*(1 if fl>90 or run else .3),anc=1 if fl<90 else 0 if 0 else 1) if fl<90 else obj(F,M,'crab',cx_,.75,1.25,fl+9*sin(t*16),anc=.5)
    if md=='go':
      fr=[.0,.38,.75];tx=['Preparar...','Apontar...','JÁ!'];q=max(j for j in range(3) if f_>=fr[j] or j==0);lab(F,1330,880 if q<2 else 840,tx[q],[120,130,230][q],v-(vb-va)*fr[q],*COL[q][:2],-3,14,COL[q][2])
    if md=='fall':lab(F,1530,790,'PLOFT!',150,u-.6,'#ffd23d','#a3281c',-7,11,'#6e1a12')
    if md=='end':confetti(F,u-1.2,110,4) if u>1.2 else None;lab(F,480,170,'Empate!',140,u-1.5,*COL[2][:2],-3,12,COL[2][2])
    if md=='help' and v>(vb-va)*.6:X,Y=P3(M,cx_,1.3);hearts(F,X,Y,t,6,1.,130)
  elif n=='five' and not isb(room):old(F,e,t)
  else:return False
  return True
def ep_sp(F,t,u):
  if u>.5:spark(F,[(700,300),(1230,360),(1210,800),(720,780)],t,1.1)
def rig_c(F,x,y,k,t,g):X2.rig.cacao(F,I3,x,y,k,rot=4*sin(t*1.4),m=int(round(tl.talk('C',t)[0])),aL=g.get('aL',-42),aR=g.get('aR',96),clip=False)

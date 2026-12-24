from sdf import *
C=lambda h:np.array([((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in(1,3,5)],f32)
def n3(p,s,seed=0):
  q=p*s+seed*7.3;return (np.sin(q[...,0]*1.7+1.3*np.sin(q[...,1]*1.1+q[...,2]*.7))+np.sin(q[...,1]*1.9+1.1*np.sin(q[...,2]*1.3+q[...,0]*.6))+np.sin(q[...,2]*1.6+1.2*np.sin(q[...,0]*1.2+q[...,1]*.9)))/3
def pdist(px,pz,P):
  P=np.array(P,f32);n=len(P);d=np.full(px.shape,1e9,f32);sg=np.ones(px.shape,f32)
  for i in range(n):
    a,b=P[i],P[i-1];ex,ez=b-a;wx,wz=px-a[0],pz-a[1];t=np.clip((wx*ex+wz*ez)/(ex*ex+ez*ez+1e-9),0,1);d=np.minimum(d,(wx-ex*t)**2+(wz-ez*t)**2);c1,c2,c3=pz>=a[1],pz<b[1],ex*wz>ez*wx;sg=np.where((c1&c2&c3)|(~c1&~c2&~c3),-sg,sg)
  return sg*np.sqrt(d)
def spl(P,n=8):
  from scipy.interpolate import CubicSpline;P=np.array(P,float);t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];return CubicSpline(t,P)(np.linspace(0,t[-1],n*(len(P)-1)+1))
def mix(a,b,t):t=np.asarray(t)[...,None];return a*(1-t)+b*t
def hand(p,w,d,nrm,side,kind,s=1.):
  """mao cartoon: w punho, d direcao dos dedos, nrm costas da mao"""
  z=np.array(d,float);z/=np.linalg.norm(z);y=np.array(nrm,float);y-=z*(y@z);y/=np.linalg.norm(y);x=np.cross(y,z);w=np.array(w,float);P=lambda a,b,c:w+s*(a*x+b*y+c*z)
  R=np.stack([x,y,z],1);r=su(ell(p,P(0,0,.15),(.125*s,.075*s,.15*s),R),cap(p,P(0,0,-.05),P(0,0,.08),.085*s,.09*s),.06*s)
  th=side
  for i in range(4):
    a=(i-1.5)*.066;ln=[.115,.145,.14,.10][i] if side>0 else [.10,.14,.145,.115][i];rr=.044
    idx=i==(0 if th>0 else 3)
    if kind=='open':k1=P(a*1.18,.0,.24+ln*.5);k2=P(a*1.62,-.012,.24+ln);d_=su(cap(p,P(a,0,.22),k1,.047*s,rr*s),cap(p,k1,k2,rr*s,.040*s),.015*s)
    elif kind=='relax':k1=P(a*1.05,-.02,.25+ln*.45);k2=P(a*1.05,-.10,.25+ln*.72);d_=su(cap(p,P(a,0,.22),k1,.047*s,rr*s),cap(p,k1,k2,rr*s,.040*s),.02*s)
    elif kind=='point' and idx:d_=cap(p,P(a,0,.2),P(a,0,.25+ln*1.15),.04*s,.033*s)
    else:k1=P(a,-.035,.29);k2=P(a,-.115,.25);k3=P(a,-.11,.16);d_=su(su(cap(p,P(a,0,.2),k1,.042*s,.042*s),cap(p,k1,k2,.042*s,.04*s),.02*s),cap(p,k2,k3,.04*s,.036*s),.02*s)
    r=su(r,d_,.022*s)
  if kind=='thumb':t=su(cap(p,P(-.08*th,0,.08),P(-.17*th,-.02,.17),.05*s,.045*s),cap(p,P(-.17*th,-.02,.17),P(-.29*th,.0,.20),.045*s,.04*s),.02*s)
  elif kind in('fist','point'):t=su(cap(p,P(-.08*th,-.02,.07),P(-.13*th,-.09,.17),.05*s,.044*s),cap(p,P(-.13*th,-.09,.17),P(-.03*th,-.15,.2),.044*s,.036*s),.02*s)
  else:t=su(cap(p,P(-.08*th,0,.07),P(-.165*th,-.02,.14),.055*s,.049*s),cap(p,P(-.165*th,-.02,.14),P(-.215*th,-.03,.215),.049*s,.042*s),.02*s)
  return su(r,t,.03*s)
# ================= EDU
def edu_head(e):
  """retorna lista (verts,faces,cores,material) em coordenadas da cabeca"""
  op,sm,bl,br,gx,gz=[e.get(k,d) for k,d in(('open',.6),('smile',1.),('blink',0.),('brow',.0),('gx',0.),('gz',0.))];sad=e.get('sad',0.)
  o=[]
  EY=[(s*.208,-.432,.118) for s in(-1,1)];er=.150
  mw=.21+.03*sm;z0=-.375;dep=.012+op*.215
  zt=lambda x:z0+(.105*sm)*(np.clip(np.abs(x)/mw,0,1.3)**2)-.02
  def mouth2(x,z):
    u=np.clip(1-(x/mw)**2,0,1);return np.maximum(np.maximum(z-zt(x),(zt(x)-dep*u**.65)-z)*.75,np.abs(x)-mw)
  def base(p):
    q=p.copy();q[...,0]=np.abs(q[...,0])
    d=su(ell(p,(0,.04,.30),(.545,.57,.62)),ell(p,(0,-.02,-.18),(.455,.475,.52)),.24)
    d=su(d,ell(q,(.25,-.32,-.15),(.19,.16,.17)),.15);d=su(d,ell(p,(0,-.33,-.57),(.17,.15,.13)),.15)
    d=su(d,ell(p,(0,-.40,.33),(.36,.10,.08)),.16)
    n=su(ell(p,(0,-.585,-.055),(.115,.125,.095)),ell(p,(0,-.52,.08),(.06,.10,.16)),.09);n=su(n,ell(q,(.088,-.52,-.078),(.055,.07,.05)),.04)
    d=su(d,n,.055)
    ear=ell(q,(.560,.06,.02),(.085,.13,.185),rot('z',-22));ear=ss(ear,ell(q,(.615,-.02,.03),(.045,.072,.115),rot('z',-22)),.035);d=su(d,ear,.05)
    for c in EY:d=ss(d,sph(p,c,er+.004),.03)
    return d
  def lids(p):
    d=np.full(p.shape[:-1],9.,f32)
    for c in EY:
      sh=np.maximum(sph(p,c,er+.028),-sph(p,c,er+.004));q=p-V(*c);ang=np.degrees(np.arctan2(q[...,2],-q[...,1]))
      up=60-bl*76;lo=-52+bl*36;m=np.minimum(np.radians(up-ang),np.radians(ang-lo))*er # >0 aberto
      d=np.minimum(d,si(sh,m.astype(f32),.018))
    return d
  def full(p):
    d=su(base(p),lids(p),.03);return ss(d,np.maximum(mouth2(p[...,0],p[...,2]),p[...,1]+.18),.022)
  v,f=mesh(full,(-.78,-.80,-.82),(.78,.72,.98),.0135)
  sk,sk2,lipc,ins=C('#f2aa7a'),C('#ee8058'),C('#cf6a4c'),C('#4a0d10')
  x,y,z=v.T;c=np.tile(sk,(len(v),1));ax=np.abs(x)
  c=mix(c,sk2,.55*np.exp(-(((ax-.33)/.15)**2+((z+.12)/.12)**2))*(y<-.1));c=mix(c,sk2,.55*np.exp(-((x/.12)**2+((z+.05)/.09)**2))*(y<-.5));c=mix(c,sk2,.5*(ax>.6))
  bd=base(v);inn=smst(-.02,-.05,bd)*(mouth2(x,z)<.03)*(y<-.15);c=mix(c,lipc,smst(.035,.010,mouth2(x,z))*(y<-.25)*(ax<mw+.02)*.55*(1-inn));c=mix(c,ins,inn)
  for cc in EY:
    q=v-V(*cc);r_=L(q);pass
  o.append((v,f,c,'skin'))
  # olhos
  for s,cc in zip((-1,1),EY):
    vv,ff=mesh(lambda p:np.maximum(sph(p,cc,er),p[...,1]-cc[1]-.03),V(*cc)-.2,V(*cc)+.2,.0048);d=(vv-V(*cc))/er;g=np.array([gx-.06*s,-1,gz]);g/=np.linalg.norm(g);a=np.degrees(np.arccos(np.clip(d@g,-1,1)))
    k=np.tile(C('#fdfbf7'),(len(vv),1));k=mix(k,C('#3d2010'),smst(41,39.5,a));k=mix(k,C('#a5622c'),smst(39,33,a)*smst(.25,-.35,d[:,2]-g[2])*.95);k=mix(k,C('#050404'),smst(32,30.5,a));o.append((vv,ff,k,'eye'))
    h=np.array(cc)+er*1.0*(g+np.array([-.27,0,.30]))/np.linalg.norm(g+np.array([-.27,0,.30]));o.append((*mesh(lambda p:ell(p,h,(.036,.014,.041)),h-.06,h+.06,.005),C('#ffffff'),'glow'))
  ys_=np.linspace(-.85,0,170)
  def sy(x,z):
    P_=np.stack([np.full(170,x),ys_,np.full(170,z)],-1).astype(f32);b=base(P_)<0;return float(ys_[np.argmax(b)]) if b.any() else -.3
  # sobrancelhas
  def brow(p):
    d=np.full(p.shape[:-1],9.,f32)
    for s in(-1,1):
      t=np.linspace(0,1,9);X=.075+.285*t;Z=.405+sad*.06*(1-2*t)+br*(.05+.04*np.sin(t*3.1))+.045*np.sin(t*3.0)-.02*t;Y=[sy(X[u],Z[u])-.012 for u in range(9)];W=[.036+.012*np.sin(u*2.6)-.014*u**3 for u in t]
      for a_ in range(8):d=np.minimum(d,cap(p,(s*X[a_],Y[a_],Z[a_]),(s*X[a_+1],Y[a_+1],Z[a_+1]),W[a_],W[a_+1]))
    return d+.002*n3(p,45)
  o.append((*mesh(brow,(-.5,-.72,.25),(.5,-.38,.62),.010),C('#24160f'),'hair'))
  # barba de monge: fio no queixo, bigode fino e barbicha longa
  bs_=e.get('bs',0.)  # balanco lateral
  def poly(p,pts,rs,k=.0):
    d=None
    for a,b,ra,rb in zip(pts[:-1],pts[1:],rs[:-1],rs[1:]):
      q=cap(p,a,b,ra,rb);d=q if d is None else np.minimum(d,q)
    return d
  T_=np.linspace(0,1,15);BP=[(bs_*t**1.6*.35+.035*np.sin(t*6.5)*t,-.40-.17*np.sin(min(t*2.6,1.57))+.04*t,-.69-.80*t) for t in T_];BR=[.112*(1-t)**.7*(1+.10*np.sin(t*9))+.014 for t in T_]
  BPOLY=np.concatenate([spl([(.60,.04),(.462,.03),(.445,-.12),(.405,-.245),(.335,-.325),(.262,-.312),(.155,-.243),(0,-.218)],6),spl([(0,-.272),(.12,-.292),(.205,-.345),(.258,-.425),(.232,-.525),(.125,-.60),(0,-.612)],6),np.array([(0,-1.),(.75,-1.),(.75,.04)])])
  def beard(p):
    x,y,z=p[...,0],p[...,1],p[...,2];ax=np.abs(x);f2=lambda *a:np.stack([ax,0*x,z],-1)
    m=pdist(ax,z,BPOLY)-.012;so=cap(f2(),(0,0,-.70),(.0,0,-.74),.085,.10);m=su(m,so,.05);m=np.maximum(m,-(mouth2(x,z)-.020));m=np.maximum(np.maximum(m,y+.17-.26*smst(-.22,-.58,z)),ax-.492)
    an=np.arctan2(x,-(y+.30));st=np.sin(an*16+z*3+1.0*np.sin(z*6));lg=poly(p,BP,BR)-.005*np.sin(np.arctan2(x,-(y+.45))*8+z*5)*smst(-.60,-.75,z)
    d=si(base(p)-.040-.0045*st,m,.030);return su(d,lg,.05)
  o.append((*mesh(beard,(-.62-abs(bs_)*.4,-.78,-1.56),(.62+abs(bs_)*.4,.22,.08),.0105),C('#2f1c13'),'hair'))
  # dentes e lingua
  if op>.08:
    def teeth(p):
      x,z=p[...,0],p[...,2];s=np.abs(base(p)+.062)-.016;m=np.maximum(mouth2(x*.97,z)-.012,(zt(x)-.062)-z);return si(s,m,.012)
    t=mesh(teeth,(-.3,-.66,-.62),(.3,-.2,-.15),.0085)
    if t:o.append((*t,C('#fffaf0'),'tooth'))
    tz=z0-.02-dep*.86;o.append((*mesh(lambda p:np.maximum(su(ell(p,(-.045,-.36,tz),(.09,.12,.05)),ell(p,(.045,-.36,tz),(.09,.12,.05)),.03),mouth2(p[...,0],p[...,2])-.02),(-.2,-.52,tz-.1),(.2,-.2,tz+.1),.010),C('#e4574f'),'wet'))
  # oculos
  def gl(p):
    q=p.copy();q[...,0]=np.abs(q[...,0]);n=V(.16,-1,0)
    d=tor(q,(.222,-.640,.115),.212,.0205,(.13,-1,0));d=np.minimum(d,cap(q,(0,-.690,.155),(.035,-.680,.150),.018,.018));return np.minimum(d,np.minimum(cap(q,(.420,-.600,.15),(.512,-.42,.15),.019,.018),cap(q,(.512,-.42,.15),(.46,.05,.10),.018,.018)))
  o.append((*mesh(gl,(-.72,-.80,-.18),(.72,.14,.40),.0085),C('#0d0d10'),'gloss'))
  return o
def xf(ms,R,t):R=np.asarray(R,f32);return [(v@R.T+V(*t),f,c,m) for v,f,c,m in ms]
def edu(P={}):
  g=lambda k,d:np.array(P.get(k,d),float)
  hip=g('hip',(0,0,1.62));ch=g('chest',(0,0,2.34));nk=g('neck',(0,-.01,2.74));Rh=P.get('Rh',np.eye(3))
  sL,sR=[ch+np.array(P.get('Rc',np.eye(3)))@np.array([s*.40,.0,.20]) for s in(-1,1)]
  eL,eR=g('eL',(-.66,.04,2.10)),g('eR',(.66,.04,2.10));wL,wR=g('wL',(-.72,-.14,1.68)),g('wR',(.72,-.14,1.68))
  kL,kR=g('kL',(-.23,-.05,.92)),g('kR',(.23,-.05,.92));aL,aR=g('aL',(-.27,.03,.24)),g('aR',(.27,.03,.24))
  o=[]
  # braços + maos (uma peca)
  def arms(p):
    d=np.full(p.shape[:-1],9.,f32)
    NH=P.get('nohand')
    for s,S_,E_,W_,dr,nr,kd in((-1,sL,eL,wL,P.get('dL'),P.get('nL',(-1,0,0)),P.get('hL','relax')),(1,sR,eR,wR,P.get('dR'),P.get('nR',(1,0,0)),P.get('hR','relax'))):
      dr=dr if dr is not None else (W_-E_);m=E_+(W_-E_)*.35;a=su(cap(p,S_,E_,.135,.108),su(cap(p,E_,m,.108,.112),cap(p,m,W_,.112,.080),.05),.06);d=np.minimum(d,a) if NH else np.minimum(d,su(a,hand(p,W_+np.array(dr)/np.linalg.norm(dr)*.03,dr,nr,s,kd,1.12),.05))
    return d
  al=np.array([sL,eL,wL,sR,eR,wR]);lo,hi=al.min(0)-.5,al.max(0)+.5;v,f=mesh(arms,lo,hi,.0165);o.append((v,f,mix(np.tile(C('#f2aa7a'),(len(v),1)),C('#ee9468'),.25*(n3(v,3)>.2)),'skin'))
  # relogio
  b=eR+(wR-eR)*.90;ax=(wR-eR)/np.linalg.norm(wR-eR);o.append((*mesh(lambda p:np.maximum(np.abs((p-V(*b))@V(*ax))-.042,np.abs(L((p-V(*b))-((p-V(*b))@V(*ax))[...,None]*V(*ax))-.095)-.014)-.006,b-.18,b+.18,.0085),C('#15151a'),'gloss'))
  # pescoco
  o.append((*mesh(lambda p:cap(p,nk-np.array([0,0,.25]),nk+np.array([0,0,.25]),.18,.17),nk-.5,nk+.5,.02),C('#e79a6b'),'skin'))
  # camiseta
  up=np.array(P.get('Rc',np.eye(3)))@np.array([0,0,1.])
  def shirt(p,t=0.):
    d=su(ell(p,ch+[0,.02,.02],(.47,.30,.40)),ell(p,(ch+hip)/2+[0,-.015,.02],(.425,.305,.42)),.16);d=su(d,ell(p,hip+[0,-.01,.12],(.425,.315,.24)),.14)
    for S_,E_ in((sL,eL),(sR,eR)):
      dr=(E_-S_)/np.linalg.norm(E_-S_);l=(p-V(*S_))@V(*dr);s=cap(p,S_,E_,.180,.205)+.0;d=su(d,np.maximum(s,l-.285),.13)
    d=d-.010*n3(p*V(1,1,.55),9,1)-.006*n3(p,17,3)
    d=np.maximum(d,-((p-V(*(hip+[0,0,-.01])))[...,2]));return ss(d,sph(p,nk+[0,-.02,.10],.225),.02)
  pts=np.array([sL,sR,eL,eR,hip,ch,nk]);v,f=mesh(shirt,pts.min(0)-.55,pts.max(0)+.40,.0165);o.append((v,f,C('#19191e'),'cloth'))
  def hems(p):
    sh_=shirt(p);d=np.maximum(np.abs(sh_)-.011,np.abs(sph(p,nk+[0,-.02,.10],.225)-.022)-.020)
    for S_,E_ in((sL,eL),(sR,eR)):
      dr=(E_-S_)/np.linalg.norm(E_-S_);l=(p-V(*S_))@V(*dr);r=L(p-V(*S_)-l[...,None]*V(*dr));d=np.minimum(d,np.maximum(np.maximum(np.abs(l-.262)-.020,r-.26),np.abs(sh_-0)-.011))
    return np.minimum(d,np.maximum(np.abs(p[...,2]-hip[2]-.02)-.024,np.abs(shirt(p))-.010))-.004
  v,f=mesh(hems,pts.min(0)-.55,pts.max(0)+.40,.0135);o.append((v,f,C('#101014'),'cloth'))
  # calca
  def pants(p):
    d=ell(p,hip+[0,0,-.02],(.385,.285,.27))
    for s,k_,a_ in((-1,kL,aL),(1,kR,aR)):
      h_=hip+[s*.19,0,-.10];l=su(cap(p,h_,k_,.215,.168),cap(p,k_,a_-[0,0,0],.168,.172),.08);l=np.maximum(l,(a_[2]-.045)-p[...,2]+0*l) if P.get('stand',1) else l
      r=np.abs(((p-V(*a_))@V(*((k_-a_)/np.linalg.norm(k_-a_))))-.0)-.055;l=su(l,np.maximum(cap(p,k_,a_,.168,.188),r),.012);d=su(d,l,.07)
    zz=p[...,2];return d-.012*n3(p*V(.8,.8,1.6),7,2)-.006*np.sin(zz*34+3*n3(p,4,5))*smst(.75,.35,zz)
  pts=np.array([hip,kL,kR,aL,aR]);v,f=mesh(pants,pts.min(0)-.42,pts.max(0)+.36,.0175);c=np.tile(C('#24334d'),(len(v),1));c=mix(c,C('#3b5277'),.45*np.clip(n3(v,2.2,4),0,1)*(v[:,1]<0));o.append((v,f,c,'denim'))
  # tenis
  for s,a_,yaw in((-1,aL,P.get('yL',-14)),(1,aR,P.get('yR',14))):
    R=rot('z',yaw)@rot('x',P.get('pL' if s<0 else 'pR',0));T=a_-np.array([0,0,.24])
    def up_(p):
      d=su(ell(p,(0,-.20,.115),(.155,.27,.115)),cap(p,(0,.02,.12),(0,.025,.22),.140,.118),.09);d=su(d,ell(p,(0,.06,.11),(.14,.17,.12)),.06);return np.maximum(d,.05-p[...,2])
    def sole(p):
      x,y,z=p[...,0],p[...,1],p[...,2];w=.168+.012*np.sin(np.clip(-y*4,-1,2));e=su(np.sqrt((x/w)**2+((y+.22)/.275)**2)-1,np.sqrt((x/(w*.9))**2+((y-.07)/.19)**2)-1,.3)*.16;e=su(e,np.maximum(np.abs(x)-w*.90,np.abs(y+.08)-.18),.08);return si(e,np.abs(z-.045)-.045,.02)
    def toe(p):return np.maximum(np.maximum(up_(p)-.010,p[...,1]+.345),p[...,2]-.17)
    lo_,hi_=(-.3,-.62,-.06),(.3,.36,.5);S=[(*mesh(up_,lo_,hi_,.0125),C('#131318'),'cloth'),(*mesh(sole,lo_,hi_,.011),C('#f4f1ea'),'rubber'),(*mesh(toe,lo_,hi_,.011),C('#f4f1ea'),'rubber')]
    def lace(p):
      d=np.full(p.shape[:-1],9.,f32)
      for i in range(4):
        y=-.30+i*.075;z=.205+i*.028+ (.02 if i==3 else 0);d=np.minimum(d,np.minimum(cap(p,(-.075,y,z-.018),(.0,y-.018,z+.012),.0145,.0145),cap(p,(0,y-.018,z+.012),(.075,y,z-.018),.0145,.0145)))
      for q in(-1,1):d=np.minimum(d,np.abs(tor(p,(q*.052,-.085,.315),.042,.013,(0,.8,.6))));
      return d-.0
    def lace2(p):
      d=np.full(p.shape[:-1],9.,f32)
      for i in range(4):
        y=-.33+i*.07;q=p.copy();b_=np.maximum(np.abs(up_(p)-.006)-.012,np.maximum(np.abs(p[...,1]-y-.25*np.abs(p[...,0]))-.0155,np.abs(p[...,0])-.085));d=np.minimum(d,np.maximum(b_,.13-p[...,2]))
      return d-.003
    S.append((*mesh(lace2,(-.2,-.5,.1),(.2,.1,.42),.0085),C('#ffffff'),'rubber'))
    def st_(p):return np.maximum(np.abs(sole(p))-.006,np.abs(p[...,2]-.064)-.007)
    S.append((*mesh(st_,lo_,hi_,.0085),C('#c8352f'),'rubber'));S=[(a*1.14,b,c_,m_) for a,b,c_,m_ in S];o+=xf(S,R,T)
  o+=xf(edu_head(P.get('face',{})),np.asarray(Rh)*1.12,nk+np.array([0,-.04,.0])+np.asarray(Rh)@np.array([0,0,.83]))
  return o
# ================= CACAO
def cacao(P={}):
  e=P.get('face',{});op,bl,gx,gz=e.get('open',.7),e.get('blink',0),e.get('gx',0),e.get('gz',0)
  bend=P.get('bend',0.);twist=P.get('sway',0.);o=[]
  # deformacao do corpo inteiro (curva suave): x += bend*(z-1.6)^2..., feita nos vertices
  def warp(v):
    v=v.copy();z=v[:,2];k=np.clip(1.75-z,0,3);v[:,0]+=bend*k**2*.35;v[:,1]+=P.get('kick',.0)*k**2*.35;return v
  EY=[(s*.310,-.545,2.43) for s in(-1,1)];er=.235
  mw=.43;z0=1.975;dep=.02+op*.36
  zt=lambda x:z0-.055+.17*np.clip(np.abs(x)/mw,0,1.25)**2
  def mouth2(x,z):
    u=np.clip(1-(x/mw)**2,0,1);return np.maximum(np.maximum(z-zt(x),(zt(x)-dep*u**.6)-z)*.75,np.abs(x)-mw)
  def body(p):
    q=p.copy();q[...,0]=np.abs(q[...,0])
    d=su(ell(p,(0,.03,2.30),(.76,.70,.70)),ell(p,(0,.0,1.45),(.645,.57,.82)),.30)
    d=su(d,cap(p,(0,.06,1.10),(0,.20,.46),.47,.18),.28);d=su(d,ell(p,(0,-.50,2.17),(.50,.36,.21)),.22);d=su(d,ell(q,(.40,-.36,2.02),(.26,.26,.22)),.16)
    d=su(d,ell(p,(0,-.36,1.74),(.44,.28,.24)),.18)
    # nadadeira do dorso
    fx=p*V(1.75,1,1);d=su(d,np.maximum(su(cap(fx,(0,.12,2.70),(0,.38,3.16),.34,.20),cap(fx,(0,.38,3.16),(0,.72,3.34),.20,.05),.12)*.6+smst(.10,-.30,p[...,1])*.6+smst(2.75,2.45,p[...,2])*.4,-9),.10)
    for s in(-1,1):
      t_=p*V(1,1.75,1);d=su(d,su(cap(t_,(0,.33,.42),(s*.30,.26,.20),.17,.155),cap(t_,(s*.30,.26,.20),(s*.60,.14,.20),.155,.035),.08)*.75,.10)
    return d
  def eyes_cut(p,d):
    for c in EY:d=ss(d,sph(p,c,er+.004),.035)
    return d
  def lids(p):
    d=np.full(p.shape[:-1],9.,f32)
    for c in EY:
      sh=np.maximum(sph(p,c,er+.036),-sph(p,c,er+.004));q=p-V(*c);a=np.degrees(np.arctan2(q[...,2],-q[...,1]));m=np.minimum(np.radians(82-bl*100-a),np.radians(a+74-bl*56))*er;d=np.minimum(d,si(sh,m.astype(f32),.02))
    return d
  sh_=[np.array([s*.50,-.02,1.66]) for s in(-1,1)]
  FN=[(P.get('eL',(-.93,-.12,1.50)),P.get('tL',(-1.22,-.20,1.12)),P.get('nL',(0,-1,0))),(P.get('eR',(.93,-.12,1.50)),P.get('tR',(1.22,-.20,1.12)),P.get('nR',(0,-1,0)))]
  def fins(p):
    r=None
    for S_,(E_,T_,N_) in zip(sh_,FN):
      E_,T_=np.array(E_,float),np.array(T_,float);n=np.array(N_,float);n/=np.linalg.norm(n);h=((p-V(*E_))@V(*n));q=p+(h*.75)[...,None]*V(*n) # achata
      a=su(cap(q,S_,E_,.205,.20),cap(q,E_,T_,.20,.095),.10);r=a if r is None else np.minimum(r,a)
    return r
  def full(p):
    d=su(body(p),fins(p)*.8,.13);d=eyes_cut(p,d);d=su(d,lids(p),.03);d=ss(d,np.maximum(mouth2(p[...,0],p[...,2]),p[...,1]+.30),.03)
    for i in range(3): # guelras
      for s in(-1,1):d=ss(d,cap(p,(s*.70,-.02+i*.11,1.98-.02*i),(s*.665,-.0+i*.11,1.74),.012,.012),.03)
    return d
  A=np.array([x for t in FN for x in t[:2]]);lo=np.minimum(A.min(0)-.3,(-.95,-1.05,-.06));hi=np.maximum(A.max(0)+.3,(.95,1.0,3.55));v,f=mesh(full,lo,hi,P.get('h',.0145))
  x,y,z=v.T;ax=np.abs(x);bs=body(v);B1,B2,B3,W_=C('#22a0f4'),C('#1580e0'),C('#55bdfb'),C('#f6fbff')
  c=np.tile(B1,(len(v),1));c=mix(c,B2,smst(-.1,.6,y)*.75);c=mix(c,B3,.55*smst(2.55,2.95,z)*(y<.3))
  arm=smst(.03,.10,bs);w=np.interp(z,[.2,.55,.95,1.5,1.85,2.02,2.6],[.03,.15,.34,.47,.53,.62,.66]);zt_=2.115+.62*np.clip(ax-.10,0,.36)**1.35-4.5*np.clip(ax-.50,0,1)**2;wm=smst(.02,-.02,ax-w)*smst(.016,-.016,z-zt_)*smst(.12,-.05,y)*(1-arm);c=mix(c,W_,wm)
  c=mix(c,C('#0b4f9c'),smst(1.05,.9,np.sqrt(((ax-.095)/.026)**2+((z-2.315)/.036)**2))*(y<-.5))
  hh=np.sin(v[:,0]*0+9*x+4)*np.sin(9.5*z+1.7*y)*np.sin(8*y+2) ;c=mix(c,B2,.45*smst(.50,.60,hh)*(y>.10)*(1-wm))
  c=mix(c,C('#ff9fb0'),.55*np.exp(-(((ax-.56)/.10)**2+((z-2.13)/.075)**2))*(y<-.2)*(1-arm))
  inn=smst(-.03,-.07,bs)*(mouth2(x,z)<.035)*(y<-.25);c=mix(c,C('#1a62a8'),smst(.035,.0,mouth2(x,z))*(y<-.3)*.25*(1-inn));c=mix(c,C('#5a0d14'),inn)
  o.append((warp(v),f,c,'shark'))
  for s,cc in zip((-1,1),EY):
    vv,ff=mesh(lambda p:np.maximum(sph(p,cc,er),p[...,1]-cc[1]-.05),V(*cc)-.25,V(*cc)+.25,.0062);d=(vv-V(*cc))/er;g=np.array([gx+s*.10,-1,gz]);g/=np.linalg.norm(g);a=np.degrees(np.arccos(np.clip(d@g,-1,1)))
    k=np.tile(C('#fdfdff'),(len(vv),1));k=mix(k,C('#0b3f8f'),smst(66,64.5,a));k=mix(k,C('#3fb0ff'),smst(64,52,a)*smst(.35,-.40,d[:,2]-g[2])*.98);k=mix(k,C('#04050a'),smst(53,51,a));k=mix(k,C('#1f6fd0'),.75*smst(52,30,np.degrees(np.arccos(np.clip(d@(np.array([0,-.72,-.69])),-1,1))))*(a<51));o.append((warp(vv),ff,k,'eye'))
    for dx,dz,r_ in((-.34,.42,.088),(.34,-.30,.044),(.12,.52,.026)):
      u=g+np.array([dx,0,dz]);h=np.array(cc)+er*u/np.linalg.norm(u);t=mesh(lambda p:ell(p,h,(r_*.9,.02,r_)),h-.08,h+.08,.007);o.append((warp(t[0]),t[1],C('#ffffff'),'glow'))
  yb=np.linspace(-1.0,0,200)
  def syb(x,z):
    b=body(np.stack([np.full(200,x),yb,np.full(200,z)],-1).astype(f32))<0;return float(yb[np.argmax(b)]) if b.any() else -.4
  def brw(p):
    d=np.full(p.shape[:-1],9.,f32)
    for s in(-1,1):
      t=np.linspace(0,1,7);X=.17+.27*t;Z=2.775+.035*np.sin(t*3.1)-.055*t+e.get('brow',0)*.06;Y=[syb(X[u],Z[u])-.008 for u in range(7)]
      for u in range(6):d=np.minimum(d,cap(p,(s*X[u],Y[u],Z[u]),(s*X[u+1],Y[u+1],Z[u+1]),.026-.010*t[u],.026-.010*t[u+1]))
    return d
  o.append((*mesh(brw,(-.55,-.9,2.6),(.55,-.2,3.0),.010),C('#0f55b5'),'hair'))
  if op>.1:
    ys=np.linspace(-1.0,-.3,260)
    def yat(a,z):
      P_=np.stack([np.full(260,a),ys,np.full(260,z)],-1).astype(f32);b=body(P_)<0;return ys[np.argmax(b)] if b.any() else -.5
    TT=[]
    zb=lambda a:float(zt(np.array(a)))-dep*max(0,1-(a/mw)**2)**.6
    for row,(n,sp,ln,wd,iy,oz) in enumerate(((12,.40,.140,.043,.045,.022),(11,.36,.098,.037,.125,.03))):
      for i in range(n):
        a=-sp+2*sp*i/(n-1);z=float(zt(np.array(a)))+oz;l=ln*(1-.30*(abs(a)/sp)**2)*(1.28 if row==0 and i in(2,9) else 1)*(.92+.16*((i*7)%3)/2);TT.append(((a,yat(a,z-.05)+iy,z),(a*.97,yat(a,z-.05)+iy+.035,z-l),wd,.004))
    for i in range(10):
      a=-.33+.66*i/9;z=zb(a)-.03;h=min(.115,dep*.36)*(1-.3*(abs(a)/.33)**2);TT.append(((a,yat(a,z+.05)+.055,z),(a*.97,yat(a,z+.05)+.085,z+h+.03),.043,.004))
    def teeth(p):
      r=np.full(p.shape[:-1],9.,f32)
      for a,b,ra,rb in TT:
        m=np.abs(p[...,0]-a[0])<.09
        if m.any():r[m]=np.minimum(r[m],cap(p[m]*V(1,.8,1),(a[0],a[1]*.8,a[2]),(b[0],b[1]*.8,b[2]),ra,rb))
      return np.maximum(r,mouth2(p[...,0],p[...,2])-.02)
    t=mesh(teeth,(-.52,-1.05,1.45),(.52,-.2,2.28),.0085);o.append((warp(t[0]),t[1],C('#fffdf6'),'tooth'))
    tz=z0-.055-dep*.93;t=mesh(lambda p:np.maximum(su(ell(p,(-.09,-.58,tz),(.17,.22,.10)),ell(p,(.09,-.58,tz),(.17,.22,.10)),.05),mouth2(p[...,0],p[...,2])-.01),(-.4,-.9,tz-.2),(.4,-.3,tz+.2),.013);o.append((warp(t[0]),t[1],C('#f0606a'),'wet'))
  R=np.asarray(P.get('R',np.eye(3)),f32);return xf(o,R,P.get('t',(0,0,0)))

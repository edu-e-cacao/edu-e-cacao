import sys,json,os
import eng as G
from eng import *
import actors as X2
ep_=G.EP;s.setf('V');W,H=1080,1920;RL_=RLS[EP];RE=[]
def loadr():
  V.clear();D.clear();TX.clear();t=0.;RE.clear();ks=[]
  for i,(sc,w,x,a) in enumerate(RL_):
    k=f'r{i}';d=sf.info(AD+k+'.wav').duration if os.path.exists(AD+k+'.wav') else MISS.append(k) or len(x)/13+.4;n=a.split()[0];pre={'breath':.2,'balloon':.35,'end':.4,'dance':.3,'barba':.1}.get(n,.12);post={'end2':2.6,'breath':.7,'barba':.5,'dino':.3,'tomate':.3,'germs':.3}.get(n,.14)
    if 'ronco' in a:post=1.5
    V[k]=t+pre;D[k]=d;TX[k]=(w,x);ks.append(k);e=round((t+pre+d+post)*FPS)/FPS;RE.append(dict(i=i,sc=sc,w=w,act=a,s=t,e=e,a=t+pre,b=t+pre+d));t=e
  s.CAP=[c for k in ks for c in s.chunks(k,22)];V['c2b']=-99.;D['c2b']=1.;TX['c2b']=('x','x');return t
def bgv(F,room,t,cx=0.,z=1.,blur=1,cz=2.2):
  if isb(room):
    ep.plate('cove' if room.startswith('cove') else 'beach');s.bg(F,s.cam(1500+cx*205,1250,1.0*z),t,2 if blur else 0);return
  P=plate(base(room));k=1920/1575*z;l=2 if blur else 0;q=[1,2,4][l];X,Y=min(max(1400+205*cx,540/k+3),2797-540/k),min(max(787.5-205*(cz-2.25),960/k+1),1574-960/k) if z>1 else 787.5
  M=T(540,960)@Sc(k)@T(-X,-Y);cv2.warpAffine(P[l],(M@Sc(q)@T(.5-.5/q,.5-.5/q))[:2],(W,H),dst=F,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return M
def Eb(F,t,x=540,y=2030,k=.92,**kw):s.E_(F,ep.ea(x,y,k),t,**kw)
def Cb(F,t,x,y,k,g,clip=False,**kw):
  d=dict(aL=g[0]+7*sin(t*5),aR=g[1]+7*sin(t*5+1));m=int(round(tl.talk('C',t)[0]));X2.rig.cacao(F,I3,x,y+14*sin(t*2.6),k,rot=3*sin(t*1.8),m=kw.pop('m',m),clip=clip,**{**d,**kw})
def raysv(F,cy,t):
  o=F[::2,::2].copy()
  for q in range(12):a_=q/12*math.tau+t*.35;cv2.fillPoly(o,[np.array([(540,cy),(540+1900*cos(a_),cy+1900*sin(a_)),(540+1900*cos(a_+.2),cy+1900*sin(a_+.2))],np.int32)//2],(190,240,255),cv2.LINE_AA)
  F[:]=cv2.addWeighted(F,.75,cv2.resize(o,(W,H)),.25,0)
def germ(F,n,x,y,h_,r=0,fx=1):put(F,I3,n,x,y,h_,r,1,.5,fx)
UPP=dict(hL=(-330,-1500),hR=(330,-1500),gL='o',gR='o');SC=dict(hL=(-300,-1330),hR=(310,-1330),gL='o',gR='o')
def fr(t):
  F=np.zeros((H,W,3),np.uint8);e=next((x for x in RE if x['s']<=t<x['e']),RE[-1]);k=e['act'].split();n=k[0];u=t-e['s'];p=u/(e['e']-e['s']);v=t-e['a'];va,vb=e['a'],e['b'];f_=v/(vb-va);room=e['sc'];G.NOITE[0]='noite' in room;w=e['w'];z=1+.05*p
  if n=='e':
    bgv(F,room,t,-.6,1.05*z);kw=ep.ge(t,va,vb,e['i']);hd=0
    if 'wow' in k:kw=dict(SC,hL=(-300,-1330+16*sin(t*15)),hR=(310,-1330-16*sin(t*15)));hd=3
    if 'sad' in k or 'angry' in k:hd=5
    Eb(F,t,k=.92*z,hd=hd,**kw)
    if e['i']==0 and not('ronco' in k and t>vb+.1):lab(F,540,300,({2:'10 MINUTOS!',3:'EI!',4:'UFA!'}.get(EP) or JS_[EP]['gancho']),165,v-.3,'#ffd23d','#c2451f',-4,16,'#7a2412')
  elif n=='c':
    if isb(room):M=s.cam(s.CX,1240,1.4*z);ep.plate('cove' if room.startswith('cove') else 'beach');s.bg(F,M,t,2.4);s.C_(F,M,t,**ep.cg(t,va,vb,e['i']))
    else:bgv(F,room,t,.4,z);Cb(F,t,540,1180,1.0*z,(0,34))
  elif n=='mess':
    bgv(F,room,t,-.4,1.02,0);Eb(F,t,k=.72,y=1700,hd=5,**SC)
    for q,(nm,x,y,h_,r) in enumerate((('ball',150,1600,210,20),('car',850,1690,190,0),('brick',330,1760,110,12),('sock',700,1800,200,80),('basket1',930,1420,250,0),('brick',560,1850,110,-15),('ball',990,1830,170,0),('sock',120,1850,190,20),('pile',830,1530,240,0))):zz=float(ob((u-.05*q)/.3));zz>.02 and germ(F,nm,x,y,h_*zz,r)
    lab(F,540,300,'Que bagunça!',140,u-.1,'#ffd23d','#a3281c',-3,14,'#6e1a12')
  elif n=='breath':
    bgv(F,room,t,0,1.02);Cb(F,t,800,1240,.72,(16,0),bl='');Eb(F,t,x=290,y=1800,k=.72,hd=0,m=5,hL=(-300,-1130),hR=(250,-1130),gL='o',gR='o')
    for q in range(24):
      zz=((t*1.0+q/24)%1);draw(F,STK,T(380+520*zz,860+60*sin(q*2.4)*zz-60*zz)@Ro(q*40+t*50)@Sc(.2+.75*zz)@T(-250,-155),.8*(1-zz*.7))
    lab(F,540,300,'BAFÃO!',210,v-.1,'#dcff8a','#4f7d12',-4,16,'#2f4d08')
  elif n=='germs':
    bgv(F,'boca',t,0,1.0,0)
    for q,(x,y) in enumerate(((290,820),(790,820),(290,1240),(790,1240))):germ(F,f'germ{(q+q//2)%2}',x,y-60*abs(sin(t*7+q)),430,9*sin(t*8+q))
    confetti(F,u,70,4);lab(F,540,300,'Festa da cárie!',140,v,'#dcff8a','#7c36d6',-3,14,'#45208a')
  elif n=='item':
    bgv(F,room,t,.3,z);g_=k[1]!='brush';Cb(F,t,540,1600 if g_ else 1330,.86,(14,2));draw(F,GLOW,T(540,660 if g_ else 560)@Sc(13)@T(-64,-64),.6,add=True);germ(F,k[1],540,690+14*sin(t*5),480*float(ob(u/.35))+1,5*sin(t*5)) if g_ else germ(F,k[1],540+70*sin(t*16),560,190,180+3*sin(t*16));lab(F,540,300,' '.join(k[2:]),190,v-.1,'#d9f6ff','#1479b8',-4,16,'#0c4f7d')
    for q in range(20):zz=(t*.9+q/20)%1;draw(F,BUB,T(540+440*sin(q*2.1),1000-620*zz)@Sc(.4+.5*(q%3)/2)@T(-64,-64),1-zz)
  elif n=='crab':
    bgv(F,room,t,.2,1.02,1 if EP==2 else 0);b=abs(sin(t*8));draw(F,GLOW,T(540,1000)@Sc(17)@T(-64,-64),.5,add=True);germ(F,'crab',540,1080-60*b,640,7*sin(t*8))
    if k[1:]==['sock'] or EP==2:germ(F,'sock',560,700-60*b,330,-8+7*sin(t*8));lab(F,540,300,'Meia assombrada?!',112,v-.1,'#ffd23d','#5b2aa8',-3,13,'#35156e')
    else:lab(F,540,300,' '.join(k[1:]) or 'O campeão!',160,v-.1,'#ffd23d','#c2451f',-3,14,'#7a2412')
  elif n=='balloon':
    bgv(F,room,t,-.6,1.0,1);Eb(F,t,k=.80,y=1880,x=430,hd=3,**SC);q=ss((u-.3)/1.6);germ(F,'balao',760+90*sin(t*5)*q,820-900*q,640,8*sin(t*3));lab(F,540,300,'Fuuuiu!',180,u-.4,'#d9f6ff','#1479b8',-5,14,'#0c4f7d')
  elif n=='barba':
    import planos
    if not planos._B:planos._B.append(Spr(blob(planos._barb,430,480)))
    M=s.cam(s.CX,1240,1.45*z);ep.plate('cove');s.bg(F,M,t,2.4);s.C_(F,M,t,aL=-10+8*sin(t*3),aR=20+10*sin(t*5),rot=0,dy=0);X,Y=(M@np.array([s.CX,s.CY,1]))[:2];k_=s.CS*M[0,0];q=float(ob((u-.2)/.4))
    if q>.02:draw(F,planos._B[0],T(X+18*k_,Y-325*k_)@Ro(2*sin(t*4)-4)@Sc(1.02*k_*q)@T(-216,-60))
    lab(F,540,290,'Vovô Cação!',165,u-.6,'#ffd23d','#a3441c',-4,14,'#6e2a10')
  elif n=='ped':
    M=s.cam(2140,1600,1.75*z);ep.plate('beach');s.bg(F,M,t,1.8);ep.ped(F,M,t,2140,1960-abs(sin(t*7))*26,.62,'happy',up=1);lab(F,540,300,'Por favor!',180,v-.4,'#ffd23d','#c2451f',-3,14,'#7a2412')
  elif n=='dino':
    bgv(F,'cozinha',t,0,1.02);Eb(F,t,k=.86,y=1880,hd=0,m=int(5*abs(sin(t*7))) if v<1 else int(round(tl.talk('E',t)[0])),hL=(-240,-1180+50*sin(t*9)),hR=(250,-1180-50*sin(t*9)),gL='o',gR='o',lean=5*sin(t*4));[germ(F,'brocolis',90+q*225,1680-24*abs(sin(t*5+q)),420+60*(q%2),5*sin(t*4+q)) for q in range(5)];lab(F,540,290,'RAAAAU!',190,v,'#c9ffb0','#1b7a3a',3*sin(t*20),16,'#0f4626')
  elif n=='tomate':
    ep.plate('beach');M=s.cam(s.EX+10,1290,1.75*z);s.bg(F,M,t,3);B=F.copy();s.E_(F,M,t,hd=5,hrot=0,**SC);X,Y=(M@np.array([s.EX+4,s.EY-.5*1640,1]))[:2];r=int(120*M[0,0]);yy,xx=np.ogrid[:H,:W];d_=((xx-X)/(r*1.05))**2+((yy-Y)/(r*.95))**2;m_=(np.clip(1.25-d_,0,1)*ss(v/1.))[...,None]*(np.abs(F.astype(np.int16)-B).max(2)>8)[...,None];F[:]=np.clip(F*(1-m_*np.array([.62,.55,.05]))+m_*np.array([10,5,40]),0,255).astype(np.uint8);germ(F,'tomate',880,1210,330*float(ob((v-.8)/.4))+1,6*sin(t*4));lab(F,540,260,'TOMATE!',180,v-.9,'#ffd23d','#c81e1e',-4,14,'#7a0f0f')
  elif n=='dance':
    bgv(F,'palco',t,0,1.0,0);bt=60/JB;b=u/bt;sw=sin(math.pi*b);bn=abs(sw);o=np.zeros((H//4,W//4,3),np.uint8)
    for q in range(6):
      a_=.55*sin(t*1.1+q*.9)+(q-2.5)*.16;x0=(60+q*190)/4;cl=[(216,79,255),(255,232,64),(77,225,255)][(q+int(b/4))%3];cv2.fillPoly(o,[np.array([(x0-4,-5),(x0+4,-5),(x0+420*sin(a_)+38,420*cos(a_)),(x0+420*sin(a_)-38,420*cos(a_))],np.int32)],tuple(int(c*(.3+.25*bn)) for c in cl),cv2.LINE_AA)
    F[:]=cv2.add(F,cv2.resize(cv2.GaussianBlur(o,(0,0),3),(W,H)));Eb(F,t,x=300,y=1700-30*bn,k=.70,hd=0,m=int(3+2*sin(t*15)),hL=(-320,-1330-170*sw),hR=(320,-1330+170*sw),gL='o',gR='o',hrot=7*sw,lean=4*sw);Cb(F,t,785,1290-40*bn,.72,(-10+26*sw,26+26*sw))
    for q in range(6):zz=(t*.6+q/6)%1;draw(F,ep.NOTE[q%2],T(110+q*175,900-420*zz)@Ro(14*sin(t*4+q))@Sc(.9)@T(-64,-64),1-zz)
    if f_<.5:lab(F,540,300,'Música nova!',150,u-.1,'#fff2a0','#c21f8a',-3,16,'#5a0f4a')
    else:zz=t-(va+.5*(vb-va));draw(F,ep.STAR,T(540,235)@Ro(8*sin(t*3))@Sc(1.7*float(ob(zz/.35)))@T(-128,-132));lab(F,540,247,'10',190,zz-.1,'#ffe9c0','#a3441c',0,12,'#6e2a10');lab(F,540,462,({2:'missões!',3:'palavras e gestos!',4:'segredos!'}.get(EP) or JS_[EP]['dez']),84,zz-.2,'#d9f6ff','#1479b8',-2,12,'#0c4f7d')
  else:
    E1=next(x for x in RE if x['act']=='end');u7=t-E1['s'];sw=sin(t*7);rm='sala' if EP==2 else 'beach';bgv(F,rm,t,.2,1.0,1);raysv(F,820,t);la=n=='end2' and t>vb+.3
    Eb(F,t,x=285,y=2230-24*abs(sw),k=.86,hd=0,hL=(-330,-1500+40*sw),hR=(200,-850),gL='o',**(dict(bl='happy') if la else {}));Cb(F,t,790,1450-24*abs(sin(t*7+1)),.86,(-14,6+16*sw),**(dict(bl='happy',m=4) if la else {}))
    lab(F,540,215,'As Aventuras de Edu e Cação',66,u7-.1,'#ffffff','#1d3a6e',0,8);a_,b_=TIT[EP];lab(F,540,345,a_,130,u7-.25,'#ffffff','#1d3a6e',-2,14,'#142a52');lab(F,540,500,b_,165,u7-.45,'#ffc23d','#c2451f',-2,18,'#7a2412');lab(F,540,660,f'Episódio {EP} no YouTube!',74,u7-1.1,'#ffffff','#c81e1e',1,8,'#7a0f0f')
    if n=='end2':lab(F,540,1600,'Já tá no canal!',104,v-.2,'#ffd23d','#1479b8',-2,12,'#0c4f7d');confetti(F,v,80,6)
  if n=='e' and 'caixa' in k:germ(F,'caixa',540,1660+8*sin(t*22),520,1.6*sin(t*17))
  if n=='e' and 'ronco' in k and t>vb+.1:lab(F,540+8*sin(t*34),300,'ROOONC!',190,t-vb-.1,'#ffd23d','#5b2aa8',4+2*sin(t*20),15,'#35156e')
  F=cv2.multiply(F,s.VIG,scale=1/255.);s.caption(F,t);return F
JB={2:126,3:124,4:130}.get(EP) or JS_[EP]['musicas']['A']['bpm']
if __name__=='__main__':
  EN=loadr();print(EN)
  if sys.argv[2]=='ev':assert not [m for m in MISS if m[0]=='r'],MISS;json.dump([EN,RE],open(f'/home/claude/ser/out/re{EP}_ev.json','w'))
  if sys.argv[2]=='t':
    ims=[]
    for x in RE:
      for f in(.3,.85):ims.append(cv2.resize(fr(x['s']+f*(x['e']-x['s'])),(216,384),interpolation=cv2.INTER_AREA))
    cv2.imwrite(f'/home/claude/ser/out/re{EP}.jpg',np.vstack([np.hstack(ims[q:q+9]) for q in(0,9)]))
  elif sys.argv[2]=='r':
    assert not [m for m in MISS if m[0]=='r'],MISS
    G.frame=fr;src=f'/home/claude/ser/out/re{EP}.mp4';tmp=src+'.tmp.mp4';pp=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','1',tmp],stdin=subprocess.PIPE)
    for n in range(round(EN*FPS)):pp.stdin.write(cv2.cvtColor(fr((n+.01)/FPS),cv2.COLOR_BGR2RGB).tobytes())
    pp.stdin.close();assert pp.wait()==0;os.rename(tmp,src);print('ok')

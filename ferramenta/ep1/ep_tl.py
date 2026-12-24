import soundfile as sf,sys
from ep_lines import S as LS,R as LR
import tl
FPS=30;OFF=2554/30  # fim da cena 1 (sem o "continua")
def build():
  V0=dict(tl.V);D0=dict(tl.D);T0=dict(tl.TX)
  t=OFF;E=[('l1','*','Olhar o mundo em volta','card 1',t,t+2.9,None)];t+=2.9;prev=None
  for i,(sc,w,x,a) in enumerate(LS):
    tk=a.split();k=f's{i}'
    if w=='*':d=2.6;st=t
    elif w=='M':d=(sf.info(f'aud/{sc}_E.wav').duration-2);st=t
    else:
      pre=.12 if sc==prev else .7
      if tk[0] in('five','flip'):pre+=.1
      if a.startswith('broken'):pre=1.3
      post=.13
      if 'find' in tk:post=1.5
      if tk[0]=='trash' and tk[1]=='3':post=1.6
      if 'breathe' in tk:post=.7
      if a=='choice':post=1.1
      if tk[0]=='quiz':post=.45 if len(tk)>2 else .75
      if 'count' in tk:pre=.06;post=.32
      if a=='jar 0 drop':post=.8
      if tk[0] in('crab','vista','build'):post=.7
      if a=='edped castle':post=.6
      if tk[0]=='five':post=1.2
      if a in('puffer big','puffer eat'):post=.5
      if tk[0]=='flip':pre=2.3;post=.8
      if x.endswith('?') and post==.2:post=.35
      dd=sf.info(f'aud/{k}.wav').duration;tl.V[k]=t+pre;tl.D[k]=dd;tl.TX[k]=(w,x);d=pre+dd+post;st=t
    e=round((st+d)*FPS)/FPS;E.append((sc,w,x,a,t,e,k if w not in '*M' else None))
    if w=='M':
      for q in 'EC':tl.V[f'{sc}_{q}']=t;tl.D[f'{sc}_{q}']=d-.05;tl.TX[f'{sc}_{q}']=(q,'')
    t=e;prev=sc
  end=round(t+7);E.append(('cred','*','','credits',t,end,None));return E,end
if __name__=='__main__':
  E,end=build();p=None
  for e in E:
    if e[0]!=p:print(e[0],round(e[4],1));p=e[0]
  print(E[-1][4],end)

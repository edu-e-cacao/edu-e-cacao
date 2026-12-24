import eng as P
P.build();f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,t*1000%1000);I=[]
for e in P.EV:
  if e['w']=='M':
    J=P.mj('A' if e['sc']=='m1' else 'B');L=[l for l in J['L'] if l[3]!='G'];bt=60/J['bpm']
    for q,l in enumerate(L):a=e['s']+l[0]*bt;b=e['s']+min((L[q+1][0] if q+1<len(L) else l[0]+8),l[0]+8)*bt-.05;I.append((a,b,'♪ '+l[1]+' ♪'))
  elif e['k']:
    tx=e['tx'];p=[tx]
    if len(tx)>75:m=min((i for i,c in enumerate(tx) if c in ',.!?' and i<len(tx)-3),key=lambda i:abs(i-len(tx)/2));p=[tx[:m+1],tx[m+2:]]
    u=e['a']
    for q in p:d=(e['b']-e['a'])*len(q)/sum(map(len,p));I.append((u,u+d,q));u+=d
open(f'/home/claude/ser/fin/Edu_e_Cacao_Ep{P.EP:02d}_legenda.srt','w').write('\n'.join(f'{i+1}\n{f(a)} --> {f(b)}\n{x}\n' for i,(a,b,x) in enumerate(I)));print(len(I))

import sys,os;sys.path.insert(0,'/home/claude/ep1');os.chdir('/home/claude/ep1')
import numpy as np,kpop
SR=48000
ST=[(112,['F','G','Am','C'],-7),(116,['C','G','Am','F'],-5),(104,['Am','F','Dm','E'],-9),(120,['F','C','G','Am'],-7)]
for n,(bpm,ch,tr) in enumerate(ST):T=64*60/bpm;y=kpop.arr(T+.01,bpm,[(0,8,'rap',ch*2),(32,7,'drop',ch*2),(60,1,'pre',[ch[-1]])],tr);np.save(f'/home/claude/ser/out/bed{n}.npy',y[:int(T*SR)].astype(np.float32))

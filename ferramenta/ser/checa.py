"""checa.py N : barra o episodio se algo estiver errado (falas, duracao, som, palavras proibidas)"""
import sys,os,re,json,subprocess;n=int(sys.argv[1]);sys.path.insert(0,'/home/claude/ser')
from roteiro import EPS,RLS
D='/home/claude/ser/';bad=[]
PRO=r'\b(merda|porra|caralho|droga|idiota|burr[oa]|imbecil|bunda|diabo|inferno|cacete|foda\w*|put[ao]\b|desgraç\w*|maldit\w*|matar|morrer|arma|sangue|gord[oa]|fei[oa]|cala a boca|odeio|comentári\w*)\b'
TX=[(str(q[4]),q[2]) for q in EPS[n] if q[1] not in '*M']+[(f'r{i}',q[2]) for i,q in enumerate(RLS[n])]
for i,t in TX:
  if re.search(PRO,t.lower()):bad.append(f'palavra proibida em {i}: {t}')
c=[q for q in EPS[n] if q[1]=='*']
if len(c)!=10:bad.append(f'{len(c)} cartoes em vez de 10')
V=f'{D}fin/Edu_e_Cacao_Ep{n:02d}_YouTube.mp4';R=f'{D}fin/Edu_e_Cacao_Ep{n:02d}_Convite_Reels.mp4'
def info(p):
  if not os.path.exists(p):bad.append('falta '+p);return 0
  j=json.loads(subprocess.run(['ffprobe','-v','error','-show_format','-show_streams','-of','json',p],capture_output=True,text=True).stdout);k={s['codec_type'] for s in j['streams']}
  if k<{'video','audio'}:bad.append('sem audio ou video: '+p)
  if int(j['format']['size'])>95e6 and 'web' in sys.argv:bad.append('arquivo acima de 95 MB: '+p)
  return float(j['format']['duration'])
d=info(V);r=info(R)
if not 595<=d<=780:bad.append(f'video com {d:.0f}s')
if not 15<=r<=60:bad.append(f'reels com {r:.0f}s')
sys.path.insert(0,'/home/claude/ep1');os.chdir('/home/claude/ep1')
import soundfile as sf
from pk import score
low=[]
for i,t in TX:
  p=f'{D}a{n}/{i}.wav'
  if not os.path.exists(p):bad.append('falta fala '+i);continue
  x,sr=sf.read(p,dtype='float32');s,h=score(x,sr,t)
  if s<.72 and len(t)>14:low.append((i,round(s,2),t,h))
for q in low:print('OUVIR/REGRAVAR',*q,sep=' | ')
if len(low)>4:bad.append(f'{len(low)} falas pouco claras')
print('PROBLEMAS:' if bad else 'APROVADO',*bad,sep='\n- ' if bad else ' ');sys.exit(bool(bad))

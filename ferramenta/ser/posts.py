"""posts.py N : escreve fin/post_N.json (titulo, descricao com capitulos, legendas) a partir de posts_base.json"""
import sys,json
n=sys.argv[1];D='/home/claude/ser/';END,EV=json.load(open(f'{D}out/{n}_ev.json'));B=json.load(open(D+'posts_base.json'))[n];R='https://raw.githubusercontent.com/edu-e-cacao/edu-e-cacao/midia/'
H='#DesenhoInfantil #EducacaoInfantil #EduECacao #VideosParaCriancas #DesenhoAnimado #AprenderBrincando #MusicaInfantil'
T=['desenho infantil','desenho educativo','vídeo para criança','educação infantil','desenho animado em português','música infantil','aprender brincando','historinha infantil','desenho para criança de 3 a 7 anos','edu e cação','as aventuras de edu e cação','tubarão infantil']
mm=lambda t:f'{int(t)//60}:{int(t)%60:02d}';c=[e for e in EV if e['act'].startswith('card')];t0=next(e['e'] for e in EV if e['act']=='title');L=['0:00 Começou a aventura']
for e in c:L.append(f"{mm(t0)} {e['tx']}");t0=e['e']
p=dict(titulo=B['titulo'],descricao=B['resumo']+'\n\nO que a criança aprende:\n'+'\n'.join(L)+'\n\n'+H,tags=T,legenda=B['legenda']+'\n\nEpisódio completo no YouTube: educacaoparacriancas\n\n'+H,video=f'{R}web_Ep{int(n):02d}.mp4',reels=f'{R}Edu_e_Cacao_Ep{int(n):02d}_Convite_Reels.mp4',thumb=f'{R}Edu_e_Cacao_Ep{int(n):02d}_Thumbnail.jpg')
json.dump(p,open(f'{D}fin/post_{n}.json','w'),ensure_ascii=False,indent=1);print(p['titulo'],len(p['titulo']));print(p['descricao'])

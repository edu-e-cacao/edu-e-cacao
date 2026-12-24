# (cena, quem, fala, acao)   E=Edu C=Cacao P=mamae G=germes K=Pedrinho  *=cartao  M=musica
import sys;sys.path.insert(0,'/home/claude/ep2')
from lines2 import S as _S2
CD2={27:'Escovar os dentes',34:'Passar o fio dental',45:'Lavar bem as mãos',55:'Brincou, guardou',61:'Arrumar a cama',67:'Roupa suja no cesto',75:'Ajudar na cozinha',81:'Lixo no lugar certo',90:'Tomar banho caprichado',100:'Todo mundo ajuda em casa'}
E2=[(sc,w,CD2.get(i,t),a,i) for sc,w,t,a,i in _S2]
def _ins(after,new):
  j=next(i for i,q in enumerate(E2) if q[4]==after);E2[j+1:j+1]=new
_ins(14,[('banho','E','Uma ervilha? E pode ser um feijão?','e',220),('banho','C','Ervilha, Edu! Ervilha!','c',221)])
_ins(65,[('quarto','E','Cesta de três pontos! Edu é demais!','e happy',222),('quarto','C','Edu... Você errou o cesto.','c',223)])
_ins(98,[('sala','C','Eu cuido das meias! Uma, duas, três... Ué, cadê o par dessa aqui?','c',224),('sala','E','Isso ninguém sabe, Cação. É o maior mistério do mundo!','e',225)])
R2=[('banho','E','Socorro! A minha mãe chega em dez minutos!','e wow'),
('sala','E','E a minha casa tá assim!','mess'),
('sala','C','E o Edu tá com bafo de dragão!','breath'),
('boca','G','Festa da cárie! Uhul!','germs party'),
('banho','C','Escova, escova, escova!','item brush Escova!'),
('sala','E','Tem uma meia andando sozinha!','crab'),
('palco','C','Tem música pra cantar e dançar, e dez missões pra fazer em casa!','dance'),
('sala','E','Operação Casa Limpa! Episódio novo de As Aventuras de Edu e Cação, no YouTube!','end'),
('sala','C','Chama a família toda, marujo!','end2')]
L3=[
('beach','E','Bom dia, mar! Bom dia, sol! Bom dia, celular... Não, celular não!','e happy'),
('beach','C','Bom dia, rapaz! Dormiu bem? Tomou café? Penteou o cabelo?','two'),
('beach','E','Que cabelo, Cação?','e'),
('beach','C','Ops! Desculpa, marujo!','c'),
('beach','K','Oi, Edu! Oi, Cação! Hoje é o meu aniversário! Vai ter festa na praia!','ped'),
('beach','E','Festa? Oba! Vai ter bolo?','e happy'),
('beach','K','Vai! Só que eu tô nervoso. E se ninguém quiser brincar comigo?','ped sad'),
('beach','C','Calma, Pedrinho! Eu conheço um segredo do fundo do mar: as palavras mágicas!','c'),
('beach','E','Mágicas? Tipo abracadabra?','e think'),
('beach','C','Melhor ainda! Elas abrem sorrisos! Vem com a gente, criançada!','title'),
('coveA','C','A primeira é fácil: bom dia, boa tarde, e boa noite!','c'),
('coveA','E','Bom dia, pedra! Bom dia, coqueiro! Bom dia, siri!','crab'),
('coveA','C','Quando a gente cumprimenta, a outra pessoa se sente vista. É um abraço feito de voz!','c'),
('coveA','E','Vamos treinar? Quando eu falar oi, você responde aí de casa! Oi!','e point'),
('coveA','C','Não ouvi! Mais alto, marujada!','c listen'),
('coveA','E','Oi! Agora sim! Até o coqueiro respondeu!','two happy'),
('coveA','*','Dizer bom dia','card 1'),
('coveB','E','Cação, me dá esse balão aí! Agora!','e angry'),
('coveB','C','Ih, rapaz! O balão se assustou e foi embora!','balloon away'),
('coveB','C','Tenta de novo, com a palavra mágica número dois: por favor!','c'),
('coveB','E','Cação, por favor, você me empresta o balão?','e'),
('coveB','C','Claro que empresto! Olha só, ele voltou!','balloon back'),
('coveB','E','Funcionou! Por favor, por favor, por favor! Quero um milhão de balões!','balloon many'),
('coveB','C','Calma! Assim você sai voando!','balloon fly'),
('coveB','*','Pedir por favor','card 2'),
('coveC','E','Olha! O caranguejo trouxe uma concha de presente pra mim!','item shell Que linda!'),
('coveC','C','E o que é que a gente fala quando ganha uma coisa?','c'),
('coveC','E','Tem mais?','e'),
('coveC','C','Não, Edu! A gente fala: obrigado!','c'),
('coveC','E','Ah! Obrigado, caranguejo! Obrigado, sol! Obrigado, mamãe! Obrigado, papai!','e happy'),
('coveC','C','Agradecer deixa o coração quentinho. O seu, e o de quem ouviu!','two hearts'),
('coveC','*','Dizer obrigado','card 3'),
('coveC','E','Isso merece uma música! Solta o som, galerinha!','two happy'),
('m1','M','','song'),
('beach','K','Quem mexeu no meu castelo? Tá todo amassado!','ped sad'),
('beach','E','Foi... o vento! Isso! Um vento com um sapato igualzinho ao meu!','e wow'),
('beach','C','Edu... O vento não usa tênis.','c'),
('beach','E','Tá bom. Fui eu, Pedrinho. Pisei sem querer. Me desculpa?','edped sorry'),
('beach','K','Eu desculpo! Você me ajuda a fazer outro?','ped'),
('beach','C','Viu? Pedir desculpa não é só falar. É consertar também!','steps3 Falar a verdade|Pedir desculpa|Ajudar a consertar'),
('beach','E','Ficou mais bonito do que antes!','edped castle'),
('beach','*','Pedir desculpa','card 4'),
('coveD','E','Eu primeiro! Eu primeiro! Eu primeiro no escorregador!','two'),
('coveD','C','Epa! Olha a fila! Tem um peixinho, uma tartaruga, e um baiacu na sua frente!','fila'),
('coveD','E','Mas esperar é tão chato!','e sad'),
('coveD','C','Então vamos esperar brincando! Conta comigo: um, dois, três, quatro, cinco!','count'),
('coveD','E','Já é a minha vez? Passou rapidinho!','e happy'),
('coveD','C','Esperar a vez é um presente que a gente dá pro outro!','c'),
('coveD','*','Esperar a minha vez','card 5'),
('beach2','K','Chegou o bolo! Mas é um só, e a gente é um montão!','item bolo Um bolão!'),
('beach2','E','Deixa comigo! Um pedaço pra mim, outro pra mim, e outro pra mim!','e happy'),
('beach2','C','Edu! E os convidados?','c'),
('beach2','E','Ah... Um pro Pedrinho, um pro Cação, um pro caranguejo, e um pra mim!','share'),
('beach2','C','Repartiu, e a festa aumentou! Bolo dividido é bolo mais gostoso!','two happy'),
('beach2','E','Cação... Você comeu o prato também!','e wow'),
('beach2','*','Dividir com os amigos','card 6'),
('coveE','E','Cação, por que o baiacu tá todo estufado ali no cantinho?','under puffer'),
('coveE','C','Porque ele ficou bravo, e não contou pra ninguém. Aí foi enchendo, enchendo...','puffer big'),
('coveE','E','Eu também encho às vezes. Parece que vou virar um balão!','e'),
('coveE','C','Todo mundo sente raiva, tristeza, medo e alegria. Sentir não é errado!','feel'),
('coveE','C','O segredo é respirar, e contar: eu tô triste, eu tô bravo, eu tô com medo.','c breathe'),
('coveE','E','Respira comigo, criançada! Puxa o ar... e solta! Fuuuu!','e breathe'),
('coveE','C','E conta pra mamãe, pro papai, ou pra um adulto que cuida de você.','c'),
('coveE','*','Falar o que eu sinto','card 7'),
('coveF','E','Cação, por que você tem cauda e eu não tenho?','two'),
('coveF','C','E por que você tem barba e eu não tenho?','c'),
('coveF','E','Imagina você de barba!','barba'),
('coveF','C','Fiquei a cara do meu avô! Cada um é de um jeito, e é isso que deixa o mar colorido!','under'),
('coveF','E','Tem gente que usa óculos, tem gente que usa cadeira de rodas, tem gente que fala com as mãos.','e'),
('coveF','C','E todo mundo pode brincar junto! É só dar um jeitinho na brincadeira!','two happy'),
('coveF','*','Respeitar o jeito de cada um','card 8'),
('beach3','K','Edu, eu queria te contar que...','ped'),
('beach3','E','Ah, eu também! Hoje eu acordei, aí eu vi uma gaivota, aí eu tropecei, aí eu...','e happy'),
('beach3','C','Edu! O Pedrinho tava falando!','c'),
('beach3','E','Xi! Quem fala sem parar, não consegue escutar. Fala, Pedrinho! Sou todo ouvidos!','ears'),
('beach3','K','Eu queria dizer que você é o meu amigo favorito.','ped happy'),
('beach3','E','Ai, caiu um cisco no meu olho. Nos dois olhos!','e sad'),
('beach3','C','Olha só o que você quase perdeu, marujo!','c'),
('beach3','*','Ouvir os amigos','card 9'),
('beach3','E','Pedrinho, vem cá! Abraço de urso!','two happy'),
('beach3','C','Pera! Antes do abraço, a gente pergunta: posso te dar um abraço?','c'),
('beach3','K','Pode! E pode ser bem apertado!','ped happy'),
('beach3','C','E se a pessoa falar não, tudo bem! Dá pra dar um tchauzinho, ou um toca aqui!','steps3 Abraço|Toca aqui!|Tchauzinho'),
('beach3','E','O corpo é de cada um, e a gente respeita!','e point'),
('beach3','*','Pedir antes de abraçar','card 10'),
('beach3','C','Agora sim, a festa tá completa! Bora cantar pro Pedrinho!','two happy'),
('m2','M','','song'),
('beach3','K','Essa foi a melhor festa do mundo! Obrigado, Edu! Obrigado, Cação!','ped happy'),
('beach3','E','De nada! E você aí de casa, qual palavra mágica vai usar hoje?','e point'),
('beach3','C','Conta pra mamãe, pro papai, ou pra quem tá aí do seu lado!','c'),
('beach3','E','Por favor, volta na semana que vem! Obrigado por assistir!','two hearts'),
('beach3','C','E boa noite, coqueiro!','c'),
('beach3','E','Ele respondeu! Você ouviu? Ele respondeu!','e wow'),
]
R3=[('beach','E','Me dá esse balão agora!','e angry'),
('cove','C','Ih, rapaz! O balão fugiu!','balloon away'),
('cove','C','Faltou a palavra mágica!','c'),
('cove','E','Abracadabra?','e'),
('beach','K','Não! É por favor!','ped happy'),
('cove','E','Tem bolo, tem baiacu bravo, e tem o Cação de barba!','barba'),
('palco','C','Tem música nova pra cantar, e dez palavras e gestos mágicos!','dance'),
('beach','E','As Palavras Mágicas! Episódio novo de As Aventuras de Edu e Cação, no YouTube!','end'),
('beach','C','Por favor, vem assistir com a gente!','end2')]
L4=[
('beach','E','Uf... uf... Cação... Eu corri tanto...','e sad'),
('beach','C','Correu de onde até onde?','c'),
('beach','E','Do sofá até a geladeira.','e'),
('beach','C','Misericórdia, rapaz! E a Grande Corrida da Praia é hoje!','two'),
('beach','E','Corrida? Contra quem?','e think'),
('beach','C','Contra ele! O campeão do mar, o mais rápido de todos... O caranguejo!','crab'),
('beach','E','Ele corre de lado! Vai ser moleza!','e happy'),
('beach','C','Será? Pra ganhar, você precisa de um supercorpo! E eu vou ser o seu treinador!','title'),
('coveA','C','Primeira lição do supercorpo: beber água!','c'),
('coveA','E','Eu bebo! Eu bebo refrigerante, que tem água!','e'),
('coveA','C','Não vale, espertinho! Água de verdade, daquela sem gosto e sem bolinha!','item copo Água!'),
('coveA','E','Glu, glu, glu, glu... Aaah! Tô me sentindo uma planta feliz!','e happy'),
('coveA','C','Seu corpo é quase todo feito de água. Se ela acaba, ele fica cansado!','c'),
('coveA','E','Leva a garrafinha pra escola, pro parque, e pra todo lugar!','item bottle Minha garrafinha!'),
('coveA','*','Beber bastante água','card 1'),
('cozinha','C','Segunda lição: comer fruta!','two'),
('cozinha','E','Eu comi fruta! Bala de morango!','e'),
('cozinha','C','Bala não é fruta, Edu! Fruta nasce em árvore, não em papelzinho!','c'),
('cozinha','C','Banana dá energia! Maçã é crocante! Melancia mata a sede!','frutas'),
('cozinha','E','Nhac! Hum... Isso é bom demais! Por que ninguém me contou?','e happy'),
('cozinha','C','A sua mãe te conta todo dia, marujo!','c'),
('cozinha','*','Comer frutas','card 2'),
('cozinha2','E','Olha o meu prato! Macarrão, arroz, batata e pão!','item prato0 Tudo amarelo!'),
('cozinha2','C','Tá faltando cor aí! Prato de campeão parece um arco-íris!','c'),
('cozinha2','C','Verde do brócolis, laranja da cenoura, vermelho do tomate, e o feijão, que é craque!','cores'),
('cozinha2','E','Brócolis? Eca! Parece uma arvorezinha!','e'),
('cozinha2','C','Então vira um dinossauro, e come a floresta!','c'),
('cozinha2','E','Raaaau! Eu sou o Edussauro Rex! Nhac, nhac, nhac!','dino'),
('cozinha2','C','Não gostou de primeira? Tenta de novo outro dia. A língua também aprende!','c'),
('cozinha2','*','Colorir o prato','card 3'),
('coveB','E','E doce? Doce não pode nunca mais?','e sad'),
('coveB','C','Pode, sim! Só que doce é visita, não mora na casa!','c'),
('coveB','E','Como assim, visita?','e think'),
('coveB','C','Ele aparece de vez em quando, na festa, no passeio... e depois vai embora!','item doce Doce é visita!'),
('coveB','E','Tchau, brigadeiro! Volta logo! Eu vou sentir saudade!','e sad'),
('coveB','C','E depois do doce, o que é que a gente faz, criançada?','c listen'),
('coveB','E','Escova os dentes!','item brush Escova!'),
('coveB','*','Doce só às vezes','card 4'),
('coveB','C','E agora, bora mexer esse corpo! Todo mundo de pé!','two happy'),
('m1','M','','song'),
('coveC','C','Viu só? Dançar também é exercício!','c'),
('coveC','E','Eu achei que exercício era só levantar peso!','e'),
('coveC','C','Pular, correr, nadar, dançar, andar de bicicleta! O corpo ama brincar!','list Pular|Correr|Nadar|Dançar'),
('coveC','E','Faz comigo aí em casa! Mãozinha lá em cima! Mãozinha no pé!','along'),
('coveC','C','Agora pula igual sapo! Um, dois, três!','jump'),
('coveC','E','Croac! Croac! Ai, minhas costas!','e wow'),
('coveC','C','Antes de correr, a gente se estica devagarinho.','c breathe'),
('coveC','*','Mexer o corpo todo dia','card 5'),
('beach2','C','Atenção! Sol forte! Lição número seis: protetor solar e chapéu!','c'),
('beach2','E','Eu não preciso! Eu sou resistente!','e'),
('beach2','C','Edu... A sua careca tá virando um tomate!','tomate'),
('beach2','E','Aaaai! Tá quente! Tá quente! Dá pra fritar um ovo aqui em cima!','e wow'),
('beach2','C','Pede pra um adulto passar protetor, usa chapéu, e descansa na sombra!','item protetor Protetor solar!'),
('beach2','E','Fiquei com cara de sorvete de creme!','e happy'),
('beach2','*','Me proteger do sol','card 6'),
('sala','E','Só mais um videozinho, e eu já vou treinar. Só mais um... Só mais um...','tela'),
('sala','C','Edu, você tá aí faz três horas!','c'),
('sala','E','Três horas? Meus olhos tão quadrados!','quadrado'),
('sala','C','Tela é legal, mas tem hora pra começar, e hora pra acabar!','c'),
('sala','C','Combina o tempo com a mamãe e o papai. E depois, bora brincar lá fora!','two happy'),
('sala','E','Tchau, tela! Oi, mundo!','e happy'),
('sala','*','Hora da tela tem fim','card 7'),
('quarto','E','Já é noite, mas eu não tô com sono! Vou treinar até de manhã!','two'),
('quarto','C','Nada disso! É dormindo que o corpo cresce, e fica forte!','c'),
('quarto','E','Dormindo? Então eu vou ser campeão de olho fechado!','e happy'),
('quarto','C','Banho morninho, pijama, dentes escovados, e uma historinha!','list Banho|Pijama|Dentes|Historinha'),
('quarto','E','Era uma vez um tubarão que... rooonc... fiuuu...','dorme'),
('quarto','C','Shhh! Ele dormiu na primeira frase! Boa noite, marujo.','c'),
('quarto','*','Dormir cedinho','card 8'),
('beach3','E','Bom dia! Hoje é o dia da corrida! Mas... e se eu perder?','e sad'),
('beach3','C','O seu coração tá batendo forte?','c'),
('beach3','E','Tá parecendo um tambor!','heart'),
('beach3','C','Isso é coragem se aquecendo! Diz bem alto: eu consigo!','c'),
('beach3','E','Eu consigo!','e happy'),
('beach3','C','E você de casa, fala também: eu consigo!','c listen'),
('beach3','*','Acreditar em mim','card 9'),
('beach3','C','Preparar... Apontar... Já!','race go'),
('beach3','E','Olha eu correndo! Olha eu correndo!','race mid'),
('beach3','E','Ué! O caranguejo caiu! Ele virou de barriga pra cima!','race fall'),
('beach3','C','Edu! A linha de chegada tá logo ali! É só correr!','c'),
('beach3','E','Não! Primeiro, eu vou ajudar o meu amigo!','race help'),
('beach3','C','E os dois chegaram juntos! Que coisa mais linda, minha gente!','race end'),
('beach3','E','Eu não ganhei a corrida, mas ganhei um amigo!','item medalha Campeões!'),
('beach3','C','Campeão de verdade é quem cuida do corpo, e cuida dos outros!','two hearts'),
('beach3','*','Ajudar quem caiu','card 10'),
('beach3','E','Então bora comemorar com música!','two happy'),
('m2','M','','song'),
('beach3','E','E você, já bebeu água hoje? Então corre lá e bebe um copão!','e point'),
('beach3','C','Conta pra gente qual é a sua fruta favorita! E até a próxima aventura, marujos!','c'),
('beach3','E','Tchau, galerinha! Cação, vamos apostar corrida até a geladeira?','two happy'),
('beach3','C','Vamos! Pra pegar uma melancia!','c'),
('beach3','E','Ei! O caranguejo já tá lá!','crab'),
]
R4=[('beach','E','Uf, uf... Corri do sofá até a geladeira!','e sad'),
('cove','C','Misericórdia, rapaz! E a Grande Corrida é hoje!','c'),
('beach','E','Contra quem?','e'),
('beach','C','Contra ele!','crab'),
('cozinha','E','Raaaau! Eu sou o Edussauro Rex!','dino'),
('beach','C','Edu, a sua careca tá virando um tomate!','tomate'),
('palco','C','Tem música pra dançar, e dez segredos pra ter um supercorpo!','dance'),
('beach','E','O Supercorpo! Episódio novo de As Aventuras de Edu e Cação, no YouTube!','end'),
('beach','C','Será que o Edu ganha a corrida? Vem ver!','end2')]
E3=[(*q,i) for i,q in enumerate(L3)];E4=[(*q,i) for i,q in enumerate(L4)]
EPS={2:E2,3:E3,4:E4};RLS={2:R2,3:R3,4:R4}
TIT={2:('Operação','Casa Limpa!'),3:('As Palavras','Mágicas!'),4:('O','Supercorpo!')}
def _add(E,after,new):
  j=next(i for i,q in enumerate(E) if q[2].startswith(after));E[j+1:j+1]=new
A3=lambda a,n:_add(E3,a,n);A4=lambda a,n:_add(E4,a,n)
A3('Que cabelo',[('beach','C','É mesmo! Você penteia o quê? A barba?','c',300),('beach','E','A barba, a sobrancelha, e os meus sonhos!','e happy',301)])
A3('Festa? Oba',[('beach','C','Edu, primeiro a gente fala: parabéns, Pedrinho!','c',302),('beach','E','Parabéns, Pedrinho! Quantos aninhos você faz?','edped happy',303),('beach','K','Seis! Uma mão inteira, e mais um dedo!','ped happy',304)])
A3('Oi! Agora sim',[('coveA','C','E pra dormir, a gente fala boa noite. Até pra estrela-do-mar!','under',305)])
A3('Calma! Assim você sai',[('coveB','E','Socorro! Por favor, alguém me puxa!','balloon fly',306),('coveB','C','Viu? Até na hora do aperto, você falou por favor!','c',307)])
A3('Tem mais?',[('coveC','C','Rá, rá, rá! Boa tentativa, espertinho!','c',308)])
A3('Edu... O vento',[('beach','E','E se for um vento muito moderno?','e think',309),('beach','C','Edu...','c',310)])
A3('Epa! Olha a fila',[('coveD','E','O baiacu ocupa três lugares!','puffer big',311)])
A3('Então vamos esperar',[('coveD','E','Também dá pra cantar, contar uma piada, ou olhar as nuvens!','e happy',312),('coveD','C','Aquela nuvem ali parece um pão de queijo!','c',313)])
A3('Edu! E os convidados',[('beach2','E','Os convidados podem ficar olhando!','e',314),('beach2','C','Edu!','c',315)])
A3('Repartiu',[('beach2','E','Brinquedo também dá pra dividir! Um pouquinho você, um pouquinho eu!','e',316)])
A3('Edu, eu queria',[])
A3('Eu também encho',[('coveE','C','Quando você perdeu o controle remoto, você ficou enorme!','c',317),('coveE','E','Ele tava na geladeira, Cação! Na geladeira!','e wow',318)])
A3('E conta pra mamãe',[('coveE','C','Olha lá! O baiacu contou o que sentia, e desinchou!','under puffer',319)])
A3('Fiquei a cara',[('coveF','C','E o polvo? Ele tem oito braços, e só um chapéu!','under',320)])
A3('E se a pessoa falar não',[('beach3','E','Toca aqui, Cação!','five',321)])
A3('Conta pra mamãe, pro papai',[('beach3','K','Tchau, gente! Guardei um pedaço de bolo pra você!','ped happy',322)])
A4('Correu de onde',[])
A4('Corrida? Contra',[])
A4('Ele corre de lado',[('beach','C','Ele nunca perdeu uma corrida. E ele tem oito tênis!','crab',300),('beach','E','Oito tênis? Eu só tenho esse par aqui, e ele tem chulé!','e wow',301)])
A4('Glu, glu',[('coveA','C','Na praia, no calor, e depois de brincar, bebe mais ainda!','two',302),('coveA','E','E quando o xixi tá bem clarinho, é sinal que eu bebi direitinho!','e proud',303),('coveA','C','Olha só! O marujo tá estudando!','c',304)])
A4('Banana dá energia',[('cozinha','E','E o abacaxi? Ele tem coroa! Ele é o rei?','e think',305),('cozinha','C','É o rei da feira, rapaz!','c',306)])
A4('Prato' if 0 else 'Verde do brócolis',[('cozinha2','C','E tem que mastigar devagar! O estômago não tem dentinho!','c',307)])
A4('Não gostou de primeira',[('cozinha2','E','Ajudar a lavar a alface também abre o apetite!','e happy',308)])
A4('Tchau, brigadeiro',[('coveB','C','Edu, ele já foi. Pode parar de acenar.','c',309),('coveB','E','Só mais um tchauzinho!','e happy',310)])
A4('Croac',[('coveC','C','Você tem quantos anos, rapaz? Trezentos?','c',311)])
A4('Fiquei com cara',[('beach2','C','Vai de creme com cobertura de óculos!','c',312),('beach2','E','E bebe água! Porque a lição número um ainda tá valendo!','e point',313)])
A4('Três horas? Meus',[('sala','E','O meu bumbum ficou com o formato do sofá!','e wow',314)])
A4('Combina o tempo',[('sala','E','Dá pra pintar, montar bloquinho, ler um gibi, ou inventar uma dança!','e happy',315)])
A4('Banho morninho',[('quarto','E','E o celular?','e',316),('quarto','C','O celular dorme em outro quarto. Ele ronca muito!','c',317)])
A4('Shhh! Ele dormiu',[('quarto','C','Ih... Ele ronca mais que o celular!','dorme',318)])
A4('E você de casa, fala',[('beach3','E','Uau! Deu pra ouvir daqui da praia!','e wow',319)])
A4('Olha eu correndo',[('beach3','C','Vai, Edu! Usa a força do brócolis!','race mid',320)])
A4('Conta pra gente qual',[('beach3','E','A minha é bala de morango! Brincadeira! É melancia!','e happy',321)])

# episodios novos: eps/ep_N.json
import json,glob,os
JS_={}
for _p in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__))+'/eps/ep_*.json')):
  _j=json.load(open(_p));_n=int(_j['n']);JS_[_n]=_j;TIT[_n]=tuple(_j['titulo']);RLS[_n]=[tuple(q) for q in _j['reels']];EPS[_n]=[(*q,i) for i,q in enumerate(_j['cenas'])]

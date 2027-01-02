# Fábrica de episódios: As Aventuras de Edu e Cação

Desenho 2D no estilo do Ep. 1. Edu é o careca de óculos, atrapalhado e carinhoso. Cação é o tubarão de chapéu, esperto e bonachão. Pedrinho é a criança. A mamãe só aparece na voz.

## Preparar a máquina
`bash instala.sh` (uns 5 minutos: baixa as vozes e instala as bibliotecas). Os caminhos são fixos: /home/claude/ep1, ep2 e ser. São 8 GB de memória e 2 núcleos: nunca rode músicas e vídeo ao mesmo tempo, a máquina derruba os programas.

## Criar o episódio N
Escreva `/home/claude/ser/eps/ep_N.json`:

- `n`; `titulo`: 2 linhas curtas da abertura; `gancho`: 1 palavra do início do Reels; `dez`: "dicas!", "segredos!"...
- `cenas`: lista de `[cenario, quem, fala, acao]`. De 110 a 125 linhas, somando uns 5.200 caracteres de fala, para passar de 10 minutos.
- `reels`: 9 linhas no mesmo formato, no máximo 35 segundos.
- `musicas`: `A` e `B`, ver abaixo.
- `thumb`: `{cenario, linha1, linha2, objetos:["nome", ...], layout, paleta}`. Texto curto e chamativo, de 1 a 3 objetos. **O dono pediu em 30/12/2026 capas dinâmicas, que não se repitam.**
  - `layout` (sempre escreva no json): `gigante` (objeto enorme no meio), `closeedu` (cara do Edu gigante), `duelo` (tela rachada, Edu x Cação), `espiando` (só as cabeças embaixo, texto enorme), `chuva` (objetos caindo, Edu no centro), `closecacao` (cara do Cação gigante), `lupa` (mistério na lupa), `fuga` (tudo torto, correndo). Escolha o que combina com a história e que não saiu nos últimos 5 episódios; o `thumb.py` recusa repetido.
  - `paleta`: 0 a 6, diferente da do episódio anterior. `cenario`: varie também, nunca o mesmo da capa anterior (antes era sempre beach).
  - Varie as frases: não comece sempre com "CADÊ" ou "QUEM".
  - `python3 thumb.py N LAYOUT` gera uma prova em /tmp/capa_LAYOUT.jpg. Prove 2 ou 3, olhe ao lado das últimas capas (ramo `midia`) e fique com a mais chamativa: texto inteiro na tela e sem tampar rosto.

### Estrutura fixa
Abertura com uma confusão engraçada, linha com ação `title`, 10 lições, e despedida. Cada lição tem de 8 a 11 linhas e acaba em `[cenario,"*","Nome da lição","card K"]`, com K de 1 a 10. Entram duas músicas: `["m1","M","","song"]` perto da lição 3 ou 4 e `["m2","M","","song"]` perto do fim. Depois da última fala os créditos entram sozinhos.

### Quem
E Edu, C Cação, K Pedrinho, P mamãe, G bichinhos, * cartão, M música.

### Cenários
beach (pôr do sol), coveA até coveF (praia azul), sala, banho, quarto, cozinha, boca. De noite: beachnoite e covenoite (céu estrelado com Lua cheia) e quartonoite (Lua na janela). Pôr um número no fim (cozinha2, beach3) marca lição nova no mesmo lugar e faz a onda de transição. Troque de cenário a cada lição.

### Ações
- Falas: `e` (Edu de perto; variações `e happy|sad|wow|think|angry|point|laugh|proud|breathe`; na praia, `caixa` no fim, como em `e happy caixa`, põe o Edu dentro da caixa de papelão; `ronco` no fim solta um ronco misterioso depois da fala; `palmas` no fim bate palmas), `c` (Cação; `c listen` espera a criança responder, `c breathe`), `two` (os dois; `two happy|hearts`).
- Objeto no centro: `item NOME Texto curto!`. Nomes: brush, paste, soap, ball, car, brick, box, sock, broom, plant, pao, pot, dish, spoon, napkin, balao, balao2, balao3, bolo, fatia, copo, maca, banana2, melancia, abacaxi, brocolis, cenoura, tomate, feijao, prato0, prato1, doce, protetor, medalha, raiva, triste, medo, alegre, orelha, tartaruga, ovo, chegada, crab, puffer, fish0, bucket, kite, hat, glasses, bottle, camera, shell, coin, bike, castle, caixa (papelão, com carinha), mochila, chest (baú), hour (ampulheta), relogio (3 horas), relogio12 (meio-dia/meia-noite), calendario (dezembro), tambor, violao, flauta, chocalho (estes quatro tocam o próprio som depois da fala), dorminhoco (baiacu dormindo, com ronco), ovao (ovo inteiro na areia), ovinho (ovo rachado com olhinhos), coruja, cachorro, borboleta, lua, sol, terra, estrela, nuvem (com gotas), arcoiris, foguete, fases (4 fases da Lua), luabalde (balde com a Lua refletida), capbomb (capacete de bombeiro), capobra (capacete de obra), chefchapeu, esteto (estetoscópio), livro, carta, plantacasa (desenho da casa), bauchapeus (baú aberto com chapéus), crabchef e crabobra (caranguejo de padeiro e de pedreiro). Atenção: `ovo` é ovo frito.
- Listas: `list a|b|c|d`, `steps3 a|b|c`.
- Pedrinho (só beach): `ped`, `ped happy`, `ped sad`, `edped happy|sorry|castle`.
- Gags de praia: `crab`, `five` (toca aqui com splash), `under`, `under puffer`, `puffer big`, `balloon away|back|many|fly`, `count` (conta de 1 a 5), `share`, `fila`, `barba`, `ears`, `feel` (as 4 emoções), `along`, `jump`, `heart`, `race go|mid|fall|help|end`.
- Gags de casa: `breath`, `door`, `closet`, `closet fall`, `shower`, `tidy`, `two mess`, `two sock` (sala), `bed make`, `clothes`, `basket`, `sort`, `dorme` (quarto), `pot`, `help`, `danger`, `trash 0..3`, `frutas`, `cores`, `dino` (cozinha), `tela`, `quadrado` (sala), `zoom`, `wash` (banho), `germs`, `germs party|brush|run`, `teeth` (boca).
- Reels: `e wow`, `c`, `mess`, `breath`, `germs party`, `crab TEXTO`, `balloon away`, `barba`, `ped happy`, `dino`, `tomate`, e sempre `dance` (cenário palco), `end` e `end2` nas 3 últimas.

Várias gags trazem letreiros próprios da história original (confira nos quadros de teste). Use só as que combinam com a fala.

### Músicas
Estilo K-pop chiclete: o refrão forte abre a música. Letra e melodia sempre originais. Formato:
`{nome, enfeites:[3 objetos], bpm:120-130, ch:[8 acordes], r:[4], p:[4], H:[4 versos], R:[4 x [E|C, frase]], P:[4 x [pergunta, resposta|0]], pw:"E"|"C"}`
Verso de H: `["Es-co-va, es-co-va!", notas, duracoes, resposta|0]`, uma nota (69 a 79) e uma duração (0.5, 1, 1.5, 2) por sílaba separada com hífen. Cada verso soma no máximo 8 tempos. `_` junta duas vogais. Acordes: C G Am F Dm E. Veja 5 modelos em ser/musicas.py.

## Gravar
```
cd /home/claude/ser
bash produz.sh N falas
bash produz.sh N musicas
python3 eng.py N t a 0+1 5+1 ...   # quadros de teste em out/N_a.jpg (numero da linha + segundos)
python3 reels.py N t               # quadros do Reels em out/reN.jpg
bash produz.sh N video             # uns 50 minutos; rode em segundo plano e acompanhe
bash produz.sh N reels
bash produz.sh N final             # junta, faz a thumbnail, a versao web e a verificacao
```
Olhe os quadros antes do vídeo inteiro: ninguém com a cabeça cortada, letreiro fora do rosto, objeto certo na fala certa.

`checa.py` barra palavra proibida, fala pouco clara, duração errada e arquivo sem som. Só publique com APROVADO. Fala ruim: apague o .wav em aN, reescreva a frase mais simples e grave de novo.

## Conteúdo
Para crianças de 3 a 7 anos. Nada de palavrão, xingamento, violência, medo pesado, marca, dieta, corpo "feio" ou "gordo", nem pedido de dados, compra ou comentário. Fogo, faca, remédio, produto de limpeza, mar e rua: sempre com um adulto. Ninguém guarda segredo de adulto. Fatos de saúde e segurança têm que estar certos. Nunca repita tema, piada central ou música que já saiu (veja eps/ e estado.json).

## Dados da postagem
Acrescente o episódio em `ser/posts_base.json` (titulo, resumo, legenda) e rode `python3 posts.py N`: gera `fin/post_N.json` com título, descrição com os minutos de cada lição, tags, legenda e os links do ramo `midia`.

Fala enrolada: `python3 regrava.py N:LINHA` grava de novo mantendo a duração; depois apague `out/N_mix.wav` e refaça a etapa final.

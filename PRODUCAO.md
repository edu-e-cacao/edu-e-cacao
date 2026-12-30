# Rodada diária

Fale com o dono em português, de um jeito informal.

**Contas certas no Metricool:** marca `educacaodesenho` (YouTube educacaoparacriancas, canal UC9NrxryhjLYSCnfln9PHYUw; TikTok educacaodesenhocriancas; Instagram educacaodesenho). Se getBrandSettings só mostrar `pintaproducoes`, não agende nada: é a produtora do dono.

1. Leia `estado.json`. Veja no Metricool (getScheduledPosts) o que já está agendado, para não repetir.
2. **Agende** o próximo da `fila_para_agendar` para hoje às 19:00 (se já passou das 18:30, para amanhã). Um episódio por dia, com uma exceção pedida pelo dono em 24/12/2026: os episódios 2, 3 e 4 saem todos juntos, assim que o Metricool estiver na conta certa (19:00, 19:20 e 19:40, cada um com os Reels 5 minutos depois). Antes, confira no canal e no Metricool se ele já não postou algum na mão, para não repetir. Dados em `prontos/post_N.json`. Confira antes se os links abrem.
   - 19:00 YouTube tipo video, com a thumbnail (videoThumbnailUrl), madeForKids true, category EDUCATION, public.
   - 19:05 YouTube tipo short, Instagram REEL, TikTok (convite em Reels, com a legenda; o TikTok exige `title` em tiktokData) e Instagram STORY (sem texto).
   - Confirme com getScheduledPosts e passe o número para `agendados`, com a data.
   - Se o limite de publicações do plano acabar, priorize o vídeo do YouTube e avise o dono.
3. **Produza** um episódio novo só se a fila tiver menos de 2 (contando o que vai sair hoje, sobra pelo menos 1 para amanhã). Siga `ferramenta/LEIAME.md` do começo ao fim, com tema, história, piadas e músicas inéditos. `checa.py N` precisa dar APROVADO e os quadros precisam ser vistos antes do vídeo inteiro.
   - **Capa sempre diferente** (pedido do dono em 30/12/2026): layout, cores e cenário não podem repetir os das últimas capas. Veja `thumb` em `ferramenta/LEIAME.md`.
4. Envie `web_EpNN.mp4` (menos de 95 MB), o Reels e a thumbnail para o ramo `midia`, recriando o ramo do zero e mantendo só os episódios que ainda não foram ao ar e os 2 últimos. Atualize `eps/`, `prontos/` e `estado.json` no ramo `main`.
5. Mande os arquivos para o dono e diga em poucas linhas o que foi agendado, com título e hora, e o que falhou, se algo falhou.

O dono autorizou postar sem perguntar a cada episódio, só nessas contas e só com episódio aprovado. Pare quando ele pedir. Se uma conta, um link ou a verificação falhar, não improvise outro caminho: guarde o que ficou pronto e explique.

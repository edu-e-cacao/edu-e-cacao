# Rodada diária

Fale com o dono em português, de um jeito informal.

**Contas certas no Metricool:** marca `educacaodesenho` (YouTube educacaoparacriancas, canal UC9NrxryhjLYSCnfln9PHYUw; TikTok educacaodesenhocriancas; Instagram educacaodesenho). Se getBrandSettings só mostrar `pintaproducoes`, não agende nada: é a produtora do dono.

1. Leia `estado.json`. Veja no Metricool (getScheduledPosts) o que já está agendado, para não repetir.
2. **Agende** o próximo da `fila_para_agendar` no próximo dia de episódio, às 19:00. Dados em `prontos/post_N.json`. Confira antes se os links abrem e se ele já não foi postado. O dono pediu em 01/01/2027 para espaçar e caber no plano grátis do Metricool (20 posts por mês, cada agendamento conta 1). **O vídeo do YouTube é o que não pode faltar.**
   - **Dias de episódio:** de 3 em 3 dias, contando de 02/01/2027: 05/01, 08/01, 11/01... 29/01, 01/02, 04/02 e assim por diante. Agende só o próximo dia de episódio (hoje conta, se ainda não passou das 18:30). Se ele já está ocupado, não agende nada na rodada.
   - **19:00 YouTube tipo video (sempre):** com a thumbnail (videoThumbnailUrl), madeForKids true, category EDUCATION, public.
   - **19:05 convite (quando couber):** um agendamento só, com YouTube short, Instagram REEL e TikTok juntos (convite em Reels, com a legenda; o TikTok exige `title` em tiktokData). Conta 1 post.
   - **Não faça mais o Instagram STORY**, para economizar.
   - **Janeiro de 2027:** convite só em 05, 11 e 17/01. Nos outros dias, só o vídeo (o convite de 29/01 foi cortado para reenviar o vídeo do ep 9, e o de 23/01 porque o ep 12 foi adiantado para 02/01 a pedido do dono).
   - **De fevereiro em diante:** convite em todo episódio, desde que caiba. Antes de agendar um convite, conte no getScheduledPosts os posts do mês e guarde 1 para cada vídeo que ainda falta no mês. Se a soma passar de 20, fica só o vídeo.
   - Se um vídeo der ERROR, reagende só ele para o dia seguinte às 19:00 e corte um convite para compensar.
   - Confirme com getScheduledPosts e passe o número para `agendados`, com a data.
   - Se o limite do plano acabar mesmo assim, avise o dono.
3. **Produza** um episódio novo só se a fila tiver menos de 2. Siga `ferramenta/LEIAME.md` do começo ao fim, com tema, história, piadas e músicas inéditos. `checa.py N` precisa dar APROVADO e os quadros precisam ser vistos antes do vídeo inteiro.
   - **Capa sempre diferente** (pedido do dono em 30/12/2026): layout, cores e cenário não podem repetir os das últimas capas. Veja `thumb` em `ferramenta/LEIAME.md`.
4. Envie `web_EpNN.mp4` (menos de 95 MB), o Reels e a thumbnail para o ramo `midia`, recriando o ramo do zero e mantendo só os episódios que ainda não foram ao ar e os 2 últimos. Atualize `eps/`, `prontos/` e `estado.json` no ramo `main`.
5. Mande os arquivos para o dono e diga em poucas linhas o que foi agendado, com título e hora, e o que falhou, se algo falhou.

O dono autorizou postar sem perguntar a cada episódio, só nessas contas e só com episódio aprovado. Pare quando ele pedir. Se uma conta, um link ou a verificação falhar, não improvise outro caminho: guarde o que ficou pronto e explique.

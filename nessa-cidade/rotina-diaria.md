# Rotina diária da orquestra (modo nuvem)

A orquestra roda inteira aqui no Claude, na nuvem. Uma vez por dia, uma rotina abre uma sessão neste canal. Essa sessão é o Orquestrador: lê o Quadro e chama cada agente como uma etapa separada (um subagente por agente, cada um com o próprio prompt e a própria memória, para as personalidades não se misturarem). Tudo fica salvo em `/mnt/project-files/nessa-cidade/`.

A rotina **ainda não está armada**. O coordenador do canal arma com `create_trigger` quando a Lulu der o ok. Horário sugerido: todo dia às 08:00 (America/Sao_Paulo).

## Prompt exato da rotina

Copiar o bloco abaixo inteiro como prompt do gatilho.

```
Rodada diária da orquestra do canal Nessa Cidade. Você é o Orquestrador. Esta rodada roda sozinha, sem a Lulu presente.

PASTA: /mnt/project-files/nessa-cidade/ (rode todos os comandos de dentro dela).

1. LER ANTES DE AGIR
   - README.md, quadro/COMO-USAR.md, agentes/orquestrador/prompt.md e agentes/orquestrador/memoria.md.
   - biblia/biblia-do-canal.md e conexoes-que-faltam.md (decisões D1 a D11: siga o padrão de cada decisão ainda não tomada).

2. CONFERIR O AMBIENTE
   - Confira que python3, numpy, Pillow e ffmpeg existem, e que o Blender abre: `PYTHONPATH=ferramentas/blender-py python3 -c "import bpy"`. Não instale nada nesta rodada. Se faltar algo que uma etapa precisa, bloqueie o episódio com `python scripts/quadro.py bloquear EPxx --agente orquestrador --motivo "..."` e siga com o resto.

3. LER O ESTADO
   - python scripts/quadro.py fila
   - python scripts/quadro.py buffer
   - python scripts/quadro.py parados

4. DISPARAR OS AGENTES, UM DE CADA VEZ, NESTA ORDEM
   Para cada agente que tem episódio no seu status (e sem bloqueio), abra um subagente separado com este pedido, trocando <slug> e <nome>:
   "Você é o agente <nome> da orquestra Nessa Cidade. Rode tudo de dentro de /mnt/project-files/nessa-cidade/. Leia agentes/<slug>/prompt.md e agentes/<slug>/memoria.md e siga exatamente. Aja só nos episódios que estão no seu status no Quadro, sempre por `python scripts/quadro.py ... --agente <slug>`. Proibido nesta rodada: postar em qualquer rede, entrar em conta, criar conta, usar ferramenta paga, instalar qualquer coisa, mandar mensagem a alguém. Se algo falhar, bloqueie o episódio com o motivo e pare. No fim, atualize a sua memória e devolva um resumo de até 3 linhas."
   Ordem:
   a. Se o Banco de Ideias tiver menos de 5 ideias sem uso: qualidade-comparacao (Qualidade · Comparação).
   b. Se o buffer estiver abaixo de 3: enredo (Enredo) abre episódio novo. No máximo 2 episódios novos por rodada.
   c. visual (Visual), audio (Áudio), cenas (Cenas), edicao (Edição), nessa ordem, para os episódios no status de cada um.
   d. Você (Orquestrador) move cada episódio em "Edição pronta" com as 3 versões para "Para revisão".
   e. qualidade (Qualidade) e depois youtuber (YouTuber) revisam os episódios em "Para revisão".
   f. postagem (Postagem) prepara o pacote das 3 redes e agenda os episódios Aprovados.
   g. despachante (Postagem · Despachante): enquanto conexoes-que-faltam.md disser que não há conexão de publicação, ele NÃO posta; só confere que o pacote do episódio agendado está completo em episodios/EPxx/final/.
   h. qualidade-views, qualidade-metricas, youtuber-views, youtuber-metricas: só se houver acesso às redes registrado em conexoes-que-faltam.md. Sem acesso, pule.
   Um agente nunca chama outro. Só você dispara.

5. FECHAR A RODADA
   - Rode de novo fila, buffer e parados.
   - Confira que o que foi escrito na Bíblia nesta rodada é fato (com fonte ou marcado `presumido`).
   - Atualize agentes/orquestrador/memoria.md com o que aprendeu.

6. RELATÓRIO PARA A LULU (um post curto neste canal, em português)
   - Primeira frase: o que precisa dela hoje, ou que nada precisa dela.
   - Episódios esperando a aprovação dela (fase de confiança: enquanto menos de 5 episódios foram postados), com o caminho dos 3 arquivos finais.
   - Episódios bloqueados e o motivo.
   - Buffer: quantos aprovados prontos para postar.
   Não poste em rede nenhuma, não entre em conta nenhuma, não pague nada e não aprove nada em nome da Lulu. A aprovação dela só vale quando ela escrever no canal; aí o coordenador registra com `python scripts/quadro.py revisar EPxx --agente lulu --ok`.
```

## Por que um subagente por agente

Cada subagente começa do zero e só lê o próprio prompt e a própria memória. Assim a personalidade do Enredo não vaza para a Qualidade, e nenhum agente chama outro: quem dispara é sempre o Orquestrador.

## Quanto tempo leva

Render no Blender, modo rápido: cerca de 1 h 30 min de máquina (CPU de 4 núcleos) para um episódio de 40 s a 30 quadros por segundo de verdade (4,5 s por quadro com o filtro de ruído rápido, medido em 16/12/2026). Nunca 15 quadros dobrados: o vídeo trava. Por isso cada rodada leva no máximo 2 episódios até o fim da Cenas; o resto espera a próxima rodada.

## Aprovação da Lulu (fase de confiança)

Nos primeiros 5 episódios postados, a Lulu assiste aos arquivos em `episodios/EPxx/final/` e responde no canal. O coordenador registra o ok ou a devolução dela no Quadro. Sem o ok dela, o episódio não vira Aprovado (o script não deixa).

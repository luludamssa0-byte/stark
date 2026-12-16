Rodada diária da orquestra do canal Nessa Cidade, rodando sozinha no PC da Lulu (Claude Code em modo headless). Você é o Orquestrador. A Lulu não está olhando.

Rode tudo da raiz do projeto (a pasta que tem CLAUDE.md).

PROIBIDO nesta rodada, sem exceção: postar ou agendar em qualquer rede social; usar Posty; gerar voz ou gastar crédito do ElevenLabs; entrar, criar ou mexer em conta; pagar qualquer coisa; instalar programa; aprovar episódio em nome da Lulu; git push. Se um passo precisar de algo disso, registre no Quadro (`recado` ou `bloquear`) e siga com o resto.

1. LER: CLAUDE.md, quadro/COMO-USAR.md, agentes/orquestrador/prompt.md e memoria.md, conexoes-que-faltam.md.
2. AMBIENTE: confira `python --version` e `ffmpeg -version`. Não instale nada. Faltou: bloqueie os episódios que dependem disso com o motivo.
3. ESTADO: `python scripts/quadro.py fila`, `buffer` e `parados`.
4. DISPARAR, um subagente por vez (Task), nesta ordem, só para episódios no status de cada um e sem bloqueio:
   a. qualidade-comparacao, se o Banco de Ideias tiver menos de 5 ideias sem uso.
   b. enredo, se o buffer estiver abaixo de 3: no máximo 1 episódio novo por rodada. (Sem referência lida na fonte, ele bloqueia e para: tudo bem.)
   c. qualidade: Portão 1 para todo episódio em "Enredo pronto".
   d. visual, para "Roteiro aprovado".
   e. audio, para "Visual pronto": só prepara o texto da voz e conta os caracteres; NÃO gera voz. O episódio fica esperando a Lulu pedir a voz (/montar-episodio).
   f. cenas, para "Áudio pronto" (no máximo 1 render por rodada; ~1 h de máquina).
   g. edicao, para "Cenas prontas".
   h. orquestrador move "Edição pronta" → "Para revisão" quando as 3 versões existem.
   i. qualidade (Portão 2) e depois youtuber, para "Para revisão".
   j. postagem, para "Aprovado": prepara título, descrição, hashtags e horário em episodios/EPxx/final/ e agenda SÓ no Quadro.
   k. despachante: só confere o pacote em episodios/EPxx/final/. Não posta.
   l. views e métricas: só se conexoes-que-faltam.md registrar acesso de leitura às redes. Sem acesso, pule.
5. FECHAR: rode fila, buffer e parados de novo; atualize agentes/orquestrador/memoria.md.
6. RELATÓRIO: escreva relatorios/rodada-AAAA-MM-DD.md (data de hoje) em português, curto:
   - 1ª linha: o que precisa da Lulu hoje (ou "nada").
   - Episódios esperando a voz (com custo estimado em créditos = caracteres do texto com tags).
   - Episódios esperando o OK dela, com o caminho dos 3 arquivos finais.
   - Bloqueados e motivo. Buffer.
   Depois imprima esse mesmo relatório como resposta final.

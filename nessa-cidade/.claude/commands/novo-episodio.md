---
description: Abre um episódio novo e escreve o roteiro v2 (referências reais → remix → 5 ganchos → FALA | NA TELA), depois passa pelo portão da Qualidade. Não gera voz nem cena.
argument-hint: "[ideia opcional: Nessa cidade, ...]"
---

Ideia pedida: $ARGUMENTS

1. Leia `CLAUDE.md` e rode `python scripts/quadro.py fila`.
2. Chame o subagente **enredo** com este pedido: "Abra um episódio novo. Ideia: <a ideia acima; se vazia, a de nota mais alta do Banco que não foi usada>. Siga `agentes/enredo/prompt.md` do passo 1 ao 10: referências reais com `scripts/referencias.py` (mínimo 3 do nicho + 2 de fora, dado lido na fonte), desmontagem, 3 remixes, 5 ganchos pontuados, `roteiro.json` v2 e `checar_roteiro.py` PASSOU. Sem referência suficiente, bloqueie e pare."
3. Se o Enredo bloqueou por falta de referência: mostre ao usuário o que faltou e peça links de vídeos (ele pode colar URLs do YouTube, TikTok ou Instagram). Pare aqui.
4. Chame o subagente **qualidade** para o Portão 1 (roteiro) desse episódio.
5. Mostre ao usuário, nesta ordem:
   - o remix escolhido em 1 linha e os 2 que foram para o Banco;
   - os 5 ganchos com as notas;
   - o roteiro em tabela **FALA | NA TELA**, uma linha por fala;
   - a saída do `checar_roteiro.py` (palavras, segundos estimados);
   - a decisão da Qualidade (Roteiro aprovado ou devolvido, com a fala exata);
   - o custo estimado de voz: caracteres do texto falado com tags (≈ 1 crédito do ElevenLabs por caractere), sem gerar nada.
6. Não gere voz, não renderize e não poste. Para seguir: `/montar-episodio EPxx`.

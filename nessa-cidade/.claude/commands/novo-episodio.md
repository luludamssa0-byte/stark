---
description: Abre um episódio novo num dos 4 canais e escreve o roteiro (referências reais → remix → 5 ganchos → FALA | NA TELA), depois passa pelo portão da Qualidade. Não gera voz nem cena.
argument-hint: "<canal: c1|c2|c3|c4|biografias|nessa|rpg> [ideia opcional]"
---

Pedido: $ARGUMENTS

**Canal.** A 1ª palavra de `$ARGUMENTS` é o canal (c1…c4, número ou apelido: biografias, nessa, rpg). Rode `python scripts/canal.py resolver <1ª palavra>`. Se der erro ou não houver argumento: mostre `python scripts/canal.py listar`, pergunte o canal e pare (não adivinhe). O resto do texto é o pedido. Daqui em diante, todo `quadro.py` e `checar_roteiro.py` leva `--canal <canal>` e todo subagente recebe `canal: <canal>` no começo do pedido. Pastas do canal: `python scripts/canal.py caminhos <canal>`.

1. Leia `CLAUDE.md`, `python scripts/canal.py mostrar <canal>` e `python scripts/canal.py validar <canal>`. Se o canal tiver faltas em `formato` ou `regua`, mostre a lista e diga que o roteiro sai como RASCUNHO (o checador não mede o que falta); se o quadro do canal não existir, crie: `python scripts/quadro.py --canal <canal> iniciar --agente orquestrador`.
2. `python scripts/quadro.py --canal <canal> fila`.
3. Chame o subagente **enredo**: "canal: <canal>. Abra um episódio novo. Ideia: <a do pedido; se vazia, a de nota mais alta do Banco do canal que não foi usada>. Siga `agentes/enredo/prompt.md` e a skill de roteiro do canal (`skill_roteiro`, ou `.claude/skills/roteiro-por-canal/`): referências reais com `scripts/referencias.py` (mínimo do `canal.json → referencias`, dado lido na fonte), desmontagem, 3 remixes, 5 ganchos pontuados, `roteiro.json` com o campo `canal` e `checar_roteiro.py --canal <canal>` PASSOU. Sem referência suficiente, bloqueie e pare."
4. Se o Enredo bloqueou por falta de referência: mostre o que faltou e peça links (YouTube, TikTok ou Instagram). Pare aqui.
5. Chame o subagente **qualidade** ("canal: <canal>. Portão 1 do EPxx").
6. Mostre, nesta ordem: o remix escolhido em 1 linha e os 2 que foram para o Banco; os 5 ganchos com as notas; o roteiro em tabela **FALA | NA TELA**; a saída do checador; a decisão da Qualidade (com a fala exata); o custo estimado de voz pelo `canal.json → voz` (caracteres contados em código × créditos por caractere), sem gerar nada. Se o canal não tem voz definida, diga `[FALTA]`.
7. Não gere voz, não renderize e não poste. Para seguir: `/montar-episodio <canal> EPxx`.

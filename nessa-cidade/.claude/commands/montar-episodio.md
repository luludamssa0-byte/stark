---
description: Leva um episódio de qualquer canal de Roteiro aprovado até Para revisão (Visual → Áudio → Cenas → Edição), parando antes de gastar crédito de voz para pedir confirmação. Nunca posta.
argument-hint: "<canal> EPxx"
---

Pedido: $ARGUMENTS

**Canal.** A 1ª palavra de `$ARGUMENTS` é o canal (c1…c4, número ou apelido: biografias, nessa, rpg). Rode `python scripts/canal.py resolver <1ª palavra>`. Se der erro ou não houver argumento: mostre `python scripts/canal.py listar`, pergunte o canal e pare (não adivinhe). O resto do texto é o pedido. Daqui em diante, todo `quadro.py` e `checar_roteiro.py` leva `--canal <canal>` e todo subagente recebe `canal: <canal>` no começo do pedido. Pastas do canal: `python scripts/canal.py caminhos <canal>`.

1. Nome desta sessão: `montar-<canal>-EPxx`. `python scripts/quadro.py --canal <canal> --sessao montar-<canal>-EPxx pegar EPxx --agente orquestrador --horas 6` (reserva o episódio para esta sessão; se vier "reservado por", outra sessão está nele: pare e diga quem). Todo subagente recebe também `sessao: montar-<canal>-EPxx` e usa `--sessao` em todo `quadro.py`. Depois `python scripts/quadro.py --canal <canal> mostrar EPxx`. Se não estiver em `Roteiro aprovado` ou depois, pare e diga o status (roteiro novo passa antes por `/revisar-roteiro`).
2. `python scripts/canal.py mostrar <canal>`: se `producao` ou `voz` têm `[FALTA]`, pare aqui e liste o que a Lulu precisa decidir (o motor de imagem e a voz deste canal ainda não existem).
3. Confira o ambiente do motor do canal (Canal 3: `python --version`, `ffmpeg -version`, Blender como no README-WINDOWS). Faltou algo: diga o que instalar e pare.
4. Chame os subagentes, um por vez, cada um com "canal: <canal>" e só se o episódio estiver no status dele: **visual**, depois **audio** (prepara o texto da voz com as tags).
5. **Pare e pergunte antes da voz.** Mostre caracteres contados em código × `voz.creditos_por_caractere`, créditos restantes (se o conector estiver ligado, `account_get_usage`), voz e modelo do `canal.json`. Só gere com um "sim" explícito do usuário nesta conversa, uma vez só. Sem "sim": `quadro.py --canal <canal> recado` dizendo que espera a voz, e pare.
6. Com a voz: **cenas** (render) e **edicao** (versões em `<episodios do canal>/EPxx/final/`, uma por plataforma do canal).
7. `python scripts/medir_roteiros.py --canal <canal> EPxx` e mostre gancho real, fim da 2ª fala e duração.
8. **orquestrador** move `Edição pronta → Para revisão`; depois **qualidade** (Portão 2) e **youtuber**.
9. Pare aí e solte a reserva (`quadro.py --canal <canal> --sessao montar-<canal>-EPxx soltar EPxx --agente orquestrador`). Aprovado precisa do OK da Lulu: diga onde estão os arquivos. Não agende e não poste nada.

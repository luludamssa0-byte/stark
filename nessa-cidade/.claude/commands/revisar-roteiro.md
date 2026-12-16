---
description: Revisa um roteiro de qualquer canal como a Qualidade (checador do canal + gestor-de-conteudo modo Revisar + content-principles) e diz em que fala o espectador rolaria.
argument-hint: "<canal> EPxx | <canal> caminho/roteiro.json"
---

Pedido: $ARGUMENTS

**Canal.** A 1ª palavra de `$ARGUMENTS` é o canal (c1…c4, número ou apelido: biografias, nessa, rpg). Rode `python scripts/canal.py resolver <1ª palavra>`. Se der erro ou não houver argumento: mostre `python scripts/canal.py listar`, pergunte o canal e pare (não adivinhe). O resto do texto é o pedido. Daqui em diante, todo `quadro.py` e `checar_roteiro.py` leva `--canal <canal>` e todo subagente recebe `canal: <canal>` no começo do pedido. Pastas do canal: `python scripts/canal.py caminhos <canal>`.

1. Descubra o arquivo: `EPxx` → `<episodios do canal>/EPxx/roteiro.json`; caminho → o próprio arquivo.
2. Rode `python scripts/checar_roteiro.py --canal <canal> <arquivo>`. Se existir `<episodios do canal>/EPxx/audio/voz_elevenlabs.json`, rode também `python scripts/medir_roteiros.py --canal <canal> EPxx` (tempos reais da voz).
3. Se o episódio estiver em `Enredo pronto` no Quadro do canal: chame o subagente **qualidade** ("canal: <canal>. Portão 1 do EPxx") e deixe ele mover ou devolver.
   Em qualquer outro caso (roteiro antigo, arquivo solto): revise você mesmo, sem mexer no Quadro, lendo `.claude/skills/gestor-de-conteudo/SKILL.md` (modo Revisar), `.claude/skills/content-principles/SKILL.md`, a skill de roteiro do canal e a régua do `canal.json` (no Canal 3, também `agentes/regua-roteiro.md`).
4. Responda em português, direto: veredito em 1 linha; **a fala em que você rolaria** e por quê; até 3 problemas (`fala N · atual → problema → direção da correção`); a graça ou a promessa do final em 1 frase; o que salvar.
5. Nunca invente número, view, fato ou fala de referência. Não reescreva o roteiro inteiro, a não ser que o usuário peça.

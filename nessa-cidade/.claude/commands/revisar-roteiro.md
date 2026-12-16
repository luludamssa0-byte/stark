---
description: Revisa um roteiro como a Qualidade (checar_roteiro.py + gestor-de-conteudo modo Revisar + content-principles) e diz em que fala o espectador rolaria. Aceita EPxx ou o caminho de um roteiro.json.
argument-hint: "EPxx | caminho/roteiro.json"
---

Alvo: $ARGUMENTS

1. Descubra o arquivo: `EPxx` → `episodios/EPxx/roteiro.json`; caminho → o próprio arquivo.
2. Rode `python scripts/checar_roteiro.py <arquivo>`. Se existir `episodios/EPxx/audio/voz_elevenlabs.json`, rode também `python scripts/medir_roteiros.py EPxx` (tempos reais da voz).
3. Se o episódio estiver em `Enredo pronto` no Quadro: chame o subagente **qualidade** para o Portão 1 e deixe ele mover ou devolver no Quadro.
   Em qualquer outro caso (roteiro antigo, arquivo solto): faça a revisão você mesmo, sem mexer no Quadro, lendo `.claude/skills/gestor-de-conteudo/SKILL.md` (modo Revisar), `.claude/skills/content-principles/SKILL.md` e `agentes/regua-roteiro.md`.
4. Responda em português, direto:
   - veredito em 1 linha (passa / devolve);
   - **a fala em que você rolaria** e por quê;
   - até 3 problemas, do mais grave ao menos grave, cada um como `fala N · atual → problema → direção da correção`;
   - a graça do final explicada em 1 frase usando a regra (se não der, isso é o problema nº 1);
   - o que salvar (as melhores falas).
5. Nunca invente número, view ou fala de referência. Não reescreva o roteiro inteiro, a não ser que o usuário peça.

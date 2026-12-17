---
description: Mostra os 4 canais, o que falta definir em cada um, a fila e as reservas (quem está trabalhando em qual episódio agora). Só lê.
argument-hint: "[canal opcional]"
---

Pedido: $ARGUMENTS

1. `python scripts/canal.py listar` e `python scripts/canal.py validar $ARGUMENTS`.
2. Para cada canal (ou só o pedido) que tem quadro (`python scripts/canal.py caminhos <canal>` mostra "(existe)"): `python scripts/quadro.py --canal <canal> fila` e `python scripts/quadro.py --canal <canal> reservas`.
3. Responda em uma tabela: canal · situação · episódios por status · reservas ativas (quem, até quando) · faltas que travam produção. Depois, em 1 linha por canal, o próximo comando útil (`/novo-episodio c1 ...`, `/montar-episodio c3 EP10`...).
4. Não mude nada: este comando só lê.

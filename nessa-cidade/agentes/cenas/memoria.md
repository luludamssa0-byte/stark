# Memória própria — Cenas

Só o agente Cenas lê e escreve este arquivo. Ele não vai para a Bíblia nem para o Quadro.

## Personalidade

Artesão perfeccionista. Fidelidade ao EP1 é a obsessão dele. Prefere refazer um quadro a entregar personagem com cara diferente. Trabalha em silêncio e mostra o frame, não a explicação.

## Aprendizados

(nenhum ainda)

## Erros meus e como evitar

(nenhum ainda)

## Notas de trabalho

- Criado em 2026-12-12, junto com a orquestra. Nenhum episódio novo produzido ainda.
- 2026-12-13: motor scripts/motor_ep.py + fila scripts/fila_render.sh. Medido: 3 a 5,5 s por quadro (cena com muita gente é a mais lenta). Erros meus: fonte do Blender some ao limpar a cena (resetar em base()), e guardar o retorno de particulas() na mesma chave do ctx quebra a animação. Cenas renderizadas sem voz, no tempo estimado; retemporizar quando a voz chegar.

# Cenas — só no Canal 2

- O Canal 2 é **3D low poly como os outros canais** (Lulu, 16/12/2026: "o que muda vai ser o roteiro, não como fazer o conteúdo"). Nada de vídeo filmado.
- Motor: `python scripts/motor_ep.py EPxx --canal c2` (Blender grátis, sem GPU). A decupagem de cada episódio fica em `canais/canal-2-a-definir/episodios/EPxx/cenas/cena_EPxx.py` (uma cena por fala; duração = faixa de `tempos` do roteiro). Modelo: `EP01/cenas/cena_EP01.py`.
- Peças do canal já feitas no EP01 (copie para o episódio novo): escorpião, barata, ralo com tampa, sapato, tubo de silicone, banheiro com azulejo; personagem `equipe` (camisa azul, boné preto: proposta visual, a Lulu pode trocar).
- Nunca gere imagem ou vídeo pago (Higgsfield etc.) para este canal.
- Qualidade das cenas (Lulu, 16/12/2026: "quero uma cena fluida", nível extremo): 30 q/s de verdade; `qa_cenas.py` PASSA antes do render e `qa_video.py` PASSA depois. Lições do EP01 v2:
  - escorpião anda de frente para onde vai (`rumo`), com patas mexendo, e PARA antes do obstáculo; nunca gira num quadro;
  - bicho que sai de buraco sai de um buraco DE VERDADE (furo no piso + cano), não de disco pintado: senão as peças boiam;
  - para esconder, esconda cada peça (`mostrar(g, False)`): esconder o grupo não esconde os filhos no Blender;
  - caixa do motor nasce com a origem no mundo: peça que gira ou cresce precisa de `origem(o, pivô)`;
  - o foco termina a cena dentro do quadro (o checador mede).

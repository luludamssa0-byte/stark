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
  - enquadramento: o assunto no meio do quadro e grande (cena 5 do EP01 tinha 40% de chão vazio; câmera mais baixa e perto);
  - objeto na mão virado de perfil para a câmera (o sapato de frente virava um bloco preto);
  - toda a duração da fala tem ação: o bicho foge e sai do quadro (`sai`), o personagem acompanha com a cabeça e relaxa; nada de 4 s parado;
  - movimento longo (bico do silicone no rodapé) em velocidade constante com arranque e freada curtos (`_rampa`), não `suave` em 5 s, que parece parado no começo;
  - tremor e batida com seno ao quadrado (sobe e desce suave), não `abs(sin)`, que trava um quadro a cada batida.
  - deixe espaço em cima para o texto de tela (até 2 linhas, de 240 a 460 px): o `qa_cenas` reprova TEXTO COBRE; se o bicho cruza todas as faixas da legenda, fixe `"legenda": (2, 560)` na cena.

## Lições de 17/12/2026 (Lulu: "o ralo parece tampa de bueiro"; "mais textura e física mais natural"; "efeito sonoro muito alto")
- Objeto de casa tem de parecer o de verdade na proporção e no material: ralo = moldura quadrada cromada + grelha com fendas vazadas (dos dois lados), num porcelanato grande; disco liso do tamanho de um piso vira bueiro.
- Metal com `cromado()` (metálico de verdade, escovado ~0,34; espelho puro reflete o buraco como mancha).
- Toda cena chama `texturizar()` no fim do montar (variação de cor, brilho e relevo fino; tira o plástico liso).
- Coisa que cai obedece gravidade: `Queda(ang0, queda, e)` para tampa com dobradiça (acelera, bate, quica e assenta); objeto jogado anda em parábola e quica ao pousar. Nada de curva suave para queda.
- Personagem parado usa `vida()` (respira, transfere o peso, gira de leve) e a câmera ganha `camera_mao()` bem de leve.
- Com voz: efeitos ~15 dB abaixo da voz e abafados (lowpass), trilha ~14 dB abaixo e abaixando quando a voz fala (montar_sem_voz.py --voz).

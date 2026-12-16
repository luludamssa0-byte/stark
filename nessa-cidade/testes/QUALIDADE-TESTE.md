# Teste: dá para chegar no nível do EP1 aqui na nuvem?

Feito em 2026-12-13, nesta máquina na nuvem, só com ferramentas grátis.

## Resposta curta

Dá para fazer um vídeo blocado completo aqui: imagem, animação, legenda karaokê, som e as 3 versões finais. Não dá para prometer que fica no mesmo nível do EP1, porque nunca vi a imagem do EP1: o vídeo e o `projeto.zip` não estão em nenhum lugar que a orquestra alcança. Com o EP1 em mãos, a comparação vira um teste de 1 minuto.

## O que foi testado

- Primeiro teste, `scripts/bloco3d.py`: motor 3D mínimo em Python (numpy + Pillow), sem GPU, sem navegador e sem nada pago.
- Cena de teste: rua com prédios coloridos, Caio e a avó (bonecos blocados originais, sem marca do Roblox), nuvem de chuva sobre a avó, celular na mão dela, chuva caindo, câmera andando devagar e legenda karaokê com "Quando ela aperta o microfone,".
- Saída: `testes/teste-blocado-quadro.png` e `testes/teste-blocado-3s.mp4` (1080×1920, 30 fps, H.264).
- Tempo de render: cerca de 0,35 s por quadro, ou seja, ~10 s de máquina por segundo de vídeo (~7 min para um episódio de 40 s).

## O que fica igual ao EP1 (pelo que se sabe do EP1)

- Formato vertical 1080×1920 e estrutura de 5 tempos do roteiro.
- Legenda karaokê com a palavra em destaque.
- Áudio: trilha com ducking, efeitos e volume em −14 LUFS, tudo por FFmpeg, como no EP1.
- Personagem blocado original, cenário de cidade, paleta viva.

## O que fica abaixo

- Luz chapada: sem sombra projetada, sem reflexo, sem textura. O visual é "desenho blocado limpo", não render 3D caprichado.
- Animação é escrita em código, movimento por movimento. Andar, gesticular e expressão facial dão trabalho e ficam mais simples.
- Sem sincronia labial.
- O motor desenha as faces em ordem de distância; em cena apertada pode aparecer uma face na frente da outra por engano. A Cenas confere por frames.
- Voz humana grátis ainda não existe aqui: o Kokoro foi reprovado pela Lulu e o ElevenLabs do EP1 é pago. Até a decisão D3, o episódio sai sem narração (efeitos, trilha e texto).

## O que falta para fechar a comparação

1. O vídeo do EP1 e o `projeto.zip`, enviados neste canal. Com eles a Cenas descobre como as imagens foram feitas e mede a diferença quadro a quadro.
2. Se as imagens do EP1 vieram de um gerador de imagem ou vídeo por IA (pago ou não), esse nível não sai do motor em Python. Aí a Lulu decide entre aceitar o visual blocado em código ou liberar a ferramenta pelo nome.

## Segundo teste: Blender (2026-12-13, com o ok da Lulu)

A Lulu escolheu instalar o Blender (grátis). Instalei o pacote oficial `bpy` 5.3.1 do PyPI e refiz a mesma cena com o motor Cycles, sem placa de vídeo.

- Saída: `testes/teste-blender-quadro.png` e `testes/teste-blender-3s.mp4`.
- **Melhorou:** luz de sol com sombra de verdade, céu de chuva, blocos com borda arredondada, olhos com brilho, tela do celular acesa, profundidade na rua. Fica bem mais perto do visual de jogo blocado.
- **Continua igual:** animação escrita em código, boca sem sincronia, sem textura pintada.
- **Tempo (medido):** qualidade cheia (1080×1920, 16 amostras) = 19,6 s por quadro; o clipe de 3 s levou 29 min. Modo rápido (render em 720×1280, 8 amostras, ampliado para 1080×1920) = 5,3 s por quadro, com diferença pequena a olho.
- **Conta de um episódio de 40 s no modo rápido:** 1.200 quadros × 5,3 s ≈ 1 h 47 min. Renderizando a 15 quadros por segundo e repetindo cada quadro no vídeo de 30 fps, cai para ≈ 54 min. **Reprovado (Lulu, 16/12/2026): o vídeo sai travado. Hoje é sempre 30 q/s de verdade; o filtro de ruído rápido baixou o quadro para ≈ 4,5 s.**
- O Eevee (motor rápido do Blender) não roda aqui: precisa de placa de vídeo.
- O Blender ficou guardado em `ferramentas/blender-py/` (1,1 GB), para as próximas sessões usarem sem instalar de novo: `PYTHONPATH=ferramentas/blender-py python3 scripts/blender_cena.py ...`. Testado a partir da pasta do canal.

## Ainda fora

- **HyperFrames, Remotion e Three.js** (skill `video`): precisam de um navegador Chromium. O download do Chromium falhou neste ambiente.

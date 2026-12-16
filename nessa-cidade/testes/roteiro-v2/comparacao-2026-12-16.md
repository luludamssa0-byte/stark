# Teste do sistema novo: EP11 "que calor" × EP08 "churrasco" (16/12/2026)

Roteiro novo: `testes/roteiro-v2/EP11_que_calor.json` (método do Enredo v2: referências → 3 remixes → 5 ganchos pontuados → FALA | NA TELA → checador).
Roteiro antigo comparado: `episodios/EP08/roteiro.json` (mesmo tema: calor, comida de família; o diagnóstico manda refazê-lo primeiro).
Nada foi gravado: zero crédito do ElevenLabs. Tempos do EP11 são estimativa da régua (2,1 palavras/s, medida na voz Fabio); os do EP08 vêm da voz real (`medir_roteiros.py`) quando existem.

## 1. Números (calculados em código)

| | EP08 (antigo) | EP11 (novo) |
|---|---|---|
| `checar_roteiro.py` | REPROVOU, 6 erros e 12 avisos | PASSOU, 2 avisos (tamanho e referências PARCIAIS) |
| Falas | 12 | 10 |
| Palavras | 111 | 82 |
| Duração da fala | 55,6 s (voz real) | ~39 s (estimada) |
| Gancho | 17 palavras, termina em 4,9 s (voz real) | 8 palavras, ~3,8 s |
| Maior fala | 17 palavras | 9 palavras |
| Média por fala | 9,2 | 8,2 |
| Quando o problema aparece | apresentação termina em 14,7 s (voz real) | fala 2, ~8 s: "O forno quebrou." |
| Virada | 29,5 s, 53% (voz real) | ~18,6 s, 48% |
| Texto na tela | nenhum | 10 linhas (placar 31° → 180°) |
| Loop | não | sim (tia Neide da 1ª cena chega no fim) |
| CTA | falado: "Comenta aí." | só na tela e na legenda |
| Tags 1ª→última | mysterious→friendly (molde dos 8) | flatly→nervous |
| Referências | nenhuma | 7 com views lidas na fonte + 1 guia do formato; média do perfil e transcrição em `[FALTA]` |

## 2. Linha a linha (onde o espectador rolaria)

**Abertura.** EP08: "Nessa cidade, o sol só se põe quando o tio fala que a carne tá no ponto." 17 palavras; a regra só fecha na palavra "ponto", perto de 5 s. EP11: "Nessa cidade, cada 'que calor' sobe um grau." 8 palavras, e a imagem mostra a regra acontecendo no mesmo plano (31° → 32°). O espectador já sabe o jogo antes de 4 s e já falou essa frase hoje.

**Segundos 4 a 15.** EP08 gasta "Eu sou o Caio, e o Tio Juarez nunca acha que a carne tá no ponto" repetindo a regra com outras palavras; é aqui que o espectador rola (o diagnóstico mede a apresentação terminando em 14,7 s). EP11: "O Natal é lá em casa. O forno quebrou." O nome do Caio vai na tela e a fala já põe o problema: o narrador precisa de calor. A partir daqui a torcida é ao contrário do normal (que a família reclame).

**Escalada.** EP08 lista três piadas soltas (açougue fiado, aniversário duas vezes, guarda-noturno); são boas, mas cada uma fecha em si e nenhuma deixa pergunta aberta. EP11 tem um placar: "O peru precisa de cento e oitenta graus" abre a pergunta "vai dar?", e cada fala sobe o número na tela (36°, 97°). Cada piada empurra a mesma pergunta.

**Virada.** EP08: "Até que um dia o Tio Juarez virou vegetariano." (molde dos 8 episódios) e depois "Sem carne, sem ponto, sem noite." e "Corri pra ver a grelha." (duas falas de transição que o checador marca). EP11: "Às onze, travou em cento e setenta e nove." Um grau de distância abre uma pergunta nova e menor: quem fala o último? A resposta já estava na tela desde a cena 2 (a vó de casaco que nunca sente calor).

**Clímax e fim.** EP08: "Ele tava assando abobrinha." / "E abobrinha nunca fica no ponto. Faz três semanas que é domingo." O fim é bom, mas o CTA falado ("Comenta aí") vem depois e mata o loop. EP11: a vó tira o casaco, "que calor, hein?", 180°. O fim dobra a regra ("A casa também.") e a tia Neide, que abriu o vídeo no ponto de ônibus, toca a campainha: corte seco para o primeiro quadro.

## 3. O que o teste mostrou sobre o sistema

- O portão funciona: o mesmo checador reprova o EP08 com 6 erros e passa o EP11. O EP10 (teste de 15/12) passa com 2 avisos de estilo.
- O método obriga a decidir coisas que o lote antigo deixava para a voz: o que vai na tela, por que funciona, qual gancho entre 5, onde está o loop.
- **O elo fraco é a referência.** Daqui da nuvem o YouTube bloqueou (pedido de "não sou robô") depois de várias consultas: há views reais de 8 vídeos, mas nenhuma média de perfil, nenhuma transcrição e nenhum viral de fora do nicho. Pela régua, em produção o Enredo **bloquearia** este episódio. Ele está aqui como teste do método, não como roteiro aprovado para gravar.
- O EP11 tem 82 palavras (~39 s). Está na meta (até 80 é o ideal, teto 95), mas o checador avisa que só vale se a referência escolhida tiver esse tamanho; o Short de nicho medido tem 39 s.
- O que ainda não dá para saber sem gravar e postar: se a voz Fabio entrega "que calor, hein?" com o timing certo, e se o placar na tela segura de verdade. O único teste real é retenção no gráfico do YouTube.

## 4. Para virar episódio de verdade (no PC)

1. Completar referências: `python scripts/referencias.py <links> --cookies-from-browser edge -o testes/roteiro-v2/EP11_referencias.json` (média do perfil e transcrição) e achar 2 virais de fora do nicho com contador na tela.
2. Se as referências confirmarem, `python scripts/quadro.py` cria o EP11 e o Enredo coloca este roteiro; o portão da Qualidade roda o checador de novo.
3. Voz: ~1 crédito por caractere; o `prompt_v3` deste roteiro tem 526 caracteres com tags (contado em código), ou seja ~526 créditos dos ~1.056 que restavam em 15/12. Só com o ok da Lulu.

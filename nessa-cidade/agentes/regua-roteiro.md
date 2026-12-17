# Régua do roteiro · v2 (2026-12-15)

Vale para Enredo (escreve), Qualidade e YouTuber (revisam) a partir do próximo episódio. Nasceu do diagnóstico de 2026-12-15 (`relatorios/diagnostico-roteiros-2026-12-15.md`): a Lulu achou os roteiros de EP02 a EP09 "muito ruins" e deu autonomia criativa para refazer o método.
A parte que dá para medir está em código: `python scripts/checar_roteiro.py episodios/EPxx/roteiro.json`. Roteiro que reprova no script não segue: o `quadro.py` roda o checador de novo no portão `Enredo pronto → Roteiro aprovado` (só a Qualidade move). Depois da voz, `python scripts/medir_roteiros.py EPxx` confere os tempos reais. Referências: `python scripts/referencias.py URL ...` (views, média do perfil e legenda lidos na fonte).

Base principal (pedido da Lulu em 2026-12-15): **`gestor-de-conteudo`** (Gestor de Audiência) é o método: referências reais antes de escrever, desmontar cada uma, remix tópico × formato, roteiro FALA | NA TELA. **`content-principles`** (Remy Gaskell, AI with Remy) é a psicologia do espectador, aplicada em silêncio. As duas estão em `skills-externas/` e em `.claude/skills/`, com os créditos.

Apoio: skills `short-form-video-script` (método WATCH), `hook-writer` (mecanismos e nota do gancho) e `storytelling-and-narrative` (método BEATS), da Social Media Skills. O canal tem a própria skill em `.claude/skills/roteiro-nessa-cidade/` (método + régua, para o Claude Code do PC).

## 1. Números (o script confere)

| Item | Regra | Por quê |
|---|---|---|
| Ritmo real | 2,1 palavras por segundo | medido nas vozes do ElevenLabs de EP02 a EP09; o 2,9 do EP1 era outra voz e fez os vídeos saírem com 51 a 61 s |
| Total | meta 55 a 80 palavras (26 a 38 s de fala); até 95 só se a referência escolhida for desse tamanho | o content-principles diz que 60 s já é longo; o gestor-de-conteudo pede 80 a 160 palavras para vídeo educativo falado, e aqui é ficção curta com a voz lenta do v3 |
| Falas | até 10 | |
| Palavras por fala | média até 9 (aviso); fala acima de 14 palavras é aviso | o lote antigo teve 10,3; o content-principles diz que frase curta segura mais |
| Fala de reação | aviso ("pararam pra ver", "silêncio total", "ninguém…") | explicam em vez de mostrar (diagnóstico §2.6) |
| Gancho | "Nessa cidade, ..." com até 10 palavras (meta 8) | a regra tem que ser entendida em ~3,5 s; os antigos levavam 5 a 8 s |
| Fim | a última fala não é pergunta e retoma uma palavra das duas primeiras | loop para o replay |
| Muletas proibidas | "Eu sou o Caio", "Até que um dia", "Comenta aí", "a cidade inteira", "prefeitura", "profissão mais rica", "marque" | estavam em todos ou quase todos os antigos e deixavam os vídeos com cara de molde |

## 0. Antes de escrever (gestor-de-conteudo, etapas 1 a 3)

1. **Público:** uma pessoa só. Para o canal: brasileiro de 16 a 30 anos, rolando o feed no ônibus ou na cama, que vive grupo da família, fila, entrega atrasada, e reconhece a própria vida na regra. Palavras dele: zap, vácuo, tô chegando, Pix, busão.
2. **Referências, sem referência sem roteiro:** 3 a 5 virais do nicho (de onde vem o tópico) e 2 a 4 de outros nichos (de onde vem o formato), cada uma com link, views, média do perfil (boa = 3x a média ou mais), data (de preferência últimos 90 dias) e transcrição. Nunca inventar view nem fala. Faltou, para e registra o que falta.
3. **Desmontar** cada uma (tema, abertura palavra por palavra, o vão, laços, estrutura, objeção, edição olhada nos quadros) e **propor 3 remixes** tópico × formato. O Enredo escolhe 1 (a Lulu deu autonomia criativa) e guarda os outros 2 no Banco de Ideias.
4. **O gancho não se copia:** nasce do espectador e da ideia nova.

## 2. Estrutura v2 (substitui os 5 tempos do EP1 para episódios novos)

1. **Gancho (0 a ~4 s), em 3 trilhas ao mesmo tempo:** a imagem já mostra a regra acontecendo no primeiro quadro, o texto na tela completa a imagem (não repete a fala) e a fala diz a regra em até 10 palavras.
2. **Conflito (até ~8 s):** quem disparou a regra e o que está em jogo para o narrador, numa fala. O nome do narrador vai na tela, não é falado.
3. **Escalada (2 ou 3 falas):** cada consequência piora a situação do narrador, não é piada solta sobre a cidade. Uma imagem nova a cada fala (~2 a 4 s).
4. **Plantar:** um detalhe visível desde a escalada que o final vai pagar (prêmio para quem assiste de novo).
5. **Virada (1 ou 2 falas):** entra direto na cena ("Às oito, abri a porta"), sem frase de transição.
6. **Clímax + desfecho (até 2 falas):** cumpre o que o gancho prometeu e dobra a MESMA regra. Teste: dá para explicar a graça numa frase usando a regra.
7. **Loop:** a última fala ecoa o começo e corta seco para o primeiro quadro.
8. **CTA:** não é falado. Vai em `cta_tela` (aparece na tela no fim) e na legenda do post: pergunta de opinião sobre o tema, sem "marque" e sem "quem".

## 3. Gancho (método da hook-writer)

O Enredo escreve **5 ganchos** com mecanismos diferentes (regra impossível, identidade, história no meio da ação, contraste, número exato) e dá nota 0 a 2 em: lacuna, específico, verdade, cabe em ~4 s, voz do canal, puxada (quem vê precisa da próxima fala). **Verdade e puxada são eliminatórias.** Guarda os 5 em `ganchos_candidatos` com as notas e marca o escolhido.

## 4. Lógica e graça (o revisor confere, não o script)

- A regra é absurda, mas com lógica interna, e a lógica não muda no meio.
- O desfecho usa a regra literalmente (ex.: vácuo → invisível → a festa lotou de gente invisível).
- Nenhuma fala existe só para explicar: cada uma prende, avança ou prepara o final.
- Vê no mudo: com som desligado, `texto_tela` + imagem contam a história.
- Tags de emoção escolhidas por fala; nada de mapa fixo (mysterious no começo, laughs no fim).
- O vídeo não engana: o final entrega exatamente o que o gancho prometeu.
- Linha por linha: a fala 1 vende a 2, a 2 vende a 3. Um laço novo abre antes do anterior fechar.
- A estrutura acima é ponto de partida, não molde (content-principles): se o roteiro serviria trocando o assunto, jogue fora e recomece do espectador.
- CTA: o "comenta X que eu te mando Y" do gestor-de-conteudo é para vídeo educativo; aqui não há o que mandar, então a pergunta de opinião vai na tela.

## 5. Formato do `roteiro.json` v2

Os campos antigos continuam (o `montar_com_voz.py` lê `frases`). Campos novos: `referencias` (link, views, média do perfil, data, o que foi tirado), `remixes` (os 3 propostos), `ganchos_candidatos`, `texto_tela` (um item por fala, pode ser ""), `beats` (imagem por fala, para Visual e Cenas), `cta_tela`, `legenda_post`, `por_que_funciona`. Exemplo completo: `testes/roteiro-v2/EP10_vacuo.json`.

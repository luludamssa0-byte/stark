# Bíblia do Canal · Nessa Cidade

Memória compartilhada da orquestra. **Só fatos.** Todos os agentes leem antes de agir; cada um escreve apenas fatos da própria área, na seção dele.
Aqui NÃO entra tom, personalidade, opinião de estilo nem ordem para outro agente (isso vai na memória própria de cada um).
Todo fato vindo de pesquisa leva a marca `observado` (com fonte) ou `presumido`. Campo que ainda ninguém confirmou fica como `PENDENTE`.

Última revisão: 2026-12-13 (pesquisa de Qualidade·Comparação e YouTuber; relatórios completos em `relatorios/pesquisa-2026-12-13-*.md`).

---

## 1. O canal

| Campo | Valor | Marca |
|---|---|---|
| Nome | Nessa Cidade (Canal 3 da Lulu) | observado: prompt base da Lulu |
| Handle por rede | PENDENTE (decisão da Lulu) | — |
| Redes | YouTube Shorts, Instagram Reels, TikTok | presumido: prompt base diz "assumidas, a Lulu confirma" |
| Cadência | 1 vídeo por dia em cada rede, no máximo | observado: prompt base |
| Papel no negócio | Porta de entrada para vídeos longos (1 pitch de longo a cada 7 Shorts) | observado: prompt base e board "Orquestra dos Canais" |
| Objetivo | Canal monetizado nas 3 redes, rodando quase sozinho | observado: prompt base |
| Fase atual | Canal de teste: a Lulu disse em 2026-12-14 que este canal não vai ser monetizado, "apenas teste". A licença do plano free do ElevenLabs deixa de travar; o crédito "elevenlabs.io" no título continua exigido pelo plano free | observado: mensagem da Lulu |
| Idioma | pt-BR | observado |
| Ordem dos canais | Canal 3 é o primeiro a rodar; o próximo previsto é o Canal 4 | observado: board "Orquestra dos Canais", frame "Decisões em aberto" |

## 2. Fórmula do formato

- **Frase-mãe (gancho, primeira fala e primeiro texto na tela):** `Nessa cidade, [regra absurda do cotidiano].`
- A regra precisa ser **absurda, mas com lógica interna**: uma coisa banal do dia a dia brasileiro (zap, fila, trânsito, família) vira uma lei física ou social da cidade.
- **Narrador em 1ª pessoa**, morador da cidade, que se apresenta na 2ª frase ("Eu sou o Caio...").
- **Estrutura em 5 tempos** (extraída do EP1):
  1. **Gancho** (0 a ~4 s): a regra da cidade.
  2. **Apresentação** (~4 a 10 s): quem narra e o personagem que dispara a regra.
  3. **Desenvolvimento / escalada** (~10 a 21 s): 3 consequências cada vez maiores da regra na cidade (economia, família, serviço público).
  4. **Virada e clímax** (~21 a 35 s): "Até que um dia..." a regra para ou se inverte; correria; revelação; a piada final dobra a regra (o problema volta pior).
  5. **CTA de comentário** (~35 a 38 s): "Na sua cidade, qual regra você quebraria? Comenta aí."
- Fim com pergunta aberta para puxar comentário (os comentários alimentam o Banco de Ideias).
- **Histórico, não molde (2026-12-15):** os 5 tempos acima descrevem o EP1 a EP09. Episódio novo segue a régua v2 (`agentes/regua-roteiro.md`): a Lulu achou os roteiros de EP02–EP09 fracos e deu autonomia criativa para refazer o método (observado: mensagem da Lulu, registrada na régua). Medidas do lote antigo em `relatorios/diagnostico-roteiros-2026-12-15.md` (observado: medido em código na voz real).

## 3. Padrão do EP1 (referência aprovada)

EP1: **"Nessa cidade, todo áudio de zap com mais de um minuto vira chuva"**.

### 3.1 Onde estão os arquivos do EP1

| Arquivo | Onde | Status |
|---|---|---|
| `Nessa Cidade EP1 - audio de zap vira chuva.mp4` (original) | Enviado pela Lulu no chat "Transcrição de voz GitHub Voice Studio" (05/12/2026); a Lulu indica a pasta "Claude outputs" | NÃO acessível desta orquestra (não está no Drive nem nas pastas do projeto) |
| `Nessa Cidade EP1 - projeto.zip` | Pasta "Claude outputs" (segundo a Lulu) | NÃO encontrado (procurado: pastas dos canais do Claude Duet, Google Drive, chats e tarefas anteriores) |
| `Nessa Cidade EP1 - voz Fabio.mp4` (versão final de voz) | Mesmo chat, gerado em 05/12/2026 | Existe; vídeo não pode ser baixado por esta orquestra |
| `Nessa Cidade EP1 - legenda.srt` | Mesmo chat | Lido; tempos usados abaixo |
| Scripts de áudio usados: `separar.py`, `dublar.py`, `montar_qwen.py`, `limpar_voz.py`, `montar_voz.py` | Mesmo chat | Lidos (separar.py e montar_voz.py); ver 3.4 |

### 3.2 Enredo (observado: transcrição e legenda do EP1)

Roteiro final (texto falado, 15 frases):

```
Nessa cidade, todo áudio de zap com mais de um minuto vira chuva.
Eu sou o Caio, e a minha avó manda áudio de sete minutos.
Quando ela aperta o microfone, o tempo fecha.
Vendedor de guarda-chuva virou a profissão mais rica da cidade.
O grupo da família virou enchente.
O moço da previsão do tempo nem olha mais o satélite.
Ele olha o celular da minha avó.
Até que um dia amanheceu sem nenhuma nuvem.
A cidade inteira entrou em pânico.
Corri pra casa dela.
Ela tinha aprendido a digitar.
Tudo em letra maiúscula.
Aí começou a chover granizo.
Na sua cidade, qual regra você quebraria?
Comenta aí.
```

| Tempo | Função | Frase |
|---|---|---|
| Gancho | regra | "Nessa cidade, todo áudio de zap com mais de um minuto vira chuva." |
| Apresentação | narrador + disparador | "Eu sou o Caio... avó manda áudio de sete minutos." / "Quando ela aperta o microfone, o tempo fecha." |
| Escalada 1 | economia | "Vendedor de guarda-chuva virou a profissão mais rica da cidade." |
| Escalada 2 | família | "O grupo da família virou enchente." |
| Escalada 3 | serviço público | "O moço da previsão do tempo nem olha mais o satélite. Ele olha o celular da minha avó." |
| Virada | regra para | "Até que um dia amanheceu sem nenhuma nuvem. A cidade inteira entrou em pânico. Corri pra casa dela." |
| Clímax | revelação | "Ela tinha aprendido a digitar." |
| Desfecho | regra dobra | "Tudo em letra maiúscula. Aí começou a chover granizo." |
| CTA | comentário | "Na sua cidade, qual regra você quebraria? Comenta aí." |

### 3.3 Ritmo (calculado em código a partir da legenda original de 39 s)

| Medida | Valor |
|---|---|
| Duração do vídeo original | 39,0 s |
| Fala do início ao fim | 0,10 s a 37,79 s |
| Frases | 15 |
| Palavras | 109 |
| Velocidade de fala | 2,89 palavras/s |
| Duração média por frase | 2,34 s (mín. 0,63 s, máx. 4,00 s) |
| Fim do gancho | 4,10 s |
| Blocos de legenda | 21 (até ~7 palavras por bloco) |

Versão final com voz "Fabio" e tags de emoção: 45,5 s (observado: chat de 05/12/2026). O vídeo foi esticado palavra por palavra para seguir o ritmo da voz; pausas acima de 0,7 s foram encurtadas.

### 3.4 Áudio (observado: chat de 05/12/2026)

- **Trilha de fundo + efeitos**: presentes no original. A trilha abaixa sozinha quando a voz fala (ducking) e volta nas pausas.
- **Volume final**: padrão de Reels, cerca de −14 LUFS, sem estourar.
- **Voz**: narração masculina jovem, pt-BR. Histórico de testes:
  - Kokoro "alex" (grátis, offline): **reprovada pela Lulu** ("não parece humana").
  - Qwen3-TTS (demo grátis): mais humana, mas com chiado e entonação neutra, sem melodia brasileira. Reprovada no detalhe.
  - 2026-12-13, teste na nuvem: Kokoro fp32 (alex, santa e uma mistura das duas) com ritmo por frase e limpeza de estúdio (48 kHz, −16 LUFS, pausas em silêncio total). Amostras em `testes/voz/`. Sem chiado; alex e a mistura transcrevem sem erro, santa erra palavras. Esperando a Lulu ouvir. XTTS v2, F5-TTS e Chatterbox não deu para testar: o Hugging Face está bloqueado aqui (observado).
  - 2026-12-13: a Lulu descartou as amostras grátis e decidiu narrar pelo ElevenLabs, com as falas normais do roteiro (observado: mensagem da Lulu).
  - Voz "Fabio Oliveira – Deep Portuguese" da biblioteca do ElevenLabs, modelo Eleven v3 com tags de emoção, gerada pela própria Lulu na conta dela: **versão final do EP1**.
- **Licença do ElevenLabs (observado, 2026-12-13):** a conta da Lulu está no plano **free** (lido em `account_get_usage`: 3.020 de 10.000 créditos usados no mês). A página oficial diz que o plano free "não inclui licença comercial e não pode ser usado para nenhum fim comercial" e exige crédito com "elevenlabs.io" ou "11.ai" no título. Fonte: https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform. Para monetizar com essa voz, precisa de plano pago (decisão da Lulu).
- **Download dos MP3 (observado, 2026-12-13 22:57 UTC):** a rede da nuvem ainda bloqueia elevenlabsusercontent.com (proxy 403). Sem o MP3, nenhuma voz nova foi gerada.
- **Limpeza aplicada na voz**: corte de graves inúteis, suavização dos "s", equilíbrio de volume; pausas em silêncio total.
- **Tags de emoção que funcionaram** (por tempo do roteiro): misterioso no gancho, suspiro na avó, sombrio no "tempo fecha", seco no grupo da família, sarcástico no moço da previsão, suspense na virada, tenso e rápido no pânico, surpresa + pausa antes de "letra maiúscula", risada no granizo, simpático no CTA.
- **Conflito em aberto**: o board "Orquestra dos Canais" diz "Canal 3 ... sem áudio"; o prompt base diz "voz só se for humana; se não, só efeitos, trilha e texto". O EP1 saiu com narração. Ver `conexoes-que-faltam.md`, decisão D3.

### 3.5 Visual (parcial)

| Campo | Valor | Marca |
|---|---|---|
| Formato | Vertical 1080×1920 | observado: chat de 05/12/2026 |
| Estilo | Personagem blocado estilo Roblox, **original**, sem marca nem logo do Roblox | observado: prompt base e board ("Sem marca do Roblox, no nível do EP1") |
| Legenda | Legenda queimada estilo karaokê: a palavra falada fica destacada no instante em que é dita | observado: chat de 05/12/2026 |
| Personagens | Caio (narrador, jovem), avó do Caio, vendedor de guarda-chuva, moço da previsão do tempo, moradores | observado: roteiro (aparência PENDENTE) |
| Cenários | Cidade, casa da avó, rua com chuva, estúdio de previsão do tempo, céu limpo, granizo | presumido: deduzido do roteiro |
| Paleta, fonte da legenda, posição do texto, enquadramentos, fps | PENDENTE | precisa do vídeo ou do projeto.zip |

### 3.6 Animação e edição (parcial)

| Campo | Valor | Marca |
|---|---|---|
| Ferramenta que gerou as imagens/cenas do EP1 | PENDENTE | precisa do projeto.zip (primeira missão do agente Cenas) |
| Cenas | 1 ideia visual por frase, troca a cada ~2,3 s em média | presumido: a partir do ritmo da legenda |
| Montagem e mix | FFmpeg + Python (separação de voz MDX-Net onnx, encaixe frase a frase, WSOLA só se não couber, ducking, loudnorm) | observado: scripts do chat |
| Ferramentas de produção grátis disponíveis | skill `kit-gratis` (voz Kokoro/Piper e transcrição Parakeet offline), skill `video` (HyperFrames, Remotion, FFmpeg, Pillow, QA por frames) | observado |
| Imagem blocada na nuvem (modo atual) | Blender 5.3.1 (Cycles, sem GPU) por `scripts/blender_cena.py`: luz de sol com sombra, blocos com borda arredondada; modo rápido 720×1280 ampliado, 8 amostras, ~5,3 s por quadro; sem textura nem sincronia labial. Plano B: `scripts/bloco3d.py` (~0,35 s por quadro, sem sombra) | observado: testes de 2026-12-13 em `testes/` |
| Nível de imagem do novo modo comparado ao EP1 | PENDENTE | sem o vídeo do EP1 não dá para comparar |

## 4. Personagens aprovados

| Personagem | Episódios | Ficha |
|---|---|---|
| Caio (narrador) | EP1 | Jovem morador, narra em 1ª pessoa. Aparência PENDENTE. |
| Avó do Caio | EP1 | Manda áudio de 7 minutos; aprende a digitar em maiúscula. Aparência PENDENTE. |

(Visual atualiza esta tabela. Só entra personagem que passou por Qualidade.)

## 5. Cenários aprovados

| Cenário | Episódios | Descrição |
|---|---|---|
| (preencher a partir do EP1 assim que o vídeo for lido) | | |

## 6. Ideias e regras já usadas (não repetir)

| EP | Regra da cidade | Tema do cotidiano | Disparador | Status |
|---|---|---|---|---|
| EP1 | Áudio de zap com mais de 1 minuto vira chuva | WhatsApp / família | Avó | Feito (fora da orquestra) |

## 7. Log de episódios

| EP | Data | Duração | Redes postadas | Observação |
|---|---|---|---|---|
| EP1 | 2026-12-05 | 39 s (original) / 45,5 s (voz Fabio) | nenhuma registrada | Padrão de referência |

## 8. Desempenho por rede

(Views e Métricas escrevem aqui. Números sempre calculados em código, com data da coleta.)

| EP | Rede | Data da coleta | Views | Retenção média | Curtidas | Comentários | Compart. | Seguidores ganhos |
|---|---|---|---|---|---|---|---|---|

## 9. Relatórios de Comparação

(Comparação escreve aqui: data, o que foi comparado, fatos `observado`/`presumido` com fonte.)

### 2026-12-13 · Nicho e concorrentes (Qualidade·Comparação). Completo em `relatorios/pesquisa-2026-12-13-comparacao.md`

| Fato | Marca | Fonte |
|---|---|---|
| Existe o formato em inglês "In This Town": regra da cidade, narrador em 1ª pessoa, 3D blocado vertical. Uma ferramenta paga (Clippie) já vende modelo pronto desse formato | observado | https://clippie.ai/in-this-town-videos |
| A trend de áudio "In this town everybody goes out partying except me" no TikTok começou em 27/10/2026 e está caindo (6 criadores na última semana contra 115 na anterior) | observado | https://virlo.ai/trends/in-this-town-everybody-goes-out-partying-except |
| No nicho "Roblox storytelling", os ganchos mais fortes abrem com a regra impossível e criam conflito em até 5 s | observado | https://virlo.ai/agents/roblox-storytelling-cg2spb |
| Não foi achado esse formato em pt-BR | observado (busca de 2026-12-13) | relatório |
| A retrospectiva 2026 do YouTube Brasil destaca conteúdo hiperlocal | observado | https://blog.youtube/intl/pt-br/culture-and-trends/os-principais-criadores-musicas-e-temas-em-alta-do-youtube-no-brasil-em-2026/ |
| Mediana de "assistiu até o fim" em 508 mil Shorts: ~45%; 50–60% já é bom | observado (empresa privada) | https://quso.ai/research/video-retention-benchmarks |
| O que nos diferencia do modelo pronto: tema do cotidiano brasileiro e a estrutura do EP1 (regra vira lei, 3 consequências, para, volta pior) | presumido | — |

## 10. O que a audiência pede

(YouTuber · Métricas escreve aqui: pedido, quantas vezes apareceu, rede, data.)

Ainda sem comentários próprios (nada postado). Pesquisa de 2026-12-13 do YouTuber sobre o que o público brasileiro fala agora; completo em `relatorios/pesquisa-2026-12-13-youtuber.md`:

| Tema | Fato | Marca | Fonte |
|---|---|---|---|
| Calor | Inmet com alerta vermelho de onda de calor de 09 a 14/12/2026 em partes de BA, GO, MG, PI e TO | observado | https://istoe.com.br/onda-de-calor-alerta-vermelho-cinco-estados-dezembro-2026 |
| Ônibus | Maiores queixas: falta de pontualidade 34,1%, lotação 28,8%, espera 28,8% (+10 mil respostas) | observado | https://www.autodata.com.br/mobility/2026/08/13/pesquisa-revela-insatisfacao-de-passageiros-com-o-transporte-publico-brasileiro/132441/ |
| Trabalho | Senado aprovou o fim da escala 6x1 em 14/10/2026 | observado | https://www.oliberal.com/politica/senado-aprova-fim-da-escala-6x1-e-reduc-o-da-jornada-de-trabalho-1.1182704 |
| Entrega | Black Friday 2026: maior queixa "produto não entregue" (17,88%) | observado | https://sbtnews.sbt.com.br/noticia/economia/black-friday-tem-5-7-mil-queixas-e-90-ainda-querem-comprar |
| Pix | Pix é o pagamento de 46% das compras de Natal | observado | https://www.spacemoney.com.br/economia/pesquisa-shopee-natal-brasileiros-vao-se-presentear/ |
| Amigo secreto | Só 36% vão participar este ano | observado (data da página não confirmada) | https://sbtnews.sbt.com.br/noticia/brasil/amigo-secreto-perde-popularidade-nas-festas-de-fim-de-ano |
| Datas | Natal, Réveillon, lista de material escolar em janeiro, terça de Carnaval em 09/02/2027 | observado | https://www.infomoney.com.br/brasil/quando-e-carnaval-2027/ |
| Gancho | Mais de 63% dos anúncios de maior clique no TikTok mostram a mensagem nos 3 primeiros segundos | observado (dado de anúncio) | https://ads.tiktok.com/business/library/Auction_Ads_Creative_Tips.pdf |
| CTA | A Meta rebaixa "marque um amigo"/"comente X" sem motivo; pedir opinião sobre o tema não é isca | observado | https://transparency.meta.com/features/approach-to-ranking/content-distribution-guidelines/engagement-bait/ |
| Compartilhar | Instagram: envios por DM por alcance é um dos sinais mais fortes | observado (2024) | https://www.searchenginejournal.com/instagram-algorithm-shift-why-sends-matter-more-than-ever/521389/ |
| Horário | Sem dado do Brasil com método; começar às 12h e às 19h–20h e deixar o Views medir | presumido | relatório |

## 11. Requisitos de monetização

Levantado por Qualidade·Comparação em 2026-12-13, só em fonte oficial. Completo em `relatorios/pesquisa-2026-12-13-comparacao.md`.

| Rede | Requisito | Marca | Fonte |
|---|---|---|---|
| YouTube | Anúncios (YPP): 1.000 inscritos e 10 milhões de views válidas de Shorts em 90 dias (ou 4.000 h em 12 meses). Mudanças no YPP a partir de 01/02/2027 | observado | https://support.google.com/youtube/answer/72851 |
| YouTube | Nível inicial (sem anúncio): 500 inscritos, 3 uploads em 90 dias e 3 milhões de views de Shorts em 90 dias. Brasil incluído | observado | https://support.google.com/youtube/answer/13429240 |
| YouTube | "Conteúdo inautêntico": não monetiza vídeo com cara de modelo, com variação mínima entre vídeos. Permite usar IA para dar imagem a personagem e história inventados por nós | observado | https://support.google.com/youtube/answer/1311392 |
| YouTube | Rótulo de IA obrigatório só para conteúdo realista; animação não realista não precisa | observado | https://support.google.com/youtube/answer/14328491 |
| YouTube | Short acima de 1 min com qualquer reivindicação de Content ID fica bloqueado e não monetiza | observado | https://support.google.com/youtube/answer/15424877 |
| TikTok | Creator Rewards: 18+, 10 mil seguidores, 100 mil views em 30 dias; paga só vídeo **acima de 1 minuto** | observado | https://newsroom.tiktok.com/pt-br/apresentando-o-programa-de-recompensas-do-criador |
| TikTok | Brasil no programa: existe página de termos "-br", mas não foi possível ler | presumido | https://www.tiktok.com/legal/page/global/tiktok-creator-rewards-program-br/en |
| Instagram | Não há fonte oficial que confirme pagamento por Reels no Brasil hoje | observado (falta de fonte) | https://help.instagram.com/427415519366046 |
| Instagram | Desde 02/12/2026, conteúdo de IA realista (inclusive áudio) sem rótulo sai das recomendações | observado | https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/ |
| Voz | A voz do ElevenLabs no plano free não pode ser usada para fim comercial (ver 3.4) | observado | https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform |

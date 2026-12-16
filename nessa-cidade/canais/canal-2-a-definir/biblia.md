# Bíblia — Terra Roxa (Canal 2, governança do Luigi)

**Nome do canal: Terra Roxa. A cidade só de modo indireto** (Lulu, 16/12/2026: "tire em Ribeirão em todos os textos e roteiros, sem isso de nichar"; depois: "o nome continua com Terra Roxa, porém o resto não especifica diretamente Ribeirão, apenas de modo indireto"). Nenhuma fala, texto de tela ou legenda diz "Ribeirão" (o `checar_roteiro.py` reprova: `nomes_proibidos` na régua); referência indireta pode: "aqui", "a cidade", terra vermelha, seca longa.

Só fatos, cada um com fonte. Fonte principal: doc "Canal 2: nicho, temas e roteiros para Ribeirão Preto" (https://claude.ai/artifact/8MAbzJo8oJkF33wJJW68E6) e mensagem da Lulu de 16/12/2026. Regras e números de roteiro ficam em `canal.json` (régua).

## 1. Identidade
| Campo | Valor | Fonte |
|---|---|---|
| O que é | Canal de vídeos da empresa de governança (cuidado e limpeza de casa) do Luigi; o canal é o principal meio de venda | mensagem da Lulu |
| Público | quem cuida de casa; a cidade só de modo indireto, nunca pelo nome | Lulu, 16/12/2026 (antes: Ribeirão Preto) |
| Promessa | Resolver um problema de casa mostrando o "como" (técnica e produto) | doc, regras do canal; cidade só indireta (Lulu, 16/12) |
| Temas | Escorpião, dengue, cupim na chuva; poeira e cinza de queimada na seca | doc; cidade só indireta (Lulu, 16/12) |
| Formato | Vertical, até 60 s, em **3D low poly como os outros canais** (motor Blender do Nessa Cidade; só o roteiro muda); voz gravada pela Lulu (EP01); problema real nos 3 primeiros segundos; um problema por vídeo; texto na tela por passo; fecha pedindo salvar/seguir | mensagem da Lulu, doc; correção da Lulu em 16/12: 3D low poly, sem voz |
| Responsável técnica | Michele revisa a técnica antes de gravar (a base dela ainda está vazia: a entrevista não começou) | doc |
| Plataformas | YouTube, Instagram e TikTok | mensagem da Lulu, 16/12/2026 (corrigida às 13:09 UTC) |
| Voz | a Lulu gera no ElevenLabs, na conta dela (EP01: "Fabio Oliveira - Deep Portuguese"); os agentes não geram voz nem gastam crédito, só medem e montam | arquivo da Lulu, 16/12/2026 |

## 2. Regras de conteúdo (do doc)
- Todo vídeo resolve um problema de casa, mostrando o "como" na tela. Ribeirão nunca pelo nome; "aqui" e "a cidade" podem.
- O gancho mostra o problema real nos 3 primeiros segundos, sem apresentação.
- Um vídeo, um problema. Até 60 segundos.
- Número ou fato só com fonte, e com o ano dito na fala.
- Nada de mistura perigosa, veneno sem orientação ou promessa de saúde. Picada, intoxicação ou praga séria terminam em "procure ajuda".
- Produto aparece como ferramenta do "como", nunca como propaganda solta. Publicidade paga é sempre avisada no vídeo.
- A Michele revisa a técnica antes de gravar.
- Régua antes de postar: 0 a 2 pontos em Gancho, Reconhece (quem cuida de casa se reconhece no problema), Como, Segurança e fato, Produto, Próximo passo; posta com 9 ou mais e Segurança e fato = 2.

## 3. Problemas de casa (dados com fonte, como estão no doc)
Os números abaixo são de Ribeirão Preto. Na fala, só de modo indireto ("a cidade teve...", com o ano falado), nunca com o nome (Lulu, 16/12/2026). A fonte com o nome fica aqui e no `fatos` do roteiro, fora da tela.
| Problema | Dado | Época | Fonte |
|---|---|---|---|
| Escorpião dentro de casa | 1.531 casos em Ribeirão de janeiro a outubro de 2025 | ano todo, mais no calor e na chuva | ACidade ON, dez. 2025 — https://www.acidadeon.com/ribeiraopreto/cotidiano/saiba-o-que-fazer-se-seu-filho-for-picado-por-escorpiao-em-ribeirao-preto/ |
| Mosquito da dengue | cerca de 75% dos criadouros dentro das casas (Butantan) | chuva, novembro a abril | ABC do ABC, nov. 2026 — https://abcdoabc.com.br/dengue-tem-75-dos-criadouros-dentro-de-casa/ |
| Fumaça e cinza de queimada | 24/08/2024: 14 focos de incêndio na cidade, piscina coberta de cinza, atendimentos respiratórios 60% acima da média | seca, julho a outubro | Metrópoles, ago. 2024 — https://www.metropoles.com/sao-paulo/focos-de-incendio-em-plena-cidade-causam-panico-em-ribeirao-preto |
| Poeira de terra | tempestades de poeira em set. e out. de 2021; região com 9,2% de vegetação nativa e solo exposto da cana | setembro e outubro | Jornal da USP, 2021 — https://jornal.usp.br/?p=468528 ; Canal Rural, out. 2021 — https://www.canalrural.com.br/previsao-do-tempo/moradores-de-ribeirao-preto-sp-registram-nova-tempestade-de-poeira/ |
| Ar seco | alertas do Inmet com umidade entre 20% e 30% na região | junho a setembro | ACidade ON, jun. 2024 — https://www.acidadeon.com/ribeiraopreto/cotidiano/novo-alerta-de-perigo-e-emitido-para-grande-parte-do-estado-de-sp-veja-cidades/ |
| Revoada de cupins (aleluias) | saem com calor, umidade e chuva, no fim da tarde, atraídos pela luz (fonte nacional) | começo das chuvas | Catraca Livre, nov. 2026 — https://catracalivre.com.br/noticias/pequenas-asas-espalhadas-perto-das-janelas-podem-indicar-o-inicio-de-uma-revoada-de-cupins/ |
Em aberto: água com calcário em Ribeirão (sem dado confiável; perguntar à Michele).

## 4. Formatos de referência (números como informados pelas fontes)
| Formato | Exemplo | Fonte |
|---|---|---|
| Antes e depois com som real | Luiz Marquex ("Limpei, eae!?"), fogão com 12 milhões de views (número informado por ele) | CNN Brasil, jun. 2023 — https://www.cnnbrasil.com.br/pop/influencers-de-limpeza-viralizam-e-chegam-a-ganhar-ate-r4-100-mil-por-publicacao/ |
| Trabalho pesado narrado | Rhuan Félix, piscina cheia de lama | CNN Brasil, jun. 2023 |
| Truque rápido do "como" | Thaís Mayra (@apaixonada.pelo.meular) | CNN Brasil, jun. 2023 |
| Rotina e casa organizada | Rafa Oliveira (Organize Sem Frescuras), 2 milhões no YouTube | CNN Brasil, jun. 2023 |
| Contexto | #CleanTok passa de 117,8 bilhões de visualizações; 57% dos usuários do TikTok no Brasil conheceram produtos de limpeza lá | Meio & Mensagem, mar. 2024 — https://www.meioemensagem.com.br/proxxima/a-faxina-que-gera-engajamento |
Views e média de perfil desses criadores não foram lidas na fonte original: `[FALTA]` se forem usadas como referência de roteiro.

## 5. Temas ranqueados (doc)
1 Por onde o escorpião entra · 2 Criadouros de dengue escondidos · 3 Noite da revoada de cupins · 4 Ralo: escorpião, barata e cheiro · 5 O que não misturar na faxina · 6 Quintal depois da chuva forte · 7 Cama e sapato contra escorpião · 8 Mofo no armário na chuva · 9 Poeira vermelha que volta · 10 Cinza de queimada na piscina e no quintal · 11 Roupa no varal com fuligem · 12 Janela e tela na poeira · 13 Casa no ar seco · 14 Kit básico da casa daqui · 15 Faxina de 15 minutos no calor · 16 Ventilador e ar-condicionado sujos · 17 Piso que não fica limpo com terra · 18 Mitos de limpeza testados.
Os temas 6, 8, 15, 16 e 17 dependem da técnica da Michele e ainda não têm fonte.

## 6. Episódios
| EP | Tema | Quando | Situação |
|---|---|---|---|
| EP01 | Por onde o escorpião entra | agora (chuva) | roteiro do doc; aguardando revisão da Michele |
| EP02 | Dengue escondida na sua casa | agora | idem; o checador pede o ano dito na fala junto do "75%" |
| EP03 | A noite da revoada de cupins | agora | idem |
| EP04 | A poeira vermelha que volta no dia seguinte | julho a outubro | idem; técnica sem fonte oficial |
| EP05 | Caiu cinza de queimada no quintal | agosto e setembro | idem; técnica sem fonte oficial |

## 7. Da audiência à venda (doc, resumo)
Audiência local → lista de contatos (checklist grátis em troca do WhatsApp) → serviço de governança (faxina técnica e "vistoria da casa") → consultoria → kits por problema → produto próprio (antes: regularização na Anvisa com especialista).

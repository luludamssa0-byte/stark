# Diagnóstico dos roteiros EP02–EP09 · 2026-12-15

Régua: **content-principles** (CP, Remy Gaskell) para a psicologia do espectador e **gestor-de-conteudo** (GC, Gestor de Audiência) para o método. Números medidos em código, nunca de cabeça:

- `python scripts/medir_roteiros.py` → tempos reais da voz do ElevenLabs (`audio/voz_elevenlabs.json`, tempo por palavra) e duração das cenas (`cenas/cNN.json`);
- `python scripts/checar_roteiro.py episodios/EP0*/roteiro.json` → régua v2: os 8 **reprovam** (5 a 7 erros eliminatórios cada).

## Resumo em 6 linhas

1. **As ideias são boas; a construção é que é fraca.** "Tô chegando" empurra a rua, a mãe que estica o caminho e o churrasco que segura o sol são regras que o brasileiro reconhece em 1 s. O problema é como o texto gasta o tempo do espectador.
2. **Os 8 são o mesmo molde com o assunto trocado.** "Eu sou o Caio" 8/8, "Comenta aí" 8/8, "Até que um dia" 7/8, tags de emoção `mysterious → … → friendly` 8/8. Se dá para trocar o assunto e o texto continua funcionando, é fórmula (CP, "formula mode").
3. **O gancho é lento.** Média de 15 palavras e 6,6 s de voz. A palavra absurda da regra chega entre 2,2 s e 6,1 s, e "Nessa cidade," sozinho já come de 1,0 a 1,6 s dos 3 primeiros segundos.
4. **O começo da história só chega em ~16 s.** A apresentação vai até 16,3 s em média, ou seja, ~30% do vídeo. O Caio narra de fora: nada está em jogo para ele.
5. **Do segundo ~16 ao ~31 não há pergunta aberta.** A escalada são 3 piadas soltas sobre a cidade, cada uma fecha em si. É a zona onde o espectador rola.
6. **O fim anuncia e depois espera.** "Até que um dia" telegrafa a virada em 53–62% do vídeo, e os últimos 4 a 5,5 s são um "Comenta aí" falado. O espectador se sente completo e sai (CP §4), e o replay morre.

## 1. Números medidos

`scripts/medir_roteiros.py` (voz real). EP1 para comparação: 109 palavras, 15 frases (7,3 palavras por frase), gancho de 13 palavras terminando em 4,1 s, 39 s no corte original (Bíblia 3.3).

| EP | voz (s) | falas | palavras | pal/s | palavras/fala | falas > 9 palavras | gancho (palavras) | fim do gancho (s) | "Caio" falado em (s) | fim da apresentação (s) | virada em (s / %) | clímax em (%) | CTA falado (s) | cena média / máx. (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EP02 | 50,8 | 12 | 115 | 2,26 | 9,6 | 6 | 13 | 6,1 | 7,2 | 16,7 | 29,0 / 57% | 67% | 5,0 | 4,8 / 6,8 |
| EP03 | 61,4 | 12 | 120 | 1,95 | 10,0 | 7 | 17 | 7,6 | 8,2 | 18,7 | 34,5 / 56% | 72% | 4,8 | 4,9 / 8,1 |
| EP04 | 51,3 | 10 | 119 | 2,32 | 11,9 | 10 | 14 | 6,6 | 8,2 | 18,1 | 31,7 / 62% | 70% | 4,1 | 5,7 / 8,1 |
| EP05 | 52,4 | 12 | 115 | 2,19 | 9,6 | 7 | 13 | 5,8 | 6,5 | 13,2 | 27,9 / 53% | 76% | 4,6 | 4,7 / 6,2 |
| EP06 | 57,4 | 12 | 115 | 2,00 | 9,6 | 6 | 16 | 7,0 | 8,1 | 15,7 | 32,4 / 56% | 77% | 4,4 | 4,7 / 7,6 |
| EP07 | 56,2 | 10 | 113 | 2,01 | 11,3 | 6 | 15 | 7,4 | 8,3 | 15,3 | 32,3 / 58% | 74% | 4,2 | 5,5 / 9,5 |
| EP08 | 55,6 | 12 | 110 | 1,98 | 9,2 | 4 | 17 | 4,9 | 6,1 | 14,7 | 29,5 / 53% | 74% | 4,9 | 4,5 / 8,1 |
| EP09 | 54,0 | 11 | 121 | 2,24 | 11,0 | 6 | 17 | 7,3 | 8,3 | 17,8 | 29,7 / 55% | 68% | 5,5 | 5,3 / 8,1 |
| **média** | **54,9** | 11,4 | 116 | 2,10 | **10,3** | 6,5 | **15,2** | **6,6** | 7,6 | **16,3** | 30,9 / 56% | 72% | **4,7** | 5,0 / 7,8 |

Quando a **palavra absurda** da regra é dita (medido na voz):

| EP | palavra | em (s) | "Nessa cidade," termina em (s) |
|---|---|---|---|
| EP02 | empurra | 3,3 | 1,2 |
| EP03 | ganha (corpo) | 3,0 | 1,4 |
| EP04 | encolhe | 2,9 | 1,6 |
| EP05 | banho | **4,9** | 1,4 |
| EP06 | estica | **6,1** | 1,4 |
| EP07 | desiste | 3,8 | 1,6 |
| EP08 | põe (o sol) | 2,2 | 1,0 |
| EP09 | grita | **4,9** | 1,3 |

Leitura:
- **Os vídeos ficaram 12 a 22 s mais longos que o EP1** (39 s no corte original, 45,5 s na versão com a voz Fabio), com quase o mesmo número de palavras (110 a 121 contra 109). O lote foi escrito no ritmo do EP1 (2,9 pal/s); a voz Fabio no `eleven_v3` fala 2,1. Ninguém cortou texto quando a voz saiu mais lenta. O CP §2 diz que, em vídeo curto, 60 s já é longo, e o custo de tempo entra na conta do espectador.
- **As frases cresceram:** 10,3 palavras por fala contra 7,3 no EP1. Mais da metade das falas passa de 9 palavras, e o CP §8 diz que frase curta (menos de ~9) segura mais que frase longa (16+).
- **As cenas ficam ~5 s cada, com pico de 8 a 9,5 s** (EP1: ~2,3 s por ideia). Frase longa vira plano longo (CP §10).

## 2. Por que estão fracos, do maior impacto para o menor

### 2.1 O molde virou o conteúdo (CP "formula mode"; GC etapa 3)
Os 8 foram escritos em lote, em 13/12, a partir da estrutura de 5 tempos do EP1. Nenhum veio de referência viral (GC etapa 1, "sem referência, sem roteiro"). O tópico variou (veio da pesquisa de público, o que está certo), mas o **formato nunca variou**: mesma apresentação, mesma escalada em 3 áreas fixas (economia, família, serviço público), mesma virada, mesmo CTA e mesmo mapa de emoção. Sinais medidos:

| Marca | Em quantos |
|---|---|
| "Eu sou o Caio, e…" como 2ª fala | 8/8 |
| "Comenta aí" falado no fim | 8/8 |
| "Até que um dia" abrindo a virada (EP09: "Até que esse ano") | 7/8 (8/8 contando a variação) |
| 1ª tag `mysterious`, última `friendly` | 8/8 |
| "Agora…" ou "Aí…" abrindo uma frase do clímax ou do desfecho | 5/8 |
| "prefeitura" como consequência de serviço público | 3/8 |

O espectador do Shorts vê 2 episódios e já sabe o 3º de cor: o gancho promete uma regra nova, mas o resto do vídeo ele já viu. É também o risco de "conteúdo inautêntico" do YouTube (Bíblia 11: variação mínima entre vídeos).

### 2.2 Gancho longo, com a surpresa no fim da frase (CP §2, §6, §7)
O gancho tem que fazer o valor parecer grande e o tempo parecer pequeno nos 3 primeiros segundos. Aqui, "Nessa cidade," já ocupa 1,0 a 1,6 s, e o resto da frase traz duas ideias com condição e consequência ("toda promessa de Ano Novo **ganha corpo e mora na sua casa até você cumprir**", "presente de amigo secreto **mais barato que o combinado** grita o nome **de quem comprou**"). A regra inteira só termina de ser dita entre 4,9 e 7,6 s. Em EP05, EP06 e EP09 a palavra que dá a graça (banho, estica, grita) é a última, perto ou depois dos 5 s.
O CP §6 pede a ideia em 10 palavras ou menos; o checador v2 pede até 10 com "Nessa cidade". A imagem e o texto na tela podem carregar o resto (GC etapa 4, "mostre, não conte").

### 2.3 Os segundos 6 a 16 são gastos em apresentação, sem nada em jogo (CP §7, §8)
"Eu sou o Caio" é dito entre 6,1 e 8,3 s, e a apresentação só acaba em 16,3 s em média. O CP §7 manda entregar a primeira coisa útil ou surpreendente entre 5 e 10 s e diz que a premissa não é o conteúdo. Pior: o Caio é **observador**. O problema é da Bia, do Marquinhos, do Seu Valdir… e o narrador não perde nada. Sem algo em jogo para quem conta, não há por que torcer.
Em 3 episódios a melhor frase de conflito existe, mas está enterrada: EP09 "Até que esse ano o Wesley **me** tirou" (a 29,7 s, 55% do vídeo); EP06 "a minha mãe falou isso no mercado" (atrás do "Eu sou o Caio"); EP05 "minha irmã tá esperando um celular" (escalada 2).

### 2.4 A escalada não abre laço: são 3 piadas que fecham em si (CP §3, §4)
O teste do CP é "a linha 1 vende a linha 2?". Nas escaladas, a ordem das 3 falas pode ser trocada sem perda, porque nenhuma deixa uma pergunta. Exemplo do EP07: "O aplicativo cobra taxa pra fazer o ônibus aparecer." / "Meu tio pede carro todo dia só pra cancelar e pegar o busão." / "A prefeitura contratou um moço só pra abrir o aplicativo no ponto." São três vezes a mesma mecânica, sem piorar nada para ninguém. Entre o fim da apresentação (~16 s) e a virada (~31 s), a única pergunta aberta continua sendo a do gancho, que já foi entendida. **Quinze segundos sem laço novo**: é onde a retenção cai.

### 2.5 A virada é anunciada e chega tarde; o CTA falado mata o fim (CP §4; Bíblia 10, Meta)
"Até que um dia" avisa "agora vem a virada" e chega depois da metade (53–62%). O clímax fica em 67–77%, e depois dele vêm 2 falas explicando a piada e 4,1 a 5,5 s de "E na sua…? Comenta aí." O CP §4 diz que o espectador rola no instante em que se sente completo. Aqui ele fica completo no clímax e ainda tem 8 a 12 s de vídeo pela frente. O fim não volta ao começo, então não há replay.
Pedir opinião sobre o tema não é isca (Bíblia 10, Meta), mas **falado no fim** ele custa retenção; na tela e na legenda do post não custa.

### 2.6 Fala de reação e de transição sem imagem (CP §5, §8)
Cada episódio tem 1 ou 2 falas que só ligam uma parte à outra ou descrevem reação genérica. São as que não dá para desenhar:
"Os vizinhos pararam pra ver." (EP02) · "A rua inteira foi aplaudir." (EP03) · "Na fila do banco, todo mundo anda olhando pro chão." (EP04) · "Ninguém tomava banho, ninguém recebia nada." (EP05) · "Sem aplicativo, ninguém conseguia desistir." (EP07) · "Sem carne, sem ponto, sem noite." (EP08) · "Silêncio total." (EP09).
Elas explicam o que o espectador já deduziu. Pelo CP §8, se a linha não serve à promessa do gancho, ela sai, por melhor que soe.

### 2.7 Final que muda a regra ou pede dedução demais (CP §4 "never deflate", §6 teste dos 10 anos)
- **EP04:** a regra é "furou, encolhe"; o final vira conto ("agora ele é rei") e as formigas furando fila não encolhem. A regra some em vez de dobrar.
- **EP05:** a regra é "a encomenda chega quando **você** entra no banho"; no fim é o **entregador** quem toma banho e todas as campainhas tocam. A lógica trocou de pessoa.
- **EP07:** "Nenhum parou" acrescenta uma regra nova no último segundo, sem preparo.
- **EP09:** para entender o grito são 3 passos em ~4 s (era caro → pagou com o Pix que me devia → pra ele saiu de graça → grita o meu nome). Uma criança de 10 anos pergunta "por quê?".
- **EP08:** "o Tio Juarez virou vegetariano" entrega a abobrinha antes do clímax; a revelação chega sem surpresa.

### 2.8 Sem referência e sem coluna NA TELA (GC etapas 1, 4 e 6)
Nenhum roteiro tem referência (link, views, média do perfil) nem a coluna **NA TELA**. O texto na tela de hoje é a legenda karaokê da própria fala, então quem assiste no mudo recebe a mesma informação, mais devagar. O GC pede que cada fala tenha o que aparece na tela, e que "texto escrito" seja trocado por demonstração.

### O que NÃO é o problema
- **As regras.** Todas têm lógica interna e reconhecimento imediato. EP02, EP06 e EP08 são ótimas premissas.
- **A especificidade em si.** Há detalhes de primeira ("desde 2019", "doze parcelas", "toma café num dedal", "o quarenta e sete desde que o ponto era de madeira", "o último domingo durou quarenta horas", "quilômetro nove mil", "banca da rodoviária"). Falta pô-los **na frente** e cortar a fala genérica em volta.

## 3. Linha a linha

Formato: nº da fala · texto atual · problema (princípio) · reescrita sugerida. As reescritas mostram a direção; o Enredo v2 refaz o episódio inteiro pelo método (referência → remix → 5 ganchos → FALA | NA TELA) antes de qualquer voz nova.

### EP02 · "Tô chegando" empurra a rua
| # | Atual | Problema | Reescrita |
|---|---|---|---|
| 1 | Nessa cidade, quem fala "tô chegando" empurra a rua um quarteirão pra frente. (13 pal., 6,1 s) | "um quarteirão pra frente" é medida que a imagem mostra melhor (CP §6) | "Nessa cidade, cada 'tô chegando' empurra a rua." (8) · TELA: Bia digita, a rua desliza pra trás embaixo dela |
| 2 | Eu sou o Caio, e a minha amiga Bia fala "tô chegando" desde 2019. | apresentação falada; o ouro ("desde 2019") está no fim; nada em jogo para o Caio (CP §7) | "A Bia tá chegando no meu aniversário desde 2019." · TELA: "CAIO" + convite "aniversário · 2019" |
| 4–6 | O táxi até a esquina sai em doze parcelas. / Minha mãe saiu pra padaria em março. Ainda tá a caminho. / A prefeitura imprime mapa novo de hora em hora. | 3 piadas soltas sobre a cidade; a ordem não importa, nenhuma abre laço (CP §3–4) | Escalada que piora a festa do Caio: "O bolo de 2019 ainda tá na mesa. Esperando." (planta o bolo para o fim) |
| 7–8 | Até que um dia a Bia chegou na hora. / Os vizinhos pararam pra ver. | virada telegrafada + reação genérica (CP §8) | "Ontem a campainha tocou na hora marcada." |
| 10–11 | Aí todas as ruas da cidade chegaram na casa dela. / Agora a gente mora no quintal da Bia. | duas falas explicando o desfecho | uma fala: "Agora o meu aniversário é no quintal da Bia." (o bolo de 2019 aparece lá) |
| 12 | E o seu "tô chegando", empurra quantos quarteirões? Comenta aí. | 5,0 s de CTA falado depois do fim | vai para `cta_tela` e legenda do post |

### EP03 · Promessa de Ano Novo mora na sua casa
| # | Atual | Problema | Reescrita |
|---|---|---|---|
| 1 | Nessa cidade, toda promessa de Ano Novo ganha corpo e mora na sua casa até você cumprir. (17 pal., 7,6 s) | duas ideias e uma condição; termina em 7,6 s (CP §6–7) | "Nessa cidade, promessa de Ano Novo vem morar com você." (10) · TELA: haltere gigante entrando pela porta com mala, "1º DE JANEIRO" |
| 2–3 | Eu sou o Caio, e o meu vizinho Marquinhos prometeu entrar na academia. / Desde janeiro, um haltere de dois metros dorme no sofá dele. | a melhor imagem do episódio (haltere no sofá) só chega em ~12 s | "O haltere do Marquinhos dorme no sofá desde janeiro." |
| 4 | As imobiliárias cobram aluguel por promessa. | piada de "economia" por obrigação da fórmula; não piora nada para ninguém | cortar |
| 5 | Minha tia prometeu parar de fofocar. A promessa ocupa a cozinha. | boa, mas abre outra personagem e dispersa o centro de gravidade (CP §8) | trocar por algo que aperta o Marquinhos: "Ele já dorme no tapete. O haltere roubou o travesseiro." |
| 6 | O caminhão do lixo recolhe promessa vencida. | vaga de "serviço público" | cortar |
| 8–9 | O haltere fez as malas chorando. / A rua inteira foi aplaudir. | "a rua inteira" é tique; reação genérica | "O haltere fez as malas." |
| 10 | Ele só tirou foto no espelho e postou: "segunda eu começo". | **ótima**: reconhecível e paga a regra | manter |
| 11 | O haltere voltou trazendo a promessa nova. Agora o Marquinhos dorme no chão. | ok; "Agora" de molde | "Voltaram dois halteres." (corta seco) |

### EP04 · Fura-fila encolhe (o mais fraco)
| # | Atual | Problema | Reescrita |
|---|---|---|---|
| 1 | Nessa cidade, quem fura fila encolhe um centímetro por pessoa que ficou pra trás. (14 pal.) | conta de cabeça no gancho | "Nessa cidade, quem fura fila encolhe." (6) · TELA: "−1 cm por pessoa" |
| 2 | Eu sou o Caio, e o Seu Valdir fura fila desde sempre. | "desde sempre" é vago (CP §5) | cortar a apresentação; a fala 3 assume |
| 3 | Ele já foi o mais alto do bairro. Hoje toma café num dedal. | **ótima**, específica e visual | vira a 2ª fala, e o dedal fica plantado para o final |
| 4 | Na fila do banco, todo mundo anda olhando pro chão. | reação genérica, sem imagem própria | cortar |
| 6 | O posto de saúde comprou lupa só pra atender ele. | vaga de "serviço público"; "só pra" repetido no lote | cortar ou usar no lugar da 4 |
| 7 | Até que um dia ele ficou do tamanho de uma formiga. | não é virada: só leva a regra ao extremo | virada de verdade: "Abriram um caixa novo, e a fila virou: ele ficou por último." |
| 8–9 | Ele entrou no formigueiro e furou a fila da rainha. / Agora ele é rei, e toda formiga do bairro fura a fila do açúcar lá de casa. (16 pal.) | a regra some (ele é premiado); fala longa demais (CP §4, §8) | "Furou as quarenta pessoas de uma vez." / "Hoje ele mora no meu dedal." (paga o dedal plantado) |

### EP05 · Entregador só toca no banho
| # | Atual | Problema | Reescrita |
|---|---|---|---|
| 1 | Nessa cidade, o entregador só toca a campainha quando você entra no banho. (13 pal.) | "banho", a graça, é a última palavra, a 4,9 s | "Nessa cidade, entrou no banho, a encomenda chega." (8) · TELA: shampoo na cabeça + campainha |
| 2–3 | Eu sou o Caio, e o Seu Ademir entrega tudo no meu bairro. / É só a água esquentar que ele aparece. | a 3ª repete a regra do gancho (fluff, CP §8) | "Minha irmã tá esperando um celular desde a Black Friday." (conflito com prazo) |
| 5 | Minha irmã tá esperando um celular e já tá enrugada igual uva-passa. | **ótima**, mas está na escalada | vira escalada da irmã: "Ela já tá enrugada igual uva-passa." |
| 7–9 | Até que um dia o chuveiro do bairro inteiro queimou. / Ninguém tomava banho, ninguém recebia nada. / O Seu Ademir ficou parado na esquina com cem caixas. | 3 falas de virada; a do meio explica | "Aí queimou o chuveiro do bairro." |
| 10–11 | Aí ele mesmo foi tomar banho. / E todas as campainhas da cidade tocaram ao mesmo tempo. | a regra troca de pessoa (era "você entra no banho") | "Minha irmã entrou num banho de balde." / "Chegaram cento e quarenta caixas. Ela ainda tá lá dentro." |

### EP06 · "Na volta a gente conversa" (a melhor premissa)
| # | Atual | Problema | Reescrita |
|---|---|---|---|
| 1 | Nessa cidade, quando a mãe fala "na volta a gente conversa", o caminho de casa estica. (16 pal., "estica" a 6,1 s) | o efeito vem por último, depois de 6 s | "Nessa cidade, 'na volta a gente conversa' estica o caminho." (10) · TELA: mãe no mercado, rua esticando feito elástico |
| 2 | Eu sou o Caio, e a minha mãe falou isso no mercado. | o conflito é ótimo, mas vem atrás da apresentação | "Eu derrubei a pirâmide de latas do mercado." · TELA: "CAIO" |
| 3 | Cinco minutos de caminho. Durou três dias. | **ótima** | manter; TELA: placa "5 MIN" |
| 5 | A prefeitura colocou placa: próxima saída em quatrocentos quilômetros. | "prefeitura" é vaga de molde; a placa é boa | sai a fala; a placa vira o contador na tela (5 MIN → 3 DIAS → 400 KM) |
| 7 | Até que um dia eu quebrei o vaso preferido dela. | evento novo no meio da caminhada: o tempo da história quebra | "No terceiro dia, eu pedi desculpa." |
| 10 | Ela só olhou pra mim e falou: "tá bom". | **ótima**, o clímax mais forte do lote | manter |
| 11 | Eu tô gravando isso do quilômetro nove mil. | **ótima**, dobra a regra | "Tô gravando do quilômetro nove mil da volta." (ecoa "volta" do gancho: loop) |

### EP07 · O ônibus só vem quando você desiste
| # | Atual | Problema | Reescrita |
|---|---|---|---|
| 1 | Nessa cidade, o ônibus só aparece quando você desiste e pede um carro de aplicativo. (15 pal.) | o "e pede um carro" é explicação | "Nessa cidade, o ônibus só vem quando você desiste." (9) |
| 2 | Eu sou o Caio, e a Dona Cida espera o quarenta e sete desde que o ponto era de madeira. (19 pal.) | a fala mais longa do lote; o ouro está no fim | "A Dona Cida espera o 47 desde que o ponto era de madeira." · TELA: ponto de madeira virando concreto ao fundo |
| 3–5 | O aplicativo cobra taxa… / Meu tio pede carro… só pra cancelar… / A prefeitura contratou um moço só pra… | a mesma mecânica 3 vezes; não escala (CP §3) | uma só, piorando para a Cida: "Ela não tem aplicativo. Nunca desistiu." |
| 6–7 | Até que um dia o aplicativo saiu do ar. / Sem aplicativo, ninguém conseguia desistir. | a 7 explica a 6 | cortar as duas |
| 8 | A Dona Cida tirou da bolsa um orelhão e ligou pro táxi. | **ótima** imagem absurda | manter: é a virada |
| 9 | Chegaram trinta ônibus de uma vez. Nenhum parou. | "nenhum parou" é regra nova sem preparo | "Chegaram trinta 47. Ela acenou da janela do táxi." |

### EP08 · O sol espera a carne do churrasco
| # | Atual | Problema | Reescrita |
|---|---|---|---|
| 1 | Nessa cidade, o sol só se põe quando o tio fala que a carne tá no ponto. (17 pal.) | longo, mas é o gancho mais rápido do lote ("põe" a 2,2 s, fim a 4,9 s) | "Nessa cidade, o sol só se põe com a carne no ponto." (12; testar versões de até 10 nos 5 candidatos) |
| 2 | Eu sou o Caio, e o Tio Juarez nunca acha que a carne tá no ponto. | repete a regra | cortar; "TIO JUAREZ" vai na tela |
| 3 | O último domingo durou quarenta horas. | **ótima** | vira a 2ª fala |
| 4 | O açougue vende fiado: paga quando escurecer. | exige 1 passo de dedução, vaga de "economia" | cortar |
| 5–6 | Minha prima fez aniversário duas vezes no mesmo almoço. / O guarda-noturno da cidade nunca viu uma noite. | boas | manter a 5; a 6 é opcional |
| 7–9 | Até que um dia o Tio Juarez virou vegetariano. / Sem carne, sem ponto, sem noite. / Corri pra ver a grelha. | entrega a revelação antes do clímax; a 8 explica; "corri pra" é eco do EP1 | "Domingo passado, ele chegou com uma sacola verde." |
| 10–11 | Ele tava assando abobrinha. / E abobrinha nunca fica no ponto. Faz três semanas que é domingo. | bom, mas sem surpresa por causa da 7 | "Abobrinha." / "Abobrinha nunca fica no ponto. Faz três semanas que é domingo." |

### EP09 · Presente barato grita o nome
| # | Atual | Problema | Reescrita |
|---|---|---|---|
| 1 | Nessa cidade, presente de amigo secreto mais barato que o combinado grita o nome de quem comprou. (17 pal., "grita" a 4,9 s) | duas condições antes do absurdo | "Nessa cidade, presente barato de amigo secreto grita seu nome." (10) |
| 2 | Eu sou o Caio, e o meu primo Wesley compra presente na banca da rodoviária. | apresentação; o ouro ("banca da rodoviária") vem no fim | "Esse ano, o Wesley me tirou." (o conflito que estava na fala 7, a 29,7 s) |
| 3 | Todo Natal, a sala da minha tia parece estádio. | imagem boa, mas é preciso deduzir que estádio = presentes gritando | "Ele compra presente na banca da rodoviária." · TELA: sala da tia com presentes gritando nomes |
| 4–6 | As lojas de um e noventa e nove fecham em dezembro. / A firma colocou um juiz na confraternização. / O fórum abre plantão no dia vinte e quatro. | 3 piadas institucionais, nenhuma sobre o Caio | uma, com prazo: "Faltam dez minutos pra abrir os presentes." |
| 8 | Abri o presente. Silêncio total. | boa tensão; "silêncio total" é fala de reação | "Abri. Era um fone caro. Quieto." |
| 9–10 | Era caro de verdade. Ele comprou com o Pix que me devia. / Pra ele saiu de graça. Aí o presente gritou o meu nome, pra família inteira. | 3 deduções em ~4 s (teste dos 10 anos, CP §6) | surpresa primeiro, explicação depois: "Aí ele gritou: 'CAIO!'" / "O Wesley pagou com o Pix que me devia." |

## 4. O que o diagnóstico muda no sistema

| Achado | Mudança | Onde |
|---|---|---|
| Molde idêntico, sem referência | Enredo novo: público → 3–5 virais do nicho + 2–4 de fora, com link, views e média do perfil → desmontar → 3 remixes → 5 ganchos pontuados; sem referência, para e registra o que falta | `agentes/enredo/prompt.md`, `.claude/commands/novo-episodio.md` |
| Gancho longo, absurdo no fim | Gancho até 10 palavras; a palavra absurda até a 6ª palavra; imagem do 1º quadro já mostra a regra | `regua-roteiro.md`, `checar_roteiro.py` |
| Apresentação até 16 s, Caio sem nada em jogo | Nome na tela; a 2ª fala é o conflito **do narrador** | régua §2 |
| Escalada solta, 15 s sem laço | Cada fala piora a situação do narrador; a Qualidade aponta a fala exata em que o espectador rolaria | `agentes/qualidade/prompt.md` |
| Frases de 10,3 palavras | Média até 9 palavras por fala (aviso) | `checar_roteiro.py` |
| Virada telegrafada, CTA falado | "Até que um dia" e "Comenta aí" proibidos; CTA só na tela; última fala ecoa o começo | já no checador v2 |
| Reação genérica | Lista de falas de reação ("pararam pra ver", "silêncio total", "ninguém…") como aviso | `checar_roteiro.py` |
| Final que troca a regra | Qualidade explica a graça numa frase usando a regra; se não der, devolve | `agentes/qualidade/prompt.md` |
| Tempo da voz real | Depois da voz, `medir_roteiros.py` confere o gancho real e o fim da 2ª fala | `/montar-episodio` |

## 5. Ordem sugerida para a Lulu

1. **Não postar EP04, EP05 e EP09 como estão:** o final troca ou complica a regra.
2. **EP06, EP08 e EP02 são as melhores premissas.** Se for refazer, comece por eles, pelo método novo (`/novo-episodio` com a mesma regra). Precisa de voz nova (crédito do ElevenLabs: pedir antes).
3. Os 8 atuais podem ir ao ar como teste A/B do formato antigo contra o novo, se a Lulu quiser medir antes de gastar crédito. Isso é decisão dela.

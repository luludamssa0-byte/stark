# Revisão antecipada · Qualidade · 2026-12-13

**Escopo:** só roteiro (`episodios/EPxx/roteiro.json`, campo `frases`) e decupagem (`quadro.py mostrar EPxx`, bloco `visual`) do EP02 ao EP09.
**Não é a revisão final:** os vídeos não existem (voz bloqueada, cenas renderizando). Nada foi registrado no Quadro (`revisar`/`mover` não usados). Voz, volume, legibilidade, margens e continuidade de personagem ficam para a revisão final.

**Referências:** Bíblia seções 2, 3, 6, 9, 10 e 11; EP1 (seção 3.2) como padrão.

---

## 1. Contas (todas em código)

Ritmo usado: 50,24 s / 109 palavras (take ElevenLabs do EP1) = 0,461 s por palavra. Contagem "falada": números escritos por extenso como são ditos ("2019" = "dois mil e dezenove" = 4 palavras); palavra com hífen conta 1.

| EP | Palavras (json) | Palavras faladas | Voz estimada | Folga até 59 s | Fim da decupagem | Gancho | Fim do clímax |
|---|---|---|---|---|---|---|---|
| EP02 | 115 | **118** | 54,4 s | 4,6 s | 57,2 s | 13 palavras / 6,0 s | ~41,5 s |
| EP03 | 115 | 115 | 53,0 s | 6,0 s | 57,2 s | 17 / 7,8 s | ~42,4 s |
| EP04 | 113 | 113 | 52,1 s | 6,9 s | 55,6 s | 14 / 6,5 s | ~41,9 s |
| EP05 | 116 | 116 | 53,5 s | 5,5 s | 57,7 s | 13 / 6,0 s | ~42,9 s |
| EP06 | 115 | 115 | 53,0 s | 6,0 s | 57,2 s | 16 / 7,4 s | ~43,8 s |
| EP07 | 116 | 116 | 53,5 s | 5,5 s | 57,0 s | 15 / 6,9 s | ~45,2 s |
| EP08 | 114 | 114 | 52,5 s | 6,5 s | 56,8 s | **19 / 8,8 s** | ~42,4 s |
| EP09 | 116 | 116 | 53,5 s | 5,5 s | 57,3 s | 17 / 7,8 s | ~42,9 s |

- **Nenhum passa de 59 s** no ritmo de 50,24 s/109 palavras.
- A decupagem já está entre 55,6 e 57,7 s (inclui pausas): a folga real até 59 s é de **1,3 a 3,4 s**. Cada palavra a mais custa ~0,46 s. As correções abaixo foram medidas em código para não estourar (ver seção 4).
- EP02: o campo `palavras` conta "2019" como 1 palavra; falado são 4 (118, não 115).
- Todos ficam 2 a 4 s acima do take do EP1 (50,24 s) e o clímax cai entre 41 e 45 s. O gancho do EP1 tem 13 palavras; EP03, EP08 e EP09 passam de 16.

## 2. Repetições encontradas (EP1 e entre os 8)

| Padrão | Onde | Avaliação |
|---|---|---|
| "A cidade/rua inteira + reação" na virada | EP1, EP02, EP03, EP06, EP07 | Vira tique em 5 de 9. Corrigir em EP06 e EP07; EP02 e EP03 podem ficar. |
| Profissão/indústria que enriquece com a regra (EP1: "Vendedor de guarda-chuva virou a profissão mais rica") | EP02 "Taxista ... comprou uma ilha"; EP08 "fábrica de protetor solar faz hora extra" (clima → produto de proteção, espelho direto do guarda-chuva) | Corrigir as duas. |
| Funcionário público olhando o celular (EP1: moço da previsão olha o celular da avó) | EP07 "contratou um moço só pra abrir o aplicativo no ponto" | Corrigir. |
| Revelação no mais-que-perfeito (EP1: "Ela tinha aprendido a digitar") | EP02 "Ela tinha mandado...", EP03 "Ele tinha ido..." | EP02 fica (é o centro da piada); EP03 corrigido junto com o desfecho. |
| "Corri pra..." antes da revelação | EP1 "Corri pra casa dela"; EP08 "Corri pra ver a grelha" | Aceitável sozinho; EP08 já recebe 3 correções. |
| Desfecho "tudo chega de uma vez" | EP02 (todas as ruas), EP05 (todas as campainhas), EP07 (trinta ônibus) | 3 de 8 com a mesma imagem final. Corrigir EP05. |
| "só pra" | EP04, EP06, EP07 (2x seguidas) | EP07 corrigido. |
| "A prefeitura..." como consequência de serviço público | EP02, EP06, EP07 | Aceitável (a área é fixa na Bíblia); a frase do EP07 muda. |
| CTA com "quem ...?" (convida a citar/marcar uma pessoa) | EP02, EP04, EP08 | A Bíblia (seção 10, Meta) diz que pedir opinião sobre o tema não é isca; "quem" puxa marcação. Trocar por pergunta de opinião. |

Ideias, cenários e regras são diferentes entre si e do EP1: zap/chuva (EP1), atraso/rua (EP02), promessa/casa (EP03), fila/tamanho (EP04), entrega/banho (EP05), mãe/caminho (EP06), ônibus/aplicativo (EP07), churrasco/sol (EP08), amigo secreto/grito (EP09). O único tema perto do EP1 é o EP08 (regra de clima).

## 3. Decupagem (bloco visual) — achados para o Visual

- 1 cena por frase, média de **4,7 a 5,7 s por cena** (EP1: ~2,3 s por ideia, marcado `presumido` na Bíblia 3.6). Cenas acima de 5 s: EP02 3, EP03 6, EP04 6, EP05 5, EP06 3, EP07 5, EP08 3, EP09 5.
- Ganchos em plano único longo: EP08 cena 1 com 9,1 s, EP03 e EP09 cena 1 com 8,2 s, EP06 cena 1 com 7,7 s; EP07 cena 2 com 9,5 s. Com a Bíblia 9 dizendo que o conflito precisa aparecer em até 5 s, sugiro pelo menos 2 cortes dentro do gancho e em toda cena acima de 6 s.
- O campo `enquadramento` tem o mesmo texto genérico em todas as cenas dos 8 episódios (1 valor distinto por episódio): não dá para checar variedade de plano. Pedir plano por cena (geral, médio, close).
- EP03: `regra` diz "vai morar na sua casa"; o gancho falado diz "mora na sua casa". Alinhar o campo `regra` (título e legenda puxam dele).
- Nenhuma marca de terceiro no texto nem nos scripts de cena (busca por Roblox, Uber, iFood, WhatsApp etc. sem resultado). "Pix", "Black Friday" e "carro de aplicativo" são termos genéricos.

## 4. Por episódio

Formato: nota 0–10 · o que está bom · correções (atual → sugerida). Efeito das correções na duração medido em código.

### EP02 — Tô chegando empurra a rua · **8/10**
Bom: regra de reconhecimento imediato, lógica interna limpa ("tô chegando" empurra, "já cheguei" puxa) e desfecho que dobra a regra.
1. "Taxista cobra por quarteirão e comprou uma ilha." → "O táxi até a esquina sai em doze parcelas." (tira o "profissão que ficou rica" do EP1)
2. "E na sua cidade, quem empurrava a rua? Comenta aí." → "E o seu \"tô chegando\", quantos quarteirões tem? Comenta aí." ("empurrava" soa estranho falado e "quem" puxa marcação)
Duração: 118 → 119 palavras, 54,8 s; decupagem 57,7 s.
Obs.: o clímax exige 1 passo de dedução; o desfecho ("todas as ruas chegaram na casa dela") explica. OK.

### EP03 — Promessa de Ano Novo mora na sua casa · **6/10**
Bom: regra ótima e muito visual (haltere de 2 m no sofá); data quente para fim de dezembro/janeiro.
1. "Eu sou o Caio, e o Marquinhos prometeu entrar na academia." → "Eu sou o Caio, e o meu vizinho Marquinhos prometeu entrar na academia." (quem é o Marquinhos?)
2. "Ele tinha ido só pra tirar foto no espelho." → "Ele só tirou foto no espelho e postou: \"segunda eu começo\"." (a foto vira promessa nova: a regra passa a valer)
3. "A foto ganhou corpo. Agora são dois Marquinhos, e só um paga." → "Voltaram dois halteres. Agora o Marquinhos dorme no chão." (o atual quebra a regra: foto não é promessa; "só um paga" ninguém de fora entende)
Duração: 115 → 116 palavras, 53,5 s; decupagem 57,7 s.

### EP04 — Fura-fila encolhe · **6/10**
Bom: regra com número e lógica clara; "toma café num dedal" e "caiu na travessa do pavê" são imagens fortes.
1. "Agora ele é rei, e formiga nenhuma respeita fila." → "Agora nenhuma formiga respeita fila. E a cozinha tá cheia de formiga invisível." (no atual ele é premiado e a regra some; o novo faz o problema espalhar e piorar)
2. "Na sua cidade, quem já tava do tamanho de uma formiga? Comenta aí." → "Na sua cidade, qual fila tem mais gente furando? Comenta aí." (pergunta confusa e convida a apontar gente real)
Duração: 113 → 115 palavras, 53,0 s; decupagem 56,5 s.
Obs. de estrutura: a "virada" ("ficou do tamanho de uma formiga") não para nem inverte a regra, só leva ao extremo; virada, clímax e desfecho têm 1 frase cada. Passa, mas é o mais fraco da Bíblia seção 2.

### EP05 — Entregador só toca no banho · **7/10**
Bom: a dor mais reconhecível dos 8; escalada com três áreas bem separadas (toalha × dólar, irmã enrugada, companhia de água).
1. "Foi só a água esquentar que ele aparece." → "É só a água esquentar que ele aparece." (erro de tempo verbal: "foi" com "aparece")
2. "E todas as campainhas da cidade tocaram ao mesmo tempo." → "Aí tocou a campainha dele. Era outro entregador." (o atual não tem mecanismo claro e repete o "tudo de uma vez" do EP02/EP07; o novo aplica a regra nele mesmo, dá pra apontar)
Duração: 116 → 114 palavras, 52,5 s; decupagem 56,8 s.

### EP06 — Na volta a gente conversa · **9/10**
Bom: melhor dos 8. Frase de mãe universal, escalada engraçada ("próxima saída em quatrocentos quilômetros", "chegou de barba"), clímax ("tá bom") que qualquer brasileiro entende e CTA de opinião perfeito.
1. "A cidade inteira prendeu a respiração." → "O vizinho fechou a janela devagarinho." (tique "a cidade inteira"; mesma contagem de palavras)
Duração: 115 → 115 palavras, 53,0 s.
Obs.: a ideia de castigo fica implícita; sem risco.

### EP07 — O ônibus só vem quando você desiste · **8/10**
Bom: dor real (Bíblia 10: ônibus); a Dona Cida sem aplicativo prepara bem o orelhão do clímax; "Nenhum parou" fecha com a verdade do dia a dia.
1. "A prefeitura contratou um moço só pra abrir o aplicativo no ponto." → "No ponto, a prefeitura pendurou uma placa: desista aqui." (espelho do moço da previsão do EP1 + segundo "só pra" seguido)
2. "A cidade inteira no ponto, olhando pro nada." → "Sem aplicativo, ninguém conseguia desistir." (tira o tique e explica por que a virada trava a regra)
Duração: 116 → 110 palavras, 50,7 s; decupagem 54,2 s.
Obs.: frase da apresentação tem 20 palavras (cena 2 com 9,5 s): corte visual no meio.

### EP08 — O sol espera a carne do churrasco · **7/10**
Bom: cenário de família forte ("domingo de quarenta horas", "aniversário duas vezes no mesmo almoço", "guarda-noturno nunca viu uma noite") e desfecho claro.
1. "Nessa cidade, o sol só se põe quando o tio do churrasco fala que a carne tá no ponto." → "Nessa cidade, o sol só se põe quando o tio fala que a carne tá no ponto." (gancho mais longo dos 8: 19 palavras, 8,8 s)
2. "A fábrica de protetor solar faz hora extra todo domingo." → "O açougue vende fiado: paga quando escurecer." (protetor solar é o guarda-chuva do EP1 com outro clima)
3. "E na sua família, quem segurava o sol? Comenta aí." → "E na sua família, qual é a frase do tio do churrasco? Comenta aí." ("quem" puxa marcação; "segurava" soa estranho)
Duração: 114 → 113 palavras, 52,1 s; decupagem 56,3 s.
Obs.: é o tema mais próximo do EP1 (regra de clima) e a sequência "Até que um dia / frase tensa / Corri pra ... / revelação curta" segue o EP1 batida por batida. Publicar longe do EP1 na grade.

### EP09 — Presente barato grita o nome · **8/10**
Bom: regra nova e muito do momento (Bíblia 10: amigo secreto, Pix), escalada criativa (loja de 1,99 fecha, juiz na confraternização, plantão no fórum) e CTA de opinião bom.
1. "Aí o presente gritou o meu nome. Pra família inteira." → "Pra ele saiu de graça. O presente gritou o meu nome." (o presente era caro; sem dizer que para o Wesley saiu de graça, quem é de fora não entende por que gritou)
Duração: 116 → 117 palavras, 53,9 s; decupagem 57,8 s (a mais justa; não acrescentar mais nada).
Obs.: só funciona se for ao ar antes de 24/12. O gancho tem 17 palavras; aceitável porque "mais barato que o combinado" é a lógica.

## 5. Risco de monetização e de política

- Nenhuma marca de terceiro, nenhum tema sensível, nenhuma crítica partidária (EP07 fala de prefeitura e ônibus de forma genérica, sem cidade real).
- CTAs: todos terminam em "Comenta aí" com pergunta. Os de opinião sobre o tema estão OK (Bíblia 10, Meta). EP02, EP04 e EP08 pedem "quem": corrigidos acima.
- Fora do roteiro, mas trava a monetização de qualquer episódio: a voz do ElevenLabs no plano free não pode ter fim comercial (Bíblia 3.4 e 11, `observado`). E o TikTok só paga vídeo acima de 1 minuto (Bíblia 11); estes ficam abaixo de 59 s por decisão do formato.
- Datas: EP09 antes de 24/12; EP03 entre 31/12 e a primeira quinzena de janeiro.

## 6. Resumo

| EP | Nota | Correções |
|---|---|---|
| EP02 | 8 | 2 |
| EP03 | 6 | 3 |
| EP04 | 6 | 2 |
| EP05 | 7 | 2 |
| EP06 | 9 | 1 |
| EP07 | 8 | 2 |
| EP08 | 7 | 3 |
| EP09 | 8 | 1 |

Nenhum é reprovado por originalidade de ideia. Os problemas são de frase: tiques repetidos, 2 desfechos que quebram a própria regra (EP03, EP04), 1 erro de tempo verbal (EP05) e 3 CTAs que pedem nome de pessoa.

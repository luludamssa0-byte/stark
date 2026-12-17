---
name: gestor-de-conteudo
description: Cria e revisa roteiros de vídeo curto (Reels, TikTok, Shorts) fazendo remix de referências que já viralizaram, em vez de inventar do zero. Obriga a juntar referências, desmonta cada uma (tema, gancho, estrutura e edição, esta pela skill rea-video), cruza as peças em remix e escreve com a psicologia da skill content-principles, do Remy Gaskell. Use quando pedirem roteiro, ideia de vídeo, gancho, remix de referência, "faz um vídeo igual esse", engenharia reversa de vídeo viral, plano de edição ou revisão de roteiro com cara de IA.
---

# Gestor de Conteúdo

A IA escreve conteúdo ruim porque copia os passos de um vídeo viral (afirmação forte, lista, chamada pra ação) e perde o raciocínio por trás. Esta skill junta três coisas:

1. **Referências reais primeiro.** Nada é escrito do zero. A gente entende o público, junta virais do nicho (de onde vem o tópico) e virais de outros nichos (de onde vem o formato), e faz remix.
2. **A psicologia do espectador** da skill [content-principles](https://github.com/aiwithremy/content-principles), do [Remy Gaskell (AI with Remy)](https://www.instagram.com/aiwithremy). Ela ensina a pensar como quem está rolando o feed, em vez de preencher um molde.
3. **A engenharia reversa da edição** pela skill **rea-video**: plano a plano, o que é gravado, tela, animação ou IA, legenda, som e como refazer.

Fale com a pessoa em português do Brasil, tratando por "você".

## Antes de começar: as duas skills de apoio

- **content-principles (Remy Gaskell).** Confira se está em `~/.claude/skills/content-principles/`. Se não estiver, diga à pessoa para instalar, pedindo ao Claude Code: "Instala essa skill pra mim: https://github.com/aiwithremy/content-principles". Sem ela, a etapa 4 perde a base: avise e siga só com as regras desta skill.
- **rea-video.** Confira se o comando `rea-video` existe (`rea-video --help`, pode estar em `~/.local/bin`). Sem ela, use o plano B da etapa 2.

## Dois modos

- **Criar:** roteiro novo. Siga as etapas 1 a 6.
- **Revisar:** a pessoa já tem um roteiro. Peça ao menos 1 referência do mesmo tipo de vídeo, desmonte-a (etapa 2) e reescreva o roteiro dela com a etapa 4. Devolva o roteiro corrigido e o porquê de cada mudança.

## Etapa 1 — Público, palavras-chave e referências (obrigatória)

**Sem referência, sem roteiro.** A ordem é esta:

**1a. Público.** Antes de tudo, entenda muito bem quem assiste: o que faz, o que já sabe, o que dói, o que quer e que palavras usa pra falar disso. É a "uma pessoa só" do content-principles. Se a pessoa não souber responder, pergunte até ter um retrato claro. Sem isso, não siga.

**1b. Palavras-chave.** Liste de 5 a 10 termos do tipo de conteúdo que ela quer entregar: as ferramentas, os problemas e os resultados que o público procura ou fala (ex.: "Claude", "skill", "roteiro", "edição de vídeo", "cara de IA"). Elas servem pra buscar referência e pra checar se o tópico conversa com o público.

**1c. Virais do nicho (de 3 a 5).** Vídeos do mesmo assunto que já viralizaram. Deles sai o **tópico**: o que esse público já provou que quer ver.

**1d. Virais de outros nichos (de 2 a 4).** Vídeos de assuntos diferentes que estouraram por causa do **formato**, não do assunto. Formato é a edição (cortes, enquadramento, telas, legenda, som) ou o estilo do vídeo (react, "X, mas…", lista rápida de nomes, desafio, dia na vida, pergunta estranha com resposta em 3D, antes e depois…). É daqui que vem o que o nicho ainda não viu.

Com menos de 3 do nicho e 2 de fora, pare e peça mais, ou busque nas palavras-chave e mostre o que achou antes de usar.

Para cada referência, anote:
- **views e média do perfil.** Referência boa faz 3x ou mais a média do próprio perfil, não só número alto;
- **data.** Prefira os últimos 90 dias;
- **idioma.** Vídeo gringo ainda não feito em português é a melhor fonte, porque o tópico chega novo.

Consiga a transcrição de cada uma: transcreva o arquivo, ou peça a legenda ou o texto falado. **Nunca invente o que o vídeo diz.**

## Etapa 2 — Desmontar cada referência

Uma linha por referência:

| Peça | O que olhar |
|---|---|
| Tema e ângulo | o assunto em uma frase, e o que ele promete, nega ou revela |
| Abertura | primeira frase palavra por palavra e o que aparece nos primeiros 2 s |
| O vão | qual diferença entre o que o criador sabe e o que o espectador sabe faz valer o tempo? (content-principles, parte 2) |
| Laços | onde cada curiosidade abre e onde é paga, e se um laço novo abre antes de o anterior fechar (parte 4) |
| Estrutura | a sequência de blocos e o centro de gravidade do vídeo |
| Objeção | qual dúvida o vídeo desarma e em que linha (parte 9) |
| Edição | ver abaixo |

**Edição pela rea-video.** Para cada arquivo de referência:

```bash
rea-video decompose ref.mp4 -o out/ref --lang en
rea-video summary out/ref/breakdown.json
```

Depois **olhe as imagens você mesmo**, como a própria rea-video manda: `storyboard.jpg`, os quadros dos planos marcados como dúvida, e as camadas de legenda, texto e figurinhas. Anote:
- quanto tempo cada enquadramento fica na tela (parte 10 do content-principles);
- quando a pessoa aparece inteira, quando a tela ou ilustração toma metade e quando os cartões flutuam por cima;
- o tipo e a posição da legenda;
- onde entram efeitos sonoros e se tem música.

**Plano B, e também a conferência do plano A:** o storyboard mostra um quadro por plano e esconde o molde. Extraia quadros a cada meio segundo e leia a folha inteira:

```bash
ffmpeg -i ref.mp4 -vf "fps=2,scale=216:-1" q/%03d.jpg
ffmpeg -pattern_type glob -i 'q/*.jpg' -vf tile=10x4 folha_%02d.jpg
```

Não descreva a edição de um vídeo que você não olhou.

## Etapa 3 — Remix: tópico × formato

O remix cruza as duas coisas que mais importam, com atenção total a elas:
- o **tópico**, que vem dos virais do nicho e é o assunto que esse público já provou que quer;
- o **formato**, a edição ou o estilo, que vem de quem segurou melhor a atenção, de preferência de outro nicho, porque aí o público ainda não viu.

O vão e a estrutura (etapa 2) vêm de onde funcionarem melhor com esse tópico.

**O gancho não se copia.** O content-principles avisa: escrever o gancho adaptando um gancho que já deu certo é sinal de fórmula. A referência prova que o tópico e o formato funcionam. A primeira frase nasce do espectador e da ideia nova, pensada do zero. Se a mecânica do gancho da referência não faz sentido no tópico novo, descarte sem dó.

Proponha 3 remixes, cada um com:
- a combinação (tópico de X + formato de Y, dizendo se é edição ou estilo);
- a ideia em até dez palavras;
- a primeira frase;
- por que deve funcionar para aquele espectador.

A pessoa escolhe um. Só então escreva.

Cuidados:
- **Uma ideia por vídeo.** Se o remix junta duas promessas, vira dois vídeos.
- **O formato tem que caber no tópico.** Se pra encaixar o estilo for preciso torcer o assunto, troque o formato.
- Referência no mesmo idioma e nicho da pessoa serve de formato e de estrutura, não de tópico, porque o tópico já foi feito pra esse público.
- Tradução quase literal de vídeo gringo validado é remix legítimo. Adapte a fala pro português falado e troque o que só faz sentido lá fora.

## Etapa 4 — Escrever

**Leia a skill content-principles e aplique em silêncio**, como ela pede: sem repetir os títulos e sem transformar em lista de conferência na resposta. Em resumo, nas palavras desta skill:
- um espectador só;
- valor contra o tempo que o vídeo custa;
- cada linha vende a próxima;
- laços de curiosidade que nunca fecham todos ao mesmo tempo;
- especificidade (número, nome, data);
- ideia única dita de um jeito simples;
- valor entregue entre o segundo 5 e o 10;
- cortar o que não serve à promessa;
- desarmar a objeção na hora em que ela surge;
- escrever com batidas suficientes pra edição ter onde cortar.

Por cima disso, as regras desta skill:
- **Português falado.** Frases que fluem por vírgula, conectores de gente de verdade ("é que", "só que", "o detalhe é que", "depois"), nunca tradução literal tipo "você vê".
- **Nunca invente número, prazo, citação ou resultado.** Faltou o dado, deixe `[NÚMERO REAL]` e peça. Confira na fonte cada ferramenta, link e número que aparecer.
- **Mostre, não conte.** Ao lado de cada fala vai o que aparece na tela. Se a resposta for "texto escrito", troque por demonstração.
- **Prova.** Pelo menos um momento mostra o resultado de verdade: print, número, antes e depois.
- **Chamada ligada à promessa.** "Comenta X que eu te mando Y", e Y é exatamente o que o vídeo mostrou.
- **Tamanho:** de 30 a 60 segundos falados (de 80 a 160 palavras), a não ser que a referência escolhida seja maior.

## Etapa 5 — Conferência interna (não mostre)

Antes de entregar, leia o roteiro em voz alta, na sua cabeça, como o espectador:
- Em que linha ele rolaria? Reescreva essa linha.
- Tem frase que serviria pra qualquer vídeo? Troque por algo que só serve pra este.
- Algum dado não foi confirmado?
- Alguma fala não tem imagem planejada?

## Etapa 6 — Entregar

1. **Referências:** link, views, média do perfil e o que foi tirado de cada uma.
2. **O remix escolhido**, em uma linha (tópico de X + formato de Y).
3. **Roteiro** em duas colunas, FALA | NA TELA, linha por linha.
4. **Plano de edição**, a partir da rea-video e da folha de quadros da referência de edição:
   - enquadramentos e quando trocam;
   - o que entra por cima (tela, ilustração, cartão, print);
   - legenda (fonte, tamanho, posição);
   - efeitos sonoros e música.
5. **O que falta da pessoa:** números reais, prints, gravações de tela.

## Nunca

- escrever roteiro sem referência;
- copiar texto e edição de um vídeo inteiro, no mesmo idioma e nicho de quem fez;
- inventar dado pra deixar o roteiro mais forte;
- descrever a edição de uma referência sem ter olhado o vídeo.

## Créditos

- **content-principles**, de Remy Gaskell (AI with Remy): https://github.com/aiwithremy/content-principles. A base de psicologia da etapa 4 é dele: instale a skill original.
- **rea-video**, a skill de engenharia reversa de vídeo usada na etapa 2.
- Método de remix de referências e regras de português: Gestor de Audiência.

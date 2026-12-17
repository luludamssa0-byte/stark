---
name: roteiro-nessa-cidade
description: Como aplicar o gestor-de-conteudo e o content-principles ao canal Nessa Cidade ("Nessa cidade, [regra absurda do cotidiano]"). Use ao escrever, revisar ou comparar roteiro do canal, montar o roteiro.json v2, buscar referências do formato "In This Town" ou medir um roteiro em código.
---

# Roteiro do Nessa Cidade

Esta skill não substitui as outras duas: o **método** é o `gestor-de-conteudo`, a **psicologia** é o `content-principles` (aplicada em silêncio). Aqui fica só o que é específico do canal. Os números da régua estão em `agentes/regua-roteiro.md`; os erros que já aconteceram, em `relatorios/diagnostico-roteiros-2026-12-15.md`.

## O espectador (uma pessoa só)

Brasileiro de 16 a 30 anos rolando o feed no busão ou na cama. Vive grupo da família, fila, entrega atrasada, "tô chegando", Pix. Reconhece a própria vida na regra em 1 segundo. Palavras dele: zap, vácuo, busão, Pix, tô chegando, visualizou.

## Onde procurar referência

| Tipo | Busca (`yt-dlp --flat-playlist --dump-single-json "ytsearch20:..."`, ou web) | Para quê |
|---|---|---|
| Nicho (tópico e estrutura) | `in this town roblox story`, `in this town shorts`, `nessa cidade roblox`, `regra absurda cidade` | provar que o formato prende e ver como cada canal abre |
| Tema (tópico) | o assunto do episódio + `shorts` (ex.: `calor shorts humor`, `amigo secreto shorts`) | o que esse público já mostrou que quer ver |
| Fora do nicho (formato) | vídeos de outro assunto que estouraram pela edição ou pelo estilo (contagem na tela, antes e depois, POV, "mas…") | o que o nicho ainda não viu |

Depois: `python scripts/referencias.py URL ... -o episodios/EPxx/referencias.json`. Vale só o que o script trouxe da fonte. Boa referência = views ≥ 3× a média do perfil, de preferência dos últimos 90 dias. Compilação, tutorial ("how to make…") e react servem de pista, não de referência de roteiro.

## O que é do canal (e o que não é)

- Fica: a frase-mãe "Nessa cidade, …", a regra absurda com lógica interna, narrador em 1ª pessoa, personagem blocado em 3D, o final que dobra a mesma regra.
- Sai: "Eu sou o Caio" falado, escalada em 3 áreas fixas (economia/família/prefeitura), "Até que um dia", "Comenta aí" falado, mapa fixo de emoção.
- O narrador tem algo em jogo: a regra atrapalha a vida **dele**, não só a da cidade.

## Formato do `roteiro.json` v2

```json
{
  "id": "EPxx", "versao_regua": "v2 2026-12-15", "titulo": "...", "regra": "Nessa cidade, ...", "disparador": "...",
  "referencias": {"arquivo": "episodios/EPxx/referencias.json", "nicho": [...], "fora_do_nicho": [...], "falta": []},
  "remixes": [{"combinacao": "tópico de X + formato de Y (edição|estilo)", "ideia": "≤ 10 palavras", "primeira_fala": "...", "por_que": "...", "escolhido": true}],
  "ganchos_candidatos": [{"texto": "...", "mecanismo": "...", "lacuna": 2, "especifico": 2, "verdade": 2, "cabe": 2, "voz": 2, "puxada": 2, "total": 12, "escolhido": true}],
  "frases": [["gancho", "<tag de emoção>", "Nessa cidade, ..."], ["conflito", "...", "..."]],
  "texto_tela": ["um item por fala, pode ser \"\""],
  "beats": [{"fala": 1, "imagem": "o que aparece na tela"}],
  "cta_tela": "pergunta de opinião (vai na tela e na legenda do post)",
  "legenda_post": "...",
  "por_que_funciona": "1 parágrafo: gancho, conflito, o que está plantado, como o final paga"
}
```

`frases` mantém o formato antigo (`[função, tag, texto]`) porque o `montar_com_voz.py` lê assim, uma tag de emoção por fala.

## Medir

- Antes da voz: `python scripts/checar_roteiro.py episodios/EPxx/roteiro.json` (2,1 palavras por segundo, a velocidade medida da voz Fabio no v3).
- Depois da voz: `python scripts/medir_roteiros.py EPxx` (tempo real de cada fala, fim do gancho, % da virada).
- Custo da voz: ≈ 1 crédito do ElevenLabs por caractere do texto com tags (medido em EP02–EP09).

## Nunca

Inventar view, média, data, transcrição ou fala de referência; escrever sem referência; copiar gancho; postar; gastar crédito sem o "sim" da Lulu.

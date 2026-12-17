---
name: roteiro-por-canal
description: Como aplicar o gestor-de-conteudo e o content-principles a qualquer um dos 4 canais da orquestra (Biografias, Canal 2, Nessa Cidade, RPG de progressão), lendo a régua e as regras do canal em canais/<slug>/canal.json. Use ao escrever, revisar ou checar roteiro de um canal que não tem skill própria, ou ao montar o roteiro.json de qualquer canal.
---

# Roteiro em qualquer canal

O método é um só para os 4 canais (gestor-de-conteudo: referências reais → desmontar → remix tópico × formato → FALA | NA TELA; content-principles aplicado em silêncio). O que muda por canal está no `canal.json`.

## 1. Saiba em que canal está
```
python scripts/canal.py caminhos <canal> --papel enredo
python scripts/canal.py mostrar <canal>
```
Leia a `biblia`, o `mural` e, se houver, a `serie` e a `skill_roteiro` própria (no Canal 3: `roteiro-nessa-cidade`, que vence esta).

## 2. O que vem do canal.json
| Campo | Uso |
|---|---|
| `formato` | curto vertical ou longo; plataformas; idioma. `[FALTA]` = pergunte à Lulu pelo Orquestrador antes de escrever |
| `regua.palavras_por_s` | converte palavras em segundos; sem ele, não estime tempo |
| `regua.abertura`, `gancho_max_palavras`, `total_*`, `falas_max` | limites duros do roteiro (o checador reprova) |
| `regua.muletas`, `reacoes`, `desfecho_proibido_inicio`, `tags_molde` | vícios já medidos naquele canal |
| `regua.exige_fatos_com_fonte` | todo fato (data, nome, número) vai em `fatos` com `fonte` lida; sem fonte, não entra |
| `regua.exige_continuidade` | personagens, níveis e poderes do episódio em `continuidade`; tudo precisa bater com a `serie` |
| `referencias.buscas` | por onde começar a procurar virais do nicho |
| `voz` | só para estimar custo; gerar voz é com a Lulu |

## 3. roteiro.json (qualquer canal)
Campos comuns: `id`, `canal`, `titulo`, `referencias`, `remixes`, `ganchos_candidatos` (5, pontuados), `frases` (`[bloco, tag, texto]`, uma fala por item), `texto_tela` (um por fala, quando o canal exige), `beats`, `cta_tela`, `legenda_post`, `por_que_funciona`.
Por canal:
- Biografias (c1): `fatos: [{"texto", "data", "fonte"}]`, um por fato falado.
- RPG de progressão (c4): `continuidade: {"personagens": [...], "niveis": {nome: n}, "poderes": {nome: [...]}, "novos_poderes": {nome: [...]}}`. Poder novo declarado aqui entra na `serie` quando o episódio for aprovado.

## 4. Confira em código
```
python scripts/checar_roteiro.py --canal <canal> <caminho do roteiro.json>
```
Reprovou: conserte e rode de novo. Aviso de `[FALTA]` na régua = o canal ainda não tem aquele número; diga isso no resumo em vez de inventar um.

## Nunca
- Inventar fato, data, view, média de perfil, fala de referência, nível ou poder.
- Copiar molde de outro canal (a frase "Nessa cidade," é só do Canal 3).
- Escrever na bíblia, na série ou no mural de outro canal.

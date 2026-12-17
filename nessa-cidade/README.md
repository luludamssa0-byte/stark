# Orquestra "Nessa Cidade"

Estrutura completa da orquestra de agentes do canal Nessa Cidade (Canal 3 da Lulu), montada em 2026-12-12 a partir do prompt base e do diagrama "Orquestra de agente" no Miro, e ajustada em 2026-12-13 para rodar inteira aqui no Claude, na nuvem. Nada foi produzido, postado ou agendado.

## O que tem aqui

```
nessa-cidade/
├── README.md                    este arquivo
├── conexoes-que-faltam.md       o que cada agente precisa para rodar e o que só a Lulu decide
├── rotina-diaria.md             como a orquestra roda na nuvem + prompt exato da rotina diária (não armada)
├── biblia/biblia-do-canal.md    memória compartilhada, só fatos: fórmula, padrão do EP1, personagens, log
├── quadro/
│   ├── quadro.json              estado de todos os episódios (EP01 registrado como referência)
│   └── COMO-USAR.md             fluxo de status, quem move o quê, devolução, aprovação, postagem
├── scripts/
│   ├── quadro.py                única forma de mexer no Quadro; trava as regras em código
│   ├── blender_cena.py          cena blocada no Blender (luz e sombra), modo rápido ~5 s por quadro
│   ├── legenda_quadro.py        legenda karaokê sobre cada quadro
│   └── bloco3d.py               plano B: imagem blocada só em Python
├── ferramentas/blender-py/      Blender grátis guardado aqui (1,1 GB), usado sem instalar de novo
├── testes/                      quadro e clipe de teste no estilo blocado + QUALIDADE-TESTE.md
├── agentes/                     um prompt.md + memoria.md por agente (15 agentes)
│   └── regras-comuns.md         as regras inegociáveis, copiadas em cada prompt
├── episodios/EP01/              referência; episódios novos ganham pasta igual
└── relatorios/                  relatórios de views e semanais (vazio)
```

## Os 15 agentes

| Grupo | Agentes (pasta em `agentes/`) |
|---|---|
| Orquestrador | `orquestrador` |
| Roteiro | `enredo`, `visual` |
| Criador de Vídeo | `audio`; Animação: `cenas`, `edicao` |
| Qualidade | `qualidade`, `qualidade-views`, `qualidade-metricas`, `qualidade-comparacao` |
| Postagem | `postagem`, `despachante` |
| YouTuber | `youtuber`, `youtuber-views`, `youtuber-metricas` |

Roteiro, Criador de Vídeo e Animação são grupos, não agentes. Resultado é o produto da Edição (as 3 versões finais, uma por rede), registrado no bloco `resultado` do Quadro.

Cada agente tem a própria personalidade semente e a própria memória. A Bíblia guarda só fatos; tom e personalidade ficam na memória de cada um.

## Onde roda

Inteira aqui no Claude, na nuvem, sem computer use e sem n8n. Uma rotina diária abre uma sessão que faz o papel do Orquestrador. Ele chama cada agente como um subagente separado, um por vez, e cada um lê só o próprio prompt e a própria memória. O vídeo é feito por código grátis nesta máquina: Blender (`blender_cena.py`) para a imagem, FFmpeg para som, legenda e as 3 versões finais. Detalhes e prompt da rotina: `rotina-diaria.md`. Teste de qualidade: `testes/QUALIDADE-TESTE.md`.

## Como o ciclo anda

```
Internet → Qualidade·Comparação → Enredo → Visual → Áudio → Cenas → Edição (Resultado)
→ Qualidade + YouTuber (+ Lulu nos 5 primeiros) → Aprovado → Postagem → Despachante → Internet
→ Views e Métricas (Qualidade e YouTuber) → Orquestrador → Enredo
```

O Orquestrador roda o loop diário, só muda status e dispara. Os agentes não se chamam: leem o Quadro, agem no próprio status e passam o bastão.

## Regras que o script já faz cumprir

- Cada movimento de status só pelo agente dono daquela etapa.
- Aprovado só com OK da Qualidade (com checklist) e do YouTuber, e da Lulu enquanto menos de 5 episódios foram postados.
- Só o Despachante posta, só episódio Aprovado e Agendado, só o arquivo aprovado (confere o hash), no máximo 1 por dia por rede.
- Devolução com motivo e subárea de destino; Qualidade devolvendo mais de 2 vezes bloqueia e chama a Lulu.
- Buffer de 3 e itens parados há mais de 24 h, contados em código.
- Recusa texto com senha, token ou código de verificação.

Testei o fluxo inteiro numa cópia descartável: um episódio de teste passou de Ideia a postado, e as travas recusaram cada atalho (agente errado, falta de versão, aprovação sem checklist, arquivo trocado, segundo post no dia, senha no recado).

## O que está pendente

- Conexões C1 a C7 e decisões D1 a D11: `conexoes-que-faltam.md`.
- A rotina diária só é armada com o ok da Lulu (D11).
- Do EP1, o método de imagem, a paleta, a fonte e a aparência dos personagens ficaram PENDENTES na Bíblia: o vídeo e o `projeto.zip` não estão ao alcance da orquestra (conexão C5).

# Conexões que faltam e decisões da Lulu

**Modo decidido (2026-12-13):** a orquestra roda inteira aqui no Claude, na nuvem. Cada agente é uma etapa separada chamada pelo Orquestrador numa rotina diária (ver `rotina-diaria.md`). O computer use não funcionou no PC da Lulu (Windows), então n8n local e computer use ficaram de fora.

Sem uma conexão, o agente que depende dela registra o bloqueio no Quadro e para.

## C. Conexões

| # | Conexão | Quem precisa | Situação |
|---|---|---|---|
| C1 | Publicar e ler números nas 3 redes (YouTube, Instagram, TikTok) | Despachante, Views, Métricas, YouTuber | Falta. Sem computer use, publicar daqui exige uma conexão direta com cada rede (API ou conector). Até lá, o Despachante deixa o pacote pronto em `episodios/EPxx/final/` (vídeo + título, descrição, hashtags e horário) e a Lulu posta. Views e Métricas ficam paradas até existir acesso de leitura. |
| C2 | Onde o loop diário roda | Orquestrador e todos | **Decidido:** rotina diária aqui no Claude, armada pelo coordenador do canal com o prompt de `rotina-diaria.md`. Ainda não armada: espera o ok da Lulu. |
| C3 | Onde o Quadro mora | Todos | Pronto: `quadro/quadro.json` + `scripts/quadro.py`, na pasta compartilhada do canal. |
| C4 | Máquina de render | Áudio, Cenas, Edição | Pronta: Python, numpy, Pillow e FFmpeg rodam aqui. Imagem pelo Blender (grátis), guardado em `ferramentas/blender-py/` e usado sem instalar: `scripts/blender_cena.py`, modo rápido ≈ 5,3 s por quadro (testado). Plano B: `scripts/bloco3d.py`. HyperFrames e Remotion: o download do navegador Chromium falhou aqui. Voz grátis (`kit-gratis`) precisa ser instalada na sessão; nas rodadas da rotina não se instala nada. |
| C5 | Arquivos do EP1: o vídeo original e o `Nessa Cidade EP1 - projeto.zip` | Cenas, Visual, Qualidade | Falta. Basta a Lulu enviar os dois neste canal. Sem eles, não dá para medir o visual contra o EP1 (ver `testes/QUALIDADE-TESTE.md`). |
| C6 | Fonte de trilha e efeitos grátis com licença livre | Áudio | A escolher. O Áudio registra a fonte e a licença de cada som no Quadro. |
| C8 | ElevenLabs (voz do narrador) | Áudio | Conectado em 2026-12-13; a narração do EP1 já foi gerada (2 takes, ver `episodios/EP01/audio/LEIA-elevenlabs.md`). Falta: a rede desta nuvem bloqueia o download dos MP3 (site elevenlabsusercontent.com). Só a Lulu pode liberar esse site, ou mandar o MP3 no canal. |
| C7 | Aviso para a Lulu | Orquestrador | Resolvido no modo nuvem: o relatório da rotina sai neste canal do Claude Duet. |

## D. Decisões que só a Lulu toma

| # | Decisão | Padrão enquanto ela não decide |
|---|---|---|
| D1 | Confirmar as 3 redes: YouTube Shorts, Instagram Reels, TikTok | Essas 3 |
| D2 | Nome e @ do canal em cada rede | "Nessa Cidade", @ pendente |
| D3 | Voz. O board diz "Canal 3 sem áudio"; o prompt base diz "voz só se for humana"; o EP1 saiu com a voz Fabio do ElevenLabs, que é paga. Opções: (a) sem voz, só efeitos, trilha e texto; (b) voz grátis do `kit-gratis` quando soar humana; (c) ElevenLabs, pedido pela Lulu pelo nome | **Decidido em 2026-12-13: (c) ElevenLabs**, pedido pela Lulu pelo nome, com as falas normais do roteiro. As vozes grátis foram descartadas |
| D4 | Publicar direto ou só deixar agendado | Agendar; enquanto não houver C1, a Lulu posta |
| D5 | Horário fixo inicial de postagem em cada rede | Sem horário: a Postagem pede |
| D6 | Quantas vezes a Qualidade devolve antes de chamar a Lulu | 2 (já no `quadro.json`) |
| D7 | Depois da fase de confiança, o YouTuber responde comentário sozinho? | Não: sugere e a Lulu aprova em lote |
| D8 | O EP1 entra na fila de postagem como primeiro vídeo? | Não: fica como referência |
| D9 | Instalar o Blender (grátis) aqui para melhorar luz, sombra e material da imagem | **Decidido em 2026-12-13: instalar.** Feito e guardado na pasta do canal |
| D10 | O visual blocado do Blender (ver `testes/teste-blender-*`) serve para o canal? | Sim, até a Lulu ver o teste e dizer o contrário |
| D11 | Ok para o coordenador armar a rotina diária (horário sugerido 08:00) | Não armada |

## Sempre da Lulu, em qualquer fase

- Criar ou liberar acesso às contas.
- Verificação por telefone, captcha e checagem de identidade de qualquer rede.
- Aprovar pessoalmente os primeiros 5 episódios antes de postar, respondendo no canal.
- Apagar, banir ou bloquear qualquer coisa em qualquer conta.
- Pedir ferramenta paga pelo nome.

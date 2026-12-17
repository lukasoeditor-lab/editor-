# Referência: transições de luz, notificação para seguir e final no preto

> Data: 2026-12-17 · Tipo: análise · Status: vigente

**Resumo:** reel de pregação (720×1280, 36 s) que o cliente mandou como modelo de transições, efeitos sonoros e notificação. A edição é natural, com pregador em tela cheia, legenda pequena branca e trechos em P&B com legenda amarela. As trocas são feitas com clarões de luz quente.

## O que tem no vídeo
- **Legenda:** branca, pequena, na altura do peito, poucas palavras por vez. Nos trechos em P&B a legenda fica amarela. Uma palavra-chave aparece em serifa itálica grande (ex.: "evangelho", "virada").
- **Transição principal:** um vazamento de luz quente (laranja, pêssego e branco) cobre a tela por cerca de 0,6 a 1 s. A imagem troca no meio da luz, muitas vezes entrando num trecho em P&B (ex.: em 7,5 s).
- **Movimento:** cortes e zoom frequentes nos trechos de ritmo (0,4–7,8 s e 16–24 s). A câmera nunca fica parada.
- **Notificação para seguir (≈16 s):** banner branco arredondado no topo, estilo iPhone, com foto redonda, selo do Instagram, nome em negrito, "Aproveita pra me seguir!" e "now". Fica cerca de 2 s na tela.
- **Final:** clarão branco em 30,0 s, depois tela preta até 36 s com a assinatura do pregador desenhada a mão. A música continua baixa no preto.
- **Som:** música contínua por baixo da voz; os clarões vêm com um swoosh suave.

## Como aplicamos (Eron v3)
- Vazamento de luz: Mixkit 47259 (trecho 1,7–2,9 s), `hue=h=28:s=0.75` e misturado em modo `screen` em **RGB**. Misturar em YUV deixa a luz rosa/magenta.
- Notificação: `04-projetos/2026-12-17-eron-cruz-mais-perto/ov/notif.html`.

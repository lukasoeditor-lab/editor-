# Cortes do Pr. Wilton e do Pr. Alexandre (16 e 17/12)

> Data: 2026-12-17 · Tipo: anotacao · Status: concluido

**Resumo:** entreguei o "Ventos favoráveis de Deus" do Pr. Wilton (Premium Pro Max, com uma v2 sem cliques), 2 cortes do Pr. Alexandre no estilo simples e mais 4 cortes do Pr. Wilton vindos do WhatsApp. Ficaram 3 regras novas do cliente e 2 correções de script.

- "Ventos favoráveis": detalhes em `04-projetos/2026-12-16-wilton-ventos-favoraveis/corte.md`. O `gerar_premium.py` ganhou a opção `"sem_sons": ["clique","tecla"]`.
- Alexandre "Construindo o seu futuro" (2 vídeos): detalhes em `04-projetos/2026-12-17-alexandre-construindo-futuro/corte.md`.
- 4 cortes do Pr. Wilton: detalhes em `04-projetos/2026-12-17-wilton-4-cortes/corte.md`.
- **Regra do cliente:** nos cortes do Pr. Wilton, sem efeitos sonoros de clique.
- **Regra do cliente:** cada corte de um mesmo lote leva uma música de fundo diferente. Não repita a trilha entre os vídeos.
- **Lição:** vídeo de iPhone em HLG/BT.2020 faz o HyperFrames sumir com a legenda ("HDR auto-promotion"). Remarque a base como BT.709 com `-c copy -bsf:v h264_metadata=...`, sem reencodar. O tonemap deixou a pele laranja.
- **Lição:** em imagem de apoio clara (céu, cristais), a legenda branca some. Escureça o clipe antes (eq brightness −0,15).
- **Correção:** `finish_cta_preto.py` quebrava quando o `mus.wav` tinha 1 amostra a menos que o `audio.wav`. Agora ele ajusta o tamanho.
- **Lição:** música em mp3 de 44,1 kHz no roteiro deixa a cauda do CTA com a velocidade errada. Converta para wav de 48 kHz antes.

## Eron v3
- O cliente aprovou a v2. Pediu para corrigir o final travado e para trazer as transições, os sons e a notificação da nova referência.
- Feito:
  - o final termina no 1º "ai de mim" inteiro e escurece com a imagem em movimento;
  - vazamentos de luz quente com whoosh;
  - notificação estilo iPhone;
  - CTA "COMENTE EIS-ME AQUI".
- Lição: misture vazamentos de luz em RGB (`format=gbrp`), porque em YUV a cor fica magenta.

## Eron refeito com os efeitos do Drive
- O cliente achou que as transições não pareciam com a referência e que faltava som. Foram usados o film burn e o PunchRole da pasta dele, com os sons originais, mais o riser.
- Regra nova: os arquivos se chamam só "pregador - tema".

## Wilton: 3 cortes no estilo do Eron (2026-12-18)
- "A casa reformada", "Já não sou eu" e "Ano novo", com scripts genéricos em `04-projetos/2026-12-18-wilton-3-cortes-estilo-eron/`.
- Lições:
  - Rodar base e render ao mesmo tempo estourou a memória; fazer em sequência.
  - Em vídeo gravado em casa, com o rosto no meio do quadro, a legenda vai mais baixo.
  - Conferir piercing nos apoios mandados pelo cliente.

## 2026-12-18 · Pr. Jonas Almeida, 3 cortes Premium

- Entreguei `1-nao-e-o-que-eu-sinto.mp4`, `2-perdao-concedido-acesso-negado.mp4` e `3-porta-ja-destrancada.mp4` (projeto em `04-projetos/2026-12-18-jonas-almeida-3-cortes/`).
- Aprendizado: vídeo cru de culto com multicâmera troca para o público ou para um plano aberto. Detecte as trocas (diferença entre quadros) antes de editar. Cubra com apoio ou trave o enquadramento (`fixo`) para o pregador não sumir.
- Aprendizado: apoio claro (parede branca) apaga a legenda branca. Escureça só aquele apoio.

## 2026-12-18 · Pr. Danilo Santana, Natal com Jesus

- Entregue no estilo simples (`04-projetos/2026-12-18-danilo-santana-natal-com-jesus/`).
- Erro pego na conferência: a marca d'água herdou o nome do Jonas do script copiado. Corrigido: o handle agora vem do cfg.
- O disco encheu (0,5 GB). Apaguei os intermediários (cfr/crop/render/wav) de trabalhos já entregues em /tmp/work.

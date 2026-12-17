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

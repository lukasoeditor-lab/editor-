# Wilton Santos: Se Ele aparecer, vai ter milagre / O vaso que Deus colocou as mãos

> Data: 2026-12-22 · Tipo: projeto · Status: entregue

**Resumo:** 2 cortes do Pr. Wilton Santos no estilo Eron (pipeline w8, scripts `scr/`). Foram feitos a partir dos vídeos já montados da pasta do Drive 1tVhXmB06NoPmdWW00UBgCFlbMGy45uei, que trazem o áudio da transmissão e o enquadramento aberto (chmin 960, quase sem zoom).

- **Vídeo 1** (53 s):
  - Mistura duas câmeras (transmissão de 0 a 12 s e de 38 a 50 s, celular no meio).
  - Em cada troca de câmera, a pedido do Lukas: esmaecimento preto + transição da pasta (burn em 12 s, pr2 em 38 s). Também tem um f8a em "milagre".
  - Trilha: Interstellar a partir de 20 s.
  - 4 apoios. Recortei a faixa de cinema do "amanhecer".
  - Som: −10,8 LUFS.
- **Vídeo 2** (29 s):
  - Trilha: Purifícame com voz.
  - Legenda corrigida para "não há de existir demônio".
  - 2 apoios. Recortei a faixa de cinema do "Jesus na cruz".
  - Lo-fi + P&B em "demônio que possa quebrar".
  - Som: −10,9 LUFS.
- **Não usado:** o trecho extra de glorificação (1h30m40–1h31m00). Ainda falta a confirmação do Lukas.

## Correção da proporção (22/12)

O vídeo montado da pasta trazia a transmissão (16:9) pequena, no meio de um fundo desfocado, de 0 a 12 s e de 38 a 50 s. O Lukas reclamou com razão: o padrão é 9:16 com a imagem ocupando a tela inteira. Refiz a fonte com `scripts/video/corte_pregacao/w8x/monta_9x16.py`, que tira um recorte vertical de 405×720 da transmissão de 1280×720, segue o pregador e amplia para 1080×1920. O trecho do celular foi só redimensionado.

**Regra:** fonte horizontal nunca entra pequena com fundo desfocado. Ela sempre vira um recorte vertical de tela cheia.

# Pr. Alexandre Almeida: "Construindo o seu futuro", 2 vídeos

> Data: 2026-12-17 · Tipo: projeto · Status: entregue

**Resumo:** vídeo de celular (4 min 15 s) dividido em 2 cortes no estilo simples (estilo 9, `gerar_r9.py`), com imagens de apoio do Mixkit, assinatura com foto e @alexandrealmeida.ofc e música de fundo. O vídeo veio do Drive, arquivo `1W-buU8uJOE1sMivZwTwMvQXocLXAKO18`.

| Vídeo | Trecho da fonte | Duração | Apoios (Mixkit) | Música |
|---|---|---|---|---|
| 1 "Palavras que impedem seu futuro" | 0,4–15,45 e 17,45–79,3 s (sai o "Primeiro delas, anote aí") | 72,7 s | obra 31450, homem cabisbaixo 4701, dor de cabeça 49225, cochicho 20831, homem no escuro 46714, lago 17000 (até o fim) | Deep Pain (drive-fundo), −21 LUFS sob voz −11 |
| 2 "O medo de sair da zona de conforto" | 80,3–254,2 s | 159,2 s | sofá 9252, despertador 50752, biblioteca 47967, homem no trem 25251, montanha 9848, nascer do sol 30976, homem no topo 34041 | fundo-gladiador, −21 LUFS sob voz −11 |

## Como foi feito
- Fonte vertical 2160×3840 HDR (HLG, BT.2020) do iPhone.
- Antes de cortar, gerei uma cópia em 1080×1920 (`src1080.mp4`): cortar direto do 4K com `trim` estourou a memória.
- Pausas acima de 0,55 s viram 0,3 s, cortadas pela energia da voz isolada (`base_aa.py`).
- Cada trecho entra com zoom 1,00 ou 1,08, alternando, e uma aproximação lenta de 3 %.
- Legenda paginada à mão (`spec.txt`).
- Correções na legenda:
  - "sicrano" (o Whisper escreveu "cicrano");
  - "Sim, o medo.";
  - "Jeremias 29:11": tirei o "1" que o Whisper ouviu antes de "Jeremias".
- **Atenção (HDR):** o `base.mp4` herdou a marcação HLG/BT.2020. Com ela, o HyperFrames entrou em "HDR auto-promotion", renderizou em HEVC Main10 e **sumiu com a legenda, a assinatura e o degradê**.
  - Correção: remarcar a base como BT.709, sem recodificar: `-c copy -bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1`.
  - O tonemap (zscale + tonemap) deixou a pele laranja. A remarcação ficou natural.
- Descartado: o apoio 4728, porque o rapaz tem piercing no nariz.

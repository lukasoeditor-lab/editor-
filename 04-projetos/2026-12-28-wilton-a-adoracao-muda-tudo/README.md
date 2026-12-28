# Pr. Wilton Santos, Corte 2: A adoração muda tudo

> Data: 2026-12-28 · Tipo: projeto · Status: final 1080p entregue

**Resumo:** corte de celular, vertical, no estilo er3 (`scr_wl`): enquadramento original com zoom leve (chmin próximo da altura), marca d'água e notificação com @prwiltonsantos. A trilha é do Mixkit, com licença livre, 20 dB abaixo da voz. A voz foi separada com UVR-MDX Voc_FT, por pressa. Os parâmetros estão em `cfg.json`.

## Notas
- **Fonte:** 478×850. Vídeo inteiro, até 78,93 s, com a adoração final completa.
- **Música:** Mixkit 618.
- **Legendas:** "Davi não precisava…" (o Whisper ouviu "da vida"); "o vento perde a força"; "pra". A palavra depois de "a adoração nobre/…" ficou sem legenda, porque não estava clara.
- **Final 1080p:** 83.832.102 bytes.
- v2 com voz melhorada (mesmo método do Corte 1); máscara aberta de 69,6 s ao fim para manter a adoração. FINAL 1080p v2: 83.859.179 bytes.
- v3/v4/v5 (pedido "10x melhor"): voz_nova4.py (afftdn leve, de-esser, máscara 0,10, EQ -2,5 dB em 220 Hz, +2,5 dB em 3,4 kHz, shelf +1,5 dB) + compor_audio2.py (compressão 3:1 + 2:1 no lugar da 8:1). Trilha Deep Pain (Drive 1P2zPxifdQUvqcPQ1fqY5JR_Fi0foRaoL) desde 0 s; cresce em ~58 s junto com o clímax. v4: música -24 (14 dB abaixo), master -12,5 LUFS. v5: mesma coisa com a voz do BS-Roformer. FINAL v5: -12,5 LUFS / -2,9 dBTP.

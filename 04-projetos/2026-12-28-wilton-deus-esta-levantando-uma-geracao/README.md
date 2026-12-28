# Pr. Wilton Santos, Corte 1: Deus está levantando uma geração

> Data: 2026-12-28 · Tipo: projeto · Status: prévia 720p entregue (aguarda Lukas)

**Resumo:** corte de celular, vertical, no estilo er3 (`scr_wl`): enquadramento original com zoom leve (chmin próximo da altura), marca d'água e notificação com @prwiltonsantos. A trilha é do Mixkit, com licença livre, 20 dB abaixo da voz. A voz foi separada com UVR-MDX Voc_FT, por pressa. Os parâmetros estão em `cfg.json`.

## Notas
- **Fonte:** 1024×576 com rotação de −90°. O ffmpeg gira sozinho, e o vídeo sai em pé.
- **Cor:** clareada leve com `eq=gamma=1.08:brightness=0.015:saturation=1.04` (campo `delogo`).
- **Início e fim:** o vídeo começa em "Deus está levantando" (tira o "Dá pra cair" solto) e termina em "a glória que está dentro de vocês".
- **Cortes:** saiu o trecho confuso "Escuta e prepara o glória" (corta 5,62–8,85). O base_w8 devolve cerca de 0,45 s de cada lado da janela de `corta`, então ela precisa ser mais larga que a fala. Também saiu uma pausa de 3 s com música.
- **Música:** Mixkit 619.
- Voz melhorada (pedido do pastor): voz_nova3.py (limpeza leve + silêncio entre palavras) + compor_audio.py (troca só o áudio). Final 1080p 70.607.535 bytes.

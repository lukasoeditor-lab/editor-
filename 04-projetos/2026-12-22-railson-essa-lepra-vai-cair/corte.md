# Ministro Railson Oliveira: "Essa lepra vai cair"

> Data: 2026-12-22 · Tipo: projeto · Status: entregue

**Resumo:** vídeo WA0204 (WhatsApp), editado na versão simples do Railson, em tela cheia 9:16. A tarja "fogo puro"/"RAILSON" e os logos dos cantos foram apagados. A pregação é sobre a lepra de Naamã ("há profeta em Israel"), com o pregador saindo do Maranhão "como boca de Deus".

- **Origem:** 368×464, com a imagem útil de só 368×208 (faixas pretas). O dono escolheu tela cheia 9:16 mesmo com pouca resolução.
- **Imagem (`vert.py`):**
  - rastreio do pregador com a pose (MediaPipe), mantendo a pessoa mais próxima da posição anterior, suavizado;
  - recorte 118×208 → Real-ESRGAN x4v3 → 1080×1920 com lanczos e um leve unsharp;
  - a tarja sai por inpaint (TELEA) nas caixas fixas: fogo (0,56)-(84,208), nome (80,176)-(146,207), logo esquerdo (0,0)-(64,28), logo direito (328,0)-(368,42).
- **Transcrição:** o louvor fica por baixo da fala, então o Whisper errou bastante. Correções feitas pelo contexto (lista `T` em `base_rl.py`):
  - lepra (e não "letra"), prostituição, "vim do Maranhão", "há profeta em Israel";
  - "o oposto" (e não "óbvio"), "morrer do jeito que está", boca, casa, "derramando sabedoria", leproso, "vão ver as pessoas".
- **Pausas acima de 0,75 s cortadas.** Seis apoios: Bíblia, família, céu, homem orando, louvor, família no Natal.
- **Fechamento:** música oceans-piano (diferente do corte anterior, que usou goodness-of-god). Marca d'água e cartão final "DEIXE UM AMÉM" iguais aos do corte "Tudo posso" (`/tmp/work/lc`).
- **Tempo:** a ampliação com IA leva cerca de 45 min para 137 s de vídeo em 4 CPUs.
- **Marca kwai:** aparece em intervalos no canto de baixo à direita. `kwai.py` acha a marca por template (tophat + matchTemplate, limiar 0,45) e faz inpaint na base vertical já ampliada.
- **Entrega (23/12):** `outputs/Ministro Railson Oliveira - Essa lepra vai cair.mp4`, 1080×1920, 2min14, −12,3 LUFS.

## v2 (23/12), pedido do cliente

- **Rosto "deformado":** o Real-ESRGAN, ampliando 9× a partir de 118×208, inventou detalhes no rosto (pele de plástico e contorno branco). Solução: misturar 35% da versão com IA e 65% da versão sem IA (lanczos + unsharp, `vert_l.py`). O rosto fica fiel e ainda nítido.
- **Áudio "estranho" / tirar o louvor:** a voz separada pelo MDX ganhou um passe do UVR-DeEcho-DeReverb (`dere/`) e uma limpeza leve (`audio2.py`), sem o afftdn forte, que deixava a voz metálica.
- **Duas versões:** só voz, a pedido do cliente (−12,3 LUFS), e outra com piano Oceans bem baixo (−11,8 LUFS).
- **Lição:** em vídeo muito pequeno, não use IA pura para ampliar rosto; misture com ampliação comum.
- **Lição:** o BS-Roformer leva cerca de 3 h em 4 CPUs para 137 s, então não serve para o dia a dia.

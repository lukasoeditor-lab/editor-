# Pr. Alexandre Almeida (Lagoinha Mauá): "Presença de Deus"

> Data: 2026-12-28 · Tipo: projeto · Status: prévia 720p entregue (aguarda Lukas)

**Resumo:** corte de virada de ano, 71,55 s do Culto Celebração Manhã de 27/12, editado no estilo Alexandre/er3. Abre com um card de gancho que esconde a equipe de louvor e a letra da música. A prévia 720p e a capa estão em `entregas/` e em `/home/user/entregas/`.

## Material
- **Vídeo:** Drive `1hfr-HMxUk493KQt-RVNq7o-fziIE4mfI`, 1920×1080 a 60 fps (convertido para 30 fps).
- **Trilha:** Mixkit 614 "Silent Descent" (licença livre Mixkit), desde 0 s, 20 dB abaixo da voz.

## Edição
- **Card de gancho (0–6,1 s):** "SE VOCÊ PERDEU A PRESENÇA DE DEUS, VOCÊ PERDEU TUDO." em Anton branco no fundo preto, com a legenda rodando por baixo. Cobre os ~4 s da equipe de louvor com a letra na tela e também o close seguinte, onde a câmera corta os olhos dele e a letra ainda aparece. Sai por fusão no P&B em "e perdeu a presença de Deus".
- **Logo:** o "LAGOINHA MAUÁ" (canto superior direito) foi apagado com delogo, porque vazava nos planos fechados. O QR Code fica fora do recorte (`xmin` 150, `ybot` 900).
- **Enquadramento:**
  - segue a pessoa maior em cena (`alvo: maior`), para não pegar a cantora atrás;
  - o trecho 35,6–40,5 s foi removido: pausa longa com fala de fundo.
- **Legendas conferidas com a verbatim:**
  - "Pode dizer" (o Whisper ouviu "pode ser");
  - "funcionou" (a verbatim; um trecho isolado soa como "funcionaram");
  - "triste, irmão." (o Whisper não marcou o "irmão");
  - "É presença de Deus".
- **Efeitos:**
  - P&B com voz lo-fi em "perdeu a presença de Deus, você perdeu tudo" e no fecho;
  - mergulhos no preto em "Ou pode ser" e em "Pode dizer";
  - burn01 em "Talvez você não conquistou";
  - pr2 em "E quem tem presença".
- **Cartão final:** "Presença de Deus: se você tem hoje, você tem tudo." + "Amém? Ouça mais uma vez essa palavra!". Sem notificação.

## Som e tamanho
- **Áudio:** master −14,0 LUFS, pico −4,2 dBTP.
- **Prévia:** 68,4 s, 16.686.484 bytes.

## Aprendizados
- `zoompan` com `-loop 1` precisa de `d=1` e `-framerate 30`. Com `d=180` ele gera frames demais e trava.
- `fixo` com x = −1 mantém o x rastreado.

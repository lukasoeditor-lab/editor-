# Pr. Alexandre Almeida (Lagoinha Mauá): "Tempo que sobra"

> Data: 2026-12-28 · Tipo: projeto · Status: final 1080p entregue

**Resumo:** segundo corte do Culto Celebração Manhã de 27/12, editado no estilo Alexandre/er3. Vai de 0 a 43,66 s do bruto e termina em "...o primeiro lugar da sua vida", sem a frase sobre Saul. A prévia 720p e a capa estão em `entregas/` e em `/home/user/entregas/`.

## Material e edição
- **Vídeo:** Drive `1hKK8421dxyVetSvA3D4rgMf8goYnSmCs`, 1920×1080 a 60 fps (convertido para 30 fps). Câmera limpa desde 0 s, então não usei card.
- **Trilha:** Mixkit 955 "I Believe 2" (licença livre), desde 0 s, 20 dB abaixo da voz. É diferente da trilha do corte "Presença de Deus".
- **Logo e QR:** o logo "LAGOINHA MAUÁ" foi apagado com delogo e o QR Code ficou fora do recorte. O "LAGOI…" que aparece embaixo é a caneca no púlpito, um objeto real do palco.
- **Pausas:** nenhuma acima de 1,2 s, então o corte saiu num pedaço só.
- **Fim:** 400 ms depois de "vida" (43,26 s).
- **Legendas:** conferidas com a verbatim ("Cuidado, irmão,", "Eu vou repetir:").
- **Efeitos:**
  - P&B com voz lo-fi em "Se Deus só recebe o tempo que sobra" e na repetição final;
  - mergulhos no preto em "O que ocupa" e em "Se Deus só recebe";
  - burn01 em "O que ocupa o seu coração";
  - pr2 em "Eu vou repetir".
- **Cartão final:** "O que ocupa o seu tempo revela suas prioridades." + "Amém? Ouça mais uma vez essa palavra!".
- **Capa:** "SE DEUS SÓ / RECEBE / O TEMPO / QUE SOBRA...", Anton branco no fundo preto.

## Som e tamanho
- **Áudio:** master −14,0 LUFS, pico −4,1 dBTP.
- **Prévia:** 48,7 s, 11.772.568 bytes.

## Final 1080p (pedido do Lukas)
- Trilha trocada por "Rescue com voz - desde a batida do teclado - 2min30.mp3" (Fundos, `1UUH9e-KntsRpbnXjR_gvLu0CqZWUtg0S`). Entra desde 0 s, na batida do teclado; a cantora entra por volta de 2,4 s. Fica 18 dB abaixo da voz.
- **Pode dar claim:** é a gravação da Lauren Daigle.
- Master: −14,0 LUFS, pico −3,7 dBTP. O Whisper ouve a fala inteira.

## Final v2 (voz limpa + música mais alta)
- A voz foi separada de novo com BS-Roformer (`model_bs_roformer_ep_317`), mais forte que o UVR-MDX, e depois passou por highpass 90, afftdn e um gate suave (`scripts/voz_nova.py`). Assim o teclado e o barulho de fundo saem.
- O piso de ruído nas pausas ficou em −31,5 dB, e a voz em −16,7 dB.
- A música subiu 7 dB (`musica_lufs` −28 → −21) e agora fica cerca de 11 dB abaixo da voz.
- Master: −14,0 LUFS, pico −4,1 dBTP. O Whisper ouve a fala inteira, inclusive as duas vezes de "o que ocupa o seu tempo".

## Final v3 (pedido do pastor)
- **Corte:** saiu o "se Deus só fica," da repetição, cortado de 34,66 a 36,22 s com crossfade de 30 ms no áudio. A frase ficou "Eu vou repetir: se Deus só recebe o tempo que sobra". Foi feito por ffmpeg sobre o vídeo pronto, sem nova renderização.
- **Teclado:** a voz passou por uma segunda separação (UVR-MDX Voc_FT sobre o stem do BS-Roformer), por dois afftdn e por um gate mais forte (`scripts/voz_nova2.py`). Os vãos entre as palavras ficam mudos pelos timestamps do Whisper, de 80 ms antes a 150 ms depois de cada palavra, e caem para cerca de −70 dB.
- **Áudio:** −14,0 LUFS, pico −2,6 dBTP.

## Final v4 (o pastor achou que a v3 perdeu qualidade)
- **Imagem:** a da v3 era igual à da v2 (SSIM 0,998). A perda estava na voz: a dupla separação com denoise forte deixa a voz processada.
- **Voz:** v4 volta ao stem de uma passada só (BS-Roformer), com a limpeza leve da v2, e mantém o mudo nos vãos entre palavras (`scripts/voz_nova3.py`).
- **Imagem da v4:** recodificada com crf 12 slow.
- **Corte:** o mesmo "se Deus só fica".
- **Áudio:** −14,0 LUFS, pico −3,9 dBTP.
- **Aprendizado:** não empilhar separadores e denoise forte na voz. Para tirar ruído de fundo, mutar os vãos pelos timestamps.

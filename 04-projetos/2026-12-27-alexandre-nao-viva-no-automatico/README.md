# Pr. Alexandre Almeida: "Não viva no automático"

> Data: 2026-12-27 · Tipo: projeto · Status: prévia entregue (aguarda Lukas)

**Resumo:** corte de 48 s da live Culto Fé (23/12, João 6, trecho 1:19:40–1:20:28), editado no estilo dos últimos cortes do Alexandre (er3, estilo Eron/Daniel Santana). A trilha é a Interstellar, por pedido do Lukas no chat, embora o prompt dissesse "sem trilha". Entregue em `entregas/` como final 1080p, capa e legenda.

## Material
- Pasta do Drive `1RKHEbdR9ZK22rnzwfTdiaucfIlp3E7Nc`: arquivo 1 (1920×1080, 60 fps), 4 apoios, prompt, LEIA-ME e transcrição.
- **Faltaram na pasta:** o arquivo 2 (9:16 de referência) e a capa pronta. Fiz a capa no padrão descrito: "NÃO VIVA / NO / AUTOMÁTICO!", Anton branco no fundo preto, sem @.

## Corte
- **Início e fim:** de 2,25 s ("Exercite a sua mente") até 41,05 s (fim de "intelecto"). Saem a abertura "Você sabe o que a gente aprende aqui?" e o trecho final "Tem alguém comigo… eu te dei capacidade", que é cortado no fim do arquivo.
- **Enquadramento:** crop x de 200 a 1560 e `ybot` 900, um parâmetro novo que mantém o fundo do recorte acima do versículo queimado. Logo, QR Code e versículo ficam fora.
- **Lo-fi com P&B:** em "não viva no automático" e no fecho "desenvolva o seu intelecto".
- **Mergulhos no preto:** em "Só que Jesus" e em "Ei, dá um chacoalhão".
- **Apoios:**
  - a1, escada, de 14,6 a 19,0 s (4,4 s), em "começa a pensar… desenvolver ideias";
  - a3, amanhecer, de 32,1 a 35,5 s (3,4 s), em "Deus não quer te dar apenas uma resposta".
- **Marca d'água:** PR. ALEXANDRE ALMEIDA, com a foto `alexandre-almeida-perfil-2026-12.jpg`. Sem notificação de seguir.
- **Cartão final (5 s):** "Não viva no automático. / Amém? Ouça mais uma vez essa palavra!" e @alexandrealmeida.ofc.

## Diferenças da transcrição do pacote (ouvido)
- **Abertura:** o áudio diz "Você sabe o que a gente aprende aqui?", não "Eu tenho uma palavra para você" (esse trecho foi cortado).
- "…pensando que Deus vai **trazer** uma resposta do céu, **dizendo assim, você faz assim**, um mais um é dois, vai por ali, vai pela direita, **faz isso**."
- "**Ei, dá um chacoalhão quem está do teu lado**", não "Chacoalha quem está do teu lado".

## Som
- **Voz:** −10 LUFS, no padrão er3 do Alexandre.
- **Interstellar** (`interstellar-on-piano-andy-morris.mp3`, Drive `1ztj8TBLKAsiiOSCU0uslw-80e_AVKalc`):
  - entra em 1:02 da faixa (`musica_ini` 62), na parte forte;
  - −12,5 LUFS, crescendo +1,6 dB nos últimos 9 s.
  - Com +3,5 dB no crescendo, o Whisper errava "desenvolva", então o crescendo foi reduzido.
- **Master:** −9,5 LUFS, true peak −1,5 dBTP (limitador com oversampling 4×).

## Máquina nova (27/12)
O /tmp/work foi apagado. Para remontar:
- pip: faster-whisper, mediapipe e audio-separator[cpu];
- apt: libegl1, libgles2 e libgl1 (sem elas o mediapipe falha com `libEGL.so.1`);
- modelos:
  - pose_landmarker_heavy e selfie_multiclass_256x256 (storage.googleapis.com);
  - UVR-MDX-NET-Voc_FT (github);
  - Whisper turbo (huggingface, que limita o acesso: tente de novo com espera);
- HyperFrames 0.8.206 em /tmp/work/hfinit, com o wrapper /tmp/work/hf.sh;
- os sfx de notificação e pop não estão no git: troquei por silêncio em /tmp/work/sfx.

## v2 (pedido do Lukas)
- **Música:** 2 dB mais baixa (`musica_lufs` −14,5) e entrando do começo da faixa (`musica_ini` 0).
- **Master:** −10,0 LUFS e true peak −1,3 dBTP. O Whisper ouve o fecho certinho.
- **Arquivo:** `FINAL 1080p v2.mp4`. A v1 ficou guardada.

# Cristiano Januário: Watchman Nee, testemunho completo

> Data: 2026-12-26 · Tipo: projeto · Status: entregue (final 1080p)

**Resumo:** testemunho inteiro de Watchman Nee (pedido de 25/12 do Cristiano), no mesmo estilo Premium Pro Max da Parte 1. Saiu com 14 imagens de apoio, 8 delas na segunda metade. A trilha é livre de direitos (Mixkit). Primeiro vai a prévia 720p com a capa; o final em 1080p só sai depois da aprovação do Lukas.

## Material
- Bruto: Drive `1wa2441TNUa3R1R8NvusYQoqDcEgf3MsP`, trecho 1:18:50 a 1:22:45 do culto.
- Brief: `1UVwSvTYUZg9RhRdjgKAjURymZJQghCyz`.
- Referência: a Parte 1 (`outputs/Cristiano Januário - Watchman Nee.mp4`).
- Trabalho em `/tmp/work/w8/wn`, que é temporário.

## Corte
- **Começo e fim:** vai de "Isso me lembra um fato doloroso" (10,68 s do bruto, com 0,2 s de folga) até "minha gente?" (222,48 s, com 0,45 s de folga). A volta para Isaías 53:7 ficou de fora.
- **Pausas:** só as maiores que 1,2 s foram encurtadas (`pausa_min` no `base_w8_pausa.py`). Duração: 205,4 s mais o cartão final.
- **Legenda:** "Watman Lee" virou "Watchman Nee" (4 vezes), "penitenciar a" virou "penitenciária" e "Todo -Poderoso" virou "Todo-Poderoso".

## Visual
- **Base:** rastreio pela cabeça mais alta e tarja removida com delogo (as mesmas coordenadas da Parte 1).
- **Estilo:** Premium (`build_wn.py` + `premium.json`):
  - palavras-chave em serifa;
  - "CRUZ" gigante atrás do pregador;
  - P&B com voz lo-fi nos dois "Papai, socorro!";
  - 4 flashes.
- **Apoios do pacote da Parte 1:**
  - entraram v1a2, v2a1, v2a2, v2a3 e v2a4;
  - v1a1 ficou de fora porque a mulher tem piercing.
- **Apoios do Mixkit** (licença livre, 720p recortado para 9:16):
  - 11123 templo chinês;
  - 13312 bandeira vermelha;
  - 28660 Muralha;
  - 25261 grade de prisão;
  - 23050 pai e filho;
  - 17536 mão na grade;
  - 35889 homem sozinho no pôr do sol;
  - 33755 homem orando e chorando;
  - 18056 crucifixo com luz.
- **Atenção:** os apoios do Mixkit são 720p. No final em 1080p eles ficam um pouco mais macios que o pregador.

## Som
- **Trilha:** Mixkit 614 "Silent Descent", estendida para 250 s com crossfade.
- **Ducking:** −5 dB sob a voz (`trilha_duck.wav`).
- **Níveis:** 20 dB abaixo da voz no gerador; master em −14 LUFS no finish.

## Capa
- Quadro de 115,7 s ("Socorro, papai!").
- Texto: "PAPAI, SOCORRO!" + "O TESTEMUNHO COMPLETO DE WATCHMAN NEE", na parte de baixo e sem cobrir o rosto.
- O @ fica sozinho no rodapé.

## Final 1080p (aprovado pelo Lukas em 26/12)
- **Arquivo:** `entregas/Cristiano Januario - Watchman Nee testemunho completo - FINAL 1080p.mp4`. 1080×1920, 30 fps, 208,8 s, com a capa embutida.
- **Vídeo:** o mesmo da prévia aprovada (`fin.mp4`), sem novo render; mudou só o áudio.
- **Trilha:** `interstellar-on-piano-andy-morris.mp3` da pasta Fundos (`1ztj8TBLKAsiiOSCU0uslw-80e_AVKalc`).
  - Tem 138 s; foi estendida com 0–105 s + 10 s até o fim e crossfade de 6 s, para o final calmo cair em "Que lindo amor".
- **Mix** (`mix_final.py`):
  - voz e efeitos refeitos sem música (`REUSAR=1`) e normalizados em −16,0 LUFS;
  - trilha −35,9 LUFS sob a voz (19,9 dB abaixo), com ducking de −5 dB;
  - nas pausas a trilha sobe para −32 LUFS.
- **Master** (medido no MP4 final):
  - −14,0 LUFS, LRA 7,1;
  - true peak −2,5 dBTP e pico de amostra −2,47 dB, sem clipping;
  - limitador com 4× oversampling, limite −2,5 dB.

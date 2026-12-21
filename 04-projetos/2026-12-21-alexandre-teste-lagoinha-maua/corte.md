# Pr. Alexandre Almeida: "Cuidado com quem está ao seu lado" (teste Lagoinha Mauá)

> Data: 2026-12-21 · Tipo: projeto · Status: entregue para aprovação

**Resumo:** primeiro corte-prova do estilo Lagoinha Mauá, que o Lukas pediu com a pasta do Drive 1z1dM4CVZWVUqqfG-gmgKIpL-4bUveB96. A fonte é o "Café com Propósito: Construindo o Futuro" (a mesma de "O ânimo enxerga..." e "Convicção não negocia..."), no trecho 8:08–9:02, que ainda não tinha sido usado.

- **Trecho:** começa em "cuidado com as pessoas que estão ao seu lado" e vai até "a convicção faz você não abandonar aquilo que você acredita".
  - O "Anota aí, coloca no seu Instagram... do pastor Alexandre" foi cortado.
  - A repetição dele ("Ânimo faz você continuar. Convicção faz você não abandonar aquilo em que você acredita.") virou a frase-tese.
- **Efeitos:**
  - impactos laranja: CUIDADO e AMANHÃ;
  - serifadas: rota, convicção, plantando, acredita;
  - tela preta: "não desista", com riser antes;
  - flashes laranja: em "por quê?", em "não desista" e na entrada da tese;
  - tese laranja no P&B (empilhada em 6 linhas).
- **Final:** assinatura Lagoinha Mauá, sem CTA, sem marca d'água e sem apoio.
- **Trilha:** oceans-piano-instrumental, baixa.
- **Resultado:** 45,6 s, −11,7 LUFS, pico −1,8 dB.
- **Capa:** "CUIDADO COM QUEM ESTÁ / AO SEU LADO" (a última linha em laranja), sobre o quadro escurecido do vídeo.
- **Limites declarados:**
  - a fonte é um vídeo de celular de 464×832, então a imagem fica mais mole depois do upscale;
  - o fundo tipográfico (palavra repetida atrás dele) não entrou, porque o recorte em 464p não ficaria limpo;
  - as fontes da casa (pasta FONTES) não abriram, então usei os equivalentes indicados no doc.

## Versão 2 (21/12): refeita após "falta o dinâmico"

O Lukas reprovou a v1: estava longe das referências. A v2 copia os quadros do Levak e do Mac Anderson:
- **Legenda:** Inter 800 pequena (66 px), letras apertadas e linhas coladas e escalonadas. É branca, ou âmbar `#F5A524` em páginas alternadas.
- **Serifada itálica:** Playfair (176 px) misturada na frase. Entra com desfoque forte, sai do cinza e chega ao branco ou âmbar.
- **Impacto:** Anton vermelho `#E3161B`, gigante, com tremida e soco de zoom na imagem.
- **Palavra repetida (`rep`):** vermelha, ATRÁS do pregador, recortado com o mediapipe. Aparece em "cuidado" e em "convicção".
- **Telas:** branca com palavra preta ("por quê?") e preta ("não desista").
- **Transições do pacote `/tmp/work/fx`**, com o som de cada uma: pr2, pr9, burn01 e o vazamento de luz 8mm f8a (a 62%). A pr3 ficou de fora porque é colorida demais e cobre o texto.
- **Efeitos sonoros:** um clique a cada página, whoosh nas serifadas, whoosh grande + impacto nos impactos, glitch + impacto na palavra repetida, pop na tela branca, riser antes da tela preta.
- **Imagem:** saturação 0.62 e páginas em P&B.

Passos: `base_lm.py` → `overlay_lm.py` → `fx_lm.py` → `som_lm.py`. Resultado: 45,6 s, −11,7 LUFS, pico −1,7.

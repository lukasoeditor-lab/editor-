# Pr. Wilton Santos: 3 cortes no estilo do Pastor Eron

> Data: 2026-12-18 · Tipo: projeto · Status: entregue

**Resumo:** três reels do Pr. Wilton Santos ("A casa reformada", "Já não sou eu" e "Ano novo"). O material veio da pasta do Drive 1P8sD4i3yp_Ikm6aHOgNLSFGECUQvWXNg. O Lukas pediu o "estilo do Pastor Eron", isto é, o mesmo acabamento do último corte do Eron (`2026-12-17-eron-cruz-mais-perto`).

## Estilo aplicado
- **Formato:** 9:16 tela cheia. O pregador é acompanhado pelo rosto (pose do mediapipe), com zoom lento no gancho e um punch leve alternando a cada pedaço cortado nas pausas.
  - Os vídeos 1 e 2 vieram verticais (576×1024 com rotação), com `esc0` 0,66.
  - O vídeo 3 vem de casa (464×832), com `esc0` 0,95.
- **Legenda r9:** frase pequena com a palavra-chave em serifa itálica grande. A paginação é automática (`rot_w7.py`) e mede a largura para não estourar a página.
- **Marca d'água:** PR. WILTON SANTOS com selo de verificado e @prwiltonsantos, logo abaixo da legenda.
- **Lo-fi + P&B** só na frase-tese e no fecho de cada vídeo.
- **Transições da pasta do Lukas, cada uma com o som original:** PunchRole (2) na entrada do P&B; GUF FilmBurn nas trocas de bloco; riser antes do fecho.
- **Outros elementos:**
  - 2 mergulhos lentos no preto.
  - Notificação estilo iPhone **atrás do pregador** (`notif_atras.py`).
  - Trilha-piano da pasta a cerca de −25,5 LUFS.
  - Cartão preto com a frase do Lukas + AMÉM? + "Ouça mais uma vez essa palavra!".

## Conferido no áudio
- **Vídeo 2:** começa em "Quem determina o destino da minha vida?". O "Deus é" foi erro do Whisper.
  - "e a vida que vivo na carne" ignora uma sílaba de apoio.
  - A palavra "Apenas", inventada pelo Whisper no fim, foi removida.
- **Vídeo 3:** ele diz "nada muda quando eu **sigo sendo** o mesmo" (a transcrição da pasta dizia "estou fazendo"). "consecutivamente" foi legendado como "consequentemente".
- **Vídeo 1:** termina em "...mudou de aparência." O "Meu Deus" final ficou de fora, porque o arquivo acaba colado nele.

## Arquivos
- Scripts: `base_w7.py` (base, voz, legenda), `rot_w7.py` (roteiro r9), `compor_w7.py` (efeitos, notificação, CTA, mix), `notif_atras.py`.
- Configurações por vídeo: `cfg_v1.json`, `cfg_v2.json`, `cfg_v3.json`.

## Ajustes no vídeo 3
- O apoio-02 da pasta (homem orando) mostra brinco de cruz, o que fere a regra de nada de piercing. Foi trocado por Mixkit 46482 (homem de terno orando, olhos fechados).
- O rosto fica no meio do quadro, então a legenda desceu para o peito (`y` 0,70, `handle_y` 0,79).
- Resultado: −10,9 LUFS, 1 min 59 s.

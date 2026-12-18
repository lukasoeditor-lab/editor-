# Pr. Jonas Almeida: 3 cortes "A Autoridade Da Palavra"

> Data: 2026-12-18 · Tipo: projeto · Status: entregue

**Resumo:** três cortes Premium do Pr. Jonas Almeida (@jonasalmeidaoficiall), da pregação "A Autoridade Da Palavra" (ADVEC Curitiba). Cada um tem legenda r9, marca verificada abaixo da legenda, lo-fi com preto e branco só nos impactos, 3 apoios da pasta, trilha piano baixa e cartão preto de 3,4 s.

## Entregas (em `outputs/`)

| Arquivo | Duração | Loudness |
|---|---|---|
| 1-nao-e-o-que-eu-sinto.mp4 | 63,7 s | −10,8 LUFS |
| 2-perdao-concedido-acesso-negado.mp4 | 71,6 s | −10,9 LUFS |
| 3-porta-ja-destrancada.mp4 | 64,3 s | −10,8 LUFS |

## Como foi feito

- Material na pasta do Drive `1ejdWJuLevgIZ9qsZf4tcrhTeHl6uORuj`. Pipeline em `/tmp/work/jo/` com os scripts desta pasta (`prep.sh` → `base_w7.py` → `rot_w7.py` → `gerar_r9.py` → render → `compor_w7.py`).
- O vídeo cru é horizontal (1920x1080). O crop 9:16 tem a altura toda (`esc0` 0,30) e segue a pose com suavização `k` 10.
- **Trocas de câmera no vídeo cru:** o corte 2 tem um plano aberto lateral (46,3–50,8 s da fonte), em que aproximei nele com o `fixo`, e uma câmera do público (62–66,5 s). O corte 3 tem público de 32 a 48,5 s; o apoio 2 cobre parte, e o resto fica no palco. A chave `fixo` [início, fim, cx, topo, altura] trava o enquadramento nesses trechos.
- O apoio 2 do corte 2 (mãos diante da cruz, parede branca) foi escurecido (brightness −0,24) para a legenda aparecer.
- Correções da legenda conferidas no áudio:
  - corte 1: "aquieta a tua alma", "Tenho autoridade";
  - corte 2: "Eu não vim pregar para perfeitos.";
  - corte 3: "Ô Jesus".
- Sem notificação e sem os efeitos de transição (Premium, não Pro Max).

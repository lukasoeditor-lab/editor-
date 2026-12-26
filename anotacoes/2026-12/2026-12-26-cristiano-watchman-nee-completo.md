# Sessão: Cristiano Januário, testemunho completo de Watchman Nee (prévia)

> Data: 2026-12-26 · Tipo: anotação · Status: aguardando aprovação

**Resumo:** fiz a prévia 720p e a capa do testemunho inteiro de Watchman Nee, no estilo Premium da Parte 1, e subi na pasta 21 do CORTES-EDITADOS. O final em 1080p já está renderizado, mas só sai depois da aprovação do Lukas. Também ficaram registradas as entregas de 25/12.

## Feito
- Projeto em [04-projetos/2026-12-26-cristiano-watchman-nee-completo](../../04-projetos/2026-12-26-cristiano-watchman-nee-completo/README.md).
- **Duração:** 205,4 s de narrativa (de "Isso me lembra" até "minha gente?") + cartão COMENTE / EU CREIO, total 208,8 s.
- **Apoios:** 14 no total, sendo 9 do Mixkit e 5 do pacote da Parte 1. Oito deles estão da metade para o fim (prisão, lembrança do filho, cruz).
- **Som:**
  - trilha livre de direitos: Mixkit 614 "Silent Descent";
  - ducking de −5 dB sob a voz e 20 dB abaixo dela;
  - master em −13,9 LUFS, pico −2,4 dB.
- **Drive:** pasta `21 - Cristiano Januario - WATCHMAN NEE TESTEMUNHO COMPLETO (PREVIA)` (`1LTofotuonPfaWzGEsp3jI1bWTg1kcCtd`). Nela estão a prévia leve de 6,8 MB e a capa PNG.
- **Em `outputs/`:**
  - a prévia 720p de qualidade (42 MB);
  - a capa.
- **Final em 1080p:** pronto em `/tmp/work/wn/`, que é temporário. Se a sessão cair, ele sai de novo com `build_wn.py` + `run.sh wn` + `fin_wn2.sh`.

## 25/12 (registro)
- Eron, "Deus não cabe na tua caixinha".
- Alexandre, "Quer um 2027 diferente?" v1 e v2. Na v2 a notificação foi corrigida para Pr. Alexandre Almeida.
- Wilton, "Ver um milagre" v2.
- Alexandre v3, com a música −2,5 dB.

## Aprendi
- **Não mexer no `final.mp4` antes de o gerador terminar.** Nesta sessão o `fin.sh` rodou com o gerador ainda gravando e renomeou o arquivo no meio da gravação. Espere o GERFIM.
- **O `track_cabeca_alta.py` grava o `cfr.mp4` sem o delogo.** Apague o `cfr.mp4` antes de rodar o `base_w8`, senão a tarja volta.

## Final 1080p (depois da aprovação)
- **Trilha:** trocada por `interstellar-on-piano-andy-morris.mp3` (pasta Fundos).
- **Áudio:** remixado sem novo render de vídeo.
  - voz −16,0 LUFS e trilha 19,9 dB abaixo;
  - master −14,0 LUFS e true peak −2,5 dBTP, medidos com ebur128 no MP4 final.
- **Entrega:** em `entregas/`. O Lukas sobe na pasta 21 porque o arquivo tem 201 MB.
- **Aprendi:** para trocar só a música de um Premium, rode o gerador com `REUSAR=1` sem `musica`. Isso dá o stem de voz e efeitos limpo; depois é só mixar a trilha por fora e muxar com o vídeo pronto.

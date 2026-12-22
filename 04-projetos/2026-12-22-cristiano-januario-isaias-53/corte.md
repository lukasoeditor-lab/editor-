# Cristiano Januário: Watchman Nee / A mensagem da cruz mudou tudo

> Data: 2026-12-22 · Tipo: projeto · Status: entregue

**Resumo:** 2 cortes do Cristiano Januário (@_cristianojanuario, Isaías 53, AD Ribeirão Preto) no estilo Premium Pro Max (pipeline w8, scripts em `/tmp/work/w8/scr_c`). Foram feitos com a pasta do Drive 1Y1xKtCOINm-ZG-QMjVg3_JaWa2da7IE3 e saíram em 9:16 tela cheia, a partir da transmissão 1920×1080.

- **Enquadramento:** o rastreio pega a pessoa com a cabeça mais alta, que é o pregador em pé (`scripts/video/corte_pregacao/w8x/track_cabeca_alta.py`). chmin 1000 dá quase a altura toda, sem zoom fechado.
- **Tarja da transmissão** ("CRISTIANO JANUÁRIO / PRELETOR"): removida com `delogo=x=36:y=928:w=448:h=110`.
- **Legenda:** "Wat Mani" virou "Watchman Nee".
- **Apoios do vídeo 1:** tinham 8 px de faixa preta, recortada.
- **Trilhas:**
  - vídeo 1: Deep Pain;
  - vídeo 2: Ethereal Piano.
- **Som:** −10,9 LUFS nos dois.
- **Prévia:** os 3 prints de cada vídeo foram aprovados pelo Lukas antes da entrega, como pede a trava de prévia.
- **Atenção:** a mulher do apoio 1 do vídeo 1 ("papai, socorro") tem piercing no nariz e brinco. O Lukas aprovou o print, mas pela regra do cliente isso pode precisar ser trocado.

## Refeito no Premium Pro Max (pedido do Lukas)
- **Por que refiz:** a primeira entrega saiu no estilo do Pastor Eron. O Lukas pediu o **Premium Pro Max de verdade**, feito com `gerar_premium.py`.
- **Como foi montado:** com `scripts/video/premium-pro-max/w8-para-premium/`:
  - `build.py` reaproveita a base vertical, a voz e as palavras do pipeline w8 e monta o `roteiro.json` do Premium;
  - `run.sh` gera o vídeo;
  - `fin.sh` põe a marca d'água, os mergulhos para preto e o cartão COMENTE.
- **Configurações:** `premium-video1.json` e `premium-video2.json`.
- **O que entrou nos dois vídeos:**
  - legenda em y 0,56 com CAIXA-ALTA condensada e serifa itálica nas palavras-chave;
  - "CRUZ" gigante atrás do pregador;
  - trocas de plano a cada ~2,5 s e zoom no gancho;
  - P&B com voz lo-fi nos picos;
  - flash, cliques e sons;
  - 3 apoios por vídeo;
  - marca d'água (foto, NOME e @) em y 1300;
  - final COMENTE / EU CREIO no vídeo 1 e COMENTE / A CRUZ no vídeo 2.
- **Som:** −11,1 LUFS.
- **Vídeo 2:**
  - o arquivo da pasta termina no meio de "nossa vi-", então o corte termina em "todos os dias";
  - o rastreio pulava para os homens sentados quando o pastor se abaixava; foi corrigido descartando as posições com a cabeça baixa (y > 400).
- **Ao rodar:** nunca rode duas renderizações do mesmo corte ao mesmo tempo, porque uma apaga a pasta `out/proj` da outra.
- **Regra do cliente:** cliques e sons ficam no Premium; só o Wilton pediu para tirar.

# Eron Cruz: Deus não depende de cenários perfeitos

> Data: 2026-12-29 · Tipo: projeto · Status: prévia 720p e capa entregues, aguardando Muse e Lukas

**Resumo:** corte de 64,6 s (69,2 s com o cartão final) da live de Natal do Pr. Eron Cruz, montado a partir do `corte-bruto-eron-live-v2.mp4`, no estilo do "Quem feriu foi Pedro" (pipeline er3). Corte evangelístico, para quem não é crente. Os apoios são os 6 clipes MP4 em movimento que o Lukas mandou.

## Como foi feito

- **Fonte:** bruto v2 (1920×1080, 30 fps, 73,57 s, já sem as falas para a plateia). As pausas acima de 1,2 s foram cortadas: o vídeo foi de 73,6 para 64,6 s.
- **Enquadramento:** 9:16 seguindo o pregador; com `xmax` 1700 o logo "10 anos" (topo à direita) fica fora do quadro.
- **Apoios (MP4 em movimento, tela cheia, sem Ken Burns, fusão de 0,35 s na entrada e 0,4 s na saída):**
  - 01 cenário difícil: 3,6–10,0 s. Cobre a emenda 1 (4,4 s).
  - 02 Jesus de mão estendida: 12,2–20,4 s, cerca de 8,6 s do clipe (abaixo dos 11 s). Cobre a emenda 2 (16,7 s) e o corte de pausa em 19,4 s.
  - 03 → 04 → 05 num clipe só (`brcard/comp.mp4`, fusões de 0,3 s): manjedoura de 22,0 a 34,5 s, mulher de 34,5 a 40,5 s, Jesus consolando de 40,5 a 53,3 s. A troca 03→04 cai na emenda 3 (34,4 s), que fica toda coberta.
  - 06 amanhecer: 58,2 s até o fim da fala.
- **Tirado na revisão:** o efeito rosa (pr2) e o clarão branco (burn01). Quebravam a regra de não usar filtro pesado nem flash branco forte.
- **Legenda:** palavra a palavra, só o que ele fala. Pontuação revista e letras maiúsculas corrigidas no meio da frase.
- **Som:**
  - trilha Mixkit 955 (livre), a partir de 4 s, a −27 LUFS sob a voz (−10), com ducking (sidechain 3:1);
  - master −14,0 LUFS, pico −2,0 dBTP.
- **Notificação:** "Pr. Eron Cruz" com a foto de perfil, aos 20 s.
- **Capa:** `capa_espiral.py` com o quadro de 17 s, roxo, Anton, "DEUS NÃO / DEPENDE DE / CENÁRIOS / PERFEITOS!".
- **Cartão final:** a tese, "Ouça mais uma vez essa palavra." e @eron_cruz, sem "Amém?", porque o público não é crente.

## Para o final 1080p

`bash scripts/go.sh` (rot → gerar_r9 → render → compor), depois `compor_audio3.py` e a masterização em dois passes. O final sai com `-c:v copy` a partir de `c/final.mp4` e o `aud.m4a`.

## v2: estilo Daniel Santana com cenas de The Chosen (29/12)

- **Pacote:** Drive `1uHQEDMD3TCzKEabcQogGlJTlchX5Ud0a`. O bruto `1-eron-cenario-desfavoravel-milagre.mp4` é o mesmo arquivo do v2 (mesmo md5), então a transcrição revisada foi reaproveitada.
- **Apoios (3, tela cheia, dissolve de 0,5 s):**
  - 01 tempestade, 10,75–14,41 s ("é, a coisa está feia, mas eu continuo");
  - 02 Caná, 30,40–33,90 s ("você deixará de dar à luz");
  - 04 abraço em Lázaro, 60,36–64,31 s ("Vai vir. Não se assuste.").
  - O 03 (túmulo) e o 05 (pedra) ficaram de fora por causa do limite de 3. Risco de claim das cenas de The Chosen assumido pelo Lukas.
- **Punch-in seco (84 %):** "cenários perfeitos", "cenários desfavoráveis", "deixar de gerar", "dou ordem ao norte e dou ordem ao sul" e "a promessa está de pé". O parâmetro `punch` foi adicionado ao `base_w8.py`.
- **Rastreio:** correção manual `yfix` [50,8–52,3 s do bruto, −140 px]. Com o braço levantado e a cabeça para trás, a cabeça saía do quadro; o filtro de mediana não resolveu.
- **Mergulhos no preto:** nas 3 emendas, entre os blocos (palavras 10, 43 e 77).
- **Legenda dupla:** contexto pequeno aceso palavra a palavra e a palavra de impacto em Anton caixa-alta, 1,9× maior, com brilho (fonte `serif9` trocada no roteiro pelo `pos_rot.py`).
- **Trilha:** Mixkit 601 "Skyline" (piano, livre de direitos), do começo, −27 LUFS sob a voz, com ducking e subida nos últimos 9 s. Master −14,0 LUFS, pico −2,2 dBTP.
- **Capa v2:** a mesma espiral roxa, com "PERFEITOS!" numa caixa roxa.

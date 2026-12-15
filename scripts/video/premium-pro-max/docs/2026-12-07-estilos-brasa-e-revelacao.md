# Estilos BRASA e REVELAÇÃO

> Data: 2026-12-07 · Tipo: análise de referência e guia · Status: vigente

**Atualização:** as cópias fiéis estão em `estilo-brasa/` e `estilo-revelacao/`. Cada pasta tem a análise medida, o programa e um roteiro de exemplo, e é delas que os cortes devem sair. A voz sai em −12,5 LUFS, com compressor suave. O REVELAÇÃO ganhou o desfoque embaixo, em degradê.

**Resumo:** o Lukas mandou dois cortes de referência e pediu dois estilos novos, copiados deles: as cores, a legenda, as fontes, os efeitos e os sons. Os dois saem do mesmo programa, `scripts/gerar_estilo_ref.py`, escolhendo `"estilo": "brasa"` ou `"estilo": "revelacao"` no roteiro.

## BRASA

Referência: "quer beber? beba! / quer fumar? fume!". O pregador está de camiseta preta, na frente de um telão laranja de fogo. O vídeo tem 40 s.

**Cor.** Quente e dramática:
- preto esmagado, com laranja e vermelho fortes;
- vinheta e grão de filme.

O vermelho da marca é `#E3161D` no texto e `#B0141B` nas faixas e no cartão vermelho.

**Legenda comum.**
- Fonte: Archivo 800, branca, 52 px, com sombra suave.
- Posição: y 0,61, mais ou menos na altura do peito e da mão do microfone.
- Mostra 1 palavra por vez, ou 2 quando uma delas é curta ("quer pecar?").
- Entra com um pulo rápido (escala de 0,86 para 1 em 0,08 s).

**Efeitos que copiamos da referência:**

| Efeito | Como é | Som |
|---|---|---|
| `faixas` | Abertura: faixa vermelha em cima (33%) e embaixo (21%), com o pregador no meio. O texto preto fica na faixa de cima ("quer / beber?"), e a palavra forte em itálico vermelho fica sobre o peito ("beba!"). As faixas saem para fora da tela no fim. | whoosh na saída |
| `pilha` | Frase empilhada com tamanhos misturados: branco pequeno, vermelho grande e itálico vermelho grande (DM Serif Italic). Cada palavra entra no tempo da fala, com escala de 1,35 para 1. Classes: `p`, `g`, `s`, `pn`/`gn` (preto, para usar na faixa) e `c`. | – |
| `gigante` | Uma palavra por vez, em serifa Didone vermelha (Bodoni Moda 900), espremida na horizontal e enorme ("NÃO / DIGA / QUE / NINGUÉM / TE / AVISOU"). Fica ATRÁS da pessoa: o programa recorta o pregador com IA (MediaPipe) e coloca ele de volta por cima do texto. | impacto na 1ª palavra, pouso nas outras |
| `silhueta` | Estouro: por 0,35 s o pregador vira uma silhueta branca sobre o fundo em P&B cinza, com flash. Depois vem o P&B. | whoosh grande + impacto |
| `pb` | Trecho em preto e branco. Na referência ele vem logo depois da silhueta, com o "PORQUE" gigante por trás. | glitch baixinho |
| `cartao` | Tela preta com letra vermelha, ou tela vermelha com letra preta. Usa sans condensada (Archivo Condensado) com tamanhos misturados por palavra. Cada palavra sobe de baixo com desfoque e assenta. A voz continua por baixo. | whoosh na entrada |

**Fontes:** `Archivo-800.ttf`, `Archivo-Condensado-560.ttf` (Archivo variável em largura 62), `BodoniModa-900.ttf`, `DMSerifDisplay-Italic.ttf`.

## REVELAÇÃO: cópia fiel (v2, `scripts/gerar_revelacao.py`)

Referência: `referencias-estilos/REF REVELACAO.mp4`, "Satanás aceita a religião / o que ele não aceita é transformação". O pregador está de jaqueta clara, na frente de um telão azul. O vídeo tem 42,6 s. Analisei quadro a quadro, a 10 quadros por segundo, e separei a voz do resto do áudio (UVR) para achar a música e os efeitos.

**Linha do tempo da referência:**

| Tempo | O que acontece |
|---|---|
| 0,0–1,7 | Composição 1: "Satanás / aceita a / *religião*", palavra por palavra. Sem música. |
| 2,0–3,2 | Composição 2: "o que ele / *não* aceita é / *transformação*". |
| 3,2–3,6 | Clarão com corte escondido. **A música entra aqui.** |
| 3,6–13,9 | Legenda de uma palavra. O enquadramento alterna entre aberto e fechado a cada corte. |
| 13,9–14,3 | Clarão. |
| 20,0–20,2 | Clarão para o P&B, com **swoosh forte**. |
| 20,2–25,9 | P&B com legenda âmbar. |
| 25,9–26,1 | Clarão de volta à cor, com **swoosh forte**. |
| 31,0–31,3 | Clarão. |
| 35,7–36,0 | Clarão. |
| 42,6 | Fim seco, sem escurecer. |

**Legenda:**
- Fonte: Plus Jakarta Sans 800, bem apertada (−0,06 em; as letras quase se encostam), ~90 px em 1080, branca, com sombra suave.
- Mostra **uma palavra por vez** e cada uma fica até a próxima.
- Cada palavra entra em 0,1 s: do desfoque para nítida e de 90% para 100%.
- Posição: centro em y 0,45, no peito do pregador.

**Composição do gancho** (só nos primeiros 3 s):
- A sans tem o mesmo tamanho da legenda. A palavra-chave vem em **Bodoni Moda 700 Itálica**, 1,4× maior e apertada.
- As linhas são encavaladas (entrelinha 0,78) e deslocadas para os lados.
- Cada palavra entra no tempo da fala, com a mesma animação da legenda.

**Clarão** (~0,6 s), sempre escondendo um corte:
1. A tela é lavada de laranja, de baixo para cima.
2. Fica branco-amarelada quase por inteiro, e o corte acontece aqui.
3. Aparece um risco vermelho curvo de filme queimado, por 2 a 3 quadros.
4. A cena nova aparece banhada de laranja embaixo, que vai sumindo.

**P&B** (~6 s, no meio do vídeo):
- Alto contraste, com a legenda em âmbar `#E9AC1C`.
- Entra e sai por clarão.

**Cortes com zoom:** a cada corte o enquadramento alterna entre aberto (1,0) e fechado no rosto (1,15–1,2). A troca é seca, sem animação.

**Cor:** fria e saturada, puxando para o azul, com nitidez e vinheta leve.

**Som:**
- **Música:** ambiente, um pad sem batida, que entra no 1º clarão, cerca de 8 dB abaixo da voz. Ela tem 4 acordes repetindo, 1,27 s cada: Si menor, Dó, Lá menor, Mi menor. O programa recria essa música (`"musica":"auto"`), ou usa um arquivo que você indicar.
- **Swoosh brilhante:** ruído que sobe de 1,5 para 11 kHz em 0,17 s e cai em 0,5 s. É forte na entrada e na saída do P&B; nos outros clarões, bem baixinho. O programa gera o som.

**Roteiro:** o exemplo está em `roteiros-referencia/revelacao-sergio-v2.json`. Os campos são:
- `composicoes`: as frases montadas do gancho;
- `claroes`: os instantes dos cortes;
- `pb`: o trecho em P&B;
- `zoom`: a lista de [instante, escala];
- `rosto`: o centro do zoom;
- `musica`.

A primeira versão (`gerar_estilo_ref.py` com `"estilo":"revelacao"`) ficou para trás: use a v2.

## Como usar

1. Prepare o corte como sempre, com `preparar_corte.py` e `sincronizar_palavras.py`. Você vai precisar de:
   - `base.mp4`: vertical 1080×1920, 30 fps, sem legenda;
   - `voz.wav`: a voz tratada;
   - `words_sync.json`.
2. Escreva o roteiro. O exemplo está no começo do `gerar_estilo_ref.py`; os de teste estão em `roteiros-referencia/brasa-jonathan.json` e `revelacao-sergio.json`.
   - Use `fix` para corrigir palavras da transcrição pelo índice.
   - Os efeitos têm os tempos da fala.
   - A legenda comum aparece sozinha onde não há efeito de texto.
3. Rode `python3 scripts/gerar_estilo_ref.py roteiro.json saida/`. O resultado sai em `saida/final.mp4`, já com o som e os efeitos sonoros.

**Ritmo da referência, para copiar:**
- **BRASA:** um efeito forte a cada 4–6 s, ou seja, faixas na abertura, pilha, gigante com silhueta e P&B, cartão preto e cartão vermelho. A legenda comum fica entre eles.
- **REVELAÇÃO:** quase tudo é legenda de uma palavra, com uma pilha de serifa a cada 6–8 s, 1 ou 2 clarões e um trecho em P&B âmbar de 6–8 s no meio.

**Cuidados:**
- O `gigante` precisa de uma palavra a cada 0,2 s ou mais. Se a fala for rápida demais, pule palavras: o texto gigante não precisa repetir a frase inteira.
- O recorte da pessoa só funciona quando o pregador está nítido e de frente. Em cena com muita gente, use `pilha`.
- Não use `zoom` no BRASA: o recorte da pessoa precisa da imagem parada no lugar.

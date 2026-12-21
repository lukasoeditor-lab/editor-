# Motor do estilo Lagoinha Mauá

> Data: 2026-12-21 · Tipo: ferramenta · Status: em teste

**Resumo:** gera um corte de pregação no estilo Lagoinha Mauá a partir de uma transcrição com tempos por palavra e de um `spec.json` escrito à mão. O estilo vem do estudo de Levak + Mac Anderson, com as cores da casa. A regra completa está em `03-referencias/analises/2026-12-21-estilo-lagoinha-maua-oficial.md`.

**Passos**, cada um rodando sobre a pasta do corte, que tem o `spec.json`:

1. `python3 base_lm.py <pasta>`
   - corta as pausas (fica ~0,25 s de respiro);
   - troca de plano a cada frase (zoom de 1,0× para 1,13×, alternando) e faz um push-in de 5% dentro de cada plano;
   - aplica a grade teal × laranja;
   - deixa a imagem em P&B a partir da frase-tese.
   - Saída: `base.mp4`, `voz_raw.wav`, `mapa.json`.
2. `python3 overlay_lm.py <pasta>`
   - HTML desenhado quadro a quadro com Playwright;
   - legenda branca minúscula Inter 800 entrando palavra a palavra;
   - serifada itálica Playfair gigante;
   - impacto em Anton laranja #FF4D00 com overshoot;
   - tela preta com uma palavra;
   - frase-tese laranja empilhada à esquerda;
   - flash laranja;
   - assinatura "Lagoinha Mauá" em Aguafina Script, desenhando + @lagoinhamaua.
   - Saída: `video.mp4` e `eventos.json`.
3. `python3 som_lm.py <pasta>`
   - voz em −11,5 LUFS e trilha baixa;
   - impacto grave em cada palavra laranja e na tela preta;
   - whoosh em cada flash;
   - riser antes da tela preta.
   - Saída: `final.mp4`.

**Como escrever o `spec.json`** (exemplo em `04-projetos/2026-12-21-alexandre-teste-lagoinha-maua/spec.json`):

- **`trechos`:** os trechos da fonte que entram no corte.
- **`paginas`:** cada página é uma lista de linhas no formato `[[índices das palavras], estilo]`. Os estilos são:
  - `sm`: legenda branca;
  - `serif`: palavra-chave serifada itálica;
  - `imp`: impacto laranja;
  - `preta`: tela preta com a palavra;
  - `tese`: frase-tese laranja sobre P&B.
- **`flash` / `riser`:** marcam a página que ganha flash laranja ou riser.
- **`pb`:** o índice da palavra onde começa o P&B.
- **`fix`:** corrige o texto de uma palavra.

**Fontes:** ficam em `05-biblioteca/fontes/` (Inter-800, PlayfairDisplay-BoldItalic, AguafinaScript e Anton-Regular), todas do Google Fonts. A pasta FONTES da identidade não abriu para nós. A Aguafina foi a fonte indicada no doc do estilo, mas ainda falta confirmar se é a da logo.

# Estilo Lagoinha Mauá: estudo + corte-teste

> Data: 2026-12-21 · Tipo: sessão · Status: entregue para aprovação

**Resumo:** estudei as referências (Levak + Mac Anderson) e o prompt mestre do estilo Lagoinha Mauá, criei um motor novo (`scripts/video/lagoinha_maua/`) e entreguei um corte-teste com o Pr. Alexandre. Nesta sessão também refiz o corte 1 do Wilton com o trecho completo sobre honrar pai e mãe.

- **Referências salvas** em `03-referencias/analises/2026-12-21-*`: o doc oficial do estilo, a análise frame a frame e o prompt mestre.
- **Fontes novas** em `05-biblioteca/fontes/`: Inter-800, PlayfairDisplay-BoldItalic e AguafinaScript.
- **Aprendizado:**
  - no Playwright, `document.fonts.ready` resolve antes de a fonte carregar quando nada visível usa a fonte. Para medir texto, chame `document.fonts.load` antes;
  - para medir a largura real de uma linha, use o `getBoundingClientRect` dos spans. O `scrollWidth` de um bloco absoluto sem largura não serve.

## v2 (mesmo dia)
A v1 foi reprovada: pouco dinâmica e diferente das referências. Na v2 entraram a legenda no layout do Levak, as serifadas com desfoque, o impacto vermelho, a palavra repetida atrás do pregador, as telas branca e preta, as transições do pacote de efeitos com som e um clique a cada página. Novo script: `scripts/video/lagoinha_maua/fx_lm.py`. Lição: no estilo cópia, comparar quadro a quadro com a referência antes de renderizar.

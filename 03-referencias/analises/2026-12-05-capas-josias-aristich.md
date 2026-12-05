# Capas de Reels do @josias_aristich

> Data: 2026-12-05 · Tipo: analise · Status: vigente

**Resumo:** 4 prints da aba Reels do perfil verificado @josias_aristich, enviados pelo Lukas como modelo de capa. Todas seguem a mesma fórmula: pregador recortado no alto, fundo azul-marinho, título curto em 2 linhas de letra condensada negrita itálica, linha 2 amarela e maior, traço curvo embaixo. As capas com mais visualização (818 mil, 674 mil, 254 mil) são as mais limpas.

Origem: prints do Instagram enviados pelo Lukas em 2026-12-05 (`1000727508` a `1000727511.png`).

## A fórmula

- **Pregador:** recortado, da cintura para cima, ocupando os 55% de cima; gesto forte (mão aberta, dedo apontando) ou expressão séria olhando para a câmera.
- **Fundo:** azul-marinho (#0B1A4A a #0E225C). Às vezes parede de pedra escura ou brilho laranja/dourado atrás da cabeça. Variações sazonais: fundo verde (time de futebol), folhas de outono (Thanksgiving).
- **Degradê:** marinho cobrindo a parte de baixo do corpo, onde entra o texto.
- **Título:** 2 linhas, CAIXA ALTA, sans muito condensada, extra negrita, inclinada (itálico de ~12°). Linha 1 branca e menor, como contexto ("DEUS SAIU E VOCÊ"). Linha 2 amarela (#FFD200) e maior, com a palavra de impacto ("NEM PERCEBEU", "TE ENTREGA", "MULTA", "INFERNO"). Sombra escura curta.
- **Detalhe:** traço curvo vermelho ou amarelo embaixo do título, grosso no meio e fino nas pontas.
- **Marca:** logo "JOSIAS ARISTICH MINISTRIES" + site, pequeno, centralizado embaixo do título.
- **Títulos que mais funcionam:** pergunta ou provocação curta ("VOCÊ SE IMPORTA?", "VAI MORRER ENGASGADO?", "GOSTOU DA QUEDA?") ou frase que vira o jogo ("SUA REAÇÃO TE ENTREGA").

## Como fazemos

`scripts/capa/capa_pregacao.py recorte.png "LINHA 1" "LINHA 2" "NOME" saida.png --fundo quadro.png`. O recorte vem do quadro ampliado com Real-ESRGAN e o fundo é tirado com `rembg` (`isnet-general-use`). Primeiro uso: Pr. Wilton, "DEUS TEVE A / ÚLTIMA PALAVRA".

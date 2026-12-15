# Capas de reels do @pastordanielsantana (estilo "espiral")

> Data: 2026-12-15 · Tipo: análise · Status: vigente

**Resumo:** três prints da grade do perfil @pastordanielsantana, enviados pelo Lukas como modelo de capa profissional. Em todas aparece o pregador nítido como foto, sobre um fundo em que a própria imagem dele gira em espiral colorida, com um título curto em caixa alta condensada à esquerda.

## O que se repete em todas

- **Foto:** quadro da pregação em close, do peito para cima, com o rosto no terço de cima e expressão forte (choro, grito, olhar firme). A imagem é nítida, com cara de foto e não de print de vídeo.
- **Fundo:** a mesma imagem do pregador, repetida e girada em espiral/zoom em volta da cabeça, como um rastro de movimento. Fica escuro nas bordas e mais claro no anel em volta da pessoa.
- **Cores:** variam por post. A maioria é azul-petróleo/ciano; também há laranja/cobre, vermelho e marrom quente. Muitas vezes há um toque da cor oposta (laranja dentro do azul).
- **Título:** 2 a 4 palavras em 3 linhas, em caixa alta, branco, numa fonte condensada alta (tipo Bebas Neue/Anton), alinhado à esquerda e na metade de baixo do quadrado 4:5 da grade. As frases são em primeira pessoa e emocionais: "EU NÃO AGUENTO MAIS", "PRECISO DE UMA RESPOSTA", "TEMPESTADES DIFÍCEIS DE SUPORTAR".
- **Sem logo e sem @** na capa. Na grade, os posts de versículo em fundo preto se alternam com as capas.

## Como reproduzimos

- Script: `scripts/video/capa/capa_espiral.py`. Ele faz:
  - quadro ampliado 4× (Real-ESRGAN), rosto refeito com GFPGAN 1.4 e recorte da pessoa com rembg;
  - espiral feita com transformação polar;
  - paleta `teal`, `laranja` ou `vermelho`;
  - título em Bebas Neue (`05-biblioteca/fontes/`).
- **Limite:** quando o vídeo é um plano aberto (rosto pequeno no quadro), o rosto ampliado fica mole. Nesses casos, o melhor é gerar a foto com IA a partir da foto de perfil e de um quadro do palco (mesma roupa e mesmo lugar).

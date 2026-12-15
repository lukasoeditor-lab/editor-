# Pr. Wilton Santos: "Quem não entrega o que custa"

> Data: 2026-12-15 · Tipo: projeto · Status: entregue

**Resumo:** corte de 53 s no Premium Pro Max, tirado da pregação "Quarta do Encontro - 18.11.26" (AD Mauá Vila Bocaina), João 12, a entrega de Maria. Saiu em duas versões (com e sem trilha embutida) e com capa 1080×1920.

## Insumos
- Pasta do Drive `169aVHlo1YKPhW8RK9VzkNZwvKqu_9L5B`: LEIA-ME, transcrição, corte principal (94 s, 01:17:57–01:19:31), corte alternativo (Jerusalém × Betânia, não editado), 4 apoios e a trilha "rescue piano".
- O corte enviado termina no meio de "revelação". Por isso puxei 110 s da pregação completa no Drive (`16xUNTHmSFYYeU6grbdP-uFQNAnGOOYzT`), com busca HTTP a partir de 4670 s. O corte começa 7,035 s depois desse ponto.

## Edição
- Fala de 48,75 s, em 13 trechos cortados no vale de energia da voz:
  - gancho com as pausas encurtadas: "Quem não entrega o que custa, nunca acessará o que tem valor";
  - saíram as repetições ("Eu vou repetir…", "Levanta a mãozinha…"), o "Agora entende" e o "Fala para o seu irmão… fala".
- Recorte 428×760 acompanhando o pregador (pose), ampliado para 1080×1920 com melhora leve.
- A partir de 46,4 s a câmera perde o foco. O último quadro nítido fica congelado com zoom lento (+6 %) até o fim.
- Legenda do Premium Pro Max (y 0,54). Palavras-chave em caixa alta condensada (c) e itálico nítido (i): CUSTA, VALOR, ENTREGA, ALTAR, EXAGERO, ADORAÇÃO, INTENSIDADE e REVELAÇÃO.
- EXAGERO aparece gigante atrás do pastor, com flash no "Por quê?" e esmaecimento para o preto em 5,93 s e 37,03 s.
- Apoios:
  - Maria unge os pés (IA, 6,0–10,6 s) em "o que custa… tem valor";
  - olhares de crítica de The Chosen (100,7–104,8 s, sem a legenda embutida) em "criticar a sua intensidade";
  - túmulo de Lázaro (IA, 4,0–7,4 s, ampliado 1,1× e cortado em cima para esconder o "@jesusemcadacena") em "e vai chamar você de exagerado".
- Marca d'água: PNG (foto + selo azul + PR. WILTON SANTOS + @PRWILTONSANTOS), 461×96, em x 270 e y 1500.
- Trilha "rescue piano" 13 dB abaixo da voz. A versão sem trilha usa um silêncio no lugar da música no `finish_cta_preto`.
- CTA em tela preta: COMENTE / EU ENTREGO / @prwiltonsantos (2,9 s).

## Capa
- Quadro em 72 s do trecho longo, ampliado 4× (Real-ESRGAN x4v3), recortado com rembg e com a cor corrigida (a luz do palco é amarelada).
- Texto: "— JOÃO 12 —", QUEM NÃO / *entrega* / O QUE / *custa* (dourado #F2D49B), "nunca acessará o que tem valor" e @pregue.oficial.

## v2 (pedido do cliente: volume, travada no final, marca d'água)

- **Volume:** alvo subiu de −12,5 para −10,5 LUFS (saiu −10,7, pico −1,3 dB). O `finish_cta_preto.py` agora aceita `"lufs"` no JSON.
- **Travada no final:** a câmera da igreja perde o foco nos últimos 4 s; a v1 congelava o último quadro nítido e parecia travar. Agora o final é a imagem de apoio do túmulo de Lázaro (Lázaro saindo para a luz) de 45,9 s até o fim, com a legenda "debaixo da sua REVELAÇÃO" por cima.
- **Respiro do "vai chamar você de exagerado":** trocado do túmulo para os olhares de crítica do próprio apoio da Maria (IA), para o túmulo não repetir.
- **Marca d'água:** centralizada (x 310) e logo abaixo da legenda (y 1335), em vez de lá embaixo.

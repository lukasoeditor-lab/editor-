# Pr. Eric Mello: "O gigante não é tão gigante"

> Data: 2026-12-15 · Tipo: projeto · Status: entregue

**Resumo:** corte de 90 s do Pr. Eric Mello (@pr.ericmello), editado no estilo simples (estilo 9, o mesmo do Diácono L. Felipe "Como está sendo você dentro da sua casa?"). Ficou com 82 s: legenda palavra por palavra, imagens de apoio, música viral e assinatura com a foto de perfil logo abaixo da legenda.

- Fonte: Drive `1iqe8EQh1rJ9npW9E_yHuGFTaMoUbzWL-` (1920×1080, um plano aberto só, com telão e QR code atrás).
- Recorte 9:16 (440×782) que acompanha o pregador com mediapipe pose, suavizado, mais uma melhora leve de imagem.
- Trechos mantidos: 0–0,98 s, 2,42–64,62 s e 65,85–88,62 s. As pausas longas da segunda parte foram encurtadas. O final cortado ("O que é mais…") ficou de fora; o vídeo termina em "geração dos dois teimosos".
- Correções da transcrição: "Calé" virou "Calebe"; "sócio existencial" virou "socioexistencial".
- Imagens de apoio (Mixkit): homem aflito (4701) no "negativismo", escalador na rocha (43321) no "obstáculo", raios de sol (4113) no "Deus poderoso", tempestade (9606) no "debaixo de grandes desafios", homem sozinho ao pôr do sol (35426) no "desistindo antes da hora", escalador no topo da rocha (43311) no fim.
- Música: deep-pain-power-and-voxeloH-beats (Drive), com a voz alta por cima.
- Assinatura: foto + "PR. ERIC MELLO" + "@pr.ericmello", sem selo de verificado (o perfil não tem).

## Capa (1080×1920)

- Foto: a foto de estúdio do perfil, ampliada 4× com Real-ESRGAN e recortada com rembg. Um quadro do vídeo ficou mole demais para parecer foto.
- Fundo quase preto com brilho azul suave e "GIGANTE" gigante e apagado atrás.
- Texto: "— NÚMEROS 13 —", **O GIGANTE** (Archivo), *não é tão* (Playfair itálico) e **GIGANTE** grande em azul-claro (Archivo Condensado), mais a frase "maior do que ele é a promessa de Deus sobre a sua vida" e o @pr.ericmello no rodapé.

## Capa no estilo espiral (referência @pastordanielsantana)

- A 1ª versão usou um quadro do vídeo. Como o plano é aberto, o rosto ficou mole.
- A versão final usa uma foto gerada por IA (ElevenLabs, Nano Banana Pro / gemini-3-pro-image, 9:16, cerca de 1.830 créditos), com a foto de perfil como referência de rosto. O prompt pede blazer preto, camiseta preta, relógio, microfone e palco escuro com telão.
- Para a IA ler a foto de perfil, ela foi enviada ao Drive (`ref_rosto_eric.jpg`) e compartilhada por link.
- Composição: `scripts/video/capa/capa_espiral.py gen1.png 0 "0,0,768,1376" "O GIGANTE|NÃO É TÃO|GIGANTE" ... --zoom 1.18 --rosto_y 0.27 --sem_gfpgan --arroba @pr.ericmello`.

### v3: rosto real colado (pedido do Lukas: "tem que ser igual a ele")

- A foto 100% IA ficou com o rosto parecido, mas artificial.
- Foi gerada uma 2ª foto (Nano Banana Pro, cerca de 1.830 créditos) com a mesma pose e o mesmo sorriso da foto de perfil, e a cabeça real da foto de perfil foi colada nela com `scripts/video/capa/troca_cabeca.py`:
  - alinhamento pelos olhos e pelo nariz;
  - recorte da cabeça com rembg;
  - cor casada em LAB;
  - transição suave no pescoço, sem a gola branca da foto original.
- O `capa_espiral.py` agora preenche buracos do recorte (o microfone sumia) e mantém pedaços separados da pessoa.

## Capa v4 (ElevenLabs editando a foto de perfil)
- Pedido: "recriar a imagem no ElevenLabs 100% igual a original".
- Em vez de gerar do zero, usei `creative_edit_image` (gemini-nano-banana-3, 305 créditos) EDITANDO a foto de perfil: rosto mantido, troca de fundo (palco escuro), camiseta preta, microfone, relógio, 9:16.
- O gpt-image-2.5 bateu no limite diário de imagens do plano grátis (erro 429).
- Testei colar a cabeça real por cima (troca_cabeca.py): ficou com cara de recorte (pele mais clara que a cena). A edição pura do ElevenLabs ficou mais natural e foi a entregue.
- Saídas: "Capa espiral ElevenLabs - O gigante nao e tao gigante.png" e "Foto ElevenLabs - Pr Eric Mello pregando.jpg".
- Lição: para capa com IA, EDITAR a foto real (não gerar do zero) mantém muito mais a identidade.

## v2 (correção)
- "Hipertrofiando" (início) estava cortado: o corte de pausa 0,98→2,42 s comia a palavra (o Whisper marcou o tempo errado). Agora o 1º trecho vai direto de 0 a 64,62 s e a palavra fica 1,05–2,5 s. Saída: "Pr Eric Mello - O gigante nao e tao gigante v2.mp4" (−12,5 LUFS, pico −1,0 dB).
- Lição: conferir no áudio o começo de cada trecho cortado; o Whisper erra o tempo da primeira palavra depois de pausa.

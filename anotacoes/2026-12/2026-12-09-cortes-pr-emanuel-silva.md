# Cortes do Pr. Emanuel Silva

> Data: 2026-12-09 · Tipo: anotação · Status: entregue

**Resumo:** 3 cortes verticais (versão simples com imagem de apoio + música) de duas pregações do Pr. Emanuel Silva (@8emanuel_silva), com marca d'água logo abaixo da legenda.

## O que foi feito
- Vídeo 1 ("Estrutura: sangue do Cordeiro"): corte 1 "Nenhum osso foi quebrado" (Oceans com voz) e corte 2 "Aqui tem o sangue de Jesus" (Purifícame).
- Vídeo 2 ("Abala Valinhos 2022"): corte 3 "Satanás é especialista em sepultar sonhos", com o fundo musical pentecostal do Pr. Yossef Akiva que o cliente pediu para cortes pentecostais.
- Legenda no centro (y 0,56) e marca d'água logo abaixo (handle_y 0,655), sem se tocarem.
- Imagens de apoio Mixkit (evitar 46626 tatuagem e 34209 oração muçulmana).

## Aprendizados
- O nome é **Emanuel, com U**. Conferir a grafia no @ antes de escrever o nome na marca d'água.
- Fundo de palco branco apaga a legenda branca: use a opção nova `grad` do gerar_r9 para escurecer a faixa atrás da legenda.
- Imagem com o assunto fora do centro (cruz à esquerda) precisa de recorte com x ajustado no quadro vertical.
- Plano aberto de palco: o rastreador pega gente pequena no fundo; classificar plano aberto/fechado e usar recorte fixo.
- O cliente pediu: em corte pentecostal, usar o fundo musical do Pr. Yossef Akiva.

## 14/12: Ministro Railson Oliveira, "O que você faz em silêncio"
- Vídeo de WhatsApp (480×848) com legenda queimada: recorte em quadrado no meio (crop 480×480 em y 95), ampliado para 1080 e colocado sobre **fundo preto** (pedido do Lukas; não usar fundo desfocado).
- Marca d'água em PNG pronta (`handle_img` no gerar_r9), logo abaixo da legenda.
- O áudio original tinha eco da caixa de som no fim (de 1:50 em diante). O modelo `UVR-DeEcho-DeReverb.pth` (audio-separator) sobre a voz já separada tirou o eco. Usar sempre que o cliente falar em "voz duplicada" ou "eco".
- Final em CTA igual à referência do cliente: foto desfocada, "SE ESSA PALAVRA TE TOCOU" (dourado, espaçado), "DEIXE UM" (branco), "AMÉM" (verde-água #6fd6cc), traço dourado e cápsula com avatar e @. Tem 7,5 s e entra por fusão de 0,4 s (exemplo_cta_deixe_um_amem.html, exemplo_final_cta_amem.sh).
- Música: piano "Rescue", da pasta fixa do Drive.

## 14/12: vídeo WA0077 (tirar nome e logo do banner)

- Pedido: tirar "100% Loucos por Jesus" e a logo do fundo e clarear. Solução: desfocar o fundo e manter o pregador nítido.
- O recorte por diferença de quadros falhou porque a câmera muda a exposição, e o banner voltava nítido. O que funcionou foi a máscara do rembg (u2net_human_seg) restrita à área perto do corpo detectado pelo mediapipe. Script: `scripts/video/corte_pregacao/exemplo_desfocar_fundo_menos_pessoa.py`.
- Clareado com `eq=brightness=0.05:gamma=1.18:saturation=1.08`.

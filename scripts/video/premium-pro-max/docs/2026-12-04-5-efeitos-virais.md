# 5 efeitos virais (reel de referência)

> Data: 2026-12-04 · Tipo: analise · Status: vigente

**Resumo:** reel horizontal de 14 s (1276×718, 25 fps) que mostra, em sequência, 6 efeitos de edição: título com rastro rosa, moldura-portal, máscara piscando, grade de flashes, pop-out e transição chicote. O que segura tudo é a pessoa recortada (máscara) passando na frente do texto e da moldura, mais um rosa choque único em todos os textos. O som é uma batida de trap com grave forte a cada ~0,34 s, e os cortes caem na batida.

Origem: vídeo enviado pelo Lukas em 2026-12-04 (baixado do Instagram via snapinsta). Arquivo da sessão: `8ccceb13-snapinsta-1796381206266.mp4`.

## Identidade visual que se repete

- **Cor:** um único rosa choque (aprox. `#FF2D8A`) em todos os títulos e no rastro. Branco puro como segunda cor.
- **Fonte:** grotesca larga, extra negrito, caixa alta, sem serifa.
- **HUD de câmera:** textos pequenos em rosa nos quatro cantos o vídeo inteiro ("SONY ZV-E1", "S-LOG3 / 4K", "COMMENT SFX", "25FPS"). Dá cara de "filmado de verdade".
- **Ritmo:** cada efeito dura de 1,5 a 3 s; troca de cena em cima do grave da batida.

## Segundo a segundo

| Tempo | Efeito | O que acontece | Como fazer |
|---|---|---|---|
| 0,0–2,2 | **Título com rastro rosa** | "5 VIRAL EFFECTS" branco no meio, com 4 a 6 cópias rosa empilhadas embaixo, cada uma mais transparente (rastro de movimento). A pessoa passa **na frente** do texto. Em 0,9 s a pessoa vira uma silhueta branca chapada por 1 quadro | Texto em camada; cópias deslocadas em Y com opacidade caindo; recorte da pessoa por cima do texto |
| 2,2–5,6 | **Moldura-portal** | Fundo branco; o vídeo aparece só dentro de um retângulo de cantos arredondados no meio. A pessoa recortada anda grande, por cima da moldura, como se saísse do portal. O texto "PORTAL FRAME" fica atrás dela | Fundo branco + vídeo com máscara de retângulo arredondado + recorte da pessoa por cima de tudo |
| 5,6–6,9 | **Máscara piscando** | A pessoa vira silhueta branca, depois rosa, depois volta ao normal, em 2 a 3 piscadas de 1 a 2 quadros. Objetos-chave (pote, tigela) ficam tingidos de rosa | Recorte da pessoa preenchido de branco/rosa alternando a cada 2 quadros; cor só no objeto |
| 6,9–8,5 | **Grade de flashes** | Retângulos brancos (1/4 a 1/6 da tela) acendem um por vez em posições diferentes; dentro deles já aparece a próxima cena. Uns 6 a 8 blocos em ~1 s | Grade invisível 3×3; a cada 2 a 3 quadros um bloco fica branco ou mostra a cena seguinte |
| 9,2–10,4 | **Pop-out** | O objeto (tigela) vem em direção à câmera e vira uma silhueta branca que tampa a tela, servindo de transição para o plano seguinte, onde a tigela continua | Recorte do objeto em branco crescendo até cobrir; corta para o próximo plano no pico |
| 10,4–11,7 | **Transição chicote (whip)** | Borrão de movimento fortíssimo na horizontal, com faixas rosa no borrão; entra o próximo plano já se mexendo | Desfoque direcional + deslocamento rápido de 2 a 4 quadros + faixa rosa por cima |
| 11,7–14,2 | **Fechamento** | Volta o plano do começo com "FOLLOW FOR MORE" no mesmo estilo do título (rastro rosa) | Repetir o título de abertura: fecha o ciclo |

## Som

- **Trilha:** trap/phonk com grave (808) que cai de tom a cada ~0,34 s e chimbal rápido. Os cortes de efeito caem no grave.
- **Efeitos:** ficam baixos, quase misturados na batida. Os picos aparecem em 0,9 s (silhueta branca), 2,0–2,3 s (entrada do portal), 5,7–6,2 s (bips curtos da máscara piscando), 7,1–8,2 s (estalinhos dos blocos), 9,7 s (pop-out) e 10,4–11,5 s (whoosh do chicote).
- **Kit equivalente que montamos** (sons nossos, sintetizados, em `05-biblioteca/som/sfx`):

| Efeito | Sons | Arquivo de amostra |
|---|---|---|
| Título entrando | whoosh-grande-1 + impacto-1 (0,35 s depois) | `outputs/kit-efeitos/1 - Titulo entrando.mp3` |
| Silhueta branca (flash) | obturador-1 + brilho-1 | `2 - Silhueta branca (flash).mp3` |
| Máscara piscando | glitch-1, glitch-2, glitch-1 a cada 0,12 s | `3 - Mascara piscando.mp3` |
| Grade de flashes | clique 1-2-1-3-1 a cada 0,08 s (um por bloco) | `4 - Grade de flashes.mp3` |
| Pop-out | whoosh-1 + pop-1 | `5 - Pop-out.mp3` |
| Whip | whoosh-2 + whoosh-3 (0,12 s depois) | `6 - Whip (chicote).mp3` |

Também valem os shutters que o Lukas aprovou em 2026-12-03 (rajada, mecânico, celular, câmera profissional, clique de mouse), em `/tmp/work/em/sons/` na sessão.

## O que copiar nos cortes de pregação

1. **Rastro rosa no título/cartão:** trocar o rosa pela cor do cliente e usar no cartão de frase-chave.
2. **Pessoa na frente do texto:** recortar o pregador (`npx hyperframes remove-background`) e pôr a frase grande **atrás** dele. É o efeito que mais "eleva" e combina com palco.
3. **Silhueta branca de 1 quadro** como transição entre trechos, com obturador + brilho.
4. **Grade de flashes** para entrar na imagem de apoio (b-roll), com cliques.
5. **Whip** entre dois trechos do pregador, com whoosh duplo.
6. **Cuidado:** nada de HUD de câmera nem rosa nos cortes de igreja sem pedido; manter legenda fixa de 80 px (regra do estilo 9) e a tela sem tremer.

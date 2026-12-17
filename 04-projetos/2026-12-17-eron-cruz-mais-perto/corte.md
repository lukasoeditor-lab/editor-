# Pr. Eron Cruz: "Quanto mais perto de Deus, mais pecador"

> Data: 2026-12-17 · Tipo: projeto · Status: entregue

**Resumo:** trecho 25:35–26:52 de "Tem Brasa Viva do Altar!" (Isaías 6), pasta do Drive 17N0oHSEDW89yPwf6vBxqwVLSYShDDXXB. Feito no estilo do último corte do Eron, como o Lukas pediu ("No estilo do último corte!"), com partes do prompt Daniel Santana. 1 min 12 s.

- **Estilo do último corte:** legenda r9, marca PR. ERON CRUZ verificada, aviso de seguir com plim no meio e CTA em tela preta com texto branco.
- **Do prompt:**
  - abre direto em "Sabe o que eu aprendo aqui";
  - rosto acompanhado no gancho, com zoom gradual;
  - zoom pontual em "pecador", "orgulhoso" e nos "ai de mim";
  - 3 mergulhos no preto (tese → contraste → Isaías → clímax).
- **Recorte:** o crop fica entre x 330 e x 1715, o que deixa o QR code (embaixo à esquerda) e o logo "10 ANOS" (em cima à direita) fora do quadro.
- **Voz abafada + P&B:**
  - "Quanto mais perto de Deus você fica… você é pecador";
  - "Quando a glória desceu… disse: ai de mim!";
  - o último "Ai de mim!" fica limpo.
- **Apoios:**
  - apoio-04 (fariseu) em "quanto mais longe de Deus… mais orgulhoso ele fica" (24,2–28,2 s);
  - apoio-02 (Pedro de joelhos, em P&B) no clímax "Quando a glória desceu… ai de mim!" (60,2–65,7 s).
- **Pausas cortadas:** 4 s depois do primeiro "Ai de mim" e 4 s antes do último.
- **Legenda conforme o áudio:** "o quanto que você é pecador"; "mostrar a você"; "Mais ele se acha o tal. É ou não é?".
- **Trilha:** trilha-dont-give-up-instrumental da pasta, cerca de 14 dB abaixo da voz.
- **Áudio final:** −11,0 LUFS, pico −0,9 dB.
- **CTA:** "Quanto mais perto de Deus, mais você vê quem você é / AMÉM? / Ouça mais uma vez essa palavra!".
- **Capa:** a da pasta, sem alteração.

## v2 natural (pedido do Lukas, com a referência `03-referencias/analises/2026-12-17-ref-natural-alexandre-poco.md`)
- **Pausas:** só as acima de 1,1 s são cortadas, com 0,42 s de folga, para manter a respiração. As de 4 s viraram 0,8 s.
- **Zoom:** saíram todos os punch-ins bruscos. Agora há uma aproximação lenta no gancho (0–7 s), um retorno lento até 12 s e uma aproximação lenta no fecho.
- **Mergulhos no preto:** lentos, ±0,9 s (24,75 s, 35,3 s e 54,85 s), com a voz continuando.
- **Apoios:** entram e saem com fusão de 1 s.
- **Final:** ele termina o "Ai de mim!" (69,7 s), a imagem segura cerca de 1 s e escurece devagar (`fecha` 2,2 s) até 72,8 s. Depois entra o CTA com "AMÉM?" menor (150 px).
- **Áudio:** −11,0 LUFS, pico −1,0 dB. Duração 1 min 17 s.

## v3 (2026-12-17)

- **Final:** a gravação enviada corta o 2º "Ai de mim" no meio (a fonte acaba em 77,7 s). Por isso o vídeo termina no 1º "ai de mim!" inteiro. Depois a imagem segue viva por cerca de 2,9 s e escurece devagar (`fecha` 2,6). Não há mais quadro congelado.
- **Transições da referência** (`03-referencias/analises/2026-12-17-ref-transicoes-luz-notificacao.md`): três vazamentos de luz quente (Mixkit 47259, recolorido para laranja) com mistura em modo *screen* em RGB e whoosh-grande-2 a −11 dB.
  - 2,0 s: entrada no P&B.
  - 35,2 s: troca de bloco.
  - 62,8 s: entrada no apoio.
  - O mergulho no preto do meio saiu; ficaram os de 24,75 e 54,85.
- **Notificação** estilo iPhone, descendo do topo em 37,3 s: foto, selo do Instagram, "Pr. Eron Cruz / Aproveita pra me seguir!" e "agora". Som de plim.
- **CTA:** preto, "Se essa palavra te alcançou hoje," / COMENTE / "EIS-ME AQUI" (Isaías 6:8, a resposta depois do "ai de mim").
- **Áudio:** −11,0 LUFS, pico −1,0 dB, 75,6 s.

## Refeito com os efeitos da pasta do Lukas (2026-12-17)

- **Pedido:** as transições não pareciam com a referência e faltava efeito sonoro. O Lukas mandou três pastas do Drive (pacote "ESSENTIAL CUT PRO"): Film Burn SFX, PunchRole e FilmBurns 8mm.
- **Usado, cada efeito com o som original dele:**
  - "GUF FilmBurn SFX (01)" (`burn01.mp4`), em modo *screen*, em 16,15 s e 34,95 s.
  - "PunchRole (2)" (`pr2.mov`), queima com buraco que revela a cena, em 2,12 s (entrada no P&B) e 63,0 s (entrada no apoio).
  - `riser-metalic.mp3` a −12 dB, subindo de 53,2 s até "Aí Deus disse".
- **Cor:** misture os efeitos em RGB (`format=gbrp`), use `tpad` antes da conversão e `overlay=...:format=gbrp`. Do contrário a imagem fica magenta.
- **Nome do arquivo:** só pregador e tema, sem v2/v3/"corrigido" (regra nova do Lukas).
- **Resultado:** −11,0 LUFS, pico −1,1 dB, 75,6 s.

- **Notificação atrás do pregador** (como na referência): `notif_atras.py` recorta a pessoa em cada quadro (selfie_multiclass) e tira esse recorte do alfa da notificação. O resultado sai em `ov/notif_atras.mov` (qtrle), sobreposto em 37,02 s.

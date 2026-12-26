# Pr. Wilton Santos: testemunho da Emanuelly ("Enquanto eu te uso")

> Data: 2026-12-26 · Tipo: projeto · Status: entregue (final 1080p)

**Resumo:** nova versão do corte 4 ("filha no hospital no Chile"). Entraram as fotos da Emanuelly em cards que crescem, a frase final completa, a grafia "Emanuelly" e a trilha Goodness of God, com ducking. Por enquanto só existem a prévia 720p e a capa; o 1080p sai depois da aprovação do Lukas.

## Material
- **Pasta do pedido:** Drive `1H3V_KSTEYPRPcCJgB5S0OGhXK4N0OZEr` (BRIEF, vídeo base 02 e fotos 03 a 12).
- **Vídeo base 02:** é o corte já editado em 20/12, com legenda "Emanuelle" queimada no vídeo. Por isso refiz a partir do corte limpo `corte-4-filha-hospital-chile.mp4` (Drive `1_YE8V-vLpAEmcfb9oRrDIR0uKILN8APx`).
- **Pipeline:** w8 do Wilton (`/tmp/work/w8/em4`, temporário), rodado com `run_em.sh` e `scr_em/`.

## Mudanças em relação ao corte de 20/12
- **Grafia:** "Emanuelly" nas 4 citações (`fix` 2, 107, 186 e 238).
- **Fim:** o corte vai até 85,0 s. Antes parava em "chorar."; agora entra "Meu Deus! Deus cuidou da Emanuelly, graças a Deus."
- **Apoios:**
  - a3 de 55,3 a 59,5 s ("graças a Deus, a oração teve resposta");
  - a2 de 77,1 a 81,9 s ("Enquanto eu te uso…").
  - O a1 saiu do trecho da alta para dar lugar à montagem das fotos.
- **Riser:** removido (`riser`).

## Fotos (`cards.py`)
- **Visual:** card com moldura branca, cantos arredondados e sombra, à direita do rosto do pastor e acima da legenda. Cada foto entra pequena e cresce.
- **A, em 0,15 s ("A Emanuelly nasceu…"):** foto 11, recém-nascida no hospital, por 3,75 s. A borda de baixo foi cortada para tirar "Hemanuelly" e "1 comentário".
- **B, em 64,63 s ("a Emanuelly teve alta"):** montagem 05 → 06 → 03 → 04 → 08 → 12 → 09 → 10, cerca de 0,55 s por foto, 5,1 s no total.
  - A foto 12 tem a vela "8" no bolo.
  - As fotos 09 e 10 são dos 10 anos, quase iguais.
- **C, em 82,37 s ("Deus cuidou da Emanuelly"):** foto 10 por 2,0 s.

## Som (`compor_w7_em.py`)
- **Voz:** −16,1 LUFS.
- **Trilha:** `goodness-of-god-piano-instrumental-kaleb-brasee.mp3` (Fundos, `1AZwVqoIM0m6jADvaGCUzSecpsQ3dKpzO`), com sidechain na voz.
  - Sob a voz: −36,9 LUFS, 20,8 dB abaixo.
  - Nas pausas: −29,1 LUFS.
- **Efeitos:** baixados 6 dB.
- **Mix:** sem limitador. O mix antigo, com a voz a −10 e o limitador a −1,5 dB, embolava a frase final.
- **Master:** +2,1 dB e limitador com oversampling 4×. Na prévia ficou em −14,0 LUFS, true peak −1,6 dBTP.

## Capa (`capa.py`)
- Quadro de 56,5 s, com o card da foto 11 no canto superior direito.
- Texto: "MEU PEQUENO milagre" (frase dele) + "O TESTEMUNHO DA EMANUELLY" + @prwiltonsantos.

## Final 1080p (aprovado pelo Lukas em 26/12)
- **Arquivo:** `entregas/Pr Wilton - Testemunho Emanuelly - FINAL 1080p.mp4`
  - 69.634.510 bytes (69,6 MB);
  - 1080×1920, 30 fps, 1min26;
  - H.264 yuv420p, faststart.
- **Vídeo:** o mesmo master com os cards que deu origem à prévia (`comcards1080.mp4`), em duas passadas a 6.000 kbps (máximo de 8.000k).
- **Áudio:** o da prévia copiado sem recodificar (MD5 igual). −14,0 LUFS, true peak −1,6 dBTP.
- **Capa:** a PNG aprovada, embutida como capa (attached_pic).

# Pr. Wilton: "Diga ao fraco: eu sou forte" (dois vídeos juntos)

> Data: 2026-12-14 · Tipo: projeto · Status: entregue

**Resumo:** vídeo de 1 min 35 s no estilo 9 com imagens de apoio, juntando dois vídeos de celular na ordem enviada: primeiro o WA0058 (30 s), depois o WA0059 (68 s). Usa a marca d'água verificada (PR. WILTON SANTOS, @prwiltonsantos).

- **Fala:** "O inferno tem se levantado para paralisar a igreja… revestidos de toda a armadura de Deus… Isaías 40:29, Deus dá força ao cansado… Diga ao fraco: eu sou forte… mas eu vou continuar buscando em Deus."
- **Áudio:** gritado, com a igreja respondendo. A voz passou por separação (Voc_FT) e por tirar eco (DeEcho-DeReverb). A transcrição com VAD só devolveu "Obrigado": transcreva sem VAD e confira por trechos curtos.
- **Sem legenda:** cerca de 1 s antes de "Diga ao fraco" e cerca de 9 s em "Eu vou buscar … na água / no fogo" (a transcrição insiste em "maldade"). Esperando o Lukas dizer a frase certa.
- **Imagens de apoio:** tempestade (9624), armadura inteira sobre fundo desfocado (17087), Bíblia aberta (49238), nascer do sol (26532), fogo (52304) e Jesus de braços abertos (18057).
- **Música:** "You Say" lenta (pasta do Drive), 10 dB abaixo da voz.
- Scripts: `build_wt.py` (junta, limpa a voz e monta a legenda curada) e `roteiro_wt.py`.

## v2 (14/12): pedido do pastor
Fundo trocado por um instrumental lento ("One More Light" lenta, da pasta do Drive; o mashup com "Self Control" não estava lá) e voz mais alta: `mixar_voz_alta.py ... -10.0 -24.5` (voz em −10 LUFS, fundo 14,5 dB abaixo). Final em −9,9 LUFS, pico −1,0 dB.

# Pr. Danilo Santana: Feliz Natal, ceia (Natal com Jesus)

> Data: 2026-12-26 · Tipo: projeto · Status: entregue (final 1080p)

**Resumo:** vídeo de 35,6 s em que o Pr. Danilo agradece pela noite do projeto Natal com Jesus (20/12). Saiu no estilo simples dele: quadro inteiro vertical, legenda r9, marca d'água com foto, 2 apoios da ceia e trilha Rescue com ducking. A prévia 720p e a capa estão em `entregas/`; o 1080p fica para depois da aprovação.

## Material
- Pasta do Drive `1eC_H2REv7_mCQi3bw4UVNYDhanW8EuSE`: `bruto-pastor-danilo-natal.mp4` e duas imagens 9:16 da ceia.
- **Cuidado:** o bruto aparece como 1024×576, mas tem rotação de −90°, então é **vertical, 576×1024**. Usei o quadro inteiro (`esc0` 1.0), sem rastreio apertado, como nos vídeos anteriores do Danilo.

## Corte
- **Duração:** o vídeo inteiro (0 a 35,6 s), mais o cartão final, 39,0 s no total.
- **Pausas:** nenhuma pausa da fala passa de 1,2 s, então nada foi cortado (`pausa_min` 99).
- **Plateia no fim:** de 26 a 35,6 s a câmera mostra a igreja gritando e aplaudindo.
  - O áudio é o original inteiro, não a voz separada (a separação jogava a plateia na trilha instrumental).
  - A plateia grita "Natal com Jesus!" (fix 45 a 47). A transcrição oscila entre "Natal! … Jesus!" e outras leituras; o Lukas precisa confirmar de ouvido.
- **Apoios (Ken Burns, tom quente):**
  - `b1` mesa aberta, de 4,77 a 9,49 s ("foi uma noite incrível, foi uma noite especial");
  - `b2` mãos compartilhando, de 15,89 a 20,39 s ("todos os patrocinadores. Eu quero agradecer a Deus por você.").
- **Cartão final:** "Natal com Jesus / FELIZ NATAL! / Eu quero agradecer a Deus por você."

## Som (`compor_w7_v3.py`)
- **Voz:** −16,1 LUFS.
- **Trilha:** `rescue-piano-cover-tonklavierstudio.mp3` (Fundos, `1dqxkj8sFBglRDXUs_y25c19BURCtzRnJ`), com sidechain.
  - Sob a fala: −36,3 LUFS, 20,2 dB abaixo.
  - Sob a plateia: −22,5 LUFS.
- **Mix:** sem limitador.
- **Master:** limitador com oversampling 4×. Na prévia ficou em −14,0 LUFS, true peak −1,6 dBTP.

## Final 1080p (aprovado, 26/12)
- O Lukas pediu para tirar os 2 apoios da ceia. O `cfg.json` agora tem `br: []`; a versão da prévia ficou em `cfg_previa_com_apoios.json`.
- O resto não mudou. O áudio é o da prévia, copiado bit a bit (MD5 igual): −14,0 LUFS e −1,6 dBTP.
- Arquivo: `entregas/Pastor Danilo Santana - Feliz Natal Ceia - FINAL 1080p.mp4`, 1080×1920, 30 fps, 39,0 s, 44.010.847 bytes.

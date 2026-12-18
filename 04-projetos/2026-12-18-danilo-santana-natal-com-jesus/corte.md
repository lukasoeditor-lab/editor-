# Pr. Danilo Santana: Natal com Jesus

> Data: 2026-12-18 · Tipo: projeto · Status: entregue

**Resumo:** vídeo da ação social "Natal com Jesus" (AD Jardim Esperança, 100 cestas), editado no estilo simples. Tem vertical que acompanha o pastor, legenda r9, marca d'água com foto e piano de fundo baixo. Entrega: `outputs/Pr Danilo Santana - Natal com Jesus.mp4` (57,7 s, −10,7 LUFS).

- Perfil: @danilo.santana.1min.de.gloria, sem selo de verificado. A foto foi recortada do print do perfil que o Lukas mandou.
- A fonte é de WhatsApp: vertical de 576x1024, mas com marca de rotação, então parecia deitada. Usei o quadro inteiro, sem zoom nem rastreio, para mostrar as cestas (pedido do Lukas).
- Legenda conferida no áudio: "não é Dolly não, hein? É Coca.", "Panetone, chocotone".
- **Lição:** ao copiar scripts de outro projeto, o handle fixo (nome e @) veio junto e o primeiro render saiu com o nome errado. A marca agora vem da chave `handle` no cfg. Confira o nome na marca d'água antes de entregar.
- **Lição:** confira as dimensões reais do vídeo depois da rotação (o `cv2`/`cfr` dá 576x1024). Vídeo de ação social mostra a cena inteira, sem rastreio. O `gerar_r9` copia o base.mp4 para `proj/assets`: depois de trocar a base, gere o proj de novo.

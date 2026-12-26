# Sessão: Pr. Danilo, Feliz Natal ceia (prévia)

> Data: 2026-12-26 · Tipo: anotação · Status: aguardando aprovação

**Resumo:** fiz a prévia 720p e a capa do vídeo de agradecimento de Natal do Pr. Danilo, com 2 apoios da ceia, a trilha Rescue e o fim da plateia inteiro.

## Aprendi
- **Vídeo de celular do Danilo vem com rotação.** O ffprobe mostra 1024×576 com `rotation=-90`, então é vertical. Olhe o `display_matrix` antes de decidir o recorte. Errei no primeiro render (zoom apertado, testa cortada) e só percebi pelo `face.npy`.
- **Quando o fim é a reação da plateia,** use o áudio original como voz. A separação manda a plateia para a trilha instrumental e ela some.
- Final 1080p sem os apoios, a pedido do Lukas: 44.010.847 bytes, com o áudio da prévia copiado.

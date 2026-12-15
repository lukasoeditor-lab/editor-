# Capa vertical (1080×1920)
1. `busca.py`: varre a pregação no vídeo ORIGINAL e acha quadros com rosto grande, de frente, braço perto do corpo e nítido (prefira a câmera fechada).
2. Recorte 9:16 no original (ex.: 540×960), sem passar pelo corte vertical.
3. `upscale.py` (Real-ESRGAN general x4v3): aumenta 4×, depois reduz para 1080×1920 → foto bem nítida.
4. `capa-exemplo.html`: foto + frase-tema (linha pequena + "VOCÊ ESTÁ" + palavra-chave gigante vermelha + itálico) + @ no pé. Screenshot com Playwright.
Lukas não gosta: pregador apontando para fora do quadro, foto borrada.

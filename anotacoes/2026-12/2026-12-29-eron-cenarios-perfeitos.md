# Sessão: Eron "Cenários perfeitos" e Wilton cortes 3 e 4

> Data: 2026-12-29 · Tipo: anotação · Status: prévias entregues, aguardando aprovação

**Resumo:** entreguei as prévias 720p e as capas dos cortes 3 e 4 do Pr. Wilton e do corte "Deus não depende de cenários perfeitos" do Pr. Eron. O Lukas trocou os apoios do Eron, de PNG para MP4 em movimento, no meio do trabalho.

## O que aprendi

- Os PNGs com Ken Burns ficaram de lado: o Lukas quer clipes de vídeo em movimento. Clipe de IA que deforma (a mão estendida do 02) vem cortado na duração certa e não pode ser esticado.
- Para cobrir uma emenda com apoios seguidos, junte os clipes num MP4 só, com fusão curta. Dois apoios separados deixam o pregador aparecer entre eles.
- Os efeitos `pr2` (rosa) e `burn01` (clarão branco) não combinam com a regra "sem flash branco forte". Deixe `fx` vazio.
- No er3, quem aplica o `fix` das legendas é o `base_w8.py`, no `c/ws.json`. Para corrigir uma palavra depois da base, mexa no `ws.json` e rode do `rot` em diante.
- Contêiner novo: os modelos da capa (ESRGAN, face_landmarker, rembg/u2net) precisam ser baixados de novo. As fontes estão em `scripts/video/capa/capa_espiral.py`.

# Jonathan (Jota) - O coração dele estava a 24%

> Data: 2026-12-23 · Tipo: projeto · Status: prévia entregue

**Resumo:** corte do testemunho do Jonathan (Jota) no Podcast MEDCN #22, no estilo do Pastor Eron (pipeline er3, variante `scr_jt`). Prévia entregue em CORTES-EDITADOS (`1NrIUDxcvlnOhdkRw_Q7y_vTSr-uvHgx4`) para conferência da Muse e aprovação do Lukas.

## Fonte

- Pacote `1EnXmuYd71yKHE8d7aB1lT44MhrWqX39X`. Tarefa na fila: `1fTltf6-xnG5jOW3jB56CG2eM4y-cclla`.
- Vídeo principal: `corte-jonathan-testemunho-9x16.mp4`, 175 s. O arquivo termina no meio da palavra "situação".

## Decisões

- **Gancho:** os primeiros 2,07 s são a frase "O seu coração tava funcionando 24% só", copiada do próprio áudio (22,78–24,85 s) e colocada antes do vídeo (`dl/src.mp4` = gancho + original).
- **Cortes** (`corta`):
  - "Eu lutei ali";
  - a repetição "Imagina... 24%";
  - a repetição "Falou assim pra mim. Em seis meses?...".
- **Fim:** "Foi Jesus que te curou." (172,45 s).
- **Apoios** (máximo 4, cada um ~4 s):
  - velas em "só transplante";
  - igrejas orando em "pulmões 100%";
  - esposa louvando em "põe um playback";
  - mãos na luz em "eu estou enxergando".
- **Marca d'água:** "JONATHAN (JOTA) · Podcast MEDCN", com a foto dele tirada do vídeo. O pacote não traz o @ dele, então não há notificação de seguir (`sem_notif`).
- **Capa:** a do pacote, que usa a foto real dele.

## Correção técnica

O `base_w8.py` dava 0,45 s de margem em volta de cada fala, e essa margem passava por cima dos trechos marcados em `corta`. Resultado: pedaços como "Imagina," e "Falou assim pra" ficavam no áudio. Agora `_menos()` recorta os segmentos exatamente nos limites de `corta`. Scripts em `scripts/video/corte_pregacao/er3_jonathan/`.

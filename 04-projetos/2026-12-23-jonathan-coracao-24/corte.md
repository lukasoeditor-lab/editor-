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

## v2 (final do vídeo completo)

- Pedido do Lukas: o vídeo agora termina na frase inteira. Depois de "Foi Jesus que te curou." entra o trecho 470,1–476,6 s do `testemunho-completo-16x9.mp4`: "Naquele momento, eu entendi porque Deus permitiu que eu passasse por toda aquela situação, pra que aquele senhor fosse curado." O logo foi coberto com delogo e o quadro recortado na vertical em cima do Jonathan.
- O @ veio do print do perfil: `@sergioalbuquerqueejonathan` (dupla gospel Sérgio Albuquerque e Jonathan). A foto de perfil vai na marca d'água e na notificação de seguir, que voltou nesta versão.
- O render falhou por falta de disco (0,8 GB livres). Apaguei os arquivos intermediários de cortes já entregues (render, base e cfr) e liberei 12 GB.
- Saída: `outputs/Jonathan (Jota) - O coracao dele estava a 24 v2.mp4`, 2 min 44 s, −10,8 LUFS. Config da v2 em `cfg-v2.json`.

# Eron Cruz, Joio e Trigo: 3 cortes

> Data: 2026-12-20 · Tipo: sessão · Status: entregue

**Resumo:** editei os 3 cortes da pasta do Drive do Eron ("Joio e Trigo") no estilo do último corte dele. Os três foram entregues com a capa embutida. Os detalhes estão em `04-projetos/2026-12-20-eron-cruz-joio-e-trigo/corte.md`.

- **Pipeline:** `scripts/video/corte_pregacao/er3/` (cópia do al2), com duas novidades:
  - `xmax` limita o recorte e deixa o logo do canto de fora;
  - o rot faz cropdetect para tirar as barras pretas dos apoios.
- **Duração do cartão:** agora é configurável (`ct`). Usei 4,2 s, porque o cartão tem frase + replay.
- **Corte 3, pico de áudio:** passou de 0 dBFS (true peak). Corrigi com um limitador em 192 kHz depois da mixagem, e ficou em −1,5 dBFS.
- **Aviso ao Lukas sobre o corte 2:** a palavra "mente" não é dita no áudio.

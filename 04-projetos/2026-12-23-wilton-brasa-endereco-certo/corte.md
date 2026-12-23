# Pr Wilton Santos - A brasa tinha endereço certo

> Data: 2026-12-23 · Tipo: projeto · Status: prévia entregue

**Resumo:** 2º corte do Pr. Wilton Santos (live IEAD Luz e Vida, 22/12, trecho 1:50:43–1:52:53), no estilo do Pastor Eron (pipeline er3, variante `scr_wl`). Prévia entregue em CORTES-EDITADOS para conferência da Muse e aprovação do Lukas.

## Fonte

- Pacote: pasta do Drive `1yynAGKbGn3a2k7Lj6hlfdO1gkh_WOzTl` (tarefa na fila `1yjqUgL58-tTjPq3RUDYn9qzsTpAa5Vmr`).
- `corte-brasa-endereco-certo-9x16.mp4`: 130 s, 1080x1920, plano aberto do púlpito (o pregador aparece pequeno, com outros homens sentados atrás).
- Trilha: `trilha-rescue-piano-sem-voz.mp3` (Rescue piano). Áudio embutido pode dar claim.

## Decisões

- **Enquadramento:** zoom fechando no pregador (`chmin` 1150, `yrosto` 0.34 para dar espaço acima da cabeça). Novo `alvo: "alto"` no `base_w8.py`: pega a pessoa com a cabeça mais alta no quadro, que é o pregador em pé (o `esq` pegava os homens sentados).
- **Início:** 9,6 s, em "Mas um dos serafins teve um encontro para mim" (corta a repetição do começo).
- **Fim:** depois de "levanta a mão e adore aí" (121,35 s), mais 8,6 s de reação da igreja (`cauda`), sem legenda. O áudio depois disso é só louvor; o "É tempo de ser curado" do fim já é a igreja cantando e foi tirado da legenda.
- **Apoios** (cada um com 4 a 5 s visíveis):
  - apoio-03 (incensário/fumaça) em "os anjos adoravam, havia movimento";
  - apoio-ia-01 (serafim com tenaz) em "pegando a brasa viva que ele tirou do altar com uma espécie de tenaz";
  - apoio-ia-02 (brasa nos lábios) em "E ele com ela tocou a minha boca".
- **Lo-fi/P&B:** "a brasa tinha uma vida, tinha o endereço certo" e "É tempo de receber de Deus uma brasa viva".
- **Notificação de seguir:** em "Sabe o que Deus tem que fazer?", atrás do pregador.
- **Cartão final:** "A brasa tinha endereço certo." + "Amém? Ouça mais uma vez essa palavra!" + @prwiltonsantos.
- **Legenda:** a transcrição já veio com "serafins", "brasa" e "tenaz" certos. Pontuação ajustada em "Deus, uma brasa viva. Alguém pode celebrar?".

## Configuração

`cfg.json` nesta pasta. Rodar com `bash run_wl.sh wb` em `/tmp/work/er3` (o pacote vai em `wb/dl/`).

## Capa v2 (pedido do pastor)

A capa do pacote mostrava um rosto gerado por IA que não é o Wilton. A capa nova usa a foto real dele que o Lukas mandou: recorte com rembg (`birefnet-portrait`) sobre fundo escuro com brasas e brilho quente. Títulos em Anton com "tinha" em Instrument Serif itálico, e "ENDEREÇO CERTO!" em degradê dourado. Script em `capa.py`.

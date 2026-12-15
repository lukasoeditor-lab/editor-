# Estilo Premium Pro Max (Pregue)

> Data: 2026-12-15 · Tipo: método · Status: vigente

**Resumo:** o estilo mais completo da Pregue. Junta os estilos CINEMA, BRASA, REVELAÇÃO e DINÂMICO num gerador só. O kit completo, com o prompt, o gerador, as ferramentas, as fontes, os exemplos e os quadros de referência, está em [scripts/video/premium-pro-max/](../scripts/video/premium-pro-max/PROMPT-PREMIUM-PRO-MAX.md). Leia o `PROMPT-PREMIUM-PRO-MAX.md` e o `estilo-premium-pro-max/LEIA-ME.md` antes de editar.

## Regras do Lukas que valem neste estilo
- **Final:** tela preta com "COMENTE" pequeno, uma palavra-chave grande ("EU CREIO", "Só Deus", "Sou fiel") e o @ do pregador. **Não** usar "Se essa palavra te tocou, deixe um amém".
- **Marca d'água:** pequena, logo abaixo da legenda: `@pregador · @pregue.oficial`.
- **Nome do arquivo:** só o tema do corte, nunca o nome do estilo.
- **Cores do texto:** tiradas do ambiente do vídeo (palco azul dá azul e branco; luz quente dá dourado e creme).
- **Transições:** dip para preto em 1 a 3 viradas de ideia.
- **Imagens de apoio:** 1 a 3 por corte, só do que ele fala, nunca no momento mais forte.
- **Destaque:** nunca numa palavra fraca (que, de, a, o, tem, não…).
- **Variar o estilo entre cortes:** CINEMA, IMPACTO, ELEGANTE ou LISTA.
- **Exportação:** H.264 High, yuv420p, AAC 192k, +faststart.

## Ajustes para este ambiente
- Os scripts têm caminhos fixos em `/home/user/work/...`. Passe `HF_BIN=/tmp/work/hf.sh` e `SEG_MODEL=/tmp/work/models/selfie_multiclass.tflite`, e ajuste os outros caminhos à mão.
- Modelo de pose: `/tmp/work/pose.task`.
- O kit "leve" veio **sem** a pasta `sfx/`, sem `gerar_brasa.py` e `gerar_revelacao.py` e sem `estilo-cinema/kit` e `estilo-dinamico/kit`. Foram repostos assim:
  - `sfx/` é um link para `outputs/kit-pregue-4-versoes/sfx`;
  - `gerar_brasa.py` e `gerar_revelacao.py` são substitutos simples feitos com essa biblioteca (impacto, tom suave e whoosh);
  - os sons de clique, flash e glitch foram copiados da biblioteca e alinhados no pico esperado.
- Precisa do `pip install pyloudnorm`.
- As imagens de apoio ficam gravadas na base (`base_estilo.mp4`). Se trocar uma imagem, rode sem `REUSAR_BASE`.

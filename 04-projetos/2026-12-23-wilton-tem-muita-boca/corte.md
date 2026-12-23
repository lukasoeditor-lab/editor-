# Wilton Santos: Tem muita boca que não adora Deus

> Data: 2026-12-23 · Tipo: projeto · Status: prévia entregue, aguardando Muse e Lukas

**Resumo:** corte de 96 s do Pr. Wilton Santos (IEAD Luz e Vida, terno azul), feito no estilo Eron a partir do pacote da pasta do Drive 1LzuInEQ4KOv7AEly1OmO09P_Codldng_. A prévia está em CORTES-EDITADOS, na subpasta de mesmo nome da tarefa.

## Como foi feito

- **Pregador:** o LEIA-ME não dizia quem era. Confirmei pela foto de perfil e pelo projeto de 22/12: é o Wilton. Marca d'água @prwiltonsantos.
- **Fonte:** o mesclado do pacote trazia a transmissão pequena, com faixas pretas, de 0 a 71 s. Refiz esse trecho como recorte vertical de tela cheia a partir da fonte-1, sincronizada com offset de 6,64 s. O script é `scripts/video/corte_pregacao/er3_wilton/monta_transmissao_9x16.py`.
- **Rastreio:** para achar o pregador, a detecção roda no miolo da imagem ampliado (x 256–1024). Na imagem inteira ela pegava as pessoas sentadas.
- **Apoios IA:** anjo/brasa no gancho e em "eis que isto tocou os teus lábios"; igreja adorando em "não adora a Deus"; Isaías purificado em "sem purificação".
- **Lo-fi + P&B:** em "estádio de futebol" e no fecho.
- **Som:** trilha do pacote (piano ethereal) a −23 LUFS. Final em −10,8 LUFS.
- **Parâmetros:** estão todos em `cfg.json`.

## Correção do enquadramento (23/12)

O Lukas viu partes com o pregador fora do centro. A causa: o trecho da transmissão era seguido duas vezes. O segundo seguidor (base_w8, `alvo: esq`) pegava os homens sentados à esquerda.

- **Transmissão:** agora `fixo_ate: 71` deixa o quadro fixo até 71 s, porque o recorte da transmissão já vem centrado. Nessa montagem, o seguidor detecta a cada 2 quadros e suaviza com k = 8.
- **Celular:** o zoom abriu (chmin 1500, k 14), e o pregador aparece inteiro e centrado.

## v3: mesclado novo do pacote (23/12)

O mesclado antigo tinha ~7 s de desencontro entre o lábio e o áudio, e a parte do celular estava incompleta. O pacote trouxe `corte-mesclado-transmissao-celular-9x16-v3-final-maozinhas.mp4` (134,3 s, já sincronizado), e refiz o corte a partir dele.

- **Troca de câmera:** fica em 78,27 s. Uso `fixo_ate` = 78,27.
- **Início:** começa em "O anjo veio e tocou".
- **Final:** a fala termina em "reacender" (`fim` = 130,5). Depois disso, `cauda` = 3,7 mantém a reação inteira.
- **Índices das palavras:** os do v1 + 9.
- **Resultado:** 125 s, −10,7 LUFS. Configuração em `cfg-v3.json`.

**Regra do Lukas:** reação do público no fim (mãozinhas levantadas, choro, adoração) nunca se corta. Ela fica completa até o fim.

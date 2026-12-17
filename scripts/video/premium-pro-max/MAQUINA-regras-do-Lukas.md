# Máquina Pregue: edição automática de cortes de pregação

## Fluxo
0. Toda sessão da máquina começa com: `git fetch origin claude/new-session-gujv8b && git checkout claude/new-session-gujv8b && bash maquina/setup.sh`.
1. O Muse (IA do Instagram/WhatsApp) fala com o cliente. Ele coloca o pedido na pasta do Drive **"Pregue - Pedidos"** (id `12YZHKs2QKwraiSSIMQ138TE3xsUZNkl9`). Cada pedido é um arquivo de texto com:
   - o vídeo do cliente na própria pasta de pedidos (ou o link dele no Drive). Baixe com `bash maquina/baixar_drive.sh FILE_ID src.mp4`: a porta abre o link só durante o download;
   - o minuto do corte;
   - o estilo: simples (com ou sem imagens de apoio) ou Premium Pro Max;
   - a música;
   - o nome e o @ do pastor;
   - se quer capa.
2. A tarefa agendada abre uma sessão nova e roda `bash maquina/setup.sh`. Depois lê os pedidos novos, ou seja, os que ainda não têm um arquivo `FEITO - <nome>` na pasta de pedidos.
3. Edita cada corte e envia o MP4 pronto com `bash maquina/enviar_drive.sh arquivo.mp4` para **"Pregue - Videos Prontos"** (id `1yO1ksDEiggPCYSnLjF2XzEXRVYF_xxmV`). O script devolve o link.
   - O conector do Drive só aceita arquivos de até ~7 MB. Por isso o vídeo vai pelo script, e não pelo conector.
4. Cria na pasta de pedidos um texto `FEITO - <nome do pedido>` com o link do vídeo pronto. O Muse confere e manda para o cliente.

## Regras de edição (Lukas)
- Nunca cortar palavra. Nenhum pedaço de voz pode sobrar nos pontos de corte.
- A legenda fica em sincronia com a voz.
- Voz por volta de −12,5 LUFS, pico abaixo de 0,95. Use o `fin.sh` iterativo.
- O texto nunca sai da tela.
- O vídeo fica natural e o pregador sempre aparece no quadro.
- A marca d'água fica logo abaixo da legenda (gerar_r9 handle_y 0.69).
- A CTA é uma tela preta com "COMENTE EU CREIO".
- Músicas:
  - **Pasta oficial de fundos no Drive: "Fundos"** (id `1WWMd3wR5KWy8FP2O0POdC6yHwO0DADKK`). Use as músicas dela nos cortes de pregação: bem baixas, sem cobrir a voz, e variando entre os vídeos. Baixar com `bash maquina/baixar_drive.sh` ou pelo link `https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t`.
    - Na pasta: Oceans (piano e slowed), Deep Pain, Rescue (piano), Goodness of God (piano), You Say (slowed), One More Light (slowed), Stellar (slowed), Ethereal Piano, piano viral Shaalo, fundo-gideoes, fundo-gladiador e `piano-viral-nivelado.mp3` (a viral do vídeo do Pr. Danilo, já nivelada).
    - As versões "slowed" podem ter voz cantada: confira antes e use só os trechos sem canto.
  - "viral" = `musicas/musica_loop.wav`
  - "a outra viral" = `musicas/mus_deeppain_limpa.wav`
  - Rescue = `musicas/rescue_7s.wav`
  - Não usar a música de louvor.
- Formato 1080x1920, 30 fps.
- Nome do arquivo entregue: só o tema (ex.: "Jesus esta no seu barco.mp4"). Nunca escrever o estilo (Premium Pro Max, simples etc.) no nome: o cliente vê.

## Pipeline

### Áudio e transcrição
- Separar a voz: `python3 maquina/ferramentas/sepvoz.py in.wav sep.wav` (gera `sep_vocals.wav`).
- Transcrever: `python3 maquina/ferramentas/tr.py in.wav out.json` (faster-whisper).
- Ajustar o início das palavras que abrem frase pelo onset de energia (limiar p90 − 25 dB).

### Cortes
- Extrair o áudio inteiro e cortar os trechos no Python, com precisão de amostra e fades de 12 a 15 ms.
- O vídeo é extraído por trecho, com `-ss A-3 -i src -ss 3 -t d`, e depois os trechos são concatenados.
- Exemplos em `exemplos/simples` e `exemplos/premium`.

### Enquadramento vertical
- Pose com mediapipe a 6 fps → posição x de cada plano → crop.
- Use `trk.py` e depois `vert.py`.

### Montagem por estilo
- **Simples:** `roteiro.py` → `roteiro.json` → `kit-pregue-4-versoes/scripts/gerar_r9.py` → `hyperframes render` → `mixar_voz_alta.py` → `fin.sh`.
- **Premium Pro Max:** `cd kit-pregue-4-versoes/estilo-premium-pro-max && python3 gerar_premium.py roteiro.json out/`.

### Imagens de apoio
- Pixabay (variável `PIXABAY_KEY`): `https://pixabay.com/api/videos/?key=$PIXABAY_KEY&q=...`
- Unsplash (conector): fotos com zoompan.

### Capa
- Modelo em `exemplos/premium/capa.html` (fontes em `fontes_capa/`).
- Gere o PNG no Playwright em 1080x1920.

## Passo a passo de um pedido (o que a sessão automática faz)
1. Listar a pasta de pedidos (conector Google Drive, `parentId = '12YZHKs2QKwraiSSIMQ138TE3xsUZNkl9'`). Um pedido é um arquivo cujo título começa com `PEDIDO`. Pule os que já têm `FEITO - <título>` ou `ERRO - <título>`.
2. Ler o pedido (read_file_content) e baixar os vídeos citados (`baixar_drive.sh`).
3. Ver o vídeo: `ffprobe` (atenção: celular pode estar girado; o ffmpeg já gira, confira o tamanho decodificado), folha de quadros e transcrição completa (`ferramentas/tr.py`).
4. Escolher o trecho de 60 a 90 s (gancho, meio e fim), salvo se o pedido disser o minuto.
5. Cortar pela voz (exemplo: `exemplos/premium_barco/cortar.py`), sem cortar palavra.
6. Voz limpa, sem instrumentos: `sepvoz.py` duas vezes (na segunda, sobre o próprio vocals) e depois `noisereduce` (stationary=False, prop_decrease 0.85).
7. Legenda: transcrever a voz cortada, corrigir as palavras e ajustar o início pela energia (`exemplos/premium_barco/prep_legenda.py`).
8. Base vertical 1080x1920: se o vídeo já é vertical, só escalar (lanczos + unsharp). Se é horizontal, use `exemplos/simples/trk.py` e `vert.py`.
9. Imagens de apoio: os vídeos que o cliente mandou. Se não mandou, use o Pixabay e o Unsplash.
10. Montar no estilo pedido:
    - Premium Pro Max: exemplo `exemplos/premium_barco/roteiro.py`.
    - Simples: `exemplos/simples/roteiro.py`, gerar_r9 e mixar_voz_alta.
11. Conferir: LUFS em torno de −12,5, pico abaixo de −0,5 dBFS, folha de quadros (texto dentro da tela).
12. Enviar: `bash maquina/enviar_drive.sh final.mp4` e criar na pasta de pedidos o texto `FEITO - <título do pedido>` com o link e um resumo de 3 linhas.
    - Se algo falhar, crie `ERRO - <título>` com o motivo.

Música viral com voz: `musicas/viral_com_voz.wav`.

## Nome dos arquivos (2026-12-17)

- O nome do arquivo final é só "Pr Nome - Tema.mp4". Nunca use v2, v3, "simples", "corrigido" nem coisas assim.

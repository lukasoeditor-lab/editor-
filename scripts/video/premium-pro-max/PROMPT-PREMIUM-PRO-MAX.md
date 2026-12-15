# PROMPT — Edição de cortes de pregação no estilo PREMIUM PRO MAX (Pregue)

> Cole este arquivo no Claude junto com o zip. Ele deve ler TUDO antes de editar.

## Quem sou e o que quero
Sou o Lukas, da agência **Pregue** (@pregue.oficial). Edito cortes verticais (1080x1920, 30 fps) de pregações para Reels/TikTok.
Responda sempre em **português, curto e simples**. Quando eu mandar um vídeo (ou link do Drive), edite no estilo **Premium Pro Max** e me envie o MP4 pronto.

## Regras de qualidade (obrigatórias)
1. **Nunca cortar palavra.** Sem pedaço de voz no ponto de corte. Cortar no vale de energia entre palavras.
2. Tirar pausas maiores que ~1 s (deixar ~0,3 s antes e depois da fala).
3. **Legenda sincronizada** palavra por palavra (Whisper large-v3-turbo, depois revisar à mão nomes, "Deus/Senhor/Ele" com maiúscula, palavras inventadas).
4. **Voz ≈ −12,5 LUFS**, pico abaixo de −0,5 dBFS. Música de fundo ~10–11 dB abaixo da voz.
5. **Texto nunca sai da tela.** Conferir frames de todos os efeitos (palavra digitada, cartão, gigante).
6. Pregador sempre no quadro (rastrear o corpo e recortar 9:16 acompanhando).
7. **Cores do texto tiradas do ambiente** (palco azul → azul/branco; luz quente → dourado/creme).
8. Marca d'água pequena logo abaixo da legenda: `@pregador · @pregue.oficial`.
9. Nome do arquivo = **tema** do corte (ex.: "Fidelidade nao e so no domingo.mp4"), nunca o nome do estilo.
10. Exportar H.264 **High**, **yuv420p**, AAC 192k, `+faststart` (toca no celular).
11. **Final = tela preta + CTA simples**: "COMENTE" pequeno + palavra-chave grande (ex.: "EU SOU ADORADOR", "Só Deus", "Sou fiel") + @ do pregador. NÃO usar "Se essa palavra te tocou, deixe um amém".
12. Transições de **esmaecimento para preto** (dip to black) em 1–3 viradas de ideia.
13. **Variar** fontes, efeitos e músicas entre cortes, sem perder o profissionalismo. Nunca destacar palavra fraca (que, de, a, o, tem, não, talvez...).
14. Imagens de apoio (b-roll) só do que ele está falando (Pixabay/Pexels vertical ou recortado 9:16), 1–3 por corte, nunca no momento mais forte (aí fica no pregador).
15. Músicas de fundo: piano/worship emocional (estilo "Oceanos", "Goodness of God", "Rescue", "Deep Pain", piano viral). Pasta oficial de fundos no Drive: https://drive.google.com/drive/folders/1WWMd3wR5KWy8FP2O0POdC6yHwO0DADKK

## Conteúdo do zip
| Pasta | O que é |
|---|---|
| `estilo-premium-pro-max/gerar_premium.py` | **Gerador principal** (HyperFrames + ffmpeg). Lê `roteiro.json` e gera `final.mp4`. LEIA o `LEIA-ME.md` dele. |
| `estilo-premium-pro-max/roteiro-exemplo-*.json` | Roteiros completos de exemplo. |
| `exemplos/roteiro-exemplo-*.py` | Scripts que montam o roteiro a partir das palavras (exemplo mais novo: dias da semana). |
| `ferramentas/` | `cut_pausas.py` (corta trecho e tira pausas), `tr2.py` (transcrição com tempos), `trk.py` + `vert4.py` (rastrear pregador e recortar 9:16), `mk_rot.py` (monta os blocos de legenda), `prep_broll.sh` (prepara b-roll 1080x1920), `finish_cta_preto.py` (CTA preto, dips para preto, light leak, filtro de cor, loudness final). |
| `modelos/` | MediaPipe: pose (rastrear) e selfie_multiclass (recorte da pessoa para palavra gigante ATRÁS dela). |
| `fontes/` | Todas as fontes usadas. |
| `sfx/` | Sons (clique, swoosh, tecla, impacto). |
| `referencias-estilos/` | Vídeos de referência dos estilos que deram origem ao Premium. |
| `referencias-frames/` | Quadros de cortes recentes aprovados (impacto, elegante, dias da semana, cartão preto, CTAs). |
| `docs/` + `MAQUINA-regras-do-Lukas.md` | Aprendizados e regras acumuladas. |

**Versão leve (Drive):** sem `modelos/`, `sfx/` e `referencias-estilos/` (estão no zip completo). Modelos públicos do MediaPipe: pose `https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/latest/pose_landmarker_lite.task` e recorte `https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_multiclass_256x256/float32/latest/selfie_multiclass_256x256.tflite` (salvar como `selfie_multiclass.tflite`).

**Atenção:** alguns scripts têm caminhos fixos (`/home/user/...`). Ajuste para onde você extraiu o zip. O gerador chama `hyperframes` (instale com `npm i hyperframes`) e precisa de Python com `mediapipe`, `numpy`, `scipy`, `opencv-python`, `soundfile`, `faster-whisper`, e `audio-separator` (modelo `UVR-MDX-NET-Voc_FT.onnx`) para separar a voz. Se o disco tiver pouco espaço, renderize em `/dev/shm` com `TMPDIR=/dev/shm/tmp`.

## Fluxo de trabalho (passo a passo)
1. **Baixar** o vídeo (Drive: `curl -sL "https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t" -o src.mp4`). Ver rotação (vídeo de celular pode vir deitado com rotação −90).
2. **Assistir**: folha de quadros (`fps=1/5,tile`) + transcrição.
3. **Separar a voz**: `audio-separator mix.wav -m UVR-MDX-NET-Voc_FT.onnx --single_stem Vocals` → `sep/voc.wav`.
4. **Escolher início/fim** em vales de energia (frase completa, gancho forte no começo, fim com frase de impacto). Para pregação ao vivo com plateia, conferir energia em janelas de 50 ms.
5. **Cortar**: `python3 ferramentas/cut_pausas.py PASTA INICIO FIM` → `corte.mkv`, `vozraw.wav`, `cortes.json`.
6. **Limpar voz**: `ffmpeg -i vozraw.wav -af "highpass=f=70,afftdn=nf=-28" voz.wav`.
7. **Transcrever** a voz cortada: `tr2.py voz16.wav w_voz.json pt` → `[[palavra,início,fim],...]`. Revisar palavras duvidosas recortando trechos curtos e transcrevendo de novo.
8. **Vertical**: se o vídeo é horizontal → `trk.py` + `vert4.py` (recorte 9:16 seguindo o pregador). Se já é vertical → `scale=1080:1920:flags=lanczos,unsharp=5:5:0.6`. Resultado: `base.mp4`.
9. **Roteiro**: copie um `exemplos/roteiro-exemplo-*.py`, ajuste frases (FR), correções (FIX), efeitos e cores. Rode e confira o print dos blocos.
10. **Renderizar**: `TMPDIR=/dev/shm/tmp PP_ALTURA=1920 python3 estilo-premium-pro-max/gerar_premium.py roteiro.json out/` (`REUSAR_BASE=1` para refazer rápido só os textos).
11. **Finalizar** (CTA preto + dips + loudness):
    ```
    python3 ferramentas/finish_cta_preto.py PASTA '{"fonte1":".../PlusJakartaSans-800.ttf","fonte2":".../BodoniModa-700Italic.ttf","l1":"COMENTE","l2":"Sou fiel","s2":140,"cor":"#8CC8FF","h":"@pregador","dips":[9.1,32.4],"tail":4.5}'
    ```
    Opções: `"vf"` (filtro de cor ffmpeg), `"letterbox":110` (barras de cinema), `"leak":{"file":"leak.mp4","times":[...],"dur":1.8,"op":0.45}` (luz suave, mesclada em RGB).
12. **Conferir**: folha de quadros do `fin.mp4`, frames de cada efeito, CTA, `ffprobe` (High/yuv420p), loudness (ebur128). Só então enviar.

## Efeitos disponíveis no roteiro (gerar_premium.py)
- `blocos`: legenda em 1–2 linhas; última palavra da frase destacada com classe de fonte:
  `s` sans bold · `g`/`r` Playfair itálica · `m` manuscrita · `c` condensada CAIXA-ALTA · `o` contorno vazado · `i`/`ia` serifa fina itálica · `v` Bodoni itálica.
- `digita`: palavra-chave digitada letra a letra (com som de tecla).
- `brilho`: palavra que acende com glitch, com frase pequena antes (`pre`).
- `gigante`: palavra ENORME atrás do pregador (recorte por IA). Ótimo para listas (dias, perguntas).
- `cartoes`: tela preta com frase que sobe palavra por palavra.
- `citacao` + `pb`: citação de fala com vídeo em preto e branco.
- `zooms`: `push`, `out`, `punch`, `pulso` (com tremor).
- `flash`, `queima`, `clarao`: transições de luz nos momentos fortes.
- `broll`: imagens de apoio `{"arq":"br/x.mp4","t0":..,"t1":..}` (1080x1920, duração ≥ t1−t0).
- `planos`: zoom fixo por trecho (1.0 / 1.1) para simular troca de câmera.
- `natural: false` = cor de cinema com grão; `true` = cor natural.
- `nomes`: maiúsculas automáticas (ex.: `{"pai":"Pai","ele":"Ele"}`).

## Variações de estilo já aprovadas (use uma diferente a cada corte)
- **CINEMA**: barras pretas (letterbox), cor de filme, itálicos serifados (g/i/v), dips para preto, cartões pretos, piano Oceanos.
- **IMPACTO**: CAIXA-ALTA condensada + contorno (c/o), zoom punch e flashes, contraste quente, piano Goodness of God.
- **ELEGANTE**: manuscrita (m/i), palavra gigante atrás, ritmo calmo, light leak suave, piano Rescue.
- **LISTA/CRESCENTE** (ex.: dias da semana): gigantes em sequência atrás do pregador, cores do palco, brilho na palavra-chave, cartão preto na frase central, "digita" no clímax, piano viral.

## Ao entregar
Mande o MP4 com legenda curta: duração, LUFS, estilo, e qualquer palavra da transcrição que ficou em dúvida.

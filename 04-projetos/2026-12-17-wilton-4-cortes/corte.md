# Pr. Wilton Santos: 4 cortes (17/12)

> Data: 2026-12-17 · Tipo: projeto · Status: entregue

**Resumo:** 6 vídeos de WhatsApp da pasta do Drive `1BAixT5N5uovy3fqoqfdy0DqR86g8C7Wd`. Os 3 primeiros (0008, 0013, 0017) viraram um vídeo cada, e os 3 últimos (0019 + 0023 + 0018) viraram um vídeo só. Tudo no Premium Pro Max do Pr. Wilton: sem cliques, marca d'água abaixo da legenda e CTA preto.

## Material
- Fontes: 576×1024 verticais (WhatsApp, girados −90°), sem HDR. Ampliados com lanczos + `hqdn3d` leve + `unsharp`. Não foi preciso rastrear o rosto: o pregador já enche o quadro.
- Trilha (uma por vídeo, a pedido do cliente): 1 = piano do "Ventos favoráveis"; 2 = goodness-of-god-piano; 3 = ethereal-piano; 4 = oceans-piano (some antes do 0018). Todas 13 dB abaixo da voz, convertidas para wav 48 kHz.
- Apoios: Mixkit (vídeos 4701, 30976, 50160, 36701, 26757 e 48476), recortados para 9:16 e sem som.

## Os 4 vídeos
| Vídeo | Fonte | O que foi cortado | Voz abafada + P&B | Apoios | CTA |
|---|---|---|---|---|---|
| 1 Nova identidade (68 s) | 0008 0,66–65,64 | "Deus deu." solto no início; "Levanta a mão e receba aí"; "Alguém pode adorar" | "Esse processo não vai te matar"; "Você tem uma nova identidade… vida em Cristo" | homem abatido (processo), nascer do sol (Jesus te trouxe) | EU RECEBO |
| 2 Os do contra (60 s) | 0013 34,7–101 | início fraco ("Ele vai realizar… quem torce contra"); "Alguém pode dar lugar… pega comigo" | "quem está esperando você cair do cavalo… de pé"; "o milagre vai chegar…" | céu com sol (mover céus e terra) | EU CREIO |
| 3 A casa (75 s) | 0017 0,3–85,25 | "pastor Danilo, sabe de uma coisa?"; "Meu Deus. Aleluia." | "O antigo proprietário… controlando tudo"; "Note que a casa… aparência" | pincel na parede, cristais de lustre | EU SOU DE DEUS |
| 4 Já não sou eu (2 min 48 s) | 0019 4,2–39,75 → 0023 13,3–117,7 → 0018 inteiro | "diga comigo"; "Alguém pode adorar" | "é noite de crucificar o velho homem…"; "Eu já estou crucificado com Cristo… vive em mim" | cruz no cemitério (sepulcro caiado), nascer do sol (nova vida) | EU SOU NOVO |

## Decisões
- **Ordem do vídeo 4:** 0019 → 0023 → 0018. A pregação abre o vídeo, e a celebração do 0018 (Isaías 43:13, "eu sinto a alegria") fecha com o **áudio original** (regra do louvor). A trilha de piano some em fade antes dessa parte (`mus_c4.wav`).
- **Legenda do 0018:** o coro com banda não se entende direito, então só as frases claras ganham legenda: "Isaías 43:13", "operando eu", "eu sinto a alegria", "Espírito Santo".
- **Transcrição do 0019:** o Whisper pulou os primeiros 27 s no stem de voz. Por isso transcrevi pela mixagem.
- **Correções de grafia:** "sepulcro calhado" → "caiado"; "podridos" → "podres"; tirei o "há" de "a vida que vivo há na carne".
- **"a fonte de sentido" (vídeo 2):** o Whisper ouviu igual duas vezes, então a legenda ficou como ele fala.

## Como refazer
`base_w6.py cN "fonte:a:b,…" "lofi…"` monta a base, a voz e as palavras. O sufixo `m` na fonte usa o áudio original completo. `rot_w6.py cfg_cN.py` gera o roteiro, e `fazer.sh cN "EU …"` faz o render, a marca e o CTA. Pasta de trabalho: `/tmp/work/w6`.

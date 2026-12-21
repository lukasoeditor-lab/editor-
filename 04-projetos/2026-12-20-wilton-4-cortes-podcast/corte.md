# Pr. Wilton Santos — 4 cortes do podcast

> Data: 2026-12-20 · Tipo: projeto · Status: entregue

**Resumo:** 4 cortes do Pr. Wilton Santos num podcast (pasta do Drive 1MeJbdicJi4ZEq3eha4ReorpARm1eIkq4), feitos no estilo do Pastor Eron, com 3 apoios por corte, cada um tirado da pasta do próprio corte. Saídas em `outputs/Pr Wilton Santos - <tema>.mp4`, com a capa da pasta embutida e também entregue como .jpg.

## Entregas
| Corte | Arquivo | Duração | Cartão final |
|---|---|---|---|
| 1 chacina/mãe | O livramento da chacina | 64,7 s | Deus me deu esse livramento pela sensibilidade de uma mulher que me gerou. |
| 2 microfone/unção | Não confunda microfone com unção | 73,4 s | Não confunda microfone com unção. |
| 3 carro das bruxas | O carro das bruxas | 76,1 s | As portas do inferno não prevalecerão contra a igreja. |
| 4 filha no Chile | Enquanto eu te uso | 83,9 s | Enquanto eu te uso, eu vou cuidando de tudo que te faz chorar. |

Voz em torno de −10,7 LUFS em todos. A trilha é a da pasta de cada corte, mais alta no fecho.

## Como foi feito
- Fonte: podcast multicâmera 1280x660, com logo MEDCN e QR removidos por `delogo`.
- Enquadramento: `scripts/video/corte_pregacao/w8/base_w8.py` acha o pastor com mediapipe Pose, suaviza o rastreio por plano e ajusta o zoom pela largura dos ombros.
- Etapas seguintes: legenda (`rot_w7.py` + `gerar_r9.py`) → render HyperFrames → composição (`compor_w7.py`: lo-fi P&B, efeitos de transição do pacote do Drive, riser, notificação atrás do pastor e cartão final).
- Configuração de cada corte em `cfg-cN.json`: cortes de trecho, correções de palavra, apoios, lo-fi e efeitos.

## Aprendizados
- **Planos de outra pessoa:** o podcast corta para a apresentadora ou para o apresentador. Confira a folha de contatos.
  - No corte 2, esse plano foi coberto com apoio.
  - No corte 4, os 2,6 s iniciais mostravam a apresentadora; foram trocados por um trecho do pastor falando, para ele aparecer no gancho.
- **Correção de legenda:** as correções (`fix`) entram no `ws.json` dentro do `base_w8.py`. Se mudar só o `fix` sem refazer a base, corrija direto no `c/ws.json`.

## Corte 1 estendido (2026-12-21)

- **Pedido do pastor (áudio do Lukas):** manter a continuação sobre honrar pai e mãe.
- **Fonte:** nova, 97 s (versão estendida da pasta 1Ag1tAUkGO6wMblB2S1A5HWB1oqN8DtPE). Os primeiros 68 s são iguais à anterior, e a edição deles foi mantida.
- **Final:** agora vai até "esse foi um dos maiores livramentos que eu vi". O "tchau" ficou fora.
- **Voz abafada + P&B:** entrou também em "quando mamãe fala: não vai. Quando mamãe diz".
- **Mergulho no preto:** um novo em "Mas graças a Deus".
- **Cartão:** "Quando a mãe diz 'não vai', é porque Deus tá te livrando."
- **Resultado:** 1 min 35 s, −10,8 LUFS. Cfg em `cfg-c1-estendido.json`.

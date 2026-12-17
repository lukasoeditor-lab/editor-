# Pr. Wilton Santos: "Virão ventos favoráveis de Deus"

> Data: 2026-12-16 · Tipo: projeto · Status: entregue

**Resumo:** corte de 1 min 55 s no Premium Pro Max, no mesmo padrão do corte "Quem não entrega" (legenda Pro Max, marca d'água com foto, CTA preto). Feito a partir do material da pasta do Drive `1wk4BBKSBLmkJMe7e0jIxBdrrbXU38Gqq` (Culto de Campanha, IEAD Luz e Vida, 15/12/2026, João 3:8).

## Edição
- Fonte em 1280×720, plano aberto e pastor pequeno. O rosto é rastreado com detector de rosto (blaze) em blocos ampliados 3× da região do palco, seguindo a pessoa mais próxima da posição anterior.
- Recorte 240×427 ampliado com Real-ESRGAN (x4v3) a cada 2 quadros. Os quadros ímpares recebem o detalhe do quadro anterior, o que corta o tempo pela metade (≈40 min).
- Pausas encurtadas para cerca de 0,34 s. Saiu o "Alguém pode levantar a mão… Serei muito breve" (45,37–50,68 s da fonte).
- Voz lo-fi + P&B em "Virão ventos favoráveis de Deus" (3 repetições), "ainda antes que esse ano de 2026 se encerre" e no fecho "é chegado o tempo de Deus, surpreender a sua vida".
- Gancho: zoom suave até 1,22 em 7 s. Depois, trocas de zoom (planos) nos cortes e a cada 2–3 s.
- Apoios, todos com dissolve:
  - trigal em "ventos favoráveis de Deus em nossa casa" (5,1 s);
  - amanhecer em "Deus tem ainda esse ano… realizar" (6,3 s);
  - samaritana em "que havia uma mulher… na direção dela" (7,9 s). Esse clipe veio com o vídeo 16:9 no meio e fundo borrado, então a cena do poço foi recortada e ampliada com IA.
- "2026" gigante atrás do pastor.
- Marca d'água em x 310, y 1335.
- CTA: COMENTE / EU RECEBO / @prwiltonsantos.
- Trilha piano da pasta 13 dB abaixo da voz. Final a −10,6 LUFS.
- No pedido, a legenda seria digitada e o cartão final traria a frase-síntese. O Lukas mandou seguir o padrão do Pr. Wilton, então ficou assim.
- `gerar_premium.py`: NOMES agora inclui João, Espírito e Samaria (maiúscula na legenda).

## v2 (pedido do cliente: sem cliques)
- Saíram os sons de clique e de tecla. O roteiro agora aceita `"sem_sons": ["clique", "tecla"]`, opção nova no `gerar_premium.py`.
- Só o som foi refeito (`REUSAR=1`); a imagem é a mesma.
- Volume final −11,3 LUFS, pico −1,5 dB.

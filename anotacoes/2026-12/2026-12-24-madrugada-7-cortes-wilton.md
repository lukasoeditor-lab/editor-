# Madrugada: 7 cortes do Pr. Wilton (podcast MEDCN)

> Data: 2026-12-24 · Tipo: anotação · Status: concluída

**Resumo:** na madrugada de 23 para 24/12 foram editados os 7 cortes do Pr. Wilton Santos que estavam na automação, no estilo do Pastor Eron (pipeline er3). Todos foram entregues como prévia em CORTES-EDITADOS e ficaram esperando a conferência da Muse e a aprovação do Lukas.

## O que foi entregue

| Vídeo | Tema | Música (colocar na plataforma) | Observação |
|---|---|---|---|
| 1 | Ele pregava pros mendigos com a marmita da mãe | Rescue (Lauren Daigle) | gancho em P&B; apoio com rapaz de brinco tirado |
| 2 | Quem vive de aparência alimenta a própria mentira | (da tarefa) | v2: marca trocada para Wilton |
| 3 | Ver um milagre não é viver um milagre | Purifícame (Jonathan Napoles) | plano aberto do início fixado no Wilton |
| 4 | Você ouve a voz mas não avança | Goodness of God | título na tela no início |
| 5 | O novo ano não muda nada | (da tarefa) | v2: marca trocada para Wilton |
| 6 | Honra escondida não é honra | Espírito Santo (Fernanda Brum) | começa em "Quem não te honra publicamente" |
| 7 | Abençoados para abençoar | (da tarefa) | gancho em espanhol "Chile pertenece a Cristo" |

Os vídeos vão sem música embutida, porque a automação pede a música viral pela biblioteca da plataforma.

## Aprendizados

- **Pasta "Jonathan/Sérgio" do podcast MEDCN = Pr. Wilton.** Os vídeos 2 e 5 saíram com a marca errada e precisaram de v2. Isso foi registrado no `06-metodo/checklist-cortes-wilton.md`.
- **Pacote sem link aberto:** o curl devolve uma página de login em vez do vídeo. Use o conector do Drive (`download_file_content`) ou copie o arquivo para a pasta de trabalho antes de baixar.
- **O worker da sessão reinicia e mata os renders.** Pedidos de aprovação que ficam sem resposta (por exemplo, renomear pasta no Drive) travam o worker. De madrugada, não use ações que pedem aprovação e lance os renders com `setsid -f`.
- **Conferir os apoios antes de renderizar:** num pacote veio apoio com brinco (regra do cliente), que precisou ser trocado.
- **Disco:** depois de cada entrega, apague os intermediários (`c/proj`, `cfr.mp4`, `a44.wav`). A madrugada chegou a ter só 5 GB livres.

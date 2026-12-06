# Louvor "Sou o teu Altar": refrão, hino completo e versão estilo 9

> Data: 2026-12-04 · Projeto: louvor Sérgio Albuquerque & Jonathan

- **Pedido:** cortar o louvor (vídeo do YouTube no Drive) no estilo da referência `03-referencias/analises/2026-12-04-louvor-estudio-fogo.md`; depois o hino completo na vertical; depois acrescentar a ideia dos cortes premium 9 (imagens de apoio e marca d'água com verificado), sem mudar o resto.
- **Feito:** `scripts/video/louvor/exemplo_sou_o_teu_altar.py` (refrão 135,5–162 s) e `scripts/video/louvor/hino_completo_vertical.py` (hino inteiro: segue os cortes do clipe, quadro 9:16 acompanha o rosto, aproxima 5% por cena, letra frase a frase, logo "Sou o teu ALTAR"). Na versão estilo 9: marca d'água (avatar da capa com anel de stories, selo azul, "Sérgio Albuquerque & Jonathan" / "@SERGIOALBUQUERQUEEJONATHAN") a 76,5% da altura, e 12 imagens de apoio do Mixkit (pombas, cruz com raios, fogo, nuvens, mãos levantadas, vela) com fusão de 0,6 s, por baixo da letra e da marca.
- **Decisões:** imagens de apoio só em trechos de 3 a 5 s em que a letra combina (ex.: "sopra o teu vento" → nuvens; "Espírito" → pomba; "podes me queimar" → fogo). Som: só a faixa original, −14 LUFS.
- **Verificação:** quadros conferidos por folha de contato; áudio medido.
- **Próximo:** cortes 3 e 4 do Pr. Alexandre: renderizar de novo com o enquadramento perto corrigido, quando o Lukas liberar.

## 2026-12-05: promo antes e depois (corte 2 do Pr. Alexandre)

- **Pedido:** escolher o melhor corte e fazer um antes e depois com a identidade da Pregue e o CTA "Faça o seu corte por apenas R$40", com o dedo apontando para o link.
- **Feito:** `scripts/video/promo/antes_depois_lado_a_lado.py`. Saída: `outputs/Pregue - Antes e depois - Pastor Alexandre corte 2.mp4` (60 s, −14 LUFS). ANTES = `prep/base.mp4` do corte, só cortado e sem respiração, sem legenda, sem efeito e sem trilha. DEPOIS = o corte pronto. Os dois ficam lado a lado, no mesmo tempo, com o som do DEPOIS.
- **Atenção:** o b-roll da mulher de óculos no corte 2 (~9 s) tem brinco pequeno. Trocar se o Lukas quiser seguir a regra à risca.

## 2026-12-05: corte legendado do culto LALC (espanhol → português)

- **Pedido:** cortar perto de 1h10 do culto LALC, com legenda em português, fundo bonito, som original e cenas do culto (reações) e imagens de apoio, no padrão premium.
- **Feito:** `scripts/video/corte_pregacao/corte_legendado_janela.py`. Como a fonte é 640×360, o vídeo entra numa janela 16:9 sobre um fundo desfocado do próprio quadro, com título em cima e legenda traduzida embaixo. Saída: `outputs/Corte LALC - Deus teve a ultima palavra (legendado).mp4` (43 s). Análise em `03-referencias/analises/2026-12-05-culto-lalc-chile.md`.
- **Dúvida:** o whisper ouviu "la calidad"; traduzi como "a queda" (la caída). Confirmar com o Lukas.

## 2026-12-05: o mesmo corte no estilo 9 Premium (Pr. Wilton)

- **Pedido:** refazer o corte do culto LALC no estilo 9 Premium. O pregador é o Pr. Wilton. Fundo: "Purifícame" com voz.
- **Feito:** a base vertical foi ampliada com Real-ESRGAN (`exemplo_r9_fonte_baixa_base.py`, 55% IA + 45% lanczos, recorte que segue o terno claro). O roteiro traduzido é `exemplo_r9_fonte_baixa_roteiro.py`, com 14 páginas palavra a palavra, cada uma acendendo no tempo da palavra em espanhol, e o `gerar_r9.py` monta o resto. Assinatura do Pr. Wilton verificada. Saída: `outputs/Corte Pastor Wilton - Deus teve a ultima palavra (legendado).mp4` (43 s).
- **Ajustes:** tirei os clarões (tampavam o sepulcro e "A cruz") e reenquadrei a cruz (recorte x 142 de 1280). Som no padrão do Wilton: voz com compressor 3,5:1 em −11,5 LUFS, Purifícame com voz em −21,5 LUFS. Total: −11,4 LUFS, pico −2,6 dBFS.
- **Verificação:** quadros conferidos e transcrição do final batendo com a fala.

## 2026-12-06 · Catálogo e kit das 4 versões para outro agente

- **Catálogo da Pregue** (`scripts/capa/catalogo_pregue.py`): cores da marca (azul-escuro, preto e branco) e botão "RESPONDA COM A SUA OPÇÃO" para o WhatsApp.
- **As 4 versões que o Lukas vende:**
  - **Normal** (R$40): legenda estilo 9, sem música, sem marca d'água e sem imagens;
  - **Premium sem apoio** (R$75): + marca d'água verificada, música e mergulhos no preto;
  - **Premium** (R$75): + imagens de apoio top;
  - **Premium Premium**: estilo 8, com legendas dinâmicas, combinação de fontes, efeitos de vídeo e efeitos sonoros.
- **Kit para outro Claude:** `outputs/kit-pregue-4-versoes/` (PROMPT-MESTRE.md, scripts, fontes, sfx, docs e os roteiros das referências) e `outputs/referencias-4-versoes/` (o mesmo trecho do Wilton, "Não sonhe com a mente na sua limitação", nas 4 versões). Quem monta os roteiros: `scripts/video/corte_pregacao/exemplo_4_versoes_roteiros.py`.
- **B-roll:** a 34209 é oração muçulmana (Alcorão). Não usar em conteúdo cristão.
- **Estilo 8:** o `gerar_r8.py` saiu em −18,5 LUFS. Subi +6,3 dB com limitador para chegar em −12,3.

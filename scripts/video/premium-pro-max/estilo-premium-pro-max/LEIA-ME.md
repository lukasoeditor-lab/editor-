# Estilo PREMIUM PRO MAX

Este estilo junta o melhor dos 4 estilos clonados (BRASA, REVELAÇÃO, DINÂMICO e CINEMA).

| Elemento | Veio de |
|---|---|
| Blocos de texto (sans que sobe com desfoque + Playfair itálica + palavra vermelha atrás), clique por linha, flash, queima, assinatura escrita, cor de cinema com grão | CINEMA |
| Texto digitado letra a letra com som de tecla, brilho âmbar com glitch | DINÂMICO |
| Palavra gigante Bodoni vermelha ATRÁS da pessoa (recorte por IA), cartão preto com palavras que sobem | BRASA |
| Clarão laranja com risco vermelho e swoosh, P&B com citação âmbar, desfoque embaixo, zoom por corte | REVELAÇÃO |

Como rodar: `python3 gerar_premium.py roteiro.json saida/` (precisa de base.mp4, voz.wav e words.json na pasta do roteiro). Com `REUSAR=1`, refaz só o som.
Exemplo completo: `roteiro-exemplo-jonathan.json` (45 s).
Áudio: voz −12,5 LUFS, música 7 dB abaixo, pico < 0,95.

## Novidades (v2): zooms e combinação de fontes
- `zooms`: zoom animado por cima dos cortes: `push` (aproxima devagar), `out` (afasta), `punch` (entra rápido e segura), `pulso` (soco curto com tremor). O gigante ganha um pulso sozinho.
- Classes novas de palavra nos blocos: `m` manuscrita, `c` condensada CAIXA-ALTA, `o` contorno vazado, `i`/`ia` serifa fina itálica (branca/âmbar), `v` Bodoni itálica vermelha.
- `brilho` aceita `tam` para frases longas.
Exemplo: `roteiro-exemplo-cristiano.json` (culto da família, "não solta ela").

## v3 (correções do Lukas)
- Corte pela energia da voz (`cortar_pela_voz.py`): o ponto de corte fica no vale entre as palavras, com só 60–80 ms de folga, para não cortar palavra nem deixar respiração ou começo da próxima palavra. Se ele emenda as palavras sem pausa, inclua a frase até a pausa natural.
- Tempo de cada trecho = maior entre áudio e quadros de vídeo (senão a legenda escorrega).
- Blocos medidos com a fonte de verdade: se passarem da tela, são empurrados para dentro ou diminuídos.
- Fecho com @: `"assinatura":{"arrobas":["@pregador","@pregue.oficial"]}`.
- Fim do trecho: só corta depois de 90 ms seguidos de silêncio (uma queda curta pode ser o "t" ou o "p" dentro da palavra). Se a palavra emenda na seguinte, marque o fim à mão em `FIM_MANUAL`.
- Os @ ficam pequenos na tela o vídeo todo (`arrobas_tela`), e não no final. Sem música quando o Lukas for colocar à mão (tire `musica` do roteiro).

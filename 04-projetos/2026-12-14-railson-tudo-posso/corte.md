# Ministro Railson Oliveira: "Tudo posso naquele que me fortalece"

> Data: 2026-12-14 · Tipo: projeto · Status: entregue

**Resumo:** vídeo WA0077, editado no estilo do Railson. O fundo foi desfocado para esconder o banner "100% Loucos por Jesus" e a logo. Tem 1min41: 93 s de fala mais o final "DEIXE UM AMÉM".

- O vídeo de origem tinha quadros por segundo variáveis (28 fps em média), o que deixava o áudio fora de sincronia. Foi convertido para 30 fps constante antes de desfocar.
- O trecho de 64 a 99 s ficou de fora porque o áudio era confuso e a transcrição saía errada. A palavra "presidentes" (por volta de 103 s) também foi cortada, porque não fazia sentido.
- Marca d'água: a mesma do Railson. Música: goodness-of-god-piano (pasta do Drive).
- Imagens de apoio: Bíblia com vela, carro, Bíblia antiga, rapaz lendo, páginas, céu no pôr do sol.

## v2 (15/12), pedido do pastor

- O pastor não gostou do fundo desfocado: dava para ver o "embaçado". Ele queria só tirar o texto "100% Loucos", em cima e embaixo, porque algumas igrejas não aceitam esse nome. O resto do cenário fica.
- Solução: preencher o texto numa foto mediana do fundo (de cima com inpaint, de baixo com a cor do banner linha por linha) e colar essa área limpa em cada quadro, corrigindo a exposição. Na frente do pastor vale a máscara de pessoa e a diferença em relação ao fundo, e um pixel branco do texto nunca conta como pessoa. Script: `scripts/video/corte_pregacao/exemplo_remover_texto_do_fundo.py`.
- Lição: quando o cliente pede para "tirar o nome", remova só o nome. Não desfoque o cenário.

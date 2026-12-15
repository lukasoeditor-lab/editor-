# Victor Abraão: "Onde Jesus chega, há libertação"

> Data: 2026-12-15 · Tipo: projeto · Status: entregue

**Resumo:** corte de 27 s do Victor Abraão (@victor.abraao_, adorador), no estilo 9: imagens de apoio, legenda palavra por palavra e assinatura com foto. O vídeo foi melhorado com mais brilho, contraste, cor e nitidez, de forma leve.

- Origem: 576×784, 34 s, com teclado alto por baixo da voz. Os primeiros 6 s ficaram de fora porque a fala estava ininteligível ("Jesus chegou na cidade…").
- Recorte 9:16: crop=360:640:90:144, depois hqdn3d, lanczos até 1080×1920, eq (brightness 0.045, contrast 1.06, saturation 1.1, gamma 1.1) e unsharp leve.
- A legenda fica em y 0,74 e a assinatura em 0,835, porque o rosto fica perto do meio da tela.
- Imagens de apoio: homem barbudo, correntes (50370), tempestade, nascer do sol (6734), explosão de luz, crucifixo. Música: oceans-piano (pasta do Drive).

## v2, pedido do cliente

- É louvor: o áudio original fica intacto (voz, hino, teclado). Não isolar nem mexer na voz e não trocar a música.
- Sem imagens de apoio, vídeo completo (34 s, sem cortes). Mantidas a melhora de imagem, a legenda e a marca d'água.
- Os primeiros 6 s ficam sem legenda, porque a fala não é inteligível.

## v3, legenda desde o início

- O cliente pediu legenda nos 6 primeiros segundos. Ouvindo de novo, o trecho é "Jesus que eu conheço chegou na cidade de Gadara." (o cliente corrigiu: é Jesus, não Deus) (Marcos 5) e depois "Olha lá...".
- "Gadara" saiu da transcrição da mistura ("Canadá"), confirmada pelo contexto. "Olha lá" é a palavra menos certa.
- O áudio continua o original, copiado sem mexer (mean −15,6 dB, igual à fonte).
- Correção do cliente: entre "Gadara" e "Encontrou" (cerca de 3,3 a 6,4 s) ele fala em línguas estranhas. Esse trecho fica **sem legenda** e o "Olha lá" foi retirado.
- Regra: oração em línguas estranhas não ganha legenda, porque não se transcreve como palavra.

## Capa (1080×1920)

- Foto de perfil dele no púlpito, recortada 9:16 (x0 = 78, largura 1244 no original 1659×2212).
- Texto: "Ele se cortava com pedras… até Jesus chegar." / ONDE JESUS CHEGA / *há* / LIBERTAÇÃO em vermelho (#E3263A). A v1 era lilás, mas o cliente pediu vermelho porque o vídeo é avermelhado (flores e cadeiras vinho); a foto ganhou um tom vermelho leve e o degradê ficou vinho escuro.
- Rodapé: @victor.abraao_ · @pregue.oficial. O modelo está em `capa.html`, baseado no `capa-exemplo.html` do kit Premium Pro Max.

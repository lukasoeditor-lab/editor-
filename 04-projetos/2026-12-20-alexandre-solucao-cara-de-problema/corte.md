# Pr. Alexandre Almeida: É solução com cara de problema

> Data: 2026-12-20 · Tipo: projeto · Status: entregue

**Resumo:** corte da live Culto Celebração Manhã (Lagoinha Mauá, 20/12, trecho 2:01:26–2:02:22), vindo da pasta do Drive `1lzQVZ6rp_RrR1opTzkk3oBSV8KoMoW2I`. Editado no estilo do Pastor Eron, com as 5 imagens de apoio da pasta. Entrega: `outputs/Pr Alexandre Almeida - É solução com cara de problema.mp4` (51,7 s, −11,3 LUFS, capa da pasta embutida e também entregue em .jpg).

- **Fonte:** versão 1080p da pasta (1920x1080, 60 fps). O pastor foi enquadrado com rastreio (`base_w8`); as pausas foram tiradas e o vídeo ficou com 49,7 s de fala.
- **Apoios:** as 5 fotos Pexels viraram clipes de 9 s com zoom lento (zoompan) e entram em:
  - adoração com luz: "solução com cara de problema";
  - homem orando: "As pessoas estão tão machucadas";
  - mãos na Bíblia: "José fala";
  - mãos em oração: "José pensou";
  - mãos levantadas: "Deus estava revelando".
- **Lo-fi P&B:** em "Era solução com cara de problema" e no fecho "isso que você está pensando… é uma solução que Deus está enviando".
- **Legenda conferida no áudio:** a fala de José ficou entre aspas. Tirei o "faz assim", que não se ouve.
- **Cartão final:** "Isso que você pensa que é problema é a solução que Deus está enviando." + @alexandrealmeida.ofc.
- **Trilha:** a da pasta (Goodness of God piano). O LEIA-ME avisa para conferir claim de direitos autorais; a alternativa segura é usar a biblioteca da plataforma.

## Versão 2 (pedido do Lukas)
- **Apoios:** as fotos foram trocadas pelos 5 vídeos de apoio que entraram na pasta:
  - Pedro de joelhos: "o que mais tem hoje";
  - leproso diante de Jesus: "pessoas machucadas";
  - Jesus e a samaritana: "José fala";
  - Maria de Betânia (s 2–5, o trecho sem legenda queimada): "mas Deus estava revelando";
  - mãos levantadas: "Deus estava revelando a solução".
- **Música:** a que o Lukas mandou no chat. Começa na batida do teclado (0 s da faixa); a cantoria entra aos 8 s. Como a música tem voz, ficou em −23 LUFS (`musica_lufs`), uns 13 dB abaixo da voz do pastor.
- **Formato dos apoios:** o vídeo da samaritana vem horizontal, com faixas desfocadas em cima e embaixo. Usei como veio, porque ampliar a faixa deixaria a imagem borrada.

## Versão 3 (pedido do pastor)
- **Teclado na voz:** o teclado do culto vazava na voz. Separei de novo com `model_bs_roformer_ep_317` em duas passadas (a segunda sobre a voz da primeira); o que sobrou ficou 35 dB abaixo da voz. Lição: em culto com banda ao vivo, use o roformer em vez do UVR-MDX Voc_FT.
- **Notificação:** tirada (`sem_notif: true` no cfg; o `compor_w7.py` agora aceita essa chave).
- **Música:**
  - o pastor primeiro pediu o fundo do Vídeo 1 (Deep Pain);
  - depois mandou um vídeo do TikTok para usar como fundo "do jeito que tá". Usei o áudio dele inteiro, desde 0 s, sem corte nem efeito;
  - só ajustei o volume para −20 LUFS, uns 10 dB abaixo da voz.
- Versão 4: o pastor pediu o fundo mais alto; a música foi de −20 para −16,5 LUFS (cerca de 6,5 dB abaixo da voz).
- Versão 5: mais 2,5 dB no fundo, a pedido (−14 LUFS).

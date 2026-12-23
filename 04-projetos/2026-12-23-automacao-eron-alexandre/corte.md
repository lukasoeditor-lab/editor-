# Automação 23/12: Eron "Tem valor, não tem preço" e Alexandre "Deus vai fazer algo inédito"

> Data: 2026-12-23 · Tipo: projeto · Status: prévia entregue (aguarda Muse e Lukas)

**Resumo:** primeiras duas tarefas da automação do Drive (CORTES-PARA-EDITAR). Os dois cortes foram feitos no estilo Eron (pipeline er3) e entregues como prévia em CORTES-EDITADOS. O Drive só aceita uploads de até ~7 MB por este conector, então lá vai uma prévia leve 720p e o arquivo em qualidade cheia vai pelo chat.

- **Marcação:** a pasta da tarefa não pode ser renomeada pelo conector, então cada tarefa recebe um EDITANDO.txt.
- **Eron (49,7 s):**
  - trilha-eron-desde-0-36.mp3, cerca de 12 dB abaixo da voz;
  - apoio-02 em "põe o preço", apoio-01 em "o que Deus te deu";
  - corta [31,8–34,82] tira "Primeira vez que eu estou pedindo". Com menos que isso, "pedindo" sobra, porque o corte deixa 0,32 s de margem.
  - Config: cfg-eron.json.
- **Alexandre (73,9 s):**
  - estilo Eron sem marca d'água, sem @, sem notificação, sem trilha e sem efeitos sonoros (só a voz);
  - crop x de 200 a 1560: a logo e o QR Code ficam fora;
  - scripts em `scripts/video/corte_pregacao/er3_semvoz/`;
  - config: cfg-alexandre.json.
- **Prévia leve:** `er3_semvoz/mk.sh entrada saida` faz um 720p de duas passagens com ~6,3 MB.
- **Música do Railson:** a pedido do Lukas, ganhou a versão "deep pain" (viral) no lugar do piano.

## v2 (pedido do Lukas)

- **Alexandre:** voltou a marca d'água PR. ALEXANDRE ALMEIDA (@alexandrealmeida.ofc) e o @ no cartão. Continua sem trilha.
- **Apoios:** ficam cerca de 7 s na tela (antes eram 3 s).
- **Fim do corte:** pregador estica a última palavra, e o Whisper marca o fim cedo demais. Medir a energia da voz e cortar só quando ela cai. Eron: fim 58,45. Alexandre: fim 72,36.
- **Pausas:** `sem_pausas` agora só corta pausas acima de 1,2 s, com 0,45 s de folga em cada lado (antes era 0,9 e 0,32). Assim corta menos a fala.

## v3 do Alexandre

- **Foto nova (fixa daqui pra frente):** `05-biblioteca/assets/fotos/alexandre-almeida-perfil-2026-12.jpg`, recortada do círculo do print do perfil. A antiga ficou em `/tmp/work/foto_alexandre_antiga.jpg`.
- **Música:** a do Drive 1UUH9e-KntsRpbnXjR_gvLu0CqZWUtg0S.
- **Volume:** "1,5 dB abaixo da voz" significa `musica_lufs` = −11,5, porque a voz sai a −10 LUFS.

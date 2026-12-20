# Pr. Alexandre Almeida: ânimo e convicção, 2 cortes

> Data: 2026-12-20 · Tipo: projeto · Status: entregue

**Resumo:** um vídeo de celular de 10 min, "Construindo o futuro" (Drive `1f4iJa-_jjXHR_9J2oXTJOzeb73iFUQga`), virou 2 cortes no estilo do Pastor Eron. A marca d'água é PR. ALEXANDRE ALMEIDA, @alexandrealmeida.ofc, sem selo de verificado.

| Corte | Trecho da fonte | Duração | Trilha | Apoios (Mixkit) | Cartão final |
|---|---|---|---|---|---|
| O ânimo enxerga as possibilidades | 116,1–213,2 (corta 123,2–146,35) | 74,8 s | ethereal-piano | escalada 43298, trigal 17547, conquista no cume 16118 | Quem desiste no meio do processo nunca experimenta a alegria da conquista. |
| Convicção não negocia princípios | 313,6–475,15 (corta 322–392,1 e 462,35–464,1) | 90,8 s | Interstellar (Hans Zimmer), a partir de 20 s | ondas nas rochas 48524, Bíblia 48607, estrada 48489 | A opinião das pessoas não pode ser maior do que a certeza do propósito que Deus colocou em seu coração. |

Voz em −10,8 LUFS nos dois.

## Notas técnicas
- A fonte é vertical, 464x832 a 60 fps. Usei `chmin` 700 para limitar o zoom.
- `scripts/video/corte_pregacao/al/base_w8.py` processa só os quadros dos trechos usados. O zoom do gancho conta a partir do início do corte.
- **Margem dos cortes:** o `sem_pausas` soma 0,32 s de cada lado de um trecho cortado. Se o corte começa ou termina colado numa palavra, essa palavra volta para o vídeo.
- **Índices do cfg:** `key`, `br`, `fx`, `riser` e `n0` usam o índice original da palavra no `t1.json` (o campo `w[3]`), e não a posição dela na lista do corte.

## Ajustes do cliente
- Corte 1: o pastor disse que não ouvia o fundo. Subi a música de −25,5 para −20,5 LUFS (`musica_lufs` no cfg), cerca de 10 dB abaixo da voz. Piano suave precisa desse nível para ser ouvido.

"""Acerta o início de cada palavra pelo som da voz (a legenda não pode acender antes da fala).

O whisper costuma colar o silêncio antes da palavra no começo dela (ex.: "a@9.54-10.24" quando o "a" só soa em 10.1).
Aqui, para cada palavra, procura o primeiro trecho de 10 ms em que a voz passa do limiar (chão de ruído + 7 dB, para que "s", "f" e "ch" contem como fala)
entre o início dado pelo whisper e o fim da palavra, e move o início para lá (menos 20 ms de folga).
Se dentro da palavra houver um vale (a cauda da anterior cai 15 dB ou mais, fica quieta 150 ms ou mais e a voz volta), o início vai para a subida.
Um "s", "ch" ou "f" no começo da palavra (energia fraca, mas aguda) conta como fala, não como pausa.

Uso: python3 sincronizar_palavras.py words.json voz16k.wav words_sync.json
"""
import json, sys
import numpy as np, soundfile as sf

W = json.load(open(sys.argv[1]))
a, sr = sf.read(sys.argv[2], dtype="float32")
if a.ndim > 1: a = a.mean(1)
h = int(0.01 * sr)
n = len(a) // h
fr = a[: n * h].reshape(n, h)
rms = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
chao = np.percentile(rms, 10)
lim = max(chao + 7, rms.max() - 45)   # baixo o bastante para "s", "f", "ch" (fricativas fracas) contarem como fala
# fricativa ("s", "ch", "f"): pouca energia, mas quase toda acima de 3,5 kHz; conta como fala, não como pausa
X = np.abs(np.fft.rfft(fr * np.hanning(h), axis=1)) ** 2; f = np.fft.rfftfreq(h, 1 / sr)
agudo = 10 * np.log10(X[:, f > 3500].sum(1) + 1e-12) - 10 * np.log10(X[:, (f > 100) & (f < 1500)].sum(1) + 1e-12)
fric = (agudo > 0) & (rms > chao + 4)
fala = (rms > lim) | fric
out, mov = [], []
for i, (w, t0, t1) in enumerate(W):
    a0, a1 = int(t0 / 0.01), max(int(t0 / 0.01) + 1, int((t1 - 0.04) / 0.01))
    seg = rms[a0:a1]
    acima = np.nonzero(fala[a0:a1])[0]
    novo = t0 if len(acima) == 0 else max(t0, (a0 + acima[0]) * 0.01 - 0.02)
    # vale: a cauda da palavra anterior cai até um mínimo e a voz volta a subir; a palavra começa na subida
    if len(seg) > 6:
        m = int(np.argmin(seg[:-3]))
        pico = seg[m:].max()
        quieto = (seg < seg[m] + 8) & ~fric[a0:a1]
        a_, b_ = m, m
        while a_ > 0 and quieto[a_ - 1]: a_ -= 1
        while b_ + 1 < len(seg) and quieto[b_ + 1]: b_ += 1
        if pico - seg[m] >= 15 and b_ - a_ + 1 >= 15:   # pausa de verdade (>= 150 ms), não o fechamento de um "p" ou "t"
            sobe = np.nonzero(seg[m:] > seg[m] + 12)[0]
            if len(sobe): novo = max(novo, (a0 + m + sobe[0]) * 0.01 - 0.02)
    novo = round(min(novo, t1 - 0.05), 2)
    if novo - t0 >= 0.08: mov.append(f"{i}:{w} {t0:.2f}->{novo:.2f}")
    out.append([w, novo, t1])
json.dump(out, open(sys.argv[3], "w"), ensure_ascii=False)
print(f"chão {chao:.0f} dB, limiar {lim:.0f} dB; {len(mov)} palavras atrasadas:")
print("  " + "\n  ".join(mov))

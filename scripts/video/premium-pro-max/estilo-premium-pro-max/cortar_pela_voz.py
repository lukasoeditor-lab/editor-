"""corte v2: pontos de corte pela energia da voz (nunca corta palavra, nunca deixa sobra da próxima)"""
import json, subprocess, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
W = json.load(open('/home/user/work/culto/words.json')); T0 = 100
FIM_MANUAL = {286: 135.50}   # 'carente' emenda no 'ali': o 'e' final vai até 135,50
SEG = [(529, 545), (271, 286), (374, 394), (426, 441), (442, 451), (452, 469), (470, 487), (500, 521), (548, 569)]
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'trecho.mkv', '-vn', '-ac', '1', '-ar', '48000', 'trecho.wav'], check=True)
a, sr = sf.read('trecho.wav'); H = int(0.01 * sr)
e = 10 * np.log10(uniform_filter1d(a ** 2, int(0.02 * sr))[::H] + 1e-12)
chao = np.percentile(e, 8); alto = np.percentile(e, 95)
VOZ = max(chao + 9, alto - 38)       # acima disso é voz (inclui fim fraco de palavra)
f = lambda t: int(round((t - T0) / 0.01))
tt = lambda i: i * 0.01 + T0
def vale(t0, t1):
    i0, i1 = f(t0), max(f(t1), f(t0) + 1)
    return tt(i0 + int(np.argmin(e[i0:i1])))
pecas = []
for s, b in SEG:
    # início: no vale entre a palavra anterior e a primeira; depois anda até 0,12 s antes da voz
    P, S = W[s - 1], W[s]
    i0 = f(vale(P[1] + 0.6 * (P[2] - P[1]), S[1] + 0.5 * (S[2] - S[1])))
    j = i0
    while j < len(e) and e[j] < VOZ: j += 1
    ini = tt(max(i0, j - 6))
    # fim: no vale entre a última e a seguinte; volta até 0,18 s depois da voz acabar
    A_, B_ = W[b], W[b + 1]
    # fim: primeiro silêncio de verdade (>= 90 ms bem baixo) perto do fim da palavra; senão, o vale
    lim = f(B_[1] + 0.5 * (B_[2] - B_[1])); x = f(A_[2] - 0.25); i1 = None
    while x < lim:
        if x > f(A_[1] + 0.15) and all(e[x:x + 9] < VOZ + 6): i1 = x + 6; break
        x += 1
    if i1 is None: i1 = f(vale(A_[1] + 0.6 * (A_[2] - A_[1]), B_[1] + 0.5 * (B_[2] - B_[1])))
    if b in FIM_MANUAL: i1 = f(FIM_MANUAL[b])
    k = i1
    while k > i0 and e[k - 1] < VOZ: k -= 1
    fim = tt(min(i1, k + 8))
    # encurta pausas longas dentro do trecho (> 0,5 s vira 0,3 s)
    c = f(ini); x = c
    pedacos = []
    while x < f(fim):
        if e[x] < VOZ:
            y = x
            while y < f(fim) and e[y] < VOZ: y += 1
            if (y - x) > 50 and y < f(fim):
                pedacos.append([tt(c), tt(x + 9)]); c = y - 7
            x = y
        else: x += 1
    pedacos.append([tt(c), fim])
    pecas += pedacos
json.dump(pecas, open('pecas2.json', 'w'))
# palavras no tempo novo
novo, t = [], 0.0
idx = [i for s, b in SEG for i in range(s, b + 1)]
mapa = []
for p in pecas: mapa.append((p[0], p[1], t)); t += p[1] - p[0]
def m(x):
    best = None
    for p0, p1, n0 in mapa:
        if p0 - 1e-3 <= x <= p1 + 1e-3: return n0 + x - p0
        if x < p0: return n0
    return t
for i in idx: novo.append([W[i][0], round(m(W[i][1]), 3), round(m(W[i][2]), 3)])
json.dump(novo, open('words2_raw.json', 'w'), ensure_ascii=False)
cortes = [round(n0, 3) for _, _, n0 in mapa[1:]]
json.dump(cortes, open('cortes2.json', 'w'))
print(len(pecas), 'peças', round(t, 2), 's; cortes:', cortes)
fc = ''.join(f"[0:v]trim={p0-T0:.3f}:{p1-T0:.3f},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={p0-T0:.3f}:{p1-T0:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={p1-p0-0.03:.3f}:d=0.03[a{i}];" for i, (p0, p1) in enumerate(pecas))
fc += ''.join(f"[v{i}][a{i}]" for i in range(len(pecas))) + f"concat=n={len(pecas)}:v=1:a=1[v][a]"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'trecho.mkv', '-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-r', '30',
                '-c:v', 'libx264', '-crf', '12', '-preset', 'fast', '-c:a', 'pcm_s16le', 'corte3.mkv'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'corte3.mkv', '-vn', '-ac', '1', '-ar', '48000', 'voz3.wav'], check=True)

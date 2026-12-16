import json, numpy as np, soundfile as sf, glob, subprocess
R = '/tmp/work/wv/'
runs = [(1.55, 2.5), (3.35, 4.05), (6.05, 7.6), (9.95, 11.3), (13.05, 14.2), (16.15, 18.05), (21.3, 22.7), (25.6, 26.15), (29.6, 31.45), (33.7, 36.3), (39.65, 41.0), (54.45, 55.1)]
REM = [(r[0] + 0.17, r[1] - 0.17) for r in runs] + [(45.37, 50.68)]
REM.sort()
SEGS = []; a = 0.6
for x, y in REM:
    SEGS.append((a, x)); a = y
END = 127.808; SEGS.append((a, END))
W = [w for s in json.load(open(R + 't1.json')) for w in s['w']]
ws, acc, mp_ = [], 0, []
for (a, b) in SEGS:
    for w, s, e in W:
        if e > a + 0.05 and s < b - 0.02:
            ws.append([w, round(max(s, a) - a + acc, 3), round(min(e, b) - a + acc, 3)])
    mp_.append([a, b, acc]); acc += b - a
json.dump({'segs': SEGS, 'map': mp_, 'dur': acc}, open(R + 'c/segs.json', 'w'))
json.dump(ws, open(R + 'c/ws.json', 'w'), ensure_ascii=False)
def T(t):  # tempo da fonte -> tempo final
    for a, b, o in mp_:
        if a - 1e-6 <= t <= b + 1e-6: return t - a + o
    return min((o for a, b, o in mp_ if a > t), default=acc)
# voz: stem de voz cortado, lo-fi nos impactos
v, sr = sf.read(glob.glob(R + 'sep/*Vocals*')[0], dtype='float32'); v = v.mean(1)
f = int(0.012 * sr); parts = []
for a, b in SEGS:
    p = v[int(a * sr):int(b * sr)].copy(); r = np.linspace(0, 1, f); p[:f] *= r
    if b < END - 0.01: p[-f:] *= r[::-1]
    else: p[-int(0.06 * sr):] *= np.linspace(1, 0, int(0.06 * sr))
    parts.append(p)
voz = np.concatenate(parts)
sf.write(R + 'c/voz_raw.wav', voz, sr)
LOFI_SRC = [(50.75, 53.15), (54.75, 57.3), (59.0, 67.45), (123.8, END)]
LOFI = [(round(T(a), 3), round(T(b), 3)) for a, b in LOFI_SRC]
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', R + 'c/voz_raw.wav', '-af', 'highpass=f=450,lowpass=f=2800,highpass=f=450,lowpass=f=2800,asoftclip=type=tanh:param=1.6,volume=5dB', R + 'c/voz_lofi.wav'], check=True)
lo, _ = sf.read(R + 'c/voz_lofi.wav', dtype='float32'); lo = lo[:len(voz)]
m = np.zeros(len(voz), np.float32)
for a, b in LOFI: m[int(a * sr):int(b * sr)] = 1
k = int(0.03 * sr); m = np.convolve(m, np.ones(k) / k, 'same')
out = voz * (1 - m) + lo * m
out = np.concatenate([out, np.zeros(int(1.8 * sr), np.float32)])
sf.write(R + 'c/voz_mix.wav', out, sr)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', R + 'c/voz_mix.wav', '-af', 'highpass=f=70,afftdn=nf=-25', '-ar', '48000', '-ac', '2', R + 'c/voz.wav'], check=True)
json.dump(LOFI, open(R + 'c/lofi.json', 'w'))
print('dur', round(acc, 2), 'lofi', LOFI, 'segs', len(SEGS))
print(' '.join(f'{i}:{w[0]}@{w[1]}' for i, w in enumerate(ws)))

"""uso: base_aa.py c1 "a:b,a:b"  -> c1/base.mp4 (sem som), c1/voz.wav, c1/ws.json, c1/info.json"""
import json, subprocess, sys, glob, numpy as np, soundfile as sf
R = '/tmp/work/aa/'; c = R + sys.argv[1] + '/'; import os; os.makedirs(c, exist_ok=True)
SEGS = [tuple(map(float, s.split(':'))) for s in sys.argv[2].split(',')]
v, sr = sf.read(glob.glob(R + 'sep/*Vocals*')[0], dtype='float32'); v = v.mean(1)
h = int(0.01 * sr); e = np.sqrt(np.convolve(v ** 2, np.ones(h) / h, 'same'))[::h]; db = 20 * np.log10(e + 1e-9)
sil = db < -45
def sem_pausas(a, b, minimo=0.55, margem=0.15):
    res, ini = [], a; i, i1 = int(a * 100), int(b * 100)
    while i < i1:
        if sil[i]:
            j = i
            while j < i1 and sil[j]: j += 1
            if (j - i) / 100 >= minimo and i > int(a * 100) and j < i1:
                res.append((ini, i / 100 + margem)); ini = j / 100 - margem
            i = j
        else: i += 1
    res.append((ini, b)); return [(round(x, 3), round(y, 3)) for x, y in res if y - x > 0.1]
subs = [p for a, b in SEGS for p in sem_pausas(a, b)]
W = [w for s in json.load(open(R + 't1.json')) for w in s['w']]
ws, acc, mp = [], 0.0, []
for a, b in subs:
    for w, s, en in W:
        if en > a + 0.05 and s < b - 0.02 and (not ws or abs(acc + max(s, a) - a - ws[-1][1]) > 0.02):
            ws.append([w, round(acc + max(s, a) - a, 3), round(acc + min(en, b) - a, 3)])
    mp.append([a, b, round(acc, 3)]); acc += b - a
# remove duplicatas de palavra que atravessa um corte
out = []
for w in ws:
    if out and w[0] == out[-1][0] and w[1] - out[-1][2] < 0.05: continue
    out.append(w)
json.dump(out, open(c + 'ws.json', 'w'), ensure_ascii=False)
json.dump({'dur': round(acc, 3), 'subs': subs, 'map': mp}, open(c + 'info.json', 'w'))
f = int(0.012 * sr); parts = []
for a, b in subs:
    p = v[int(a * sr):int(b * sr)].copy(); r = np.linspace(0, 1, f); p[:f] *= r; p[-f:] *= r[::-1]; parts.append(p)
sf.write(c + 'voz_raw.wav', np.concatenate(parts), sr)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c + 'voz_raw.wav', '-af', 'highpass=f=80,afftdn=nf=-30:nr=8', '-ar', '48000', '-ac', '2', c + 'voz.wav'], check=True)
# vídeo: cada trecho com zoom alternado (1,00 / 1,08) para esconder o corte, aproximação lenta dentro do trecho
lst = []
for n, (a, b) in enumerate(subs):
    k0 = 1.0 if n % 2 == 0 else 1.08; d = b - a; z = f"({k0}+0.03*t/{d:.3f})"
    o = c + f'p{n:03d}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', R + 'src1080.mp4', '-t', f'{d:.3f}', '-an', '-vf',
                    f"scale=w='trunc(1080*{z}/2)*2':h='trunc(1920*{z}/2)*2':eval=frame,crop=1080:1920:(iw-1080)/2:(ih-1920)*0.35,setsar=1,fps=30",
                    '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-pix_fmt', 'yuv420p', o], check=True)
    lst.append(f"file '{o}'")
open(c + 'lista.txt', 'w').write('\n'.join(lst))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', c + 'lista.txt', '-vf', 'tpad=stop_mode=clone:stop_duration=3,eq=contrast=1.03:saturation=1.05',
                '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', '-pix_fmt', 'yuv420p', c + 'base.mp4'], check=True)
print(sys.argv[1], 'dur', round(acc, 2), 'pedaços', len(subs))
print(' '.join(f'{i}:{w[0]}@{w[1]}' for i, w in enumerate(out)))

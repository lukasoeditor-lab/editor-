"""uso: base_w6.py c1 "0008:a:b,0013:a:b" [lofi "0008:a:b,..."] -> c1/base.mp4, voz.wav, ws.json, info.json, lofi.json"""
import json, subprocess, sys, glob, os, numpy as np, soundfile as sf
R = '/tmp/work/w6/'; c = R + sys.argv[1] + '/'; os.makedirs(c, exist_ok=True)
parse = lambda s: [(x.split(':')[0], float(x.split(':')[1]), float(x.split(':')[2])) for x in s.split(',') if x]
SEGS = parse(sys.argv[2]); LOFI_SRC = parse(sys.argv[3]) if len(sys.argv) > 3 else []
V, SIL, WD = {}, {}, {}
for f in {s[0] for s in SEGS}:
    mixo = f.endswith('m'); g = f.rstrip('m')   # 'm' = áudio original completo (louvor), sem legenda automática
    v, sr = sf.read(R + g + '/a44.wav' if mixo else glob.glob(R + g + '/sep/*Vocals*')[0], dtype='float32'); v = v.mean(1); V[f] = v
    h = int(0.01 * sr); e = np.sqrt(np.convolve(v ** 2, np.ones(h) / h, 'same'))[::h]; SIL[f] = 20 * np.log10(e + 1e-9) < (-200 if mixo else -45)
    WD[f] = [] if mixo else [w for s in json.load(open(R + g + '/t1.json')) for w in s['w']]
def sem_pausas(f, a, b, minimo=0.55, margem=0.15):
    sil = SIL[f]; res, ini = [], a; i, i1 = int(a * 100), min(int(b * 100), len(sil))
    while i < i1:
        if sil[i]:
            j = i
            while j < i1 and sil[j]: j += 1
            if (j - i) / 100 >= minimo and i > int(a * 100) and j < i1:
                res.append((ini, i / 100 + margem)); ini = j / 100 - margem
            i = j
        else: i += 1
    res.append((ini, b)); return [(f, round(x, 3), round(y, 3)) for x, y in res if y - x > 0.1]
subs = [p for f, a, b in SEGS for p in sem_pausas(f, a, b)]
ws, acc, mp = [], 0.0, []
for f, a, b in subs:
    for w, s, en in WD[f]:
        if en > a + 0.05 and s < b - 0.02 and (not ws or abs(acc + max(s, a) - a - ws[-1][1]) > 0.02):
            ws.append([w, round(acc + max(s, a) - a, 3), round(acc + min(en, b) - a, 3)])
    mp.append([f, a, b, round(acc, 3)]); acc += b - a
out = []
for w in ws:
    if out and w[0] == out[-1][0] and w[1] - out[-1][2] < 0.05: continue
    out.append(w)
json.dump(out, open(c + 'ws.json', 'w'), ensure_ascii=False)
json.dump({'dur': round(acc, 3), 'subs': subs, 'map': mp}, open(c + 'info.json', 'w'))
def T(f, t):
    for g, a, b, o in mp:
        if g == f and a - 1e-6 <= t <= b + 1e-6: return t - a + o
    return min((o for g, a, b, o in mp if g == f and a > t), default=acc)
sr = 44100; fd = int(0.012 * sr); parts = []
for f, a, b in subs:
    p = V[f][int(a * sr):int(b * sr)].copy(); r = np.linspace(0, 1, fd); p[:fd] *= r; p[-fd:] *= r[::-1]; parts.append(p)
voz = np.concatenate(parts); sf.write(c + 'voz_raw.wav', voz, sr)
LOFI = [(round(T(f, a), 3), round(T(f, b), 3)) for f, a, b in LOFI_SRC]
if LOFI:
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c + 'voz_raw.wav', '-af', 'highpass=f=450,lowpass=f=2800,highpass=f=450,lowpass=f=2800,asoftclip=type=tanh:param=1.6,volume=5dB', c + 'voz_lofi.wav'], check=True)
    lo, _ = sf.read(c + 'voz_lofi.wav', dtype='float32'); lo = lo[:len(voz)]
    m = np.zeros(len(voz), np.float32)
    for a, b in LOFI: m[int(a * sr):int(b * sr)] = 1
    k = int(0.03 * sr); m = np.convolve(m, np.ones(k) / k, 'same'); voz = voz * (1 - m) + lo * m
voz = np.concatenate([voz, np.zeros(int(1.8 * sr), np.float32)])
sf.write(c + 'voz_mix.wav', voz, sr)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c + 'voz_mix.wav', '-af', 'highpass=f=80,afftdn=nf=-30:nr=8', '-ar', '48000', '-ac', '2', c + 'voz.wav'], check=True)
json.dump(LOFI, open(c + 'lofi.json', 'w'))
lst = []
for n, (f, a, b) in enumerate(subs):
    o = c + f'p{n:03d}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', R + 'dl/' + f.rstrip('m') + '.mp4', '-t', f'{b - a:.3f}', '-an', '-vf',
                    'fps=30,hqdn3d=1.5:1.5:3:3,scale=1080:1920:flags=lanczos,unsharp=5:5:0.7:5:5:0,eq=contrast=1.04:saturation=1.06:brightness=0.01,setsar=1',
                    '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-pix_fmt', 'yuv420p', o], check=True)
    lst.append(f"file '{o}'")
open(c + 'lista.txt', 'w').write('\n'.join(lst))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', c + 'lista.txt', '-vf', 'tpad=stop_mode=clone:stop_duration=1.8',
                '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-pix_fmt', 'yuv420p', c + 'base.mp4'], check=True)
print(sys.argv[1], 'dur', round(acc, 2), 'pedaços', len(subs), 'lofi', LOFI)
print(' '.join(f'{i}:{w[0]}@{w[1]}' for i, w in enumerate(out)))

import json, subprocess, numpy as np, soundfile as sf
R = '/tmp/work/va/'; c = R + 'c/'; import os; os.makedirs(c, exist_ok=True)
SEGS = [(5.95, 10.35), (11.95, 33.4)]
# palavras (texto corrigido, início/fim aproximados da transcrição da mistura)
WS = [('Encontrou', 5.5, 6.9), ('um', 6.9, 7.2), ('homem', 7.2, 7.5), ('que', 7.5, 7.72), ('se', 7.72, 7.94), ('cortava', 7.94, 8.52), ('com', 8.52, 8.9), ('pedras.', 8.9, 10.02),
      ('A', 11.66, 12.62), ('sociedade', 12.62, 13.58), ('o', 13.58, 13.76), ('rejeitava.', 13.76, 15.16),
      ('Mas', 15.0, 16.34), ('onde', 16.34, 16.64), ('Jesus', 16.64, 17.18), ('chega...', 17.18, 17.98),
      ('Onde', 17.98, 19.7), ('Jesus', 19.7, 22.14), ('chega,', 22.14, 22.86), ('há', 22.86, 23.02), ('mudança', 23.02, 23.58), ('de', 23.58, 23.9), ('vida!', 23.9, 24.76),
      ('Onde', 24.76, 25.82), ('Jesus', 25.82, 26.22), ('chega,', 26.22, 26.78), ('há', 26.78, 27.4), ('transformação!', 27.4, 28.8),
      ('Há', 28.8, 31.04), ('libertação!', 31.04, 32.92)]
VOC = R + 'sep/audio_(Vocals)_UVR-MDX-NET-Voc_FT.wav'
import glob
d = glob.glob(R + 'dere/*No Reverb*'); VOZ = d[0] if d else VOC
v, sr = sf.read(VOC, dtype='float32'); v = v.mean(1) if v.ndim > 1 else v
hop = sr // 100; rms = np.sqrt(np.convolve(v ** 2, np.ones(hop) / hop, 'same'))[::hop]
def onset(s, e):
    a, b = int(s * 100), max(int(s * 100) + 1, int((e - 0.1) * 100))
    seg = rms[a:int(e * 100)]
    if len(seg) == 0: return s
    thr = max(seg.max() * 0.35, 1e-4)
    for k in range(a, b):
        if rms[k] > thr: return k / 100
    return s
W = []
for w, s, e in WS:
    o = onset(s, e) if e - s > 0.45 else s
    W.append([w, round(o, 3), e])
# remapeia para a linha do tempo da saída
ws, acc = [], 0
for x, y in SEGS:
    for w, a, b in W:
        if x <= a < y: ws.append([w, round(a - x + acc, 3), round(min(b, y) - x + acc, 3)])
    acc += y - x
json.dump(ws, open(c + 'ws.json', 'w'), ensure_ascii=False)
for w in ws: print(w)
# voz
vv, sr2 = sf.read(VOZ, dtype='float32'); vv = vv.mean(1) if vv.ndim > 1 else vv
f = int(0.012 * sr2); parts = []
for x, y in SEGS:
    p = vv[int(x * sr2):int(y * sr2)].copy(); r = np.linspace(0, 1, f); p[:f] *= r; p[-f:] *= r[::-1]; parts.append(p)
sf.write(c + 'voz_raw.wav', np.concatenate(parts), sr2)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c + 'voz_raw.wav', '-af', 'highpass=f=80,afftdn=nf=-25,equalizer=f=3000:t=q:w=1:g=2', '-ar', '48000', c + 'voz.wav'], check=True)
# vídeo: recorte 9:16 em volta dele + melhora de qualidade e brilho
ENH = 'hqdn3d=1.5:1.5:4:4,scale=1080:1920:flags=lanczos,eq=brightness=0.045:contrast=1.06:saturation=1.1:gamma=1.1,unsharp=5:5:0.7:3:3:0.3'
fc = []; cat = ''
for n, (x, y) in enumerate(SEGS):
    fc.append(f'[0:v]trim={x:.3f}:{y:.3f},setpts=PTS-STARTPTS,fps=30,crop=360:640:90:144,{ENH}[v{n}]'); cat += f'[v{n}]'
fc.append(f'{cat}concat=n={len(SEGS)}:v=1:a=0[out]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', R + 'src.mp4', '-filter_complex', ';'.join(fc), '-map', '[out]', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', c + 'base.mp4'], check=True)
json.dump({'dur': round(acc, 3)}, open(c + 'info.json', 'w'))
print('dur', round(acc, 2))

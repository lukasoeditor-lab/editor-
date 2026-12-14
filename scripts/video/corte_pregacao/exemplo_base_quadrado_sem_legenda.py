import json, subprocess, numpy as np, soundfile as sf
R = '/tmp/work/rs/'
S = json.load(open(R + 't.json'))
W = [[w[0].strip(), w[1], w[2]] for s in S for w in s['w']]
FIX = {'arrupiado': 'arrepiado', 'circo': 'ciclo', 'raposa,': 'Raposa,', 'brasileiro': 'brasileiros', 'estado': 'estados', 'irmão': 'irmão!'}
out = []
i = 0
while i < len(W):
    w, a, b = W[i]
    if 15.0 < a < 17.5: i += 1; continue                      # "neste ano de 2000" (frase interrompida) sai
    if a > 129.3: break                                          # termina em "colocou"
    if w == 'poder' and W[i + 1][0] == 'estar': out.append(['potestades', a, W[i + 1][2]]); i += 2; continue
    if w == 'fundo': w = 'mundo'
    if w == 'puxar' and W[i + 1][0] == 'cismo': out.append(['puxa-saquismo', a, W[i + 1][2]]); i += 2; continue
    if w == 'bem' and W[i + 1][0] == 'aventurado': out.append(['bem-aventurado', a, W[i + 1][2]]); i += 2; continue
    if w == 'estou' and W[i - 1][0] == 'eu' and a < 20: w = 'tô'
    out.append([FIX.get(w, w), a, b]); i += 1
# trechos: corta pausas > 0,6 s
segs = []; s0 = max(0, out[0][1] - 0.2); prev = out[0][2]
for w, a, b in out[1:]:
    if a - prev > 0.6:
        segs.append((s0, prev + 0.22)); s0 = a - 0.18
    prev = b
segs.append((s0, prev + 0.35))
# remapeia palavras
ws = []; acc = 0; k = 0
for (x, y) in segs:
    for w, a, b in out:
        if x <= a < y: ws.append([w, round(a - x + acc, 3), round(min(b, y) - x + acc, 3)])
    acc += y - x
json.dump(ws, open(R + 'c/ws.json', 'w'), ensure_ascii=False)
print(len(segs), 'trechos', round(acc, 2), 's', len(ws), 'palavras')
# voz
v, sr = sf.read(R + 'dere/audio_(Vocals)_UVR-MDX-NET-Voc_FT_(No Reverb)_UVR-DeEcho-DeReverb.wav', dtype='float32')
v = v.mean(1) if v.ndim > 1 else v
parts = []
f = int(0.012 * sr)
for x, y in segs:
    p = v[int(x * sr):int(y * sr)].copy(); r = np.linspace(0, 1, f); p[:f] *= r; p[-f:] *= r[::-1]; parts.append(p)
sf.write(R + 'c/voz_raw.wav', np.concatenate(parts), sr)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', R + 'c/voz_raw.wav', '-af', 'highpass=f=80,afftdn=nf=-25,equalizer=f=3000:t=q:w=1:g=2', '-ar', '48000', R + 'c/voz.wav'], check=True)
# vídeo: quadrado do meio (sem a legenda queimada) sobre fundo desfocado
fc = []; cat = ''
for n, (x, y) in enumerate(segs):
    fc.append(f'[0:v]trim={x:.3f}:{y:.3f},setpts=PTS-STARTPTS,fps=30,crop=480:480:0:95[q{n}];'
              f'color=black:s=1080x1920:r=30:d={y - x:.3f}[bb{n}];'
              f'[q{n}]scale=1080:1080:flags=lanczos,unsharp=5:5:0.6[s{n}];[bb{n}][s{n}]overlay=0:250:shortest=1[v{n}]')
    cat += f'[v{n}]'
fc.append(f'{cat}concat=n={len(segs)}:v=1:a=0[out]')
open(R + 'c/fc.txt', 'w').write(';'.join(fc))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', R + 'src.mp4', '-filter_complex_script', R + 'c/fc.txt', '-map', '[out]', '-c:v', 'libx264', '-crf', '17',
                '-pix_fmt', 'yuv420p', R + 'c/base.mp4'], check=True)
json.dump({'dur': round(acc, 3), 'segs': segs}, open(R + 'c/info.json', 'w'))

"""Pr. Wilton (trecho de celular 3:4): voz sem pausas longas, quadro vertical 9:16 seguindo o rosto do pregador."""
import json, subprocess, sys
import numpy as np, cv2
from pathlib import Path
G = Path(sys.argv[1]); OUT = G / 'prep'; OUT.mkdir(exist_ok=True)
A0, A1 = float(sys.argv[2]), float(sys.argv[3])          # trecho da fonte usado
W = json.load(open(G / 'words_sync.json'))
SR = 44100
V = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(next((G / 'sepj').glob('*Vocals*.wav'))), '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                                 capture_output=True).stdout, np.float32).reshape(-1, 2)
mono = np.abs(V).mean(1); hop = SR // 100
rms = np.sqrt(np.convolve(mono ** 2, np.ones(hop) / hop, 'same'))[::hop]
voz = rms > np.percentile(rms, 95) * 0.08
def sem_pausas(a, b, minimo=0.70, margem=0.15):
    i0, i1 = int(a * 100), int(b * 100); v = voz[i0:i1]
    out, ini, k = [], a, 0
    while k < len(v):
        if not v[k]:
            k2 = k
            while k2 < len(v) and not v[k2]: k2 += 1
            if (k2 - k) / 100 >= minimo and 0 < k and k2 < len(v):
                # a pausa só sai se nenhuma palavra cair dentro dela
                p0, p1 = (i0 + k) / 100 + margem, (i0 + k2) / 100 - margem
                if not any(w[1] < p1 and w[2] > p0 for w in W):
                    out.append([ini, p0]); ini = p1
            k = k2
        else: k += 1
    out.append([ini, b])
    return [[round(x, 3), round(y, 3)] for x, y in out if y - x > 0.08]
subs = sem_pausas(A0, A1)
def remap(t):
    acc = 0.0
    for a, b in subs:
        if t < b: return acc + max(t - a, 0.0)
        acc += b - a
    return acc - 0.05
DUR = sum(b - a for a, b in subs)
ws = [[w, round(remap(t0), 3), k] for k, (w, t0, t1) in enumerate(W) if A0 <= t0 < A1]
print('cortes', len(subs) - 1, 'pausas,', round(A1 - A0 - DUR, 2), 's tirados; duração', round(DUR, 2))
# posição x a 4 quadros/s: prefira rastrear_pessoa.py (corpo, MediaPipe) gravando xs.npy antes; o rosto (haar) abaixo é o reserva
# rosto: posição x a 4 quadros/s, suavizada (~1,5 s) para o quadro andar devagar, sem tremer
if not (G / 'xs.npy').exists():
    det = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    det2 = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_profileface.xml')
    # lê o vídeo de uma vez a 4 quadros/s, em 360 px de largura (pular com seek é lento em vídeo de celular)
    Wd = 360; Hd = int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0',
                     str(G / 'src.mp4')], capture_output=True, text=True).stdout.strip().split(',')[1]) * Wd // int(subprocess.run(['ffprobe', '-v', 'error',
                     '-select_streams', 'v:0', '-show_entries', 'stream=width', '-of', 'csv=p=0', str(G / 'src.mp4')], capture_output=True, text=True).stdout.strip())
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(G / 'src.mp4'), '-vf', f'fps=4,scale={Wd}:{Hd}', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'],
                         capture_output=True).stdout
    F = np.frombuffer(raw, np.uint8)[: (len(raw) // (Wd * Hd)) * Wd * Hd].reshape(-1, Hd, Wd)
    xs, last = [], 0.5
    for g in F:
        H = Hd
        fs = list(det.detectMultiScale(g, 1.1, 5, minSize=(24, 24))) + list(det2.detectMultiScale(g, 1.1, 5, minSize=(24, 24))) + \
             [(Wd - x - w, y, w, h) for x, y, w, h in det2.detectMultiScale(cv2.flip(g, 1), 1.1, 5, minSize=(24, 24))]
        # só rosto grande (o pregador está perto da câmera); entre os grandes, o mais perto de onde ele estava
        fs = [r for r in fs if r[1] < H * 0.6 and r[2] >= 0.09 * Wd]
        if fs:
            big = max(r[2] for r in fs); fs = [r for r in fs if r[2] >= 0.7 * big]
            x, y, w, h = min(fs, key=lambda r: abs((r[0] + r[2] / 2) / Wd - last)); last = (x + w / 2) / Wd
        xs.append(last)
    np.save(G / 'xs.npy', np.array(xs))
xs = np.load(G / 'xs.npy')
def suave(x, sig):
    x = np.array(x, float); k_ = np.arange(-3 * sig, 3 * sig + 1); g = np.exp(-k_ ** 2 / (2 * sig ** 2)); g /= g.sum()
    return np.convolve(np.pad(x, (len(k_) // 2, len(k_) // 2), mode='edge'), g, 'valid')
xsm = suave(xs, 6)
w0, h0 = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0',
                                  str(G / 'src.mp4')], capture_output=True, text=True).stdout.strip().split(','))
cw = int(h0 * 9 / 16) // 2 * 2
cmds = '\n'.join(f"{i / 4:.2f} crop x {int(min(max(v * w0 - cw / 2, 0), w0 - cw))};" for i, v in enumerate(xsm))
(G / 'crop.cmd').write_text(cmds)
x0 = int(min(max(xsm[0] * w0 - cw / 2, 0), w0 - cw))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(G / 'src.mp4'), '-map', '0:v:0', '-vf',
                f"fps=30,sendcmd=f={G / 'crop.cmd'},crop={cw}:{h0}:{x0}:0,scale=1080:1920:flags=lanczos,setsar=1",
                '-an', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-pix_fmt', 'yuv420p', str(G / 'vert.mp4')], check=True)
fc = '[0:v:0]split=%d%s;' % (len(subs), ''.join(f'[a{k}]' for k in range(len(subs)))) if len(subs) > 1 else '[0:v:0]null[a0];'
fc += ';'.join(f"[a{k}]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{k}]" for k, (a, b) in enumerate(subs))
fc += ';' + ''.join(f'[v{k}]' for k in range(len(subs))) + f'concat=n={len(subs)}:v=1:a=0[vo]'
(OUT / 'fc.txt').write_text(fc)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(G / 'vert.mp4'), '-filter_complex_script', str(OUT / 'fc.txt'), '-map', '[vo]', '-an',
                '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-pix_fmt', 'yuv420p', str(OUT / 'base.mp4')], check=True)
partes = []; f = int(0.012 * SR)
for a, b in subs:
    seg = V[int(a * SR):int(b * SR)].copy(); seg[:f] *= np.linspace(0, 1, f)[:, None]; seg[-f:] *= np.linspace(1, 0, f)[:, None]; partes.append(seg)
(OUT / 'voz.f32').write_bytes(np.concatenate(partes).astype(np.float32).tobytes())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', str(OUT / 'voz.f32'), '-af',
                'highpass=f=80,afftdn=nf=-30:nr=10,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-16:TP=-1.5:LRA=8',
                '-ar', '48000', str(OUT / 'voz.wav')], check=True)
json.dump({'dur': DUR, 'subs': subs, 'ws': ws}, open(OUT / 'pecas.json', 'w'), ensure_ascii=False)
print('ok')

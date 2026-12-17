import json, subprocess, numpy as np, cv2, soundfile as sf, mediapipe as mp, glob, os
from mediapipe.tasks.python import vision, BaseOptions
R = '/tmp/work/ep2/'; c = R + 'c/'
SEGS = [(0.0, 77.8)]
SR = 44100
def run(*a): subprocess.run([str(x) for x in a], check=True, capture_output=True)
if not os.path.exists(R + 'cfr.mp4'):
    run('ffmpeg', '-v', 'error', '-y', '-i', R + 'dl/src.mp4', '-vf', 'fps=30', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-an', R + 'cfr.mp4')
if not glob.glob(R + 'sep/*Vocals*'):
    run('ffmpeg', '-v', 'error', '-y', '-i', R + 'dl/src.mp4', '-vn', '-ac', '2', '-ar', SR, R + 'a44.wav')
    run('audio-separator', R + 'a44.wav', '-m', 'UVR-MDX-NET-Voc_FT.onnx', '--model_file_dir', '/tmp/work/models', '--output_dir', R + 'sep', '--single_stem', 'Vocals', '--output_format', 'WAV')
V, sr = sf.read(glob.glob(R + 'sep/*Vocals*')[0], dtype='float32'); V = V if V.ndim > 1 else V[:, None].repeat(2, 1)
LOFI = [(2.22, 11.62), (67.88, 72.85)]
if not os.path.exists(R + 'lofi.wav'):
    sf.write(R + 'stem.wav', V, sr)
    run('ffmpeg', '-v', 'error', '-y', '-i', R + 'stem.wav', '-af', 'highpass=f=450,lowpass=f=2800,highpass=f=450,lowpass=f=2800,asoftclip=type=tanh:param=1.6,volume=5dB', R + 'lofi.wav')
Lf, _ = sf.read(R + 'lofi.wav', dtype='float32'); Lf = Lf[:len(V)]
Vc = V.copy()
for a_, b_ in LOFI:
    i0, i1 = int(a_ * sr), int(b_ * sr); r_ = int(0.03 * sr)
    w = np.ones(i1 - i0, np.float32); w[:r_] = np.linspace(0, 1, r_); w[-r_:] = np.linspace(1, 0, r_)
    Vc[i0:i1] = V[i0:i1] * (1 - w[:, None]) + Lf[i0:i1] * w[:, None]
mono = np.abs(V).mean(1); hop = sr // 100
rms = np.sqrt(np.convolve(mono ** 2, np.ones(hop) / hop, 'same'))[::hop]
voz = rms > np.percentile(rms, 95) * 0.05
def sem_pausas(a, b, minimo=0.7, margem=0.25):
    i0, i1 = int(a * 100), int(b * 100); v = voz[i0:i1]
    res, ini, k = [], a, 0
    while k < len(v):
        if not v[k]:
            k2 = k
            while k2 < len(v) and not v[k2]: k2 += 1
            if (k2 - k) / 100 >= minimo and 0 < k and k2 < len(v):
                res.append([ini, (i0 + k) / 100 + margem]); ini = (i0 + k2) / 100 - margem
            k = k2
        else: k += 1
    res.append([ini, b])
    return [[round(x, 3), round(y, 3)] for x, y in res if y - x > 0.08]
subs = [p for a, b in SEGS for p in sem_pausas(a, b)]
FIX = {76: 'mais', 82: 'É', 83: 'ou não', 84: 'é?', 97: 'gritou:', 100: 'mim!', 136: 'disse:', 137: 'é,', 178: 'disse:', 179: 'ai', 181: 'mim!', 182: 'Ai', 184: 'mim!', 48: 'assim:', 52: 'miserável,'}
S = json.load(open(R + 't1.json')); W = [w for s in S for w in s['w']]
ws, acc = [], 0.0
for a, b in subs:
    for i, (w, s, e) in enumerate(W):
        if e > a + 0.05 and s < b - 0.02 and not any(x[3] == i for x in ws):
            txt = FIX.get(i, w.strip())
            if txt: ws.append([txt, round(acc + max(s - a, 0.0), 3), round(acc + min(e, b) - a, 3), i])
    acc += b - a
DUR = acc
json.dump(ws, open(c + 'ws.json', 'w'), ensure_ascii=False)
f = int(0.012 * sr); parts = []
for a, b in subs:
    p = Vc[int(a * sr):int(b * sr)].copy(); r = np.linspace(0, 1, f)[:, None]; p[:f] *= r; p[-f:] *= r[::-1]; parts.append(p)
sf.write(c + 'voz_raw.wav', np.concatenate(parts), sr)
run('ffmpeg', '-v', 'error', '-y', '-i', c + 'voz_raw.wav', '-af', 'highpass=f=80,afftdn=nf=-30:nr=8', '-ar', 48000, c + 'voz.wav')
# rastreio suave
cxf = c + 'face.npy'
if not os.path.exists(cxf):
    cap = cv2.VideoCapture(R + 'cfr.mp4'); W_ = int(cap.get(3))
    lm = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path='/tmp/work/pose.task'), running_mode=vision.RunningMode.IMAGE, num_poses=1))
    xs = []; last = (W_ / 2, 300.0); i = 0
    while True:
        ok, fr = cap.read()
        if not ok: break
        if i % 3 == 0:
            r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(cv2.resize(fr, (960, 540)), cv2.COLOR_BGR2RGB)))
            if r.pose_landmarks:
                p = r.pose_landmarks[0]; last = (p[0].x * W_, p[0].y * 1080)
        xs.append(last); i += 1
    np.save(cxf, np.array(xs))
F = np.load(cxf); T = np.arange(len(F)) / 30
def suave(v, k): return np.convolve(np.pad(v, k, mode='edge'), np.ones(2 * k + 1) / (2 * k + 1), 'valid')
def rampa(t, a, b, d=0.18): return np.clip((t - a) / d, 0, 1) * np.clip((b - t) / d, 0, 1)
fx_r, fy_r = suave(F[:, 0], 6), suave(F[:, 1], 6)        # gancho: acompanha rápido
fx_l, fy_l = suave(F[:, 0], 30), suave(F[:, 1], 30)      # resto: suave
mix = np.clip((T - 7.0) / 1.0, 0, 1) * (1 - 0.6 * (rampa(T, 41.6, 43.6, 0.5) + rampa(T, 71.9, 77.8, 0.5)).clip(0, 1))  # volta a acompanhar no 'ai de mim'                     # passa do rápido para o suave depois do gancho
fx = fx_r * (1 - mix) + fx_l * mix; fy = fy_r * (1 - mix) + fy_l * mix
esc = 1.0 - 0.20 * np.clip(T / 7.4, 0, 1) * (T < 7.6)   # punch-in gradual no gancho
esc = esc - 0.10 * rampa(T, 9.3, 11.9)                    # "você percebe o quanto você é pecador"
esc = esc - 0.12 * rampa(T, 29.4, 30.9)                   # "mais orgulhoso ele fica"
esc = esc - 0.12 * rampa(T, 41.9, 43.3)                   # "ai de mim"
esc = esc - 0.14 * rampa(T, 72.3, 73.2)                   # "ai de mim"
esc = esc - 0.16 * np.clip((T - 76.7) / 0.5, 0, 1)        # "ai de mim" final
CONG = 999
CW0, CH0 = 540, 960
ENH = 'scale=1080:1920:flags=lanczos,eq=brightness=0.02:contrast=1.05:saturation=1.08,unsharp=5:5:0.6:3:3:0.2'
cap = cv2.VideoCapture(R + 'cfr.mp4')
pp = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{CW0}x{CH0}', '-r', '30', '-i', '-', '-vf', ENH, '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', c + 'crop.mp4'], stdin=subprocess.PIPE)
i = 0
while True:
    ok, fr = cap.read()
    if not ok: break
    if i / 30 <= CONG: ultimo = fr
    else: fr = ultimo
    j = min(i, len(F) - 1); s_ = esc[j]; cw, ch = CW0 * s_, CH0 * s_
    x0 = float(np.clip(fx[j] - cw / 2, 330, 1715 - cw)); y0 = float(np.clip(fy[j] - ch * 0.30, 0, 1080 - ch))
    M = np.float32([[CW0 / cw, 0, -x0 * CW0 / cw], [0, CH0 / ch, -y0 * CH0 / ch]])
    out = cv2.warpAffine(fr, M, (CW0, CH0), flags=cv2.INTER_LANCZOS4)
    pb = max([float(np.clip((T[j] - a_ + 0.12) / 0.12, 0, 1) * np.clip((b_ + 0.12 - T[j]) / 0.12, 0, 1)) for a_, b_ in LOFI])
    if pb > 0:
        g = cv2.cvtColor(cv2.cvtColor(out, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
        out = cv2.addWeighted(out, 1 - pb, g, pb, 0)
    pp.stdin.write(np.ascontiguousarray(out).tobytes()); i += 1
pp.stdin.close(); pp.wait()
fc = []; cat = ''
for n_, (x, y) in enumerate(subs):
    fc.append(f'[0:v]trim={x:.3f}:{y:.3f},setpts=PTS-STARTPTS[v{n_}]'); cat += f'[v{n_}]'
fc.append(f'{cat}concat=n={len(subs)}:v=1:a=0,tpad=stop_mode=clone:stop_duration=3[out]')
open(c + 'fc.txt', 'w').write(';'.join(fc))
run('ffmpeg', '-v', 'error', '-y', '-i', c + 'crop.mp4', '-filter_complex_script', c + 'fc.txt', '-map', '[out]', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', c + 'base.mp4')
json.dump({'dur': round(DUR, 3), 'subs': subs}, open(c + 'info.json', 'w'))
print('ok', round(DUR, 2), len(subs), 'pedaços')

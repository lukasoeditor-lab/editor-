import json, subprocess, numpy as np, cv2, soundfile as sf, mediapipe as mp, glob
from mediapipe.tasks.python import vision, BaseOptions
R = '/tmp/work/lf/'; c = R + 'c/'; import os; os.makedirs(c, exist_ok=True)
SEGS = [(0.0, 28.85), (33.05, 34.9)]
Wm = json.load(open(R + 'w_mix.json'))
FIX = {8: 'sério', 10: None, 64: 'igreja.', 67: 'igreja...'}
KEEP = list(range(0, 68)) + list(range(83, 92))
W = []
for i in KEEP:
    w, a, b = Wm[i]
    if i in FIX:
        if FIX[i] is None: continue
        w = FIX[i]
    W.append([w, a, b, i])
ws, acc = [], 0
for x, y in SEGS:
    for w, a, b, i in W:
        if x <= a < y: ws.append([w, round(a - x + acc, 3), round(min(b, y) - x + acc, 3), i])
    acc += y - x
json.dump(ws, open(c + 'ws.json', 'w'), ensure_ascii=False)
DUR = acc
# voz
v, sr = sf.read(glob.glob(R + 'sep/*Vocals*')[0], dtype='float32'); v = v.mean(1) if v.ndim > 1 else v
v = np.concatenate([v, np.zeros(sr)])
f = int(0.012 * sr); parts = []
for x, y in SEGS:
    p = v[int(x * sr):int(y * sr)].copy(); r = np.linspace(0, 1, f); p[:f] *= r; p[-f:] *= r[::-1]; parts.append(p)
sf.write(c + 'voz_raw.wav', np.concatenate(parts), sr)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c + 'voz_raw.wav', '-af', 'highpass=f=80,afftdn=nf=-25,equalizer=f=3000:t=q:w=1:g=2', '-ar', '48000', c + 'voz.wav'], check=True)
# rastreio do pregador (x do tronco), suavizado
cap = cv2.VideoCapture(R + 'cfr.mp4'); W_, H_ = int(cap.get(3)), int(cap.get(4))
lm = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path='/tmp/work/pose.task'), running_mode=vision.RunningMode.IMAGE, num_poses=1))
xs = []; last = W_ / 2
while True:
    ok, fr = cap.read()
    if not ok: break
    r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)))
    if r.pose_landmarks:
        p = r.pose_landmarks[0]; last = np.mean([p[k].x for k in (11, 12, 23, 24)]) * W_
    xs.append(last)
xs = np.array(xs); k = 45; xs = np.convolve(np.pad(xs, k, mode='edge'), np.ones(2 * k + 1) / (2 * k + 1), 'valid')
CW, CH = 344, 612; Y0 = H_ - CH - 6
cx = np.clip(xs - CW / 2, 0, W_ - CW).astype(int)
np.save(c + 'cx.npy', cx)
# recorte quadro a quadro + melhora
ENH = 'hqdn3d=1.5:1.5:4:4,scale=1080:1920:flags=lanczos,eq=brightness=0.04:contrast=1.06:saturation=1.1:gamma=1.08,unsharp=5:5:0.7:3:3:0.3'
cap = cv2.VideoCapture(R + 'cfr.mp4'); n = len(cx)
pp = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{CW}x{CH}', '-r', '30', '-i', '-', '-vf', ENH, '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', c + 'crop.mp4'], stdin=subprocess.PIPE)
i = 0; lastf = None
while True:
    ok, fr = cap.read()
    if not ok: break
    lastf = fr[Y0:Y0 + CH, cx[i]:cx[i] + CW]; pp.stdin.write(np.ascontiguousarray(lastf).tobytes()); i += 1
pp.stdin.close(); pp.wait()
fc = []; cat = ''
for n_, (x, y) in enumerate(SEGS):
    fc.append(f'[0:v]trim={x:.3f}:{y:.3f},setpts=PTS-STARTPTS[v{n_}]'); cat += f'[v{n_}]'
fc.append(f'{cat}concat=n={len(SEGS)}:v=1:a=0,tpad=stop_mode=clone:stop_duration=2[out]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c + 'crop.mp4', '-filter_complex', ';'.join(fc), '-map', '[out]', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', c + 'base.mp4'], check=True)
json.dump({'dur': round(DUR, 3)}, open(c + 'info.json', 'w'))
print('dur', round(DUR, 2), len(ws), 'palavras')

import json, subprocess, numpy as np, cv2, soundfile as sf, mediapipe as mp, glob, os
from mediapipe.tasks.python import vision, BaseOptions
R = '/tmp/work/wsx/'; c = R + 'c/'; os.makedirs(c, exist_ok=True)
O = 7.0355  # início do corte enviado dentro de long.mp4
CL = [(2.85, 4.15), (5.95, 7.08), (8.1, 11.6), (35.45, 37.95), (38.45, 40.75), (42.55, 43.3), (44.15, 50.5),
      (58.08, 61.45), (63.42, 67.0), (67.62, 72.95), (74.25, 76.15), (77.72, 79.4), (79.82, 94.88)]
SEGS = [(a + O, b + O) for a, b in CL]
W = json.load(open(R + 'w_long.json'))
FIX = {'cessa': None}
ws, acc = [], 0
for (x, y), (cx_, cy_) in zip(SEGS, CL):
    for w, a, b in W:
        if cx_ - 0.05 <= a < cy_ and a >= -1:
            ws.append([w, round(a - cx_ + acc, 3), round(min(b, cy_) - cx_ + acc, 3)])
    acc += y - x
json.dump(ws, open(c + 'ws.json', 'w'), ensure_ascii=False)
v, sr = sf.read(glob.glob(R + 'sepL/*Vocals*')[0], dtype='float32'); v = v.mean(1) if v.ndim > 1 else v
f = int(0.015 * sr); parts = []
for x, y in SEGS:
    p = v[int(x * sr):int(y * sr)].copy(); r = np.linspace(0, 1, f); p[:f] *= r; p[-f:] *= r[::-1]; parts.append(p)
parts.append(np.zeros(int(2.2 * sr), np.float32))
sf.write(c + 'voz_raw.wav', np.concatenate(parts), sr)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c + 'voz_raw.wav', '-af', 'highpass=f=80,afftdn=nf=-25,equalizer=f=3000:t=q:w=1:g=1.5', '-ar', '48000', '-ac', '2', c + 'voz.wav'], check=True)
cap = cv2.VideoCapture(R + 'long.mp4'); W_, H_ = int(cap.get(3)), int(cap.get(4))
lm = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path='/tmp/work/pose.task'), running_mode=vision.RunningMode.IMAGE, num_poses=1))
xs = []; last = 1170.0; i = 0
while True:
    ok, fr = cap.read()
    if not ok: break
    if i % 3 == 0:
        r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(fr[:, 700:1700], cv2.COLOR_BGR2RGB)))
        if r.pose_landmarks:
            p = r.pose_landmarks[0]; last = 700 + np.mean([p[k].x for k in (0, 11, 12)]) * 1000
    xs.append(last); i += 1
xs = np.array(xs); k = 45; xs = np.convolve(np.pad(xs, k, mode='edge'), np.ones(2 * k + 1) / (2 * k + 1), 'valid')
CW, CH = 428, 760; Y0 = 300
cx = np.clip(xs - CW / 2, 0, W_ - CW).astype(int)
ENH = 'hqdn3d=1.5:1.5:4:4,scale=1080:1920:flags=lanczos,eq=brightness=0.02:contrast=1.05:saturation=1.06:gamma=1.04,unsharp=5:5:0.7:3:3:0.3'
cap = cv2.VideoCapture(R + 'long.mp4')
pp = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{CW}x{CH}', '-r', '30', '-i', '-', '-vf', ENH, '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', c + 'crop.mp4'], stdin=subprocess.PIPE)
i = 0
while True:
    ok, fr = cap.read()
    if not ok: break
    j = min(i, len(cx) - 1); pp.stdin.write(np.ascontiguousarray(fr[Y0:Y0 + CH, cx[j]:cx[j] + CW]).tobytes()); i += 1
pp.stdin.close(); pp.wait()
fc = []; cat = ''
for n_, (x, y) in enumerate(SEGS):
    fc.append(f'[0:v]trim={x:.3f}:{y:.3f},setpts=PTS-STARTPTS[v{n_}]'); cat += f'[v{n_}]'
fc.append(f'{cat}concat=n={len(SEGS)}:v=1:a=0,tpad=stop_mode=clone:stop_duration=2.2[out]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c + 'crop.mp4', '-filter_complex', ';'.join(fc), '-map', '[out]', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', c + 'base.mp4'], check=True)
print('dur', round(acc, 3), len(ws))

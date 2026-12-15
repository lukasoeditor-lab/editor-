import json, subprocess, numpy as np, cv2, soundfile as sf, mediapipe as mp, glob, os
from mediapipe.tasks.python import vision, BaseOptions
R = '/tmp/work/lf2/'; c = R + 'c/'; os.makedirs(c, exist_ok=True)
SEGS = [(0.85, 4.36), (10.5, 20.36), (25.1, 30.62), (36.2, 39.95), (48.29, 50.4)]
W = [["A",0.96,1.08],["oração",1.10,1.54],["é",1.56,1.9],["um",2.44,2.58],["dos",2.6,2.78],["pontos",2.78,3.1],["principais.",3.1,4.0],
 ["Segundo",10.64,10.98],["ponto,",10.98,11.42],["o",12.12,12.32],["arrependimento.",12.32,13.56],
 ["O",14.5,14.98],["arrependimento",15.0,15.54],["é",15.54,16.28],["o",16.28,16.44],["segundo",16.44,16.68],["ponto",16.68,16.98],["que",16.98,17.24],["devemos",17.24,17.98],["buscar",17.98,18.92],["diariamente.",18.92,19.92],
 ["O",25.2,25.38],["terceiro",25.4,25.82],["ponto",25.82,26.2],["é",26.2,26.44],["o",26.44,27.2],["propósito.",27.2,28.06],
 ["Você",28.26,28.7],["colocar",28.7,29.0],["um",29.0,29.22],["propósito",29.22,29.7],["na",29.7,29.86],["sua",29.86,30.08],["vida.",30.08,30.42],
 ["Permanecer",36.32,37.46],["firme",37.46,38.34],["no",38.34,38.48],["propósito",38.48,39.06],["da",39.06,39.22],["sua",39.22,39.38],["vida.",39.38,39.7],
 ["Você",48.38,48.56],["está",48.56,48.8],["seguindo",48.8,49.18],["esse",49.18,49.36],["propósito?",49.36,50.02]]
ws, acc = [], 0
for x, y in SEGS:
    for w, a, b in W:
        if x <= a < y: ws.append([w, round(a - x + acc, 3), round(min(b, y) - x + acc, 3)])
    acc += y - x
json.dump(ws, open(c + 'ws.json', 'w'), ensure_ascii=False)
v, sr = sf.read(glob.glob(R + 'sep/*Vocals*')[0], dtype='float32'); v = v.mean(1) if v.ndim > 1 else v
f = int(0.012 * sr); parts = []
for x, y in SEGS:
    p = v[int(x * sr):int(y * sr)].copy(); r = np.linspace(0, 1, f); p[:f] *= r; p[-f:] *= r[::-1]; parts.append(p)
parts.append(np.zeros(int(2.0 * sr), np.float32))
sf.write(c + 'voz_raw.wav', np.concatenate(parts), sr)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c + 'voz_raw.wav', '-af', 'highpass=f=80,afftdn=nf=-25,equalizer=f=3000:t=q:w=1:g=2', '-ar', '48000', '-ac', '2', c + 'voz.wav'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', R + 'src.mp4', '-vf', 'fps=30', '-an', '-c:v', 'libx264', '-crf', '12', R + 'cfr.mp4'], check=True)
cap = cv2.VideoCapture(R + 'cfr.mp4'); W_, H_ = int(cap.get(3)), int(cap.get(4))
lm = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path='/tmp/work/pose.task'), running_mode=vision.RunningMode.IMAGE, num_poses=1))
xs = []; last = W_ * 0.65
while True:
    ok, fr = cap.read()
    if not ok: break
    r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)))
    if r.pose_landmarks:
        p = r.pose_landmarks[0]; last = np.mean([p[k].x for k in (0, 11, 12)]) * W_
    xs.append(last)
xs = np.array(xs); k = 45; xs = np.convolve(np.pad(xs, k, mode='edge'), np.ones(2 * k + 1) / (2 * k + 1), 'valid')
CW, CH = 406, 722; Y0 = 165
cx = np.clip(xs - CW / 2, 0, W_ - CW).astype(int)
ENH = 'hqdn3d=1.5:1.5:4:4,scale=1080:1920:flags=lanczos,eq=brightness=0.04:contrast=1.06:saturation=1.1:gamma=1.08,unsharp=5:5:0.7:3:3:0.3'
cap = cv2.VideoCapture(R + 'cfr.mp4')
pp = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{CW}x{CH}', '-r', '30', '-i', '-', '-vf', ENH, '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', c + 'crop.mp4'], stdin=subprocess.PIPE)
i = 0
while True:
    ok, fr = cap.read()
    if not ok: break
    pp.stdin.write(np.ascontiguousarray(fr[Y0:Y0 + CH, cx[min(i, len(cx)-1)]:cx[min(i, len(cx)-1)] + CW]).tobytes()); i += 1
pp.stdin.close(); pp.wait()
fc = []; cat = ''
for n_, (x, y) in enumerate(SEGS):
    fc.append(f'[0:v]trim={x:.3f}:{y:.3f},setpts=PTS-STARTPTS[v{n_}]'); cat += f'[v{n_}]'
fc.append(f'{cat}concat=n={len(SEGS)}:v=1:a=0,tpad=stop_mode=clone:stop_duration=2[out]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c + 'crop.mp4', '-filter_complex', ';'.join(fc), '-map', '[out]', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', c + 'base.mp4'], check=True)
print('dur', round(acc, 3), len(ws))

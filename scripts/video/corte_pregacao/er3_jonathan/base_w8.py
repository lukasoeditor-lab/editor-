"""uso: base_w7.py v1 cfg.json -> vN/c/{base.mp4,voz.wav,ws.json,info.json}
cfg: {"fim": seg_final, "lofi": [[a,b],...] (tempo da fonte), "esc0": 0.72, "fix": {"idx": "palavra"}, "corta": [[a,b],...] trechos a remover}"""
import json, subprocess, sys, numpy as np, cv2, soundfile as sf, mediapipe as mp, glob, os
from mediapipe.tasks.python import vision, BaseOptions
V_ = sys.argv[1]; R = f'/tmp/work/er3/{V_}/'; c = R + 'c/'; os.makedirs(c, exist_ok=True)
cfg = json.load(open(sys.argv[2]))
def run(*a): subprocess.run([str(x) for x in a], check=True, capture_output=True)
if not os.path.exists(R + 'cfr.mp4'):
    run('ffmpeg', '-v', 'error', '-y', '-i', R + 'dl/src.mp4', '-vf', 'fps=30,' + cfg.get('delogo', 'null'), '-c:v', 'libx264', '-crf', '12', '-preset', 'fast', '-an', R + 'cfr.mp4')
V, sr = sf.read(glob.glob(R + 'sep/*Vocals*')[0], dtype='float32'); V = V if V.ndim > 1 else V[:, None].repeat(2, 1)
LOFI = [tuple(x) for x in cfg.get('lofi', [])]
if LOFI:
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
for a_, b_ in cfg.get('corta', []): voz[int(a_ * 100):int(b_ * 100)] = False
def sem_pausas(a, b, minimo=1.2, margem=0.45):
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
subs = sem_pausas(cfg.get('ini', 0.0), cfg['fim'])
def _menos(sg, cs):
    out = []
    for a, b in sg:
        pts = [[a, b]]
        for x, y in cs:
            nxt = []
            for u, v in pts:
                if y <= u or x >= v: nxt.append([u, v]); continue
                if x > u: nxt.append([u, x])
                if y < v: nxt.append([y, v])
            pts = nxt
        out += [q for q in pts if q[1] - q[0] > 0.08]
    return out
subs = _menos(subs, cfg.get('corta', []))
if cfg.get('cauda'): subs.append([cfg['fim'], cfg['fim'] + cfg['cauda']])
FIX = {int(k): v for k, v in cfg.get('fix', {}).items()}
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
# rastreio do rosto
cap = cv2.VideoCapture(R + 'cfr.mp4'); W_ = int(cap.get(3)); H_ = int(cap.get(4))
cxf = R + 'face.npy'
if not os.path.exists(cxf):
    lm = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path='/tmp/work/pose.task'), running_mode=vision.RunningMode.IMAGE, num_poses=3))
    xs = []; last = (W_ / 2, H_ * 0.3, 0.0, 1); i = 0; prev = None; cuts = []
    while True:
        ok, fr = cap.read()
        if not ok: break
        sm = cv2.resize(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY), (64, 36)).astype(float)
        if prev is not None and np.abs(sm - prev).mean() > 14: cuts.append(i)
        prev = sm
        if i % 3 == 0:
            r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)))
            ps = [p for p in r.pose_landmarks if p[0].visibility > 0.3] if r.pose_landmarks else []
            if ps:
                alvo = cfg.get('alvo', 'esq')
                p = min(ps, key=lambda p: p[0].y) if alvo == 'alto' else (min(ps, key=lambda p: p[0].x) if (alvo == 'esq' or len(ps) == 1) else max(ps, key=lambda p: p[0].x))
                if len(ps) == 1: p = ps[0]
                sh = abs(p[11].x - p[12].x) * W_
                last = (p[0].x * W_, p[0].y * H_, sh, len(ps))
        xs.append(last); i += 1
    np.save(cxf, np.array(xs)); np.save(R + 'cuts.npy', np.array(cuts)); cap = cv2.VideoCapture(R + 'cfr.mp4')
F = np.load(cxf); CUTS = list(np.load(R + 'cuts.npy')); T = np.arange(len(F)) / 30
def suave(v, k): return np.convolve(np.pad(v, k, mode='edge'), np.ones(2 * k + 1) / (2 * k + 1), 'valid')
bounds = [0] + [c for c in CUTS if c > 0] + [len(F)]
fx = np.zeros(len(F)); fy = np.zeros(len(F)); chs = np.zeros(len(F))
KL = cfg.get('k', 10)
for a_, b_ in zip(bounds[:-1], bounds[1:]):
    if b_ <= a_: continue
    k = max(1, min(KL, (b_ - a_) // 3))
    fx[a_:b_] = suave(F[a_:b_, 0], k); fy[a_:b_] = suave(F[a_:b_, 1], k)
    sh = np.median(F[a_:b_, 2]); n = np.median(F[a_:b_, 3])
    # altura do recorte: ombros ocupam ~55% da largura do quadro vertical
    ch_ = np.clip(sh / 0.55 * 16 / 9, cfg.get('chmin', 420), H_) if sh > 0 else H_
    chs[a_:b_] = ch_
if cfg.get('fixo_ate'):
    m_ = T < cfg['fixo_ate']; fx[m_] = W_ / 2; fy[m_] = 0; chs[m_] = H_
T0 = T - subs[0][0]; mixT = np.clip((T0 - 3.0) / 1.0, 0, 1)
pm = np.ones(len(T))
for n_, (a, b) in enumerate(subs):
    if n_ and n_ % 2: pm[(T >= a) & (T < b)] = 0.93
gz = 1.0 - 0.08 * np.clip(T0 / 3.0, 0, 1) * (1 - mixT)   # zoom de entrada no gancho
CH = chs * gz * pm
yf = cfg.get('yrosto', 0.27)
ENH = 'hqdn3d=1.2:1.2:3:3,unsharp=5:5:0.75:3:3:0.2,eq=brightness=0.015:contrast=1.05:saturation=1.07'
pp = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-', '-vf', ENH, '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-pix_fmt', 'yuv420p', c + 'crop.mp4'], stdin=subprocess.PIPE)
LOFIV = LOFI + [tuple(x) for x in cfg.get('pb', [])]
i = 0
while True:
    ok, fr = cap.read()
    if not ok: break
    j = min(i, len(F) - 1)
    if not any(a_ <= T[j] < b_ for a_, b_ in subs): i += 1; continue
    ch = min(CH[j], H_); cw = ch * 9 / 16
    x0 = float(np.clip(fx[j] - cw / 2, cfg.get('xmin', 0), min(W_, cfg.get('xmax', W_)) - cw)); y0 = float(np.clip(fy[j] - ch * yf, 0, H_ - ch))
    M = np.float32([[1080 / cw, 0, -x0 * 1080 / cw], [0, 1920 / ch, -y0 * 1920 / ch]])
    out = cv2.warpAffine(fr, M, (1080, 1920), flags=cv2.INTER_LANCZOS4)
    pb = max([0.0] + [float(np.clip((T[j] - a_ + 0.12) / 0.12, 0, 1) * np.clip((b_ + 0.12 - T[j]) / 0.12, 0, 1)) for a_, b_ in LOFIV])
    if pb > 0:
        g = cv2.cvtColor(cv2.cvtColor(out, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
        out = cv2.addWeighted(out, 1 - pb, g, pb, 0)
    pp.stdin.write(np.ascontiguousarray(out).tobytes()); i += 1
pp.stdin.close(); pp.wait()
fc = []; cat = ''
for n_, (x, y) in enumerate(subs):
    fc.append(f'[0:v]trim={x:.3f}:{y:.3f},setpts=PTS-STARTPTS[v{n_}]'); cat += f'[v{n_}]'
fc.append(f'{cat}concat=n={len(subs)}:v=1:a=0[out]')
open(c + 'fc.txt', 'w').write(';'.join(fc))
os.replace(c + 'crop.mp4', c + 'base.mp4')
json.dump({'dur': round(DUR, 3), 'subs': subs}, open(c + 'info.json', 'w'))
print('ok', V_, round(DUR, 2), len(subs), 'pedaços')
print(' '.join(f'{k}:{w[0]}@{w[1]}' for k, w in enumerate(ws)))

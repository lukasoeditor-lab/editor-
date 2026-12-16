import json, subprocess, numpy as np, torch, cv2
from spandrel import ModelLoader
R = '/tmp/work/wv/'; FPS = 30; L, A = 1080, 1920; CW, CH = 240, 427; FY = 0.28
S = json.load(open(R + 'c/segs.json')); SEGS = S['segs']
trk = np.array(json.load(open(R + 'c/trk.json')))
ts, xs, ys = trk[:, 0], trk[:, 1], trk[:, 2]
def med(a, k=2): return np.array([np.median(a[max(0, i - k):i + k + 1]) for i in range(len(a))])
xs, ys = med(xs), med(ys)
g = np.arange(0, 128, 1 / FPS); X = np.interp(g, ts, xs); Y = np.interp(g, ts, ys)
def gs(a, sig):
    s = int(sig * FPS); k = np.exp(-np.arange(-3 * s, 3 * s + 1) ** 2 / (2 * s * s)); k /= k.sum()
    return np.convolve(np.pad(a, 3 * s, mode='edge'), k, 'valid')
X1, X2 = gs(X, 0.35), gs(X, 0.6); mix = np.clip((g - 6) / 2, 0, 1); X = X1 * (1 - mix) + X2 * mix
Y = gs(Y, 1.2)
BR = [(27.9, 33.2), (62.4, 68.7), (90.3, 98.0)]  # sob apoio: sem IA (exceto bordas do dissolve)
m = ModelLoader().load_from_file('/tmp/work/models/realesr-general-x4v3.pth').eval(); torch.set_num_threads(4)
def esr(im):
    x = torch.from_numpy(im).permute(2, 0, 1).float().div(255)[None]
    with torch.no_grad(): y = m(x)[0].clamp(0, 1).permute(1, 2, 0).numpy()
    return cv2.resize((y * 255).round().astype(np.uint8), (L, A), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{L}x{A}', '-r', '30', '-i', '-',
                        '-vf', 'unsharp=5:5:0.5:5:5:0,eq=contrast=1.04:saturation=1.06:brightness=0.01', '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p', R + 'c/base.mp4'], stdin=subprocess.PIPE)
cap = cv2.VideoCapture(R + 'dl/src.mp4'); src = []
while True:
    ok, f = cap.read()
    if not ok: break
    src.append(f)
n = 0; det = None
for a, b in SEGS:
    i0, i1 = round(a * FPS), round(b * FPS)
    for i in range(i0, i1):
        j = min(i, len(src) - 1); t = n / FPS
        x0 = int(round(np.clip(X[j] - CW / 2, 0, 1280 - CW))); y0 = int(round(np.clip(Y[j] - FY * CH, 0, 720 - CH)))
        im = cv2.cvtColor(src[j][y0:y0 + CH, x0:x0 + CW], cv2.COLOR_BGR2RGB)
        lz = cv2.resize(im, (L, A), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
        sob = any(p + 0.7 < t < q - 0.7 for p, q in BR)
        if sob: o = lz; det = None
        elif n % 2 == 0 or det is None:
            up = esr(im); det = up - lz; o = lz * 0.45 + up * 0.55
        else:
            o = lz + 0.55 * det
        enc.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes()); n += 1
        if n % 300 == 0: print(n, flush=True)
for k in range(int(1.8 * FPS)):  # cauda: congela último quadro
    enc.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); print('FIM', n)

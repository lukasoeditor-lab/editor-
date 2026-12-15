import json, subprocess, sys, numpy as np, cv2
from scipy.ndimage import gaussian_filter1d
src, dst, CH = sys.argv[1], sys.argv[2], int(sys.argv[3])
cand = json.load(open('cand_0.json')); C = json.load(open('cortes.json'))
n = len(cand); xs = np.full(n, np.nan); prev = None
bord = set(int(round(c * 30)) for c in C)
for i, cs in enumerate(cand):
    if i in bord: prev = None
    cs = [c for c in cs if c[1] < 0.6]
    if not cs: continue
    c = max(cs, key=lambda c: c[2] - 1.2 * c[1] - (0 if prev is None else 1.5 * abs(c[0] - prev)))
    prev = c[0]; xs[i] = c[0]
ok = ~np.isnan(xs); xs = np.interp(np.arange(n), np.where(ok)[0], xs[ok])
sm = xs.copy(); cuts = sorted(bord | {n})
a = 0
for b in cuts:
    if b > a: sm[a:b] = gaussian_filter1d(xs[a:b], 10, mode='nearest')
    a = b
json.dump(sm.tolist(), open('trilha3.json', 'w'))
Wi, Hi = 1920, 1080; CW = CH * 9 / 16; k = 1080 / CW
cap = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-',
                       '-c:v', 'libx264', '-crf', '12', '-preset', 'fast', '-pix_fmt', 'yuv420p', dst], stdin=subprocess.PIPE)
i = 0
while True:
    b = cap.stdout.read(Wi * Hi * 3)
    if len(b) < Wi * Hi * 3: break
    fr = np.frombuffer(b, np.uint8).reshape(Hi, Wi, 3)
    x = sm[min(i, n - 1)]
    x0 = min(max(x * Wi - CW / 2, 0), Wi - CW); y0 = (Hi - CH) * 0.15
    M = np.float32([[1 / k, 0, x0], [0, 1 / k, y0]])
    wr.stdin.write(cv2.warpAffine(fr, M, (1080, 1920), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP).tobytes()); i += 1
wr.stdin.close(); wr.wait(); print('ok', i)

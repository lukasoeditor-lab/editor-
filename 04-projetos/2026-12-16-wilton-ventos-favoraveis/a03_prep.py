import subprocess, numpy as np, torch, cv2
from spandrel import ModelLoader
m = ModelLoader().load_from_file('/tmp/work/models/realesr-general-x4v3.pth').eval(); torch.set_num_threads(2)
CW, CH, Y0 = 202, 358, 459; L, A = 1080, 1920
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', '1.22', '-i', 'dl/a03.mp4', '-t', '8.3', '-vf', 'fps=30', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{L}x{A}', '-r', '30', '-i', '-', '-vf', 'unsharp=5:5:0.4:5:5:0', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', 'br/a03.mp4'], stdin=subprocess.PIPE)
n = 0; N = 249
while True:
    b = dec.stdout.read(720 * 1280 * 3)
    if len(b) < 720 * 1280 * 3: break
    f = np.frombuffer(b, np.uint8).reshape(1280, 720, 3)
    t = n / 30 + 1.22
    cx = np.interp(t, [1.2, 6.0, 9.6], [205, 240, 320])
    x0 = int(round(np.clip(cx - CW / 2, 0, 720 - CW)))
    im = np.ascontiguousarray(f[Y0:Y0 + CH, x0:x0 + CW])
    x = torch.from_numpy(im).permute(2, 0, 1).float().div(255)[None]
    with torch.no_grad(): y = m(x)[0].clamp(0, 1).permute(1, 2, 0).numpy()
    up = cv2.resize((y * 255).round().astype(np.uint8), (L, A), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    lz = cv2.resize(im, (L, A), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    enc.stdin.write(np.clip(lz * 0.35 + up * 0.65, 0, 255).astype(np.uint8).tobytes()); n += 1
enc.stdin.close(); enc.wait(); print('a03', n)

"""Base vertical do estilo 9 a partir de vídeo horizontal de BAIXA resolução (640x360, live de culto).
Cada trecho: recorte 9:16 (pregador seguido pelo terno claro, ou centro fixo nas reações), ampliado com
Real-ESRGAN (realesr-general-x4v3) misturado 55% IA + 45% lanczos, aproximação lenta de 5%; imagens de apoio
(Mixkit) só recortadas. Saída: prep/base.mp4 (1080x1920, 30 fps, sem som) e prep/voz.wav (som original do trecho).
Exemplo: Pr. Wilton no culto LALC (Chile), "Deus teve a última palavra", 2026-12-05."""
import json, subprocess, numpy as np, torch
from PIL import Image
from spandrel import ModelLoader

SRC = '/tmp/work/es/src.mp4'; P = '/tmp/work/es9/prep/'
A0, A1, FPS, L, A = 4185.8, 4229.0, 30, 1080, 1920
BR = '/tmp/work/es/br/'
# (início no corte original, fim, arquivo, início no arquivo, modo): modo 'preg' = segue o pregador; número = centro x fixo; 'apoio' = imagem de apoio
VIS = [
    (4185.8, 4192.8, SRC, None, 'preg'),
    (4192.8, 4196.6, SRC, 6385.5, 0.50),            # povo de mãos levantadas
    (4196.6, 4202.1, SRC, None, 'preg'),
    (4202.1, 4204.5, BR + '32867.mp4', 9.0, 'apoio'),  # sepulcro se abrindo
    (4204.5, 4207.2, SRC, 6737.5, 0.42),            # pastor impondo as mãos
    (4207.2, 4209.4, SRC, 6456.5, 0.50),            # gente ajoelhada no altar
    (4209.4, 4213.0, BR + '26584.mp4', 6.0, 'apoio'),  # sol nascendo
    (4213.0, 4217.7, SRC, None, 'preg'),
    (4217.7, 4221.3, SRC, 6607.0, 0.45),            # igreja adorando
    (4221.3, 4224.8, '/tmp/work/lv/br/18058.mp4', 2.0, 'apoio'),  # cruz com raios
    (4224.8, A1, SRC, None, 'preg'),
]
trilha = json.load(open('/tmp/work/es9/trilha.json'))

def caminho(a, b):
    pts = next(v for k, v in trilha.items() if abs(float(k) - a) < 0.01)
    ts = np.array([p[0] for p in pts if p[1] is not None]); xs = np.array([p[1] for p in pts if p[1] is not None])
    xs = np.array([np.median(xs[max(0, k - 2):k + 3]) for k in range(len(xs))])
    g = np.arange(a, b + 0.05, 1 / FPS); xi = np.interp(g, ts, xs)
    s = int(0.7 * FPS); k = np.exp(-np.arange(-2 * s, 2 * s + 1) ** 2 / (2 * s * s)); k /= k.sum()
    xi = np.convolve(np.pad(xi, 2 * s, mode='edge'), k, 'valid'); return g, xi

modelo = ModelLoader().load_from_file('/tmp/work/models/realesr-general-x4v3.pth').eval(); torch.set_num_threads(4)
def ampliar(im):
    x = torch.from_numpy(np.asarray(im)).permute(2, 0, 1).float().div(255)[None]
    with torch.no_grad(): y = modelo(x)[0].clamp(0, 1).permute(1, 2, 0).numpy()
    up = Image.fromarray((y * 255).round().astype('uint8')).resize((L, A), Image.LANCZOS)
    return Image.blend(im.resize((L, A), Image.LANCZOS), up, 0.55)

enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{L}x{A}', '-r', f'{FPS}', '-i', '-',
                        '-vf', 'unsharp=5:5:0.5:5:5:0,noise=alls=4:allf=t,eq=contrast=1.04:saturation=1.06',
                        '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p', P + 'base.mp4'], stdin=subprocess.PIPE)
for a, b, arq, ini, modo in VIS:
    n = round((b - a) * FPS)
    if modo == 'apoio':
        vf = f'fps={FPS},scale={L}:{A}:force_original_aspect_ratio=increase,crop={L}:{A}'
        sw, sh = L, A
    else:
        vf = f'fps={FPS}'; sw, sh = 640, 360
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{(a if ini is None else ini):.3f}', '-i', arq, '-t', f'{b - a + 0.3:.3f}',
                            '-an', '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    if modo == 'preg': g, xi = caminho(a, b)
    ult = None
    for i in range(n):
        buf = dec.stdout.read(sw * sh * 3)
        if len(buf) == sw * sh * 3: ult = Image.frombytes('RGB', (sw, sh), buf)
        z = 1.0 + 0.05 * i / max(1, n - 1)
        if modo == 'apoio':
            cw, ch = L / z, A / z; q = ult.crop(((L - cw) / 2, (A - ch) / 2, (L + cw) / 2, (A + ch) / 2)).resize((L, A), Image.LANCZOS)
        else:
            if modo == 'preg':
                cw0, y0 = 170, 22; cx = float(np.interp(a + i / FPS, g, xi))
            else:
                cw0, y0 = 202, 0; cx = modo * 640
            ch0 = cw0 * 16 / 9; cw, ch = cw0 / z, ch0 / z
            x = min(max(cx - cw / 2, 0), 640 - cw); yy = y0 + (ch0 - ch) * 0.3
            q = ampliar(ult.crop((round(x), round(yy), round(x + cw), round(yy + ch))).resize((int(cw0), int(ch0)), Image.LANCZOS))
        enc.stdin.write(q.tobytes())
        if i % 60 == 0: print(round(a - A0, 1), i, '/', n, flush=True)
    dec.kill()
enc.stdin.close(); enc.wait()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{A0}', '-t', f'{A1 - A0}', '-i', SRC, '-vn', '-ac', '2', '-ar', '48000', P + 'voz.wav'], check=True)
print('FIM base')

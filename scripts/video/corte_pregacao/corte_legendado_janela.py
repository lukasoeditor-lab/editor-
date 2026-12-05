"""Corte vertical a partir de vídeo horizontal de baixa resolução (ex.: 640x360 de live):
o vídeo fica numa janela 16:9 com cantos arredondados sobre um fundo desfocado do próprio quadro;
título (gancho) em cima, legenda traduzida embaixo (sans negrito + palavra-chave em serifa itálica dourada).
Entre as falas entram cenas do próprio culto (reações) e imagens de apoio. Som original (voz + música).
Exemplo: pregação em espanhol com legenda em português (culto LALC, 2026-12-05)."""
import subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SRC = '/tmp/work/es/src.mp4'
A0, A1 = 4185.8, 4229.0          # trecho da fala no vídeo original
FPS, W, H = 30, 1080, 1920
JW, JH, JX, JY = 1000, 562, 40, 640   # janela do vídeo
F9 = '/tmp/work/p5/c1/proj/assets/fonts/'
SAIDA = '/home/user/editor-/outputs/Corte LALC - Deus teve a ultima palavra (legendado).mp4'
BR = '/tmp/work/es/br/'

# visual: (início no original, fim, arquivo, início no arquivo, recorte (cx, cy, zoom) ou None)
PREG = (0.52, 0.45, 1.25)   # o pregador fica pequeno no plano aberto: aproxima nele
VIS = [
    (4185.8, 4192.8, SRC, None, PREG),
    (4192.8, 4196.6, SRC, 6385.5, None),            # povo de mãos levantadas ("alguém pode louvar a Deus?")
    (4196.6, 4202.1, SRC, None, PREG),
    (4202.1, 4204.5, BR + '32867.mp4', 9.0, None),  # sepulcro se abrindo
    (4204.5, 4207.2, SRC, 6737.5, None),            # pastor orando, imposição de mãos
    (4207.2, 4209.4, SRC, 6456.5, None),            # gente ajoelhada no altar
    (4209.4, 4213.0, BR + '26584.mp4', 6.0, None),  # sol nascendo ("a morte não teve a última palavra")
    (4213.0, 4217.7, SRC, None, PREG),
    (4217.7, 4221.3, SRC, 6607.0, None),            # igreja adorando
    (4221.3, 4224.8, '/tmp/work/lv/br/18058.mp4', 2.0, None),  # cruz com raios de luz
    (4224.8, A1, SRC, None, PREG),
]
LEG = [  # (início da fala no original, texto, palavra-chave)
    (4185.98, 'E o que me chama atenção', None),
    (4187.36, 'é que Jesus é muito maior', None),
    (4190.46, 'que a nossa', 'culpa'),
    (4192.80, 'Alguém pode louvar a Deus?', None),
    (4194.44, 'Jesus é muito maior', None),
    (4196.70, 'que a', 'queda'),
    (4198.86, 'Jesus é muito maior', None),
    (4200.70, 'que o', 'pecado'),
    (4202.18, 'O sepulcro é', 'pequeno'),
    (4204.56, 'mas a promessa do', 'milagre'),
    (4207.30, 'é', 'grande'),
    (4209.48, 'A morte não teve', None),
    (4211.00, 'a', 'última palavra'),
    (4213.00, 'Os homens não tiveram', None),
    (4215.72, 'a', 'última palavra'),
    (4217.74, 'Herodes não teve', None),
    (4219.24, 'a', 'última palavra'),
    (4221.34, 'A cruz não teve', None),
    (4222.70, 'a', 'última palavra'),
    (4224.82, '', 'Deus'),
    (4225.88, 'teve a', 'última palavra'),
]
OURO, OFF = (232, 176, 75), (246, 243, 236)
fs, fk, ft, fz = (ImageFont.truetype(F9 + 'sansb9.ttf', 56), ImageFont.truetype(F9 + 'serif9.ttf', 92),
                  ImageFont.truetype(F9 + 'sansb9.ttf', 64), ImageFont.truetype(F9 + 'sans9.ttf', 26))

def sombra(img, r=10, a=180):
    al = img.split()[3].filter(ImageFilter.GaussianBlur(r)).point(lambda v: v * a // 255)
    s = Image.new('RGBA', img.size, (0, 0, 0, 0)); s.putalpha(al); return Image.alpha_composite(s, img)

def np_rgba(img):
    a = np.asarray(img).astype(np.float32); return a[..., :3], a[..., 3:] / 255.0

def legenda(txt, kw):
    img = Image.new('RGBA', (W, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(img); y = 20
    if txt:
        w = d.textlength(txt, font=fs); d.text(((W - w) / 2, y), txt, font=fs, fill=OFF); y += 74
    if kw:
        w = d.textlength(kw, font=fk); d.text(((W - w) / 2, y - 10), kw, font=fk, fill=OURO)
    return np_rgba(sombra(img, 8, 200))

def fixo():
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    t = 'P R E G A Ç Ã O   •   L E G E N D A D A'; w = d.textlength(t, font=fz); d.text(((W - w) / 2, 300), t, font=fz, fill=(246, 243, 236, 190))
    t1 = 'DEUS TEVE A'; w = d.textlength(t1, font=ft); d.text(((W - w) / 2, 362), t1, font=ft, fill=OFF)
    t2 = 'última palavra'; fk2 = ImageFont.truetype(F9 + 'serif9.ttf', 118); w = d.textlength(t2, font=fk2)
    d.text(((W - w) / 2, 424), t2, font=fk2, fill=OURO)
    return np_rgba(sombra(img, 12, 190))

FIXO = fixo()
LEGS = [(a, (LEG[k + 1][0] if k + 1 < len(LEG) else A1 + 0.5), *legenda(t, kw)) for k, (a, t, kw) in enumerate(LEG)]
mi = Image.new('L', (JW * 3, JH * 3), 0); ImageDraw.Draw(mi).rounded_rectangle([0, 0, JW * 3 - 1, JH * 3 - 1], radius=78, fill=255)
MASK = (np.asarray(mi.resize((JW, JH), Image.LANCZOS)).astype(np.float32) / 255)[..., None]
VIG = np.clip(1.15 - 0.55 * ((np.linspace(-1, 1, H)[:, None] ** 2) * 0.7 + (np.linspace(-1, 1, W)[None, :] ** 2) * 0.5), 0.35, 1)[..., None]

def fonte(a, b, arq, ini, rec):
    """Gera quadros 1200x675 do trecho (já recortados quando é o pregador)."""
    t0 = a if ini is None else ini
    vf = f'fps={FPS}'
    if rec:
        cx, cy, z = rec; cw, ch = int(640 / z) // 2 * 2, int(360 / z) // 2 * 2
        x, y = int(min(max(cx * 640 - cw / 2, 0), 640 - cw)), int(min(max(cy * 360 - ch / 2, 0), 360 - ch))
        vf += f',crop={cw}:{ch}:{x}:{y}'
    vf += ',scale=1200:675:flags=lanczos:force_original_aspect_ratio=increase,crop=1200:675'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{t0:.3f}', '-i', arq, '-t', f'{b - a + 0.3:.3f}', '-an', '-vf', vf,
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    n = round((b - a) * FPS); ult = None
    for k in range(n):
        buf = p.stdout.read(1200 * 675 * 3)
        if len(buf) == 1200 * 675 * 3: ult = np.frombuffer(buf, np.uint8).reshape(675, 1200, 3)
        yield k / max(1, n - 1), ult
    p.kill()

enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', f'{FPS}', '-i', '-',
                        '-ss', f'{A0}', '-t', f'{A1 - A0}', '-i', SRC, '-map', '0:v', '-map', '1:a',
                        '-af', f'afade=t=in:d=0.25,afade=t=out:st={A1 - A0 - 0.8:.2f}:d=0.8,loudnorm=I=-14:TP=-1.5:LRA=11',
                        '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                        '-movflags', '+faststart', '-shortest', SAIDA], stdin=subprocess.PIPE)
n = 0
for a, b, arq, ini, rec in VIS:
    for p, f in fonte(a, b, arq, ini, rec):
        t = A0 + n / FPS; n += 1
        z = 1.0 + 0.05 * p                                            # aproxima devagar
        cw, ch = 1200 / (z * 1.05), 675 / (z * 1.05)                   # recorte da fonte que vira a janela
        M = np.float32([[JW / cw, 0, -(600 - cw / 2) * JW / cw], [0, JH / ch, -(337.5 - ch / 2) * JH / ch]])
        jan = cv2.warpAffine(f, M, (JW, JH), flags=cv2.INTER_CUBIC).astype(np.float32)
        fundo = cv2.resize(cv2.GaussianBlur(cv2.resize(f[:, 300:900], (60, 107)), (0, 0), 3), (W, H), interpolation=cv2.INTER_CUBIC)
        out = fundo.astype(np.float32) * 0.42 * VIG
        out[JY:JY + JH, JX:JX + JW] = out[JY:JY + JH, JX:JX + JW] * (1 - MASK) + jan * MASK
        for rgb, al in [FIXO]:
            out = out * (1 - al) + rgb * al
        for c0, c1, rgb, al in LEGS:
            if c0 <= t < c1:
                k = min(1.0, (t - c0) / 0.12); y0 = 1270 + int(14 * (1 - k))
                reg = out[y0:y0 + 420]; out[y0:y0 + 420] = reg * (1 - al * k) + rgb * (al * k)
        g = min(1.0, (t - A0) / 0.3, (A1 - t) / 0.6)
        enc.stdin.write(np.clip(out * max(0, g), 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait()
print('ok', n, 'quadros', round(n / FPS, 2), 's')

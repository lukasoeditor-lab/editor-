"""Hino completo 'Sou o teu Altar' na vertical (1080x1920), estilo estúdio:
segue os cortes do clipe; em cada cena o quadro 9:16 acompanha o rosto principal (suave, sem tremer) e aproxima devagar;
cenas sem rosto (instrumentos) ficam no centro do movimento; letra frase a frase; logo na abertura e no fim; fade do/para o preto."""
import json, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SRC = 'src.mp4'; T0, T1 = 0.0, 215.70; FPS = 24000 / 1001
W, H, SW, SH = 1080, 1920, 1920, 1080
CW = 608  # largura 9:16 na altura toda
cortes = [float(x) for x in open('cuts2.txt')]
cortes = [c for c in cortes if T0 + 0.1 < c < T1 - 0.1]
lim = [T0]
for c in cortes:
    if c - lim[-1] > 0.3: lim.append(c)
lim.append(T1)
CENAS = list(zip(lim[:-1], lim[1:]))

LETRA = [
    (14.26, 20.80, ['EU JÁ TENHO LENHA,', 'ESPERO POR TEU FOGO']),
    (20.96, 28.10, ['O ALTAR ESTÁ PRONTO,', 'PODES ME QUEIMAR']),
    (28.32, 34.10, ['SOPRA O TEU VENTO', 'IMPETUOSO']),
    (34.20, 41.50, ['ENCHE ESSA CASA,', 'SANTO ESPÍRITO']),
    (42.68, 49.20, ['HÁ UM PERFUME QUE EXALA', 'A ESSÊNCIA DA ADORAÇÃO']),
    (49.30, 55.35, ['MEU CORAÇÃO TRANSBORDA', 'O SOM DESSA CANÇÃO']),
    (55.48, 62.35, ['VEM, SENHOR,', 'E FAZ OUTRA VEZ']),
    (62.42, 69.00, ['COMO EM ATOS 2,', 'EM JERUSALÉM']),
    (69.14, 72.40, ['SOPRA SOBRE MIM', 'O TEU ESPÍRITO']),
    (72.42, 78.80, ['SOU O TEU ALTAR,', 'PODES ME QUEIMAR']),
    (82.88, 89.00, ['VEM, SENHOR,', 'E FAZ OUTRA VEZ']),
    (89.14, 95.50, ['COMO EM ATOS 2,', 'EM JERUSALÉM']),
    (95.60, 99.00, ['SOPRA SOBRE MIM', 'O TEU ESPÍRITO']),
    (99.10, 105.00, ['SOU O TEU ALTAR,', 'PODES VIR, PODES ME QUEIMAR']),
    (122.56, 129.20, ['HÁ UM PERFUME QUE EXALA', 'A ESSÊNCIA DA ADORAÇÃO']),
    (129.38, 136.10, ['MEU CORAÇÃO TRANSBORDA', 'O SOM DESSA CANÇÃO']),
    (136.24, 142.40, ['VEM, SENHOR,', 'E FAZ OUTRA VEZ']),
    (142.50, 148.80, ['COMO EM ATOS 2,', 'EM JERUSALÉM']),
    (148.90, 152.35, ['SOPRA SOBRE MIM', 'O TEU ESPÍRITO']),
    (152.44, 158.40, ['SOU O TEU ALTAR,', 'PODES VIR, PODES ME QUEIMAR']),
    (162.94, 169.00, ['VEM, SENHOR,', 'E FAZ OUTRA VEZ']),
    (169.14, 175.50, ['COMO EM ATOS 2,', 'EM JERUSALÉM']),
    (175.62, 179.00, ['SOPRA SOBRE MIM', 'O TEU ESPÍRITO']),
    (179.08, 185.50, ['SOU O TEU ALTAR,', 'PODES ME QUEIMAR']),
    (189.68, 191.60, ['VEM, SENHOR']),
    (191.66, 193.60, ['VEM, SENHOR']),
    (193.68, 195.60, ['VEM, SENHOR']),
    (195.68, 202.10, ['COMO EM ATOS 2,', 'EM JERUSALÉM']),
    (202.28, 205.65, ['SOPRA SOBRE MIM', 'O TEU ESPÍRITO']),
    (205.74, 211.00, ['SOU O TEU ALTAR,', 'PODES ME QUEIMAR']),
]
F = '/home/user/editor-/05-biblioteca/fontes/'

def sombra(img, raio, alpha):
    a = img.split()[3].filter(ImageFilter.GaussianBlur(raio)).point(lambda v: v * alpha // 255)
    s = Image.new('RGBA', img.size, (0, 0, 0, 0)); s.putalpha(a); return Image.alpha_composite(s, img)

def legenda(linhas):
    f = ImageFont.truetype(F + 'PlusJakartaSans-700.ttf', 46)
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    y = int(H * 0.62) - (len(linhas) * 58) // 2
    for l in linhas:
        w = d.textlength(l, font=f); d.text(((W - w) / 2, y), l, font=f, fill=(255, 255, 255, 255)); y += 58
    return sombra(img, 8, 200)

def logo(y_centro, escala=1.0):
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    f1 = ImageFont.truetype(F + 'InstrumentSerif-Italic.ttf', int(92 * escala))
    f2 = ImageFont.truetype(F + 'PlusJakartaSans-800.ttf', int(150 * escala))
    f3 = ImageFont.truetype(F + 'PlusJakartaSans-700.ttf', int(30 * escala))
    ouro = (236, 205, 150, 255)
    t1 = 'Sou o teu'; w1 = d.textlength(t1, font=f1)
    t2 = 'ALTAR'; esp = int(26 * escala); w2 = sum(d.textlength(c, font=f2) for c in t2) + esp * (len(t2) - 1)
    y = y_centro - int(150 * escala)
    d.text(((W - w1) / 2, y), t1, font=f1, fill=ouro)
    x = (W - w2) / 2; y2 = y + int(78 * escala)
    for c in t2: d.text((x, y2), c, font=f2, fill=(255, 255, 255, 255)); x += d.textlength(c, font=f2) + esp
    yl = y2 + int(190 * escala); d.line([(W / 2 - 170 * escala, yl), (W / 2 + 170 * escala, yl)], fill=ouro, width=2)
    t3 = 'S É R G I O   A L B U Q U E R Q U E   &   J O N A T H A N'; w3 = d.textlength(t3, font=f3)
    d.text(((W - w3) / 2, yl + int(22 * escala)), t3, font=f3, fill=(255, 255, 255, 230))
    glow = img.filter(ImageFilter.GaussianBlur(18)); glow.putalpha(glow.split()[3].point(lambda v: v * 90 // 255))
    return sombra(Image.alpha_composite(glow, img), 14, 190)

def rgba_np(img):
    a = np.asarray(img).astype(np.float32); return a[..., :3], a[..., 3:] / 255.0

# camadas: (início, fim, rgb, alpha, fade)
CAM = [(a, b, *rgba_np(legenda(l)), 0.0) for a, b, l in LETRA]
CAM.append((1.2, 11.5, *rgba_np(logo(int(H * 0.45), 1.15)), 0.8))   # abertura grande, durante a introdução
CAM.append((T1 - 4.5, T1, *rgba_np(logo(int(H * 0.45), 1.15)), 0.8))

# --- marca d'água do estilo 9: avatar com anel de stories + selo de verificado + nome e @ ---
F9 = '/tmp/work/p5/c1/proj/assets/fonts/'
CAPA = '/root/.claude/uploads/ea616931-0ed2-5ce4-b80f-ab3b05618f05/ab95e963-image.jpg'
def marca():
    S = 3; img = Image.new('RGBA', (W * S, 200 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    fn = ImageFont.truetype(F9 + 'sansb9.ttf', 34 * S); fa = ImageFont.truetype(F9 + 'sans9.ttf', 23 * S)
    nome, arroba = 'Sérgio Albuquerque & Jonathan', '@SERGIOALBUQUERQUEEJONATHAN'
    av = 104 * S; tw = max(d.textlength(nome, font=fn), d.textlength(arroba, font=fa) + 23 * S * 0.04 * len(arroba))
    x0 = int((W * S - (av + 16 * S + tw)) / 2); y0 = 40 * S
    # anel: gradiente cônico do Instagram
    yy, xx = np.mgrid[0:av, 0:av]; ang = (np.degrees(np.arctan2(yy - av / 2, xx - av / 2)) + 90 - 200) % 360 / 360
    cores = np.array([(254, 218, 117), (250, 126, 30), (214, 41, 118), (150, 47, 191), (79, 91, 213), (254, 218, 117)], np.float32)
    p = ang * 5; i0 = np.floor(p).astype(int); fr = (p - i0)[..., None]
    anel = (cores[i0] * (1 - fr) + cores[np.minimum(i0 + 1, 5)] * fr).astype(np.uint8)
    anel = Image.fromarray(anel).convert('RGBA'); m = Image.new('L', (av, av), 0); ImageDraw.Draw(m).ellipse([0, 0, av - 1, av - 1], fill=255); anel.putalpha(m)
    img.alpha_composite(anel, (x0, y0))
    b = 4 * S; ImageDraw.Draw(img).ellipse([x0 + b, y0 + b, x0 + av - b, y0 + av - b], fill=(17, 17, 17, 255))
    foto = Image.open(CAPA).convert('RGB').crop((215, 260, 845, 890)); r = av - 2 * b - 6 * S
    foto = foto.resize((r, r), Image.LANCZOS).convert('RGBA'); m = Image.new('L', (r, r), 0); ImageDraw.Draw(m).ellipse([0, 0, r - 1, r - 1], fill=255); foto.putalpha(m)
    img.alpha_composite(foto, (x0 + b + 3 * S, y0 + b + 3 * S))
    # selo azul de verificado (34 px, canto de cima à direita)
    sz = 34 * S; sx, sy = x0 + av - sz + 4 * S, y0 - 2 * S; dd = ImageDraw.Draw(img)
    pts = [(sx + sz / 2 + (sz / 2 if k % 2 == 0 else sz * 0.40) * np.cos(np.pi * k / 8), sy + sz / 2 + (sz / 2 if k % 2 == 0 else sz * 0.40) * np.sin(np.pi * k / 8)) for k in range(16)]
    dd.polygon(pts, fill=(56, 151, 240, 255))
    u = sz / 24; dd.line([(sx + 7.5 * u, sy + 12.3 * u), (sx + 10.5 * u, sy + 15.3 * u), (sx + 16.5 * u, sy + 9 * u)], fill='white', width=int(2.2 * u), joint='curve')
    # textos
    tx = x0 + av + 16 * S; dd.text((tx, y0 + 14 * S), nome, font=fn, fill='white')
    x = tx
    for c in arroba: dd.text((x, y0 + 60 * S), c, font=fa, fill=(255, 255, 255, 235)); x += d.textlength(c, font=fa) + 23 * S * 0.04
    img = img.resize((W, 200), Image.LANCZOS)
    full = Image.new('RGBA', (W, H), (0, 0, 0, 0)); full.alpha_composite(img, (0, int(H * 0.765) - 40))
    return sombra(full, 8, 150)
mk = marca(); mk.save('marca.png')
CAM.append((T0, T1, *rgba_np(mk), 0.0))

# --- imagens de apoio (b-roll) do louvor, com fusão de 0,6 s; ficam por baixo da letra e da marca ---
BROLL = [(28.3, 33.5, 21575, 5.0), (36.0, 40.5, 20692, 2.0), (43.5, 47.5, 48509, 1.0), (69.2, 72.3, 20692, 20.0),
         (74.0, 78.0, 52304, 1.0), (99.5, 103.8, 18058, 1.0), (149.0, 152.3, 21575, 1.0), (155.0, 158.3, 45676, 2.0),
         (176.0, 179.0, 19618, 1.0), (181.0, 184.5, 6925, 4.0), (202.3, 205.6, 20692, 12.0), (206.5, 210.0, 52304, 6.0)]
FUS = 0.6
class Apoio:
    def __init__(s, a, b, v, off):
        s.a, s.b = a, b
        s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{off}', '-i', f'br/{v}.mp4', '-t', f'{b - a + 0.5}',
                                '-vf', f'fps={FPS},scale=-2:{H}:flags=lanczos,crop={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    def quadro(s, t):
        buf = s.p.stdout.read(W * H * 3)
        if len(buf) < W * H * 3: return None
        f = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        z = 1.0 + 0.05 * (t - s.a) / (s.b - s.a); cw, ch = W / z, H / z
        M = np.float32([[z, 0, -(W - cw) / 2 * z], [0, z, -(H - ch) / 2 * z]])
        return cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32)
ativos = {}

# --- rastreio do rosto principal em cada cena ---
if not __import__('os').path.exists('trilha.json'):
    det = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    det2 = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_profileface.xml')
    cap = cv2.VideoCapture(SRC); trilha = {}
    for i, (a, b) in enumerate(CENAS):
        pts = []
        for t in np.arange(a + 0.05, b - 0.02, 0.2):
            cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read()
            if not ok: continue
            g = cv2.cvtColor(cv2.resize(f, (960, 540)), cv2.COLOR_BGR2GRAY)
            fs = list(det.detectMultiScale(g, 1.1, 6, minSize=(34, 34))) + list(det2.detectMultiScale(g, 1.1, 6, minSize=(34, 34))) + \
                 [(960 - x - w, y, w, h) for x, y, w, h in det2.detectMultiScale(cv2.flip(g, 1), 1.1, 6, minSize=(34, 34))]
            pts.append([float(t), [[float((x + w / 2) / 960), float(w)] for x, y, w, h in fs if y < 540 * 0.75]])
        trilha[i] = pts
    json.dump(trilha, open('trilha.json', 'w'))
trilha = json.load(open('trilha.json'))

def caminho(i, a, b):
    """x do centro (0..1) em função do tempo dentro da cena: segue o maior rosto, com continuidade, suavizado."""
    pts = trilha[str(i)]; ts, xs = [], []; prev = None
    for t, fs in pts:
        if not fs: continue
        big = max(fs, key=lambda q: q[1])
        cand = [q for q in fs if q[1] >= big[1] * 0.6]
        q = min(cand, key=lambda q: abs(q[0] - prev)) if prev is not None else big
        prev = q[0]; ts.append(t); xs.append(q[0])
    if len(xs) < max(2, len(pts) * 0.3): return lambda t: 0.5   # sem rosto: instrumento/plano geral, centro
    xs = np.array(xs); ts = np.array(ts)
    xs = np.array([np.median(xs[max(0, k - 2):k + 3]) for k in range(len(xs))])   # tira saltos
    grade = np.arange(a, b + 0.05, 0.05); xi = np.interp(grade, ts, xs)
    k = np.exp(-np.arange(-20, 21) ** 2 / (2 * 8 ** 2)); k /= k.sum()               # ~0,4 s de suavização
    xi = np.convolve(np.pad(xi, 20, mode='edge'), k, 'valid')
    return lambda t: float(np.interp(t, grade, xi))

CAMS = [caminho(i, a, b) for i, (a, b) in enumerate(CENAS)]
saida = '/home/user/editor-/outputs/Louvor - Sou o teu Altar (hino completo).mp4'
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{T0}', '-t', f'{T1 - T0}', '-i', SRC, '-map', '0:v:0', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                       stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', f'{FPS}', '-i', '-',
                        '-ss', f'{T0}', '-t', f'{T1 - T0}', '-i', SRC, '-map', '0:v', '-map', '1:a',
                        '-af', f'afade=t=in:d=0.6,afade=t=out:st={T1 - T0 - 3:.2f}:d=3,loudnorm=I=-14:TP=-1.5:LRA=11',
                        '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k',
                        '-movflags', '+faststart', '-shortest', saida], stdin=subprocess.PIPE)
n = 0; fr = SW * SH * 3
while True:
    buf = dec.stdout.read(fr)
    if len(buf) < fr: break
    t = T0 + n / FPS; n += 1
    img = np.frombuffer(buf, np.uint8).reshape(SH, SW, 3)
    i = next((k for k, (a, b) in enumerate(CENAS) if a <= t < b), len(CENAS) - 1); a, b = CENAS[i]
    z = 1.0 + 0.05 * (t - a) / max(0.5, b - a)                       # aproxima 5% ao longo da cena
    cw, ch = CW / z, SH / z
    cx = min(max(CAMS[i](t) * SW, cw / 2), SW - cw / 2); cy = SH / 2
    M = np.float32([[W / cw, 0, -(cx - cw / 2) * W / cw], [0, H / ch, -(cy - ch / 2) * H / ch]])
    out = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    for j, (a2, b2, v2, o2) in enumerate(BROLL):
        if a2 <= t < b2:
            if j not in ativos: ativos[j] = Apoio(a2, b2, v2, o2)
            q = ativos[j].quadro(t)
            if q is not None:
                k = min(1.0, (t - a2) / FUS, (b2 - t) / FUS); out = out * (1 - k) + q * k
        elif j in ativos and t >= b2:
            ativos[j].p.kill(); del ativos[j]
    for c0, c1, rgb, al, fd in CAM:
        if c0 <= t < c1:
            k = 1.0 if fd == 0 else min(1.0, (t - c0) / fd, (c1 - t) / fd)
            out = out * (1 - al * k) + rgb * (al * k)
    g = min(1.0, (t - T0) / 1.0, (T1 - t) / 2.5)                      # fade do/para o preto
    out *= max(0.0, g)
    enc.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes())
    if n % 500 == 0: print('quadro', n, round(t, 1), flush=True)
enc.stdin.close(); enc.wait(); dec.wait()
print('ok', n, 'quadros', len(CENAS), 'cenas')

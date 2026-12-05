"""Capa vertical (1080x1920) de corte de pregação no estilo das capas do @josias_aristich
(ref. 03-referencias/analises/2026-12-05-capas-josias-aristich.md): pregador recortado em cima, fundo azul-marinho
com brilho laranja atrás da cabeça, degradê marinho embaixo, título condensado negrito itálico em 2 linhas
(branco + amarelo maior), traço vermelho curvo embaixo e o nome do pregador espaçado.
Uso: python3 capa_pregacao.py recorte.png "LINHA 1" "LINHA 2" "NOME" saida.png [--fundo quadro.png]"""
import sys, argparse, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument('recorte', help='recorte do pregador, ou - para capa só com fundo e título'); ap.add_argument('l1'); ap.add_argument('l2'); ap.add_argument('nome'); ap.add_argument('saida')
ap.add_argument('--fundo'); ap.add_argument('--escala', type=float, default=0.95); ap.add_argument('--topo', type=int, default=170); ap.add_argument('--titulo_y', type=int, default=1140)
a = ap.parse_args()
F = '/home/user/editor-/05-biblioteca/fontes/'
L, H = 1080, 1920
MAR1, MAR2, AMARELO, VERM = np.array([8, 18, 58]), np.array([14, 34, 92]), (255, 210, 0), (226, 36, 40)

def arch(sz, wght=900, wdth=62):
    f = ImageFont.truetype(F + 'Archivo-Variavel.ttf', sz)
    nomes = [x['name'].decode() if isinstance(x['name'], bytes) else x['name'] for x in f.get_variation_axes()]
    f.set_variation_by_axes([wdth if 'idth' in n else wght for n in nomes]); return f

# fundo: marinho com textura do próprio quadro (desfocada e tingida) e brilho laranja atrás da cabeça
if a.recorte == '-': a.fundo = None
y = np.linspace(0, 1, H)[:, None, None]
bg = (MAR2 * (1 - y) + MAR1 * y) * np.ones((H, L, 3))
if a.fundo:
    q = Image.open(a.fundo).convert('L').resize((L, H)).filter(ImageFilter.GaussianBlur(14))
    bg *= 0.75 + 0.5 * (np.asarray(q, np.float32)[..., None] / 255)
gy, gx = np.mgrid[0:H, 0:L]
glow = np.exp(-(((gx - L / 2) / 420) ** 2 + ((gy - 520) / 300) ** 2))[..., None]
if a.recorte != '-': bg = bg * (1 - 0.85 * glow) + np.array([255, 140, 40]) * 0.85 * glow
else:   # só fundo: azul-escuro com luz suave atrás do título e cantos mais escuros
    luz = np.exp(-(((gx - L / 2) / 520) ** 2 + ((gy - (a.titulo_y + 120)) / 420) ** 2))[..., None]
    bg = bg * (0.8 + 0.45 * luz) * (1 - 0.35 * (((gx - L / 2) / L) ** 2 + ((gy - H / 2) / H) ** 2)[..., None] * 2)
img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert('RGBA')

if a.recorte != '-':
    # pregador: tira o rosa do telão (despill de magenta) e encaixa em cima
    p = Image.open(a.recorte).convert('RGBA'); arr = np.asarray(p).astype(np.float32)
    m = np.clip(np.minimum(arr[..., 0], arr[..., 2]) - arr[..., 1], 0, None)
    arr[..., 0] -= 0.85 * m; arr[..., 2] -= 0.85 * m
    p = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    hsv = np.asarray(p.convert('RGB').convert('HSV')).astype(np.float32); hue = hsv[..., 0] * 360 / 255
    alvo = ((hue >= 290) | (hue <= 6)) & (hsv[..., 1] > 70) & (hsv[..., 2] < 120)          # cabelo e bordas tingidos de rosa pelo telão
    hsv[..., 1] = np.where(alvo, hsv[..., 1] * 0.2, hsv[..., 1]); hsv[..., 2] = np.where(alvo, hsv[..., 2] * 0.7, hsv[..., 2])
    rgb = np.asarray(Image.fromarray(hsv.astype(np.uint8), 'HSV').convert('RGB')).astype(np.float32) * np.array([0.98, 1.05, 0.95])   # tira o tom rosado geral
    rgb = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(3, 60, 2))
    rgb.putalpha(p.split()[3]); p = rgb
    w = int(p.width * a.escala * L / p.width * 1.15); p = p.resize((w, w), Image.LANCZOS)
    sh = Image.new('RGBA', p.size, (0, 0, 0, 0)); sh.putalpha(p.split()[3].filter(ImageFilter.GaussianBlur(25)).point(lambda v: v * 0.55))
    img.alpha_composite(sh, ((L - w) // 2, a.topo + 18)); img.alpha_composite(p, ((L - w) // 2, a.topo))

# degradê marinho por cima da parte de baixo
g = (np.clip((np.arange(H) - (a.titulo_y - 260)) / 520, 0, 1) ** 1.3) * (a.recorte != '-')
deg = np.zeros((H, L, 4), np.uint8); deg[..., :3] = MAR1; deg[..., 3] = (g * 255).astype(np.uint8)[:, None]
img.alpha_composite(Image.fromarray(deg))

# título: condensado, negrito, itálico (inclinado), linha 2 amarela e maior
def linha(txt, sz, cor, larg_max):
    f = arch(sz)
    while ImageDraw.Draw(Image.new('L', (1, 1))).textlength(txt, font=f) > larg_max: sz -= 4; f = arch(sz)
    w = int(ImageDraw.Draw(Image.new('L', (1, 1))).textlength(txt, font=f)) + 80; h = int(sz * 1.25)
    t = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(t).text((20, 0), txt, font=f, fill=cor)
    k = 0.24; t = t.transform((w + int(k * h), h), Image.AFFINE, (1, k, -k * h, 0, 1, 0), Image.BICUBIC)
    s = Image.new('RGBA', t.size, (0, 0, 0, 0)); s.putalpha(t.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v: v * 0.8))
    out = Image.new('RGBA', t.size, (0, 0, 0, 0)); out.alpha_composite(s, (0, 0)); out.alpha_composite(t)
    bb = t.getbbox(); return out, bb
t1, b1 = linha(a.l1, 150, (255, 255, 255, 255), 900)
t2, b2 = linha(a.l2, 200, AMARELO + (255,), 980)
y1 = a.titulo_y
img.alpha_composite(t1, ((L - (b1[2] - b1[0])) // 2 - b1[0], y1))
y2 = y1 + (b1[3]) - 22
img.alpha_composite(t2, ((L - (b2[2] - b2[0])) // 2 - b2[0], y2))
# traço vermelho curvo, mais grosso no meio
yb = y2 + b2[3] + 30; tr = Image.new('RGBA', (L, 80), (0, 0, 0, 0)); d = ImageDraw.Draw(tr)
xs = np.linspace(250, 830, 120)
for i in range(len(xs) - 1):
    u = (xs[i] - 250) / 580; esp = 4 + 16 * np.sin(np.pi * u)
    yy = 40 - 16 * np.sin(np.pi * u)
    d.line([(xs[i], yy), (xs[i + 1], 40 - 16 * np.sin(np.pi * (xs[i + 1] - 250) / 580))], fill=VERM + (255,), width=int(esp))
img.alpha_composite(tr, (0, yb - 40))
# nome do pregador, espaçado
fn = ImageFont.truetype(F + 'DMSerifDisplay-Italic.ttf', 40) if False else arch(34, 700, 100)
nome = '   '.join(' '.join(p) for p in a.nome.upper().split()); dn = ImageDraw.Draw(img)
wn = dn.textlength(nome, font=fn); dn.text(((L - wn) / 2, yb + 34), nome, font=fn, fill=(235, 235, 240, 255))
img.convert('RGB').save(a.saida, quality=95); print('ok', a.saida)

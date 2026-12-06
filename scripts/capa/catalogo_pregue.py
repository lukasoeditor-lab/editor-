"""Imagem do catálogo de preços da Pregue (1080x1920) para mandar no WhatsApp. Cores da marca: azul-escuro, preto e branco; Archivo condensada + DM Serif itálica."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
F = '/home/user/editor-/05-biblioteca/fontes/'
L, H = 1080, 1920
BG, OFF, GOLD, CARD = (5, 6, 10), (255, 255, 255), (96, 150, 255), (12, 22, 48)   # GOLD = destaque azul
def arch(sz, wght=800, wdth=70):
    f = ImageFont.truetype(F + 'Archivo-Variavel.ttf', sz)
    n = [x['name'].decode() if isinstance(x['name'], bytes) else x['name'] for x in f.get_variation_axes()]
    f.set_variation_by_axes([wdth if 'idth' in k else wght for k in n]); return f
serif = lambda sz: ImageFont.truetype(F + 'DMSerifDisplay-Italic.ttf', sz)
gy, gx = np.mgrid[0:H, 0:L]
luz = np.exp(-(((gx - L / 2) / 900) ** 2 + ((gy - 300) / 900) ** 2))[..., None]
img = Image.fromarray(np.clip(np.array(BG) * (1 - luz) + np.array([14, 38, 105]) * luz, 0, 255).astype(np.uint8)).convert('RGBA')
d = ImageDraw.Draw(img)
def centro(y, t, f, cor, esp=0):
    w = sum(d.textlength(c, font=f) for c in t) + esp * (len(t) - 1); x = (L - w) / 2
    for c in t: d.text((x, y), c, font=f, fill=cor); x += d.textlength(c, font=f) + esp
centro(110, 'PREGUE • ALÉM DO PÚLPITO', arch(28, 600, 100), (190, 205, 235), 12)
centro(175, 'CATÁLOGO', arch(190), OFF)
centro(385, 'cortes de pregação editados para o seu perfil', serif(46), (170, 195, 245))
ITENS = [('EDIÇÃO SIMPLES', '1 vídeo', '40', None, False), ('EDIÇÃO PREMIUM', '1 vídeo', '75', None, True),
         ('COMBO SIMPLES', '3 vídeos', '100', 'economize R$20', False), ('COMBO PREMIUM', '3 vídeos', '200', 'economize R$25', True)]
y = 500
for nome, qtd, preco, eco, prem in ITENS:
    h = 250; x0, x1 = 70, L - 70
    card = Image.new('RGBA', (L, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
    cd.rounded_rectangle([x0, y, x1, y + h], 34, fill=((16, 34, 82, 255) if prem else CARD + (255,)), outline=(GOLD + (255,)) if prem else (40, 56, 96, 255), width=3 if prem else 2)
    img.alpha_composite(card); d = ImageDraw.Draw(img)
    if prem:
        tag = 'PREMIUM'; ft = arch(24, 800, 100); tw = d.textlength(tag, font=ft) + 9 * 6
        d.rounded_rectangle([x0 + 44, y - 20, x0 + 44 + tw + 40, y + 22], 21, fill=(37, 99, 235))
        xx = x0 + 64
        for c in tag: d.text((xx, y - 14), c, font=ft, fill=(255, 255, 255)); xx += d.textlength(c, font=ft) + 6
    d.text((x0 + 48, y + 50), nome, font=arch(76), fill=OFF)
    d.text((x0 + 50, y + 150), qtd, font=serif(48), fill=(170, 195, 245))
    if eco: d.text((x0 + 50 + d.textlength(qtd, font=serif(48)) + 24, y + 166), '•  ' + eco, font=arch(30, 600, 100), fill=(200, 210, 230))
    fp, fr = arch(150, 900, 70), arch(48, 800, 80)
    wp = d.textlength(preco, font=fp); xp = x1 - 50 - wp
    d.text((xp, y + 42), preco, font=fp, fill=OFF)
    d.text((xp - d.textlength('R$', font=fr) - 10, y + 72), 'R$', font=fr, fill=OFF)
    y += h + 36
bw, bh, by = 760, 104, y + 30
d.rounded_rectangle([(L - bw) / 2, by, (L + bw) / 2, by + bh], bh // 2, fill=OFF)
centro(by + 24, 'RESPONDA COM A SUA OPÇÃO', arch(46, 800, 90), (8, 20, 52), 2)
centro(by + bh + 50, '@pregue.oficial', arch(40, 600, 100), (210, 220, 240))
out = '/home/user/editor-/outputs/Pregue - Catalogo de precos.png'
img.convert('RGB').save(out); print('ok', out)

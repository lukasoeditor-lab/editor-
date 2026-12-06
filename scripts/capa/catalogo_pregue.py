"""Imagem do catálogo de preços da Pregue (1080x1920), na identidade da marca: preto, off-white, dourado, Archivo condensada + DM Serif itálica."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
F = '/home/user/editor-/05-biblioteca/fontes/'
L, H = 1080, 1920
BG, OFF, GOLD, CARD = (11, 11, 12), (244, 241, 234), (232, 176, 75), (24, 24, 27)
def arch(sz, wght=800, wdth=70):
    f = ImageFont.truetype(F + 'Archivo-Variavel.ttf', sz)
    n = [x['name'].decode() if isinstance(x['name'], bytes) else x['name'] for x in f.get_variation_axes()]
    f.set_variation_by_axes([wdth if 'idth' in k else wght for k in n]); return f
serif = lambda sz: ImageFont.truetype(F + 'DMSerifDisplay-Italic.ttf', sz)
gy, gx = np.mgrid[0:H, 0:L]
luz = np.exp(-(((gx - L / 2) / 700) ** 2 + ((gy + 100) / 650) ** 2))[..., None]
img = Image.fromarray(np.clip(np.array(BG) * (1 - luz) + np.array([70, 50, 20]) * luz, 0, 255).astype(np.uint8)).convert('RGBA')
d = ImageDraw.Draw(img)
def centro(y, t, f, cor, esp=0):
    w = sum(d.textlength(c, font=f) for c in t) + esp * (len(t) - 1); x = (L - w) / 2
    for c in t: d.text((x, y), c, font=f, fill=cor); x += d.textlength(c, font=f) + esp
centro(110, 'PREGUE • ALÉM DO PÚLPITO', arch(28, 600, 100), (200, 197, 190), 12)
centro(175, 'CATÁLOGO', arch(190), OFF)
centro(385, 'cortes de pregação editados para o seu perfil', serif(46), GOLD)
ITENS = [('EDIÇÃO SIMPLES', '1 vídeo', '40', None, False), ('EDIÇÃO PREMIUM', '1 vídeo', '75', None, True),
         ('COMBO SIMPLES', '3 vídeos', '100', 'economize R$20', False), ('COMBO PREMIUM', '3 vídeos', '200', 'economize R$25', True)]
y = 500
for nome, qtd, preco, eco, prem in ITENS:
    h = 250; x0, x1 = 70, L - 70
    card = Image.new('RGBA', (L, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
    cd.rounded_rectangle([x0, y, x1, y + h], 34, fill=CARD + (255,), outline=(GOLD + (255,)) if prem else (60, 60, 66, 255), width=3 if prem else 2)
    img.alpha_composite(card); d = ImageDraw.Draw(img)
    if prem:
        tag = 'PREMIUM'; ft = arch(24, 800, 100); tw = d.textlength(tag, font=ft) + 9 * 6
        d.rounded_rectangle([x0 + 44, y - 20, x0 + 44 + tw + 40, y + 22], 21, fill=GOLD)
        xx = x0 + 64
        for c in tag: d.text((xx, y - 14), c, font=ft, fill=(26, 18, 6)); xx += d.textlength(c, font=ft) + 6
    d.text((x0 + 48, y + 50), nome, font=arch(76), fill=OFF)
    d.text((x0 + 50, y + 150), qtd, font=serif(48), fill=GOLD)
    if eco: d.text((x0 + 50 + d.textlength(qtd, font=serif(48)) + 24, y + 166), '•  ' + eco, font=arch(30, 600, 100), fill=(190, 187, 180))
    fp, fr = arch(150, 900, 70), arch(48, 800, 80)
    wp = d.textlength(preco, font=fp); xp = x1 - 50 - wp
    d.text((xp, y + 42), preco, font=fp, fill=GOLD if prem else OFF)
    d.text((xp - d.textlength('R$', font=fr) - 10, y + 72), 'R$', font=fr, fill=GOLD if prem else OFF)
    y += h + 36
bw, bh, by = 620, 104, y + 30
d.rounded_rectangle([(L - bw) / 2, by, (L + bw) / 2, by + bh], bh // 2, fill=GOLD)
centro(by + 22, 'PEÇA O SEU CORTE', arch(54, 800, 90), (26, 18, 6), 3)
centro(by + bh + 50, '@pregue.oficial', arch(40, 600, 100), (220, 217, 210))
out = '/home/user/editor-/outputs/Pregue - Catalogo de precos.png'
img.convert('RGB').save(out); print('ok', out)

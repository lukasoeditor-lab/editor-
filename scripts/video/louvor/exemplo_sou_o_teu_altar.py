"""Corte de louvor vertical no estilo 'estúdio' (ref. 2026-12-04-louvor-estudio-fogo):
planos 9:16 parados com aproximação lenta, detalhes de instrumento, letra frase a frase, logo, fade do/para o preto."""
import json, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SRC = 'src.mp4'; T0, T1 = 135.5, 162.0; DUR = T1 - T0
FPS = 24000 / 1001
# (fonte_ini, fonte_fim, centro_x, saída_ini): planos sincronizados usam o mesmo tempo da música; detalhes vêm de outro ponto do clipe
PLANOS = [  # segue os cortes do próprio clipe (já alterna voz, guitarra, backing e bateria)
    (135.50, 136.26, 0.30, None), (136.26, 137.51, 0.50, None), (137.51, 139.14, 0.48, None),
    (139.14, 141.25, 0.52, None), (141.25, 143.39, 0.48, None), (143.39, 146.19, 0.50, None),
    (146.19, 147.30, 0.44, None), (147.30, 148.90, 0.25, None), (148.90, 150.84, 0.45, None), (150.84, 152.15, 0.42, None),
    (152.15, 153.61, 0.36, None), (153.61, 155.82, 0.46, None), (155.82, 157.49, 0.48, None),
    (157.49, 158.66, 0.33, None), (158.66, 159.95, 0.45, None), (159.95, 160.90, 0.53, None),
    (160.90, 162.00, 0.41, None),
]
LETRA = [  # (início da fala, fim, linhas)
    (136.24, 142.45, ['VEM, SENHOR,', 'E FAZ OUTRA VEZ']),
    (142.50, 148.70, ['COMO EM ATOS 2,', 'EM JERUSALÉM']),
    (148.90, 152.40, ['SOPRA SOBRE MIM', 'O TEU ESPÍRITO']),
    (152.44, 158.40, ['SOU O TEU ALTAR,', 'PODES VIR, PODES ME QUEIMAR']),
]
F = '/home/user/editor-/05-biblioteca/fontes/'
W, H = 1080, 1920

def sombra(img, raio=10, alpha=170):
    a = img.split()[3].filter(ImageFilter.GaussianBlur(raio)).point(lambda v: v * alpha // 255)
    s = Image.new('RGBA', img.size, (0, 0, 0, 0)); s.putalpha(a)
    return Image.alpha_composite(s, img)

def legenda(linhas, nome):
    f = ImageFont.truetype(F + 'PlusJakartaSans-700.ttf', 46)
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    y = int(H * 0.62) - (len(linhas) * 58) // 2
    for l in linhas:
        w = d.textlength(l, font=f); d.text(((W - w) / 2, y), l, font=f, fill=(255, 255, 255, 255)); y += 58
    sombra(img, 8, 200).save(nome)

def logo(nome, y_centro):
    """Logo do louvor: 'Sou o teu' em serifa itálica fina + 'ALTAR' grande espaçado + linha e nomes."""
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    f1 = ImageFont.truetype(F + 'InstrumentSerif-Italic.ttf', 92)
    f2 = ImageFont.truetype(F + 'PlusJakartaSans-800.ttf', 150)
    f3 = ImageFont.truetype(F + 'PlusJakartaSans-700.ttf', 30)
    ouro = (236, 205, 150, 255)
    t1 = 'Sou o teu'; w1 = d.textlength(t1, font=f1)
    t2 = 'ALTAR'; esp = 26; w2 = sum(d.textlength(c, font=f2) for c in t2) + esp * (len(t2) - 1)
    y = y_centro - 150
    d.text(((W - w1) / 2, y), t1, font=f1, fill=ouro)
    x = (W - w2) / 2; y2 = y + 78
    for c in t2: d.text((x, y2), c, font=f2, fill=(255, 255, 255, 255)); x += d.textlength(c, font=f2) + esp
    yl = y2 + 190; d.line([(W / 2 - 170, yl), (W / 2 + 170, yl)], fill=ouro, width=2)
    t3 = 'S É R G I O   A L B U Q U E R Q U E   &   J O N A T H A N'; w3 = d.textlength(t3, font=f3)
    d.text(((W - w3) / 2, yl + 22), t3, font=f3, fill=(255, 255, 255, 230))
    # brilho suave atrás das letras
    glow = img.filter(ImageFilter.GaussianBlur(18)); glow.putalpha(glow.split()[3].point(lambda v: v * 90 // 255))
    sombra(Image.alpha_composite(glow, img), 14, 190).save(nome)

for i, (_, _, l) in enumerate(LETRA): legenda(l, f'leg{i}.png')
logo('logo_topo.png', int(H * 0.22)); logo('logo_fim.png', int(H * 0.47))

ins, fc, cad = [], [], []
t_out = 0.0
for k, (a, b, xc, sai) in enumerate(PLANOS):
    d = b - a; cw = 608; x = int(min(max(xc * 1920 - cw / 2, 0), 1920 - cw)); n = round(d * FPS) + 2
    ins += ['-ss', f'{a:.3f}', '-t', f'{d + 0.2:.3f}', '-i', SRC]
    fc.append(f"[{k}:v:0]fps={FPS},crop={cw}:1080:{x}:0,scale=1620:2880:flags=lanczos,"
              f"zoompan=z='1+0.06*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps={FPS},"
              f"trim=duration={d:.3f},setpts=PTS-STARTPTS,setsar=1[v{k}]")
    cad.append(f'[v{k}]'); t_out += d
fc.append(''.join(cad) + f'concat=n={len(PLANOS)}:v=1:a=0[base]')
k0 = len(PLANOS); ins += ['-ss', f'{T0:.3f}', '-t', f'{DUR:.3f}', '-i', SRC]
ultimo = '[base]'; idx = k0 + 1
over = [(f'leg{i}.png', a - T0, b - T0) for i, (a, b, _) in enumerate(LETRA)]
over += [('logo_topo.png', 0.35, 3.6), ('logo_fim.png', DUR - 2.4, DUR)]
for j, (png, a, b) in enumerate(over):
    ins += ['-loop', '1', '-t', f'{DUR:.3f}', '-i', png]
    fade = f",fade=t=in:st={a:.3f}:d=0.45:alpha=1,fade=t=out:st={b - 0.45:.3f}:d=0.45:alpha=1" if png.startswith('logo') else ''
    fc.append(f"[{idx}:v]format=rgba{fade}[o{j}]")
    fc.append(f"{ultimo}[o{j}]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[c{j}]"); ultimo = f'[c{j}]'; idx += 1
fc.append(f"{ultimo}fade=t=in:st=0:d=0.8,fade=t=out:st={DUR - 1.3:.3f}:d=1.3,format=yuv420p[vo]")
fc.append(f"[{k0}:a]afade=t=in:d=0.4,afade=t=out:st={DUR - 1.5:.3f}:d=1.5,loudnorm=I=-14:TP=-1.5:LRA=9[ao]")
open('fc.txt', 'w').write(';\n'.join(fc))
out = '/home/user/editor-/outputs/Louvor - Sou o teu Altar (refrao).mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex_script', 'fc.txt', '-map', '[vo]', '-map', '[ao]',
                '-t', f'{DUR:.3f}', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-r', f'{FPS}', '-c:a', 'aac', '-b:a', '256k',
                '-movflags', '+faststart', out], check=True)
print('ok', round(t_out, 2), round(DUR, 2))

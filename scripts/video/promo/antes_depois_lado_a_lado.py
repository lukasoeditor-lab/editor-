"""Promo Pregue: ANTES e DEPOIS lado a lado + CTA embaixo (identidade Pregue: fundo preto, off-white, dourado).
ANTES = o mesmo corte só cortado (sem respiração), sem legenda, sem efeito, sem trilha (prep/base.mp4 do corte).
DEPOIS = o corte pronto. O som é o do DEPOIS (a voz está no mesmo tempo nos dois).
Uso: python3 antes_depois_lado_a_lado.py <antes.mp4> <depois.mp4> <saida.mp4> [preço]"""
import subprocess, sys, os, tempfile
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ANTES, DEPOIS, SAIDA = sys.argv[1:4]
PRECO = sys.argv[4] if len(sys.argv) > 4 else 'R$40'
F = '/home/user/editor-/05-biblioteca/fontes/'
L, A = 1080, 1920
BG, OFF, GOLD = (11, 11, 12), (244, 241, 234), (232, 176, 75)
VW, VH, VY, GAP = 500, 889, 372, 24
VX = [(L - 2 * VW - GAP) // 2, (L - 2 * VW - GAP) // 2 + VW + GAP]
tmp = tempfile.mkdtemp()

def arch(sz, wght=800, wdth=70):
    f = ImageFont.truetype(F + 'Archivo-Variavel.ttf', sz)
    eixos = {a['name'].decode() if isinstance(a['name'], bytes) else a['name']: a for a in f.get_variation_axes()}
    f.set_variation_by_axes([wdth if 'idth' in n else wght for n in eixos]); return f
serif = lambda sz: ImageFont.truetype(F + 'DMSerifDisplay-Italic.ttf', sz)

def centro(d, y, txt, f, cor, esp=0):
    w = sum(d.textlength(c, font=f) for c in txt) + esp * (len(txt) - 1); x = (L - w) / 2
    for c in txt: d.text((x, y), c, font=f, fill=cor); x += d.textlength(c, font=f) + esp

def dur(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))

# --- fundo com textos e molduras ---
bg = Image.new('RGB', (L, A), BG)
glow = Image.new('L', (L, A), 0); ImageDraw.Draw(glow).ellipse([-200, -500, L + 200, 520], fill=60)
bg = Image.composite(Image.new('RGB', (L, A), (60, 44, 18)), bg, glow.filter(ImageFilter.GaussianBlur(160)))
d = ImageDraw.Draw(bg)
centro(d, 64, 'PREGUE • ALÉM DO PÚLPITO', arch(26, 600, 100), (200, 197, 190), esp=11)
centro(d, 116, 'VEJA A DIFERENÇA', arch(118), OFF)
centro(d, 250, 'o mesmo corte, editado pela Pregue', serif(52), GOLD)
for x, cor in zip(VX, [(70, 70, 74), GOLD]):   # moldura fina em volta de cada vídeo
    d.rounded_rectangle([x - 3, VY - 3, x + VW + 2, VY + VH + 2], radius=30, outline=cor, width=3)
# CTA
y = 1300
centro(d, y, 'FAÇA O SEU CORTE', arch(104), OFF)
fs, fp = serif(84), arch(150)
w1 = d.textlength('por apenas ', font=fs); w2 = d.textlength(PRECO, font=fp); x = (L - w1 - w2) / 2
d.text((x, y + 150), 'por apenas ', font=fs, fill=GOLD); d.text((x + w1, y + 112), PRECO, font=fp, fill=GOLD)
bw, bh, by = 560, 96, 1592
d.rounded_rectangle([(L - bw) / 2, by, (L + bw) / 2, by + bh], radius=bh // 2, fill=GOLD)
fb = arch(50, 800, 90); tb = 'CLIQUE NO LINK'; centro(d, by + 18, tb, fb, (26, 18, 6), esp=3)
bg.save(f'{tmp}/bg.png')

# --- rótulos ANTES / DEPOIS (por cima do vídeo) ---
rot = Image.new('RGBA', (L, A), (0, 0, 0, 0)); dr = ImageDraw.Draw(rot); fr = arch(30, 800, 100)
for x, txt, fundo, cor in [(VX[0], 'ANTES', (20, 20, 22, 215), OFF), (VX[1], 'DEPOIS', GOLD + (255,), (26, 18, 6))]:
    w = dr.textlength(txt, font=fr) + 4 * 5 + 44
    dr.rounded_rectangle([x + 18, VY + 18, x + 18 + w, VY + 18 + 54], radius=27, fill=fundo)
    xx = x + 18 + 22
    for c in txt: dr.text((xx, VY + 26), c, font=fr, fill=cor); xx += dr.textlength(c, font=fr) + 5
rot.save(f'{tmp}/rot.png')

# --- máscara de cantos arredondados e dedo 👇 ---
m = Image.new('L', (VW, VH), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, VW - 1, VH - 1], radius=28, fill=255); m.save(f'{tmp}/mask.png')
fe = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
de = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); ImageDraw.Draw(de).text((8, 8), '👇', font=fe, embedded_color=True)
de.crop(de.getbbox()).resize((104, 104), Image.LANCZOS).save(f'{tmp}/dedo.png')

D = dur(DEPOIS)
fc = (f"[3:v]format=gray,split[m1][m2];[1:v]scale={VW}:{VH}:flags=lanczos,setsar=1,format=rgba[d0];[d0][m1]alphamerge[dv];"
      f"[2:v]scale={VW}:{VH}:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop_duration={D},format=rgba[a0];[a0][m2]alphamerge[av];"
      f"[0:v][av]overlay={VX[0]}:{VY}:shortest=0[b1];[b1][dv]overlay={VX[1]}:{VY}[b2];[b2][4:v]overlay=0:0[b3];"
      f"[b3][5:v]overlay=x={(L - 104) // 2}:y='{by + bh + 22}+14*abs(sin(t*4.2))'[b4];"
      f"[b4]trim=duration={D:.3f},fade=t=in:d=0.35,fade=t=out:st={D - 0.6:.3f}:d=0.6,format=yuv420p[vo];"
      f"[1:a]afade=t=out:st={D - 0.6:.3f}:d=0.6,loudnorm=I=-14:TP=-1.5:LRA=11[ao]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', '30', '-i', f'{tmp}/bg.png', '-i', DEPOIS, '-i', ANTES,
                '-loop', '1', '-i', f'{tmp}/mask.png', '-loop', '1', '-i', f'{tmp}/rot.png', '-loop', '1', '-i', f'{tmp}/dedo.png',
                '-filter_complex', fc, '-map', '[vo]', '-map', '[ao]', '-t', f'{D:.3f}', '-r', '30', '-c:v', 'libx264', '-crf', '18',
                '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', SAIDA], check=True)
print('ok', round(D, 2), SAIDA)

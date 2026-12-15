"""Capa no estilo "espiral" (referência: @pastordanielsantana): quadro do vídeo nítido como foto,
fundo com o próprio pregador girando em espiral colorida e título em caixa alta condensada à esquerda.

Uso:
  python3 capa_espiral.py video.mp4 SEGUNDO "x0,y0,w,h" "LINHA 1|LINHA 2|LINHA 3" saida.png [--cor teal|laranja|vermelho|roxo] [--destaque N --cor_destaque R,G,B --caixa] [--arroba @fulano]

x0,y0,w,h: recorte do quadro original (proporção perto de 4:5 ou 9:16) com o pregador do peito para cima.
Precisa: /tmp/work/models/esr/realesr-general-x4v3.pth, /tmp/work/models/face/{gfpgan_1.4.onnx,face_landmarker.task}, rembg.
"""
import sys, os, subprocess, argparse, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
FONTES = os.path.join(AQUI, '../../../05-biblioteca/fontes')
MOD = '/tmp/work/models'
ap = argparse.ArgumentParser()
ap.add_argument('video'); ap.add_argument('t', type=float); ap.add_argument('box'); ap.add_argument('titulo'); ap.add_argument('out')
ap.add_argument('--cor', default='teal'); ap.add_argument('--arroba', default=''); ap.add_argument('--fonte', default='BebasNeue-Regular.ttf')
ap.add_argument('--tam', type=int, default=176); ap.add_argument('--zoom', type=float, default=1.15); ap.add_argument('--sem_gfpgan', action='store_true'); ap.add_argument('--rosto_y', type=float, default=0.30)
ap.add_argument('--destaque', type=int, default=-1); ap.add_argument('--cor_destaque', default='255,138,40'); ap.add_argument('--caixa', action='store_true')
a = ap.parse_args()
W, H = 1080, 1920
tmp = os.path.splitext(a.out)[0] + '_tmp'; os.makedirs(tmp, exist_ok=True)

# 1) quadro + recorte + ampliação 4x
x0, y0, w, h = map(int, a.box.split(','))
if a.video.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')): cv2.imwrite(f'{tmp}/q.png', cv2.imread(a.video))   # foto pronta (ex.: gerada por IA)
else: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a.t), '-i', a.video, '-frames:v', '1', f'{tmp}/q.png'], check=True)
q = cv2.imread(f'{tmp}/q.png')[y0:y0 + h, x0:x0 + w]
cv2.imwrite(f'{tmp}/crop.png', q)
if not os.path.exists(f'{tmp}/up.png'):
    import torch, torch.nn as nn, torch.nn.functional as F
    class SRVGG(nn.Module):
        def __init__(s, nf=64, nc=32, up=4):
            super().__init__(); s.up = up
            b = [nn.Conv2d(3, nf, 3, 1, 1), nn.PReLU(num_parameters=nf)]
            for _ in range(nc): b += [nn.Conv2d(nf, nf, 3, 1, 1), nn.PReLU(num_parameters=nf)]
            b += [nn.Conv2d(nf, 3 * up * up, 3, 1, 1)]; s.body = nn.ModuleList(b); s.ps = nn.PixelShuffle(up)
        def forward(s, x):
            o = x
            for m in s.body: o = m(o)
            return s.ps(o) + F.interpolate(x, scale_factor=s.up, mode='nearest')
    m = SRVGG(); sd = torch.load(f'{MOD}/esr/realesr-general-x4v3.pth', map_location='cpu'); m.load_state_dict(sd.get('params', sd)); m.eval()
    x = torch.from_numpy(cv2.cvtColor(q, cv2.COLOR_BGR2RGB).astype(np.float32) / 255).permute(2, 0, 1)[None]
    with torch.no_grad(): y = m(x).clamp(0, 1)[0].permute(1, 2, 0).numpy()
    cv2.imwrite(f'{tmp}/up.png', cv2.cvtColor((y * 255).round().astype(np.uint8), cv2.COLOR_RGB2BGR))
up = cv2.imread(f'{tmp}/up.png')
lz = cv2.resize(q, (up.shape[1], up.shape[0]), interpolation=cv2.INTER_LANCZOS4)
up = cv2.addWeighted(up, 0.65, lz, 0.35, 0)

# 2) rosto nítido (GFPGAN 1.4, alinhamento FFHQ 512)
import mediapipe as mp, onnxruntime as ort
from mediapipe.tasks.python import vision, BaseOptions
fl = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=f'{MOD}/face/face_landmarker.task'), num_faces=1))
r = fl.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(up, cv2.COLOR_BGR2RGB)))
face_c = None
if r.face_landmarks:
    L = r.face_landmarks[0]; P = lambda ids: np.mean([[L[i].x * up.shape[1], L[i].y * up.shape[0]] for i in ids], 0)
    pts = np.array([P([33, 133]), P([362, 263]), P([1]), P([61]), P([291])], np.float32)
    face_c = pts[:3].mean(0)
    tpl = np.array([[0.37691676, 0.46864664], [0.62285697, 0.46912813], [0.50123859, 0.61331904], [0.39308822, 0.72541100], [0.61150205, 0.72490465]], np.float32) * 512
    M, _ = cv2.estimateAffinePartial2D(pts, tpl)
if r.face_landmarks and not a.sem_gfpgan:
    crop = cv2.warpAffine(up, M, (512, 512), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    inp = (cv2.cvtColor(crop, cv2.COLOR_BGR2RGB).astype(np.float32) / 255 - 0.5) / 0.5
    s = ort.InferenceSession(f'{MOD}/face/gfpgan_1.4.onnx', providers=['CPUExecutionProvider'])
    out = s.run(None, {'input': inp.transpose(2, 0, 1)[None]})[0][0].transpose(1, 2, 0)
    out = cv2.cvtColor(((out.clip(-1, 1) + 1) / 2 * 255).astype(np.uint8), cv2.COLOR_RGB2BGR)
    out = cv2.addWeighted(out, 0.6, crop, 0.4, 0)
    mask = np.zeros((512, 512), np.float32); cv2.rectangle(mask, (40, 40), (472, 472), 1, -1); mask = cv2.GaussianBlur(mask, (0, 0), 22)
    Mi = cv2.invertAffineTransform(M)
    back = cv2.warpAffine(out, Mi, (up.shape[1], up.shape[0]), flags=cv2.INTER_CUBIC)
    mb = cv2.warpAffine(mask, Mi, (up.shape[1], up.shape[0]))[..., None]
    up = (back * mb + up * (1 - mb)).astype(np.uint8)
cv2.imwrite(f'{tmp}/rosto.png', up); print('rosto encontrado' if face_c is not None else 'ROSTO NÃO ENCONTRADO', face_c)

# 3) pessoa recortada, encaixada no quadro 1080x1920 (rosto em rosto_y)
from rembg import remove, new_session
sc = W * a.zoom / up.shape[1]
pr = cv2.resize(up, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
cut = np.array(remove(Image.fromarray(cv2.cvtColor(pr, cv2.COLOR_BGR2RGB)), session=new_session('u2net_human_seg')))
al8 = (cut[..., 3] > 110).astype(np.uint8); n_, lab, st, _ = cv2.connectedComponentsWithStats(al8)
if n_ > 1:
    areas = st[1:, cv2.CC_STAT_AREA]; keep = 1 + np.where(areas > areas.max() * 0.01)[0]
    cut[..., 3] = np.where(np.isin(lab, keep), cut[..., 3], 0).astype(np.uint8)
fora = (cut[..., 3] <= 110).astype(np.uint8); ff = fora.copy(); hh, ww = ff.shape
mk = np.zeros((hh + 2, ww + 2), np.uint8)
for sx, sy in [(0, 0), (ww - 1, 0), (0, hh // 3), (ww - 1, hh // 3)]:
    if ff[sy, sx]: cv2.floodFill(ff, mk, (sx, sy), 2)
buraco = (ff == 1)
cut[..., 3][buraco] = 255
rampa = np.clip(np.linspace(cut.shape[0], 0, cut.shape[0]) / 140, 0, 1)[:, None]
cut[..., 3] = (cut[..., 3] * rampa).astype(np.uint8)
fc = (face_c * sc) if face_c is not None else np.array([pr.shape[1] / 2, pr.shape[0] * 0.25])
ox, oy = int(W / 2 - fc[0]), int(H * a.rosto_y - fc[1])
def coloca(img, ox, oy, ch):
    can = np.zeros((H, W, ch), img.dtype)
    xa, ya, xb, yb = max(0, ox), max(0, oy), min(W, ox + img.shape[1]), min(H, oy + img.shape[0])
    can[ya:yb, xa:xb] = img[ya - oy:yb - oy, xa - ox:xb - ox]; return can
pessoa = coloca(cut, ox, oy, 4).astype(np.float32) / 255
cen = np.array([W / 2, H * a.rosto_y + 80], np.float32)

# 4) fundo: a própria pessoa girando (rastro em espiral) + riscos de luz, tudo na paleta
PAL = {'roxo': [(0.015, 0.015, 0.06), (0.20, 0.13, 0.50), (0.55, 0.55, 1.00)],
       'teal': [(0.015, 0.05, 0.065), (0.03, 0.36, 0.42), (0.45, 0.92, 0.95)],
       'laranja': [(0.06, 0.035, 0.02), (0.58, 0.30, 0.11), (1.00, 0.80, 0.55)],
       'vermelho': [(0.05, 0.02, 0.025), (0.58, 0.09, 0.11), (1.00, 0.58, 0.48)]}[a.cor]
c0, c1, c2 = [np.array(c, np.float32) for c in PAL]
R = int(np.hypot(W, H)); NA = 1440
def espiral(img, k_ang, k_rad):
    pol = cv2.warpPolar(img, (R, NA), tuple(cen), R, cv2.WARP_POLAR_LINEAR)
    pol = cv2.blur(np.vstack([pol[-k_ang:], pol, pol[:k_ang]]), (1, 2 * k_ang + 1))[k_ang:-k_ang]
    if k_rad > 1: pol = cv2.blur(pol, (k_rad, 1))
    return cv2.warpPolar(pol, (W, H), tuple(cen), R, cv2.WARP_POLAR_LINEAR | cv2.WARP_INVERSE_MAP)
grande = cv2.warpAffine(pessoa, cv2.getRotationMatrix2D(tuple(cen), -8, 1.22), (W, H))
pm = np.dstack([grande[..., :3] * grande[..., 3:4], grande[..., 3]])
sm = espiral(pm, 120, 31)
lum_s = sm[..., :3].mean(2) / np.maximum(sm[..., 3], 1e-3)
dens = np.clip(sm[..., 3] * 1.6, 0, 1)
rng = np.random.default_rng(7)
riscos = rng.random((NA, R)).astype(np.float32) ** 6
riscos = cv2.blur(np.vstack([riscos[-90:], riscos, riscos[:90]]), (1, 181))[90:-90]
riscos = cv2.warpPolar(cv2.GaussianBlur(riscos, (3, 1), 0), (W, H), tuple(cen), R, cv2.WARP_POLAR_LINEAR | cv2.WARP_INVERSE_MAP)
riscos = riscos / (riscos.max() + 1e-6)
yy, xx = np.mgrid[0:H, 0:W]; d = np.hypot((xx - cen[0]) / W, (yy - cen[1]) / H)
anel = np.exp(-((d - 0.36) / 0.20) ** 2)
t = np.clip(0.06 + dens * (0.10 + 0.45 * np.clip(lum_s * 1.8, 0, 1)) + riscos * anel * 1.1 + 0.18 * anel, 0, 1)[..., None] ** 1.25 * 0.72
cor = np.where(t < 0.5, c0 + (c1 - c0) * (t / 0.5), c1 + (c2 - c1) * ((t - 0.5) / 0.5))
vig = np.clip(1.2 - d * 1.4, 0.2, 1)[..., None]
fundo = cor * vig
ACC = {'roxo': (0.10, 0.35, 0.95), 'teal': (0.95, 0.45, 0.15), 'laranja': (0.10, 0.55, 0.65), 'vermelho': (0.10, 0.45, 0.55)}[a.cor]
ang = np.arctan2(yy - cen[1], xx - cen[0])
luz = np.exp(-((ang + 2.3) / 0.5) ** 2) * anel * (0.4 + riscos * 0.9)
fundo = np.clip(fundo + luz[..., None] * np.array(ACC, np.float32) * 0.6, 0, 1)
# 5) pessoa com cor de cinema (sombras frias, pele quente) e contraste
p = pessoa[..., :3]; al = pessoa[..., 3:4]
lp = p.mean(2, keepdims=True)
p = p * (1 - 0.18 * (lp < 0.3)) + (lp < 0.3) * c1 * 0.18
p = np.clip((p - 0.5) * 1.10 + 0.5 + 0.01, 0, 1)
borda = cv2.GaussianBlur(al[..., 0], (0, 0), 1.0)[..., None]
img = fundo * (1 - borda) + p * borda
# luz de recorte (rim) colorida
rim = np.clip(cv2.GaussianBlur(borda[..., 0], (0, 0), 14) - borda[..., 0], 0, 1)[..., None]
img = np.clip(img + rim * c2 * 0.18, 0, 1)
# escurece embaixo à esquerda para o título + grão
gy = np.clip((yy / H - 0.45) / 0.4, 0, 1); gx = np.clip(1 - xx / (W * 0.9), 0, 1)
img = img * (1 - (gy * (0.35 + 0.35 * gx))[..., None])
img = np.clip(img + np.random.default_rng(1).normal(0, 0.012, img.shape), 0, 1)
im = Image.fromarray((img * 255).astype(np.uint8))

# 6) título (caixa alta condensada, à esquerda, dentro da área 4:5 do perfil)
dr = ImageDraw.Draw(im)
fnt = ImageFont.truetype(os.path.join(FONTES, a.fonte), a.tam)
linhas = a.titulo.upper().split('|'); lh = int(a.tam * 0.93)
ytop = int(H * 0.5 + 675 - 150 - lh * len(linhas))    # termina ~150 px acima da borda de baixo do 4:5
som = Image.new('L', im.size, 0); ds = ImageDraw.Draw(som)
for i, l in enumerate(linhas): ds.text((64, ytop + i * lh), l, font=fnt, fill=255)
som = som.filter(ImageFilter.GaussianBlur(14))
im = Image.composite(Image.new('RGB', im.size, (0, 0, 0)), im, som.point(lambda v: int(v * 0.55)))
dr = ImageDraw.Draw(im)
CD = tuple(int(x) for x in a.cor_destaque.split(','))
for i, l in enumerate(linhas):
    if a.caixa and i == a.destaque:
        bx = dr.textbbox((64, ytop + i * lh), l, font=fnt); pd = int(a.tam * 0.09)
        dr.rounded_rectangle((bx[0] - pd, bx[1] - pd, bx[2] + pd, bx[3] + pd), radius=int(a.tam * 0.08), fill=CD)
        dr.text((64, ytop + i * lh), l, font=fnt, fill=(255, 255, 255))
    else:
        dr.text((64, ytop + i * lh), l, font=fnt, fill=CD if i == a.destaque else (255, 255, 255))
if a.arroba:
    f2 = ImageFont.truetype(os.path.join(FONTES, 'PlusJakartaSans-700.ttf'), 30)
    dr.text((68, ytop + len(linhas) * lh + 24), a.arroba, font=f2, fill=(255, 255, 255, 200))
im.save(a.out); print('ok', a.out)

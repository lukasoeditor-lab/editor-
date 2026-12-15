"""Real-ESRGAN realesr-general-x4v3 (SRVGGNetCompact) — aumenta 4x. Uso: upscale.py entrada.png saida.png"""
import sys, torch, torch.nn as nn, torch.nn.functional as F, numpy as np
from PIL import Image
class SRVGG(nn.Module):
    def __init__(s, nf=64, nc=32, up=4):
        super().__init__(); s.up = up
        b = [nn.Conv2d(3, nf, 3, 1, 1), nn.PReLU(num_parameters=nf)]
        for _ in range(nc): b += [nn.Conv2d(nf, nf, 3, 1, 1), nn.PReLU(num_parameters=nf)]
        b += [nn.Conv2d(nf, 3 * up * up, 3, 1, 1)]
        s.body = nn.ModuleList(b); s.ps = nn.PixelShuffle(up)
    def forward(s, x):
        o = x
        for m in s.body: o = m(o)
        return s.ps(o) + F.interpolate(x, scale_factor=s.up, mode='nearest')
m = SRVGG(); sd = torch.load('/home/user/work/models/esr/realesr-general-x4v3.pth', map_location='cpu')
sd = sd.get('params', sd.get('params_ema', sd)); m.load_state_dict(sd); m.eval()
im = np.array(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32) / 255
x = torch.from_numpy(im).permute(2, 0, 1)[None]
with torch.no_grad(): y = m(x).clamp(0, 1)[0].permute(1, 2, 0).numpy()
Image.fromarray((y * 255).round().astype(np.uint8)).save(sys.argv[2]); print('ok', y.shape)

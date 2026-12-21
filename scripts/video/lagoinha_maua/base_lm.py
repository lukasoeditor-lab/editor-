"""Estilo Lagoinha Mauá, passo 1: cortes secos, zoom (punch-in alternado + push-in), grade teal × laranja, P&B na tese, voz cortada.
uso: base_lm.py <pasta_do_corte>   (lê spec.json; grava base.mp4, voz.wav, mapa.json)"""
import json, subprocess, sys, os, numpy as np, cv2, soundfile as sf
D = sys.argv[1].rstrip('/') + '/'
sp = json.load(open(D + 'spec.json'))
S = json.load(open(sp['trans'])); W = [w for s in S for w in s['w']]
FIX = {int(k): v for k, v in sp.get('fix', {}).items()}

# 1. segmentos: palavras dos trechos, cortando pausas > 0.35 s (sobra ~0.25 s de respiro)
segs, ids = [], []
for a, b in sp['trechos']:
    ws = [i for i, w in enumerate(W) if w[1] >= a - 0.05 and w[1] < b]
    grupo = [ws[0]]
    for i in ws[1:]:
        if W[i][1] - W[grupo[-1]][2] > 0.35: segs.append((grupo, a, b)); grupo = [i]
        else: grupo.append(i)
    segs.append((grupo, a, b)); ids += ws
seg_t = []
for g, a, b in segs:
    s0 = max(a, W[g[0]][1] - 0.10); s1 = min(b, W[g[-1]][2] + 0.15)
    if seg_t and s0 < seg_t[-1][1]: seg_t[-1] = (seg_t[-1][0], s1, seg_t[-1][2] + g)
    else: seg_t.append((s0, s1, list(g)))
mapa, acc, cortes = {}, 0.0, []
for s0, s1, g in seg_t:
    for i in g: mapa[i] = [round(acc + W[i][1] - s0, 3), round(acc + min(W[i][2], s1) - s0, 3), FIX.get(i, W[i][0].strip())]
    cortes.append(round(acc, 3)); acc += s1 - s0
DUR = acc
json.dump({'dur': round(DUR, 3), 'cortes': cortes, 'segs': [[a, b] for a, b, _ in seg_t], 'w': mapa}, open(D + 'mapa.json', 'w'), ensure_ascii=False)

# 2. voz
V, sr = sf.read(sp['voz'], dtype='float32'); V = V if V.ndim > 1 else V[:, None].repeat(2, 1)
f = int(0.012 * sr); parts = []
for s0, s1, _ in seg_t:
    p = V[int(s0 * sr):int(s1 * sr)].copy(); r = np.linspace(0, 1, f)[:, None]; p[:f] *= r; p[-f:] *= r[::-1]; parts.append(p)
sf.write(D + 'voz_raw.wav', np.concatenate(parts), sr)

# 3. vídeo
pb0 = mapa[sp['pb'][0]][0] - 0.05 if sp.get('pb') else 1e9
cap = cv2.VideoCapture(sp['fonte']); FW, FH = int(cap.get(3)), int(cap.get(4)); FPS = cap.get(5)
cx, cy = sp.get('centro', [0.5, 0.35])
GRADE = ("colorbalance=rs=-0.11:gs=0.01:bs=0.12:rm=0.02:gm=0.0:bm=-0.01:rh=0.07:gh=0.02:bh=-0.06,"
         "curves=master='0/0 0.18/0.06 0.5/0.40 0.85/0.84 1/1',eq=contrast=1.08:saturation=SAT,"
         "vignette=angle=0.55,unsharp=5:5:0.6:3:3:0.2")
GRADE = GRADE.replace("SAT", str(sp.get("sat", 0.86)))
pp = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-',
                       '-vf', GRADE, '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-pix_fmt', 'yuv420p', D + 'base.mp4'], stdin=subprocess.PIPE)
# troca de plano (punch-in alternado) a cada corte real e a cada frase/página
imps = [mapa[ln[0]][0] for pg in sp['paginas'] for ln, st in pg['linhas'] if st in ('imp', 'rep')]
trocas = sorted(set([round(c, 3) for c in cortes] + [round(mapa[pg['linhas'][0][0][0]][0] - 0.04, 3) for pg in sp['paginas']] + [round(t - 0.02, 3) for t in imps]))
pbr = [(mapa[pg['linhas'][0][0][0]][0] - 0.04, mapa[pg['linhas'][-1][0][-1]][1] + 0.3) for pg in sp['paginas'] if pg.get('pb')]
rng = np.random.default_rng(7)
def plano(to):
    n = max([k for k, t in enumerate(trocas) if t <= to + 1e-6] or [0])
    return (1.0 if n % 2 == 0 else 1.13), to - trocas[n]
t_out = 0.0
for n, (s0, s1, _) in enumerate(seg_t):
    nf = int(round((s1 - s0) * 30))
    for k in range(nf):
        ts = s0 + k / 30; to = t_out + k / 30
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(ts * FPS))) if k == 0 else None
        ok, fr = cap.read()
        if not ok: break
        base, dt = plano(to)
        z = base * (1 + 0.05 * min(dt / 3.0, 1.0))   # push-in lento ~5% em 3 s
        sx = sy = 0.0
        for ti in imps:
            if 0 <= to - ti < 0.32: a_ = 1 - (to - ti) / 0.32; z *= 1 + 0.06 * a_; sx, sy = rng.uniform(-1, 1, 2) * 14 * a_
        cw, ch = FW / z, FH / z
        x0 = float(np.clip(cx * FW - cw * cx, 0, FW - cw)); y0 = float(np.clip(cy * FH - ch * cy, 0, FH - ch))
        M = np.float32([[1080 / cw, 0, -x0 * 1080 / cw + sx], [0, 1920 / ch, -y0 * 1920 / ch + sy]])
        out = cv2.warpAffine(fr, M, (1080, 1920), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)
        if to >= pb0 or any(a <= to < b for a, b in pbr):
            g = cv2.cvtColor(cv2.cvtColor(out, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
            out = cv2.convertScaleAbs(g, alpha=1.15, beta=-12)
        pp.stdin.write(out.tobytes())
    t_out += nf / 30
pp.stdin.close(); pp.wait()
print('ok', round(DUR, 2), 's,', len(seg_t), 'cortes')

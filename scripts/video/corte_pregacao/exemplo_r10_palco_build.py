"""Corte de pregação em palco (câmera aberta 16:9) para o estilo 10: trechos escolhidos por faixa de palavras, voz separada e limpa,
pausas longas tiradas, quadro vertical seguindo o corpo do pregador (rastrear_pessoa.py) em dois enquadramentos (aberto e fechado).

Uso: python3 exemplo_r10_palco_build.py <pasta> <W0> <words.json global> <cfg.json>
  <pasta>/src.mkv  janela da pregação que começa em W0 segundos da pregação inteira
  cfg.json: {"pecas": [{"ks": [i, j], "ef": "" | "pb" | "sepia", "q": "a" | "f"}, ...], "fix": {"123": "palavra"}}
Saída em <pasta>/prep: base.mp4, voz.wav, pecas.json (dur, pecas com o0 e ws_o [[palavra, tempo no corte, índice]]).
"""
import json, re, subprocess, sys
import numpy as np
from pathlib import Path
G = Path(sys.argv[1]); W0 = float(sys.argv[2]); WG = json.load(open(sys.argv[3])); CFG = json.load(open(sys.argv[4]))
OUT = G / 'prep'; OUT.mkdir(exist_ok=True)
FIX = {int(k): v for k, v in CFG.get('fix', {}).items()}
SKIP = set(CFG.get('skip', []))   # palavras que o whisper inventou: o áudio fica, só não entram na legenda
SR = 44100
CC = '/home/user/editor-/scripts/video/corte_pregacao'
# 1) voz separada da janela
if not (G / 'a.wav').exists():
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(G / 'src.mkv'), '-map', '0:a:0', '-vn', '-ac', '2', '-ar', str(SR), str(G / 'a.wav')], check=True)
if not list((G / 'sepj').glob('*Vocals*.wav')):
    subprocess.run(['audio-separator', str(G / 'a.wav'), '-m', 'UVR-MDX-NET-Voc_FT.onnx', '--model_file_dir', '/tmp/work/models', '--output_dir', str(G / 'sepj'),
                    '--single_stem', 'Vocals', '--output_format', 'WAV'], check=True, capture_output=True)
VW = next((G / 'sepj').glob('*Vocals*.wav'))
V = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(VW), '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True).stdout,
                  np.float32).reshape(-1, 2)
# 2) palavras da janela (tempo local) e início acertado pelo som
if not (G / 'words_sync.json').exists():
    loc = [[w, round(a - W0, 3), round(b - W0, 3)] for w, a, b in WG]
    json.dump(loc, open(G / 'words_loc.json', 'w'), ensure_ascii=False)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(VW), '-ac', '1', '-ar', '16000', str(G / 'v16.wav')], check=True)
    subprocess.run(['python3', f'{CC}/sincronizar_palavras.py', str(G / 'words_loc.json'), str(G / 'v16.wav'), str(G / 'words_sync.json')], check=True)
W = json.load(open(G / 'words_sync.json')); idx = dict(enumerate(W))
mono = np.abs(V).mean(1); hop = SR // 100
rms = np.sqrt(np.convolve(mono ** 2, np.ones(hop) / hop, 'same'))[::hop]
voz = rms > np.percentile(rms, 95) * 0.05
sm = np.convolve(rms, np.ones(5) / 5, 'same')
def q(t): return not voz[min(len(voz) - 1, max(0, int(t * 100)))]
def vale(x0, x1):
    k0 = max(0, int(x0 * 100)); k1 = max(k0 + 1, int(x1 * 100)); return (k0 + int(np.argmin(sm[k0:k1]))) / 100
def limites(i, j):
    a, b = idx[i][1], idx[j][2]
    ant = idx[i - 1][2] if i - 1 in idx else a - 0.6; prox = idx[j + 1][1] if j + 1 in idx else b + 0.8
    t = b - 0.05; e = None
    while t < min(b + 0.7, prox + 0.1):
        if all(q(t + k / 100) for k in range(4)): e = t + 0.08; break
        t += 0.01
    if e is None: e = vale(b - 0.08, max(prox + 0.2, b + 0.15)) + 0.01
    t = a + 0.03; s = None
    while t > max(a - 0.6, ant - 0.1):
        if all(q(t - k / 100) for k in range(1, 5)): s = t - 0.06; break
        t -= 0.01
    if s is None: s = vale(min(ant - 0.2, a - 0.15), a + 0.05)
    return round(max(s, 0.0), 3), round(e, 3)
def sem_pausas(a, b, minimo=CFG.get('pausa', 0.70), margem=CFG.get('margem', 0.15)):
    i0, i1 = int(a * 100), int(b * 100); v = voz[i0:i1]
    out, ini, k = [], a, 0
    while k < len(v):
        if not v[k]:
            k2 = k
            while k2 < len(v) and not v[k2]: k2 += 1
            if (k2 - k) / 100 >= minimo and 0 < k and k2 < len(v):
                p0, p1 = (i0 + k) / 100 + margem, (i0 + k2) / 100 - margem
                if not any(w[1] < p1 and w[2] > p0 for w in W): out.append([ini, p0]); ini = p1
            k = k2
        else: k += 1
    out.append([ini, b])
    return [[round(x, 3), round(y, 3)] for x, y in out if y - x > 0.08]
# bordas: peças coladas na fonte cortam no ponto mais quieto entre as duas (nada toca duas vezes)
P = CFG['pecas']; LIM = [list(limites(*p['ks'])) for p in P]
for n, p in enumerate(P):   # início/fim forçados (s locais), quando a fala emenda na próxima palavra sem pausa
    if 'ini' in p: LIM[n][0] = p['ini']
    if 'fim' in p: LIM[n][1] = p['fim']
for n in range(len(P) - 1):
    j0 = P[n]['ks'][1]; i1 = P[n + 1]['ks'][0]
    if i1 == j0 + 1 and LIM[n + 1][0] < LIM[n][1]:
        c = round(vale(idx[j0][2], idx[i1][1]), 3); LIM[n][1] = c; LIM[n + 1][0] = c
pecas, out = [], 0.0
for n, p in enumerate(P):
    i, j = p['ks']; subs = sem_pausas(*LIM[n]); ws = []
    if CFG.get('resp'):   # respirações: entre duas palavras, o trecho bem mais baixo que a fala (>= 0,22 s) sai, com 50 ms de folga
        lim2 = np.percentile(rms, 95) * CFG.get('resp_lim', 0.2); cortes = []
        for k in range(i, j):
            g0, g1 = idx[k][2] + 0.06, idx[k + 1][1] - 0.04
            if g1 - g0 < 0.18: continue
            q2 = rms[int(g0 * 100):int(g1 * 100)] < lim2; best = (0, 0); a_ = None
            for t, v_ in enumerate(list(q2) + [False]):
                if v_ and a_ is None: a_ = t
                if not v_ and a_ is not None:
                    if t - a_ > best[1] - best[0]: best = (a_, t)
                    a_ = None
            if (best[1] - best[0]) / 100 >= 0.18: cortes.append((g0 + best[0] / 100 + 0.04, g0 + best[1] / 100 - 0.04))
        novo = []
        for a, b in subs:
            ini = a
            for c0, c1 in cortes:
                if a < c0 and c1 < b and c0 > ini: novo.append([round(ini, 3), round(c0, 3)]); ini = c1
            novo.append([round(ini, 3), b])
        subs = [x for x in novo if x[1] - x[0] > 0.08]
    for k in range(i, j + 1):
        tw = idx[k][1]; acc = 0.0; tt = None
        for a, b in subs:
            if tw < b: tt = out + acc + max(tw - a, 0.0); break
            acc += b - a
        if tt is None: tt = out + acc - 0.05
        if k not in SKIP: ws.append([FIX.get(k, idx[k][0]), round(max(tt, out + 0.02), 3), k])
    pecas.append({'n': n, 'pb': p.get('ef', ''), 'quadro': 'fechado' if p.get('q') == 'f' else 'aberto', 'subs': subs, 'o0': round(out, 3), 'ws_o': ws})
    print(f"{n:2} {pecas[-1]['quadro']:7} {p.get('ef', ''):5} out {out:6.2f} | " + ' '.join(w[0] for w in ws))
    out += sum(b - a for a, b in subs)
DUR = out; print('duração', round(DUR, 2))
# 3) voz
partes = []; f = int(0.012 * SR)
for pc in pecas:
    for a, b in pc['subs']:
        seg = V[int(a * SR):int(b * SR)].copy(); seg[:f] *= np.linspace(0, 1, f)[:, None]; seg[-f:] *= np.linspace(1, 0, f)[:, None]; partes.append(seg)
(OUT / 'voz.f32').write_bytes(np.concatenate(partes).astype(np.float32).tobytes())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', str(OUT / 'voz.f32'), '-af',
                'highpass=f=80,afftdn=nf=-30:nr=8,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-16:TP=-1.5:LRA=8',
                '-ar', '48000', str(OUT / 'voz.wav')], check=True)
# 4) quadro vertical seguindo o corpo, dois enquadramentos
if not (G / 'xs.npy').exists():
    subprocess.run(['python3', f'{CC}/rastrear_pessoa.py', str(G / 'src.mkv'), str(G / 'xs.npy')], check=True)
xs = np.load(G / 'xs.npy')
def suave(x, sig):
    x = np.array(x, float); k_ = np.arange(-3 * sig, 3 * sig + 1); g = np.exp(-k_ ** 2 / (2 * sig ** 2)); g /= g.sum()
    return np.convolve(np.pad(x, (len(k_) // 2, len(k_) // 2), mode='edge'), g, 'valid')
xsm = suave(xs, 6)
def pele(img):   # rosto de verdade tem pele (tom alaranjado); letra do telão não
    import cv2
    h = cv2.cvtColor(img, cv2.COLOR_BGR2HSV); m = ((h[..., 0] < 25) | (h[..., 0] > 165)) & (h[..., 1] > 45) & (h[..., 2] > 60)
    return m.mean() > 0.3
def rosto(a, b, xm):
    import cv2
    det = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'); cap = cv2.VideoCapture(str(G / 'src.mkv')); r = []
    for t in np.linspace(a + 0.2, max(a + 0.25, b - 0.2), 4):
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read()
        if not ok: continue
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        fs = [q for q in det.detectMultiScale(g, 1.1, 5, minSize=(18, 18), maxSize=(220, 220)) if abs((q[0] + q[2] / 2) / SW - xm) < 0.1 and q[1] > SH * 0.1 and pele(f[q[1]:q[1] + q[3], q[0]:q[0] + q[2]])]
        if fs: q = min(fs, key=lambda q: q[1]); r.append((q[3], q[1] + q[3] / 2, q[0] + q[2] / 2))
    if not r: return None, None, None
    return [float(np.median([v[i] for v in r])) for i in range(3)]
if CFG.get('fixo'):   # quadro parado em cada trecho (mediana da posição): a tela não treme quando a câmera troca ou o rastreio pula
    for pc in pecas:
        for a, b in pc['subs']:
            k0, k1 = int(a * 4), max(int(a * 4) + 1, int(b * 4) + 1)
            xsm[k0:k1] = float(np.median(xs[k0:k1]))
# tamanho real da fonte (palco 1920x1080 ou celular em pé): aberto = 9:16 com a altura toda; fechado = 75% disso, mais perto do rosto
SW, SH = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0',
                                  str(G / 'src.mkv')], capture_output=True, text=True).stdout.strip().split(',')[:2])
rot = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream_side_data=rotation', '-of', 'csv=p=0', str(G / 'src.mkv')],
                     capture_output=True, text=True).stdout.strip()
if any(abs(int(float(x))) == 90 for x in re.findall(r'-?\d+(?:\.\d+)?', rot)): SW, SH = SH, SW
ca = min(SW, int(SH * 9 / 16)) // 2 * 2; cf = int(ca * 0.75) // 2 * 2
QUADROS = {'vert_a.mp4': (ca, int(ca * 16 / 9) // 2 * 2, 0), 'vert_f.mp4': (cf, int(cf * 16 / 9) // 2 * 2, int(SH * 0.07))}
if CFG.get('fixo'):   # quadro parado: corta cada trecho direto da fonte (rápido, sem gerar os verticais da janela inteira)
    segs = [(a, b, pc) for pc in pecas for a, b in pc['subs']]; ins, fc = [], []
    if CFG.get('perto'):   # rosto de cada trecho; onde não achar, usa o do trecho mais próximo que achou
        ROS = [rosto(a, b, float(np.median(xs[int(a * 4):max(int(a * 4) + 1, int(b * 4) + 1)]))) for a, b, pc in segs]
        ach = [i for i, r in enumerate(ROS) if r[0]]
        if ach: ROS = [r if r[0] else ROS[min(ach, key=lambda j: abs(j - i))] for i, r in enumerate(ROS)]
        print('rosto achado em', len(ach), 'de', len(ROS), 'trechos')
    for k, (a, b, pc) in enumerate(segs):
        cw, ch, cy = QUADROS['vert_f.mp4' if pc['quadro'] == 'fechado' else 'vert_a.mp4']; ch = min(ch, SH); cy = min(cy, SH - ch)
        xm = float(np.median(xs[int(a * 4):max(int(a * 4) + 1, int(b * 4) + 1)]))
        x = int(min(max(xm * SW - cw / 2, 0), SW - cw))
        if CFG.get('perto'):   # enquadramento perto (como o do Pr. Wilton): rosto no terço de cima, peito e microfone embaixo
            fh, fy, fx = ROS[k]
            if fh: ch = int(min(max(fh * CFG['perto'], 360), SH)); cy = int(fy - 0.30 * ch); xc = fx
            else: ch = int(SH * 0.6); cy = int(SH * 0.25); xc = xm * SW
            ch = ch // 2 * 2; cw = int(ch * 9 / 16) // 2 * 2; cy = int(min(max(cy, 0), SH - ch)); x = int(min(max(xc - cw / 2, 0), SW - cw))
        ef = {'pb': ',hue=s=0', 'sepia': ',colorchannelmixer=.393:.769:.189:0:.349:.686:.168:0:.272:.534:.131'}.get(pc['pb'], '')
        ins += ['-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', str(G / 'src.mkv')]
        fc.append(f"[{k}:v:0]fps=30,crop={cw}:{ch}:{x}:{cy},scale=1080:1920:flags=lanczos,setpts=PTS-STARTPTS{ef},setsar=1[v{k}]")
    fc.append(''.join(f'[v{k}]' for k in range(len(segs))) + f'concat=n={len(segs)}:v=1:a=0[vo]')
    (OUT / 'fc.txt').write_text(';'.join(fc))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex_script', str(OUT / 'fc.txt'), '-map', '[vo]', '-an',
                    '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-pix_fmt', 'yuv420p', str(OUT / 'base.mp4')], check=True)
    json.dump({'dur': DUR, 'pecas': pecas}, open(OUT / 'pecas.json', 'w'), ensure_ascii=False)
    print('ok'); sys.exit(0)
if CFG.get('fixo'):   # quadro parado: corta cada trecho direto da fonte (rápido, sem gerar os verticais da janela inteira)
    segs = [(a, b, pc) for pc in pecas for a, b in pc['subs']]; ins, fc = [], []
    for k, (a, b, pc) in enumerate(segs):
        cw, ch, cy = QUADROS['vert_f.mp4' if pc['quadro'] == 'fechado' else 'vert_a.mp4']; ch = min(ch, SH); cy = min(cy, SH - ch)
        x = int(min(max(float(np.median(xs[int(a * 4):max(int(a * 4) + 1, int(b * 4) + 1)])) * SW - cw / 2, 0), SW - cw))
        ef = {'pb': ',hue=s=0', 'sepia': ',colorchannelmixer=.393:.769:.189:0:.349:.686:.168:0:.272:.534:.131'}.get(pc['pb'], '')
        ins += ['-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', str(G / 'src.mkv')]
        fc.append(f"[{k}:v:0]fps=30,crop={cw}:{ch}:{x}:{cy},scale=1080:1920:flags=lanczos,setpts=PTS-STARTPTS{ef},setsar=1[v{k}]")
    fc.append(''.join(f'[v{k}]' for k in range(len(segs))) + f'concat=n={len(segs)}:v=1:a=0[vo]')
    (OUT / 'fc.txt').write_text(';'.join(fc))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex_script', str(OUT / 'fc.txt'), '-map', '[vo]', '-an',
                    '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-pix_fmt', 'yuv420p', str(OUT / 'base.mp4')], check=True)
    json.dump({'dur': DUR, 'pecas': pecas}, open(OUT / 'pecas.json', 'w'), ensure_ascii=False)
    print('ok'); sys.exit(0)
for nome, (cw, ch, cy) in QUADROS.items():
    if (G / nome).exists(): continue
    ch = min(ch, SH); cy = min(cy, SH - ch)
    (G / (nome + '.cmd')).write_text('\n'.join(f"{i / 4:.2f} crop x {int(min(max(v * SW - cw / 2, 0), SW - cw))};" for i, v in enumerate(xsm)))
    x0 = int(min(max(xsm[0] * SW - cw / 2, 0), SW - cw))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(G / 'src.mkv'), '-map', '0:v:0', '-vf',
                    f"fps=30,sendcmd=f={G / (nome + '.cmd')},crop={cw}:{ch}:{x0}:{cy},scale=1080:1920:flags=lanczos,setsar=1",
                    '-an', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-pix_fmt', 'yuv420p', str(G / nome)], check=True)
segs = [(a, b, pc) for pc in pecas for a, b in pc['subs']]
na = sum(1 for _, _, pc in segs if pc['quadro'] == 'aberto'); nf = len(segs) - na
fc = []
if na: fc.append('[0:v:0]split=%d%s' % (na, ''.join(f'[a{k}]' for k in range(na))) if na > 1 else '[0:v:0]null[a0]')
if nf: fc.append('[1:v:0]split=%d%s' % (nf, ''.join(f'[f{k}]' for k in range(nf))) if nf > 1 else '[1:v:0]null[f0]')
ia = jf = 0
for k, (a, b, pc) in enumerate(segs):
    if pc['quadro'] == 'aberto': ent = f'[a{ia}]'; ia += 1
    else: ent = f'[f{jf}]'; jf += 1
    ef = {'pb': ',hue=s=0', 'sepia': ',colorchannelmixer=.393:.769:.189:0:.349:.686:.168:0:.272:.534:.131'}.get(pc['pb'], '')
    fc.append(f"{ent}trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS{ef},setsar=1[v{k}]")
fc.append(''.join(f'[v{k}]' for k in range(len(segs))) + f'concat=n={len(segs)}:v=1:a=0[vo]')
(OUT / 'fc.txt').write_text(';'.join(fc))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(G / 'vert_a.mp4'), '-i', str(G / 'vert_f.mp4'), '-filter_complex_script', str(OUT / 'fc.txt'),
                '-map', '[vo]', '-an', '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-pix_fmt', 'yuv420p', str(OUT / 'base.mp4')], check=True)
json.dump({'dur': DUR, 'pecas': pecas}, open(OUT / 'pecas.json', 'w'), ensure_ascii=False)
print('ok')

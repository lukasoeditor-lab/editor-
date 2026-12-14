import json, subprocess, re
R = '/tmp/work/lc/'; c = R + 'c/'
W = json.load(open(c + 'ws.json'))
IDX = {w[3]: k for k, w in enumerate(W)}
# páginas automáticas: até 5 palavras, quebra após pontuação ou pausa > 0,35 s
pags_idx = []; cur = []
for k, w in enumerate(W):
    cur.append(k)
    fim = re.search(r'[.,:!?]$', w[0]) or len(cur) >= 5 or (k + 1 < len(W) and W[k + 1][1] - w[2] > 0.35)
    if fim and (len(cur) >= 2 or k + 1 == len(W)): pags_idx.append(cur); cur = []
if cur: pags_idx.append(cur)
def limpo(s): return re.sub(r'[^\wÀ-ú]', '', s)
pags = []
for p in pags_idx:
    key = max(p, key=lambda k: len(limpo(W[k][0])))
    # linhas: até 16 caracteres na primeira
    l1, l2, n = [], [], 0
    for k in p:
        if not l2 and n + len(W[k][0]) <= 16 and k != key or not l1: l1.append(k); n += len(W[k][0]) + 1
        else: l2.append(k)
    linhas = [[[W[k][0], round(W[k][1], 3)] + (['s'] if k == key else []) for k in l] for l in (l1, l2) if l]
    pags.append({'linhas': linhas})
BR = [(22192, 54, 57, 0.5), (35205, 78, 80, 0.62), (49238, 128, 136, 0.5), (48163, 247, 259, 0.5), (17384, 274, 277, 0.5), (26532, 281, None, 0.5)]
info = json.load(open(c + 'info.json')); DUR = round(info['dur'] + 0.7, 2)
brs = []
for i, (vid, a, b, cx) in enumerate(BR):
    t0 = max(0.0, W[IDX[a]][1] - 0.25); t1 = DUR if b is None else W[IDX[b]][2] + 0.35
    o = f'{c}br{i}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '1', '-i', f'/tmp/work/em2/br/{vid}.mp4', '-t', f'{t1 - t0 + 0.4:.2f}', '-an', '-vf',
                    f'fps=30,scale=-2:1920:flags=lanczos,crop=1080:1920:max(0\\,min(iw-1080\\,iw*{cx}-540)):0', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', o], check=True)
    brs.append({'arq': o, 't0': round(t0, 2), 't1': round(t1, 2), 'entra': 0.6, 'sai': 0.0 if b is None else 0.6})
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c + 'base.mp4', '-vf', 'tpad=stop_mode=clone:stop_duration=3', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', c + 'base_pad.mp4'], check=True)
r = {'dur': DUR, 'base': c + 'base_pad.mp4', 'voz': c + 'voz.wav', 'musica': None, 'tam_fixo': 76, 'y': 0.56,
     'handle_img': R + 'marca.png', 'handle_w': 640, 'handle_y': 0.635,
     'abre': 0.6, 'fecha': 0, 'escuro': [], 'clarao': [], 'cartoes': [], 'broll': brs, 'paginas': pags,
     'grad': 'linear-gradient(180deg, rgba(0,0,0,.2) 0%, rgba(0,0,0,0) 16%, rgba(0,0,0,0) 40%, rgba(0,0,0,.45) 52%, rgba(0,0,0,.55) 66%, rgba(0,0,0,.5) 78%, rgba(0,0,0,.85) 100%)'}
json.dump(r, open(c + 'roteiro.json', 'w'), ensure_ascii=False)
print('dur', DUR, 'páginas', len(pags))
for p in pags: print(' / '.join(' '.join(('*' + w[0] if len(w) > 2 else w[0]) for w in l) for l in p['linhas']))

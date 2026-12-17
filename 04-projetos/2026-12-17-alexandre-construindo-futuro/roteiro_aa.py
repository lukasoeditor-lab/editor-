import json, sys, subprocess
c = sys.argv[1]; R = '/tmp/work/aa/'
W = json.load(open(f'{R}{c}/ws.json'))
FIX = json.load(open(f'{R}{c}/fix.json')) if __import__('os').path.exists(f'{R}{c}/fix.json') else {}
for k, t in FIX.items(): W[int(k)][0] = t
DROP = set(json.load(open(f'{R}{c}/drop.json'))) if __import__('os').path.exists(f'{R}{c}/drop.json') else set()
SPEC = open(f'{R}{c}/spec.txt').read().strip()
pags = []
for ln in SPEC.splitlines():
    rng, key = ln.rsplit(' ', 1)
    linhas = []
    for part in rng.split('|'):
        a, b = map(int, part.split('-'))
        linhas.append([[W[k][0], round(W[k][1], 3)] + (['s'] if W[k][0] == key else []) for k in range(a, b + 1) if k not in DROP])
    assert sum(len(w) > 2 for l in linhas for w in l) == 1, ln
    pags.append({'linhas': linhas})
BR = json.load(open(f'{R}{c}/br.json'))
info = json.load(open(f'{R}{c}/info.json')); DUR = round(info['dur'] + 1.8, 2)
brs = []
for i, (vid, a, b, cxr) in enumerate(BR):
    t0 = max(0.0, W[a][1] - 0.25); t1 = DUR if b is None else W[b][2] + 0.35
    o = f'{R}{c}/br{i}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '1', '-i', f'{R}br/{vid}.mp4', '-t', f'{t1 - t0 + 0.4:.2f}', '-an', '-vf',
                    f'fps=30,scale=-2:1920:flags=lanczos,crop=1080:1920:max(0\\,min(iw-1080\\,iw*{cxr}-540)):0', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', o], check=True)
    brs.append({'arq': o, 't0': round(t0, 2), 't1': round(t1, 2), 'entra': 0.6, 'sai': 0.0 if b is None else 0.6})
r = {'dur': DUR, 'base': f'{R}{c}/base.mp4', 'voz': f'{R}{c}/voz.wav', 'musica': None, 'tam_fixo': 76, 'y': 0.56,
     'handle': {'nome': 'PR. ALEXANDRE ALMEIDA', 'arroba': '@alexandrealmeida.ofc', 'foto': '/tmp/work/foto_alexandre.jpg', 'verificado': False}, 'handle_y': 0.655,
     'abre': 0.6, 'fecha': 1.4, 'escuro': [], 'clarao': [], 'cartoes': [], 'broll': brs, 'paginas': pags}
json.dump(r, open(f'{R}{c}/roteiro.json', 'w'), ensure_ascii=False)
print(c, 'dur', DUR, 'páginas', len(pags), 'b-roll', [(b['t0'], b['t1']) for b in brs])

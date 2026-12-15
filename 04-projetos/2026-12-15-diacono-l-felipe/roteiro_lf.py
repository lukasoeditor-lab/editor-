import json, subprocess, re
R = '/tmp/work/lf/'; c = R + 'c/'
W = json.load(open(c + 'ws.json'))
IDX = {w[3]: k for k, w in enumerate(W)}
FIXW = {32: 'chamados,', 64: 'Dentro'}
for k, t in FIXW.items(): W[k][0] = t
SPEC = """0-1 droga,
2-4|5-7 compromisso
8-10 Cristo,
11-12|13-15 comunhão
16-18|19-20 chamado,
21-23|24-25 Deus
26-27|28-30 identidade.
31-32|33-33 escolhidos,
34-35 membros,
36-38 espírito,
39-40 nós.
41-41 Segundo,
42-45|46-46 separei
47-48|49-50 coração,
51-52 comunhão,
53-55|56-58 outros.
59-60|61-63 igreja.
64-66 igreja...
67-70|71-71 você
72-73|74-75 casa?"""
pags = []
for ln in SPEC.splitlines():
    rng, key = ln.rsplit(' ', 1)
    linhas = []; achou = False
    for part in rng.split('|'):
        a_, b_ = map(int, part.split('-'))
        l = []
        for k in range(a_, b_ + 1):
            sm = W[k][0] == key and not achou; achou = achou or sm
            l.append([W[k][0], round(W[k][1], 3)] + (['s'] if sm else []))
        linhas.append(l)
    assert achou, ln
    pags.append({'linhas': linhas})
BR = [(5931, 0, 1, 0.38), (15863, 29, 31, 0.45), (5901, 52, 56, 0.5), (23567, 57, 59, 0.5), (48394, 88, None, 0.5)]
info = json.load(open(c + 'info.json')); DUR = round(info['dur'] + 1.4, 2)
brs = []
for i, (vid, a, b, cx) in enumerate(BR):
    t0 = max(0.0, W[IDX[a]][1] - 0.25); t1 = DUR if b is None else W[IDX[b]][2] + 0.35
    o = f'{c}br{i}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '0.5', '-i', f'/tmp/work/em2/br/{vid}.mp4', '-t', f'{t1 - t0 + 0.4:.2f}', '-an', '-vf',
                    f'fps=30,scale=-2:1920:flags=lanczos,crop=1080:1920:max(0\\,min(iw-1080\\,iw*{cx}-540)):0', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', o], check=True)
    brs.append({'arq': o, 't0': round(t0, 2), 't1': round(t1, 2), 'entra': 0.6, 'sai': 0.0 if b is None else 0.6})
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c + 'base.mp4', '-vf', 'tpad=stop_mode=clone:stop_duration=1', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', c + 'base_pad.mp4'], check=True)
r = {'dur': DUR, 'base': c + 'base_pad.mp4', 'voz': c + 'voz.wav', 'musica': None, 'tam_fixo': 76, 'y': 0.56,
     'handle': {'nome': 'DIÁCONO L. FELIPE', 'arroba': '@luis_felipesilva26', 'foto': R + 'avatar.jpg', 'verificado': False}, 'handle_y': 0.655,
     'abre': 0.6, 'fecha': 1.0, 'escuro': [], 'clarao': [], 'cartoes': [], 'broll': brs, 'paginas': pags,
     'grad': 'linear-gradient(180deg, rgba(0,0,0,.2) 0%, rgba(0,0,0,0) 16%, rgba(0,0,0,0) 40%, rgba(0,0,0,.45) 52%, rgba(0,0,0,.55) 66%, rgba(0,0,0,.5) 78%, rgba(0,0,0,.85) 100%)'}
json.dump(r, open(c + 'roteiro.json', 'w'), ensure_ascii=False)
print('dur', DUR, 'páginas', len(pags))


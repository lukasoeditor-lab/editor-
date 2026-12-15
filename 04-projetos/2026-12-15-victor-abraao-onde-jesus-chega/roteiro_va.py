import json, subprocess
R = '/tmp/work/va/'; c = R + 'c/'
W = json.load(open(c + 'ws.json'))
SPEC = """0-1|2-2 homem
3-5|6-7 pedras.
8-9|10-11 sociedade
12-13|14-15 Jesus
16-17|18-18 Jesus
19-20|21-22 vida!
23-24|25-25 Jesus
26-26|27-27 transformação!
28-28|29-29 libertação!"""
pags = []
for ln in SPEC.splitlines():
    rng, key = ln.rsplit(' ', 1)
    linhas = []; achou = False
    for part in rng.split('|'):
        a, b = map(int, part.split('-'))
        l = []
        for k in range(a, b + 1):
            s = W[k][0] == key and not achou; achou = achou or s
            l.append([W[k][0], round(W[k][1], 3)] + (['s'] if s else []))
        linhas.append(l)
    assert achou, ln
    pags.append({'linhas': linhas})
BR = [(33487, 0, 2, 0.5, 1), (50370, 3, 7, 0.5, 1), (9624, 8, 11, 0.5, 1), (6734, 19, 22, 0.5, 2), (19618, 26, 27, 0.5, 1), (18056, 28, None, 0.38, 1)]
info = json.load(open(c + 'info.json')); DUR = round(info['dur'] + 0.8, 2)
brs = []
for i, (vid, a, b, cx, ss) in enumerate(BR):
    t0 = max(0.0, W[a][1] - 0.2); t1 = DUR if b is None else W[b][2] + 0.3
    o = f'{c}br{i}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-i', f'/tmp/work/em2/br/{vid}.mp4', '-t', f'{t1 - t0 + 0.4:.2f}', '-an', '-vf',
                    f'fps=30,scale=-2:1920:flags=lanczos,crop=1080:1920:max(0\\,min(iw-1080\\,iw*{cx}-540)):0', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', o], check=True)
    brs.append({'arq': o, 't0': round(t0, 2), 't1': round(t1, 2), 'entra': 0.5, 'sai': 0.0 if b is None else 0.5})
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c + 'base.mp4', '-vf', 'tpad=stop_mode=clone:stop_duration=3', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', c + 'base_pad.mp4'], check=True)
r = {'dur': DUR, 'base': c + 'base_pad.mp4', 'voz': c + 'voz.wav', 'musica': None, 'tam_fixo': 76, 'y': 0.74,
     'handle': {'nome': 'VICTOR ABRAÃO', 'arroba': '@victor.abraao_', 'foto': R + 'avatar.jpg', 'verificado': False}, 'handle_y': 0.835,
     'abre': 0.5, 'fecha': 1.2, 'escuro': [], 'clarao': [], 'cartoes': [], 'broll': brs, 'paginas': pags}
json.dump(r, open(c + 'roteiro.json', 'w'), ensure_ascii=False)
print('dur', DUR, 'páginas', len(pags), [(b['t0'], b['t1']) for b in brs])

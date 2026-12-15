import json, subprocess
R = '/tmp/work/va/'; c = R + 'c2/'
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
pags = [{'linhas': [[['O', 0.0], ['Deus', 0.05, 's'], ['que', 0.3], ['eu', 0.44]], [['conheço', 0.56]]]},
        {'linhas': [[['chegou', 1.08], ['na', 1.34], ['cidade', 1.58]], [['de', 1.92], ['Gadara.', 2.24, 's']]]},
        {'linhas': [[['Olha', 4.04], ['lá...', 4.4]]]}]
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
info = json.load(open(c + 'info.json')); DUR = round(info['dur'], 2); brs = []
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c + 'base.mp4', '-vf', 'tpad=stop_mode=clone:stop_duration=1', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', c + 'base_pad.mp4'], check=True)
r = {'dur': DUR, 'base': c + 'base_pad.mp4', 'voz': R + 'audio.wav', 'musica': None, 'tam_fixo': 76, 'y': 0.74,
     'handle': {'nome': 'VICTOR ABRAÃO', 'arroba': '@victor.abraao_', 'foto': R + 'avatar.jpg', 'verificado': False}, 'handle_y': 0.835,
     'abre': 0.5, 'fecha': 0.8, 'escuro': [], 'clarao': [], 'cartoes': [], 'broll': [], 'paginas': pags}
json.dump(r, open(c + 'roteiro.json', 'w'), ensure_ascii=False)
print('dur', DUR, 'páginas', len(pags), [(b['t0'], b['t1']) for b in brs])

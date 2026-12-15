import json, subprocess
R = '/tmp/work/ec/'; c = R + 'c/'
W = json.load(open(c + 'ws.json'))
PONT = {33: 'dia,', 34: 'e', 39: 'dizendo:', 45: 'Vai', 49: 'casamento?', 50: 'Vai', 54: 'filho?', 55: 'Já', 60: 'Não tem', 64: 'E', 66: 'empresa?', 67: 'Ali', 70: 'desisti,', 76: 'pontos.', 77: 'Pois', 85: 'dizer:', 90: 'persista.', 91: 'Porque', 95: 'resistência.', 96: 'Eu', 101: 'você.', 102: 'A', 111: 'esta:', 118: 'resistência.'}
for k, v in PONT.items(): W[k][0] = v
SPEC = """0-3|4-7 medo
8-10|11-15 vencido
16-18 persistência.
19-22|23-27 medo
28-30|31-33 levava
34-36 desistia.
37-39 dizendo
40-41|42-44 marido?
45-46|47-49 casamento
50-51|52-54 filho
55-56|57-59 lavei
60-63 jeito
64-66 empresa
67-70 desisti
71-74|75-76 entreguei
77-80|81-83 Deus
84-85 dizer
86-88|89-90 persista
91-93 persistência
94-95 resistência
96-98|99-101 cansar
102-104|105-109 palavra
110-111 esta
112-114 persistência
115-116|117-118 resistência"""
pags = []
for ln in SPEC.splitlines():
    rng, key = ln.rsplit(' ', 1)
    linhas = []; achou = False
    for part in rng.split('|'):
        a_, b_ = map(int, part.split('-'))
        l = []
        for k in range(a_, b_ + 1):
            if not W[k][0]: continue
            sm = W[k][0].startswith(key) and not achou; achou = achou or sm
            l.append([W[k][0], round(W[k][1], 3)] + (['s'] if sm else []))
        linhas.append(l)
    assert achou, ln
    pags.append({'linhas': linhas})
BR = [(12951, 28, 36, 0.5, 0.3), (5204, 45, 49, 0.55, 1), (4720, 50, 54, 0.58, 0.5), (9294, 91, 95, 0.5, 1.5), (43311, 112, None, 0.6, 2)]
info = json.load(open(c + 'info.json')); DUR = round(info['dur'] + 1.6, 2)
brs = []
for i, (vid, a, b, cx, ss) in enumerate(BR):
    t0 = max(0.0, W[a][1] - 0.25); t1 = DUR if b is None else W[b][2] + 0.35
    o = f'{c}br{i}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-i', f'/tmp/work/ec/br/{vid}.mp4', '-t', f'{t1 - t0 + 0.4:.2f}', '-an', '-vf',
                    f'fps=30,scale=-2:1920:flags=lanczos,crop=1080:1920:max(0\\,min(iw-1080\\,iw*{cx}-540)):0', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', o], check=True)
    brs.append({'arq': o, 't0': round(t0, 2), 't1': round(t1, 2), 'entra': 0.6, 'sai': 0.0 if b is None else 0.6})
r = {'dur': DUR, 'base': c + 'base.mp4', 'voz': c + 'voz.wav', 'musica': None, 'tam_fixo': 76, 'y': 0.56,
     'handle': {'nome': 'PR. ERON CRUZ', 'arroba': '@eron_cruz', 'foto': R + 'foto.jpg', 'verificado': True}, 'handle_y': 0.655,
     'abre': 0.6, 'fecha': 1.2, 'escuro': [], 'clarao': [], 'cartoes': [], 'broll': brs, 'paginas': pags,
     'grad': 'linear-gradient(180deg, rgba(0,0,0,.2) 0%, rgba(0,0,0,0) 16%, rgba(0,0,0,0) 40%, rgba(0,0,0,.45) 52%, rgba(0,0,0,.55) 66%, rgba(0,0,0,.5) 78%, rgba(0,0,0,.85) 100%)'}
json.dump(r, open(c + 'roteiro.json', 'w'), ensure_ascii=False)
print('dur', DUR, 'páginas', len(pags), [(b['t0'], b['t1']) for b in brs])

import json, subprocess
R = '/tmp/work/wt/'; c = R + 'c/'
W = json.load(open(c + 'ws.json'))
SPEC = """0-2 acontece?
3-5|6-8 inferno
9-11 levantado
12-15 paralisar
16-18 Espírito
19-21|22 convocando
23-25 alma
26-27 dizer:
28-29|30-32 armadura
33-34 Deus,
35-37|38 desafiar
39-41 ciladas
42-43 diabo.
44-47 graças
48-50|51-52 vitória
53-54 intermédio
55-57 Senhor
58-61 Salvador
62-63 Isaías
64-66 capítulo
67-69 versículo
70-72|73 força
74-75 cansado
76-77|78-79 multiplica
80-83|84-85 vigor.
86-88 adorar
89-90 noite?
91-94|95-96 forças
97-100 fraco,
101-104 dizer:
105-107 fraco:
108-110 forte!
111-113 fraco:
114-116 forte!
117-121 vestir
122-123 Deus.
124-126|127-128 armadura
129-130 Deus.
131-133|134-135 compromisso
136-137 Deus.
138-141 continuar
142-144 buscando"""
pags = []
for ln in SPEC.splitlines():
    rng, key = ln.rsplit(' ', 1)
    linhas = []
    for part in rng.split('|'):
        a, b = (list(map(int, part.split('-'))) + [None])[:2]; b = a if b is None else b
        linhas.append([[W[k][0], round(W[k][1], 3)] + (['s'] if W[k][0] == key else []) for k in range(a, b + 1)])
    assert sum(len(w) > 2 for l in linhas for w in l) == 1, ln
    pags.append({'linhas': linhas})
pags[[i for i, p in enumerate(pags) if p['linhas'][0][0][0] == 'de' and p['linhas'][0][0][1] > 77][0]]['fim'] = 79.0   # some antes do trecho sem legenda
info = json.load(open(c + 'info.json')); DUR = round(info['dur'] + 1.8, 2)
pags[-1]['fim'] = DUR
# imagens de apoio: (id, início, fim, x do recorte) em segundos do vídeo final
BR = [(9624, W[7][1] - 0.2, W[15][1] + 0.9, 0.5), (17087, W[28][1] - 0.2, W[34][1] + 0.7, 0.2), 
      (49238, W[58][1] - 0.2, W[69][1] + 0.9, 0.5), (26532, W[70][1] - 0.2, W[85][1] + 0.8, 0.5), (52304, 79.2, 88.6, 0.5), (18057, W[142][1] - 0.2, DUR, 0.5)]
brs = []
for i, (vid, t0, t1, cx) in enumerate(BR):
    o = f'{c}br{i}.mp4'
    vf = (f'fps=30,scale=-2:1920:flags=lanczos,crop=1080:1920:max(0\\,min(iw-1080\\,iw*{cx}-540)):0' if vid != 17087 else
          'fps=30,split[a][b];[a]scale=-2:1920,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.15[bg];[b]scale=1080:-2:flags=lanczos[fg];[bg][fg]overlay=0:(H-h)/2-260')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-stream_loop', '-1', '-ss', '1', '-i', f'/tmp/work/em2/br/{vid}.mp4', '-t', f'{t1 - t0 + 0.4:.2f}', '-an', '-filter_complex' if vid == 17087 else '-vf',
                    vf, '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', o], check=True)
    brs.append({'arq': o, 't0': round(t0, 2), 't1': round(t1, 2), 'entra': 0.6, 'sai': 0.0 if t1 >= DUR else 0.6})
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c + 'base.mp4', '-vf', 'tpad=stop_mode=clone:stop_duration=3', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', c + 'base_pad.mp4'], check=True)
r = {'dur': DUR, 'base': c + 'base_pad.mp4', 'voz': c + 'voz.wav', 'musica': None, 'tam_fixo': 76, 'y': 0.60,
     'handle': {'nome': 'PR. WILTON SANTOS', 'arroba': '@prwiltonsantos', 'foto': R + 'foto.jpg', 'verificado': True}, 'handle_y': 0.70,
     'abre': 0.6, 'fecha': 1.4, 'escuro': [], 'clarao': [], 'cartoes': [], 'broll': brs, 'paginas': pags}
json.dump(r, open(c + 'roteiro.json', 'w'), ensure_ascii=False)
print('dur', DUR, 'páginas', len(pags), 'b-roll', [(b['t0'], b['t1']) for b in brs])

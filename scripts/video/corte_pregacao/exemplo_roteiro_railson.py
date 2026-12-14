import json, subprocess
R = '/tmp/work/rs/'; c = R + 'c/'
W = json.load(open(c + 'ws.json'))
SPEC = """0-3|4-5 silêncio,
6-9|10-11 fazemos
12-16|17-18 silêncio,
19-20 secreto,
21-22|23-24 segredo
25-26|27-29 céus
30-31 repetir,
32-34|35-37 arrepiado
38-39|40-42 revelatório.
43-44|45-46 iluminada
47-48|49-50 palavra
51-53|54-56 Deus
57-59|60-62 ciclo
63-66|67-69 obras,
70-71 silêncio,
72-75|76-79 segredo
80-82|83-84 vitória
85-87 testemunho
88-89|90-91 glória.
92-93|94-96 satanás
97-99|100-103 luta
104-107 sangue
108-109|110-111 principados
112-113 potestades
114-116 espiritual
117-119|120-123 rabo
124-126 pernas
127-128|129-130 viveu
131-133 princípio
134-135|136-137 propósito
138-139|140-141 família
142-144|145-146 legado
147-149|150-152 instaurado
153-155 vocação
156-158 chamada
159-161|162-165 caminhada
166-167|168-169 igreja
170-171|172-173 ciclo
174-175 vivenciado
176-179|180-182 Maranhão
183-185|186-188 tenho
189-190|191-192 seis
193-194 sonho,
195-198|199-199 puxa-saquismo
200-202 religião
203-205|206-206 bem-aventurado
207-207 irmão!
208-209|210-210 bem-aventurado
211-211 irmão!
212-213|214-217 lugar
218-221|222-223 direcionamento
224-225|226-227 saia
228-229 lugar
230-231|232-233 colocou"""
pags = []
for ln in SPEC.splitlines():
    rng, key = ln.rsplit(' ', 1)
    linhas = []
    for part in rng.split('|'):
        a, b = map(int, part.split('-'))
        linhas.append([[W[k][0], round(W[k][1], 3)] + (['s'] if W[k][0] == key else []) for k in range(a, b + 1)])
    assert sum(len(w) > 2 for l in linhas for w in l) == 1, ln
    pags.append({'linhas': linhas})
# imagens de apoio: (id mixkit, palavra inicial, palavra final, posição x do recorte)
BR = [(12951, 6, 11, 0.5), (21585, 25, 29, 0.5), (19618, 80, 91, 0.5), (9624, 97, 103, 0.5), (48394, 138, 141, 0.5),
      (26532, 147, 152, 0.5), (18058, 218, 223, 0.32), (32867, 228, None, 0.5)]
info = json.load(open(c + 'info.json')); DUR = round(info['dur'] + 1.8, 2)
brs = []
for i, (vid, a, b, cx) in enumerate(BR):
    t0 = max(0.0, W[a][1] - 0.25); t1 = DUR if b is None else W[b][2] + 0.35
    o = f'{c}br{i}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '6' if vid == 32867 else '1', '-i', f'/tmp/work/em2/br/{vid}.mp4', '-t', f'{t1 - t0 + 0.4:.2f}', '-an', '-vf',
                    f'fps=30,scale=-2:1920:flags=lanczos,crop=1080:1920:max(0\\,min(iw-1080\\,iw*{cx}-540)):0', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', o], check=True)
    brs.append({'arq': o, 't0': round(t0, 2), 't1': round(t1, 2), 'entra': 0.6, 'sai': 0.0 if b is None else 0.6})
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c + 'base.mp4', '-vf', 'tpad=stop_mode=clone:stop_duration=3', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', c + 'base_pad.mp4'], check=True)
r = {'dur': DUR, 'base': c + 'base_pad.mp4', 'voz': c + 'voz.wav', 'musica': None, 'tam_fixo': 76, 'y': 0.56,
     'handle_img': R + 'marca.png', 'handle_w': 640, 'handle_y': 0.635,
     'abre': 0.6, 'fecha': 1.4, 'escuro': [], 'clarao': [], 'cartoes': [], 'broll': brs, 'paginas': pags,
     'grad': 'linear-gradient(180deg, rgba(0,0,0,.2) 0%, rgba(0,0,0,0) 16%, rgba(0,0,0,0) 40%, rgba(0,0,0,.45) 52%, rgba(0,0,0,.55) 66%, rgba(0,0,0,.5) 78%, rgba(0,0,0,.85) 100%)'}
json.dump(r, open(c + 'roteiro.json', 'w'), ensure_ascii=False)
print('dur', DUR, 'páginas', len(pags), 'b-roll', [(b['t0'], b['t1']) for b in brs])

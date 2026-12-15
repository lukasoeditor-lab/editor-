import json, subprocess
R = '/tmp/work/em3/'; c = R + 'c/'
W = json.load(open(c + 'ws.json'))
W.insert(265, ['Hoje', 75.29, 75.52, -1])
SPEC = """0-2|3-5 fazendo?
6-8|9-12 Hipertrofiando
13-15|16-17 acontece
18-20|21-22 postura.
23-26|27-29 negativismo,
30-32|33-34 problema
35-38|39-41 tamanho
42-45|46-47 acontecendo
48-50|51-54 vida
55-57|58-60 ouvindo
61-63|64-66 gigante,
67-69 repetir.
70-73|74-76 gigante
77-79 gigante.
80-83|84-86 obstáculo
87-89 obstáculo.
90-93|94-96 desafio
97-99 desafio.
100-103|104-107 mulheres
108-109|110-112 mão,
113-115 palavra.
116-117|118-119 gigante,
120-122|123-124 gigante
125-126|127-128 grande,
129-130|131-134 maior
135-137|138-140 poderoso
141-143|144-146 vida
147-149|150-151 história
152-154|155-156 passado
157-159|160-162 derrubou,
163-165 ajudou
166-169|170-172 superar
173-177|178-181 pregando
182-184|185-187 final
188-189|190-191 desafios
192-194|195-196 Deus
197-198|199-200 filho
201-203 hipertrofiar
204-205 gigante
206-207 gigante,
208-210|211-212 gigante
213-215|216-218 maior
219-222|223-224 força
225-226 derrubá
227-229|230-231 poder
232-234 palavra
235-236 gigante
237-240 gigante
241-243 homens
244-246 povo
247-249 sentimento
250-250 socioexistencial
251-251 Suicida
252-253 coletivamente
254-254 Desistindo
255-257 hora
258-261|262-264 Josué
265-269|270-274 espias
275-278|279-282 geração
283-284 teimosos"""
W[225][0] = 'derrubá-lo'; W[226][0] = ''
W[223][0] = 'caí-lo,'; W[224][0] = ''
W[228][0] = 'vencê-lo'; W[229][0] = ''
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
# (vídeo, palavra inicial, palavra final, centro x, início na fonte)
BR = [(4701, 23, 29, 0.7, 1), (43321, 80, 89, 0.45, 2), (4113, 135, 146, 0.55, 1), (9606, 182, 191, 0.5, 1), (35426, 252, 257, 0.45, 1), (43311, 283, None, 0.6, 2)]
info = json.load(open(c + 'info.json')); DUR = round(info['dur'] + 1.6, 2)
brs = []
for i, (vid, a, b, cx, ss) in enumerate(BR):
    t0 = max(0.0, W[a][1] - 0.25); t1 = DUR if b is None else W[b][2] + 0.35
    o = f'{c}br{i}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-i', f'/tmp/work/em2/br/{vid}.mp4', '-t', f'{t1 - t0 + 0.4:.2f}', '-an', '-vf',
                    f'fps=30,scale=-2:1920:flags=lanczos,crop=1080:1920:max(0\\,min(iw-1080\\,iw*{cx}-540)):0', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', o], check=True)
    brs.append({'arq': o, 't0': round(t0, 2), 't1': round(t1, 2), 'entra': 0.6, 'sai': 0.0 if b is None else 0.6})
r = {'dur': DUR, 'base': c + 'base.mp4', 'voz': c + 'voz.wav', 'musica': None, 'tam_fixo': 76, 'y': 0.56,
     'handle': {'nome': 'PR. ERIC MELLO', 'arroba': '@pr.ericmello', 'foto': R + 'foto.jpg', 'verificado': False}, 'handle_y': 0.655,
     'abre': 0.6, 'fecha': 1.2, 'escuro': [], 'clarao': [], 'cartoes': [], 'broll': brs, 'paginas': pags,
     'grad': 'linear-gradient(180deg, rgba(0,0,0,.2) 0%, rgba(0,0,0,0) 16%, rgba(0,0,0,0) 40%, rgba(0,0,0,.45) 52%, rgba(0,0,0,.55) 66%, rgba(0,0,0,.5) 78%, rgba(0,0,0,.85) 100%)'}
json.dump(r, open(c + 'roteiro.json', 'w'), ensure_ascii=False)
print('dur', DUR, 'páginas', len(pags), [(b['t0'], b['t1']) for b in brs])

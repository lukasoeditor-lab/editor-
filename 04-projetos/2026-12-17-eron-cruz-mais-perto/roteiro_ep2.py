import json, subprocess
R = '/tmp/work/ep2/'; c = R + 'c/'
W = json.load(open(c + 'ws.json'))
PONT = {}
for k, v in PONT.items(): W[k][0] = v
SPEC = """0-3|4-6 aprendo
7-9|10-13 perto
14-17|18-20 experiência
21-24|25-28 pecador.
29-31|32-33 percebe
34-36 melhorar.
37-39|40-43 perto
44-48 assim:
49-51|52-53 miserável,
54-58 presto
59-62|63-67 longe
68-71 orgulhoso
72-75 prepotente
76-78|79-81 acha
82-84 É
85-87|88-90 Isaías,
91-94|95-97 cabeça
98-100 Ai
101-102|103-104 capítulos
105-107|108-110 denunciar
111-114 pecado
115-117|118-119 bêbados,
120-124 frio,
125-128 Israel,
129-131|132-133 mundo.
134-138 Deus
139-141|142-144 batendo
145-149 espelho
150-153 mostrar
154-158 bom
159-161|162-163 apontar
164-167 glória
168-170 olhou.
171-174|175-178 cabeça
179-181 ai
182-184 Ai"""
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
# apoios novos The Chosen (pasta 1Ex5qMCtvmysg5UyOT91-jfP5_BhptTIT): (arquivo, palavra inicial, palavra final, recorte da faixa preta, início no clipe, pb_desde_palavra)
BR = [('dl/a04.mp4', 60, 71, '720:1280:0:0', 0.0, None),
      ('dl/a02.mp4', 164, 181, '720:1280:0:0', 0.5, 164)]
info = json.load(open(c + 'info.json')); DUR = round(info['dur'] + 3.0, 2)   # v2: ele termina, respira e a imagem escurece devagar
brs = []
for i, (arq, a, b, cr, ss, pbw) in enumerate(BR):
    t0 = max(0.0, W[a][1] - 0.25); t1 = W[b][2] + 0.35
    o = f'{c}br{i}.mp4'
    vf = f'crop={cr},scale=-2:1920:flags=lanczos,crop=1080:1920,fps=30,eq=brightness=0.03:contrast=1.04'
    if pbw is not None:
        tp = W[pbw][1] - t0
        vf += f",hue=s='if(lt(t,{tp - 0.12:.2f}),1,if(lt(t,{tp:.2f}),1-(t-{tp - 0.12:.2f})/0.12,0))'"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-i', R + arq, '-t', f'{t1 - t0 + 0.4:.2f}', '-an', '-vf', vf, '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', o], check=True)
    brs.append({'arq': o, 't0': round(t0, 2), 't1': round(t1, 2), 'entra': 1.0, 'sai': 1.0})
r = {'dur': DUR, 'base': c + 'base.mp4', 'voz': c + 'voz.wav', 'musica': None, 'tam_fixo': 76, 'y': 0.56,
     'handle': {'nome': 'PR. ERON CRUZ', 'arroba': '@eron_cruz', 'foto': R + 'foto.jpg', 'verificado': True}, 'handle_y': 0.655,
     'abre': 0.15, 'fecha': 2.2, 'escuro': [[23.85, 24.75, 25.65], [34.4, 35.3, 36.2], [53.95, 54.85, 55.75]], 'clarao': [], 'cartoes': [], 'broll': brs, 'paginas': pags,
     'grad': 'linear-gradient(180deg, rgba(0,0,0,.2) 0%, rgba(0,0,0,0) 16%, rgba(0,0,0,0) 40%, rgba(0,0,0,.45) 52%, rgba(0,0,0,.55) 66%, rgba(0,0,0,.5) 78%, rgba(0,0,0,.85) 100%)'}
json.dump(r, open(c + 'roteiro.json', 'w'), ensure_ascii=False)
print('dur', DUR, 'páginas', len(pags), [(b['t0'], b['t1']) for b in brs])

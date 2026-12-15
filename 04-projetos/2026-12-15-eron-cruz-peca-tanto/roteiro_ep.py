import json, subprocess
R = '/tmp/work/ep/'; c = R + 'c/'
W = json.load(open(c + 'ws.json'))
PONT = {18: 'Porque', 22: 'Porque', 67: 'diz:', 68: 'vai,', 80: 'freia', 81: 'para', 114: 'pecado:', 115: 'é'}
for k, v in PONT.items(): W[k][0] = v
SPEC = """0-3|4-7 forte
8-11 falar
12-14|15-17 peca
18-21 ora.
22-24|25-27 oração,
28-28|29-32 oração,
33-36|37-41 fechar
42-45|46-49 carro,
50-52|53-56 raiva,
57-60|61-64 oração.
65-67|68-69 abençoado.
70-71 embora.
72-76 assim
77-78|79-80 freia
81-84 pecar.
85-88|89-92 pecado,
93-96|97-99 orar
100-102|103-104 inimigo
105-108 maneira
109-110|111-114 pecado:
115-117 oração."""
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
BR = [('tc/a01.mp4', 77, 92, '720:904:0:164', 4.5, None),
      ('tc/a07.mp4', 100, 114, '720:1136:0:72', 0.3, 105)]
info = json.load(open(c + 'info.json')); DUR = round(info['dur'] + 0.9, 2)
brs = []
for i, (arq, a, b, cr, ss, pbw) in enumerate(BR):
    t0 = max(0.0, W[a][1] - 0.25); t1 = W[b][2] + 0.35
    o = f'{c}br{i}.mp4'
    vf = f'crop={cr},scale=-2:1920:flags=lanczos,crop=1080:1920,fps=30,eq=brightness=0.03:contrast=1.04'
    if pbw is not None:
        tp = W[pbw][1] - t0
        vf += f",hue=s='if(lt(t,{tp - 0.12:.2f}),1,if(lt(t,{tp:.2f}),1-(t-{tp - 0.12:.2f})/0.12,0))'"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-i', R + arq, '-t', f'{t1 - t0 + 0.4:.2f}', '-an', '-vf', vf, '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', o], check=True)
    brs.append({'arq': o, 't0': round(t0, 2), 't1': round(t1, 2), 'entra': 0.6, 'sai': 0.6})
r = {'dur': DUR, 'base': c + 'base.mp4', 'voz': c + 'voz.wav', 'musica': None, 'tam_fixo': 76, 'y': 0.56,
     'handle': {'nome': 'PR. ERON CRUZ', 'arroba': '@eron_cruz', 'foto': R + 'foto.jpg', 'verificado': True}, 'handle_y': 0.655,
     'abre': 0.15, 'fecha': 1.2, 'escuro': [[5.98, 6.22, 6.5], [24.1, 24.24, 24.42]], 'clarao': [], 'cartoes': [], 'broll': brs, 'paginas': pags,
     'grad': 'linear-gradient(180deg, rgba(0,0,0,.2) 0%, rgba(0,0,0,0) 16%, rgba(0,0,0,0) 40%, rgba(0,0,0,.45) 52%, rgba(0,0,0,.55) 66%, rgba(0,0,0,.5) 78%, rgba(0,0,0,.85) 100%)'}
json.dump(r, open(c + 'roteiro.json', 'w'), ensure_ascii=False)
print('dur', DUR, 'páginas', len(pags), [(b['t0'], b['t1']) for b in brs])

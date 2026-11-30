"""Pr. Wilton, trecho "Os falsos amigos não podem impedir" no estilo 10: legenda média fixa e centrada, imagens de apoio, cartão, clarão, chamada final."""
import json, subprocess
from pathlib import Path
G = Path('/tmp/work/wz2'); BR = Path('/tmp/work/broll/wz/hd'); BR.mkdir(exist_ok=True)
P = json.load(open(G / 'prep/pecas.json')); DUR = P['dur']
W = json.load(open(G / 'words_sync.json'))
FIX = {4: 'Judas', 31: 'Judas', 10: 'Tomés', 38: 'Tomés', 13: 'acreditam', 24: 'vida.', 26: 'repito:', 46: 'carrega.', 50: 'mãozinha,', 53: 'palavra:',
       64: 'trevas.', 69: 'Aleluia!', 70: 'Que', 80: 'entregou', 102: 'fica', 108: 'errado,', 111: 'permanece.', 113: 'quê?', 115: 'Espírito', 121: 'vós.',
       124: 'Pra', 122: 'Pra', 134: 'juízo.', 138: 'noite.', 41: 'acreditam', 74: 'É', 84: 'sem'}
tk = {k: [FIX.get(k, w), t] for w, t, k in P['ws']}
def fim(k): return tk[k][1] + (W[k][2] - W[k][1])
PAG = """0 1 2*
3 4* | 5-8
9 10* | 11-13
14-16* | 17 18
19 20* | 21-24
25 26*
27-29*
30 31 | 32-36
37 38 | 39-41
42 43* | 44-46
47-50*
51-53*
54 55 | 56 57*
58 59* | 60-64
65-68*
69*
70 71 | 72 73*
74-76 | 77-80*
81 82 | 83-85*
86-89* | 90-94
95-97 | 98-102*
103 104 | 105-108*
109 110 | 111*
112 113
114 115* | 116-118
119-121*
122 123
135-138*"""
def faixa(tok):
    serif = tok.endswith('*'); tok = tok.rstrip('*'); a, _, b = tok.partition('-'); return list(range(int(a), int(b or a) + 1)), serif
out = []
for linha in PAG.splitlines():
    ls = []
    for parte in linha.split('|'):
        l = []
        for tok in parte.split():
            ks, serif = faixa(tok)
            for i, k in enumerate(ks):
                p = list(tk[k]); p[1] = round(p[1], 3)
                if serif and i == len(ks) - 1: p.append('s')
                l.append(p)
        ls.append(l)
    out.append({'linhas': ls})
# cartão digitado: João 16:8 (convencer do pecado, da justiça e do juízo)
linhas = []
for ks in [range(124, 128), range(128, 130), range(130, 135)]:
    linhas.append([[tk[k][0].strip(',.:;'), round(tk[k][1], 3), round(fim(k), 3)] for k in ks])
linhas[-1][-1][0] += '.'
card = {'t0': round(tk[124][1] - 0.3, 3), 't1': round(tk[135][1] - 0.08, 3), 'linhas': linhas}
out = [o for o in out if not (card['t0'] - 0.05 <= o['linhas'][0][0][1] < card['t1'])]
# imagens de apoio (vid, palavra inicial, palavra final, P&B, centro x)
BROLL = [(15734, 3, 13, True, 0.50), (47948, 59, 64, False, 0.42), (29961, 82, 85, False, 0.42), (16136, 86, 94, False, 0.47)]
brolls = []
(G / 'broll').mkdir(exist_ok=True)
for n, (vid, ka, kb, pb, xc) in enumerate(BROLL):
    src = BR / f'{vid}.mp4'
    if not src.exists():
        for q in ('1080', '720'):
            subprocess.run(['curl', '-s', '-o', str(src), f'https://assets.mixkit.co/videos/{vid}/{vid}-{q}.mp4'])
            if src.stat().st_size > 100000: break
    t0 = round(tk[ka][1] - 0.4, 3); t1 = round(fim(kb) + 0.4, 3); need = t1 - t0
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(src)], capture_output=True, text=True).stdout)
    w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', str(src)],
                                   capture_output=True, text=True).stdout.strip().split(','))
    lento = max(1.0, min(1.6, (need + 0.3) / max(0.1, d - 0.4)))
    cw = int(h * 9 / 16) // 2 * 2; cx = int(min(max(xc * w - cw / 2, 0), w - cw))
    vf = f"crop={cw}:{h}:{cx}:0,scale=1080:1920:flags=lanczos,setpts={lento:.3f}*PTS,fps=30" + (",hue=s=0" if pb else "") + ",setsar=1"
    dst = G / 'broll' / f'b{n}_{vid}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-stream_loop', '-1', '-ss', '0.2', '-i', str(src), '-t', f'{need:.3f}', '-vf', vf, '-an',
                    '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', '-pix_fmt', 'yuv420p', str(dst)], check=True)
    brolls.append({'arq': str(dst), 't0': t0, 't1': t1, 'entra': 0.5, 'sai': 0.5})
clarao = [round(tk[25][1] - 0.05, 3), card['t0'], card['t1'], round(tk[69][1] - 0.05, 3)]
r = {'dur': DUR, 'base': 'prep/base.mp4', 'voz': 'prep/voz.wav',
     'musica': '/tmp/work/mus2/godson.mp3', 'musica_nome': "I Know I'm God Son", 'musica_abaixo_db': 7, 'tam_fixo': 64,
     'handle': {'nome': 'PR. WILTON SANTOS', 'arroba': '@prwiltonsantos', 'foto': 'foto.jpg', 'verificado': True},
     'abre': 0.6, 'clarao': clarao, 'broll': brolls, 'cartoes': [card],
     'cta': {'texto': 'COMENTE<br>EU RECEBO', 'dur': 2.6, 'escurece': 1.6}, 'paginas': out}
json.dump(r, open(G / 'roteiro.json', 'w'), ensure_ascii=False, indent=1)
print('dur', round(DUR, 2), 'cartão', card['t0'], card['t1'], [' '.join(w[0] for w in l) for l in card['linhas']])
print('apoio', [(b['arq'].split('/')[-1], b['t0'], b['t1']) for b in brolls], 'clarões', clarao)
for o in out: print('  ' + ' / '.join(' '.join(p[0] + ('*' if len(p) > 2 else '') for p in l) for l in o['linhas']))

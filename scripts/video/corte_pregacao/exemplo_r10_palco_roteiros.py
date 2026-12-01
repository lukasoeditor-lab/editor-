"""Roteiros dos 5 cortes de "A fé que Deus espera" (Pr. Alexandre) no estilo 10. Uso: python3 roteiro_ax.py c1..c5
Páginas montadas sozinhas: quebra em pontuação, em troca de trecho e a cada ~6 palavras; serifa na palavra-chave da página."""
import json, re, subprocess, sys
from pathlib import Path
K = sys.argv[1]; G = Path(f'/tmp/work/ax/{K}')
import shutil; shutil.copy('/tmp/work/k1/foto_alexandre.jpg', G / 'foto_alexandre.jpg')
P = json.load(open(G / 'prep/pecas.json')); W = json.load(open(G / 'words_sync.json'))
BR = Path('/tmp/work/broll/wz/hd'); BR.mkdir(exist_ok=True)
CFG = {
 'c1': dict(BROLL=[(9208, 1005, 1014, False, 0.55), (4513, 1040, 1050, False, 0.45), (9673, 1075, 1083, False, 0.50)],
            CARD=[dict(linhas=['915-919', '920-923'], ate=923)], ESCURO=[3], CLARAO=['card', 'card_fim', 2],
            SERIF={970: 1, 1025: 1, 1083: 1, 1099: 1}, MUS=('/tmp/work/mus2/interstellar.mp3', 'Interstellar', 20), CTA='COMENTE<br>EU CREIO'),
 'c2': dict(BROLL=[(4500, 3545, 3555, True, 0.45), (12951, 3048, 3063, False, 0.50), (9663, 3260, 3265, False, 0.62)],
            CARD=[dict(linhas=['3216-3220', '3221-3226'], ate=3226)], ESCURO=[2], CLARAO=['card', 'card_fim', 1],
            SERIF={}, MUS=('/tmp/work/ax/oceans_voz.wav', 'Oceans (com voz)', 0), ABAIXO=9, CTA='COMENTE<br>EU CREIO'),
 'c3': dict(BROLL=[(4517, 1994, 2012, False, 0.45), (45239, 1945, 1956, False, 0.40), (6213, 1957, 1974, False, 0.50)],
            CARD=[dict(linhas=['2013-2016', '2017-2021'], ate=2021)], ESCURO=[2], CLARAO=['card', 'card_fim'],
            SERIF={}, MUS=('/tmp/work/mus2/cantforget.mp3', "Can't Forget You", 0), CTA='COMENTE<br>EU CREIO'),
 'c4': dict(BROLL=[(13299, 5045, 5061, True, 0.55), (35830, 5376, 5391, False, 0.50), (9694, 5392, 5397, False, 0.50)],
            CARD=[dict(linhas=['4963-4966', '4967-4972'], ate=4972)], ESCURO=[2, 3], CLARAO=['card', 'card_fim', 4],
            SERIF={}, MUS=('/tmp/work/c9/musica.wav', 'Deep Pain', 30), CTA='COMENTE<br>EU CREIO'),
 'c5': dict(BROLL=[(337, 6532, 6547, False, 0.50), (33899, 6147, 6159, True, 0.45), (33784, 6847, 6852, False, 0.50)],
            CARD=[dict(linhas=['6601-6606', '6607-6610'], ate=6610)], ESCURO=[2, 4], CLARAO=['card', 'card_fim', 1],
            SERIF={}, MUS=('/tmp/work/ax/oceans_piano.wav', 'Oceans (Worship Piano)', 0), CTA='COMENTE<br>EU CREIO'),
}[K]
PAGS = json.load(open('/tmp/work/ax/pags.json')) if Path('/tmp/work/ax/pags.json').exists() else {}
ws = [(w, t, k, n) for n, p in enumerate(P['pecas']) for w, t, k in p['ws_o']]
tk = {k: [w, t] for w, t, k, n in ws}
def fim(k): return tk[k][1] + (W[k][2] - W[k][1])
PARA = set('a o as os e de do da dos das que no na nos nas em um uma uns umas para pra por com se eu você ele ela nós é não mas ou isso ao à me te lhe seu sua teu tua meu minha tem vai vão está'.split())
def limpa(w): return re.sub(r'[^\wÀ-ú]', '', w).lower()
PAG = PAGS.get(K)
def faixa(s):
    a, _, b = s.partition('-'); return list(range(int(a), int(b or a) + 1))
# páginas
pags, cur = [], []
for i, (w, t, k, n) in enumerate(ws):
    if cur and (cur[-1][3] != n or len(cur) >= 6): pags.append(cur); cur = []
    cur.append((w, t, k, n))
    if re.search(r'[.?!:]$', w) or (re.search(r',$', w) and len(cur) >= 3): pags.append(cur); cur = []
if cur: pags.append(cur)
# junta páginas de 1 palavra fraca com a seguinte (mesmo trecho)
j = []
for p in pags:
    if j and len(j[-1]) == 1 and limpa(j[-1][0][0]) in PARA and j[-1][0][3] == p[0][3] and len(p) < 6: j[-1] = j[-1] + p
    else: j.append(p)
pags = j
out = []
for p in pags:
    cand = [x for x in p if limpa(x[0]) not in PARA and len(limpa(x[0])) >= 4]
    alvo = None
    if cand:
        alvo = cand[-1][2] if len(limpa(cand[-1][0])) >= 5 else max(cand, key=lambda x: len(limpa(x[0])))[2]
    if len(p) <= 2: linhas = [p]
    else:
        tot = sum(len(x[0]) for x in p); acc = 0; cut = 1
        for i, x in enumerate(p):
            acc += len(x[0]) + 1
            if acc >= tot / 2: cut = max(1, min(len(p) - 1, i + 1)); break
        linhas = [p[:cut], p[cut:]]
    out.append({'linhas': [[[x[0], round(x[1], 3)] + (['s'] if x[2] == alvo else []) for x in l] for l in linhas]})
if PAG:   # páginas escritas à mão: faixas de palavras, | separa as linhas, * marca a serifa no fim da faixa
    out = []
    for linha in PAG.strip().splitlines():
        ls = []
        for parte in linha.split('|'):
            l = []
            for tok in parte.split():
                serif = tok.endswith('*'); ks = faixa(tok.rstrip('*'))
                for i, k in enumerate(ks):
                    p = [tk[k][0], round(tk[k][1], 3)]
                    if serif and i == len(ks) - 1: p.append('s')
                    l.append(p)
            ls.append(l)
        out.append({'linhas': ls})
o0 = [p['o0'] for p in P['pecas']] + [P['dur']]
cards = []
for c in CFG['CARD']:
    linhas = []
    for f_ in c['linhas']:
        ks = faixa(f_); linhas.append([[re.sub(r'[,.:;]$', '', tk[k][0]), round(tk[k][1], 3), round(fim(k), 3)] for k in ks])
        last = tk[ks[-1]][0]
        if last[-1] in '.:,?!': linhas[-1][-1][0] += last[-1]
    t0 = round(linhas[0][0][1] - 0.30, 3); t1 = round(fim(c['ate']) + 0.55, 3)
    prox = [x for x in o0 if x > tk[c['ate']][1]]
    if prox: t1 = round(min(t1, prox[0]), 3)
    if c['ate'] + 1 in tk and tk[c['ate'] + 1][1] > tk[c['ate']][1]: t1 = round(min(t1, tk[c['ate'] + 1][1] - 0.08), 3)
    cards.append({'t0': t0, 't1': t1, 'linhas': linhas})
for c in cards: out = [o for o in out if not (c['t0'] - 0.05 <= o['linhas'][0][0][1] < c['t1'])]
clarao = []
for x in CFG['CLARAO']:
    if x == 'card': clarao.append(cards[0]['t0'])
    elif x == 'card_fim': clarao.append(cards[0]['t1'])
    else: clarao.append(o0[x])
escuro = [[round(o0[k] - 0.9, 3), o0[k], round(o0[k] + 1.0, 3)] for k in CFG['ESCURO']]
(G / 'broll').mkdir(exist_ok=True); brolls = []
for n, (vid, ka, kb, pb, xc) in enumerate(CFG['BROLL']):
    src = BR / f'{vid}.mp4'
    if not src.exists() or src.stat().st_size < 100000:
        for qq in ('1080', '720'):
            subprocess.run(['curl', '-s', '-o', str(src), f'https://assets.mixkit.co/videos/{vid}/{vid}-{qq}.mp4'])
            if src.stat().st_size > 100000: break
    t0 = round(tk[ka][1] - 0.45, 3); t1 = round(fim(kb) + 0.5, 3); need = t1 - t0
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(src)], capture_output=True, text=True).stdout)
    w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', str(src)],
                                   capture_output=True, text=True).stdout.strip().split(','))
    lento = max(1.0, min(1.6, (need + 0.3) / max(0.1, d - 0.4)))
    cw = int(h * 9 / 16) // 2 * 2; cx = int(min(max(xc * w - cw / 2, 0), w - cw))
    vf = f"crop={cw}:{h}:{cx}:0,scale=1080:1920:flags=lanczos,setpts={lento:.3f}*PTS,fps=30" + (",hue=s=0" if pb else "") + ",setsar=1"
    dst = G / 'broll' / f'b{n}_{vid}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-stream_loop', '-1', '-ss', '0.2', '-i', str(src), '-t', f'{need:.3f}', '-vf', vf, '-an',
                    '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', '-pix_fmt', 'yuv420p', str(dst)], check=True)
    brolls.append({'arq': str(dst), 't0': t0, 't1': t1, 'entra': 0.8, 'sai': 0.8})
mus, nome, ini = CFG['MUS']
r = {'dur': P['dur'], 'base': 'prep/base.mp4', 'voz': 'prep/voz.wav', 'musica': mus, 'musica_nome': nome, 'musica_ini': ini, 'musica_abaixo_db': CFG.get('ABAIXO', 7),
     'handle': {'nome': 'ALEXANDRE ALMEIDA', 'arroba': '@alexandrealmeida.ofc', 'foto': 'foto_alexandre.jpg'},
     'abre': 1.0, 'escuro': escuro, 'clarao': clarao, 'broll': brolls, 'cartoes': cards,
     'cta': {'texto': CFG['CTA'], 'dur': 2.6, 'escurece': 1.6}, 'paginas': out}
json.dump(r, open(G / 'roteiro.json', 'w'), ensure_ascii=False, indent=1)
print(K, 'dur', round(P['dur'], 2), 'o0', [round(x, 2) for x in o0])
print('cartões', [(c['t0'], c['t1'], [' '.join(w[0] for w in l) for l in c['linhas']]) for c in cards])
print('clarões', [round(x, 2) for x in clarao], 'escuro', escuro, 'apoio', [(b['arq'].split('/')[-1], b['t0'], b['t1']) for b in brolls])
for o in out: print('  ' + ' / '.join(' '.join(p[0] + ('*' if len(p) > 2 else '') for p in l) for l in o['linhas']))

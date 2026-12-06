import json, subprocess, copy
from pathlib import Path
C = Path('/tmp/work/c9'); K = Path('/tmp/work/k4'); BR = Path('/tmp/work/broll')
LIB = Path('/home/user/editor-/05-biblioteca'); F = LIB / 'fontes'; S = LIB / 'som/sfx'
r = json.load(open(C / 'roteiro.json'))
def ab(p): return str(C / p) if not str(p).startswith('/') else p
for k in ('base', 'voz'): r[k] = ab(r[k])
r['handle']['foto'] = ab(r['handle']['foto']); r['musica'] = ab(r['musica'])
# 1) NORMAL
n = copy.deepcopy(r); n.update(handle=None, escuro=[], musica=None, broll=[], cartoes=[], clarao=[])
json.dump(n, open(K / 'normal.json', 'w'), ensure_ascii=False)
# 2) PREMIUM com imagens
def clip(i, a, b, off=1.0):
    o = K / f'br_{i}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(off), '-i', str(next(BR.glob(f'*/{i}.mp4'))), '-t', f'{b - a + 0.3:.2f}', '-an',
                    '-vf', 'fps=30,scale=-2:1920:flags=lanczos,crop=1080:1920', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', str(o)], check=True)
    return {'arq': str(o), 't0': a, 't1': b, 'entra': 0.8, 'sai': 0.8}
p = copy.deepcopy(r); p['musica'] = None
p['broll'] = [clip(9673, 10.3, 13.6), clip(21143, 18.5, 21.0), clip(35830, 37.1, 40.0), clip(6850, 46.7, 50.2)]
json.dump(p, open(K / 'premium.json', 'w'), ensure_ascii=False)
# 3) PREMIUM PREMIUM (estilo 8)
W = [(w[0], w[1], len(w) > 2) for pg in r['paginas'] for l in pg['linhas'] for w in l]
idx = {i: w for i, w in enumerate(W)}
def find(word, after=0):
    return next(i for i, w in enumerate(W) if w[0].strip('.,?:!').lower() == word.lower() and w[1] >= after)
def t(i): return round(W[i][1], 3)
def lim(s): return s.strip('.,:')
esp = {}   # índice inicial -> (evento, índices usados)
def add(ev, ks): esp[ks[0]] = (ev, set(ks))
i = find('limitação'); add({'tipo': 'digita', 'texto': 'LIMITAÇÃO', 't': t(i), 'sat': [['na sua', t(i - 2), 'ne']]}, [i - 2, i - 1, i])
i = find('altar'); add({'tipo': 'combo', 'forte': ['altar', t(i)], 'serif': ['de Deus', t(i + 1)], 'cor': 'quente'}, [i, i + 1, i + 2])
i = find('notícias'); add({'tipo': 'brilho', 'w': [['notícias', t(i)]]}, [i])
i = find('crise'); add({'tipo': 'grande', 'w': [['CRISE', t(i)]]}, [i])
i = find('fracasso'); add({'tipo': 'grande', 'w': [['FRACASSO', t(i)]]}, [i])
i = find('derrota'); add({'tipo': 'grande', 'w': [['DERROTA', t(i)]]}, [i])
i = find('sublime'); add({'tipo': 'serif', 'lado': 'esq', 'y': 0.46, 'linhas': [[['alto e', t(i - 1)]], [['sublime', t(i)]], [['trono', t(i + 1)]]]}, [i - 1, i, i + 1])
i = find('pedi'); add({'tipo': 'citacao', 'cor': 'quente', 'x': 0.08, 'y': 0.46, 'linhas': [[['“pedi,', t(i)]], [['pedi,', t(i + 1)]], [['dar-se-vos-á”', t(i + 2)]]]}, [i, i + 1, i + 2])
i = find('abrirá'); add({'tipo': 'combo', 'forte': ['porta', t(i - 2)], 'serif': ['se abrirá', t(i - 1)], 'cor': 'quente'}, [i - 2, i - 1, i])
i = find('profetizar'); add({'tipo': 'brilho', 'w': [['PROFETIZAR', t(i)]], 'grande': True}, [i])
i = find('propósito'); add({'tipo': 'combo', 'forte': ['dentro', t(i - 2)], 'serif': ['do propósito', t(i - 1)], 'cor': 'quente'}, [i - 2, i - 1, i])
i = find('bênçãos', 40); add({'tipo': 'grande', 'w': [['BÊNÇÃOS', t(i)]]}, [i])
i = find('recebe'); add({'tipo': 'brilho', 'w': [['recebe', t(i)]]}, [i])
i = find('alcançarão'); add({'tipo': 'pilha', 'w': [['as bênçãos', t(i - 3)], ['te', t(i - 1)], ['alcançarão', t(i)]]}, [i - 3, i - 2, i - 1, i])
usados = set().union(*[u for e, u in esp.values()])
ev, pend = [], []
FR = {'o', 'a', 'de', 'do', 'da', 'um', 'e', 'que', 'no', 'na', 'ao', 'te', 'se', 'em', 'as', 'os', 'eu', 'com', 'não', 'para', 'das'}
def flush():
    global pend
    cur = []
    for k in pend:
        cur.append(k)
        if lim(W[k][0]).lower() not in FR or len(cur) >= 2:
            ev.append({'tipo': 'cap', 'w': [[' '.join(lim(W[x][0]) for x in cur), t(cur[0])]]}); cur = []
    if cur: ev.append({'tipo': 'cap', 'w': [[' '.join(lim(W[x][0]) for x in cur), t(cur[0])]]})
    pend = []
for k in range(len(W)):
    if k in esp: flush(); ev.append(esp[k][0])
    elif k not in usados: pend.append(k)
flush()
ev += [{'tipo': 'luz', 't': 6.45}, {'tipo': 'zoom', 't': 10.25}, {'tipo': 'zoom', 't': 23.0}, {'tipo': 'cartao', 't0': 29.0, 't1': 31.9},
       {'tipo': 'luz', 't': 35.35}, {'tipo': 'zoom', 't': 40.0}, {'tipo': 'luz', 't': 44.45}]
pp = {'base': r['base'], 'voz': r['voz'], 'dur': r['dur'], 'musica': r['musica'], 'musica_abaixo_db': 12,
      'sfx': {'clique': str(S / 'clique/clique-1.wav'), 'whoosh': str(sorted((S / 'whoosh').glob('*.wav'))[0]),
              'glitch': str(S / 'glitch/glitch-1.wav'), 'cartao': str(S / 'impacto/impacto-1.wav'), 'fim': str(S / 'brilho/brilho-1.wav')},
      'fontes': {'cond': str(F / 'Archivo-Variavel.ttf'), 'serif': str(F / 'DMSerifDisplay-Italic.ttf')},
      'cores': {'destaque': '#7FB2FF', 'quente': '#9CC3FF', 'forte': '#3B82F6'}, 'cor_luz': '#cfe0ff',
      'handle': '@prwiltonsantos', 'handle_y': 0.79, 'cap_tam': 68, 'cartao_inset': 34.6, 'fim': {'texto': '@prwiltonsantos', 'dur': 2.8}, 'eventos': ev}
json.dump(pp, open(K / 'pp.json', 'w'), ensure_ascii=False, indent=1)
print(len(ev), 'eventos PP')

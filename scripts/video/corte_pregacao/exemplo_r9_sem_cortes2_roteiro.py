"""Rodrigo Alex, "O maior esforço" (Sansão) no estilo 9: sem cortar nenhuma fala, piano suave."""
import json
S = 3.95; DUR = 42.300000
W = json.load(open('/tmp/work/ra2/words.json'))
FIX = {83: 'no', 56: 'foi', 62: 'e', 88: 'e', 3: 'moinha,', 10: 'antigo.', 24: 'necessário.', 34: 'Sansão.', 61: 'dias', 68: 'dias.', 82: 'vida', 87: 'Deus', 94: 'Deus.', 96: 'nisso.'}
tk = {k: [FIX.get(k, w), round(a - S, 3)] for k, (w, a, b) in enumerate(W)}
PAG = """0-2 | 3*
4 5 | 6-10*
11-15* | 16-19
20-22 | 23* 24
25-28 | 29-34*
35-39* | 40-43
44-46*
47-50* | 51-55
56-58* | 59-61
62-65* | 66-68
69-74 | 75-79*
80-82 | 83-87*
88-91* | 92-94
95 96*"""
def faixa(tok):
    serif = tok.endswith('*'); tok = tok.rstrip('*')
    a, _, b = tok.partition('-'); return list(range(int(a), int(b or a) + 1)), serif
out = []
for linha in PAG.splitlines():
    ls = []
    for parte in linha.split('|'):
        l = []
        for tok in parte.split():
            ks, serif = faixa(tok)
            for i, k in enumerate(ks):
                p = list(tk[k])
                if serif and i == len(ks) - 1: p.append('s')
                l.append(p)
        ls.append(l)
    out.append({'linhas': ls})
r = {'dur': DUR, 'base': 'prep/base.mp4', 'voz': 'prep/voz.wav',
     'musica': '/tmp/work/mus/168.mp3', 'musica_nome': 'Staring at the Night Sky', 'musica_abaixo_db': 17,
     'handle': {'nome': 'RODRIGO ALEX', 'arroba': '@rodrigo_alex19', 'foto': 'foto.jpg'},
     'abre': 0.6, 'fecha': 0.8, 'paginas': out}
json.dump(r, open('/tmp/work/ra2/roteiro.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(' / '.join(' '.join(p[0] + ('*' if len(p) > 2 else '') for p in l) for l in o['linhas']))

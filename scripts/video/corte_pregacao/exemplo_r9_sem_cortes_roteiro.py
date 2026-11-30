"""Rodrigo Alex, "Altar de sacrifício" no estilo 9: sem cortar nenhuma fala, piano suave."""
import json
S = 4.6; DUR = 38.4
W = json.load(open('/tmp/work/ra/words.json'))
FIX = {7: 'holocausto.', 9: 'precisamente,', 13: 'sacrifício.', 35: 'outro.', 43: 'outro.', 51: 'pedra.', 61: 'outro.', 68: 'outro.', 74: 'dia,', 80: 'adoração.'}
tk = {k: [FIX.get(k, w), round(a - S, 3)] for k, (w, a, b) in enumerate(W)}
PAG = """0-3 | 4-7*
8 9 | 10-13*
14-18*
19-21 | 22 23
24-27 | 28 29*
30-32 | 33-35
36-39 | 40-43
44-47* | 48-51
52-55 | 56-61
62-64 | 65 66* 67 68
69-71 | 72-74*
75-77* | 78-80"""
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
json.dump(r, open('/tmp/work/ra/roteiro.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(' / '.join(' '.join(p[0] + ('*' if len(p) > 2 else '') for p in l) for l in o['linhas']))

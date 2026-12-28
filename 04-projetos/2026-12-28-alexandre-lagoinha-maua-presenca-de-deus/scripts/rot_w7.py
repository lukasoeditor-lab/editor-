"""uso: rot_w7.py v1 cfg.json -> vN/c/roteiro.json (estilo Eron: legenda r9, marca verificada, mergulhos no preto, apoios)"""
import json, subprocess, sys, re
V_ = sys.argv[1]; R = f'/tmp/work/er3/{V_}/'; c = R + 'c/'
cfg = json.load(open(sys.argv[2]))
W = json.load(open(c + 'ws.json')); info = json.load(open(c + 'info.json'))
POS = {w[3]: k for k, w in enumerate(W)}   # índice original da transcrição -> posição na legenda
def P(i):
    i = int(i)
    while i not in POS: i += 1
    return POS[i]
KEY = {P(i) for i in cfg.get('key', [])}; QUEBRA = {P(i) for i in cfg.get('quebra', [])}   # índices: palavra-chave / começa página nova
STOP = set('que para como quando porque mais mas ele ela eles você nossa nosso minha meu este esta essa esse isso então sobre muito muita cada'.split())
pags, cur = [], []
def fecha_pag():
    global cur
    if not cur: return
    if sum(len(W[k][0]) + 1 for k in cur) > 46 and len(cur) >= 4:
        todo = cur; m = len(todo) // 2; cur = todo[:m]; fecha_pag(); cur = todo[m:]; fecha_pag(); return
    ks = [k for k in cur if k in KEY]
    if not ks:
        cand = [k for k in cur if W[k][0].strip('.,!?:;').lower() not in STOP]
        ks = [max(cand or cur, key=lambda k: len(W[k][0].strip('.,!?:;')))]
    kk = ks[0]
    n = len(cur)
    est = lambda ks_: sum(len(W[k][0]) + 1 for k in ks_) - 1 + (0.35 * len(W[kk][0]) if kk in ks_ else 0)
    LIM = 25.0
    cands = [[cur]] if n <= 3 else []
    cands += [[cur[:c_], cur[c_:]] for c_ in sorted(range(1, n), key=lambda c_: abs(c_ - n / 2))]
    i_ = cur.index(kk); cands.append([p_ for p_ in (cur[:i_], [kk], cur[i_ + 1:]) if p_])
    partes = next((c_ for c_ in cands if max(est(p_) for p_ in c_) <= LIM), None)
    if partes is None:
        todo = cur; m = len(todo) // 2; cur = todo[:m]; fecha_pag(); cur = todo[m:]; fecha_pag(); return
    linhas = []
    for parte in partes:
        if parte: linhas.append([[W[k][0], round(W[k][1], 3)] + (['s'] if k == kk else []) for k in parte])
    pags.append({'linhas': linhas}); cur = []
def fim_frase_perto(k, n=2):
    return any(W[j][0][-1] in '.!?' for j in range(k, min(k + n, len(W))))
for k, w in enumerate(W):
    cheio = len(cur) >= 7 and not (len(cur) < 9 and (fim_frase_perto(k) or any(j in QUEBRA for j in (k + 1, k + 2))))
    if cur and (k in QUEBRA or cheio or (W[k][1] - W[k - 1][2] > 0.55 and len(cur) >= 3)): fecha_pag()
    cur.append(k)
    if (w[0][-1] in '.!?' and (len(cur) >= 3 or k + 1 >= len(W) or W[k + 1][1] - w[2] > 0.4)) or (w[0][-1] in ',:;' and len(cur) >= 4): fecha_pag()
fecha_pag()
DUR = round(info['dur'], 2)
brs = []
for i, (arq, a, b, ss) in enumerate(cfg.get('br', [])):
    a, b = P(a), P(b)
    t0 = max(0.0, W[a][1] - 0.25); t1 = W[b][2] + 0.35
    o = f'{c}br{i}.mp4'
    cd = subprocess.run(['ffmpeg', '-ss', '1', '-i', R + arq, '-t', '4', '-vf', 'cropdetect=limit=24:round=2:reset=0', '-f', 'null', '-'], capture_output=True, text=True).stderr
    cr = [] if 'card' in arq else re.findall(r'crop=(\d+:\d+:\d+:\d+)', cd)
    vf = (f'crop={cr[-1]},' if cr else '') + 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,eq=brightness=0.02:contrast=1.03'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-i', R + arq, '-t', f'{t1 - t0 + 0.4:.2f}', '-an', '-vf', vf, '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', o], check=True)
    brs.append({'arq': o, 't0': round(t0, 2), 't1': round(t1, 2), 'entra': 0.15 if t0 < 0.1 else 1.0, 'sai': 1.0})
esc = [[round(W[k][1] - 0.9, 2), round(W[k][1] - 0.15, 2), round(W[k][1] + 0.6, 2)] for k in map(P, cfg.get('escuro', []))]
r = {'dur': DUR, 'base': c + 'base.mp4', 'voz': c + 'voz.wav', 'musica': None, 'tam_fixo': 76, 'y': cfg.get('y', 0.56),
     'handle': {'nome': 'PR. ALEXANDRE ALMEIDA', 'arroba': '@alexandrealmeida.ofc', 'foto': '/tmp/work/foto_alexandre.jpg', 'verificado': False}, 'handle_y': cfg.get('handle_y', 0.655),
     'abre': 0.15, 'fecha': cfg.get('fecha', 2.4), 'escuro': esc, 'clarao': [], 'cartoes': [], 'broll': brs, 'paginas': pags,
     'grad': 'linear-gradient(180deg, rgba(0,0,0,.2) 0%, rgba(0,0,0,0) 16%, rgba(0,0,0,0) 40%, rgba(0,0,0,.45) 52%, rgba(0,0,0,.55) 66%, rgba(0,0,0,.5) 78%, rgba(0,0,0,.85) 100%)'}
json.dump(r, open(c + 'roteiro.json', 'w'), ensure_ascii=False)
for n, p in enumerate(pags): print(n, ' / '.join(' '.join(x[0] + ('*' if len(x) > 2 else '') for x in l) for l in p['linhas']))
print('dur', DUR, 'páginas', len(pags), [(b['t0'], b['t1'], round(b['t1'] - b['t0'], 1)) for b in brs])

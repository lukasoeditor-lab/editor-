import json, sys, re, os, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, '/home/user/editor-/scripts/video/premium-pro-max/ferramentas'); from mk_rot import build
v = sys.argv[1]; C = json.load(open(f'/tmp/work/pm/{v}.json'))
src = '/tmp/work/w8/wn'; d = f'/tmp/work/pm/{v}'; os.makedirs(d + '/br', exist_ok=True); os.chdir(d)
W = [x[:3] for x in json.load(open(src + '/c/ws.json'))][:C.get('n', 10**6)]
for k, t in C.get('fix', {}).items(): W[int(k)][0] = t
w = lambda i: round(W[i][1], 3)
# voz: corta no fim e aplica lo-fi nos trechos P&B
a, sr = sf.read(src + '/c/voz.wav', always_2d=True); a = a.copy()
if C.get('corte_voz'):
    k = int(C['corte_voz'] * sr); f = int(0.015 * sr); a[k:k + f] *= np.linspace(1, 0, f)[:, None]; a[k + f:] = 0
sf.write('voz_lim.wav', a, sr)
pb = [[w(x) - 0.08, W[y][2] + 0.15] for x, y in C['pb']]
en = '+'.join(f'between(t,{p:.3f},{q:.3f})' for p, q in pb)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'voz_lim.wav', '-filter_complex',
    f"[0:a]asplit[s1][s2];[s1]volume='if({en},0,1)':eval=frame[a1];[s2]highpass=f=500,lowpass=f=3200,acrusher=bits=10:mode=log:aa=1,volume='if({en},1.7,0)':eval=frame[a2];[a1][a2]amix=inputs=2:normalize=0[o]",
    '-map', '[o]', 'voz.wav'], check=True)
# apoios 1080x1920
for i, b in enumerate(C['br']):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src + '/dl/' + b[0], '-vf', (b[3] + ',' if len(b) > 3 else '') + 'scale=1080:1920:flags=lanczos,fps=30',
                    '-an', '-c:v', 'libx264', '-crf', '14', f'br/b{i}.mp4'], check=True)
FIX = {i: x[0] for i, x in enumerate(W)}
FR = []; s = 0
for i in range(len(W)):
    fimf = i == len(W) - 1 or W[i][0][-1] in '.,?!:' or (W[i + 1][1] - W[i][2] > 0.35) or i - s >= 5 or (i + 1) in C.get('quebra', [])
    if fimf: FR.append((s, i)); s = i + 1
KEY = set(C['key']); DUR = C['dur']
bl = build(W, FIX, FR, set(), 0.56, emph=("s",))
k = 0
for b in bl:
    for l in b['linhas']:
        for p in l['p']:
            del p[2:]
            i = next(j for j in range(len(W)) if abs(W[j][1] - p[1]) < 1e-3)
            if i in KEY: p.append(['c', 'i'][k % 2]); k += 1
for b in bl: print(' / '.join(' '.join(p[0] + ('*' + p[2] if len(p) > 2 else '') for p in l['p']) for l in b['linhas']))
r = {"base": src + "/c/base.mp4", "voz": "voz.wav", "dur": DUR, "natural": True, "sombra": 0.85,
     "cores": {"destaque": C['cor'], "ambar": "#F3F0E8"}, "musica": src + "/trilha_duck.wav", "musica_abaixo_db": 20,
     "rosto": [0.5, 0.24], "blocos": bl, "nomes": C.get("nomes", {})}
pts = []; last = 0
for i in range(len(W)):
    if w(i) > C['gancho'] + 0.2 and w(i) - last > 2.4 and not any(w(x) - 0.3 < w(i) < W[y][2] + 0.3 for x, y in [(b[1], b[2]) for b in C['br']]):
        pts.append(w(i)); last = w(i)
sc = [1.0, 1.1, 1.04, 1.16, 1.07, 1.13]
r["planos"] = [[0, 1.0]] + [[t, sc[(n + 1) % len(sc)]] for n, t in enumerate(pts)]
r["zooms"] = [{"t": 0, "fim": C['gancho'], "k": 1.2, "tipo": "push", "ate": C['gancho'] + 0.2}] + \
             [{"t": w(x), "fim": W[y][2] + 0.2, "k": 1.14, "tipo": "push"} for x, y in C['pb']]
r["pb"] = pb
g = C['gig']; r["gigante"] = [{"y": g[3] if len(g) > 3 else 0.30, "tam": g[2], "fim": round(W[g[1]][2] + 0.5, 3), "atras": True, "cor": C['cor'], "palavras": [[g[0], w(g[1])]]}]
r["flash"] = [round(w(i) - 0.05, 3) for i in C['flash']]
r["broll"] = [{"arq": f"br/b{n}.mp4", "t0": round(w(b[1]) - 0.1, 3), "t1": round(W[b[2]][2] + 0.25, 3)} for n, b in enumerate(C['br'])]
json.dump(r, open('roteiro.json', 'w'), ensure_ascii=False, indent=1)
print('dur', DUR, 'broll', [(b['t0'], b['t1']) for b in r['broll']], 'planos', len(r['planos']), 'pb', pb)

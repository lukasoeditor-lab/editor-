"""uso: rot_w6.py cfg.py  (cfg define C, FIX, FR, KEY, BR, ZEXTRA, FLASH, GIG)"""
import json, sys, runpy
sys.path.insert(0, '/home/user/editor-/scripts/video/premium-pro-max/ferramentas'); from mk_rot import build
cfg = runpy.run_path(sys.argv[1]); C = '/tmp/work/w6/' + cfg['C'] + '/'
W = json.load(open(C + 'ws.json')); I = json.load(open(C + 'info.json')); LOFI = json.load(open(C + 'lofi.json'))
w = lambda i: round(W[i][1], 3)
CAP = {'deus': 'Deus', 'jesus': 'Jesus', 'cristo': 'Cristo', 'senhor': 'Senhor', 'espírito': 'Espírito', 'santo': 'Santo', 'pai': 'Pai'}
FIX = {}
for i, x in enumerate(W):
    t = x[0].strip().lower(); b = t.rstrip('.,!?:;'); FIX[i] = CAP.get(b, b) + t[len(b):]
FIX.update(cfg.get('FIX', {}))
DUR = round(I['dur'] + 1.8, 3)
bl = build(W, FIX, cfg['FR'], set(), 0.54, emph=("s",))
k = 0
for b in bl:
    for l in b["linhas"]:
        for p in l["p"]:
            del p[2:]
            i = next(j for j in range(len(W)) if abs(W[j][1] - p[1]) < 1e-3)
            if i in cfg['KEY']: p.append(["c", "i"][k % 2]); k += 1
for b in bl:
    print(' / '.join(' '.join(p[0] + ('*' + p[2] if len(p) > 2 else '') for p in l["p"]) for l in b["linhas"]), b["fim"])
r = {"base": "base.mp4", "voz": "voz.wav", "dur": DUR, "natural": True, "sombra": 0.85,
     "cores": {"destaque": "#F2D49B", "ambar": "#F3F0E8"},
     "musica": cfg.get("MUS", "/tmp/work/wv/trilha.wav"), "musica_abaixo_db": 13, "sem_sons": ["clique", "tecla"], "rosto": cfg.get('ROSTO', [0.45, 0.2]), "blocos": bl}
cuts = [round(m[3], 3) for m in I['map'][1:]]
pts = sorted(set([c for c in cuts if c > 5.2] + [w(i) for i in cfg['ZEXTRA'] if w(i) > 5.2] + list(cfg.get('PEXTRA', [])))); sc = [1.0, 1.1, 1.04, 1.16, 1.07, 1.13]
r["planos"] = [[0, 1.0]] + [[t, sc[(n + 1) % len(sc)]] for n, t in enumerate(pts)]
r["zooms"] = [{"t": 0, "fim": 5.0, "k": 1.18, "tipo": "push", "ate": 5.2}, {"t": w(cfg['ZFIM']), "fim": DUR, "k": 1.12, "tipo": "push"}]
r["pb"] = [[a, b] for a, b in LOFI]
if cfg.get('GIG'): r["gigante"] = cfg['GIG'](W)
r["flash"] = [round(w(i) - 0.05, 3) for i in cfg.get('FLASH', [])]
r["broll"] = [{"arq": a, "t0": round(w(i) - 0.1, 3), "t1": round(W[j][2] + 0.3, 3)} for a, i, j in cfg['BR']]
r["blocos"] += cfg.get("MANUAL", [])
json.dump(r, open(C + "roteiro.json", "w"), ensure_ascii=False, indent=1)
print('dur', DUR, 'broll', [(b["t0"], b["t1"], round(b["t1"] - b["t0"], 2)) for b in r["broll"]], 'planos', len(r["planos"]), 'pb', LOFI)

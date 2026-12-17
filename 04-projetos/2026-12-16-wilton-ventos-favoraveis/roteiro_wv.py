import json, sys, re
sys.path.insert(0, '/home/user/editor-/scripts/video/premium-pro-max/ferramentas'); from mk_rot import build
W = json.load(open('c/ws_fix.json')); S = json.load(open('c/segs.json')); LOFI = json.load(open('c/lofi.json'))
w = lambda i: round(W[i][1], 3)
CAP = {'deus': 'Deus', 'deus,': 'Deus,', 'deus.': 'Deus.', 'joão': 'João', 'joão,': 'João,', 'espírito.': 'Espírito.', 'senhor,': 'Senhor,', 'samaria.': 'Samaria.'}
FIX = {}
for i, x in enumerate(W):
    t = x[0].lower(); FIX[i] = CAP.get(t, t)
FIX[11] = 'assim:'
FR = [(0, 2), (3, 8), (9, 11), (12, 16), (17, 20), (21, 25), (26, 26), (27, 31), (32, 35), (36, 40), (41, 45), (46, 51), (52, 52),
      (53, 56), (57, 59), (60, 64), (65, 67), (68, 72), (73, 75), (76, 80), (81, 83), (84, 87), (88, 89), (90, 94), (95, 97),
      (98, 102), (103, 104), (105, 108), (109, 115), (116, 119), (120, 124), (125, 129), (130, 134), (135, 137), (138, 142),
      (143, 148), (149, 155), (156, 159), (160, 165), (166, 168), (169, 172), (173, 178), (179, 182), (183, 188), (189, 192)]
KEY = {13, 40, 54, 59, 62, 67, 75, 87, 89, 104, 106, 117, 131, 155, 159, 165, 182, 192}
DUR = round(S['dur'] + 1.8, 3)
bl = build(W, FIX, FR, set(), 0.54, emph=("s",))
# build usa o próprio texto do FIX; refaz a classe das palavras-chave
k = 0
for b in bl:
    for l in b["linhas"]:
        for p in l["p"]:
            del p[2:]
            i = next(j for j in range(len(W)) if abs(W[j][1] - p[1]) < 1e-3)
            if i in KEY:
                p.append(["c", "i"][k % 2]); k += 1
for b in bl:
    print(' / '.join(' '.join(p[0] + ('*' + p[2] if len(p) > 2 else '') for p in l["p"]) for l in b["linhas"]), b["fim"])
r = {"base": "c/base.mp4", "voz": "c/voz.wav", "dur": DUR, "natural": True, "sombra": 0.85,
     "cores": {"destaque": "#F2D49B", "ambar": "#F3F0E8"},
     "musica": "trilha.wav", "musica_abaixo_db": 13, "sem_sons": ["clique", "tecla"], "rosto": [0.5, 0.22], "blocos": bl}
cuts = [round(o, 3) for a, b, o in S['map'][1:]]
pts = [c for c in cuts if c > 7.2]
# trocas de zoom extras no meio de frases longas (algo se mexendo a cada 1–2 s)
for i in (24, 34, 45, 49, 56, 63, 71, 79, 84, 97, 102, 106, 112, 117, 123, 128, 132, 137, 141, 145, 150, 153, 172, 176, 180, 186, 190):
    if w(i) > 7.2: pts.append(w(i))
pts = sorted(set(pts)); sc = [1.0, 1.1, 1.04, 1.16, 1.07, 1.13]
r["planos"] = [[0, 1.0]] + [[t, sc[(n + 1) % len(sc)]] for n, t in enumerate(pts)]
r["zooms"] = [{"t": 0, "fim": 7.0, "k": 1.22, "tipo": "push", "ate": 7.2}, {"t": w(183), "fim": DUR, "k": 1.12, "tipo": "push"}]
r["pb"] = [[a, b] for a, b in LOFI]
r["gigante"] = [{"y": 0.30, "tam": 330, "fim": round(W[89][2] + 0.4, 3), "atras": True, "cor": "#F2D49B", "palavras": [["2026", w(87)]]}]
r["flash"] = [round(w(60) - 0.05, 3)]
r["broll"] = [{"arq": "br/a01.mp4", "t0": round(w(52) + 0.3, 3), "t1": round(W[59][2] + 0.05, 3)},
              {"arq": "br/a02.mp4", "t0": round(w(109) - 0.1, 3), "t1": round(W[119][2] + 0.3, 3)},
              {"arq": "br/a03.mp4", "t0": round(w(156) - 0.15, 3), "t1": round(W[168][2] + 0.25, 3)}]
json.dump(r, open("roteiro.json", "w"), ensure_ascii=False, indent=1)
print('dur', DUR, 'broll', [(b["t0"], b["t1"], round(b["t1"] - b["t0"], 2)) for b in r["broll"]], 'planos', len(r["planos"]))

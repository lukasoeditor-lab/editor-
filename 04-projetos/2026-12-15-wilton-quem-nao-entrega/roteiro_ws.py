import json, sys
sys.path.insert(0, '/home/user/editor-/scripts/video/premium-pro-max/ferramentas'); from mk_rot import build
W = json.load(open('c/ws.json'))
for i in sorted([3, 19, 25], reverse=True): W.pop(i)
W[3][1] = 1.35; W[4][1] = 1.47
json.dump(W, open('c/ws_fix.json', 'w'), ensure_ascii=False)
w = lambda i: round(W[i][1], 3)
DUR = 50.2
FR = [(0, 5), (6, 11), (12, 17), (18, 21), (22, 22), (23, 28), (29, 35), (37, 45), (46, 55), (56, 65), (66, 69), (70, 73), (74, 79), (80, 84), (85, 92), (93, 96), (97, 100)]
EFX = {36}
Y = 0.54
KEY = {"custa", "valor", "entrega", "altar", "exagero", "adoração", "intensidade", "revelação"}
bl = build(W, {}, FR, EFX, Y, emph=("s",))
k = 0
for b in bl:
    for l in b["linhas"]:
        for p in l["p"]:
            del p[2:]
            if p[0] in KEY:
                p.append(["c", "i"][k % 2]); k += 1
for b in bl:
    print(' / '.join(' '.join(p[0] + ('*' + p[2] if len(p) > 2 else '') for p in l["p"]) for l in b["linhas"]), b["fim"])
r = {"base": "c/base.mp4", "voz": "c/voz.wav", "dur": DUR, "natural": True, "sombra": 0.85,
     "cores": {"destaque": "#F2D49B", "ambar": "#F3F0E8"},
     "musica": "trilha.wav", "musica_abaixo_db": 13, "rosto": [0.5, 0.29], "blocos": bl}
r["planos"] = [[0, 1.0], [w(12), 1.1], [w(23), 1.0], [w(37), 1.12], [w(46), 1.0], [w(66), 1.1], [w(70), 1.18], [w(80), 1.0]]
r["gigante"] = [{"y": 0.30, "tam": 520, "fim": w(37) - 0.08, "atras": True, "cor": "#F2D49B", "palavras": [["EXAGERO", w(36)]]}]
r["zooms"] = [{"t": w(85), "fim": DUR, "k": 1.1, "tipo": "push"}]
r["flash"] = [w(22)]
r["broll"] = [{"arq": "br/maria.mp4", "t0": w(3), "t1": round(W[11][2] + 0.15, 3)},
              {"arq": "br/critica.mp4", "t0": w(56), "t1": round(min(w(56) + 4.05, W[65][2] + 0.2), 3)},
              {"arq": "br/judas.mp4", "t0": w(74), "t1": round(w(74) + 3.2, 3)},
              {"arq": "br/tumulo.mp4", "t0": 45.9, "t1": DUR}]
json.dump(r, open("roteiro.json", "w"), ensure_ascii=False, indent=1)
print('broll', [(b["t0"], b["t1"]) for b in r["broll"]], 'gig', w(36), 'rev', w(100), 'dips', round(w(12) - 0.1, 2), round(w(80) - 0.12, 2))

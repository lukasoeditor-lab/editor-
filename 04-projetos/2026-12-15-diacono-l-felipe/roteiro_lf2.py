import json, sys
sys.path.insert(0, '/home/user/editor-/scripts/video/premium-pro-max/ferramentas'); from mk_rot import build
W = json.load(open('c/ws.json')); DUR = 24.75
W[11][1] = 7.86; W[26][1] = 15.32; W[35][1] = 19.69; W[36][1] = 20.69; W[37][1] = 20.84; W[34][1] = 19.0
json.dump(W, open('c/ws_fix.json', 'w'), ensure_ascii=False)
w = lambda i: round(W[i][1], 3)
FIX = {}
FR = [(0, 6), (7, 10), (11, 16), (17, 20), (21, 26), (27, 33), (36, 40), (41, 43)]
EFX = {34, 44}
Y = 0.62
r = {"base": "c/base.mp4", "voz": "c/voz.wav", "dur": DUR, "natural": True, "sombra": 0.95,
     "cores": {"destaque": "#F2C14E", "ambar": "#F3F0E8"},
     "musica": "viral.wav", "musica_abaixo_db": 10, "rosto": [0.43, 0.29],
     "arrobas_tela": {"textos": ["@luis_felipesilva26", "@pregue.oficial"], "y": 0.80}}
WEAK = {"tem", "que", "em", "de", "e", "a", "o", "no", "na", "ao", "para", "eu", "não", "um", "da", "sua", "é", "dos"}
bl = build(W, FIX, FR, EFX, Y, emph=("v", "c", "g"))
for b in bl:
    for l in b["linhas"]:
        for p in l["p"]:
            if len(p) > 2 and p[0] in WEAK: p.pop()
r["blocos"] = bl
r["planos"] = [[0, 1.0], [w(7), 1.12], [w(11), 1.0], [w(21), 1.12], [w(27), 1.0], [w(41), 1.16]]
VERDE = "#2F5D34"
r["gigante"] = [{"y": 0.33, "tam": 520, "fim": w(7) - 0.05, "atras": True, "cor": VERDE, "palavras": [["ORAÇÃO", w(1)]]},
                {"y": 0.33, "tam": 520, "fim": w(17) - 0.05, "atras": True, "cor": VERDE, "palavras": [["ARREPENDIMENTO", w(10)]]},
                {"y": 0.33, "tam": 520, "fim": w(27) - 0.05, "atras": True, "cor": VERDE, "palavras": [["PROPÓSITO", w(26)]]}]
r["brilho"] = [{"w": "FIRME", "t": w(35), "fim": w(36) - 0.05, "y": Y, "pre": ["permanecer", w(34)]}]
r["digita"] = [{"texto": "ESSE PROPÓSITO?", "t": w(44), "fim": DUR + 1.6, "y": Y - 0.02, "passo": 0.06}]
r["zooms"] = [{"t": 0.0, "fim": w(7) - 0.05, "k": 1.06, "tipo": "push"},
              {"t": w(41), "fim": DUR, "k": 1.08, "tipo": "push"}]
r["flash"] = [w(7)]; r["queima"] = [w(34)]; r["clarao"] = [w(44)]
r["broll"] = [{"arq": "br/46482.mp4", "t0": w(17), "t1": round(W[20][2] + 0.1, 3)},
              {"arq": "br/50267.mp4", "t0": w(28), "t1": round(W[33][2] + 0.1, 3)}]
json.dump(r, open("roteiro.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(bl, ensure_ascii=False)[:600])

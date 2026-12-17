"""ESTILO PREMIUM PRO MAX: o melhor dos 4 estilos decupados (CINEMA, DINÂMICO, BRASA e REVELAÇÃO) num só.
Análise e regras: estilo-premium-pro-max/LEIA-ME.md

Camadas (de baixo para cima):
  base: cortes secos com troca de zoom (REVELAÇÃO) + cor de filme (CINEMA) + desfoque em degradê embaixo (REVELAÇÃO)
        + trechos P&B nas citações (DINÂMICO/REVELAÇÃO)
  -> texto gigante ATRÁS da pessoa recortada (BRASA)
  -> blocos de legenda minúscula que sobem com desfoque + serifa itálica desfocada + palavra vermelha (CINEMA)
  -> palavra digitada com palavrinhas em volta (DINÂMICO) / palavra com brilho âmbar (DINÂMICO)
  -> citação âmbar à esquerda no P&B (DINÂMICO + âmbar da REVELAÇÃO)
  -> cartão preto com palavras que sobem desfocadas (BRASA)
  -> transições: flash branco e queima de filme (CINEMA), clarão laranja (REVELAÇÃO)
  -> fecho: flash, clarão de lente, preto e nome escrito à mão (CINEMA)
Som: voz -12,5 LUFS; música emocional 7 dB abaixo; clique em cada linha (CINEMA), tecla na digitação, impacto no gigante
     e no cartão (BRASA), tom agudo antes do cartão (BRASA), glitch no brilho (DINÂMICO), swoosh no clarão (REVELAÇÃO),
     som do flash (CINEMA).

Roteiro (tempos do vídeo final):
 {"base","voz","dur","musica","musica_abaixo_db":7,"rosto":[0.58,0.3],
  "planos":[[t, escala]],            # corte seco com troca de zoom (feito no vídeo, para o recorte da pessoa bater)
  "pb":[[t0,t1]],                    # trechos em P&B
  "blocos":[{"y":0.47,"fim":2.9,"lado":"esq|dir","linhas":[{"x":-0.4,"p":[["aquele",0.54],["gritava",1.12,"g"]]}]}],
     # classes da palavra: s sans (padrão) | g Playfair itálica desfocada | r vermelha atrás + branca | m manuscrita
     #                     c condensada CAIXA-ALTA | o contorno vazado | i / ia serifa fina itálica (branca/âmbar) | v Bodoni itálica vermelha
  "zooms":[{"t":3.1,"fim":5.0,"k":1.12,"tipo":"push|out|punch|pulso","seco":false,"tremor":0}],   # zoom animado
  "digita":[{"texto":"ENXERGANDO","t":3.48,"fim":5.4,"sat":[["eu estou",3.08,"ne"],["meu Deus",4.12,"sd"]]}],
  "brilho":[{"w":"UTI","t":16.71,"fim":17.35,"pre":["colocaram na",16.25]}],
  "gigante":[{"y":0.40,"fim":7.5,"atras":true,"palavras":[["EU",5.49],["ESTOU",5.97]]}],
  "citacao":[{"fim":36.9,"y":0.42,"linhas":[["“fala, Jonathan",31.9],["eu quero te desanimar”",32.76]]}],
  "cartoes":[{"t0":26.55,"t1":27.68,"linhas":[{"x":0,"p":[["tive derrame",26.58,1.0]]},{"x":0.3,"p":[["pulmões",27.24,1.5,"s"]]}]}],
  "flash":[2.95], "queima":[7.58], "clarao":[31.85],
  "arrobas_tela":{"textos":["@pregador","@pregue.oficial"],"y":0.775},   # @ pequenos na tela o vídeo todo
  "assinatura":{"texto":"Jonathan","dur":2.4},
  "sem_sons":["clique","tecla"]}   # (opcional) sons que não entram. Assinatura também pode ser {"arrobas":["@pregador","@pregue.oficial"],"dur":2.4}

Uso: python3 gerar_premium.py roteiro.json saida/   -> saida/final.mp4   (REUSAR=1 refaz só o som)
"""
import json, os, random, re, shutil, subprocess, sys, tempfile
from pathlib import Path
import numpy as np

L, A = 1080, int(os.environ.get("PP_ALTURA", "1920"))  # PP_ALTURA=1080 para corte quadrado
AQUI = Path(__file__).resolve().parent
KIT = AQUI.parent
FONTES = KIT / "fontes"
sys.path.insert(0, str(KIT / "scripts"))
HF = os.environ.get("HF_BIN", "/home/user/kit/hf/node_modules/.bin/hyperframes")
MODELO_SEG = os.environ.get("SEG_MODEL", "/home/user/work/models/selfie_multiclass.tflite")
SR = 48000
SANS = 76                        # CINEMA: Helvetica bold 76 px, minúscula
SERIF_K = 2.45                   # CINEMA: serifa itálica grande desfocada
VERM, AMBAR = "#E3161C", "#F2B13A"
GRANDES = ("g", "r", "m", "c", "o", "i", "ia", "v")   # classes de palavra grande nos blocos
GRADE = ("eq=saturation=0.94:contrast=1.06,"
         "curves=r='0/0.025 0.25/0.2 0.5/0.52 0.75/0.73 1/0.84':g='0/0.055 0.25/0.22 0.5/0.47 0.75/0.74 1/0.85':"
         "b='0/0.07 0.25/0.22 0.5/0.42 0.75/0.70 1/0.85',noise=alls=4:allf=t")
NOMES = {"deus": "Deus", "jesus": "Jesus", "cristo": "Cristo", "jonathan": "Jonathan", "ana": "Ana", "ribeirão": "Ribeirão", "pires": "Pires", "uti": "UTI", "abraão": "Abraão", "senhor": "Senhor", "joão": "João", "espírito": "Espírito", "samaria": "Samaria"}


def rodar(cmd, **kw):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, **kw)
    if r.returncode:
        sys.exit(f"erro em {cmd[0]}:\n{(r.stderr or r.stdout)[-2500:]}")
    return r


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;")


def limpa(w, aspas=False):
    """CINEMA: minúsculas, sem . , : ! ; (o ? fica). Nomes próprios com maiúscula."""
    w = re.sub(r"[.,:;!" + ("" if aspas else "“”\"") + "]", "", w).lower()
    out = []
    for p in w.split(" "):
        b = p.strip("“”?")
        out.append(p.replace(b, NOMES.get(b, b)) if b else p)
    return " ".join(out)


# ------------------------------------------------------------------ base
def _suave(u):
    u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)


def escala_em(t, planos, zooms, cortes):
    """zoom do quadro no instante t: plano (corte seco) x zooms animados.
    push: aproxima devagar de t até fim e segura até o próximo corte; out: afasta de k para 1;
    punch: entra rápido (0,14 s) em k, segura até fim e volta em 0,3 s (ou seco, se "seco");
    pulso: soco curto de impacto (sobe em 0,06 s e volta em 0,4 s), com tremor opcional."""
    K = [k for t0, k in planos if t0 <= t + 1e-6][-1]
    m, dx, dy = 1.0, 0.0, 0.0
    for z in zooms:
        t0 = float(z["t"]); k = float(z.get("k", 1.12)); tp = z.get("tipo", "push")
        if t < t0: continue
        if tp in ("push", "out"):
            t1 = float(z.get("fim", t0 + 1.5))
            ate = float(z.get("ate", next((c for c in cortes if c > t0 + 0.05), 1e9)))
            if t >= ate: continue
            u = _suave((t - t0) / max(t1 - t0, 0.01))
            m *= 1 + (k - 1) * (u if tp == "push" else 1 - u)
        elif tp == "punch":
            t1 = float(z.get("fim", t0 + 1.0))
            if t < t0 + 0.14: e = 1 - (1 - (t - t0) / 0.14) ** 3
            elif t < t1: e = 1.0
            elif z.get("seco"): e = 0.0
            else: e = 1 - _suave((t - t1) / 0.3)
            m *= 1 + (k - 1) * e
        elif tp == "pulso":
            a = t - t0
            e = a / 0.06 if a < 0.06 else np.exp(-(a - 0.06) / 0.13)
            if e < 0.003: continue
            m *= 1 + (k - 1) * e
            tr = float(z.get("tremor", 0)) * e
            dx += tr * np.sin(a * 71); dy += tr * np.cos(a * 53)
    return K * m, dx, dy


def preparar_base(r, P, saida):
    D = float(r["dur"]); rx, ry = r.get("rosto", [0.5, 0.32])
    planos = sorted(r.get("planos", [[0, 1.0]])); planos[0][0] = 0
    pb = r.get("pb", [])
    d0, d1 = r.get("desfoque_baixo", [0.70, 0.95])
    zooms = list(r.get("zooms", []))
    if r.get("pulso_gigante", True):
        zooms += [{"t": g["palavras"][0][1], "k": 1.07, "tipo": "pulso", "tremor": 9} for g in r.get("gigante", [])]
    cortes = [t for t, _ in planos[1:]]
    en = "+".join(f"between(t,{a:.3f},{b:.3f})" for a, b in pb) or "0"
    grade = "null" if r.get("natural") else GRADE   # natural: sem cor de filme
    fc = [f"[0:v]{grade},hue=s=0:enable='{en}',eq=contrast=1.12:enable='{en}',format=yuv420p,split[a][b]",
          f"[b]gblur=sigma=14,format=yuva420p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='255*clip((Y/H-{d0})/({d1}-{d0}),0,1)'[bl]",
          "[a][bl]overlay=0:0,format=yuv420p[v]"]
    out = saida / "base_estilo.mp4"
    import cv2
    rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(P(r["base"])), "-t", f"{D:.3f}", "-vf", f"fps=30,scale={L}:{A}",
                           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{L}x{A}", "-r", "30", "-i", "-",
                           "-filter_complex", ";".join(fc), "-map", "[v]", "-c:v", "libx264", "-crf", "15", "-preset", "medium", str(out)],
                          stdin=subprocess.PIPE)
    # imagens de apoio (b-roll): entram/saem com dissolve, zoom lento por cima da base
    brs = sorted(r.get("broll", []), key=lambda b: b["t0"])
    for b_ in brs: b_["_rd"] = None; b_["_ult"] = None
    def br_quadro(b_):
        if b_["_rd"] is None:
            b_["_rd"] = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(P(b_["arq"])), "-vf", f"fps=30,scale={L}:{A}",
                                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        q = b_["_rd"].stdout.read(L * A * 3)
        if len(q) == L * A * 3: b_["_ult"] = np.frombuffer(q, np.uint8).reshape(A, L, 3)
        return b_["_ult"]
    n = 0
    while True:
        b = rd.stdout.read(L * A * 3)
        if len(b) < L * A * 3: break
        t = n / 30
        K, dx, dy = escala_em(t, planos, zooms, cortes)
        w, h = L / K, A / K
        x0 = min(max(rx * L - w * rx, 0), L - w) + dx / K; y0 = min(max(ry * A - h * ry, 0), A - h) + dy / K
        fr = np.frombuffer(b, np.uint8).reshape(A, L, 3)
        if abs(K - 1) < 1e-4 and abs(x0) < 1e-3 and abs(y0) < 1e-3:
            o = fr
        else:
            M = np.float32([[1 / K, 0, x0], [0, 1 / K, y0]])
            o = cv2.warpAffine(fr, M, (L, A), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
        for b_ in brs:
            if b_["t0"] <= t < b_["t1"]:
                g = br_quadro(b_)
                if g is None: continue
                u = (t - b_["t0"]) / (b_["t1"] - b_["t0"]); kz = 1 + b_.get("zoom", 0.07) * u
                g = cv2.warpAffine(g, np.float32([[kz, 0, -(kz - 1) * L / 2], [0, kz, -(kz - 1) * A / 2]]), (L, A), flags=cv2.INTER_LINEAR)
                al = max(0.0, min(1.0, (t - b_["t0"]) / b_.get("entra", 0.6), (b_["t1"] - t) / b_.get("sai", 0.6)))
                al = al * al * (3 - 2 * al)
                o = (o.astype(np.float32) * (1 - al) + g.astype(np.float32) * al).astype(np.uint8)
        wr.stdin.write(o.tobytes()); n += 1
    for b_ in brs:
        if b_["_rd"] is not None: b_["_rd"].kill()
    wr.stdin.close(); wr.wait(); rd.wait()
    if wr.returncode: sys.exit("erro ao gravar a base")
    # máscara da pessoa (só nos trechos do gigante atrás)
    precisa = [(g["palavras"][0][1] - 0.1, g["fim"] + 0.1) for g in r.get("gigante", []) if g.get("atras", True)]
    mk = saida / "mascara.mp4"
    if not precisa:
        return out, None
    import mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    from scipy.ndimage import gaussian_filter
    seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
        base_options=BaseOptions(model_asset_path=MODELO_SEG), output_confidence_masks=True))
    rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", out, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    wm = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{L}x{A}", "-r", "30", "-i", "-",
                           "-c:v", "libx264", "-crf", "12", "-preset", "medium", "-pix_fmt", "yuv420p", mk], stdin=subprocess.PIPE)
    k, ant, vazio = 0, None, np.zeros((A, L), np.uint8)
    while True:
        b = rd.stdout.read(L * A * 3)
        if len(b) < L * A * 3: break
        t = k / 30; m8 = vazio
        if any(a <= t <= b_ for a, b_ in precisa):
            fr = np.frombuffer(b, np.uint8).reshape(A, L, 3)
            res = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(fr[::4, ::4])))
            m = sum(np.squeeze(res.confidence_masks[c].numpy_view()) for c in (1, 2, 3, 4)).astype(np.float32)
            m = gaussian_filter(m, 1.0)
            if ant is not None: m = 0.6 * m + 0.4 * ant
            ant = m
            m = np.clip((m - 0.35) / 0.3, 0, 1)
            m8 = (np.kron(m, np.ones((4, 4), np.float32))[:A, :L] * 255).astype(np.uint8)
        else:
            ant = None
        wm.stdin.write(m8.tobytes()); k += 1
    wm.stdin.close(); wm.wait(); rd.wait()
    return out, mk


# ------------------------------------------------------------------ projeto HyperFrames
def mede_bodoni(txt):
    from fontTools.ttLib import TTFont
    f = TTFont(str(FONTES / "BodoniModa-900.ttf")); cm = f.getBestCmap(); hm = f["hmtx"].metrics; upm = f["head"].unitsPerEm
    return sum(hm[cm[ord(c)]][0] for c in txt if ord(c) in cm) / upm


_FT = {}
def larg(arq, txt, px, ls=0.0):
    """largura do texto em px, pela fonte de verdade (não deixa palavra sair da tela)"""
    from fontTools.ttLib import TTFont
    if arq not in _FT:
        f = TTFont(str(FONTES / arq)); _FT[arq] = (f.getBestCmap(), f["hmtx"].metrics, f["head"].unitsPerEm)
    cm, hm, upm = _FT[arq]
    return sum(hm[cm[ord(c)]][0] for c in txt if ord(c) in cm) / upm * px + ls * px * len(txt)


CLS_FONTE = {  # classe: (arquivo, tamanho em em da legenda, espaçamento, margem lateral em em da própria palavra, caixa-alta)
    "s": ("LiberationSans-Bold.ttf", 1.0, -0.04, 0.22, False), "g": ("PlayfairDisplay-700Italic.woff2", SERIF_K, -0.035, 0, False),
    "r": ("PlayfairDisplay-700Italic.woff2", SERIF_K * 0.92, -0.035, 0, False), "m": ("MrsSaintDelafield-Regular.ttf", 2.9, 0, 0.3, False),
    "c": ("Archivo-Condensado-720.ttf", 2.25, -0.01, 0.12, True), "o": ("Archivo-800.ttf", 1.9, -0.03, 0.12, True),
    "i": ("InstrumentSerif-Italic.ttf", 2.3, -0.02, 0.12, False), "ia": ("InstrumentSerif-Italic.ttf", 2.3, -0.02, 0.12, False),
    "v": ("BodoniModa-700Italic.ttf", 2.2, -0.03, 0.12, False)}
MARGEM = 60


def encaixa_bloco(b, cx):
    """mede cada linha do bloco; se passar da tela, empurra para dentro e, se ainda não couber, diminui"""
    esq, dir_ = 1e9, -1e9
    for l in b["linhas"]:
        w = 0
        for p in l["p"]:
            arq, k, ls, mg, up = CLS_FONTE.get(p[2] if len(p) > 2 else "s", CLS_FONTE["s"])
            txt = limpa(p[0]) if (len(p) < 3 or p[2] != "m") else p[0].strip(".,!")
            px = SANS * k
            w += larg(arq, txt.upper() if up else txt, px, ls) + mg * px
        c = cx * L + float(l.get("x", 0)) * SANS
        esq, dir_ = min(esq, c - w / 2), max(dir_, c + w / 2)
    k = min(1.0, (L - 2 * MARGEM) / max(dir_ - esq, 1))
    e2, d2 = cx * L + (esq - cx * L) * k, cx * L + (dir_ - cx * L) * k
    dx = MARGEM - e2 if e2 < MARGEM else ((L - MARGEM) - d2 if d2 > L - MARGEM else 0)
    return dx, k


def gerar_html(r, P, proj, base):
    D = float(r["dur"]); ass = r.get("assinatura"); DF = float(ass.get("dur", 2.5)) if ass else 0.0
    TOT = D + DF
    (proj / "assets" / "fonts").mkdir(parents=True)
    shutil.copy(base, proj / "assets" / "base.mp4")
    fontes = {"hb": "LiberationSans-Bold.ttf", "pf": "PlayfairDisplay-700Italic.woff2", "as": "MrsSaintDelafield-Regular.ttf",
              "bod": "BodoniModa-900.ttf", "cond": "Archivo-Condensado-720.ttf", "arc": "Archivo-800.ttf",
              "ins": "InstrumentSerif-Italic.ttf", "bdi": "BodoniModa-700Italic.ttf"}
    for k, v in fontes.items(): shutil.copy(FONTES / v, proj / "assets" / "fonts" / f"{k}{Path(v).suffix}")
    with tempfile.TemporaryDirectory() as d:
        rodar(["npm", "pack", "gsap@3.14.2", "--silent"], cwd=d)
        rodar(["tar", "-xzf", next(Path(d).glob("gsap-*.tgz")), "-C", d])
        shutil.copy(Path(d) / "package" / "dist" / "gsap.min.js", proj / "assets" / "gsap.min.js")
    rnd = random.Random(7)
    html, js, ev = [], [], []
    sobe = lambda sel, t, dy=42, bl=12, d=0.32: js.append(
        f'tl.fromTo("{sel}",{{opacity:0,y:{dy},filter:"blur({bl}px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:{d},ease:"power3.out"}},{t:.3f});')
    em_pb = lambda t: any(a <= t <= b for a, b in r.get("pb", []))

    # ---- blocos (CINEMA)
    for bi, b in enumerate(r.get("blocos", [])):
        ws_ = [p for l in b["linhas"] for p in l["p"]]; t0 = min(p[1] for p in ws_)
        cx = {"esq": 0.30, "dir": 0.70}.get(b.get("lado"), b.get("cx", 0.5)); ls = ""
        cor_s = AMBAR if em_pb(t0) else "#fff"
        for li, l in enumerate(b["linhas"]):
            grande = any(len(p) > 2 and p[2] in GRANDES for p in l["p"]); ws = ""
            for wi, p in enumerate(l["p"]):
                w, t = limpa(p[0]), max(p[1], t0); cls = p[2] if len(p) > 2 else "s"; wid = f"b{bi}_{li}_{wi}"
                if cls == "s":
                    dy = rnd.uniform(-0.07, 0.09) if wi else 0
                    ws += f'<span id="{wid}" class="ws" style="top:{dy:.2f}em;color:{cor_s};-webkit-text-stroke-color:{cor_s}">{esc(w)}</span>'
                    sobe(f"#{wid}", t)
                elif cls == "g":
                    ws += f'<span id="{wid}" class="wg">{esc(w)}</span>'
                    js.append(f'tl.fromTo("#{wid}",{{opacity:0,y:70,scale:1.04,filter:"blur(24px)"}},{{opacity:0.93,y:0,scale:1,filter:"blur(3.5px)",duration:0.5,ease:"power3.out"}},{t:.3f});')
                elif cls == "m":   # manuscrita escrita da esquerda para a direita
                    ws += f'<span id="{wid}" class="wm">{esc(p[0].strip(".,!"))}</span>'
                    js.append(f'tl.fromTo("#{wid}",{{opacity:1,clipPath:"inset(-30% 100% -30% -10%)"}},{{clipPath:"inset(-30% -10% -30% -10%)",duration:0.55,ease:"power1.inOut"}},{t:.3f});')
                elif cls == "c":   # condensada caixa-alta: estica de baixo
                    ws += f'<span id="{wid}" class="wc">{esc(w.upper())}</span>'
                    js.append(f'tl.fromTo("#{wid}",{{opacity:0,scaleY:1.9,y:40,filter:"blur(10px)"}},{{opacity:1,scaleY:1,y:0,filter:"blur(0px)",duration:0.22,ease:"power3.out"}},{t:.3f});')
                elif cls == "o":   # contorno vazado
                    ws += f'<span id="{wid}" class="wo">{esc(w.upper())}</span>'
                    js.append(f'tl.fromTo("#{wid}",{{opacity:0,scale:1.35,filter:"blur(8px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.25,ease:"power3.out"}},{t:.3f});')
                elif cls in ("i", "ia"):   # serifa itálica fina e nítida (branca ou âmbar)
                    ws += f'<span id="{wid}" class="wi" style="color:{AMBAR if cls == "ia" else "#fff"}">{esc(w)}</span>'
                    sobe(f"#{wid}", t, 50, 14, 0.36)
                elif cls == "v":   # Bodoni itálica vermelha, nítida
                    ws += f'<span id="{wid}" class="wv">{esc(w)}</span>'
                    js.append(f'tl.fromTo("#{wid}",{{opacity:0,y:50,scale:1.12,filter:"blur(14px)"}},{{opacity:1,y:0,scale:1,filter:"blur(0px)",duration:0.3,ease:"power3.out"}},{t:.3f});')
                else:
                    ws += f'<span class="wr"><span id="{wid}v" class="wrv">{esc(w)}</span><span id="{wid}b" class="wrb">{esc(w)}</span></span>'
                    js.append(f'tl.fromTo("#{wid}v",{{opacity:0,y:60,filter:"blur(22px)"}},{{opacity:0.95,y:0,filter:"blur(3.5px)",duration:0.45,ease:"power3.out"}},{t:.3f});')
                    sobe(f"#{wid}b", t + 0.04, 30, 10, 0.3)
            if l["p"]: ev.append(("clique", max(float(l["p"][0][1]), t0) + 0.02))
            ls += f'<div class="ln{" lg" if grande else ""}" style="transform:translateX({float(l.get("x", 0)):.2f}em)">{ws}</div>'
        dx, kk = encaixa_bloco(b, cx)
        if dx or kk < 1: print(f"  bloco {bi}: ajustado para caber (desloca {dx:.0f}px, escala {kk:.2f})")
        html.append(f'<div id="bl{bi}" class="clip bloco" data-start="{t0 - 0.02:.3f}" data-duration="{b["fim"] - t0 + 0.14:.3f}" '
                    f'data-track-index="{10 + bi % 4}" style="top:{int(A * float(b.get("y", 0.47)))}px;left:{int(L * cx)}px;'
                    f'transform:translateX({dx:.1f}px) scale({kk:.3f});transform-origin:0 0">{ls}</div>')
        js.append(f'tl.to("#bl{bi}",{{opacity:0,filter:"blur(6px)",duration:0.12,ease:"power1.in"}},{b["fim"]:.3f});')

    # ---- digitada (DINÂMICO): CAIXA-ALTA grande letra a letra (1 a cada 0,13 s) + palavrinhas em volta
    for i, d in enumerate(r.get("digita", [])):
        txt = d["texto"]; t0 = min([d["t"]] + [s[1] for s in d.get("sat", [])])
        fs = min(int(SANS * 2.6), int(0.84 * L / (len(txt) * 0.74)))
        letras = "".join(f'<span id="d{i}l{j}" class="lt">{esc(c)}</span>' for j, c in enumerate(txt))
        pos = {"ne2": "left:4%;top:-1.62em", "nea": "left:4%;top:-0.92em", "ne": "left:4%;top:-0.62em", "nd": "right:2%;top:-0.62em", "se": "left:6%;bottom:-0.70em", "sd": "right:4%;bottom:-0.70em"}
        sats = ""
        for j, (w, t, onde) in enumerate(d.get("sat", [])):
            sats += f'<span id="d{i}s{j}" class="sat" style="{pos[onde]}">{esc(limpa(w))}</span>'
            sobe(f"#d{i}s{j}", t, 20, 6, 0.22); ev.append(("clique", t + 0.02))
        html.append(f'<div class="clip dig" data-start="{t0 - 0.02:.3f}" data-duration="{d["fim"] - t0 + 0.14:.3f}" data-track-index="20" '
                    f'style="top:{int(A * float(d.get("y", 0.45)))}px"><div id="dg{i}" class="digw" style="font-size:{fs}px">{letras}{sats}</div></div>')
        dt = float(d.get("passo", 0.13))
        for j in range(len(txt)):
            js.append(f'tl.fromTo("#d{i}l{j}",{{opacity:0}},{{opacity:1,duration:0.066}},{d["t"] + j * dt:.3f});')
            if txt[j] != " ": ev.append(("tecla", d["t"] + j * dt))
        js.append(f'tl.to("#dg{i}",{{opacity:0,filter:"blur(6px)",duration:0.12}},{d["fim"]:.3f});')

    # ---- brilho (DINÂMICO): palavra âmbar com glow, entra esticada e borrada na vertical; glitch
    for i, b in enumerate(r.get("brilho", [])):
        t0 = b["pre"][1] if b.get("pre") else b["t"]; pre = ""
        if b.get("pre"):
            pre = f'<div id="br{i}p" class="brp">{esc(limpa(b["pre"][0]))}</div>'; sobe(f"#br{i}p", b["pre"][1]); ev.append(("clique", b["pre"][1] + 0.02))
        html.append(f'<div class="clip bri" data-start="{t0 - 0.02:.3f}" data-duration="{b["fim"] - t0 + 0.14:.3f}" data-track-index="21" '
                    f'style="top:{int(A * float(b.get("y", 0.44)))}px">{pre}<div id="br{i}" class="brw" style="font-size:{int(min(b.get('tam', SANS * 2.4), (L - 2 * MARGEM) / larg('LiberationSans-Bold.ttf', b['w'], 1, -0.03)))}px">{esc(b["w"])}</div></div>')
        js.append(f'tl.fromTo("#br{i}",{{opacity:0,scaleY:2.2,y:60,filter:"blur(8px)"}},{{opacity:1,scaleY:1,y:0,filter:"blur(0px)",duration:0.18,ease:"power2.out"}},{b["t"] - 0.03:.3f});')
        js.append(f'tl.to("#br{i}",{{opacity:0,filter:"blur(8px)",duration:0.12}},{b["fim"]:.3f});')
        if b.get("pre"): js.append(f'tl.to("#br{i}p",{{opacity:0,duration:0.12}},{b["fim"]:.3f});')
        ev.append(("glitch", b["t"] - 0.03))

    # ---- gigante (BRASA): Didone vermelha espremida, uma palavra por vez, atrás da pessoa
    for i, g in enumerate(r.get("gigante", [])):
        ws = g["palavras"]; fs = float(g.get("tam", 760)); y = float(g.get("y", 0.42))
        for wi, (w, t) in enumerate(ws):
            fim = ws[wi + 1][1] - 0.02 if wi + 1 < len(ws) else g["fim"]
            kx = min(float(g.get("aperto", 0.40)), 0.86 * L / (mede_bodoni(w.upper()) * fs))
            html.append(f'<div class="clip gig" data-start="{t - 0.02:.3f}" data-duration="{fim - t + 0.02:.3f}" data-track-index="{40 + i}" '
                        f'style="top:{int(A * y)}px;font-size:{fs:.0f}px;z-index:{11 if g.get("atras", True) else 23};color:{g.get("cor", VERM)}">'
                        f'<span style="transform:translate(-50%,-50%) scaleX({kx:.3f})">{esc(w.upper())}</span></div>')
            ev.append(("impacto" if wi == 0 else "pouso", t))

    # ---- citação (DINÂMICO) em âmbar (REVELAÇÃO): à esquerda, cada linha entra da esquerda com desfoque; clique por linha
    for i, c in enumerate(r.get("citacao", [])):
        t0 = c["linhas"][0][1]; ls = ""
        for li, (txt, t) in enumerate(c["linhas"]):
            ls += f'<div id="ct{i}_{li}" class="cl">{esc(limpa(txt, aspas=True))}</div>'
            js.append(f'tl.fromTo("#ct{i}_{li}",{{opacity:0,x:-90,filter:"blur(10px)"}},{{opacity:1,x:0,filter:"blur(0px)",duration:0.22,ease:"power3.out"}},{max(t0, t - 0.02):.3f});')
            ev.append(("clique", t))
        fsc = min(SANS * 1.55, min((L * 0.92 - MARGEM) / max(larg("LiberationSans-Bold.ttf", limpa(x, aspas=True), 1, -0.045), 1) for x, _ in c["linhas"]))
        html.append(f'<div id="ct{i}" class="clip cit" data-start="{t0 - 0.03:.3f}" data-duration="{c["fim"] - t0 + 0.14:.3f}" data-track-index="22" '
                    f'style="top:{int(A * float(c.get("y", 0.40)))}px;font-size:{fsc:.0f}px">{ls}</div>')
        js.append(f'tl.to("#ct{i}",{{opacity:0,filter:"blur(6px)",duration:0.12}},{c["fim"]:.3f});')

    # ---- cartão preto (BRASA): palavras sobem de baixo enormes e desfocadas; tom agudo para seco na entrada
    for i, c in enumerate(r.get("cartoes", [])):
        t0, t1 = c["t0"], c["t1"]; ls = ""; fs = float(c.get("tam", 150))
        for li, l in enumerate(c["linhas"]):
            ws = ""
            for wi, p in enumerate(l["p"]):
                w, t, m = limpa(p[0]), p[1], p[2]; serif = len(p) > 3 and p[3] == "s"; wid = f"k{i}_{li}_{wi}"
                st = (f"font-family:pf;color:{VERM};letter-spacing:-0.03em;font-size:{fs * m * 1.1:.0f}px" if serif
                      else f"font-family:hb;color:#fff;letter-spacing:-0.045em;-webkit-text-stroke:2px #fff;font-size:{fs * m:.0f}px")
                ws += f'<span id="{wid}" class="kw" style="{st}">{esc(w)}</span>'
                js.append(f'tl.fromTo("#{wid}",{{opacity:0,y:160,scale:1.5,filter:"blur(18px)"}},{{opacity:1,y:0,scale:1,filter:"blur(0px)",duration:0.22,ease:"power3.out"}},{max(t0, t - 0.03):.3f});')
                ev.append(("impacto_leve" if m >= 1.3 else "clique", max(t0, t - 0.03) + 0.1))
            ls += f'<div class="kl" style="padding-left:{float(l.get("x", 0)) * fs:.0f}px">{ws}</div>'
        html.append(f'<div class="clip cartao" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" data-track-index="60"><div class="kb">{ls}</div></div>')
        ev.append(("tom", t0))

    # ---- flash branco (CINEMA)
    def flash(i, t, fim=False):
        html.append(f'<div id="fx{i}" class="fx"><div class="arco"></div><div class="branco"></div><div class="mancha"></div></div>')
        js.extend([f'tl.set("#fx{i}",{{opacity:1}},{t - 0.13:.3f});',
                   f'tl.fromTo("#fx{i} .arco",{{xPercent:-120,opacity:1}},{{xPercent:10,duration:0.09,ease:"power1.in"}},{t - 0.13:.3f});',
                   f'tl.fromTo("#fx{i} .branco",{{opacity:0}},{{opacity:1,duration:0.04}},{t - 0.05:.3f});',
                   f'tl.set("#fx{i} .arco",{{opacity:0}},{t:.3f});',
                   f'tl.to("#fx{i} .branco",{{opacity:0,duration:0.06}},{t + 0.08:.3f});',
                   f'tl.fromTo("#fx{i} .mancha",{{opacity:1,yPercent:0,scale:1.2}},{{opacity:0,yPercent:-35,scale:1,duration:0.18,ease:"power2.in"}},{t + 0.08:.3f});',
                   f'tl.set("#fx{i}",{{opacity:0}},{t + 0.3:.3f});'])
        ev.append(("flash_fim" if fim else "flash", t))
    for i, t in enumerate(r.get("flash", [])): flash(i, t)

    # ---- queima de filme quente (CINEMA)
    for i, t in enumerate(r.get("queima", [])):
        html.append(f'<div id="qm{i}" class="qm"><div class="q1"></div><div class="q2"></div><div class="q3"></div></div>')
        js.extend([f'tl.set("#qm{i}",{{opacity:1}},{t - 0.1:.3f});',
                   f'tl.fromTo("#qm{i} .q1",{{opacity:0,xPercent:-30}},{{opacity:0.9,xPercent:0,duration:0.06}},{t - 0.1:.3f});',
                   f'tl.fromTo("#qm{i} .q2",{{opacity:0}},{{opacity:0.92,duration:0.05}},{t - 0.04:.3f});',
                   f'tl.to("#qm{i} .q1",{{opacity:0,duration:0.05}},{t + 0.02:.3f});',
                   f'tl.to("#qm{i} .q2",{{opacity:0.55,duration:0.06}},{t + 0.08:.3f});',
                   f'tl.fromTo("#qm{i} .q3",{{opacity:0}},{{opacity:0.85,duration:0.05}},{t + 0.1:.3f});',
                   f'tl.to("#qm{i} .q2",{{opacity:0,duration:0.08}},{t + 0.16:.3f});',
                   f'tl.to("#qm{i} .q3",{{opacity:0,xPercent:25,duration:0.12}},{t + 0.2:.3f});',
                   f'tl.set("#qm{i}",{{opacity:0}},{t + 0.34:.3f});'])
        ev.append(("queima", t))

    # ---- clarão laranja (REVELAÇÃO): laranja sobe de baixo, lavagem amarela (corte aqui), risco vermelho, laranja some
    for i, t in enumerate(r.get("clarao", [])):
        html.append(f'<div id="cl{i}" class="clr"><div class="c1"></div><div class="c2"></div>'
                    f'<svg class="c3" viewBox="0 0 100 100" preserveAspectRatio="none"><path d="M-10,85 Q45,20 110,40" stroke="#ff2a10" stroke-width="9" fill="none"/></svg></div>')
        js.extend([f'tl.set("#cl{i}",{{opacity:1}},{t - 0.16:.3f});',
                   f'tl.fromTo("#cl{i} .c1",{{opacity:0,yPercent:60}},{{opacity:0.95,yPercent:0,duration:0.1,ease:"power2.out"}},{t - 0.16:.3f});',
                   f'tl.fromTo("#cl{i} .c2",{{opacity:0}},{{opacity:0.9,duration:0.05}},{t - 0.06:.3f});',
                   f'tl.to("#cl{i} .c2",{{opacity:0,duration:0.1}},{t + 0.06:.3f});',
                   f'tl.fromTo("#cl{i} .c3",{{opacity:0}},{{opacity:0.9,duration:0.02}},{t + 0.06:.3f});',
                   f'tl.to("#cl{i} .c3",{{opacity:0,duration:0.03}},{t + 0.15:.3f});',
                   f'tl.to("#cl{i} .c1",{{opacity:0,yPercent:40,duration:0.25}},{t + 0.08:.3f});',
                   f'tl.set("#cl{i}",{{opacity:0}},{t + 0.4:.3f});'])
        ev.append(("swoosh", t))

    # ---- @ do pregador e da Pregue, pequenos, durante o vídeo todo (some atrás do cartão e dos flashes)
    if r.get("arrobas_tela"):
        at = r["arrobas_tela"]
        html.append(f'<div class="clip arrt" data-start="0" data-duration="{D:.3f}" data-track-index="5" style="top:{int(A * float(at.get("y", 0.775)))}px">'
                    + '<span class="arrsep"> · </span>'.join(f'<span>{esc(x)}</span>' for x in at["textos"]) + '</div>')

    # ---- fecho (CINEMA)
    if ass:
        flash(99, D, fim=True)
        html.append(f'<div id="fecho" class="clip" data-start="{D:.3f}" data-duration="{DF:.3f}" data-track-index="30">'
                    f'<div id="lente"></div><div id="assin">'
                    + (''.join(f'<span class="arr">{esc(x)}</span>' for x in ass["arrobas"]) if ass.get("arrobas") else f'<span>{esc(ass["texto"])}</span>')
                    + '</div></div>')
        js.extend([f'tl.fromTo("#lente",{{opacity:1,yPercent:0}},{{opacity:0,yPercent:30,duration:0.35,ease:"power2.in"}},{D + 0.06:.3f});',
                   f'tl.fromTo("#assin span",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:{0.7 if ass.get("arrobas") else 1.3},ease:"power1.inOut",stagger:0.35}},{D + 0.4:.3f});'])

    css = f"""
      @font-face {{ font-family:'hb'; src:url('assets/fonts/hb.ttf'); }}
      @font-face {{ font-family:'pf'; src:url('assets/fonts/pf.woff2') format('woff2'); }}
      @font-face {{ font-family:'as'; src:url('assets/fonts/as.ttf'); }}
      @font-face {{ font-family:'bod'; src:url('assets/fonts/bod.ttf'); }}
      @font-face {{ font-family:'cond'; src:url('assets/fonts/cond.ttf'); }}
      @font-face {{ font-family:'arc'; src:url('assets/fonts/arc.ttf'); }}
      @font-face {{ font-family:'ins'; src:url('assets/fonts/ins.ttf'); }}
      @font-face {{ font-family:'bdi'; src:url('assets/fonts/bdi.ttf'); }}
      .wm {{ display:inline-block; font-family:'as'; font-size:2.9em; line-height:0.6; color:#fff; letter-spacing:0; padding:0 0.15em;
             rotate:-6deg; text-shadow:0 3px 16px rgba(0,0,0,.35); }}
      .wc {{ display:inline-block; font-family:'cond'; font-size:2.25em; line-height:0.82; letter-spacing:-0.01em; color:#fff;
             transform-origin:50% 100%; text-shadow:0 4px 18px rgba(0,0,0,.35); margin:0 0.06em; }}
      .wo {{ display:inline-block; font-family:'arc'; font-size:1.9em; line-height:0.86; letter-spacing:-0.03em; color:transparent;
             -webkit-text-stroke:3px #fff; margin:0 0.06em; }}
      .wi {{ display:inline-block; font-family:'ins'; font-size:2.3em; line-height:0.8; letter-spacing:-0.02em; margin:0 0.06em;
             text-shadow:0 3px 16px rgba(0,0,0,.35); }}
      .wv {{ display:inline-block; font-family:'bdi'; font-size:2.2em; line-height:0.8; letter-spacing:-0.03em; color:{VERM}; margin:0 0.06em; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:{L}px; height:{A}px; overflow:hidden; background:#000; }}
      #root {{ position:relative; width:{L}px; height:{A}px; overflow:hidden; background:#000; }}
      #base {{ position:absolute; inset:0; width:{L}px; height:{A}px; object-fit:cover; z-index:0; }}
      .bloco {{ position:absolute; width:0; height:0; z-index:20; }}
      .ln {{ position:relative; white-space:nowrap; width:max-content; text-align:center; translate:-50% 0;
             font-family:'hb'; font-size:{SANS}px; line-height:0.98; letter-spacing:-0.04em; color:#fff; }}
      .ln.lg {{ line-height:0.74; margin:-0.02em 0 0.02em; }}
      .ws, .wrb {{ -webkit-text-stroke:1.7px #fff; }}
      .ws {{ position:relative; display:inline-block; margin:0 0.11em; text-shadow:0 2px 10px rgba(0,0,0,.35); }}
      .wg {{ display:inline-block; font-family:'pf'; font-size:{SERIF_K:.2f}em; letter-spacing:-0.035em; color:#fff; text-shadow:0 3px 18px rgba(0,0,0,.25); }}
      .wr {{ position:relative; display:inline-block; }}
      .wrv {{ display:inline-block; font-family:'pf'; font-size:{SERIF_K * 0.92:.2f}em; letter-spacing:-0.035em; color:{VERM}; }}
      .wrb {{ position:absolute; left:50%; top:50%; translate:-50% -50%; white-space:nowrap; text-shadow:0 2px 10px rgba(0,0,0,.4); }}
      .dig {{ position:absolute; left:0; right:0; height:0; text-align:center; z-index:21; }}
      .digw {{ position:relative; display:inline-block; translate:0 -50%; font-family:'hb'; line-height:1; letter-spacing:-0.045em; color:#fff;
               -webkit-text-stroke:3px #fff; text-shadow:0 4px 18px rgba(0,0,0,.35); }}
      .lt {{ opacity:0; }}
      .sat {{ position:absolute; font-size:{SANS}px; letter-spacing:-0.04em; -webkit-text-stroke:1.7px #fff; white-space:nowrap; }}
      .bri {{ position:absolute; left:0; right:0; height:0; text-align:center; z-index:21; font-family:'hb'; }}
      .brp {{ font-size:{SANS}px; letter-spacing:-0.04em; color:#fff; -webkit-text-stroke:1.7px #fff; translate:0 -110%; text-shadow:0 2px 10px rgba(0,0,0,.35); }}
      .brw {{ display:inline-block; translate:0 -55%; font-size:{int(SANS * 2.4)}px; letter-spacing:-0.03em; color:{AMBAR}; -webkit-text-stroke:3px {AMBAR};
              text-shadow:0 2px 6px rgba(0,0,0,.6), 0 0 12px {AMBAR}, 0 0 30px {AMBAR}, 0 0 64px {AMBAR}; }}
      .gig {{ position:absolute; left:0; right:0; height:0; font-family:'bod'; line-height:0.8; white-space:nowrap; }}
      .gig span {{ position:absolute; left:50%; top:0; display:block; transform-origin:50% 50%; }}
      .cit {{ position:absolute; left:{int(L * 0.08)}px; z-index:22; font-family:'hb'; font-size:{int(SANS * 1.55)}px; line-height:0.92; letter-spacing:-0.045em;
              color:{AMBAR}; -webkit-text-stroke:2px {AMBAR}; text-shadow:0 3px 14px rgba(0,0,0,.4); white-space:nowrap; }}
      .cartao {{ position:absolute; inset:0; z-index:45; background:#000; display:flex; align-items:center; justify-content:center; }}
      .kb {{ text-align:left; line-height:0.9; }}
      .kl {{ white-space:nowrap; }}
      .kw {{ display:inline-block; margin-right:0.14em; }}
      .fx, .qm, .clr {{ position:absolute; inset:0; z-index:60; opacity:0; pointer-events:none; overflow:hidden; }}
      .arco {{ position:absolute; top:-10%; bottom:-10%; left:0; width:85%; filter:blur(18px);
               background:linear-gradient(90deg, rgba(40,90,255,0) 0%, rgba(40,90,255,.85) 18%, rgba(255,255,255,.95) 40%, #fff 60%, rgba(255,170,60,.9) 82%, rgba(255,120,40,0) 100%); }}
      .branco {{ position:absolute; inset:0; background:#fbfaf6; }}
      .mancha {{ position:absolute; left:-20%; right:-20%; top:-25%; height:75%; border-radius:50%; filter:blur(30px);
                 background:radial-gradient(closest-side, #fff 0%, rgba(255,255,255,.95) 55%, rgba(255,255,255,0) 100%); }}
      .qm > div {{ position:absolute; inset:-10%; mix-blend-mode:screen; opacity:0; }}
      .q1 {{ background:radial-gradient(70% 90% at 10% 55%, #ffd2b0 0%, #ff6a6a 40%, rgba(230,40,60,.7) 70%, rgba(0,0,0,0) 100%); }}
      .q2 {{ background:radial-gradient(90% 80% at 45% 45%, #fff6dc 0%, #ffe6a8 55%, #ffb27a 85%, rgba(255,120,80,.6) 100%); }}
      .q3 {{ background:radial-gradient(70% 90% at 90% 50%, #ffcf9a 0%, #ff7a4a 40%, rgba(220,40,40,.75) 70%, rgba(0,0,0,0) 100%); }}
      .clr > * {{ position:absolute; inset:0; opacity:0; }}
      .c1 {{ mix-blend-mode:screen; background:linear-gradient(to top, #ff6a10 0%, rgba(255,120,30,.85) 40%, rgba(255,150,60,0) 85%); }}
      .c2 {{ background:#fff3c8; }}
      .c3 {{ width:100%; height:100%; filter:blur(6px); mix-blend-mode:screen; }}
      #fecho {{ position:absolute; inset:0; z-index:55; background:#000; }}
      #lente {{ position:absolute; left:-30%; width:120%; top:28%; height:70%; border-radius:50%; filter:blur(24px);
                background:radial-gradient(closest-side, #fff 0%, #eef2ff 45%, rgba(190,170,140,.8) 80%, rgba(0,0,0,0) 100%); }}
      #assin {{ position:absolute; left:0; right:0; top:{int(A * 0.45)}px; text-align:center; }}
      #assin span {{ display:inline-block; font-family:'as'; font-size:160px; color:#fff; padding:0 40px; line-height:1.4; }}
      .arrt {{ position:absolute; left:0; right:0; text-align:center; z-index:44; font-family:'hb'; font-size:34px; letter-spacing:-0.01em;
               color:rgba(255,255,255,.92); text-shadow:0 1px 6px rgba(0,0,0,.6), 0 0 2px rgba(0,0,0,.5); white-space:nowrap; }}
      .arrsep {{ opacity:.7; }}
      #assin span.arr {{ display:block; width:max-content; margin:0 auto; font-family:'hb'; font-size:64px; letter-spacing:-0.03em; line-height:1.5; padding:0 10px; }}
"""
    idx = f"""<!doctype html>
<html lang="pt-BR" data-resolution="portrait">
  <head><meta charset="UTF-8" /><meta name="viewport" content="width={L}, height={A}" />
    <script src="assets/gsap.min.js"></script><style>{css}</style></head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOT:.3f}" data-width="{L}" data-height="{A}">
      <video id="base" class="clip" src="assets/base.mp4" data-start="0" data-duration="{D:.3f}" data-track-index="0" muted playsinline></video>
      {chr(10).join(html)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join('      ' + j for j in js)}
      tl.set({{}}, {{}}, {TOT:.3f});
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
    if r.get("sombra"):  # fundo claro: sombra mais firme atrás do texto
        idx = idx.replace("text-shadow:", "text-shadow:0 0 4px rgba(0,0,0,.5), 0 2px 26px rgba(0,0,0,%s), " % r["sombra"])
    (proj / "index.html").write_text(idx, encoding="utf-8")
    (proj / "hyperframes.json").write_text(json.dumps({"paths": {"assets": "assets"}, "media": {"autoProxy": True}}, indent=2))
    (proj / "meta.json").write_text(json.dumps({"id": "premium", "name": "premium"}))
    return ev, TOT


# ------------------------------------------------------------------ som
def mixar(r, P, saida, eventos, TOT):
    import soundfile as sf, pyloudnorm as pyln
    from scipy.ndimage import minimum_filter1d, uniform_filter1d
    from gerar_brasa import som_impacto, som_tom
    from gerar_revelacao import swoosh
    D = float(r["dur"]); N = int(TOT * SR)
    rodar(["ffmpeg", "-v", "error", "-y", "-i", P(r["voz"]), "-t", f"{D:.3f}", "-af",
           "highpass=f=80,acompressor=threshold=-26dB:ratio=3:attack=4:release=90,loudnorm=I=-12.5:TP=-1.5:LRA=7",
           "-ar", str(SR), "-ac", "2", saida / "voz48.wav"])
    voz, _ = sf.read(str(saida / "voz48.wav"), always_2d=True)
    met = pyln.Meter(SR)
    voz = voz * 10 ** ((-12.5 - met.integrated_loudness(voz)) / 20)
    mix = np.zeros((N, 2)); mix[:min(N, len(voz))] += voz[:N]
    if r.get("musica"):
        rodar(["ffmpeg", "-v", "error", "-y", "-stream_loop", "-1", "-i", P(r["musica"]), "-t", f"{TOT:.3f}", "-ar", str(SR), "-ac", "2", saida / "mus.wav"])
        m, _ = sf.read(str(saida / "mus.wav"), always_2d=True); m = m[:N]
        m = m * 10 ** ((-12.5 - float(r.get("musica_abaixo_db", 7)) - met.integrated_loudness(m[:int(D * SR)])) / 20)
        fi = int(1.0 * SR); m[:fi] *= np.linspace(0, 1, fi)[:, None]
        fo = int(1.5 * SR); m[-fo:] *= np.linspace(1, 0, fo)[:, None]
        mix[:len(m)] += m
    ler = lambda p: sf.read(str(p), always_2d=True)[0]
    tom = som_tom()
    sons = {  # nome: (som, pico em s, nível dB)
        "clique": (ler(KIT / "estilo-cinema" / "kit" / "clique.wav"), 0.002, -5.6),
        "flash": (ler(KIT / "estilo-cinema" / "kit" / "flash.wav"), 0.269, -14),
        "flash_fim": (ler(KIT / "estilo-cinema" / "kit" / "flash_fim.wav"), 0.228, -14),
        "queima": (ler(KIT / "sfx" / "whoosh" / "whoosh-1.wav"), 0.165, -22),
        "tecla": (ler(KIT / "sfx" / "tecla" / "tecla-1.wav"), 0.0, -24),
        "glitch": (ler(KIT / "estilo-dinamico" / "kit" / "glitch.wav"), 0.0, -12),
        "impacto": (som_impacto(), 0.0, -9), "impacto_leve": (som_impacto(), 0.0, -14), "pouso": (som_impacto(), 0.0, -17),
        "tom": (tom, 0.6, -20),
        "swoosh": (*swoosh(SR), -8),
    }
    for tipo, t in eventos:
        if tipo in r.get("sem_sons", []): continue   # ex.: ["clique", "tecla"] tira os cliques
        s, pk, db = sons[tipo]; s = s * 10 ** (db / 20)
        i0 = int((t - pk) * SR); a, b = max(0, i0), min(N, i0 + len(s))
        if b > a: mix[a:b] += s[a - i0:b - i0]
    g = np.minimum(1, 0.84 / (np.abs(mix).max(1) + 1e-9))   # folga para o AAC não passar de 0,95
    mix *= uniform_filter1d(minimum_filter1d(g, int(0.01 * SR)), int(0.005 * SR))[:, None]
    sf.write(str(saida / "audio.wav"), mix.astype(np.float32), SR, subtype="PCM_24")
    return saida / "audio.wav"


def montar(r, saida, base, masc, aud):
    """pessoa recortada por cima do texto gigante 'atrás'"""
    atras = [(g["palavras"][0][1] - 0.03, g["fim"]) for g in r.get("gigante", []) if g.get("atras", True)]
    if masc and atras:
        en = "+".join(f"between(t,{a:.3f},{b:.3f})" for a, b in atras)
        fc = f"[2:v]format=gray[mk];[1:v][mk]alphamerge[pe];[0:v][pe]overlay=0:0:enable='{en}',format=yuv420p[v]"
        rodar(["ffmpeg", "-v", "error", "-y", "-i", saida / "render.mp4", "-i", base, "-i", masc, "-i", aud, "-filter_complex", fc,
               "-map", "[v]", "-map", "3:a", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-c:a", "aac", "-b:a", "256k",
               saida / "final.mp4"])
    else:
        rodar(["ffmpeg", "-v", "error", "-y", "-i", saida / "render.mp4", "-i", aud, "-map", "0:v", "-map", "1:a",
               "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", saida / "final.mp4"])


def main(rot, sai):
    r = json.loads(Path(rot).read_text(encoding="utf-8")); bd = Path(rot).parent
    global VERM, AMBAR
    NOMES.update(r.get("nomes", {}))
    if r.get("cores"):   # identidade visual do pregador: troca o vermelho (destaque) e o âmbar
        VERM = r["cores"].get("destaque", VERM); AMBAR = r["cores"].get("ambar", AMBAR)
    P = lambda p: Path(p) if Path(p).is_absolute() else bd / p
    saida = Path(sai); saida.mkdir(parents=True, exist_ok=True)
    proj = saida / "proj"
    if proj.exists(): shutil.rmtree(proj)
    so_som = os.environ.get("REUSAR") == "1" and (saida / "render.mp4").exists()
    print("1/4 base (zoom, cor, desfoque embaixo, P&B, recorte da pessoa)...", flush=True)
    if so_som or (os.environ.get("REUSAR_BASE") == "1" and (saida / "base_estilo.mp4").exists()):
        base, masc = saida / "base_estilo.mp4", (saida / "mascara.mp4" if (saida / "mascara.mp4").exists() else None)
    else:
        base, masc = preparar_base(r, P, saida)
    print("2/4 projeto...", flush=True)
    ev, TOT = gerar_html(r, P, proj, base)
    if not so_som:
        print("3/4 render...", flush=True)
        rodar([HF, "render", proj, "-o", saida / "render.mp4", "--quiet"])
    print("4/4 som e montagem...", flush=True)
    aud = mixar(r, P, saida, ev, TOT)
    montar(r, saida, base, masc, aud)
    print("pronto:", saida / "final.mp4")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

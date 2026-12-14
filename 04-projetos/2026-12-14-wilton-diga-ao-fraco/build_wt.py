import json, subprocess, numpy as np, soundfile as sf
R = '/tmp/work/wt/'; c = R + 'c/'
S = json.load(open(R + 't.json'))
AW = [(w[1], w[2]) for s in S for w in s['w']]
# legenda curada: (palavra, início no vídeo juntado); None = trecho sem legenda (fala incerta)
L = """O 0.00|que 0.40|acontece? 0.68|Os 3.18|homens 3.38|dizem 3.62|que 4.16|o 4.50|inferno 4.82|tem 5.40|se 5.66|levantado 5.84|para 6.68|paralisar 7.18|a 7.98|igreja. 8.12
Mas 9.00|o 9.12|Espírito 9.24|de 9.82|Deus 10.24|está 10.76|convocando 11.56|a 12.62|nossa 12.92|alma 13.36|para 13.90|dizer: 14.56|revestidos 15.66|de 16.52|toda 17.08|a 17.58|armadura 18.14|de 18.72|Deus, 19.16|para 20.26|que 20.56|possamos 20.78|desafiar 21.42|todas 22.40|as 23.18|ciladas 23.58|do 25.52|diabo. 26.14
Mas 30.52|graças 31.18|a 31.84|Deus, 32.16|que 32.88|nos 32.98|dá 33.20|a 33.30|vitória 33.42|por 34.44|intermédio 34.80|de 35.48|nosso 35.86|Senhor 36.20|e 37.16|Salvador 37.38|Jesus 38.00|Cristo. 38.40
Isaías 39.48|escreveu 40.24|no 40.84|capítulo 41.26|40, 41.82|no 42.94|versículo 43.08|29, 43.56|que 44.50|Deus 44.82|dá 45.12|força 45.45|ao 45.84|cansado 46.48|e 47.72|multiplica 47.86|o 48.36|ânimo 48.58|dos 49.18|que 49.64|não 49.84|têm 50.12|nenhum 50.66|vigor. 51.28
Alguém 51.88|pode 52.58|adorar 53.00|esta 53.46|noite? 53.76|Se 54.32|você 54.70|já 55.08|não 55.38|tem 55.62|forças 55.85|e 56.20|você 56.86|está 57.20|fraco, 57.58|hoje 58.26|nós 59.06|vamos 59.32|dizer: 59.58
Diga 62.18|ao 63.22|fraco: 63.88|eu 64.48|sou 65.12|forte! 65.74|Diga 66.80|ao 67.80|fraco: 68.36|eu 68.92|sou 69.40|forte! 70.08
Porque 71.02|eu 71.46|vou 72.16|me 72.58|vestir 72.86|em 73.64|Deus. 74.08|Eu 74.72|vou 75.16|buscar 75.34|a 75.88|armadura 76.46|de 77.06|Deus. 77.52|Eu 78.12|vou 78.52|buscar 78.70|o 79.20|compromisso 79.70|de 80.62|Deus. 81.16
Mas 91.66|eu 92.06|vou 92.34|continuar 92.56|buscando 93.38|em 94.72|Deus! 94.98"""
CW = [(p.rsplit(' ', 1)[0], float(p.rsplit(' ', 1)[1])) for ln in L.splitlines() for p in ln.split('|')]
# trechos: corta pausas > 0,7 s (com base em todas as palavras faladas)
segs = []; s0 = 0.0; prev = AW[0][1]
for a, b in AW[1:]:
    if a - prev > 0.7: segs.append((s0, prev + 0.25)); s0 = a - 0.18
    prev = b
segs.append((s0, min(prev + 0.6, 98.1)))
def mapa(t):
    acc = 0
    for x, y in segs:
        if x <= t < y: return round(t - x + acc, 3)
        acc += y - x
    return None
ws = [[w, mapa(t)] for w, t in CW]
assert all(m is not None for _, m in ws), [w for w in ws if w[1] is None]
json.dump(ws, open(c + 'ws.json', 'w'), ensure_ascii=False)
DUR = sum(y - x for x, y in segs)
print(len(segs), 'trechos', round(DUR, 2), 's; sem legenda:', [(mapa(60.2), mapa(61.5)), (mapa(82.0), mapa(91.0))])
v, sr = sf.read(R + 'dere/audio_(Vocals)_UVR-MDX-NET-Voc_FT_(No Reverb)_UVR-DeEcho-DeReverb.wav', dtype='float32'); v = v.mean(1)
f = int(0.012 * sr); parts = []
for x, y in segs:
    p = v[int(x * sr):int(y * sr)].copy(); r = np.linspace(0, 1, f); p[:f] *= r; p[-f:] *= r[::-1]; parts.append(p)
sf.write(c + 'voz_raw.wav', np.concatenate(parts), sr)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c + 'voz_raw.wav', '-af', 'highpass=f=80,afftdn=nf=-25', '-ar', '48000', c + 'voz.wav'], check=True)
fc = ''.join(f'[0:v]trim={x:.3f}:{y:.3f},setpts=PTS-STARTPTS,fps=30,scale=1080:1920:flags=lanczos,setsar=1[v{n}];' for n, (x, y) in enumerate(segs))
fc += ''.join(f'[v{n}]' for n in range(len(segs))) + f'concat=n={len(segs)}:v=1:a=0[out]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', R + 'src.mkv', '-filter_complex', fc, '-map', '[out]', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', c + 'base.mp4'], check=True)
json.dump({'dur': round(DUR, 3), 'segs': segs}, open(c + 'info.json', 'w'))

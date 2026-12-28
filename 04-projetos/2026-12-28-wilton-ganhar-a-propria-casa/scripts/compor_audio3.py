"""uso: compor_w7.py v1 cfg.json  (precisa de vN/c/render.mp4) -> vN/c/final.mp4
cfg: fx [[arq, t, tipo]], riser t, n0 (notificação), cta [frase]"""
import subprocess, re, sys, json, os
V_ = sys.argv[1]; R = f'/tmp/work/er3/{V_}/'; cfg = json.load(open(sys.argv[2])); os.chdir(R)
os.makedirs('ov', exist_ok=True)
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *[str(x) for x in a]], check=True)
def L(f):
    o = subprocess.run(['ffmpeg', '-nostats', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])
D0 = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'c/render.mp4']))
WS = json.load(open('c/ws.json')); POS = {w[3]: k for k, w in enumerate(WS)}
def TW(i):   # tempo de saída da palavra de índice original i
    i = int(i)
    while i not in POS: i += 1
    return WS[POS[i]][1]
FXD = '/tmp/work/fx/'; FX = [[a, round(TW(i) - 0.15, 2), t] for a, i, t in cfg['fx']]
RISER = round(TW(cfg['riser']) - 1.7, 2) if cfg.get('riser') is not None else None
if cfg.get('n0') is not None: cfg['n0'] = round(TW(cfg['n0']) - 0.3, 2)
CT = cfg.get('ct', 2.0); D = D0 + CT; N0 = cfg.get('n0', round(D0 / 2, 2)); N1 = N0 + 3.4

# cartões (cta + notificação)
tv1, tv2, tm = f'/tmp/{V_}_v1.wav', f'/tmp/{V_}_v2.wav', f'/tmp/{V_}_m1.wav'
ff('-i', 'c/voz.wav', '-af', 'aresample=48000,highpass=f=70,acompressor=threshold=-26dB:ratio=3:attack=8:release=160:makeup=1,acompressor=threshold=-14dB:ratio=2:attack=2:release=60:makeup=1', '-ac', '2', '-c:a', 'pcm_f32le', tv1)
g = -10.0 - L(tv1)
for _ in range(5):
    ff('-i', tv1, '-af', f'volume={g:.2f}dB,alimiter=limit=0.93:attack=1:release=40:level=false,afade=t=in:d=0.2,apad=whole_dur={D:.3f}', '-c:a', 'pcm_f32le', tv2)
    v = L(tv2)
    if abs(v + 11.5) < 0.3: break
    g += (-10.0 - v)
ff('-ss', str(cfg.get('musica_ini', 0)), '-stream_loop', '-1', '-i', 'trilha.mp3', '-t', f'{D:.3f}', '-af', 'aresample=48000', '-ac', '2', '-c:a', 'pcm_f32le', tm)
gm = cfg.get('musica_lufs', -25.5) - L(tm)
S = '/tmp/work/sfx/'
sfx_in = []; sf_ = []
for k, (arq, t, tipo) in enumerate(FX):
    sfx_in += ['-i', FXD + arq]
    sf_.append(f"[{k + 5}:a]aresample=48000,aformat=channel_layouts=stereo,volume=0,adelay={int(t * 1000)}|{int(t * 1000)}[x{k}]")
xs = ''.join(f'[x{k}]' for k in range(len(FX))); n_in = 4 + len(FX)
if RISER:
    sfx_in += ['-i', FXD + 'riser.mp3']; nr = 5 + len(FX)
    sf_.append(f"[{nr}:a]aresample=48000,aformat=channel_layouts=stereo,volume=0,afade=t=in:d=0.8,adelay={int(RISER * 1000)}|{int(RISER * 1000)}[xr]"); xs += '[xr]'; n_in += 1
ff('-i', tv2, '-i', tm, '-i', S + 'notificacao/notificacao-1.wav', '-i', S + 'pop/pop-1.wav', '-i', 'c/video_full.mp4', *sfx_in, '-filter_complex',
   f"[1:a]volume={gm:.2f}dB,volume='1+0.2*min(max((t-{D0 - 9:.2f})/8,0),1)':eval=frame,volume=enable='gte(t,{D0})':volume=1.6,afade=t=in:d=1,afade=t=out:st={D - 1.6:.2f}:d=1.6[m];"
   f'[2:a]aresample=48000,aformat=channel_layouts=stereo,volume={'0' if cfg.get('sem_notif') else '-4dB'},adelay={int(N0 * 1000 - 40)}|{int(N0 * 1000 - 40)}[n];'
   f'[3:a]aresample=48000,aformat=channel_layouts=stereo,volume=0,adelay={int(D0 * 1000 + 100)}|{int(D0 * 1000 + 100)}[p];'
   + ''.join(x + ';' for x in sf_) +
   f'[0:a]asplit=2[v0][vs];[m][vs]sidechaincompress=threshold=0.03:ratio=3:attack=30:release=450:makeup=1[md];[v0][md][n][p]{xs}amix=inputs={n_in}:normalize=0:duration=first,volume=-0.8dB,alimiter=limit=0.84:attack=3:release=60:level=false[a]',
   '-map', '4:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', 'c/final.mp4')
print(V_, 'voz', v, 'final', L('c/final.mp4'), 'dur', round(D, 2), 'notif', N0)
